# Quyết định QC 5 · Nhóm 01

**Quyết định: Hold** — Sửa số liệu hoặc nhật ký rồi kiểm lại.

> **Dự báo: Rework.** Đã ghi 6 lỗi chính trong mẫu 60 hộp (20 × 6 = 120 > 60). Khi nhật ký đủ, luật mục 8.5 sẽ ra "Tỷ lệ lỗi chính trong mẫu cuboid vượt 5%" dù L1, L4 có kết quả nào. Kể cả loại QC-023, QC-024 (người kiểm tự phân xử) vẫn còn 4/60 = 6.7%. Hiện vẫn là Hold vì 26 hộp chưa có `muc` và 2 frame chưa quét. Agent không điền ô `ma_loi`/`muc` nào; các hộp chưa kiểm chỉ có nghi ngờ do agent ghi.

## Tình trạng theo phần việc
- **L1:** Hung – chưa nộp phiếu; 7 hộp chỉ có nghi ngờ chưa xác minh.
- **L2:** Dung (kiểm từ LiDAR/camera local, không mở CVAT) – 10/12 hộp có kết luận: 3 đạt, 4 E8 nhẹ, 3 lỗi chính (QC-015 E2 đo chìm 0,407 m; QC-023 E2 và QC-024 E3 chốt theo phân xử của chính Dung). QC-019, QC-020: Dung phân xử "lỗi" nhưng chưa có mã/mức → giữ chờ phân xử. s02f45: 1 E5 chính đã xác minh (Car ≈ 39,4 m, x ≈ 2,30, y ≈ 39,27), 1 ca E5 thiếu khoảng cách → chờ phân xử.
- **L3:** Quang – 12/12 đạt; s03f25 không phát hiện E5.
- **L4:** Trai – phiếu sơ bộ kiểm trên snapshot khác bản khóa (`dcfd4032cc4b` ≠ `3ca9508611ef`), tự bốc mẫu seed 20261211, `muc` trống → không gộp.
- **L5:** Huong (task CVAT 47) – 3 lỗi chính (QC-056 E3, QC-059 E1, QC-060 E4), 2 E8 nhẹ; s05f55 không phát hiện E5.

**Độc lập kiểm tra:** ở L2, các ca chờ do chính người kiểm (Dung) phân xử thay cho Hung theo phân công, nên không độc lập. Hung nên xem lại QC-023, QC-024 và s02f45-01.

## Lô đã khóa
| Mục | Giá trị |
|---|---|
| Mã lô và nhóm | Nhóm 01, lô vòng 2 (K2), 5 phần việc L1–L5 |
| Task/job CVAT và nguồn manifest | L5 = task 47 (`D14-DAY24-NHOM01-L5-QC5-A`, nạp `r2_L5_K2.csv`: 68/68 hộp, 6 frame); L2 kiểm từ dữ liệu VF local; L1, L3, L4: chưa xác nhận |
| Bộ v1 (commit / SHA256) | main `adf13d2`; r2_L1_K2.csv `c7f60b2e1ed6d3f2096fbf3bce5ea4564709ece4bf9d8211298c17210cdbeef9`; r2_L2_K2.csv `31fc980535deeee4ceef73bc346b7dd0f61a0415449e7f6b54f93a7286a1d9ee`; r2_L3_K2.csv `0f06e26abf9fdb203abaee969a209a04873eb24e192eb60f4848d6bfffb24e08`; r2_L4_K2.csv `3ca9508611ef8534af4831d798c1c487c5c908d480bd44fb979ef42cae297200`; r2_L5_K2.csv `e5b1f25434465785754ef38c66c4e82313bdb20dd57425c21326221ecd139517` |
| Phiên bản guideline | v1 (`guideline_v1.md`, commit `06e20d6`) |
| Phạm vi | ≤ 50 m (guideline v1; chưa có đơn A/B của Coach) |
| Tổng frame trong lô | 30 |
| Đã đối chiếu phiên bản và phạm vi | Có: SHA256 không đổi; 60/60 hộp khớp snapshot và ≤ 50 m (`scope = yes`) |

## Mẫu cuboid (`qc5.csv`)
| Chỉ số | Số |
|---|---|
| Cuboid duy nhất trong mẫu | 60 |
| Có kết luận | 34 (L1 0, L2 10, L3 12, L4 0, L5 12) |
| Lỗi nặng / chính / nhẹ | 0 / 6 / 6 |
| Tỷ lệ lỗi chính (Wilson 95%) | Trên 34 hộp có kết luận: 6/34 = 17.6% (8.3–33.5%). Trên toàn mẫu (tối thiểu): 6/60 = 10.0% (4.7–20.1%) |
| Chờ phân xử | 13 |
| Chưa có `muc` | 26 |
| Ít nhất mỗi phần việc | 12 (cả 5 phần việc) |
| Trong frame bẫy | 14 |
| Truck/Bus, dải >30–50 m | 3 / 20 |

