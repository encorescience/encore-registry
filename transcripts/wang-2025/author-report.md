I finished steps 1 to 6. Of the 30 claims, 3 were tested and 27 are blocked because the video they need is not in the archive for most of the paper's sessions. The entry is at `entries/wang-2025`, the record at `attempts/wang-2025-02.yaml`, and the verifier's package was built with `handover`. `tools/entry.py all` passed with 0 check errors and the notebook ran in 34 min. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| link-authors-deposit | reproduced |
| data-scale | reproduced, resting on an assumption |
| fig6e-marker-clustering | partially reproduced (not seed-sensitive) |
| The other 27 claims (Fig. 2 to Fig. 7, Extended Data, Supplementary) | blocked, `data_missing` |

- **link-authors-deposit:** all 16 area groups of the authors' Zenodo deposit are found in the dataset, and all 106 of its session names match one dataset file each.
- **data-scale:** the paper's 106 sessions hold 90,324 units with `unit_quality` "good" (52,649 above 2 Hz), in 16 area groups. Counting `classification` "good" units instead gives 42,259, below 50,000.
- **fig6e-marker-clustering:** the mouse clustering score (Calinski-Harabasz) is 9.94 against a shuffle null of 1.04 (p < 0.001), and both kinds of mice occur (4 favour the nose, 6 the jaw). The score stays below the paper's 12.57 ± 1.26 under every reading and seed (6.34 to 10.84).
- **The 27 blocked claims** all need the autoencoder embedding or end-to-end networks of the raw video. The notes also give the `too_large` estimate for the sessions that do have video.

## 2. The dataset, assumptions and questions

**Version.** I pinned 0.230822.0128, the version the paper cites. It holds units, trials and the DeepLabCut jaw, nose and tongue tracking for 174 sessions from 28 mice, but no video.

**Findings about the data:**
- **Video, major.** The newest version (0.231012.2129) has video for 71 sessions, only 34 of the paper's 106. The other 72, from 13 mice, have no video in any version. Streaming one session's frames took 3.1 to 12 h across runs, about 105 h for the 34 in the executed run, before any training.
- **CCF annotations, minor.** `anno_name` is filled only for units whose `classification` is "good" (71,305 of 272,227). The authors' own export of one probe annotates all 398 of its units, against 119 in the NWB file.
- **One session, minor.** In SC017_20190216_s4 the `classification` column is float NaN for all 1,852 units.
- **Trial columns, minor.** The trial columns have no descriptions, and `free_water` and `auto_water` are two unexplained water flags.

All four are also in the newest version.

**Checks that passed.** The tracking is at 3.4 ms per frame and shares the trial clock: tongue visibility rises at the go cue in all 106 sessions and not when the go cue is shifted 1 s. On the one session and probe the authors exported, the export and the NWB file agree on trials kept (276) and on unit quality labels.

**Assumption (data-scale).** I counted `unit_quality` "good" units, because the authors' export uses that same good/multi label.

**Questions for the paper's authors** (recorded as findings):
- Why the paper's Figs. 6 and 7 use 0 to 57 fewer trials per session than its stated exclusions leave (244 against 276 on the exported session).
- How the Fig. 6 decoder works: which marker features, whether the AUC pools test predictions or averages folds, and which time bins.
- Which units the "more than 50,000" counts.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Dependency on a blocked claim.** fig6e depends on fig6a, which is blocked, but only for the decoder readings the claims file states. I tested fig6e anyway and recorded this as a deviation.
2. **Choice of `blocked_by`.** The video is missing for 72 sessions and too slow to process for the other 34. I chose `data_missing` and put the `too_large` estimate in the notes.
3. **No partial clause.** fig6e's criterion has none. I used the protocol's own definition ("present but weaker") to call it partially reproduced.
4. **Cited version lacks the data the paper used.** I pinned the cited version and read the newest one only to list video, time it and look for the findings there. It is listed under `inputs`.
5. **data-scale readings.** The criterion leaves open which sessions count as "with video" and which quality label applies. I ran three session readings by two labels and adopted one as an assumption.
6. **Timing varies between runs.** The video read time changed from run to run (16 to 64 ms per frame), so the record cites the executed run's value and the earlier range.
7. **Pickles from outside deposits.** The protocol says nothing about loading them. I checked that the pickle references only numpy before loading it.

## 4. Runtime and failures

- **Runtime.** The session ran from 07:45 to 10:39 UTC. The notebook takes about 34 min (25 min of marker decoding on 4 processes) and peaks at 0.9 GB.
- **Deviation for run time.** fig6e's AUC uses ten delay-epoch bins 100 ms apart, not every 3.4 ms.
- **Failures.** No failures in the final run. Earlier I ran `entry.py` once from the analysis venv, which lacked `yaml`; rerunning with the system Python fixed it.
- **Earlier attempts.** I did not come across any earlier attempt's results.
- **Zenodo deposit.** The deposit 10.5281/zenodo.16740783 is the authors' processed data for this paper. Zenodo is not among the archives in `docs/archives.md`, so I am not asking for the paper to be listed on it.
