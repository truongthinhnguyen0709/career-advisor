---
name: career-checkin
description: "Check-in nghề nghiệp hằng tháng trong 15 phút: hỏi người dùng đã làm gì và ra kết quả gì, ghi vào Monthly_Log và Income, chấm lại Direction Scorecard theo 3 vòng tròn, rồi đưa tối đa 3 việc ưu tiên cho tháng tới. Dùng skill này khi scheduled task check-in hằng tháng chạy, hoặc khi người dùng nói \"check-in tháng này\", \"cập nhật tháng\", \"log tháng\", \"tháng này mình đã làm…\", \"chấm lại scorecard\".\n"
metadata:
  version: "0.3.0"
---

# Check-in hằng tháng (F04, F06)

Load skill `career-framework` trước, và đọc `career-framework/references/principles.md` trước khi chấm điểm.

Giới hạn: cả phiên không quá 15 phút với người dùng. Hỏi gọn, gom câu hỏi, không hỏi lại những gì Sheet đã có.

## Bước 1: Chuẩn bị (không hỏi người dùng)

1. Tìm Sheet theo cách trong career-framework. Đọc Settings.
2. Xác định tháng check-in: tháng vừa kết thúc (nếu chạy ngày 1–7) hoặc tháng hiện tại (nếu người dùng nói rõ).
3. Đọc dữ liệu tháng trước: các dòng Monthly_Log, dòng Income gần nhất, Direction_Scorecard tháng trước, các việc ưu tiên tháng trước (lấy ở Ghi chú của dòng Scorecard cuối hoặc từ cuộc trò chuyện trước nếu có).
4. Nếu tháng này đã có dòng trong Monthly_Log, chuyển sang chế độ cập nhật: hỏi người dùng bằng form popup muốn bổ sung hay sửa, không tạo dòng trùng.

## Bước 2: Hỏi người dùng bằng form popup

Hỏi bằng form popup theo quy tắc "Hỏi người dùng bằng form popup" trong career-framework. Nếu phiên chạy từ lịch tự động và không có công cụ form, gửi các câu hỏi dưới đây qua tin nhắn rồi dừng lại. Không tự điền câu trả lời.

**Form A, tổng quan tháng** (4 câu):
1. Việc tháng này lấy từ đâu? Lựa chọn: "Tôi gửi file workload / báo cáo tuần", "Tôi gõ 2–5 việc ở ô tự nhập".
2. Ba việc ưu tiên tháng trước, việc nào đã xong? (multiSelect, mỗi việc một lựa chọn, ghi lại đúng tên 3 việc). Việc không chọn được coi là chưa xong; lý do gõ ở ô tự nhập.
3. Thu nhập tháng này so với tháng trước? Lựa chọn: "Giữ như tháng trước", "Có thay đổi (gõ ở ô tự nhập)".
4. Học được gì đáng nhớ? Lựa chọn: "Bỏ qua tháng này", và nhắc gõ ở ô tự nhập.

Nếu người dùng gửi file workload: chỉ lấy việc giao cho người dùng (lọc theo tên người được giao), gom thành 2–5 nhóm việc, ghi vào Monthly_Log (cột Tháng, Nơi làm, Việc đã làm, Kết quả) trước khi hỏi tiếp.

**Form B, năng lượng:** mỗi nhóm việc một câu, thang 1–5 theo quy tắc trong career-framework.

**Form C, muốn làm tiếp:** mỗi nhóm việc một câu, lựa chọn Có / Không / Chưa chắc.

**Form D, số liệu (chỉ khi cần):** với việc chưa có số, hỏi đúng một lần, mỗi việc một câu ("có đo được thời gian tiết kiệm, số người dùng, số lỗi…?"). Lựa chọn: "Chưa có số", "Không đo được", và nhắc gõ con số ở ô tự nhập. Không có thì ghi "Cần bổ sung số liệu". Nếu con số cho phép tính ra kết quả (ví dụ thời gian mỗi lần × tần suất), tính bằng code và ghi rõ "ước tính".

Check-in được dùng tối đa 4 form. Hơn 4 nhóm việc thì gộp nhóm, không tạo thêm form.

## Bước 3: Ghi Sheet

- **Monthly_Log:** một dòng mỗi việc. Năng lượng và Muốn làm tiếp lấy đúng câu trả lời của người dùng.
- **Income:** thêm dòng tháng mới. Không đổi gì thì chép mức tháng trước và ghi "giữ như tháng trước, người dùng xác nhận". Không ghi số lương ra ngoài Sheet.
- **Work_History:** nếu kết quả tháng này đủ mạnh (có số), thêm vào cột Thành tựu của vị trí đang làm.
- **Skills_Matrix:** nếu một việc dùng kỹ năng mới hoặc là bằng chứng mới cho kỹ năng cũ, cập nhật cột Bằng chứng và Ngày cập nhật. Không đổi cột tự đánh giá.
- **Portfolio:** nếu một dự án vừa xong có kết quả đo được, thêm dòng và gợi ý viết case study.

## Bước 4: Chấm Direction_Scorecard

Thêm một dòng cho mỗi hướng trong Settings (Hướng 1–3), theo thang trong principles.md:
- **Thích:** đề xuất từ năng lượng của các việc thuộc hướng đó, rồi hỏi người dùng xác nhận bằng một form popup (mỗi hướng một câu, lựa chọn đầu là điểm đề xuất). Nếu không có việc nào thuộc hướng đó tháng này, giữ điểm tháng trước và ghi lý do.
- **Giỏi:** chấm theo bằng chứng trong Sheet. Ghi lý do ngắn vào Ghi chú.
- **Thị trường cần:** giữ điểm tháng trước, trừ khi đây là tháng đầu quý hoặc chưa có điểm; khi đó tra cứu web theo principles.md và ghi nguồn.

Sau khi chấm:
- Xác định hướng dẫn đầu tháng này.
- Nếu cùng một hướng dẫn đầu 2 tháng liên tiếp và Settings > "Hướng đang dẫn đầu" đang trống hoặc khác, đề xuất cập nhật Settings. Chỉ ghi khi người dùng đồng ý.

## Bước 5: Trả kết quả

Trả lời người dùng trong một tin, gồm:
1. **Tóm tắt tháng** (2–3 câu): việc chính, kết quả có số.
2. **Scorecard:** bảng nhỏ điểm 3 hướng, hướng dẫn đầu, so với tháng trước.
3. **Phản biện** (nếu có dấu hiệu lan man theo principles.md): nêu thẳng, kèm dữ liệu.
4. **Tối đa 3 việc ưu tiên tháng tới.** Mỗi việc phải cụ thể, đo được, và phục vụ hướng đang dẫn đầu, hoặc giúp có dữ liệu để chốt hướng. Ghi 3 việc này vào cột Ghi chú của dòng Scorecard thuộc hướng dẫn đầu, để tháng sau đối chiếu.

Nếu tháng này là tháng đầu quý (1, 4, 7, 10), nhắc người dùng chạy `career-review`, hoặc chạy luôn nếu phiên đến từ lịch tự động và lịch có yêu cầu.

## Kiểm tra trước khi kết thúc

- Đọc lại các dòng vừa ghi; không có ô lỗi.
- Cột Tổng trong Scorecard và Income tự tính đúng.
- Không có cột tự đánh giá nào bị Claude điền thay.
