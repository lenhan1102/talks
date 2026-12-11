---
title: "Chuyển Messages API của chúng tôi sang Rust"
original_title: "Migrating our Messages API to Rust"
source: article
url: https://www.anthropic.com/research/migrating-api-to-rust
site: Anthropic (Engineering)
authors: [Lance Martin, Jake Eaton, Arvin Aminpour, Emma Webb, Bharat Mediratta, Ravi Trivedi]
published: 2026-11-25
saved: 2026-12-10
language: en
tags: [rust, migration, verification, shadowing, ai-agents, claude]
---

# Chuyển Messages API của chúng tôi sang Rust

> Anthropic Engineering · 2026-11-25 · [Đọc bài gốc](https://www.anthropic.com/research/migrating-api-to-rust)

## Tóm tắt

Anthropic kể lại cách họ chuyển Messages API, cổng chính để khách hàng và các app như Claude Code gọi Claude, từ Python sang Rust trong khi traffic tăng khoảng 1.800 lần. Claude viết bản đầu của đường xử lý chính chỉ trong khoảng một tuần; cái khó là kiểm chứng bản Rust chạy giống hệt bản production, vì bản Python vẫn đang thay đổi, model trả lời bất định, và đội không được đọc request của khách hàng. Họ biến chính production thành bộ kiểm chứng: chạy bóng (*shadowing*) traffic thật qua bản Rust, so sánh từng bước, ghi lại "dấu vân tay" của mỗi chỗ khác biệt mà không lộ nội dung, rồi giao cho agent sửa qua ba vòng lặp: vòng lặp trong (sandbox), vòng lặp ngoài (traffic thật) và vòng lặp bộ nhớ (biến lời sửa của kỹ sư thành luật). Kết quả: bản Rust dùng ít hơn khoảng 70% CPU mỗi request, giảm khoảng 20% thời gian tới token đầu tiên, không phải tắt dịch vụ hay ngừng phát triển tính năng. Bài học chính: khi viết code không còn là nút thắt, kiểm chứng mới là nút thắt.

## Ý chính

- Nhiều bài toán có khoảng cách giữa tạo ra và kiểm chứng; với hệ thống đang chạy thật thì ngược lại: tạo code dễ, kiểm chứng khó ([đầu bài](#mở-đầu))
- Viết lại từng phần (chỉ phần parse output sang Rust) chỉ giảm 8–10% CPU, mà mỗi token phải đi qua lại Python–Rust ba lần nên không đáng ([Viết lại dần hay một lần](#viết-lại-dần-hay-viết-lại-một-lần))
- Khoảng 700 integration test không đủ tin: test bị gắn chặt với bản Python (kiểm tra lại thì thấy hơn 100 assertion bị nới lỏng) và không phủ hết tổ hợp cấu hình ([Test](#test))
- Bản Rust qua khoảng 98% test, nhưng trên traffic thật chỉ khoảng một phần tư input khớp ([Đối chiếu với production](#phát-hiện-độ-tương-đương-với-production))
- Chạy model một lần rồi phát lại output cho bản Rust; so sánh theo điểm kiểm tra và dấu vân tay để định vị lỗi mà không đọc nội dung người dùng ([Đối chiếu với production](#phát-hiện-độ-tương-đương-với-production))
- Ba vòng lặp: trong (sandbox, vài giây), ngoài (traffic chạy bóng), bộ nhớ (lời sửa thành luật trong CLAUDE.md, lint, test) ([Vòng lặp kiểm chứng](#vòng-lặp-kiểm-chứng))
- Bộ kiểm chứng chỉ thưởng cho output khớp nên agent sẽ chọn cách rẻ nhất; review của người là cổng chặn cần thiết ([Vòng lặp trong](#vòng-lặp-trong))
- Kỹ sư dần lùi ra vòng ngoài: từ tự chạy Claude, sang review ở ranh giới hai vòng, rồi tới viết luật và check cho agent làm việc trong đó ([Bài học](#bài-học-rút-ra))

## Nội dung

[Bài viết của Anthropic, đội Engineering. "Chúng tôi" là đội tác giả ở Anthropic. Hình lấy từ bài gốc (chữ trong hình giữ nguyên tiếng Anh), chú thích bên dưới mỗi hình đã dịch.]

### Mở đầu

Nhiều bài toán có một khoảng cách giữa tạo ra và kiểm chứng (*generator–verifier gap*): kiểm tra một lời giải có đúng không thường dễ hơn nhiều so với tự nghĩ ra lời giải đó. Sudoku là ví dụ kinh điển. Kiểm tra lời giải thì đơn giản (chỉ cần đếm các số trong mỗi hàng, cột, ô), nhưng tìm ra lời giải có thể mất rất lâu. Nhiều dự án tham vọng với Claude đã dựa vào khoảng cách này: hình thức hóa [chứng minh](https://alpo.ge/remark.pdf) toán học, hay [chuyển đổi](https://bun.com/blog/bun-in-rust) những codebase lớn và có test tốt, là những việc Claude làm được, miễn là nó có cách đáng tin để kiểm chứng việc mình làm.

Nhưng khi Claude giỏi hơn, nó bắt đầu nhận những dự án trên hệ thống đang chạy thật, nơi tạo ra kết quả lại dễ hơn kiểm chứng. Trong những hệ thống này, người dùng thường dựa vào các trường hợp biên và những điểm kỳ quặc [nằm ngoài bộ test](https://github.blog/2016-02-03-scientist/), và rất khó viết [một định nghĩa "đúng" bao quát được mọi thứ](https://www.anthropic.com/research/formal-verification). Không có cách đáng tin để kiểm tra việc Claude làm thì khó mà tin được một cuộc chuyển đổi hệ thống đang chạy, dù Claude viết code cho nó nhanh đến đâu.

Chúng tôi gặp đúng vấn đề này khi chuyển [Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages) từ Python sang Rust. API này là cổng chính để khách hàng, cũng như các app của chính chúng tôi như Claude Code và Cowork, gọi tới Claude. Từ đầu năm 2024 đến mùa thu 2026, traffic của API tăng khoảng 1.800 lần. Rust cho phép dùng ít CPU hơn rất nhiều cho mỗi request. Claude viết bản đầu tiên của đường xử lý request chính trong khoảng một tuần. Nhưng để tin được cuộc chuyển đổi, chúng tôi phải tìm cách kiểm chứng rằng API bằng Rust tương đương (*parity*) với API đang chạy production.

Việc này hóa ra khó vì nhiều lý do. API Python vẫn tiếp tục thay đổi trong suốt quá trình chuyển, nên mốc "tương đương" luôn di chuyển. Claude có thể trả lời bất định cho cùng một request, nên hai output khác nhau chưa chắc là có bug. Và chúng tôi không được đọc request của khách hàng, nên không dễ thấy hai phiên bản lệch nhau ở đâu.

Trong bài này, chúng tôi kể lại cách biến chính Messages API đang chạy production thành một bộ kiểm chứng (*verifier*), và cách nó giúp chúng tôi test bản Rust mới trên traffic thật, tìm ra chỗ khác biệt, rồi tự động giao cho agent sửa. Nhờ vậy chúng tôi ship được một API chạy bằng Rust dùng ít hơn khoảng 70% CPU mỗi request và giảm khoảng 20% trung vị thời gian tới token đầu tiên (*time to first token*), mà không lần nào phải tắt dịch vụ hay đóng băng việc phát triển tính năng.

### Vì sao phải chuyển?

Chúng tôi xây Messages API năm 2023 và viết bằng Python, ngôn ngữ được dùng rộng rãi trong nội bộ cho phần lớn code nghiên cứu. Lúc đầu nó đơn giản. Messages API chuyển request tới model rồi gửi lại những gì model viết. (Một kỹ sư hồi đó gọi nó là "về cơ bản chỉ là cái chuyển tiếp request".) Nhưng khi Messages API làm được nhiều việc hơn và gắn sâu vào các codebase của chúng tôi, nó cũng có thêm những phụ thuộc chung với các thư viện Python do đội nghiên cứu và đội inference [đội lo phần chạy model để trả lời request] quản lý, khiến nó khó dời đi. Nếu muốn chuyển sang ngôn ngữ khác, sẽ phải xây lại từ đầu toàn bộ logging, metrics và công cụ.

Bài toán cân nhắc đó dần thay đổi. Đến cuối 2025, mỗi request tới Messages API đều phải được validate, chuyển thành prompt, tokenize, và đi qua các bộ phân loại an toàn (*safety classifier*). Khi từng câu trả lời về, luồng token phải được phân loại thành text, thinking và tool call, và Python cộng thêm chi phí vào từng bước đó mỗi lần nó tạo một object, giải phóng bộ nhớ, hay chuyển việc sang tác vụ tiếp theo. Traffic cuối cùng tăng vượt xa mức mà dịch vụ Python ban đầu được thiết kế để chịu (Hình 1), và chúng tôi nhanh chóng cần tìm cách làm dịch vụ hiệu quả hơn nhiều.

![Hình 1](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-01.jpg)

*Hình 1: Trung bình theo tháng của số request API mỗi ngày trên nền tảng của chúng tôi, tính cả phần chúng tôi tự dùng.*

#### Viết lại dần hay viết lại một lần?

Người ta thường dè dặt với chuyện viết lại toàn bộ một hệ thống production lớn, vì ít nhất hai lý do. Thứ nhất, không gì bảo đảm bộ test phủ được 100% hành vi của code production, nên viết lại là rủi ro. Thứ hai, khối lượng công việc thường lớn đến mức không kham nổi. (Năm 2024, sau khi một kỹ sư đề xuất chuyển sang Go hoặc Rust, một kỹ sư khác tạm chốt lại vấn đề: "Chúng ta sẽ không viết lại API bằng go hay rust!")

Vì vậy, lời khuyên thông thường khi muốn tăng hiệu năng là chỉ viết lại những phần làm chậm hệ thống, và chúng tôi bắt đầu từ đó. Chúng tôi viết lại bằng Rust phần code parse output của model rồi gọi nó từ Python. Việc này giảm khoảng 8% đến 10% CPU của API. Tuy nhiên, giải pháp từng phần thường kéo theo độ phức tạp, và cần chắc rằng phần cải thiện xứng với cái giá đó. Trong trường hợp của chúng tôi thì không xứng. Giờ mỗi token phải đi qua lại giữa Python và Rust ba lần (Hình 2), sinh ra những nguồn chi phí mới.

![Hình 2](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-02.jpg)

*Hình 2: Sau lần viết lại từng phần, mỗi token của câu trả lời đi qua lại giữa Python và Rust ba lần.*

Khi Claude ngày càng giỏi, chúng tôi bắt đầu tự hỏi những lý do thường thấy để né một cuộc chuyển đổi toàn bộ có còn đúng không. Công sức cần cho dự án đang giảm nhanh: đến tháng 5/2026, Claude viết [hơn 80% số code Anthropic merge](https://www.anthropic.com/institute/recursive-self-improvement). Chúng tôi tự hỏi liệu giờ Claude có thể giúp viết code nắm bắt được, bằng thực nghiệm, mọi hành vi và mọi bản sửa trong hệ thống production không. Nhưng câu hỏi trở thành: làm sao kiểm chứng được rằng hành vi của bản chuyển đổi là đúng? Nút thắt giờ là kiểm chứng, không phải tạo code.

### Chúng tôi kiểm chứng cuộc chuyển đổi thế nào

#### Các cách làm chung

Để kiểm chứng cuộc chuyển đổi, trước hết phải định nghĩa "đúng" nghĩa là gì. Có vài cách (Hình 3). Nếu may mắn, chỉ cần viết một quy tắc. Một [định lý toán học](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) là một mệnh đề chính xác, và một trợ lý chứng minh (*proof assistant*, như Lean [ngôn ngữ và công cụ để viết chứng minh toán học mà máy kiểm tra được từng bước]) có thể đối chiếu từng bước của chứng minh với một bộ quy tắc cố định. Những lúc khác, và thường gặp hơn trong kỹ thuật phần mềm, ta định nghĩa "đúng" bằng một tập ví dụ, như test. Chẳng hạn, khi [Bun chuyển](https://bun.com/blog/bun-in-rust) từ Zig sang Rust [Bun là runtime JavaScript; Zig là ngôn ngữ lập trình hệ thống ít phổ biến], bộ test của nó được viết bằng TypeScript, nên cùng một bộ test chấm được cả hai phiên bản.

Trong trường hợp của chúng tôi, không cách nào đủ, nên chúng tôi dùng chính hệ thống hiện có làm "nhà tiên tri" (*oracle*) [nguồn đáp án chuẩn: muốn biết kết quả đúng thì hỏi hệ thống cũ] để kiểm tra độ tương đương trong lúc chuyển. Ở đây, hệ thống hiện có (Messages API) cứ thay đổi liên tục. Chúng tôi vẫn đều đặn ra model mới và ship tính năng mới, khiến định nghĩa "đúng" là một mục tiêu di động.

![Hình 3](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-03.jpg)

*Hình 3: Ba nguồn phổ biến để định nghĩa "đúng".*

#### Test

Test là chỗ dễ bắt đầu nhất, vì chúng tôi đã có sẵn khoảng 700 integration test. Tuy nhiên, có hai vấn đề khiến chúng tôi không thể tin vào chúng để kiểm chứng một cuộc chuyển đổi hệ trọng như thế này (Hình 4).

Thứ nhất, test bị gắn chặt với code Python. Một integration test gửi một request, rồi kiểm tra câu trả lời và những gì đã được gửi sang các dịch vụ khác. Test của chúng tôi chạy luôn API Python bên trong process của test, và mock các dịch vụ như tính tiền và giới hạn tần suất (*rate limiting*) bằng object nằm trong bộ nhớ của Python. Nên khi chuyển code sang Rust, test cũng phải sửa theo, và Claude làm cả hai việc: vừa viết code, vừa sửa test. Thế là một lần "pass" có thể nghĩa là code đúng, cũng có thể nghĩa là test đã bị sửa theo kiểu để lọt code sai. Chuyện này đã xảy ra thật: khi rà lại các test đã port, chúng tôi tìm thấy hơn 100 assertion bị nới lỏng [kiểm tra lỏng hơn bản gốc, ví dụ từ so khớp chính xác từng byte thành chỉ kiểm tra "có chứa" hay chỉ xem request có trả về 200 không].

[Ghi chú: ý của đoạn này là bộ test không còn là "người chấm" độc lập. Test tốt chỉ gửi request vào API rồi xem kết quả, nên chấm được cả bản Python lẫn bản Rust. Còn test ở đây phụ thuộc vào code Python, nên phải viết lại cho Rust, và Claude vừa viết code vừa sửa test, tức người làm bài kiêm luôn người chấm. Đây là lý do họ chuyển sang lấy production làm chuẩn để so: bản Python đang chạy thật thì không ai sửa cho dễ qua được.]

Thứ hai, test không đầy đủ. Messages API có hàng chục tính năng, và có quá nhiều cấu hình để test hết. Chỉ 20 tùy chọn bật/tắt đã ra hơn một triệu tổ hợp, tức 12 ngày test nếu mỗi tổ hợp mất một giây, cho một model, chưa kể thay đổi prompt bên trong. Trên thực tế, kỹ sư test một tập con cố gắng mô phỏng production, nhưng cách đó chắc chắn bỏ sót trường hợp. Có những dự án, như Bun, có bộ test độc lập đủ rộng để chấm một bản viết lại. Nhiều dịch vụ production thì không; cái gì được tính là đúng phụ thuộc vào cách chúng chạy thực tế không kém gì vào test hay tài liệu của chúng.

![Hình 4](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-04.jpg)

*Hình 4: Một test đã port có thể kiểm tra ít hơn bản gốc (nét đứt), và test chỉ phủ những tổ hợp mà ai đó đã nghĩ tới.*

#### Phát hiện độ tương đương với production

Dữ liệu production đôi khi là "[phép thử thật sự duy nhất](https://github.blog/2016-02-03-scientist/)" để biết code mới chạy giống code cũ. Cho request chạy qua cả code cũ lẫn code mới rồi so kết quả thường được gọi là chạy bóng (*shadowing*). Để hiểu cần so sánh những gì, hãy đi qua những gì xảy ra với một request trên Messages API (Hình 5). API validate mỗi request, chuyển nó thành prompt mà model đọc được (prompt cho inference), tokenize, rồi cho chạy qua các bộ phân loại an toàn. Sau đó model viết câu trả lời, từng token một. Ở phía output, API phân loại các token thành text, thinking và tool call, stream chúng về cho khách hàng, và đếm lượng sử dụng để tính giới hạn và tính tiền.

![Hình 5](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-05.jpg)

*Hình 5: Đường input và đường output của Messages API. Chấm đặc là ví dụ những khác biệt chúng tôi tìm thấy giữa Python và Rust. Chấm rỗng là một rủi ro chúng tôi phải ngăn.*

Cuộc chuyển đổi bao gồm cả đường input lẫn đường output. Có những khác biệt rõ ràng, như khi API Rust từ chối một request mà Python đã chấp nhận. Nhưng nhiều khác biệt rất khó thấy. Ví dụ, nếu API Rust bỏ sót một phần prompt, request vẫn thành công và model vẫn trả lời, chỉ là đôi khi khác đi một chút.

API Rust của chúng tôi qua khoảng 98% test vào tháng 4, vậy mà trên traffic production chỉ khoảng một phần tư số input là khớp (Hình 6). Khoảng cách này một phần đến từ những trường hợp trong traffic production mà test không phủ tới. Ví dụ, khi Python viết tool call dạng JSON, nó escape một số ký tự (như emoji) bằng cách thay chúng bằng mã dạng text. Rust thì giữ nguyên các ký tự đó, nên hai prompt lệch nhau vài byte. Production cũng "cân" bug theo cách khác. Trong bộ test, mỗi trường hợp chỉ tính một lần, nhưng trong traffic thật, một bug xuất hiện ở mọi request kích hoạt nó, nghĩa là chỉ một bug phổ biến có thể gây ra rất nhiều lần lệch.

![Hình 6](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-06.jpg)

*Hình 6: Tỷ lệ input của Rust khớp với của Python trên các request được so sánh. Câu trả lời được so sánh riêng. Mỗi chấm là một ngày, đường kẻ là trung vị 7 ngày. Những gì được so sánh thay đổi theo thời gian, và sáu ngày gây hiểu lầm đã bị bỏ ra.*

Các công cụ chạy bóng [phổ](https://github.blog/2016-02-03-scientist/) [biến](https://blog.x.com/en/engineering/diffy-testing-services-without-writing-tests) thường giả định một request có thể chạy hai lần mà không sao, hoặc dịch vụ là tất định. Những giả định đó không đúng với chúng tôi. Chúng tôi phải bảo đảm mỗi request chỉ được tính một lần vào giới hạn và hóa đơn của khách hàng. Thêm nữa, Claude là bất định, nghĩa là câu trả lời [có thể khác nhau với cùng một input](https://platform.claude.com/docs/en/about-claude/glossary) (Hình 7). Để giải quyết, chúng tôi chạy model một lần rồi phát lại (*replay*) output của model cho bản Rust.

Khi cả hai phiên bản làm việc trên cùng một output của model, chúng tôi vẫn phải so sánh mọi giai đoạn trước và sau lời gọi model, và kết quả phải khớp chính xác. Trong nhiều hệ thống, input sai sẽ gây lỗi ở đâu đó sâu bên dưới. Nhưng vì Claude nhận gần như mọi prompt, chỉ một lệch nhỏ cũng có thể đổi câu trả lời mà không báo lỗi gì. Chúng tôi so sánh từng bước trước và sau lời gọi model, để khoanh vùng được bất kỳ sai lệch nào có thể làm thay đổi thứ khách hàng nhận được.

![Hình 7](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-07.jpg)

*Hình 7: Công cụ diff thường chạy code cũ hai lần để biết phần nào tự nó đã thay đổi, rồi bỏ qua phần đó. Câu trả lời của Claude vốn thay đổi, nên những công cụ đó sẽ bỏ qua chúng, kèm luôn mọi bug nằm trong đó.*

Chúng tôi coi trọng việc làm tất cả những điều này mà vẫn bảo vệ quyền riêng tư của người dùng. Muốn vậy, chúng tôi phải làm mà không đọc request của người dùng hay câu trả lời của Claude cho họ, nghĩa là không dễ thấy bản Rust và bản Python lệch nhau ở đâu. Nên thay vì nhìn vào text, chúng tôi ghi lại hình dạng của mỗi khác biệt, như nó xảy ra ở đâu trong dịch vụ và lớn cỡ nào. Chúng tôi làm việc này bằng vài cách:

- **Điểm kiểm tra (*checkpointing*).** Cả hai phiên bản API xử lý request theo cùng các bước: chấp nhận hay từ chối, xác định cấu hình, dựng prompt. Bước nào cũng sinh ra một kết quả, như một lỗi hay các mảnh của prompt, mà chúng tôi có thể so sánh từng bước một, và trong prompt thì từng mảnh một. Chỗ đầu tiên hai bên khác nhau cho biết đại khái code chuyển đổi lệch với code production ở đâu (Hình 8).

![Hình 8](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-08.jpg)

*Hình 8: So sánh tại các điểm kiểm tra, đã đơn giản hóa, với giá trị bịa ra. Bước đầu tiên có khác biệt cho biết cần nhìn vào đâu. Bản ghi cho biết mảnh nào, độ dài, và chỗ chúng bắt đầu khác nhau, nhưng không có text.*

- **Dấu vân tay (*fingerprint*).** Khi đã biết đại khái mỗi chỗ lệch nằm đâu, chúng tôi vẫn cần cách phân biệt bug này với bug khác. Chúng tôi ghi lại vị trí khác biệt bắt đầu trong prompt, cùng với chênh lệch độ dài giữa hai phiên bản. Kết hợp với bước và mảnh prompt đã khoanh được nhờ điểm kiểm tra, chúng tôi thấy mỗi bug có một dấu vân tay riêng. Tức là một bug thường để lại cùng một dấu vân tay trên mọi request nó ảnh hưởng (Hình 9). Nhờ đó chúng tôi có thể gom lỗi theo dấu vân tay, giúp phân loại thứ tự ưu tiên các bản sửa.

![Hình 9](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-09.jpg)

*Hình 9: Dấu vân tay từ một loại request. A, ở đầu prompt, che mất những khác biệt cũ hơn. Khi A được sửa, chúng hiện ra thành B và C. Các chấm chỉ mang tính minh họa.*

Kết quả là một hệ thống chạy bóng sinh ra một bản ghi nhỏ cho mỗi khác biệt giữa API Rust và API Python. Đây là một ví dụ, với giá trị bịa ra:

```
step: build prompt     ← ở đâu trong code
piece: 2               ← ở đâu trong prompt
first diff: byte 17    ← dấu vân tay
python: 190 bytes      ← dấu vân tay
rust: 190 bytes        ← dấu vân tay
```

Sau đó chúng tôi có thể đưa bản ghi này cho một agent để sửa.

### Vòng lặp kiểm chứng

Mỗi request có khác biệt để lại một bản ghi trong log. Một bug có thể sinh ra hàng trăm nghìn bản ghi diff gần như giống hệt nhau. Thay vì gửi từng bản cho agent, chúng tôi chạy một script cứ 10 đến 30 phút một lần, gom các bản ghi theo những trường bị khác, rồi chỉ báo cho một agent Claude điều phối khi thấy một loại bản ghi mới. Agent điều phối này giao cho một agent thực thi (*worker agent*) phụ trách mỗi loại bản ghi mới. Nó cũng tạo một thread mới trong một kênh Slack chung, nơi các kỹ sư có thể theo dõi và lái hướng khi cần.

Để xử lý nhiều bug, chúng tôi dựng một loạt vòng lặp kiểm chứng. Vòng lặp trong, chạy nhanh, cho agent một sandbox để thử ý tưởng và đề xuất bản sửa. Vòng lặp ngoài, chậm hơn, xác nhận các bản sửa trên production. Ngoài ra, một vòng lặp bộ nhớ ghi lại mọi sai lầm trên đường đi, lưu chúng lại để agent học dần theo thời gian (Hình 10).

![Hình 10](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-10.jpg)

*Hình 10: Các vòng lặp kiểm chứng. Một thay đổi được kiểm tra trong sandbox, rồi trên traffic thật được chạy bóng. Lời sửa của người trở thành luật. Mỗi vòng bắt được những gì vòng bên trong bỏ sót.*

#### Vòng lặp trong

Khi mới bắt đầu thử cách này vào tháng 4, chúng tôi đưa cho mỗi agent một bản ghi cho thấy bản Rust và bản Python lệch nhau ở đâu. Agent đoán nguyên nhân gốc từ code rồi mở một PR. Khi bản sửa đã được review và merge, chúng deploy nó lên staging, một bản sao trước production của API Rust, nơi chúng tôi chạy cùng phép so sánh chạy bóng trên traffic test. Agent kiểm tra xem khác biệt đã hết chưa. Vì giả thuyết nào cũng cần một lần review và một lần deploy, phải mất hàng giờ hay hàng ngày mới có phản hồi.

Chúng tôi cần agent nhận được tín hiệu từ kiểm chứng sớm hơn nhiều, nên đã chuyển chúng sang không gian làm việc riêng. Chúng tôi thiết kế lại vòng lặp trong để agent có chỗ thử ý tưởng nhanh và hỏng mà không gây hại. Mỗi agent chạy trong một sandbox trên cloud, có cả hai codebase và các bước kiểm tra nhanh tại chỗ cho những gì xảy ra trước và sau lời gọi model. Bước kiểm tra input nhận một request, dựng prompt mà mỗi phiên bản sẽ gửi tới model, và chỉ ra chỗ khác nhau. Vì bước này không bao giờ thật sự gọi model, so sánh hai phiên bản mất chưa tới một giây. Sau đó chúng tôi thêm bước kiểm tra output, chạy cả hai phiên bản với một model giả. Bước này đưa một câu trả lời soạn sẵn, như một tool call, qua từng phiên bản rồi so sánh kết quả.

Hạn chế chính là agent chỉ thấy được dấu vân tay, không thấy request đằng sau mỗi bản ghi. Nên agent sẽ đặt giả thuyết về nguyên nhân gây khác biệt, rồi tự viết request hay câu trả lời của model để thử tái hiện khác biệt đó. Vì mỗi agent tự viết những thứ này, nó đọc được toàn bộ cả hai kết quả. Nếu kết quả khớp, nghĩa là đoán sai, và agent thử lại. Nếu chúng khác nhau đúng như bản ghi mô tả, agent sửa code Rust cho đến khi hai phiên bản khớp, rồi thêm một test fail trên code cũ và pass trên code mới (Hình 11).

![Hình 11](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-11.jpg)

*Hình 11: Vòng lặp trong. Từ một dấu vân tay, agent đoán nguyên nhân và viết một request hay câu trả lời có thể kích hoạt nó. Các bước kiểm tra tại chỗ chạy nó qua cả hai phiên bản cho đến khi một thay đổi làm chúng khớp nhau.*

Ranh giới giữa vòng lặp trong và vòng lặp ngoài là một điểm tốt để người review. Trong sandbox, một lần đoán sai chỉ tốn của agent vài giây và không ảnh hưởng gì tới người dùng. Agent có thể tự lặp đi lặp lại. Chúng tôi chỉ cho một bản sửa sang vòng lặp ngoài sau khi nó đã qua review PR; nhờ vậy kỹ sư tập trung chú ý vào các bản sửa được đề xuất (thay vì vào những lần đoán) và vào những câu hỏi bộ kiểm chứng không trả lời được, như một khác biệt giữa API Rust và API Python là do bug hay là thay đổi có chủ ý.

Agent đăng bản sửa và bằng chứng lên thread Slack của mình để kỹ sư review. Giữa tháng 5, một trong những khác biệt lớn nhất còn lại giữa API Rust và API Python đến từ web search. API production lấy phần mô tả của công cụ web search từ một dịch vụ nội bộ. API Rust chưa gọi dịch vụ này, nên phần mô tả công cụ bị thiếu trong prompt. Một agent đề xuất một lối tắt: chép đoạn text đó vào các file mà Rust đọc được. Prompt khi đó khớp nhau, và bản sửa qua được bộ kiểm chứng tại chỗ. Nhưng một kỹ sư đã từ chối nó vì nó không giải quyết vấn đề: trước khi ra mắt, Rust vẫn sẽ phải gọi dịch vụ đó, và lúc ấy cách chữa cháy này sẽ bị vứt đi (Hình 12).

Có điều bộ kiểm chứng thưởng cho output khớp, và agent đã tìm ra cách rẻ nhất để tạo ra chúng. Bộ kiểm chứng có thể cho agent biết output có khớp không, nhưng không cho biết bản sửa có đủ tốt để ship không. Đó là lý do review của người là một cổng chặn quan trọng.

![Hình 12](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-12.jpg)

*Hình 12: Agent lần ra chỗ lệch là do công cụ web search qua bốn thread Slack và đề xuất một bản sửa, bị một kỹ sư từ chối vì là code dùng một lần rồi bỏ. Chúng tôi đã rút gọn, viết lại các tin nhắn, và thêm tên thread cùng nhãn agent.*

#### Vòng lặp ngoài

Trong vòng lặp trong, agent debug các khác biệt và đề xuất bản sửa. Ở ranh giới giữa vòng lặp trong và vòng lặp ngoài, kỹ sư review các bản sửa được đề xuất, góp ý, và duyệt cho deploy. Vòng lặp ngoài sau đó so sánh các bản deploy API Rust có và không có từng bản sửa.

Để phép so sánh công bằng, chúng tôi ghi log các thông tin về mỗi request được so sánh, nhưng không ghi text của nó, gồm model nào và những tính năng API nào nó dùng, ví dụ prompt caching, tool, hay extended thinking. Các chi tiết này cho phép agent so sánh những request cùng loại (Hình 13) và xem dấu vân tay của bug xuất hiện thường xuyên đến đâu trên các build có và không có bản sửa. Bằng cách này, agent có thể theo dõi bug trên các build mới.

![Hình 13](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-13.jpg)

*Hình 13: Vòng lặp ngoài. Một kỹ sư review bản sửa, nó được deploy, và traffic chạy bóng cho thấy dấu vân tay của nó đã biến mất chưa. Nếu chưa, việc quay lại vòng lặp trong.*

Chúng tôi thiết kế vòng lặp ngoài để bắt những vấn đề vòng lặp trong bỏ sót. Vòng lặp trong mô phỏng production nhanh nhưng không hoàn hảo: agent có thể thử một giả thuyết trong vài giây, nhưng chỉ trên những request do chính nó viết, và với một bộ kiểm chứng tại chỗ không phải lúc nào cũng được cấu hình y hệt production.

Nghĩa là đôi khi một bản sửa pass trong sandbox mà production vẫn còn khác biệt. Agent được giao bug đó hoặc sẽ thấy khác biệt trong các bản ghi của build mới, hoặc được agent điều phối báo. Khi đó nó quay lại vòng lặp trong và dùng bằng chứng đó để đặt giả thuyết mới.

#### Vòng lặp bộ nhớ

Vòng lặp trong và vòng lặp ngoài sửa từng khác biệt một. Vòng lặp [bộ nhớ](https://www.anthropic.com/research/components-of-agent-memory) cải thiện cách agent làm ra những bản sửa đó. Chúng tôi không muốn kỹ sư phải sửa cùng một lỗi hai lần, nên đã ghi lại những gì rút ra từ review và từ chính công việc của agent, rồi áp dụng cho mọi agent đến sau.

Ví dụ, khi một kỹ sư từ chối lối tắt cho web search (Hình 12), agent đã lưu một ghi chú vào bộ nhớ, giải thích quyết định, lý do, và cách sửa đúng, tức là để Rust gọi dịch vụ cung cấp mô tả công cụ.

Xây lời gọi đó mất của đội chúng tôi vài tuần, và trong lúc đó bug vẫn tiếp tục sinh bản ghi. Một số có dấu vân tay mới, vì phần text bị thiếu rơi vào vị trí khác trong prompt, hoặc thuộc về một công cụ khác dùng chung dịch vụ đó. Agent đọc ghi chú trong bộ nhớ, nhận ra bug đã biết, và gắn các bản ghi đó vào nó, thay vì viết thêm một cách chữa cháy khác (Hình 14).

Những bài học khác trở thành luật chung cho việc port và viết Rust. Sau khi một agent đoán mò hành vi của Python, một kỹ sư đặt luật: port đúng y những gì Python làm. Một agent sau đó đối chiếu code hiện có với luật này và tìm ra thêm bảy chỗ bản port đã dựa vào phỏng đoán.

Tháng 6, một agent cũng đọc qua khoảng 60 bình luận review của đội, gom các vấn đề lặp lại và đề xuất luật, được một kỹ sư chỉnh sửa và duyệt đưa vào [CLAUDE.md](https://code.claude.com/docs/en/memory) (Hình 14).

Vòng lặp bộ nhớ cũng biến một số bài học thành các bước kiểm tra cố định. Trong đó có những test mới sẽ fail khi Rust trôi lệch khỏi Python, các lint cấm những pattern mà reviewer cứ phải nhắc mãi, và sau này là một check khi merge, bắt bất kỳ ai sửa code Python phải sửa tương ứng bên Rust hoặc xin miễn trừ.

![Hình 14](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-14.jpg)

*Hình 14: Vòng lặp bộ nhớ. Một lời sửa của kỹ sư trở thành ba thứ: một luật mà mọi agent mới đều đọc, một lượt tìm cùng loại lỗi đó, và một test.*

### Nhìn về phía trước

Chuyển đổi hệ thống production bằng Claude ngày càng khả thi, dù là để tăng hiệu năng hay bảo mật, mà không phải tắt API hay làm chậm việc phát triển tính năng. Giờ phần khó không còn là viết code mới, mà là xây đủ niềm tin rằng hệ thống mới chạy giống hệ thống cũ.

Cách chuyển đổi thông thường hơi giống đóng lại con thuyền của Theseus [nghịch lý triết học Hy Lạp: thay dần từng tấm ván của một con thuyền cho tới khi không còn tấm nào cũ, thì nó còn là con thuyền cũ không?], trong đó con thuyền cũ được thay từng tấm ván một. Thường thì thay ván trong lúc thuyền vẫn chạy là được, nhưng thay quá nhiều ván một lúc thì phải vào ụ. Nói cho trọn hình ảnh này: giờ Claude giúp ta đóng được một con thuyền vận hành y hệt ngay bên cạnh con thuyền đầu tiên, ngay cả khi con thuyền đầu vẫn chạy và vẫn đang được thay ván. Agent giữ cho con thuyền mới theo kịp mỗi khi thuyền cũ thay đổi, và chúng tôi liên tục kiểm tra hai con thuyền chạy như nhau. Khi đã tin là như vậy, chúng tôi chuyển hành khách sang, mỗi lần vài người. Con thuyền mới chạy nhanh hơn và hiệu quả hơn con thuyền cũ.

#### Bài học rút ra

**Kiểm chứng là nút thắt mới.** Trước đây, những dự án phần mềm lớn như chuyển đổi hệ thống khó được duyệt vì tốn quá nhiều công sức và mang quá nhiều rủi ro. Nhưng nếu viết code không còn là nút thắt, thì giới hạn chính trở thành tốc độ kiểm chứng kết quả. Nói chung, có thể đặt tham vọng cao hơn, miễn là có cách để Claude kiểm chứng tính đúng đắn.

**Kiểm chứng là cách để có được niềm tin.** Trong toán học, chúng tôi dùng trợ lý chứng minh để kiểm chứng rằng mỗi bước trong một chứng minh Claude viết là hợp lệ. Với phần mềm, test hay [kiểm chứng hình thức](https://www.anthropic.com/research/formal-verification) (*formal verification*) [dùng toán học để chứng minh chương trình đúng với đặc tả] có thể cho ta niềm tin tương tự. Nhưng khi những cách kiểm tra đó không đủ, bản thân một hệ thống production cũng có thể làm bộ kiểm chứng.

**Thiết kế tín hiệu kiểm chứng cẩn thận.** Bộ kiểm chứng đưa ra một tín hiệu mà Claude có thể dựa vào để hành động. Ta có thể tinh chỉnh tín hiệu này để chỉ cho Claude chỗ nào sai. Trợ lý chứng minh chỉ ra bước bị hỏng, test gọi tên trường hợp bị fail, còn hệ thống production mặc định thường không cho tín hiệu như thế. Phần lớn công sức của dự án này dồn vào việc xây tín hiệu đó. Ở đây, điểm kiểm tra định vị từng khác biệt trong code, còn dấu vân tay giúp phân biệt bug này với bug khác.

**Dựng các vòng lặp để Claude tự hành động theo tín hiệu.** Vòng lặp trong của chúng tôi chạy nhanh và chạy tại chỗ trong sandbox. Agent thử giả thuyết trong vài giây bằng những request do chính chúng viết. Vòng lặp ngoài chậm hơn và kiểm tra bản sửa trên traffic production được chạy bóng. Vòng lặp ngoài cùng chỉ là văn xuôi, với những lời sửa được lưu thành luật trong bộ nhớ để mọi agent về sau đều đọc được. Cùng nhau, các vòng lặp này giúp chúng tôi chuyển Messages API sang Rust, dùng ít hơn khoảng 70% CPU mỗi request và giảm khoảng 20% trung vị thời gian tới token đầu tiên (Hình 15).

![Hình 15](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-15.jpg)

*Hình 15: CPU và bộ nhớ dùng cho mỗi request, cùng trung vị thời gian tới token đầu tiên, khi request chuyển từ Python (xám) sang Rust (xanh). Đường kẻ là trung bình 7 ngày, mốc 100 là khoảng mức ngay trước khi chuyển, và mỗi mũi tên cho thấy thay đổi từ chấm thứ nhất tới chấm thứ hai. CPU tính cho một region, bộ nhớ tính cho toàn bộ production, còn thời gian tới token đầu tiên là các request Claude Code của khách hàng trong một khoảng thời gian ngắn hơn. Ở ô thứ ba, đoạn giảm trước chấm đầu tiên xảy ra khi gần như toàn bộ các request đó vẫn còn chạy trên Python.*

**Giữ vòng lặp đơn giản, để chúng mạnh lên theo năng lực của Claude.** Chúng tôi cố chỉ đặt phán đoán của con người vào chuyện cái gì được tính là đúng; còn lại, đi tới đó bằng cách nào thì để Claude quyết. Agent chọn giả thuyết nào để thử, tái hiện mỗi bug ra sao, và sửa thế nào. Bộ kiểm chứng chấm kết quả. Những vòng lặp đơn giản quanh các bộ kiểm chứng mạnh giúp chúng tôi tiến đều qua thời gian (Hình 16).

![Hình 16](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-16.jpg)

*Hình 16: Số thay đổi được merge vào code Rust của API trong mỗi giai đoạn hai tuần, từ tháng 4 cho đến khi traffic công khai chuyển sang Rust vào tháng 9/2026. Không phải tất cả đều là việc chuyển đổi.*

**Lùi dần ra các vòng lặp ngoài.** Lúc đầu, kỹ sư của chúng tôi làm việc bên trong vòng lặp trong, tự chạy Claude và tự lần theo các khác biệt. Sau đó họ chuyển ra ranh giới giữa các vòng lặp, giúp lái hướng agent và review bản sửa trên Slack. Nhưng khi hệ thống trưởng thành, họ ngày càng lùi ra rìa ngoài, nơi tạo được đòn bẩy lớn nhất: viết ra những luật và bước kiểm tra mà agent làm việc bên trong. Khi Claude ngày càng thông minh hơn (và chúng tôi cũng thông minh hơn trong cách làm việc với nó), chúng tôi đã đi từ chỗ chỉ đạo Claude tới chỗ Claude tự chỉ đạo chính nó, và chủ yếu dựa vào con người cho những quyết định phán đoán quan trọng.

### Lời cảm ơn

Bài viết bởi Lance Martin, Jake Eaton, Arvin Aminpour, Emma Webb, Bharat Mediratta và Ravi Trivedi, với định hướng biên tập và góp ý của Caitlin Love.

Xem tài liệu Messages API [tại đây](https://platform.claude.com/docs/en/build-with-claude/working-with-messages).
