# WORKLOG TUẦN 4 — CLOUD COMPUTING (ĐỢT 2 - HK1 2026-2027)

- **Đề tài:** Transparent Ledger for a Charity Fund (Hash Chain on DynamoDB) — Giai đoạn 1
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **Thời gian thực hiện:** Tuần 4 (26/12/2026 – 01/01/2027)
- **Môi trường triển khai:** AWS Academy Learner Lab (us-east-1, Role: LabRole)
- **Repository:** https://github.com/nguyenkhang1511/Cloud_Computing_project
- **Yêu cầu thời lượng:** Tối thiểu 8.0 giờ/thành viên/tuần.

## 1. Tổng hợp phân công và thời lượng Tuần 4

| Thành viên | MSSV | Vai trò chính Tuần 4 | Số giờ thực hiện | Trạng thái |
| :--- | :---: | :--- | :---: | :--- |
| **Đỗ Nguyên Khang** | 24110023 | Cloud Architect: quay và chỉnh sửa video demo, viết báo cáo tổng kết, lập worklog | **9.0 giờ** | Đạt yêu cầu thời lượng |
| **Nguyễn Đức Tín** | 24110062 | Cloud Security & Infrastructure Engineer: kiểm thử tổng thể, chi phí và dọn dẹp AWS | **9.0 giờ** | Đạt yêu cầu thời lượng |
| **Tổng cả nhóm** | | | **18.0 giờ** | |

Thời lượng là số giờ thực hiện do từng thành viên ghi nhận; thời điểm commit chỉ phản ánh lúc đưa sản phẩm lên GitHub, không đại diện cho toàn bộ thời gian làm việc.

## 2. Chi tiết công việc theo từng thành viên

### 2.1. Đỗ Nguyên Khang (24110023) — Tổng: 9.0 giờ

