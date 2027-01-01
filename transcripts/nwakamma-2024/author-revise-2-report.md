The round 2 revision is finished. The verifier agreed with all 25 outcomes, so none changed and none is `proposed`. They stand at 17 reproduced, 3 partially reproduced, 5 not reproduced and 0 blocked.

The full re-run passed (699 s) and the entry check gives 0 errors. The main-reading results match the previous run, and the new numbers in the text match the outputs. Nothing is committed.

**Corrected**
- **Aperiodic claims, whole brain and frontoparietal (FP):** the interval of the exponent includes the paper's value, but that of the offset does not. The text had said both did.
- **`suppfig3-frontal-electrodes-drive`, p-value:** the parietal p with single segments is back to 0.160 in the notebook, the notes and my round 1 response.
- **`suppfig3-frontal-electrodes-drive`, participants:** only sub-041 decides the outcome. Without this control it would be reproduced (frontal p 0.025, parietal p 0.075). sub-009 decides only whether the parietal difference is significant.
- **Theta power:** the text now gives the band sums on the 0.5 Hz grid (0.929 and 0.935), the nearest to the paper's.
- **Smaller wording fixes:**
  - Reading (b) of the group peaks fails in both groups.
  - The paper's 56 mTBI participants "match" the sheet's 58 without two.
  - The README limits "every reading" to the EEG claims.

**Added**
- **Wavelet step:** the notebook now names the three further outcomes that change with it, and prints the numbers behind them.
- **Sensitivity to sub-041:** the outcomes without this participant are shown.
- **One fit per region:** this choice is now listed as a deviation on the three claims it affects.
- **Critical findings:** the verifier agreed with both ratings.
  - The duplicate-recording cell now prints the sessions of sub-027 and sub-028, and shows that the same two files are in version 1.0.0.
  - The duplicate-scores cell now prints which participants the scores belong to.
- **Versions:** all seven findings about the data now list 1.0.0 and 1.1.0, because the files they concern are the same in both.

**Not done**
- **Comparison with MATLAB or HAPPE:** neither is available here. The main finding, slower FP alpha in mTBI, therefore still depends on how the wavelet step treats the noisy recording sub-024. This is stated in the notebook, the record and the README.
- **Question for a reader:** none added, as the verifier found no misreading in the claims file.
