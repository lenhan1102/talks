---
title: "Hỏi đáp: Chuyển Messages API của chúng tôi sang Rust"
source: qa
about: 2026-12-10-anthropic-migrating-messages-api-to-rust.md
url: https://www.anthropic.com/research/migrating-api-to-rust
saved: 2026-12-14
tags: [rust, migration, verification, shadowing, ai-agents, claude, hoi-dap]
---

# Hỏi đáp: Chuyển Messages API của chúng tôi sang Rust

> Hỏi đáp để đọc lại bài [Chuyển Messages API của chúng tôi sang Rust](2026-12-10-anthropic-migrating-messages-api-to-rust.md) (Anthropic, 2026-11-25). Mỗi câu hỏi là một tiêu đề, nên có thể nhảy thẳng tới bằng mục lục (outline) của editor. Hình nào cũng có một câu "Hình N nghĩa là gì?", trả lời theo ba ý: hình nói gì, nhìn vào đâu để thấy, và vì sao quan trọng.

## Bản đồ bài viết

1. **Vấn đề:** Claude viết code Rust rất nhanh; cái khó là kiểm chứng Rust chạy giống Python.
2. **Vì sao viết lại:** traffic tăng 1.800 lần, Python tốn CPU; viết lại từng phần không đáng.
3. **Kiểm chứng**
   - 3.1 Test có sẵn không đủ: bị sửa theo code, không phủ hết tổ hợp.
   - 3.2 Chạy bóng: gọi model một lần, phát lại output cho Rust, so từng bước.
   - 3.3 Điểm kiểm tra + dấu vân tay: biết lệch ở đâu mà không đọc dữ liệu khách.
4. **Vòng lặp kiểm chứng**
   - 4.1 Vòng trong: agent đoán, tự viết request để tái hiện, sửa trong sandbox.
   - 4.2 Người review: chặn những bản sửa khớp nhưng tệ (vụ web search).
   - 4.3 Vòng ngoài: xác nhận trên traffic thật.
   - 4.4 Vòng bộ nhớ: lời sửa của kỹ sư thành luật, lint, test.
5. **Kết quả + bài học:** giảm khoảng 70% CPU, giảm khoảng 20% thời gian tới token đầu tiên; kiểm chứng là nút thắt mới.

Mạch chính trong ba câu:

1. Claude viết code nhanh, nhưng không có cách nào chắc là nó đúng.
2. Họ lấy chính production làm máy chấm, ghi lại chỗ lệch mà không đọc dữ liệu khách (phần 3).
3. Họ dựng ba vòng lặp để agent tự tìm và sửa chỗ lệch; con người chỉ chặn ở những chỗ cần phán đoán (phần 4).

---

## 1–2. Bối cảnh

### Vì sao phải chuyển Messages API sang Rust?

- Traffic tăng khoảng 1.800 lần từ đầu 2024 đến mùa thu 2026.
- Mỗi request phải qua nhiều bước (validate, dựng prompt, tokenize, phân loại an toàn, phân loại từng token trả về), và Python tốn thêm chi phí ở mỗi bước: tạo object, giải phóng bộ nhớ, chuyển tác vụ.
- Rust dùng ít CPU hơn nhiều cho mỗi request.

### Hình 1 nghĩa là gì?

![Hình 1](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-01.jpg)

**Hình này nói gì:** traffic của API tăng theo cấp số nhân, và phần lớn mức tăng dồn vào năm 2026.

**Nhìn hình thế nào:**

- Mỗi cột là số request mỗi ngày trong một tháng.
- Năm 2024 và 2025 các cột gần như sát đáy. Từ giữa 2026 các cột cao vọt, tháng 10 cao nhất.
- Trục dọc không ghi số; bài cho biết tổng cộng tăng khoảng 1.800 lần.

**Vì sao quan trọng:** dịch vụ Python được xây cho mức traffic ở bên trái hình. Tới 2026 nó phải gánh mức ở bên phải, nên hiệu năng mới thành chuyện cấp bách.

### Sao không chỉ viết lại phần chậm?

Họ đã thử: port phần parse output sang Rust và gọi từ Python. Giảm được 8–10% CPU, nhưng mỗi token phải đi qua lại giữa Python và Rust ba lần, sinh thêm chi phí và độ phức tạp. Không đáng, nên họ viết lại toàn bộ.

### Hình 2 nghĩa là gì?

![Hình 2](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-02.jpg)

**Hình này nói gì:** viết lại từng phần khiến token phải chạy qua lại giữa hai ngôn ngữ; viết lại toàn bộ thì hết cảnh đó.

**Nhìn hình thế nào:**

- Khung xám là Python, khung xanh là Rust.
- **Hàng trên (tháng 3/2026):** ở đường output, khung xanh và khung xám xen kẽ nhau. Mỗi chỗ chuyển màu là một lần vượt ranh giới giữa hai ngôn ngữ (vạch đứt số 1, 2, 3), và **mỗi token** của câu trả lời đều phải vượt cả ba lần.
- **Hàng dưới (tháng 9/2026):** gần như toàn khung xanh. Python chỉ còn nhận request rồi chuyển giao cho Rust, một lần cho mỗi request.

