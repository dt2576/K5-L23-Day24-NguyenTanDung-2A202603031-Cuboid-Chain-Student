# QC5 L3 của Quang

Quang kiểm QC5 L3, Hương phân xử. Tác giả L3 là Trại, K1 Hùng, K2 Hương.

## File làm việc

`qc5_L3.csv` có danh sách 59 hộp trong 50 m từ `snapshots/r2_L3_K2.csv`, trên 6 frame s03f05, s03f15, s03f25, s03f35, s03f45, s03f55. Các cột frame, box_id, class và dist_m đã điền từ snapshot. Khoảng cách tính bằng căn bậc hai của x²+y².

File `qc5.csv` Quang gửi chỉ có tiêu đề cột. Danh sách 59 hộp là dữ liệu chuẩn bị từ snapshot K2, chưa phải mẫu QC5 đã chốt hoặc kết quả kiểm. Các cột kết quả đang để trống.

## Cách làm

1. Nhận danh sách mẫu và hướng dẫn đã chốt từ Hương. Giữ các dòng được chọn, không tự coi cả 59 dòng là đã kiểm. Theo lab, nhóm cần ít nhất 60 hộp, ít nhất 10 mỗi phần việc, có mẫu frame khó và lấy mẫu có seed. Nếu kiểm đủ 59 hộp L3 thì ghi rõ là kiểm toàn bộ L3.
2. Kiểm trên máy chủ task hoặc import bản backup L3 chứa đúng K2 vòng 2. Không import riêng `qc5_L3.csv` làm annotation CVAT. Đối chiếu frame và ID với snapshot trước khi kiểm. Task 46 trên máy Hương từng chứa vòng 1, không dùng làm đầu vào QC5 nếu chưa cập nhật đúng bản.
3. Với mỗi hộp trong mẫu, xem camera và Top/Side/Front theo guideline v1. Điền đúng/sai, mã lỗi, mức, Rule ID theo hướng dẫn của Hương. Ca chưa rõ ghi bằng chứng và gửi Hương phân xử. Chỉ điền kết quả của hộp đã xem.
4. Quét ít nhất một frame L3 để tìm vật thiếu, ưu tiên frame khó hoặc thưa hộp theo danh sách Hương chốt. Ghi lượt quét trong phiếu frame theo mẫu `docs/qc5-frames.csv`; phiếu cuboid không thay lượt quét E5.
5. Gửi Hương file kết quả L3 và nhật ký quét frame để tổng hợp QC5. Giữ nguyên snapshot các giai đoạn trước.

## Các ca L3 nên đối chiếu với hướng dẫn lấy mẫu

- s03f35 #5464: E3 được K2 giữ có giải trình.
- s03f15 #5453: hướng và dài/rộng của Cyclist.
- s03f05 #5429: đáy đã được Hùng sửa ở K1.
- s03f55 #5485: đáy Bus.
- s03f25 và s03f35: ít hộp, cần quét cả vùng chưa có hộp để tìm E5.

Các ca trên là đầu mối kiểm từ hồ sơ L3, không thay mẫu ngẫu nhiên và các frame khó do Coach chỉ định. Chưa có kết quả QC5 hoặc quyết định nghiệm thu trong file chuẩn bị này.
