**Verifier report, round 2: escalona-vargas-2015-01**

**1. Outcomes**

The claims file has 11 claims and the attempt record has 11 outcomes. I agree with all 11.

| Claim | Outcome | Agree | Assumption |
|---|---|---|---|
| cohort | reproduced | yes (cell 26: 25 subjects, 37w0d–40w3d, 16 at ≤3 days, 15 at <3 days) | none flagged; none needed |
| example-subject-202 | reproduced | yes (cell 29: primary 1.09–15.0 s, 11.16–23.77 cm, share 0.52; 20 of 384 match) | stated and reasonable. The 16 envelope matches rest on 2 to 7 segments, so the primary combination is the substantive match. |
| fig4a-speed-range | reproduced | yes (cell 33: 8 of 384, all envelope detection without the bootstrap) | stated. It rests on the 1.5 envelope factor this attempt chose, and the notes call it weak evidence. |
| fig4b-median-speeds | partially_reproduced | yes under the claim's seed (cell 37: best 5 of 6) | stated. It is seed-sensitive: all six match under seed+4000 (cell 63). |
| fig4b-no-difference-within-orientation | reproduced | yes (cell 41: \|z\| ≤ 1.65 against 3.36) | judging it on the primary combination is stated and reasonable |
| fig4b-crossed-differ | reproduced | yes (cell 45: 56 of 384, 26 by Tukey-Kramer) | stated. All 56 are without the bootstrap filter and 46 use left-right (b). With +y down, 26 match (cell 66). |
| fig5-more-active-q3q4 | reproduced | yes as the criterion is written (cell 48: 8 of 8) | stated but weak. With +y down it holds in 0 of 8 (cell 66). The narrow-end-down orientation is inferred from the array's shape, and nothing in the dataset documents it. |
| fig6a-more-delay-q3q4 | reproduced | yes (cell 51: 84 of 192) | stated. With +y down only 6 of 192 match. |
| fig6b-delay-count-test | reproduced | yes, narrowly (cell 54: 1 of 192, protected LSD) | stated. Under Tukey-Kramer, the reading that matches "Tukey's", the best is 2 of 4, which would be partially reproduced. With +y down, 0 match. |
| multidirectional-propagation | reproduced | yes (cell 57: 192 of 192, minimum 10) | flagged as assumed, but the outcome does not depend on any assumption |
| high-speed-outliers | not_reproduced | yes under the claim's seed (cell 60: 0 of 384) | stated. It matches under all four other seeds (cell 63), so the outcome rests on one bootstrap draw. |

**2. Text against the outputs**

The numbers do not support these sentences:

- **Attempt record, high-speed-outliers notes:** "the one with a top speed in 36 to 44 cm/s (Hilbert-wavelet detection … reading b, 36.3 cm/s)". Cell 60 lists a second pipeline with a top speed in that window: env/median/cog-sq/extended30, reading (a), 38.37 cm/s. Cell 61 words this correctly ("the only one … under reading (b)"), but the record drops the qualifier.
- **Cell 23, and the attempt record's fig5 notes and verification response:** "7.2% of sensors have SNR over 8.3 and every window marked" / "every window of the 7.2% of sensors whose SNR exceeds 8.3". Cell 22 prints 0.075 for SNR over 8.3. The 0.072 is the share with T×SNR below 1, which happens at an SNR of about 8.4.
- **Cell 72 (Summary):** "with Table 1's days to delivery and dilation in the headers". Cell 5 compares only minutes and days to delivery. Dilation is printed in cell 3 but never compared with Table 1.
- **README, crossed-differ row:** "Reproduced (left-right reading b)". Cell 45 has 10 of the 56 matches under reading (a). The notebook's "mostly left-right reading b" is accurate.
- **Attempt record, fig6a notes:** "38 of the 84 use the filter (for example envelope detection, range split, 3D CoG, 15 s lag, no filter, …)". The example given is a match without the filter. This is ambiguous wording, not a wrong number.
- **Attempt record, notes for fig4a ("give the same 8") and fig6b ("the same one matches"):** cell 67 prints only counts, so "the same" combinations is not shown.

Everything else in the conclusion cells (31, 35, 39, 43, 46, 49, 52, 55, 58, 61), cells 64, 68 and 71, the Summary, the README and the record's notes matches the printed outputs.

The verification `reason` fields restate my round-1 reasons faithfully, some verbatim and some condensed. One gap: problem 1's point that ref 26's threshold is fitted on y(k) summed over sensors appears only in the response, not in a reason.

**3. Round-1 points**

Resolved:
- **Problem 1:** the SNR distribution and ref 26's summed detection are now shown (cell 22), and the per-sensor use is stated as an assumption.
- **Problem 3:** the bootstrap now runs on all 48 pipelines (cell 24).
- **Problem 4:** LSD now requires a significant Kruskal-Wallis test (cell 54).
- **Problem 5:** the keep-bad variant now runs on all pipelines (cell 67).
- **Problem 6:** the 15 s lag limit is stated in the notes.
- **Problem 7:** every claim is now checked under five seeds (cell 63).
- **Not-checked items** on SNR, summed detection, the bootstrap on all pipelines and the per-combination listings are all done.

Remaining points that bear on a conclusion:
- **Orientation (problem 2):** handled by running +y down as a variant, but not resolvable from the data. fig5 (0 of 8 with +y down) and fig6b (0 of 192) hold only under the attempt's inference that the narrow end is down, and fig6a drops from 84 to 6 matches. The figures were inspected outside the notebook, so no output shows them.
- **Seed dependence:** the high-speed-outliers and fig4b-median-speeds outcomes depend on which bootstrap seed counts. high-speed-outliers matches under 4 of 5 seeds. The outcome rests on the rule that the claim's seed decides, which the record attributes to the protocol; I could not check that.
- **fig6b:** rests on one combination and on post hoc reading (b) only.
- **Still unchecked:** the ref 27 surrogate rule and MATLAB `multcompare` tie handling.
- **Text errors:** the high-speed-outliers note and the 7.2% figure listed in section 2.

**4. Critical findings**

No finding in the attempt record's `findings` is rated `critical`. Findings 1 and 2 are `major`, findings 3 and 4 are `minor`, and finding 5 (`methods_unavailable`) has no severity.

Outside the request, on finding 1 (artefact channels, rated `major`): the problem is evident from the values (cell 18: SD up to 15,910 times the median channel SD) and easy to work around. Keeping the channels changes no outcome (cell 67). By the stated definitions I would rate it `minor`.
