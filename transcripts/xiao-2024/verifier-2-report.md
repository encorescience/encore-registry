# Verifier report, round 2: xiao-2024-02

**Scope.** I read the three executed notebooks, the README, the claims file, the attempt record, the paper text and parts of the helper modules. I did not re-run the notebooks or download the dataset. `questions/xiao-2024.yaml` was not provided, so I could not check that the reader question exists. Cells are cited as [notebook:index].

## 1. Outcomes and assumptions

The claims file and the attempt record both hold 29 claims, with the same ids. The outcomes are 14 reproduced, 9 partially reproduced, 1 not reproduced and 5 blocked. **I agree with all 29 outcomes.** Four need a qualification.

| Claim | Qualification |
|---|---|
| `fig2b-fsi-correlated` | Reproduced only under the claims file's nonface rule. Under the Methods' rule r = 0.512, outside tolerance [01:64]. This is stated. |
| `fig2e-face-adaptation` | Same dependence: M1 reverses, 0.543 against 0.540 [01:73]. The notes give the numbers but do not say the claim would then miss its criterion, as the FSI notes do. |
| `fig5f-no-individual-face-prediction` | Reproduced under reading (b) with the notebook's alignment. The code's alignment breaks it in M1 [01:79]. This is stated. |
| `fig6b-models-predict-free-viewing` | Blocked is acceptable, because the reduced test cannot decide the claim. The stated cost is wrong (section 2). |

The other blocked claims are acceptable, but the reason for `fig6d-example-rf` is weak. Its extent part concerns one example neuron, so the cost of all sessions is not the relevant cost. No printed output gives the cost for that neuron's session.

**Assumptions.** Two outcomes carry `assumed: true`. Both assumptions are stated and reasonable.
- **`fig3c-gaze-specific`:** the pair split follows the function the criterion names. The alternative (75.5%) is shown.
- **`fig5hi-no-individual-feature-prediction`:** the FDR family is per bin and area, as in the code. The alternatives (0 and 385 neurons) are shown.

**Claims file.** One misreading remains, in `fig2b-face-neurons` and the claims that depend on it. The Methods say "we considered only nonface fixations on images containing faces". The criterion uses images from folders with face ROIs, which is the code's rule, and does not flag the conflict.

## 2. Statements the outputs do not support

**Should be corrected**

1. **Model cost, attempt record, `fig6b` notes:** "At the 0.67 s per patch measured here that takes 208 h."
   - [03:5] prints 0.14 s per patch and 42 h.
   - The notes of `fig6d`, `fig6f`, `fig7d` and `ed9b` repeat "208 h for all sessions (03_models.ipynb)", which is also wrong.
   - 42 h still exceeds the 5 h run limit, so the block on all sessions holds.
   - At 0.14 s, one median session for each of the 24 monkey and area pairs takes about 2.9 h, not the 12 h of [01:85]. That is over the 60 minutes of a notebook but within a 5 h run.
2. **README:** "It takes about 40 minutes, most of it for image features."
   - 3,355 patches at 0.14 s take about 8 minutes. No output shows 40 minutes.
3. **[01:71]:** "the difference is significant from 95 ms before onset or earlier, under every reading and seed."
   - With `1sd, face images`, M3 starts at -75 ms [01:70]. The outcome is unaffected.
   - My round-1 reason had the same loose wording. The record's "The same holds with..." should also give -75 ms.

**Minor**

4. **[01:80]:** matched saccades exceed chance "in all after it, under all five seeds". The seed lines in [01:79] print only the bins before onset.
5. **[01:51]:** CIs are apart "in no more than 12 of 30 bins". This is true of the reported seed only. Other seeds reach a share of 0.53, or 16 bins [01:50]. The record's notes say so.
6. **`fig5f` notes and the `script_1b` finding:** "from -285 to -255 ms". The bins under reading (b) are -285 to -275 and -255, so -265 is not included [01:79].
7. **`fig2b-face-neurons` notes:** "so the excess comes from sessions the code left out by image folder".
   - The arithmetic holds: 1,250 neurons in 31 sessions.
   - The folder reason is not shown. Five of the 31 sessions (Bo200330, Bo200331, Pa191028, Pa200123, Pa200124) show only images also used in the code's sessions [01:61].
