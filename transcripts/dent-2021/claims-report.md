I wrote `claims/dent-2021.yaml`. It has 11 claims, all 11 with quotes. `tools/claims_check.py` found 0 problems.

**Text read:** the published version of the paper, open access from Europe PMC (PMC8478188). It includes the Methods, Results, Discussion, Conclusion and the legends of Figures 1 to 3. The paper has no supplement and links no code: the analysis ran in an unpublished Matlab program and in SAS 9.4. No PDF was supplied, so I did not see Figures 2 and 3. No claim needs a value from them, because the paper prints no condition means, only F statistics and p-values.

**Claims:**
- **Statistics:** 7 claims carry them, each an F and p-value from the 3x4 repeated-measures ANOVA. They cover the visual-condition main effect on AP RMS, AP velocity, ML velocity and AP coherence at 0.1 Hz, and the music main effect on AP RMS, AP velocity and ML velocity.
- **Expected values:** those same 7 F values, each with the default 10% tolerance.
- **Criteria:** all 11 claims have one. Four are claims of absence:
  - no other effects on the ML measures or on sway area;
  - pairing the 0.1 Hz music with the 0.1 Hz scene motion gave no extra sway;
  - 0.25 Hz music swayed people no more than unmodified music or no music;
  - music had no effect on coherence.
- The paper's degrees of freedom show an uncorrected repeated-measures ANOVA on all 28 subjects, so the file fixes that.

**Details the paper leaves open, and the readings named:**
- **Filter direction:** single pass or zero phase. I used zero phase as a standard choice, since it can't change the outcome.
- **Average velocity:** read as mean absolute velocity, the standard measure. A signed mean is not a plausible reading.
- **RMS:** each 10 s interval taken about (a) its own mean or (b) the whole-trial mean.
- **Sway area:** (a) the 95% prediction ellipse, as in Duarte's code, or (b) the 95% confidence ellipse.
- **Coherence reference signal:** (a) a sinusoid at the stimulus frequency or (b) the recorded stimulus. It is also unclear what reference applies in trials without that stimulus.
- **Coherence estimator:** (i) Matlab `mscohere` defaults or (ii) 20 s Hamming windows with 50% overlap, with the value taken at the frequency bin nearest the stimulus.
- **Bonferroni post hoc:** (a) paired t-tests on each subject's averages over the other factor, or (b) SAS's built-in adjusted comparisons using the ANOVA's pooled error term. The set of comparisons corrected for is also unstated; I read it as all six pairs of music conditions.
- **"Compared to the other auditory conditions":** (a) the 0.1 Hz music condition has the highest mean, or (b) it is significantly above each of the other three in post hoc tests.

**Missing from the paper:**
- **Hypothesis claim:** no test is named for the main hypothesis (matched music adding to sway), and no interaction is reported for the AP measures. I read the test as the visual-by-music interaction and show post hoc comparisons as a variant.
- **Which conditions are compared:** the Discussion names unmodified and 0.25 Hz music, while the abstract names unmodified and no music. The variant shows all three.
- **Coherence claim:** the "no effect of music on coherence" statement has no reported test; I read it as the music main effect.
- **Contradiction:** the Conclusion attributes the 0.1 Hz music effect to the scene-motion trials, which contradicts the Discussion's "regardless of the visual condition". I treated it as interpretation and wrote no claim for it.
- **Not in the text:** a data availability statement and the reference list, so reference 15 (Duarte and Zatsiorsky) can't be identified exactly.
