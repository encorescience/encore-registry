The round-2 revision of `pressler-2025-01` is done. The entry re-ran cleanly in about 1.5 minutes, no result changed, and the entry's checks report 0 errors.

## Outcomes
No outcome changed, and none is proposed for change. The verifier agreed with all 62: 23 reproduced, 6 partially reproduced, 1 not reproduced and 32 blocked.

It accepted `fig4f-ccpa-prefers-landd` with a reservation. The conclusion and notes now say two things about it:
- **Threshold:** the outcome turns on setting one detection threshold for both groups of Figure 4 cells. The Figure 4d cells alone would give 0.25 mV, where p = 0.034 and the claim would be reproduced.
- **Criterion:** it has no partial outcome, and p = 0.053 read strictly is "not reproduced".

## Corrected
- **Figure 3C:** cell 15Aug16-F misses both values on the first pulse.
- **Figure 1F, APV:** p = 0.015 is for all sweeps; the last half gives 0.0016.
- **Sweep selection:** the statement that sweeps look already selected now covers Figures 1E and 9C only.
- **Event detection:** the text now says the detector misses events when they are frequent, so the falls in rate are probably larger than measured.
- **Figure 7C:** the like-for-like comparison of external tufted with mitral cells (p = 0.051) is now given.
- **Blocked step-firing claims (6B, 7D):** the 12.2 to 12.3 ms pulses all went to mitral cells.
- **Smaller fixes:** I also corrected the wording of findings 1 and 6, the file counts, and the summary's list of what depends on assumptions.

## Findings
- **Finding 5 is split, as the verifier proposed.** It keeps the 188 copies within files, rated `major`.
- **New finding 15, rated `critical`:** one granule cell of 06Jun16 is deposited as two, with 11 identical sweeps in two files.
- **Five more possible cases:** five other granule cells share a date and session letter with a pair but no sweep. The finding says they are not shown to be the same cells.
- **New notebook cells:** one shows finding 15 and one shows the missing stimulus and drug descriptions.

## Not done
- **Finding 15's wording is unreviewed.** The verifier gave the `critical` rating while this was still part of finding 5, and the record says so.
- **Figure 2E cell labels stay `major`.** The verifier would call this critical only if the authors confirm the label is wrong.
- **No question for a reader,** because the verifier found no misreading in the claims file.
