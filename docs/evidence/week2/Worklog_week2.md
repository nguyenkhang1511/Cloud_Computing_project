# Worklog Tuần 2 — Transparent Ledger for a Charity Fund (Hash Chain on DynamoDB)

* **Môn học:** Cloud Computing (Đợt 2 - HK1 2026-2027)
* **GVHD:** Huỳnh Xuân Phụng
* **Môi trường triển khai:** AWS Academy Learner Lab 
* **Repository:** https://github.com/nguyenkhang1511/Cloud_Computing_project
* **Thời gian thực hiện Tuần 2:** 12/12/2026 – 18/12/2026

---

## 1. Bảng phân công và tổng hợp thời lượng

| Thành viên | MSSV | Vai trò chính Tuần 2 | Tổng thời lượng | Đạt yêu cầu (≥ 8 giờ) |
| :--- | :---: | :--- | :---: | :---: |
| **Đỗ Nguyên Khang** | 24110023 | Rà soát mã nguồn Python, chuẩn hóa repository GitHub, đính chính thông tin Tuần 1, biên tập báo cáo Tuần 2 & worklog | **8.5 giờ** | Đạt |
| **Nguyễn Đức Tín** | 24110062 | Triển khai 2 hàm AWS Lambda và HTTP API Gateway trên tài khoản `6374-2351-9541`, kiểm thử đầu-cuối, chạy Tamper Test & chụp minh chứng | **8.5 giờ** | Đạt |

---

## 2. Nhật ký công việc chi tiết

### Đỗ Nguyên Khang (`24110023` — GitHub: `nguyenkhang1511`)

| Ngày | Nội dung công việc | Thời lượng | Trạng thái | Kết quả / Minh chứng |
| :---: | :--- | :---: | :---: | :--- |
| 14/12/2026 | Rà soát nhận xét Tuần 1 của GVHD; đối chiếu lịch sử commit trên nhánh `main` và phát hiện lỗi gõ nhầm KMS Key ID (`14f7` → `14e7`) cũng như hiểu nhầm giữa KMS Key ID và mã Git commit | 1.5 giờ | Hoàn thành | Xác định đúng 9 commit Tuần 1 (`aa29327` → `9f4d462`) và Key ID `f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891` |
| 16/12/2026 | Đọc hiểu, rà soát cú pháp và tính nhất quán tên trường dữ liệu (`type`, `party`, `amount`, `signature`, thuật toán ký `RSASSA_PKCS1_V1_5_SHA_256`) giữa hai hàm Lambda Python. Tạo 2 file mã nguồn python lamba function để cấu hình | 2.5 giờ | Hoàn thành | Chuẩn hóa 2 tệp mã nguồn trước khi đưa lên GitHub |
| 17/12/2026 | Tổ chức lại thư mục `src/week2/`, đổi tên bổ sung phần mở rộng `.py` cho tệp `ledger-record-transaction.py`, kiểm tra lại mã nguồn `ledger-verify-chain.py` và đối chiếu 5 ảnh minh chứng kiểm thử của Tín | 2.0 giờ | Hoàn thành | `src/week2/ledger-record-transaction.py`, `src/week2/ledger-verify-chain.py` |
| 18/12/2026 | Soạn thảo Báo cáo tiến độ Tuần 2 (bổ sung mục đính chính Tuần 1, giải thích cách kiểm thử endpoint API Gateway, khai báo công cụ AI) và hoàn thiện tệp `docs/worklog_week2.md` | 2.5 giờ | Hoàn thành | Báo cáo Tuần 2 & `docs/worklog_week2.md` |
| **Tổng** | | **8.5 giờ** | | |

### Nguyễn Đức Tín (`24110062` — GitHub: `Tinnguyen1508`)

| Ngày | Nội dung công việc | Thời lượng | Trạng thái | Kết quả / Minh chứng |
| :---: | :--- | :---: | :---: | :--- |
| 15/12/2026 | Khởi tạo và cấu hình 2 hàm AWS Lambda (`ledger-record-transaction`, `ledger-verify-chain`) dùng Runtime `Python 3.12`, quyền `LabRole`, tăng Timeout và tái sử dụng tài nguyên Tuần 1 (`NonProfitTransactions`, `nonprofit-ledger-key`, `nonprofit-ledger-receipts-24110062-2026`) | 2.5 giờ | Hoàn thành | 2 hàm Lambda hoạt động trên `us-east-1` |
| 16/12/2026 | Tích hợp Amazon API Gateway (HTTP API `atwtwuc0w5`) với 2 route `POST /transactions` và `GET /verify`, kiểm tra header CORS `Access-Control-Allow-Origin: *` | 2.0 giờ | Hoàn thành | Base URL: `https://atwtwuc0w5.execute-api.us-east-1.amazonaws.com` |
| 17/12/2026 | Thực thi kiểm thử đầu-cuối bằng `curl` ghi 3 giao dịch liên tiếp (`INCOME`/`EXPENSE`), xác minh dữ liệu trên DynamoDB và 3 tệp biên lai JSON trong S3 `receipts/` | 2.0 giờ | Hoàn thành | `api_post_success.png`, `dynamodb_items.png`, `s3_receipts_json.png` |
| 17/12/2026 | Chạy kiểm tra chuỗi hợp lệ (`GET /verify`), giả lập sửa đổi trái phép bản ghi số 2 trên DynamoDB (Tamper Test) và tải toàn bộ 5 ảnh minh chứng lên `docs/evidence/week2/` | 2.0 giờ | Hoàn thành | `verify_valid.png`, `verify_tampered_detected.png` (commit `af9d1d5`) |
| **Tổng** | | **8.5 giờ** | | |

---

## 3. Liên kết tài nguyên và minh chứng Tuần 2
* **Mã nguồn Lambda (`src/week2/`):**
  * `src/week2/ledger-record-transaction.py`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/src/week2/ledger-record-transaction.py
  * `src/week2/ledger-verify-chain.py`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/src/week2/ledger-verify-chain.py
* **Minh chứng kiểm thử (`docs/evidence/week2/` — commit `af9d1d5`):**
  * `api_post_success.png`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week2/api_post_success.png
  * `dynamodb_items.png`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week2/dynamodb_items.png
  * `s3_receipts_json.png`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week2/s3_receipts_json.png
  * `verify_valid.png`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week2/verify_valid.png
  * `verify_tampered_detected.png`: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week2/verify_tampered_detected.png

## 4. Hạng mục chuyển tiếp sang Tuần 3
* Bổ sung ảnh chụp cấu hình AWS Lambda (`LabRole`, Timeout, Tags), API Gateway (Routes, CORS, Tags) và ảnh kiểm thử chặn xóa đối tượng trên S3.
* Bổ sung tính năng tạo snapshot mã băm định kỳ (`snapshots/` trên S3) và đối chiếu chéo nội dung biên lai JSON trong hàm `ledger-verify-chain`.
* Xây dựng endpoint liệt kê danh sách giao dịch (`GET /transactions`) và giao diện web tra cứu công khai kết nối với API Gateway.
