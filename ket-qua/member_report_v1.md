# Báo cáo điểm yếu v1 (Sau Vòng 2) · Nhóm Day 24 (L1–L5)

Nguồn chính thức trên `main`:
- Vòng 1: `ket-qua/audit_log_r1.csv` (**67 dòng**) & `ket-qua/schedule.csv`
- Vòng 2: `ket-qua/audit_log_r2.csv` (**8 dòng đã xác nhận**), `ket-qua/schedule_r2.csv`, `ket-qua/script_report.md` & 15 snapshot Vòng 2 (`ket-qua/snapshots/r2_*.csv`)
- Đối chiếu hồ sơ bàn giao Vòng 2 của các thành viên: nhánh `quang` (`fda603a`), nhánh `trai` (`e13492d` / `f0cc1b6`), nhánh `feat/dung-r2-member-report` (`0b095d6`) và nhánh `huong` (`91b0778`).

## Bảng 1 · Mã lỗi × tác giả ở Vòng 2 (nguồn `T` theo `ket-qua/audit_log_r2.csv`)

| Tác giả | Lát | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng nguồn `T` R2 | Tổng nguồn `T` R1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dung | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(chưa kiểm trực quan đủ)* | 4 |
| Quang | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(chưa kiểm trực quan đủ)* | 9 |
| Trai | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 mới kiểm 4 hộp)* | 6 |
| Huong | L4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 |
| Hung | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 giữ nguyên, 2 cảnh báo `#3266`)* | 0 |
| **Tổng** | **L1–L5** | **0** | **1** | **0** | **0** | **0** | **0** | **0** | **0** | **1** | **19** |

*(Phân bổ nguồn lỗi trên **8 dòng lỗi đã xác nhận** ở Vòng 2: **1 lỗi nguồn `T`** (`12,5%` — `s04f25 #4890` `E2`) và **7 lỗi nguồn `PL`** (`87,5%` — `s03f05 #5429` `E2`, `s04f05 #4823/#4828` `E2`, `#4847` `E8`, `s04f15 #4861` `E8`, `#4873` `E6`, `s04f55 #4939` `E2`), **0 lỗi gây thêm (`nguon_loi = K1`)**, **0 lỗi nặng** `E1`/`E5 ≤ 30 m` trong phạm vi 8 dòng đã ghi nhận.)*

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (Vòng 2: `K1` bỏ, `K2` mới bắt) và Gây thêm

| Người kiểm (`K1` Vòng 2) | Lát kiểm `K1` R2 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt R2 | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trai | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K1/K2 giữ nguyên L1; 19 cảnh báo chưa kiểm trực quan)* | 0 |
| Huong | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K1/K2 giữ nguyên L2; 6 cảnh báo giải trình giữ)* | 0 |
| Hung | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 Hương giữ nguyên K1, mới kiểm một phần 4 hộp)* | 0 |
| Dung | L4 | 0 | 4 | 0 | 0 | 0 | 1 | 0 | 2 | **7** *(7/82 hộp = 0,85 lỗi/10 hộp; khớp 7/8 cảnh báo K1 L4)* | 0 |
| Quang | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K1 Quang & K2 Dũng chốt giữ nguyên L5; 2 cảnh báo `#3266`)* | 0 |
| **Tổng** | **L1–L5** | **0** | **4** | **0** | **0** | **0** | **1** | **0** | **2** | **7** | **0** |

*(Đối chiếu `K1 L4` của Dũng với `K2 L4` của Hùng: script QC tại `K1 L4` (`82` hộp) phát hiện **8 cảnh báo**; Dũng giữ nguyên bản bàn giao và ở `K2` Hùng đã xác nhận và sửa **7 lỗi thật** (`4 E2`, `1 E6`, `2 E8` — tỷ lệ bỏ lọt `7/82 = 0,85 lỗi/10 hộp`), khớp **7/8 = 87,5%** cảnh báo QC. Cảnh báo `E2` thứ 8 nằm trên cùng hộp ma `#4873` nên không tạo bản ghi `E2` riêng sau khi hộp đã bị xóa theo `E6`.)*

