**Verifier report, round 3: Peron et al. 2015 on CRCNS ssc-1 and ssc-2**

D and L are the detector and learning notebooks; `[n]` is the cell index. The attempt record contains one `proposed` entry, on fig6h-days-different, and I reviewed only that. `docs/protocol.md` was not among my materials. I read code and stored outputs and re-ran nothing.

| Claim id | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| fig6h-days-different | reproduced (verified outcome: not_reproduced) | **Yes, with weak support** | – | The criterion asks for one reading in which all four values are within tolerance and both fall. Fitting all imaged frames, on all neurons, does this (D[10]): touch 61% to 10%, whisking 50% to 20%. The claims file lists both choices. It holds under all five split seeds. |

## 1. Do the numbers derive from the data?

Yes.
- **Computation:** D[1] fits the model to each learning session. D[10] correlates the Rfit vectors between days and compares each later day with the 5th percentile of 25 split-half correlations of the reference day. The reference days are day 1 and f-5. This follows the paper and the criterion.
- **Consistent treatment:** the full-day fits and the half-day fits both use all frames.
- **Arithmetic:** the per-mouse values give the printed means.

| All frames, all neurons (D[10]) | Per mouse, day 1 | Mean | Per mouse, f-5 | Mean | Tolerance, day 1 / f-5 |
|---|---|---|---|---|---|
| Touch | 44, 46, 81, 73 | 61 | 40, 0, 0, 0 | 10 | 51 to 103 / up to 50 |
| Whisking | 0, 38, 69, 91 | 50 | 20, 60, 0, 0 | 20 | 17 to 103 / up to 69 |

- **Other split seeds:** touch from day 1 is 53, 55, 61 and 61%, and from f-5 it is 25, 25, 20 and 20%. Whisking is 50 to 51% and 20%.

## 2. Was the choice made to reach the result?

It was made after the main reading had failed, but it was not invented for the purpose.
- "All imaged frames of the trials" is the first reading the claims file lists under M5(c). My round-2 report had noted that L[23] showed no other frame reading.
- The main reading, frames with whisker video, is not in that list. The current "not reproduced" therefore rests on an unlisted reading. I missed this in rounds 1 and 2.
- The author states that the comparison came after the failure and reports the readings that fail.

## 3. Is the criterion applied as written?

Yes.
- "Under one reading" is met. "All neurons imaged on both days" is the first listed neuron set, and consecutive pairs is the first listed split.
- The criterion judges the mean over mice, and M8 says that values per mouse do not decide.
- I found no misreading of the paper in this claim's entry. The expected values, the 5th-percentile rule and the reference days match the paper's text and the Figure 6G and 6H legends.

## 4. Why the support is weak

- **Neuron population.** With all frames, neurons with a red nucleus give touch from day 1 of 46%, below the 51% needed (D[10]). These stand in for the L2/3 excitatory neurons that Figure 6B names. The criterion says all neurons, so this does not decide the outcome.
- **Other readings.** On all neurons, touch from day 1 is:

| Reading | Touch from day 1 | Listed in claims file? | Passes? |
|---|---|---|---|
| First 6 s of the trial | 40% | yes | no |
| Tents at quantiles | 47% | yes | no |
| Penalty per neuron | 4% | yes | no |
| Events up to 1.5 sigma | 66% | no | yes |

  The proposal's reason omits the quantile and per-neuron penalty failures. D[11] gives them.
- **"First 6 s" is not run as listed.** The code uses frames that have video and fall before 6 s. It is close to a repeat of the main reading (40% against 41%), so its failure is weak evidence against the proposal.
- **All frames includes frames without whisker data.** Outside the video, curvature is set to 0 and angle is held at its first or last value. In trials with almost no video the design rows stay at zero, which is not stated. About 2% of trials in the four learning mice have no video (main notebook [4], all their sessions), so I expect little effect.
- **Seeds.** The five seeds vary only the half-day splits and their folds. The full-day Rfit vectors use one fold seed. The lowest touch value, 53%, is close to the bound.
- **Spread between mice.** With the first seed, whisking rises rather than falls in an194181 (0 to 20%) and an194672 (38 to 60%).
- **Cause not shown.** The split-half correlations for all frames are not printed. It is therefore unclear how much of the change comes from the null and how much from the lower between-day r (early touch 0.136 against 0.168).

## 5. What must change if the outcome is applied

1. **Record, `measured`, `notebook` and `output`:** these should give 61, 10, 50 and 20 and point to D[10], tag `context-days-different-readings`.
2. **Record, deviations:**
   - The frames assumption should say all imaged frames.
   - The sentence that red-nucleus neurons give "the same outcome" would become false (46%).
   - The deposited-session result was run only with video frames, so "leads to the same outcome" would no longer be supported.
3. **Record, notes:** keep the failing readings, add the per-neuron penalty and quantile results, and say that the "first 6 s" reading also requires video.
4. **Notebooks and README:** L[24], L[28], D[0] ("No outcome is decided here"), D[11], D[15] and the README row all describe the old outcome or a pending proposal. L[28] also says red-nucleus neurons lead to the same outcomes.
5. **Keep `assumed: true`,** and state in the conclusion that the outcome depends on which frames are fitted.
