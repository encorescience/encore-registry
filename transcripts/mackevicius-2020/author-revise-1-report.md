I've worked through every point in the verifier's report and re-ran the entry with `python tools/entry.py all entries/mackevicius-2020`. Both notebooks pass: the main one in 55 min and the new model notebook in 14 min. The checks report 0 errors. Every conclusion matches the new numbers. Nothing is committed.

## What changed in the outcomes
- **fig3c-latencies-before-onset**: reproduced → **partially_reproduced**, as the verifier gave it (problem 2). The paper's code fixes the smoothing as a 19-bin boxcar. Under that smoothing, set (a) gives 75%, 89% and 80%, and the protosyllable share (89% against 79 ± 7.9) is outside tolerance. The Gaussian match is now shown only as a variant.
- **methods-isolate-vs-raised**: not_reproduced → **partially_reproduced**, as the verifier gave it. All eight numbers are within tolerance, but the groups do differ (Fisher p = 0.022, song-latency t-test p = 0.007).
- **fig3cd-nif-earlier-tighter-than-hvc**: blocked → **reproduced, resting on an assumption** (`assumed: true`). CRCNS am-3's 7.9 MB `Analysis_files.tar.gz` holds spike times and syllable segments per neuron, and `List_of_HVC_neurons.xls` gives each neuron's song stage, so the 50 GB of raw data were not needed. Using set (a) or (b) of NIf neurons, NIf latencies are earlier and tighter than HVC's in all three stages, under all 16 HVC readings.
  - The assumption is the HVC latency measure and which HVC neurons are included.
  - am-3's counts by stage (39, 137, 570) are not the 19, 104 and 814 of Fig. 3d.
- **The four model claims**: blocked → tested in a new notebook, `models_mackevicius_2020.ipynb`, with a helper `nifmodel.py`. These are a Python port of Supplementary Code 1, which I checked against the saved runs the code ships: the NIf activity matches to within 3e-13, and two HVC runs match exactly.
  - model-ensemble-formation-success: reproduced, seed-sensitive.
  - fig8a-combined-model-chain-splitting: partially reproduced.
  - fig8bc-model-syllable-durations: partially reproduced.
  - fig9-model-failure-modes: reproduced.
- **figs4-no-offset-response**: kept as partially_reproduced, with the disagreement recorded. The protocol takes the outcome under the claim's own seed, which finds 1 unit, not 2. The other four seeds find 2, so the outcome is marked seed-sensitive.

## What I added or corrected
- **Float32 bug (problem 1)**: fixed in `nif.py`. Controls are now float64, and a control that ties the true value counts as reaching it. Every singing test was rerun. Counts moved, but no outcome changed because of it:
  - figs3: 31 units, R² = 0.152 (was 32 units, 0.144).
  - isolate: 35 of 68 non-isolate units song-locked (was 37).
  - fig2e: 18 projectors locked at Bonferroni 89 (19 at Bonferroni 29, unchanged).
- **figs2 a-50 rows (problem 5)**: they are now labelled as the code's own window and left out of the readings that hold.
- **Per-group windows in fig3c (problem 6)**: the claims-based locking now takes projectors from the −50 to +25 ms test and other units from the −100 to +25 ms test.
- **Outputs the verifier asked for:**
  - The units whose latency differs from the spreadsheet's, with their lock status. Results recomputed with the spreadsheet's latencies: fig3c gives the same shares, and the spreadsheet gives the overlap projector a tutoring latency of +26 ms against my 13 ms.
  - 36 ANOVA variants for the fig6d example neuron: F ranges from 5.5 to 20.8, and none is within 8.5 ± 0.85.
  - The raster-window lines quoted from `Figure2_revised.m` and `Figure5_revised.m` in `code.zip`.
  - The contents of am-3's analysis archive.
- **Reader questions**: two added to `questions/mackevicius-2020.yaml`. One asks whether the fig4e statement should call the example "a NIf neuron", not "NIfHVC" (problem 8). The other is about the fig3c criterion's argument that at most four projectors were recorded in subsong (problem 9).
- **Attempt record**:
  - am-3 and Supplementary Code 1 added under `inputs`.
  - Two new findings about the paper: the HVC selection for Fig. 3d, and the missing script behind the model's success count.
  - Verification round 1 recorded under `verifications`, with responses for all 23 claims.
- **Entry files**: README, `entry.yaml` (second notebook, am-3 listed) and `requirements.in` updated. I added `python-calamine` to `requirements.in` so pandas can read am-3's `.xls` neuron list, and re-locked.

## Not done
- **Problems 7 and 10**: no change. The verifier rated both as not affecting a conclusion, and problem 10 follows the paper's own bout rule.
- **No critical findings**: none of the record's findings is rated `critical`, so there were no critical-finding reviews to record.
- **Where some fixes came from**: two parts were built by subagents and then checked against the executed outputs before going into the record. One wrote the model notebook. The other drafted the verifier's reasons from the report.
