I worked through every point in the round-2 report and re-ran the entry twice with `python tools/entry.py all entries/ihmig-2020`. Both runs passed. The final run took 52.8 min and the check reports 0 errors. Nothing is committed.

**Outcomes:** none changed and none is proposed. The verifier agreed with all 25 outcomes. Its one open analysis question was whether a kernel scale of 0.5, combined with the resampled-HR and NN50-as-printed readings, could lift THR over its floor and make `table3-hr1-60s-svm` reproduced. Cell 54 now runs the seven kernel scales against all 16 combinations of the other readings, 112 runs in all. No run puts every value within tolerance. The highest THR is 75.60%, below the 75.78 floor, and the readings the verifier pointed to give 71.4 to 74.4% at scale 0.5 or 0.25. The outcome stays partially reproduced.

**Corrections:**
- **Rest variants:** I removed the blanket sentence "changes no outcome" from cell 45, the summary and the round-1 responses. Taking 'low' from the last 3 min would make EDA2 partially reproduced. Checking this turned up a second case: taking 'low' from the first 3 min puts HR1 accuracy at 79.4%, just under its 80.1 floor, which would give not reproduced for that run. Neither is the paper's reading, so the outcomes stand as tested. The text now says this, and the HR1 and EDA2 notes say which outcome each variant would give.
- **SVM count:** all seven combinations with accuracy within tolerance use standardized features. Cell 55 and the record now say so.
- **Times:** the README now says the notebook takes about 55 minutes. Feature selection is given as about 32 min (1906 s in the final run).
- **online-playback:** the summary and README now say "blocked: other (the application is not published)".
- **Data checks:** cell 5 and the summary now give the record lengths of 33.65 to 67.58 min, and name VP70's ECG (92.54 samples/s) and VP41's GSR (91.59) as the exceptions to 100 Hz.
- **Undocumented triggers:** cell `finding-undocumented-triggers` now shows that BIOFEEDBACK-OXYGEN-TRAININGS covers every clip in all 38 subjects. It also lists BIOFEEDBACK-HRV-TRAININGS at 000203 in VP23, VP56, VP59 and VP69, and the finding now names those four subjects.
- **Record:** round 2 is added under `verifications`, with all 25 claims, the verifier's reasons and my responses.

**Not done:**
- I added no round-2 `findings` entries, because no finding is rated critical. The verifier's comments on findings 2 (major is right) and 4 (minor acceptable) are noted under `reviewed`.
- I added no question to `questions/ihmig-2020.yaml`, because the verifier reported no place where the claims file misreads the paper.
- I left alone some untracked files in the repo root (`.bashrc`, `.idea`, `scripts` and others); they come from the environment, not from this work.
