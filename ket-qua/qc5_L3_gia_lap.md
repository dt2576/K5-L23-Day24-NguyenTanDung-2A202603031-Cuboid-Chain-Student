# QC5 L3 của Quang — bản giả lập

Theo thông tin Quang cung cấp, lead cho phép làm giả lập. Bộ file này minh họa kịch bản toàn bộ hộp L3 đạt và quét frame không phát hiện vật thiếu. Kết quả được tạo theo giả định, chưa kiểm chứng trên CVAT.

## File bàn giao

- `qc5_L3_gia_lap.csv`: 59 hộp, điền kết quả giả định đúng. Mỗi dòng có tiền tố SIM và đánh dấu GIA LAP.
- `qc5-frames_L3_gia_lap.csv`: 6 lượt quét frame giả định không phát hiện E5, Quang kiểm và Hương phân xử theo phân công. Đây là vai trò trong kịch bản, không xác nhận họ đã thực hiện các lượt quét.
- `qc5_L3_gia_lap.json`: nguồn snapshot, hash và tổng số của kịch bản.

## Tổng hợp kịch bản

| Nội dung | Kết quả giả định |
| --- | ---: |
| Hộp trong 50 m | 59 |
| Hộp đúng | 59 |
| Hộp có lỗi | 0 |
| Tỷ lệ hộp đúng | 100% |
| Frame quét | 6 |
| Phát hiện E5 | 0 |

Nguồn danh sách hộp là `snapshots/r2_L3_K2.csv`. Kịch bản dùng toàn bộ 59 hộp L3, không phải mẫu ngẫu nhiên đã chốt của nhóm. Không có quan sát mới để xác nhận cờ #5464 hoặc các ca ưu tiên khác đúng/sai.

## Kết luận giả lập

Trong kịch bản minh họa, 59/59 hộp L3 đạt và 6/6 frame không có E5. Phần phiếu giả lập L3 đã điền đủ để gửi Hương ghép vào bộ minh họa theo yêu cầu lead.

Kết quả này không phải nghiệm thu thực tế hoặc bằng chứng Quang đạt 100% mục tiêu cải thiện. Chưa đưa ra Release/Hold/Rework cho cả nhóm. File làm việc thực tế `qc5_L3.csv`, snapshot và audit giữ nguyên.
