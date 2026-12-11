# Thông tin phiên thực hành Day 24

## 1. Thông tin chung

- Nhóm: 01
- Ngày thực hiện: 10/12/2026
- Trưởng nhóm: Nguyễn Tấn Dũng
- Mã sinh viên: 2A202603031
- Số thành viên: 5
- Nguồn dữ liệu: Data-VF
- Số sequence: 5
- Số lát dữ liệu: 5
- Tổng số frame: 30
- Số frame mỗi lát: 6
- SEED: Chưa xác nhận. Danh sách frame được chọn
  theo phương pháp lấy mẫu cách đều tại các vị trí cố định.

## 2. Danh sách frame

| Lát | Sequence | Danh sách frame | Số lượng |
| --- | --- | --- | ---: |
| L1 | s01 | s01f05, s01f15, s01f25, s01f35, s01f45, s01f55 | 6 |
| L2 | s02 | s02f05, s02f15, s02f25, s02f35, s02f45, s02f55 | 6 |
| L3 | s03 | s03f05, s03f15, s03f25, s03f35, s03f45, s03f55 | 6 |
| L4 | s04 | s04f05, s04f15, s04f25, s04f35, s04f45, s04f55 | 6 |
| L5 | s05 | s05f05, s05f15, s05f25, s05f35, s05f45, s05f55 | 6 |
| Tổng | 5 sequence | | 30 |

- Phương pháp lấy mẫu: Lấy cách đều trên 5 sequence.
- Vị trí frame: 05, 15, 25, 35, 45, 55.
- SHA256 ghi nhận ban đầu:
  8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29
- SHA256 file danh sách frame lưu local:
  192628fd617a59fd531d75ec54fe343a1d6be09f0d4a41831df7abe215c39a0c

Danh sách frame được trình bày trực tiếp trong hồ sơ này.
File danh sách gốc được lưu local sau khi tinh gọn repository.

## 3. Lịch phân công

- Vòng 1: schedule.csv
- Vòng 2: schedule_r2.csv

Vòng 2 giữ nguyên tác giả T và hoán đổi vai trò K1, K2
theo lịch phân công.

## 4. Cấu hình pre-label L1

- Mô hình: PointPillars
- Trọng số: epoch_160.pth
- score_thr: 0.3
- min_points: 10

## 5. Quy trình thực hiện

- Vòng 1: Annotation, K1, K2 theo guideline v0.
- Vòng 2: Áp dụng guideline v1 và cổng kiểm tra QC.
- Nghiệm thu: QC5 và đối chiếu Gold theo yêu cầu bài lab.

## 6. Hồ sơ snapshot

- Pre-label (R0): 5 snapshot.
- Vòng 1: 15 snapshot.
- Vòng 2: 15 snapshot.
- Tổng cộng: 35 snapshot.

Toàn bộ snapshot chính thức được lưu trong snapshots/.
Các file trung gian và hồ sơ cá nhân được lưu local.

## 7. Xác minh tính toàn vẹn danh sách frame

- Phương pháp tính SHA256: chuẩn hóa xuống dòng LF.
- SHA256 chuẩn: 8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29
- SHA256 file lưu local với CRLF: 192628fd617a59fd531d75ec54fe343a1d6be09f0d4a41831df7abe215c39a0c
- Kết quả: SHA256 sau chuẩn hóa LF khớp giá trị ban đầu.
- Chênh lệch chỉ do định dạng xuống dòng trên Windows.
- Danh sách 30 frame được bảo toàn.
