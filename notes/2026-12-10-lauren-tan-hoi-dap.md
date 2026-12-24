---
title: "Hỏi đáp: cách Lauren Tan làm việc với agent"
source: qa
about:
  - 2026-12-10-lauren-tan-masterclass-trust-agents.md
  - 2026-12-10-lauren-tan-ai-agents-ship-prs.md
saved: 2026-12-18
tags: [ai-agents, verification, skills, pstack, ci, hoi-dap]
---

# Hỏi đáp: cách Lauren Tan làm việc với agent

> Hỏi đáp để đọc lại hai video của Lauren Tan: [buổi học chuyên sâu](2026-12-10-lauren-tan-masterclass-trust-agents.md) (với Colin, gọi tắt là **masterclass**) và [buổi phỏng vấn với Matt](2026-12-10-lauren-tan-ai-agents-ship-prs.md) (gọi tắt là **phỏng vấn**). Mỗi câu hỏi là một tiêu đề, nên có thể nhảy thẳng tới bằng mục lục (outline) của editor. Link thời gian dẫn về đúng đoạn trong video.

## Bản đồ

1. **Tổng quan:** cách Lauren đi từ canh từng agent tới để agent tự merge, và các bước chị hướng dẫn.
2. **Kiểm chứng:** cho agent tự chạy app; trace, heap snapshot; điều khiển Chrome; feature map; ảnh bằng chứng.
3. **Skill:** biến mỗi lỗi của agent thành một skill.
4. **Khi có lỗi nghiêm trọng:** chị phòng và xử lý thế nào.

---

## 1. Tổng quan

### Tóm lại, Lauren làm thế nào để tin agent tới mức cho nó tự merge?

1. **Dạy agent tự kiểm chứng trước tiên** ([masterclass 04:05](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=245s)). Agent tự chạy app, lấy trace và heap snapshot, điều khiển app qua CDP hoặc trình giả lập. Khi agent tự kiểm tra được kết quả, chị không còn là người chạy thử và dán ảnh lỗi cho nó. Bước này không làm code đẹp hơn, nhưng giúp code chạy đúng.
2. **Viết feature map đi kèm skill kiểm chứng** ([masterclass 09:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=595s)). File này chỉ cho agent cách tới từng tính năng: đi qua giao diện thế nào, phím tắt gì, selector DOM nào. Có nó, agent xử lý được cả báo lỗi chỉ gồm một ảnh chụp màn hình và mấy dấu "???".
3. **Gặp lỗi nào của agent thì viết skill cho lỗi đó** ([masterclass 12:57](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=777s)). Bộ pstack hình thành dần theo cách này.
4. **Bảo trì skill bằng eval** ([masterclass 16:02](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=962s)). Agent điều phối đặt thang chấm điểm, sub-agent làm bài thử mà không biết mình đang bị chấm, một agent giám khảo dùng mô hình khác chấm lại để tránh thiên vị, rồi `/loop` lặp tới khi đạt 10/10.
5. **Làm ở máy local trước, cloud sau** ([masterclass 22:07](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1327s)). Ở local còn quan sát được agent. Khi đã tin nó mới đưa lên cloud và tự động hóa. Nhảy thẳng lên hàng trăm agent chỉ đốt token.
6. **Viết lại codebase cho hợp với agent** ([masterclass 26:12](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1572s)). Hơn 600 PR để chuyển Grokbot sang kiến trúc Dune, kiểu "Next.js cho Electron" thiết kế cho agent viết. Mỗi feature nằm gọn trong một thư mục. Nguyên tắc: đường ngắn nhất cũng là đường đúng nhất, vì agent luôn tìm cách làm nhanh nhất.
7. **Dựa vào ràng buộc cứng, không dựa vào ràng buộc mềm** ([masterclass 36:26](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2186s)).
   - Ràng buộc cứng làm CI báo đỏ: cấm `useEffect`, cấm comment, CI kiểm tra import giữa thư mục main và renderer, lint, cảnh báo của compiler.
   - Rule, skill, BugBot và style guide chỉ là lớp mềm, agent vẫn có thể quên.
8. **Ràng buộc nào phải nhắc khi review thì biến thành luật** ([masterclass 43:35](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2615s)): chuyển thành lint rule hoặc lỗi CI, hoặc sửa để vấn đề không xảy ra được nữa.

