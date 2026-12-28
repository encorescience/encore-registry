I've written `claims/ramachandran-2026.yaml` with 33 claims, and the quote checker passes with 0 problems. Nothing is committed.

**Text read**
- The version of record, open access through Europe PMC (PMC13402670), with the full main text, figure legends and Methods.
- The publisher's supplement PDF (ESM1), read as extracted text. I also looked at the pages for Supplementary Figs 2, 3 and 5 as images, after installing PyMuPDF into the temp directory to render them.
- The PDF of the main article was not supplied, so Figures 1 to 7 were read from their legends and the Results only. No claim needed the figures themselves.
- The paper links no code (it mentions custom MATLAB code and FieldTrip), so I read none.

**Counts**
- **Quotes:** all 33 claims have one; none is `inferred`.
- **Statistics:** 15 entries across 9 claims. Most are Kruskal-Wallis, post hoc Wilcoxon (Bonferroni) and two-way ANOVA results, as printed bounds. The Pearson r values of 0.9991 and 0.9878 come with no p-value, so they are under `expected` instead.
- **Criteria:** all 33 claims have one.
- **Expected values:** 8 claims have them: the simulation numbers, the r values, the 24 RSU / 17 FSU counts, and the temperatures.
- **Data:** one claim (the ARF to spike-rate correlation) is `with_inputs`, using the ARF values printed in the paper.

**Details the paper leaves open, and the readings named**
- **Cell-type clustering:** K0, the dataset's own labels if it has them; K1, k-means per recording; K2, k-means over all units pooled.
- **Trials:** the Methods say 505 per recording, the legends "over 500". T1 uses trials 6 to 505, T2 all 505.
- **Windows:** 67, 201 and 268 ms don't fall on the 35.7 ms bin edges. W1 counts spikes in the exact window; W2 uses the PSTH bins that overlap it.
- **Bonferroni level:** B1 is 0.05 divided by the number of pairs; B2 is the printed p < 0.005.
- **Which sham:** S1, the sham tied to the series or day; S2, all shams pooled.
- **Two-way ANOVA model:** A1 includes the interaction (type II); A2 has main effects only.
- **"Pressure was a significant factor"** in the DC and PRF series: no test is named. P1 is a two-way ANOVA, P2 a Kruskal-Wallis on pooled units; the response type is open too.
- **Delayed panel cited for 30 Hz:** the text points to Figure 4H, the FSU delayed panel, inside an RSU passage. D1 reads it as FSU, D2 as RSU.
- **Correlation window:** R1 uses time-locked responses, R2 delayed.
- **Wording read as a reading:** "nearly every", "30% and 60% significantly higher", "RSU preference", "both RSU and FSU", and "prominent" spectral peak each have a named reading.
- **No test in the paper:** the sham's lack of response (Z1/Z2), the absence of a cumulative trend across trials (Y1/Y2), and the SNR definition (N1/N2).
- **Thresholds I set:** a few criteria use thresholds the paper doesn't give (artifact ratio, linear-fit r, Spearman rho). Each is labelled in the file as a choice made here.

**Missing from the paper that some claims need**
- Simulation output: Sim4Life's model and results are not deposited, so the Figure 2 claims are testable only if that output turns up.
- Data that may not be in the dandiset, whose title names the flexible electrode only:
  - the rigid-electrode recordings (Fig. 1G–J, 1M, 1N);
  - the six weeks of signal-quality recordings (Supp. Fig. 1C);
  - the temperature-probe data (Supp. Fig. 5).
- Sham parameters and how sham recordings map to the series.
- Which recording is the "representative" one in Figure 7A.
- The Methods give a 300 µs tone-burst duration for 30 Hz with 0.6% duty cycle; that combination works out to 200 µs. I noted this in the header; no claim depends on it.
