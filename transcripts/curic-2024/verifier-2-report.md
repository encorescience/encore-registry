# Verifier report, round 2: curic-2024

The claims file and the attempt record both have 53 claims: 22 reproduced, 17 partially reproduced, 9 not reproduced and 5 blocked. Without the two link claims this is 20, 17, 9 and 5 of 51, as the README and Summary say. I did not download the dataset or re-run the notebook. My small calculations use only printed values.

## 1. Outcomes and assumptions

**I agree with all 53 outcomes.** Two of them carry a condition.

### Outcomes that changed, or that I disputed in round 1

| Claim | Outcome | View |
|---|---|---|
| fig1c-qw-pcf-zero-crossing | not reproduced | **Agree; I withdraw "reproduced (marginal)".** In the paper's own bins the crossings are 5.32 and 5.75 (cell 26). The only pass, 6.10, used other bins. The regularised inverse gives 7.47 and 7.73, and the notes say so. |
| fig2b-lowdose-pcf-unchanged | not reproduced | **Agree.** Neither reading holds with the adopted estimator (cell 47). |
| fig1d-space-shuffle | reproduced | **Agree; I withdraw "partially reproduced", on the counts.** There are 1,258 against 1,205 avalanches above Smax, and their shapes differ by 0.035 log10 units (cell 41). The Source Data argument given for it is overstated (section 2, item 1). |
| fig2d-lowdose-ks-distance | reproduced | **Agree, on condition.** See below. |
| heart-rate-differs-by-dose | reproduced | **Agree, on condition.** See below. |
| fig4-ketamine-maps | partially reproduced | **Agree.** Part 3 reverses once missing data are allowed for: 0.503 against 0.507, and 0.495 against 0.503 (cell 129). |

**fig2d-lowdose-ks-distance**
- The domain 0.0005 to 1 was found by matching the paper's published distances. It matches all 41 drug recordings to five decimals, sorted within condition (cell 59). Two round bounds cannot do that by chance, so I accept it as the paper's domain.
- M5 lists only readings (a) and (b), and the criterion asks for "one reading of the common domain". Under those two the claim is at most partially reproduced.
- **Condition:** a reader should add this domain to M5, as was done for M4.
- The quiet wakefulness (QW) mean is not recovered (0.107 against 0.083 in the Source Data). It passes 0.07 ± 0.04 by only 0.003, and the notes should say so.

**heart-rate-differs-by-dose**
- All three ANOVAs pass p < 0.001, with the median and with the mean over windows (cell 173).
- The r of 0.93 is not only a difference between conditions. From the printed rates, the correlation within conditions is about 0.82 when pooled. It is only 0.21 for pentobarbital 80 mg/kg.
- **Condition:** the notes should state three things.
  - M10 says the test needs the raw signal, "not dF/F0 deconvolved in time". The estimator used is the attempt's own.
  - M10 asks for peak detection and a wavelet transform. The wavelet was not run, and this is not disclosed.
  - With M10's peak detection only one of three drugs passes, which would be not reproduced. The notes give the numbers but not this consequence.
- The ketamine low and high doses are not separated on these rates (my permutation test on the medians, p = 0.18). The notes say the result rests mainly on QW against the low dose.

### Remaining outcomes

- The other 47 are unchanged from round 1, and I still agree.
- This includes the five blocked claims. Blocking awake-like-heart-rate while testing the ANOVA is consistent, because the rate error is as large as the gaps in question.

### Assumptions

Every `assumed: true` outcome states its assumption, and each is reasonable. Three remarks:

- **The rule for partial outcomes is applied unevenly.** The fig2b note says the criterion "defines no partial result, so the claim is not reproduced". The criteria of fig3b-surgical-pcf, figs6b-awake-like-pcf and isoflurane-larger-radius-no-change define none either, yet those are partially reproduced. The fig2b outcome stands because neither reading holds, and the note should give that reason.
- **The scaling claims** use different error readings. This is now stated and tabulated (cell 106).
- **fig4-ketamine-maps** judges part 3 on counts per frame with data. The shares behind parts 1 and 2 still count missing pixels as zero. The lead of MOs is wide (0.249 against 0.171), so this is unlikely to matter.

### Where the claims file departs from the paper or needs an amendment

- The header still calls the QW scaling counts at one and two sigma an inconsistency. They are compatible (round 1, B13).
- M5 lacks the domain the paper evidently used.

## 2. Statements the outputs do not support

The conclusions and the attempt record's notes are word for word the same. The README and Summary tables match the record.

### Bearing on a conclusion

1. **Cell 42 and notes, fig1d-space-shuffle:** "The paper's own curves (Source Data, Fig1d) are as far apart" and "The offset is therefore part of what the paper calls a preserved tail."
   - Cell 41 shows the paper's curves converging at S = 5.5 (0.15) and crossing, with -0.23 to -0.48 from S = 7 up. Here the offset stays between +0.30 and +0.53 throughout.
   - The 0.38 is a mean of absolute values with changing sign. The response to my round-1 point repeats the comparison.
