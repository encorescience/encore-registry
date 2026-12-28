# Verifier report, round 2: Okubo et al. 2015 on CRCNS am-3

I read the notebook outputs, `hvc.py`, the claims file, the record, the README and the relevant Methods passages. I did not re-run anything. Cell numbers are 0-based notebook indices, markdown cells included.

The record holds 42 outcomes for the 42 claims: 23 reproduced, 9 partially reproduced, 6 not reproduced, 4 blocked.

## 1. Outcomes

**I agree with 41 of the 42 stated outcomes.** I disagree with one outcome and with one blocked reason.

- **ed2qr-pairs-independent: I still say not_reproduced; the record says partially_reproduced.**
  - Both quantities that carry the claim miss tolerance by a wide margin: r² is 0.119 against 0.072, and MI is 0.083 against 0.056 bits. With 10 ms bins they are 0.139 and 0.098 (cell 43).
  - Only the pair count fits, and it says nothing about independence.
  - The criterion defines no partial band. The disagreement is recorded fairly.
- **ed5-shared-acoustic-difference: I agree it is blocked, but not with the reason `not_runnable`.**
  - The criterion does not require the Sound Analysis Pro program. It says "the author uses an implementation of the SAP features and states its parameters".
  - The record says a reimplementation "was not attempted in this run". That means the work was not done, not that it could not be run.

**Outcomes changed since round 1**

| claim | now | my view |
|---|---|---|
| fig1f-rhythmic-protosyllable | not_reproduced | agree |
| model-ed10eh-motif | not_reproduced | agree; reading (b) also leaves 18 neurons in two groups |
| fig3h-bird1-shared-decrease | reproduced | agree, only under the new window rule (10 / 93, P = 0.029) |
| fig4i-bird2-shared-decrease | reproduced | agree, only under the new rule (4 / 26, P = 0.00049) |
| ed4j-bias | reproduced | agree, only under the new rule (0.961 / 0.280); the specific s.d. is 0.104 against 0.011 |
| fig4-bird2-before-beta | reproduced | agree on the criterion, only under exclusion reading (ii) |

**Assumptions behind outcomes marked `assumed: true`**

- **Double-detection rule** (fig3g, fig3h, ed4a, ed3j, both all-birds claims, fig4h, fig4i, ed4bd, ed7, ed4j, ed5-proportion).
  - It is stated and reasonable, and closer to the Methods passage than the first rule.
  - It was written after the first rule's results were known, and fig3h, fig4i and ed4j became reproduced because of it.
  - Its free settings are the 25 ms match, the 25 ms cut-out, the 3 ms `EDGE` and who keeps the burst. No sensitivity check is shown, and `EDGE` appears only in `hvc.py`, not in the record.
  - It does not favour every claim: bird 4's b2/d1 correlation is now 0.339, against 0.76 in round 1.
- **Pre-bout exclusion reading (ii)** (fig1de, fig4-bird2).
  - It is stated and is the more literal reading of the Methods.
  - It fits the whole population worse. It gives 91 pre-bout neurons (61 + 30) against the paper's 187, where reading (i) gives 184.
  - The record should say that the reading that makes fig4-bird2 pass moves fig1de's pre-bout total away from the paper.
- **Denominator (a)** (ed5-shared-ra-x-proportion).
  - It is stated, and the argument is sound: it counts only neurons tested for sharing.
  - It was adopted after the readings split (P = 0.062 and 0.018), so the outcome is fragile. The record discloses the split.
- **Common warped window** (ed2st), **B/D and bird 4 boundaries**, **syllable pairs**, **new-chain parameters** and **motif readings**: stated and reasonable.

**Claims file**

- I found no misreading that changes an outcome.
- For fig2b, the criterion requires *peak latencies* to run past the mean offset. The paper supports "spanning" with burst coverage above 90%, which holds in all three birds. The partial outcome therefore rests on a condition stricter than the paper's sentence.
- For ed2st, the paper's 20 syllables come from **4 birds**, and the claims file quotes this. The analysis uses 3 birds (1, 2 and 4), and neither the notebook nor the record mentions the difference.

## 2. Sentences the numbers do not support

**Attempt record**

1. **ed3j notes** are left over from the first version.
   - "185 ms (20 shared), 395 ms (76 specific)": cell 63 prints 22 shared and 85 specific.
   - "Bins (a), 176, 189 and 396 ms, ratios 2.25 and 1.07 (specific ratio just outside)": cell 63 prints 176, 194 and 394 ms, with ratios 2.24 and 1.10.
   - The outcome, under bins (b), is unaffected.
2. **fig2b notes**: "Coverage of the protosyllable is 99.4%, 92.7% and 97.8%". Cell 107 prints 100.0, 91.6 and 97.3%. All are still above 90%.
3. **fig3g notes**: "The rule adjusted a window in 15 neurons, each with a burst in the gap between the syllables detected for both".
   - In 4 of the 15 rows of cell 54, one of the two unadjusted tests is not significant: 09-23_HVC-X-13 (P = 0.984), 09-25_HVC-X-3 (0.992), 09-23_HVC-X-9 (1.000) and 09-20_HVC-X-1 (1.000).
   - For 09-25_HVC-X-3 the neighbour is another `C`, so that gap is not between beta and gamma.
   - The code requires only the neighbour's test to be significant. None of these four changes class, so the counts stand.
