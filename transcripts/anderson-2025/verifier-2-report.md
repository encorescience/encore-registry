# Round 2 verification: anderson-2025-01

**Main problem.** The text of `networks.ipynb`, `network_readings.ipynb` and `hyperparameters.ipynb` [10]/[11], and the matching record notes, come from a different run than the printed outputs. One outcome changes: fig3d-history-differences is printed as `reproduced`, but it is concluded and recorded as partially reproduced. `behavior.ipynb` and `classifier.ipynb` agree with their outputs.

The claims file and the record both hold 29 claims. The record gives 21 reproduced, 6 partially reproduced and 2 not reproduced.

## 1. Outcomes and assumptions

I agree with 28 of the 29 stated outcomes.

**Disagree: fig3d-history-differences (partially_reproduced).**
- networks [29] prints `100 epochs: reproduced`. At -0.44 s the difference is +0.0355, with p = 0.0012 in the table of [26], below 0.002.
- The start-and-end reading is also printed as reproduced (network_readings [5]). Only the frames-removed reading is partial ([6]).
- The main-reading p at this point has been 0.0033 in round 1, 0.008 in the author's text and 0.0012 now. Draws of 25 fits give partial in 89.4% ([32]).
- On these outputs the outcome under the stated assumption is reproduced, and it is strongly run-dependent.

**Agree, with a qualification**

| Claim | Qualification |
|---|---|
| fig2c-turn-vs-baseline | With 1,000,000 resamples p is 0.0518 and 0.0504, standard error 0.0002 (behavior [47]). Reproduced holds, only just. |
| figs1d-calibration | Partial in the main reading. Both other edge readings are printed as reproduced. |
| fig3c-larger-magnitude | Partial in the main and start-and-end readings, reproduced with frames removed. |
| fig3d-refractory-transition | Partial in the main reading only; both other edge readings give reproduced. |
| fig3e-wider-modulation, fig3f-sd-per-experiment | Reproduced in the main reading, reversed with frames removed at 100 epochs. |
| figs1c-epochs | Partial rests on using separate networks, which is what the paper's code does. They were not trained without the edge rule, although the criterion asks for both. The checkpointed fits give reproduced under both rules. Low confidence. |
| fig4d-inputs-need-10s | Not reproduced at the claim's seed, over the pooled 500 splits, and at every seed with an edge rule. Low confidence, as the record says. |

**Assumptions.** Six outcomes carry `assumed: true`: the four network claims recorded as partial, fig3e and fig3f. The assumption (start position, frames kept, 100 epochs) is stated and reasonable. One part is missing. Shared method E says "An outcome is the one the readings all give", and for these claims the readings disagree. The record should say that the first reading decides instead.

**Claims file.** Every quote is in the paper's text. I found no misreading.

## 2. Sentences the outputs do not support

### Statements that are wrong

**networks.ipynb**
- [0] "so that the fits come out the same on another machine". The re-executed 100-epoch results differ from the text, so this is not achieved. The response to fig3b-auc-68 ("so that they come out the same on any machine; this moved the numbers in the fourth digit") and the `networks.py` docstring have the same problem.
- [13] "Over the bins with at least 100 frames in both conditions the distances are equal (0.0069 and 0.0069)". [12] prints 0.0049 for Plaid and 0.0065 for Replay, so Plaid is closer.
- [13] "The last of the 20 bins ... its distance of 0.098". There are 21 bins and the distance is 0.103. A second sparse bin (40 Plaid frames, distance 0.085) adds about 0.004 and is not mentioned.
- [30] "**Result: partially reproduced.**" and "misses the threshold (p = 0.008 against 0.002)". [29] prints reproduced, p = 0.001.
- [33] "draws of 25 fits give the outcome of the 50 in ... 96% for fig3d-history-differences". [32] gives 89.4% partial, while the 50 fits give reproduced, so 10.6% match.
- [41] The table row for fig3d-history-differences, and "the four partial outcomes" (twice). The outputs show three.

**network_readings.ipynb [15]**
- figs1d-calibration with frames removed: "partially". Printed: reproduced ([6], [14]).
- fig3d-history-differences: "partial under all three, each time for the point at -0.44 s". Printed: reproduced, reproduced, partial.
- "The readings agree on five of the ten claims ... For the other five". They agree on four and differ on six.
- Without exclusion, 100 epochs: "fig3d-history-differences is partial there, with p = 0.002 at two points". Printed: `not_reproduced`, with both periods failing ([8]).

**README.md**
- The Figure 3D history row, "Partially reproduced", is not supported by networks [29].

**Attempt record**
- figs1d-calibration: "removing the excluded frames partially reproduced" and "(a) gives 0.0069 for each". The response repeats both ("the removed frames partial"; "equal (0.0069), not closer in Plaid").
- fig3d-history-differences: "p = 0.008" and "the two other edge readings also give partially reproduced ... (p = 0.003 and 0.7)". Printed: 0.002 (passes) and 0.6. The response repeats this. The note also omits that the claim fails without exclusion at 100 epochs.
- Finding 7: "the outcomes of five claims ... change with the answer". The outputs show six.
- Finding 8: the bout-history claim is "reproduced after 10 epochs and only in part after 100". Printed: reproduced at both.

### Stale numbers that leave the conclusion unchanged

