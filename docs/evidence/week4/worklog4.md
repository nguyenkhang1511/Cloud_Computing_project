# WORKLOG TUẦN 4 — CLOUD COMPUTING (ĐỢT 2 - HK1 2026-2027)

- **Đề tài:** Transparent Ledger for a Charity Fund (Hash Chain on DynamoDB) — Giai đoạn 1
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **Thời gian thực hiện:** Tuần 4 (26/12/2026 – 01/01/2027)
- **Môi trường triển khai:** AWS Academy Learner Lab (`us-east-1`, Account ID: `6374-2351-9541`, Role: `LabRole`)
- **Repository:** https://github.com/nguyenkhang1511/Cloud_Computing_project
- **Yêu cầu thời lượng:** Tối thiểu 8.0 giờ/thành viên/tuần

---

## 1. Tổng hợp phân công và thời lượng Tuần 4

| Thành viên | MSSV | Vai trò chính Tuần 4 | Số giờ thực hiện | Trạng thái |
| :--- | :---: | :--- | :---: | :---: |
| **Đỗ Nguyên Khang** | `24110023` | Cloud Architect (Quay & sửa video demo, viết báo cáo tổng kết, lập worklog) | **9.0 giờ** | Hoàn thành (đạt ≥ 8h) |
| **Nguyễn Đức Tín** | `24110062` | Cloud Security & Infrastructure Engineer (Kiểm thử tổng thể, chi phí & dọn dẹp AWS) | **9.0 giờ** | Hoàn thành (đạt ≥ 8h) |
| **Tổng cả nhóm** | | | **18.0 giờ** | |

---

## 2. Chi tiết công việc theo từng thành viên

### 2.1. Đỗ Nguyên Khang (`24110023`) — Tổng: 9.0 giờ

| STT | Hạng mục công việc | Tài nguyên / Tệp liên quan | Thời lượng | Trạng thái |
| :---: | :--- | :--- | :---: | :---: |
| 1 | Lên kịch bản, chuẩn bị dữ liệu và quay video demo toàn bộ luồng hệ thống (≤ 10 phút: kiến trúc, validation API, ghi giao dịch nối chuỗi, S3 receipts/snapshots, EventBridge, CloudWatch và Tamper Test) | Video demo Giai đoạn 1, API `atwtwuc0w5`, AWS Console (`6374-2351-9541`) | 3.0 giờ | Hoàn thành |
| 2 | Chỉnh sửa, cắt ghép, thêm chú thích và xuất bản video demo hoàn chỉnh đúng giới hạn thời lượng (≤ 10 phút) | Video demo cuối kỳ (YouTube/Google Drive) | 2.0 giờ | Hoàn thành |
| 3 | Viết báo cáo tổng kết Giai đoạn 1 (tổng hợp Tuần 1–4, chi phí cuối đợt, minh chứng dọn dẹp tài nguyên, khai báo công cụ AI và định hướng Phase 2–3 / Research) | Báo cáo tổng kết nộp trên hệ thống | 2.5 giờ | Hoàn thành |
| 4 | Lập tệp `docs/worklog_week4.md`, rà soát lại toàn bộ liên kết, tên tệp và cấu trúc repository GitHub trước khi chốt nộp | `docs/worklog_week4.md`, `src/`, `docs/`, `infra/` | 1.5 giờ | Hoàn thành |

### 2.2. Nguyễn Đức Tín (`24110062`) — Tổng: 9.0 giờ

| STT | Hạng mục công việc | Tài nguyên / Tệp liên quan | Thời lượng | Trạng thái |
| :---: | :--- | :--- | :---: | :---: |
| 1 | Thực hiện kiểm thử tổng thể đầu-cuối (E2E) trên AWS Learner Lab: kiểm tra API validation, ghi giao dịch nối chuỗi, đối chiếu DynamoDB/S3 (`receipts/` và `snapshots/`), EventBridge, CloudWatch Logs/Alarm và Tamper Test | `NonProfitTransactions`, `nonprofit-ledger-receipts-24110062-2026`, HTTP API `atwtwuc0w5`, CloudWatch | 2.5 giờ | Hoàn thành |
| 2 | Phối hợp vận hành môi trường AWS thực tế (bật phiên Learner Lab, chạy thao tác API/Console trực tiếp) phục vụ quay video demo | AWS Academy Learner Lab (`us-east-1`, `LabRole`) | 1.5 giờ | Hoàn thành |
| 3 | Tối ưu cấu hình tiết kiệm chi phí (chỉnh CloudWatch Log Retention, tắt EventBridge rule ngoài giờ kiểm thử, giữ DynamoDB On-demand và dùng duy nhất 1 khóa KMS) và chụp minh chứng chi phí cuối đợt | CloudWatch, EventBridge, DynamoDB, KMS `nonprofit-ledger-key` | 2.0 giờ | Hoàn thành |
| 4 | Dọn dẹp tài nguyên AWS theo đúng thứ tự sau khi quay xong demo và chụp ảnh xác nhận Cleanup lưu vào `docs/evidence/week4/` | EventBridge, CloudWatch, API Gateway, Lambda, DynamoDB, S3 Bucket Policy/Versions, KMS Schedule deletion | 3.0 giờ | Hoàn thành |

