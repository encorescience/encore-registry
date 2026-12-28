## A. Outcomes

The claims file has 27 claims. The notebook tests 11 and treats 16 as blocked. Every tested claim uses reading C2 (all 32 laboratory 3 mice, most of which trained the models) and E1 (channel EEG2).

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-emg-recall-wt | partially_reproduced | Cell 22: wake 92.9 and NREM 86.9 recall and REM-as-NREM 53.9 are within tolerance. REM recall is 43.5 (35.3 ± 3.53) and NREM-as-REM is 10.4 (6.7 ± 0.67), both outside. The fallback pattern holds: wake has the highest recall, and 53.9% > 43.5%. |
| figs1c-emg-precision-wt | partially_reproduced | Cell 24: wake 97.7 and NREM 83.8 are within tolerance; REM is 36.6 (45.5 ± 4.55). The psg_utils order gives 49.0, and all three pass (B1). |
| fig2c-eeg-recall-wt | partially_reproduced | Cell 26: all three recalls are within tolerance (91.7, 91.7, 84.4). REM-as-wake (7.5 vs 10.3 ± 1.03) and REM-as-NREM (8.2 vs 11.9 ± 1.19) are not. |
| figs1a-eeg-precision-wt | partially_reproduced | Cell 28: wake 96.2 and NREM 92.4 are within tolerance; REM is 57.9 (80.7 ± 8.07). |
| fig2-rem-hardest-stage | reproduced | Cell 30: REM has the lowest recall and the lowest precision for both models, on EEG2, on EEG1 and in every variant. |
| tables4-eeg-state-of-the-art | reproduced (weak evidence, B2) | Cell 32: the four wake and NREM values have ratios of 0.922 to 1.000 to both models. On EEG1 the SPINDLE comparison fails (NREM recall ratio 0.891), but that channel is only a variant. |
| fig2e-emg-amplitude-misclassified-wake | partially_reproduced (the maximum without NT1 mice) | Cell 36: means are 0.658 (W-N) and 0.630 (W-R) against 1.412 (W-W). This holds in 53/53 and 52/52 recordings. |
| fig2f-delta-wake-as-nrem | partially_reproduced (maximum) | Cell 38: 0.425 against 0.326, higher in 49 of 53 recordings. |
| fig2f-delta-nrem-as-wake | partially_reproduced (maximum) | Cell 40: 0.411 against 0.454, lower in 45 of 53 recordings. |
| fig2g-theta-wake-as-rem-unchanged | partially_reproduced (maximum) | Cell 42: 0.277 against 0.266 (+4.2%). Each mean lies in the other's interval for all five seeds. |
| fig2g-theta-nrem-rem-misclassified | partially_reproduced (maximum) | Cell 44: N-R 0.295 > N-N 0.192 (52/53 recordings); R-W 0.237 < R-R 0.367 (51/51). |
| fig2b-emg-lor-wake-misclassified, fig2d-eeg-lor-misclassified | blocked: data_missing | The log-odds ratio needs NT1 counts. |
| fig3ab-misclassified-at-transitions, fig3cd-both-models-sleep-in-scored-wake | blocked: data_missing | Both criteria require NT1 mice. |
| fig3e-delta-attacks-as-nrem, fig3f-cataplexy-by-model | blocked: data_missing | There are no NT1 mice and no delta-attack or cataplexy labels. |
| fig4a-pca-separates-genotypes, fig4b-nt1-classifier-accuracy, fig4c-important-features | blocked: data_missing | Only one genotype is present. |
| fig5b-global-pipeline-drop, fig5b-single-modality-pipelines, fig5b-multichannel-pipeline, tables3-pipelines-not-different | blocked: data_missing | Same reason: no classifier can be trained. |
| fig6b-progression-cohort-g, fig6ef-artifacts-degrade, disc-held-out-accuracy | blocked: data_missing | Laboratories 6 and 7 are absent, and the repository has no trained NT1 classifier. |

**Archive check for the blocked claims.**
- I queried snapshot 1.0.1 directly. It has 403 files and 148 recordings of 92 mice, described as "healthy", from laboratories 1 to 5.
- `participants.tsv` has only an ID and a laboratory column. The score codes are Wake, NREM, REM and Artifact.
- The only other snapshot is 1.0.0. There is no derivatives, phenotype or source-data folder.
- No blocked claim can be tested in part under its criterion.

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion] Preprocessing order (`preprocess`; cells 5, 22, 24, 26, 28; claims file METHOD S).**
   - The main analysis scales, clips, then filters. That matches the order in which the Methods list the steps, and the claims file fixes it.
   - The claims file says the settings state no order. It does not say that the listed package does: `SleepStudy._load` in psg_utils 0.1.7 filters, clips, then scales. I confirmed this in the package source.
   - The published weights were therefore probably trained on input in the package's order. The main analysis feeds them differently scaled input: in my synthetic test its output had an IQR of 0.77, not 1.
   - Under the package order figs1c passes on all three values. In fig2a NREM-as-REM becomes 6.65 (paper 6.7), but REM recall still fails, so fig2a stays partial. EEG REM precision rises to 69.9 and still fails.
   - By the claims file as written, figs1c is partial. The write-up must say that this depends on the order. The claims file should be reviewed on this point.

