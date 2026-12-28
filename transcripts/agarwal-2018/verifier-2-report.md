**Verifier report, round 2: agarwal-2018 on SPARC:159 v1**

Cell indices count from 0. I worked from the printed outputs, the paper and its supplement. I did not download the dataset or re-run the notebook. I recomputed part of the label test from the per-cell table (cell 33) and ran the helper's bar reader on the local supplement.

## 1. Outcomes

The claims file has 27 claims and the attempt record has 27 outcomes, with the same ids: 1 reproduced, 3 blocked `metadata_insufficient`, 23 blocked `data_missing`. **I agree with all 27.**

| Claims | Outcome | Agree | Basis |
|---|---|---|---|
| link-figs3-example-traces | reproduced | yes | Cell 16: r 0.999999 and 1.000000. The next best residual is 113 and 104 times larger. Probe and drugs are right. |
| figs3c-iso3nm-similar-across-probes | blocked, metadata_insufficient | yes | Cells 19, 22 and 27: the control cells are not marked. |
| figs3-mbcd-reduces-myrpalm-responses | blocked, metadata_insufficient | yes | Cell 29: treatment is known for 2 of 15 cells, and at least 8 of the paper's 23 are absent. |
| figs3-mbcd-spares-epac2-and-caax | blocked, metadata_insufficient | yes | Cells 22 and 28: the counts fit both groups, but there are no labels. |
| The 23 others | blocked, data_missing | yes | Cells 8 and 14: no required drug marker, and only FRET recordings under `files/primary`. |

**Assumptions.** No outcome carries `assumed: true`, and none needs it. The following are stated in the notebook or in `deviations`, are reasonable, and decide no outcome:
- the 10-frame baseline
- the 5-frame end level
- leaving out the two Epac2 cells without Iso + IBMX

**Claims file.** I found no misreading of the paper in the four claims that were tested or blocked on metadata. Its by-eye bar values for panel D (CAAX 7.6, MyrPalm 12.6) differ from cell 32 (7.82, 12.38). The cause is that the bar pairs sit on zero lines at different heights. These values decide nothing.

## 2. Sentences against the outputs

**Result conclusions.** Cell 18 is supported by cell 16. Cell 37 is supported by cells 27 to 32, except for the first point below.

None of the following changes an outcome.

1. **The 5 percent benchmark does not apply to the test across probes.**
   - Cell 26: "If the labels were given at random, about 5 percent of the choices would have p below 0.05."
   - Cell 37: "near or below the 0.05 that random labels would give".
   - Record, figs3c notes: "Random labels would give about 5 percent".
   - This holds for control against MbCD (cell 28). In cell 27 the control cells are already chosen at random, so 0.002 to 0.039 is itself what random labels give for these cells. Random labels do not shuffle the probes, so 5 percent is not expected.
   - The conclusion that the shares do not support the claim stands. My round-1 problem 2 used the same loose wording.

2. **README on the bars is too broad.** "No choice of control cells gives back the means and SEMs drawn in its panels C and D."
   - Cell 32 shows this only for the 192 readings tried and a set tolerance. For MyrPalm only the control bars were compared.
   - Cell 34 and the record state the limit on readings. The README should too.

3. **The tolerance in cells 31 and 32 leaves out one uncertainty.**
   - The stated foot-to-axis gaps are right: I measure 0.044 to 0.049 in panel C and 0.083 to 0.092 in panel D.
   - In panel D, however, the zero lines of CAAX and MyrPalm lie 0.21 and 0.19 percent away from the zero of the printed axis labels. The notebook does not mention this.
   - Using each pair's own line is sensible. I also tried the label zero for the nine readings that cell 33 allows. No choice fitted within the drawing for any probe.

4. **Cell 25:** "It enters only the rows `max_end` below." This is not correct. That end level also enters the means in cell 22 and the "last 3", "last 5" and "last 10" readings in cell 32.

5. **Cell 0:** "45 follow the protocol of Supplementary Figure 3 (3 nM isoproterenol, then 1 uM isoproterenol plus 100 uM IBMX)." Cell 3 shows that 43 have the second exposure. The README and the second finding have the same count without this limit.

6. **Statements with no printed output behind them:**
   - Record, the notes of all 23 `data_missing` outcomes: "SPARC's search and DataCite list no other dataset for this paper."
   - Cell 0: "Version 1 is the only published version".
   - Cell 9 and the fig6d notes: the forskolin exposure comes "after Iso plus IBMX". Cell 8 prints the marker but not its order.
   - Cell 38: cell 8 shows which "file types the dataset holds". It counts only `files/primary`. My round-1 manifest check covers the rest.

7. **Cell 20:** "The text they do hold, printed above". The graph settings (`GraphCfgs`) and several other stream types are left out of the listing. The word search did cover every byte.

8. **README:** "every file's SHA-256 against the manifest". The outputs show this for the 116 recordings. The helper checks other files only when it reads them.

The rest of the Summary (cell 39), the README and the record's notes agrees with the outputs. This includes the 2.5 to 6.6 percent, 0.6 to 5.6 percent, 9.23 against 7.79, and "six different choices under 14 ways" figures.

**My round-1 reasons.** The record gives them accurately, condensed but close to my wording, and attaches each of the 11 problems to a claim. It omits one supporting remark from problem 1: the n-weighted bar means lie close to the pooled peak means, which favours pooling. This is not an error.

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1, bars as a route to labels | Resolved (cells 31 to 34). My recomputation for three readings gives no fit within the drawing. The best peak values are 0.397, 0.380 and 0.095, against 0.401, 0.377 and 0.097 printed. |
| 2, shares near 5 percent | Resolved in substance. The wording point in section 2, item 1 remains. |
| 3, two Epac2 cells dropped | Resolved (cells 26 to 28). |
| 4, the 15/6 count | Resolved (cells 29 and 30). |
| 5, 2017_05_22_0003 | Resolved (cells 24 and 25). The cause stays unknown and is stated as such. |
| 6, END_FRAMES | Resolved (cell 22). |
| 7, r = 0.475 | Resolved (cells 5 and 6). The stored outlines give the stored values exactly. |
| 8, the 2017_05_08 pair | Resolved (cell 10). The regions share no pixel. |
| 9, text search | Resolved (cell 19), with one small gap below. |
| 10, criterion written after a first look | No action needed. It is disclosed. |
| 11, legend p-value | Resolved (cell 35), and recorded as a finding. |

**Remaining points that bear on a conclusion: none.** One small gap is left. The search words do not include "MCD", the label printed in Supplementary Figure 3 itself. No "MCD" appears in the printed strings or event markers, so a hidden label is unlikely. Adding the word would close the point.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1** (unlabelled MbCD-treated cells; output `finding-mbcd-unlabelled`, cell 19).
- **Shown in the named cell:** yes. 2017_05_15_0005 and 2017_05_25_0004 have the same probe, group, species, strain, age, weight range and event markers. They differ only in subject, sample and date. None of the seven search words occurs in the 45 recordings. The only hit in the documents is "control" in `award.csv`.
- **Shown in other cells:** the match to the paper's MbCD trace is in cell 16, and the counts of Epac2 and CAAX cells are in cell 22. The finding could cite both.
- **Limit:** one treated recording is proven. More are inferred from the counts, and the finding says so correctly ("consistent with").
- **Rating:** I agree with `critical`. The defect is a missing label, not a false one. Even so, a treated cell sits in a group described as one condition, nothing in the files reveals it, and an analysis of the 3 nM Iso group would mix conditions unnoticed.
- **Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check.