2. **Cell 127 and notes, fig4-isoflurane-maps:** "All isoflurane maps are more homogeneous than quiet wakefulness."
   - This holds only when maps are weighted by initiating points. Weighted by avalanches, isoflurane 2% has 0.425 against 0.422 (cell 126).
   - This is the only part that holds, so the partial outcome depends on the weighting. I said so in round 1 and the response does not address it.
3. **Cell 71 and notes, fig3b-surgical-pcf:** "One isoflurane recording (15) needed the pseudo-inverse."
   - Two did, 15 and 24 (cells 7 and 70).
   - The notes also omit that with the regularised inverse ketamine and pentobarbital are not lowered at 1.5 pixels (+0.1 and +0.2 SD). With every second pixel ketamine is not lowered either (+0.1 SD).

### Not bearing on a conclusion

4. **Deviation in cell 166, figs13b:** the paper's error bars "are about four times as wide". The response in the record repeats it. This is true for QW (0.026 against 0.007) and pentobarbital 12.5 mg/kg. For the other conditions the ratio is 2.0 to 2.8 (cell 167).
5. **Cell 83, isoflurane-larger-radius:** "the KS distances from quiet wakefulness do not change". The means go from 0.234 to 0.159, and six of seven recordings fall (cell 82). "Do not differ significantly" is supported.
6. **Record, response on fig2b:** "neither reading holds, under any estimator or bins tried". With the regularised inverse all crossings are 7.2 to 7.5, so reading (b) holds (cell 47). The notes have it right ("do not meet both").
7. **Cell 8 and README:** "The counts match the README" and "The recordings per condition match the README". The README printed in cell 10 gives no counts per condition, only the four awake-like flags.
8. **Cell 95, fig3d:** "recording by recording". The comparison sorts values within each condition (cell 59).
9. **Cell 153, figs10:**
   - "The densities agree" holds for QW only. Drug conditions deviate by up to 0.69 log10 units (cell 152).
   - The fit "ends at S = 0.94, just above a small bump". In the figure it ends just below the bump.
10. **Cell 162, figs12e:**
    - "The rises and the trace above 1 SD do not agree" is true of the second reading only. On concatenated durations the trace above 1 SD agrees (0.043 against 0.374, cell 161).
    - The KS distance of 0.26 between the scaled durations bears directly on the claim and is not mentioned.
11. **Cell 0:** the Source Data "never decides an outcome by itself". The KS domain taken from it moves fig2d from partially reproduced to reproduced. The disclosure that follows is adequate, but the sentence is too strong.
12. **README:** "about 49 minutes". Cell 177 prints 50.

### Round-1 reasons

The record gives all 53 of my reasons in my own words. The additions are 'Given as "reproduced (marginal)"' or "(fragile)" for two claims, and "Same." written out for two others. All are faithful.

## 3. Round-1 points

**Resolved:**
- **B1:** the limits of S7 are stated for each claim.
- **B3:** the dependence on the event definition is stated.
- **B4 and C1:** missing pixels are handled, and an outcome changed.
- **B5:** a table of all sixteen readings was added.
- **B7 and C4:** unrounded values are printed.
- **B8, B9 and B10:** all three are stated.
- **B12 and C5:** the heartbeat statement was wrong and is corrected.
- **C2, C3 and C6:** the outputs were added.

**Partly resolved:**
- **B2:** the bins are settled. The paper's estimator is still unknown, and no variant gives its curve. This is reported.
- **B6:** the mismatch with the authors' avalanche list is reported and unexplained.
- **B11:** the mean without recording 15 was added, but recording 24 was overlooked.
- **B13:** put to a reader. The claims file header is unchanged.

**What remains that bears on a conclusion:**
1. M5 needs a reader's amendment for fig2d. Without it the criterion gives partially reproduced.
2. The heart-rate notes should state the departure from M10 and the missing wavelet run.
3. The fig4-isoflurane notes should state the dependence on the weighting.
4. The Source Data argument for fig1d-space-shuffle should be corrected.
5. The fig3b notes should correct the count of pseudo-inverses and state the dependence on the estimator.

None of these changes an outcome I agree with, provided item 1 is accepted by a reader.

## 4. Critical findings

**No finding is rated `critical`, and I would not rate any of them so.**

- The outputs show no recording deposited twice. The highest correlation between mean traces is 0.51, and no two lists of segment lengths are equal (cell 7).
- They show no sign of mislabelled data. The awake-like flags and segment lengths agree with the companion record (cell 20).
- The pairing of the pentobarbital 80 mg/kg recordings has weak support (Spearman 0.20 over four recordings). That is a limit of the check and not evidence of an error.

The ratings of the five data findings are right:

| No. | Finding | Rating | Shown in |
|---|---|---|---|
| 1 | Three ketamine recordings missing | major | cell 16 |
| 2 | Only deconvolved traces deposited | major | cell 10 shows the file list and README. The absence of the double-length recordings is supported by cell 176. |
| 3 | Deconvolution, unit and segment times undocumented | minor | cell 10 |
| 4 | NaN and constant pixels | minor | cell 12. It is evident from the values, although it does change which condition has the highest Gini coefficient. |
| 5 | No atlas position | minor | cell 14 |
