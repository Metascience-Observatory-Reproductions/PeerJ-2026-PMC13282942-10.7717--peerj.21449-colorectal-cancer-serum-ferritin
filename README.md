# Reproducing data in "Serum ferritin as a potential biomarker for distinguishing advanced-stage colorectal cancer: a retrospective cohort study" with a random number generator

**Summary**
- In the supplementary spreadsheet "Anonymized raw data" (419 patients, P0001-P0419), **1,598 cells** equal the output of one seeded NumPy program: 396 `Age` cells and 1,202 cells of the three biomarker columns `Serum ferritin`, `CA19-9` and `CEA`.
- The recipe is `np.random.seed(42)`, then `randint(18, 90, 419)` for Age, then `normal(160, 35, 419)`, `normal(22, 6, 419)` and `normal(3.5, 1.2, 419)`, drawn back to back from one stream.
- The paper presents these as serum levels of 419 colorectal-cancer patients ("Anonymized raw data"). It does not say the values were simulated or generated.
- The 419 rows are the full draws, with 30 cells left empty and 48 cells replaced by other values (about 2-3 times the draw for most, or about 0.2-0.3 times for five ferritin cells; Age cells carry an added decimal). The eight categorical columns and the two summary tables are not reproduced.
- The paper's three correlations between the biomarkers (r = -0.054, -0.002, -0.061) equal those of the spreadsheet; its biomarker means, SDs and stage differences do not.

