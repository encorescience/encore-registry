**Verifier report, round 2: theis-2016-01 (CRCNS cai-3)**

### 1. Outcomes

The claims file has 24 claims and the attempt record gives 24 outcomes.

| Claim | Record | Agree? | Assumptions (`assumed: true`) |
|---|---|---|---|
| table1-datasets | not_reproduced | Yes. Main cell 10: dataset 2 rate 1.82/1.79 against 2.47, dataset 5 5.79 against 4.87. | n/a |
| fig2a-stm-best-correlation | partially_reproduced (3/4) | Yes. Competitors cell 8: YF06 0.432 against STM 0.428 on dataset 3. | Stated. Reasonable as reading (a), but VP09 and OD13 are missing, and the SI08 and PP13 substitutes are weaker than the paper's, which favours the STM. |
| fig2b-stm-best-information-gain | reproduced (4/4) | Yes, with the same caveat. Against the strongest competitor, YF06, p = 0.34 and 0.28 on datasets 3 and 4. | Stated. Same caveat as fig2a. |
| stm-correlation-improvement | not_reproduced | Yes, by the criterion. | Stated, but the assumption does not hold. Mean SI08 correlation here is 0.27–0.38 and PP13 0.14–0.28, far below the paper's, so the result measures the substitutes, not the paper. The record says so. |
| stm-information-improvement | partially_reproduced | Acceptable. The criterion defines no partial outcome. The SI08 match (6.2/7.1/7.4) sits oddly beside SI08's much larger gap in correlation. | Same as above. |
| figs1-auc-similar | not_reproduced | Yes. | Same substitute caveat. |
| figs1-stm-svm-auc | partially_reproduced (4/4) | Yes, but fragile. Dataset 3 is 0.848 against 0.846, under one seed, and reading (a) was not run. | Stated. |
| fig3-correlation-decays-with-bin-width | reproduced | Yes. The criterion counts "every algorithm run": 20/20 pairs (cell 20), plus LNP and both networks (main cells 15 and 23). | Stated (VP09 and OD13 missing). |
| fig3-stm-best-fine-bins | not_reproduced | Yes. The PP13 and SI08 crossings (117.9 and 115.1 ms) fail whatever the STM does. | Stated. The STM's own crossing (21.1 ms) could come close to 18.7 ms with a converged STM (see point 3 in section 3). |
| fig3-vp10-fine-bins | partially_reproduced (3/4) | Yes (cell 22). | Stated. The five-algorithm error bar is reasonable. With the pair error bar the 500 ms part fails on datasets 1 and 4. |
| fig4-nn-marginal-gain | reproduced | Yes (main cell 21). | Stated (three-model Loftus–Masson error bar, as in Figure 4). Reasonable. |
| fig4-stm-better-than-lnp | partially_reproduced | Yes (main cell 18). | n/a |
| stm-insensitive-k-m | blocked, too_large | **No.** Main cell 26 prints 41 min for dataset 1 and 83 min for dataset 2. The dataset 3 estimate (16 min) matched its actual run (905 s, checks cell 8). Dataset 1 was affordable, so this is blocked by choice (other). Neither reading holds on datasets 3 and 4 (checks cell 8). | n/a |
| fig5a-training-set-saturation | blocked, too_large | Yes, weakly. The printed estimate is 11.0 h (2.8 h with one start), not 17 h and 4.3 h. | n/a |
| fig5b-training-spikes-saturation | blocked, too_large | Yes. | n/a |
| fig5cd-firing-rate-independence | partially_reproduced | Acceptable. Cell 25 prints 80% (not 81%) for relative information gain, and the criterion defines no partial outcome. | Stated (VP10 hyperparameters cross-validated instead of self-inferred). |
| fig6-generalization | blocked, too_large | **No.** No output supports this. The "1768 s" cited appears nowhere; the STM leave-one-cell-out took 1071 s (competitors cell 4) and 1084 s (main cell 13). Five whole-dataset trainings at roughly 3× a dataset 2 fold are affordable. Blocked by choice (other). | n/a |
| fig7de-awake-generalization | blocked, too_large | **No**, as fig6. | n/a |
| fig7f-motion-no-impairment | blocked, data_missing | Yes (main cell 3: fields). | n/a |
| figs6-svoboda-on-par | blocked, other | Yes. | n/a |
| discussion-correlation-ceiling | reproduced | Yes (cell 28: 0.499, 0.439, 0.432, 0.452). | Stated. VP09 and OD13 would not raise the best value; reasonable. |
| fig8b-simulated-performance | blocked, not_runnable | Mostly. Cell 1 shows only that Matlab and Octave are not on PATH; no install attempt is printed. | n/a |
| fig8c-simulation-not-predictive | blocked, not_runnable | As fig8b. | n/a |
| supervised-among-best | partially_reproduced | Yes (cell 29: SI08 third by information gain, PP13 last). | Stated. |

### 2. Text against outputs

**Main notebook**
- **Cell 24** (fig4-nn), repeated in the record:
  - "10-5 network: correlation on dataset 3, p = 0.034": cell 21 prints 0.047.
  - "information gain on dataset 2, p = 0.013": cell 21 prints 0.012.
  - "5-3 … information gain on dataset 1, p = 0.034": cell 21 prints 0.0034. The 0.034 is the 5-3 correlation on dataset 1.
  - "reading (b) fails on two of the four datasets for each network and measure": cell 22 shows failures on 1, 3, 2 and 2 datasets.
  - "for example nn10 correlation, dataset 2, +0.004 against 2 SEM 0.004": cell 22 prints that case as "holds".
