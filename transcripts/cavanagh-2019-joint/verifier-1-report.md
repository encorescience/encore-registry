**Verifier report, round 1: Cavanagh et al. 2019, ds005114 1.0.0**

The claims file has 33 claims; the notebook treats 25 as tested and 8 as blocked. I ran the helper functions on synthetic inputs. From the archive I used the file list, the text of the `.m` scripts and READMEs, and the headers of three `.mat` files. I did not download the dataset or re-run the notebook.

The criteria don't say how to combine seeds. Where seeds or O1 readings (blink components) disagree, I used the outcome that holds in most of the 10 runs (2 readings × 5 seeds).

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-sample-and-attrition | reproduced | All six counts are exact, and so are the numbers of women (cell 17). |
| table1-groups-differ-premorbid-iq | reproduced | Means 105.38 and 94.51, p = 0.0007 (cell 19). |
| table1-neuropsychology | reproduced | All means match. The five scores are lower in mTBI (p from 0.0001 to 0.029), and age has p = 0.79 (cell 21). |
| table2-injury-characteristics | reproduced | All seven values are in tolerance (cell 23). Loss of memory is 29 against 27. Motor vehicle is 48.1% and depends on a text match (B12). |
| fig1-more-symptoms-in-mtbi | reproduced | Group F is 10.15, 13.06 and 15.21, identical to Table 3, with mTBI higher on all three (cell 25). |
| table3-only-nsi-converges | reproduced | Interaction p is 0.009 for NSI, 0.63 for FrSBe and 0.78 for BDI. The NSI gap falls from 19.0 to 11.6. With session continuous, NSI has p = 0.059 (cell 27). |
| rivermead-no-change | reproduced | ANOVA p = 0.885. The slope variant gives the paper's t = 0.41, p = 0.69 (cell 29). |
| table3-questionnaire-reliability | reproduced | All seven values are in tolerance under both readings (cell 31). |
| nsi-dimensions-correlated | reproduced | All four readings fall within 0.702 to 0.924 (cell 33). |
| fig3b-slower-rt-in-mtbi | not_reproduced | mTBI is slower (655 against 596 ms), but p = 0.097, and 0.08 to 0.11 in the variants (cell 37). |
| fig3a-accuracy-not-different | not_reproduced | Accuracy differs: F = 6.87, p = 0.011 (cell 39). This and the previous row fit Table 3 with its RT and accuracy rows exchanged (cell 44). |
| table3-no-control-specific-deficit | reproduced, fragile | The main p values are 0.89, 0.20, 0.069 and 0.13. The accuracy group effect becomes p = 0.033 with the task program's bX codes and 0.043 with recordings of 100 cues or more (cell 41). |
| table3-task-reliability-range | not_reproduced | 3 of 8 values are in tolerance under (a) and 4 under (b); five are needed. With the rows exchanged it is 6 of 8 (cell 43). |
| fig4ac-theta-power-cue-effect | reproduced | The cluster holds in 18 of 20 runs, and the peak lies in 4 to 8 Hz in all 20. Seed +4000 fails at forming p < .05 (p = 0.064 and 0.066) (cell 50). |
| fig4eg-theta-synchrony-cue-effect | not_reproduced | No significant cluster covers the window in any run. The window mean is about -0.005 (p = 0.42 to 0.48), and the peak is never in 4 to 8 Hz (cell 52). |
| fig4d-theta-power-no-group-effect | reproduced | The smallest p over readings and seeds is 0.114 (cell 56). |
| fig4h-bilateral-synchrony-no-group-effect | reproduced | The smallest p is 0.055 (cell 58). |
| table3-left-synchrony-group-by-session | not_reproduced | Interaction p is 0.19 or more and group p is 0.22 or more in every run (cell 60). |
| table3-right-synchrony-no-group-effect | reproduced | The smallest p is 0.089 (cell 62). |
| table3-eeg-reliability | partially_reproduced, weak | All ISPC values are below 0.5. They are below the same group's power value in 6 of 10 runs. Power is far off: 0.10 in mTBI against 0.85 (cell 64). |
| fig5-synchrony-predicts-recovery | not_reproduced | mTBI r runs from -0.20 to +0.10, with p of 0.28 or more (cell 66). |
| suppfig7-recovery-by-hemisphere | not_reproduced | Both correlations are negative, with left stronger, in 2 of 10 runs (cell 68). Those two include the claim's seed under (b), so that run alone would say reproduced. |
| suppfig6-f5-misses-peak-session3 | reproduced | F5 is the peak in 0 of 20 cases (cell 70). The test is weak (B10). |
| suppfig11-no-posterior-difference | reproduced, low confidence | FCz-C5/C6 is null in all 10 runs. CPz-P5/P6 fails at the claim's seed (p = 0.006 to 0.040) but not at the other four. I relied on the sites in the authors' revision script, CP3/CP4, which are null in 9 of 10 (cell 72). On a literal reading at the claim's seed, this is blocked (methods_underspecified). |
| suppfig8-no-subject-specific-abnormalities | reproduced, last step only | p = 0.875, 0.590, 0.073 and 0.438, from the authors' deposited cluster counts (cell 74). |
| suppfig8-no-fa-group-difference | blocked: data_missing | There are no FA maps. The region half agrees: 2 of 48 regions, binomial p = 0.70 (cell 76). |
| fig6ab-one-component-separates-groups | blocked: data_missing | No participant FA, loadings or component time courses are deposited. |
| fig6b-left-synchrony-lower-in-mtbi | blocked: data_missing | The IC #4 time course and right-side ISPC are absent. Unweighted deposited left ISPC is lower in mTBI (p = 0.040, cell 48). |
| topf-does-not-explain-synchrony | blocked: data_missing | One testable part contradicts the paper (B4). |
| fig6c-fa-correlates-with-left-synchrony | blocked: data_missing | Needs each participant's FA. |
| fig6c-weaker-correlation-in-mtbi | blocked: data_missing | Same. |
| fig6d-fewer-voxels-in-mtbi | blocked: data_missing | The deposited maps meet the criterion under O6 (b) only (B3). |
| fig6e-lower-fa-in-mtbi | blocked: data_missing | Needs each participant's FA. |

