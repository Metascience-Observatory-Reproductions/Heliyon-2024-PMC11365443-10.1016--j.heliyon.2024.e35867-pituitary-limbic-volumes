"""Regenerate four columns of the supplementary sheet mmc1.xlsx of Duan et al. (2024), Heliyon
10(16), e35867, and compare every cell with the published value.

The recipe is one MATLAB program, seeded once:

    rng(0)
    randn(366,1);                                   % 366 draws, not used by any column
    WM_GHPA    = 1140477 + 145122*randn(48,1);      % column B,  white matter (mm3), GHPA
    randn(50,1);                                    % 50 draws, not matched
    WM_NFPA    = 1080548 + 117786*randn(43,1);      % column C,  white matter (mm3), NFPA
    randn(46,1);                                    % 46 draws, not matched
    WM_LL_NFPA = 5822 + 865*randn(43,1);            % column G,  left limbic white matter, NFPA
    randn(2,1);                                     % 2 draws, not matched
    WM_RL_NFPA = 6117 + 941*randn(43,1);            % column K,  right limbic white matter, NFPA

(columns F and J, the GHPA limbic columns, are not reproduced; see README.md.)

MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has no NumPy
equivalent, so its values are read from `matlab_randn_seed0.csv`: the first 1,000 values of
`rng(0); randn(1000,1)`, exported from MATLAB R2026b. `replay.m` calls `randn` itself in MATLAB.

Writes compare.csv (published, exact generated value, diff = published - generated) and exits
non-zero unless every cell equals the generated value rounded to an integer, as printed.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# (column in mmc1_sheet1.csv, 0-based position in the randn stream, n, mean, SD)
BLOCKS = [
    ("WM (mm3) GHPA", 366, 48, 1140477, 145122),
    ("WM (mm3) NFPA", 464, 43, 1080548, 117786),
    ("WM_LL (mm3) NFPA", 553, 43, 5822, 865),
    ("WM_RL (mm3) NFPA", 598, 43, 6117, 941),
]

z = np.array([float(r["randn"]) for r in csv.DictReader(open(HERE / "matlab_randn_seed0.csv", encoding="utf-8"))])
rows = list(csv.DictReader(open(HERE / "mmc1_sheet1.csv", encoding="utf-8")))

gen = {}
for col, start, n, mu, sd in BLOCKS:
    gen[col] = mu + sd * z[start:start + n]

out = []
ok = {c: 0 for c in gen}
for i, r in enumerate(rows):
    rec = {"sheet_row": r["sheet_row"]}
    for col in gen:
        g = gen[col]
        text = r[col]
        if i >= len(g) or text == "":
            rec.update({f"{col}_published": text, f"{col}_generated": "", f"{col}_diff": ""})
            continue
        pub, val = float(text), float(g[i])
        good = abs(pub - val) <= 0.5 + 1e-9 and round(val) == pub
        d = pub - val
        rec.update({f"{col}_published": text, f"{col}_generated": repr(val), f"{col}_diff": "0" if d == 0 else f"{d:.2e}"})
        ok[col] += good
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

total = n_all = 0
for col, start, n, mu, sd in BLOCKS:
    print(f"{col}: {ok[col]} of {n} cells reproduced (randn values {start + 1}-{start + n}, {mu} + {sd}*randn)")
    total += ok[col]
    n_all += n
print(f"\n{total} of {n_all} published cells (columns B, C, G and K of Sheet1) reproduced at the printed precision.")
sys.exit(0 if total == n_all else 1)
