**Materials used.** I read the re-executed notebook, helper module, README, claims file, attempt record, my round-1 report and the paper text. I re-ran nothing and opened no data. `docs/protocol.md` and `questions/gillespie-2024.yaml` are not in the directory. Cell numbers are 0-based in the current notebook. The cell numbers inside my quoted round-1 reasons refer to the old numbering (old cell 15 is now 28), and the record does not say so.

## 1. Outcomes and assumptions

The record holds 36 outcomes: 20 reproduced, 9 partially reproduced, 1 not reproduced and 6 blocked. **I agree with all 36.** The six blocked claims are correctly `too_large`.

**Outcomes marked `assumed: true` (12).** Each assumption is stated in the notebook and the record.

| Assumption | Outcomes | Judgement |
|---|---|---|
| SWR immobility rule uses speed smoothed by 0.1 s | fig2s1c-control, fig2s1e, fig2d, fig3bc | Reasonable. Raw speed gives 0.48–0.60 of the paper's control counts (cell 34), and 0.25 s gives the same outcomes. |
| Trial speed smoothed by 0.1 s | fig3a-control-speed, fig3a-speed-below-immobility | Reasonable. The legend says "smoothed". |
| `leaveRW` is the last release before the next port | fig2c-postreward, fig2s1f (both), fig2d, fig2e, fig2s1h | Reasonable. The first release removes the halved dwell time the paper reports (cell 79). |
| Reference (a) for suppression | fig2s1g | Acceptable, but the weakest. See below. |

**fig2s1g.** The outcome also rests on the rule that one bin plus its S.E.M. is enough.
- The choices list calls this rule "the criterion's reading, not the paper's", but the conclusion does not show how much it matters.
- In remy the mean of the curve from 0.5 to 2 s is 0.37 Hz. That is below reference (a) at 0.39 Hz and below the same trials' own rate of 0.44 Hz (cell 85).
- The conclusion should say so.

**Not marked as assumed, and I agree:**
- **fig1s1c:** starting bernard at session 20 would give reproduced, but the trial counts decide against it (cell 15).
- **fig2b-manipulation:** part 2 holds under reading (i) if delay-trial suprathreshold SWRs are also dropped. The claims file makes that a variant, and the text discloses it.

**Claims file.** My two round-1 points stand: SWR size as "the peak in sd", and the 0.9 phase rule. I found no new misreading.

## 2. Text against the printed outputs

All 30 "Result" conclusions match the record's notes word for word. The numbers I checked agree with the outputs, except as follows.

**Not supported:**
1. **README:** "Before reward, SWR rates are about twice as high on neurofeedback as on delay trials in every rat".
   - Bernard's ratio is 4.35 by medians and 3.35 by means (cell 52).
   - The other three are 1.79–2.08. "About twice" holds for the cohort, and "higher in every rat" holds.
2. **Notes of the six blocked claims:** "about 5 to 8 hours of reading at the speed this notebook reached". Cell 118 prints one figure, 4.9 hours at 340 MB/s.
3. **fig2s1c-swr-size (cell 47 and notes):** "bernard and fievel are within 10% (ratios 0.90 to 1.07)". Bernard's delay count is 2273 against 2535, a ratio of 0.897, so just outside 10% (cell 46).
4. **fig2s1a (cell 41 and notes):** the number of tetrodes "accounts for part of the rise".
   - Cell 40 shows a weaker r over epochs with 8 tetrodes used.
   - That subset also drops the earliest epochs, which alone can lower r. "May account for" is what the output supports.
5. **Finding 4 and Summary (cell 138):** "Session 12 and other rats have none". Cell 123 checks one file of one other rat, fievel 26.
6. **Cell 130:** "Every run epoch is described as pretraining". Cell 131 checks five sessions. Finding 2 words this correctly ("files checked").
7. **control-cohort-trial-counts (cell 29 and notes):** "the files mark no forage assist or no delay epochs". Cell 28 says task descriptions would hold these marks, but prints only epochs per session.