Ngoài ra, chị cho agent chia việc thành nhiều PR nhỏ, mỗi PR làm một việc, để lịch sử Git dễ đọc và dễ revert. Chị coi kỹ sư như bếp trưởng: việc chính là sắp xếp căn bếp (tức môi trường làm việc) và giao việc, không tự nấu từng món.

**Kết quả:** khoảng 1.000 PR một tháng, agent tự merge, chị chỉ xem lại trên main. PM và designer cũng tự ship được tính năng mà không làm Grokbot chậm đi.

### Lauren hướng dẫn làm theo những bước nào?

Các bước dưới đây lấy chủ yếu từ buổi phỏng vấn. Mỗi bước dựa trên bước trước; chị nhấn mạnh không được nhảy cóc: phải tin được một agent rồi mới tăng lên nhiều agent.

**Giai đoạn 1: tin được một agent**

1. **Tìm chỗ mình đang làm nút thắt** ([phỏng vấn 04:05](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=245s)). Lauren gọi mình lúc đó là "proxy bằng thịt": người đứng giữa, chạy app hộ agent rồi đem kết quả về cho nó. Câu nên tự hỏi thường xuyên: "vì sao agent cần mình trả lời câu này?"
2. **Viết skill kiểm chứng trước mọi skill khác** ([phỏng vấn 15:19](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=919s)). Skill này cho agent "tay và mắt": tự chạy app, dùng như người dùng, lấy trace và snapshot. Agent phải thấy được kết quả việc mình làm thì mới tự sửa lặp lại được.
3. **Chuyển phần máy móc thành CLI hoặc script nằm trong skill** ([phỏng vấn 19:22](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1162s)). Việc nào lần nào cũng làm giống nhau thì viết thành code, như mở app, nối CDP, chạy codemod. Agent chỉ giữ phần cần phán đoán. Nếu không, mỗi agent lại tự viết script kiểm chứng theo một kiểu, vừa chậm vừa tốn context.

**Giai đoạn 2: sửa môi trường thay vì canh agent**

4. **Mỗi lỗi của agent thành một luật trong codebase** ([phỏng vấn 29:04](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=1744s)). Câu hỏi chuẩn: "làm sao để chính codebase khiến lỗi này không thể xảy ra?" Câu trả lời thường là một trong các thứ:
   - lint rule chặt;
   - type thu hẹp lại;
   - quy ước kiến trúc: mỗi tính năng một thư mục, không dồn vào "god file", mỗi việc chỉ có một cách làm.
5. **Đào lại lịch sử chat cũ** ([phỏng vấn 59:24](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3564s)). Cho agent đọc lại các transcript cũ, tìm những lần mình phải sửa hoặc can thiệp, rồi đề xuất skill hoặc lint rule mới từ đó. Skill Recall trong pstack ra đời theo cách này.

**Giai đoạn 3: tăng lên nhiều agent**

6. **Nối vòng lặp ngoài** ([phỏng vấn 34:10](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2050s)). Cho agent tự theo dõi Slack, Linear, email, X. Khi có báo lỗi, agent tự phân loại rồi tự tái hiện bằng skill kiểm chứng. Bạn không còn phải tự đi gom thông tin rồi chuyển cho agent.
7. **Dùng agent điều phối cho vòng lặp trong** ([phỏng vấn 39:16](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2356s)). Agent điều phối không tự code, chỉ chia việc cho sub-agent. Các báo lỗi liên quan nên gom vào chung một chỗ thay vì mỗi lỗi một agent, để không làm trùng việc và thấy được nguyên nhân chung.
8. **Chạy routine dọn codebase qua hàng đợi** ([phỏng vấn 47:12](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2832s)). Một agent liên tục tìm mẫu code xấu nhưng không sửa ngay, chỉ ghi vào một tài liệu. Vài ngày sau người xem lại để nhận ra lỗi nào thực chất là cùng một gốc, rồi sửa một lần ở gốc.

**Giai đoạn 4: cho agent tự merge**

9. **Kiểm chứng thật dày trước khi merge** ([phỏng vấn 49:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2954s)). Ở chế độ "full autopilot" của pstack, mỗi PR có nhiều agent kiểm chứng chạy app, bấm khắp nơi (fuzz) để tìm lỗi hồi quy rồi tự sửa. Chế độ này tốn token; muốn rẻ hơn thì giảm còn một agent kiểm chứng.
10. **Review bằng lấy mẫu, sau khi đã merge** ([phỏng vấn 48:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2894s)). Sáng ra xem lịch sử commit và chọn vài PR soi kỹ. Lỗi chỉ xảy ra một lần thì bỏ qua. Lỗi lặp lại ở nhiều agent thì quay về bước 4 để sửa môi trường, chứ không sửa riêng agent nào.

