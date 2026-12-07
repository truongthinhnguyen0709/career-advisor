---
name: career-review
description: "Nhận xét toàn diện về sự nghiệp từ dữ liệu trong Google Sheet Career Advisor: điểm mạnh lặp lại, so sánh các hướng nghề theo 3 vòng tròn, đánh giá scope và xu hướng thu nhập, các rủi ro, và 3 việc ưu tiên. Dùng skill này khi người dùng nói \"nhận xét Sheet của mình\", \"đánh giá sự nghiệp của mình\", \"review quý\", \"mình đang tiến bộ hay đứng yên\", \"hướng nào hợp với mình\", hoặc khi scheduled task đầu quý chạy.\n"
metadata:
  version: "0.3.0"
---

# Nhận xét và đánh giá quý (F09, F06)

Load skill `career-framework` trước, và đọc `career-framework/references/principles.md`.

Đây là phân tích để người dùng đọc, không phải để ghi đè dữ liệu. Chỉ ghi vào Sheet ở Bước 5, và chỉ những gì nêu ở đó.

## Bước 1: Đọc toàn bộ Sheet

Đọc Settings, Work_History, Monthly_Log, Income, Skills_Matrix, Direction_Scorecard, Learning_Plan, Portfolio. Đọc mới, không dựa vào bản đọc cũ trong cuộc trò chuyện, vì người dùng có thể đã sửa.

Ghi nhận tab nào còn trống. Tab trống là thông tin: ví dụ Monthly_Log trống nghĩa là chưa đánh giá được vòng Thích.

## Bước 2: Phân tích

Tính các con số bằng dữ liệu trong Sheet (chạy code nếu cần). Không ước lượng.

1. **Mẫu hình giỏi nhất.** Loại việc nào lặp lại ở nhiều nơi và ra kết quả đo được? Có ghi nhận từ bên ngoài không (tăng lương gắn với dự án, giải thưởng, được nhờ lại)? Tổng hợp Skills_Matrix theo cột Năng lực lõi: số kỹ năng, điểm Tự đánh giá trung bình, số kỹ năng đạt ≥4 mỗi cụm.
2. **So sánh các hướng** theo 3 vòng tròn: lập bảng mỗi hướng với bằng chứng Giỏi, dữ liệu Thích, dữ liệu Thị trường. Nói rõ vòng nào chưa có dữ liệu. Nếu Scorecard đã có nhiều tháng, nêu xu hướng từng hướng (lên, xuống, đứng yên).
3. **Scope và thu nhập** (dùng tab Income và cột Phạm vi công việc):
   - Lương cứng ở việc chính thay đổi thế nào qua các giai đoạn (mức đầu, mức cao nhất, mức hiện tại, % thay đổi).
   - Phần trăm thu nhập đến từ nguồn phụ.
   - Phạm vi công việc rộng lên nhưng lương không đổi là một luận điểm cho kỳ review.
   - So với mục tiêu thu nhập trong Settings (nếu có).
   - So với thị trường: tra cứu web khi là review quý, ghi nguồn, nói rõ chỉ mang tính tham khảo.
4. **Rủi ro**, kiểm tra từng mục trong danh sách "Dấu hiệu lan man" ở principles.md, cộng thêm:
   - Công việc hiện tại thiếu thành tựu có số.
   - Thời gian ở mỗi vị trí (dùng cột Số tháng).
   - Mâu thuẫn dữ liệu còn chưa xác nhận (tìm chữ "cần xác nhận" trong Sheet).
   - Kỹ năng không có bằng chứng.

## Bước 3: Viết nhận xét

Cấu trúc trả lời (dùng tiêu đề ngắn, bảng khi so sánh):

1. **Bạn giỏi nhất ở việc gì:** 1 đoạn, có dẫn chứng từ Sheet.
2. **Các hướng, xét theo dữ liệu:** bảng hướng × bằng chứng × nhận xét. Kết luận dạng giả thuyết nếu chưa đủ 2 tháng Scorecard: "giả thuyết hướng chính là X, cần chấm Scorecard 2 tháng liên tiếp để xác nhận".
3. **Những điểm đáng lo:** gạch đầu dòng, mỗi ý một số liệu.
4. **Tối đa 3 việc ưu tiên:** cụ thể, đo được, có thứ tự.
5. **Câu hỏi làm rõ** (nếu có chỗ thiếu quan trọng, ví dụ lý do một lần giảm lương khi chuyển việc): hỏi bằng form popup sau khi gửi nhận xét, tối đa 4 câu, theo quy tắc trong career-framework.

Nói thẳng. Không khen chung chung. Không dùng thông tin ngoài Sheet trừ khi người dùng vừa nói trong cuộc trò chuyện.

## Bước 4: Đề xuất chỉnh hệ thống (nếu cần)

- Nếu các hướng trong Settings quá rộng ("Tech", "Marketing"), đề xuất tên hướng cụ thể và hỏi bằng form popup có muốn đổi không.
- Nếu Scorecard chưa có dòng nào, đề xuất điểm Giỏi ban đầu cho từng hướng (kèm lý do) và hỏi bằng form popup có muốn ghi vào không. Điểm Thích hỏi theo thang 1–5 trong career-framework.

## Bước 5: Ghi Sheet (chỉ khi được đồng ý)

- Cập nhật Settings (tên hướng) nếu người dùng đồng ý đổi.
- Ghi dòng Scorecard cho tháng hiện tại nếu người dùng đồng ý với điểm đề xuất. Điểm Thích phải do người dùng xác nhận.
- Không ghi bản nhận xét vào Sheet. Nếu người dùng muốn lưu, đề nghị tạo một tài liệu riêng, và không đưa số lương cụ thể vào tài liệu đó trừ khi người dùng yêu cầu.
