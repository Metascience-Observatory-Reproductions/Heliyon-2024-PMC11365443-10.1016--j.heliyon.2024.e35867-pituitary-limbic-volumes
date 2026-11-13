"""Consistency checks on mmc1.xlsx, Sheet1 (Duan et al. 2024, Heliyon 10(16), e35867).
None of them needs a random-number generator, except check 6, which reads the exported
MATLAB randn values in matlab_randn_seed0.csv.
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "mmc1_sheet1.csv", encoding="utf-8")))
summ = {r["sheet_row"]: r for r in csv.DictReader(open(HERE / "mmc1_summary_rows.csv", encoding="utf-8"))}


def col(name):
    return np.array([float(r[name]) for r in rows if r[name] != ""])


WM_G, WM_N = col("WM (mm3) GHPA"), col("WM (mm3) NFPA")
LL_G, LL_N = col("WM_LL (mm3) GHPA"), col("WM_LL (mm3) NFPA")
RL_G, RL_N = col("WM_RL (mm3) GHPA"), col("WM_RL (mm3) NFPA")
ms = lambda x: (x.mean(), x.std(ddof=1))

print("1. Group sizes and ranges (paper: 48 GHPA and 43 NFPA patients)")
for nm, x in [("WM GHPA", WM_G), ("WM NFPA", WM_N), ("WM_LL GHPA", LL_G), ("WM_LL NFPA", LL_N), ("WM_RL GHPA", RL_G), ("WM_RL NFPA", RL_N)]:
    print(f"   {nm:11s} n = {len(x)}  min {x.min():.0f}  max {x.max():.0f}  all integers: {bool(np.all(x == np.round(x)))}")

print("\n2. Summary row 50 and the table in rows 54-59 of the sheet, recomputed from the values, mean(SD)")
def fmt(x):
    m, s = ms(x)
    return f"{m:.0f}({s:.0f})"
def strip(t):
    return t.replace("（", "(").replace("）", ")")
checks = [
    ("row 50 B (WM GHPA)", strip(summ["50"]["B"]), fmt(WM_G)),
    ("row 50 C (WM NFPA)", strip(summ["50"]["C"]), fmt(WM_N)),
    ("row 50 F (WM_LL GHPA)", strip(summ["50"]["F"]), fmt(LL_G)),
    ("row 50 G (WM_LL NFPA)", strip(summ["50"]["G"]), fmt(LL_N)),
    ("row 50 J (WM_RL GHPA)", strip(summ["50"]["J"]), fmt(RL_G)),
    ("row 50 K (WM_RL NFPA)", strip(summ["50"]["K"]), fmt(RL_N)),
    ("row 56 Limbic_WM_L GHPA", strip(summ["56"]["B"]), fmt(LL_G)),
    ("row 56 Limbic_WM_L NFPA", strip(summ["56"]["C"]), fmt(LL_N)),
    ("row 57 Limbic_WM_R GHPA", strip(summ["57"]["B"]), fmt(RL_G)),
    ("row 57 Limbic_WM_R NFPA", strip(summ["57"]["C"]), fmt(RL_N)),
]
n_ok = 0
for nm, printed, comp in checks:
    ok = printed == comp
    n_ok += ok
    print(f"   {nm:25s} printed {printed:14s} recomputed {comp:14s} {'match' if ok else 'DIFFERENT'}")
print(f"   {n_ok} of {len(checks)} printed mean(SD) strings equal the recomputed ones.")

print("\n3. Relative volumes (formula columns: WM_LL / WM and WM_RL / WM), mean(SD)")
for nm, num, den, key, cell in [("rel.WM_LL GHPA", LL_G, WM_G, "N", "N50"), ("rel.WM_LL NFPA", LL_N, WM_N, "O", "O50"),
                                ("rel.WM_RL GHPA", RL_G, WM_G, "R", "R50"), ("rel.WM_RL NFPA", RL_N, WM_N, "S", "S50")]:
    r = num / den
    m, s = ms(r)
    print(f"   {nm:15s} printed {summ['50'][key]:22s} recomputed {m:.4g}({s:.4g})")

print("\n4. The five p-values of the sheet's table (rows 54-59), recomputed with a pooled two-sample t-test")
tests = [("WM", WM_G, WM_N, 0.137), ("Limbic_WM_L", LL_G, LL_N, 0.1215), ("Limbic_WM_R", RL_G, RL_N, 0.0745),
         ("rel.WM_LL", LL_G / WM_G, LL_N / WM_N, 0.5432), ("rel.WM_RL", RL_G / WM_G, RL_N / WM_N, 0.4112)]
n_p = 0
for nm, a, b, p in tests:
    t = stats.ttest_ind(a, b)
    ok = round(t.pvalue, len(str(p).split(".")[1])) == p
    n_p += ok
    print(f"   {nm:12s} printed p = {p:<7}  pooled t-test p = {t.pvalue:.4f}  Welch p = {stats.ttest_ind(a, b, equal_var=False).pvalue:.4f}  {'match' if ok else 'DIFFERENT'}")
print(f"   {n_p} of {len(tests)} printed p-values equal the pooled t-test p-value of the sheet's values.")

print("\n5. Sample statistics against the recipe's parameters")
for nm, x, mu, sd in [("WM GHPA", WM_G, 1140477, 145122), ("WM NFPA", WM_N, 1080548, 117786),
                      ("WM_LL NFPA", LL_N, 5822, 865), ("WM_RL NFPA", RL_N, 6117, 941)]:
    m, s = ms(x)
    print(f"   {nm:11s} sample mean {m:.0f}, SD {s:.0f}; recipe mean {mu}, SD {sd}")

print("\n6. Correlations between the columns, and the GHPA limbic columns against the exported randn stream")
print(f"   GHPA: r(WM_LL, WM_RL) = {np.corrcoef(LL_G, RL_G)[0, 1]:.3f}   r(WM, WM_LL) = {np.corrcoef(WM_G, LL_G)[0, 1]:.3f}   r(WM, WM_RL) = {np.corrcoef(WM_G, RL_G)[0, 1]:.3f}")
print(f"   NFPA: r(WM_LL, WM_RL) = {np.corrcoef(LL_N, RL_N)[0, 1]:.3f}   r(WM, WM_LL) = {np.corrcoef(WM_N, LL_N)[0, 1]:.3f}   r(WM, WM_RL) = {np.corrcoef(WM_N, RL_N)[0, 1]:.3f}")
z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
for nm, y in [("WM_LL GHPA", LL_G), ("WM_RL GHPA", RL_G), ("WM_RL - WM_LL GHPA", RL_G - LL_G)]:
    r = [(abs(np.corrcoef(z[s:s + 48], y)[0, 1]), s) for s in range(0, len(z) - 48)]
    best, s0 = max(r)
    print(f"   {nm:19s} largest |r| with any of {len(r)} windows of 48 randn values (first 1000 values): {best:.3f}, window starting at value {s0 + 1}")
print("   (|r| = 1 would mean an affine image; windows starting at value 367, 465, 554 and 599 are the matched blocks.)")

print("\n7. Stream positions of the four matched blocks (1-based randn values)")
prev_end = 0
for nm, a, b in [("WM GHPA", 367, 414), ("WM NFPA", 465, 507), ("WM_LL NFPA", 554, 596), ("WM_RL NFPA", 599, 641)]:
    print(f"   {nm:11s} values {a}-{b}; {a - prev_end - 1} values since the previous block")
    prev_end = b
