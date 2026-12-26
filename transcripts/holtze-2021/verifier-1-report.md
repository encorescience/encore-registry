## A. Outcomes

The claims file lists 25 claims: 24 tested, 1 blocked. My outcomes are 24 reproduced and 1 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| content-questionnaire | blocked (data_missing) | I queried the 1.1.3 and 1.1.0 file lists. Neither has answers or scores, and `participants.tsv` and `name_quest.mat` have no such field (cell 10). No part is testable. |
| name-noticed-by-all-but-one | reproduced | 20 of 21 have a value above zero; the exception is sub-012 (cell 17). |
| fig3a-name-p3 | reproduced | Name 4.92 against control 0.22 uV, Z = 3.68, p = 0.0001. The code's rejection rule gives the paper's Z = 3.79 (cell 23). |
| fig3a-no-p3-to-control | reproduced | Decided by the same test, as the criterion says. The control-against-zero variant gives p = 0.33 (cell 24), so no P3 is detected; this does not prove absence. |
| fig3a-p3-latency-topography | reproduced | Latency is 760 ms. The largest channel, E39, is posterior, and the mean is 4.33 uV behind Cz against 0.61 in front (cell 26). |
| fig3b-detected-names-p3-amplitude | reproduced, with a caveat | rho = 0.404 is inside 0.333 to 0.407, but only just. One-sided p = 0.035 is significant, unlike the paper's 0.0516. The code's rule gives 0.361, p = 0.054 (cell 28). |
| fig4-attended-above-control | reproduced | Z = 4.00, larger in 21 of 21 (cell 33). |
| fig4-ignored-above-control | reproduced | Z = 3.96, larger in 20 of 21 (cell 34). |
| fig4-attended-above-ignored | reproduced | Z = 1.91, p = 0.028, larger in only 13 of 21 (cell 35). |
| fig4-attended-peak | reproduced | The peak is at 158 ms, and both topography readings hold under every split (cell 37). |
| fig4-ignored-peak | reproduced, fragile | The peak is at 50 ms. Both readings hold in the main split, but reading (a) fails under one of the three channel splits (cell 38; B1). |
| fig4-control-no-profile | reproduced | Range is 0.00076 against 0.00465 and 0.00255. The maximum, 0.0033, is below both peaks (cell 40). |
| fig5-ignored-increase | reproduced | Z = 3.67, p = 0.0002, up in 19 of 21 (cell 42). |
| fig5-attended-increase | reproduced | Z = 2.73, p = 0.006, up in 14 of 21 (cell 43). |
| fig5-increase-not-different | reproduced | Z = 1.55, p = 0.122 (cell 44). |
| fig5b-most-participants-increase | reproduced | 14 and 19 of 21 are above zero; 7 and 2 are at or below it (cell 45). |
| fig6-p3-attended-change | reproduced | r = 0.465, p = 0.034, inside 0.432 to 0.528 (cell 47). |
| fig6-p3-ignored-change | reproduced | r = 0.538, p = 0.012, and larger than the attended r (cell 48). |
| fig6-changes-correlation | reproduced | r = 0.416, p = 0.061, inside 0.369 to 0.451 (cell 49). |
| fig7a-fewer-names-detected | reproduced | Medians are 40% and 30%, Z = 2.58, p = 0.005 (cell 19). I recomputed the test from the printed reports. |
| fig7b-p3-amplitude-condition | reproduced | Z = 3.34, p = 0.0004. The code's rule gives the paper's 3.27 (cell 30). |
| fig7c-p3-latency-condition | reproduced | Z = -2.68, p = 0.004, with 2 of 42 latencies at a window edge (cell 31). |
| figs2-attended-change-no-condition-effect | reproduced | Z = 0.92, p = 0.357 (cell 51). |
| figs2-ignored-change-no-condition-effect | reproduced | Z = 0.30, p = 0.768 (cell 52). |
| figs2-increase-in-both-conditions | reproduced, on reading (a) only | All four medians are above zero and look like those drawn in Figure S2. Reading (b) fails for attended, lower intelligibility: p = 0.159, up in 12 of 21 (cell 53). The criterion prefers (a). |

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion]** Cell 38, fig4-ignored-peak: the outcome depends on leaving out the two EOG channels, which the criterion does not say to do.
   - The largest channel, E02, is the last "inner" one of 20 right-hemisphere channels. With EOG included it is the middle one of 21.
   - If it is then put in the outer half, (a) fails and the claim becomes partially reproduced.
   - Excluding EOG is stated and reasonable, and all splits are shown. The conclusion should state this dependence.
   - E02 lies well to the side (y = -0.54 in `electrodes.tsv`). Four of the five largest channels are lateral to it or at the front, all on the right.