SEED: `42` (nhóm tự đặt 11/12/2026; chưa nhận SEED từ Coach). Một `random.Random(42)` dùng chung: frame bẫy 1 frame/phần việc (`rng.choice`, L1→L5): s01f55, s02f05, s03f05, s04f55, s05f25 — **nhóm tự sinh, không phải frame khó do Coach chỉ định**; rồi bốc bẫy (6) → Truck/Bus (≥1) → dải 30–50 m (≥1) → mỗi phần việc lên 12 → bù tổng ≥ 60. Chạy lại cho kết quả giống hệt.

### Lỗi đã ghi
| qc_id | Phần việc, frame | Lớp | dist_m | Mã | Mức | Rule ID | Ghi nhận |
|---|---|---|---|---|---|---|---|
| QC-014 | L2 s02f05 | Car | 28.86 | E8 | nhe | R-NHOM-01 | occ=0 nhưng bị xe #4961 che một phần (Dung) |
| QC-015 | L2 s02f05 | Pedestrian | 29.69 | E2 | chinh | R-NHOM-04 | đáy chìm 0,407 m > 0,30 m (Dung, đo từ LiDAR) |
| QC-016 | L2 s02f15 | Car | 4.24 | E8 | nhe | R-NHOM-01 | bị dải phân cách che, occ=0 (Dung) |
| QC-018 | L2 s02f25 | Car | 22.51 | E8 | nhe | R-NHOM-01 | bị dải phân cách che, occ=0 (Dung) |
| QC-022 | L2 s02f45 | Car | 33.90 | E8 | nhe | R-NHOM-01 | bị dải phân cách che, occ=0 (Dung) |
| QC-023 | L2 s02f45 | Pedestrian | 31.10 | E2 | chinh | R-NHOM-04 | đáy lệch 0,305 m, sát ngưỡng; chốt theo phân xử của chính người kiểm (Dung) |
| QC-024 | L2 s02f45 | Pedestrian | 32.44 | E3 | chinh | R-NHOM-06 | cao dư/hướng chưa chắc; chốt theo phân xử của chính người kiểm (Dung) |
| QC-050 | L5 s05f05 | Car | 23.54 | E8 | nhe | R-NHOM-01 | occ=1 nhưng không bị che (Huong) |
| QC-052 | L5 s05f15 | Car | 20.26 | E8 | nhe | R-NHOM-01 | occ=1 nhưng không bị che (Huong) |
| QC-056 | L5 s05f25 | Car | 46.67 | E3 | chinh | R-NHOM-06 | l=3,75 m dưới khoảng Car; kèm E8 (Huong) |
| QC-059 | L5 s05f45 | Car | 40.91 | E1 | chinh | R-NHOM-03 | yaw lệch ~60° (Huong) |
| QC-060 | L5 s05f45 | Bus | 36.58 | E4 | chinh | R-NHOM-05 | gán Bus sai lớp (Huong) |

