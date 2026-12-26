# Round 2 verification report, lee-2026-01

Cells are given as notebook.cell, counted from 0 in the current notebooks. The claims file has 29 claims. The attempt record has 29 outcomes: 24 reproduced and 5 partially reproduced. `docs/protocol.md`, `questions/lee-2026.yaml` and the transcripts are not in my directory.

## 1. Outcomes and assumptions

**I agree with all 29 stated outcomes.**

| Claim | Stated outcome | Basis |
|---|---|---|
| recorded-neurons | reproduced | 1.18; SDs match in the sample form only |
| figs1b-dark-active-fraction | reproduced | 1.21; 0.734 and 0.266 |
| fig1b-visual-example | reproduced | 1.24 |
| figs1c-tuning-stability | reproduced | 1.27; reading (a) only |
| fig1c-path-invariant-examples | reproduced | 1.30 |
| fig1d-same-turn-sequences | reproduced | 1.33; pooled and averaged, but only L15 on its own |
| fig1e-beyond-motor | reproduced | 2.5; now n 799, 0.985, 0.0794, all five seeds pass |
| fig1f-beyond-allocentric-place, fig1f-beyond-distance | reproduced | 1.37, 1.40; all seeds pass |
| fig1g-cross-path-decoding | reproduced | 1.43; L19 p 0.0091 to 0.0099 against a bound of 0.01 |
| fig2a-gain-examples | reproduced | 1.47; 7 of 8 |
| fig2b-tuning-location-preserved | reproduced | 1.50; corrected selection |
| fig2c-pii-correlated, fig2c-pii-lower-in-light | reproduced | 1.53, 1.56 |
| figs4a-cross-path-worse-in-light | partially reproduced | 1.59; L19 p 0.0055 to 0.0058 |
| figs4a-place-decoding-better-in-light | reproduced | 1.62 |
| figs4b-dimensionality-higher-in-light | reproduced | 1.65 |
| figs5b-motor-similar | reproduced (`assumed`) | 1.68; profile shape only |
| fig3c-multiplicative-vs-independent | partially reproduced | 3.7; median outside tolerance under all seeds |
| fig3c-multiplicative-vs-additive | partially reproduced | 3.11; median inside tolerance under one seed |
| figs6ab-consistent-across-animals | partially reproduced | 3.14; 31 of 32 |
| figs6c-three-way | reproduced (seed-sensitive) | 3.17; see below |
| figs7ab-ripple-modulation | reproduced | 4.6 |
| fig4a-distinct-coactive-subsets | reproduced (`assumed`) | 4.9, 4.10; criterion met, but no evidence for the claim |
| fig4d-ca1-predicts-v1 | reproduced | 4.13 |
| figs7c-vector-beats-mean | reproduced | 4.17 |
| fig4e-dark-active-enriched | reproduced | 4.20; depends on the comparison group |
| fig4e-dark-active-better-predicted | partially reproduced | 4.23; p 0.0172 |
| fig4f-predictable-more-path-invariant | reproduced | 4.26; depends on the comparison group |

**figs6c.** In round 1 I chose partial. I now agree with "reproduced", given the protocol rule the record cites: the claim's own seed decides, and the outcome is marked `seed_sensitive`. I cannot see the protocol to confirm that rule.

**Outcomes marked `assumed: true`**
- **figs5b:** the 0.5 bar is stated and reasonable for profile shape. It does not cover magnitude, and the record says so.
- **fig4a:** the assumption is stated, but it is not a reasonable test of "distinct", because the rule cannot fail. The outcome is acceptable only with the disclaimer now attached.

**Cuts not flagged.** The claims file lists the cuts in fig2a (five of eight), figs7ab (-0.1 to 0.1) and fig2c-pii-lower-in-light (more than half) as readings, not numbers from the paper. The record neither marks these outcomes `assumed` nor mentions the cuts in their notes. The readings themselves are reasonable.

**Places where the claims file does not match the paper**
- **figs6ab:** the criterion tests the additive model of the Methods, but supports the rule with "66% to 80%" from fig. S6B. Cell 3.14 shows that those percentages come from the tuning-curve additive model. I checked all 16 values in S6A and all 16 in S6B against the figure, and they match the notebook. The outcome does not change, since the fits also exceed one half in 16 of 16 against that model.
- **fig2a:** the claims file does not note that the legend's turn labels contradict the panel. The record does.

## 2. Sentences the outputs do not support

**Contradicted or not shown**
1. **README, Checks of the data:** "each notebook repeats its pooled results without L19". Notebook 4 prints no version without L19 for figs7ab (4.6) or figs7c (4.17). The record's "The notebooks now repeat the pooled results without L19" has the same problem.
2. **README:** "Decoding position with one map for both running directions is best when the spikes are moved by less than 0.25 s, in every rat and epoch used."
   - In 1.5, L12 dark is best at exactly -0.25 s (5.7 against 5.8 cm at zero).
   - The swap epoch, used in notebook 3, was not tested.
   - "Within 0.25 s, in the light and dark epochs" would be correct. Cell 1.6, "in every rat and epoch", also omits the untested swap epoch.
3. **Attempt record, figs6c deviations:** "The gain of the source path is moved with the light effect delta included … The paper's code moves it without delta; that variant is shown."
   - This is wrong for the reading that decides the outcome. Reading (c) in 3.17 uses the gain without delta, as the criterion says.
   - Conclusion 3.18 and the notes should also say that this outcome rests on the gain without delta, unlike fig3c and figs6ab.
4. **Finding 1:** "Nothing in the files marks the pairs." Cell 1.8 prints only region, probe, shank and spike overlap, so this is not shown.