## Paper
Chuanpei Cao, Fan Tang, Zhihua Zhu, Feng Wang, Jinfeng Li. "Serum ferritin as a potential biomarker for distinguishing advanced-stage colorectal cancer: a retrospective cohort study". *PeerJ* 14 (2026), article 21449. DOI: [10.7717/peerj.21449](https://doi.org/10.7717/peerj.21449). Europe PMC: [PMC13282942](https://europepmc.org/article/PMC/PMC13282942).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset
Supplemental Information 1, `peerj-14-21449-s001.xlsx`, is described as "Anonymized raw data", and the Data Availability statement says "The raw data is available in the Supplementary File". Sheet1 has 419 rows and 13 columns (`Patient No.`, `Age`, `Sex`, `Family history`, `Smoking`, `Drinking`, `Dietary habits`, `Symptoms`, `History of treatment`, `Serum ferritin`, `CA19-9`, `CEA`, `Stage`). `PeerJ-2026-PMC13282942-10.7717--peerj.21449-colorectal-cancer-serum-ferritin.csv` is a straight transcription of it at stored precision (the header `Drinking ` lost its trailing space).

What the paper says about the data (Methods, "Study population and design"): "This retrospective cohort study included 419 patients diagnosed with CRC at Jiujiang College Affiliated Hospital between January 2019 and December 2022." and "Patients were stratified into two groups based on the cancer staging: early-stage (Stages I and II, 245 patients) and late-stage (Stages III and IV, 174 patients)." Under "Biomarker measurement": "Fasting venous blood samples were collected at the time of initial clinical diagnosis, prior to any surgical intervention, chemotherapy, or radiotherapy". Under "Data collection and clinical parameters": "The data were anonymized and de-identified prior to analysis." Table 1 is captioned "Baseline characteristics and biomarker levels of colorectal cancer patients." Nothing in the article mentions simulation, random generation or a seed.

## Finding
```python
import numpy as np
np.random.seed(42)
age   = np.random.randint(18, 90, 419)     # Age
fer   = np.random.normal(160, 35, 419)     # Serum ferritin
ca199 = np.random.normal(22, 6, 419)       # CA19-9
cea   = np.random.normal(3.5, 1.2, 419)    # CEA
```
- Row *i* (P0001 = 1) of each column is the *i*-th value of its draw. Ages are integers 18-89. Ferritin, CA19-9 and CEA are normal with mean 160, 22, 3.5 and SD 35, 6, 1.2, stored with 15 significant digits.
- Of the 419 rows per column, the cells reproduced are: Age 396, ferritin 394, CA19-9 404, CEA 404 (1,598 in all). The rest are listed under "Not explained".
- Biomarker cells count as reproduced when within one unit of the 15th stored digit of the draw. Most are equal to the draw rounded to 15 digits (376, 393 and 390 for ferritin, CA19-9, CEA); the others differ by at most 5.4e-13.
- The paper does not say the values were simulated. Its text says they are patient serum measurements.

`python replay.py` regenerates the draws, writes `compare.csv` (published, generated and diff for every cell, including the empty and replaced ones) and ends with:
`1598 of 1598 claimed values reproduced (396 Age cells as integers; 1202 biomarker cells to the stored 15 significant digits).`
It exits non-zero if a claimed cell fails or if the list of non-claimed cells in `replay.py` changes.

## Published vs generated values
First five and last four rows (from `compare.csv`; biomarkers to 3 decimals; the stored values have 15 digits). P0001's ferritin is one of the cells that differ from the draw.

<table>
<tr><th rowspan="2">Patient No.</th><th colspan="2">Age</th><th colspan="2">Serum ferritin</th><th colspan="2">CA19-9</th><th colspan="2">CEA</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>P0001</td><td>69</td><td>69</td><td>46.947</td><td>169.835</td><td>32.529</td><td>32.529</td><td>3.863</td><td>3.863</td></tr>
<tr><td>P0002</td><td>32</td><td>32</td><td>138.206</td><td>138.206</td><td>9.508</td><td>9.508</td><td>2.595</td><td>2.595</td></tr>
<tr><td>P0003</td><td>89</td><td>89</td><td>152.716</td><td>152.716</td><td>32.179</td><td>32.179</td><td>3.423</td><td>3.423</td></tr>
<tr><td>P0004</td><td>78</td><td>78</td><td>142.745</td><td>142.745</td><td>23.266</td><td>23.266</td><td>3.895</td><td>3.895</td></tr>
<tr><td>P0005</td><td>38</td><td>38</td><td>139.372</td><td>139.372</td><td>21.420</td><td>21.420</td><td>3.886</td><td>3.886</td></tr>
<tr><td>P0416</td><td>61</td><td>61</td><td>110.704</td><td>110.704</td><td>25.832</td><td>25.832</td><td>5.627</td><td>5.627</td></tr>
<tr><td>P0417</td><td>46</td><td>46</td><td>105.518</td><td>105.518</td><td>15.142</td><td>15.142</td><td>5.494</td><td>5.494</td></tr>
<tr><td>P0418</td><td>30</td><td>30</td><td>181.210</td><td>181.210</td><td>31.801</td><td>31.801</td><td>2.951</td><td>2.951</td></tr>
<tr><td>P0419</td><td>29</td><td>29</td><td>115.185</td><td>115.185</td><td>15.122</td><td>15.122</td><td>2.777</td><td>2.777</td></tr>
</table>

## Supporting observations (`python checks.py`)
1. **One program.** `randint(18, 90, 419)` takes 740 32-bit words; the three biomarker columns then follow as 3 x 419 consecutive normals, which are positions 288-706, 707-1125 and 1126-1544 of a fresh seed-42 normal stream. The screen reported the untouched stretches between replaced and empty cells as 34 blocks (1,096 values, runs of 11 or more); the shorter stretches between them are included in the 1,202 counted here.
2. **Cells that differ.** Ferritin: 15 cells (10 are 2.05-2.78 times the draw, 5 are 0.19-0.30 times). CA19-9: 10 cells, 2.01-2.59 times. CEA: 10 cells, 2.01-2.99 times. Age: 13 cells equal the drawn integer plus 0.1-0.9. Stage of the differing biomarker rows: 18 advanced, 17 early. The multipliers are not found among seed-42 uniform draws (checks.py section 4).
3. **Empty cells.** Age 10, ferritin 10, CA19-9 5, CEA 5 (P0048 is empty in two columns).
4. **Correlations match the spreadsheet.** Paper: ferritin vs CA19-9 r = -0.054 (P = 0.276), ferritin vs CEA r = -0.002 (P = 0.976), CA19-9 vs CEA r = -0.061 (P = 0.216). Recomputed from the spreadsheet (pairwise complete): the same, to three decimals.
5. **Means and SDs do not match.** Paper Table 1: ferritin 161.71 +- 33.837, CA19-9 21.763 +- 5.9566, CEA 3.4269 +- 1.148. Spreadsheet: 163.791 +- 56.729, 23.567 +- 8.499, 3.667 +- 1.400. The 419 unaltered draws give 159.472 +- 34.324, 22.768 +- 5.826, 3.581 +- 1.225.
6. **Stage differences do not match.** Table 2 reports ferritin 147.57 (early) vs 181.62 (late), CA19-9 19.676 vs 24.701, CEA 3.022 vs 3.997, all P < 0.001. In the spreadsheet: 161.465 vs 167.029 (P = 0.369), 23.503 vs 23.656 (P = 0.857), 3.704 vs 3.616 (P = 0.521). The draws do not depend on `Stage`.
7. **Other Table 1 values.** Stage counts 245/174 match. Age median (IQR) is 58 (45, 74) in the paper, 52 (35, 72) in the spreadsheet. Gender is Female 204, Male 215 in the paper, 213 and 206 in the spreadsheet (those are the paper's Family_History Yes/No counts). The spreadsheet's categorical columns have 3-5 categories including "Unclear" and "Occasionally"; the paper's tables list two or three.

## Not explained
- **Cells that differ from the draw**: the 48 listed in `replay.py` (`EXPECTED["differs"]`), and the 30 empty ones. They could be later edits to the file or values from a different source; the recipe cannot say.
- **Eight categorical columns** (`Sex`, `Family history`, `Smoking`, `Drinking`, `Dietary habits`, `Symptoms`, `History of treatment`, `Stage`): not reproduced by seed-42 `randint(0, k)` on consecutive words at any of 12,000 start offsets (checks.py section 4). Stage has exactly 245 early and 174 advanced; other generators, seeds or sampling methods were not exhaustively searched.
- **Table 1 and 2 summaries** do not follow from the spreadsheet (observations 5-7), so the tables cannot be traced to this file.

## Open checks
- Whether the authors hold a different version of the file that gives Table 1 and Table 2.
- No earlier version (thesis, preprint) was searched for.
- Whether the empty cells and the multiplied cells were added deliberately, for example to show data cleaning; the article does not mention them.

## Technical notes
Legacy `RandomState` `randint(18, 90)` uses a 7-bit mask on 32-bit words and rejects values above 71, so the 419 ages use 740 words. `normal` then draws pairs by the polar method; the first normal after the Age draws is the 289th normal of a fresh seed-42 stream, so the screen labelled the match `numpy_legacy:normal:even`, stream position 288 onward, and `replay.py` simply draws in sequence.

## Status
- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction
This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1447)` | — | 1323–1446 | 124 of 124 |
| F1B2 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 909)` | — | 827–908 | 81 of 81 |
| F1B3 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 623)` | — | 542–622 | 80 of 80 |
| F1B4 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 1027)` | — | 952–1026 | 75 of 75 |
| F1B5 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 695)` | — | 629–694 | 66 of 66 |
| F1B6 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1495)` | — | 1448–1494 | 47 of 47 |
| F1B7 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 330)` | — | 289–329 | 41 of 41 |
| F1B8 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1162)` | — | 1126–1161 | 36 of 36 |
| F1B9 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1279)` | — | 1244–1278 | 35 of 35 |
| F1B10 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 768)` | — | 734–767 | 34 of 34 |
| F1B11 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 826)` | — | 792–825 | 34 of 34 |
| F1B12 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 1126)` | — | 1094–1125 | 32 of 32 |
| F1B13 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1235)` | — | 1204–1234 | 31 of 31 |
| F1B14 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1538)` | — | 1510–1537 | 28 of 28 |
| F1B15 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 951)` | — | 924–950 | 27 of 27 |
| F1B16 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1314)` | — | 1287–1313 | 27 of 27 |
| F1B17 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 396)` | — | 370–395 | 26 of 26 |
| F1B18 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 733)` | — | 707–732 | 26 of 26 |
| F1B19 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1203)` | — | 1179–1202 | 24 of 24 |
| F1B20 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 1062)` | — | 1040–1061 | 22 of 22 |
| F1B21 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 541)` | — | 522–540 | 19 of 19 |
| F1B22 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 472)` | — | 454–471 | 18 of 18 |
| F1B23 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 368)` | — | 352–367 | 16 of 16 |
| F1B24 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 416)` | — | 400–415 | 16 of 16 |
| F1B25 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 791)` | — | 775–790 | 16 of 16 |
| F1B26 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 351)` | — | 336–350 | 15 of 15 |
| F1B27 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 507)` | — | 492–506 | 15 of 15 |
| F1B28 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 1093)` | — | 1079–1092 | 14 of 14 |
| F1B29 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 923)` | — | 910–922 | 13 of 13 |
| F1B30 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 491)` | — | 479–490 | 12 of 12 |
| F1B31 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 1078)` | — | 1066–1077 | 12 of 12 |
| F1B32 | peerj-14-21449-s001.xlsx [Sheet1], column 'CEA' | `np.random.seed(42)`, then `np.random.normal(3.5, 1.2, 1509)` | — | 1496–1508 | 12 of 12 |
| F1B33 | peerj-14-21449-s001.xlsx [Sheet1], column 'Serum ferritin' | `np.random.seed(42)`, then `np.random.normal(160, 35, 707)` | — | 696–706 | 11 of 11 |
| F1B34 | peerj-14-21449-s001.xlsx [Sheet1], column 'CA19-9' | `np.random.seed(42)`, then `np.random.normal(22, 6, 1039)` | — | 1028–1038 | 11 of 11 |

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
| `PeerJ-2026-PMC13282942-10.7717--peerj.21449-colorectal-cancer-serum-ferritin.csv` | Sheet1 of the supplementary spreadsheet, transcribed |
| `replay.py` | regenerates the four columns with NumPy and compares every cell |
| `compare.csv` | published, generated and diff for every cell of the four columns |
| `checks.py` | stream bookkeeping, differing cells, recomputed statistics, searches |
| `requirements.txt` | numpy, scipy |
| `sources/` | the downloaded spreadsheet (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run
```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (funding statement). "The authors received no funding for this work."