2. **[affects a conclusion] Not a held-out test (cells 0, 9, 20).**
   - The paper's claims concern 11 held-out mice. Here all 32 laboratory 3 mice are used, and up to 23 of them trained the models.
   - The notebook states this, and C2 is the claims file's fallback. I found nothing in the archive that identifies cohort F.
   - Training mice can inflate performance. "Reproduced" for tables4 and for fig2-rem-hardest-stage is therefore not evidence of held-out performance, and tables4 is the more exposed.
   - Misses in the numeric claims cannot be attributed to the paper either, since the mice differ.

3. **[affects a conclusion] Two recordings drive the EEG REM precision (cell 28).**
   - Sub-045 runs 1 and 2 supply 18,156 of the 32,544 false REM epochs. Cell 15 shows an abnormal EEG2 channel in both.
   - Without the three poor EEG2 recordings, REM precision is 75.6 and figs1a passes on all three values.
   - Keeping them is right, because the paper describes no exclusion. The poor-recording sets were chosen after inspecting the data, so they can only be variants. The conclusion should still name this cause.
   - The same exclusion moves fig2c REM recall to 86.6, outside tolerance, so it does not improve every claim.

4. **[does not affect a conclusion] Random sets of 11 mice (`check`, cell 20).** These sets are not a reading of cohort F. The share passing (about 46% for figs1a, 12% for figs1c, under 1% for fig2a and fig2c) shows sensitivity only and must not be used as support.

5. **[does not affect a conclusion] Weak absence test for theta (cell 42).** The overlap rule ignores pairing within recordings. W-R theta is above W-W in 38 of 53 recordings, and the mouse-level direction agrees (24 of 32). With the package order the sign of the mean difference flips (-2.4%). "Little difference" is supported; "no difference" is not shown.

6. **[does not affect a conclusion] Recording "12" cannot be identified (cell 19).** The notebook says so and gives leave-one-recording-out ranges. No single omission makes fig2a, figs1c, fig2c or figs1a pass in full.

7. **[does not affect a conclusion] Archive code folder not mentioned (cell 9).**
   - The search for "cohort" covers four metadata files and not the archive's `code/` folder. I read its scripts.
   - They name a `bids_matching_table.csv` linking subjects to original directories, but it is not deposited. The authors could use it to identify cohort F.
   - The scripts keep the original channel names, which supports reading E1.

8. **[does not affect a conclusion] `relabel` edge case.** On 5,000 synthetic sequences it differed from my re-implementation of `correct_labels.py` in 68. From the code, the difference should arise only when a recording both starts and ends with an artifact. None of the 53 laboratory 3 score files does.

**Checks that passed**
- `read_edf`, `confusion` and `relative_power` gave correct results on synthetic input.
- The printed percentages match the epoch counts in cell 34.
- The `USleep` layers match the current upstream source by reading, and all loaded weights were used.
- The 0.5–4 Hz and 6–10 Hz bands, EEG2, 11-epoch windows, dropped remainders, pooled matrices and per-recording means match the paper's scripts.
- Units are volts, and the notebook's time-shift check supports alignment of signals and scores.

I found no misquoted value in the claims checked against the paper's text. The one shortcoming of the claims file is the omission in B1.

## C. What I could not check

- **Numerical equality of the rewritten network with utime 1.1.7.** TensorFlow was not installed, the utime 1.1.7 source was not available from pip, and I compared against the current upstream file. An output comparing `USleep.predict` with the original Keras model on one recording would settle it.
- **How much training mice inflate the results.** This needs the cohort F identities or the authors' matching table.
- **The package order combined with exclusion of the poor recordings, and per-recording leave-one-out under that order.** The notebook runs each only separately or under the main order. Adding these rows to `check` would show whether figs1a also passes under the package order.
- **Values read from images** (Figures 2, 4, 5, 6, S1, S2 and Tables S3, S4). The text file does not contain them, and I did not open the supplement's images. I took those numbers from the claims file.
- **The staging outputs themselves.** As instructed, I did not re-run the notebook or download the recordings.
