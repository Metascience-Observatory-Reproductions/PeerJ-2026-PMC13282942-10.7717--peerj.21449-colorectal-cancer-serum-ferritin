"""Consistency checks for the PeerJ 14:21449 supplementary spreadsheet. Needs numpy and scipy.

1. the stream bookkeeping of the recipe in replay.py;
2. the cells that differ from the draws;
3. the paper's printed statistics recomputed from the spreadsheet;
4. searches for the other columns (not reproduced by the recipes tried).
"""
import csv
import math
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("PeerJ-*.csv")), encoding="utf-8")))
N = 419


def col(name):
    return np.array([float(r[name]) if r[name] != "" else np.nan for r in rows])


rs = np.random.RandomState(42)
age_g = rs.randint(18, 90, N)
fer_g, ca_g, cea_g = rs.normal(160, 35, N), rs.normal(22, 6, N), rs.normal(3.5, 1.2, N)
age, fer, ca, cea = col("Age"), col("Serum ferritin"), col("CA19-9"), col("CEA")
stage = np.array([r["Stage"] for r in rows])

print("1. Stream bookkeeping")
words = np.random.RandomState(42).randint(0, 2**32, size=4000, dtype=np.uint32)
used, vals = 0, []
while len(vals) < N:
    v = int(words[used]) & 127          # range 72 -> mask 127, values > 71 are rejected
    used += 1
    if v <= 71:
        vals.append(18 + v)
print(f"   randint(18, 90, 419) consumes {used} 32-bit words and equals the Age draws: {vals == list(age_g)}")
z = np.random.RandomState(42).standard_normal(1545)
for k, (name, mean, sd, pub) in enumerate([("Serum ferritin", 160, 35, fer), ("CA19-9", 22, 6, ca), ("CEA", 3.5, 1.2, cea)]):
    s = 288 + 419 * k
    ok = np.abs(pub - (mean + sd * z[s:s + N])) < 1e-9
    print(f"   {name}: rows 1-419 = stream positions {s}-{s + N - 1} of a fresh seed-42 normal stream "
          f"({np.nansum(ok)} of {np.sum(~np.isnan(pub))} non-empty cells within 1e-9)")
print("   i.e. one program: seed(42); Age; then the three biomarker columns back to back, 288 + 3 x 419 normals.")

print("\n2. Cells that differ from the draw")
for name, pub, gen in [("Age", age, age_g), ("Serum ferritin", fer, fer_g), ("CA19-9", ca, ca_g), ("CEA", cea, cea_g)]:
    empty = int(np.isnan(pub).sum())
    tol = 0 if name == "Age" else 1e-9
    diff = np.where(~np.isnan(pub) & (np.abs(pub - gen) > tol))[0]
    if name == "Age":
        off = pub[diff] - gen[diff]
        print(f"   Age: {empty} empty; {len(diff)} cells equal the drawn integer plus 0.1-0.9 "
              f"(offsets {off.min():.1f}-{off.max():.1f}, all one decimal; floor = draw: {bool(np.all(np.floor(pub[diff]) == gen[diff]))})")
    else:
        r = pub[diff] / gen[diff]
        hi, lo = r[r > 1], r[r < 1]
        print(f"   {name}: {empty} empty; {len(diff)} differ: {len(hi)} = draw x {hi.min():.3f}-{hi.max():.3f}, "
              f"{len(lo)} = draw x {lo.min():.3f}-{lo.max():.3f}" if len(lo) else
              f"   {name}: {empty} empty; {len(diff)} differ: all = draw x {hi.min():.3f}-{hi.max():.3f}")
        ks, cs = np.unique(stage[diff], return_counts=True)
        print("      Stage of the differing rows: " + ", ".join(f"{str(k_)} {int(c_)}" for k_, c_ in zip(ks, cs)))
nempty = sum(np.isnan(c).astype(int) for c in (age, fer, ca, cea))
print(f"   rows with an empty cell in more than one of the four columns: {[rows[i]['Patient No.'] for i in np.where(nempty > 1)[0]]}")

print("\n3. The paper's printed statistics recomputed from the spreadsheet (pairwise-complete)")
for a, b, A, B, pr, pp in [("Serum ferritin", "CA19-9", fer, ca, -0.054, 0.276), ("Serum ferritin", "CEA", fer, cea, -0.002, 0.976),
                           ("CA19-9", "CEA", ca, cea, -0.061, 0.216)]:
    m = ~np.isnan(A) & ~np.isnan(B)
    r, p = stats.pearsonr(A[m], B[m])
    print(f"   Pearson {a} vs {b}: n={m.sum()}, r={r:.3f}, P={p:.3f}   (paper: r = {pr}, P = {pp})")
