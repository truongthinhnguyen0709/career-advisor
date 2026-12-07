# Hướng dẫn trích xuất dữ liệu nghề nghiệp

## Thứ tự nguồn

1. LinkedIn (đang mở trong trình duyệt, hoặc file PDF xuất từ LinkedIn).
2. CV cũ (PDF, DOCX).
3. JD, offer letter, quyết định tăng lương, bảng mô tả công việc.
4. Lời người dùng kể trong chat.

Nguồn sau không ghi đè nguồn trước. Khi có khác biệt, ghi cả hai.

## Đọc LinkedIn trong trình duyệt

Trang profile chính chỉ hiện tóm tắt ("+3 skills", mô tả bị cắt). Mở thêm các trang chi tiết, thay `<slug>` bằng đường dẫn profile:

| Trang | URL | Lấy gì |
|---|---|---|
| Kinh nghiệm | `/in/<slug>/details/experience/` | Công ty, chức danh, loại hình, thời gian, địa điểm |
| Kỹ năng | `/in/<slug>/details/skills/` | Danh sách kỹ năng và kỹ năng đó gắn với vị trí hoặc dự án nào |
| Dự án | `/in/<slug>/details/projects/` | Tên, thời gian, bài toán, giải pháp, kết quả |
| Chứng chỉ | `/in/<slug>/details/certifications/` | Tên, đơn vị cấp, ngày cấp |
| Học vấn | `/in/<slug>/details/education/` | Trường, ngành, năm |

Lưu ý:
- Trang kỹ năng tải dần khi cuộn. Cuộn đến cuối (lặp vài lần, mỗi lần chờ 1–2 giây) trước khi đọc, nếu không sẽ thiếu kỹ năng.
- Mô tả dự án dài bị cắt khi đọc một lần. Đọc từng dự án theo đoạn, ưu tiên phần "Results / Kết quả".
- Chỉ đọc, không bấm nút chỉnh sửa, không đổi cài đặt profile.
- Đọc xong, đưa tab trình duyệt về lại trang profile chính.

## Đọc CV cũ

- Lấy: chức danh và thời gian từng vị trí, các gạch đầu dòng thành tựu (đặc biệt là con số), mục Skills, chứng chỉ, giải thưởng, học vấn.
- Không chép số điện thoại, email, địa chỉ vào Sheet.
- So link LinkedIn trong CV với link profile thật. Khác nhau thì báo người dùng.
- Phân biệt thành tựu với trách nhiệm: gạch đầu dòng chỉ chép lại JD ("Quản trị hệ thống…") là trách nhiệm, đưa vào cột Phạm vi công việc, không đưa vào cột Thành tựu.

## Đọc JD, offer letter

- JD (bảng mô tả công việc): lấy chức danh chính thức, cấp bậc, nhóm cấp bậc, phòng ban, người quản lý trực tiếp, trách nhiệm chính. Ghi vào Phạm vi công việc và Ghi chú của vị trí tương ứng.
- Offer letter: lấy lương, phụ cấp, thưởng, ngày bắt đầu. Ghi vào Income.
- Nếu người dùng nói là offer letter nhưng tài liệu là JD (không có con số lương), nói rõ và hỏi số liệu lương trực tiếp.

## Ánh xạ vào Sheet

| Dữ liệu | Tab | Ghi chú |
|---|---|---|
| Vị trí, thời gian, loại hình | Work_History | Mỗi vị trí một dòng, kể cả cùng công ty |
| Level | Work_History | Ở công ty hiện tại lấy theo thang người dùng cung cấp hoặc JD. Ở công ty cũ, suy ra từ chức danh và ghi "cần xác nhận" ở ô ghi chú header |
| Trách nhiệm, quy mô | Work_History > Phạm vi công việc | |
| Thành tựu có số | Work_History > Thành tựu; Portfolio > Kết quả | |
| Dự án | Portfolio | Gắn công ty theo mục "Associated with" trên LinkedIn |
| Kỹ năng | Skills_Matrix | Bằng chứng = vị trí/dự án mà LinkedIn gắn kỹ năng đó vào |
| Chứng chỉ | Learning_Plan | Trạng thái Hoàn thành; Phục vụ hướng: đề xuất theo Settings, nói rõ là đề xuất |
| Giải thưởng | Work_History > Thành tựu của vị trí tương ứng | |
| Học vấn | Work_History > Ghi chú của vị trí cũ nhất | |
| Lương | Income | Không đưa con số sang tab khác |

## Các mâu thuẫn thường gặp

- Con số thành tựu khác nhau giữa CV và LinkedIn (50% vs 150%).
- Chức danh khác nhau cho cùng một vị trí.
- CV gộp hai vị trí ở cùng công ty thành một.
- Ngày kết thúc lệch một tháng.
- Kỹ năng có trong CV nhưng không có dự án nào chứng minh.

Với mỗi mâu thuẫn: ghi cả hai giá trị kèm nguồn, thêm "cần xác nhận", và đưa vào danh sách hỏi người dùng ở cuối phiên. Riêng con số thành tựu, nhắc người dùng rằng nhà tuyển dụng sẽ đối chiếu CV với LinkedIn.
