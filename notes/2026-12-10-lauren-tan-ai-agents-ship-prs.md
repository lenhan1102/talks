---
title: "Lauren Tan: hơn 30 AI agent tự ship PR trong lúc bạn ngủ"
original_title: "Lauren Tan Reveals How 30+ AI Agents Ship PRs While You Sleep"
source: youtube
url: https://www.youtube.com/watch?v=6hxp0SpGxz8
channel: Ai insider
published: 2026-10-11
duration: "1:05:01"
saved: 2026-12-10
language: en
tags: [ai-agents, agentic-engineering, verification, skills, cursor, software-factory]
---

# Lauren Tan: hơn 30 AI agent tự ship PR trong lúc bạn ngủ

> Ai insider · 2026-10-11 · 1:05:01 · [Xem video](https://www.youtube.com/watch?v=6hxp0SpGxz8)
>
> Buổi phỏng vấn phát trực tiếp: người dẫn **Matt** (tác giả Total TypeScript, có bộ skill riêng được nhiều người dùng) trò chuyện với **Lauren Tan** (trước làm ở nhóm React tại Meta, nay ở Cursor / SpaceX AI, làm sản phẩm Grokbot, tác giả bộ skill **pstack**). Bản dịch từ phụ đề tiếng Anh tự động của YouTube; các tên riêng bị nghe nhầm đã được sửa theo ngữ cảnh.

## Tóm tắt

Lauren Tan kể cách chị đi từ chỗ phải kèm cặp từng bước một agent duy nhất đến chỗ để hàng chục agent tự mở và tự gộp khoảng 2.500 PR mỗi tháng, kể cả lúc chị đang ngủ. Theo chị, mấu chốt không phải là chạy thêm nhiều agent, mà là xây được **niềm tin** vào một agent trước, chủ yếu nhờ hai thứ: **kiểm chứng** (cho agent "tay và mắt" để tự chạy app và tự xem kết quả) và **môi trường** (codebase, lint, kiểu dữ liệu, framework bó hẹp tới mức khó viết code tệ). Sau đó chị nối "vòng lặp ngoài" (Grokbot đọc Slack, X, email, Linear) với "vòng lặp trong" (các agent điều phối trong Cursor Projects chia việc cho sub-agent). Review chuyển từ chặn từng PR sang lấy mẫu sau khi đã gộp, rồi sửa môi trường khi thấy lỗi lặp lại. Chị dùng hình ảnh "bếp nhà hàng Michelin" thay cho "nhà máy phần mềm": kỹ sư giờ là bếp trưởng lo dao, dụng cụ và quy trình, không còn tự tay nấu từng món.

## Ý chính

- **Nấc thang niềm tin:** bắt đầu khi nhận ra mình đang là "proxy bằng thịt", người đứng giữa chuyển thông tin qua lại giữa agent và kết quả, ví dụ giữa agent và Chrome DevTools ([04:05](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=245s))
- **Hiểu biết chuyên môn quan trọng hơn bao giờ hết:** nút thắt bây giờ là khả năng diễn đạt ý định rõ ràng cho agent; chọn đúng một chữ như "tautological" là nén được rất nhiều ý ([06:08](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=368s))
- **Bếp Michelin thay cho nhà máy phần mềm:** kỹ sư là bếp trưởng, lo tổ chức cả căn bếp; tên tuổi của mình vẫn gắn với món ăn ([10:13](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=613s))
- **Kiểm chứng là skill quan trọng nhất:** không có nó thì không có vòng lặp thật sự; có nó mới làm được *hill climbing* ([15:19](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=919s))
- **Tách phần tất định ra script/CLI,** chỉ để agent làm phần cần phán đoán; tránh cảnh mỗi agent tự "xây lại thế giới" theo một kiểu ([19:22](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1162s))
- **Môi trường bó hẹp** (lint rule chặt, framework nội bộ Dune, mỗi tính năng một thư mục): mỗi lần agent sai thì hỏi "làm sao để codebase khiến lỗi này không thể xảy ra?" ([29:04](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1744s))
- **Nối vòng lặp ngoài với vòng lặp trong:** Grokbot gom bối cảnh từ bên ngoài, agent điều phối (Cursor Projects) chia việc cho sub-agent và giữ được bức tranh chung giữa nhiều báo lỗi ([34:10](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2050s))
- **Dùng hàng đợi thay vì sửa ngay:** agent ghi các mẫu code xấu vào một tài liệu, vài ngày sau người xem lại để thấy điểm chung ([47:12](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2832s))
- **Review bằng lấy mẫu, sau khi gộp:** chế độ "full autopilot" của pstack cho nhiều agent kiểm chứng chạy thử app trước khi tự gộp; sáng ra chỉ cần xem lịch sử commit ([49:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2954s))
- **Biến lịch sử chat thành skill:** transcript cũ là "kho báu" về quy trình thật; skill Recall trong pstack ra đời từ đó, và skill ngày càng nên là quy trình ngắn gọn ([59:24](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3564s))

## Nội dung

[Phụ đề tự động không ghi tên người nói; nhãn người nói do người dịch suy ra từ ngữ cảnh. Hai người xưng "tôi" và gọi nhau là "bạn".]

### [00:00](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=0s) Mở đầu: hành trình leo nấc thang niềm tin

**Matt:** Cảm ơn bạn rất nhiều vì đã tham gia.

**Lauren:** Cảm ơn bạn đã mời. Tôi rất háo hức được có mặt ở đây. Tôi là fan của bạn đấy.

**Matt:** Tôi cũng là fan cứng của bạn. Mọi người cứ nói về buổi này như thể đây là cuộc gặp gỡ của những bộ óc skill [skill: tập tin hướng dẫn, thường viết bằng markdown, dạy agent cách làm một việc cụ thể; agent đọc nó khi cần], kiểu đỉnh Olympus của giới skill hay gì đó, vì cả hai chúng ta đều có những bộ skill rất được ưa chuộng. Như tôi nói lúc trước khi bắt đầu, tôi chưa dùng nhiều skill của bạn, và tôi muốn vắt hết tinh túy trong đầu bạn ra để về dùng cho đúng, dùng cho tốt hơn.

Tôi muốn bắt đầu thế này: gần đây, khoảng 10 ngày trước, bạn có một bài nói và đăng lên X [mạng xã hội trước đây tên là Twitter], và nó nổ tung luôn: "Tôi đã ship 2.500 PR lên production như thế nào trong tháng trước" [ship: đưa sản phẩm, tính năng ra cho người dùng; PR (pull request): một gói thay đổi code gửi lên để được xem xét và gộp vào nhánh chính; production: môi trường chạy thật mà người dùng đang dùng]. Nó được khoảng 3 triệu lượt xem trên X. Tôi đã xem, tôi rất thích, tôi còn giới thiệu cho người khác, và tôi muốn biến buổi này gần như thành một buổi hỏi đáp về chính bài nói đó, vì tôi có cả đống câu hỏi về nó và muốn đào sâu vào.

Bạn có nói về một nấc thang niềm tin (*trust ladder*) với agent [agent: AI tự thực hiện nhiều bước liên tiếp như đọc code, chạy lệnh, sửa file]: càng tin agent, ta càng giao được cho nó những việc tốt hơn, hoặc càng mở rộng ra dùng được nhiều agent hơn. Vậy câu chuyện bạn leo nấc thang niềm tin đó thế nào, và nó diễn ra ra sao khi bạn về SpaceX rồi leo ngày càng cao?

**Lauren:** Hành trình này thật ra bắt đầu từ trước khi tôi vào Cursor [trình soạn thảo code tích hợp AI], giờ là SpaceX AI. Chuyện là sau Meta... tôi từng làm ở Meta, trong nhóm React [thư viện giao diện web phổ biến do Meta phát triển]. Tôi nghỉ một tháng vì thấy hơi kiệt sức. Mà dĩ nhiên, kiệt sức thì người ta làm gì? Đi làm một dự án phụ mới. Thế là tôi bắt đầu một dự án phụ, và dĩ nhiên tôi dùng AI để viết code. Nhưng rồi tôi bắt đầu nhận ra mình đang tốn biết bao nhiêu giờ chỉ để kèm cặp từng li từng tí một agent.

Hồi đó, khoảng tháng Một hay tháng Hai, mọi người cực kỳ mê ý tưởng điều phối (*orchestration*) [dùng một chương trình để điều khiển nhiều agent làm việc cùng lúc]. Đó là trước khi những thứ như cửa sổ agent của Cursor trở nên phổ biến, nên mọi người vẫn ở trong terminal và ai cũng bàn tán: "Này, tôi vừa tự viết một bộ điều phối riêng." Dĩ nhiên tôi cũng bị cuốn theo. Trong lúc làm dự án đồ chơi của mình, tôi bị cuốn vào câu hỏi: làm sao để bộ công cụ lập trình bằng AI của mình hiệu quả hơn? Thế là tôi lùi lại một bước và nhận ra mình đang dành toàn bộ thời gian để kèm cặp một agent duy nhất. Tôi có viết skill, nhưng thấy rất khó đo được đầu ra, tức là tác động của một skill. Tôi gần như bay mù [làm mà không có số liệu để biết mình đúng hay sai], nhưng tôi lặp rất nhanh.

Dự án đó về sau trở thành nền móng của pstack, dù lúc ấy tôi không hề biết, cùng với rất nhiều mẹo tôi học được khi xây bộ skill đầu tiên đó. Nó vẫn đang là mã nguồn mở nếu ai muốn xem, trên GitHub của tôi, potato/noodle (n-o-o-d-l-e). Trong đó có vài skill và một thư mục "brain". Tôi rất hứng thú với ý tưởng làm sao tách được năng lực của chính mình ra để trao cho agent. Vì tôi nhận ra tất cả những gì tôi đang cố làm là dạy agent viết code giống tôi hơn, làm việc theo quy trình giống tôi hơn. Và skill là điểm bắt đầu để làm việc đó.

Sau khi vào Cursor, tôi bắt đầu làm cửa sổ agent, lúc đó gặp nhiều vấn đề hiệu năng, khá giật lag. Vì tôi có kinh nghiệm làm React nên được hỏi có muốn sang giúp phần cửa sổ agent không. Thế nên giai đoạn đầu ở Cursor rất thủ công. Tôi vùi đầu vào flame graph [biểu đồ cho thấy hàm nào chiếm bao nhiêu thời gian chạy] và heap snapshot [ảnh chụp bộ nhớ của ứng dụng tại một thời điểm, dùng để tìm chỗ tốn hoặc rò rỉ bộ nhớ], cố tìm xem chính xác vì sao app chậm như vậy. Nhưng rồi tôi lại quay về đúng nhận ra cũ: chính tôi là nút thắt. Tôi làm mọi thứ bằng tay. Tôi gần như là một cái proxy bằng thịt [proxy: trạm trung chuyển; ý nói người thật đứng giữa chuyển thông tin qua lại], proxy bằng thịt giữa agent của tôi và Chrome DevTools [bộ công cụ gỡ lỗi web có sẵn trong trình duyệt Chrome]. Và tôi thấy rất bực vì chuyện đó.

**Matt:** Lúc đó là tháng mấy? Ta đang ở đâu trên dòng thời gian?

**Lauren:** Tôi vào Cursor tháng Ba, nên chắc khoảng đầu tháng Tư. Lúc mới vào tôi chẳng có skill nào. Tôi gần như bỏ luôn bộ skill cá nhân vì nghĩ chúng không còn liên quan nữa. Nhưng khi làm cửa sổ agent, rồi bây giờ làm Grokbot [sản phẩm Lauren đang làm, một agent cá nhân kết nối với Slack, email, lịch...], tôi nhận ra rất nhiều bài học từ hồi xây bộ skill đầu tiên vẫn rất đúng, nhất là về kiểm chứng (*verification*) và sự khắt khe trong công việc. Vì theo kinh nghiệm của tôi, agent, kể cả những agent thuộc hàng mạnh nhất hiện nay, có xu hướng đi đường tắt. Chúng có xu hướng làm việc dễ. Cho nên rất nhiều skill tôi viết xoay quanh câu hỏi: làm sao để việc dễ cũng chính là việc đúng? Làm sao để nó là cách tốt nhất?

### [05:06](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=306s) Hiểu biết chuyên môn và sức mạnh của ngôn từ

**Matt:** Ý tưởng chắt lọc chuyên môn của mình, biến những việc mình làm hằng ngày thành quy trình, nghe cực kỳ quen với tôi. Đó chính xác là điều tôi đang làm với skill. Có nhiều người nghĩ hiểu biết chuyên môn (*domain expertise*) đang bớt hữu ích đi khi người ta ngày càng dựa vào AI. Bạn nghĩ sao, coi như kiểm tra nhanh cảm nhận chung trước khi ta nói về agent?

**Lauren:** Tôi thật sự thấy hiểu biết chuyên môn quan trọng hơn bao giờ hết. Hình như tôi từng viết điều này trên X: khi mô hình ngày càng thông minh, ngày càng giỏi, mà các mô hình hàng đầu bây giờ giỏi thật sự, nhân tiện tôi rất mê Opus 5.5 [một mô hình AI của Anthropic], thì nút thắt không còn là agent nữa. Nút thắt trở thành khả năng của bạn trong việc diễn đạt ý định và mục tiêu của mình một cách rõ ràng, sao cho agent hiểu và thực sự làm được. Và đó là chỗ mà tôi nghĩ những người có nhiều hiểu biết chuyên môn có lợi thế rất lớn, nhất là nếu họ có chút tò mò về công nghệ.

Tôi nghĩ tới những người như bác sĩ, luật sư, những người hiểu rất sâu một lĩnh vực không phải kỹ thuật. Nếu họ chỉ cần rành công nghệ một chút và biết cách dùng agent, họ có thể làm ra những sản phẩm rất, rất tốt, miễn là họ có hình dung đủ rõ trong đầu và diễn đạt được theo cách agent làm ra được. Tôi nghĩ đó thật sự là nút thắt ngày nay: chuyển ý định, chuyển tầm nhìn của bạn sang cho agent.

**Matt:** Từ khi agent ra đời tôi gần như bị ám ảnh bởi ngôn ngữ. Tôi nghĩ liên tục về cách ghép chữ, làm sao cho ý sắc hơn, những cụm từ mình dùng đang ẩn chứa điều gì. Điều tôi thích nhất là khi tìm ra một chữ mà agent bám lấy rồi kiểu: "Được, mình sẽ củng cố chữ này, sẽ dùng lại nó trong phần suy nghĩ của mình" [thinking traces: phần suy nghĩ nháp của mô hình trước khi trả lời]. TDD là một ví dụ sớm [TDD (test-driven development): viết test trước rồi mới viết code cho test chạy qua]. Gần đây người ta bàn nhiều về chuyện có nên dùng TDD với agent không. Chuyện đó không quan trọng. Điều bạn đang làm là khiến agent nghĩ về TDD, khiến nó viết test, khiến nó ưu tiên mọi thứ khác đi so với trước. Và tôi nghĩ đó là lý do kiểu "tra hỏi" (*grilling*) hiệu quả [kiểu để agent hỏi dồn người dùng liên tục cho tới khi yêu cầu được làm rõ; Matt có skill tên "Grill Me"].

**Lauren:** Đúng vậy, nó kéo những chữ đó ra từ chính bạn. Hoặc ít nhất nó giúp agent hiểu cách bạn nghĩ để đề xuất những chữ đó, và bạn nhặt lấy rồi nói: "Đúng, chính nó." Tôi còn chép lại vài mẹo bạn chia sẻ. Một trong những mẹo tôi thích nhất mấy tuần gần đây là giảm hoặc loại bỏ test lặp thừa (*tautological tests*) [test chỉ khẳng định lại đúng điều code đang làm, kiểu kiểm tra "1 bằng 1", nên không bao giờ bắt được lỗi]. Một trong những điều tôi ghét nhất ở agent là đống test vô dụng chúng viết ra. Mà chữ *tautology* thì không phải ai cũng biết, nhất là khi tiếng Anh không phải tiếng mẹ đẻ. Nhưng chữ đó chứa rất nhiều nghĩa, nó gần như được nén lại. Ta nén được rất nhiều ý định và ý nghĩa vào chữ nghĩa.

Nên tôi hoàn toàn đồng ý với bạn. Tôi vốn luôn thích ngôn ngữ: ngôn ngữ lập trình, ngôn ngữ tự nhiên của con người, và chúng đã hình thành ra sao. Thật thú vị là giờ với agent, ngôn ngữ tự nhiên và ngôn ngữ lập trình gặp nhau. Nhưng bên dưới thì tất cả đều là ngôn ngữ. Tất cả đều là giao tiếp.

**Matt:** Hoàn toàn đúng. Tôi học ngành kịch nghệ, nên tôi đã nghĩ về ngôn ngữ, về Shakespeare và mấy thứ đó từ lâu rồi, và tất cả chuyện này nghe rất quen.

### [09:12](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=552s) Bếp nhà hàng Michelin thay cho "nhà máy phần mềm"

**Matt:** Điều tôi muốn ở bạn là chuyện nhà máy phần mềm (*software factory*) [ý tưởng biến việc làm phần mềm thành một dây chuyền, nhiều agent chạy song song liên tục tạo ra code]. Nhà máy phần mềm đang là từ khóa thời thượng, và cũng là thứ tôi đang nghĩ tới. Tôi sắp ra một khóa học theo hướng đó. Nó là chuyện tự nhân bản mình lên tới những con số PR nghe phi thực tế, hay nói đúng hơn là nghe vô lý với những ai không hiểu chuyện này vận hành ra sao. Điều tôi muốn đi tới là từ những người đang chạy một đến năm agent hôm nay, lên tới hàng trăm agent chạy cùng lúc, và nó vận hành thế nào. Tôi rất muốn nghe hình ảnh "bếp Michelin" thay cho nhà máy phần mềm của bạn, vì tôi nghĩ nó nói lên phần nào cách bạn nghĩ về chuyện này.

**Lauren:** Tôi chưa bao giờ thích chữ "nhà máy phần mềm". Không phải vì nó sai, mà vì nhiều người nghe chữ "nhà máy" thì không liên tưởng tới chất lượng hay tay nghề, những thứ rất quan trọng với tôi và với nhiều người làm công nghệ, những người làm sản phẩm. Chúng tôi quan tâm tới trải nghiệm người dùng, quan tâm tới thứ mình làm ra. Nên dù chữ đó khá đúng, nó cũng có thể gợi ra những liên tưởng tiêu cực.

Bếp Michelin [nhà hàng được sách hướng dẫn Michelin gắn sao, chuẩn mực của ẩm thực cao cấp] là chữ tôi chọn. Tôi thấy nó mang tính hướng tới hơn nhiều, và tôi rất thích hình ảnh này vì tôi mê đồ ăn. Dĩ nhiên rồi, tôi tên là Potato mà [biệt danh "củ khoai tây" Lauren dùng trên mạng]. Tôi thích nấu ăn, và tôi thấy rất nhiều điểm tương đồng. Khi nấu một bữa cho chính mình, nó vừa mang tính thực dụng, bạn chỉ cố cho mình ăn no để sống, nhưng nó cũng có thể biến thành nghệ thuật. Đó là điều một đầu bếp sao Michelin, hay chỉ cần một đầu bếp giỏi, làm được với đồ ăn: lấy thứ rất bình thường biến thành một bữa ngon, đưa bạn về những ngày thơ ấu chẳng hạn.

Nó gần như phản chiếu nấc thang niềm tin tôi hay nói. Hãy hình dung hành trình của bạn như một người nấu ăn ở nhà. Nấu ở nhà thì bạn tự làm hết: tự thái rau, tự sơ chế, tự dọn dẹp. Bạn là cả một gánh hát một người. Và có một thí nghiệm tưởng tượng thú vị: nếu bạn đang nấu một bữa rồi thêm người vào, người yêu của bạn, anh chị em của bạn, rồi bỗng cả nhà kéo vào bếp, tôi nghĩ hầu hết mọi người sẽ rất căng thẳng. Cứ nghĩ tới cảnh ngần ấy người lục lọi trong bếp nhà mình, không ai biết đồ dùng để đâu, bày bừa khắp bếp...

**Matt:** Bếp chỉ chứa được một người một lúc. Đúng, chắc chắn rồi.

**Lauren:** Nên khi tự hỏi: làm sao đi từ một người nấu một mình tới chỗ có cả một đội quân, mà thôi, không cần đội quân, chỉ vài bếp phó (*sous chef*) phụ mình trong bếp, thì làm sao chia việc cho hợp lý? Không phải chia việc cho có, mà chia sao cho tổng thể tốt hơn tổng các phần cộng lại.

Hình ảnh bếp Michelin rất hợp ở điểm này. Khi trở thành bếp trưởng, bạn không còn tự nấu hết mọi món nữa. Bạn gần như là tech lead [trưởng nhóm kỹ thuật] của căn bếp, là CEO của căn bếp. Bếp trưởng không chỉ nấu mà phải tổ chức cả căn bếp: khi nào đặt nguyên liệu, bảo quản thế nào, sơ chế ra sao, lúc nào phải sơ chế xong. Đó là cả một công việc, không chỉ là nấu. Và tôi nghĩ nó phản chiếu rất rõ cách kỹ sư viết code ngày nay: bạn không tự viết code nữa, bạn có agent. Nhưng bạn, một con người, vẫn chịu trách nhiệm về kết quả cuối cùng. Tên bạn vẫn gắn với công việc bạn làm, với danh tiếng của bạn. Nên cách bạn bày biện căn bếp, cách bạn dựng skill, môi trường, codebase, tôi nghĩ đó rốt cuộc là những nguyên liệu mới để làm ra sản phẩm.

**Matt:** Điều tôi thích ở cách làm của bạn là bạn dồn rất nhiều công sức vào môi trường mà agent làm việc trong đó. Vì nhiều người nghĩ: agent tốt rồi, chắc mình chẳng làm nó tốt hơn được, cứ tin những gì mấy người làm mô hình thần thánh đã cho vào bộ đôi harness và mô hình [harness: phần mềm bao quanh mô hình, cho nó công cụ và vòng làm việc, như Claude Code hay Cursor], mình chẳng làm gì được, đâu thể vọc vào ruột Claude Code [công cụ lập trình bằng agent của Anthropic] hay bất cứ thứ gì đang dùng. Nhưng điều tôi thích ở cách làm của bạn, và cũng là điều tôi cổ vũ, là bạn thay đổi được môi trường agent làm việc. Bạn sửa được codebase, và cho nó công cụ để kiểm chứng, để nó tự kiểm chứng việc của mình.

### [15:19](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=919s) Kiểm chứng: cho agent "tay và mắt"

**Matt:** Điều tôi thích khi xem bài nói đó là bạn dồn rất nhiều sự chú ý vào kiểm chứng. Đó là cái đòn bẩy để bắt đầu tạo ra niềm tin. Bạn nói về nó được không, cụ thể nó trông thế nào? Ta bắt đầu xem những cách thực tế để mọi người cải thiện quy trình của mình, căn bếp của mình.

**Lauren:** Tôi đã nói điều này nhiều lần rồi: kể cả bạn không dùng pstack, skill quan trọng nhất trong bộ đồ nghề của bạn vẫn là kiểm chứng. Cho ai đang xem mà chưa biết nó là gì: đó là ý tưởng bạn cho agent "tay và mắt", đó là hình ảnh tôi thích. Agent chạy được code và thực sự tương tác với nó như một người dùng bình thường, và còn làm được những việc như gỡ lỗi, ghi lại trace [bản ghi chi tiết những gì chương trình đã làm theo thời gian] và chụp snapshot.

Buồn cười là đó chính là skill đầu tiên tôi viết khi vào Cursor, và nó là thứ thực sự giúp tôi leo lên nấc thang niềm tin, theo cách mà mấy skill khác tôi từng xem hay từng viết không làm được. Vì dù mấy skill khác có hay cỡ nào, như skill "how", skill "why", skill "unslop" [tên các skill trong bộ của Lauren; "slop" là thứ AI viết ra kiểu rập khuôn, kém chất lượng, "unslop" là gỡ bỏ nó], tôi vẫn phải dựa vào chính mình làm cái proxy đứng giữa agent và kết quả. Nếu agent không nhìn thấy kết quả việc mình làm thì không đời nào nó lặp để cải thiện được.

Đây là chỗ người ta bắt đầu nói về vòng lặp (*loop*) [agent làm, tự xem kết quả, tự sửa, rồi làm tiếp, không cần người can thiệp ở mỗi vòng]. Chữ "vòng lặp" nghe có vẻ trừu tượng, người ta hỏi: vòng lặp là gì, vòng lặp agent là gì? Nhưng với tôi, phần quan trọng nhất của một vòng lặp, phần làm cho nó thành vòng lặp, chính là kiểm chứng: agent tự kiểm chứng được việc mình làm. Điều đó đưa bạn ra khỏi phương trình.

Một trong những việc đầu tiên tôi dùng kiểm chứng là công việc tối ưu hiệu năng cửa sổ agent của Cursor. Tôi muốn đi tới chỗ làm được *hill climbing*, một chữ các phòng lab AI hay dùng [leo đồi: lặp đi lặp lại những thay đổi nhỏ, giữ thay đổi nào làm điểm số tốt lên, cho tới khi không cải thiện thêm được nữa]. Bạn có một bảng tiêu chí, một cách để đánh giá hay chấm điểm thứ gì đó, và vì có vòng lặp, bạn cho agent liên tục thử cải thiện theo thang điểm đó. Andrej Karpathy [nhà nghiên cứu AI nổi tiếng, từng ở OpenAI và Tesla] cũng nổi tiếng với việc tung ra một thứ gọi là autoresearch, có rất nhiều ý tưởng kiểu này [dự án trong đó agent tự chạy thí nghiệm, đo kết quả rồi tự sửa để cải thiện].

Nên tôi cho rằng kiểm chứng có lẽ là skill quan trọng nhất trong pstack, và trong nhiều bộ công cụ khác. Tôi đã bỏ rất nhiều thời gian tinh chỉnh skill kiểm chứng. Nội bộ bọn tôi giờ có rất nhiều skill kiểm chứng: mỗi app của Cursor hay SpaceX AI đều có một skill kiểm chứng tự được bảo trì. Nó đã thành hạ tầng thiết yếu của cả nhóm, vì ai cũng dùng.

### [18:21](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1101s) CLI trong skill: tách phần tất định khỏi phần cần phán đoán

**Matt:** Và bạn còn đi khá xa với chuyện đó nữa. Trong bài nói, tôi thấy bạn còn tự viết hẳn một CLI cho nó [CLI (command-line interface): công cụ chạy bằng dòng lệnh]. CLI đó làm gì, nó chạy mọi thứ thế nào, và vì sao bạn làm nó? Đó là bằng chứng cho thấy bạn đi sâu cỡ nào, đẩy chuyện này tới mức nào.

**Lauren:** Đây là mẹo tôi học được từ sớm. Hồi tháng Một, hay cuối năm ngoái, điều mọi người lo nhất là context window [lượng văn bản tối đa mô hình "nhớ" được trong một phiên làm việc]. Đó là chủ đề lớn lúc ấy: làm sao quản lý context window, vì khi đó compaction, tức tóm tắt [khi gần đầy context window, harness tóm tắt hội thoại cũ lại để giải phóng chỗ], còn chưa tốt lắm. Trong cộng đồng gần như có hẳn một câu đùa rằng agent mà đã tóm tắt hay compact một lần thì sẽ hóa ngốc suốt phần còn lại của phiên. Nên người ta nghĩ rất nhiều về chuyện dùng context thật tiết kiệm. Đó chính là cảm hứng cho phần CLI bên trong các skill kiểm chứng.

Giờ thì chuyện context không còn quan trọng bằng, vì agent, hay đúng hơn là harness, đã tóm tắt giỏi hơn nhiều. Dù vậy tôi vẫn nghĩ một context window sạch sẽ có lợi. Nên CLI thật ra chỉ là cách để tôi lấy những phần tất định (*deterministic*) trong việc skill làm [tất định: cùng đầu vào luôn cho cùng kết quả, không cần suy nghĩ hay đoán], đóng gói nó vào một script, để bớt đi phần phán đoán mà agent sẽ phải dùng một cách không cần thiết. Tôi nghĩ về agent và skill như một dải chuyển dần: có phần công việc cần phán đoán, có phần không. [Phụ đề bị mất đoạn khoảng 20:23 – 20:56.] Ví dụ bạn muốn refactor một đoạn code từ mẫu này sang mẫu khác [refactor: sửa cấu trúc code mà không đổi chức năng]. Việc đó rất máy móc. Bạn không cần agent suy nghĩ rồi mỗi lần lại nghĩ ra một cách mới.

Đó thật sự là cảm hứng cho CLI, và bạn sẽ thấy điều này trong nhiều skill khác tôi viết: tôi cố tách phần tất định ra, biến nó thành code, và chỉ để lại cho agent những phần thật sự cần phán đoán. Nên theo một nghĩa nào đó, tôi xem CLI như một lớp vỏ bọc, kèm vài dòng hướng dẫn nhẹ về cách dùng các công cụ tự viết nằm trong skill. Nhưng tôi không nghĩ bản thân cái CLI thú vị gì lắm. Nó không phải phần mềm gì mới mẻ. Nó chỉ tương tác với Playwright [thư viện điều khiển trình duyệt tự động] và Chrome DevTools Protocol [giao thức để chương trình khác điều khiển và đọc dữ liệu từ Chrome], rồi gọi một loạt API. Chỉ là một đống keo dán [code nối các công cụ có sẵn với nhau, không có logic gì đặc biệt].

**Matt:** Không đâu, nó rất thú vị, vì nó là cách giấu bớt thông tin khỏi skill. Nó là cách giữ cho skill gọn nhẹ, tôi đoán vậy, rồi bạn đẩy được nhiều phần tất định phức tạp vào một script bên trong skill. Gần như bạn đang nén thông tin lại và khiến agent làm những việc nhất quán một cách nhất quán hơn.

**Lauren:** Đúng vậy.

**Matt:** Thú vị thật. Tôi rất thích...

**Lauren:** Và nó cũng giúp, nếu bạn quan tâm tới context window, vì agent không phải phát minh lại mọi thứ. Một điều tôi để ý từ sớm, hồi chưa có CLI, là agent có cố kiểm chứng việc của mình, nhưng mỗi lần nó lại gần như xây lại cả thế giới từ đầu, và mỗi agent làm một kiểu. Tôi bắt đầu thấy thế là quá kém hiệu quả. Không chỉ tốn context mà còn chậm: mỗi agent phải tự đi viết script hay CLI, chạy thử, thấy không chạy, trong khi agent trước đã làm được rồi nhưng tôi lại vứt đi. Tới lúc đó thì quá rõ là tôi nên biến nó thành một CLI và để trong skill, để mọi agent dùng skill đều hưởng lợi từ cùng một thứ.

Tôi cũng nghĩ đây là một gợi ý tốt để mọi người tự hỏi: trong skill và rule của mình, bao nhiêu phần thật ra có thể làm cho tất định? Đó là một trong những nguyên tắc cốt lõi của tôi: làm sao tận dụng thật hiệu quả cả phần tất định lẫn phần bất định, để agent tỏa sáng ở phần bất định, vì đó là thứ chúng được huấn luyện để làm. Còn những phần máy móc hơn, đơn giản hơn thì cứ để hoàn toàn tất định.

Bạn cũng thấy điều này ở những việc như migration [chuyển codebase từ công nghệ này sang công nghệ khác], một chủ đề lớn khác tôi hay nói: chuyển từ công nghệ này sang công nghệ khác, nhất là sang công nghệ hợp với agent hơn. Phần lớn cách làm migration là thông qua script và CLI cho các phần tất định, như codemod [script tự động sửa code hàng loạt theo quy tắc]: duyệt cây AST [cây cú pháp trừu tượng: cấu trúc dạng cây biểu diễn code sau khi phân tích cú pháp] và biến đổi code một cách máy móc theo đúng nghĩa đen. Script làm thay bạn, thay vì agent làm.

### [23:59](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1439s) Môi trường: lan can bảo vệ, "mài dao" và framework Dune

**Matt:** Hoàn toàn hợp lý. Có một điều nữa ở đây: bạn đang lấy bớt việc khỏi agent và đặt một phần vào môi trường. Giả sử có thứ bạn để ý thấy agent lúc nào cũng làm sai, bạn muốn khiến nó trở nên không thể xảy ra ngay trong môi trường. Và chuyện đó cũng quy về chất lượng code. Tôi hay nói về một codebase tốt là thế nào. Có một định nghĩa tôi thích: codebase tốt là codebase dễ sửa đổi, dễ thay đổi mà không làm hỏng thứ khác.

Điều đó nghĩa là bạn có rất nhiều lan can bảo vệ (*guard rails*), agent hay con người đều bị giới hạn trong những lối đi rất hẹp. Đó cũng là điều bạn nói trong bài nói. Và bạn nói về nó không chỉ ở phía kiểm tra tự động, như lint [công cụ quét code tìm lỗi và vi phạm quy ước], kiểm tra kiểu [type checking: kiểm tra mỗi biến được dùng đúng kiểu dữ liệu, như TypeScript làm] các thứ, mà cả ở cách bạn thiết kế các lớp trừu tượng. Tôi nghĩ các bạn còn xây hẳn một framework để agent làm việc trong đó. Rõ ràng bạn xem chuyện đó rất quan trọng. Vậy nó quan trọng tới đâu so với những việc khác bạn có thể làm, như làm tính năng hay ship sản phẩm?

**Lauren:** Tôi gần như thấy công việc mới của kỹ sư thật sự là dành thời gian cho môi trường. Hôm qua tôi suýt viết một tweet về chuyện này, mà rồi không viết. Tôi nghĩ nếu bạn chưa thật sự bỏ thời gian xây dựng niềm tin vào agent, xây skill và công cụ, bạn có thể kẹt trong cái chế độ ở rất thấp trên nấc thang niềm tin. Bạn không tin mấy vào việc agent làm. Và trong tình huống đó, cách duy nhất để xoay xở là ngồi dán mắt vào kèm cặp từng agent, mà việc đó rất tốn thời gian. Khi đã kẹt ở chế độ đó, bạn không có cái xa xỉ để nghĩ tới những chuyện ở tầm cao hơn, như làm sao để bản thân năng suất hơn.

Ví dụ so sánh thế này: một lập trình viên tự viết code mà chưa bao giờ dành thời gian học công cụ của mình, chưa từng nghe tới VS Code, chưa từng nghe tới Vim, chỉ biết mỗi Notepad [Cười], thậm chí chưa nghe tới Git [VS Code, Vim là trình soạn thảo code; Notepad là trình soạn văn bản đơn sơ của Windows; Git là công cụ quản lý phiên bản code]. Đại loại vậy. Bạn chưa dành thời gian mài dao của chính mình. Dĩ nhiên dao cùn thì việc gì cũng lâu. Và nhất là khi hạn chót đang tới gần, bạn kẹt trong vòng luẩn quẩn: dao không sắc, công cụ không tốt, mà áp lực phải ship thì đè lên, nên bạn chỉ còn biết tập trung vào đó.

Nhưng tôi nghĩ nếu bạn tìm được thời gian để thật sự nghĩ về bộ đồ nghề của mình, lại quay về hình ảnh nấu ăn, ví dụ thái tỏi chậm quá thì người ta có dụng cụ ép tỏi, cho tỏi vào, bóp một cái là ra, cực nhanh. Máy móc và dụng cụ được phát minh ra là có lý do. Nếu bạn điều hành một bếp Michelin mà đầu bếp của bạn không có dụng cụ gì thì dĩ nhiên mọi thứ sẽ cực kỳ kém hiệu quả, và mỗi đầu bếp sẽ tự chế ra một cách riêng. Nên với tôi, công cụ và tính tất định là để lấy phần đó đi.

Và đúng như bạn nói về các ràng buộc, với tôi ràng buộc cũng... mà hơi lạc đề một chút, tôi nghĩ ta nên nói về TypeScript [ngôn ngữ thêm hệ thống kiểu dữ liệu lên JavaScript], vì cả hai ta đều có gốc TypeScript. Bạn rõ ràng đã làm rất nhiều với TypeScript, với Total TypeScript, bạn là người dẫn đầu trong mảng đó. Còn tôi dùng TypeScript khá sớm và từng nói một hai bài ở TSConf [hội nghị về TypeScript] nhiều năm trước. Một trong những bài đó nói về hệ thống kiểu và việc ràng buộc kiểu. Một trong những thứ tôi thích nhất ở TypeScript là thu hẹp kiểu (*type narrowing*): bạn đi từ một kiểu rất rộng, có thể là bất cứ thứ gì, rồi qua type guard [đoạn kiểm tra trong code giúp TypeScript biết chắc một biến thuộc kiểu nào], thu hẹp kiểu và kiểm tra lúc chạy, bạn thu hẹp được không gian lại và nói: "À, đây không chỉ là một chuỗi bất kỳ. Đây là một loại chuỗi rất đặc biệt. Nó là một hằng số." Tôi xác định được điều đó nhờ hệ thống kiểu.

Theo một nghĩa nào đó, nó rất giống ràng buộc trong codebase: bạn đang thu hẹp không gian. Nếu nghĩ theo lý thuyết phạm trù [một nhánh toán học trừu tượng nghiên cứu cấu trúc và quan hệ giữa các đối tượng] thì bạn đang thu hẹp số kiểu có thể tồn tại, và nói rằng chỉ có một kiểu thôi.

Với bọn tôi, đó là cái framework tôi đang xây tên là Dune. Nó không phải mã nguồn mở. Cách tôi mô tả với mọi người là nó giống như một Next.js nội bộ cho các app Electron của bọn tôi [Next.js: framework web phổ biến cho React, có sẵn quy ước tổ chức code; Electron: công cụ viết app desktop bằng công nghệ web]. Nhưng nó đi kèm rất nhiều lint rule cực kỳ khắt khe, và codebase được thiết kế sao cho mỗi việc thật sự chỉ có một cách làm. Bọn tôi dùng rất nhiều mẫu theo quy ước: ví dụ mỗi tính năng có thư mục riêng, có một cơ chế tự phát hiện các tính năng thông qua một registry [danh bạ trung tâm nơi các thành phần tự đăng ký], kiểu vậy. Chính những mẫu quy ước này cùng các lint rule tạo ra một môi trường mà viết code tệ là rất khó.

Điều đó giải phóng cả sức nghĩ của bạn lẫn của agent, nó không phải nghĩ về chuyện đó nữa: "À, nếu muốn thêm tính năng mới thì nó vào thư mục tính năng mới. Code nằm ở đó, và mình sẽ không viết nối vào một god file." [god file: một tập tin khổng lồ ôm đủ thứ chức năng, khó đọc và khó sửa.] Đó thật ra chính là cảm hứng cho các thư mục tính năng: mấy phiên bản đầu tiên của Grokbot gồm khoảng tám god file, mỗi cái dài ít nhất 10.000 dòng, nếu không muốn nói là hơn. Nên tôi phải chia chúng ra thành những mảnh nhỏ hơn.

Một phần quan trọng khác là quan sát cách agent thất bại. Mỗi lần bạn thấy một lỗi, mỗi lần thấy chỗ nào làm tốt hơn được, hãy lùi lại một bước và nghĩ: làm sao biến cái này thành một lint rule? Làm sao để chính codebase khiến lỗi này không thể xảy ra? Nó lại quay về nền tảng của tôi khi học TypeScript và hệ thống kiểu: làm sao thu hẹp không gian lại để tôi biết chính xác mình đang làm việc với cái gì. Tôi thấy có rất nhiều điểm tương đồng ở đó.

**Matt:** Hoàn toàn hợp lý. Mà buồn cười là bạn nhắc tới TypeScript và god file trong cùng một câu [Cười], vì chính TypeScript nổi tiếng có một god file về kiểu dài 25.000 dòng [ý nói tập tin kiểm tra kiểu trong mã nguồn trình biên dịch TypeScript, nổi tiếng dài hàng chục nghìn dòng].

**Lauren:** Tôi nhận ra sự trớ trêu đó rồi.

**Matt:** [Cười] Dù tôi không biết họ đã viết lại nó bằng Go chưa [nhóm TypeScript đang viết lại trình biên dịch bằng ngôn ngữ Go]. Chắc là chưa nhỉ? Thôi được. Vậy là môi trường rất quan trọng. Bạn phải canh agent của mình như diều hâu canh mồi, để biến bất kỳ lỗi nào nó mắc thành thứ gì đó trong môi trường. Cái lợi của môi trường là bạn không làm agent quá tải về luật lệ, về những thứ nó phải nhớ. Mọi thứ nằm sẵn trong môi trường, nên agent tự vấp vào luật, bật ra khỏi chúng, và gặp chúng đúng lúc cần.

### [32:07](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1927s) Mở rộng quy mô: từ một căn bếp thành chuỗi nhà hàng, vòng lặp trong và vòng lặp ngoài

**Matt:** Vậy mà ta vẫn chưa nói tới 2.500 PR. Chúng từ đâu ra? Bạn đã leo nấc thang niềm tin, đã chăm chút môi trường, và bạn hiểu: được rồi, giờ tôi muốn mở rộng quy mô. Vậy cơ chế mở rộng đó là gì? Bạn đâu có tự mở 2.500 cuộc chat mỗi tháng, chắc chắn không phải vậy. Hẳn phải có... có cơ chế kích hoạt tự động nào trong repo của bạn không [trigger: cơ chế tự khởi động một việc khi có sự kiện xảy ra]? Làm sao để nhà máy phần mềm tự kích hoạt việc?

**Lauren:** Đúng. Tôi chắc chắn phải nói rằng điều kiện tiên quyết để có một lượng pull request rất lớn là môi trường, những gì ta vừa nói. Tôi chắc chắn đã không làm được thế này nếu không bỏ thời gian nghĩ về căn bếp, về dao, về dụng cụ cho agent của mình. Nên theo một nghĩa nào đó, tôi xem như mình đã dành thời gian xây một căn bếp, một nhà hàng. Và giờ tôi ở vị trí không cần có mặt ở đó nữa, vì môi trường... vẫn hình ảnh đó, nó hợp thật.

**Matt:** [Cười] Bạn đã mở cả một chuỗi nhà hàng rồi. Tuyệt quá.

**Lauren:** Chính xác. Giống như bạn là Gordon Ramsay [đầu bếp người Anh nổi tiếng, sở hữu cả chuỗi nhà hàng] vậy: bạn đã dạy bếp trưởng điều hành (*executive chef*) của mình mọi mẹo để nghĩ ra một thực đơn tuyệt vời, căn bếp được bày biện rất tốt, mọi thứ hoàn hảo. Và giờ bạn ở vị trí mở được nhà hàng thứ hai, thứ ba. Tôi xem mỗi dự án tôi làm, mỗi cuộc chat lớn, như một nhà hàng, và tôi có nhiều nhà hàng đang hoạt động cùng lúc. Tôi cứ bay qua bay lại giữa chúng như trực thăng, chỗ này nhiều hơn chỗ kia, tùy tôi đang phải tham gia sâu tới đâu.

Nhưng đúng là có những cơ chế kích hoạt và bối cảnh từ bên ngoài mà các dự án đó không có, và suốt một thời gian dài tôi là cái proxy cho chúng. Ví dụ rõ nhất: bạn có một dự án đang làm một tính năng, hoặc đang cố sửa một bug, và bạn nhận được báo lỗi. Nhưng báo lỗi lại đổ vào Slack, hay Linear [công cụ quản lý công việc và lỗi cho nhóm phần mềm], hay X. Đó là những hệ thống bên ngoài, không nối vào vòng lặp trong của bạn.

Tôi hay nói về vòng lặp ngoài (*outer loop*) và vòng lặp trong (*inner loop*). Tôi không biết mình có dùng đúng định nghĩa không, nhưng với tôi, vòng lặp trong cơ bản là các kỹ sư của tôi, các kỹ sư agent, làm việc trên code để xây hướng tới ý định của tôi, hay đúng hơn là một bản chụp ý định của tôi. Vấn đề là bản chụp đó có thể bị cũ. Thông tin mới xuất hiện, và tôi phải làm proxy chuyển bối cảnh đó sang cho agent. Nên nếu không có những cơ chế kích hoạt kéo thông tin về lại vòng lặp trong, bạn phải tự đóng vai đó: bạn chạy sang Slack hay X hay đâu đó để gom bối cảnh, về báo lỗi, về yêu cầu tính năng, về chuyện ai đó nói hạ tầng backend của mình có giới hạn này nọ. Tất cả những thông tin đó bạn phải tự chở qua cho agent.

Đó là chỗ tôi thấy những công cụ như Grokbot rất hay, vì chúng giúp tự động hóa luôn cả vòng lặp ngoài. Khi nối hai vòng lặp đó lại thì cực kỳ mạnh, vì bỗng nhiên agent tự lấy được bối cảnh cho chính mình. Ví dụ đơn giản: có thể bạn có Slack MCP [MCP (Model Context Protocol): chuẩn kết nối để agent dùng công cụ và dữ liệu bên ngoài; Slack MCP cho agent đọc và gửi tin trên Slack], hoặc bạn có harness riêng, tự gắn vào đó một cơ chế theo dõi một kênh Slack nhất định. Giờ bạn bảo agent: theo dõi kênh Slack này, mỗi khi có báo lỗi về cái gì đó thì đi phân loại nó [triage: xem xét, phân loại và đánh giá mức độ để quyết định xử lý thế nào], đi tái hiện lỗi, dùng các skill kiểm chứng ta đã bỏ công xây, cùng mọi skill khác đã dựng sẵn. Nhờ vậy tôi rất tin các agent này đi hiểu được lỗi, kiểm chứng được rằng lỗi vẫn còn trên main [nhánh code chính], chứ không phải do máy của người dùng, dữ liệu của họ, hay có khi họ quên cài một thư viện phụ thuộc chẳng hạn.

Tạo ra hai vòng lặp đó và nối chúng lại thật sự là một phần rất quan trọng của công việc ngày nay, nhất là nếu bạn đang nghĩ cách nhân bản chính mình. Một chủ đề lớn ở đây là luôn tự hỏi: mình đang là nút thắt ở chỗ nào trong quy trình này? Vì sao agent cần mình trả lời câu hỏi này? Tôi luôn nghĩ về chuyện đó, và tôi cố nghĩ cách để agent tự trả lời được câu hỏi của chính nó. Nhưng không phải bằng cách bịa (*hallucinate*) [AI tự nghĩ ra thông tin nghe có vẻ đúng nhưng sai], không phải đoán, mà bằng dữ liệu thật.

Nhiều người nói về ý tưởng "bộ não công ty" (*company brain*) hay "đồ thị bối cảnh" (*context graph*) [ý tưởng gom toàn bộ tri thức của công ty vào một chỗ để agent tra cứu]. Tôi thấy mấy chữ đó phức tạp không cần thiết, thậm chí trừu tượng. Với tôi, nó chỉ là: làm sao lấy những thông tin agent cần, những thứ lẽ ra tôi phải tự đi tìm rồi chuyển cho nó, và dạy nó tự đi lấy. Như vậy là đưa được tôi ra khỏi phương trình.

Nên cách tôi đạt tới 2.000 hay bao nhiêu PR đi nữa là nhờ đã dựng xong tất cả những vòng lặp này. Nó cho phép tôi mở chuỗi nhà hàng. Tôi thật sự chạy song song được chính mình. Nên không, tôi không ngồi đó tạo 2.500 cuộc chat, dĩ nhiên rồi. Thật ra Cursor có một tính năng mới tên là Projects, tức các agent điều phối (*coordinator agent*). Agent điều phối rất giỏi giao việc và không tự làm việc gì, chúng quản lý và giám sát gần như một danh sách công việc, rồi sinh ra các sub-agent [agent con được một agent khác giao việc] để đi làm. Còn tôi thì liên tục nạp bối cảnh, hoặc dạy agent cách tự lấy bối cảnh, rồi chúng đi làm việc thay tôi.

Và điều cuối cùng tôi muốn nói về chuyện này: cái mở khóa lớn để tôi đạt 2.000 PR là bắt đầu từ một câu hỏi rồi đi ngược lại: làm sao đi tới chỗ agent của tôi tự gộp (*merge*) code của chính nó? Vì câu đầu tiên người ta hỏi khi tôi kể "tháng trước tôi ship 2.000, 2.500 pull request" là: "Thế bạn review kiểu gì? Từng ấy PR mà review. Chắc team bạn ghét bạn lắm."

### [39:16](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2356s) Grokbot (vòng lặp ngoài) và Cursor Projects (vòng lặp trong)

**Matt:** Bạn có phiền nếu lát nữa ta mới nói tới chuyện đó không? Vì tôi có một câu hỏi hay về nó.

**Lauren:** Được, được chứ.

**Matt:** Tôi muốn đào sâu thêm hình ảnh này một chút. Trước đây, nếu bạn tự tay khởi động từng cuộc chat, thì giống như bạn tự tay mang từng order tới cho các đầu bếp. Còn nếu có một agent làm người đứng quầy ra món (*expo*) [trong bếp nhà hàng, người đứng ở quầy ra món nhận order, điều phối các trạm và kiểm món trước khi mang ra] thì căn bếp tự chạy được. Vậy cụ thể nó trông thế nào? Bạn có các Grokbot theo dõi các kênh, kéo tin nhắn Slack về, và nghe như bạn có vài agent điều phối hay agent "chánh văn phòng" (*chief of staff*) [người giúp lãnh đạo điều phối mọi việc] theo dõi chuyện đó hay sao đó. Khi bạn nhìn vào máy tính để quản lý agent của mình, nó trông như thế nào?

**Lauren:** Phần này hơi rối, nhưng bọn tôi đang làm cho nó đơn giản và thống nhất hơn. Có Grokbot, hoặc dĩ nhiên bạn dùng công cụ khác cũng được, nhưng tôi chủ yếu xem những công cụ này là vòng lặp ngoài của bạn. Đó là những công cụ như Grokbot, có connector [bộ kết nối tới dịch vụ bên ngoài]. Nhiều người gọi chúng là agent cá nhân, nhưng chúng là các connector nối tới email, lịch, Slack, Plaid [dịch vụ kết nối tài khoản ngân hàng], đủ thứ dịch vụ. Và chúng là nguồn tuyệt vời để kéo bối cảnh vào công việc của bạn.

Cũng giống như với con người: nếu tôi là quản lý dẫn dắt một đội kỹ sư... hồi tôi làm ở Netflix, một trong những điều lớn nhất các quản lý hay nói là "bối cảnh, không phải kiểm soát" (*context, not control*) [nguyên tắc văn hóa nổi tiếng của Netflix: quản lý bằng cách cho nhân viên đủ bối cảnh để tự quyết, thay vì ra lệnh và kiểm soát]. Buồn cười là nó áp dụng được rất nhiều sang thế giới agent. Dĩ nhiên bạn có thể đi tới kết quả mình muốn bằng kiểm soát, tức là kèm cặp từng li từng tí. Nhưng điều bạn muốn là cung cấp bối cảnh: dạy agent, dạy kỹ sư của bạn cách tự lo được, rồi bạn không cần kèm cặp họ nữa. Tôi thấy rất nhiều điểm tương đồng ở đó.

Còn cụ thể với Grokbot, tôi có vài Grokbot theo dõi các kênh Slack của tôi, X của tôi, email, Linear. Chúng liên tục... chúng có các routine [tác vụ định kỳ tự chạy] đăng ký theo dõi, nên luôn luôn canh chừng. Và tôi sẽ dặn chúng kiểu: canh các vấn đề, các bug trong Grokbot.

Một điểm rất hay nữa của Grokbot là nó kết nối với Cursor. Cursor có tính năng Projects mới tôi vừa nhắc. Một project về cơ bản cho bạn một agent điều phối chạy trên đám mây, có máy tính riêng, và việc duy nhất của nó là quản lý agent. Nó là bếp trưởng điều hành của bạn, là chánh văn phòng của bạn. Nó không tự làm việc, nó giao việc, điều phối và quản lý công việc của các sub-agent báo cáo cho nó, và về cơ bản chịu trách nhiệm đẩy công việc tiến lên, quản lý mọi thứ và chuyển bối cảnh cho các sub-agent.

**Matt:** Vậy nếu bạn nhận một loạt vấn đề, giả sử 30 vấn đề cùng lúc trong một gói dữ liệu, hoặc dồn tới rất nhanh, agent điều phối sẽ tự tính và chia việc.

**Lauren:** Chính xác. Nó nhận khoảng 30 gói dữ liệu đó rồi sinh ra các sub-agent. Nó thật ra làm được nhiều kiểu bố trí agent khác nhau [topology: cách sắp xếp và nối các agent với nhau], và nó sẽ tự tìm cách tốt nhất để chia việc hiệu quả cho đội agent của bạn.

Nên tôi dùng Cursor Projects rất nhiều, và cũng dùng Grokbot rất nhiều. Cursor Projects là vòng lặp trong của tôi, còn Grokbot là vòng lặp ngoài. Grokbot lấy toàn bộ bối cảnh bên ngoài đưa cho các project, vì nó gửi tin nhắn thẳng tới các project được. Bạn thậm chí không cần mở Cursor. Bạn chỉ cần bảo Grokbot: "Tạo một project cho loạt việc này, chúng liên quan tới nhau." Ví dụ bạn nhận một loạt vấn đề dồn dập, tất cả đều về hiệu năng, app của bạn chậm, và chúng liên quan tới nhau, có khi vài cái còn chung một cách sửa. Bạn hoàn toàn có thể sinh ra mỗi việc một agent, nhưng như thế bạn mất sợi chỉ nối giữa chúng. Bạn có thể làm trùng việc, hoặc không nghĩ tới vấn đề ở tầm cao hơn. Khi sửa bug, có nhiều báo lỗi hơi khác nhau sẽ giúp bạn lùi ra nhìn toàn cảnh: "Nhìn một báo lỗi thì tôi tưởng lỗi nằm ở đây, nhưng nhìn cả đống báo lỗi kia thì thật ra nó nằm ở trên này."

**Matt:** À, tôi hiểu rồi. Đó là lý do có nhiều agent trong vòng lặp đó. Vì nếu cứ một báo lỗi tới là sinh một agent đi xem báo lỗi đó, thì agent đó sẽ làm trùng việc với các agent khác, vì có thể có nhiều báo lỗi về cùng một thứ đổ về.

**Lauren:** Đúng vậy.

**Matt:** Thú vị thật. Rất thú vị. Được rồi, vậy là chuỗi kích hoạt không dứt này, đến từ người dùng thật báo lỗi thật, cứ tích tụ lại và tăng tốc nhà máy, kiểu đổ thêm order vào. Ngoài báo lỗi ra, bạn còn dùng nguồn nào khác để đẩy nhanh, để đẩy ra những PR này không?

### [45:09](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2709s) "Làm vườn" cho codebase và routine dùng hàng đợi thay vì sửa ngay

**Lauren:** Buồn cười là một phần đến từ chính việc đọc code. Để nói rõ: 2.500 PR đó dĩ nhiên không phải 2.500 tính năng. Rất nhiều công sức thật ra dành cho việc làm vườn (*gardening*), một chữ khác tôi rất thích [chăm sóc codebase: dọn dẹp, sửa mẫu code xấu, cải thiện cấu trúc, giống như nhổ cỏ, tỉa cây trong vườn]. Chuyện này quan trọng hơn khi bạn làm việc cùng một đội lớn kỹ sư con người, và nó cũng quay lại một chút điều tôi nói về môi trường. Một môi trường thật tốt không chỉ giúp bạn và agent của bạn mà giúp cả đội. Hãy nghĩ tới một người mới vào, chưa nắm mấy về các quy ước kỹ thuật của đội. Nếu môi trường thật tốt, họ làm được việc ngay từ ngày đầu. Họ không phải mở cả đống PR kém chất lượng. Họ bắt đầu ra code tốt ngay. Và... hình như tôi quên mất mình đang nói gì rồi.

**Matt:** [Cười] Tôi có một câu hỏi nối tiếp: cơ chế kích hoạt là gì, tức là khi nào bạn cho một agent đi xem code? Vì có người sẽ nói: cứ mỗi tiếng chạy một lần, hay đặt cron job [lịch chạy tự động định kỳ], hay sao?

**Lauren:** À đúng rồi. Tôi có thấy mấy tweet gần đây của bạn về chuyện dựng các routine kiểu này, rất hay. Tôi cũng có vài routine như vậy. Một ví dụ đơn giản khác: React có rất nhiều chỗ dễ tự bắn vào chân (*footgun*) [chỗ dễ khiến lập trình viên vô tình tự gây lỗi], như tôi chắc bạn cũng biết. Nên tôi có một agent liên tục đi tìm các mẫu code xấu. Điều thú vị ở agent này là tôi không bảo nó sửa ngay. Tôi bảo nó ghi nối vào một tài liệu, rồi cứ vài ngày tôi xem lại một lần và nói: "Thật ra mấy cái này đều là cùng một chuyện."

Đôi khi bạn muốn có một vùng đệm, một hàng đợi, và như thế hiệu quả hơn là sinh ra cả đống sub-agent để sửa từng thứ một. Vì khi bạn ở chế độ thuần thực thi, chỉ lo làm thật nhanh những order đang đổ về, đôi khi bạn bỏ lỡ bức tranh lớn. Có một vùng đệm buộc bạn nghĩ về bức tranh lớn, vì bạn có những sản phẩm trung gian để xem bằng con mắt và phán đoán của con người, hoặc cũng dùng agent để làm việc đó được. Bạn cho agent và cho chính mình một cách nhận ra những khuôn mẫu mà nếu chỉ sửa từng bug một thì sẽ bỏ lỡ. Đó cũng chính là cái lợi của một agent kiểu chánh văn phòng: ngoài việc thực thi, nó còn nhìn thấy cả khu rừng chứ không chỉ từng cái cây.

**Matt:** Thú vị thật, đầu tôi đang nổ tung một chút với cái ý chánh văn phòng của nhà máy phần mềm. Chắc tôi phải sửa lại vài phần trong khóa học tôi định quay tuần sau [Cười].

### [48:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2894s) Review: nếm mẫu thay vì nếm từng món, và "nhà máy tắt đèn"

**Matt:** Ta nói về review đi, vì đây là câu người ta hay vặn lại: bạn có nếm hết 2.500 món đó khi chúng lướt qua tay bạn không? Tôi đoán câu trả lời là một dạng nào đó của "không".

**Lauren:** Tôi nghĩ bạn không muốn rơi vào cảnh không bao giờ nếm món ăn nữa. Nhưng ở quy mô lớn thì bạn cũng không thể nếm từng món ra khỏi bếp, nhất là khi có nhiều nhà hàng. Nên nó chuyển thành chuyện lấy mẫu, và nghĩ về quy trình.

Có lẽ đây là chỗ hình ảnh nhà máy hợp hơn một chút: làm giám sát chất lượng trong nhà máy, bạn không thể xem từng sản phẩm. Bạn lấy mẫu. Ngày nào bạn cũng vào xem chất lượng các pull request, xem code agent đang viết. Bạn soi nó thật khắt khe, nghĩ về mọi chỗ kém hiệu quả, mọi mẫu code xấu agent đang làm. Rồi bạn nghĩ cách điều chỉnh môi trường, chứ không phải điều chỉnh riêng agent đó. Vì nếu đó là chuyện xảy ra một lần thì không sao, có khi chẳng có gì để sửa. Nhưng nếu bạn thật sự thấy nhiều agent mắc cùng một vấn đề, cùng đi một đường tắt, cùng lan một cách chữa cháy ra khắp nơi, thì đó là dấu hiệu bạn nên đi sửa căn bếp hay nhà máy của mình: nghĩ lại về skill, về ràng buộc, về lint, về hệ thống kiểu, và chỉnh để vấn đề đó không lặp lại.

Làm đủ nhiều lần như vậy, bạn sẽ tới chỗ codebase, hay nói lại là môi trường, bị bó hẹp tới mức và dẫn đường tốt tới mức bạn có thể buông tay đi chỗ khác. Đó là giấc mơ. Và tôi chắc chắn phải nói rằng đi tới được chỗ này rất khó. Tôi không muốn quảng cáo rằng cứ dùng pstack là làm được dễ dàng. Nó tốn rất nhiều thời gian và công sức để nghĩ về code của mình, về những chỗ agent thất bại, và nghĩ thật thấu đáo, có chủ đích, để dựng lan can bảo vệ và ràng buộc sao cho mặc định agent sẽ làm đúng.

**Matt:** Và nếu quay lại hình ảnh nhà máy phần mềm thì đây không phải là một nhà máy tắt đèn (*dark factory*) [nhà máy tự động hoàn toàn, không cần người làm nên có thể tắt đèn], đúng không? Đèn vẫn sáng chứ?

**Lauren:** Thật ra là có đấy.

**Matt:** Thật à?

**Lauren:** Ừ, tối theo nghĩa là... nếu agent của tôi tự gộp pull request của chúng thì nó đã thành tắt đèn rồi: tôi đi ngủ còn agent làm việc 24/7. Tôi có tương đương hơn 10 agent chánh văn phòng, mỗi cái lo một mảng. Ví dụ một cái lo hiệu năng của app Grokbot trên máy tính. Một cái sửa các bug người dùng báo. Một cái đang thử viết lại nó bằng một ngôn ngữ khác cho vui, kiểu hình dung lại nó sẽ ra sao nếu là app native [ứng dụng viết bằng công nghệ gốc của hệ điều hành thay vì công nghệ web]. Chỉ là đồ chơi thôi. Nhưng ý là khi bạn đã bỏ thời gian dựng môi trường, tôi đã tới chỗ tôi review pull request sau khi nó đã được gộp.

Bảo agent chạy "full autopilot" [chế độ lái tự động hoàn toàn] là thứ bạn làm được trong pstack, và nó sẽ kích hoạt một vòng lặp kiểm chứng cực kỳ dồn dập, khắt khe: nó sinh ra một loạt agent kiểm chứng cho mỗi pull request và chúng sẽ fuzz [thử ứng dụng bằng rất nhiều thao tác, dữ liệu ngẫu nhiên hoặc bất thường để tìm lỗi]. Fuzz nghĩa là chúng thực sự chạy ứng dụng, bấm khắp nơi và cố dùng nó như người thật, tìm lỗi hồi quy (*regression*) [lỗi mới làm hỏng thứ trước đó vẫn chạy tốt], tìm bug trong phần bạn vừa làm, cố moi ra vấn đề, rồi tự sửa. Nó làm lại lần nữa, và cuối cùng đưa PR tới trạng thái gộp được.

Nó khá tốn token [đơn vị tính lượng chữ mô hình xử lý; tốn token là tốn tiền gọi mô hình]. Dĩ nhiên bạn tinh chỉnh được: thay vì 10 agent kiểm chứng thì dùng một, hoặc chỉ bảo agent tự kiểm chứng việc của nó. Nhưng mấu chốt là phần kiểm chứng, đó là thứ cho tôi rất nhiều tự tin. Tôi đoán là kiểm chứng cộng với môi trường: chính sự kết hợp của hai thứ này cho phép tôi buông tay và nói: các agent, cứ đi gộp việc của mình đi. Sáng mai tôi sẽ review bằng cách xem lịch sử commit, thấy vấn đề thì tôi vào điều chỉnh: hoàn tác (*revert*) hoặc sửa lại, thêm lint rule mới, đủ thứ.

Đúng là mất thời gian mới tới được chỗ đó, nhưng một khi đã tới thì, trời ơi, cảm giác như phép màu. Tôi kể với mọi người là giờ tôi ngủ ngon hơn nhiều. Ngày đầu tiên tôi bật cái "nhà máy tắt đèn" đó lên thì rất sợ, kiểu: lỡ mình gây ra một SEV thì sao [SEV: sự cố nghiêm trọng trên production, cách gọi nội bộ ở nhiều công ty công nghệ]? Lỡ mình làm hỏng gì đó qua đêm thì sao? Phải cần nhiều can đảm lắm mới làm, nhưng rồi không hiểu sao tôi cũng làm được, và giờ agent của tôi tự gộp code trong lúc tôi ngủ.

**Matt:** Nghe như là...

**Lauren:** Tôi nghĩ nó tắt đèn theo nghĩa đó.

**Matt:** Đúng, đôi khi nó tắt đèn, phải không? Vì tôi hình dung nhà máy tắt đèn gần giống định nghĩa vibe coding ban đầu của Karpathy [vibe coding: lập trình bằng cách nói với AI và nhận code nó viết mà gần như không đọc code], tức là code gần như không tồn tại, bạn quên mất là còn có code. Tôi nghĩ cách làm của bạn hoàn toàn khác: code và môi trường là thiết yếu, và nếu code với môi trường tệ thì đầu ra sẽ tệ. Rác vào thì rác ra.

**Lauren:** Tôi hiểu ý bạn.

**Matt:** Tôi nghĩ đây là chuyện khác. Kiểu như, tôi không biết, có lẽ có một cái công tắc chỉnh độ sáng: có chỗ trong nhà máy tắt đèn, có chỗ vẫn sáng.

**Lauren:** Có lẽ hình ảnh căn bếp hợp hơn.

**Matt:** Đúng, đúng.

**Lauren:** Nhà hàng hợp hơn, vì kể cả là chủ nhà hàng thì thỉnh thoảng bạn vẫn ghé qua nhà hàng của mình để ngó một chút, nếm thử món ăn.

**Matt:** Đúng vậy. Tôi nghĩ ý tưởng lấy mẫu thay vì chặn lại [chặn: bắt mọi PR phải được người duyệt trước khi gộp] thật sự rất quan trọng.

**Lauren:** Đúng.

### [55:18](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3318s) PR "cửa một chiều" và chuyện lĩnh vực nào kiểm chứng được

**Matt:** Tôi nghĩ bạn rõ ràng đang ở một môi trường rất coi trọng bảo mật, làm việc rất cẩn trọng về bảo mật.

**Lauren:** Ừm.

**Matt:** Có thể có những người làm ứng dụng y tế, luật, tài chính hay gì đó. Có những PR kiểu cửa hai chiều: gộp rồi hoàn tác được, quay lại rất rẻ. Nhưng có những PR là cửa một chiều [cách nói nổi tiếng của Jeff Bezos (Amazon): quyết định "cửa hai chiều" thì có thể quay lại, "cửa một chiều" thì không], sẽ gây mất dữ liệu kiểu gì đó, sẽ làm điều không dễ gì rút lại được. Bạn xử lý thế nào khi phần lớn PR của bạn, giả sử vậy, là cửa một chiều? Đó có phải là chuyện bạn sẽ không khuyên làm không, hay bạn nghĩ sao?

**Lauren:** Đó là một câu hỏi rất hay. Với tôi, mọi thứ quay về chất lượng kiểm chứng bạn lấy được từ agent của mình. Với những lĩnh vực mà công việc kiểm chứng được thì chuyện này dễ hơn, và cửa một chiều theo một nghĩa nào đó trở thành cửa hai chiều. Còn nếu bạn làm một thứ rất khó kiểm chứng bằng chương trình, thì chắc chắn bạn ở vị trí rất khó tới được chỗ này. Nên tôi nghĩ khả năng kiểm chứng của lĩnh vực là một yếu tố quan trọng để làm được chuyện này.

Kỹ thuật phần mềm là một trong những thứ khá dễ kiểm chứng trong rất nhiều trường hợp, có lẽ không phải hoàn toàn. Toán học là một ví dụ khác: dĩ nhiên không phải tất cả, nhưng vài khía cạnh kiểm chứng được, ví dụ khi bạn viết một chứng minh. Nên thật lòng, đó là một câu hỏi hay mà tôi không thật sự có câu trả lời, và tôi nghĩ đây là thứ cả ngành, và chúng ta với tư cách kỹ sư, sẽ phải tìm ra.

Hy vọng, cũng là dự đoán của tôi cho tương lai, là ta sẽ thấy ngày càng nhiều ngôn ngữ lập trình mới thú vị hướng tới agent. Một trong những ngôn ngữ hấp dẫn nhất tôi thấy tới giờ tên là Bend, B-E-N-D. Ngôn ngữ đó gần như kết hợp lập trình với chứng minh. Từng có thời bạn phải viết chứng minh bằng một ngôn ngữ khác. Mà nói thêm cho ai chưa quen, chứng minh ở đây là ý tưởng bạn có thể kiểm chứng một cách hình thức rằng một đoạn code là đúng về mặt toán học, nhất là khi bạn viết code theo lối lập trình hàm [phong cách lập trình xây chương trình từ các hàm không thay đổi dữ liệu bên ngoài]. Nhưng suốt thời gian dài bạn phải làm việc đó bằng một ngôn ngữ riêng như Lean [ngôn ngữ và công cụ chứng minh định lý toán học] hay TLA+ [ngôn ngữ đặc tả để kiểm chứng thiết kế hệ thống, nhất là hệ thống phân tán], hoặc... tôi quên mất mấy ví dụ khác, những ngôn ngữ mà bạn dựng chứng minh toán học rồi dùng một bộ giải (*solver*) [chương trình tự động kiểm tra các điều kiện logic] để kiểm tra rằng bạn đã bao hết mọi trường hợp, không có tranh chấp dữ liệu (*race condition*) [lỗi xảy ra khi nhiều tiến trình chạy song song tranh nhau một dữ liệu, kết quả phụ thuộc vào thứ tự chạy] hay gì đó.

Nên tóm lại câu hỏi: nếu bạn tìm được cách để agent thật sự kiểm chứng công việc theo cách khiến bạn tin tưởng, thì bạn hoàn toàn có thể để PR tự gộp. Vì nếu nó biên dịch được, nếu chứng minh cho thấy nó đúng, thì sao lại không gộp? Nhưng dĩ nhiên, không phải lĩnh vực nào cũng kiểm chứng được.

**Matt:** Đúng, đó là câu khó.

### [58:23](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3503s) Kết hợp các bộ skill, đào lại lịch sử chat, skill Recall

**Matt:** Được rồi, chắc ta phải tính chuyện kết thúc vì sắp hết một tiếng rồi. Sau buổi này bạn có việc gì không? Tôi thì phải lo bữa tối cho con trai, nhưng...

**Lauren:** Tôi ở lại thêm chút được.

**Matt:** Vậy ta kéo dài thêm năm phút nhé. Tôi muốn hỏi thêm một câu nữa: bạn nhìn pstack, và skill nói chung, thế nào? Ta đã nói chuyện này trước khi lên sóng: người ta cứ nghĩ theo kiểu skill của tôi đấu với skill của bạn, rồi kết hợp các framework với nhau thế nào? Dùng pstack chung với đồ của tôi ra sao? Nên lấy gì từ mỗi bên? Vì tôi xem skill gần như chỉ là thứ rút ra từ quy trình. Chúng chỉ là quy trình được chuyển thành chữ. Và tôi rất muốn biết bạn khuyên mọi người lấy pstack, lấy cả đồ của tôi nữa, rồi biến chúng thành quy trình của riêng họ thế nào.

**Lauren:** Hôm nay bạn có chia sẻ một mẹo mà tôi thấy rất đúng chỗ: đi xem lại các transcript cũ [lịch sử các cuộc chat với agent được lưu lại] và đào thông tin trong đó. Xem lại chính các prompt bạn gửi agent, những chỗ bạn phải sửa nó, những chỗ bạn liên tục phải can thiệp, rồi lấy bài học ở tầm cao hơn đó biến thành một skill dùng lại được, để agent thôi lặp lại lỗi đó.

Tôi nghĩ pstack và skill của bạn bổ sung cho nhau rất tốt. Tôi hoàn toàn đồng ý với bạn rằng skill thật ra chỉ là quy trình. Rốt cuộc skill chỉ là tiếng Anh, chỉ là ngôn ngữ, chỉ là markdown [định dạng văn bản thuần, dùng vài ký hiệu đơn giản để đánh dấu tiêu đề, danh sách...]. Và bạn hoàn toàn đan chúng vào nhau, kết hợp chúng theo cách hợp với mình được.

Nhưng tôi nghĩ ai cũng nên có bộ dao của riêng mình. Tôi cứ quay lại hình ảnh nấu ăn, vì nó hợp quá: đầu bếp nào khi chuyển sang chỗ làm khác, sang nhà hàng khác, cũng mang theo bộ dao của mình. Đồ nghề đi theo họ. Nên với tôi, niềm tin thật ra là niềm tin vào chính đồ nghề của mình. Khi bạn bỏ thời gian mài chúng và hiểu chúng thật, thật kỹ, bạn làm được những điều tuyệt vời.

Bộ skill và bộ đồ nghề của mỗi người sẽ trông khác nhau. Có người sẽ thấy rất thành công khi kết hợp skill Grill Me with Docs [phụ đề ghi "Grill Me with Dogs"; theo ngữ cảnh có lẽ là "Docs"] hay skill Wayfinder của bạn với vài skill thực thi trong pstack chẳng hạn. Có người dùng nhiều skill của bạn hơn, có người dùng nhiều skill của tôi hơn. Rốt cuộc nó quay về chuyện bạn tin tôi và Matt tới đâu. Nếu tin cả hai, cứ dùng skill của cả hai. Nhưng tôi cũng khuyến khích bạn xem lại transcript của chính mình. Bảo agent xem qua tất cả những cách làm bạn đã dùng, những lần bạn phải can thiệp, và đề xuất biến chúng thành lint rule hoặc skill mới.

Tôi hay nói các cuộc chat cũ là một kho báu bối cảnh, vì chúng là quy trình đã thành hình. Đó là quy trình thật, không phải một ý tưởng trừu tượng trong đầu bạn. Nó là thứ có thật, bạn thấy được nó đã diễn ra thế nào trong thực tế và rút ra được rất nhiều thông tin.

Tôi có một skill trong pstack tên là Recall làm đúng chuyện đó. Nó bắt nguồn từ một khuôn mẫu: tôi đang làm một vấn đề tương tự, cụ thể là làm virtualization cho ứng dụng Cursor [kỹ thuật chỉ vẽ phần danh sách đang hiện trên màn hình để app chạy nhanh với danh sách rất dài], và có rất nhiều bug. Nên mỗi lần mở một cuộc chat mới, tôi lại nghĩ: cuộc chat trước có bao nhiêu bối cảnh hay ho, mình muốn mang sang cuộc chat mới, làm sao bây giờ? Thế là ra chuyện xem lại transcript cũ. Còn Recall chỉ là cách tôi gom và nén cả quy trình đó vào một skill, để khỏi phải viết cả một bài luận mỗi lần: "đi xem hết mấy cuộc chat này, rồi thế này thế nọ..."

Nên tôi chủ yếu xem skill, nhất là khi agent ngày càng giỏi, là cách mã hóa quy trình làm việc. Skill năm ngoái thì thiên về chi tiết cài đặt: đây là chính xác các script, các lệnh bạn nên dùng. Với các mô hình mới nhất, tôi nghĩ bạn cứ xóa mấy phần đó đi và tập trung vào quy trình. Skill trở thành một chuỗi các bước, một quy trình thật sự. Và tôi nghĩ theo thời gian skill sẽ ngày càng nhỏ, ngày càng gọn.

Và chúng rất hợp với nhau. Hoặc nếu muốn thì sao không đọc skill của bọn tôi rồi tự kết hợp thành bộ của riêng bạn? Kết hợp Wayfinder với Potato mode để làm ra một chế độ của riêng bạn. Điều tôi mê ở skill là chúng dễ nhào nặn. Bạn làm gì với chúng cũng được. Chúng chỉ là ngôn ngữ.

**Matt:** Hoàn toàn đúng. Chẳng có gì thần kỳ trong chúng cả, chúng chỉ là chữ. Nếu có phép màu nào trong đó thì nó nằm ở chữ được chọn, cụm từ được dùng, và cái công nghĩ đã bỏ ra để lấy một quy trình trừu tượng mà biến nó thành ngôn ngữ. Một khi đã nghĩ xong thì nó cứ nằm đó, sẵn sàng, ngay trên bề mặt, và bạn chỉ việc "chôm" về dùng.

### [1:04:28](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3868s) Kết thúc

**Matt:** Lauren, cảm ơn bạn rất nhiều. Buổi này tuyệt vời quá.

**Lauren:** Buổi này vui thật sự. Tôi rất thích nói chuyện với bạn. Mong là ta làm lại lần nữa.

**Matt:** Tôi rất muốn làm lại. Chắc chắn rồi. Ta sẽ hẹn lại, tôi không biết nữa, thứ Hai nhé?

**Lauren:** [Cười] Được, làm thôi. Phần hai.

**Matt:** Cảm ơn bạn rất nhiều. Tôi sẽ tắt buổi phát trực tiếp ở đây, Lauren và tôi sẽ nói chuyện thêm một chút. Cảm ơn mọi người rất nhiều vì đã xem. Buổi này tuyệt vời quá.