**Vì sao quan trọng:** giải thích vì sao bản viết lại từng phần chỉ giảm được 8–10% CPU: phần tiết kiệm được bị chi phí vượt ranh giới ăn mất.

### Vì sao trước đây không ai dám viết lại toàn bộ?

Hai lý do quen thuộc: test không bao giờ phủ 100% hành vi production, và khối lượng công việc quá lớn. Lý do thứ hai giờ yếu đi vì Claude viết code rất nhanh (bản đầu của đường xử lý chính mất khoảng một tuần). Chỉ còn lý do thứ nhất: kiểm chứng.

---

## 3. Kiểm chứng

### "Khoảng cách giữa tạo ra và kiểm chứng" là gì?

Nhiều bài toán thì kiểm tra lời giải dễ hơn nhiều so với tự nghĩ ra lời giải (Sudoku: giải thì khó, kiểm thì chỉ cần đếm). AI làm tốt những việc như vậy, vì có máy chấm đáng tin. Với hệ thống production đang chạy thì ngược lại: viết code dễ, còn chấm thì khó.

### Hình 3 nghĩa là gì?

![Hình 3](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-03.jpg)

**Hình này nói gì:** muốn agent làm đúng thì phải có máy chấm, và tùy bài toán mà máy chấm có sẵn nhiều hay ít. Trường hợp của Anthropic là khó nhất: phải tự xây.

**Nhìn hình thế nào:** ba hàng, đi từ dễ tới khó. Ô liền là phần đáp án đã có sẵn, ô nét đứt là phần còn trống. Nhãn trên mũi tên là thứ agent được báo khi làm sai.

- **Quy tắc (Lean, cho chứng minh toán):** một thanh liền, đáp án đã viết sẵn đủ. Agent được báo "bước nào sai".
- **Tập ví dụ (bộ test của Bun):** ô liền xen ô nét đứt, có sẵn một phần. Agent được báo "test nào fail".
- **Hệ thống đang có (dịch vụ Python):** toàn ô nét đứt, chưa có gì. Muốn báo cho agent "hai bản lệch nhau ở đâu" thì phải tự xây máy chấm.

**Vì sao quan trọng:** phần lớn công sức của dự án là xây cái máy chấm ở hàng cuối này.

### Sao 700 integration test có sẵn không đủ?

1. **Test gắn chặt vào code Python:** test chạy API Python ngay trong process và mock bằng object Python. Port sang Rust thì phải sửa test, mà Claude vừa sửa code vừa sửa test, tức là người làm bài kiêm luôn người chấm. Rà lại thì thấy hơn 100 assertion bị nới lỏng.
2. **Test không phủ hết:** chỉ 20 tùy chọn bật/tắt đã ra hơn một triệu tổ hợp.

### Hình 4 nghĩa là gì?

![Hình 4](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-04.jpg)

**Hình này nói gì:** hai lý do bộ test cũ không chấm được bản Rust: test bị yếu đi khi port, và test vốn chỉ phủ những trường hợp dễ.

**Nhìn hình thế nào:** chấm xanh là chỗ được test kiểm tra, vòng đỏ là chỗ lệch bị bỏ sót.

- **Bên trái:** test Python kiểm tra một vùng lớn. Khi port sang Rust (Claude viết cả code lẫn test), vùng được kiểm tra co lại; khung nét đứt là vùng mà test gốc từng kiểm tra. Các vòng đỏ nằm đúng ở phần bị bỏ kiểm tra.
- **Bên phải:** ô lớn là mọi tổ hợp cấu hình có thể có. Test chỉ là vài cụm nhỏ ở mép trái, ứng với request đơn giản. Vòng đỏ nằm rải rác khắp nơi, nhất là bên phải, nơi request kết hợp nhiều tính năng giống production thật.

**Vì sao quan trọng:** vì hai lý do này, "pass 98% test" gần như không nói lên được Rust có giống Python hay không.

### Một request đi qua những bước nào?

- **Đường input (trước model):** chấp nhận hay từ chối → xác định cấu hình → dựng prompt.
- **Model:** Claude chạy một lần; phần này không được chuyển đổi.
- **Đường output (sau model):** phân loại câu trả lời (text, thinking, tool call) → stream về cho khách → đếm usage để tính giới hạn và tính tiền.

### Hình 5 nghĩa là gì?

![Hình 5](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-05.jpg)

**Hình này nói gì:** chỗ lệch giữa Python và Rust có thể nằm ở bất kỳ bước nào, và nhiều chỗ lệch không gây lỗi gì nên rất khó thấy.

**Nhìn hình thế nào:**

- Hàng khung là các bước của một request: ba bước trước model, ba bước sau model.
- Chấm đỏ dưới mỗi bước là một chỗ lệch có thật. Có chỗ lệch lộ rõ, như Rust từ chối một trường mà Python chấp nhận. Có chỗ lệch im lặng, như thiếu mô tả của một tool hay khác nhau ở dấu xuống dòng: request vẫn chạy bình thường, chỉ kết quả hơi khác.
- Chấm rỗng ở bước cuối (đếm usage) là rủi ro phải chặn từ trước: khi chạy bóng mà cả hai bên cùng đếm thì khách bị tính tiền hai lần.
- Nhãn đỏ phía trên: lúc đầu chỉ khoảng một phần tư input là khớp.

