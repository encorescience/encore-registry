## 1. Outcomes

The claims file has 38 claims and the attempt record has 38 outcomes for the same ids: 28 reproduced, 6 partially reproduced, 1 not reproduced and 3 blocked. **I agree with all 38.** No outcome is marked `assumed: true`, so there is no such assumption to judge. Cell numbers below are those of the current notebooks.

I agree with these outcomes, but each needs its caveat read with it:

| Claim | Caveat |
|---|---|
| fig3ch-global-context | It meets the criterion. With whole blocks held out, context is not decoded before the sequence: 0 of 4 bins in either monkey (cell 29). fig4a-d-context-after-any-trial uses the same axes. |
| fig4ij-rare-xx-extra-deviation | It meets a criterion that compares means. In monkey H the rise is 0.027 (−0.063 to 0.117, p = 0.56; cell 101). |
| fig5-generalization-context | It meets the criterion under both nulls. Monkey H peaks at 0.521, and its sessions as a group do not differ from 0.5 (p = 0.24; cell 105). |
| participation-ratio | Partial with 14 of 16 values, now seed-sensitive; the third seed gives a full reproduction (cell 75). Reading (b) now uses the code's own item decoder. That fits the criterion, which defines (b) by the code, and the record discloses that the change came after round 1. |
| fig6c-deviance-not-adaptation | It meets the criterion, which fixes the 757 images. With the Methods' literal training restriction, the contrast is not significant (peak 0.585, 80 training trials; control cell 9). |
| fig3ej-global-deviance, figs4cd, figs4ef, fig4ef-context-weakened | Seed-sensitive, and marked so. |

**Claims file.** I found no misreading of the paper that changes an outcome. The amended Table S2 criterion is supported by the exact match in cell 15.

## 2. Sentences the outputs do not support

**Wrong**

1. **Attempt record, fig6d-diverse-mua notes:** "Over the five seeds, the t values of the five lowest channels range from -5.79 to -1.59 and those of the five highest from 2.93 to 7.80."
   - These are rate differences in spikes/s, not t values. `control.diverse` returns the XXXY minus XXXX difference in rates.
   - Control cell 16 shows it: channel 23 has t −5.19, outside the printed first range of −5.793 to −5.672. Its rate difference is 16.0 − 21.8 = −5.8.
   - Under the claim's seed the t values are −5.19 to −1.73 and 3.16 to 5.73. The range of t over the seeds is not printed.

**Overstated or not shown in the outputs**

2. **Main notebook Summary (cell 114):** "Where the Methods and the published code differ, the Methods give the result and the code's choice is a variant."
   - This is not true throughout. In Figure 6 the code's unrestricted training decides and the Methods' restriction is the variant (control cells 6 and 9).
   - The participation-ratio outcome comes from the code's measure (b); the Methods' measure (a) gives 0 of 16 (cell 75).
3. **Record, response on fig5-generalization-context:** "the outcome is reproduced with both kinds of shuffles under all five seeds."
   - Cell 105 prints the separate-shuffle outcome for the claim's seed only. The five-seed line is for shared shuffles.
4. **Record, participation-ratio notes:** "14, 13, 15, 14 and 15 of 16 values are within 10% with Benjamini-Hochberg and 14, 13, 16, 15 and 15 with Holm-Sidak."
   - Cell 75 prints ranges and outcomes per seed, not these counts. Only the first pair (14 and 14) and the full result under the third seed can be checked.
5. **Cell 95:** "The next cell shows that the difference is a scale factor, not another effect."
   - Cell 96 is consistent with a factor near 2, but does not prove it. The record's "looks like a constant scale factor near 2" is the right strength.
6. **Cell 92:** "The drop of fig4ef-context-weakened is itself not seen among those isolated deviants except in this case."
   - In cell 88 the other three cases move in the direction of a drop (+0.023, −0.086, −0.063) but are not significant. "Not significant" is what the output supports.
