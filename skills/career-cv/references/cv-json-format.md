# Định dạng JSON cho build_cv.py

Mỗi ngôn ngữ một file JSON (ví dụ `cv_en.json`, `cv_vi.json`), mã hóa UTF-8. Trường không có thì bỏ đi, script tự bỏ qua mục trống.

```json
{
  "lang": "vi",
  "name": "Nguyễn Văn A",
  "headline": "Chuyên viên Phân tích Dữ liệu Khách hàng | Salesforce, Python, SQL",
  "contact": {
    "phone": "0900 000 000",
    "email": "ten@example.com",
    "location": "TP. Hồ Chí Minh",
    "linkedin": "linkedin.com/in/ten",
    "github": "github.com/ten",
    "website": ""
  },
  "summary": "2–3 câu: vai trò mục tiêu, số năm kinh nghiệm, 2 thành tựu có số, công cụ chính.",
  "experience": [
    {
      "title": "Chức danh",
      "company": "Tên công ty",
      "location": "TP. Hồ Chí Minh",
      "type": "Bán thời gian",
      "start": "03/2026",
      "end": "Hiện tại",
      "scope": "Tùy chọn: 1 dòng phạm vi (báo cáo cho ai, phụ trách hệ thống gì).",
      "bullets": ["Động từ + việc + kết quả có số."]
    }
  ],
  "projects": [
    {"name": "Tên dự án", "context": "Công ty hoặc Dự án cá nhân", "date": "11/2026",
     "link": "github.com/ten/repo", "bullets": ["Bài toán → giải pháp → kết quả."]}
  ],
  "skills": [
    {"category": "Dữ liệu", "items": ["SQL", "Python (Polars)", "DuckDB"]}
  ],
  "education": [
    {"degree": "Cử nhân Marketing", "school": "Tên trường", "start": "2019", "end": "2023", "details": ""}
  ],
  "certifications": [{"name": "Tên chứng chỉ", "issuer": "Đơn vị cấp", "date": "02/2025"}],
  "awards": [{"name": "Tên giải", "issuer": "Công ty", "date": "06/2025"}],
  "languages": ["Tiếng Việt (bản ngữ)", "Tiếng Anh (đọc hiểu tài liệu chuyên ngành)"],
  "section_titles": {},
  "accent_color": "#1F3864",
  "font_size": 10
}
```

Ghi chú:
- `lang`: `en` hoặc `vi`. Quyết định tiêu đề mục (SUMMARY / TÓM TẮT…) và chữ "Present / Hiện tại".
- `end`: ghi `Present`, `Hiện tại` hoặc để trống cho vị trí đang làm, script tự đổi theo ngôn ngữ.
- `section_titles`: chỉ dùng khi cần đổi tiêu đề mục, ví dụ `{"summary": "PROFESSIONAL SUMMARY"}`.
- `font_size`: 10 là mặc định; được giảm tới 9.5 nếu dư vài dòng, không thấp hơn.
- Thứ tự mục cố định: Header, Summary, Experience, Projects, Skills, Education, Certifications, Awards, Languages.
- Chạy: `python3 build_cv.py cv_vi.json CV_Ten_VI.pdf --max-pages 1`. Exit code 2 nghĩa là dài hơn số trang cho phép.
