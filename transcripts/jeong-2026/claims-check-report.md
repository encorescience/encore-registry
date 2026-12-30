The claims file for `jeong-2026` is ready for an attempt. I corrected ten claims and the header, and added the `checks` entry with `ready: true`.

**Checker:** `claims/jeong-2026.yaml: 43 claims, 43 quotes, 56 statistical values, 2 problems`. The two "not found" values (p = 0.008 and 0.701 in `fig6c-prediction-6s-ahead`) are not in the main text. I confirmed both in Supplementary file 1.

I checked against the paper, the supplement and the linked code at commit 2b74d2c, plus the older commits the file cites.

**Changes by claim**
- **`fig1s1-withdrawal-times-no-3s-peak`:** the criterion now names the 40 Lobsterbot recording sessions, as the code does, not "all sessions".
- **`fig1s2-behavior-changes-with-lobsterbot`:**
  - The Friedman p-values are now exact. The printed 0.017 and 0.044 match the exact test and not the approximation.
  - The printed statistics need all five rats, so leaving out the two that did not approach in Lob2 is now only a variant.
- **`fig1s2-licks-drop-and-recover`:** Dunn's correction is now over three comparisons. The printed p-values fit three and cannot come from six.
- **`glm-decoding-error`:** the two coefficients had tolerances, but the criterion never said they counted. It now requires them under the reading in cm.
- **`fig4b-e-zone-most-distinct`:** the statement and criterion now include that N-F and F-E did not differ (p = 0.353).
- **`fig6b-aw-ew-decoded`:** the statement now also names the 50% chance level. The paper prints no test against it.
- **`fig6d-type2-discriminates-aw`:** the criterion now says the code's odds-ratio formula departs from the Methods. The effect is negligible, and the Methods are followed.
- **`fig7d-event-importance-small`:** the scoring script loads a "fullshuffle" file, but the committed classifier writes a "unitshffle" one. This bears on which reading made the figure.
- **`fig7f-importance-scores-uncorrelated`:** if the two outlier readings disagree, Prism's ROUT method is now followed. The printed r and p need about 590 units, while dropping 1% leaves 626 and gives p = 0.054.
- **Header:**
  - The note on Supplementary file 1 now says the slip is in the -3 to -1 s row.
  - It also lists a new disagreement: the -1 to +1 s window has t = 8.505 in the supplement and 10.06 in the text.

**What remains open** (all recorded in the file)
- Head entry is the beam break in the Results but the first lick in the code. Both are run.
- The Methods and the code describe different clustering algorithms, so the published cluster sizes may come from the code.
- `fig1s1`, `fig2b`, `fig5s1` and `fig5s4` were judged by eye in the paper. Any thresholds are the claims file's own and marked as such, and `fig2b` may end up blocked.
- The paper names no test for `type-no-difference-distance-importance` and no method for `distance-units-modulated-in-e-zone`.
- The Lob1 drop in approaches and rise in lick latency have no post hoc test in the paper, so only the overall change is claimed.
- No figures were supplied, so values shown only in a figure were not checked.
