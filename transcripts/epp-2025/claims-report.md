I wrote `claims/epp-2025.yaml` with 59 claims. All 56 quotes match the paper word for word and the file passes the schema. Nothing was committed.

The quote checker, run on the main text alone, gives one flag: P = .03 in `figs6-replication-pls`. That value is only in the legend of Fig. S6. With the supplement's text added, the checker reports 0 problems.

## Text read
- **Paper:** the version of record, open access, full text from PubMed Central (PMC13156032), including Methods and legends.
- **Supplement:** all 15 pages (methods, Table S1, Figs. S1 to S8). I could not view the figures, because no PDF renderer was available, so figure claims rest on the text, legends and code.
- **Code:** the GitHub repository at commit `1b22c2c`. One older notebook there has stored outputs. I saw its baseline regression results, which equal the printed ones; the file's opening comment says so.

## Claims

| | Count |
|---|---|
| Claims | 59 |
| With a quote | 56 |
| Marked `inferred` (stated only in the supplement) | 3 |
| With statistics | 19 |
| With expected values | 35 |
| With a criterion | 59 |
| Using outside data (`with_inputs`) | 4 |

## Details left open, with the readings named
- **CBF scaling:** ×1.25 in the Methods, ÷0.75 in the code. This affects absolute values only.
- **BOLD baseline for the PLS masks:** each voxel's own, or the code's single value.
- **n-ratio:** median of the voxel ratios, or ratio of the medians.
- **"About 40%" discordant:** three possible denominators.
- **Voxels significant in both tasks (Fig. 5):** counted twice as in the code, or once.
- **Outlier cut-offs (Fig. 5):** they appear only in the code, so with and without are both readings.
- **Fig. 2d clusters:** fusion was done by eye. The size limit is 1,000 voxels in the text, but 1,000 or 1,200 mm³ in the code.
- **Conjunction voxels (Fig. 4, S2h):** one or both sign directions, and 30 or 40 subjects.
- **Averages and peaks:** mean or median for Table S1, and sphere size and peak ranking for Fig. S3a.
- **No test or limit in the paper:** "equally", "similar", "stable" and "near-zero". The limits I set are marked in the criteria as not the paper's.

## Where the paper disagrees with itself
- **CBF, CALC-negative against REST:** the text says not significant, but Table S1 does not mark it so.
- **CBF peak range:** −9 to +27% in the text, −10.5 to +29.5% in the legend of Fig. S3a.
- **CMRO2 against REST:** −0.6% in Fig. S5, −1.46% in Fig. S1.
- **Explained variance, concordant task model:** the shares add up to 103%.
- **Fig. 5d subjects:** the legend says 40 for CALC, the code uses 30. The legend is followed.

## Missing
- **Parameter-map scripts:** the GitLab repository could not be reached, so its MATLAB code was not read.
- **Other scripts:** I found none for the group-level GLM (Fig. S1) or for the stability panels (Fig. S3d, e).
- **Reference list:** it is empty in the stored text, so the two outside maps in Fig. 5c are identified only by reference numbers 68 and 69 and the code's file names.
- **PET comparisons (Fig. S3b, c):** the paper gives no archive, measure or test, so any outcome there would rest on an assumption.
