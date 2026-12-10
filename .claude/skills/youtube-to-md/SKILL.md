---
name: youtube-to-md
description: Biến một video YouTube thành file Markdown tiếng Việt để đọc lại (tóm tắt + bản dịch đầy đủ lời nói, giải thích từ khó trong [ ], chia theo chương, có timestamp link về video), lưu vào notes/ của repo talks. Dùng khi user đưa link YouTube (youtube.com, youtu.be) và muốn lưu, ghi chú, lấy transcript, tóm tắt hay "chuyển thành md", kể cả khi không nói rõ chữ "note".
---

# YouTube → Markdown note

## 1. Lấy dữ liệu thô

```bash
python3 .claude/skills/youtube-to-md/scripts/fetch_transcript.py "<url>" --out <scratchpad>/<video-id>.txt
```

- Chạy từ thư mục gốc repo. Script gọi yt-dlp qua `uvx` (không cần cài gì). Ghi file thô vào scratchpad, không ghi vào repo.
- Script tự chọn phụ đề: phụ đề người làm (ngôn ngữ gốc) > phụ đề người làm khác > auto-caption ngôn ngữ gốc. Muốn ép ngôn ngữ: `--lang vi|en|ko`.
- Dòng `transcript_track` cho biết loại phụ đề. Nếu là `(auto)` thì transcript không có dấu câu và có thể nghe nhầm từ: khi làm sạch phải tự thêm dấu câu và sửa từ sai dựa trên ngữ cảnh (tên riêng, thuật ngữ, đối chiếu với description).
- Nếu `transcript_track: NONE`: báo user video không có phụ đề. Vẫn có thể tạo note chỉ từ title, description, chapters nếu user muốn. Đừng bịa nội dung.
- Nếu yt-dlp lỗi (video private, giới hạn tuổi, playlist...): báo nguyên lỗi cho user.
- Video dài hoặc dạng tổng hợp (masterclass, compilation, re-upload): trước khi dịch, kiểm tra nội dung có trùng với note đã có trong `notes/` hoặc tự lặp giữa các chương không (so khớp cụm từ trong transcript). Phần trùng thì không dịch lại: dẫn link sang note cũ hoặc chương đã dịch, ghi rõ mốc thời gian đoạn lặp.

## 2. Viết note

**Trước khi viết, đọc [translation-style.md](translation-style.md)** (quy chuẩn dịch: dịch đủ không tóm tắt, giải thích từ khó trong `[ ]`, thuật ngữ, giọng văn, checklist tự biên tập). Note viết hoàn toàn bằng tiếng Việt, không giữ bản tiếng Anh.

Đường dẫn: `notes/YYYY-MM-DD-<slug>.md`. Ngày là ngày lưu (hôm nay). Slug là tiếng Anh/không dấu, ngắn, viết thường, nối bằng `-`, lấy từ tiêu đề video.

Cấu trúc:

```markdown
---
title: "<tiêu đề dịch sang tiếng Việt>"
original_title: "<tiêu đề gốc của video>"
source: youtube
url: https://www.youtube.com/watch?v=<id>
channel: <kênh>
published: YYYY-MM-DD
duration: <mm:ss hoặc h:mm:ss>
saved: YYYY-MM-DD
language: <ngôn ngữ video>
tags: [<3-6 tag ngắn>]
---

# <tiêu đề tiếng Việt>

> <kênh> · <published> · <duration> · [Xem video](<url>)

## Tóm tắt

<3-5 câu tiếng Việt: video nói về gì, kết luận chính.>

## Ý chính

- <5-10 gạch đầu dòng tiếng Việt, mỗi ý kèm timestamp link: ([12:34](https://www.youtube.com/watch?v=<id>&t=754s))>

## Nội dung

### [00:00](https://www.youtube.com/watch?v=<id>&t=0s) <tên chương>

<bản dịch tiếng Việt đầy đủ lời nói trong chương, chia đoạn văn>

### [04:17](...&t=257s) <tên chương tiếp theo>
...
```

Quy tắc phần **Nội dung**:
- Dịch đầy đủ sang tiếng Việt theo [translation-style.md](translation-style.md). Đây là bản đọc, không phải tóm tắt: giữ đủ ý, ví dụ, câu đùa của người nói. Chỉ bỏ từ đệm, câu vấp, lặp vô nghĩa; chia đoạn 3-6 câu theo ý.
- Từ khó (thuật ngữ, tiếng lóng, thành ngữ, tên người/sản phẩm ít người biết) giải thích ngắn trong `[ ]` ngay sau từ đó, ở lần xuất hiện đầu tiên.
- Video có nhiều người nói: dùng nhãn `**Tên:**`, xưng hô thống nhất cả note.
- Chia `###` theo chapters của video. Video không có chapters thì tự chia theo chủ đề, mỗi phần khoảng 5-10 phút, đặt tên mô tả nội dung.
- Mỗi heading có timestamp link. Lấy số giây từ phần `[mm:ss|Ns]` của file thô.
- Bỏ các tag kiểu `[Music]`, `[Applause]` trừ khi có ý nghĩa.
- Video là bài hát hoặc không có lời nói đáng kể: chỉ ghi lời/tóm tắt ngắn, không ép theo cấu trúc trên.

Video dài (transcript trên ~3.000 từ): dịch theo từng phần khoảng 1.200–2.500 từ. Tạo file với frontmatter, tóm tắt, ý chính, rồi thêm lần lượt từng chương. Đọc file thô theo từng đoạn để không bỏ sót nội dung ở giữa. Xong thì tự biên tập 2 lượt theo checklist trong translation-style.md.

## 3. Cập nhật README

Thêm một dòng vào danh sách trong `README.md` (mới nhất ở trên cùng):

```markdown
- YYYY-MM-DD · [<tiêu đề tiếng Việt>](notes/<file>.md) · YouTube, <kênh>
```

Không commit trừ khi user yêu cầu. Cuối cùng báo user đường dẫn file note và loại phụ đề đã dùng (người làm hay auto).
