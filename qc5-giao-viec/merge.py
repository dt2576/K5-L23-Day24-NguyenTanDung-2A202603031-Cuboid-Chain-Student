"""Validate returned packages; merge into ket-qua only if every check passes.
Usage: python qc5-giao-viec/merge.py L1 [L2 ...]   (add --check to validate without writing)"""
import sys
from common import ALLOW, ASSIGN, KQ, PHIEU, QC_FIXED, ST, read, write

lats = [a for a in sys.argv[1:] if a.startswith("L")]
check_only = "--check" in sys.argv
qf, q = read(KQ / "qc5.csv")
ff, fr = read(KQ / "qc5-frames.csv")
master = {r["qc_id"]: r for r in q}
planned = {r["lat"]: r["frame"] for r in fr}
err, new_q, new_f = [], {}, {}
for lat in lats:
    p1, p2 = PHIEU / f"qc5_{lat}.csv", PHIEU / f"qc5-frames_{lat}.csv"
    if not (p1.exists() and p2.exists()):
        err.append(f"{lat}: thiếu phiếu")
        continue
    f1, rows = read(p1)
    if f1 != qf:
        err.append(f"{p1.name}: header bị đổi")
    want = {k for k, r in master.items() if r["lat"] == lat}
    if {r["qc_id"] for r in rows} != want:
        err.append(f"{p1.name}: tập qc_id khác mẫu")
    for r in rows:
        t, m, c = r["qc_id"], r["muc"], r["ma_loi"]
        if t in master and any(r[k] != master[t][k] for k in QC_FIXED):
            err.append(f"{t}: sửa cột cố định")
        if m == "":
            err.append(f"{t}: chưa điền muc")
        elif m == "khong":
            if c or r["rule_id"]:
                err.append(f"{t}: muc=khong nhưng có ma_loi/rule_id")
        elif c not in ALLOW or m not in ALLOW[c]:
            err.append(f"{t}: {c}/{m} không hợp lệ")
        elif c == "E5":
            err.append(f"{t}: E5 ghi ở qc5-frames, không ghi ở qc5")
        if r["ambiguous_pending"] not in ("yes", "no"):
            err.append(f"{t}: ambiguous_pending phải yes/no")
        new_q[t] = r
    f2, frows = read(p2)
    if f2 != ff:
        err.append(f"{p2.name}: header bị đổi")
    rev, arb = ASSIGN[lat]
    for i, r in enumerate(frows):
        t = r["finding_id"]
        if r["lat"] != lat or r["frame"] != planned.get(lat):
            err.append(f"{t}: frame không thuộc danh sách quét")
        if t != f"{r['frame']}-{i:02d}":
            err.append(f"{t}: finding_id phải là {r['frame']}-{i:02d}")
        if r["trang_thai"] not in ST or r["trang_thai"] == "chua_quet":
            err.append(f"{t}: trang_thai '{r['trang_thai']}' chưa hợp lệ")
        if r["nguoi_kiem"] != rev or r["nguoi_phan_xu"] != arb:
            err.append(f"{t}: người kiểm/phân xử phải là {rev}/{arb}")
        if r["trang_thai"] == "khong_phat_hien" and len(frows) > 1:
            err.append(f"{t}: khong_phat_hien chỉ dùng khi frame không có phát hiện nào")
        if r["trang_thai"] in ("da_xac_minh", "cho_phan_xu"):
            try:
                d = float(r["dist_m"])
            except ValueError:
                d = -1
            if r["ma_loi"] != "E5" or not r["class"] or not (0 < d <= 50) or not r["bang_chung"]:
                err.append(f"{t}: cần E5, class, dist_m 0–50 và bang_chung")
            elif r["muc"] != ("nang" if d <= 30 else "chinh"):
                err.append(f"{t}: E5 ở {d} m phải là {'nang' if d <= 30 else 'chinh'}")
    new_f[lat] = frows
if err:
    print("KHÔNG GỘP. Lỗi:\n- " + "\n- ".join(err))
    sys.exit(1)
if check_only:
    print("Phiếu hợp lệ:", ", ".join(lats))
    sys.exit(0)
write(KQ / "qc5.csv", qf, [new_q.get(r["qc_id"], r) for r in q])
out_f = []
for lat in sorted({r["lat"] for r in fr} | set(new_f)):
    out_f += new_f.get(lat, [r for r in fr if r["lat"] == lat])
write(KQ / "qc5-frames.csv", ff, out_f)
print("Đã gộp:", ", ".join(lats), "-> chạy python local/qc5/qc5_check.py")
