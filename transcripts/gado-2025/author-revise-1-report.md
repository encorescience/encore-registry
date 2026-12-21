I've worked through the round-1 report, re-run the entry with `python tools/entry.py all entries/gado-2025`, and recorded the round under `verifications`. The run passed with 0 check errors and every conclusion matches the new numbers. Nothing is committed.

**Outcome changes**
- **dist-exp2-condition**: changed from reproduced (resting on an assumption) to **partially_reproduced**, as the verifier proposed, and the assumption flag is removed. The two readings disagree. The code's selection of samples gives F(1, 46) = 4.44, which is the paper's value. Every test-phase sample, which is what the Methods describe, gives F(1, 92) = 0.51, p = .478. The protocol follows the Methods first when they and the code disagree. The conclusion also had a wrong df for the second reading, now corrected.
- **acq-hr-exp1**: kept as **reproduced** and still marked seed-sensitive, with the verifier's disagreement recorded. The verifier asked for a 10,000-permutation run, which is now in the notebook. The early cluster's p is .052 under the claim's seed and .046, .049, .048 and .048 under the other four. Pooled over all 50,000 permutations it is .049, so the extra runs don't settle it: it sits at .05. The protocol takes the outcome under the claim's seed with the criterion's 1000 permutations, which gives two significant clusters. The notes say that under other draws the claim would be partially reproduced.

**Added or corrected**
- **Skin conductance N (affects finding 2):** the Figure 3 legend's N of 37 and 41 is simply the number of participants in `eda_interaction.csv` after the exclusion. That file already holds only interactions with at least one skin conductance response. The missing ones are rows of `eda.csv` with no response count and 0 usable data. Finding 2 now describes this unstated selection, not a count mismatch, and keeps its major rating. The pupil legend's N of 48 counts the same way. Participant 22 in Experiment 1 has only the neutral interaction in both pupil files.
- **Pupil usable data:** four other selections of phase rows all give 96.05% to 96.72%, against the paper's 89.81% and 88.23%. No row is under 75%. The 50 Hz samples the Methods' definition needs are not in the dataset.
- **ECG absences:** a new cell lists the participants missing from `hr.csv`. They are also missing from `hr_interaction.csv`, are present in the other physiology files, and are not flagged as excluded. No file gives a reason.
- **Gaze definitions:** a new cell shows that `Gaze Proportion` is `Number` divided by a fixed window: 6 s per interaction, and shorter than the logged phase durations for acquisition and test. This is added to finding 3.
- **Where the code lives:** the notebook header, README and record now say, as the claims file does, that the OSF project holds no code and the paper links no other repository.
- **Reader question:** `questions/gado-2025.yaml` asks how the dist-exp2-condition criterion should combine its two readings.
- Notes, the summary, the README and `entry.yaml` are updated. The notebook now takes about 15 minutes.

**Not done**
- **Missing participant IDs (problem 8):** no change. The notebook already printed them, and the included counts are unaffected.
- **Round-2 review of critical findings:** none recorded. This was round 1, and the record has no critical findings.
