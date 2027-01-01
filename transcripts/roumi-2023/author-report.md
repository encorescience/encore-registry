The attempt on roumi-2023 is finished: of 54 claims, 25 reproduced, 4 partially reproduced, 5 did not reproduce and 20 are blocked. The locked notebook ran clean, `check` gives 0 errors and the handover is written to `executed/roumi-2023/handover`. I did not verify my own work, commit or push.

## 1. Outcomes

`*` means the outcome changes with the seed. "(a)" means it rests on a recorded assumption.

| Outcome | Claims |
|---|---|
| **Reproduced (25)** | fig6a-gfp-habituation, fig6a-gfp-standard-no-effect, fig6a-gfp-deviant, fig6b-regression-habituation, fig6b-regression-standard\*, fig6b-regression-deviant\*, fig6b-opposite-sign-deviants\*, fig6s1-gfp-deviant-minus-standard, fig6s1-regression-deviant-minus-standard, fig6s2-complexity-controlled-standard\*, fig6s2-complexity-controlled-deviant\*, fig6s4-transition-regressor-latencies\*, fig7a-decoding-by-sequence\*, fig7a-early-peak-simple-sequences\*, fig7a-decoding-correlates-with-complexity, fig7b-habituation-projection, fig8a-alternate-two-peaks, fig8b-gat-by-sequence\*, behav-detection-above-chance (a), fig2a-dprime-complexity (a), fig2a-rt-complexity, behav-false-alarms (a), behav-surprise-and-complexity, behav-quadratic-term, fig2b-lot-best-model (a) |
| **Partially reproduced (4)** | fig6s2-complexity-controlled-habituation, fig6s3-complexity-on-residuals\*, fig7b-delay-with-complexity\*, fig8b-gat-repeat-alternate-shape\* |
| **Not reproduced (5)** | fig8a-individual-deviants, fig8a-chunk-number-violations, fig8a-pairsalt-nested-context\*, fig8a-habituation-deviant-like, fig2b-surprise-improves-fit (a) |
| **Blocked, `data_missing` (3)** | fig6b-sources-temporal-precentral (no T1 images), fig2c-bracketing-lot and behav-bracketing-surprise (no questionnaires) |
| **Blocked, `too_large` (17)** | All fMRI imaging claims: fig3a-habituation-positive-network, table1-habituation-negative-network, fig3s1-standard-trials-network, fig4-deviant-negative-network, fig4-detected-deviants, fig3a-roi-habituation-linear, fig3a-roi-habituation-quadratic, fig3a-roi-deviant-linear, roi-deviant-quadratic, roi-detected-deviants, fig3b-time-course, fig3b-ips-chunk-number, fig5a-overlap-math, fig5b-language-rois, fig5b-math-rois-habituation, fig5b-math-rois-quadratic, fig5b-math-rois-deviants |

- **Weakest "reproduced":** fig6s2-complexity-controlled-deviant holds at the claim's own seed but at only 1 of the 5 seeds.
- **Sensitive to package version:** fig6s2-complexity-controlled-standard also changes with the numpy version, through a near-tie in one participant's rejection threshold.
- **Why the fMRI claims are blocked:** I timed preprocessing at 2.8 min or more per recording on one core, which is 5.4 h in all, or 1.3 h on four cores. That is over the protocol's 60 min limit.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Wrong onsets (major):** sound onsets are wrong in all 257 ds004483 events tables. In 176 of them every onset is the same number. In the others, sounds 250 ms apart are listed about 62 ms apart. The trigger channel is intact, so I took timing from there.
- **Missing events (major):** the first run of sub-04, 05, 10, 15, 16 and 17 has no events table, and 12 other tables lack rows.
- **Missing data (major):** ds004483 has no T1 images, and neither dataset has the bracketing questionnaires.
- **Minor:** `participants.tsv` lists 14 of 19 participants. All 263 recordings carry a 0.03 Hz high-pass, while the Methods say 0.1 Hz.
- **Second dataset:** behaviour and fMRI are in OPENNEURO:ds004482 (1.0.0), which should also be listed for this paper.

**Finding about the paper:** the improvement in model fit (AIC) from adding surprise appears to come from comparing fits to 227 data cells with fits to 230. On equal cells the mean gain is 3.77, against 18.54 for the unequal comparison, and only 2 of 6 complexity metrics gain. This is why fig2b-surprise-improves-fit did not reproduce.

**Assumptions**
- A false alarm is any press that is not the first one 200 to 2500 ms after a deviant, over the 24 trials without a deviant. This matches the printed behavioural statistics to the last digit.
- For the six runs without tables, I identified the sequence by elimination. I also restored lost habituation labels.
- ICA components were selected automatically.
- The main reading applies no extra high-pass filter. A 0.1 Hz filter is reported as a variant.
- Epoch rejection lost 15.7% of sounds, against 4.6% in the paper. I did not run the variant that repairs epochs.

**Questions for the paper's authors**
1. Were the AIC models compared on the same data cells?
2. Which presses counted as false alarms?
3. Were recordings high-pass filtered before the whole-sequence projections? With a baseline just before each deviant, 15 of 20 cells are significant; with the paper's baseline, at most 3 are.
4. Which ICA components were removed, and can the cleaned epochs be shared?

**Questions for a reader:** none.

## 3. Protocol points

1. **Shared randomness:** there is no rule for random steps that several claims share (ICA, decoder folds). I used the seeds of one named claim per group and moved all random sources together.
2. **Outcome from one seed:** the claim's own seed decides, even when most seeds disagree. I followed this and flagged those claims.
3. **Version fragility:** no field exists for outcomes that change with package versions. I put this in notes.
4. **File ids in the header:** listing the `id` of every file is impractical for hundreds of files. I printed a digest of both listings.
5. **Text edits force a rerun:** any wording change invalidates the clean run. This cost a second 43 min run.
6. **Dataset names in findings:** they must be folder names (`openneuro-ds004483`), which I learned only from the check's error.
7. **60 min limit with five seeds:** this is tight for heavy preprocessing. I sped up the rejection step and ran participants in parallel.
8. **"Do not download to disk":** MNE accepts the calibration and crosstalk files only as paths, so I wrote those as temporary files.
9. **Unlisted second dataset:** it is unclear how to give `relation` for a dataset the registry does not list for the paper. I used `primary`.
10. **"Under either reading" criteria:** the protocol does not say how several open readings combine. I took the best one and printed all.
11. **Choosing a reading by matching printed statistics:** this is not addressed. I recorded it as an assumption.

## 4. Runtime and failures

- **Notebook:** 42.5 min, with a peak of about 3.7 GB per participant and three in parallel. The whole attempt took about 4 h 42 min.
- **Two clean runs:** both passed, and their outputs differ only in timings and memory.
- **Problems fixed along the way:**
  - The statsmodels mixed model was singular, so I wrote my own fit.
  - My first press scorer dropped 128 second presses.
  - The development numpy (2.5.5) differed from the locked one (2.6.0), which changed one participant's rejection and one outcome. The texts now match the locked run.
  - The record's first check gave 7 dataset-name errors.