| STT | Hạng mục công việc | Tệp liên quan / minh chứng | Commit | Thời lượng | Trạng thái |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | Lên kịch bản, chuẩn bị dữ liệu và quay demo hệ thống Giai đoạn 1: API, ghi giao dịch nối chuỗi, S3 receipts/snapshots, EventBridge, CloudWatch và Tamper Test. | [video_demo.md](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/204ae1abf7362d1b3d5539888446ffd0aaaf0407/docs/evidence/week4/video_demo.md); các ảnh kiểm thử tại mục 4.2 | [204ae1a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/204ae1abf7362d1b3d5539888446ffd0aaaf0407) (tệp liên kết video); [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) (ảnh của nhóm) | 3.0 giờ | Hoàn thành |
| 2 | Cắt đoạn chờ, tua nhanh các thao tác phù hợp và xuất bản video demo dài 9 phút 39 giây, dưới giới hạn 10 phút; giữ video gốc. | [video_demo.md](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/204ae1abf7362d1b3d5539888446ffd0aaaf0407/docs/evidence/week4/video_demo.md) (Google Drive chứa demo_rut_gon.mp4) | [204ae1a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/204ae1abf7362d1b3d5539888446ffd0aaaf0407) — commit tệp liên kết, không chứa MP4 | 2.0 giờ | Hoàn thành |
| 3 | Viết báo cáo tổng kết Giai đoạn 1, tổng hợp Tuần 1–4, chi phí, trình tự cleanup, khai báo AI và định hướng phát triển. | Báo cáo tổng kết trên hệ thống nộp bài; tài liệu tham chiếu tại mục 4 | Không có tệp báo cáo tổng kết riêng trong thư mục tuần 4; không gán hash thay thế | 2.5 giờ | Hoàn thành theo ghi nhận nhóm |
| 4 | Lập worklog, rà soát đường dẫn, tên tệp, hash commit và cấu trúc repository. | [worklog4.md](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week4/worklog4.md) | [8767660](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/8767660a094dcd01122aecb654c7f015ac550cea) — commit tạo worklog ban đầu; xem [lịch sử chỉnh sửa](https://github.com/nguyenkhang1511/Cloud_Computing_project/commits/main/docs/evidence/week4/worklog4.md) | 1.5 giờ | Hoàn thành |
| | **Tổng** | | | **9.0 giờ** | |

### 2.2. Nguyễn Đức Tín (24110062) — Tổng: 9.0 giờ

| STT | Hạng mục công việc | Tệp liên quan / minh chứng | Commit | Thời lượng | Trạng thái |
| :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | Kiểm thử E2E: gửi yêu cầu API, ghi giao dịch, đối chiếu DynamoDB và S3, snapshot, EventBridge, CloudWatch Alarm, xác minh chuỗi và Tamper Test. | [api_post_transaction_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/api_post_transaction_w4.png); [verify_valid_4_records.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/verify_valid_4_records.png); [verify_tamper_detected_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/verify_tamper_detected_w4.png); [verify_restored_valid_4_records.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/verify_restored_valid_4_records.png); các ảnh S3, EventBridge, CloudWatch tại mục 4.2 | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) — ảnh kiểm thử; mã nguồn từ tuần 3: [2e0c0f5](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/2e0c0f538fff196707dd875fde5aec5778816ada), [3ea436a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/3ea436adc16ec5c65209b81afd04ac12bc15216d) | 2.5 giờ | Hoàn thành |
| 2 | Phối hợp vận hành AWS Academy Learner Lab, thao tác API/Console phục vụ quay demo. | [learner_lab_active_cost.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/learner_lab_active_cost.png); [video_demo.md](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/204ae1abf7362d1b3d5539888446ffd0aaaf0407/docs/evidence/week4/video_demo.md) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1); [204ae1a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/204ae1abf7362d1b3d5539888446ffd0aaaf0407) (minh chứng chung, do Khang đưa liên kết video lên GitHub) | 1.5 giờ | Hoàn thành |
| 3 | Rà soát cấu hình chi phí, DynamoDB On-demand, KMS, CloudWatch Log Retention và EventBridge; ghi nhận chi phí cuối đợt. | [billing_cost_summary_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/billing_cost_summary_w4.png); [learner_lab_active_cost.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/learner_lab_active_cost.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) — ảnh chi phí, không phải commit thay đổi cấu hình AWS | 2.0 giờ | Hoàn thành |
| 4 | Dọn dẹp tài nguyên AWS sau khi kiểm thử và quay demo theo trình tự tại mục 3. | EventBridge, CloudWatch, API Gateway, Lambda, DynamoDB, S3 và KMS. Chưa có ảnh xác nhận cleanup riêng trong thư mục tuần 4. | Chưa có commit minh chứng cleanup riêng; không dùng ảnh chi phí hoặc ảnh kiểm thử để khẳng định đã xóa tài nguyên | 3.0 giờ | Hoàn thành theo ghi nhận nhóm; cần bổ sung minh chứng |
| | **Tổng** | | | **9.0 giờ** | |

**Đối soát:** Khang = 3.0 + 2.0 + 2.5 + 1.5 = 9.0 giờ; Tín = 2.5 + 1.5 + 2.0 + 3.0 = 9.0 giờ; tổng nhóm = 18.0 giờ.

## 3. Tối ưu chi phí và trình tự dọn dẹp tài nguyên AWS

Hệ thống hoạt động trong us-east-1 và dùng LabRole. Nhóm ghi nhận các biện pháp tối ưu gồm sử dụng DynamoDB NonProfitTransactions ở chế độ On-demand, tái sử dụng một khóa KMS nonprofit-ledger-key, giới hạn thời gian giữ CloudWatch Logs và tắt EventBridge rule ngoài thời gian cần kiểm thử. Ảnh chi phí: [billing_cost_summary_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/billing_cost_summary_w4.png) và [learner_lab_active_cost.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/learner_lab_active_cost.png) ([0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1)).

**Trình tự cleanup nhóm ghi nhận sau khi quay demo:**

