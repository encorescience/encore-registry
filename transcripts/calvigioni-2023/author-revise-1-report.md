I went through all ten points in the round-1 report. No outcome changed. `python tools/entry.py all entries/calvigioni-2023` passes (671 s) and `check` reports 0 errors. Nothing is committed.

**Outcomes**
- **fig4e-opto-modulation-genotypes:** I kept it as reproduced, marked seed-sensitive, and recorded the verifier's disagreement (it would give partially reproduced). The protocol judges an outcome under the claim's own seed and marks it seed-sensitive when the five seeds disagree. Two new outputs back this up:
  - With every light train in the regressor, the light part holds under all five seeds (Npy p = 1.0 each time).
  - Across seeds the Npy negative-unit count swings from 11 to 39, which fits the verifier's explanation of why the result flips.
- **fig4jl-pl-esr1:** still reproduced, but now marked as resting on an assumption. The verifier was right that unit counts matter:
  - The decoding gain at a common 55 units still ranks PL first.
  - The state-mode shift per unit, or at a common unit number, does not rank PL first. Under those readings the Esr1 part fails.
  - The outcome rests on summing the projection over units, which is how the claims file words it. The code's own per-region outputs also rank PL first for Esr1.
  - I added a deviation and a new `methods_unavailable` finding asking the paper's authors how they scaled this measure.

**Corrections**
- **The indexing bug (point 1) was real.** The code's `tmu` indices are 0-based, and the code's other scripts read them the same way. With the subtraction removed:
  - The code's unit lists overlap ours with Jaccard 0.52 to 0.95.
  - Our tuning scores agree with the code's (median r 0.88 to 0.92 per regressor). Before the fix they looked unrelated.
  - The code's own tuned flags give exactly the paper's Ctl and Vglut2 counts. On the same units ours give fewer positive units, so the gap in fig4g-tuned-unit-counts comes mainly from which units we call tuned, not from the data.
  - The code-outputs-link outcome stays not reproduced, because the per-genotype counts still miss.
  - I rewrote the `code_mismatch` finding, which had rested on the bug. It keeps its place in the list so the numbering is unchanged.
- **Session rate (point 2):** I tried two other ways of computing the rate used to pick the GLM units: scaling ours by the code's 0.96 ratio, and using the code's own rates. Ctl, Npy and Esr1 stay outside tolerance for both the link and fig4g-glm-units. A new `fitted-sets` cell runs fig4e, the tuning claims, ed8r and fig4h on these unit sets and on the code's own lists, and none of their outcomes changes.
- **Other additions:**
  - fig4k now has a variant with whole-trial folds, z-scored on training data only; it still meets the rule.
  - fig4i now has a variant testing separation at each time point; the blocks keep one order at all 102 time points.
  - I removed the dead `or True` logic; no number changed.
  - Notes, conclusions, summary and README are updated to the new numbers, and round 1 is recorded under `verifications` for all 33 claims.

**Questions for a reader:** I created `questions/calvigioni-2023.yaml` with the four places the verifier said the claims file may misread the paper (fig4i part ii, ed8o reading a, ed9no's bound, ed9bg's rule). For fig4i and ed8o, the paper's reading would change the outcome.

**Not done**
- I did not revisit the fig4h clustering features (PCA scores against normalised loadings). The MATLAB clustering code was not part of this check, and the claims file's method was followed.
- I did not re-run fig4e under its own claim seed. Its tuning test reuses the seed of fig4g-opto-tuning-score, as before, and that remains a recorded deviation.