---

## 3. Tối ưu chi phí và trình tự dọn dẹp tài nguyên AWS

Toàn bộ tài nguyên được giữ trong vùng `us-east-1`, dùng vai trò mặc định `LabRole` và dọn dẹp **sau khi** đã hoàn tất kiểm thử tổng thể, chụp đủ minh chứng và quay xong video demo:

1. **Tối ưu chi phí:** DynamoDB `NonProfitTransactions` ở chế độ `On-demand`; tái sử dụng duy nhất 1 khóa KMS `nonprofit-ledger-key` (Key ID: `f8dbcc85-14e7-4aa1-a61a-a6cc3e16c891`); cấu hình giới hạn lưu trữ CloudWatch Log Retention; tắt EventBridge rule sau khi chụp/demo.
2. **Dọn dẹp tài nguyên theo thứ tự:**
   - Xóa EventBridge rule tạo snapshot tự động.
   - Xóa CloudWatch Alarm và các Log Groups (`/aws/lambda/...`).
   - Xóa Amazon API Gateway HTTP API (`atwtwuc0w5`).
   - Xóa toàn bộ hàm AWS Lambda đã tạo (`record`, `verify`, `snapshot`).
   - Xóa bảng Amazon DynamoDB `NonProfitTransactions`.
   - Gỡ Bucket Policy `DenyDeleteReceiptObjects` trên `nonprofit-ledger-receipts-24110062-2026`, bật *Show versions* xóa sạch toàn bộ phiên bản đối tượng (`receipts/`, `snapshots/`), sau đó xóa bucket.
   - Đặt lịch xóa khóa KMS `nonprofit-ledger-key` (*Schedule key deletion*, tối thiểu 7 ngày).

---

## 4. Sản phẩm và đường dẫn trên GitHub (Tuần 4)

- **Repository dự án:** https://github.com/nguyenkhang1511/Cloud_Computing_project
- **Worklog Tuần 4:** https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/worklog_week4.md
- **Thư mục minh chứng Tuần 4 (ảnh E2E, chi phí, dọn dẹp tài nguyên):** https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/docs/evidence/week4
- **Thư mục mã nguồn & tài liệu các tuần trước:**
  - `src/week2/`: https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/src/week2
  - `src/week3/`: https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/src/week3
  - `docs/evidence/week3/`: https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/docs/evidence/week3
  - `infra/`: https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/infra
  - Sơ đồ kiến trúc: https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/S%C6%A1%20%C4%91%E1%BB%93%20c%E1%BA%A5u%20tr%C3%BAc%20project_aws.drawio.png

---

## 5. Định hướng phát triển thành đề tài lớn

- **Tên đề tài lớn:** *Financial transparency platform for non-profits*.
- **Giai đoạn 2 (Phase 2):** Triển khai Merkle trees và bằng chứng toàn vẹn cho từng giao dịch riêng lẻ (*per-transaction integrity proofs*).
- **Giai đoạn 3 (Phase 3):** Tích hợp public blockchain để neo mã băm (*hash anchoring*).
- **Hướng nghiên cứu:** So sánh sổ cái tập trung (*centralized ledger*) với blockchain thông qua thực nghiệm đo lường trên AWS (độ trễ, chi phí trên mỗi giao dịch và chi phí xác minh).

---

## 6. Khai báo sử dụng công cụ AI

- **Công cụ:** Google Gemini
- **Phạm vi hỗ trợ:** Gợi ý danh sách đầu việc Tuần 4 theo yêu cầu đề tài, hỗ trợ cấu trúc báo cáo tổng kết và định dạng Markdown tệp `docs/worklog_week4.md`.
- **Phần nhóm tự thực hiện:** Trực tiếp kiểm thử và dọn dẹp tài nguyên trên AWS Academy Learner Lab, quay và chỉnh sửa video demo, viết và kiểm chứng nội dung báo cáo tổng kết cùng toàn bộ liên kết/minh chứng trên GitHub.
