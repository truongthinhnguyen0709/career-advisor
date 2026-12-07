# Cấu trúc Google Sheet (9 tab)

Dùng khi tạo Sheet mới, thêm tab còn thiếu, hoặc ghi dữ liệu. Tên tab và tên cột phải giữ đúng như dưới đây để các skill khác đọc được.

Quy ước chung cho mọi tab:
- Dòng 1 là header: nền xanh đậm (RGB 0.122, 0.22, 0.392), chữ trắng, in đậm, font Arial 10, cố định dòng 1.
- Thân bảng: Arial 10, căn trên, xuống dòng tự động.
- Ô người dùng phải tự điền (tự đánh giá) tô nền vàng nhạt (RGB 1, 0.95, 0.6).
- Cột tháng: ghi `YYYY-MM-01`, định dạng `MM/yyyy`.
- Cột tiền: định dạng `#,##0`, đơn vị lấy từ Settings.
- Data validation áp cho cả cột từ dòng 2 trở xuống (không đặt endRowIndex) để dòng mới cũng có.

## 1. Settings

Dữ liệu cá nhân và cấu hình. Skill đọc tab này đầu tiên. Cột: `Khóa | Giá trị | Ghi chú`.

| Dòng | Khóa | Ví dụ giá trị | Ghi chú |
|---|---|---|---|
| 2 | Tên hiển thị | Minh | |
| 3 | Hướng 1 | CRM & Martech Ops | Vai trò cụ thể, không ghi chung chung |
| 4 | Hướng 2 | Data Analyst | |
| 5 | Hướng 3 | FP&A | Có thể để trống |
| 6 | Hướng đang dẫn đầu | | Chỉ ghi khi đã dẫn đầu 2 tháng liên tiếp |
| 7 | Ngày check-in hằng tháng | 1 | |
| 8 | Open to work | Không | Có/Không. Chỉ khi Có mới chạy các việc ứng tuyển |
| 9 | Đơn vị tiền tệ | VND | |
| 10 | Thang level công ty hiện tại | Nhân viên → Chuyên viên → Trưởng nhóm | |
| 11 | Mục tiêu thu nhập/tháng | | Người dùng tự đặt |
| 12 | Dấu phân cách công thức | ; | Ghi tự động lúc setup theo locale |
| 13 | Ngày bắt đầu dùng hệ thống | 2026-11-21 | |

Validation: B8 dropdown `Có, Không`.

## 2. Work_History

`Công ty | Vị trí | Level | Loại hình | Từ | Đến | Số tháng | Phạm vi công việc | Thành tựu có số liệu | Kỹ năng đã dùng | Ghi chú`

- Mỗi vị trí một dòng, mới nhất ở trên. Hai vị trí ở cùng công ty vẫn tách hai dòng.
- `Từ`, `Đến`: ngày đầu tháng, định dạng `MM/yyyy`. Vị trí đang làm ghi `Hiện tại` ở cột Đến.
- `Số tháng` (G2), một công thức cho cả cột:
  - Locale dấu phẩy: `=ARRAYFORMULA(IF(LEN(E2:E), IF(F2:F="Hiện tại", DATEDIF(E2:E, TODAY(), "M"), DATEDIF(E2:E, F2:F, "M")) + 1, ))`
  - Locale dấu chấm phẩy: thay mọi `,` phân cách tham số bằng `;`.
- `Phạm vi công việc`: trách nhiệm và quy mô (báo cáo cho ai, phụ trách hệ thống nào). Dùng cho đánh giá scope.
- `Thành tựu có số liệu`: mỗi thành tựu một gạch đầu dòng (`•`), có số. Thiếu số thì ghi "Cần bổ sung số liệu".
- `Ghi chú`: chỗ ghi các mâu thuẫn giữa nguồn (CV vs LinkedIn), level suy ra, v.v.

## 3. Monthly_Log

`Tháng | Nơi làm | Việc đã làm | Kết quả đo được | Năng lượng (1–5) | Muốn làm tiếp? | Học được gì`

- Một dòng cho mỗi việc đáng kể trong tháng (thường 2–5 dòng/tháng).
- Validation: E là số từ 1 đến 5; F dropdown `Có, Không, Chưa chắc`.
- Cột E và F do người dùng trả lời, Claude không tự điền.

## 4. Income

`Tháng | Nguồn | Lương cứng | Thưởng | Part-time | Tổng | Ghi chú`

