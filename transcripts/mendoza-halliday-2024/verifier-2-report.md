## 1. Outcomes

The claims file and the record both hold 56 claims: 21 reproduced, 7 partially reproduced, 8 not reproduced and 20 blocked (19 `data_missing`, 1 `metadata_insufficient`). The record, README and Summary tables agree on every claim. **I agree with all 56 outcomes**, including `figs6hi-lpfc-response-subsets`, now reproduced, and `figs6j-wm-decoding-unchanged`, still blocked.

I found no place where the claims file misreads the paper. One criterion has a gap: `fig4i-lip-weaker-decrease` does not foresee an increase. The record departs from its literal wording openly, and I agree with that.

**Assumptions.** Fifteen outcomes are marked `assumed: true`. All are stated and reasonable, with three reservations:

- **`fig6j-mst-wm-only-reduced`: understated.**
  - Under the adopted reading (a), the Methods' own exclusions give P 0.0418, and one pair per neuron gives P 0.0324. "WM & attention" neurons are not lower in either case (cell 125). Both variants would be reproduced, and neither the conclusion nor the notes says so.
  - The supporting argument is "the numbers of attention neurons they print class each signal within its own trials". The delay-opto WM counts the paper prints (334, 237, 96) are control-trial counts (cell 16). That is the signal tested here, and it weakens the argument.
- **`fig5k-fewer-attention-neurons-lpfc-mst`: inconsistent argument.** The record puts the Methods before the code because "they give the exclusions (2 spikes/s, 10 trials)", but the adopted analysis does not apply those exclusions. The outcome holds either way (cell 98: 8.2 to 8.2% and 12.4 to 16.0% with them).
- **Four outcomes change under an open reading and are not marked:**

| Claim | Variant | Outcome it gives | Cell |
|---|---|---|---|
| `fig2bc-sensory-decreases` | no significant pair, left out | not reproduced | 22 |
| `fig2bc-wm-increases` | no significant pair, left out | partially reproduced | 25 |
| `fig2g-lpfc-no-correlation` | no significant pair, left out | not reproduced | 52 |
| `fig6k-delay-opto-attention-strength` | one pair per neuron, or same-session control | reproduced | 110 |

The deposited code supports the adopted choice of pair, so leaving these unmarked is defensible. The Summary sentence quoted in section 2 is still untrue. The notes of `fig6k` also omit the one-pair variant (LIP P 0.0705).

## 2. Statements checked against the outputs

The figures in the conclusions match the printed outputs, apart from the items below.

**Not supported, or overstated**

- **Cell 137 (Summary):** "The laser labels reproduce the paper's counts of neurons with significant attention in test-opto trials, so they are the labels the paper used."
  - This is shown for test-opto trials only.
  - For delay-opto, the paper's WM counts match trials labelled *control* (334, 237, 96), not opto (277, 258, 124). The attention counts match neither exactly (cell 16).
  - The record repeats the test-opto argument as a deviation on ten delay-opto claims, where it has no bearing.
- **Cell 137 (Summary):** "Where readings give different outcomes, the adopted one is marked as an assumption in the attempt record." This is false for the four claims in section 1.
- **Cell 62 and the `figs4a` notes:** 'the "WM-only" neurons decode the attended direction too (0.57, 0.97 and 0.80 in LPFC-p, MST and LIP)'. LPFC-p is 0.574, with a range of 0.360 to 0.778 (cell 61), which is near chance. The failure comes from MST and LIP.
- **Finding 11:** "without them they are not lower." With the script's own calculation and no auROC cut, LPFC-p is still lower: 35.8 to 32.3%, P 0.17 (cell 98). The statement holds for MST, and for LPFC-p only under the adopted measure.
- **`fig6k` deviation:** the paper's delay-opto counts "are obtained by counting neurons without delay-opto trials at 45 degrees too." No cell prints this. Cell 17 gives only the difference of 3 to 9 neurons.
- **Cell 120:** "(P = 0.0002, next cell)". The result is in cell 118, which comes before. The record cites it correctly by tag.
- **README:** "It takes about nine minutes". Cell 135 prints 441 s, about 7.4 minutes.
- **Cell 53:** "(P = 0.30, 1272 neurons), the values the paper prints". The paper prints 1271 neurons.