**Lưu ý của chính Lauren:**

- Đi hết lộ trình này **rất tốn công và token**. pstack không phải đường tắt.
- Chỉ nên cho tự merge khi **công việc kiểm chứng được bằng chương trình**. Với thay đổi không quay lại được, như mất dữ liệu, phải cẩn thận hơn nhiều ([phỏng vấn 55:18](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3318s)).
- **Ai cũng nên có "bộ dao" riêng**: lấy skill của pstack hay của Matt làm điểm xuất phát, rồi chỉnh theo quy trình của mình.

---

## 2. Kiểm chứng

### "Dạy agent tự kiểm chứng" nghĩa là gì?

1. **Vấn đề:** agent viết code xong không tự biết code chạy được hay không. Người làm phải tự mở app, thấy lỗi, chụp màn hình hoặc copy lỗi console đưa lại cho agent, rồi chờ nó sửa. Lauren gọi đây là cảnh **con người thành nút thắt**: agent nào cũng phải chờ mình thử, nên không chạy song song nhiều agent được.
2. **Cách giải:** cho agent khả năng **dùng app giống như người dùng thật**. Với app web hoặc Electron, agent điều khiển app qua Chrome DevTools Protocol. Với iOS, agent dùng trình giả lập. Agent cũng tự lấy CPU trace và heap snapshot khi cần đo hiệu năng. Nhờ vậy agent tự chạy, tự thấy lỗi, tự sửa, rồi chạy lại mà không cần người ngồi giữa. Đó là ý "khép kín vòng lặp".
3. **Ví dụ của Lauren** ([masterclass 06:53](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=413s)): tuần đầu ở Cursor, chị phải sửa lỗi hiệu năng của Agent Window khi chưa quen codebase. Chị tự lấy trace, chụp ảnh gửi agent. Agent đoán bừa "chắc do cái này", chị sửa theo thì không phải. Từ đó chị viết skill **control glass** để agent tự chạy Agent Window và tự lấy trace.
4. **Giới hạn:** kiểm chứng chỉ đảm bảo code **đúng** (chạy được, hết bug), không đảm bảo code **tốt** (kiến trúc gọn, dễ bảo trì). Phần "tốt" được giải bằng kiến trúc và CI.
5. **Vì sao làm đầu tiên:** muốn tin agent thì phải có bằng chứng nó làm đúng, và kiểm chứng tạo ra bằng chứng đó. Có bằng chứng thì mới dám để agent chạy một mình, rồi chạy nhiều agent, rồi cho tự merge.

### Trace và heap snapshot là gì?

Đây là hai loại dữ liệu ghi lại trạng thái của chương trình khi đang chạy. Agent đọc chúng để biết thật sự chuyện gì đã xảy ra, thay vì đoán.

1. **Trace (CPU trace):** bản ghi theo thời gian, cho biết trong lúc ghi CPU đã chạy những hàm nào và mỗi hàm mất bao lâu. Lấy bằng tab Performance trong Chrome DevTools: bấm ghi, thao tác trên app, rồi dừng.
   - Dùng để trả lời câu hỏi **"vì sao app chậm, vì sao giật?"**
   - Ví dụ: bấm mở thanh bên thấy giật, trace cho thấy một hàm tính toán chạy mất 120ms trên luồng vẽ giao diện. Muốn mượt 60 FPS thì mỗi khung hình chỉ được 16ms, nên lố như vậy là giật.
   - Flame graph mà Lauren nhắc tới chính là cách hiển thị trace: mỗi hàm là một thanh ngang, thanh càng dài thì hàm chạy càng lâu.
2. **Heap snapshot:** ảnh chụp bộ nhớ ở một thời điểm, cho biết lúc đó có những object nào, chiếm bao nhiêu RAM, và cái gì đang giữ chúng lại không cho giải phóng. Lấy bằng tab Memory trong Chrome DevTools.
   - Dùng để trả lời câu hỏi **"vì sao app ngày càng tốn RAM?"** (rò rỉ bộ nhớ, *memory leak*)
   - Ví dụ: chụp một lần, mở rồi đóng một cửa sổ 10 lần, chụp lần nữa rồi so sánh. Nếu có 10 bản của cửa sổ đó vẫn nằm trong bộ nhớ thì có chỗ đang giữ tham chiếu mà không thả ra.

