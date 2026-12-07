---
name: career-update
description: "Cập nhật nghề nghiệp bất cứ lúc nào: người dùng đưa thêm thông tin về mình (file CV, JD, báo cáo, workload, offer, chứng chỉ, công việc cũ, dự án, thành tựu, hoặc vài dòng kể trong chat), Claude tự tách từng mẩu thông tin, phân loại và ghi vào đúng tab của Google Sheet Career Advisor, gộp với dữ liệu đã có thay vì tạo dòng trùng. Dùng skill này khi người dùng nói \"career update\", \"cập nhật career\", \"cập nhật công tác\", \"cập nhật thành tựu\", \"thêm thông tin này vào Sheet\", \"bổ sung công việc cũ\", \"mình vừa làm xong dự án X\", \"mình có chứng chỉ mới\", \"vừa được tăng lương / lên level\", \"đây là file X, cập nhật giúp\", hoặc gửi file/mô tả về bản thân khi Sheet đã được dựng sẵn.\n"
metadata:
  version: "0.3.0"
---

# Career update: đưa thông tin vào, Claude tự phân phối

Load skill `career-framework` trước. Đọc `career-framework/references/sheet-schema.md`, `career-setup/references/import-guide.md` (cách đọc từng loại tài liệu) và `references/routing-rules.md` (cách phân loại, gộp, xử lý trùng) trước khi ghi.

Skill này dành cho Sheet **đã dựng**. Nếu không tìm thấy Sheet hoặc Sheet thiếu tab Settings/Work_History, dừng lại và chuyển sang `career-setup`.

Khác với các skill khác:
- `career-setup`: dựng Sheet lần đầu. Không dùng để bổ sung dữ liệu lẻ.
- `career-checkin`: phiên hằng tháng có chấm điểm. `career-update` **không chấm Direction_Scorecard**, không đưa 3 việc ưu tiên, chỉ ghi dữ liệu.

Tạo task list ngắn (Đọc nguồn → Phân loại → Xác nhận → Ghi → Kiểm tra) nếu đầu vào có từ 2 nguồn trở lên hoặc từ 5 mẩu thông tin trở lên.

## Bước 1: Tìm Sheet và đọc trạng thái hiện tại (không hỏi người dùng)

1. Tìm Sheet theo cách trong career-framework. Đọc Settings (hướng nghề, đơn vị tiền, dấu phân cách công thức, thang level).
2. Đọc toàn bộ Work_History, Portfolio, Skills_Matrix, Learning_Plan. Đọc Monthly_Log và Income của 3 tháng gần nhất. Cần chúng để phát hiện trùng.

## Bước 2: Đọc mọi nguồn người dùng đưa

Nguồn có thể là: file đính kèm (PDF, DOCX, XLSX, ảnh), link, file trên Drive, hoặc lời kể trong chat. Một tin có thể chứa nhiều nguồn.

- Xác định đúng loại tài liệu trước khi trích (JD không phải offer letter; báo cáo tuần không phải CV). Gọi nhầm thì nói rõ.
- File workload/báo cáo nhóm: chỉ lấy việc giao cho người dùng (lọc theo tên trong Settings).
- Không chép SĐT, email, địa chỉ nhà vào bất kỳ đâu.

## Bước 3: Tách thành "mẩu thông tin" và phân loại

Tách nguồn thành từng mẩu nhỏ nhất có nghĩa (một vị trí, một thành tựu, một dự án, một kỹ năng, một chứng chỉ, một mức lương, một việc trong tháng). Với mỗi mẩu, quyết định theo `references/routing-rules.md`:

- **Tab đích** (có thể nhiều tab: một dự án có số → Portfolio + Thành tựu của Work_History + Bằng chứng ở Skills_Matrix).
- **Hành động**: `Thêm dòng mới`, `Bổ sung vào dòng có sẵn`, `Bỏ qua (đã có)`, hoặc `Mâu thuẫn (cần xác nhận)`.
- **Dòng đích** nếu là bổ sung: khớp theo khóa trong routing-rules (Công ty + Vị trí, Tên dự án, Tên kỹ năng, Tên chứng chỉ, Tháng + Nguồn).

Quy tắc giữ nguyên từ career-framework: không bịa số, không tự chấm cột tự đánh giá, mâu thuẫn ghi cả hai giá trị.

