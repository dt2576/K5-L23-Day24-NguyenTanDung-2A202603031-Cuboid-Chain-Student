# QC5 · Giao việc kiểm mẫu theo phần việc

Mỗi phần việc có **1 người kiểm QC5** ngoài chuỗi T/K1/K2 của chính phần việc đó, và **1 người phân xử** là thành viên thứ năm còn lại. Không ai kiểm hoặc phân xử phần việc mình đã gán nhãn hay kiểm trước đó.

| Phần việc | Chuỗi T / K1 / K2 | Người kiểm QC5 | Người phân xử | Frame quét E5 |
| --- | --- | --- | --- | --- |
| L1 | Dung / Trai / Quang | **Hung** | Huong | s01f15 |
| L2 | Quang / Huong / Trai | **Dung** | Hung | s02f45 |
| L3 | Trai / Hung / Huong | **Quang** | Dung | s03f25 |
| L4 | Huong / Dung / Hung | **Trai** | Quang | s04f45 |
| L5 | Hung / Quang / Dung | **Huong** | Trai | s05f55 |

Mỗi người kiểm nhận đúng hai phiếu của phần việc mình: `phieu/qc5_Lx.csv` (12 cuboid mẫu) và `phieu/qc5-frames_Lx.csv` (1 frame quét thiếu vật). **Không mở phiếu hay snapshot của phần việc khác** và không sửa file trong `ket-qua/`.

## Bước 0 · Chuẩn bị (một lần)

```sh
git fetch origin
git switch qc5-T7              # nhánh có gói QC5 và phiếu tổng
git switch -c qc5-Lx          # thay x bằng số phần việc
```

- Bật CVAT local, chạy bước kiểm setup trong `README.md` (mục *Chuẩn bị nếu làm thực hành CVAT*) đến khi thấy **Sẵn sàng**.
- Giải nén ZIP Data-VF của Coach ra `data/` hoặc ngoài repo. Không commit dữ liệu này.

## Bước 1 · Tạo task CVAT 3D cho phần việc

Danh sách 6 frame đã có sẵn ở `qc5-giao-viec/phieu/frames_Lx.txt`. Chép file đó vào repo Day 14 rồi chạy từ gốc repo Day 14:

```sh
python scripts/vf_cvat.py prelabel --student DAY24-NHOM01-Lx-QC5 --task A --data "DUONG_DAN_DATA_VF" --frames frames_Lx.txt --host http://localhost:8080 --user TEN_DANG_NHAP
```

Lấy task ID từ URL in ra. Mở job, kiểm **đủ 6 frame** và có ảnh camera. Task phải trống.

## Bước 2 · Nạp nhãn v1 (bản đang được nghiệm thu)

Từ gốc repo Day 24:

```sh
python scripts/prelabel.py push ket-qua/snapshots/r2_Lx_K2.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task TASK_ID
python qc5-giao-viec/box_list.py Lx
```

- Số cuboid CVAT báo "Đã đẩy" phải **bằng** số dòng snapshot mà `box_list.py` in ở dòng đầu, và "bỏ qua 0". Lệch thì dừng, báo QA lead.
- Lệnh push **không mang theo box ID và cờ occluded**. Tìm từng hộp mẫu trong CVAT theo `frame + class + x, y`; đọc `occluded` gốc ở cột `occ` của `box_list.py`.

## Bước 3 · Kiểm 12 cuboid mẫu → `phieu/qc5_Lx.csv`

Đối chiếu từng hộp với `ket-qua/guideline_v1.md`. Chỉ điền các cột `ma_loi, muc, rule_id, ambiguous_pending, ghi_chu`; **giữ nguyên** `qc_id … dung_sai`.

