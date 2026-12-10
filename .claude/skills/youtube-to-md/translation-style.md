# Quy chuẩn dịch note sang tiếng Việt

Áp dụng cho mọi note trong `notes/`. Note viết **hoàn toàn bằng tiếng Việt**, không giữ bản tiếng Anh song song.

Nguyên tắc gốc: **trung thành cả về ý lẫn về giọng.** Một câu đúng nghĩa nhưng nghe như dịch máy vẫn là câu dịch hỏng.

## 1. Dịch đầy đủ, không tóm tắt

- Phần **Nội dung** dịch đủ 100%: từng ý, từng ví dụ, từng phép so sánh, từng câu đùa, cả lời người dẫn và câu chuyển ý lặt vặt. Không biến đoạn văn thành gạch đầu dòng, không vì dài mà lược.
- Chỉ bỏ những gì thuần là tiếng ồn của văn nói: từ đệm (*um, uh*), câu vấp, lặp lại vô nghĩa ("I I I think"). Giữ lại từ đệm mang sắc thái ("right?", "you know") ở mức vừa phải: "đúng không?", "bạn biết đấy".
- **Không thêm, không bịa.** Không thêm câu dẫn hay tiêu đề phụ không có trong lời nói, trừ tiêu đề chia phần (`###`) bắt buộc của note. Không lấy nội dung "nhớ được" để lấp chỗ phụ đề bị thiếu.
- Video dài: dịch theo từng phần khoảng 1.200–2.500 từ, viết lần lượt vào file. Không dịch cả bài một lượt.

## 2. Giải thích từ khó: đặt trong `[ ]`

- **Người đọc là developer.** Không chú giải những từ hiển nhiên với dân lập trình: PR, merge, commit, ship, production, agent, sub-agent, skill, prompt, token, context window, orchestrator, CLI, CI, lint, refactor, test, TDD, framework, API, repo, bug, backend, cron job, MCP, markdown, tech lead, React, TypeScript, Git, VS Code, Chrome DevTools, terminal...
- Chỉ chú giải thứ thật sự khó hoặc ít gặp với một developer bình thường: thuật ngữ hẹp (hill climbing, fuzzing, codemod, AST, god file, type narrowing...), tiếng lóng, thành ngữ, ẩn ý, câu đùa, tên người/sản phẩm/sự kiện ít người biết, cách gọi nội bộ công ty (SEV...). Khi đó thêm giải thích ngắn trong ngoặc vuông **ngay sau** từ hoặc câu đó.
  - Ví dụ: "…làm được *hill climbing* [leo đồi: lặp đi lặp lại thay đổi nhỏ, giữ thay đổi nào làm điểm số tốt lên, cho tới khi không cải thiện được nữa]."
- Giải thích ở **lần xuất hiện đầu tiên** trong note; các lần sau không lặp lại.
- Lời giải thích tách bạch khỏi lời người nói: không viết lại câu gốc thành lời giải thích, không đặt lời giải thích vào miệng người nói.
- Giải thích ngắn gọn (thường một câu). Không bình luận, không đánh giá quan điểm của người nói.
- Cũng dùng `[ ]` cho ghi chú về nguồn:
  - Phụ đề bị thiếu: `[Phụ đề bị mất đoạn khoảng mm:ss – mm:ss.]`
  - Phụ đề tự động có vẻ nghe nhầm làm đổi nghĩa: dịch theo ngữ cảnh, ghi `[Phụ đề ghi "…"; theo ngữ cảnh có lẽ là …]`.
  - Tiếng động có ý nghĩa: `[Cười]`, `[Vỗ tay]`.

## 3. Thuật ngữ tiếng Anh