**Archive check for the blocked claims**
- The snapshot has 1865 files. No image is in a participant folder, and the README says the MRI "will be uploaded later".
- The notebook never mentions `code/MEGA_FA_SYNCH_corr.mat` (12.6 MB). Its header shows one cell per group; the first cell's size fits two whole-brain maps. These look like group-level maps, not participant FA, so the blocks stand.

## B. Problems

1. **[affects a conclusion] The EEG pipeline matches the authors' output poorly (cell 48).**
   - Session 1 left ISPC correlates at only r = 0.36 to 0.45 with the deposited values. The median time-course r is 0.25 to 0.29, against 0.62 between two of the notebook's own random draws.
   - The random choice of A trials therefore does not explain the gap.
   - The deposited values show a group difference (p = 0.040) and r = -0.29 with recovery in mTBI.
   - The failures of the left-synchrony, fig4eg, fig5 and suppfig7 claims may partly reflect preprocessing, and should be worded that way.

2. **[affects a conclusion] Reading (b) is adopted where the O1 readings disagree (cell 45).**
   - This decides suppfig7 and table3-eeg-reliability at the claim's seed.
   - The reason given is true: `APPLE_DPX.m` removes the template components for its check figure. But the outcomes also flip between seeds, so one reading at one seed should not settle them.

3. **[affects a conclusion] Deposited derived results are treated inconsistently (cells 74 and 76).**
   - The cluster claim is "tested" from the authors' counts, while fig6d is "blocked" although the deposited IC #4 maps give its voxel counts.
   - Those counts fall with threshold, mTBI is below controls from |z| of 3 up, and the ratio goes from 1.02 to 0.85.
   - There is a defensible difference: the cluster file has participant-level values, while fig6d only re-reads a group result. The notebook should say so, and should say that the cluster claim was checked only at its last step.
   - Both maps peak at 13.42. That is the largest z possible along a dimension of 182 voxels, (n-1)/√n, so these are the column-wise z-scores of O6 (b). High-threshold counts partly reflect mask geometry, which the notebook does not mention.

4. **[affects a conclusion] TOPF and FrSBe change (cells 76 and 77).**
   - In the mTBI patients of the joint ICA, r = -0.49, p = 0.009, n = 27. Among all mTBI patients, p = 0.33.
   - The criterion says not reproduced when any test has p < 0.05, so the choice of sample could decide the claim without any FA data.
   - The paper's sentence sits in the joint ICA section, which favors the 61-participant sample. This needs more weight than "decides no outcome".

