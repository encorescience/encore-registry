**Round-2 verification: Fan, To & Sciolino 2026 on DANDI:002009 (attempt fan-2026-01)**

Counts are from `fan-2026.yaml` and `fan-2026-01.yaml`. There are 41 claims and 41 outcomes: 27 reproduced, 6 partially reproduced, 5 not reproduced and 3 blocked. This matches my round-1 outcomes claim for claim. Cell numbers below are notebook cell indices, counted from 0; "decoding" means `decoding_fan_2026.ipynb` and "variants" means `decoding_variants_fan_2026.ipynb`.

## 1. Outcomes and assumptions

I agree with all 41 stated outcomes.

- **figs5a:** now partially reproduced. That is my round-1 outcome, and the author's correction of my p-values holds. The figs5a cell (38) prints p = 0.060 for all frames and 0.048 for baseline+10s. My 0.057 and 0.049 came from the fig2fg cell (34), which runs under a different seed.
- **fig3a:** I agree, but only because the protocol lets the claim's seed decide. With the full 1,000 permutations, the four further seeds now give 0, 0, 0 and 0 significant sizes (decoding cell 8; smallest p 0.058). So "not reproduced" rests on one seed in five, and `seed_sensitive: true` is the right flag.

Every tested outcome is marked `assumed: true`, and each states its assumptions:

- **Time-factor reading (all tested outcomes):** the selection ANOVAs read time bin as the code's numeric TimeBin. This is reasonable as now argued.
  - Cell 11 shows the helper reproduces the test MATLAB documents for a numeric within factor, on four synthetic cases and one dataset neuron.
  - It is still not a run of MATLAB: it checks that the helper matches the author's reading of the documentation, not what `ranova` actually does.
  - The justification from the control false-positive share (2.90% against 2.88%; cell 20) is sound, and cell 20 now says it is partly circular for figs1a.
- **PCA window (PCA claims):** read as all 151 frames. This is reasonable, and the claims file names it as one of two readings.
- **Decoder (decoding claims):** the "mingamma" limit, now backed by quoted `fitcdiscr` documentation. This is reasonable.
- **Seed permutations (fig2c, fig3fg, figs8 decoding):** the four further seeds use 150 permutations instead of 1,000. This is stated as a deviation, and it decides nothing.

## 2. Statements the printed numbers do not support

**Same-condition variant: the count of changed outcomes is wrong.** The README says this variant "would change three outcomes (figs5a, fig3j, figs3ef)". Cell 113 ("So three outcomes of this notebook depend on…") and the Summary in cell 115 ("It leaves all outcomes but three as they are") say the same.
- Under that variant, every figs1a tolerance is met (cell 19: 20.57%, 23.82%, 20.04%, control 3.01%; counts 269, 116, 100; p ≤ 6.3e-51).
- Cell 108 says as much ("every figs1a count is within tolerance").
- So figs1a would become reproduced: four outcomes change, not three.

**Summary, cell 115, on the PCA readings:** "the other readings are shown, and they change the outcome only for figs5a (dispersion p = 0.048 and 0.000 under them)". The 0.000 is from the code window, so the sentence counts the code window among the readings. Under the code window, two more outcomes change:
- figs3ef: DR ratio significant, p = 0.014 (cell 76), so partially reproduced.
- fig4gjm-flexible: mixture DR significant, p = 0.005 (cell 91), so five of six, partially reproduced.

**README table row "Share of LC-modulated neurons … Partially reproduced (shares match, some counts do not)".** This is false for figs1b (cell 97): the palatability share is 12.40% against 9.66 ± 2.04, and the control share is 5.88% against 5.02 ± 0.5.

**Attempt record, fig2h notes:** "the claim holds under the legend's test and the main window only". Cell 47 shows it also holds under the baseline+10s window: N p = 0.0336, C 0.0095, Q 0.0008, S 0.385.

**Cell 42 (figs4a):** "Under every reading … no pair without sucrose is [significant] … Under the code's window N-Q also reaches significance under some seeds". Two problems, both in cell 40:
- The sentence contradicts itself: it says "every reading", then makes an exception for the code window.
- With the code window and the Euclidean distance, N-Q is significant under all five seeds and both tails.

**Cell 92 (fig4gjm-flexible):** "p <= 0.002 under all seeds and readings". Cell 91 prints p = 0.003 for the sucrose code window, seed 3. This is trivial.

**Cell 87 and the fig4fil record notes:** they report the palatability absence as holding, but do not say that it fails under the code window (r = +0.119, p = 0.0196; cell 86). The outcome is unaffected.

**Everything else checks out.** All other "Result:" sentences, the Summary sections, the README and the record notes match the printed outputs.

**My round-1 reasons are stated fairly.** The `verifications` block gives them as I wrote them, with the relevant numbered problems attached to each claim. They are faithful.

## 3. Round-1 points

**Resolved:**
- 2: the further fig3a seeds now run with 1,000 permutations.
- 3: figs5a is now partially reproduced.
- 4: the same-condition variant is run on every claim (cells 108–113 and the variants notebook).
- 5: a pooled-error post hoc variant is added; it changes nothing.
- 6: the RM pairing is now stated as arbitrary and as a variant only.
- 7: the first-bin output now prints "no bin" (cell 7).
- 8: counts with the flagged sessions left out are added (cell 14). Session choice does not explain the count differences.

**Partly resolved:** point 1. The documented MATLAB reading is quoted and matched (cell 11), but MATLAB itself was not run. The populations are still not the paper's: 1377 against about 1186 stimulus-discriminative neurons, and 289 against 247 modulated.

**Still open and bearing on a conclusion:**
- (a) The time-factor assumption that every outcome rests on (above).
- (b) fig3a's "not reproduced" rests on the claim's seed alone, while four other seeds at 1,000 permutations give 0 significant sizes.
- (c) The same-condition variant would change four outcomes (figs1a, figs5a, fig3j, figs3ef), not three, and the README, cell 113 and cell 115 need correcting.
- (d) Cell 115's statement that the other PCA readings change only figs5a is wrong if the code window counts, as its own parenthetical implies: figs3ef and fig4gjm-flexible change too.

## 4. Critical findings

No finding in the attempt record is rated `critical`:
- Finding 1 is `major`.
- Findings 2 and 3 are `minor`.
- Findings 4–8 carry no severity; they are about the paper.

I have nothing to rerate.
