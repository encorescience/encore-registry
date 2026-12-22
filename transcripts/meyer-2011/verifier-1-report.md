**Verification report, round 1: doi:10.1523/jneurosci.6798-10.2011 on CRCNS pfc-3**

The claims file has 52 claims. The notebook tests 28 and blocks 24. My outcomes are 17 reproduced, 11 partially reproduced, 1 not reproduced and 23 blocked. I differ from the notebook's tested/blocked split on one claim, `shape-no-region-difference-trained`.

`docs/protocol.md` and `docs/archives/` were not in the directory, so I worked from the instructions in the request. "Own lists" below means the CUE and DELAY neuron lists in `SummaryDatabase.xlsx`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig3a-visual-incidence-pre | partially_reproduced | Dorsal is above ventral in all 24 combinations (main 46.7 vs 23.0%, p = 4e-19). Ventral is never below 15.2%, against 9 ± 0.9 (cell 36). Own lists give 37.4 and 9.5%. |
| spatial-incidence-pre | reproduced | 74.7 vs 24.5%, p = 4e-11 under best/all/set, in 2 of 24 combinations (cell 38). The main reading gives 51.3 vs 13.5%. |
| fig5a-spatial-si-pre | reproduced (fragile) | Only pooled/all/set meets the criterion: 0.676 vs 0.602, p = 0.033, 2 of 24. The main reading has p = 0.26 and own lists p = 0.25 (cell 40). |
| latency-no-difference-pre | blocked (methods_underspecified) | The paper gives no latency definition, test or values. The criterion says it cannot be judged. |
| shape-incidence-no-difference-pre | not_reproduced | The main reading decides: 25.0 vs 11.5%, p = 0.0014 (cell 42). Own lists give p = 0.13. |
| fig5a-shape-si-pre | reproduced | Ventral is higher and within tolerance in 17 of 24, e.g. 0.429 vs 0.513, p = 0.002 (cell 44). |
| shape-si-pre-spatially-selective | partially_reproduced | Significant in 9 of 72 combinations. The matching rows shown rest on 2 or 3 ventral neurons, and the differences are 35 to 73%, not 25% (cell 46). Very weak evidence. |
| shape-si-pre-fovea | partially_reproduced | p is about 0.043 to 0.046 in 6 of 72. The difference is at most 19%, not 31%, and is smaller than in the selective group (cell 48). |
| fig4-example-neuron | reproduced | ELV073_1668 meets every condition. Its rates never rise along the column order, with one tie (square and inverted Y at 8.80) (cell 50). I confirmed the shape order on the PDF figure. |
| integrative-neurons-all-monkeys | reproduced | All four monkeys have such neurons in 12 of 12 combinations. SCR has only one (cell 52). |
| fig3a-delay-incidence-pre | partially_reproduced | Significant only under resp-best (33.1 vs 24.7%, p = 0.0009). The main reading has p = 0.22 (cell 54). Own lists give 22.3 and 13.8%. |
| delay-spatial-incidence-pre | partially_reproduced | The test holds in 48 of 48 with no joint match. Main: 27.4 vs 5.1% (cell 56). See B2. |
| delay-spatial-si-pre | partially_reproduced | Significant in 21 of 48. The ventral mean is at least 0.398, against 0.30 ± 0.03 (cell 58). |
| delay-shape-incidence-pre | partially_reproduced | Main: 16.0 vs 8.75%, right direction, no joint match (cell 60). See B2. |
| fig3b-visual-incidence-spatial-training | blocked (data_missing) | Only 73 of 339 neurons are deposited, all from AD; no BE file exists (cells 3, 12). |
| fig6-stimulus-rate-spatial-training | blocked (data_missing) | Same. AD alone is shown in cell 106. |
| spatial-incidence-spatial-training | blocked (data_missing) | Same. AD alone falls from 57 to 25%, with 12 responsive dorsal neurons after training. |
| fig5ab-spatial-si-spatial-training | blocked (data_missing) | Same. AD alone falls from 0.80 to 0.53. |
| fig5ab-shape-si-spatial-training | blocked (data_missing) | Same. AD alone falls in both regions. |
| si-decrease-multiunit-snr | blocked (data_missing) | BE is missing, and there are no electrode labels or waveforms. |
| fig7-generalized-increase | blocked (data_missing) | BE is missing. |
| fig3b-delay-incidence-spatial-training | blocked (data_missing) | BE is missing. |
| fig6-delay-rate-spatial-training | blocked (data_missing) | BE is missing. |
| fig6-delay-rate-feature-spatial-training | blocked (data_missing) | BE is missing. AD's feature sets are not in the sheets. |
| delay-spatial-incidence-spatial-training | blocked (data_missing) | BE is missing. |
| delay-shape-incidence-spatial-training | blocked (data_missing) | BE is missing. |
| behavioral-performance | blocked (data_missing) | No trial outcome field exists. See B7 for the part that can be computed. |
| response-bias | blocked (data_missing) | It needs error trials and the choice made. |
| fig3c-visual-incidence-post | reproduced | resp-best gives 44.2 and 23.1% (3 of 12). Main: 52.1 and 30.5% (cell 62). |
| fig8-stimulus-rate-post | reproduced | 41 of 48, including the main reading (cell 64). |
| fig8-baseline-erodes-contrast | reproduced | All 48 "ratio" combinations have 4 of 4 pairs. Under Max − Min in spikes/s at most 1 of 4 pairs holds (cell 66). |
| fig9-selective-proportions-decline | reproduced (fragile) | All six proportions fall in 6 of 24. In the main reading 4 of 6 fall, and ventral is flat (15.8 to 16.9%, 12.9 to 13.0%) (cell 68). |
| spatial-incidence-post | reproduced | 56.1 vs 22.2%, p = 1e-7, in 6 of 24 (cell 70). |
| fig9a-both-selective-dorsal-decrease | reproduced | 21.8 to 12.8%, p = 0.007, in 19 of 24 (cell 72). |
| hemisphere-control | blocked (metadata_insufficient) | The hemisphere is recorded nowhere. |
| selective-proportions-multiunit-snr | blocked (metadata_insufficient) | There are no electrode labels, and no waveforms for the SNR half. |
| fig5c-si-decrease-post | reproduced | 32 of 48, including the main reading (location p = 1.5e-6, shape p = 0.0075) (cell 74). |
| fig5c-spatial-si-region-post | reproduced | 0.632 vs 0.541, p = 0.0007, in 17 of 24 (cell 76). |
| fig5c-shape-si-no-difference-post | reproduced | The main reading decides: 0.442 vs 0.469, p = 0.29 (cell 78). |
| fig10a-conjunction-spatial-contrast | blocked (metadata_insufficient) | The set locations are not labelled, so the same two places cannot be found in the spatial set. |
| fig10b-conjunction-shape-contrast | blocked (metadata_insufficient) | Same, for shapes. Conjunction sets alone show no region difference (p = 0.22, cell 109). |
| delay-incidence-post | partially_reproduced | Main: dorsal p = 0.072, ventral p = 0.011. Pretraining values are at least 35.6 and 27.5%, against 23 and 13 (cell 80). |
| fig8-delay-rate-post | reproduced (fragile) | 2 of 48. The main reading has all four rising, but the ventral shape rise (2.10) is below the dorsal one (2.29) (cell 82). |
| delay-spatial-selectivity-post | partially_reproduced | Test and direction hold in 48 of 48. The ventral SI is at least 0.368, against a limit of 0.352 (cell 84). |
| delay-shape-incidence-post | reproduced | Both values match in 5 of 24. In at least three of these the regions still differ at p < 0.05, which sits badly with "comparable" (cell 86). |
| delay-both-selective-pre-post | partially_reproduced | Main: p = 0.56, but 4.3 and 5.1% against 7 ± 0.7 (cell 88). |
| principal-superior-incidence-pre | blocked (metadata_insufficient) | Area is only "dorsal" or "ventral". |
| principal-superior-si-pre | blocked (metadata_insufficient) | Same. |
| fig11-rate-principal-superior-post | blocked (metadata_insufficient) | Same, and BE is missing. |
| superior-lateral-selectivity-unchanged | blocked (metadata_insufficient) | Same. |
| shape-no-region-difference-trained | partially_reproduced | One of three comparisons can be tested and holds: 20.6 vs 13.0%, p = 0.076 (cell 106). The criterion gives "partially" when one or two hold, so this is the lowest outcome the data allow. |
| recruitment-ventral-delay | reproduced (fragile) | 7 of 96, all with pre-four and percentage points. The main reading fails because dorsal visual responses fall by 0.7 points; pre-same fails in all 48 (cell 90). |

