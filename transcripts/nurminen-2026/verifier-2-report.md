# Verifier report, round 2: Nurminen et al. 2026 (doi:10.7554/elife.86334)

**Basis.**
- The claims file and the attempt record each hold 53 claims. The record has 22 reproduced, 24 partially reproduced and 7 not reproduced, none blocked, with 19 marked assumed and 11 seed sensitive.
- A script confirmed that outcomes and flags match between the record, the README table and both Summary tables.
- Cell numbers count from 0 and include markdown cells. "F" is `fano_factor.ipynb` and "S" is `shared_variance.ipynb`.
- I did not re-run the notebooks. `docs/protocol.md` was again not among my materials, so I could not check the seed rule against it.

## 1. Outcomes and assumptions

**I agree with all 53 stated outcomes**, taking the claim's own seed (`main`). That includes the four recorded as disagreements with round 1:

| Claim | Now | Why I agree |
|---|---|---|
| fig2d-near-surround-lowers-ig | not reproduced | IG -4.8%, p = 0.18 (F32) |
| su-fano-falls-to-rf-in-most-units | partially reproduced | 71.4 and 70.6% (F69) |
| fig5ab-shared-variance-falls-to-rf | partially reproduced | SG rises from 0.38 to 0.44 under the legend's reading (S11) |
| fig5g-size-at-lowest-shared-variance | partially reproduced | G 1.34, below 1.40 (S24) |

**Reservations**
- **figs3-1-not-eye-movements.** I agree only on the literal count rule. The criterion gives "partially reproduced" when one part holds, so "not reproduced" needs both parts to fail. The second part fails only because of trial 9, a count the notebook itself says "says little about eye movements". If that count is set aside, the outcome is partial. The reason given needs correcting (section 2).
- **Four outcomes change with the lowest-error fit:** fig2b-ig-minimum-at-2rf, fig5f-far-surround-lowers-ig, fig5f-far-surround-sg-g-unchanged and fig5g. All four are disclosed.

**Assumptions.** The assumptions below are stated and reasonable, and each is backed by the authors' stored values or by the paper's wording:
- the additive offset (F9)
- the 0.1 slope rule (F9)
- one square-rooted 300 ms count (S5, S7)
- the 28 and 17 single units (F67)
- shared variance without normalization (the Figure 5A legend normalizes only the diameter)

Three flags are wrong or missing:
- **fig5e-per-neuron-surround-no-effect** says of the offset "The outcome differs without the offset." It does not. Without the offset it is not reproduced under both readings (S18).
- **fig2e-per-neuron-surround** does depend on the offset. Reading (b) is reproduced without it and partial with it (F34). The record lists the offset there as an ordinary deviation.
- **su-near-surround-lowers-fano** is reproduced without the offset in the sample of all tuned units (F73). The record does not say so.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Text against outputs

**Sentences the numbers do not support**

| Where | Sentence | What the output shows |
|---|---|---|
| F12 | "The rate fit of MUs 105 and 106 (107 in the code's windows) does not converge within 100000 evaluations either" | False for MU 107, which converges by 100000 (F11). |
| F12 | "MU 92 (50 to 350 ms) and SUs 14 and 74 converge between the two limits, to a fit with a larger error than that of the fallback." | False for MU 92. Its converged error is 603.8, against 3844.2 for the fallback (F11). True for the two SUs. |
| S4, and the record's deviations on 12 shared-variance claims | "the three MUs whose rate fit does not converge (92, 105 and 106)"; "The rate fits of MUs 92, 105 and 106 do not converge and are kept through the code's fallback" | MU 92 fails only at this attempt's own limit of 3000. With the code's 100000 it converges to a better fit, so the code would not use the fallback. No outcome changes without these MUs (S40). |
| S4 | "`code` is the deposited rasters' window, 49 to 349 ms, with a baseline that takes in 50 ms of stimulus." | The baseline used is -350 to -50 ms (S41; `FA_READINGS` in `varsize.py`), so it holds no stimulus. The deposited file does, but the bin that is used does not. |
| Record, fig5c | "In the code's windows, with a baseline that includes 50 ms of stimulus, IG is -27.9%" | Same error. It suggests a wrong reason for the change of outcome. |
| F98, and the record, figs3-1 | "The outcome rests on the first part." | F97 grades "NOT" only when both parts fail. The first part alone gives partial. |
| F6 | "Responses start 30 to 60 ms after bin 400 in every penetration" | F5 prints half-rise times of 49 to 66 ms, and nothing at 30 ms. |
| Record, fig2b-ig | "The geometric means at 2 and 4 times the RF differ by 0.006 or less" | Under seed+2000 they are 0.939 and 0.946 (F22). |
| F107 and finding 3 | "match no part of the rasters"; "counts per trial that match no 400 ms window of the rasters" (said of both files) | F101 tests unit 0 of the multi-unit file only, in steps of 10 ms. |
| Finding 15 | "No MU has such a change, in the fits made here (largest 236%)" | 236% holds for `main`. Other tables in F36 reach 316% (seed+4000, lowest), 384% (`slope`) and 497% (`whole`). None reaches 564%. |
| README | "about 16 minutes", "about 12 minutes" | The printed run times are 728 s and 546 s (F105, S39). |

