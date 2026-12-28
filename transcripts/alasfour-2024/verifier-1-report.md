**A. Outcomes** (31 claims in the claims file; the notebook tests all 31 and treats none as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| roi-projection-link | partially_reproduced | Row counts match for 4 of 5 participants (01: 98 rows, 94 electrodes). ROI agreement is 0.51–0.64, which meets "at least half" but not 90% (cell 14). The log-weight vs distance correlation is 0.955. Participant 01's 4 extra rows are all zero (I checked), which supports matching rows by index. |
| cohort-selection | reproduced | Under O2 (a), single-label epochs, exactly 01, 02, 04, 05, 08 qualify (cell 16). Sex can't be checked: the archive has no sex or age for any subject (I queried the asset metadata). |
| table1-participants | not_reproduced | No reading matches all five electrode counts (best: minimum over days, 4 of 5; 05 has 100 against 104). At most 4 of 15 minute values are within 10% (cell 18). The partial rule needs the electrode counts to match, so the outcome is not partial. |
| fig2-highest-accuracy | reproduced | Under O5 (a) and (b), inferior temporal high gamma is the top feature at 0.695–0.73, within 62.1–75.9% (30 of 96 pipelines). Under the main reading (O5 c), middle temporal high gamma is top (0.628) (cell 20). |
| fig2-rois-three-bands | reproduced | Met in 14 of 384 readings, all with artifact rule a-i, including 8 with O5 (a) and 2 with (b). Not met under the main reading (cell 24). Fragile. |
| fig2-inferior-temporal-all-bands | reproduced | All 5 bands are significant in 134 of 384 readings, mostly with O5 (a) and (b). The main reading has 2 (cell 26). |
| fig2-beta-temporal-only | reproduced | Met in 29 of 384 readings, 9 of them with O5 (a). The main reading also has beta significant in supramarginal (cell 28). |
| fig2-single-band-rois | reproduced | Met in 4 of 384 readings, only O5 a-i with artifact rule b. No overlap with the a-i-only readings of fig2-rois-three-bands (cells 24, 30). |
| anova-roi-band-effects | reproduced | Main reading, type II on fold accuracies: ROI p = 1.7e-8, band p = 1e-5 (cell 32). |
| anova-no-interaction | reproduced | Interaction F = 0.78, p = 0.79, as the criterion specifies (type II, fold accuracies). p ≥ 0.05 in 77 of 96 fold-level readings and 96 of 96 participant-level readings (cell 34). |
| posthoc-band-averages | reproduced (provisional) | Met in 12 of 768 readings. The main reading fails because theta, not beta, is lowest (cell 36). The output doesn't say whether any of the 12 uses O5 (a) or (b) rather than the author's (c). |
| posthoc-roi-averages | reproduced (provisional) | Met in 64 of 384 readings. The main reading fails: inferior temporal differs from only 3 of the 7 other ROIs (cell 38). Same gap: no O5 breakdown. |
| fig3-three-class | partially_reproduced | All participants are above chance in 10 of 12 readings. Participant 2 is never above 70% in all bands: its lowest band is at most 0.569 (cell 40). |
| fig4-not-single-participant | reproduced | Under O13 (b), all five participants have 2 or more significant features in 192 readings. Under O13 (a) almost none are significant (cell 42). |
| fig4-missing-rois | partially_reproduced | 02 and 04 lack an ROI under every reading, but 08 (and usually 01) lacks inferior parietal too (cell 44). |
| fig4-participant2-high | partially_reproduced | Met in 0 of 96 readings; the partial condition holds in 44. Inferior temporal low and high gamma reach at most 0.800, never above 0.8 (cell 46). |
| fig5-gamma-higher-talking | reproduced | Met in 68 of 384 readings, 41 of them with O5 (a) or (b) (cell 50). |
| fig5-theta-alpha-lower-talking | reproduced | Met in 30 of 384 readings, all a-i, 22 with O5 (a) or (b) (cell 52). |
| fig5-pre-postcentral | reproduced | Met in 2 of 384 readings (a-i, O5 a-i, O6 a, O7 a). Fragile (cell 54). |
| fig5-parietal-temporal-no-gamma | partially_reproduced | Full criterion met in 0 readings. The gamma part plus theta/alpha in 2 of 3 ROIs holds in 22 readings (cell 56); no O5 breakdown. |
| fig5-middle-temporal-tv | partially_reproduced | Never 4 bands; 3 bands in 19 readings (cell 58); no O5 breakdown. |
| inferior-temporal-high-gamma-inconsistent | reproduced | Main reading: accuracy significant (p = 2.4e-5); mean difference 0.032, 95% CI −0.059 to 0.122, p = 0.48. The mean difference is significant in 0 of 384 readings (cell 60). |
| all-rois-but-inferior-parietal | reproduced | Met in 2 of 384 readings (a-i, O5 a-i, O7 b). Fragile (cell 62). |
| fig6-sign-consistency | reproduced (provisional) | 8–10 combinations in 49 of 192 readings; the main reading gives 7 (O14 a) and 2 (O14 b) (cell 64). No O5 breakdown. |
| fig6-examples | partially_reproduced | All six never share a sign; 4 or 5 do in 44 readings (cell 66). |
| fig7-non-additive | reproduced | Under additivity reading (b), at most 5 of 25 curves are additive in 36 of 48 readings, including O5 (a) and (b). Under reading (a), only 2 of 48 (cell 70). |
| fig7-participant4-low-gamma | partially_reproduced | Never the largest gain; among the top three in 5 of 96 (cell 72). |
| fig7-above-70 | partially_reproduced | All five participants exceed 70% in only 2 readings, which then fail the participant 4 part; 4 or more exceed it in 20. Never fully met (cell 74). |
| discussion-above-80 | partially_reproduced | At most 1 participant is above 80%, in 31 of 48 readings (cell 76). |
| fig7-exceeds-group | reproduced | Reading (a): 4 or more of 5 participants in 39 of 48; reading (b): more than 12 of 25 curves in 48 of 48 (cell 78). |
| fig7-best-band-varies | partially_reproduced | Never both; one of the two holds in 16 of 48 (cell 80). |

Chance level: the paper gives no number, but says beta at 56% is "barely above" chance. The notebook's chance from all of a participant's test samples, 0.520 at α = 0.05 and 0.528 at α = 0.01, fits that. The per-fold chance, 0.565 and 0.591, would put 56% below chance, so the per-fold readings look implausible (cell 22).

**B. Problems**

1. [affects a conclusion] **Analysed channels (cells 9–10).** Only electrodes good on every day are used. This cuts 04 to 58 and 08 to 68 electrodes, where Table 1 has 67 and 82. The rule is stated as an assumption, but Table 1 matches the minimum-over-days count for 4 of 5 participants, and no channel set of that size was run. This changes the ROI electrode sets, and the fragile decoding outcomes could move.
2. [affects a conclusion] **Main ROI reading is the author's own (cell 10, `roi_assignment` reading "c").** It is not one of the claims file's O5 readings. The grid also runs (a) and (b), so outcomes broken down by O5 still stand. For posthoc-band-averages, posthoc-roi-averages, fig6-sign-consistency and the partial outcomes of fig5-parietal-temporal-no-gamma, fig5-middle-temporal-tv and fig6-examples, the output doesn't show whether a qualifying reading is (a) or (b) rather than (c).
3. [affects a conclusion] **Reproductions rest on disjoint readings.** Several "reproduced" outcomes hold in 2–14 of 384 readings, and different claims need incompatible ones. fig2-rois-three-bands holds only under a-i; fig2-single-band-rois only under b-i/b-ii. fig5-pre-postcentral needs O7 (a); all-rois-but-inferior-parietal needs O7 (b). No single reading reproduces the Figure 2 or Figure 5 claims jointly, and the main reading reproduces few claims. The claims file's "under one reading" rule allows this, but these outcomes are weak.
4. [does not affect a conclusion] **`roi_assignment` reading "a".** It uses argmax over the eight ROIs with no nonzero-weight check, so an electrode with zero weight in all eight goes to precentral (I confirmed this on a synthetic input). The only all-zero rows in the Figshare matrices are participant 01's rows 94–97. These lie beyond the 94 electrodes and are truncated, so there is no effect here.
5. [does not affect a conclusion] **ANOVA type III (cell 32).** `anova_lm(typ=3)` is run with treatment coding, so the type III main effects are not valid. This only touches a variant.
6. [does not affect a conclusion] **Ranking leak in fig7 reading O15 (b) (cell 68).** ROIs are ranked by cross-validated accuracies that include the test folds. The claims file allows this, but it inflates the Figure 7 maxima. It is the only reading where any participant passes 80% (discussion-above-80), and that outcome stays partial either way.
7. [does not affect a conclusion] **O13 (a) chance (cell 42).** It tests only against the per-fold chance, not the per-participant one. fig4-not-single-participant is reproduced via O13 (b) anyway.
8. [does not affect a conclusion] **Checks that passed.** `bh_fdr` matches statsmodels BH on 200 random sets. `finite_chance` follows Combrisson and Jerbi's formula. `lda2` agrees 100% with scikit-learn LDA. Fold and buffer layouts match O7. `_runs` and `artifact_drop` behave as documented. A 10-amplitude sine gives a high-gamma envelope of 9.999. Units are consistent (the electrodes table's SD and the RMS ratio is about 0.8–1.05). The shuffled-label control drops accuracy to about 0.5.