**Liên quan tới kiểm chứng:** trước đây Lauren tự lấy trace rồi chụp ảnh gửi agent, nên agent chỉ đoán được qua ảnh. Khi có skill, agent tự lấy trace và snapshot, tự đọc số liệu thật, nên tìm ra nguyên nhân thật.

### Agent có thể tự test bằng Chrome không?

Được. Agent có thể tự mở Chrome, bấm, gõ, chụp màn hình, đọc console và lấy trace. Có mấy cách hay dùng:

1. **Chrome DevTools Protocol (CDP):** "cổng điều khiển" có sẵn trong Chrome; chính DevTools cũng dùng cổng này. Lauren dùng cách này: skill control glass nối vào Agent Window (app Electron, bên trong là Chromium) qua CDP, rồi bấm, đọc DOM và lấy trace.
2. **Playwright hoặc Puppeteer:** thư viện bọc CDP cho dễ dùng. Agent viết script kiểu "mở trang, bấm nút này, chờ chữ kia hiện ra, chụp màn hình" rồi tự chạy. Đây cũng là công cụ làm test end-to-end quen thuộc.
3. **MCP server cho trình duyệt:** cắm vào Claude Code hoặc Cursor là agent có sẵn các tool như mở trang, click, chụp ảnh, đọc console, mà không phải tự viết script. Hai cái phổ biến:
   - **Playwright MCP** (của Microsoft).
   - **Chrome DevTools MCP** (của Google). Cái này lấy được cả performance trace.
4. **Extension trình duyệt** (ví dụ Claude in Chrome): agent điều khiển chính Chrome bạn đang dùng, có sẵn tài khoản đã đăng nhập. Tiện để thử thủ công, nhưng ít khi dùng cho kiểm chứng tự động lặp lại nhiều lần.

**Lưu ý theo cách Lauren làm:** có công cụ điều khiển Chrome mới chỉ là một nửa. Agent còn cần biết **tính năng nằm ở đâu và tới đó thế nào**, tức feature map. Nếu thiếu, agent mở được app nhưng cứ loay hoay không tìm ra chỗ cần test.

### Skill feature map là skill nào, và nó giúp gì cho Lauren?