**Archive check for the blocked claims.** I listed the bucket. It holds `data.tar.gz`, two workbooks, the description and checksum/file lists, and no supplementary recordings. The hashes equal those in the notebook. I also opened the two small workbooks (146 KB of metadata), but not the recordings.
- The after-spatial-training sheet has 73 rows, all ADR.
- There is no hemisphere, electrode or sub-area column.
- Only one conjunction set (CD1) is described.

These facts support every block except `shape-no-region-difference-trained`.

## B. Problems

1. **[affects a conclusion]** Cells 0 and 105–106: `shape-no-region-difference-trained` is marked blocked, yet cell 106 computes one of its three comparisons and it holds. By the criterion this is at least partially reproduced.

2. **[affects a conclusion]** Cell 33 (`B`), used in cells 38–44, 56–60, 64–70, 74–78 and 82–86: the count-all/count-both reading is left out without a statement.
   - The claims file keeps the readings of the incidence claims open for these claims.
   - It cannot lower a claim already reproduced under one combination.
   - It could raise `delay-spatial-incidence-pre` and `delay-shape-incidence-pre`, whose percentages come close to tolerance. It is less likely to matter for `delay-spatial-si-pre` and `delay-spatial-selectivity-post`.

3. **[affects a conclusion]** Main reading resp-any (`_measure`): up to 17 uncorrected tests per neuron.
   - In my simulation of unresponsive, untuned Poisson neurons (12 trials per stimulus), resp-any called 26 to 32% responsive, resp-best 19 to 23% and resp-pooled 4 to 5%.
   - This probably explains the excess ventral and delay percentages, and it dilutes selectivity.
   - The claims file prescribes this reading, so it is not an author error. The notebook never reports the false-positive rate. The one "not reproduced" result depends on this reading.

