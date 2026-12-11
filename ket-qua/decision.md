# Quyết định QC 5 · Nhóm 01

**Quyết định: Hold** — Sửa số liệu hoặc nhật ký rồi kiểm lại.

> Đã xác minh 24/60 hộp (L3, L5) và 2/5 frame quét. L3: Quang, 12/12 đạt, s03f25 không phát hiện E5. L5: Huong kiểm trên task CVAT 47, có 3 lỗi chính và 2 lỗi nhẹ, s05f55 không phát hiện E5. Chưa có phiếu kiểm hợp lệ: L1, L2, L4; 13 hộp ở các lô này chỉ có **nghi ngờ chưa xác minh** do agent ghi (`ambiguous_pending=yes`) từ cờ `checks.py`, cờ `occluded` và Bảng 4.3. Agent không điền ô `ma_loi`/`muc` nào. Nhóm gặp vướng kỹ thuật (task CVAT nằm trên máy riêng của từng người) nên chưa kiểm xong trong buổi.

## Lô đã khóa
| Mục | Giá trị |
|---|---|
| Mã lô và nhóm | Nhóm 01, lô vòng 2 (K2), 5 phần việc L1–L5 |
| Task/job CVAT và nguồn manifest | L5 = task 47 (`D14-DAY24-NHOM01-L5-QC5-A`, nạp `r2_L5_K2.csv`: 68/68 hộp, 6 frame); L1–L4: chưa xác nhận |
| Bộ v1 (commit / SHA256) | main `adf13d2`; r2_L1_K2.csv `c7f60b2e1ed6d3f2096fbf3bce5ea4564709ece4bf9d8211298c17210cdbeef9`; r2_L2_K2.csv `31fc980535deeee4ceef73bc346b7dd0f61a0415449e7f6b54f93a7286a1d9ee`; r2_L3_K2.csv `0f06e26abf9fdb203abaee969a209a04873eb24e192eb60f4848d6bfffb24e08`; r2_L4_K2.csv `3ca9508611ef8534af4831d798c1c487c5c908d480bd44fb979ef42cae297200`; r2_L5_K2.csv `e5b1f25434465785754ef38c66c4e82313bdb20dd57425c21326221ecd139517` |
| Phiên bản guideline | v1 (`guideline_v1.md`, commit `06e20d6`) |
| Phạm vi | ≤ 50 m (guideline v1; chưa có đơn A/B của Coach) |
| Tổng frame trong lô | 30 |
| Đã đối chiếu phiên bản và phạm vi | Có: SHA256 không đổi; 60/60 hộp khớp snapshot và ≤ 50 m (`scope = yes`) |

## Mẫu cuboid (`qc5.csv`)
| Chỉ số | Số |
|---|---|
| Cuboid duy nhất trong mẫu | 60 |
| Đã xác minh | 24 (L1 0, L2 0, L3 12, L4 0, L5 12) |
| Lỗi nặng / chính / nhẹ (đã xác minh) | 0 / 3 / 2 |
| Tỷ lệ lỗi chính (Wilson 95%) | Trên 24 hộp đã xác minh: 3/24 = 12.5% (4.3–31.0%). Nếu 36 hộp còn lại không có lỗi chính: 3/60 = 5.0% (1.7–13.7%) |
| Chờ phân xử (nghi ngờ chưa xác minh) | 13 |
| Chưa có `muc` | 36 |
| Ít nhất mỗi phần việc | 12 (cả 5 phần việc) |
| Trong frame bẫy | 14 |
| Truck/Bus, dải >30–50 m | 3 / 20 |

**Ngưỡng 5%:** luật Rework khi `20 × majorBoxes > boxes`. Hiện 20 × 3 = 60 so với 60: chưa vượt. Chỉ cần thêm 1 lỗi chính được xác minh ở L1, L2 hoặc L4 là lô thành **Rework**. Ranh giới 5% là quy ước, khoảng tin cậy còn rộng.

SEED: `42` (nhóm tự đặt 11/12/2026; chưa nhận SEED từ Coach). Một `random.Random(42)` dùng chung: frame bẫy 1 frame/phần việc (`rng.choice`, L1→L5): s01f55, s02f05, s03f05, s04f55, s05f25 — **nhóm tự sinh, không phải frame khó do Coach chỉ định**; rồi bốc bẫy (6) → Truck/Bus (≥1) → dải 30–50 m (≥1) → mỗi phần việc lên 12 → bù tổng ≥ 60. Chạy lại cho kết quả giống hệt.