8. **Response on `fig3c`:** it cites a check on "the 12 units with the fewest spikes, where 76 to 98% of draws are defined". Only 5 of the 12 had a defined difference [01:9].
9. **Response on `fig5c`:** "The count goes from 1,869 to 1,772". My round-1 count for all trials was 1,864 with r = 0.339. The small change in the all-trials baseline is not explained.

**Omission that bears on `fig5hi`.** The README, [01:83] and the notes stress that the hits lie 175 to 375 ms before onset. The notes add that none lies from -150 to -25 ms. That is true of the main run only. In [02:7], hits also appear at:
- -125 and -100 ms under the first seed
- -100 ms under seed +4000
- -145, -115 and -55 ms on the 10-ms grid
- -75 ms without the condition on starts

The notes cite this cell for its counts but leave out these times.

**Everything else.** I found no other unsupported number in the "Result" conclusions, the Summary table and lists, the README or the notes. The 5 to 46 ms tracker lag is not printed, but it matches the paper's Methods.

**Round-1 reasons.** All 29 are in my own words, with the numbered problems attached to the right claims. One error in them is mine: I wrote that the `fig5hi` hits come from "five V2 or V4 sessions". There are four, because Na210824 appears under both areas. The attempt's "four" is correct.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | Nonface rule | Disclosed with its results; the decision is open |
| 2 | Fixation-dot trials | Resolved; they explain little of the mismatch |
| 3 | `fig6b` without a reduced attempt | Resolved; the cost text is now wrong |
| 4 | `fig5hi` FDR family and dependence | Resolved as disclosure; the family is a question to the authors |
| 5 | Monkey counting rule | Resolved |
| 6 | Blocked text against its output | The old conflict is gone; the 0.67 s and 208 h figures are a new one |
| 7 | Undefined null draws | Resolved |
| 8 | `fig1g` windows | Resolved |
| 9 | `fig4c` first-to-last change | Resolved |
| 10, 11 | `fig5f` alignment, 4-dva rule | Disclosed; no action was needed |

Of the round-1 checks I could not make, these are now answered:
- the `fig5hi` seeds, P values and defined draws
- the 127-session counts under latency a
- `ed2bc` on the code's own units
- the absence of small-stimulus sessions

**What remains that bears on a conclusion**
- **Nonface rule.** If the reader adopts the Methods' rule, `fig2b-fsi-correlated` and `fig2e-face-adaptation` no longer meet their criteria.
- **`fig5hi`.** The result depends on the FDR family. Five neurons, all from session Na210824, recur under all five seeds. The seeds redraw from the same session's fixations, so this is not independent replication. "Weak evidence against the claim" is a fair description.
- **`fig6b`.** Above-shuffled fits are not the same as positive prediction. In AIT the zeroth mean r is -0.013 [-0.051, 0.025]. In V1 and V4 the CIs of the nonzeroth r include 0 [03:7]. The notes should say this.
- **Unexplained mismatches.** These are the `fig5c` count (1,772 against 787) and the `ed2bc` same-image values. Both are reported as such.

## 4. Critical findings

**No finding is rated `critical`.** None gives `versions` or `fixed_in`. Of the 16 findings, 1 to 4 carry a severity.

| # | Finding | Does the named cell show it? | My rating |
|---|---|---|---|
| 1 | No area, array or electrode | Yes, for one raster file of one session [01:88]. "No file" is wider than the output. | major, agreed |
| 2 | Eye-tracker delay not stated | In part [01:89] | **critical**, if the delay is shown to be in the files |
| 3 | Fixation-dot trials not marked | Yes for the missing mark, in one file [01:89]. The 350 sessions are printed in [01:56], which the finding does not name. | minor, agreed |
| 4 | All images in one folder | Yes [01:61] | minor, agreed |

**Finding 2.** I would rate this `critical`, not `major`. As described, gaze and spikes are offset by 5 to 46 ms depending on the rig, and nothing in the files says so. A user would not notice, and fixation-aligned latencies would come out wrong. The paper itself warns that such a delay "would lead to apparent predictive responses", which is its central question.

The evidence is incomplete. [01:89] shows only that one image file of one session mentions no lag, tracker or rig. It does not show that the delay is still in the times; that rests on the paper's code subtracting it after reading the files. The `_behavior` file is not opened in either finding cell. A printed comparison of fixation-aligned latencies with and without the correction, across rigs, would settle it.