**Omissions that would change how a reader weighs a result**

- **`figs4a` and `figs4b`:** with each neuron's own pair, both are partially reproduced (cell 60). Cell 62 gives the numbers but not the outcome, and cell 63 does not mention it.
- **`figs4c`:** "All three ways … agree on the outcome" is true. Under reading (a), however, LPFC-p decoding is 0.489 and 0.421, which is not "high" (cell 60).
- **`fig2g-lip`:** only the variants above tolerance are named. One pair per neuron gives r 0.323, below tolerance and partially reproduced (cell 52).
- **`figs2-both-monkeys`:** leaving out neurons with no significant pair gives not reproduced (cell 37). This is not mentioned.
- **`fig4k-test-rates-unchanged`:** across all LPFC-p neurons, test period rates after the delay laser are lower (13.54 to 13.36, P 2.6e-6, cell 67). This appears under `fig1gh` only and should be cross-referenced.

**My round-1 reasons in the record.** They are given in my words or close to them, with the correct outcomes and `agrees` values. Two points are missing:

- **Problem 14** (near-duplicate units) appears only in a response, never as a reason.
- **Problem 11**, first two parts, is absent: the 30 four-direction sessions of monkey 2, and the session counts of 37 against 44 and 25 against 30.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1, boolean sum | Resolved (cell 31) |
| 2, circular decoding | Resolved (cells 61 to 64): shuffled null, held-out classing and the cause of reading (a) are shown |
| 3, `figs6hi` blocked | Resolved (cells 131, 132) |
| 4, reversed sign | Resolved (cell 80) |
| 5, "either pair" rule | Resolved (cell 91) |
| 6, neurons significant in control trials | Resolved (cells 118, 119) |
| 7, `figs6j` | Resolved (cells 135, 136); the reason for keeping it blocked is acceptable |
| 8, Figure 5K cuts | Argued (cell 99), with the inconsistency noted in section 1 |
| 9, laser labels | Resolved for test-opto (cells 12, 13); overstated for delay-opto |
| 10, exclusions not applied | No change was needed |
| 11, sessions | Resolved (cells 11 to 13); the St delay-opto count, 38 against 39, is not mentioned |
| 12, 2 s laser window | Resolved (cells 77, 78) |
| 13, reading (i) of S4 | Resolved (cell 61) |
| 14, near-duplicate units | Resolved: no outcome changes where it was tried |

**What remains that bears on a conclusion**

1. `fig6j-mst-wm-only-reduced` should state the two variants under reading (a) that would reproduce the claim, and that the paper's delay-opto WM counts come from control trials.
2. The label argument should be limited to test-opto in the Summary, finding 2 and the delay-opto deviations.
3. The four unmarked outcomes should be marked, or the Summary sentence changed.
4. The own-pair outcome (partially reproduced) should be stated for `figs4a` and `figs4b`.

None of these changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** None gives `versions` or `fixed_in`. I would not raise any to `critical`:

- **Finding 2 (laser direction, `major`): right rating.** Its cause is not settled, and a user checking the manipulation would notice it. If the authors confirm wrong labels or rates, it would become `critical`. Its named cell (8) shows the rates and the 23 and 37%. The counts by label, the exchange test and session 2018-02-28 are in cell 12, and the laser onset is in cell 14.
- **Finding 7 (near-duplicate units, `minor`): acceptable.** One unit deposited as two is a `critical` type of error, but here it is only probable. It affects 8 units and changes no outcome tried. Cell 9 shows the pairs.

Two other findings name a cell that does not fully show them:

- **Finding 17 (unilateral sessions):** cell 12 lists the sessions but does not show that the README and file lack a marker. Cell 3 lists the neuron fields. No cell searches the README for it.
- **Finding 10 (scripts):** cell 16 shows the counts. The line showing that WM is compared within delay-opto sessions is in cell 6.