| Mã | Lỗi | `muc` hợp lệ |
| --- | --- | --- |
| E1 | Sai hướng (>30°–90° chính, >90° nặng) | `chinh`, `nang` |
| E2 | Đáy lệch >0,30 m | `chinh` |
| E3 | Một chiều lệch >15% / ngoài Bảng 4.3 | `chinh` |
| E4 | Sai lớp (Pedestrian/Cyclist = nặng) | `chinh`, `nang` |
| E6 | Hộp ma | `chinh` |
| E7 | Lệch tâm | `chinh` |
| E8 | Sai che khuất | `nhe` |

- Hộp đúng: `muc=khong`, để trống `ma_loi` và `rule_id`.
- Hộp có nhiều lỗi: ghi lỗi **nặng nhất**, các lỗi còn lại ghi vào `ghi_chu`.
- `rule_id`: mã luật trong guideline v1 (ví dụ `R-NHOM-01`).
- Không chắc: `ambiguous_pending=yes` và ghi lý do vào `ghi_chu`. Còn lại `no`.
- `ghi_chu` đã có cờ script (ví dụ `script: R_OCCLUDED(E8)`): giữ nguyên, ghi thêm sau dấu `;`. Cờ script chỉ là gợi ý, bạn phải tự xác nhận.

## Bước 4 · Quét frame tìm vật bị bỏ sót (E5) → `phieu/qc5-frames_Lx.csv`

Mở frame quét, tìm mọi vật thuộc 5 lớp trong bán kính **50 m** chưa có hộp.

- **Không thấy thiếu:** giữ 1 dòng `-00`, đặt `trang_thai=khong_phat_hien`, để trống các cột lỗi.
- **Thấy thiếu:** mỗi vật 1 dòng, `finding_id` đánh số `<frame>-00`, `-01`, …; điền `trang_thai=da_xac_minh`, `class`, `dist_m`, `ma_loi=E5`, `muc` (`nang` nếu ≤30 m, `chinh` nếu >30–50 m), `bang_chung` (vị trí x,y và dấu hiệu: số điểm, ảnh camera).
- **Không chắc:** `trang_thai=cho_phan_xu`, vẫn điền đủ như trên.
- `nguoi_kiem` / `nguoi_phan_xu` đã điền sẵn, không đổi.

## Bước 5 · Tự kiểm phiếu và nộp lại

```sh
python qc5-giao-viec/merge.py Lx --check
```

Sửa đến khi thấy `Phiếu hợp lệ`. Rồi chỉ commit hai phiếu của mình:

```sh
git add -- qc5-giao-viec/phieu/qc5_Lx.csv qc5-giao-viec/phieu/qc5-frames_Lx.csv
git status                     # chỉ được có 2 file này
git commit -m "QC5 Lx: phiếu kiểm của <tên>"
git push -u origin qc5-Lx
```

Không commit mật khẩu CVAT, dữ liệu VF, ảnh chụp CVAT hay ảnh BEV.

## Người phân xử

Mở nhánh `qc5-Lx`, xem các dòng `ambiguous_pending=yes` (qc5) và `trang_thai=cho_phan_xu` (frames) trên CVAT:

- Box: điền `ma_loi`/`muc` cuối cùng, đặt `ambiguous_pending=no`, ghi `phan_xu: <tên> – lý do` vào `ghi_chu`.
- Frame: đổi sang `da_xac_minh` (giữ E5) hoặc `bac_bo` (không phải vật thiếu), ghi lý do vào `ghi_chu`.

Chạy lại `merge.py Lx --check`, commit và push lên cùng nhánh.

## QA lead (Huong)

```sh
python qc5-giao-viec/split.py          # đã chạy; --force chỉ khi cần phát lại phiếu trắng
git merge qc5-L1 qc5-L2 ...            # sau khi đủ phiếu
python qc5-giao-viec/merge.py L1 L2 L3 L4 L5
python local/qc5/qc5_check.py
```

`merge.py` chỉ ghi vào `ket-qua/` khi **mọi** phiếu hợp lệ. Sau đó cập nhật `ket-qua/decision.md` theo số liệu mới.