## Bước 4: Cho người dùng xem bản phân phối và xác nhận

Trước khi ghi, gửi một bảng ngắn (gom theo tab, tối đa ~15 dòng; nhiều hơn thì gom nhóm):

| Tab | Hành động | Nội dung (rút gọn) |
|---|---|---|

Không đưa con số lương vào bảng này; với Income chỉ ghi "N tháng thu nhập từ [nguồn]".

Rồi hỏi bằng **một form popup** (theo quy tắc form trong career-framework), tối đa 4 câu:
1. Ghi theo bảng trên? Lựa chọn: "Ghi tất cả (đề xuất)", "Ghi, trừ vài dòng (gõ dòng cần bỏ ở ô tự nhập)", "Chưa ghi".
2. Mỗi mâu thuẫn quan trọng nhất: một câu, lựa chọn là hai giá trị kèm nguồn, thêm "Ghi cả hai, xác nhận sau".
3. Nếu có thành tựu thiếu số: một câu gộp, lựa chọn "Ghi 'Cần bổ sung số liệu'", "Để sau", nhắc gõ số ở ô tự nhập theo dạng "tên việc: số".

Nhiều mâu thuẫn hơn chỗ trong form thì ghi "cần xác nhận" và đưa vào danh sách cuối phiên, không mở thêm quá 1 form nữa.

Chế độ không có người (scheduled task, không có công cụ form): không ghi gì, gửi bảng phân phối qua tin nhắn và dừng.

## Bước 5: Ghi Sheet

- Ghi theo thứ tự: Work_History → Portfolio → Skills_Matrix → Learning_Plan → Monthly_Log → Income. Gom mỗi tab vào một lần ghi batch nếu được.
- **Thêm dòng**: Work_History giữ thứ tự mới nhất ở trên (chèn đúng vị trí theo ngày, không chỉ nối cuối). Các tab khác nối cuối.
- **Bổ sung vào dòng có sẵn**: chỉ ghi ô cần đổi. Với ô chữ đã có nội dung (Thành tựu, Phạm vi, Bằng chứng, Ghi chú), **nối thêm** dòng mới, không thay thế. Cập nhật `Ngày cập nhật` ở Skills_Matrix.
- Không chạm vào cột tự đánh giá (Skills_Matrix D, F; Monthly_Log E, F). Kỹ năng mới thì để trống và tô vàng hai ô đó, và điền cột C (Năng lực lõi) theo sheet-schema.md.
- Monthly_Log: ghi được Tháng, Nơi làm, Việc đã làm, Kết quả đo được. Năng lượng và Muốn làm tiếp để trống, tô vàng; lần check-in kế tiếp sẽ hỏi.
- Income: theo đúng quy tắc trong sheet-schema (tách từng tháng, ghi giả định). Không chép số lương ra ngoài tab Income.
- Ghi chú nguồn: thêm "Update: [loại nguồn], [YYYY-MM-DD]" vào cột Ghi chú của dòng mới hoặc dòng vừa bổ sung (tab nào không có cột Ghi chú thì bỏ qua).
- Nếu việc thay đổi làm Settings lệch (ví dụ người dùng vừa đổi công ty, thang level mới), đề xuất sửa Settings trong báo cáo cuối, không tự sửa.

## Bước 6: Kiểm tra

- Đọc lại mọi vùng vừa ghi: không có `#ERROR!`, `#REF!`, `#VALUE!`; công thức Số tháng và Tổng vẫn tính đúng.
- Đọc lại cả dòng của mọi ô vừa bổ sung, đảm bảo không mất dữ liệu bên cạnh.
- Không có dòng trùng mới (cùng khóa xuất hiện hai lần).

## Bước 7: Báo cáo

Trả lời ngắn, theo thứ tự:
1. Đã ghi gì: mỗi tab một dòng (thêm N dòng, bổ sung M dòng), kèm link Sheet.
2. Cần bạn làm: ô vàng cần tự chấm, mâu thuẫn còn "cần xác nhận", thành tựu còn thiếu số.
3. Một bước tiếp theo nếu thật sự có (ví dụ: dự án vừa thêm đủ số để viết case study; thông tin mới đáng chạy lại `career-cv`; thay đổi lớn như đổi việc thì gợi ý `career-review`).
