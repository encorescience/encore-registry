# Round-1 revision of `rossi-2020-01`

One outcome changed. The attempt now has 7 claims reproduced, 10 partially reproduced, 7 not reproduced and 0 blocked. The entry passes `check` and a clean run (1,141 s), and the conclusions match the new numbers. Nothing was committed.

## Outcomes
- **`preproc-artifact-fraction` changed from partially to not reproduced.** The verifier was right: the criterion needs the mean and the SD to match under one detection rule, and none does. It also has no partial outcome.
- **`table3-spearman-5min` stays not reproduced; the disagreement is recorded.** The verifier would give partially reproduced.
    - The order fails narrowly under the main reading: SDNN correlates 0.897 with LF and 0.876 with VLF. It holds in 24 of 54 readings.
    - I kept it because the main reading decides every claim whose readings disagree, including three the verifier also marks not reproduced. The conclusion says the outcome depends on this.

## Corrected
- **Beat times in the spectrum:** flagged beats now use their interpolated timestamps, as the paper describes. This lowers mean HF power at 5 min from 1483 to 1255 but changes no outcome.
- **`table4-5min-spectrum`:** it is still partial, but now rests on 3 of 54 readings instead of 4. All three use windows by beat time and a normalization without units.
- **Decision rule:** the notebook header now quotes the protocol's rule for readings that disagree, names the main spectrum and explains the choice of clock-aligned windows.
- **"Closest reading" line:** it now ranks by outcome first.

## Added
- **Outcomes by reading:** each section where readings differ now counts outcomes by reading choice. Where other readings do better than a "not reproduced" main reading, most sections list them.
    - **`es-change-rmssd-vs-sdnn`:** every reading that gives the paper's order computes rMSSD across the removed beats, and its bias has the wrong sign.
    - **`rmssd-70-short-small-es`:** the outcome depends on how effect size is formed. The alternative form gives 0.204 at 30 s, just over the 0.2 bound.
- **`rmssd-30s-trivial-es`:** the matching values are shown for every seed. The conclusion now says the match is marginal and may come from trying 72 readings.
- **`sdnn-no-systematic-error`:** the conclusion now calls this weak evidence of absence, because 22 participants can only reveal a correlation of about 0.57 or more.
- **Spectral claims:** these now also cover the third normalization, the second effect-size form and the variants under every detection rule. No outcome changed.
- **Reader questions:** `questions/rossi-2020.yaml` asks about the two places where the verifier says the claims file misreads the paper: how windows are placed, and the journal of reference 23.
- **Question for the paper's authors:** I added one on how effect size treats windows left without a value.

## Not done
- **Third normalization:** it is shown for the ultra-short windows but does not count towards outcomes. The claims file uses it only for band shares and LF/HF, and all three spectral claims fail under it.
- **Equations 1 and 2 and Figure 1:** they are not in the supplied text, so they remain unchecked.
- **Critical findings:** none are rated `critical`, so there is nothing of that kind for round 2 to review.