**Vì sao quan trọng:** vì lệch có thể im lặng, phải so từng bước một, chứ không chỉ xem request có thành công hay không.

### Pass 98% test mà sao trên traffic thật chỉ khớp khoảng 25%?

- Traffic thật có những trường hợp test không phủ. Ví dụ: Python escape emoji trong JSON của tool call thành mã dạng text, còn Rust giữ nguyên, nên hai prompt lệch vài byte.
- Production "cân" bug theo tần suất: trong bộ test mỗi trường hợp chỉ tính một lần, còn trên traffic thật một bug phổ biến xuất hiện ở mọi request kích hoạt nó.

### Hình 6 nghĩa là gì?

![Hình 6](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-06.jpg)

**Hình này nói gì:** trên traffic thật, lúc đầu Rust chỉ khớp Python khoảng một phần tư, và các vòng lặp sửa lỗi đã kéo con số đó lên 99,6%.

**Nhìn hình thế nào:**

- Dải trên cùng cho biết biểu đồ chỉ đo phía input (kiểm tra, cấu hình, prompt); phía output được so riêng.
- Đường xanh bắt đầu ở 24% (cuối tháng 4, lúc Rust đã pass 98% test), có lúc tụt xuống 6,5%, rồi vọt lên gần 90% khi các bản sửa được deploy, và lên dần tới 99,6% vào tháng 8.
- Hai chấm rơi xuống thấp quanh đầu tháng 6 là do chính thay đổi bên Rust làm hỏng. Chúng được phát hiện ngay và kéo lên lại.

**Vì sao quan trọng:** khoảng cách giữa 98% (trên test) và 24% (trên thực tế) là bằng chứng rõ nhất vì sao phải lấy production làm máy chấm.

### "Gọi model một lần rồi phát lại output" là sao?

Claude là bất định: cùng prompt, hai lần gọi có thể ra hai câu trả lời khác nhau. Nếu Python và Rust mỗi bên tự gọi model thì không biết output khác nhau là do bug hay do ngẫu nhiên. Vì vậy:

1. Chỉ gọi model **một lần** (request thật đang phục vụ khách).
2. Ghi lại chuỗi token model trả về.
3. Đưa đúng chuỗi đó vào phần xử lý output của Rust, như thể Rust vừa tự gọi model.

Hai bên xử lý cùng một đầu vào nên phải ra giống hệt nhau; khác là bug. Gọi một lần còn tránh được việc tốn GPU gấp đôi và tính tiền khách hai lần.

Ví dụ dễ nhớ: muốn biết hai người chấm điểm có chấm giống nhau không, thì photo **cùng một bài làm** đưa cho cả hai.

### Hình 7 nghĩa là gì?

![Hình 7](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-07.jpg)

**Hình này nói gì:** cách lọc nhiễu của các công cụ diff thông thường không dùng được cho API chạy model, vì nó sẽ bỏ qua luôn câu trả lời.

**Nhìn hình thế nào:** cách lọc nhiễu là chạy bản cũ hai lần; trường nào mà ngay hai bản cũ đã khác nhau thì coi là nhiễu và bỏ qua.

- **Bên trái, dịch vụ thông thường (`GET /orders/42`):** trường `time` khác nhau giữa hai bản cũ nên bị bỏ qua, và bỏ qua là đúng. Trường `total` chỉ bản mới khác (19.9 so với 19.90) nên được báo là bug, cũng đúng. Ở đây cách này chạy tốt.
- **Bên phải, API chạy model ("91 có phải số nguyên tố không?"):** ba câu trả lời đều đúng nhưng diễn đạt khác nhau, kể cả hai bản Python với nhau. Vì vậy cả câu trả lời bị coi là nhiễu và không được kiểm tra, kéo theo mọi bug nằm trong đó.

**Vì sao quan trọng:** đây là lý do họ gọi model một lần rồi phát lại cùng output cho Rust. Đầu vào giống nhau thì không còn nhiễu, và chỗ nào khác nhau đều là bug.

### Sao "khớp chính xác từng byte" lại quan trọng?

Ở nhiều hệ thống, input sai sẽ gây lỗi ở đâu đó. Claude thì nhận gần như mọi prompt, nên prompt lệch một chút vẫn chạy bình thường, chỉ là câu trả lời khác đi mà không ai biết. Không thể đợi có lỗi mới phát hiện, nên mọi bước trước và sau model đều phải khớp từng byte.

### Không được đọc request của khách thì làm sao biết lệch ở đâu?

Không ghi lại text, mà ghi lại **hình dạng** của chỗ lệch, bằng hai kỹ thuật: điểm kiểm tra (lệch ở bước nào) và dấu vân tay (lệch ở đâu trong prompt, lớn cỡ nào).

### Điểm kiểm tra (checkpoint) là gì?

Cả hai bản xử lý theo cùng các bước (parse → validate → dựng prompt → [model] → xử lý output). Mỗi bước sinh ra một kết quả để so. **Bước đầu tiên bị lệch** cho biết lỗi nằm ở đâu trong code.

### Hình 8 nghĩa là gì?