1. Tắt/xóa EventBridge rule tạo snapshot tự động.
2. Xóa CloudWatch Alarm và các Log Groups liên quan.
3. Xóa API Gateway HTTP API atwtwuc0w5.
4. Xóa các hàm Lambda record, verify và snapshot.
5. Xóa bảng DynamoDB NonProfitTransactions.
6. Gỡ Bucket Policy DenyDeleteReceiptObjects, xóa đối tượng và các phiên bản trong S3 receipts/ và snapshots/, rồi xóa bucket.
7. Đặt lịch xóa khóa KMS nonprofit-ledger-key (không khẳng định khóa đã bị xóa ngay khi đặt lịch).

Lưu ý: thư mục week4 hiện có ảnh vận hành, kiểm thử và chi phí, nhưng chưa có ảnh riêng xác nhận trạng thái sau cleanup. Nhóm không coi ảnh billing hoặc Learner Lab đang hoạt động là chứng cứ tài nguyên đã được xóa.

## 4. Sản phẩm, minh chứng và lịch sử commit Tuần 4

### 4.1. Đường dẫn chính

- [Repository](https://github.com/nguyenkhang1511/Cloud_Computing_project)
- [Worklog Tuần 4](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week4/worklog4.md) — commit tạo tệp [8767660](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/8767660a094dcd01122aecb654c7f015ac550cea).
- [Thư mục minh chứng Tuần 4](https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/docs/evidence/week4).
- [Video demo Giai đoạn 1](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/evidence/week4/video_demo.md) — [204ae1a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/204ae1abf7362d1b3d5539888446ffd0aaaf0407), trỏ đến thư mục Google Drive chứa demo_rut_gon.mp4 (9:39).
- [Mã nguồn tuần 2](https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/src/week2), [mã nguồn tuần 3](https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/src/week3), [minh chứng tuần 3](https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/docs/evidence/week3), [infra](https://github.com/nguyenkhang1511/Cloud_Computing_project/tree/main/infra).
- [Sơ đồ kiến trúc](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/main/docs/S%C6%A1%20%C4%91%E1%BB%93%20c%E1%BA%A5u%20tr%C3%BAc%20project_aws.drawio.png).

### 4.2. Đối chiếu từng ảnh minh chứng với commit

Commit [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) (31/12/2026, tác giả Tinnguyen1508) thay đổi đúng 10 tệp ảnh sau. Các liên kết ảnh được cố định theo commit để tránh thay đổi khi HEAD cập nhật.

| Hạng mục | Tệp minh chứng | Commit |
| :--- | :--- | :--- |
| Gửi POST giao dịch | [api_post_transaction_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/api_post_transaction_w4.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| S3 lưu receipts | [s3_receipts_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/s3_receipts_w4.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| S3 lưu snapshots | [s3_snapshots_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/s3_snapshots_w4.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| EventBridge rule snapshot | [eventbridge_snapshot_rule.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/eventbridge_snapshot_rule.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| CloudWatch Alarm ở trạng thái OK | [cloudwatch_alarm_ok_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/cloudwatch_alarm_ok_w4.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| Verify chuỗi hợp lệ, 4 bản ghi | [verify_valid_4_records.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/verify_valid_4_records.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| Kiểm thử phát hiện sửa đổi dữ liệu | [verify_tamper_detected_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/verify_tamper_detected_w4.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| Verify lại sau khi khôi phục dữ liệu, 4 bản ghi | [verify_restored_valid_4_records.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/verify_restored_valid_4_records.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| Tổng hợp chi phí AWS | [billing_cost_summary_w4.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/billing_cost_summary_w4.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |
| Learner Lab đang hoạt động và chi phí | [learner_lab_active_cost.png](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1/docs/evidence/week4/learner_lab_active_cost.png) | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) |

Đối chiếu mã nguồn: [ledger_record_transaction_W3.py](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/2e0c0f538fff196707dd875fde5aec5778816ada/src/week3/ledger_record_transaction_W3.py) ([2e0c0f5](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/2e0c0f538fff196707dd875fde5aec5778816ada)) và [ledger_create_snapshot.py](https://github.com/nguyenkhang1511/Cloud_Computing_project/blob/3ea436adc16ec5c65209b81afd04ac12bc15216d/src/week3/ledger_create_snapshot.py) ([3ea436a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/3ea436adc16ec5c65209b81afd04ac12bc15216d)) đã có đuôi .py ở tuần 3, được dùng làm cơ sở cho kiểm thử tuần 4. Ảnh CloudWatch Alarm không chứng minh hàm ghi giao dịch có lệnh ghi log nghiệp vụ riêng. Các log START/END/REPORT nếu xuất hiện là log mặc định của Lambda; không mô tả chúng như chức năng ghi log tự cài đặt.

### 4.3. Lịch sử ghi nhận sản phẩm

| Ngày | Hash commit | Người thực hiện / nội dung thực tế |
| :--- | :--- | :--- |
| 31/12/2026 | [8b6e1a0](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/8b6e1a0877db513c28c40f21b99c7d945999274c) | Tạo .gitkeep cho thư mục week4 |
| 31/12/2026 | [0d0ae59](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/0d0ae59e5292aff3e6b71b501bae4f892be6c9b1) | Tinnguyen1508 — tải 10 ảnh minh chứng E2E, giám sát và chi phí |
| 31/12/2026 | [204ae1a](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/204ae1abf7362d1b3d5539888446ffd0aaaf0407) | nguyenkhang1511 — cập nhật tệp video_demo.md chứa liên kết Drive |
| 01/01/2027 | [8767660](https://github.com/nguyenkhang1511/Cloud_Computing_project/commit/8767660a094dcd01122aecb654c7f015ac550cea) | nguyenkhang1511 — tạo worklog4.md |

[Lịch sử commit thư mục tuần 4](https://github.com/nguyenkhang1511/Cloud_Computing_project/commits/main/docs/evidence/week4). Các ảnh được tải theo một đợt vào 31/12; nhóm ghi nhận điều này theo lịch sử thực tế, không chia thành các commit giả. Cần tiếp tục commit theo từng hạng mục ngay khi hoàn thành trong các giai đoạn tiếp theo.

## 5. Định hướng phát triển thành đề tài lớn

- **Tên đề tài lớn:** Financial transparency platform for non-profits.
- **Giai đoạn 2 (Phase 2, định hướng):** Merkle trees và bằng chứng toàn vẹn cho từng giao dịch (per-transaction integrity proofs).
- **Giai đoạn 3 (Phase 3, định hướng):** Tích hợp public blockchain để neo mã băm (hash anchoring).
- **Hướng nghiên cứu:** So sánh sổ cái tập trung với blockchain qua thực nghiệm đo lường độ trễ, chi phí mỗi giao dịch và chi phí xác minh trên AWS.

Tuần 4 là tuần tổng kết Giai đoạn 1; Giai đoạn 2–3 là định hướng, chưa được trình bày như kết quả đã triển khai trong tuần 4.

## 6. Khai báo sử dụng công cụ AI

- **Google Gemini:** Gợi ý danh sách đầu việc, cấu trúc báo cáo tổng kết và định dạng Markdown ban đầu.
- **ChatGPT:** Hỗ trợ cắt/tua nhanh video demo từ bản gốc xuống 9 phút 39 giây, kiểm tra đường dẫn và hash commit GitHub, rà soát và chỉnh sửa worklog theo nhận xét của giảng viên.
- **Phần nhóm tự thực hiện:** Thực hành, vận hành và kiểm thử hệ thống trên AWS Academy Learner Lab, quay video gốc, chuẩn bị minh chứng và ghi nhận thời lượng công việc. Nhóm chịu trách nhiệm đối chiếu kết quả và tính chính xác của nội dung nộp bài.