## Bảng 3 · So sánh trước/sau và Mức đạt mục tiêu Vòng 2 (7 điểm cải thiện)

Công thức chuẩn theo `RUBRIC.md`: `Mức đạt_i = clip((R2 - R1) / (Mục tiêu - R1), 0, 1)`. Quy tắc chốt điểm: **lượt giữ nguyên, xấu đi hoặc thiếu số liệu so sánh độc lập được tính `0` cho thành viên đó**.

| Thành viên | Chỉ số R1 (đã khóa ở `member_report_v0.md`) | Mục tiêu R2 | Kết quả R2 đo được (cùng đơn vị/mẫu số) & giới hạn phạm vi | Mức đạt theo Rubric |
| --- | --- | --- | --- | ---: |
| Dung | `14` lỗi K1 bắt / `101` hộp `r1_L1_T` (**`1,39 lỗi/10 hộp`**, `1 E1` nặng) | `<= 0,70 lỗi/10 hộp`, `0 E1` | `r2_L1_T` có **98 hộp tổng (97 hộp ≤ 50 m)**; audit R2 ghi `0` lỗi nhưng T/K1/K2 đều giữ nguyên, chưa kiểm trực quan độc lập và còn **19 cảnh báo QC** → **`null` (chưa đủ căn cứ)** | **0%** *(chưa chốt)* |
| Quang | `8` hộp `E8` K2 ghi thêm / `97` hộp `r1_L1_K1` ≤ 50 m (**`8,25%`**) | `<= 4,12%` | `r2_L5_K1` có **68 hộp ≤ 50 m**; chốt giữ nguyên hình học với **2 cảnh báo `#3266` (`E2/E3`)** có giải trình, chưa có kiểm trực quan K2 độc lập để đo lại tỷ lệ `E8` → **`null`** (khớp `fda603a`) | **0%** *(chưa chốt)* |
| Trai | `6` lỗi `E8` / `62` hộp `r1_L3_T` ≤ 50 m (**`9,68%`**) | `<= 4,84%` | `r2_L3_T` có **59 hộp ≤ 50 m**; audit R2 chưa ghi dòng `E8` (K1 Hùng bắt `1 E2 #5429` nguồn `PL`), nhưng review độc lập L3 chưa hoàn tất (K2 Hương mới kiểm 4/59 hộp) → **`null`** (khớp `f0cc1b6`) | **0%** *(chưa chốt)* |
| Huong | `4` lỗi K1 bỏ lọt / `63` hộp `r1_L3_K1` (**`0,63 lỗi/10 hộp`**) & `1 E5` nặng trên `L4` | `<= 0,30 lỗi/10 hộp` & `0 E5` nặng | `r2_L2_K1` có **55 hộp tổng (53 hộp ≤ 50 m)**; K1/K2 giữ nguyên không kiểm trực quan toàn phần (còn **6 cảnh báo QC** ở `K2 L2`) → **`null`**; trên `r2_L4_T` (`82` hộp) không ghi nhận `E5` nặng nhưng K2 bắt `7` lỗi (`4 E2`, `1 E6`, `2 E8`) | **0%** *(chưa chốt)* |
| Hung | `24` lỗi K1 bỏ lọt / `85` hộp `r1_L4_K1` (**`2,82 lỗi/10 hộp`**); `r1_L5_T` có `6 cờ E2` (`5` hộp ego) / `75` hộp | `<= 1,00 lỗi/10 hộp` & `<= 2 cờ E2, 0 hộp ego` | Vế 1 (`K1 L3`, `59` hộp): `0` lỗi ghi nhận nhưng K2 Hương mới kiểm một phần **4/59 hộp** → **`null` (chưa kiểm đủ toàn lát)**. Vế 2 (`L5 T`, `68` hộp): đã xóa **5/5 hộp ego**, giảm `20 → 2` cảnh báo (`1 E2 + 1 E3` tại `#3266`, **chưa xác minh là FP**) | **Chưa chốt toàn phần** *(đạt vế `L5 T`; vế `K1 L3` thiếu review đủ → `0%` thận trọng)* |