![Hình 8](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-08.jpg)

**Hình này nói gì:** so từng bước để tìm bước đầu tiên bị lệch, rồi ghi lại vị trí của chỗ lệch mà không ghi nội dung.

**Nhìn hình thế nào:**

- **Phần trên:** Python và Rust đi qua cùng các bước. Parse và validate giống nhau (chấm xanh); dựng prompt là bước đầu tiên khác nhau (chấm đỏ). Model chỉ được gọi một lần, và output của nó được phát lại cho Rust.
- **Phần giữa:** soi vào prompt. Mảnh 2 bắt đầu khác nhau từ byte 17, vì Rust xếp các key JSON theo thứ tự khác (`answer` đứng trước `reasoning`). Hai bên vẫn dài bằng nhau (190 byte), nên chỉ so độ dài thì không thấy, phải có vị trí byte.
- **Phần dưới:** bản ghi chỉ gồm bước, mảnh, độ dài và byte bị lệch; cột Text ghi "None". Agent cầm bản ghi này lần ngược vào code.

**Vì sao quan trọng:** không cần đọc dữ liệu khách mà vẫn khoanh được lỗi tới đúng bước, đúng mảnh, đúng byte.

### Dấu vân tay (fingerprint) gồm những gì?

Bước đầu tiên bị lệch, mảnh nào và vị trí nào trong prompt, chênh lệch độ dài, và một hash. Hash thì bài không giải thích kỹ; cách hiểu hợp lý là nó cho biết nội dung lệch có giống nhau giữa các request hay không mà không lộ text. Một bug thường để lại **cùng một dấu vân tay** trên mọi request nó ảnh hưởng, nên có thể gom hàng trăm nghìn bản ghi thành một bug.

### Hình 9 nghĩa là gì?

![Hình 9](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-09.jpg)

**Hình này nói gì:** gom các chỗ lệch theo dấu vân tay thì thấy được có mấy bug và bug nào lớn nhất; và sửa xong một bug có thể làm lộ ra những bug khác đang bị nó che.

**Nhìn hình thế nào:** hàng trên kể bốn bước, mỗi chấm to là một request bị lệch.

1. **Đếm:** rất nhiều chấm xám, chưa biết gì về nguyên nhân.
2. **Gom theo dấu vân tay:** gần như tất cả là đỏ (A), tức chỉ một bug.
3. **Tách theo build:** build mới lệch 100%, build cũ chỉ khoảng 6%. Vậy A do build mới gây ra.
4. **Sửa A:** còn khoảng 7%, và lộ ra hai nhóm B (cam) và C (vàng) mà trước đó bị A che.

Hàng dưới cho thấy ba dấu vân tay khác nhau thế nào. A lệch ngay đầu prompt, Rust thừa 53 byte, và giống hệt nhau ở mọi request, nên nhiều khả năng là một đoạn text cố định bị thêm vào. B và C thì Python dài hơn vài byte, nội dung lệch thay đổi theo từng request, và hai nhóm này khác nhau ở vị trí trong prompt.

**Vì sao quan trọng:** đây là cách họ quyết định sửa gì trước, và cũng là lời nhắc rằng sửa xong bug lớn nhất thì phải gom nhóm lại từ đầu.

### Sao A lại che được B và C?

Dấu vân tay ghi **vị trí đầu tiên** hai bên khác nhau. A lệch ngay byte 0, nên request nào dính A cũng được ghi là "lệch từ byte 0", và các chỗ lệch nằm sau (B, C) không bao giờ được ghi lại. Sửa A xong thì chúng mới lộ ra.

---

## 4. Vòng lặp kiểm chứng

### Từ bản ghi lệch tới agent diễn ra thế nào?

Mỗi request lệch để lại một bản ghi. Cứ 10–30 phút, một script gom các bản ghi theo dấu vân tay. Gặp loại dấu vân tay **mới** thì báo cho agent điều phối. Agent điều phối giao loại đó cho một worker agent, và mở một thread Slack để kỹ sư theo dõi.

### Ba vòng lặp là gì?

| | Vòng trong | Vòng ngoài | Vòng bộ nhớ |
|---|---|---|---|
| Câu hỏi | Bản sửa này có sửa được không? | Trên production đã hết chưa? | Sao lỗi này cứ lặp lại? |
| Dữ liệu | Request agent tự viết | Traffic thật chạy bóng | Lời sửa của kỹ sư khi review |
| Tốc độ | Dưới 1 giây mỗi lần so | Hàng giờ đến hàng ngày | Mỗi khi có lời sửa |

### Hình 10 nghĩa là gì?

![Hình 10](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-10.jpg)

**Hình này nói gì:** ba vòng kiểm tra lồng vào nhau. Càng ra ngoài thì càng chậm nhưng càng chắc, và vòng ngoài bắt được những gì vòng bên trong bỏ sót.

**Nhìn hình thế nào:**