4. **[affects a conclusion]** Cells 9–10: the own lists match the paper's counts (286/287, 55/55, 286/286, 85/87) and are very probably its real selection.
   - With them, the mean gap to the paper falls from 9.9 to 1.4 points (cell 92).
   - They would raise seven claims to reproduced: `fig3a-visual-incidence-pre`, `shape-incidence-no-difference-pre`, `fig3a-delay-incidence-pre`, `delay-spatial-si-pre`, `delay-incidence-post`, `delay-spatial-selectivity-post` and `delay-both-selective-pre-post`.
   - They would turn `fig5a-spatial-si-pre` to not reproduced.
   - Keeping them as a non-deciding variant follows the claims file. The conclusions should still say that these shortfalls reflect an unspecified test more than a conflict with the data.

5. **[does not affect a conclusion]** `report()`: "reproduced" needs only one matching combination out of 12 to 96, with no allowance for the search. The claims file sets this rule. `fig5a-spatial-si-pre`, `spatial-incidence-pre`, `fig8-delay-rate-post`, `recruitment-ventral-delay` and `fig9-selective-proportions-decline` should be described as reading-dependent.

6. **[does not affect a conclusion]** Cell 29 treats missing choice-target times after spatial training as at odds with the paper. The paper says one monkey did a delayed-response variant in which "no choice targets appeared". AD may be that monkey, and the notebook does not mention this. The workbook's Training column and its note "Added ADR sets from SPATIAL training" support the label.

7. **[does not affect a conclusion]** Cell 26: the second reading of `behavioral-performance` (correct trials over all trials started) can be approximated. The shares are about 63% (spatial) and 57% (feature), far from 92 and 84%. The notebook prints them by monkey but does not compare them with the claim. The first reading stays untestable.

8. **[does not affect a conclusion]** Correct trials only: the notebook assumes every stored trial is correct and never states this as an assumption. In cell 5, 2,320 of 236,779 after-all-tasks trials have no reward time. They are neither examined nor excluded.

9. **[does not affect a conclusion]** `stable_trials`: block size is a stated assumption. The double-size variant (`cut2`) is computed but shown only for the three absence claims and the list comparison. In my test the function cut 4.9% of stable synthetic files, as expected.

10. **[does not affect a conclusion]** Cell 109 applies the CD1 layout to all conjunction sets. The uniform match pattern in cell 16 makes this plausible but does not prove it. The result is labelled as not deciding.

11. **[does not affect a conclusion]** Neurons with two sets of one kind (about 90) use the first set. This is stated, but no alternative is run.

**Checks that passed**
- `_anova`, `_t_up`, `chi2` and `anova2` (types 2 and 3) agree with scipy or statsmodels.
- `_measure` recovers a planted best location.
- Windows, units and the SI formula follow the paper. No classifier is used, so leakage does not arise.
- Selectivity before the stimulus is 0 to 5.4%, against 5% chance (cell 7).

**Claims file.** I found no misreading that changes a criterion. I confirmed the plus sign in the response-bias formula and the Figure 4 order on the PDF.

## C. What I could not check

1. Whether count-both changes the four delay claims in B2. Needed: those grids with `count` added.
2. The full list of matching combinations, since `report()` prints at most four. Needed: the complete grid for each claim.
3. Whether the trials without a reward time are errors, and whether removing them matters. Needed: their counts by file and a rerun without them.
4. What the 79 "log" files contain. The notebook calls them logs of errors without showing any. Needed: a few names and contents.
5. The effect of `cut2` and of the first-set choice on the other claims. Needed: main-reading outcomes under each.
6. Whether every conjunction set shares the CD1 layout. Needed: a per-file match pattern, or labels from the data owners.
7. The numbers themselves. I did not download the recordings or re-run the notebook, so all outcomes rest on its saved outputs.
