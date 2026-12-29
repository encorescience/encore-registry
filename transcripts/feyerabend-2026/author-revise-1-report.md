The revision after round 1 is finished. `python tools/entry.py all entries/feyerabend-2026` passed in about 20 minutes, and `check` reports 0 errors. The final run gave the same printed numbers as the run before it, apart from a timing line. The conclusions and the record now match those numbers. Nothing was committed.

## Outcomes
There are now 17 reproduced, 10 partially reproduced, 8 not reproduced and 4 blocked. The verifier has 18, 9, 8 and 4.

**Changed from partially to not reproduced, agreeing with the verifier:**
- **`sfig4c-human-accuracy`**: the claim is that there is no difference, and the test finds one.
- **`fig5c-lpfc-fsi-rheobase-bursts`**: neither reading gives the 3 cells the criterion needs.
- **`fsi-burst-latency-ahp`**: both correlations are outside tolerance, and both corrected p-values are 0.055.
- **`fig6b-exc-dendrite-length` and `fig6b-exc-dendrite-endings`**: the corrected tests fail. The notes call this weak evidence, because only 5 of the 11 V1 cells are deposited.

**Kept, with the disagreement recorded:** `etype-labels` stays partial (verifier: reproduced). The criterion's fallback, a new classification, misses the 10% tolerance for FSI (19 and 11 cells against 22 and 16).

## Added
- **Supplement definitions:** I ran Supplementary Table 2's hero sweep, time constant and fast trough beside the code's.
    - With the table's time constant, `fig4d-ap-width-mixed-model` would not be met.
    - With its hero sweep, `fig5d-burst-adaptation-correlation` and `fig5f-residual-burst-correlation` would not be reproduced.
    - All three definitions are now questions in `questions/feyerabend-2026.yaml`, and the claims file is unchanged.
- **FSI input resistance:** the failed test depends on two cells. Without them the corrected p is 0.034, against 0.060 with them.
- **Classifier:** I added the paper's named test split and a version with components fitted without the test cells. Raw features still beat UMAP on marmoset cells in both.
- **Other checks:** I repeated the area comparisons without the 7 weakly matched cells and with the holding-current limit in pA. I also searched the histology tables and reconstructions for soma depth and found none.
- **Record:** it has three new code-mismatch findings at the end, and the round-1 verification with a response for all 39 claims.

## Corrected
- **Spikes under 1 ms apart** are now removed, as in the paper's code. This changed 28 feature values in 11 files and shifted the classifier results slightly, but changed no outcome. For example, the share of spiny cells near mouse EXC went from 75.0% to 68.8%.
- **`fig3d-ppv` is still borderline:** true EXC make up 24.6% of predicted NFSI against a limit of 24.1%, and two of the four extra seeds fall within it.

## Not done, or to check
- The second discrepant FSI cell, from V1, was not traced to a cause.
- The verifier's table has no row for `sfig2-amplifier-ap-height`. I recorded "reproduced" because its totals imply it; round 2 should state it.
- The repository's own tests were not run, because `pytest` is not installed.
- `summaries/feyerabend-2026-01.md` is in the checkout and looks like it comes from an earlier attempt. I did not open it, to keep this attempt blind.