- **Rà soát kết luận 100% trước đây:** Nhóm **không duy trì kết luận cả 5 thành viên đạt 100% (`7,0/7,0` điểm)**. Lý do định lượng: trong 5 lát dữ liệu Vòng 2, chỉ có các bước **`L5 T`** (Hùng làm sạch từ `75 → 68` hộp, xóa `5/5` hộp ego, giảm `20 → 2` cảnh báo), **`L3 T → K1`** (Trại sửa 21 trường, Hùng sửa `1 E2 #5429`) và **`L4 K2`** (Hùng xử lý `7/7` lỗi thật, giảm `8 → 0` cờ) có chỉnh sửa và kiểm chứng LiDAR trực tiếp; còn lại **`L1 K1/K2` (98 hộp / 97 trong 50 m)**, **`L2 K1/K2` (55 hộp / 53 trong 50 m)**, **`L5 K2` (68 hộp)** đều giữ nguyên chưa kiểm trực quan toàn phần và **`L3 K2` (59 hộp)** mới kiểm một phần 4 hộp (`#5429, #5485, #5458, #5464`). Theo quy tắc thận trọng của `RUBRIC.md`, các chỉ số thiếu review độc lập để đối chiếu cùng định nghĩa phải để **`null` / tạm tính mức đạt = `0%`** cho đến khi có bằng chứng nghiệm thu đầy đủ ở QC5.

## Tính đầy đủ của Audit R2 & Phân biệt lỗi thực tế với cảnh báo Script QC

- **Tính đầy đủ của `ket-qua/audit_log_r2.csv`:** File có đủ 14 cột theo mẫu, đúng khóa lượt/vai trò và ghi nhận **8 lỗi thực tế đã xác minh** (`1` ở `L3 K1`, `7` ở `L4 K2`). Vì 4 thành viên còn lại không phát sinh lỗi xác nhận mới ở các lượt bàn giao giữ nguyên, số dòng audit bằng `0` ở `L1`, `L2`, `L5` **không được diễn giải là 0 lỗi thực tế**.
- **Kết quả đánh giá Script QC Vòng 2 (theo `script_report.md` trên nhánh `trai`):** Đánh giá trên `10` snapshot `T/K1` (`30` frame, **`718` lượt hộp ≤ 50 m**) theo guideline v1 và cấu hình Conservative ghi nhận **`72` cờ QC**, khớp **`TP = 7`** lỗi audit và bỏ sót **`FN = 1`** (`L3 s03f05 #5429 E2`, do lệch đáy `0,3283 m < 0,3852 m` ngưỡng Conservative sau biên bất định `2σ`).
  - **Recall trên audit R2 hiện có:** **`7/8 = 87,50%`**.
  - **Precision tối thiểu:** **`7/72 = 9,72%`** (chỉ là cận dưới).
- **Phân biệt lỗi thực tế và cảnh báo chưa xác minh:** Còn **`65` cờ chưa khớp audit** (trong đó có `19` cảnh báo trên `L1`, `6` cảnh báo trên `L2` và `2` cảnh báo `#3266` trên `L5`). Đây là **cảnh báo cần kiểm tra/phân xử, tuyệt đối không quy đồng thành 65 FP** và không cộng vào audit khi chưa có bằng chứng kiểm trực quan độc lập. Riêng `#5464` (`L3 s03f35 E3`) được K2 Hương xác nhận giữ trong dung sai ±10%, còn `2` cảnh báo `#3266` (`L5 s05f05 E2/E3`) được Quang chốt giữ nguyên hình học do vùng cây che nhưng **chưa xác minh là FP**.

