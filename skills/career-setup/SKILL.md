---
name: career-setup
description: "Thiết lập hệ thống Career Advisor lần đầu: dựng Google Sheet 9 tab, nhập dữ liệu ban đầu từ LinkedIn, CV cũ, JD hoặc offer letter, rồi đặt lịch check-in hằng tháng. Dùng skill này khi người dùng nói \"bắt đầu Career Advisor\", \"setup hệ thống nghề nghiệp\", \"đây là LinkedIn / CV của mình, dựng Sheet đi\", gửi link Google Sheet trống cùng hồ sơ nghề nghiệp, hoặc Sheet bị thiếu tab cần dựng lại. Khi Sheet đã có sẵn và người dùng chỉ muốn bổ sung thông tin, dùng career-update thay vì skill này.\n"
metadata:
  version: "0.3.0"
---

# Thiết lập Career Advisor (F01, F02, F05, F17)

Load skill `career-framework` trước. Đọc `career-framework/references/sheet-schema.md` trước khi tạo hoặc ghi bất kỳ tab nào.

Skill này dùng để dựng hệ thống lần đầu, hoặc dựng lại tab còn thiếu. Khi Sheet đã có Settings và Work_History và người dùng chỉ đưa thêm tài liệu hay thông tin mới (CV, JD, offer, dự án, công việc cũ), chuyển sang skill `career-update`. Mỗi lần chạy, chỉ thêm phần còn thiếu, không ghi đè dữ liệu người dùng đã nhập.

Tạo task list với các bước dưới đây để người dùng theo dõi.

## Bước 1: Kiểm tra kết nối

- Cần connector Google Sheets (đọc, ghi, định dạng) và Google Drive (tạo file, tìm file). Nếu thiếu, dừng lại và nói người dùng bật connector nào, bật xong thì Sheet sẽ được ghi trực tiếp.
- Đọc LinkedIn cần trình duyệt (khi người dùng đang mở profile) hoặc file PDF xuất từ LinkedIn. Không có cả hai thì hỏi người dùng tải PDF lên.

## Bước 2: Tìm hoặc tạo Sheet

- Nếu người dùng gửi link: đọc metadata (tên tab, sheetId, `properties.locale`).
- Nếu chưa có: tạo bảng tính mới trên Drive, tiêu đề "Career Advisor – [tên người dùng]".
- Xác định dấu phân cách công thức theo locale (xem career-framework). Ghi lại để dùng cho mọi công thức.

## Bước 3: Dựng cấu trúc

- Tạo các tab còn thiếu theo đúng thứ tự và tên trong sheet-schema. Nếu tab mặc định của Sheet mới đang trống, đổi tên nó thành `Settings` thay vì tạo thêm.
- Nếu một tab đã tồn tại nhưng cột khác schema, không sửa tự ý. Hỏi người dùng bằng form popup: giữ cấu trúc cũ hay chuyển sang schema.
- Ghi header, công thức cột tổng, định dạng, data validation, độ rộng cột, ô vàng như schema mô tả. Gom vào một lần ghi batch nếu được.
- Đọc lại các ô công thức. Nếu thấy `#ERROR!`, gần như chắc chắn là sai dấu phân cách: viết lại với dấu còn lại.

## Bước 4: Điền Settings

Hỏi bằng form popup theo quy tắc trong career-framework. Đưa sẵn giá trị suy ra từ hồ sơ làm lựa chọn đầu.

Form 1 (4 câu):
1. Tên hiển thị: lựa chọn là tên trên CV/LinkedIn (đề xuất), hoặc gõ tên khác.
2. Thang level ở công ty hiện tại: lựa chọn là thang suy ra từ JD (nếu có); gõ thang khác ở ô tự nhập.
3. Ngày check-in hằng tháng: "Ngày 1 (đề xuất)", "Ngày 15", "Ngày cuối tháng".
4. Đang open to work không: "Không", "Có".

Form 2 (sau khi đọc xong dữ liệu ở Bước 5): 2–3 hướng nghề đang cân nhắc, multiSelect, tối đa 4 vai trò cụ thể đề xuất từ dữ liệu. Nếu người dùng gõ chung chung ("tech, finance, marketing"), đề xuất tách thành vai trò cụ thể và hỏi lại bằng một form nữa.

Đơn vị tiền tệ: suy ra từ quốc gia làm việc trong hồ sơ, ghi vào Settings và nói cho người dùng biết.

## Bước 5: Nhập dữ liệu từ tài liệu

Chi tiết cách đọc từng loại nguồn và cách xử lý mâu thuẫn nằm ở `references/import-guide.md`. Đọc file đó trước khi trích xuất.

Tóm tắt:
- Xác định đúng loại tài liệu trước. Ví dụ: một bảng mô tả công việc (JD) không phải offer letter, nên không có lương. Nếu người dùng gọi nhầm, nói rõ và hỏi xin đúng tài liệu.
- Điền Work_History, Skills_Matrix, Portfolio, Learning_Plan (chứng chỉ đã có), ghi chú học vấn.
- Không tự điền các cột tự đánh giá. Tô vàng để người dùng điền.
- Mâu thuẫn giữa các nguồn: ghi cả hai giá trị và "cần xác nhận".
- Ghi chú nguồn vào ô header A1 của mỗi tab có dữ liệu nhập: "Source: [nguồn], [ngày đọc]".

## Bước 6: Thu nhập (nếu người dùng cung cấp)

- Hỏi theo từng giai đoạn bằng form popup (mỗi giai đoạn một câu, gõ mức lương ở ô tự nhập): nơi làm, mức lương cứng, bao nhiêu tháng, có thưởng hay part-time không.
- Mâu thuẫn "cần xác nhận" ở Bước 5: hỏi bằng form popup, mỗi mâu thuẫn một câu, lựa chọn là hai giá trị kèm nguồn.
- Tách thành từng tháng trong tab Income. Ghi giả định vào cột Ghi chú (ví dụ "giả định bằng mức hiện tại, cần xác nhận").
- Khoản dao động: ghi mức sàn, ghi khoảng vào Ghi chú.
- Không chép số lương sang tab khác, tài liệu khác hay bộ nhớ.

## Bước 7: Kiểm tra

- Đọc lại từng tab vừa ghi. Không được có ô lỗi. Số tháng trong Work_History phải khớp với thời lượng trên LinkedIn/CV.
- Liệt kê các tab thực sự có trong Sheet và đối chiếu với schema.

## Bước 8: Đặt lịch

Đề nghị tạo scheduled task bằng công cụ lên lịch có trong phiên (nếu có):
- Hằng tháng vào ngày check-in: chạy skill `career-checkin` với link Sheet của người dùng.
- Đầu mỗi quý (tháng 1, 4, 7, 10): chạy thêm `career-review`.

Prompt của scheduled task phải tự đầy đủ: ghi link Sheet, tên skill cần chạy, và nhắc giới hạn 15 phút. Chỉ tạo khi người dùng đồng ý. Nếu phiên không có công cụ lên lịch, hướng dẫn người dùng tự đặt nhắc lịch.

## Bước 9: Báo cáo

Trả lời ngắn gọn:
- Đã dựng gì, đã điền bao nhiêu dòng mỗi tab (kèm link Sheet).
- Danh sách "cần bổ sung": vị trí thiếu thành tựu có số, mâu thuẫn cần xác nhận, ô vàng cần tự chấm.
- Một bước tiếp theo: thường là chạy `career-review` để có nhận xét đầu tiên, hoặc bổ sung số liệu cho công việc hiện tại.
