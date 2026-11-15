"""Regenerate four columns of the supplementary spreadsheet of PeerJ 14:21449 from np.random.seed(42).

Paper: "Serum ferritin as a potential biomarker for distinguishing advanced-stage colorectal
cancer: a retrospective cohort study", PeerJ 2026. https://doi.org/10.7717/peerj.21449

The supplementary file (Supplemental Information 1, "Anonymized raw data", peerj-14-21449-s001.xlsx,
transcribed in the repo's CSV) lists 419 patients P0001-P0419. One seeded NumPy program, drawing
in this order from a single stream, gives the values of four columns:

    np.random.seed(42)
    Age            = np.random.randint(18, 90, 419)       # 740 32-bit words
    Serum ferritin = np.random.normal(160, 35, 419)
    CA19-9         = np.random.normal(22, 6, 419)
    CEA            = np.random.normal(3.5, 1.2, 419)

The spreadsheet stores values with 15 significant digits. An Age cell counts as reproduced when it
equals the drawn integer; a biomarker cell when it is within one unit of the 15th significant digit
of the draw (most equal the draw rounded to 15 digits; a few differ from that by one last-digit unit).
Cells that are empty, or that differ from the draw, are listed in EXPECTED below; they are reported
in compare.csv and are NOT claimed. The script exits non-zero if any claimed cell fails, or if the
set of non-claimed cells differs from EXPECTED.

Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = next(HERE.glob("PeerJ-*.csv"))
N = 419

# --- the generating recipe ---------------------------------------------------------------
rs = np.random.RandomState(42)                  # np.random.seed(42)
GEN = {
    "Age": rs.randint(18, 90, N),
    "Serum ferritin": rs.normal(160, 35, N),
    "CA19-9": rs.normal(22, 6, N),
    "CEA": rs.normal(3.5, 1.2, N),
}

# --- cells that are not claimed (patient numbers, 1-based), found by comparing once --------------
EXPECTED = {
    "empty": {
        "Age": [48, 50, 53, 111, 173, 177, 184, 195, 310, 391],
        "Serum ferritin": [43, 48, 82, 129, 141, 155, 185, 191, 336, 341],
        "CA19-9": [62, 68, 217, 245, 356],
        "CEA": [78, 110, 322, 370, 384],
    },
    "differs": {
        "Age": [13, 45, 58, 72, 115, 126, 141, 217, 280, 303, 347, 378, 380],
        "Serum ferritin": [1, 64, 81, 109, 112, 138, 146, 166, 204, 220, 226, 234, 254, 274, 408],
        "CA19-9": [27, 85, 120, 157, 203, 321, 333, 359, 372, 387],
        "CEA": [37, 46, 53, 118, 154, 161, 189, 197, 375, 413],
    },
}

# --- compare with the published spreadsheet ----------------------------------------------------
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
assert len(rows) == N and [r["Patient No."] for r in rows] == [f"P{i:04d}" for i in range(1, N + 1)]

out = [{"Patient No.": r["Patient No."]} for r in rows]
observed = {"empty": {c: [] for c in GEN}, "differs": {c: [] for c in GEN}}
reproduced = {c: 0 for c in GEN}
max_diff = {c: 0.0 for c in GEN}
exact15 = {c: 0 for c in GEN}   # equal to the draw rounded to 15 significant digits
for col, g in GEN.items():
    for i, r in enumerate(rows):
        cell = r[col]
        gen = int(g[i]) if col == "Age" else float(g[i])
        row = out[i]
        row[f"{col}_published"] = cell
        row[f"{col}_generated"] = repr(gen)
        if cell == "":
            row[f"{col}_diff"] = ""
            observed["empty"][col].append(i + 1)
            continue
        pub = float(cell)
        d = pub - gen
        row[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
        # Age: integer equality. Biomarkers: within one unit of the 15th significant digit
        same = (pub == gen) if col == "Age" else abs(d) <= 1.0000001 * 10 ** (np.floor(np.log10(abs(gen))) - 14)
        if same:
            reproduced[col] += 1
            max_diff[col] = max(max_diff[col], abs(d))
            exact15[col] += col != "Age" and float(f"{gen:.15g}") == pub
        else:
            observed["differs"][col].append(i + 1)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in GEN:
    print(f"{col}: {reproduced[col]} reproduced, {len(observed['differs'][col])} differ from the draw, "
          f"{len(observed['empty'][col])} empty (of {N}); largest |published - generated| among reproduced: {max_diff[col]:.2e}"
          + (f"; {exact15[col]} equal the 15-digit rounding of the draw" if col != "Age" else ""))
claimed = sum(reproduced.values())
total = N * len(GEN) - sum(len(v) for k in observed.values() for v in k.values())
consistent = observed == EXPECTED
print(f"set of non-claimed cells matches the listed exceptions: {consistent}")
print(f"\n{claimed} of {total} claimed values reproduced ({reproduced['Age']} Age cells as integers; "
      f"{claimed - reproduced['Age']} biomarker cells to the stored 15 significant digits).")
sys.exit(0 if (claimed == total and consistent) else 1)
