# Career Advisor System: BRD & SRS

Bản dùng chung, đi kèm plugin `career-advisor` v0.1. Không chứa dữ liệu cá nhân của bất kỳ ai.

## 1. BRD: Yêu cầu nghiệp vụ

Hệ thống giúp một người đi làm chốt đúng một hướng nghề nghiệp và phát triển nhanh hơn, với Claude làm cố vấn dựa trên dữ liệu cập nhật hằng tháng.

### Vấn đề

Giai đoạn đầu sự nghiệp, nhiều người có nhiều hướng quan tâm cùng lúc nên học lan man và phát triển chậm. Họ chưa có dữ liệu để thấy mình tiến bộ hay đứng yên, và chưa biết việc nào thật sự hợp với mình.

### Mục tiêu và thước đo

| Mục tiêu | Thước đo | Hạn gợi ý |
| --- | --- | --- |
| CV và LinkedIn hoàn chỉnh | Có CV gốc và profile LinkedIn đã viết lại | Tháng đầu tiên |
| Chốt một hướng chính | Một hướng dẫn đầu Direction Scorecard 2 tháng liên tiếp | Sau 3 tháng |
| Có dự án portfolio công khai | Một case study có kết quả đo được | Sau 3 tháng |
| Phát triển sự nghiệp | Lên level, có offer mới, hoặc thu nhập đạt mức tự đặt | 6–12 tháng |

### Nguyên tắc tư vấn

- Mọi lời khuyên đi qua 3 câu hỏi: **thích** (có năng lượng), **giỏi** (ra kết quả, được nhờ lại), **thị trường cần** (có tuyển, có trả tiền).
- Quyết định dựa trên dữ liệu đã ghi, không dựa trên cảm giác nhất thời.
- Mỗi tháng tối đa 3 việc ưu tiên. Claude phản biện thẳng khi thấy lan man.

### Nguyên tắc thiết kế

- **Scale và chia sẻ được từ ngày đầu.** Tách phần dùng chung (template Sheet, skill, triết lý 3 vòng tròn, use case) khỏi dữ liệu cá nhân.
- Skill không ghi cứng tên, link Sheet hay dữ liệu cá nhân. Skill hỏi các thông tin này ở lần chạy đầu tiên và lưu vào tab Settings.
- Tự dùng 1–2 tháng, thử với 1 người bạn, rồi mới chia sẻ rộng.

### Phạm vi

- **Trong phạm vi:** xây CV, đánh giá scope công việc và thu nhập, xây LinkedIn và portfolio, lộ trình kỹ năng / chứng chỉ / sách, hỗ trợ ứng tuyển khi open to work, đóng gói hệ thống để chia sẻ.
- **Ngoài phạm vi:** nộp hồ sơ hàng loạt tự động, Claude đăng nhập thay, thay thế mentor hay quản lý thật.

### Vai trò

| Ai | Làm gì |
| --- | --- |
| Người dùng | Cập nhật dữ liệu hằng tháng, ra quyết định cuối, duyệt từng hồ sơ trước khi nộp |
| Claude | Phân tích, viết CV và hồ sơ, tra cứu thị trường, nhắc check-in hằng tháng |

### Rủi ro

- Dữ liệu ghi sơ sài thì lời khuyên chung chung. Cách xử lý: log có kết quả bằng số.
- Lập kế hoạch thay cho hành động. Cách xử lý: mỗi tháng đo việc đã làm, không đo kế hoạch.
- Dữ liệu lương công khai ở nhiều nước rất ít, nên so sánh thu nhập chỉ mang tính tham khảo.

## 2. SRS: Chức năng hệ thống

Hệ thống gồm 3 thành phần: Google Sheet làm nơi lưu dữ liệu, các skill của Claude làm quy trình, và scheduled task nhắc hằng tháng.

### Vòng lặp hằng tháng

Scheduled task mở vòng mỗi tháng. Claude hỏi người dùng, ghi vào Sheet, rồi trả về việc cần làm và các tài liệu đầu ra.

### Cấu trúc dữ liệu (Google Sheet)

| Tab | Mục đích | Cột chính |
| --- | --- | --- |
| Settings | Cấu hình cá nhân | Tên, các hướng đang cân nhắc, hướng dẫn đầu, ngày check-in, open to work, đơn vị tiền, dấu phân cách công thức |
| Work_History | Lịch sử công việc | Công ty, vị trí, level, từ–đến, phạm vi công việc, thành tựu có số liệu, kỹ năng đã dùng |
| Monthly_Log | Nhật ký tháng | Tháng, nơi làm, việc đã làm, kết quả đo được, năng lượng (1–5), muốn làm tiếp, học được gì |
| Income | Thu nhập | Tháng, nguồn, lương cứng, thưởng, part-time, tổng |
| Skills_Matrix | Kỹ năng | Kỹ năng, nhóm, năng lực lõi, tự đánh giá (1–5), bằng chứng, mục tiêu, ngày cập nhật |
| Direction_Scorecard | Chấm từng hướng | Tháng, hướng, thích, giỏi, thị trường cần, tổng, ghi chú |
| Learning_Plan | Kế hoạch học | Tên, loại, phục vụ hướng nào, hạn, trạng thái |
| Portfolio | Dự án | Tên, bài toán kinh doanh, giải pháp, kết quả, link |
| Applications | Ứng tuyển | Công ty, vị trí, link JD, ngày nộp, phiên bản CV, trạng thái |

