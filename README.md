# Reproducing data in "Impact of growth hormone-secreting pituitary adenoma on limbic system and its correlation with cognitive impairment" with a random number generator

## Summary

- **What is reproduced.** 177 white-matter volumes in the paper's supplementary spreadsheet
  (`mmc1.xlsx`, Sheet1, "Multimedia component 1"), to every printed digit: the whole-brain white
  matter of the 48 GHPA and the 43 NFPA patients (columns B and C), and the left and right limbic
  white matter of the NFPA patients (columns G and K).
- **The recipe.** One MATLAB program seeded with `rng(0)`: each column is `mean + SD*randn(n,1)`
  with an integer mean and SD, and the four columns lie at fixed places in one stream.
- **What the paper says.** The patients are "retrospectively included"; the volumes are "downloaded
  from the same website" (a segmentation service), and the Discussion cites these white-matter
  results as "Supplementary Materials". The paper does not say that any values were simulated.
- **Supporting observation.** The sheet's own summary rows (mean(SD) and five p-values) follow
  from its values, including two GHPA limbic columns that are not reproduced. One string, the
  NFPA left limbic mean(SD) `5465(797)` in the sheet's lower table, does not: the values and the
  sheet's row 50 give 5884(809).
- **Not reproduced.** The GHPA left and right limbic white-matter columns (F and J) match no
  generator we tried.

## Paper

Chengbin Duan, Mengqi Wang, Shun Yao, Haijun Wang, Hong-Hsi Lee, Wenli Chen. "Impact of growth
hormone-secreting pituitary adenoma on limbic system and its correlation with cognitive
impairment." *Heliyon* 10(16), e35867 (2024).
[doi:10.1016/j.heliyon.2024.e35867](https://doi.org/10.1016/j.heliyon.2024.e35867) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11365443).

## Dataset

The paper compares the gray-matter volume of limbic structures in 48 patients with
growth hormone-secreting pituitary adenomas (GHPA) and 43 with non-functioning adenomas (NFPA).
Its Table 1 prints gray-matter and CSF volumes and no white-matter volumes. The white-matter volumes are in the supplementary
spreadsheet, which the Discussion cites:

> "In addition, we measured the white matter volume of the limbic system and yet found no
> significant statistical differences in both the absolute and relative volumes (sub-region/whole
> brain) of the limbic system's white matter between the two groups of patients (Supplementary
> Materials)." (Discussion)

- **Sheet1** has one row per patient: whole-brain white matter `WM（mm3）` (B, C), left limbic
  white matter `WM_LL（mm3）` (F, G), right limbic white matter `WM_RL（mm3）` (J, K), each for
  GHPA and NFPA, then formula columns `rel.WM_LL` and `rel.WM_RL` (= limbic / WM). Row 50 gives
  mean(SD) per column and rows 54–59 a table with five p-values. `mmc1_sheet1.csv` transcribes
  the six value columns; `mmc1_summary_rows.csv` the summary text.
- **Populations** (Methods): "91 inpatients of the department of neurosurgery in the First
  Affiliated Hospital of Sun Yat-sen University were retrospectively included from January 2019
  to December 2021. Among them there were 48 with GHPAs and 43 with NFPAs."
- **Source of the volumes** (Methods, Image processing and segmentation): "The summary of
  volumetric data was downloaded from the same website." The website is a cloud brain-segmentation
  service.
- **Data availability statement:** "Data not available due to the authors do not have permission
  to share data."
- The paper says nothing about simulated, random or synthetic values.

## Finding

These lines reproduce columns B, C, G and K of Sheet1 in MATLAB:

```matlab
rng(0)
randn(366,1);                                  % 366 draws before the first column
WM_GHPA    = 1140477 + 145122*randn(48,1);     % column B
randn(50,1);                                   % 50 draws, not matched
WM_NFPA    = 1080548 + 117786*randn(43,1);     % column C
randn(46,1);                                   % 46 draws, not matched
WM_LL_NFPA = 5822 + 865*randn(43,1);           % column G
randn(2,1);                                    % 2 draws, not matched
WM_RL_NFPA = 6117 + 941*randn(43,1);           % column K
% each column is then rounded to integers
```

- **Distributions.** All four columns are normal. The mean and SD of each are the shortest
  integers that reproduce every printed value. They differ from the sample mean(SD) of the
  printed values, as draws from a distribution would (`checks.py`, check 5).
