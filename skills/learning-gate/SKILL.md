---
name: learning-gate
description: "Gác cổng học tập chống lan man: khi người dùng muốn học một khóa, đọc một cuốn sách hoặc lấy một chứng chỉ mới, kiểm tra nó có phục vụ hướng nghề đang dẫn đầu và lấp đúng khoảng trống kỹ năng không, rồi đồng ý hoặc đề xuất hoãn kèm lý do theo 3 vòng tròn. Dùng skill này khi người dùng nói \"mình muốn học X\", \"có nên học X không\", \"đăng ký khóa X\", \"thi chứng chỉ X\", \"đọc sách X có đáng không\".\n"
metadata:
  version: "0.3.0"
---

# Gác cổng học tập (F14)

Load skill `career-framework` trước, và đọc `career-framework/references/principles.md`.

## Bước 1: Đọc dữ liệu

Từ Sheet, đọc:
- Settings: các hướng, hướng đang dẫn đầu.
- Direction_Scorecard: tháng gần nhất (để biết hướng dẫn đầu tạm thời nếu chưa chốt).
- Learning_Plan: các mục "Đang học" và "Chưa bắt đầu"; các mục đã "Hoãn" (để biết X đã từng bị hoãn chưa).
- Skills_Matrix: kỹ năng liên quan tới X, điểm Tự đánh giá và Mục tiêu.
- Portfolio: dự án nào sắp tới có thể dùng X.

Nếu chưa rõ X là gì (khóa nào, của ai, bao lâu, chi phí), hỏi bằng form popup trước khi đánh giá (tối đa 4 câu, theo quy tắc trong career-framework).

## Bước 2: Chấm theo 4 câu hỏi

| Câu hỏi | Đạt khi |
|---|---|
| X có phục vụ hướng đang dẫn đầu không? | X dạy kỹ năng mà các tin tuyển dụng của hướng đó yêu cầu. Nếu chưa chốt hướng, dùng hướng có tổng điểm cao nhất tháng gần nhất. |
| X có lấp khoảng trống thật không? | Kỹ năng đó trong Skills_Matrix có Mục tiêu cao hơn Tự đánh giá, hoặc chưa có trong Skills_Matrix nhưng là yêu cầu chính của hướng. |
| X có được dùng ngay vào việc thật không? | Có dự án đang làm, việc ưu tiên tháng này, hoặc dự án Portfolio sắp tới sẽ dùng kỹ năng đó trong 1–2 tháng tới. |
| Còn sức không? | Số mục "Đang học" ít hơn 2. |

Gắn với 3 vòng tròn khi giải thích: X giúp tăng vòng nào (thường là Giỏi, đôi khi Thị trường cần), và có dấu hiệu người dùng thích chủ đề này trong Monthly_Log không.

## Bước 3: Quyết định

- **Đồng ý:** đạt cả 4 câu. Đề xuất hạn hoàn thành và một sản phẩm đầu ra cụ thể (ví dụ "dùng X để làm lại dashboard Y, đưa vào Portfolio").
- **Đồng ý có điều kiện:** đạt 3 câu đầu nhưng đang học nhiều thứ. Đề xuất hoàn thành hoặc hoãn một mục đang học trước.
- **Hoãn:** trượt câu 1 hoặc câu 2. Nói thẳng lý do kèm dữ liệu, và gợi ý thứ nên học thay thế nếu có (một kỹ năng có khoảng trống lớn nhất của hướng đang dẫn đầu).
- Nếu X đã từng bị hoãn và dữ liệu không đổi, nhắc lại lý do lần trước.

Người dùng là người quyết định cuối. Sau khi nêu kết luận, hỏi bằng form popup: "Theo đề xuất", "Vẫn học", "Hoãn". Nếu người dùng vẫn muốn học sau khi nghe lý do hoãn, tôn trọng quyết định và ghi lại.

## Bước 4: Ghi Learning_Plan

Ghi một dòng cho X trong mọi trường hợp:
- Đồng ý: Trạng thái "Chưa bắt đầu" hoặc "Đang học", Hạn, Phục vụ hướng, Ghi chú là sản phẩm đầu ra.
- Hoãn: Trạng thái "Hoãn", Ghi chú là lý do ngắn và ngày đánh giá.
- Người dùng chọn học dù bị đề xuất hoãn: Trạng thái theo người dùng, Ghi chú "Người dùng chọn học dù gác cổng đề xuất hoãn, [ngày]".

Đọc lại dòng vừa ghi để kiểm tra.

## Trả lời

Ngắn, tối đa khoảng 150 chữ: kết luận (Đồng ý / Đồng ý có điều kiện / Hoãn) ở câu đầu, sau đó lý do theo 4 câu hỏi, rồi bước tiếp theo.