5. **[affects a conclusion] Extreme power values remain in the data (cells 50 and 64).**
   - Participant 3026 has -26.4 dB at session 2, and three recordings exceed 10 dB.
   - Without 3026, mTBI power reliability rises from about 0.10 to 0.42 to 0.46, still far from 0.85.
   - The group models for power (fig4d) were not rerun without these recordings. Extra noise makes a null result easier to obtain.

6. **[affects a conclusion] Recordings the authors marked "BAD" cannot be excluded.**
   - `STEP2_DPX_PostProc.m` skips sessions marked BAD in `QUALITY_CHECK.xlsx`, which is not deposited.
   - The notebook says the file is missing, but only as the blink list, not as an exclusion list.
   - Session 1 has 68 participants, as in the paper. Sessions 2 and 3 cannot be confirmed.

7. **[affects a conclusion] The code slip on bX probes (cells 11, 12 and 41).**
   - Code 62 is scored as bX and 63 as bY, the reverse of the task program. I confirmed the slip in STEP2 and `BEH_DPX.m`.
   - Using the scripts' codes as the main analysis follows the claims file. But the "no control-specific deficit" result depends on the slip, and the conclusion should say so.

8. **[does not affect a conclusion] Trigger timing (cell 47).** The check did not establish the clock for 23 of 181 recordings, including all sessions of 3010, 3031 and 3032. No analysis without them is shown.

9. **[does not affect a conclusion] `s6b_DPX_Synch4Stats.m` stacks F5 with AF8, not F6, in its mixed-model file.** Neither the notebook nor the claims file mentions this. The paper's text says F6, so the notebook's choice is right. It may bear on Table 3's bilateral and right rows.

10. **[does not affect a conclusion] suppfig6 is close to unfalsifiable as specified (cell 70).** The peak is usually FC1, next to the seed FCz. F5 also misses the peak in sessions 1 and 2, so nothing is specific to session 3.

11. **[does not affect a conclusion] Cell 4 says the probe shares are those of the Methods.** They are bX 10.3% and bY 8.3%, against 12.5% and 5%. The slip in B7 explains this, but the sentence is wrong.

12. **[does not affect a conclusion] The motor vehicle category is the author's own text match (cell 23).** Two of the three groupings shown are in tolerance (48.1% and 55.8%); car accidents alone (38.5%) are not.

13. **[does not affect a conclusion] The claims file's header is out of date.** It says `BEH_DPX` and `Run_Thresh_2D` are not available, but the snapshot has both. I found no place where the claims file misreads the paper.

**Helper checks that passed**
- `mixed`: 4% false positives for both terms on 120 null datasets.
- `reliability`: alpha matches the textbook formula.
- `trials` and `behavior`: correct on a hand-made event list.
- `kernels`: peaks at the right frequency.
- `interpolation` and `_laplacian`: recover known spherical functions.
- `bad_epochs`: in noisy data, misses a single-channel artifact of 5 to 20 times the noise. The rule is the authors' own, but it could let outliers like those in B5 through.

There is no training and test split, so leakage does not arise. No claim involves a selection with a stated chance level.

## C. What I could not check

- **Cause of the mismatch in B1.** Needed: agreement with the deposited ISPC by processing step, for example without ICA removal, or with epochs convolved end to end as in STEP2.
- **Effect of outliers on fig4d.** Needed: the group models without the recordings beyond 10 dB.
- **Effect of uncertain trigger timing.** Needed: the synchrony results without the 23 recordings.
- **Channel order of `BV_Chanlocs_60.mat`.** The code assumes it equals `ORDER[KEEP]`. The scripts' indices for FCz, F5, F6, CP3 and CP4 agree with that; printing the labels would settle it.
- **That the deposited synchrony is F5.** `s8` saves the first site of `Space_ROI`, which is set outside the script. Quoting the line that sets it would settle this.
- **ICA shortcut.** The claimed agreement of 0.995 or more with a fuller fit is "not shown here"; the three comparisons should be printed.
- **The supplement.** The posterior sites, the participant flow and the TOPF plots were not available.
