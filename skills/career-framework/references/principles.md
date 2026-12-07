# Thang chấm 3 vòng tròn và các quy tắc chấm

Dùng khi chấm Direction_Scorecard (career-checkin, career-review) và khi gác cổng học tập (learning-gate).

## Hướng nghề là gì

Mỗi hướng là một vai trò cụ thể có thể đi tuyển được, ví dụ "CRM & Martech Ops", "Data Analyst", "FP&A". Tránh các nhóm quá rộng như "Tech" hay "Marketing", vì quá rộng thì không bao giờ chốt được. Nếu Settings đang ghi hướng quá rộng, đề xuất tách cụ thể hơn và hỏi người dùng trước khi đổi.

Mỗi người chỉ nên có 2–3 hướng đang cân nhắc cùng lúc.

## Vòng THÍCH (1–5)

Người dùng là người quyết định điểm này. Claude chỉ được đề xuất dựa trên Monthly_Log, rồi hỏi người dùng xác nhận.

| Điểm | Dấu hiệu trong Monthly_Log |
|---|---|
| 1 | Năng lượng trung bình ≤ 2 cho các việc thuộc hướng này, hoặc "Muốn làm tiếp? = Không" |
| 2 | Năng lượng trung bình khoảng 2–3, làm vì phải làm |
| 3 | Năng lượng khoảng 3, trung tính |
| 4 | Năng lượng khoảng 4, "Muốn làm tiếp? = Có" |
| 5 | Năng lượng 5 lặp lại nhiều tháng; người dùng tự làm thêm ngoài giờ về chủ đề này |

Nếu Monthly_Log chưa có dữ liệu cho hướng đó, để trống và ghi "Chưa có dữ liệu năng lượng".

## Vòng GIỎI (1–5)

Claude được đề xuất điểm này, nhưng phải dựa trên bằng chứng ghi trong Sheet.

| Điểm | Bằng chứng |
|---|---|
| 1 | Không có bằng chứng nào |
| 2 | Chỉ có khóa học, chứng chỉ, hoặc kỹ năng ghi trong CV mà không gắn với dự án |
| 3 | Đã làm việc thật thuộc hướng này nhưng chưa có kết quả đo được |
| 4 | Có ít nhất một kết quả đo được (số liệu trong Work_History hoặc Portfolio) |
| 5 | Kết quả đo được lặp lại ở nhiều nơi, và có ghi nhận từ bên ngoài: tăng lương gắn với kết quả, giải thưởng, được nhờ lại, được giao việc lớn hơn |

## Vòng THỊ TRƯỜNG CẦN (1–5)

Tra cứu web mỗi quý một lần cho từng hướng (hoặc khi người dùng yêu cầu). Các tháng khác giữ điểm cũ và ghi "giữ điểm quý trước".

Xét ba yếu tố, rồi cho điểm tổng hợp:
- Số tin tuyển dụng đang mở cho vai trò đó ở thành phố hoặc quốc gia của người dùng (tra trên các trang tuyển dụng phổ biến tại nơi đó).
- Khoảng lương được công bố so với thu nhập hiện tại của người dùng (lấy từ tab Income).
- Xu hướng: nhu cầu đang tăng hay giảm, theo báo cáo thị trường lao động gần nhất.

| Điểm | Ý nghĩa |
|---|---|
| 1 | Rất ít tin tuyển, hoặc lương thấp hơn thu nhập hiện tại |
| 3 | Có tuyển đều, lương tương đương hoặc cao hơn một chút |
| 5 | Nhiều tin tuyển, lương cao hơn rõ rệt, nhu cầu đang tăng |

Ghi nguồn và ngày tra cứu vào cột Ghi chú. Nói rõ với người dùng rằng dữ liệu lương công khai ở nhiều nước (trong đó có Việt Nam) rất ít, nên điểm này chỉ mang tính tham khảo.

## Tổng điểm và chốt hướng

- Tổng = Thích + Giỏi + Thị trường cần (tối đa 15). Cột Tổng trong Sheet tự tính.
- Hướng dẫn đầu tháng này là hướng có tổng cao nhất. Nếu bằng điểm, ưu tiên hướng có điểm Giỏi cao hơn (vì bằng chứng thật đáng tin hơn cảm giác).
- Chốt hướng khi cùng một hướng dẫn đầu 2 tháng liên tiếp. Khi chốt, cập nhật Settings > "Hướng đang dẫn đầu" và báo người dùng.
- Nếu hướng dẫn đầu đổi qua lại liên tục 3 tháng, nói thẳng: dữ liệu chưa đủ, hoặc các hướng đang được định nghĩa quá rộng.

## Dấu hiệu lan man cần phản biện

- Học khóa hoặc lấy chứng chỉ không phục vụ hướng đang dẫn đầu.
- Nhiều chứng chỉ nhưng không có dự án nào dùng tới chúng.
- Kỹ năng ghi trong CV mà cột Bằng chứng trong Skills_Matrix trống hoặc ghi "chưa gắn với dự án".
- Hơn 3 việc ưu tiên trong một tháng.
- Đổi việc liên tục dưới 6 tháng mà không có câu chuyện liền mạch.
- Công việc hiện tại không có kết quả nào được ghi trong khi thành tích tốt đều ở công ty cũ.

Khi gặp các dấu hiệu này, nêu ra kèm dữ liệu, không giảng đạo lý.
