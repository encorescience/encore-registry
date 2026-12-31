## 1. Outcomes

I agree with all 31 outcomes: 16 reproduced, 8 partially reproduced, 4 not reproduced and 3 blocked. I counted these from the record and matched them to the claims file. The README and Summary tables match the record, and each note opens with its "**Result:" text unchanged. `docs/protocol.md` was not supplied, so I worked from your brief and the claims file.

**The three changed outcomes follow from the stated rules, and all three are fragile.**

| Claim | New outcome | Basis |
|---|---|---|
| fig3b-lateral-pfc-no-response | reproduced | Smallest p is 0.061 at threshold 95 (cell 33). Threshold 100 and readings a, b and c all give not reproduced. |
| fig4c-morphine-vs-placebo-60min | reproduced | One-tailed p = 0.047 (cell 50). Readings a, b and c agree. Thresholds 100 and 50 to 80 do not. |
| fig8c-s1-morphine-attenuation | not reproduced | p = 0.066 and 0.074 with the onset at 360 s (cell 90). Thresholds 95 and 100 and readings a, b and c would reproduce it. |

**Other agreed outcomes that are weak or close to a limit**
- table1-trial-counts is tuned to the table it tests.
- fig4c-morphine-60min-attenuation has p = 0.044.
- fig5a-morphine-maps has a different outcome in 10 of the 18 other columns of cell 118.
- fig5b-placebo-maps counts a single-pixel cluster as one of its three scans.
- figs10-hbr-s1 rests on a minimum t of -3.62 against -3.65.
- figs11-hbt-s1 is at the lower limit of partial.

**Assumptions.** All 28 tested outcomes carry `assumed: true`. The assumptions are stated and reasonable, with two reservations:
- **Threshold 95.** It beats 100 by one stimulus in 176 cells (46 against 47, cell 16). The record says so. The statement that the rule was "fixed before any response at 95 was seen" cannot be checked from the files. The round-1 results at 80 and 100 were already known.
- **Unstated assumption for S1.** `head50`, `head60` and `head70` ignore the -1 marks (`READINGS` in the helper), while `T80`, `T95` and `T1` use them. See section 3.

**Claims file.** I found no misreading of the paper that changes a criterion.

## 2. Sentences against the printed outputs

The numbers in the conclusions, Summary, README and notes match the outputs, except for the points below.

**Not supported, or overstated**
1. **Cell 119:** "The claims file's readings `a`, `b` and `c` agree with the adopted outcome on fig4c-morphine-vs-placebo-60min, and would turn fig3b-lateral-pfc-no-response to not reproduced, fig6-innocuous-no-modulation to reproduced and fig4-post-hoc-power to partially reproduced."
   - The list is incomplete. In cell 118 all three readings also change table1 (N), fig5a (P), s1-responders (N), fig8c-morphine (R) and figs11 (N).
2. **Finding 4 and cell 122:** "the one that numbers by detector and then source gives the paper's significant channels."
   - Cell 28 gives C14, C15 and C16 but not C10, so three of the four BA 10 channels. Both S1 channels match.
3. **Cell 26 and its note:** "In no other reading but (c) is a fifth channel found."
   - Reading (b) is significant in all eight channels (cell 25), as the same paragraph says. The sentence should exclude (b).
4. **Finding 14:** "Supplementary Table 1 counts fewer stimuli than Table 1 for the same scans."
   - This holds in total (184 against 218). By scan it is lower in 19 of 40, equal in 18 and higher in 3.
5. **Cell 65 and its note:** a cluster is found at 60 min "with sub-011 in place of sub-012".
   - Cell 118 prints only the outcome P for that column. No cell prints the cluster.
6. **README:** "It takes about 3 minutes."
   - Cell 2 prints 174 s for the main processing only. No total is printed.

**Relevant results missing from the notes**
- **fig4c-morphine-vs-placebo-60min:** at threshold 95 the nadir magnitude gives p = 0.055 and the nadir divisor 0.081 (cell 50). Both fail. The paper calls this comparison one of "nadir magnitudes", and the criterion lists O2 and O3.
- **figs4-hbr-ba10:** sub-017 for sub-018 gives 5 of 8, not reproduced (cell 106).
- **fig5b-placebo-maps:** leaving out paper subject 1 gives not reproduced (cell 67).
- **figs10-hbr-s1:** ordinary degrees of freedom give not reproduced (cell 109).

**My round-1 reasons.** They are given in my words, with only typographic changes and merged sentences. One paraphrase in `reviewed` is too broad: "It found no misreading of the paper in the claims file". I wrote that I found none "that changes a criterion".

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Onset at 36 s | Resolved. Corrected, with stored and dropped variants. |
| 2. Threshold not the one its rule selects | Resolved. The one-stimulus margin remains. |
| 3. Readings a, b and c | Resolved in the notes on single claims. Cell 119 is incomplete. |
| 4. Subject identity | Disclosed, and the swaps now cover S1. It cannot be settled from the files. |
| 5. S1 exclusion reading | Resolved for the grid and thresholds 60 and 70. The handling of the marks is new, see below. |
| 6. Peak-FDR form | Resolved by disclosure. |
| 7. GLM edges | Resolved as far as possible. The median edge ratios are 0.74 to 1.12 (cell 115), so my simulated inflation does not appear in the typical scan. The edge choice still changes five map or t-score outcomes, as the record says. |
| 8. Missing data | Resolved. |
| 9. Covariances in reading b | Resolved. |
| 10. Nadir divisor | Resolved. |
| 11, 12. Channel numbers, clock | Unchanged and disclosed. |

**What remains that bears on a conclusion**
1. **The S1 analysis keeps a stimulus the file marks -1, and this is not stated.**
   - It is in sub-014 (paper 6), morphine pre-scan, at 360 s. The distance from Supplementary Table 1 changes from 31 to 32 when marks are used (cell 84), so the stimulus survives at threshold 50.
   - It enters the pre-scan behind fig8c-morphine, fig9, figs10 and figs11, and the pre-scan responses in s1-responders and fig7. The effect on these outcomes is not shown.
   - Ignoring the marks fits the table slightly better, so the choice can be defended. It should be stated, and a variant with the marks used should be run.
   - The BA 10 variants at 50, 60 and 70 therefore differ from 80, 95 and 100 in two ways, not one. The text presents them as a change of threshold only.
2. **Near-tied choices decide close outcomes.** The threshold decides table1, fig3b and fig4c-morphine-vs-placebo. The S1 reading decides fig8c-morphine and fig9.
3. **The left-out subjects are inferred.** Swapping in sub-017 removes fig4c-60min, fig4a and fig4c-morphine-vs-placebo.
4. **The nadir results for fig4c-morphine-vs-placebo** should be added to its note.

## 4. Findings rated critical

No finding is rated `critical`: findings 1 to 5 are `major`, 6 to 8 are `minor`, and 9 to 15 have no severity.

I would not raise any to `critical`. The closest is finding 8, the stimulus at 36 s. Cell 12 shows it, including the same value in the SNIRF file and the events table. `minor` is right, because the irregular time is evident from the values and easy to correct, although it changes fig8c-s1-morphine-attenuation.

For the versions named, cell 3 shows that 1.0.0 and 1.0.1 differ only in `CHANGES` and `dataset_description.json`, which supports listing both. No finding gives `fixed_in`.