**Imprecise:**
- **fig2b-manipulation (cell 71):** "Every variant gives the same". Part 2 does fail in every row of the variant table. With the first beam release, however, control (0.499) is also below NF (0.501), which is not the main pattern (cell 70).
- **README and Summary:** "four outcomes would change" with raw speed. This is true of the claims where it was run. No raw-speed row is printed for fig2s1a, fig2s1b or fig2b-control-timecourse.
- **README:** "The files hold raw voltage and behaviour logs only". They also hold port events and position (cells 129 and 133).
- **Finding 7 and Summary:** the zero conversion is stated for the whole neurofeedback cohort. Cell 129 checks one file per rat.
- **fig2s1b choices (cell 42):** "8 are used" in the rising days. Gus sessions 6–11 use 4 and fievel session 11 uses 7 (cell 40).
- **Mixed models:** the comparison with statsmodels is not in any output. The text says so.

**My round-1 reasons.** They are in my own words. Every sentence of the recorded reasons is in my report, apart from trivial joining of the outcome label for fig2s1g and fig3bc. `agrees: true` is correct throughout.

**The author's responses.** One is inaccurate. For fig2s1g it says "The argument against reading (b) is removed". It is gone from the conclusion, but cell 84 and the record's deviations still say "Reading (b) is taken from late bins that only long trials reach".

The responses also report an error I missed. In round 1 the last-10 and last-7-day rows for gus used days that had been read only in part. The new rows are consistent with a full read, and no outcome changes.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Gus epochs, Figure 5 | Resolved as far as the files allow. The NF port is the same in all 20 epochs (cell 25). Which 14 the paper used is unknown. |
| 2. Start of the pre-reward period | Resolved. It is within 50 ms of the logged `riptime` on at least 99.4% of NF trials (cell 19). It is no longer an assumption. |
| 3. Immobility smoothing | Resolved. Variants are shown and the dependent outcomes are marked. |
| 4. `leaveRW` | Resolved. The dependent outcomes are marked. |
| 5. fig2s1g reference | Mostly resolved. The leftover sentence and the one-bin rule remain. |
| 6. Missing variants | Resolved (cells 40, 43 and 70). |
| 7. Tetrode numbers | Resolved as disclosure. The confound cannot be removed. |
| 8. Stable period fitted to counts | Resolved, with support from the public code comment (cell 15). |
| 9. SWR counts against the paper | Disclosed. The cause of the 17–30% excess in remy and gus is unknown. |
| 10. Control type 1 port | Resolved. |
| 11. Claims file wording | Said to be passed to a reader. I cannot see that file. |
| C6. Online threshold | Resolved. No log line contains "thresh" (cell 17). |
| C7. Sampling error | Resolved for two epochs only (cell 22). |

**What remains that bears on a conclusion:**
- **fig5b** depends on which 14 gus epochs the paper used. There is no bias in 39% of all choices.
- **fig2s1g** depends on reference (a) and on the one-bin rule.
- **fig2s1c-control, fig2s1e, fig2d and fig3bc** depend on speed smoothing. fig3bc is also fragile in fievel (p = 0.046).
- **The post-reward claims** depend on `leaveRW`.
- **fig2s1a in gus** is weak at a constant tetrode count (r = 0.27, p = 0.07).
- **The README sentence on "every rat"** needs correcting, as it states the main result.

## 4. Critical findings

**No finding is rated `critical`.** Of the 16 findings, five are `major` (1–5), four are `minor` (6–9), and seven concern the paper and have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. Finding 1 (slow timestamps in two epochs) comes closest, because it concerns clocks. The fault can be seen in the files by comparing sample counts with timestamps (cell 121), and the errors are 0.46% and 0.13%. `major` is fair. The log drift it also mentions is printed in cell 7, not in the cell it names.