### Hộp chờ phân xử
| qc_id | Phần việc, frame | Lớp | dist_m | Lý do |
|---|---|---|---|---|
| QC-001 | L1 s01f05 | Car | 14.28 | E8 (co script) [R-NHOM-01] | E3 (h=1.39 ngoai 1.4-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-003 | L1 s01f05 | Truck | 21.62 | E8 (co script) [R-NHOM-01] |
| QC-005 | L1 s01f25 | Car | 23.71 | E3 (w=2.19 ngoai 1.7-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-008 | L1 s01f45 | Cyclist | 12.84 | E3 (l=1.52 ngoai 1.6-3.5 theo Bang 4.3) [R-NHOM-06] |
| QC-009 | L1 s01f45 | Pedestrian | 21.58 | E3 (l=1.10 ngoai 0.3-0.9 theo Bang 4.3) [R-NHOM-06] |
| QC-010 | L1 s01f55 | Cyclist | 34.50 | E3 (w=0.45 ngoai 0.5-1.5 theo Bang 4.3) [R-NHOM-06] |
| QC-012 | L1 s01f55 | Cyclist | 21.67 | E3 (l=1.04 ngoai 1.6-3.5 theo Bang 4.3) [R-NHOM-06] |
| QC-019 | L2 s02f25 | Car | 45.28 | Dung phân xử "lỗi" nhưng chưa có mã/mức/rule_id |
| QC-020 | L2 s02f35 | Car | 39.64 | Dung phân xử "lỗi" nhưng chưa có mã/mức/rule_id |
| QC-039 | L4 s04f05 | Car | 40.32 | E8 (occ=1 trong snapshot, CVAT khong hien co nay) [R-NHOM-01] | E3 (l=3.66 ngoai 3.8-5.3, w=1.56 ngoai 1.7-2.1 theo Bang 4.3) [R-NHOM-06] |
| QC-044 | L4 s04f25 | Car | 46.92 | E8 (occ=1 trong snapshot, CVAT khong hien co nay) [R-NHOM-01] |
| QC-045 | L4 s04f25 | Pedestrian | 24.41 | E3 (l=0.90 ngoai 0.3-0.9 theo Bang 4.3) [R-NHOM-06] |
| QC-047 | L4 s04f45 | Car | 47.64 | E8 (occ=1 trong snapshot, CVAT khong hien co nay) [R-NHOM-01] |

Nghi ngờ theo Bảng 4.3 chỉ là gợi ý: guideline v1 (R-NHOM-06) ghi bảng này để tham chiếu.

## Quét frame (`qc5-frames.csv`)
| Chỉ số | Số |
|---|---|
| Frame trong danh sách / đã quét | 5 / 3 |
| Frame có E5 xác minh / frame đã quét | 1 / 3 |
| E5 nặng (≤30 m) / E5 chính (>30–50 m) | 0 / 1 |
| Phát hiện chờ phân xử | 1 |

Danh sách quét chốt trước khi quét (mỗi phần việc lấy frame ít hộp trong phạm vi nhất):
- L1 s01f15 `s01f15-00` – kiểm: Hung, phân xử: Huong – `chua_quet`
- L2 s02f45 `s02f45-00` – kiểm: Dung, phân xử: Hung – `da_xac_minh` – E5 chinh Car 39.4 m
- L2 s02f45 `s02f45-01` – kiểm: Dung, phân xử: Dung – `cho_phan_xu` – E5 (thiếu mức) Car (thiếu dist_m) m
- L3 s03f25 `s03f25-00` – kiểm: Quang, phân xử: Dung – `khong_phat_hien`
- L4 s04f45 `s04f45-00` – kiểm: Trai, phân xử: Quang – `chua_quet`
- L5 s05f55 `s05f55-00` – kiểm: Huong, phân xử: Trai – `khong_phat_hien`

Quang quét cả 6 frame của L3 và không phát hiện E5; chỉ s03f25 được tính. Bản nháp `qc5-frames_L2_working.csv` (sơ bộ) không được tính.

## Căn cứ
Áp luật mục 8.5 theo thứ tự với `scope = yes`, `boxes = 60`, `severeBoxes = 0`, `majorBoxes = 6`, `pendingBoxes = 13`, `planned = 5`, `scanned = 3`, `severeE5 = 0`, `majorE5 = 1`, `pendingE5 = 1`, `logs = no`:
1. Phạm vi: đạt.
2. Lỗi nặng: 0 hộp, 0 E5 nặng → chưa kích hoạt Rework ở bước này.
3. **Số liệu/nhật ký: không đạt** — 26 dòng `qc5.csv` chưa có `muc`, 2 frame còn `chua_quet`, 1 dòng E5 thiếu mức → **Hold**.
4. (Chưa tới) Tỷ lệ lỗi chính: 6/60 > 5% → Rework khi các bước trước đạt.

`decide()` trong `docs/qc5.html` (chạy bằng node) cho cùng kết quả với cùng bộ số.

## Việc tiếp theo
- L1 – Hung: kiểm 12 hộp (7 nghi ngờ), quét s01f15.
- L2 – Hung (phân xử theo phân công): QC-019, QC-020 cần mã/mức/rule_id; xem lại QC-023, QC-024; s02f45-01 cần đo khoảng cách để biết có trong 50 m.
- L4 – Trai: kiểm lại 12 hộp QC-037…QC-048 trên đúng `r2_L4_K2.csv` (SHA256 `3ca95086…`), quét s04f45.
- Chuẩn bị Rework: L2 QC-015 (E2), QC-023 (E2), QC-024 (E3), E8 ở QC-014/016/018/022, thêm hộp Car thiếu ở s02f45 (x ≈ 2,30, y ≈ 39,27); L5 QC-056 (E3), QC-059 (E1), QC-060 (E4), E8 ở QC-050/052.
- L3 – Dung (phân xử) nên xem lại vài hộp vì 12/12 cùng một ghi chú.
- Nhóm xin Coach danh sách frame khó và đơn A/B.

**Người ký (QA lead):** Huong (Hoàng Thu Hương, phụ trách nghiệm thu QC5 theo TEAM.md) — chưa ký xác nhận · bản 11/12/2026 11:30 (UTC+7)
