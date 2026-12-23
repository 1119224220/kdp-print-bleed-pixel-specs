#!/usr/bin/env python3
"""Check whether a page pixel dimension matches a valid Amazon KDP 300 DPI trim or bleed size."""
import csv
import sys


def check_px(w_px: int, h_px: int, tol: int = 2):
    matches = []
    with open("data/kdp_trim_bleed_300dpi.csv") as f:
        for row in csv.DictReader(f):
            if abs(w_px - int(row["bleed_300dpi_w_px"])) <= tol and abs(h_px - int(row["bleed_300dpi_h_px"])) <= tol:
                matches.append((row["trim_label"], "with_bleed"))
            if abs(w_px - int(row["no_bleed_300dpi_w_px"])) <= tol and abs(h_px - int(row["no_bleed_300dpi_h_px"])) <= tol:
                matches.append((row["trim_label"], "no_bleed"))
    return matches


if __name__ == "__main__":
    w = int(sys.argv[1]) if len(sys.argv) > 1 else 2588
    h = int(sys.argv[2]) if len(sys.argv) > 2 else 3375
    res = check_px(w, h)
    print(f"Input {w}x{h} px -> matches: {res or 'NONE (check bleed +0.125w / +0.25h at 300 DPI)'}")