**Overstated or incomplete**

5. **README:** "One V1 unit of 93 is locked to the mains". Cell 1.14 shows a power ratio of 1.72 against a chosen cut of 1.5, with no significance test. The summaries' "fires in step with the mains to a visible degree" (1.72, 4.28) has the same weakness.
6. **1.4 and README:** the head stays "within a few centimetres" of the track. This holds for the medians (0.6 to 1.6 cm). The 95th percentiles are 6.9 to 9.9 cm (1.3).
7. **4.11:** "These data show no distinct subsets beyond it." The checks show that this rule gives no evidence. They use three CA1 units with 33 to 87 ripple spikes, so they do not show that subsets are absent.
8. **4.21 and the record:** "a test with a chance level near 5%". The units come from the shuffle within runs of 10 ripples. The measured 4.2% (4.14) belongs to the full single-order shuffle. The chance level of the block version is not printed.
9. **Record, fig4e-enriched:** "The predictable units have the higher fraction in every rat." This is true against all other units only. Among modelled units the order reverses in L14 (0.826 against 0.878) and L19 (0.790 against 0.824) (4.20).
10. **4.27 and the record, fig4f:**
    - "Without L19 p is 0.0024" does not say that this misses the 0.001 bound.
    - The stricter-test variant among modelled units (p 0.027, 4.26) is left out, although the matching variant is reported for fig4e.
11. **1.15:** the effect of dropping the duplicates "is shown where units are pooled". It is not shown for figs1b, figs1c, fig1d, fig1g, fig3c, figs6c or fig4d, among others. The summaries' "where it was tried" is correct.
12. **3.8, code comment:** "The one choice that differs from the authors' at the claim seed is the ridge". Only the ridges are compared. The authors' number of splines is not printed.

I found no other unsupported sentence in the "Result" conclusions, summaries, README or notes. The README table agrees with the notebook 4 summary.

**My round-1 reasons in the record.** They are stated in my words or fair condensations, and the figs6c disagreement is recorded as such. Two omissions matter slightly:
- fig4d drops my caveat that the drift strength in my simulation was my own choice.
- fig1e drops my statement that the stricter count passes under all seeds.

The cell numbers in those reasons refer to the round-1 notebooks and no longer match. The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1, fig4a circular | Resolved by disclosure and a control (rule met in 20 of 20 unrelated runs, 4.10) |
| 2, fig4e and fig4f comparison group | Disclosed; the dependence remains |
| 3, fig4d chance level and drift | Resolved: chance is 9.5%, and drift-preserving controls give 45.9% to 49.0% (4.14) |
| 4, figs6c seed rule | Resolved, subject to the protocol text |
| 5, delta | Resolved: 32 of 32 without delta under all seeds (3.14) |
| 6, ridge | Partly resolved: the requested run was added, and a gap remains |
| 7, figs4a unit selection | Resolved by disclosure |
| 8, motor magnitude | Resolved (1.68) |
| 9, fig1e selection | Resolved: n 799 against 796 |
| 10, fig2b counts | Resolved: an error was found and fixed, giving 2213 profiles from 767 neurons |
| 11, L19 noise | Mostly resolved; see sentence 1 above |
| 12, `scored` docstring | Resolved |
| 13, fig2a legend | Resolved in the record |
| Ripple settings | Resolved as a finding (4.4) |

**What remains that bears on a conclusion**
- **fig4e-enriched and fig4f:** both outcomes hold only when the 270 never-tested units count as not predictable. Among modelled units, p is 0.28 and 0.10. The fig4e criterion was amended with both p-values known, and the claims file's `checks` still does not record it.
- **fig3c:** the ridge does not fully explain the missed medians.
  - With the authors' ridges and their gain without delta, the medians are 0.058 against their 0.068, and 0.761 against 0.914 (3.8).
  - "The missed median reflects an unstable hyperparameter" is therefore only part of the explanation.
  - In L14 the ridges already agree, yet the medians are 0.068 here and 0.087 for the authors. A different number of splines is one possible cause. L14 has 25 at the claim seed and 40 at every other seed (3.4). Printing the authors' choice would help.
- **fig4d:** with a single permutation order, 48.0% of units are predicted, below the claim's tolerance. This is disclosed.
- **fig4e-better-predicted:** without L19, p is 0.13. This is disclosed.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, duplicate units** (`1_tuning_and_decoding.ipynb`, output `finding-duplicate-units`, cell 1.8). The named cell exists and shows the numbers stated:
- **L14 units 0 and 144:** 98.7% and 99.1% of spikes shared within 0.1 ms, 64.7% at the identical time, shanks 0 and 1 of probe 0.
- **L12 units 131 and 142:** 80.4% and 72.2% shared, same shank.
- **Chance:** 0.03% and 0.20%.

**Rating**
- **L14 pair:** `critical` is right. It is one unit deposited as two, on different shanks, and a user would not notice. The practical effect here is small, since dropping one unit changed no outcome where it was tried.
- **L12 pair:** I would rate it `major`. With 72% to 80% overlap on one shank it looks like a sorting split or contamination, not a unit deposited twice. It fits better with finding 2.

**Corrections needed**
- "Nothing in the files marks the pairs" is not shown by the cell.
- 0, 144, 131 and 142 are row positions in the units table, not sorting unit ids. The rest of the entry names cells by sorting id, so a reader could look up the wrong units. The finding should say which numbering it uses.

The finding gives no `versions` or `fixed_in`, so there is nothing to check there. I would not raise any other finding to `critical`.
