**Verifier report, round 2: blasing-2022-01**

**1. Outcomes**

The claims file has 16 claims. The attempt record gives 16 outcomes: 5 reproduced, 5 partially_reproduced and 6 not_reproduced. 14 of them carry `assumed: true`.

| Claim | Record | Agree? | Note |
|---|---|---|---|
| table3-morphsqi-overall-range | partially_reproduced | Yes | Cells 26 and 28. The claims file names order-2 Butterworth as the standard filter (O5), so keeping it is consistent. Under order-4 Butterworth or the FIR filter, all four values are within tolerance (cell 28), which would make the claim reproduced. The notes say so. |
| table3-morphsqi-by-phase | not_reproduced | Yes | At most 8 of 16 across the readings in cell 31, and 11 of 16 with FIR in cell 28. The criterion needs 12. |
| morphsqi-rises-with-movement | reproduced | Yes | Cell 33, and every part holds with all three filters (cell 50). |
| table3-insufficient-proportion | partially_reproduced | Yes | Cells 35 and 50. |
| p2-to-p3-quality-increase | reproduced | Yes | Cell 37. |
| table4-reference-beats | reproduced | Yes | Cell 18. |
| table4-heart-and-breathing-rate | reproduced | Yes | Cell 20, every reading. |
| table4-fp-fn-overall | partially_reproduced | Yes | Cell 39: 6 of 12, and the error order holds. |
| table4-misclassification-rates | not_reproduced | Yes | Cell 43. Polar P4 is 0.108% against 0.02%. |
| table4-ppv-fnr | partially_reproduced | Yes | Cell 45. |
| fig5-f1-insufficient-records | partially_reproduced | Yes | Cell 47. |
| table5-smith-waterman-counts | not_reproduced | Yes | Cell 55: at most 2 of 15 under any reading. |
| table5-misplaced-dominate | partially_reproduced | Yes, I withdraw my round-1 objection | The criterion gives partial when only one of its two parts holds. The concentration part holds in cell 57 (0.98 for Hexoskin, 1.00 for NeXus), and it already held in round 1. My not_reproduced in round 1 was wrong. |
| nexus-one-participant-excluded | not_reproduced | Yes | Cell 49. |
| morphsq-noise-stress-test | reproduced | Yes | Cell 59, monotonic in both records. |
| morphsq-and-sw-agree | reproduced | Yes, narrowly | Cell 61. Under the main reading Hexoskin (839) and NeXus (849) swap places, so the claim fails there. It passes under misplaced reading b of the main alignment (O8 b). That is a reading the claims file names, and it uses no variant outside the claims file. The "29 of 32" count includes 16 combinations that use the `move` variant, which the attempt itself no longer treats as the paper's method. Excluding them, 13 of 16 pass. |

Assumptions: every `assumed: true` outcome has a matching `deviations` entry, and each assumption is reasonable. Three are decisive and are stated as such:
- the order-2 filter (table3-morphsqi-overall-range);
- deletion score -1 together with the common-span cut (Table 5);
- Eq 1 reading b.

For table4-heart-and-breathing-rate the outcome does not actually depend on its assumption, because every reading passes.

**2. Statements the printed outputs do not support**

- **Cell 32 "Result", the table3-morphsqi-by-phase notes and finding 6:** "the rest values P1 and P3 are 15 to 25% below the paper's for every device" (finding 6: "rest values 15 to 25% below Table 3"). Cell 28 shows Hexoskin at 0.90 and 0.89, so 10 to 11% below. The correct range is 10 to 22%. I made the same error in round 1.
- **Cell 30 "Result" and the overall-range notes:** "with the four phases as Overall, three are (Faros 0.0207, NeXus 0.0352, SOMNOtouch 0.0264) and Hexoskin is 0.0538." Three within tolerance happens only with per-half-cycle weights (cell 26, row 17, where Hexoskin is 0.0539). With the main per-point weights, row 19 shows 2. The sentence mixes the two rows.
- **Cell 51 "Result":** "neither is within tolerance under any reading." Cell 49 shows raw/c P4 = 0.0302, which is within 0.028 ± 0.0028. The record's wording, "no reading puts both within tolerance", is correct.
- **Cell 56 "Result":** "fewer misplaced intervals than the paper, except NeXus misplaced (564 against 765…)". NeXus 564 is also fewer than 765, so the "except" is wrong.
- **Cell 62 Summary and finding 2:** the dataset's preprocessed SOMNOtouch channel follows "the one with the most detection errors". Cell 23 shows EKG at 8838 and EKG 1 at 8969, so EKG is second. The two are the same signal.
- **Cell 38 "Result" and the p2-to-p3-quality-increase notes:** "The same holds with the other two bandpass filters" / "with the unfiltered signal under Eq 1 reading b."
  - For the shares, this is true (cells 37 and 50).
  - For the falling mean, cell 50 does not print it for bp4 or FIR.
  - For raw under reading b, cell 37 shows `mean_falls_all` False.