**Statements that need a qualifier**
- **Summary tables, code's-windows column.** The heading says it gives "the best they give there". By that rule fig5ab would be "reproduced" (S11, reading b), not "same". su-far-surround is reproduced with the 3-spike sample (F75), not partial.
- **"finds an increase in 90% of MUs"** (F88, F107, findings and notes). This is the highest of five seeds, which run from 80 to 90%. G alone runs from 60 to 93% (F87). The fig3-proportion note gives the overall range; the other places do not.
- **Finding 26 and F29.** "When the side is fixed" was tested for increases only (`side=1`, F28). The paper's IG tests are for decreases, so 26.6% is not the rate for them.
- **Finding 27.** That the end point "changes with the processor's linear-algebra kernel" is not shown in F11. The evidence is the difference between the two rounds.
- **Record, fig5f-far-surround-sg-g.** "So do the lowest-error fits" follows the sentence on animals and has lost what it refers to.

I found no other unsupported sentence in the Result paragraphs, Summaries, README or notes.

**Round-1 reasons.** All 53 are in my own words. The only change is that "fragile" or the assumption was moved from the outcome column to the front of the reason. The four `agrees: false` entries are correct.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 mean matching | Resolved. Units are resampled, and false positives of 96 to 100% are measured on the real data (F58). |
| B2 amplifier test | Resolved. The control now has four windows on each side (F87). |
| B3 folds | Resolved. The folds are shared; 98 of 114 steps rise and 5 of 19 diameters rise throughout (S9). |
| B4 Figure 5A | Resolved. The reading is recorded as an assumption and the outcome changed. |
| B5 fit seeds | Mostly resolved. The kernel is fixed, the errors compared and `lowest` reported. The dependence itself remains. |
| B6 code's windows | Resolved, apart from the baseline error above. |
| B7 eye movements | Partly resolved. The caveat is there, but the logic of the outcome is wrong. |
| B8 median test | Resolved for increases; decreases are untested. |
| B9 rate-fit limit | Partly resolved. The comparison is printed, but F12 and the record misread it. |
| B10 variants | Resolved. The two not run for fig3b are explained. |
| B11 zero p-values | Resolved. |
| B12 claims file | No action was needed. |

**What remains that bears on a conclusion**
1. **figs3-1.** Either record the count rule as what decides "not reproduced", or grade it partial.
2. **Single units 14 and 74.** With the code's limit their RF moves from 2.43 to 5.88 and from 0.58 to 1.53 (F11). No output gives the single-unit outcomes with those fits, or without the two units. SU 74 is in the kept sample, and su-fano-falls-to-rf turns on one IG unit. SU 74's layer is not printed. A column with the 100000 limit would settle this.
3. **The start of the fits.** Four outcomes differ between the claim's own start and the lowest-error fits. M4 asks for least squares, which the lowest-error fits come closer to. The four should be read as unresolved; the README and Summaries say enough for that.
4. **The offset** as an assumption for fig2e, and the false statement for fig5e.
5. **MU 92.** Correct the text. No outcome depends on it.

## 4. Findings rated `critical`

**No finding is rated `critical`.** One is rated `major` (finding 1), nine are `minor` (findings 2 to 10), and the other 17 carry no severity. None gives `versions` or `fixed_in`.

**I would rate one otherwise.**

**Finding 4, near-copies in the multi-unit file (rated `minor`): I would rate it `critical`.**
- **The output shows what it states.** In F100, units 17 and 18 share 98% of their spikes, and units 60 to 67 share 93 to 95% with another unit. None is among the 82.
- **It fits the definition.** One spike train is deposited as several units, and by the finding's own account the README does not say so. An analysis of all 116 units, such as one of noise correlations, would come out wrong.
- **The case for `minor`** is that the paper's selection rule removes these units, so no claim here is affected.
- **It leaves out two things F100 prints:**
  - Units 108, 109, 113 and 115 share 88 to 89% of their spikes with unit 112.
  - Three analysed SG units (1, 2 and 3) have 82 to 87% of their spikes in unit 18, an IG unit firing at 294 Hz. About 29% would be expected by chance. The sentence "None is among the 82 analysed units" should be read with this beside it.

**Finding 1, single units described as multi-units: `major` is right.** F66 shows waveforms, signal-to-noise ratios and the match to the 60-unit table. The count of 87 is in F1. Those fields let a user notice the error.

**Finding 5, baseline files that run to 50 ms after onset: `minor` is acceptable.** S38 shows it. The 400 ms length is evident, but the 50 ms after onset is not. Half-rise times of 49 to 66 ms (F5) keep the effect small.

I would leave the other severities as they are.
