I wrote `claims/self-2013.yaml` with 22 claims, and the quote checker passes it with no problems. Nothing is committed.

**Text read:** the version of record (a PDF supplied by a person, extracted to text), with its Experimental Procedures and the full supplement: Figures S1 to S5, the Supplemental Data on orientation tuning and eye position, and the Supplemental Experimental Procedures. The paper links no code, so every method comes from the Methods, the figure legends and the supplement. The PDF could not be rendered in this environment (no poppler), so no figure was read from it.

**Counts:**
- 22 claims, all with quotes: 1 link claim checking the recording counts (43 penetrations, 590 center sites, 310 edge sites, 27 matched) and 21 findings.
- 27 statistical values recorded, mostly mixed-model F tests, plus two-way ANOVAs, a repeated-measures ANOVA, a correlation and a paired t test.
- 21 claims have a criterion (all but `behavior-accuracy`); 13 have expected values with tolerances.

**Details the paper leaves open, and the readings named:**
- **Visual latency:** either fit per site and then average within each compartment, or fit the compartment-averaged response. The fit window is not stated; I used 0 to 300 ms with 0 to 200 ms as a variant. Starting values aren't given either. A fit with no positive earliest Gaussian counts as "not measurable" and is dropped. "10 to 15 ms later" is read as superficial minus layer 4c, or superficial minus deep.
- **The F tests with one numerator degree of freedom (center and edge FGM):** either the figure-versus-ground effect in a model with condition and compartment, or a test of the intercept (FGM against zero). The population average is taken over sites, over penetration means, or as the model estimate.
- **Edge FGM window:** 100 to 300 ms (the paper's FGM definition) or 50 to 100 ms. Edge responses are normalized by the edge-block catch trials, with the center-block catch trials as a variant.
- **Edge versus center model:** read as position by compartment fixed effects with a random intercept per penetration.
- **Example penetrations (Figure 3):** not named, so they are found by their trial counts. The window is 100 to 300 ms or 0 to 300 ms; the MUA is normalized or raw.
- **Per-site t tests:** two-sided or one-sided.
- **"46% and 28% stronger":** ratio of the means, mean of per-site ratios, or ratio of compartment means.
- **Post hoc tests:** "layer 4" means 4c alone or 4c plus 4ab; tests run on both monkeys pooled or on each monkey.
- **Orientation index for the control analysis:** the formula is lost in the extracted text. It is read as a normalized difference, on normalized or raw MUA. The 1045 error degrees of freedom imply more units than the center sites, so center sites only and center plus edge sites are both run.
- **Orientation index for Figure S1E:** the stated ratio conflicts with the legend's "lower means weaker", so both directions are named.
- **Threshold for the first CSD current (Figure 2E):** 33%, the paper's threshold for CSD latency, with 20% and 50% as variants.
- **Depth of "layer 1":** taken as 0.9 to 1.1 mm above the reversal.
- **Behavioral accuracy:** pooled over sessions or averaged per session.
- **Eye-position stratification:** the random removal of trials is reported over 20 seeds.

**Missing from the paper:** nothing a claim needed. Three caveats remain:
- The CSD formula is garbled in the extracted text and was read as the standard second difference with h = 200 µm and σ = 0.4 S/m.
- Some claims can only be tested if the dataset holds trial-level data: behavior, eye position, and the per-trial LFP needed for the cluster resampling.
- The visual-latency claim has its expected value written as 12.5 ± 4 ms, but its criterion says the range rule applies (9 to 16.5 ms).