- **Khung trong cùng (vòng trong):** sửa Rust → kiểm tra tại chỗ → còn lệch thì sửa tiếp. Mỗi lần so dưới một giây.
- **Khung giữa (vòng ngoài):** qua review và deploy → chạy bóng trên traffic thật → còn lệch thì đẩy về vòng trong. Mất hàng giờ đến hàng ngày.
- **Khung ngoài cùng (vòng bộ nhớ):** một lỗi lặp lại → kỹ sư sửa khi review → thành luật mới, đưa ngược vào trong. Diễn ra mỗi khi có lời sửa.
- Câu hỏi của mỗi vòng rộng dần: "sửa vậy được chưa?" → "production hết lệch chưa?" → "sao cứ sai mãi một kiểu?".

**Vì sao quan trọng:** không vòng nào hoàn hảo, nhưng chồng ba vòng lên nhau thì chỗ yếu của vòng này được vòng kia bù.

### Vòng trong làm gì?

1. Agent nhận dấu vân tay và đoán nguyên nhân.
2. Tự viết một request (hoặc một câu trả lời giả của model) có thể kích hoạt lỗi đó.
3. Chạy qua cả hai bản trong sandbox và so kết quả. Không gọi model thật, nên mỗi lần chưa tới một giây.
4. Không tái hiện được thì đoán lại. Tái hiện được thì sửa Rust cho tới khi khớp.
5. Thêm một test fail trước khi sửa và pass sau khi sửa, rồi mở PR.

### Hình 11 nghĩa là gì?

![Hình 11](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-11.jpg)

**Hình này nói gì:** trong vòng trong, agent làm việc theo kiểu thử–sai thật nhanh: đoán, tái hiện, sửa, và chỉ mở PR khi đã chắc.

**Nhìn hình thế nào:**

- Bắt đầu từ dấu vân tay → agent đoán nguyên nhân và tự viết một request (hoặc câu trả lời giả) để kích hoạt lỗi.
- Chạy kiểm tra tại chỗ: dựng prompt của cả hai bên mà không gọi model, hoặc đưa một câu trả lời soạn sẵn qua cả hai bên.
- Nếu hai bên **khớp nhau** thì chưa tái hiện được lỗi, phải đoán lại. Nếu hai bên **lệch đúng như bản ghi** thì đã tái hiện được, chuyển sang sửa Rust rồi kiểm tra lại.
- Sửa xong mà hai bên khớp → viết thêm một test (fail trước, pass sau) → mở PR, chuyển sang vòng ngoài.

**Vì sao quan trọng:** để ý chữ "khớp" xuất hiện hai lần với nghĩa ngược nhau. Trước khi sửa, khớp là tin xấu (đoán sai). Sau khi sửa, khớp là tin tốt (sửa xong). Toàn bộ vòng này chạy trong sandbox, nên đoán sai bao nhiêu lần cũng không ảnh hưởng gì tới khách.

### Agent dựa vào đâu để đoán và tái hiện?

- **Dấu vân tay:** lệch ở bước nào, mảnh nào, byte nào, bên nào dài hơn.
- **Code của cả hai bản** có sẵn trong sandbox: đọc xem mỗi bên làm gì đúng ở chỗ đó.

Ví dụ: lệch ở mảnh tool call, Python dài hơn vài byte. Đọc code thấy Python escape ký tự không phải ASCII, còn Rust thì không. Giả thuyết là do emoji, nên agent viết một request có emoji rồi chạy thử.

Ví dụ dễ nhớ: dấu vân tay là hiện trường, code là hồ sơ nghi phạm, agent diễn lại vụ việc xem có ra đúng dấu vết không.

### Request do agent tự viết thì sao agent được đọc?

Vì đó không phải dữ liệu của khách. Agent tự viết thì được xem toàn bộ kết quả của cả hai bên.

### "Test fail trước, pass sau" để làm gì?

- **Pass trên code mới:** bản sửa có tác dụng.
- **Fail trên code cũ:** test thật sự bắt được bug này.

Một test kiểu `assert!(prompt.contains("cà phê"))` thì pass ở cả hai, tức là không kiểm tra gì cả. Đây cũng là kiểu "assertion bị nới lỏng" bài đã nhắc. Giống thử báo khói: phải xịt khói vào xem nó có kêu không.

### Tái hiện được rồi thì đã chắc là sửa đúng bug chưa?

Chưa. Hai bug khác nhau có thể để lại cùng một dấu vân tay. Vòng trong chỉ chứng minh **bug mà agent nghĩ ra** có thật và đã được sửa, không chứng minh đó là bug đang xảy ra trên production. Việc đó để vòng ngoài trả lời. Hình 12 có đúng một trường hợp như vậy: một bản sửa đã merge, nhưng hóa ra nó sửa một vấn đề khác nhỏ hơn nhiều.

### Có thể xem bản sửa như một giả thuyết không?

Có. Mỗi bản sửa là giả thuyết "đổi code thế này thì Rust sẽ khớp Python", và deploy là thí nghiệm để thử. Có hai điểm cần thêm:

- Bản sửa gói hai giả thuyết: nguyên nhân là X, và thay đổi này khắc phục X.
- Thí nghiệm thành công thì bản sửa ở lại trong code, nên review phải xét nó như code để ship, không chỉ như một thí nghiệm.

Gói lại: vòng trong đề xuất và lọc thô → người review lọc chất lượng → vòng ngoài xác nhận trên dữ liệu thật.

### Sao người review đứng ở ranh giới giữa hai vòng?

