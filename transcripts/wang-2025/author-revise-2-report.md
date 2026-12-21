No outcome changed and none is proposed. The three tested claims stay as verified: link-authors-deposit and data-scale reproduced, fig6e-marker-clustering partially reproduced. The other 27 claims stay blocked as data_missing. `python tools/entry.py all entries/wang-2025` passed (41.4 min in the notebook, 0 check errors), and every conclusion and the record now match the new outputs.

**fig6e (Fig. 6e marker clustering)**
- **Marker features now follow the claims file.** Its two readings, (a) the five-frame window and (b) the single frame, both using x and y, now decide the outcome. Using y alone (c) is now only a variant, because the verifier noted it is not one of the claims file's readings. Reading (b) on the authors' trial set had never been run; it now runs under all five seeds.
- **The outcome under the choices kept.** The choices kept are the authors' trial set and the session AUC as the mean of the fold AUCs (the Methods define the paper's other two decoding AUCs that way, cited in the record). Under them, (a) gives a score of 7.80 and (b) 9.04, against 12.57 ± 1.257. p < 0.001 and both kinds of mice hold. No seed puts either reading inside the tolerance, so the outcome is the same under every seed and I removed `seed_sensitive`.
- **The record now says plainly that one claims-file reading reproduces the claim.** With the pooled out-of-fold AUC, reading (a) gives 13.68 under the claim's seed and is inside the tolerance under 4 of 5 seeds. So the outcome rests on which session AUC is used. 8 of the 28 runs meet the whole criterion.
- **Finer time bins (the verifier's point 9).** I added a variant at 33 ms spacing. It gives 7.34 for (a) and 8.52 for (b) with the fold-mean AUC, so the bin spacing does not change the outcome.
- **Fewer seeds on side variants.** To keep the run under 60 minutes, the side variants (the stated trial exclusions, and y alone) now run under the claim's seed only.

**data-scale**
- `measured` now records 13 major divisions, not 16.
- The session deviation now calls the paper's 106 sessions a reinterpretation of "sessions of the dataset with video". It also says that the literal reading (the 71 sessions with video, 11 divisions) fails.
- I added a question for a reader in the new file `questions/wang-2025.yaml`. I did not change the claim.
- The unit-label assumption now says that the authors' export also holds the 145 "multi" units, so it does not show that only "good" units were counted. The notebook now prints the export's variables; there is no `classification` field among them.

**Text corrections**
- Cell 0's statement that `auc_delay_data_new.pickle` is opened is now true: a cell opens it and prints what it holds (34,196 neurons, 87 sessions).
- The `session_latents.pkl` shapes are now printed for all 106 sessions.
- The blocked notes now give the timing from this run: 16.9 ms per frame, about 3.2 h for one session, about 108 h for 34. This rate changes from run to run.
- The blocked notes and the notebook now quote the protocol rule (author step 1.4) that excludes the unpinned Google Drive folder of embeddings.
- Finding 2 now splits the 71,305 annotated units into 69,453 "good" plus 1,852 with a NaN label. Finding 4 now names the cell that shows the water flags and delays.
- The newest-version check now prints the pinned version's counts for comparison, and the summary only claims the two sessions checked.
- The README runtime and the helper's runtime comment are corrected.
- The marker half of fig6-marker-vs-embedding-decoding now uses a second-half window of 0.75 to 1.15 s, inside the code's 1.2 s trim, and reports both kinds of AUC.

**Round-2 verification:** recorded for all 30 claims, with the verifier's reasons and my responses. No finding is rated critical, so there was nothing under the round's findings.

**Not done**
- The README says "about 45 minutes"; the run took 41.4. I left it, since changing it would have forced another full run.
- I briefly tried to use `auc_delay_data_new.pickle` to check which units the paper counted. Its unit IDs do not map cleanly to the NWB units, so I dropped it and no number from it is in the record.

Nothing was committed.