Chi tiết cột, định dạng và công thức: `skills/career-framework/references/sheet-schema.md`.

### Use cases

| # | Khi nào | Người dùng nói | Claude làm | Function | Có trong v0.1 |
| --- | --- | --- | --- | --- | --- |
| UC01 | Bắt đầu hệ thống | Gửi LinkedIn, CV cũ, JD | Dựng Sheet, điền dữ liệu | F01, F02 | Có (career-setup) |
| UC02 | Ngày check-in hằng tháng | (tự kích hoạt) | Hỏi cập nhật, ghi Sheet, chấm lại 3 vòng tròn, đưa 1–3 việc ưu tiên | F04, F05, F06 | Có (career-checkin) |
| UC03 | Muốn học khóa hoặc chứng chỉ mới | "Mình muốn học X" | Gác cổng chống lan man | F14 | Có (learning-gate) |
| UC04 | Thấy một JD hay | Gửi link JD | Chấm độ phù hợp, chỉ ra khoảng trống, chỉnh CV theo JD | F10, F11 | Chưa |
| UC05 | Được mời phỏng vấn | "Mai mình phỏng vấn ở Y" | Luyện câu hỏi sát JD, nhận xét câu trả lời | F13 | Chưa |
| UC06 | Sắp đến kỳ review | "Sắp review rồi" | Lấy thành tựu từ Monthly_Log, so lương thị trường, soạn luận điểm xin lên level | F15 | Chưa |
| UC07 | Nhận được offer | Gửi offer | So với công việc hiện tại theo 3 vòng tròn, gợi ý cách đàm phán | F16 | Chưa |
| UC08 | Xong một dự án | "Xong dự án Z" | Viết case study, cập nhật CV và LinkedIn | F08, F03 | Chưa |
| UC09 | Cuối quý, hoặc muốn nhận xét | "Nhận xét Sheet của mình" | Đánh giá scope, thu nhập, hướng nào đang lên hay xuống | F09, F06 | Có (career-review) |

### Danh sách function

| # | Function | Phase | Trạng thái v0.1 |
| --- | --- | --- | --- |
| F01 | Dựng Google Sheet | 1. Nền tảng | career-setup |
| F02 | Nhập dữ liệu LinkedIn, CV, JD | 1. Nền tảng | career-setup |
| F03 | Viết CV gốc và LinkedIn | 1. Nền tảng | career-cv (CV PDF song ngữ, v0.2); LinkedIn chưa |
| F04 | Check-in hằng tháng | 2. Vòng lặp tháng | career-checkin |
| F05 | Scheduled task hằng tháng | 2. Vòng lặp tháng | career-setup tạo lịch |
| F06 | Direction Scorecard | 2. Vòng lặp tháng | career-checkin, career-review |
| F07 | Lộ trình học | 3. Phát triển | Chưa |
| F08 | Case study portfolio | 3. Phát triển | Chưa |
| F09 | Đánh giá scope và thu nhập | 3. Phát triển | career-review |
| F14 | Gác cổng học tập | 3. Phát triển | learning-gate |
| F15 | Chuẩn bị kỳ review | 3. Phát triển | Chưa |
| F10 | Tìm việc phù hợp | 4. Ứng tuyển | Chưa |
| F11 | Chỉnh CV theo JD | 4. Ứng tuyển | Chưa |
| F12 | Nộp và theo dõi hồ sơ | 4. Ứng tuyển | Chưa |
| F13 | Luyện phỏng vấn | 4. Ứng tuyển | Chưa |
| F16 | Đánh giá offer | 4. Ứng tuyển | Chưa |
| F17 | Template Sheet dùng chung | 5. Chia sẻ | career-setup tự dựng Sheet trống |
| F18 | Đóng gói plugin | 5. Chia sẻ | v0.1 |
| F19 | Hướng dẫn bắt đầu | 5. Chia sẻ | README |

### Yêu cầu phi chức năng

- Google Sheet là nguồn dữ liệu duy nhất. Mọi phiên làm việc với Claude đều đọc từ đây.
- Riêng tư: Sheet chỉ người dùng xem được, số liệu thu nhập không lưu ở nơi khác.
- Mỗi lần check-in không quá 15 phút.
- Mọi lần nộp hồ sơ hoặc gửi tin đều cần người dùng duyệt trước.
- Phase 4 chỉ bật khi Settings > Open to work = Có.
- Dùng chung được: skill không chứa tên, link hay dữ liệu cá nhân; người dùng mới chỉ cần cung cấp link Sheet của họ.
- Người mới thiết lập xong trong 30 phút, theo README.
