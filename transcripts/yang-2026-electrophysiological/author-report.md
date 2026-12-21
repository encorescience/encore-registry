I wrote the entry at `entries/yang-2026-electrophysiological/` and the record at `attempts/yang-2026-electrophysiological-02.yaml`. Of the 21 claims, 12 are reproduced, 7 partially reproduced and 1 not reproduced; none is blocked. Lock, check and the clean run pass with 0 errors, and the handover package is built. I did not verify my own work and committed nothing.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1c-cells-per-protocol | partially reproduced: ramp 3275 and brief 2166 match; long pulse 3278 or 1878 against about 2270 does not |
| fig1d-driver-line-coverage | reproduced, assumed (line inclusion rule) |
| fig2a-longpulse-low-dimensional | reproduced, only with X4PS_SupraThresh sweeps (42.7 / 15.7 / 82.8%) |
| fig2b-longpulse-continuous-biased | reproduced |
| fig2c-longpulse-centroid-distances | reproduced |
| fig2d-longpulse-loadings | not reproduced (5 of 8 features per PC; the criterion asks for 6) |
| fig2e-longpulse-pc2-pvalb-high-vip-low | partially reproduced, assumed (dV/dt spike detection: Sncg lowest, not Vip) |
| fig3a-ramp-variance | partially reproduced (PC2 18.0 to 18.8%, just under 18.9%) |
| fig3b-ramp-continuous-biased | reproduced |
| fig3d-ramp-loadings | partially reproduced, assumed (which cells enter the PCA) |
| fig3e-ramp-recruitment-current-order | reproduced (Pvalb 268 pA; Vip 57, Sncg 75) |
| fig4a-brief-response-variance | reproduced (47.3 / 18.0 / 91.7%) |
| fig4b-brief-continuous-biased | reproduced |
| fig4c-brief-response-pc1-loadings | reproduced |
| fig4e-brief-response-base-alignment | reproduced (r 0.878 / 0.869, 2166 cells) |
| fig4f-brief-gain-vip-cck-high | reproduced |
| disc-brief-gain-sncg-cck-non-pvalb | reproduced |
| fig5a-longpc2-ramppc1-centroids | reproduced, assumed (dV/dt detection; r = 0.867; the 0 mV reading fails) |
| fig5b-long-ramp-distance-alignment | reproduced (r = 0.707) |
| fig5c-balanced-correlations-positive | partially reproduced (all medians positive, mostly outside tolerance) |
| fig5d-f-true-above-shuffle-null | partially reproduced (5 of 6 pairs; long against brief gain p = 0.13) |

No outcome changes across the five seeds.

### 2. The dataset, assumptions and questions

**Pinned version.** 0.210913.1639: the version the paper cites, and the only published one.

**Findings about the data.**
- **Critical:** one recording is deposited twice. The files `sub-673135516_ses-680897463` and `sub-673135474_ses-680563483` have identical traces and the same start time. They carry different subject IDs and different genotypes (Vip-IRES-Cre in one; Ndnf-IRES2-dgCre with Slc32a1-FlpO in the other). Cell `finding-duplicate-recording` shows it.
- **Minor:** 129 current-clamp sweeps in 114 files hold an all-zero voltage trace (`finding-zero-traces`).
- **Minor:** the files have no driver-line field, so the driver has to be parsed from the genotype. 289 files have no Cre transgene (Sncg is a FlpO line) and 994 are intersectional (`finding-driver-label`).
- **Minor:** there are two undocumented protocol versions: the older C1-named stimuli in 1837 files and the X-named ones in 2597, with different ramp designs (cell `sanity`).

**Assumptions** (each recorded as a deviation with `assumed: true` where it decides an outcome):
- Spike detection is a dV/dt crossing of 20 V/s, the Allen pipeline's method from the paper's reference 2.
- The PCA uses the cells of the lines the paper shows, which is the reading that reproduces its ramp and brief cell counts.
- A line is kept when it holds about 3.4% or more of a protocol's cells. No single minimum cell count gives all three of the paper's line sets; this share does.
- The quality-control thresholds and the undefined features (strong-depolarization and high-spiking fractions, command bins, the fast-response window) are my own choices.

**Questions for the paper's authors** (five `methods_unavailable` findings):
- Which stimulus sets and which cells were used for each geometry?
- How were spikes detected, and how were recruitment current and latency defined?
- What rule kept a driver line?
- How were the undefined features defined, and what were the QC thresholds?
- What were the balanced-resampling settings, which features form the gain set, and how many PCs form the centroid space?

There is also one `paper_inconsistency`: Figure 1D gives 7 shared lines, but the figures name 8, and the data give 8.

**Reader questions.** None asked.

### 3. Where the protocol was unclear
1. Dependent claims are tested "under the readings" of a parent claim, but it is not said whether that means every reading or only those where the parent matched. I showed all of them and judged on the readings where the parent matched.
2. Criteria that pass or fail on a few values give no rule for "partially reproduced" when some values match and others don't (fig3a, fig5d-f). I used `partially_reproduced` and gave the counts in the notes.
3. The rule for step 1.6 ("adopt the best-supported reading") does not say what to do when one open detail, spike detection, decides several claims. I adopted one choice for all of them and showed the other reading in each.
4. Readings I added that the claims file does not name (which cells enter the PCA) sit uneasily with "under a reading". I recorded the added reading as a deviation.

### 4. Runtime and failures
- The notebook takes about 14 minutes; 12 of them stream all 4435 files with 32 processes.
- I ran it twice from a clean environment (844 s and 853 s) with identical outputs. Peak memory was about 0.45 GB per worker.
- Nothing failed: no read errors and no blocked claims. The run finished at 07:27 UTC.
- The harness left an empty `entries/yang-2026-electrophysiological/.claude/.cc-writes` directory. It is a harness artifact, not part of the entry, and should be excluded from the commit.
- I did not see any earlier attempt. `questions/yang-2026.yaml` and `attempts/yang-2026-01.yaml` belong to a different paper (DANDI:000363); I read only the first lines of the questions file and never opened the attempt.
