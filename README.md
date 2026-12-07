# Career Advisor (v0.3)

Claude làm cố vấn nghề nghiệp cho bạn, dựa trên dữ liệu bạn ghi mỗi tháng trong một Google Sheet. Mục tiêu: chốt được một hướng nghề bằng dữ liệu thay vì cảm giác, và không học lan man.

Mọi lời khuyên đều xét theo 3 câu hỏi: bạn có **thích** việc đó không, bạn có **giỏi** việc đó không (có kết quả, được nhờ lại), và **thị trường có cần** không (có tuyển, có trả tiền).

## Cần gì

- Connector **Google Sheets** và **Google Drive** đã bật trong Claude.
- Profile LinkedIn (mở trong trình duyệt có Claude in Chrome, hoặc file PDF xuất từ LinkedIn), CV cũ nếu có.
- Khoảng 30 phút cho lần đầu.

## Bắt đầu trong 30 phút

1. **Cài plugin** này.
2. **Mở một Google Sheet trống** (hoặc để Claude tạo mới) và gửi link cho Claude kèm câu: *"Bắt đầu Career Advisor, đây là LinkedIn và CV của mình."* Gửi kèm CV, JD hoặc offer letter nếu có.
3. **Trả lời vài câu hỏi** về các hướng nghề bạn đang cân nhắc, thang level ở công ty, ngày muốn check-in.
4. **Tự chấm các ô vàng** trong tab Skills_Matrix (Claude không chấm thay bạn).
5. **Đồng ý đặt lịch** check-in hằng tháng khi Claude hỏi.
6. Nói *"Nhận xét Sheet của mình"* để nhận bản đánh giá đầu tiên.

## Các skill

| Skill | Khi nào dùng | Câu nói mẫu |
|---|---|---|
| career-setup | Lần đầu dựng Sheet | "Bắt đầu Career Advisor", "Đây là LinkedIn và CV, dựng Sheet đi" |
| career-update | Bất cứ lúc nào có thêm thông tin: file mới, công việc cũ, dự án, thành tựu, chứng chỉ, tăng lương, đổi việc. Claude tự phân phối vào đúng tab | "Career update", "Cập nhật thành tựu này", "Bổ sung công việc cũ", "Đây là file X, cập nhật giúp" |
| career-checkin | Mỗi tháng một lần, khoảng 15 phút | "Check-in tháng này" |
| career-review | Đầu mỗi quý, hoặc khi muốn nhìn lại | "Nhận xét Sheet của mình", "Mình đang tiến bộ hay đứng yên?" |
| learning-gate | Trước khi đăng ký khóa học, sách, chứng chỉ | "Mình muốn học X" |
| career-cv | Cần CV mới hoặc CV cho một vị trí cụ thể | "Tạo CV chuẩn ATS", "Làm CV cho vị trí X" (kèm JD nếu có) |
| career-framework | Kiến thức nền, các skill khác tự dùng | "3 vòng tròn chấm thế nào?" |

Mỗi khi Claude cần thêm thông tin từ bạn (điểm năng lượng, con số kết quả, thông tin liên hệ…), câu hỏi hiện dạng form popup để bạn bấm chọn hoặc gõ nhanh.

## Google Sheet gồm những gì

9 tab: Settings, Work_History, Monthly_Log, Income, Skills_Matrix, Direction_Scorecard, Learning_Plan, Portfolio, Applications. Chi tiết từng cột ở `skills/career-framework/references/sheet-schema.md`.

Tab Settings giữ mọi thông tin riêng của bạn (tên, các hướng đang cân nhắc…). Các skill không ghi cứng thông tin cá nhân nào, nên bạn có thể đưa plugin này cho bạn bè dùng với Sheet của họ.

## Riêng tư

- Dữ liệu chỉ nằm trong Sheet của bạn.
- Số liệu thu nhập không được chép ra tài liệu, tin nhắn hay bộ nhớ nào khác, kể cả CV.
- Thông tin liên hệ (SĐT, email, nơi ở) chỉ hỏi qua form khi tạo CV và chỉ nằm trong file PDF, không ghi vào Sheet hay bộ nhớ.
- Claude không nộp hồ sơ, không gửi tin nhắn, không đăng nhập thay bạn.

## Ghi chú kỹ thuật

- Sheet dùng locale tiếng Việt (`vi_VN`) phải viết công thức với dấu `;`. Skill tự kiểm tra locale lúc setup.
- Business requirements đầy đủ: `docs/BRD-SRS.md`.

## Lộ trình

v0.3 thêm skill career-update: đưa file hoặc kể thêm về mình bất cứ lúc nào, Claude tự tách và ghi vào đúng tab, gộp với dữ liệu cũ, hỏi xác nhận trước khi ghi. career-setup giờ chỉ lo dựng Sheet lần đầu.

v0.1 gồm phần nền tảng và vòng lặp hằng tháng. v0.2 thêm form popup cho mọi câu hỏi và skill career-cv (CV PDF chuẩn ATS, tiếng Anh và tiếng Việt; cần Python và reportlab). Các bản sau dự kiến thêm: viết lại LinkedIn (phần còn lại của F03), case study portfolio (F08), chuẩn bị kỳ review xin lên level (F15), và nhóm ứng tuyển khi open to work: chấm JD, chỉnh CV theo JD, luyện phỏng vấn, đánh giá offer (F10–F13, F16).

Các skill trong v0.1 được rút ra từ một lần chạy thật (dựng Sheet và nhập LinkedIn, CV). Check-in, review quý và gác cổng học tập cần chạy thử 1–2 tháng trước khi chia sẻ rộng.