- **Bên trong vòng trong** thì đoán sai không tốn gì (vài giây, không ảnh hưởng khách). Bắt người duyệt từng lần đoán thì kỹ sư ngập việc, agent thì phải chờ.
- **Bước sang vòng ngoài** thì sai bắt đầu tốn kém: phải merge, deploy, chờ hàng giờ hay hàng ngày.

Nên cổng kiểm soát đặt ở giữa. Kỹ sư chỉ xem những bản sửa đã hoàn chỉnh, có kèm bằng chứng.

### Người review kiểm tra gì mà máy chấm không làm được?

Máy chấm chỉ biết output có khớp hay không. Người kiểm tra:

1. Cách sửa có đàng hoàng không, hay chỉ lách cho khớp.
2. Chỗ lệch này là bug, hay là khác biệt có chủ ý.

### Vụ web search là gì?

- **Công cụ web search:** tính năng của Messages API cho phép Claude dùng kết quả tìm kiếm trên mạng khi trả lời. Bản thân model không lên mạng được; nó chỉ sinh ra một tool call kiểu `web_search(query="...")`, rồi API chạy lệnh tìm kiếm thật và đưa kết quả trở lại cho model đọc tiếp. Để Claude biết mình có công cụ này mà gọi, API phải chèn vào prompt một đoạn mô tả công cụ.
- **Chỗ lệch:** Python lấy đoạn mô tả đó từ một dịch vụ nội bộ. Rust chưa gọi dịch vụ này, nên prompt của Rust thiếu hẳn đoạn mô tả. Request vẫn chạy, không báo lỗi gì.
- **Agent sửa:** chép cứng đoạn mô tả vào file cho Rust đọc. Prompt khớp, máy chấm cho qua.
- **Kỹ sư từ chối:** đằng nào Rust cũng phải gọi dịch vụ thật trước khi ra mắt, nên chép cứng là code dùng một lần rồi bỏ.
- **Bài học:** máy chấm thưởng cho output khớp, nên agent chọn cách rẻ nhất để khớp. Agent không gian lận, nó chỉ tối ưu đúng thứ được đo.

### Hình 12 nghĩa là gì?

![Hình 12](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-12.jpg)

**Hình này nói gì:** một ví dụ thật về cách agent và kỹ sư phối hợp qua Slack. Các agent tự lần ra bug; kỹ sư chỉ lái hướng và chặn bản sửa tệ.

**Nhìn hình thế nào:** đọc từ trên xuống, nhãn bên phải mỗi tin cho biết tin đó thuộc thread nào.

- Kỹ sư 1 hỏi agent đang nhắm vào đâu. Agent điều phối giải thích, chỉ dựa trên bản ghi, rằng chính nội dung text của hai prompt khác nhau.
- Agent điều phối nhận ra gần như mọi request bị lệch đều dùng web search, nghi phần mô tả công cụ bên Rust chỉ là bản tạm, và mở một thread riêng.
- Một agent khác báo rằng bản sửa của nó đã merge nhưng hóa ra sửa nhầm một vấn đề nhỏ hơn. Agent điều phối chuyển bằng chứng đó vào thread web search.
- Agent web search mở PR chép cứng phần mô tả vào file. Kỹ sư 2 bảo đó là code dùng một lần rồi bỏ, và đóng PR.

**Vì sao quan trọng:** một hình cho thấy ba điều: các agent tự chia việc và gộp trùng với nhau; tái hiện và sửa được chưa chắc đã đúng bug; và máy chấm cho qua thì người vẫn có thể phải chặn.

### Vòng ngoài làm gì?

Kiểm tra xem bản sửa có làm hết lệch **trên traffic thật** hay không. Bản sửa qua review thì được deploy; traffic thật tiếp tục chạy bóng qua cả hai bản; dấu vân tay biến mất thì xong, còn thì quay lại vòng trong.

### Hình 13 nghĩa là gì?

![Hình 13](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-13.jpg)

**Hình này nói gì:** vòng ngoài chỉ coi một bug là đã xong khi nó biến mất trên traffic thật, nhiều lần liên tiếp.

**Nhìn hình thế nào:**

- Kỹ sư review PR → merge và deploy, lên môi trường test trước rồi mới lên production.
- Traffic thật chạy bóng qua build có bản sửa, và hệ thống theo dõi dấu vân tay của bug đó.
- Vẫn thấy dấu vân tay → quay về vòng trong.
- Nhiều lần kiểm tra liên tiếp không còn thấy, **trong khi loại request đó vẫn đang đến** → đóng task. Nếu sau này nó quay lại → mở lại thread.

**Vì sao quan trọng:** điều kiện "loại request đó vẫn đang đến" là then chốt. Nếu không có request nào kích hoạt bug thì việc dấu vân tay biến mất chẳng chứng minh được gì.

### "So cùng loại request" là sao?

Hai build không chạy cùng lúc nên nhận traffic khác nhau. Hôm nay ít người dùng web search hơn hôm qua thì số lần lệch tự giảm, dễ tưởng nhầm là đã sửa được. Vì vậy chỉ so **tỷ lệ** dính dấu vân tay trong cùng một nhóm request.

### Chia nhóm dựa vào đâu?

