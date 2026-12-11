# NHẬT KÝ CÔNG VIỆC (WORKLOG) - TUẦN 1

## Thông tin chung
- **Đề tài:** Transparent Ledger for a Charity Fund - Hash Chain on DynamoDB
- **Môn học:** Cloud Computing (Đợt 2 - HK1 2026-2027) — **GVHD:** Huỳnh Xuân Phụng
- **Môi trường triển khai:** AWS Academy Learner Lab | **Account ID:** `6374-2351-9541` | **Region:** `us-east-1` (N. Virginia)
- **Repository:** [Cloud_Computing_project](https://github.com/nguyenkhang1511/Cloud_Computing_project)
- **Yêu cầu thời lượng:** Tối thiểu 8.0 giờ / thành viên / tuần

---

## 1. Tổng hợp phân công vai trò và thời lượng (Tuần 1)

| STT | Họ và tên | MSSV | Vai trò chính | Tổng số giờ | Trạng thái |
| :---: | :--- | :---: | :--- | :---: | :---: |
| 1 | Đỗ Nguyên Khang | 24110023 | Cloud Architect, Quản lý Git & Tài liệu | **9.0 giờ** | Hoàn thành |
| 2 | Nguyễn Đức Tín | 24110062 | Cloud Security & Infrastructure Engineer | **9.0 giờ** | Hoàn thành |

---

## 2. Nhật ký chi tiết công việc theo thành viên

### 2.1. Thành viên 1: Đỗ Nguyên Khang (MSSV: 24110023) — Tổng: 9.0 giờ

| Ngày thực hiện | Đầu việc cụ thể | Chi tiết kết quả & Minh chứng | Thời lượng |
| :---: | :--- | :--- | :---: |
| 07/12/2026 | Nghiên cứu yêu cầu đề tài và các dịch vụ AWS | Tìm hiểu cơ chế hoạt động của API Gateway, Lambda, DynamoDB, KMS và S3 (WORM/Object Lock); đối chiếu các ràng buộc của AWS Learner Lab (`us-east-1`, `LabRole`, giới hạn ngân sách). | 2.0 giờ |
| 08/12/2026 | Thiết kế kiến trúc hệ thống & Luồng dữ liệu | Xây dựng luồng ghi giao dịch (`POST /transactions` - Hash Chaining SHA-256 + KMS Sign) và luồng kiểm tra toàn vẹn (`GET /transactions/{id}/verify`). Vẽ và xuất sơ đồ kiến trúc trên draw.io (`docs/Sơ đồ cấu trúc project_aws.drawio.png`). | 2.5 giờ |
| 09/12/2026 | Khởi tạo Repository GitHub & Cấu trúc dự án | Tạo repo `Cloud_Computing_project`, phân chia các thư mục chuẩn (`/docs`, `/src`, `/infra`), thiết lập quy chuẩn lưu trữ ảnh minh chứng tuần 1. | 1.5 giờ |
| 10/12/2026 | Tổng hợp minh chứng & Viết báo cáo tiến độ Tuần 1 | Rà soát các ảnh chụp màn hình Console (đảm bảo hiển thị Account ID, Region, thời gian, Tags), hoàn thiện báo cáo tiến độ Tuần 1 và khai báo phần hỗ trợ của LLM/AI. | 3.0 giờ |

### 2.2. Thành viên 2: Nguyễn Đức Tín (MSSV: 24110062) — Tổng: 9.0 giờ

| Ngày thực hiện | Đầu việc cụ thể | Chi tiết kết quả & Minh chứng | Thời lượng |
| :---: | :--- | :--- | :---: |
| 07/12/2026 | Nghiên cứu bảo mật KMS và lưu trữ S3 | Tìm hiểu cơ chế ký số bất đối xứng (`Asymmetric RSA_2048`) trên AWS KMS và cơ chế chống sửa đổi/xóa dữ liệu trên Amazon S3. | 2.0 giờ |
| 08/12/2026 | Khảo sát phân quyền IAM & Xử lý giới hạn S3 Object Lock | Kiểm tra ARN của `LabRole` (`arn:aws:iam::637423519541:role/LabRole`). Phát hiện policy `Pvoclabs1` chặn `iam:GetPolicy` và `Pvoclabs2` chặn `s3:PutBucketObjectLockConfiguration` (`s3_object_lock_error.png`). Đề xuất giải pháp thay thế bằng S3 Bucket tiêu chuẩn kết hợp Versioning và Bucket Policy. | 2.0 giờ |
| 10/12/2026 | Triển khai hạ tầng KMS, DynamoDB và S3 trên `us-east-1` | - Tạo KMS Key `nonprofit-ledger-key` (`RSA_2048`, `Sign and verify`), gán quyền cho `LabRole`.<br>- Tạo bảng DynamoDB `NonProfitTransactions` (`transaction_id` PK, `created_at` SK, On-demand).<br>- Tạo S3 bucket `nonprofit-ledger-receipts-24110062-2026`, bật Versioning và gắn Bucket Policy `DenyDeleteReceiptObjects`. | 3.5 giờ |
| 10/12/2026 | Gắn thẻ (Tagging) & Thu thập ảnh chụp minh chứng | Gắn đầy đủ 2 tag bắt buộc (`Project=FinancialTransparency`, `Owner=Nguyen_Duc_Tin`) cho toàn bộ tài nguyên; chụp và tải 9 ảnh minh chứng lên `docs/evidence/week1/`. | 1.5 giờ |

---

## 3. Danh mục minh chứng đã lưu trữ trên GitHub (`docs/`)
- **Sơ đồ kiến trúc:** `docs/Sơ đồ cấu trúc project_aws.drawio.png`
- **Kiểm thử giới hạn quyền Learner Lab:** `docs/evidence/week1/s3_object_lock_error.png`
- **Amazon S3:** `s3_bucket_created.png`, `s3_versioning_tags.png`, `s3_bucket_policy.png`
- **AWS KMS:** `kms_key_overview.png`, `kms_key_policy.png`, `kms_key_tags.png`
- **Amazon DynamoDB:** `dynamodb_table_schema.png`, `dynamodb_table_tags.png`
