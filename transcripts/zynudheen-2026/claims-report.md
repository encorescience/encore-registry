I wrote `claims/zynudheen-2026.yaml` (not committed). The quote checker reports 15 claims, 15 quotes, 6 statistical values and 0 problems.

**Text read.** The version of record:
- the open access JATS text from Europe PMC (PMC13531775), with the main text, Methods and figure legends;
- the text of the publisher's PDF, for the displayed equations the JATS text lacks (the contrast formulas and model Equations 1 to 10);
- the supplement (DataSheet1.pdf: Figures S1 to S3, Tables S1 and S2).

There was no tool to render PDF pages, so no figure was opened and no value comes from a figure. The paper links no code: the analysis and the model were done in MATLAB and neither is published. All method details therefore come from the Methods, the figure legends and the supplement.

**Claims.**
- **Counts:** 15 claims, all with quotes. 4 claims carry statistics:
  - Fig 4B: a Friedman test (p < 0.001) and Tukey-Kramer comparisons (p = 0.6273, p = 0.0005, and p < 0.05 / p < 0.001 from the legend).
  - Fig 5B and 5C: Friedman tests, p = 0.3711 and p = 0.1489.
  - Supplementary Table S2 (depth) and the main-text counts carry expected values, not tests.
- **Criteria:** all 15 have one, and 12 test the recordings.
- **Model claims:** the remaining 3 are about the model (Supplementary Figure S2, Figure 7, Figure 8). They are marked `data: elsewhere` because they use no recorded data and the model code is not deposited.

**Details the paper leaves open, with the readings named:**
- **Kernel width (K):** the alpha kernel's width is not given. Readings: the width chosen by the cited Nawrot et al. (1999) method, with fixed 20, 50 and 100 ms widths as a check. The fixed widths are my choice.
- **Response test (R):** either the mean rate over 0 to 0.4 s exceeds 5σ (the Methods), or the rate crosses 5σ at any time in that window (the Figure 2E legend).
- **AUC window (A):** either 0 to 0.4 s after stimulus onset (the Methods), or 0.4 s starting at the threshold crossing (the Figure 2 legend).
- **Bimodal count:** 11% of 140 gives about 15 units, but the Methods give 15 used plus 3 excluded, which is 18.
- **Units with a compound response:** a unit may count if it responds to either compound, or only to the compound containing its own element.
- **Which contrasts enter:** the 70 unimodal contrasts are more than the 57 units, so they are per unit and stimulus set. Three readings are named for which unit-set pairs enter. For bimodal units, the readings are all sets or only sets whose compound evoked a response.
- **Latency rows:** one row per unit and set, the earlier latency of the two sets per unit, or the mean over sets.
- **"Rarely" (near-zero bimodal contrasts):** not quantified. I tied it to the paper's own ±0.05 band and its 24% "slightly affected" share among unimodal units.
- **Model:**
  - The step amplitude and the simulated time before and after the step are not given.
  - Equation 4 uses w_c as the decay weight of the collar Kenyon cells, which may be a misprint for w_l.
  - Two adaptation weights (w_aopn, w_avpn) are a "random value 0 to 1" in Table S1 but a "random integer from 0 to 1" in the Results.
- **Measures chosen by me (the paper defines none):** the phasic/tonic measure, the "qualitatively different" shape comparison, and the Mann-Whitney test in the light-faster claim.

**Inconsistencies, recorded in the claims:**
- The Methods give a recording depth of 100 to 200 µm, but Table S2 goes up to 226.1 µm.
- The archive description says 45 bees; the paper analyses 43.

**Missing:** no code. Nothing a claim needed was missing from the text.