- **Attempt record, table5-smith-waterman-counts notes:** the earlier NeXus figure "1500|1460|524" appears in no current output. It is supported only by my round-1 report.
- **README:**
  - "It takes about eighteen minutes": cell 63 prints 11.1 min.
  - "flat or zero stretches in every ECG channel": cell 45 checks only the four channels in use, not the other six SOMNOtouch leads.
  - The README outcome table, and the Summary in cell 62, mark only the morphSQ and Smith-Waterman claims as "(assumed)". The attempt record also sets `assumed: true` for table4-heart-and-breathing-rate, table4-fp-fn-overall, table4-misclassification-rates, table4-ppv-fnr, fig5-f1-insufficient-records and morphsq-noise-stress-test. Either the record or the README and Summary should change.
- **Cell 9, a setup note rather than a conclusion:** "the starts are 9 to 21 min apart". Cell 8 gives 5.9 to 15.1 min between consecutive starts. The point it supports, that phases do not run to the next marker, still holds.

Everything else in the "Result" cells, the Summary, the README and the record notes matches the printed outputs.

My round-1 reasons in `verifications`: they are stated faithfully and in my own words for all 16 claims. The record also notes the two outcomes where we disagreed. The paraphrase leaves out my synthetic-test numbers, which is acceptable.

**3. Round-1 points**

Resolved:
- **B1 (NeXus rate):** the files are now read at 8000 Hz. The ratio is 1.0001 in cell 14 and 0.9994 to 1.0002 in cell 53. At the header rate it is 0.9775 to 0.9797.
- **B2, in part:** the move to the peak is now a variant. Cell 53 compares raw RR intervals with the reference: 99 to 100% of pairs are within 10 ms, and at most 0.3% are over 50 ms.
- **B4 (filter):** cells 28 and 50 run the other filters.
- **B5 (beats vs intervals):** counting misplaced beats is now a variant.
- **B6 (coverage):** cell 45 checks flat and zero windows and Polar beat counts.
- **B7 and B8:** they are kept and acknowledged, which is acceptable.
- From section C: the NeXus rate, raw RR quality, the filter and coverage are all settled.

Remaining points that bear on a conclusion:
1. **Table 5 now fails on the scoring, not the data.** The RR intervals match the reference closely, yet the main reading still gives Hexoskin 419|203 and NeXus 191|94 against 85|10 and 40|5. This non-reproduction therefore rests on Eqs 2 to 4 and on the common-span cut, which are both unknown (finding 7). This affects table5-smith-waterman-counts, table5-misplaced-dominate and morphsq-and-sw-agree, whose main-reading ranking swaps by 10 errors.
2. **B3 (eplimited):** the port has still not been compared with the R package. The detector was fed only at 200 Hz; native-rate input was not tried. The MIT-BIH check (cell 41) shows it works as a detector, but the Faros, Hexoskin and SOMNOtouch excesses in Table 4 are still unexplained.
3. **The filter choice decides table3-morphsqi-overall-range** (partial with order 2, reproduced with order 4 or FIR). This is openly stated, so it is a remaining dependency, not an error.
4. **Paper material still unavailable:** Figures 1 to 5, Eqs 2 to 4, S3 and S4.

**4. Critical findings**

No finding in the attempt record is rated `critical`. One I would rate otherwise:

**Finding 9 (NeXus raw files 8192 Hz in header, recorded at 8000 Hz; rated `major`): I would rate it `critical`.**
- **Why critical:** the files for x004 to x013 declare the wrong clock. An analysis that takes the header as given gets every interval and rate about 2.3% wrong, and the signal does not line up with the other devices. Nothing in the dataset's files or documentation says so; only the paper's Discussion does. You see it only by comparing against the synchronized record. This is the "signals on different clocks" case.
- **Does the named cell show it?** Partly. Cell 14 (`finding-nexus-rate`) shows only x009: 31.18 min at the header rate against 31.91 min of reference beats (31.93 min at 8000 Hz), a ratio of 0.9793, and 167|167 insertions and deletions against 0|0.
- **The other figures are in other cells:**
  - the per-participant ratio range of 0.9775 to 0.9797 is in cell 53;
  - the totals of 1369|1293 against 147|65 are in cell 55.
  The finding should cite those cells, or cell 14 should print them.
- **Versions:** the finding names 1.0.1 and 1.0.2. Cell 3 shows the two hold identical files (same SHA-256), so the problem is present in both. No `fixed_in` is given.

The other findings (1 to 8) are rated appropriately. Finding 2 contains the "most errors" mistake noted in section 2.

**Claims file:** I found no place where it misreads the paper.