**C. What I could not check**

- **Which ROI reading qualifies (problem 2).** A per-claim count of qualifying readings by O5 value, as cells 24–62 print for most claims, would settle it for cells 36, 38, 56, 58, 64 and 66.
- **Participant 04, day 3.** A classifier trained on the other days scores 0.460 on this day, below its chance of 0.551, against 0.71–0.82 on days 4–6 (cell 12). The 8.35 h epoch offset fits the ECoG ending at 24 h, but labels start 5.3 h after the ECoG does, so the alignment isn't confirmed. Per-day accuracy for the other participants, and day 3 of 04 run without that day's data or with a shifted offset, would show whether this is misalignment or early post-operative signal.
- **How Table 1's minutes and electrode counts were defined.** Pre-rejection minutes are well above Table 1 for 01, 02 and 04, and every artifact reading overshoots in the other direction for 01. The paper doesn't say. Per-day minutes, and the minutes for each blocklist label, would show whether some day or label subset reproduces Table 1.
- **Signal-level features.** I could not re-derive them without the data (as instructed). The envelope cross-check (cell 8) covers one channel and one block only.
- **Effect of the channel-set assumption (problem 1).** Not quantified. The main pipeline rerun with each participant's electrodes good on a given day, with bins dropped where a channel is NaN, would show it.
