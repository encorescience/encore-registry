**Verifier report, round 3: Fiorilli et al. 2024 (bhae002) on EBRAINS AM91-2D v1**

The claims file has 36 claims, and the attempt record gives an outcome for each of the 36. Only one outcome carries a `proposed` change: fig3e-v2l-touch-suppresses-light. I reviewed that one and nothing else.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig3e-v2l-touch-suppresses-light | not_reproduced (from partially_reproduced, `assumed: true`) | Yes | — | See below. |

**1. The numbers come from the data.**
- Cell 45 aligns VT trials on the light onset (`vita.light_onset`: `visual_start` in VT trials, the start of sampling in V and T trials, which is the same as the light in V trials). It uses this alignment both to select the light cells and for the AUROC of VT against V. It runs 1000 permutations and a two-sided 95% interval, with p0 = 0.025 per direction and Bonferroni over 4.
- The outputs are exactly the figures in the proposal:
  - **V2L suppressed:** 2 of 33 by spike count (6.1%, Z = 0.86, p×4 = 0.78) and 3 of 37 by convolved rate (8.1%, p×4 = 0.42).
  - **V2L enhanced:** 3.0% and 5.4%.
  - **HPC suppressed:** 23.1% (p×4 = 0.16) and 18.8% (p×4 = 0.19).
  - **HPC enhanced:** 7.7% and 12.5%.
- None of these is significant.
- The selected cells come from cell 37's light-onset fig3d run. The 33 and 37 cells match the start-of-sampling selection (cell 43), as they should, because V > T does not change when VT trials are realigned.
- In the files the light follows the start of sampling in 510 of 780 VT trials, by up to 0.728 s (95th percentile 0.40 s; cells 3 and 10).

**2. The reading was not chosen to reach the result.**
- The paper supports the light-onset window directly:
  - The Results, paragraph 3, say responses were "initially quantified within the first 0.2 s after light onset".
  - The Fig. 3 legend says "Multisensory trials are aligned to the light onset" and gives the window as "the first 0.2 s after the light onset".
  - The Methods sentence ("200 ms after the start of object sampling, thereby including the light and tactile onsets") means the window to contain the light. That fails in about two thirds of VT trials in these files.
- I raised this reading in round 2. Adopting it turns a partial success into a failure, so it does not favour the attempt.
- The same alignment gives a stronger result for fig3d-light-onset-v2l-hpc (cell 37). So it is not being applied selectively against this one claim.

**3. The criterion is applied as written, with one gap that does not change the outcome.**
- The criterion asks for significant V2L suppression and the other three proportions not significant, "under one combination of readings". Cell 45 runs only p0 reading (a), 0.025 per direction. Reading (b), half the surrogate fraction, is not run under the light-onset alignment.
- In the start-of-sampling run (cell 43) the surrogate two-sided fractions are 0.046 and 0.049, so (b) is 0.023 to 0.0245. That run gives practically the same Z and p as (a).
- With 2 of 33 and 3 of 37, no p0 that close to 0.025 can bring V2L suppression near corrected significance.
- Under the light-onset reading, then, no combination meets the criterion.
- The percentages are also outside tolerance (V2L suppressed 6.1 or 8.1 against 10.9 ± 1.09).

**4. Caveats that do not change the outcome.**
- **One seed only.** The light-onset reading was run under the claim's seed alone. In the start-of-sampling reading, V2L suppression varied little over five seeds (37.8 to 40.5% convolved, 33.3% by count; cell 43). A change from 2 of 33 to a significant count is therefore very unlikely.
- **Measured values not updated.** The record's `measured` values (33.3, 0.0, 30.8, 0.0) are still from the start-of-sampling reading. If the change is accepted, they should become the light-onset values from cell 45: 6.1, 3.0, 23.1 and 7.7 by spike count.
- **Notebook text still gives the old outcome.** Cell 46 still says "Result: partially reproduced, resting on the window after the start of sampling". Cell 36 still cites the start-of-sampling sentence to "Results … paragraph 3"; it is in the Methods. Both are now out of step with the record.

**Where the claims file misreads the paper** (reported, not corrected): the criterion for fig3e, and the one it depends on (fig3d), equates "the start of sampling" with "light onset". It does not say that the Results and the Fig. 3 legend put the window after the light onset, with VT trials aligned to it. In these files the two times differ in most VT trials, and for this claim the difference decides the outcome.
