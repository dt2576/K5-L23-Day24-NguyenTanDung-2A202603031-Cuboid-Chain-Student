"""QA lead: split master QC5 sheets into one package per lot. Usage: python qc5-giao-viec/split.py [--force]"""
import sys
from common import ASSIGN, KQ, PHIEU, read, write

force = "--force" in sys.argv
qf, q = read(KQ / "qc5.csv")
ff, fr = read(KQ / "qc5-frames.csv")
_, sched = read(KQ / "schedule_r2.csv")
PHIEU.mkdir(exist_ok=True)
for lat, (rev, arb) in ASSIGN.items():
    out = [PHIEU / f"qc5_{lat}.csv", PHIEU / f"qc5-frames_{lat}.csv", PHIEU / f"frames_{lat}.txt"]
    if not force and any(p.exists() for p in out[:2]):
        sys.exit(f"{lat}: phiếu đã tồn tại, thêm --force nếu muốn ghi đè")
    write(out[0], qf, [r for r in q if r["lat"] == lat])
    rows = [dict(r, nguoi_kiem=rev, nguoi_phan_xu=arb) for r in fr if r["lat"] == lat]
    write(out[1], ff, rows)
    frames = next(r["frames"] for r in sched if r["lat"] == lat).split()
    out[2].write_text("\n".join(frames) + "\n", encoding="utf-8")
    print(f"{lat}: {sum(r['lat']==lat for r in q)} cuboid, {len(rows)} frame quét -> kiểm: {rev}, phân xử: {arb}")