### Lỗi đã xác minh
| qc_id | Phần việc, frame | Lớp | dist_m | Mã | Mức | Rule ID | Ghi nhận |
|---|---|---|---|---|---|---|---|
| QC-050 | L5 s05f05 | Car | 23.54 | E8 | nhe | R-NHOM-01 | occ=1 nhung khong bi che |
| QC-052 | L5 s05f15 | Car | 20.26 | E8 | nhe | R-NHOM-01 | occ=1 nhung khong bi che |
| QC-056 | L5 s05f25 | Car | 46.67 | E3 | chinh | R-NHOM-06 | l=3.75 m duoi khoang Car; kem E8 (occ=1 sai) |
| QC-059 | L5 s05f45 | Car | 40.91 | E1 | chinh | R-NHOM-03 | yaw 211.4 do, lech ~60 do so voi huong di chuyen |
| QC-060 | L5 s05f45 | Bus | 36.58 | E4 | chinh | R-NHOM-05 | gan Bus sai lop (Bus <-> Truck/minibus); kich thuoc 9.84 x 2.30 m |

### Hộp nghi ngờ chưa xác minh
Ưu tiên **QC-015** (Pedestrian 1,16 × 1,00 × 2,20 m, có cờ `R_DAY`): nếu xác minh là E4 Pedestrian/Cyclist thì là lỗi nặng → Rework.

