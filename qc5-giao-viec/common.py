"""Shared constants for QC5 reviewer packages."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KQ = ROOT / "ket-qua"
PHIEU = Path(__file__).resolve().parent / "phieu"
# Reviewer = outside the lot's T/K1/K2 chain; arbiter = the remaining fifth member.
ASSIGN = {
    "L1": ("Hung", "Huong"),
    "L2": ("Dung", "Hung"),
    "L3": ("Quang", "Dung"),
    "L4": ("Trai", "Quang"),
    "L5": ("Huong", "Trai"),
}
ALLOW = {"E1": {"chinh", "nang"}, "E2": {"chinh"}, "E3": {"chinh"}, "E4": {"chinh", "nang"},
         "E5": {"chinh", "nang"}, "E6": {"chinh"}, "E7": {"chinh"}, "E8": {"nhe"}}
ST = {"chua_quet", "khong_phat_hien", "da_xac_minh", "cho_phan_xu", "bac_bo"}
QC_FIXED = ["qc_id", "lat", "frame", "box_id", "class", "dist_m", "dung_sai"]


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