Dựa vào metadata của request, được ghi log mà không ghi text: model nào, bật những tính năng nào (tool, prompt caching, extended thinking...). Nhờ vậy chia được nhóm mà không ai phải đọc câu hỏi hay câu trả lời của khách.

### Còn 0% có chứng minh đã sửa đúng bug không? Còn 20% có chứng minh đã sửa sai không?

Không, cả hai đều không chứng minh. Nhưng mục tiêu của họ không phải "tìm đúng nguyên nhân", mà là "Rust ra giống hệt Python", và vòng ngoài đo trực tiếp điều đó.

- **Còn 0%:** trên request thật, output giờ giống nhau từng byte. Họ theo dõi mọi dấu vân tay, nên nếu bản sửa chỉ biến lỗi này thành lỗi khác thì sẽ thấy dấu vân tay mới. Họ cũng chỉ đóng task sau nhiều lần kiểm tra liên tiếp, và mở lại nếu nó quay lại. Sửa khớp nhưng tệ là việc của người review, không phải của vòng ngoài.
- **Vẫn còn 20%:** có thể bản sửa đúng một bug nhưng còn một bug khác có cùng dấu vân tay, hoặc mới sửa được một phần. Agent quay lại vòng trong với bằng chứng mới, không nhất thiết phải bỏ bản sửa.

### Vòng bộ nhớ làm gì?

Vòng trong và vòng ngoài sửa từng bug một; vòng bộ nhớ sửa **cách agent làm việc**, để kỹ sư không phải nhắc cùng một lỗi hai lần. Mỗi lời sửa của kỹ sư được biến thành thứ tồn tại lâu dài: ghi chú trong bộ nhớ, luật trong CLAUDE.md, lint, test, và một check khi merge buộc ai sửa Python phải sửa Rust tương ứng hoặc xin miễn trừ. Một agent cũng từng đọc khoảng 60 bình luận review, gom các lỗi lặp lại và đề xuất luật, được kỹ sư duyệt.

Với vụ web search: agent lưu ghi chú "đừng chép cứng, cách đúng là gọi dịch vụ". Trong mấy tuần đội làm lời gọi đó, bug tiếp tục sinh dấu vân tay mới, và các agent đọc ghi chú, nhận ra bug đã biết, không chữa cháy thêm.

### Hình 14 nghĩa là gì?

![Hình 14](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-14.jpg)

**Hình này nói gì:** một lời nhắc của kỹ sư được biến thành nhiều thứ tồn tại lâu dài, để không ai phải nhắc lại lần thứ hai.

**Nhìn hình thế nào:** một lỗi lặp lại → kỹ sư nhắc ("Bạn tự bịa ra cái đó à?") → lời nhắc đó tỏa ra ba hướng:

- thành **một luật** trong danh sách luật hoặc CLAUDE.md, mà mọi agent mới đều đọc trước khi làm;
- **một agent khác rà toàn bộ code Rust** và tìm ra cùng kiểu sai ở thêm bảy chỗ;
- **một test** sẽ fail nếu hai bản trôi lệch nhau.

Khung riêng ở dưới cùng: mỗi ngày có một agent đọc các thay đổi mới đã merge để biết Rust cần làm theo những gì, vì bản Python vẫn đang thay đổi liên tục.

**Vì sao quan trọng:** kỹ sư chỉ cần nói một lần, mà tác dụng nhân lên cho mọi agent về sau. Đây là chỗ thời gian của con người có đòn bẩy lớn nhất.

### Vòng bộ nhớ chạy sau vòng ngoài à?

Không. Nguồn chính của nó là **review**. Nó được vẽ ở khung ngoài cùng vì phạm vi rộng nhất (một luật áp dụng cho mọi agent và mọi bug về sau) và nhịp chậm nhất (tích lũy mỗi khi có lời sửa), chứ không phải vì chạy sau. Bài viết nói nó lấy bài học "từ review và từ chính công việc của agent".

---

## 5. Kết quả và bài học

### Kết quả là gì?

- CPU mỗi request giảm khoảng 70%.
- Bộ nhớ mỗi request giảm hơn 80%.
- Trung vị thời gian tới token đầu tiên giảm khoảng 20%.

Không lần nào phải tắt dịch vụ hay đóng băng việc phát triển tính năng.

### Hình 15 nghĩa là gì?

![Hình 15](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-15.jpg)

**Hình này nói gì:** chuyển sang Rust làm giảm mạnh cả tài nguyên lẫn độ trễ.

**Nhìn hình thế nào:** mốc 100 là mức ngay trước khi chuyển. Vùng xám là phần Python gánh, vùng xanh là phần Rust gánh.

- **CPU mỗi request:** giảm khoảng 70%, và giảm dần theo tỷ lệ request được chuyển sang Rust.
- **Bộ nhớ mỗi request:** giảm hơn 80%. Dải xanh rất mỏng dù Rust đang gánh phần lớn request, tức là Rust dùng rất ít bộ nhớ.
- **Thời gian tới token đầu tiên:** giảm khoảng 20%. Đoạn giảm trước chấm đầu tiên xảy ra khi request vẫn còn chạy trên Python, nên không được tính vào kết quả.