- Giữ nguyên những từ dân trong nghề Việt Nam vẫn nói bằng tiếng Anh: agent, skill, prompt, PR, commit, merge, codebase, lint, CLI, script, framework, bug, test, MCP, token, context window, sub-agent... Viết thường, không in nghiêng.
- Khái niệm có tên tiếng Việt tự nhiên thì dịch sang tiếng Việt, ghi tiếng Anh in nghiêng trong ngoặc đơn **ở lần đầu**: "kiểm chứng (*verification*)", "vòng lặp (*loop*)".
- Tên riêng (người, công ty, sản phẩm, tính năng) giữ nguyên: Cursor, Grokbot, pstack, Cursor Projects.
- Thống nhất cách dịch trong cả note. Bảng gợi ý:

| Tiếng Anh | Dùng |
| :--- | :--- |
| trust ladder | nấc thang niềm tin |
| verification / verify | kiểm chứng |
| loop, inner loop, outer loop | vòng lặp, vòng lặp trong, vòng lặp ngoài |
| environment (của agent) | môi trường |
| guard rails | lan can bảo vệ |
| deterministic / non-deterministic | tất định / bất định |
| judgment | phán đoán |
| coordinator agent | agent điều phối |
| software factory / dark factory | nhà máy phần mềm / nhà máy tắt đèn |
| intent | ý định |

## 4. Giọng văn

- Văn nói thì dịch ra văn nói: câu ngắn, tự nhiên, có thể hơi lủng củng như người ta nói thật. Không biến thành văn nghị luận trau chuốt.
- Ưu tiên chữ thuần Việt, đời thường; tránh Hán Việt kêu không cần thiết.
- Hạn chế danh từ hóa bằng "sự / việc": "vì không kiểm chứng được nên…" thay vì "việc không có sự kiểm chứng khiến…".
- Mỗi từ nhấn mạnh ("cực kỳ", "vô cùng", "hoàn toàn") phải ứng với một từ nhấn mạnh trong lời gốc. Không thêm dấu chấm than.
- Đại từ chung chung (*you*, *one* nghĩa "bất kỳ ai"): ưu tiên lược chủ ngữ, rồi "ta / chúng ta", "người ta", hoặc danh từ cụ thể ("kỹ sư", "người dùng"). Không dùng "mình" làm chủ ngữ chung chung.
- Câu đùa phải vẫn buồn cười bằng tiếng Việt; giữ hình ảnh gốc, giải thích trong `[ ]` nếu khó hiểu.
- Phép thử: đọc to câu tiếng Việt mà không nhìn bản gốc. Không ai nói như thế thì viết lại.

## 5. Xưng hô và trình bày

- Nhãn người nói in đậm: `**Tên:**`. Phụ đề tự động không ghi người nói thì tự suy ra từ ngữ cảnh và ghi chú một lần ở đầu phần Nội dung.
- Xưng hô chọn một lần cho mỗi note và giữ thống nhất. Khi không rõ tuổi hay giới tính của hai bên, dùng "tôi" và "bạn".
- Tiêu đề viết hoa kiểu câu: chỉ viết hoa chữ đầu và tên riêng.
- Trích lời trong lời: ngoặc kép ngoài `"…"`, ngoặc đơn trong `'…'`.

## 6. Tự biên tập 2 lượt trước khi lưu

**Lượt 1, đọc bản Việt mà không nhìn bản gốc:**
- Có câu nào nghe như dịch máy, sai trật tự tiếng Việt?
- Có chồng từ nhấn mạnh hay Hán Việt kêu không cần thiết?
- Câu đùa còn buồn cười không? Xưng hô có thống nhất không?
- Từ khó đã được giải thích trong `[ ]` ở lần đầu chưa?

**Lượt 2, đối chiếu từng đoạn với transcript gốc:**
- Không thừa, không thiếu đoạn nào; không có câu nào không có trong lời gốc (trừ ghi chú `[ ]`).
- Số liệu, tên riêng, mốc thời gian khớp bản gốc.
- Chỗ phụ đề thiếu hay nghe nhầm đã được ghi chú, không tự lấp.
