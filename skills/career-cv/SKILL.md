---
name: career-cv
description: "Tạo CV chuẩn ATS dạng PDF, hai bản tiếng Anh và tiếng Việt, từ dữ liệu trong Google Sheet Career Advisor (Work_History, Portfolio, Skills_Matrix, Learning_Plan). Thông tin liên hệ (SĐT, email, nơi ở, LinkedIn) hỏi qua form popup, không lưu vào Sheet. Dùng skill này khi người dùng nói \"tạo CV\", \"viết CV\", \"làm CV chuẩn ATS\", \"xuất CV PDF\", \"CV tiếng Anh và tiếng Việt\", \"cập nhật CV\", \"làm CV cho vị trí X\", hoặc gửi một JD và muốn CV theo JD đó.\n"
metadata:
  version: "0.3.0"
---

# Tạo CV chuẩn ATS song ngữ (F03, một phần F11)

Load skill `career-framework` trước (gồm quy tắc hỏi bằng form popup). Đọc `references/ats-guide.md` trước khi viết nội dung và `references/cv-json-format.md` trước khi dựng file.

Đầu ra: hai file PDF (EN và VI), một cột, chữ thật, mặc định 1 trang nếu dưới 5 năm kinh nghiệm.

Tạo task list với các bước dưới đây.

## Bước 1: Đọc Sheet (không hỏi người dùng)

Tìm Sheet theo career-framework. Đọc mới:
- Settings: tên hiển thị, các hướng, hướng đang dẫn đầu.
- Direction_Scorecard: hướng có tổng cao nhất tháng gần nhất (nếu chưa chốt hướng).
- Work_History: mọi vị trí, Phạm vi công việc, Thành tựu, Kỹ năng, Ghi chú (học vấn nằm ở vị trí cũ nhất).
- Portfolio, Skills_Matrix (cột Bằng chứng), Learning_Plan (chứng chỉ Trạng thái "Hoàn thành").

Tính tổng số năm kinh nghiệm từ Work_History (không cộng trùng các vị trí chạy song song) để quyết định 1 hay 2 trang.

Liệt kê các chỗ cần làm rõ: ô "cần xác nhận", thành tựu "Cần bổ sung số liệu" thuộc vị trí sẽ đưa vào CV, đề xuất chưa rõ đã duyệt chưa.

## Bước 2: Form 1, mục tiêu của CV

Hỏi bằng một form popup (AskUserQuestion), tối đa 4 câu:
1. CV nhắm tới vai trò nào? Lựa chọn: các hướng trong Settings (tối đa 3) và "CV gốc chung". Ghi rõ hướng đang dẫn đầu.
2. Có JD cụ thể không? Lựa chọn: "Không có JD", "Có, tôi dán link hoặc nội dung ở ô tự nhập".
3. Độ dài: "1 trang" và "2 trang", ghi lựa chọn đề xuất theo số năm kinh nghiệm.
4. Ngôn ngữ: "Cả hai (EN + VI)" (mặc định), "Chỉ tiếng Anh", "Chỉ tiếng Việt".

Nếu người dùng gửi JD, đọc JD (WebFetch nếu là link) và rút ra chức danh, 8–12 từ khóa kỹ năng chính.

## Bước 3: Form 2, thông tin liên hệ

Một form popup, 4 câu, mỗi câu có lựa chọn "Không ghi" và nhắc gõ giá trị vào ô tự nhập:
1. Số điện thoại.
2. Email làm việc.
3. Nơi ở: đưa 2–3 thành phố suy ra từ Work_History, chỉ ghi thành phố.
4. LinkedIn: nếu Sheet có link LinkedIn, đưa nó làm lựa chọn đầu.

Nếu Portfolio có link GitHub hoặc trang cá nhân, hỏi thêm ở form 3 (Bước 4) có đưa vào không.

Thông tin liên hệ chỉ dùng để dựng PDF: không ghi vào Sheet, bộ nhớ, tài liệu khác, và không nhắc lại đầy đủ trong tin nhắn trả lời.

## Bước 4: Form 3, làm rõ dữ liệu (chỉ khi cần)

Chọn tối đa 4 chỗ thiếu ảnh hưởng nhiều nhất tới CV mục tiêu (thường là con số của vị trí hiện tại, và mâu thuẫn chức danh/ngày tháng). Mỗi câu nêu rõ thành tựu nào, ở công ty nào. Lựa chọn thường dùng: "Chưa có số, viết không kèm số", "Bỏ ý này khỏi CV", và nhắc gõ con số vào ô tự nhập.

Số người dùng vừa xác nhận: ghi ngược vào Sheet (Work_History hoặc Portfolio) theo career-framework, để lần sau không phải hỏi lại. Không hỏi quá 3 form trong cả phiên; chỗ còn thiếu thì viết không kèm số.

## Bước 5: Viết nội dung

Theo `references/ats-guide.md`:
- Chọn vị trí, dự án, kỹ năng liên quan tới vai trò mục tiêu; vị trí hiện tại và liên quan nhất có 3–5 gạch đầu dòng, vị trí cũ 1–2 gạch.
- Mỗi gạch đầu dòng: động từ + việc + kết quả có số. Chỉ dùng số trong Sheet hoặc người dùng vừa xác nhận. Đề xuất chưa duyệt viết là "đề xuất… dự kiến…".
- Không đưa thu nhập, lương, số Income vào CV.
- Viết bản EN và bản VI độc lập, cùng dữ kiện và số liệu.

Lưu nội dung vào `cv_en.json` và `cv_vi.json` trong thư mục làm việc theo `references/cv-json-format.md`.

## Bước 6: Dựng PDF và kiểm tra

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/skills/career-cv/scripts/build_cv.py cv_en.json CV_<Ten>_<Role>_EN.pdf --max-pages <1|2>
python3 ${CLAUDE_PLUGIN_ROOT}/skills/career-cv/scripts/build_cv.py cv_vi.json CV_<Ten>_<Role>_VI.pdf --max-pages <1|2>
```

Nếu không tìm thấy `${CLAUDE_PLUGIN_ROOT}`, tìm `build_cv.py` trong thư mục plugin đã cài. Cần Python và `reportlab` (`pip install reportlab` nếu thiếu).

- Exit code 2 (quá số trang): cắt nội dung theo ats-guide (bỏ gạch ít liên quan trước), không thu nhỏ chữ dưới 9.5.
- Chạy đủ 6 bước "Kiểm tra trước khi giao" trong ats-guide: `pdftotext -layout`, tìm chuỗi cấm, đếm trang, xem ảnh trang đầu, đối chiếu số liệu giữa hai bản.

## Bước 7: Giao file

- Gửi hai PDF bằng SendUserFile.
- Trả lời ngắn: vai trò mục tiêu, số trang, 2–3 điểm mạnh được đưa lên đầu, các ý đã viết không kèm số (để người dùng bổ sung sau).
- Hỏi bằng form popup một câu: "Giữ nguyên", "Chỉnh nội dung (ghi ở ô tự nhập)", "Làm thêm bản cho vai trò khác".
- Nếu Settings > Open to work = Có, nhắc ghi tên file vào cột Phiên bản CV của tab Applications khi nộp.

Không ghi thông tin liên hệ hay nội dung CV vào Sheet.
