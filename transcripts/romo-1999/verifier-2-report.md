# Verifier report, round 2: Romo et al. 1999 on CRCNS pfc-4

Cell numbers are those of the current notebook. I count 23 claims in the claims file and 23 outcomes in the record: 6 reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked (6 `dataset_missing`, 5 `methods_underspecified`, 3 `data_missing`).

I agree with 22 outcomes and disagree with one, `setb-encodes-base-not-motor`. The main corrections needed are to the shuffled time course of `fig3g` and to "two of the paper's four monkeys".

## 1. Outcomes

| Claim | Stated | Agree | Basis |
|---|---|---|---|
| fig1c-setb-performance | reproduced | yes | Cell 16: RR014 has 12 of 12 pairs within 10% under both readings. |
| fig1b-seta-performance | partially_reproduced | yes | Cell 19: 6 of 10 pairs pooled, 7 of 10 by session. The caveat about the animal is now explicit. |
| seta-motor-probability | reproduced | yes | Cell 22. |
| setb-motor-probability | reproduced | yes | Cell 23. |
| shuffle-false-positive-rate | not_reproduced | yes | Cell 30: 0 of 5 seeds within tolerance for every reading and monkey. |
| fig2-example-neurons | reproduced | yes | Cell 48: both signs for set B in every reading. The record says that these are set B neurons. |
| fig3af-both-signs-per-group | reproduced | yes | Cell 51: all six combinations in both monkeys, also with the 400-ms minimum. |
| fig3g-signal-time-course | partially_reproduced, `assumed: true` | yes | Cells 54 and 55: 250, 144 and 280 neurons. One supporting sentence is wrong (section 2, item 1). |
| firing-depends-on-time | reproduced | yes | Cell 58, reading (a). |
| setb-monotonic-fraction | blocked, methods_underspecified | yes | Cells 26 and 32: no reading or combination gives both the paper's fraction and its chance rate. |
| setb-sign, setb-smooth-shape | blocked, methods_underspecified | yes | Cells 38, 40 and 41. |
| setb-timing-groups | blocked, methods_underspecified | yes (changed from round 1) | See below. |
| setb-encodes-base-not-motor | blocked, methods_underspecified | **no: reproduced** | See below. |
| seta-monotonic-fraction, seta-sign, seta-fit-shape, seta-timing-groups | blocked, dataset_missing | yes | Cells 8 and 45. |
| setab-similar-responses | blocked, dataset_missing | yes | It needs the set A shares. |
| s2-early-like-neurons | blocked, dataset_missing | yes | See the note on the Mendeley deposit. |
| late-neurons-scale-with-delay, inferior-convexity-only, s1-no-delay-response | blocked, data_missing | yes | Cells 4 and 8. pfc-4 is prefrontal only. |

**`setb-timing-groups`: I now accept the block.**
- Cell 41 shows that the shares depend strongly on the step that is missing from the Methods.
- A minimum duration of 500 ms moves RR014 from 0.299 early and 0.357 persistent to 0.137 and 0.671.
- Chance markings are mostly early or late, and seldom persistent.
- The record states correctly that the criterion alone gives not reproduced everywhere.

**`setb-encodes-base-not-motor`: I still disagree on the evidence.**
- The criterion carries its own chance level. Both shares exceed it for RR015 and for both monkeys pooled, in every reading and seed (cell 42).
- The author agrees on the numbers and blocks only because of the protocol's dependency rule.
- The claims file does list the dependency. `docs/protocol.md` was not in my materials, so I cannot confirm the rule. If it reads as quoted, the block is procedural, and the record says so openly.
- The record also cites a second rule, that a chance rate far from the paper's blocks a claim. That rule is not applied evenly: `fig3af`, `fig3g` and `firing-depends-on-time` use the same marking and stay tested. The record gives reasons for each, but "every reading gives the same outcome" would also cover this claim.

**The assumption (`fig3g`)** is stated and reasonable. Rejecting the match under reading (a) lowers the outcome, so it does not favour the paper. No other outcome needs the flag.

**Mendeley deposit.** The DataCite record confirms PFC and S2 recordings of RR13, S2 recordings of RR11, the CC BY licence and this paper as an original publication. That supports `dataset_missing` over my round-1 `data_missing`. I did not check the 403 on the files, or what the companion paper says about the stimuli.

**Claims file.** I found no place where it misreads the paper.

## 2. Sentences the numbers do not support

**Bearing on how a conclusion is argued**

1. Record, `fig3g` deviations: "The shape holds under every reading and is absent in shuffled data."
   - This is false for two of the four populations in cell 54. Shuffled RR014 gives 8.2, 3.6 and 7.6, and shuffled set A gives 4.4, 2.0 and 5.0. Both maxima are at least twice the minimum, so chance alone meets the partial criterion there.
   - It holds for A and B pooled (54.0, 40.2, 50.4) and for RR015 (43.8, 31.6, 40.4).
   - Cell 56, "so chance does not make the shape", is supported for the pooled data only and should say so.
   - The outcome stands, because it rests on the pooled data. My round-1 "the shuffled curve is flat" had the same fault.
