---
title: "Lauren Tan, kỹ sư SpaceX: buổi học chuyên sâu về làm việc với agent"
original_title: "SpaceX Engineer, Lauren Tan (Masterclass)"
source: youtube
url: https://www.youtube.com/watch?v=kGXnNfmvhv4
channel: Get into AI
published: 2026-10-22
duration: "3:43:40"
saved: 2026-12-10
language: en
tags: [ai-agents, verification, ci, skills, grokbot, cursor]
---

# Lauren Tan, kỹ sư SpaceX: buổi học chuyên sâu về làm việc với agent

> Get into AI · 2026-10-22 · 3:43:40 · [Xem video](https://www.youtube.com/watch?v=kGXnNfmvhv4)
>
> Video ghép từ hai buổi: buổi chia sẻ của **Lauren Tan** (Cursor / SpaceX AI, làm Grokbot, tác giả bộ skill pstack) do **Colin** dẫn, và buổi phỏng vấn Lauren của **Matt**. Buổi với Colin bị phát lặp tới ba lần trong video; note này dịch mỗi nội dung một lần. Bản dịch từ phụ đề tiếng Anh tự động của YouTube.

## Tóm tắt

Lauren mở đầu bằng bài toán niềm tin: không tin agent thì phải quản lý vi mô từng agent, giống một người quản lý không tin nhân viên, và không thể chạy song song nhiều agent. Trong năm tháng ở Cursor, chị leo dần đường cong niềm tin tới mức tháng trước ship khoảng 1.000 PR và giờ để agent tự merge rồi chỉ review trên main. Chìa khóa là kiểm chứng: cho agent tự chạy ứng dụng, lấy trace, kèm một "feature map" chỉ đường tới từng tính năng. pstack được xây dần bằng cách biến mỗi kiểu thất bại của agent thành một skill, và skill được bảo trì bằng eval rồi leo đồi bằng /loop. Nửa sau nói về môi trường: chị dùng hơn 600 PR để đưa Grokbot sang kiến trúc Dune ("Next.js cho Electron, thiết kế để agent viết"), cấm useEffect, cấm comment, kiểm tra import bằng CI. Theo chị, rule, skill và bot review chỉ là lớp ràng buộc mềm; thứ giữ được codebase là lớp cứng làm CI chuyển đỏ. Mỗi lần phải nhắc một ràng buộc khi review là dấu hiệu nên biến nó thành lint rule hoặc lỗi CI.

## Ý chính

- **Kiểm chứng là kỹ năng quan trọng nhất:** nó không bảo đảm code đẹp nhưng giúp code đúng, và khép kín vòng lặp; thiếu nó thì kỹ sư thành nút thắt ([05:07](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=307s))
- **Feature map:** dạy agent đường tới mọi tính năng (luồng giao diện, phím tắt, selector cho CDP), nhờ vậy agent xử lý được cả báo lỗi chỉ có ảnh chụp màn hình kèm "???" ([09:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=595s))
- **pstack ra đời từ thất bại của agent:** mỗi kiểu thất bại quan sát được biến thành một skill ([12:57](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=777s))
- **Bảo trì skill bằng eval:** sub-agent được đặt trong thư mục đặt tên khéo để không biết mình đang bị chấm, agent giám khảo chạy mô hình khác để chống thiên vị, rồi /loop tới 10/10 ([18:03](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1083s))
- **Bắt đầu ở local để quan sát,** rồi mới lên cloud agent và tự động hóa, không nhảy cóc ([22:07](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1327s))
- **Viết lại ứng dụng cho agent:** hơn 600 PR để đưa Grokbot sang kiến trúc Dune ([26:12](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1572s))
- **Viết code trong Grokbot "rất phiền"** vì quá nhiều ràng buộc và CI, nhưng agent gánh cái phiền đó, nên designer, PM, GTM tự thêm tính năng được mà không làm chậm app ([33:20](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2000s))
- **Lớp mềm và lớp cứng:** rule, skill, BugBot, style guide là lớp mềm, agent vẫn quên; phải đầu tư vào lint, kiểm tra tĩnh, compiler, tức những thứ làm CI chuyển đỏ ([42:33](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2553s))
- **Nhắc ràng buộc khi review là dấu hiệu xấu:** hỏi ngay cách biến nó thành lint rule, lỗi CI, hoặc loại bỏ tận gốc loại vấn đề đó ([43:35](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2615s))

## Nội dung

[Bố cục video: buổi chia sẻ với Colin phát ở 00:00–52:27, phát lại ở 1:56:55–2:50:47 và một lần nữa ở 2:50:47–3:43:40; phần 52:27–1:54:23 là buổi phỏng vấn với Matt. Phụ đề tự động không ghi tên người nói; nhãn người nói do người dịch suy ra từ ngữ cảnh.]

### [00:00](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=0s) Chương 1: Làm sao tin agent đủ để cho chúng tự merge

[Đoạn giới thiệu đầu buổi chia sẻ này bị cắt khỏi chương 1; nó nằm ở đầu chương 3 ([1:54:23](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=6863s)).]

#### [00:00](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=0s) Mở đầu: muốn dùng agent nhiều thì phải tin được agent

[Đoạn trích mở đầu video, cắt từ một đoạn khác; phụ đề không cho biết ai nói.]

**Người nói chưa rõ:** Cá nhân tôi nghĩ cách dùng AI tốt nhất là coi nó như một người cùng lập trình cặp với mình (*pair programming*). Đừng coi nó là một công cụ chỉ để thay việc viết code, hay tệ hơn, để khỏi phải tự suy nghĩ. Tôi thấy có một xu hướng thế này: vì AI hấp dẫn quá nên ai cũng muốn nhét AI vào mọi chỗ, và muốn được nhìn nhận là người, gọi là gì nhỉ, nhanh nhạy với AI. Thế là ta thấy áp lực kiểu: "Mình phải tăng năng suất. Tuần này mình phải ship 100 PR", trong khi gần như không hiểu mình đang làm gì, rồi *vibe code* [viết code bằng cách mô tả ý muốn cho AI, gần như không đọc code nó sinh ra] một mạch tới doanh thu định kỳ một triệu đô một năm (*ARR*) hay đại loại thế. Nhưng một điều tôi tự thấy là: dùng AI thì đúng là tôi tiết kiệm được chút thời gian viết code, nhưng thực ra tôi lại tốn nhiều thời gian hơn để review những gì AI làm và sửa lại cho nó.

Tôi cũng đã thử cái cách nhiều người hay khuyên: thay vì prompt cho AI dựng thẳng tính năng, ta bảo nó viết một bản đặc tả (*spec*) trước, ta review bản đặc tả đó, rồi mới làm cả quy trình. Thế rồi thì kiểu như…

[Hết đoạn trích; buổi chính bắt đầu.]

**Lauren:** Được rồi, tôi đoán là mọi người đã thấy màn hình của tôi.

**Colin:** Rồi, ổn cả.

**Lauren:** Vậy hôm nay… Tôi nghĩ chủ đề lớn với tôi từ khi dùng agent để viết code, và chắc nhiều bạn ở đây cũng trải qua y như vậy, là: làm sao để tin nó? Nhất là khi bạn là kỹ sư đã viết code rất lâu năm, bạn có rất nhiều quan điểm và bài học về thế nào là làm kỹ thuật cho tử tế. Rồi khi thấy agent cứ làm theo cảm tính, đoán mò, *ảo giác* (*hallucinate*), rồi lần thứ một trăm tự tin tuyên bố là đã tìm ra "bằng chứng không thể chối cãi" (*smoking gun*), mà thật ra đó không phải vấn đề thật, thì ta mất rất nhiều niềm tin. Và khi không mấy tin agent của mình, tôi thấy ta thật sự không khai thác được hết sức của chúng.

Với tôi, chuyện này giống hệt chuyện quản lý. Giả sử tôi là quản lý kỹ thuật của một nhóm, trong nhóm có một loạt kỹ sư, mà tôi không tin họ, thì tôi sẽ rơi vào kiểu quản lý vi mô (*micromanagement*), đúng không? Tôi sẽ phải tốn rất nhiều thời gian đứng sau lưng nhân viên, kiểm tra xem họ làm có tốt không, có đẩy bug lên môi trường thật (*production*) không. Nên tôi vẽ biểu đồ này. Nó không khoa học lắm đâu, nhưng đó là cách tôi hình dung bản thân mình và hành trình dùng agent.

Nếu tua nhanh, à không, tua lại khoảng một năm trước, khi chưa ai, hay chưa nhiều người dùng agent để code, thì tôi nghĩ ta hay rơi vào chế độ dính chặt trong vòng lặp (*in the loop*) với một hoặc vài agent, và cứ liên tục phải tìm hiểu xem agent đang làm gì, rất rất sát sao. Ta xem từng output một. Ta ngồi đó gõ prompt, và thật sự không chạy song song nhiều hơn được, vì, lại nói, ta không có niềm tin đó, đúng không? Không thể nhảy lên chạy 100 agent khi ta còn chẳng tin nổi output của một agent. Trong năm tháng qua, tôi thấy mình đã thật sự leo được lên đường cong niềm tin này, và giờ tôi đã tới mức… Nói ra nghe hơi đáng sợ, nghe như tôi là một "nghệ sĩ rác" (*slop artist*) [người tuôn ra hàng loạt sản phẩm AI kém chất lượng], nhưng tôi hứa là không phải đâu: giờ tôi thật sự để agent tự động merge PR giúp tôi.

Nói ra nghe điên thật, nhưng sáng nay tôi thức dậy thì đã có khoảng 20 PR được đưa vào (*land*), và tôi chỉ review chúng trên nhánh main, tức là chúng đã vào rồi. Và chúng đều ổn. Vậy làm sao tôi tới được mức đó? Đó cơ bản là điều tôi muốn nói hôm nay.

#### [04:05](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=245s) Biểu đồ đóng góp và kỹ năng quan trọng nhất: kiểm chứng

**Lauren:** Và nhắc lại, Colin cứ thoải mái chen vào nếu có câu hỏi nhé. À đúng rồi, tất nhiên tôi phải cho xem cái biểu đồ này. [Phụ đề có một đoạn khó hiểu: "Don't do do not trust to be".] Ơ, có người vừa xin điều khiển máy tính của tôi. Chắc là tôi không cho đâu. Tôi chia sẻ biểu đồ này không phải để khoe, mà để cho thấy hành trình. Các bạn có thể thấy đường cong này gần như khớp ngược với số đóng góp mà tôi đưa vào được ở Cursor.

Tôi vào Cursor năm tháng trước. Tháng đầu tôi chẳng năng suất mấy, vì tôi còn đang học codebase, không hiểu cái quái gì đang diễn ra. Rồi khi tôi tự tin hơn vào agent của mình, tôi đã thật sự đẩy được năng suất lên. Tháng trước tôi ship một nghìn PR, một con số vô lý. Còn tháng này, mới tới ngày 12 mà tôi đã có gần 800 PR được đưa vào.

Tốc độ thì chắc chắn là cao, và tôi chắc nhiều bạn sẽ thắc mắc là trong đống code này có bao nhiêu phần thật sự tốt. Thắc mắc vậy là hoàn toàn chính đáng. Nhưng tôi nghĩ nếu thiết lập agent cho tốt thì các bạn chắc chắn cũng đạt tới mức gần như vậy. Và tôi sẽ nói cách làm. Tôi cũng tò mò trải nghiệm của Colin thế nào, nhưng với tôi, kỹ năng quan trọng nhất cần có trong hộp đồ nghề khi làm việc với agent là kiểm chứng (*verification*).

Kiểm chứng ở đây nghĩa là agent có khả năng thật sự chạy code, hoặc lấy CPU trace, heap snapshot, hoặc mở trình giả lập iOS, nói chung là ứng dụng của bạn đến tay người dùng theo cách nào thì agent cũng làm được y như thế, chạy nó thật và thật sự test, kiểm chứng rằng nó chạy được. Vì đó là thứ thật sự khép kín vòng lặp. Nó không đảm bảo agent viết code tốt, nhưng ít nhất nó giúp agent viết code đúng, và đó là một bước tiến rất lớn để ta tin được agent. Tôi có thể chia sẻ một ví dụ chúng tôi có ở Cursor. Ối. Để tôi mở cái này.

#### [06:53](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=413s) Câu chuyện Agent Window và skill điều khiển ứng dụng

**Lauren:** Để tôi phóng to lên. Để tôi bật toàn màn hình. Đây rồi. Đây là cho Agent Window của Cursor [giao diện cửa sổ dành riêng cho làm việc với agent trong Cursor]. Chuyện này khá thú vị.

Khi tôi vào Cursor năm tháng trước, đáng lẽ tôi vào một nhóm khác, nhóm cloud agent. Nhưng vì tôi có nhiều kinh nghiệm với React, mà Agent Window lại là một ứng dụng React, nên người ta nhờ tôi phụ một tay với phần Agent Window. Có điều hồi đó chưa có mấy skill để giúp tôi. Thế là tôi rơi vào cảnh: "Được rồi, Agent Window sẽ ra mắt trong khoảng một tuần nữa. Hạn chót rất gấp." Và tôi cứ ngồi đó: "Được, mình sẽ mở Chrome DevTools, lấy một trace, tự nhìn, rồi cố hiểu cái flame graph [biểu đồ ngọn lửa: biểu đồ cho thấy thời gian chạy được chia cho các hàm như thế nào] này." Mà nên nhớ, lúc đó tôi mới vào được tuần đầu. Nên tôi hoàn toàn không biết mình đang nhìn cái gì.

Ý là tôi cũng biết chút ít, nhưng codebase thì hoàn toàn mới với tôi. Và tôi nhận ra agent của tôi cũng chẳng biết gì hơn. Tôi chụp màn hình trace [Phụ đề ghi "trial download trace"; có lẽ là trace lấy từ DevTools] hoặc gửi cho nó, và nó kiểu: "Ừ, trông có vẻ như thế này." Rồi nó tự tin khẳng định: "Là do cái này." Thế là tôi đi sửa cái đó. Rồi hóa ra đó không phải nguyên nhân thật. Nên quá trình này cực kỳ chậm.

Nếu các bạn từng làm tối ưu hiệu năng, hay thậm chí chỉ là phát triển phần mềm cùng agent mà không có skill kiểm chứng, thì chính bạn là người kiểm chứng. Đúng không, bạn là nút thắt cổ chai. Bạn bảo agent làm gì đó, nó đi viết code, rồi bạn mở bản build dev trên máy mình ra và bắt đầu nói: "Ơ, nó không chạy." Rồi bạn phải copy-paste ảnh chụp màn hình, lỗi trong console hay gì đó. Rồi agent từ từ xử lý đống đó, cố hiểu, rồi sửa. Nhưng bạn thì cứ liên tục bị kẹt trong vòng lặp và làm nút thắt cổ chai.

Nên không có cách nào chạy song song được. Vậy nên control glass là một trong những skill đầu tiên tôi xây cho Cursor. Nhân tiện, Glass là tên mã nội bộ chúng tôi dùng cho Agent Window, nhưng giờ thì nó chính là Cursor luôn rồi. Còn bản thân code của skill này thì không có gì hay lắm. Agent của các bạn có thể làm ra một cái như vậy rất dễ.

Nếu bạn đang làm ứng dụng Electron, ứng dụng web, hay thậm chí ứng dụng iOS, bạn có thể dạy agent cách dùng Chrome DevTools Protocol, hoặc Apple cũng có một số tiện ích để chạy trình giả lập, lấy trace và điều khiển bằng lập trình. Cái đó rất hữu ích. Nhưng thứ tôi thật sự muốn nói là cái này. File README đâu rồi nhỉ? Skill này đi kèm một tính năng, à không phải tính năng, một file rất đặc biệt gọi là feature map [bản đồ tính năng].

#### [09:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=595s) Feature map: bản đồ chỉ đường cho agent

**Lauren:** Chuyện là thế này: tôi xây skill đó xong, giờ agent đã thật sự chạy được Agent Window, lấy trace các thứ. Nhưng nó hoàn toàn không biết Agent Window là cái gì. Kiểu có người bảo: "Thanh bên trái bị giật lag" hay gì đó. Hoặc: "Tab PR bên phải không chạy." Và agent cứ loay hoay lung tung. Nó tốn rất nhiều thời gian đi tìm code, kiểu: tính năng này nằm đâu?

Làm sao tới được nó trên giao diện? Thế là nó gần như vô dụng hoàn toàn. Tôi chạy skill trên máy, nó bật một bản build dev lên. Nhưng rồi nó cứ quay mòng mòng, tôi bảo bấm chỗ này thì nó không biết đường tới. Trải nghiệm tệ kinh khủng.

À, ai đang vẽ mũi tên lên màn hình tôi thế? Vậy, feature map này cực kỳ hữu ích, vì nó dạy agent cách tới được tất cả các tính năng bạn có. Trong pstack [Phụ đề ghi "Psec"; theo ngữ cảnh là pstack, bộ skill/plugin Lauren viết cho Cursor], plugin tôi làm, các bạn cứ tìm "pstack cursor" trên Google là thấy, có một skill tạo kiểm chứng (*create verification*) giúp bạn tự thiết lập một thứ như thế này, kể cả feature map. Nó sẽ thật sự khám phá code và dựng nên bản feature map ban đầu, cho agent biết đường tới mọi tính năng bạn có. Cái này cực kỳ mạnh, vì giờ khi có báo cáo từ người dùng gửi về, bạn có thể đối chiếu được cả những báo cáo mơ hồ, thậm chí chỉ là một ảnh chụp màn hình.

Ở Cursor chúng tôi có một kênh Slack nội bộ, rất nhiều người góp ý về Agent Window, raw bar [Phụ đề ghi "raw bar"; không rõ là tính năng nào] và đủ thứ. Mà báo cáo thường rất tệ. Chất lượng rất thấp. Rất hay gặp cảnh có người chỉ thả một ảnh chụp màn hình, rồi ghi "???", kiểu cái gì đây? Không có feature map thì agent sẽ kiểu: "Tôi chịu." Đúng không?

Nhưng có feature map như thế này thì nó có nhiều ngữ cảnh và hiểu biết hơn hẳn về cách điều hướng, cách tới từng tính năng. Ví dụ như thanh bên. Thanh bên là gì? Gồm những tính năng con nào. Từ góc nhìn người dùng thì tới đó bằng cách nào, có những phím tắt nào.

Kể cả, gọi là gì nhỉ, các phần tử DOM, hay các thuộc tính dùng để chọn phần tử qua CDP [Chrome DevTools Protocol], tất cả đều có ở đó. Nên lại nói, cái này thật sự rất mạnh đối với agent. Và pstack có kèm skill tạo kiểm chứng đó, cùng một skill duy trì kiểm chứng (*maintain verification*), để bạn giữ nó luôn cập nhật.

#### [12:57](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=777s) pstack ra đời thế nào: mỗi kiểu thất bại của agent thành một skill

**Colin:** Hay quá. Tôi cũng đang định hỏi bạn tạo ra nó thế nào. Bạn có thể chia sẻ thêm chút về quy trình đó trong bối cảnh pstack không, và có lẽ giải thích luôn pstack là gì cho những ai chưa biết?

**Lauren:** Ừ, pstack khá thú vị, vì trước hết cái tên nghe hơi ngớ ngẩn. Chữ P trong pstack là potato, "bao khoai tây" (*potato sack*). Chuyện là có một người khá nổi tiếng, Garry Tan, CEO của Y Combinator, đã làm ra một plugin tên là gstack [Phụ đề ghi "Cheestack", "Garry Stack"; theo ngữ cảnh là gstack, bộ skill của Garry Tan]. Garry Stack. Buồn cười là chúng tôi trùng họ.

Không có họ hàng gì đâu. Nhưng tôi nghĩ sẽ vui nếu trêu Garry một chút, lấy pstack làm phiên bản của tôi cho plugin của anh ấy, chỉ có điều điều chỉnh theo bộ thực hành kỹ thuật của riêng tôi. Nhưng thật lòng mà nói, tôi chưa bao giờ đặt mục tiêu xây pstack. Nó bắt đầu chỉ từ một đống skill, đúng không? Tôi bắt đầu với skill control glass đó, rồi tôi làm thêm một skill khác tên là how [Phụ đề ghi "how"; tên skill có thể bị nghe nhầm], cũng là thứ tôi rút ra nhờ quan sát agent.

Hồi đầu, khi tôi đang cố leo cái nấc thang này, tôi dính cực sát trong vòng lặp, và về cơ bản tôi bới lông tìm vết agent của mình tới mức cực đoan. Tôi kiểu bảo nó: "Tính năng này không chạy nữa. Đây là báo cáo bug. Sao nó không chạy?" Và rất hay gặp cảnh agent tự tin khẳng định: "À, chắc chắn là do cái này", đúng không? "Phải là cái này." Rồi khi tôi xem các lần gọi công cụ (*tool call*) thật sự, tôi nhận ra nó còn không hề đọc đoạn code mà tôi nghĩ là bị ảnh hưởng. Chuyện đó làm tôi cực kỳ nghi ngờ. Tới lúc đó tôi kiểu: không được, mình không thể tin agent này được nữa, nó chỉ đang ảo giác hoàn toàn.

Tôi nghĩ rất dễ để sự mất lòng tin đó cứ thế tích tụ, rồi thấy bất lực, kiểu không biết làm sao giúp agent làm tốt. Nhưng lại nói, tôi nghĩ phép so sánh với quản lý rất có ích. Hãy tưởng tượng bạn là quản lý một nhóm kỹ sư, và trong nhóm có một kỹ sư viết code rất giỏi, nhưng không có chút ngữ cảnh nghiệp vụ nào, kiểu bạn vừa tuyển họ, họ mới vào làm, được hướng dẫn cách đây năm giây. Vậy làm sao bạn dạy người đó làm việc hiệu quả? Cách làm là thông qua một skill.

Skill thì chỉ là markdown thôi, đúng không? Nhưng nó gói được rất nhiều thông tin, chỉ dẫn, và ta thật sự có thể khơi ra rất nhiều trí thông minh từ agent bằng cách… Một số người trên Twitter gọi là "kéo agent sang một không gian tiềm ẩn (*latent space*) khác" [không gian biểu diễn bên trong mô hình], đó chỉ là cách nói sang chảnh của ý này: vì LLM về cơ bản là đoán token tiếp theo, nên khi ta cho nó một loạt token chất lượng cao ngay từ đầu, nó có thể khớp mẫu ở một tầng cao hơn, thông minh hơn. Đó là một mô hình tư duy rất thú vị. Nhưng đúng vậy, tôi xây pstack rất rất từ từ, từng chút một. Bắt đầu chỉ bằng việc quan sát thật kỹ agent, xem tất cả các kiểu thất bại khác nhau mà agent gặp phải.

Và mỗi lần thấy một kiểu như vậy, tôi lại: được, mình sẽ biến cái này thành một skill. Kiểu: đừng ảo giác nữa, hãy thật sự đi tìm, đi đọc code, dùng nhiều sub-agent, và đừng đoán mò nữa.

#### [16:02](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=962s) Bảo trì skill bằng eval

**Colin:** Ừ, hợp lý. Có một câu hỏi nối tiếp, của cả tôi lẫn nhiều người trong khung chat, nên tôi đoán là có hai ý. Một là bạn bảo trì những skill này thế nào? Sản phẩm thay đổi theo thời gian.

Rõ ràng có rất nhiều người cùng ship code vào codebase. Vậy các skill này được duy trì ra sao? Và ý thứ hai: làm sao bạn biết khi nào phần kiểm chứng của mình đã đủ tốt? Tức là làm sao bạn tin được các vòng lặp kiểm chứng mình dựng, tin được output khi chúng chạy xong?

**Lauren:** Ừ, có lẽ tôi sẽ nói về… tôi nghĩ tôi có một thứ liên quan. Có lẽ tôi bắt đầu với câu đầu trước. Tôi bảo trì các skill này thế nào? Nếu các bạn chưa quen khái niệm này, eval [bài đánh giá: bộ tình huống thử để chấm xem agent/mô hình làm tốt tới đâu] về cơ bản là một cách để… Mô hình tư duy của tôi là nó giống như unit test cho agent.

Và các bạn hoàn toàn tự làm eval được. Không cần một framework đặc biệt nào. Bạn có thể tự dựng một cái, tùy mức độ khoa học và chặt chẽ bạn muốn. Màn hình tôi đỏ hết rồi.

**Colin:** À, có một cái nút nhỏ. Xin lỗi nhé.

**Lauren:** Bạn tắt chức năng vẽ đi được không? Tôi không thấy màn hình của mình nữa.

**Colin:** Ừ, xin lỗi. Mọi người đừng vẽ lên màn hình nữa nhé, thế thì tốt quá. Có một cái nút nhỏ trong…

**Lauren:** Vẽ.

**Colin:** Ừ, cái menu thả xuống nhỏ đó.

**Lauren:** Xóa kiểu gì nhỉ?

**Colin:** Ừ. Được rồi. Bạn làm được rồi. Hoàn hảo.

**Lauren:** Vậy, eval về cơ bản là cách để unit test các skill của bạn. Trong pstack, ở phần potato mode, chúng tôi có kèm một playbook, các bạn tìm tên eval playbook là thấy. Cách làm trong đó thật ra khá chặt chẽ. Nhưng về cơ bản tôi làm thế này: tôi bật lên rất nhiều sub-agent khác nhau.

Tôi cho agent điều phối (*coordinator agent*) chính của mình đề ra một thang chấm điểm (*rubric*) cho việc tôi muốn skill đó làm. Rồi nó bật các sub-agent, tạo thư mục riêng cho từng con, thư mục được đặt tên khéo để sub-agent không biết là nó đang bị đánh giá, vì agent thật ra nhận ra được điều đó, và khi nhận ra thì chúng đổi cách cư xử. Nó làm một loạt thứ kiểu vậy, về cơ bản để test xem skill tôi đang làm hay đang sửa có thật sự làm đúng như tôi nghĩ không. Và một điểm rất hay ở Cursor là chúng tôi hỗ trợ rất nhiều mô hình khác nhau.

Nên các bạn có thể chạy eval cho skill của mình trên đủ loại mô hình, và nắm được nó chạy tốt tới đâu trên cả ma trận đó, nhất là với những mô hình các bạn hay dùng. Tôi làm việc này rất nhiều. Mỗi lần sửa một skill, tôi lại chạy một lượt như thế, theo eval playbook, để chắc rằng nó thật sự dẫn tới kết quả tôi muốn.

#### [19:05](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1145s) Làm "tài xế ghế sau" và leo đồi trên eval

**Lauren:** Nhưng phải nói là bảo trì skill thật ra khá khó. Tôi nghĩ nó cần rất nhiều gu và khả năng quan sát. Bạn cần giỏi làm "tài xế ghế sau" (*backseat driver*) [người ngồi sau xe cứ chỉ tay năm ngón bảo tài xế phải lái thế nào]. Hiểu ý tôi chứ? Ví dụ nếu bạn từng lập trình cặp, ngồi xem một đồng nghiệp code, và bạn kiểu: chắc mình làm cái này tốt hơn.

Kiểu: sao không làm thế này, đúng không? Bạn hỏi đồng nghiệp rất nhiều câu, và ở đây cũng tương tự. Bạn không muốn chỉ là người đứng xem agent một cách thụ động. Bạn muốn ngồi hẳn vào ghế lái ở giai đoạn đầu, khi đang xây dựng bộ skill của riêng mình. Tất nhiên bạn có thể dùng thứ có sẵn như pstack, nhưng nếu bạn tự xây bộ skill riêng, thì tôi nghĩ mở hết các lần gọi công cụ ra, đọc code, đọc toàn bộ hành vi của agent và các khối suy nghĩ (*thinking block*) của nó là một cách rất hay để thấy nó thất bại ở đâu, đúng không?

Kiểu nó đang làm hỏng ở chỗ nào, rồi bạn đi xây một skill cho chỗ đó. Còn với kiểm chứng, làm sao tin được nó thì tôi nghĩ cũng là một vòng lặp cải tiến rất giống vậy. Tôi thật ra đã làm đúng quy trình đó để kiểm chứng chính skill kiểm chứng. Một điều thú vị về eval là ta có thể leo đồi (*hill climb*) trên nó [lặp đi lặp lại thay đổi nhỏ, giữ thay đổi nào làm điểm số tốt lên], nghĩa là eval của bạn cho ra được một điểm số, đúng không? Điểm số đó bạn có thể cho agent điều phối chấm, nhưng bạn cũng có thể dùng một agent giám khảo (*judge agent*) chạy mô hình khác để đối chiếu chéo, đảm bảo mô hình thứ nhất không bị thiên vị, đúng không?

Tức là mô hình đang chấm tất cả các sub-agent chạy bài thử. Rồi bạn có thể leo đồi. Nghĩa là bạn có thể dùng lệnh /loop trong Cursor và bảo: được rồi, cứ lặp đi lặp lại trên eval này, đúng không? Cho tới khi mọi thứ đạt 10/10 chẳng hạn. Và tôi làm gần như y hệt cách đó với skill control, nên quá trình đó thật ra gần như không cần tôi nhúng tay.

Tôi đã xây skill đó theo cách ấy, cả cái CLI trong skill đó. Và theo thời gian nó đã trở nên rất tốt. Nhưng đúng là lúc đầu chẳng suôn sẻ chút nào. Nó cần rất nhiều vòng lặp cải tiến. Và tôi nghĩ có một phép so sánh ở đây… Thật ra tôi có đưa phép so sánh này ở phần sau, trong một trang khác trên bản vẽ của tôi.

Nhưng tôi nghĩ giờ làm kỹ sư, bạn giống một người quản lý hơn, hoặc phép so sánh tôi thích là bạn giống một đầu bếp trong nhà hàng. Bạn là bếp trưởng. Bạn không còn tự nấu hết mọi món nữa. Bạn có một đội đầu bếp, đúng không? Có đầu bếp đứng bếp (*line cook*), có bếp phó (*sous chef*), có đủ các khu bếp khác nhau.

Và việc của bạn là thật sự thiết kế môi trường. Bạn phụ trách bố trí căn bếp. Bạn phụ trách giao việc cho từng người. Nên đó là một cách làm việc rất thú vị. Nhưng đúng vậy, về cơ bản đó là cách tôi xây những skill kiểm chứng này.

#### [22:07](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1327s) Bắt đầu ở máy local, rồi mới lên cloud agent

**Colin:** Cho tôi hỏi nối thêm một chút, tôi muốn thử đào sâu thêm một tầng. Giả sử chúng tôi muốn xây một eval hay một skill cho việc gì đó, và muốn nó tự tốt dần lên, điều mà tôi nghĩ bạn đang gợi ý. Bạn làm việc đó trong một work tree, kiểu tách biệt riêng ra với các sub-agent, các agent review và đủ thứ, hay là nó chạy trong một môi trường lưu trữ trên đám mây nào đó? Các bước thực tế là gì? Nếu tôi muốn làm việc này, dựng một hệ thống kiểm chứng cho thứ gì đó, thì tôi sẽ làm gì, hay bắt đầu từ đâu?

**Lauren:** Tôi nghĩ chỗ tốt nhất để bắt đầu là ở máy local, vì ta quan sát được. Bạn chắc chắn quan sát được agent đang làm gì. Nếu đang xây một skill kiểm chứng cho chính mình, tôi chắc chắn sẽ bắt đầu ở local, cứ để agent bật ứng dụng lên, dù là CLI, ứng dụng desktop hay gì đi nữa. Như thế bạn thật sự quan sát được, đúng không? Bạn thấy agent tương tác với ứng dụng thế nào.

Bạn thấy nó gọi các API khác nhau cho phép nó tương tác với ứng dụng ra sao. Nhưng cá nhân tôi thì về cơ bản đã dồn hết, gần như dồn hết vào cloud agent, vì chúng cực kỳ mạnh. Và thứ thật sự mạnh ở Cursor chính là cloud agent. Chỉ cần bỏ chút thời gian thiết lập môi trường, thì những skill điều khiển, những skill kiểm chứng này sẽ trả lãi rất lớn. Vì nó không chỉ giúp riêng bạn, một kỹ sư, giỏi hơn, mà thật ra nâng tầm cả nhóm.

Thậm chí cả công ty, vì bạn có thể bắt đầu nghĩ tới cloud agent, nghĩ tới các automation tự làm việc. Lát nữa tôi sẽ nói kỹ hơn, nhưng giờ tôi nói luôn một chút. Ví dụ, tôi hay nói nhiều về con agent chúng tôi có, tên là Benny, đúng không? Nó nhận tất cả báo cáo bug chúng tôi nhận được, rồi tự động chạy trên đám mây, mở một máy desktop trên đám mây. Nó chạy Cursor trên máy tính riêng của nó, và dùng chính những skill điều khiển đó để tương tác với ứng dụng và cố tái hiện bug, hay báo cáo của người dùng, đúng không?

Cái này cực kỳ mạnh, vì ngay lập tức tôi có được rất nhiều thông tin một cách tự động. Như ví dụ ở đây, các bạn thấy Benny đã thật sự tái hiện được bug, nhưng bug đó đã được sửa trên main rồi. Vậy là nó xác nhận chúng tôi đã sửa vấn đề này, và tôi chỉ cần phát hành một bản build Cursor mới. Đó là một lượng thông tin rất lớn mà tôi không phải tự đi ngồi với một agent, mất cả tiếng đồng hồ để tìm hiểu xem cái này sửa rồi hay chưa. Nên bạn lấy lại được rất nhiều thời gian.

Mà cả nhóm tôi đều được hưởng lợi từ việc này. Cả công ty được hưởng lợi. Nên tôi chắc chắn nghĩ rằng dùng cloud agent là cực kỳ mạnh. Nhưng đúng vậy, đó là một hành trình. Bạn phải tin nó trước đã, đúng không?

Rồi mới tới được mức này. Và điều đó quay lại điều tôi nói ở đây: rất khó, gần như là không thể, và tôi chắc chắn khuyên các bạn đừng cố nhảy cóc. Kiểu nếu bạn vẫn còn ở vùng này, bạn đừng nhảy lên kiểu "giờ mình sẽ bật hàng trăm, hàng nghìn cloud agent", vì bạn sẽ chỉ phí rất nhiều token. Và nó sẽ cực kỳ tốn kém.

**Colin:** Ừ, vậy để tóm lại tới giờ. Về cơ bản, nếu muốn đi đúng hành trình bạn đã đi, thì cứ bắt đầu từ kiểm chứng: xây vài skill và vài cách để xác định rằng agent ít nhất đang tạo ra code đúng. Còn như bạn nói, code đó có tốt hay không có lẽ là câu hỏi riêng, nhưng về mặt kỹ thuật thì nó đang giải quyết vấn đề, dựa vào việc nhìn stack trace, nhìn hành vi thật trong ứng dụng, vân vân. Rồi khi đã tin nó ở local, ta mới bắt đầu nghĩ tới việc mở rộng lên đám mây và chạy thêm nhiều agent tự nhặt tín hiệu, đúng không?

#### [26:12](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1572s) Niềm tin, và chuyện có nên viết lại ứng dụng

**Colin:** Tức là, dù đó là một báo cáo bug gửi tới hay gì đi nữa, chúng có thể tự đi nhận việc, giải quyết vấn đề rồi trả lại cho chúng ta một PR. Và có lẽ bước cuối cùng là tự động merge các PR, cũng là chỗ bạn đang đứng.

**Lauren:** Ai cũng đang ở chỗ đó cả.

**Colin:** Rồi sau đó review chúng trên main. Như vậy là đúng chứ?

**Lauren:** Đúng vậy. Tôi nghĩ đó chính là lý do tôi vẽ đường cong này, đúng không? Vì về cơ bản nó mô tả hành trình của tôi: lúc mới bắt đầu, tôi chỉ dùng nổi vài agent và tôi quan sát từng thứ một. Tôi nghĩ thật sự không có đường tắt nào để đi từ chỗ này tới chỗ kia, vì chuyện này thật ra là về mức độ tin tưởng của riêng mỗi người vào agent, đúng không? Tất nhiên, là kỹ sư thì ai cũng không muốn cứ thế tống code lên production. Vậy làm sao để thật sự xây được niềm tin đó? Tôi đoán là nó cần rất nhiều gu và phán đoán (*judgment*). Nhưng tôi nghĩ những plugin như pstack [Phụ đề ghi "PII stack"; theo ngữ cảnh là pstack, bộ skill do Lauren viết] chắc chắn giúp các bạn bắt nhịp nhanh hơn nhiều. Nên tôi đoán là nếu các bạn tin tôi và tin pstack, thì suy rộng ra các bạn có thể tin agent của mình.

Nhưng nếu các bạn không tin tôi, mà tôi thì chắc chắn không khuyến khích ai tin tôi một cách mù quáng, thì hãy tự xây bộ skill của riêng mình. Tất nhiên các bạn có thể xem pstack rồi fork nó, biến nó thành của mình, cải thiện các skill. Tôi rất khuyến khích chuyện đó. Nhưng với tôi, mọi thứ cứ quay về niềm tin. Mỗi người chúng ta trong buổi chat này có một chuẩn mực kỹ thuật khác nhau. Và với codebase của mỗi người thì những thứ quan trọng cũng khác nhau. Khi các bạn viết được tất cả những điều đó thành skill và kiểm chứng (*verify*) được rằng agent thật sự làm theo, đó là lúc các bạn thật sự leo được lên đường cong này và bắt đầu tự động hóa mọi thứ. Còn một phần nữa tôi muốn nói tới. Nếu có…

**Colin:** Vâng, bạn cứ nói đi. Tôi sẽ nghĩ thêm câu hỏi trong lúc nghe.

**Lauren:** Ừ, tôi nghĩ còn một phần thứ ba mà tôi chưa nói tới, khá thú vị, đó là tái cấu trúc (*refactoring*) và viết lại. Theo tôi, một trong những chủ đề gây tranh cãi nhất trong ngành là có nên viết lại ứng dụng của mình hay không. Vì tôi nghĩ kỹ sư rất dễ mắc chuyện này, nhất là khi mới vào một công ty: bước vào, nhìn codebase và kiểu, "Trời ơi, cái này là… Ai viết code này vậy? Tệ quá. Tôi muốn viết lại hết." Đó là một thôi thúc rất phổ biến, và tôi nghĩ trước khi có agent, mà có lẽ cả bây giờ nữa, người ta chắc chắn sẽ can các bạn đừng viết lại. Nhưng thật ra tôi ở đây để nói vì sao các bạn có thể nên cân nhắc chuyện đó.

Vì tôi nghĩ nó còn tùy. Các ứng dụng brownfield [ứng dụng đã có sẵn, đang chạy, mang theo code cũ] thật ra đang ở vị thế khá tốt, nhất là nếu chúng vốn đã được dựng tốt. Gần đây tôi có nói chuyện với vài người, và tôi chỉ quan sát thôi, tôi nhận ra một điểm tương đồng: rất nhiều vấn đề của các công ty công nghệ lớn giờ đã thành vấn đề của tất cả mọi người. Vấn đề của công ty công nghệ lớn là thế này: hồi tôi làm ở Meta, chúng tôi có một monorepo khổng lồ. Chúng tôi có, tôi không biết nữa, hàng chục nghìn kỹ sư cứ thế gõ phím lạch cạch và ship code. Ở Meta có rất nhiều kỹ sư thực sự giỏi, nhưng phải nói là các bạn sẽ ngạc nhiên vì chất lượng code thật ra không tốt lắm đâu. [Cười] Nên tôi hay đùa rằng trước khi có AI slop [rác do AI tạo ra hàng loạt], chúng ta đã có human slop [rác do con người làm ra].

Tôi nghĩ rất nhiều hạ tầng của big tech, như của Meta hay Google, những công ty công nghệ thật sự lớn, thật ra được thiết kế cho đúng chuyện đó: nói ra thì nghe tệ lắm, nhưng các bạn đang phục vụ người kỹ sư yếu nhất trong đội, đúng không? Các bạn xây framework, xây quy ước, xây lan can bảo vệ (*guardrails*), giới hạn quyền truy cập để thực tập sinh không xóa sạch database production. Nếu các bạn đã có hạ tầng ở mức đó rồi, tôi nghĩ agent của các bạn thật ra đã có thể làm việc rất ổn. Đúng không? Vì lan can bảo vệ đã có sẵn để agent không gây loạn, hay ít ra không gây quá nhiều loạn trong codebase. Và lúc nào các bạn cũng có thể thêm lan can nữa.

Nhưng theo tôi, các ứng dụng greenfield [ứng dụng làm mới hoàn toàn từ đầu], nhất là những ứng dụng mới tinh, là rủi ro lớn nhất. Và cũng là cơ hội lớn nhất. Vì nếu các bạn vibe code một dự án, một prototype, như chúng tôi đã làm với Grokbot — Grokbot được dựng lên rất, rất, rất nhanh. Nếu các bạn chưa nghe về Grokbot thì đó là ứng dụng mới chúng tôi vừa ra mắt hôm qua. Nó rất hay. Nó cho phép tạo ra từng agent riêng, mỗi agent có danh tính riêng, và các bạn có thể điều phối chúng. Hay lắm, nhất định hãy thử. Nhưng đó là một ứng dụng greenfield đúng nghĩa, như hầu hết các prototype. Tức là nó được vibe code rất nhanh. Con người hoàn toàn không đọc code.

#### [31:16](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1876s) Kiến trúc tự phát, kích thước PR và CI của Grokbot

**Lauren:** Gần đây tôi có một tweet nói về kiến trúc tự phát (*organic architecture*). Để tôi tìm thử xem. Nhưng ý là thế này: khi có một ứng dụng vibe code hoàn toàn, về cơ bản các bạn chẳng có lan can bảo vệ nào cả. Nên khi giao việc cho agent, chúng sẽ giải quyết bằng bất cứ cách nào tiện nhất. Và lâu dần, các bạn rơi vào cảnh codebase cứ thế vượt khỏi tầm kiểm soát, vì các bạn không hiểu nó. Agent thì hiểu nó, tôi đoán là theo một cách nào đó, nhưng thứ chúng xây ra được tối ưu cho đường tắt. Và các bạn sẽ khổ, sẽ gặp rất nhiều vấn đề với ứng dụng đó.

Nên tôi nghĩ bắt đầu codebase với những ràng buộc thật chặt là rất cần thiết. Vì khi có một codebase mà các bạn tin được, đúng không? Khi có những lan can bảo vệ thật sự giúp agent viết code tốt, các bạn mới tới được đoạn này của đường cong, chỗ mà như tôi đã kể, hôm nay tôi thức dậy và thấy khoảng 20 PR đã được agent của tôi merge. Đó là vì tôi đã đầu tư rất, rất nhiều thời gian, hôm qua tôi tính ra là hơn 600 PR, để tái cấu trúc toàn bộ Grokbot sang kiến trúc mới mà tôi đang xây. Và đúng vậy, tôi đã tới mức không thật sự nhìn code nữa. Tôi thật sự không nhìn code nữa. Tôi nói vậy không phải để bán token cho các bạn đâu, mà vì phải bỏ rất nhiều công sức mới tới được mức đó. Tôi đã tiêu rất nhiều token để đưa codebase tới chỗ tôi không còn phải nhìn vào nó.

Nhưng tôi rất hào hứng vì tiềm năng của nó: nó không chỉ có lợi cho tôi. Nó có lợi cho tất cả những ai đóng góp vào Grokbot. Nó còn giúp designer, product manager, thậm chí cả người làm GTM [go-to-market: bộ phận đưa sản phẩm ra thị trường, như sales và marketing] tự thêm tính năng vào Grokbot. Và tôi không phải lo, không phải giật mình thức dậy giữa đêm mà lo kiểu "ôi, ai đó vừa merge một perf regression". Đúng không? Tôi có cả tấn ràng buộc và CI; thật ra viết code trong Grokbot rất phiền, nhưng agent gánh hết cái phiền đó. Tôi sẵn lòng nói cụ thể đó là những gì.

**Colin:** Vâng, tôi nghĩ có một câu hỏi…

**Lauren:** Ừ.

**Colin:** …trước khi đi vào phần này, là về chuyện CI của bạn trông như thế nào, có thể là vài ràng buộc trong đó, và cả kích thước PR trung bình. Lúc nãy tôi thấy có một câu hỏi về chuyện đó. Chỉ để mọi người có cái nhìn sơ qua thôi. Không cần là trung bình theo đúng nghĩa toán học, chỉ là nhìn chung PR lớn cỡ nào, có phải chỉ vài dòng code hay sao.

**Lauren:** Tôi nghĩ còn tùy. Để tôi… Tôi đang cố làm sao cho không bị…

**Colin:** Bạn không cần chia sẻ con số thật đâu, như con số trung bình thật ấy, chỉ cần…

**Lauren:** Tôi nghĩ thế này thì được.

**Colin:** …một mốc tham chiếu.

**Lauren:** Nhưng chúng tôi có… Được rồi. Cái này không thú vị lắm, nhưng có một chuyện vui là phần virtualization [ảo hóa danh sách: chỉ vẽ những phần tử đang hiện trên màn hình để giao diện mượt] trong Grokbot và trong Cursor thật ra chạy bằng pretext, một thư viện kiểu mới mà ai đó đã viết, rất thú vị. Các bạn nên xem thử. Nhưng cái đó không quan trọng lắm. Về kích thước PR trung bình, thật ra tôi không biết. Tôi không biết có nên bấm vào mấy cái này không. Chắc là được, nhưng tôi sẽ nói là chúng dao động từ vài trăm dòng hay 50 dòng tới cả nghìn dòng, tùy việc nó làm. Như ở đây tôi đang xóa một loạt file, nên tôi biết trước là sẽ vậy. Nó chủ yếu là xóa. Nhưng đúng là mỗi cái một khác. Không có kiểu…

**Colin:** Ừ, không có giới hạn cứng nào, hay kiểu tất cả đều là PR 50 dòng.

**Lauren:** Chắc chắn không có giới hạn cứng, nhưng tôi có khuyến khích agent chia công việc ra thành nhiều PR. Tôi làm vậy chủ yếu vì tôi thích ý tưởng… có lẽ giờ làm vậy khó hơn nhiều, trong thế giới của agent khi có quá nhiều commit. Nhưng tôi thích ý tưởng rằng lịch sử Git là một nguồn ngữ cảnh rất phong phú. Tôi thích mỗi PR mô tả một cách nguyên tử xem mẩu việc nhỏ đó làm gì. Như vậy cũng dễ revert thay đổi hơn, và dễ tìm ra kiểu "à, tôi ship một bug và nó nằm ở đây", đúng không? Chứ không phải nằm trong một PR 40.000 dòng mà có trời mới biết cái gì đã lọt vào trong đó. Nhưng tôi không đặt giới hạn cứng cho kích thước PR.

**Colin:** Hay đấy. Thêm một câu hỏi nhanh về CI. Một lần nữa, bạn không cần chia sẻ màn hình xem CI của bạn làm gì, chỉ cần mô tả chung là CI trông thế nào, hay nó chặt tới mức nào?

**Lauren:** Ừ, cụ thể với Grokbot thì Dune [cũng là tên một tiểu thuyết khoa học viễn tưởng nổi tiếng] là cái tên mã hơi tinh nghịch cho kiến trúc mà chúng tôi xây cho Grokbot. CI trông khá là phiền, vì có kiểm tra cho mọi thứ.

#### [36:26](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2186s) Cấm useEffect, cấm comment và các lớp ràng buộc trong codebase

**Lauren:** Chẳng hạn, nếu các bạn từng viết React thì biết một trong những cái bẫy tự bắn vào chân (*footgun*) lớn nhất của React là useEffect. Nên trong Dune và trong Grokbot [Phụ đề ghi "Graph Bot"; theo ngữ cảnh là Grokbot], chúng tôi cấm useEffect. Dune là một hệ thống mà… về mô hình tư duy, các bạn có thể hình dung Dune như Next.js cho ứng dụng Electron, và nó được thiết kế để agent viết. Nó được làm riêng cho những ứng dụng lấy agent làm trọng tâm của chúng tôi. Nên các kiểm tra CI rất đặc thù cho chuyện đó, kiểu như đừng dùng useEffect. Nó bị cấm, nên CI sẽ fail và la cho một trận.

Có vài cái thú vị hơn mà mọi người có thể nhướng mày, ví dụ tôi cấm luôn cả comment trong code. Khá là thú vị. Nhưng tôi để ý thấy 99% trường hợp agent viết comment mô tả một chuyện gì đó trong quá khứ, thật ra chẳng liên quan gì tới code. Ví dụ nó hay ghi kiểu "à, Lauren bảo không bao giờ được làm thế này" [Phụ đề ghi "Lawrence"; theo ngữ cảnh là Lauren], và giờ câu đó nằm trong comment, còn tôi thì kiểu, cái gì vậy? Sao lại… Tôi đâu có nói đó là một luật lâu dài, áp dụng toàn cục. Ý tôi chỉ là PR này dở quá, sửa phần đó đi. Đáng ngạc nhiên là agent không hiểu chuyện này lắm. Hoặc chúng suy diễn quá nhiều và làm mọi thứ theo những cách rất ngớ ngẩn. Nên đúng vậy, chúng tôi cấm hết. Bất cứ thứ gì các bạn nghĩ ra được mà agent làm dở, chúng tôi đều cấm.

Một ví dụ mà chúng tôi thật sự khổ sở nhiều là trong agents window. Nếu các bạn từng dùng agents window, chắc chắn các bạn đã gặp vấn đề hiệu năng, và chúng tôi liên tục cố sửa. Nhưng đó là một cuộc chiến không hồi kết, vì có quá nhiều pull request được merge. Bất kỳ cái nào trong số đó cũng có thể làm tụt hiệu năng, độ ổn định hay độ tin cậy. Agents window chưa có kiến trúc này. Tôi định mang bài học này về đó và tái cấu trúc mọi thứ ở đó. Nhưng hiện giờ nó cứ bị tụt rất thường xuyên. Một ví dụ là chúng tôi tách biệt giữa các process rất kém. Trên Electron, các bạn có renderer thread để vẽ giao diện, nhưng cũng có main thread để chạy những code khác không cần chặn renderer. Nhưng chúng tôi tách hai thứ đó rất tệ. Nên nhiều khi cứ vô tình có code bị kéo sang chạy trên renderer thread. Thế là đột nhiên các bạn phải giành tài nguyên với renderer, mà renderer thì có một… Nếu muốn 60 FPS, mỗi khung hình được vẽ ra phải xong trong 16 mili giây. Hạn chót cho mỗi khung hình rất, rất ngắn, nếu các bạn muốn sản phẩm thật mượt. Và khi các bạn vô tình kéo vào những thứ tính toán rất nặng hay có nhiều IO, là bị jank [giao diện giật, khựng] rất nhiều. FPS tụt mạnh. Bắt đầu mất khung hình. Có những long task [tác vụ chiếm luồng chính quá lâu] chạy quá 16 mili giây, và trải nghiệm trở nên giật cục.

Nên tất cả những pattern mà chúng tôi học được khi xây ứng dụng Electron, chúng tôi đã đưa hết vào framework này và chúng trở thành lỗi cứng. Trong Grokbot, chúng tôi có hẳn thư mục tên là Electron main, Electron renderer, và chúng tôi có, tôi đoán gọi là CI kiểm tra import, nơi chúng tôi thật sự kiểm tra đồ thị phụ thuộc để chắc chắn không ai vô tình import code từ thư mục này sang thư mục kia. Cái đó được CI ép buộc. Cùng với BugBot [Phụ đề ghi "Bog Bot"; theo ngữ cảnh là BugBot], công cụ review code của Cursor chạy trên CI. Trong AGENTS.md [Phụ đề ghi "agent MD"; theo ngữ cảnh là AGENTS.md] của chúng tôi thì nó có ở khắp nơi.

Tôi có cái này ở đây, nói về việc theo tôi có nhiều lớp để xây một codebase tốt. Rõ ràng codebase là một lớp: nếu có một kiến trúc cực kỳ chặt như thế này, cách xây tính năng rất theo quy ước, thì đó là mức ép buộc mạnh nhất, vì agent cực thích sao chép pattern có sẵn. Một ví dụ trong Grokbot là chúng tôi có những khái niệm gọi là feature, rồi entry point, rồi transcript card, tức là các thẻ mà các bạn thấy trong khung chat. Tôi đoán chúng là các danh từ trong framework, và có một cách rất theo quy ước để tạo ra chúng. Ví dụ, một feature nằm gọn trong một thư mục duy nhất. Toàn bộ code góp phần tạo nên feature đó sống trong một thư mục. Tất cả nằm chung một chỗ. Như vậy rất dễ, agent không phải grep lung tung để tìm xem mọi thứ nằm ở đâu. Nó chỉ cần nhìn feature và kiểu, "À, được rồi, tôi đang làm feature onboarding trong Grokbot. Tôi sẽ chỉ làm trong thư mục này." Và 80% công việc gần như gói gọn ở đó.

Nhưng một lần nữa, nó được thiết kế cho agent ngốc nhất, kiểu không cần phải suy nghĩ, đúng không? Một trong những nguyên tắc then chốt của tôi cho framework này là đường ngắn nhất là đường tốt nhất. Vì cái đó khớp đúng với cách agent thích viết code: thật ra chúng thích đi tắt. Chúng sẽ tìm cách nhanh nhất để giải quyết vấn đề. Vậy sao không biến cách đó thành cách tốt nhất để giải quyết vấn đề? Tôi có lẽ sẽ không đi vào hết các chi tiết cụ thể. Framework này thật ra là một tập hợp ý tưởng và nguyên tắc hơn là thứ chúng tôi sẽ open source. Nếu muốn, các bạn có thể chụp màn hình cái này rồi bảo agent của mình xây thứ gì đó tương tự cho các bạn.

Nhưng tất cả là về các lớp. Codebase là một phần, với feature, với thư mục, với việc chặn những import không được phép. Rồi tất cả được ép buộc bằng cái đó và bằng phân tích tĩnh. Tức là có kiểm tra CI. Chúng tôi có rất nhiều lint cho những pattern xấu mà chúng tôi quan sát được. Có chẩn đoán của compiler. Rồi có cả rule trong BugBot, mà tôi nghĩ các lớp ba, bốn, năm thì mềm hơn. Còn hai lớp này thật sự làm CI chuyển đỏ, đúng không? Nghĩa là có một ràng buộc cứng khiến agent không thể cứ thế viết code tồi. Còn với rule, skill và BugBot, agent vẫn có thể quên. Hoặc chúng có thể không áp dụng một cách nhất quán. Nên tôi thích xếp lớp chúng, nhưng tôi không thích dựa vào chúng như nguồn ép buộc duy nhất, vì chúng rất, rất mềm, đúng không? Nếu các bạn chỉ có rule, BugBot, skill và một style guide cho code, thì chỉ là chuyện sớm muộn trước khi codebase của các bạn trông như một bãi rác. Xin lỗi phải nói vậy, nhưng tôi thật sự khuyên các bạn đầu tư vào những thứ có thể ép buộc cứng.

Và đó là lý do có lẽ lựa chọn tech stack cũng rất quan trọng. Ví dụ, tôi nghĩ Rust đang kiểu nổi trở lại rất mạnh, vì compiler của nó rất chặt, đúng không? Compiler ép buộc rất nhiều thứ. Có borrow checker [bộ kiểm tra quyền sở hữu và mượn bộ nhớ của Rust] mà các bạn phải chiều theo. Và miễn là các bạn bảo đảm agent không viết khối code unsafe [khối code Rust tắt bớt các kiểm tra an toàn bộ nhớ], thì ít nhiều có thể khá yên tâm rằng nếu code compile được thì có lẽ nó chạy được và nó tốt. Các bạn sẽ thấy nó cho mức niềm tin và sự tự tin đến độ các bạn, là kỹ sư con người, không còn cần tự đi kiểm tra nữa. Các bạn dựa vào code và phân tích tĩnh để mọi chuyện trơn tru hơn nhiều.

Và tôi đoán chỗ tệ nhất để mắc kẹt là vùng code review, nơi các bạn ép buộc mọi ràng buộc, mọi bất biến (*invariant*) trong codebase bằng cách đúng nghĩa đen là một con người đọc code và nói "này, không được làm thế này", đúng không? Mỗi lần phải làm vậy, các bạn nên coi đó là một code smell, một anti-pattern, và tự hỏi: thay vì tôi ngồi trên PR, làm sao biến cái này thành một luật cứng, đúng không? Làm sao biến nó thành một lint rule? Làm sao biến nó thành một lỗi CI, hay thậm chí làm sao loại bỏ tận gốc cả loại vấn đề này? Tôi có thể kể về một đợt migration khác mà tôi đã làm, nhưng có lẽ tôi dừng ở đây.

#### [44:35](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2675s) Hỏi đáp: chi phí token, ROI và đội sản phẩm theo kịp thế nào

**Colin:** Được. Nói thật, tôi thấy mình đang đúng ở chỗ bạn vừa mô tả, tức là tôi chưa có tất cả những luật này. Nên sau buổi này tôi có vài việc phải làm để mở rộng được số agent. Tôi chắc chắn đang ở giai đoạn chạy vài agent song song trên máy, kiểu hai tới ba cái, và tôi chắc hầu hết mọi người ở đây cũng vậy. Tôi biết chúng ta còn vài phút. Lauren, bạn còn muốn nhấn mạnh điều gì không? Có rất nhiều câu hỏi nên tôi có thể lấy thêm, nhưng tôi muốn dành cho bạn vài phút nếu bạn còn muốn nói gì.

**Lauren:** Tôi nghĩ tôi luyên thuyên khá nhiều rồi, nên có lẽ cứ hỏi đáp thôi.

**Colin:** Được. Một câu hỏi xuất hiện vài lần là về lượng token sử dụng. Câu hỏi là: những gì bạn mô tả có thực tế với những người dùng token ở mức bình thường không, những người rõ ràng là không có token vô hạn để dùng?

**Lauren:** Tôi nghĩ đó là một ý rất hay. Tất nhiên tôi làm ở một AI lab, nơi chúng tôi có token vô hạn, nên tôi chắc chắn không thể nói rằng ai cũng nên làm đúng y như cách tôi đã làm. Tôi nghĩ có thể tới được mức này mà không cháy túi. Nhưng nếu các bạn là một lãnh đạo kỹ thuật, hay đang dẫn dắt một startup, tôi nghĩ sẽ có câu hỏi về ROI. Đúng là giai đoạn đầu các bạn tiêu rất nhiều tiền cho token. Tái cấu trúc một codebase sẽ tốn rất nhiều token. Thêm tất cả những thứ này cũng sẽ tốn kha khá token. Nhưng nếu chúng ta đang tiến tới một thế giới nơi agent viết toàn bộ code, và các bạn muốn bộ máy thật gọn, đúng không? Các bạn không muốn phải tuyển… không muốn trở thành Meta, đúng không? Ý tôi là không muốn thành một tổ chức kỹ thuật 10.000 người, vì, ừ thì đó cũng là một vấn đề đáng mơ ước, nhưng cũng có quá nhiều chi phí vận hành. Nào là lên kế hoạch… cá nhân tôi thì không… nó không vui lắm.

Nhưng tôi nghĩ các bạn muốn giữ cho mình thật nhanh nhẹn, đúng không? Agent là để cho phép các bạn làm những việc trước đây không làm được. Với tôi, đó thật sự là giá trị của agent. Không phải cứ ném token vào từng việc lặt vặt. Với tôi, điều trước đây tôi không làm được là tự mình áp đặt mức ràng buộc này lên một codebase. Đúng không? Tôi chỉ là một người. Tôi sẽ mất nhiều năm để xây framework này, làm toàn bộ việc tái cấu trúc, tự test mọi thứ và kiểm chứng… tưởng tượng nếu chỉ có mình tôi, đúng không? Ở thời trước agent mà tự tôi chạy hết thì sẽ mất rất lâu, đúng không? Mà lương tôi thì khá cao, đúng không? Nên câu hỏi mà một lãnh đạo kỹ thuật có thể đặt ra là có một sự đánh đổi: tuyển người để làm chuyện này, hay tiêu token để dựng một codebase sao cho ngay cả agent ngây ngô nhất, đúng không, agent ngốc nhất, cũng làm tốt được. Và khi thật sự tới được mức này, ngay cả những agent không phải cỡ Fable [tên một mô hình AI cỡ lớn] cũng viết code xuất sắc.

Với cá nhân tôi, nó cũng đem lại lợi ích lớn, khi nó không chỉ giúp bản thân tôi mà như tôi đã nói, giúp cả PM, designer, những kỹ sư không quen với Grokbot đóng góp theo cách bền vững. Nên tôi nghĩ chắc chắn đây là một sự đánh đổi. Chẳng có gì miễn phí cả. Và token thì khá đắt. Nhưng mà, không biết bao nhiêu bạn đã thấy, hôm nay chúng tôi vừa công bố Grok 4.6. Rất hào hứng. Cuối cùng cũng ra. Grok 4.6 sẽ là một… Nó rất, rất thông minh. Nó rất tốt trên các benchmark. Và token thì… hy vọng tôi không nói sai, nhưng tôi tin là giá mỗi token bằng với 4.5. Nên thật ra các bạn được thông minh hơn với cùng chi phí. Tôi nghĩ đây là thứ mà Cursor và SpaceX AI thật sự cố tối ưu, kiểu đường biên Pareto [tập những lựa chọn mà không thể cải thiện mặt này nếu không hy sinh mặt kia] giữa chi phí và độ thông minh. Chúng tôi không nhất thiết muốn xây mô hình lớn nhất từ trước tới nay, vì chạy nó cực kỳ đắt. Điều quan trọng là tìm ra điểm ngọt, đúng không? Không cần một mô hình khổng lồ, chỉ cần nó rất thông minh, đúng không? Và chi phí inference không quá đắt.

Nhưng để chốt lại, tôi nghĩ nếu các bạn tự phân tích, tôi cảm thấy kết quả sẽ khá tích cực: ROI từ việc đầu tư vào những thứ như thế này giúp không chỉ bản thân các bạn mà cả đội làm việc năng suất hơn rất nhiều, đúng không? Tưởng tượng nếu các bạn có cả một đội quân kỹ sư như tôi, ngày nào cũng ship rất nhiều cải tiến và sửa bug, đúng không? Như vậy là khá đáng hào hứng đấy.

**Colin:** Hay đấy. Một câu hỏi cuối trước khi kết thúc. Câu này dành cho những người làm sản phẩm trong buổi gọi. Giả sử chúng ta có một đội quân kỹ sư ship như Lauren. Tôi tò mò là đội sản phẩm hay các bộ phận khác trong công ty theo kịp thế nào, khi các bạn ship nhanh như vậy thì họ dùng AI nhiều hơn để làm việc ra sao? Trong phạm vi bạn nói được thôi. Rõ ràng bạn không ở vai trò đó, nhưng tôi tò mò nó vận hành thế nào.

**Lauren:** Tôi nghĩ đây là chỗ Grokbot thật sự cực kỳ mạnh. Trước khi có Grokbot, tất nhiên Cursor chỉ có Cursor, tức là chúng tôi chỉ có agents window, có CLI, có IDE. Và đó thật sự là những công cụ cho người dùng chuyên sâu, đúng không? Chúng được thiết kế cho developer nên rất lấy developer làm trung tâm. Các bạn có thể làm công việc tri thức (*knowledge work*) [việc văn phòng xử lý thông tin như viết, phân tích, lập kế hoạch] trong đó, nhưng giao diện không thật sự tối ưu cho việc đó. Nên thật ra chúng tôi chưa có… tôi nghĩ nhiều người, như GTM, sản phẩm, có thể đã dùng Cursor để làm việc, nhưng chắc chắn đó không phải trải nghiệm dễ chịu với họ.

Tôi nghĩ giờ với Grokbot, theo tôi Grokbot về cơ bản là khoảnh khắc Cursor dành cho những người không làm trong ngành công nghệ. Nó là một cách rất, rất dễ tiếp cận để dùng agent trong một giao diện rất thoải mái, rất quen thuộc. Nó trông giống iMessage. Và nó cũng rất vui, các bạn có thể đặt cho agent một cái tên vui. Các bạn có thể điều phối theo cách rất tự nhiên, mỗi agent giống như một người, và giờ các bạn có một đội agent làm việc; ví dụ mỗi agent phụ trách một tài khoản khách hàng mà các bạn quản lý. Hoặc nếu là PM, các bạn có thể có một agent tóm tắt toàn bộ việc Lauren đã làm tối qua, và thế là các bạn biết tôi đã làm gì, đúng không? Nên tôi nghĩ các PM của chúng tôi tận dụng chuyện đó rất nhiều.

Và họ cũng ship code nữa. Nhiều khi họ chỉ nói "à, có bug này, tôi sửa rồi, bạn xem giúp được không?" Rồi tôi vào review và thật ra nó hoàn hảo luôn. Tôi kiểu "Ok, stamp [đóng dấu: bấm approve PR]." Nên tôi nghĩ điều đó cho thấy kiến trúc Dune đang trụ vững, đúng không? Tất cả những ràng buộc thật sự chặt cho phép những người không phải chuyên gia kỹ thuật đóng góp ở mức cao. Ý tôi là tôi cảm thấy mình đã thấy nó đem lại kết quả rõ rệt, khi designer và PM có thể ship tính năng trực tiếp. Và chuyện đó làm đội Grokbot cực kỳ nhanh, đúng không? Chúng tôi ship được rất nhanh. Và chúng tôi còn nhiều kế hoạch lắm, nên tôi rất hào hứng được ship thêm nhiều thứ nữa.

### [52:27](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=3147s) Chương 2: Mở rộng từ một agent lên cả một đội

[Chương này là buổi phỏng vấn Lauren của Matt, trùng với video "Lauren Tan Reveals How 30+ AI Agents Ship PRs While You Sleep" đã dịch đầy đủ ở note [Lauren Tan: hơn 30 AI agent tự ship PR trong lúc bạn ngủ](2026-12-10-lauren-tan-ai-agents-ship-prs.md). Không dịch lại ở đây.]

### [1:54:23](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=6863s) Chương 3: Luật CI để kiểm soát thứ gì được merge

[Chương này là buổi chia sẻ với Colin ở chương 1, phát lại từ đầu, có thêm đoạn giới thiệu bị cắt ở chương 1. Dưới đây chỉ dịch đoạn giới thiệu đó.]

#### [1:54:23](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=6863s) Lauren giới thiệu bản thân

[Đoạn đầu bị cắt trong video. Phụ đề không ghi người nói; trong phần này Lauren có gọi tên người dẫn là "Colin", nên lời người dẫn được ghi là **Colin:**.]

**Lauren:** …chắc là không nhiều người biết họ của tôi. Trên Twitter tôi là "potato", potato viết có chữ e [tức "potatoe"]. Tôi đã ở Cursor được khoảng 5 tháng. Trước đó tôi ở Meta, làm trong nhóm React, cụ thể là làm React compiler, vui cực kỳ. Tôi vẫn còn trong nhóm core và thỉnh thoảng vẫn đóng góp cho mã nguồn mở. Họ vẫn cho tôi làm việc đó, thế là tốt lắm rồi. Trước Meta, tôi ở Netflix, ở đó tôi vừa làm tech lead, rồi chuyển sang làm quản lý kỹ thuật (*engineering manager*) khoảng 2 năm. Nên tôi có khá nhiều kinh nghiệm qua lại giữa làm quản lý và làm kỹ sư trực tiếp (*individual contributor*). Và có một điều tôi nhận ra, khá thú vị, là kỹ năng quản lý và cách quản lý agent có rất nhiều điểm giống nhau.

Thật ra đó là một phần lớn của điều tôi muốn nói chuyện với bạn và mọi người hôm nay. Nhưng vâng, tôi là vậy đó. Tôi có vài slide rất nhẹ, nhưng sẽ không phải chỉ nói lan man đâu. Để tôi chia sẻ màn hình. Mong là không để lộ cái gì.

Ôi không. Tôi phải cấp quyền đã.

**Colin:** Không sao.

**Lauren:** Ồ, được rồi.

**Colin:** Cảm ơn bạn. Cứ từ từ.

**Lauren:** Lúc nào cũng trục trặc kỹ thuật. Cho tôi một giây để vào lại.

**Colin:** Ừ, bạn cứ làm đi. Nhìn khung chat thì tôi thấy nhiều bạn đã biết Lauren rồi. Nên rất vui khi có dịp nói chuyện với cô ấy và đi qua một số việc cô ấy làm gần đây. Như các bạn vừa nghe, cô ấy có rất nhiều kinh nghiệm, từ Netflix sang Meta và giờ là ở Cursor. Chúng ta cũng sẽ nói một chút về Grokbot nữa, nên sẽ thú vị đấy. Không biết các bạn đã thấy chưa, đó là một bản phát hành gần đây của nhóm Cursor, tôi nghĩ là đúng hôm qua hay hôm kia, kiểu như, cứ gọi là "agent cho tất cả mọi người". Các bạn có thể vào xem nếu muốn và tìm hiểu thêm một chút về sản phẩm. Nhưng hôm nay chúng ta cũng sẽ khám phá nó một chút. Được rồi, chào mừng bạn quay lại.

Lauren ơi, bạn đang tắt mic đấy, bật lên nếu bạn đang nói nhé.

**Lauren:** Vâng, xin lỗi.

**Colin:** Không sao.

**Lauren:** Đã năm 2026 rồi mà tôi vẫn không biết dùng Zoom. [Cười] Rồi, chắc các bạn thấy màn hình của tôi rồi nhỉ.

**Colin:** Rồi, ổn rồi.

[Từ [1:56:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=7015s) video phát lại nội dung chương 1 kể từ [01:02](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=62s), rồi từ [2:50:47](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=10247s) phát lại chương 1 thêm một lần nữa từ đầu tới hết. Xem bản dịch ở chương 1.]
