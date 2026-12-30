**Checker result:** `claims/fuentes-guerra-2026.yaml: 12 claims, 12 quotes, 9 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). I checked it against the full text, the scripts deposited on OSF and the supplementary figure, and opened no behavioural or EEG data. All the paper's main findings have a claim, and every claim comes from this paper. Statements, quotes, sources, statistics, expected values and tolerances needed no correction, so all changes are to criteria.

**Changes, by claim**
- **`accuracy-bayes-factor`**:
  - Noted that the reported BF10 of 0.28 does not follow from the paper's own χ² of 2.12 and about 14,000 trials, which give about 0.024.
  - Added the reported BIC as a check, and the missing "not reproduced" outcome.
  - Marked the 1/3 and 1/10 bounds as conventions, not the paper's.
- **`table1-hddm-model-selection`**: DICs within tolerance but in the wrong order had no outcome. They now count as not reproduced.
- **`fig2ef-drift-rate`**: noted that the paper gives 0.315 and 0.313 for what reads as one effect, without explaining the difference.
- **`fig3a-animacy-decoding`**:
  - Catch trials are now supported by the paper as well as the code: 572 trials were kept, but only 560 were regular.
  - Added the trial rejection done before the ICA.
- **`fig3b-searchlight-posterior`**:
  - The two tests of "predominantly posterior" are now marked as the file's own choices, not the paper's.
  - Added the 100 ms smoothing.
  - Noted that the participant script does not save the measure the group script reads.
- **`fig4b-early-congruency-erp`**:
  - Added that the ICA components come from the cue-locked data.
  - The smoothing width is now open, with two readings, because the smoothing function was not deposited.

**What remains open**
- **Bayes factor:** how the authors obtained 0.28. No code for it is deposited.
- **Model choice:** the paper picks the model with the highest DIC, while its script picks the lowest, which is model 3 in Table 1.
- **EEG claims:** ICA components and rejected trials were chosen by eye and are not listed, so exact cluster bounds may not be recoverable.
- **Searchlight:** the paper gives no test for the posterior contribution, and two different map windows (128 to 520 ms and 128 to 504 ms).
- **Decoding by cue side:** the cluster test window is not stated. The file's 0 to 1000 ms is read from the supplementary figure's axis.

Nothing was committed or pushed.