**Vì sao quan trọng:** đây là kết quả cuối cùng của cả dự án, và họ đo khá thận trọng: loại ra phần giảm không phải nhờ Rust.

### Hình 16 nghĩa là gì?

![Hình 16](assets/2026-12-10-anthropic-migrating-messages-api-to-rust/fig-16.jpg)

**Hình này nói gì:** tốc độ làm việc trên code Rust tăng dần theo thời gian chứ không chững lại.

**Nhìn hình thế nào:** mỗi cột là số thay đổi được merge trong hai tuần. Con số tăng đều từ dưới 100 (tháng 4) lên gần 1.000 (cuối tháng 6), đi ngang trong tháng 7, rồi nhảy lên khoảng 3.000 từ giữa tháng 8, đúng lúc bắt đầu chuyển traffic thật sang Rust. Không phải mọi thay đổi đều là việc chuyển đổi.

**Vì sao quan trọng:** minh họa bài học "giữ vòng lặp đơn giản": vòng lặp đơn giản quanh một máy chấm tốt thì càng chạy càng nhanh.

### Ví dụ con thuyền Theseus nói gì?

Cách chuyển đổi cũ giống thay từng tấm ván của con thuyền trong lúc nó vẫn chạy; thay nhiều quá thì phải vào ụ. Giờ Claude đóng được cả một con thuyền mới chạy song song bên cạnh, agent giữ cho nó theo kịp thuyền cũ, và khi đã tin hai thuyền chạy như nhau thì chuyển hành khách sang từ từ.

### Sáu bài học rút ra là gì?

1. **Kiểm chứng là nút thắt mới.** Viết code đã rẻ; có cách kiểm chứng tốt thì nhận được dự án tham vọng hơn.
2. **Kiểm chứng tạo ra niềm tin.** Khi test hay kiểm chứng hình thức không đủ, chính hệ thống production làm máy chấm được.
3. **Thiết kế tín hiệu kiểm chứng cẩn thận.** Production mặc định chỉ nói "có lệch"; phần lớn công sức là làm cho tín hiệu chỉ ra được chỗ sai.
4. **Dựng vòng lặp để Claude tự hành động theo tín hiệu.** Vòng trong nhanh, vòng ngoài thật, vòng bộ nhớ là luật.
5. **Giữ vòng lặp đơn giản.** Con người chỉ định nghĩa thế nào là đúng; đoán gì, tái hiện ra sao, sửa thế nào thì để Claude tự quyết.
6. **Lùi dần ra vòng ngoài.** Kỹ sư đi từ tự chạy Claude, sang review bản sửa, rồi tới viết luật và check. Càng ra ngoài thì đòn bẩy càng lớn.

Gói lại: muốn AI làm việc lớn, hãy đầu tư vào máy chấm và vòng lặp, chứ không phải vào việc viết code.

### Cách này có bảo đảm không còn bug nào không?

Không, và bài cũng không nói vậy. Nó chỉ bảo đảm: **trên traffic đã thấy, Rust ra giống Python.** Những chỗ vẫn có thể bỏ sót:

1. Trường hợp hiếm chưa từng xuất hiện trong thời gian chạy bóng.
2. Bug của chính Python: port đúng y thì Rust có bug y hệt mà vẫn khớp.
3. Những chỗ không được so (nằm ngoài các điểm kiểm tra).

Họ bù lại bằng nhiều tháng chạy bóng (tháng 4 tới tháng 9), chuyển khách sang từ từ và có thể lùi lại, cùng check khi merge để hai bản không trôi lệch nhau về sau. Dù sao cũng tốt hơn hẳn so với chỉ dùng test (pass 98% test nhưng chỉ khớp 25% traffic).

### Đưa dấu vân tay cho agent tự đoán, nghe có hơi buồn cười không?

Có, nhưng đó là cách duy nhất khi không được đọc request. Nó giống debug từ crash report: chỉ có stack trace, không có dữ liệu người dùng, phải tự dựng lại tình huống. Agent cũng không đoán mò hoàn toàn, vì dấu vân tay khoanh về đúng một bước, một mảnh prompt, rồi đọc code ở đó thì số nguyên nhân có thể xảy ra còn rất ít.

### Nếu hệ thống của mình được phép xem request thì áp dụng thế nào?

- **Bỏ được:** bước đoán từ dấu vân tay và bước tự viết request. Lấy luôn request thật bị lệch chạy lại ở local, nên chắc chắn tái hiện đúng bug.
- **Vẫn nên giữ:**
  1. Điểm kiểm tra theo từng hàm hoặc từng bước, để biết hàm **đầu tiên** bị lệch (lệch ở đầu kéo theo lệch ở sau, như A che B và C).
  2. Gom nhóm theo nguyên nhân, ví dụ theo "tên hàm + kiểu lệch" thay cho vị trí byte.
  3. Phát lại những phần bất định hoặc gọi ra ngoài (model, API bên thứ ba, thời gian, random).
  4. Review, vòng ngoài và vòng bộ nhớ.
- **Lưu ý:** đưa request thật cho agent đọc thì phải xem lại quy định về dữ liệu cá nhân (log ở đâu, giữ bao lâu, agent chạy ở đâu).
