"""Reviewer: print the sampled boxes of a lot with position, to find them in CVAT. Usage: python qc5-giao-viec/box_list.py L1"""
import math
import sys
from common import KQ, PHIEU, read

lat = sys.argv[1]
_, q = read(PHIEU / f"qc5_{lat}.csv")
_, snap = read(KQ / "snapshots" / f"r2_{lat}_K2.csv")
idx = {(r["frame"], r["id"]): r for r in snap}
print(f"Snapshot r2_{lat}_K2.csv: {len(snap)} cuboid (so với số CVAT báo khi push)")
print(f"{'qc_id':7} {'frame':7} {'id':>5} {'class':10} {'x':>7} {'y':>7} {'z':>6} {'l':>5} {'w':>5} {'h':>5} {'yaw°':>6} occ  dist")
for r in q:
    b = idx.get((r["frame"], r["box_id"]))
    if not b:
        print(f"{r['qc_id']:7} {r['frame']:7} {r['box_id']:>5} KHÔNG THẤY TRONG SNAPSHOT")
        continue
    f = {k: float(b[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
    print(f"{r['qc_id']:7} {r['frame']:7} {r['box_id']:>5} {b['class']:10} {f['x']:7.2f} {f['y']:7.2f} {f['z']:6.2f} "
          f"{f['l']:5.2f} {f['w']:5.2f} {f['h']:5.2f} {math.degrees(f['yaw']):6.1f} {b['occluded']:4} {r['dist_m']}")