2. **[affects a conclusion]** Cell 28, fig3b: the criterion passes on rho alone, but the claim's statement says "non-significant". Under the main rule p = 0.035, so that part does not hold. The conclusion must say so.
3. **[affects a conclusion]** Cell 53, figs2-increase-in-both-conditions: the two readings disagree, and this must be reported. This cell also omits the event-shift and envelope-offset variants run for the other name-locked claims.
4. **[does not affect a conclusion]** Cell 8, the 102 ms delay: "no shift" is supported by agreement with the paper's own peak lags and P3 latency. That is circular for the three latency claims.
   - The choice was fixed beforehand by the claims file, from the code.
   - It matters to several results. With events moved by -102 ms, fig5-increase-not-different (p = 0.033) and figs2-attended (p = 0.046) flip, and fig6-attended loses significance. With +102 ms, fig6-attended and fig3b leave tolerance.
5. **[does not affect a conclusion]** Cells 12 and 13, envelopes: the deposited envelopes are not 15 Hz low-passed as the Methods say. The claims-file header repeats the Methods' description as though it fits the deposited files.
   - The criterion uses the deposited files, so outcomes stand. They support the paper's actual pipeline, not the envelope it describes.
   - "Match" is slightly strong: r = 0.972 and 0.949, with 0.15 and 0.25 of power above 50 Hz against 0.10 and 0.21. Only the first 120 s of block 1 were checked.
6. **[does not affect a conclusion]** Cell 21, rejection rule: the paper's counts (16 rejected, 15 interpolated) match the code's rule, not the Methods' rule. The main analysis follows the claims file and shows both; no outcome changes.
7. **[does not affect a conclusion]** Cell 38: the ignored function's maximum is at 400 ms (0.0068), above the 50 ms peak (0.0063). "Prominent" holds only as a local peak in the 0 to 100 ms window.
8. **[does not affect a conclusion]** Cell 6: the largest correlation between two participants' EEG excerpts is 0.60, unexplained. Distinct checksums do not rule out shared content.
9. **[does not affect a conclusion]** `signrank`: the continuity form for one-sided tests is inferred from the paper's printed Z values, not documented. Both forms are printed and no p-value crosses 0.05.
10. **[does not affect a conclusion]** Cell 15: five name or control gaps are under the 30 s the Methods state. This is a discrepancy between data and paper.

**Code checks that passed**
- On synthetic input: cross-correlation sign and scaling, filter cut-offs and zero phase, moving average, rejection counts and spline interpolation (approximate, as expected with 7 terms). `signrank` matched SciPy.
- From printed per-participant values, I recomputed Figures 7B and 7C and the correlation of changes; all agree within rounding.
- I found no hard-coded results. There is no model training, so no leakage.
- I found no misquotation of the paper in the claims file. The 6.82-point tolerance on the questionnaire mean is generous but unused.

## C. What I could not check

- **Statements about the authors' code** (rejection rule, one-sample envelope offset, `xcorr` scaling, five-block maps). The code was not in my materials. Quoting the relevant lines in the notebook would help.
- **The protocol and archive page.** `docs/` was not in the directory, so I followed your instructions and the claims file.
- **Tracking with a true 15 Hz envelope.** The audio is still in 1.1.0, so rerunning the Figure 4 and 5 tests with it would show whether the described method gives the same results.
- **The 102 ms correction, independently.** An onset response to block starts or word onsets, judged without the paper's values, would help.
- **The 0.60 correlation.** Naming the pair and repeating the check after high-pass filtering would settle it.
- **Main-text figure panels.** They are not under `paper/`, so I could not compare topographies or curves by eye. The notebook also plots no scalp maps; adding them at 50, 158 and 760 ms would help with B1.
- **Raw-data steps** (ICA back-projection, event reading). I checked these from code and printed diagnostics only, since I did not rerun the notebook.