| qc_id | Phần việc, frame | Lớp | dist_m | Nghi ngờ (chưa xác minh) |
|---|---|---|---|---|
| QC-001 | L1 s01f05 | Car | 14.28 | E8 (co script) [R-NHOM-01] | E3 (h=1.39 ngoai 1.4-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-003 | L1 s01f05 | Truck | 21.62 | E8 (co script) [R-NHOM-01] |
| QC-005 | L1 s01f25 | Car | 23.71 | E3 (w=2.19 ngoai 1.7-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-008 | L1 s01f45 | Cyclist | 12.84 | E3 (l=1.52 ngoai 1.6-3.5 theo Bang 4.3) [R-NHOM-06] |
| QC-009 | L1 s01f45 | Pedestrian | 21.58 | E3 (l=1.10 ngoai 0.3-0.9 theo Bang 4.3) [R-NHOM-06] |
| QC-010 | L1 s01f55 | Cyclist | 34.50 | E3 (w=0.45 ngoai 0.5-1.5 theo Bang 4.3) [R-NHOM-06] |
| QC-012 | L1 s01f55 | Cyclist | 21.67 | E3 (l=1.04 ngoai 1.6-3.5 theo Bang 4.3) [R-NHOM-06] |
| QC-014 | L2 s02f05 | Car | 28.86 | E8 (co script) [R-NHOM-01] | E3 (w=1.68 ngoai 1.7-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-015 | L2 s02f05 | Pedestrian | 29.69 | E2 (co script) [R-NHOM-04] | E3 (l=1.16 ngoai 0.3-0.9, w=1.00 ngoai 0.3-0.9, h=2.20 ngoai 0.9-1.95 theo Bang 4.3) [R-NHOM-06] |
| QC-039 | L4 s04f05 | Car | 40.32 | E8 (occ=1 trong snapshot, CVAT khong hien co nay) [R-NHOM-01] | E3 (l=3.66 ngoai 3.8-5.3, w=1.56 ngoai 1.7-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-044 | L4 s04f25 | Car | 46.92 | E8 (occ=1 trong snapshot, CVAT khong hien co nay) [R-NHOM-01] |
| QC-045 | L4 s04f25 | Pedestrian | 24.41 | E3 (l=0.90 ngoai 0.3-0.9 theo Bang 4.3) [R-NHOM-06] |
| QC-047 | L4 s04f45 | Car | 47.64 | E8 (occ=1 trong snapshot, CVAT khong hien co nay) [R-NHOM-01] |

Kích thước ngoài Bảng 4.3 chỉ là gợi ý: guideline v1 (R-NHOM-06) ghi bảng này để tham chiếu, và vài hộp chỉ lệch ở mức làm tròn (QC-001 h 1,39 m; QC-045 l 0,90 m).

Phiếu sơ bộ L4 của Trai (`qc5_L4.csv`, 10 hộp, seed 20261211, hash snapshot `dcfd4032cc4b` khác bản khóa `3ca9508611ef`, `muc` trống, trạng thái `SOAT_SO_BO_CHO_HUONG_CHOT`) không được gộp vì không kiểm trên bộ v1 đã khóa và không theo mẫu đã bốc.

## Quét frame (`qc5-frames.csv`)
| Chỉ số | Số |
|---|---|
| Frame trong danh sách / đã quét | 5 / 2 |
| Frame có E5 xác minh / frame đã quét | 0 / 2 |
| E5 nặng (≤30 m) / E5 chính (>30–50 m) | 0 / 0 |
| Phát hiện chờ phân xử | 0 |

Danh sách quét chốt trước khi quét (mỗi phần việc lấy frame ít hộp trong phạm vi nhất, nơi dễ có E5):
- L1 s01f15 (11 hộp trong phạm vi) – kiểm: Hung, phân xử: Huong – `chua_quet`
- L2 s02f45 (6 hộp trong phạm vi) – kiểm: Dung, phân xử: Hung – `chua_quet`
- L3 s03f25 (5 hộp trong phạm vi) – kiểm: Quang, phân xử: Dung – `khong_phat_hien`
- L4 s04f45 (8 hộp trong phạm vi) – kiểm: Trai, phân xử: Quang – `chua_quet`
- L5 s05f55 (2 hộp trong phạm vi) – kiểm: Huong, phân xử: Trai – `khong_phat_hien`

Quang quét cả 6 frame của L3 và không phát hiện E5; chỉ s03f25 được tính. Bản nháp `qc5-frames_L2_working.csv` (sơ bộ, `chua_xac_minh`) không được tính.

## Căn cứ
Áp luật mục 8.5 theo thứ tự với `scope = yes`, `boxes = 60`, `severeBoxes = 0`, `majorBoxes = 3`, `pendingBoxes = 13`, `planned = 5`, `scanned = 2`, `severeE5 = 0`, `logs = no`:
1. Phạm vi: đạt.
2. Lỗi nặng đã xác minh: 0 hộp, 0 E5 → chưa kích hoạt Rework.
3. **Số liệu/nhật ký: không đạt** — 36 dòng `qc5.csv` chưa có `muc` và 3 frame còn `chua_quet` → **Hold**.

Hạn ngạch mẫu đã đạt (60 ≥ 60; 12 ≥ 10 mỗi phần việc; 14 ≥ 6 ở frame bẫy; có Truck/Bus và dải xa). Kể cả khi nhật ký đủ, 13 ca chờ phân xử vẫn giữ Hold. `decide()` trong `docs/qc5.html` (chạy bằng node) cho cùng kết quả với cùng bộ số.

## Việc tiếp theo
- L1 – Hung kiểm (Huong phân xử): tạo task từ `r2_L1_K2.csv`, xác minh 12 hộp (7 nghi ngờ), quét s01f15.
- L2 – Dung kiểm (Hung phân xử): xác minh 12 hộp, **ưu tiên QC-015**, quét s02f45.
- L4 – Trai kiểm (Quang phân xử): kiểm lại trên đúng `r2_L4_K2.csv` (SHA256 `3ca95086…`) và 12 hộp QC-037…QC-048 trong `qc5-giao-viec/phieu/qc5_L4.csv`, quét s04f45.
- L5 – đã xác minh. Nếu lô ra Rework: sửa QC-056 (E3), QC-059 (E1), QC-060 (E4), QC-050 và QC-052 (E8) trên task L5 của tác giả (Hung).
- L3 – Dung (phân xử) nên xem lại vài hộp vì 12/12 cùng một ghi chú, không có bằng chứng theo hộp.
- Nhóm xin Coach danh sách frame khó và đơn A/B; nếu khác thì rút mẫu lại trước khi kiểm.

**Người ký (QA lead):** Huong (Hoàng Thu Hương, phụ trách nghiệm thu QC5 theo TEAM.md) — chưa ký xác nhận · bản 11/12/2026 11:10 (UTC+7)
