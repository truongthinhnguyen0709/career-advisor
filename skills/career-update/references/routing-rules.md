# Quy tắc phân phối thông tin vào Sheet

Dùng ở Bước 3 của career-update. Mỗi mẩu thông tin đi qua 3 câu hỏi: nó là loại gì, nó vào tab nào, nó đã có trong Sheet chưa.

## 1. Bảng phân loại

| Người dùng đưa | Loại mẩu | Tab đích chính | Tab đích phụ |
|---|---|---|---|
| "Mình từng làm X ở công ty Y từ… đến…" | Vị trí | Work_History (dòng mới) | Skills_Matrix nếu có nêu kỹ năng |
| Trách nhiệm, quy mô, báo cáo cho ai | Phạm vi | Work_History > Phạm vi công việc | |
| Kết quả có số ("giảm 30% thời gian báo cáo") | Thành tựu | Work_History > Thành tựu của vị trí tương ứng | Portfolio > Kết quả nếu thuộc một dự án |
| Kết quả không có số | Thành tựu thiếu số | Work_History > Thành tựu, kèm "Cần bổ sung số liệu" | |
| Dự án (bài toán → giải pháp → kết quả) | Dự án | Portfolio (dòng mới) | Work_History > Thành tựu (1 dòng tóm tắt có số); Skills_Matrix > Bằng chứng |
| Kỹ năng/công cụ đã dùng | Kỹ năng | Skills_Matrix | Work_History > Kỹ năng đã dùng của vị trí tương ứng |
| Chứng chỉ, khóa học đã xong | Học tập | Learning_Plan (Trạng thái Hoàn thành) | Skills_Matrix > Bằng chứng nếu khớp kỹ năng |
| Muốn học / đang học | Học tập | Không ghi. Chuyển sang `learning-gate` | |
| Giải thưởng, được khen, được nhờ hướng dẫn người khác | Thành tựu | Work_History > Thành tựu | |
| Lên level, đổi chức danh trong cùng công ty | Vị trí | Work_History: đóng dòng cũ (Đến = tháng trước), thêm dòng mới | Settings > Thang level nếu thang đổi (chỉ đề xuất) |
| Đổi công ty | Vị trí | Work_History: đóng dòng cũ, thêm dòng mới | Settings: đề xuất cập nhật thang level |
| JD của vị trí hiện tại/cũ | Phạm vi | Work_History > Phạm vi công việc, Ghi chú (chức danh chính thức, cấp bậc) | |
| Offer, quyết định tăng lương, bảng lương | Thu nhập | Income | Work_History > Thành tựu: chỉ ghi "được tăng lương (chi tiết ở tab Income)", không ghi số |
| Việc làm trong tháng hiện tại hoặc tháng trước (báo cáo tuần, workload) | Việc tháng | Monthly_Log | Work_History > Thành tựu nếu có số mạnh |
| Việc của các tháng cũ hơn | Thành tựu / Dự án | Work_History hoặc Portfolio (không ghi ngược vào Monthly_Log) | |
| JD của công ty khác đang muốn ứng tuyển | Ứng tuyển | Applications, chỉ khi Settings > Open to work = Có; nếu Không thì hỏi | |
| SĐT, email, địa chỉ, CCCD, số tài khoản | Riêng tư | Không ghi | |

Một mẩu có thể có nhiều đích. Ghi ở đích chính đầy đủ, ở đích phụ chỉ một dòng tóm tắt hoặc tham chiếu.

## 2. Khóa để phát hiện trùng

| Tab | Khóa | Coi là trùng khi |
|---|---|---|
| Work_History | Công ty + Vị trí | Cùng công ty (bỏ qua viết hoa, "Công ty", "JSC", "Co., Ltd") và thời gian chồng lấn. Chức danh khác nhưng thời gian trùng thì là cùng vị trí, ghi chức danh khác vào Ghi chú |
| Portfolio | Tên dự án | Tên gần giống hoặc cùng công ty + cùng bài toán |
| Skills_Matrix | Kỹ năng | Trùng tên sau khi chuẩn hóa (SQL = sql; Google Sheets = GSheet; Power BI = PowerBI) |
| Learning_Plan | Tên | Cùng tên chứng chỉ + cùng đơn vị cấp |
| Monthly_Log | Tháng + Việc đã làm | Cùng tháng và mô tả cùng một việc |
| Income | Tháng + Nguồn | Cùng tháng và cùng nguồn |
| Thành tựu trong một ô | Nội dung | Cùng con số và cùng việc. Không thêm lại gạch đầu dòng đã có |

## 3. Quyết định hành động

- Không khớp khóa nào → **Thêm dòng mới**.
- Khớp khóa, thông tin mới bổ sung ô đang trống hoặc thêm ý mới → **Bổ sung vào dòng có sẵn** (nối thêm, không thay).
- Khớp khóa, thông tin giống hệt → **Bỏ qua (đã có)**. Vẫn liệt kê trong bảng xác nhận để người dùng thấy.
- Khớp khóa, thông tin khác với giá trị đang có (ngày, con số, chức danh) → **Mâu thuẫn**. Không ghi đè. Sau khi người dùng chọn, ghi giá trị được chọn; nếu "ghi cả hai" thì giữ giá trị cũ và thêm vào Ghi chú: "[giá trị mới] theo [nguồn], cần xác nhận".
- Không rõ thuộc vị trí nào (thành tựu không nói công ty/thời gian): gắn vào vị trí hợp lý nhất theo thời gian/công cụ, ghi "(gắn tạm, cần xác nhận)" và đưa vào câu hỏi trong form.

## 4. Ví dụ

Người dùng gửi: *"Hồi ở công ty ABC (2023) mình làm dashboard Power BI cho phòng sales, giúp họp tuần nhanh hơn 1 tiếng. Tháng này mình vừa lấy chứng chỉ Google Data Analytics."*

| Mẩu | Tab | Hành động |
|---|---|---|
| Dashboard Power BI cho sales, ABC, 2023, tiết kiệm 1 giờ/tuần | Portfolio | Thêm dòng mới (Bài toán, Giải pháp, Kết quả có số) |
| Cùng thành tựu | Work_History > Thành tựu (dòng ABC) | Bổ sung 1 gạch đầu dòng |
| Power BI | Skills_Matrix | Bổ sung Bằng chứng "Dashboard sales tại ABC (2023)", hoặc thêm dòng mới với D, F để trống tô vàng, C (Năng lực lõi) chọn theo sheet-schema.md |
| Google Data Analytics | Learning_Plan | Thêm dòng, Loại Chứng chỉ, Trạng thái Hoàn thành, ngày = tháng này |
| Google Data Analytics | Skills_Matrix > Bằng chứng của "Data analysis" nếu có | Bổ sung |
