# ADM-2026-B26CHKH031 — Lab 1: Spark local và khảo sát dữ liệu Bike Sharing

Môn: Khai phá dữ liệu nâng cao | Sinh viên: [Họ tên] | MaHV: B26CHKH031 | GitHub: trunggdungg

## 1. Mục tiêu
Thiết lập môi trường Spark chạy local (`local[2]`), chạy smoke test, thay đổi mã nguồn có kiểm chứng và khảo sát sơ bộ dữ liệu Bike Sharing (`hour.csv`). Không dùng cloud.

## 2. Môi trường đã kiểm thử
| Thành phần | Phiên bản |
|---|---|
| Hệ điều hành | Windows 11 Pro (10.0.26200) |
| CPU / RAM | Intel Core i9-14900KF (32 luồng logic) / 32 GB |
| Python | 3.11.9 (venv `.venv`) |
| Java | OpenJDK 17 (17.0.17 qua `JAVA_HOME`; PATH trỏ 17.0.16) |
| PySpark | 3.5.10 |
| Thư viện khác | xem `requirements.txt` |

## 3. Cài đặt và chạy (PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
java -version
.\.venv\Scripts\python.exe scripts\lab1_smoke.py
.\.venv\Scripts\python.exe scripts\lab1_explore.py
.\.venv\Scripts\python.exe scripts\lab1_e2_query.py
.\.venv\Scripts\python.exe scripts\lab1_e2_verify.py
.\.venv\Scripts\python.exe scripts\lab1_e2_chart.py
.\.venv\Scripts\python.exe scripts\lab1_e1_benchmark.py
```
Lưu ý: nếu `pip install pyspark` lỗi build wheel, đặt `TEMP`/`TMP` sang ổ còn trống, thêm `--no-cache-dir` và cài `pyspark` riêng trước.

## 4. Dữ liệu
`data/raw/hour.csv` là dữ liệu **nhân tạo** (mô phỏng) do `scripts/generate_data.py` của Starter tạo theo schema UCI Bike Sharing: 17.544 quan sát, 17 cột, seed 2026, không truy cập mạng, tôi không chỉnh sửa. Dữ liệu thật của UCI (CC BY 4.0) không được dùng trong Lab 1. Không dùng kết quả này để kết luận cho dữ liệu thật. Chi tiết tại `data/PROVENANCE.md`.

## 5. Kết quả chính
- Smoke test: `local[2]`, 10.000 dòng, 5 nhóm × 2.000 dòng.
- Thay đổi có kiểm chứng: 5 → 10 nhóm (10 × 1.000 dòng), sau đó khôi phục về 5 nhóm (xem lịch sử commit).
- Khảo sát: 17.544 dòng, 17 cột; `cnt` trung bình 143,09, tối đa 388.
- E1: `local[1]` median 0,609 s, `local[2]` median 0,348 s, speedup ≈ 1,75×.
- E2: nhu cầu trung bình ngày làm việc cao nhất vào giờ 7–8 và 17–18 (≈ 257–259), thấp nhất ban đêm (≈ 71–75); đã đối chiếu độc lập bằng Python.

## 6. Hạn chế
- Chạy trên một máy, `local[N]` không phải cụm nhiều máy.
- Dữ liệu mô phỏng có quy luật theo giờ rất đều, không phản ánh dữ liệu thật.
- Thí nghiệm E1 có thời gian đo ngắn, chịu ảnh hưởng của tiến trình nền.

## 7. Cấu trúc repo
`scripts/` mã nguồn · `data/PROVENANCE.md` nguồn dữ liệu · `reports/lab1/` báo cáo PDF, ảnh, JSON, biểu đồ · `requirements.txt` · `.gitignore`

## 8. Đóng góp và công cụ hỗ trợ
- Mã Starter: `common.py`, `lab1_smoke.py` (giữ nguyên, trừ thay đổi `% 10` đã khôi phục).
- Tự viết/chỉnh: [liệt kê, ví dụ: PROVENANCE.md cập nhật, kết quả E1/E2, báo cáo].
- Có dùng AI (Claude) hỗ trợ hướng dẫn thao tác và soạn mã E1/E2; tôi đã chạy, kiểm tra kết quả và chịu trách nhiệm nội dung.

## 9. Tài liệu tham khảo
1. Apache Spark 3.5.10: https://spark.apache.org/docs/3.5.10/
2. UCI Bike Sharing: https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset — Fanaee-T, H., 2013, DOI:10.24432/C5W894, CC BY 4.0.