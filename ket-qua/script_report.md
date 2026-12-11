# Báo cáo đánh giá Script QC

Cập nhật 11/12/2026. Đánh giá dùng 7 luật QC, cấu hình Conservative, bán kính QC 50 m; guideline vòng 1 v0 và vòng 2 v1. Cờ QC là gợi ý để người kiểm tra xem lại, không tự xác nhận nhãn sai.

## 1. Bảy luật QC

- **R_PTS (E6):** gắn cờ hộp có dưới 5 điểm LiDAR.
- **R_DUP (E6):** gắn cờ cặp cuboid trùng lặp theo IoU 3D > 0,30.
- **R_DAY (E2):** so đáy hộp với mặt đường cục bộ; Conservative yêu cầu độ lệch vượt 0,30 m + 2σ.
- **R_SIZE (E3):** kiểm tra kích thước với cụm điểm quan sát được; hạn chế kết luận từ mặt bị che hoặc thiếu điểm.
- **R_CENTER (E7):** kiểm tra lệch tâm khi cụm điểm đủ độ phủ và ổn định.
- **R_YAW (E1):** kiểm tra hướng trục khi cụm điểm đủ dài và PCA ổn định; không phát hiện chắc chắn đảo đầu 180°.
- **R_OCCLUDED (E8):** phát hiện dấu hiệu vật bị che nhưng chưa bật thuộc tính occluded; không tự tắt thuộc tính đã bật.

Các luật có thể bỏ sót lỗi hoặc tạo cờ cần bác bỏ; vẫn cần đối chiếu camera và LiDAR. Không đổi ngưỡng chỉ để tăng số khớp audit.

## 2. Vòng 1

Đối chiếu audit 67 dòng trên 10 snapshot T/K1, 30 frame và 729 lượt hộp trong 50 m. Có 56 lỗi gắn được hộp, 10 lỗi E5 thiếu vật không có hộp ở đầu vào và 1 lỗi ngoài phạm vi 50 m.

- 161 cờ; 23 TP và 33 FN theo audit có hộp.
- Recall audit: **23/56 = 41,07%**.
- Precision tối thiểu: **23/161 = 14,29%**; đây là cận dưới vì các cờ chưa khớp audit chưa được xác minh là FP.
- Hồ sơ rà soát 138 cờ ghi nhận 87 cờ có cơ sở giữ, 4 cờ E3 đánh giá nhầm trên 2 vật và 47 cờ chưa đủ bằng chứng. Các kết luận này chờ nhóm duyệt; không cộng thay đổi này vào TP.

Kết quả audit không phải nhãn Gold và không đại diện cho các lỗi chưa được ghi nhận. E4 sai lớp và E5 thiếu vật không được 7 luật phát hiện đầy đủ.

## 3. Vòng 2 theo audit Hùng

Đánh giá 10 snapshot T/K1 trước sửa, 30 frame và 718 lượt hộp trong 50 m với guideline v1. Audit có 8 dòng, tập trung một lỗi ở L3 và bảy ở L4.

- 72 cờ; **7 TP audit, 1 FN audit**, 65 cờ chưa khớp audit.
- Recall trên audit hiện có: **7/8 = 87,50%**.
- Precision tối thiểu: **7/72 = 9,72%**. FP, TN và Precision đầy đủ chưa xác định; không xem 65 cờ chưa khớp là FP.
- FN là E2 ở L3, frame s03f05, ID 5429. Độ lệch đáy 0,3283 m thấp hơn ngưỡng Conservative 0,3852 m sau biên bất định. Giữ nguyên ngưỡng v1.

Audit nhỏ và chưa bao phủ đầy đủ các phần/lượt; số đo này không chứng minh chất lượng toàn nhóm hoặc cải thiện thuật toán so với vòng 1. Các phần không có dòng audit không được coi là không có lỗi.

## 4. Hồ sơ lượt kiểm của Trại và cải thiện cá nhân

Trại xác nhận giữ nguyên nhãn K1 L1 và K2 L2 theo guideline v1. K1 L1 có 98 hộp tổng, 97 trong phạm vi QC và 19 cờ được giải trình; K2 L2 có 55 hộp tổng, 53 trong phạm vi và 6 cờ được giải trình. Đây là xác nhận giữ bản bàn giao, không phải xác nhận đã kiểm hết mọi hộp/frame hoặc không còn lỗi. Một cờ E3 đề xuất FP và 24 trường hợp E2/E8 vẫn cần nhóm phân xử.

Chỉ số cá nhân được chọn là E8 trong lượt tác giả L3, tính trên hộp trong 50 m: vòng 1 ghi nhận 6/62 (**9,68%**), mục tiêu đề xuất giảm một nửa là **≤4,84%**. Vòng 2 có 59 hộp; audit hiện có không ghi nhận E8, nhưng review độc lập L3 chưa hoàn tất. Vì vậy mức cải thiện cá nhân **chưa thể chốt**; việc chưa có dòng E8 không chứng minh đã kiểm hết hoặc đạt mục tiêu. Tạm tính tỷ lệ đạt rubric là 0 khi thiếu bằng chứng so sánh đầy đủ, không phải kết luận có 0 lỗi. Hùng cần giữ trạng thái chưa chốt khi tổng hợp cho đến khi có phạm vi review đầy đủ và đối chiếu được.

## 5. Kết luận

Bộ 7 luật và cấu hình Conservative được giữ nguyên để nhóm dùng ở vòng 2. Kết quả vòng 2 đã được đo trên audit 8 dòng trong phạm vi nêu trên; cần bổ sung audit hoặc xác nhận review đầy đủ để tính các chỉ số toàn lô và chốt cải thiện cá nhân. Báo cáo này chỉ công bố phần phương pháp, số đo và giới hạn cần cho hồ sơ nhóm.