2. Cell 14: "The data set has two of the paper's four monkeys." The same claim is in cell 60 ("It holds two of the paper's four monkeys") and in finding 1.
   - No output shows this, and it conflicts with the author's own inference. The paper has set B from one monkey, and the author identifies that monkey as RR014.
   - RR015 has no set A run (cell 3), so nothing places it among the first three monkeys. It may not be in the paper's sample at all.
   - Suggested wording: "two monkeys, of which RR014 is probably the paper's fourth; whether RR015 is one of the four is not known".
3. README: "By their own criteria alone, 'base and not motor act' would be reproduced ... under every reading."
   - This omits the qualifier "with the claim's seed", which cell 60 and the record include. RR014 fails at seed +1000 in the main reading (cell 42).
   - For reading 4b, RR014 passes 4 of 5 seeds, and cell 42 does not print which one fails. "Under every reading and monkey" with the claim's seed is therefore not shown for that row.

**Minor**

4. README: "the analysis, about seven minutes". Cell 61 prints 4.8 min.
5. README: "under every reading the claims file names, marks far more shuffled neurons". For RR014 with the t test on residuals it is 0.071 against 0.04 (cell 30). That is outside the tolerance, but not "far more". The "0.146 to 0.398" in the README and cell 60 is the main reading only; the readings span 0.071 to 0.413.
6. README: "RR014 within 2.5 points for all 12 pairs". This is true with trials pooled. The mean over sessions gives 3.2 (cell 16).
7. Cell 60: "variants show that none of these changes an outcome". This holds for the recorded outcomes.
   - By the criterion alone, a kernel cut at 3 sd turns RR014 from partial to not (cell 26).
   - A cut at 6 sd, or keeping empty trials, breaks the match under reading (a) of `fig3g` (cell 55).
   - The record's "Cuts at 3 and 6 give the same picture" has the same problem and conflicts with its own note.
8. Cell 56: "The neurons are of another monkey than the paper's", and cell 0: "the paper's values come from three other monkeys". Both are inferences stated as fact. The record says "probably".
9. Cell 28 and the `setb-monotonic-fraction` notes give 0.624 for RR015 neurons with a rate change, without saying that this lies inside the tolerance (0.621 to 0.759). It is a variant and decides nothing, but it should be said.
10. Finding 5: "sets with a fixed 20 Hz". No output shows such a set; cell 12 lists only f1 values.

All other sentences in the "**Result:" cells, the Summary, the README and the notes match the printed outputs. The exceptions are statements about outside sources, which the notebook does not print.

**My round-1 reasons** are given in my words, shortened but not distorted. Their cell numbers refer to the round-1 notebook: "Cell 31", for example, is now cell 42. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. `setb-encodes-base-not-motor` blocked | Open; the disagreement is recorded fairly |
| 2. `setb-timing-groups` blocked | Resolved; I accept the block |
| 3. `fig3g` reading (a) not compared with its tolerances | Resolved (cells 55 and 56) |
| 4. Set A runs treated inconsistently | Resolved (cell 0 and notes) |
| 5. Size of the slope test | Resolved (cells 31, 34 and 36) |
| 6. Reading 3b excludes "linear" | Resolved (cells 37 and 43) |
| 7. Denominator | Resolved; required by the criterion |
| 8. Late neurons of RR014 near chance | Resolved (cells 51 and 52) |
| 9. Reading (b) of `firing-depends-on-time` | Resolved (cells 58 and 59) |
| 10. Author's own choices | Resolved in the notes; see item 7 above |
| 11. MD5 of the streamed bytes | Resolved (cell 1) |
| 12. Units counted twice | Resolved (cell 55: 249, 141, 277) |
| 13. Status table in cell 0 | Closed; no action needed |
| Requested extras: header row, combined readings, chance rate by monkey, shuffled signs and groups | All supplied (cells 4, 32, 34 and 41) |

**What remains that bears on a conclusion**
- The block on `setb-encodes-base-not-motor`.
- The false statement about shuffled data in `fig3g` (item 1). It needs a correction, not a new outcome.
- "Two of the paper's four monkeys" (item 2). It affects finding 1 and how RR015 is described, but no outcome.

## 4. Critical findings

No finding is rated `critical`. Of the eight findings, four are `major`, two are `minor`, and the two `methods_unavailable` findings have no severity.

I would not raise any to `critical`. The closest is finding 3, units that fall silent for up to 178 trials (cell 10). The long runs of empty trains can be seen in the data, so `major` is right.