Không có skill nào tên "feature map". Feature map là **file do skill `create-verification-skill` sinh ra**, nằm trong bộ pstack của Lauren. Còn `maintain-verification-skill` giữ cho file đó luôn đúng với app. Mã nguồn công khai ở [cursor/plugins/pstack](https://github.com/cursor/plugins/tree/main/pstack), giấy phép MIT. README ghi tác giả "poteto", chính là nickname của Lauren.

**`create-verification-skill` làm gì:** sinh ra một skill kiểm chứng riêng cho từng dự án, đặt ở `.cursor/skills/verify-<app>/`. Các bước:

1. **Tự tìm hiểu repo, chỉ hỏi người dùng những gì không tự tìm được:** app thuộc loại gì (web, CLI, desktop, API, mobile), chạy bằng lệnh nào, agent điều khiển nó bằng cách nào, lấy được bằng chứng gì (ảnh chụp, log, trace).
2. **Viết `SKILL.md`** gồm các phần: khởi động app, kiểm tra môi trường, điều khiển app, lấy bằng chứng, dọn dẹp.
3. **Tạo feature map ban đầu** cho 3–5 tính năng chính.
4. **Tự chạy thử skill vừa sinh một lượt từ đầu tới cuối.** Câu gốc: *"A generated skill that was never executed is a draft, not a deliverable"* (skill chưa từng chạy thì mới là bản nháp, chưa phải sản phẩm).

**Feature map gồm gì:** một thư mục `features/` có file mục lục `README.md`, mỗi tính năng một file với bốn phần:

- **Sub-features:** tính năng này có những phần con nào.
- **How to get to it (user POV):** người dùng bấm đường nào để tới được tính năng.
- **Driving it with \<harness\>:** cách agent điều khiển nó, dùng selector và lệnh thật lấy từ repo. Skill dặn ưu tiên mốc ổn định như ARIA label hay data attribute, không dùng tọa độ màn hình.
- **Gotchas:** những chỗ dễ sai.

**`maintain-verification-skill` làm gì:** chạy định kỳ để feature map không bị lỗi thời khi code thay đổi.

- Mỗi tính năng giao cho một sub-agent đọc code, tìm chỗ map đã lệch so với code.
- Sau đó agent điều phối chạy thật từng tính năng trên app.
- Kết quả được phân loại:
  - Map ghi sai thì sửa map.
  - Công cụ điều khiển còn thiếu thì sửa skill.
  - Bug của sản phẩm thì chỉ báo lại, không sửa.
- Skill này chỉ sửa file trong thư mục của skill kiểm chứng, không đụng vào code sản phẩm.

**Nó giúp gì cho Lauren** ([masterclass 09:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=595s)):

1. **Agent khỏi mò đường.** Trước khi có map, agent chạy được Agent Window nhưng không biết "thanh bên" hay "tab PR" nằm đâu, cứ grep code và loay hoay. Có map thì agent đi thẳng tới tính năng cần test.
2. **Đọc được báo lỗi mơ hồ.** Ở Cursor nhiều người chỉ gửi một ảnh chụp màn hình kèm "???". Agent đối chiếu ảnh với map để biết đó là tính năng nào, tới đó bằng cách nào, rồi tự tái hiện lỗi.
3. **Agent làm được việc không cần người.** Agent Benny tự nhận báo cáo bug và tái hiện trên cloud nhờ đúng bộ skill điều khiển và map này.

Muốn dùng thử thì cài bằng `npx skills add https://github.com/cursor/plugins --skill create-verification-skill`.

Nguồn: [cursor/plugins – pstack](https://github.com/cursor/plugins/tree/main/pstack), [create-verification-skill (skillselion)](https://skillselion.com/skills/cursor/plugins/create-verification-skill), [maintain-verification-skill (skillselion)](https://skillselion.com/skills/cursor/plugins/maintain-verification-skill). Phần mô tả chi tiết ban đầu lấy từ trang mirror của SKILL.md, sau đó đã đối chiếu với file SKILL.md trên GitHub.

### Feature map có phải là metadata của tính năng không?

Gần đúng, nhưng chưa trúng hẳn. Feature map giống **kịch bản test thủ công kèm hướng dẫn sử dụng** viết cho agent hơn là metadata.

1. **Chỗ giống metadata:** nó mô tả tính năng nằm ngoài code. Mỗi tính năng có tên, ID cho từng phần con và mô tả ngắn.
2. **Chỗ khác:** metadata thường chỉ mô tả, ví dụ tên, người phụ trách, phiên bản, có bật cờ hay không. Feature map thì **chỉ cách làm**:
   - Từ màn hình nào bấm vào đâu để tới tính năng.
   - Agent phải chạy lệnh gì, chọn phần tử bằng mốc nào.
   - Sau mỗi bước phải thấy kết quả gì thì mới coi là đúng.
   - Những bẫy dễ làm sai lần test.
3. **Gần nhất với một test case QA:** mỗi file có điều kiện ban đầu, các bước, kết quả mong đợi và bằng chứng. Mỗi bước ghi theo bộ ba: thao tác của người dùng → lệnh cho agent → kết quả phải thấy. Ví dụ: bấm `New note` → `control-notes browser click --role button --name "New note"` → form `Note editor` hiện ra. Chỉ khác test case thủ công ở chỗ người chạy là agent.
4. **Viết từ góc nhìn người dùng, không phải từ code:** file mục lục dặn không ghi chi tiết cài đặt. Map chỉ ghi đường người dùng đi, mốc ổn định để agent chọn phần tử, trạng thái cần có, lệnh và kết quả nhìn thấy được. Vì vậy nó không phải tài liệu kiến trúc hay sơ đồ code.

**Tóm lại:** metadata trả lời câu hỏi "tính năng này là gì". Feature map trả lời câu hỏi "làm sao tới được tính năng này, điều khiển nó thế nào, và làm sao chứng minh nó chạy đúng".

### Feature map lưu toàn bộ chi tiết từng tính năng, hay chỉ lưu liên kết giữa chúng?

Map lưu **chi tiết của từng tính năng**, không phải sơ đồ liên kết giữa các tính năng. Nhưng chi tiết đó chỉ ở mức người dùng, không có chi tiết code.

1. **Mỗi tính năng là một file đầy đủ.** Ví dụ file `search.md` ghi:
   - 6 phần con của tính năng tìm kiếm: mở, khớp kết quả, mở kết quả, không có kết quả, xóa từ khóa, tìm bằng CLI.
   - 3 đường tới tính năng: nút `Search`, phím `/`, lệnh `notes search`.
   - 10 bước điều khiển, mỗi bước có lệnh chính xác và kết quả phải thấy.
   - 5 bẫy cần tránh, ví dụ kết quả hiện sau một chút debounce [độ trễ chờ người dùng gõ xong] nên phải chờ danh sách kết quả hiện ra chứ không chờ một khoảng thời gian cố định.
2. **File `README.md` chỉ là mục lục kèm quy tắc chung.** Nó có link tới từng file tính năng, mỗi link kèm một dòng mô tả. Ngoài ra nó ghi trạng thái ban đầu chung, quy ước điều khiển và quy tắc bằng chứng.
3. **Không có liên kết giữa các tính năng.** Trong file ví dụ, `search.md` không link sang `create-note.md`. Có chỗ chạm nhau, như mở một kết quả tìm kiếm thì vào trình soạn note, hay hai tính năng cùng dùng dữ liệu mẫu `Quarterly plan`. Nhưng những chỗ đó chỉ được nhắc như một bước hoặc một điều kiện ban đầu, không có phần nào khai báo quan hệ giữa các tính năng.
4. **Không lưu chi tiết code.** Map không có tên component, đường dẫn file hay luồng dữ liệu. Phần đó lấy bằng cách đọc code mỗi lần cần: `maintain-verification-skill` cho sub-agent đọc lại code cho từng tính năng ở mỗi lần chạy, chứ không lưu vào map.

**Tóm lại:** map lưu đầy đủ những gì cần để đi tới, điều khiển và chứng minh từng tính năng từ góc nhìn người dùng. Nó không lưu quan hệ giữa các tính năng và không lưu chi tiết code.

### Feature map có ảnh chụp màn hình không? Ảnh bằng chứng để cho ai xem?

**Feature map không chứa ảnh.** Map là file Markdown thuần. Trong map chỉ có **lệnh chụp ảnh** để agent tự chạy khi kiểm chứng, ví dụ `control-notes browser screenshot --path artifacts/create-note/list.png`. File mục lục `features/README.md` có mục quy tắc bằng chứng (*Proof and skip reporting*), yêu cầu:

- Ghi lại cả thao tác của người dùng lẫn trạng thái sau đó, không chỉ chụp màn hình cuối.
- Bằng chứng giao diện gồm ARIA snapshot [bản chụp cấu trúc giao diện dạng chữ] và ảnh màn hình thấy rõ đó là app nào.
- Bằng chứng CLI gồm lệnh, stdout, stderr và exit code.
- Đường nào không chạy được thì báo là bỏ qua, kèm lệnh đã thử. Không được lấy kết quả của đường khác để nói là đã kiểm chứng.
- Bằng chứng phải được giữ lại sau khi dọn dẹp.

**Ảnh bằng chứng không phải để Lauren ngồi xem.** Mục đích của chị là đưa chính mình ra khỏi vòng lặp. Ảnh có ba công dụng:

1. **Cho agent tự xem.** Model đọc được ảnh, nên sau khi thao tác, agent chụp màn hình rồi tự nhìn xem kết quả có đúng không. Lauren kể trước khi có skill kiểm chứng, chị phải tự mở app, chụp lỗi rồi dán cho agent, và chị thành nút thắt cổ chai ([masterclass, đoạn ngay trước 09:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=595s)). Có skill kiểm chứng thì agent tự làm phần đó.
2. **Chống agent báo đã xong khi chưa làm.** Không có bằng chứng thì không được báo pass.
3. **Để lại dấu vết khi cần tra lại.** Khi có chuyện, người hay agent review đều mở ra kiểm tra được. Đây là kho để tra khi cần chứ không phải thứ xem từng PR. Lauren để agent tự merge khoảng 1.000 PR một tháng và chỉ xem lại trên main, nên không thể ngồi xem ảnh của từng PR.

Lưu ý: cả hai video không nói cụ thể ai xem ảnh bằng chứng. Ba ý trên suy ra từ quy tắc trong repo pstack và từ cách Lauren mô tả quy trình của chị.

Nguồn: file ví dụ [feature-map-example](https://github.com/cursor/plugins/tree/main/pstack/skills/create-verification-skill/references/feature-map-example) trong repo pstack (đọc trực tiếp trên GitHub).

### Chi tiết từng tính năng trong map do skill nào tạo ra?

Do hai skill trong pstack tạo ra. Cả hai chỉ chạy khi người dùng gọi bằng lệnh slash, agent không tự gọi được, vì file skill đặt `disable-model-invocation: true`.

1. **`/create-verification-skill` dựng bản map đầu tiên.**
   - Agent tự đọc repo để tìm tính năng từ route, lệnh CLI, menu và tài liệu.
   - Nó viết file cho **3–5 tính năng chính** trước, theo đúng khuôn của file ví dụ: 4 phần, selector và lệnh lấy từ repo thật.
   - Sau đó nó tự chạy thử **một** tính năng từ đầu tới cuối để chứng minh skill dùng được. Các tính năng còn lại để những lần chạy sau.
2. **`/maintain-verification-skill` giữ cho map đúng và đầy đủ dần.** Chạy định kỳ:
   - Mỗi file tính năng giao cho một sub-agent chỉ đọc code, giải thích tính năng chạy thế nào, chỉ ra chỗ map đã lệch so với code (kèm dẫn chứng) và đề xuất một kịch bản test.
   - Agent điều phối rà các thay đổi gần đây trong code để tìm **tính năng người dùng thấy được mà map còn thiếu**. Muốn nói một tính năng bị thiếu thì phải chỉ ra được đường dẫn code cụ thể.
   - Agent điều phối chạy thật **mọi** tính năng trên app, kể cả khi đọc code thấy không có gì lệch.
   - Kết quả được phân loại: map ghi sai hoặc thiếu thì sửa map, công cụ điều khiển chưa làm được thì sửa skill, app lỗi thật thì chỉ báo lại.
   - Mọi chỉnh sửa gom vào **tối đa một PR**, và chỉ gồm những sửa đã chứng minh được.
3. **Map phủ dần từng tính năng:** bản đầu chỉ có vài tính năng chính. Mỗi lần chạy maintain thì sửa chỗ lệch và có thể bổ sung chỗ thiếu.
4. **Phần chưa rõ:** Lauren chỉ nói skill tạo kiểm chứng "khám phá code và dựng nên bản feature map ban đầu", và skill duy trì giữ nó cập nhật ([masterclass 09:55](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=595s)). Chị không kể map của Agent Window ở Cursor có được ai chỉnh tay thêm hay không. Việc skill maintain bổ sung tính năng còn thiếu thế nào cũng chỉ được ghi ngắn gọn trong file skill, chưa có quy trình chi tiết.

Nguồn: [create-verification-skill/SKILL.md](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md), [maintain-verification-skill/SKILL.md](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) (đọc trực tiếp trên GitHub).

---

## 3. Skill

### "Gặp lỗi nào của agent thì viết skill cho lỗi đó" nghĩa là gì?

1. **Cách làm** ([masterclass 12:57](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=777s)): Lauren không thiết kế trước một bộ skill hoàn chỉnh. Lúc đầu chị theo dõi agent rất sát: mở từng tool call, đọc phần suy nghĩ của nó (thinking block), xem nó thật sự đã đọc và làm gì. Khi thấy một **kiểu sai lặp lại**, chị viết một skill để agent không sai kiểu đó nữa. pstack thành hình dần từ những skill như vậy.
2. **Ví dụ trong talk:** chị đưa agent một báo lỗi. Agent tự tin trả lời "chắc chắn là do cái này", nhưng khi mở tool call ra thì thấy nó **chưa hề đọc** đoạn code liên quan, tức là đoán mò. Chị viết thành skill với nội dung đại ý: đừng đoán, hãy đi đọc code thật, dùng nhiều sub-agent để tìm rồi mới kết luận.
3. **Vì sao dùng skill:** Lauren so agent với một kỹ sư giỏi code nhưng mới vào công ty, chưa biết gì về sản phẩm. Muốn người đó làm tốt thì phải hướng dẫn. Skill chỉ là file markdown, nhưng gói được cách làm đúng cho từng tình huống. Theo chị, agent đọc hướng dẫn chất lượng cao ngay từ đầu thì cũng làm việc ở mức tốt hơn.
4. **Vai trò của người** ([masterclass 19:05](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1145s)): chị gọi là làm "tài xế ghế sau". Không ngồi xem agent một cách thụ động mà liên tục đặt câu hỏi: sao nó làm thế này, đáng lẽ phải làm thế nào. Mỗi câu trả lời "đáng lẽ phải…" là một skill mới. Việc này cần gu và khả năng quan sát, nhất là ở giai đoạn đầu.
5. **Vì sao cách này tạo ra niềm tin:** mỗi lỗi đã được viết thành skill thì lần sau không phải sửa tay nữa. Càng ít phải canh, chị càng dám để agent chạy một mình. Sau đó chị dùng eval để chắc rằng agent thật sự làm theo skill, chứ không chỉ hy vọng là nó làm theo.

**Điều rút ra để áp dụng:** đừng vội cài sẵn cả trăm skill của người khác. Hãy xem agent của mình hay sai ở đâu trong codebase của mình, rồi viết skill cho đúng chỗ đó. Lauren cũng khuyên nên fork pstack và chỉnh theo chuẩn kỹ thuật của riêng mình, đừng tin mù quáng vào skill của chị.

---

## 4. Khi có lỗi nghiêm trọng

### Gặp lỗi nghiêm trọng thì Lauren đã làm gì?

Cả hai video đều **không có câu chuyện nào về một sự cố nghiêm trọng cụ thể** mà Lauren phải xử lý. Chị chỉ kể đêm đầu tiên cho agent tự merge, chị rất sợ gây ra một SEV [sự cố nghiêm trọng trên production] ([phỏng vấn 49:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2954s)). Những gì chị nói về lỗi nghiêm trọng là cách phòng trước và xử lý khi lỗi lọt qua:

1. **Lỗi lọt lên main: revert hoặc sửa, rồi thêm luật.** Mỗi sáng chị xem lịch sử commit. Thấy vấn đề thì revert hoặc sửa lại, sau đó thêm lint rule để lỗi đó không lặp lại ([phỏng vấn 49:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2954s)).
2. **PR nhỏ để dễ quay lui.** Chị cho agent chia việc thành nhiều PR nhỏ, mỗi PR làm một việc. Khi có bug thì tìm ra ngay nó nằm ở PR nào và revert riêng PR đó. Chị nói rõ là không muốn bug nằm lẫn trong một PR 40.000 dòng ([masterclass 31:16](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1876s)).
3. **Lỗi tái diễn: sửa kiến trúc, không vá từng lần** ([masterclass 36:26](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2186s)). Agent Window cứ bị tụt hiệu năng vì code lỡ chạy trên luồng vẽ giao diện (renderer thread). Chị gọi đó là "cuộc chiến không hồi kết" nếu chỉ vá từng lỗi. Cách chị làm cho Grokbot:
   - tách thư mục main và renderer;
   - viết CI kiểm tra import để báo lỗi cứng khi code import sai phía.

   Nhờ vậy chị không còn lo "giật mình giữa đêm vì ai đó merge một perf regression" ([masterclass 33:20](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=2000s)).
4. **Chặn trước khi merge.** Ở chế độ full autopilot, mỗi PR có nhiều agent kiểm chứng chạy app, bấm khắp nơi để tìm lỗi hồi quy rồi tự sửa. PR chỉ được merge khi qua được vòng này ([phỏng vấn 49:14](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=2954s)).
5. **Báo lỗi từ người dùng: tái hiện tự động.** Agent Benny tự nhận báo lỗi và thử tái hiện trên máy cloud. Có lần nó xác nhận lỗi đã được sửa trên main, chị chỉ cần phát hành bản build mới thay vì mất cả giờ tự điều tra ([masterclass 22:07](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1327s)).
6. **Thay đổi không quay lại được ("cửa một chiều")** ([phỏng vấn 55:18](https://www.youtube.com/watch?v=6hxp0SpGxz8&t=3318s)): khi Matt hỏi về loại PR có thể làm mất dữ liệu, chị trả lời là tùy vào việc có kiểm chứng được bằng chương trình hay không. Nếu không kiểm chứng chắc chắn được thì chưa thể cho tự merge. Chị cũng thừa nhận chưa có câu trả lời trọn vẹn cho trường hợp này.
7. **Rào chắn kiểu big tech** ([masterclass 26:12](https://www.youtube.com/watch?v=kGXnNfmvhv4&t=1572s)): chị nhắc rằng hạ tầng ở Meta hay Google giới hạn quyền truy cập để thực tập sinh không xóa được database production. Codebase đã có rào chắn như vậy thì agent cũng khó gây hậu quả lớn.

Tóm lại, chị không dựa vào việc phản ứng nhanh khi sự cố xảy ra. Chị chặn lỗi trước bằng kiểm chứng và CI, giữ mọi thay đổi dễ revert, và mỗi lỗi lọt qua thì biến thành một luật cứng mới.