- Một dòng mỗi tháng. Có nhiều nguồn cùng tháng thì ghi Nguồn dạng "Công ty A + Công ty B (part-time)".
- `Tổng` (F2), một công thức cho cả cột:
  - Dấu phẩy: `=ARRAYFORMULA(IF(LEN(A2:A), N(C2:C) + N(D2:D) + N(E2:E), ))`
  - Dấu chấm phẩy: `=ARRAYFORMULA(IF(LEN(A2:A); N(C2:C) + N(D2:D) + N(E2:E); ))`
- Khoản dao động (part-time, hoa hồng): ghi mức người dùng xác nhận; nếu chỉ có khoảng, ghi mức sàn và nói rõ trong Ghi chú.
- Dữ liệu điền ngược theo giai đoạn ("5 triệu trong 3 tháng") thì tách thành từng tháng, ghi giả định vào Ghi chú của tháng đầu giai đoạn.
- Ô ghi chú header A1: "Source: user-provided, [ngày]".

## 5. Skills_Matrix

`Kỹ năng | Nhóm | Năng lực lõi | Tự đánh giá (1–5) | Bằng chứng | Mục tiêu (1–5) | Ngày cập nhật`

- Gộp kỹ năng trùng tên (sql/SQL).
- `Nhóm` gợi ý: Data & BI, Lập trình, Automation & No-code, AI, Marketing, Nghiệp vụ & CRM, Tài chính, Kỹ năng mềm. Thêm nhóm khi cần.
- `Năng lực lõi` (cột C): cụm năng lực để tổng hợp về bản thân, khác với `Nhóm` (chia theo loại công cụ). Dropdown 5 giá trị: Xây hệ thống nghiệp vụ, Dữ liệu & pipeline, BI & phân tích, AI & tự động hóa, Nghiệp vụ & giao tiếp. Mỗi kỹ năng thuộc đúng 1 cụm, chọn theo việc kỹ năng đó được dùng nhiều nhất trong cột Bằng chứng. Claude được điền cột này khi thêm kỹ năng mới (không phải cột tự đánh giá).
- `Bằng chứng`: vị trí hoặc dự án cụ thể. Kỹ năng chỉ có trong CV thì ghi "CV (mục Skills), chưa gắn với dự án cụ thể". Không có gì thì ghi "Chưa có bằng chứng".
- Cột D và F: nền vàng, validation số 1–5, người dùng tự điền.
- Ghi chú ô D1: "1 = mới biết, 3 = làm độc lập được, 5 = người khác nhờ hướng dẫn."

## 6. Direction_Scorecard

`Tháng | Hướng | Thích (1–5) | Giỏi (1–5) | Thị trường cần (1–5) | Tổng (/15) | Ghi chú`

- Mỗi tháng một dòng cho mỗi hướng trong Settings (B3:B5).
- Validation: B dropdown lấy từ vùng `Settings!B3:B5` (ONE_OF_RANGE); C, D, E là số 1–5.
- `Tổng` (F2): `=ARRAYFORMULA(IF(LEN(B2:B), N(C2:C) + N(D2:D) + N(E2:E), ))` (đổi `,` thành `;` nếu cần).
- `Ghi chú`: lý do của điểm Giỏi và nguồn tra cứu Thị trường cần.

## 7. Learning_Plan

`Tên | Loại | Đơn vị cấp | Phục vụ hướng | Hạn / ngày hoàn thành | Trạng thái | Ghi chú`

- Validation: B dropdown `Sách, Khóa học, Chứng chỉ`; D dropdown từ `Settings!B3:B5`; F dropdown `Chưa bắt đầu, Đang học, Hoàn thành, Hoãn`.
- Chứng chỉ đã có: Trạng thái "Hoàn thành", cột E là ngày cấp.
- Thứ bị learning-gate cho hoãn vẫn ghi vào đây với Trạng thái "Hoãn" và lý do ở Ghi chú, để không bị hỏi lại mãi.

## 8. Portfolio

`Tên | Công ty | Thời gian | Bài toán kinh doanh | Giải pháp | Kết quả | Link`

- `Thời gian` là chữ, có dấu `'` ở đầu: `'03/2025 – 09/2025`.
- `Kết quả` phải có số; thiếu thì ghi "Cần bổ sung số liệu".

## 9. Applications

`Công ty | Vị trí | Link JD | Ngày nộp | Phiên bản CV | Trạng thái`

- Validation: F dropdown `Đang cân nhắc, Đã nộp, Phỏng vấn, Offer, Từ chối, Rút`.
- Ngày nộp định dạng `dd/MM/yyyy`.
- Chỉ dùng khi Settings > Open to work = Có.

## Thứ tự tab

Settings, Work_History, Monthly_Log, Income, Skills_Matrix, Direction_Scorecard, Learning_Plan, Portfolio, Applications.