- **Stream positions.** Starting after 366 draws, the blocks follow in order, separated by
  50, 46 and 2 draws that match no column (check 7). That is the pattern of one program drawing
  them in turn. The 50 and 46 draws are where other columns could have been drawn (see "Not
  explained").
- **Rounding.** The sheet prints integers; each generated value rounds to the printed integer.
- **Not described as simulated.** The paper presents the volumes as patient measurements.

Run `python replay.py` (NumPy, plus MATLAB's exported `randn` values). It writes `compare.csv` and
prints:

```
177 of 177 published cells (columns B, C, G and K of Sheet1) reproduced at the printed precision.
```

`replay.m` (MATLAB or Octave) prints the same count.

## Published vs generated values

Sheet1, columns B, C, G and K (rows 2–49; the NFPA columns end at row 44). "Generated" is the
recipe's output rounded to the printed integer. All 177 pairs are identical. `compare.csv` has the
exact generated values and the differences.

<table>
  <thead>
    <tr><th rowspan="2">sheet row</th>
      <th colspan="2">B: WM, GHPA</th>
      <th colspan="2">C: WM, NFPA</th>
      <th colspan="2">G: WM_LL, NFPA</th>
      <th colspan="2">K: WM_RL, NFPA</th>
    </tr><tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>2</td><td>1106539</td><td>1106539</td><td>901392</td><td>901392</td><td>5564</td><td>5564</td><td>6760</td><td>6760</td></tr>
    <tr><td>3</td><td>987087</td><td>987087</td><td>995314</td><td>995314</td><td>6811</td><td>6811</td><td>7219</td><td>7219</td></tr>
    <tr><td>4</td><td>1099242</td><td>1099242</td><td>1010671</td><td>1010671</td><td>5362</td><td>5362</td><td>6565</td><td>6565</td></tr>
    <tr><td>5</td><td>1127896</td><td>1127896</td><td>1127820</td><td>1127820</td><td>6663</td><td>6663</td><td>7446</td><td>7446</td></tr>
    <tr><td>6</td><td>927235</td><td>927235</td><td>1191518</td><td>1191518</td><td>5370</td><td>5370</td><td>6138</td><td>6138</td></tr>
    <tr><td colspan="9">&hellip;</td></tr>
    <tr><td>43</td><td>1098397</td><td>1098397</td><td>1132368</td><td>1132368</td><td>6167</td><td>6167</td><td>5010</td><td>5010</td></tr>
    <tr><td>44</td><td>1323556</td><td>1323556</td><td>1092522</td><td>1092522</td><td>6587</td><td>6587</td><td>5185</td><td>5185</td></tr>
    <tr><td colspan="9">&hellip;</td></tr>
    <tr><td>49</td><td>925493</td><td>925493</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
  </tbody>
</table>


## Supporting observations (`python checks.py`)

1. **Group sizes.** The sheet holds 48 GHPA and 43 NFPA values per column, as the paper states.
   All 273 values (six columns) are integers.
2. **The sheet's summary strings follow from its values.** The mean(SD) in row 50 and in the table
   in the limbic rows 56 and 57 equal the mean(SD) of the listed values in 9 of 10 cases, including the two
   GHPA limbic columns that are not reproduced (check 2). The ten are row 50, columns B, C, F, G,
   J, K, and the GHPA and NFPA cells of rows 56 and 57.
3. **The four relative-volume strings** in row 50 (`rel.WM_LL`, `rel.WM_RL`, both groups) equal the
   mean(SD) of the formula columns (check 3).
4. **All five p-values** of the table in rows 54–59 (0.137, 0.1215, 0.0745, 0.5432, 0.4112) equal
   the pooled two-sample t-test of the values listed (check 4). A Welch test gives 0.128, 0.119,
   0.073, 0.538 and 0.406.
5. **GHPA limbic columns are correlated, NFPA ones are not.** For the GHPA group the left and
   right limbic volumes have r = 0.821; for the NFPA group (columns G and K, which are
   independent draws in the recipe) r = 0.149 (check 6).

## Not explained

- **Columns F and J** (left and right limbic white matter, GHPA; 48 values each) are not
  reproduced. No window of the first 1,000 MATLAB `randn` values for `rng(0)` is an affine
  image of either (best |r| 0.42 and 0.47, check 6), and `rngdetect screen` finds no generator
  and seed for them, or for the formula columns `rel.WM_LL` and `rel.WM_RL` (`screen/`, 0 hits
  in 6 columns). They may come from other draws of the same program (the stream has 50
  unmatched draws before column C), from a different generator, or from a transformation of
  draws that we did not identify, or they may be measured values.
- **Right minus left in GHPA.** The difference of columns J and F correlates with the 48 `randn`
  values that start at value 417 (r = 0.644; the best of 952 windows). This is a lead, not a
  match: the fit leaves a residual SD of 441 against 577 for the difference itself.
- **The 98 unmatched draws** between the four blocks (50, 46 and 2).
- **The sheet's lower table** gives the NFPA left limbic white matter as `5465(797)` (row 56). The
  listed values give 5884(809), as does row 50 of the same sheet; the p-value 0.1215 beside it
  also follows from the 5884 data. We do not know where 5465 comes from.
- **Table 1 and the other results** (gray-matter volumes, MoCA, regressions) are not in the
  spreadsheet and were not tested.

## Open checks

- Obtain the raw per-patient segmentation output ("downloaded from the same website") and compare
  it with the spreadsheet. The data availability statement says the data are not available.
- Ask whether the spreadsheet is the data behind the Discussion's white-matter statement or a
  placeholder; the paper does not describe the file.
- Run `replay.m` in MATLAB itself to confirm that `randn` gives `matlab_randn_seed0.csv`.
- Look for an earlier version of the work (a thesis or conference paper by the same authors). We
  did not search for one.

## Technical notes

- **The stream.** MATLAB's `randn` is a ziggurat transform of the Mersenne Twister stream and has
  no NumPy or Octave equivalent. `matlab_randn_seed0.csv` holds the first 1,000 values of
  `rng(0); randn(1000,1)`, exported from MATLAB R2026b (Update 1). `replay.py` and `replay.m`
  under Octave read values 367–414, 465–507, 554–596 and 599–641 from it. Under MATLAB,
  `replay.m` calls `randn` and checks it against the file. `rng(0)` is the Mersenne Twister
  seeded with 5489.
- **Positions.** The detector counts 0-based positions: 366, 464, 553 and 598. The values above are
  1-based, so the first column is `randn` value 367.
- **Parameters.** For each column the feasible mean and SD form a small region (for column B,
  mean 1140476.97–1140477.01, SD 145121.97–145122.01). `replay.py` checks that the integer pair reproduces every value of its column.
- **R.** The paper says its statistics were run in "R Program (version 4.0.3)". R's `rnorm` is a
  different transform; the screen found no R stream for these columns, so there is no `replay.R`.
- **The kit.** `rngdetect_replay_kit/` lists the four blocks with their cells but cannot replay
  MATLAB `randn`; the replay of these blocks is the top-level `replay.py` and `replay.m`, which
  read MATLAB's own values. The kit's note on "normal draws" (NumPy's polar method) does not apply.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | mmc1.xlsx [Sheet1], column 'GHPA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 366–413 | — of 48 |
| F1B2 | mmc1.xlsx [Sheet1], column 'NFPA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 464–506 | — of 43 |
| F1B3 | mmc1.xlsx [Sheet1], column 'NFPA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 553–595 | — of 43 |
| F1B4 | mmc1.xlsx [Sheet1], column 'NFPA' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 598–640 | — of 43 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `mmc1_sheet1.csv` | the six value columns of Sheet1 (B, C, F, G, J, K), 48 rows |
| `mmc1_summary_rows.csv` | the summary and p-value text of Sheet1 (rows 50 and 55–59) |
| `replay.py` | regenerates columns B, C, G and K and writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same recipe in MATLAB; also runs in GNU Octave |
| `matlab_randn_seed0.csv` | first 1,000 values of MATLAB `rng(0); randn(1000,1)` (R2026b) |
| `checks.py` | the supporting observations |
| `compare.csv` | published, generated and difference for every reproduced cell |
| `screen/` | `rngdetect screen` runs on the unmatched limbic and relative columns (0 hits) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding declaration). "The study was funded by the National Natural Science Foundation of China (82203179). H.H.L. was supported by the Office of the Director and the National Institute of Dental and Craniofacial Research of National Institutes of Health (DP5 OD031854)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
