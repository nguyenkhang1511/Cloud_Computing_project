# WORKLOG TUẦN 3 — CLOUD COMPUTING (ĐỢT 2 - HK1 2026-2027)

- **Đề tài:** Transparent Ledger for a Charity Fund (Hash Chain on DynamoDB) — Giai đoạn 1
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **Thời gian thực hiện:** Tuần 3 (18/12/2026 – 25/12/2026)
- **Môi trường triển khai:** AWS Academy Learner Lab (`us-east-1`, Account ID: `6374-2351-9541`, Role: `LabRole`)
- **Repository:** https://github.com/nguyenkhang1511/Cloud_Computing_project
- **Yêu cầu thời lượng:** Tối thiểu 8.0 giờ/thành viên/tuần

---

## 1. Tổng hợp phân công và thời lượng Tuần 3

| Thành viên | MSSV | Vai trò | Số giờ thực hiện | Trạng thái |
| :--- | :---: | :--- | :---: | :---: |
| **Đỗ Nguyên Khang** | `24110023` | Cloud Architect | **8.5 giờ** | Hoàn thành (đạt ≥ 8h) |
| **Nguyễn Đức Tín** | `24110062` | Cloud Security & Infrastructure Engineer | **8.5 giờ** | Hoàn thành (đạt ≥ 8h) |
| **Tổng cả nhóm** | | | **17.0 giờ** | |

---

## 2. Chi tiết công việc theo từng thành viên

### 2.1. Nguyễn Đức Tín (`24110062`) — Tổng: 8.5 giờ

| STT | Hạng mục công việc | Tài nguyên / Tệp liên quan | Thời lượng | Trạng thái |
| :---: | :--- | :--- | :---: | :---: |
| 1 | Cập nhật hàm ghi giao dịch bổ sung kiểm tra dữ liệu đầu vào (API Validation) cho `POST /transactions` và ghi log phục vụ giám sát | `src/week3/ledger_record_transaction_w3`, API Gateway `atwtwuc0w5`, DynamoDB `NonProfitTransactions` | 2.0 giờ | Hoàn thành |
| 2 | Viết, triển khai hàm Lambda tạo snapshot mã băm định kỳ và cấu hình Amazon EventBridge trigger tự động xuất JSON lên S3 (`snapshots/`) | `src/week3/ledger_create_snapshot.py`, KMS `nonprofit-ledger-key`, S3 `nonprofit-ledger-receipts-24110062-2026` | 2.5 giờ | Hoàn thành |
| 3 | Thiết lập giám sát Amazon CloudWatch Logs cho cả 3 hàm Lambda (record, verify, snapshot) và cấu hình Amazon CloudWatch Alarm cảnh báo lỗi/sự kiện | CloudWatch Logs, CloudWatch Alarm (`us-east-1`, `LabRole`) | 2.0 giờ | Hoàn thành |
| 4 | Thực hiện kiểm thử validation API, trigger EventBridge, lưu snapshot S3, kiểm tra log/alarm; chụp và đẩy 7 ảnh minh chứng lên GitHub | `docs/evidence/week3/*.png` (commit `3799653`) | 2.0 giờ | Hoàn thành |

### 2.2. Đỗ Nguyên Khang (`24110023`) — Tổng: 8.5 giờ

