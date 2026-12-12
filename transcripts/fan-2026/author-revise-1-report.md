I've finished the round-1 revision. One outcome changed: **figs5a is now partially reproduced** (it was reproduced), which is the outcome the verifier gave. The entry was re-run with `python tools/entry.py all entries/fan-2026`, all three notebooks passed, and `check` reports 0 errors. Nothing is committed.

**Outcomes:** 27 reproduced, 6 partially reproduced, 5 not reproduced, 3 blocked.
- **figs5a:** the two readings the paper's wording allows for which PCA time points to use give different outcomes. All frames gives p = 0.060 (0.060 to 0.082 over five seeds). The 1–4 s baseline plus 0–10 s gives p = 0.048 (0.034 to 0.057). The code's window gives p = 0.000. The ratio is above 1 under every reading, so the trend holds but the "not significant" part holds only in part.
- **fig3a stays not reproduced and seed-sensitive.** With the full 1,000 permutations, the four extra seeds give 0 significant sizes each (smallest p 0.058). Only the claim's own seed gives 3, and that seed decides the outcome. It now holds under that seed alone.

**Added or corrected, point by point:**
1. **How the neurons are selected (point 1).** I couldn't run MATLAB, so the comparison against the paper's own MATLAB code that the verifier asked for is still missing. In its place:
   - The helper quotes MathWorks' documentation: a numeric within-subject factor given as a model string is read as "the constant and the uncentered Time term."
   - A new cell shows the helper gives exactly that documented test on four synthetic cases and one real neuron. The centred and categorical readings give different p-values.
   - The choice now rests on the control mice's false-positive share: 2.90% under the code's reading against the paper's 2.88%, 5.83% centred, 19.42% categorical. For figs1a this is partly circular, since that share is one of the values it is judged on, and the record says so. It is still recorded as an assumption.
2. **fig3a (point 2):** the four extra seeds now use 1,000 permutations, and fitcdiscr's documented handling of the singular covariance is quoted in the helper.
3. **figs5a (point 3):** changed as above.
4. **Same-condition selection on every claim (point 4).** This is the stricter selection variant under which all figs1a counts fit. A new section of the main notebook and a new notebook, `decoding_variants_fan_2026.ipynb`, run every tested claim on it. Neither decides an outcome. All decoding outcomes stay the same. Three other outcomes would change under it, and each claim's notes say so:
   - figs5a: dispersion p = 0.005, not reproduced.
   - fig3j: angle p = 0.078, not reproduced.
   - figs3ef: the dynamic-range test becomes significant (p = 0.031), partially reproduced.
5. **Post hoc tests (point 5):** a pooled-error variant now sits beside the per-bin paired tests. It changes no branch of figs7di.
6. **fig2h repeated-measures reading (point 6):** stated as an arbitrary pairing and kept as a variant only.
7. **Data-check bug (point 7):** the first-selective-bin line now prints "no bin" for the two mixture experiments where no bin passes 5%. Before, it reported −5.0 s.
8. **Session choice (point 8):** I added counts with the flagged sessions left out. Phasic palatability falls to 164 of 860, further from the paper's 247, so session choice does not explain the count gaps. The count finding now says this.

The round is recorded under `verifications` with all 41 claims. Each has the verifier's reason in its own words and my response.

**Not done:**
- No MATLAB check, for the reason above.
- No questions added to `questions/fan-2026.yaml`: the verifier reported no place where the claims file misreads the paper.
- No findings review: round 1 doesn't do one, and no finding is rated critical.
- The same-condition variant runs only under each claim's own seed, not five seeds, and the categorical and centred readings were not carried into the population analyses. Their control shares already show those readings are not the paper's selection.

Sources:
- [MathWorks, RepeatedMeasuresModel.anova](https://www.mathworks.com/help/stats/repeatedmeasuresmodel.anova.html)
- [MathWorks, fitcdiscr](https://www.mathworks.com/help/stats/fitcdiscr.html)
- [MathWorks, ranova](https://www.mathworks.com/help/stats/repeatedmeasuresmodel.ranova.html)
- [MathWorks, fitrm](https://www.mathworks.com/help/stats/fitrm.html)