4. **fig4h deviations**: "Offset- and onset-aligned classes can differ …, as the two windows' margins differ". In `type_test` the two windows are the same interval (30 ms before onset to 10 ms after offset). The difference must come from something else, such as the surrogates or the alignment of the histogram range.
5. **motif-strategy-shared notes**: "every syllable a to f has neurons shared … (a 31, b 53, c 26, d 48, e 15)" leaves out f, which is 48 (cell 93).

**Notebook**

6. **Cell 38**: "the protosyllable coverage is 99.4%, 92.7% and 97.8%". Same error as item 2.
7. **Cell 55**: "in each, a burst in the gap between the two syllables was detected for both". Same error as item 3.
8. **Cell 61**: "11 early shared neurons have one peak at the end of beta and the other just before gamma". This holds for 9. The other two are reversed: (−29, 164) and (−29, 163), just before beta and at the end of gamma (cell 60).
9. **Cell 51**: "onset- and offset-aligned classes are the same (shown for bird 2 below)", and **cell 80**: "identical to onset-aligned under linear warping". Cell 81 prints 19 specific neurons offset-aligned and 21 onset-aligned.
10. **Cell 64**: with 1 ms bins, "the ratios are 2.24, just outside, and 1.10". The second ratio is 194/176 = 1.102 from the printed medians, so it is also marginally outside.

**Summary (cell 142)**

- The outcome table matches the record, except that model-ed10eh and model-ed10ik are assumed in the record and not marked so here.
- "a stage, 'young adult' …, that the paper counts as motif" is an inference from matching counts. The record says correctly that the paper does not define the stage.

**README**

- The outcome counts are correct.
- "about 16 minutes" does not match the 19.7 min printed in cell 141.
- "most of it is the surrogate tests of rhythmicity" is not supported. The whole per-neuron step, which also includes locking and bout tests, took 355 s, about 30% of the run (cell 8).
- The partially and not reproduced rows do not say that some of those outcomes also rest on assumptions.

**My round-1 reasons** are stated faithfully, in my words or close to them, for all 42 claims. The four `agrees: false` flags are correct. The statement that I reported no misreading of the paper is also correct.

## 3. Round-1 points

| # | point | status |
|---|---|---|
| 1 | window adjustment | Resolved in substance: new rule, counts per table, variants shown. Remaining: no sensitivity check, and per-neuron adjustments are printed only for bird 1 early, though the claims header asks for each to be recorded |
| 2 | coverage alignment | Resolved. The interval test now fails for a different syllable (bird 1 C, 98.9% against 99.5%) and depends on the method and random stream, as the record says |
| 3 | two-peak neuron | Resolved. Six candidates, not one; r stays below 0.891 with all six or the most significant one left out |
| 4 | "early only" bias variant | Resolved (dropped) |
| 5 | motif reading (b) | Resolved (pinned, ported and run) |
| 6 | pre-bout subset | Resolved; replaced by exclusion reading (ii), with the caveat in section 1 |
| 7 | pre-bout exclusion window | Resolved |
| 8 | acoustic claim | Sound-free part resolved; the blocked reason is still disputed |
| 9 | bird 4 counts without adjustment | Resolved |
| 10 | skipping cycles | Resolved; bird 6 is now untestable, and reading (a)'s weakness is stated |
| 11 | the paper's group of 9 | Not reconstructed; disclosed |
| 12 | pairs and overlap | Resolved |
| 13 | HVCp readings | Resolved |
| 14 | other readings for HVCRA/HVCX | Resolved |

The section C outputs I asked for are now printed for subsong locking, post-bout latencies, bird 2's shared neurons, coverage durations and the ed3j IBI counts.

**What remains that bears on a conclusion**

1. **Rule sensitivity.** fig3g, fig3h, fig4i and ed4j pass under the double-detection rule. fig3h, fig4i and ed4j fail under the margin rule, and fig3g and fig4i fail with no adjustment. Varying the 25 ms and `EDGE` settings would show how firm these outcomes are.
2. **fig4-bird2-before-beta.** The paper says a *different* subset of 4 neurons bursts at bout onset. The record admits this was not tested. Listing the 4 neurons with their protosequence membership would settle it; cell 75 prints the overlap only for the 12 neurons of reading (i).
3. **ed2qr-pairs-independent.** The outcome is still disputed.
4. **ed5-shared-acoustic-difference.** The blocked reason is still disputed.
5. **ed2st-coverage.** The 4-bird against 3-bird difference should be recorded.
6. **Text corrections.** Items 1 to 10 in section 2 need correcting. None changes an outcome.