| STT | Hạng mục công việc | Tài nguyên / Tệp liên quan | Thời lượng | Trạng thái |
| :---: | :--- | :--- | :---: | :---: |
| 1 | Rà soát yêu cầu Tuần 3 theo đề cương (tích hợp, bảo mật, giám sát CloudWatch, tự động hóa/IaC) và chốt phạm vi giữ nguyên giới hạn Learner Lab (`Pvoclabs2`) | Kế hoạch 4 tuần, tài liệu dự án | 1.5 giờ | Hoàn thành |
| 2 | Rà soát mã nguồn Python trong `src/week3/`, kiểm tra sự nhất quán với KMS Key ID thật (`f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891`) và cấu trúc thư mục repo | `src/week3/ledger_create_snapshot.py`, `src/week3/ledger_record_transaction_w3` | 2.5 giờ | Hoàn thành |
| 3 | Đối chiếu danh mục 7 ảnh minh chứng Tuần 3, kiểm tra đường dẫn GitHub và các lưu ý truy cập endpoint API Gateway | `docs/evidence/week3/`, `docs/` | 2.0 giờ | Hoàn thành |
| 4 | Tổng hợp, biên tập báo cáo tiến độ Tuần 3, lập `docs/worklog_week3.md` và chuẩn bị mục khai báo công cụ AI | `docs/worklog_week3.md`, báo cáo Tuần 3 | 2.5 giờ | Hoàn thành |

---

## 3. Tài nguyên AWS kế thừa và mở rộng trong Tuần 3

- **DynamoDB:** Bảng `NonProfitTransactions` (kế thừa từ Tuần 1–2)
- **AWS KMS:** Khóa bất đối xứng `RSA_2048` `nonprofit-ledger-key` — Key ID `f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891`
- **Amazon S3:** Bucket `nonprofit-ledger-receipts-24110062-2026` (bật Versioning + Bucket Policy `DenyDeleteReceiptObjects` thay cho Object Lock bị `Pvoclabs2` chặn), bổ sung lưu trữ snapshot JSON định kỳ tại `snapshots/`
- **AWS Lambda & API Gateway:** HTTP API `https://atwtwuc0w5.execute-api.us-east-1.amazonaws.com` (`POST /transactions`, `GET /verify`) cùng hàm `ledger_create_snapshot.py` và bản cập nhật `ledger_record_transaction_w3`
- **Amazon EventBridge & CloudWatch:** Trigger tự động chụp snapshot định kỳ; CloudWatch Logs theo dõi 3 hàm Lambda và CloudWatch Alarm giám sát

---

## 4. Sản phẩm đã đẩy lên GitHub (Tuần 3)

- **Mã nguồn (`src/week3/`):**
  - https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/src/week3/ledger_create_snapshot.py
  - https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/src/week3/ledger_record_transaction_w3
- **Ảnh minh chứng (`docs/evidence/week3/`, commit `3799653` của `Tinnguyen1508`):**
  - `api_validation_test.png` — Kiểm thử kiểm tra dữ liệu đầu vào API (`POST /transactions`)
  - `eventbridge_trigger.png` — Cấu hình trigger Amazon EventBridge
  - `s3_snapshots_json.png` — Tệp snapshot JSON trên Amazon S3
  - `cloudwatch_record_logs.png` — CloudWatch Logs của hàm ghi giao dịch
  - `cloudwatch_verify_logs.png` — CloudWatch Logs của hàm xác minh chuỗi
  - `cloudwatch_snapshot_logs.png` — CloudWatch Logs của hàm tạo snapshot
  - `cloudwatch_alarm.png` — Cảnh báo Amazon CloudWatch Alarm
- **Link thư mục & commit:**
  - Thư mục mã nguồn Tuần 3: https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/src/week3
  - Thư mục minh chứng Tuần 3: https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/docs/evidence/week3
  - Commit tải minh chứng (`3799653`): https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/3799653

---

## 5. Vấn đề tồn đọng và kế hoạch Tuần 4

- Đổi tên tệp `src/week3/ledger_record_transaction_w3` thành `ledger_record_transaction_w3.py` và cập nhật lại đường dẫn trong báo cáo.
- Bổ sung `docs/evidence/week3/README.md` mô tả ngắn từng ảnh và hoàn thiện các tệp IaC trong thư mục `infra/`.
- Triển khai kiểm thử tổng thể, hoàn thiện giao diện tra cứu công khai (nếu cần), tối ưu chi phí, dọn dẹp tài nguyên sau khi thu thập đủ minh chứng cuối kỳ, viết báo cáo tổng kết và quay video demo (≤ 10 phút).

---

