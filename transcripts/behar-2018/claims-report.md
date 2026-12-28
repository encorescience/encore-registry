I wrote `claims/behar-2018.yaml` with 23 claims. The quote checker passes with 0 problems. Nothing is committed.

**Text read:** the version of record (Europe PMC, PMC6083004, JATS flattened), with its supplement: legends of Figures S1 to S4 and Tables S1 to S3. No PDF was supplied, so I saw no figures, only their legends and the sentences that cite them. The paper links no code, so I read none.

**Claims:** 23. 21 have quotes; the other 2 are marked `inferred` because their numbers appear only in Table 1 and Tables S1 to S3. 0 have statistics, because the paper reports no test, confidence interval or goodness of fit anywhere. All 23 have criteria. Tolerances are 10% of the reported value; counts of records and windows are held exact.

**Data:**
- The human claims (`table1-human-database`, `human-bands`) are `data: elsewhere`, on PhysioNet nsrdb.
- Every band claim for the animals is `with_inputs`, because the paper sets the peak height threshold on the human data.
- The body-mass laws need typical body masses from Noujaim et al. (2004), which the paper does not print.

**Details left open, with the readings named:**
- **Peak height threshold:** neither its value nor the rule for choosing it is given. (a) Tune it so the human cutoffs match the paper's; (b) tune it to the Task Force human bands. Reading (a) makes the human claim close to circular, and the criterion says so.
- **Welch settings:** (a) MATLAB default (8 Hamming segments, 50% overlap); (b) SciPy default (256-sample Hann segments, 50% overlap).
- **Resampling:** cubic spline or linear interpolation. No detrending; mean removal is shown as a variant.
- **GMM fit:** (a) EM on the pooled peak frequencies; (b) fit to the histogram counts.
- **Where two Gaussians intersect:** using the weighted or the unweighted densities.
- **The 95% RR interval:** 2.5th to 97.5th percentiles, on the RR or the NN series.
- **Table 3 power ratios:** the rows sum above 100%. (a) Median of per-window ratios; (b) mean; (c) median with a different total-power range.
- **Dominant peak in Figure S2:** the PSD maximum in the band, or the highest detected peak.
- **"Correlated" in Figure S2:** no test is given. Pearson p < 0.05 or |r| ≥ 0.5; neither is the paper's, so the outcome rests on the choice.
- **Mouse LF/HF "minimal overlap":** overlap area of the two densities, or separation of the means in units of summed SD.
- **Unit of body mass:** kg is the reading. It changes the coefficients but not the exponents.
- **"About -1/4" and "about -1/8":** read as the nearest multiple of -1/8, which matches how the paper itself counts its exponents.
- **Moving-average window placement:** a standard centred window.

**Missing from the paper:**
- The flattened text garbles the Figure 3D to F Gaussian-mean power laws. I read the G_VLF coefficient as 0.0027 and the G_HF exponent as 1.13 (printed "113"). Both agree with Table 2, but without the PDF I could not confirm them.
- The paper gives no peak threshold value, no body-mass values and no code.