| Where | Text | Printed |
|---|---|---|
| networks [7], fig3b-auc-68 | Replay 0.6913, control 0.5120 | 0.6912, 0.5130 |
| fig3b deviations (also in the assumed set) | gradients agree to 5.7e-07 | 5.1e-07 ([3]) |
| networks [10], fig3b-plaid-better | 0.0116, z = 8.34, p = 7.3e-17 | 0.0117, 8.28, 1.2e-16 |
| networks [13], figs1d | (a) 0.0115 / 0.0069; (b) 0.00121 / 0.00285; bins of 10,000 frames 0.0031 / 0.0069 | 0.0134 / 0.0066; 0.00125 / 0.00287; 0.0029 / 0.0070 |
| networks [33], figs1d | 72% of draws (record: 28% reproduced) | 79.2% (20.8%) |
| networks [21], [33], fig3c-larger-magnitude | Replay RMS 0.0300, correlation 0.262, 67% of draws, 77% with 15 fits | 0.0299, 0.261, 66.0%, 74.4% |
| networks [24], fig3c-600ms | Plaid -0.0404, p = 0.087; at -0.56 s p = 5.4e-08; 99.8% of draws | -0.0402, 0.17; 2.5e-08; 100% |
| fig3c-600ms note, other readings | -0.0225; 0.0167; no exclusion -0.0703 / -0.0180 | -0.0224; 0.0164; -0.0702 / -0.0178 |
| networks [27], fig3d-refractory | slope 27.45 / 30.44; step 7.349 / 5.831 | 27.57 / 30.47; 7.356 / 5.818 |
| fig3d-refractory note, other readings | 31.44 / 29.86; 29.56 / 27.99 | 31.08 / 30.03; 29.82 / 28.03 |
| networks [37], fig3e | SD 0.1080 / 0.0241; KS 0.3063; p = 1.2e-56 (8.9e-58 to 1.4e-55) | 0.1094 / 0.0238; 0.3088; 1.5e-56 (1.2e-57 to 1.7e-55) |
| networks [37], readings [15], fig3e note | frames removed 0.0336 / 0.0613 | 0.0353 / 0.0620 |
| networks [40], fig3f | ratio 4.78 (2.25 to 5.45) | 4.93 (2.27 to 5.67) |
| hyperparameters [11], figs1c | separate 0.6779, 0.6797 | 0.6778, 0.6798 |
| hyperparameters [11], figs1c | followed 0.6799, 0.6797; no edge rule 0.6727 | 0.6801, 0.6798; 0.6724 |
| hyperparameters [11] | margins 0.0002 and 0.0003; mean at 500 epochs 0.6794 | 0.0003 and 0.0006; 0.6795 |
| hyperparameters [11], figs1c | draws 23 / 68 / 9% | 24.6 / 66.3 / 9.0% |

### Claims stronger than the evidence
- network_readings [15] says that for the differing claims "the outcome depends on a detail the paper leaves open". The main reading has 50 fits and the others 15. In the main reading alone, going from 50 to 15 fits gives reproduced in 52% of draws for calibration and 74% for magnitude. For those two, the edge rule and the number of fits cannot be separated.
- README: "the five series of a file share one clock" is printed only for 000888 and 000889 (behavior [3]), not for the hyperparameter set.

The README's other statements of results are supported, including all ten network claims holding without exclusion at 10 epochs. That run had 30 fits; with 8 fits, two of the ten fail.

### Round-1 reasons
The reasons are my words, lightly condensed, and the outcomes are correct. Three omissions matter:
- **figs1d-calibration:** my statement that Plaid is closer over bins with at least 100 frames is dropped, while the response argues against it. The current outputs support my statement.
- **fig4d-inputs-need-10s:** my seed-by-seed outcomes are dropped (two not reproduced, two partial, one reproduced).
- **Unchecked items:** no full fit was compared with TensorFlow, and the neuron models were not rerun. Neither is quoted as a round-1 point, though the deviations disclose both.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 turn-angle p | Resolved |
| B2 inputs at 10 s | Resolved: pooled test (b), all seeds for both edge rules, and same-split comparison added |
| B3 other edge readings at 100 epochs | Partly resolved: run with 15 and 8 fits, but the text misreports the results, and there is no second full seed |
| B4 sparse calibration bin | Resolved in substance; the numbers are stale |
| B5 epochs | Partly resolved: separate networks added with the edge rule only, one seed |
| B6 chance level | Resolved: 1 of 200 draws, p = 0.010 (classifier [11]) |
| B7 10 s history | Resolved |
| B8 failures described under the edge rule | Resolved |
| B9 random intervals between bouts | Resolved |
| B10 camera frames | Resolved |
| B11 control with 5 fits | Disclosed, unchanged |
| B12 joint scaling | Resolved, recorded as a deviation |
| B13 hyperparameter set | Resolved, recorded as a finding |

**What remains and bears on a conclusion**
1. Regenerate the text, tables, README row, notes, responses and findings 7 and 8 from the executed outputs, and settle fig3d-history-differences.
2. Remove the claim of identical results across machines, or find why the fits still differ. I did not determine the cause.
3. State that the first edge reading decides where the readings disagree, and that the number of fits differs between readings.
4. For figs1c-epochs, separate networks without the edge rule and more fits are needed for a firm outcome.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to critical.

The four data findings (1 to 4) are rated `minor`. Their named cells show what they state: behavior [6], [7], [8] (with the phase powers in [3]) and hyperparameters [4] (with the file counts in [3]). I agree with `minor` for each.

Findings 5 to 9 carry no severity. Findings 7 and 8 need the corrections given in section 2. Finding 5 names behavior [35], which shows only two of the nine KS comparisons; the others are in [29], [38], [41], [44] and [47], and the evidence on the deposit is in classifier [5].