- **Cell 27** (Summary):
  - "about 17 h; 4.3 h with one start": cell 26 prints 11.0 h and 2.8 h.
  - "ran in 61 minutes": cell 28 prints 42.6 min.
  - "STM folds 1687 s against 1016 s": cell 13 prints 1084 s.
- **Cell 16**: "500 ms: … 0.696": cell 15 prints 0.695 (trivial).
- **Cell 0**: the table lists fig6/fig7de under "competitors notebook", where they are not run, and has two contradictory fig8b rows.
- **Cell 14**: "Of Table 2's algorithms only the STM is run" is out of date.

**Checks notebook**
- **Cell 9** (k-m), repeated in the record:
  - Dataset 4 "smallest p = 0.031": cell 8 prints 0.0156.
  - Dataset 3 "span 0.0262 (… 0.4321) against 2 SEM 0.0099": cell 8 prints 0.0256 (0.4315) and 0.0100.
  - The dataset 3 significant pairs omit (3, 4).
  - "p = 0.013": cell 8 prints 0.0107.
  - Two-sided tests leave "none on dataset 4": cell 8 shows (2, 2).
  - "64 and 128 minutes": main cell 26 prints 41 and 83.

**Competitors notebook**
- **Cell 9** (and record fig2b): dataset 2 "p = 0.015": cell 8 prints 0.011.
- **Cell 12** (and record):
  - SI08 "0.178": cell 11 prints +0.179.
  - "0.212" for AR(1): cell 11 prints 0.211.
  - "above SI08 in 49 of 51": cell 11 prints 48.
- **Cell 18** (and record): "+0.145": cell 17 prints +0.1439.
- **Cell 26** (and record): "81%": cell 25 prints 80%.
- **Cell 30** (and record): per-trace range "0.171 to 0.643": cell 28 gives a minimum of 0.169.
- **Cell 31**: "1687 s": nothing printed supports it.

**Attempt record notes** (beyond those above)
- **fig4-stm-better-than-lnp**:
  - "dataset 1 correlation p = 0.00098": main cell 18 prints 0.0015.
  - "significant under two" seeds: checks cell 6 shows three (0.047, 0.031, 0.031).
- **fig4-nn**: seed range "+0.006 to +0.014 (5-3)": checks cell 6 gives +0.0048 to +0.0134.
- **stm-information-improvement**: CI "[4.4, 11.0]": cell 14 prints [4.4, 10.9].
- **supervised-among-best**: "0.451": cell 29 prints 0.450.
- **fig5a**: "441, 441, 130 and 19 minutes … 17 h … 4.3 h": main cell 26 prints 284, 285, 81 and 11 min, 11.0 h and 2.8 h.
- **fig6/fig7de**: "1768 s": not printed anywhere.

None of these changes an outcome, except that the corrected estimates undercut the too_large blocks in section 1.

**README**: "about 61 minutes", "about 40 minutes" and "about 35 minutes": the printed run times are 42.6, 25.6 and 20.9 min.

**Round-1 reasons in the record**: the `verifications` block restates them faithfully and in substance as I gave them.

### 3. Round-1 points

| Point | Status |
|---|---|
| 1. Competitors never attempted | Largely resolved: four of six now run. VP09 and OD13 rest only on a PATH check, with no install attempt. |
| 2. Compute estimates | Fixed in the notebook (cell 26) and dataset 3 was run. The record and text still quote the old, larger figures, and dataset 1 at 41 min was affordable. |
| 3. STM under-convergence | Unresolved, but disclosed. It does not change an outcome. |
| 4. Two-condition SEM | Resolved: variant shown and the outcome marked assumed. The text miscounts it (section 2). |
| 5. k-m test direction and correction | Resolved (two-sided and Bonferroni variants). |
| 6. Lag | Resolved (discussed; minor finding). |
| 7. Dataset 4 spike times | Resolved (finding). |
| 8. LNP time | Resolved. |
| C: per-trace values | Resolved. |

**Still open and bearing on a conclusion:**
- stm-insensitive-k-m: dataset 1 is not run though affordable, so the outcome should be blocked (other).
- fig6 and fig7de: too_large has no support in the outputs.
- The wrong numbers in the conclusions, Summary, README and record listed in section 2.
- The substitute SI08 and PP13 are far weaker than the paper's. That decides stm-correlation-improvement, figs1-auc-similar and the PP13/SI08 part of fig3-stm-best-fine-bins.
- SI08 and STM+ were not run under other seeds, and figs1-stm-svm-auc rests on a 0.002 margin.

### 4. Critical findings

No finding in the attempt record is rated `critical`. The others check out:
- Finding 1 (major): main cell 6 shows it.
- Finding 2 (minor): main cell 8 shows it.
- Finding 3 (major): main cell 3 fields show it.
- Finding 5 (minor): main cell 3 lags show it; 15 of 27 recordings confirmed.
- Finding 4 has no severity, which is appropriate for `methods_unavailable`.

I agree with all these ratings.
