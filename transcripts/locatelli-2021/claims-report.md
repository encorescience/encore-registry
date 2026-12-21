I wrote `claims/locatelli-2021.yaml`. The quote checker finds every quote word for word. It reports one leftover problem, a p-value it cannot match: 3.7e-6 for Fig. 5A. The text prints it with a garbled minus sign ("3.7e�6", line 496), and I confirmed it there by reading.

**Text read:** the version of record (a PDF supplied by a person, plus its extracted text). That covers the main text, Materials and Methods, the figure legends and Table 1. The paper cites no supplement and links no code; its analyses were done in pClamp10, MiniAnalysis, OriginPro 8 and AIW-5.2. I could not render the PDF here, so I read no figure image, only the legends.

**Counts:** 29 claims, all quoted, none inferred. 22 claims carry statistics (62 entries in all), and all 29 have a criterion.

**Which claims the dataset can likely test:** going by the archive description, the dataset holds only IV-step and 50 Hz EPSC voltage-clamp recordings. So these claims are probably testable:
- passive properties (tau_vc and input resistance)
- sEPSC frequency and the Poisson argument
- EPSC latency peaks

The plasticity, drug, Ca²⁺-imaging and morphology claims are kept as the paper's main findings. Whether the dataset holds their data is for the author to check.

**Details the paper leaves open, and the readings named:**
- **Amplitude change (all plasticity claims):**
  - Which baseline and post-TBS windows are compared: the whole 10–15 min control or its last minutes, against one 2.5 min point at 30 min or the minutes around 30 min.
  - Whether the paired t test compares each cell's before and after means, or tests the % changes against zero.
- **tau_vc and input resistance:**
  - The fit: one exponential, or the fast term of two.
  - Input resistance as step over steady-state current, with or without subtracting series resistance.
  - The step: the smallest hyperpolarizing step, or the mean over hyperpolarizing steps.
  - The tau_vc unit: the extraction drops the micro sign throughout, so "246.4 ms" is read as µs, with ms run as a variant.
- **Latencies:**
  - Detection threshold and bin width are a stated standard choice (3 times the noise SD, 0.2 ms bins; 5 times SD as a variant).
  - Latency measured to event onset or to event peak.
  - The paper used single stimuli at 0.1 Hz but the dataset has 50 Hz trains, so: first pulse of each train only, or every pulse.
- **sEPSC frequency:** detection threshold (a stated choice), and which stretch is counted (outside the 15 ms post-stimulus windows, or stimulus-free stretches only).
- **Resting potential:** the mean voltage over firing, or the potential between spikes.
- **fTBS:** spikes divided by the summed burst time, or by the whole TBS duration.
- **Vhold window:** just before the first burst, or a longer pre-TBS stretch.
- **Fig. 2D ratio regression:** the Results say it is against d-EPSC plasticity, the legend says m-EPSC; both are run. The negative R² printed suggests an adjusted R².
- **PPR and CV:** ratio of means or mean of per-sweep ratios; all sweeps or matched numbers of sweeps.
- **Ca²⁺ imaging test:** paired per dendrite or per cell.
- **D-APV LTD:** "reduced to 26.1%" read as reduced by that amount (the reading the text supports), or reduced to that fraction of baseline.
- **Two p = 0.05 results counted as significant, as the paper counts them:** the D-APV d-EPSC LTD test and the nifedipine Vjump test.

**Problems in the paper itself, noted in the file:**
- Some Vhold values differ between the Results and Table 1.
- The Fig. 2D regression p is 0.0018 in the Results and 0.002 in the legend.
- Table 1's labels for nifedipine and mibefradil read swapped against the Results; the claim groups them by the Results.
- Two basal-transmission values do not fit their paired-test p-values (nifedipine d-EPSC −16.8 ± 1.36% at p = 0.7; mibefradil m-EPSC −6.5 ± 1.5% at p = 0.16). They may be garbled in print.

**Missing from the paper:** no claim lacked text it needed. The figures could not be viewed, but every claim is stated in the text or a legend.
