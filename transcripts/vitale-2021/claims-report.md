I wrote `claims/vitale-2021.yaml`, and the quote checker passes it: 29 claims, 28 quotes, 66 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC8230571): main text, Methods, legends, Tables 1 to 3, and the supplement docx with Tables S2 to S4 and the Supplementary Figure 1 legend. Table S1 (the ELISA statistics) is an image in the docx and is empty in the text, so I read it from the image.

**Code.**
- **ModelDB 266848 (v19):** holds only the I_h model, the 10-month parameter sets (which match Table 2) and six typical 10-month traces.
- **eFEL at commit 1b6c129:** used for the feature definitions.
- **EBRAINS live paper:** a redirect to a web app I could not read.
- **No analysis code:** nothing for the statistics, the time-constant fit, the phase plots or the classification.

**Claims.** All 29 have a criterion, 19 have statistics and 19 have expected values. 28 have quotes; one is `inferred` (the first-ISI frequency at 10 months, which appears only in Table S3).
- **Coverage:** Aβ ELISA and immunoblot, input resistance and resting potential, time constant at each age and its fall with hyperpolarization, sag, the I_h model fits, AP width at each age and the size of the narrowing, phase-plot dV/dt, spike count, instantaneous frequency, the other features, and the three classification results.
- **Data:** the two model-fit claims are `with_inputs` (they use ModelDB 266848); the rest use the dataset.

**Details the paper leaves open, and the readings named:**
- **Statistical test:** the Methods say t-test, or Mann-Whitney for non-normal samples, without naming the normality test or which comparisons used which. Readings: (a) Student's t-test throughout; (b) Shapiro-Wilk-gated Mann-Whitney. Claims of absence are judged on (b), except where the Results name the t-test.
- **The ± spread** in the tables is not named; I used it as the tolerance.
- **Time-constant fit:** (a) eFEL `time_constant`; (b) a direct exponential fit from step onset to the voltage minimum.
- **AP width:** (a) eFEL `AP_width` (width at threshold); (b) half-width.
- **dV/dt "average":** (a) peak upstroke; (b) mean over the AP; (c) peak repolarization, as a variant.
- **Instantaneous frequency:** Table S3's first-ISI frequency at 300 pA and Table S4's ISI 1 differ (WT-1m 127.0 against 96.5 Hz), so they are computed differently. Readings: which neurons are included, and eFEL's ISI indexing.
- **Classification:**
  - What a sample is: per trace with missing features, per trace with the current added, or per neuron.
  - Whether folds are grouped by neuron, as a variant.
  - The default ensemble settings.
  - Whether the WT age classifier is Boosted (as the Results say) or Bagged (as Table 3 says).
  - What "chance" means for the pooled result.
- **Model fits:** which traces were "typical" for 1 and 4 months; ModelDB holds only the 10-month ones.
- **Size of the AP narrowing (~10–15%):** which currents it refers to.
- **Smaller choices:** how a neuron with several traces at one current is averaged, and leaving out neurons with no spike from spike-feature comparisons.

**Where the paper contradicts itself:**
- **Time constant at 4 months:** the Results say it "normalized", but Table S2 and the Discussion show AD faster at -50 pA (p = 0.006).
- **Spike count at 4 months:** called normal, but Table S4 shows fewer spikes at 50 pA (p < 0.001).
- **AP narrowing:** Table S3 gives about 9–10% at 300 pA, against the Discussion's ~10–15%.
- **Frequency at 10 months:** the first-ISI frequency (Table S3) is higher in AD, while the instantaneous frequency (Table S4) is lower.

**Missing or unlikely to be testable:**
- **Ages in the dataset:** its description names only the 3–4 and 9–10 month ages. The 1-month claims, the resting potentials and holding currents (needed for input resistance method 1), and the biochemistry may not be in it.
- **dV/dt:** Supplementary Table 3, cited for this test, does not hold it; only the p-values in the Results are available.
- **Model fits:** the 1- and 4-month fits have no deposited parameters or traces.