7. **Cell 46 and the figs3-last-item-incomplete-trials notes:** "this holds only for stops after items 1 and 2 in monkey A, since that window reaches the fourth item of completed trials after a stop at item 3."
   - The reason covers item 3 only. It does not explain why monkey H also fails after items 1 and 2 (0.161 against 0.169, 0.174 against 0.185; cell 45).
8. **Record, blocked claims and finding 1:** "all columns are printed" and "The columns of all tables are…"
   - Cell 6 prints the two multi-unit tables and the isolated neurons of H07. The columns of the A11 isolated-neuron table are not printed.

**Small**

9. **Cell 114:** "Three outcomes meet their criterion with little margin…" is followed by four claim names.
10. **Record, fig4ef-context-weakened deviation:** "a fifth or less of the events." Two cases are slightly over: 81 of 395 (20.5%) and 119 of 631 is under, but 81 of 395 is not (cell 88).
11. **Record, finding 3:** "spike counts in 5 ms bins that correlate." Cell 8 correlates whether a bin holds any spike, not counts.

The other "**Result:" conclusions, the README, the rest of the Summary and the remaining notes match the printed outputs. A few statements rest on sources outside the outputs, such as the data descriptor, DataCite and the Figshare file list.

**Round-1 reasons.** The record gives them in my own words, with the relevant problem text added per claim and only light cuts. Two things to know:
- The cell numbers in them refer to the round-1 notebook, not the current one.
- For problem 1, my synthetic false-positive rates (22% and 72%) were left out. This does not change the meaning.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Null in `across` | Resolved. Shared shuffles now decide. Projections correlate at 0.09 and 0.03 on average, and monkey H keeps 41 of 72 bins (cell 105). |
| 2. Participation ratio, reading (b) | Resolved. The code's decoder is used and every combination is shown (cell 75). |
| 3. Slope factor | Resolved as far as the data allow; the source of the factor is unknown. See item 5 above for wording. |
| 4. Neuron selection | Resolved. The code's windows give 68 neurons and 3 of 4 shares within tolerance (cell 19). |
| 5. Seed dependence | Resolved. Stated in the conclusions, Summary, README and record. |
| 6. Isolated deviants | Resolved, apart from the wording in item 6 above. |
| 7. Drift and block structure | Resolved as disclosure. The substantive limit remains. |
| 8. Selection and test on the same trials (fig6d) | Resolved. The split-half check is shown, and the thin support is stated. |
| 9. Table S3, first row | Resolved (cells 32–33). |
| 10. Differences from the Figure S4 legend | Resolved (cells 63 and 69). |
| 11. Training images in Figure 6 | Resolved. A variant was run and a finding added. |
| 12. Claims file | No action was needed. |

**What remains that bears on a conclusion**
- **Context decoding:** it cannot be separated from differences between single blocks, most of all before the sequence. This is stated for fig3ch-global-context. The conclusion of fig4a-d-context-after-any-trial (cell 86) does not repeat it, though the Summary and record do.
- **Monkey H:** support is weak for fig5-generalization-context and fig4ij-rare-xx-extra-deviation. This is stated.
- **fig6c-deviance-not-adaptation:** it depends on not applying the Methods' training restriction. This is stated in the conclusion and record, but the Summary sentence in item 2 says the opposite.

None of these changes an outcome. Item 1 in section 2 should be corrected before the record is final.

## 4. Critical findings

**No finding is rated `critical`.** Of the 17 findings, 3 are major, 5 are minor and 9 have no severity. None of them gives `versions` or `fixed_in`.

One rating is close to the line: **finding 3, channels that share spikes (major).**
- Cell 8 shows what it states: 9 of 16 sessions, 1 to 8 pairs each, with 22/24 at 93% (6% by chance) and 10/12 at 90% (7% by chance).
- Nothing in the files flags it, and by the finding's account the descriptor says such events were removed. That comes near the `critical` example of "a spike train that holds another unit's spikes".
- I would keep `major`. The output shows coincidence within 5 ms bins, not copied spikes. It affects at most 8 of 4,560 pairs in a session, and the cause is unknown.

I would not raise any other finding to `critical`.
