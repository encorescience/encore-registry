## 1. Outcomes and assumptions

The claims file has 32 claims and the attempt record has 32 outcomes for the same ids: 27 reproduced and 5 partially reproduced. **I agree with all 32.** Cells are 0-based positions in the round-2 notebooks: `data_`, `model_odours_` (MO) and `model_scans_` (MS).

**Partial outcomes**

| Claim | Basis |
|---|---|
| figs1c-most-bees-reduced | 16 bees lower, 3 tied, band 16.2–19.8 (data 51). The criterion names no partial outcome, and the record now says so. |
| fig3a-geosmin-broader-than-floral | (b) 14 against 6/6/4; (a) 19 against 18/18/17 (data 66). |
| fig3a-geosmin-high-response-vanishes | Ratio 0.441, but only 6 of 10 glomeruli smaller (data 69). |
| fig3a-glomeruli-19-36-geosmin-concentration | t = 8.81, outside 10.89–13.31, and t = 2.26, inside. Both p < 0.05 (data 72). |
| fig4e-model-patterns-like-imaging | Parts (i) and (ii) hold in 10 of 10 runs, (iii) in 0 of 10 (MO 15). |

**Assumptions (`assumed: true`, five outcomes).** All are stated and reasonable.

- **fig1b-iaa-increases-stinging and fig1b-low-geosmin-suppresses-iaa-stinging: the 288 dyads.**
  - The balanced days give exactly 48 dyads per group.
  - On all 324 dyads both tests stay significant, but the frequencies of 13.0% and 20.6% leave tolerance.
- **figs1f-mixture-below-sum: reading (a) of the additive value.** Its values match the dashed line as the claims file read it.
- **fig3a-glomeruli-19-36 and fig3b-geo3-changes-iaa-response: frames 31–60.**
  - The README defines these frames as the stimulus, and frames 1–30 are the exact zero-mean baseline (data 4).
  - For glomerulus 43, three of the four neighbouring windows leave the tolerance (3.65, 3.76, 3.73; data 60 and 87). The conclusion and notes mention only the first.

fig3a-geosmin-low-response-map and figs7-overlap-sets-interaction each pass under only one reading. Their criteria allow that, so no assumption flag is needed.

**Claims file against the paper.** I found one place where it departs from the text, fig4e part (iii). The paper speaks of glomeruli "strongly activated by 'IAA' and 'geosmin'", while the criterion ranks by IAA alone. The "tenth" is the file's own bound.

## 2. Sentences against outputs

The "**Result:" conclusions and the three Summary sections agree with the printed outputs. These sentences elsewhere are not supported, or only partly:

1. **Record, deviations: "Neighbouring windows are shown."**
   - This is untrue for five claims: fig3a-geosmin-low-response-map, fig3a-geosmin-broader-than-floral, fig3b-iaa-glomeruli-also-geosmin, fig3b-mixture-is-sum and fig3c-stereotyped-across-bees.
   - Other windows are printed only for the eight printed t-tests (data 60) and the vanishing ratio (data 69, one variant).
2. **Record, finding 14: "No conclusion tested here depends on it."** The receptor-reset variant is printed for fig4b only (MS 9). figs7 was not run with it (MS 12). The statement is plausible, since the fig4b ratios move by less than 0.002, but it is not shown.
3. **Record, finding 15: "The conclusions tested here hold with both windows."** This is shown for fig4d, figs6 and figs3 (MO 9, MO 12, MS 6). It is not shown for fig4e (MO 15–16).
4. **Record, fig3a-glomeruli-19-36: "Frames 30 to 60 match the printed t values better."** This is true for this claim's two values. It is not true in general: glomerulus 43 (3.65 against 3.41, printed 3.3) and glomerulus 52 between mixtures (3.15 against 3.19, printed 3.2) fit worse (data 60).
5. **Record, figs1f: "1.010, 1.021, 1.067, 1.141."** Data 57 prints only 1.01, 1.02, 1.07 and 1.14, so the third decimals have no printed source.
6. **README: "Two partial outcomes depend on a choice the paper does not settle."** There are at least three. fig3a-geosmin-broader-than-floral depends on the response threshold. With a bar of 1.79% the counts are 9 against 3/4/2, which would meet the criterion (data 66). The record itself asks the authors for this threshold.
7. **README run times: "About 35 minutes" and "About 20 minutes".** The printed times are 49.4 minutes (MO 7) and 24.9 minutes for the breadth scan alone (MS 5).
8. **Data 5 (text cell): "No recording is deposited twice."** Only the imaging traces were checked for duplicates (data 3).
9. **Data 7 (text cell): "On 32 days all six groups were tested equally often."** Data 6 prints equal totals, not equal counts per day.

**One omission.** MO 17 and the fig4e notes say part (iii) holds in ten runs with the strongest 3 or 5 glomeruli and in none with 12 or 16. They leave out that it holds in 7 of 10 runs with 8 or 10 (MO 16).

**My round-1 reasons.** They are stated in my own words, lightly shortened, and attached to the right claims. All 32 are recorded as agreeing, which is correct. Nothing dropped changes a meaning. The author is right to qualify my phrase "Also holds on all 324 dyads": the test holds, but the control frequency is outside tolerance.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | fig4e (iii), "tenth" and IAA-only ranking | Analysis resolved (MO 16–17). The reading of the paper's sentence is still open. |
| 2 | Window for glomerulus 19 | Resolved as far as the data allow. The p and t mismatch is printed (data 72) and is finding 16. |
| 3 | Weak test in the low-response map | Resolved: the conclusion says "weak evidence" (data 64). |
| 4 | EAG ties | Disclosed. Cannot be settled from the deposit. |
| 5 | Noise-level bar under reading (a) | Resolved: only (b) is called informative (data 67). |
| 6, 7, 9, 12 | Dyad selection, FDR, model approximation, "Geosmin" outlier | Were already disclosed. No change needed. |
| 8 | Glomeruli 43 and 27 | Resolved as far as possible. Per-bee values show 27 is not 43 renamed (data 8). 4 bees against 7 is unexplained. |
| 10 | Stars at geosmin 10^-5 | Resolved: more variants were run, none explains the stars (data 39), and it is finding 17. |
| 11 | Model is a rewrite | Disclosed. The projection neurons still have no external check in the notebook, and the record says so. |
| 13 | Concentrations printed as 0.000 | Resolved (MO 3). |

**What remains that bears on a conclusion**

- **fig4e:** whether the criterion misreads the sentence, and the choice of a tenth. With 10 or fewer strongest glomeruli, part (iii) would hold in most runs.
- **fig3a-glomeruli-19-36 and fig3b-geo3:** the averaging frames. Frames 30–60 would make the first reproduced and the second partial.
- **fig3b-geo3:** the sample has 4 bees where the paper's test implies 7.
- **figs1c:** the three ties.
- **fig3a-geosmin-broader-than-floral:** the response threshold.

The items in section 2 are wording corrections. None changes an outcome.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

The closest candidate is finding 2 (glomerulus 43, `major`). Its cell, data 8, shows what it states: bees 5, 9, 11 and 14 for glomerulus 43; bees 6, 9, 11 and 13 for glomerulus 27; both labels in bees 9 and 11; 6 bees in all. The outputs do not establish that any data are mislabelled, and the bee count differs visibly from the paper's degrees of freedom. `major` is therefore acceptable and `critical` would not be justified.

The `minor` ratings of findings 1 and 3–6 are appropriate.