## Ghi chú thay đổi vai trò, số hộp và quy tắc giữa hai vòng

- **Đổi vai `K1 ↔ K2` theo `ket-qua/schedule_r2.csv`:** Tác giả `T` và 6 frame mỗi lát giữ nguyên; cặp `(K1, K2)` đổi ngược hoàn toàn (`L1`: Trại → Quang; `L2`: Hương → Trại; `L3`: Hùng → Hương; `L4`: Dũng → Hùng; `L5`: Quang → Dũng). Khi so sánh lỗi bỏ lọt K1 giữa hai vòng, mỗi thành viên kiểm lát khác và tác giả khác so với Vòng 1.
- **Quy tắc & cổng QC:** Nhóm áp dụng `ket-qua/guideline_v1.md` gồm đúng 3 CR đã duyệt (`DX-QUANG-01`, `DX-QUANG-02`, `DX-QUANG-03` trong `ket-qua/cr_form.csv`) và giữ nguyên 7 luật của `ket-qua/checks.py` (profile Conservative, bán kính 50 m).
- **Thay đổi số hộp thực tế giữa cuối Vòng 1 (`r1_*_K2`) và cuối Vòng 2 (`r2_*_K2`):** `L1`: `98 → 98` (`97` hộp ≤ 50 m); `L2`: `55 → 55` (`53` hộp ≤ 50 m); `L3`: `61 → 59` (bỏ 2 hộp ngoài 50 m); `L4`: `82 → 81` (xóa hộp ma `E6 #4873` chỉ 1 điểm LiDAR); `L5`: `75 → 68` (xóa 5 hộp ego tại gốc `(0,0)` và 2 hộp thừa). Tổng toàn bộ 5 lát: **371 hộp (cuối Vòng 1) → 361 hộp (cuối Vòng 2)**.

## 3 dòng kết luận có số

1. Trong phạm vi lỗi đã được kiểm và xác nhận, audit ghi nhận **8 dòng ở Vòng 2** (`1` nguồn `T`, `7` nguồn `PL`, `7` lỗi bỏ lọt tại `K1 L4` = `0,85 lỗi/10 hộp`, `0` ca gây thêm `nguon_loi = K1`) so với **67 dòng ở Vòng 1** (`19` nguồn `T`, `48` nguồn `PL`, `45` tồn sau K1, `5` lỗi nặng); tuy nhiên audit R2 chỉ phủ trực tiếp `L3 K1` và `L4 K2` nên không suy ra 0 lỗi ở các lát giữ nguyên (`L1`, `L2`, `L5`).
2. Trên `718` lượt hộp ≤ 50 m ở Vòng 2, script QC phát hiện **`72` cảnh báo**, đạt **`TP = 7`**, **`FN = 1`** (`#5429`), **`Recall = 87,50%` (`7/8`)** và **`Precision tối thiểu = 9,72%` (`7/72`)**; cổng QC giúp `L4 K2` giảm từ `8 → 0` cờ (`81` hộp) và `L5 T` giảm từ `20 → 2` cảnh báo (`68` hộp, xóa `5/5` hộp ego), còn **`65` cảnh báo chưa khớp audit** chưa được kết luận là FP.
3. Nhóm **bác bỏ kết luận đạt 100% mục tiêu cả 5 thành viên**: chỉ các cải thiện có bằng chứng chỉnh sửa LiDAR trực tiếp (`L5 T`: `0` hộp ego, `20 → 2` cảnh báo; `L4 K2`: sửa `7/7` lỗi khớp `87,5%` cảnh báo K1) được ghi nhận xác thực, còn các chỉ số cá nhân thiếu review trực quan độc lập (`L1`, `L2`, `L3 K2`, `L5 K2`) giữ trạng thái **`null` / tạm tính `0%` theo `RUBRIC.md`** và chuyển sang kiểm chứng tại QC5.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện chất lượng dây chuyền gán nhãn, **không dùng để xếp hạng thành viên**.
