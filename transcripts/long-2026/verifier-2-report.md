**Round-2 verification: Long, Hughes, Kumar et al. (2026) on DANDI:001700 (0.260729.2330)**

The claims file has 50 claims. The attempt record has 50 outcomes: 30 reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked. One outcome is marked `assumed: true` (supp6g-l). The README and the notebook's summary table give the same counts.

**1. Outcomes**

I agree with all 50 outcomes as each claim's criterion defines them. The ones that changed since round 1, or still need a caveat:

- **survival-auc-predicts-latency-wt-males, not_reproduced: agree.** This was blocked in round 1. The helper's `coxme` gives a three-way z of −1.28 to −0.14 (p 0.20 to 0.89) under all four readings. The vole-stratified Cox model gives p 0.46 to 0.80 (cell 46). The paper reports z = −3.03. Caveats: the helper is validated only against PHReg with the variance fixed near 0 and by recovering a known variance (0.413 against a sample variance of 0.435), not against R, and it uses Breslow ties where coxme uses Efron. The gap from −3.03 is too large for either caveat to close.
- **supp6g-l, reproduced (assumed): agree. The assumption is stated and reasonable.** Reading (A) gives exactly the legend's 26/3 and 16/3 traces/voles with intromission, and 237/247 against 233/244 without (cell 69). Reading (B) gives the same outcome. Only the 2 s rule at 0 to 2 s fails (p = 0.30), and the trace counts argue against that rule.
- **supp11y-bb, not_reproduced: agree.** The criterion has no partial clause, and the WT stranger regressions have p = 0.034 and 0.0098 (cell 157).
- **supp12a-e, blocked: agree.** The criterion's own clause blocks the claim, and a reader has been asked.
- **supp12f-m, not_reproduced: agree under the criterion.** The last significant point is 73.0 s with the constant taken from the data, and 87.8 s with the paper's 0.0237 (cell 166). It is close to the edge: 87.8 s is about 2 s short of 90. See item 3 for a reading question in the claims file.
- **supp6 and supp8, not_reproduced: agree under the criterion's generalized Poisson GLM, but both are fragile.**
  - supp8 rests only on that GLM. The negative binomial GLM gives p = 0.81 and 0.29, and the permutation test 0.80 and 0.25 (cell 98).
  - In supp6 the negative binomial GLM agrees (p = 0.031), but the permutation test does not (p = 0.083) (cell 66).
- **fig2i-k, fig2l-n and supp9c-f: agree under the Methods filter.** This depends on the reader's answer about the filter (item 3).

**2. Sentences the printed outputs do not support**

- **Cell 84 (fig2d-e Result). Most of the numbers do not match cell 83's output:**
  - "genotype by chamber term … p = 0.70": the output is z = −0.471, p = 0.6378.
  - "mean 13.8 against 14.7": the output is MU stranger 15.2, MU partner 16.2.
  - "Sidak p = 0.999": the output is 0.998.
  - "EMD is 0.092 with permutation p = 0.525 (0.525 to 0.534…)": the output is EMD 0.0939, p 0.5372 to 0.5416.
  - "The supplement's test … gives p = 0.17": the output is 0.1865.
  
  The attempt record's fig2d-e notes repeat these numbers ("MU 14.7, 13.8", "z = -0.38, p = 0.70", "EMD 0.092, p = 0.525 to 0.534", "p = 0.17"). They also give MU's median index as 0.071, where the output is 0.067. The outcome does not change.
- **Cell 87 (supp7c Result).** "the generalized Poisson GLM gives fewer in MU (p = 0.0022)": cell 86 prints p = 0.0055. The attempt record's supp7c notes also say "GLM p = 0.0022".
- **Finding 1's statement.** "by 9 to 42 s at the end of an introduction": cell 9 prints 13.87 to 42.24 s for the introduction. 9 s is the minimum in reunion and sociability.
- **Cells 3 and 8.** These say the frames were taken "at about 19.85 frames/s". Cell 4 prints 19.43 to 19.85.
- **README.** It says the per-sample assay-start tests take "about 6 minutes"; cell 166 prints 479 s.
- **Summary (cell 171).** "rebuilds the paper's trace counts to within a few traces" overstates the match. Fig. 3f-h is 946/1210 against 1193 and 932, and the Fig. 2i-k code filter is 197 against 182.

I checked every other Result sentence, the Summary, the README and the attempt record's notes against the outputs, and they agree. The record's `verifications` block gives my round-1 reasons verbatim, and each `agrees` flag matches my round-1 outcomes.

**3. Round-1 points**

- **Resolved:**
  - 2: rest, now blocked, with the legend's reading run as a variant.
  - 3: tdTomato. The paper's demodulation is used; rebuilt AG peaks correlate with the stored dFF at r = 0.993. Strikes from the stranger-rejection assay were added (ratio 0.455).
  - 4: mount split.
  - 6: every sample is now tested.
  - 7: the degenerate strike GLM is now printed as such.
  - 11: cell 0.
  - 12: `pa_all` has been removed.
  - Section C items now run: survival model, count-test variants, demodulation check.
- **Unchanged and noted:** 8 (Sidak post hoc tests use separate t tests; the deviation says so) and 9 (Markov intervention states). Neither bears on a conclusion.
- **Still bearing on a conclusion:**
  - **Problem 1, chamber-transition filter.** The paper's counts fit the code's filter, under which fig2i-k reproduces. This is with a reader.
  - **Problem 5, generalized Poisson GLM.** supp6 and supp8 rest on a test that rejected at 8 to 10% under a simulated null. Also, Supplementary File 1 tests only bout numbers. The claims file's criteria add per-behavior counts the paper did not test, which I report as a place where it goes beyond the paper.
  - **Problems 2 and 3.** Resolved in the attempt, but the claims-file misreadings themselves are still open with the reader.
  - **New: supp12f-m.** The claims file turns "decayed to pre-assay levels within roughly 100 s" into "last significant point within 100 ± 10 s". A decay by 73 s is arguably "within" 100 s, so this reading decides the outcome.
  - **New: demodulation check.** The rebuilt whole-session dFF has r as low as −0.89 for one session; only 18 of 37 are above 0.99 (cell 169). The peak-level check holds, and the tdTomato channel does not depend on that fit, so the outcome stands.

**4. Critical findings**

- **Finding 1 (clock), cell 9.**
  - What the output shows: the annotation-to-frame offset grows to 42 s in introductions and 121 s in PPTs, and the WT-female AG response is 0.075 z with the stored times against 1.375 z with frame times. Cell 6 confirms the conversion: true onsets beat shifted ones in 32 of 37 sessions.
  - What it does not show: the frame rate and first-frame times are printed in cell 4, not cell 9. No output shows that the annotations "equal the BORIS scoring times", because the BORIS files are never loaded. The 9 s lower bound is wrong (item 2).
  - Version: shown in 0.260729.2330, the only version named; no `fixed_in`.
  - Rating: `critical` is right (signals on different clocks).
- **Finding 2 (duplicates), cell 11.**
  - What the output shows: six `obj-` pairs, five identical, and V9936 with dFF lengths of 120793 and 69630.
  - Rating: `critical` is right (one session deposited as two). Only the three PPT pairs enter the paper's analyses.
  - Version: shown in 0.260729.2330; no `fixed_in`.
- **Finding 3 (V6413 split PPT), cell 13, rated `minor`.** I would rate it `critical`. One session is deposited as two files, and each file's metadata gives a 10800 s duration when the parts cover 6315 s and 2909 s. Per-file percent-time measures come out wrong, and nothing links the two files.
