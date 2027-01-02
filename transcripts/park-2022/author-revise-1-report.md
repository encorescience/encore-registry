The round-1 revision is finished. Three outcomes changed, and the record now matches the verifier's outcome on all 34 claims: 27 reproduced, 1 partially reproduced, 5 not reproduced and 1 blocked. Both notebooks pass from a clean environment (33 and 46 minutes), and the entry check gives 0 errors. Nothing is committed.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig3-event-regressors` | reproduced | not reproduced | The interaction events sum to 90 s against the paper's 91 s. The record wrongly said all nine values matched. |
| `ses-no-other-effects` | not reproduced | reproduced | The old outcome came from a cluster seen in only one run. At the deciding reading there is none under any of the three seeds in the entry. |
| `vta-cerebellum-robust-to-outliers` | reproduced | partially reproduced | The cerebellum holds (p = 0.040) and the VTA does not (p = 0.20). |

## What I corrected
- **Timing:** the event regressor is now read at the volume times for every whole-brain claim, as the claims file says. A bootstrap slightly favours reading it 1 s later (gain in agreement 0.006 to 0.071). That reading is shown everywhere but decides nothing.
- **Repeatability:** the same seed gave different maps on different processors. I fixed the processor setting, and repeat runs on this machine now give identical maps. I have not tested this on another machine.
- **Race tests:** five unmerged groups do give the printed F values, so the paper's degrees of freedom are wrong. The record had said the opposite.
- **Smaller fixes:** registration now uses the median functional image, as in the paper. The sign of z at the printed peaks is corrected, and so is text that described an earlier run.
- **Deposited values:** each amygdala and motion conclusion now says it tests the authors' final statistics, not their imaging.

## What I added
- **Second notebook:** `seeds.ipynb` repeats the whole-brain claims under two more seeds.
- **Readings at +1 s:** O1b, O2b and O3b are now also run with the regressor read 1 s later. The cerebellum cluster then has 146 voxels under O3b, where 148 are needed.
- **Medial OFC:** the authors' own values do rise with SES, t(64) = 4.76.
- **Checks:** signal and overlays at the printed peaks, how specific the region rule is, results without the three children who show no movie response, and a check of `flame1` against an independent fit.
- **New finding:** the missing second in the events file, rated minor.

## What I did not do
- **Five seeds:** the entry runs three, because five would not have finished before the cut-off. I tried the other two outside the notebooks.
- **Seed-dependent outcomes:** `positive-parenting-no-effects` and `no-age-gender-stress-effects` are marked as depending on the seed. For the second, the seed that changes the result is one of the two outside the notebooks.
- **FSL comparison:** I removed this claim from the notebook, since FSL cannot run there.
- **fMRIPrep output:** OpenNeuro lists it for this dataset. I mention it but did not use or inspect it.
- **Missing second:** the file does not show which event is short.
- **Reader questions:** none, as the verifier found no misreading of the paper.
