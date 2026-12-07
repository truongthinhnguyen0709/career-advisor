# Quy tắc CV chuẩn ATS và cách viết

## Định dạng (script build_cv.py đã làm sẵn, không phá vỡ)

- Một cột, đọc từ trên xuống. Không bảng, không text box, không cột phụ, không icon, không ảnh, không thanh đo kỹ năng, không biểu đồ.
- Thông tin liên hệ nằm trong thân trang, không đặt ở header/footer của PDF.
- Chữ thật, chọn được (không phải ảnh scan). Font giống Arial, thân 10 pt.
- Tiêu đề mục chuẩn mà ATS nhận ra:

| Tiếng Anh | Tiếng Việt |
|---|---|
| SUMMARY | TÓM TẮT |
| WORK EXPERIENCE | KINH NGHIỆM LÀM VIỆC |
| PROJECTS | DỰ ÁN |
| SKILLS | KỸ NĂNG |
| EDUCATION | HỌC VẤN |
| CERTIFICATIONS | CHỨNG CHỈ |
| AWARDS | GIẢI THƯỞNG |
| LANGUAGES | NGOẠI NGỮ |

- Ngày tháng thống nhất `MM/YYYY`. Vị trí đang làm ghi `Present` / `Hiện tại`.
- Tên file: `CV_<Ho_Ten_khong_dau>_<Vai_tro>_EN.pdf` và `..._VI.pdf`.

## Độ dài

- Dưới 5 năm kinh nghiệm: 1 trang. Từ 5 năm: tối đa 2 trang.
- Dư chữ thì cắt nội dung (bỏ vị trí cũ ít liên quan, gộp gạch đầu dòng), không thu nhỏ chữ dưới 9.5 pt, không thu lề.
- Vị trí hiện tại hoặc liên quan nhất: 3–5 gạch đầu dòng. Vị trí cũ hoặc ít liên quan: 1–2 gạch. Thực tập trên 3 năm trước: bỏ hoặc 1 dòng.

## Nội dung

- **Headline:** chức danh mục tiêu (đúng chữ trong tin tuyển dụng) + 2–3 công cụ chính.
- **Summary:** 2–3 câu. Vai trò mục tiêu, số năm kinh nghiệm, 1–2 thành tựu có số nổi bật nhất, công cụ chính. Không dùng "năng động, nhiệt huyết, ham học hỏi".
- **Gạch đầu dòng:** Động từ hành động + việc đã làm + kết quả có số (công thức XYZ: đạt X, đo bằng Y, nhờ làm Z). Ví dụ: "Tự động hóa đối soát Salesforce bằng Python (Bulk API 2.0, Polars), giảm thời gian mỗi lần từ 2–3 giờ xuống 5 phút, tiết kiệm ước tính 15–23 giờ/tháng."
- Chỉ dùng số đã có trong Sheet hoặc người dùng vừa xác nhận. Số ước tính ghi "ước tính" / "est.". Không bịa số. Không ghi dòng "cần bổ sung".
- Thành tựu có nhãn "dự kiến" hoặc "đề xuất" (chưa duyệt) phải viết đúng bản chất: "đề xuất phương án… dự kiến tiết kiệm…", không viết như đã đạt được.
- Gạch đầu dòng chỉ chép lại trách nhiệm ("Quản trị hệ thống…") đưa lên dòng `scope`, không để thành bullet.
- **Kỹ năng:** nhóm theo loại (Dữ liệu, Lập trình, Tự động hóa, CRM & Martech, AI…). Chỉ đưa kỹ năng có bằng chứng trong Skills_Matrix (cột Bằng chứng không phải "Chưa có bằng chứng") hoặc được dùng trong một gạch đầu dòng của CV. Sắp kỹ năng liên quan tới vai trò mục tiêu lên đầu.
- **Từ khóa:** nếu có JD, dùng đúng chữ trong JD cho kỹ năng và chức danh khi người dùng thực sự có bằng chứng. Viết đầy đủ một lần kèm viết tắt: "Customer Data Platform (CDP)".
- **Vị trí part-time song song:** ghi thành một mục riêng, có nhãn Part-time / Bán thời gian.
- **Không đưa vào CV:** ảnh, ngày sinh, giới tính, tình trạng hôn nhân, số CCCD, địa chỉ nhà đầy đủ (chỉ ghi thành phố), thu nhập hay mức lương, lý do nghỉ việc. Nếu người dùng muốn thêm ngày sinh vì nhà tuyển dụng Việt Nam yêu cầu, làm theo người dùng.

## Hai phiên bản ngôn ngữ

- Viết mỗi bản như người bản ngữ viết, không dịch từng chữ. Cùng một bộ dữ kiện, cùng số liệu, cùng thứ tự mục.
- Bản tiếng Việt giữ nguyên tên công cụ và thuật ngữ kỹ thuật tiếng Anh (Salesforce, ETL, Bulk API, dashboard). Có dấu đầy đủ.
- Bản tiếng Anh: thì quá khứ cho việc đã xong, hiện tại cho việc đang làm; bỏ đại từ "I".
- Chức danh: bản tiếng Anh dùng chức danh tiếng Anh chính thức; bản tiếng Việt có thể giữ chức danh tiếng Anh nếu công ty dùng tên đó.

## Động từ gợi ý

| Tiếng Anh | Tiếng Việt |
|---|---|
| Built, Automated, Designed | Xây dựng, Tự động hóa, Thiết kế |
| Reduced, Increased, Saved | Giảm, Tăng, Tiết kiệm |
| Led, Owned, Coordinated | Dẫn dắt, Phụ trách, Điều phối |
| Analyzed, Evaluated, Proposed | Phân tích, Đánh giá, Đề xuất |
| Migrated, Integrated, Deployed | Chuyển đổi, Tích hợp, Triển khai |

## Kiểm tra trước khi giao

1. `pdftotext -layout` ra đúng thứ tự: tên → liên hệ → các mục; tiếng Việt còn đủ dấu, không có ký tự lạ hoặc ô vuông.
2. Có đủ email (nếu người dùng cung cấp) và mọi tiêu đề mục ở dạng chữ.
3. Không còn chữ "Cần bổ sung", "cần xác nhận", "TBD", số lương.
4. Số trang không vượt giới hạn.
5. Xem ảnh trang đầu (`pdftoppm -png -r 60`) để chắc bố cục gọn, không tràn dòng xấu.
6. Số liệu giữa bản EN và VI khớp nhau.