paper = {"Serum ferritin": (161.71, 33.837, fer, fer_g), "CA19-9": (21.763, 5.9566, ca, ca_g), "CEA": (3.4269, 1.148, cea, cea_g)}
for name, (pm, ps, v, g) in paper.items():
    print(f"   {name}: paper mean +- sd {pm} +- {ps}; spreadsheet {np.nanmean(v):.3f} +- {np.nanstd(v, ddof=1):.3f}; "
          f"the 419 unaltered draws {g.mean():.3f} +- {g.std(ddof=1):.3f}")
print(f"   Age: paper median (IQR) 58 (45, 74); spreadsheet {np.nanmedian(age):g} "
      f"({np.nanpercentile(age, 25):g}, {np.nanpercentile(age, 75):g})")
print(f"   Stage counts: paper 245 early / 174 late; spreadsheet {(stage == 'Early stage').sum()} / {(stage == 'Advanced stage').sum()}")
sex = np.array([r["Sex"] for r in rows])
print(f"   Gender: paper Female 204, Male 215; spreadsheet Female {(sex == 'Female').sum()}, Male {(sex == 'Male').sum()}"
      f"  (paper's Family_History Yes/No = 213/206, the spreadsheet's Female/Male counts)")
print("   Table 2 biomarker means by stage (paper early / late vs spreadsheet):")
for name, pe, pl, v in [("Serum ferritin", 147.57, 181.62, fer), ("CA19-9", 19.676, 24.701, ca), ("CEA", 3.022, 3.997, cea)]:
    e, l = v[stage == "Early stage"], v[stage == "Advanced stage"]
    print(f"     {name}: paper {pe} / {pl}; spreadsheet {np.nanmean(e):.3f} / {np.nanmean(l):.3f}; "
          f"t-test P = {stats.ttest_ind(e[~np.isnan(e)], l[~np.isnan(l)], equal_var=False).pvalue:.3f} (paper P < 0.001)")
for cname in ("Family history", "Smoking", "Dietary habits", "Symptoms", "History of treatment"):
    vals_, cnt = np.unique([r[cname] for r in rows], return_counts=True)
    print(f"   {cname} categories in the spreadsheet: " + ", ".join(f"{str(v_)} {int(c_)}" for v_, c_ in zip(vals_, cnt)))

print("\n4. Searches for the other columns (not reproduced by these recipes)")
W = np.random.RandomState(42).randint(0, 2**32, size=14000, dtype=np.uint32)
for cname in ("Sex", "Family history", "Smoking", "Drinking", "Dietary habits", "Symptoms", "History of treatment", "Stage"):
    cats = sorted(set(r[cname] for r in rows))
    c = np.array([cats.index(r[cname]) for r in rows])
    k = len(cats)
    mask = (1 << (k - 1).bit_length()) - 1
    best = 0.0
    # np.random.choice / randint(0, k): masked rejection on consecutive 32-bit words, any start offset
    for off in range(0, 12000):
        d, i = [], off
        while len(d) < N and i < len(W):
            v = int(W[i]) & mask
            i += 1
            if v < k:
                d.append(v)
        if len(d) < N:
            break
        tab = np.zeros((k, k), int)
        np.add.at(tab, (np.array(d), c), 1)
        best = max(best, tab.max(axis=1).sum() / N)
    print(f"   {cname}: best category purity of any seed-42 randint(0,{k}) block, offsets 0-11999: {best:.3f} "
          "(a reproduced column would reach 1.000)")
U = ((W[:-1] >> 5).astype(np.float64) * 67108864.0 + (W[1:] >> 6).astype(np.float64)) / 9007199254740992.0
for name, pub, gen in [("Serum ferritin", fer, fer_g), ("CA19-9", ca, ca_g), ("CEA", cea, cea_g)]:
    diff = np.where(~np.isnan(pub) & (np.abs(pub - gen) > 1e-9))[0]
    r = pub[diff] / gen[diff]
    hits = 0
    for lo, hi in [(2, 3), (0.1, 0.3), (0.1, 0.5)]:
        t = (r - lo) / (hi - lo)
        for tv in t[(t >= 0) & (t < 1)]:
            hits += int(np.any(np.abs(U - tv) < 1e-9))
    print(f"   {name}: multipliers of the differing cells found as uniform(2,3)/(0.1,0.3)/(0.1,0.5) draws of seed 42, first 14000 words: {hits}")
