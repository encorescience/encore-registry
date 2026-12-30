The revision is done. I re-ran the entry twice from a clean environment with `python tools/entry.py all entries/karlsson-2009`. Both runs passed (about 22 min each), gave the same numbers, and the checks report 0 errors. Every conclusion now matches the new output. I did not commit.

**Outcomes that changed**
- **e1-local-replay-first-run:** reproduced → partially reproduced. A shuffle that ties the event's R² now counts against it. The first run then gives 0.408, and no reading is within tolerance.
- **instability-control:** reproduced → partially reproduced. The correlation with replay p-values is no longer significant (p = 0.59).
- **fig4m-pairwise-e1-in-e2:** partially → not reproduced, as the verifier gave it. The E2 R² does not exceed the awake-rest R² of the same E1-only cells.
- **rest4-e1-decline:** partially → not reproduced, as the verifier gave it (p = 0.30).
- **rest-awake-e1-replay-per-animal:** partially → reproduced. All three animals pass under 16 of 36 readings, all of them with the arms laid end to end. Under the main reading Con fails. The verifier said not reproduced; the disagreement is recorded.
- **fig3c-fewer-cells-quiescent:** partially → reproduced, using all SWRs: p = 3.0e-11 under the main reading. With candidate events only it never passes. The verifier said not reproduced; recorded.

**Disagreements kept and recorded**
- rest-awake-e1-replay and e2-remote-replay-of-e1 stay reproduced. Their criteria do not require the candidate count, which misses the paper's under every reading. rest-awake-e1-replay is now marked seed sensitive.
- e2-immobility-cutoffs, rest4-pairwise-no-decline and different-tetrode-control are kept at the outcomes the record had before.
- rest4-replay-both-environments stays reproduced, but now only under one reading of 36.

**What I added or corrected**
- **Shuffle test:** ties now count against the event, as the Supplementary Fig. 14 legend reads; the strict rule is shown as a variant. A new cell gives the decoded bins per event and the test's chance level. On events with cell identities shuffled, 15–18% still pass, against the paper's 5%. The paper says a cell-identity shuffle gave similar results; here it finds 16–19% significant, against 39–43% for the bin-order test. This is recorded as a finding about the paper. I did not block the replay claims for it, and the reasoning is in the notes.
- **Days:** I rendered Supplementary Fig. 2. It confirms Con, Bon and Fra as animals 1, 2 and 3. Fra's experiment day 9 is now included (its Rest 1 has no positions, so that one epoch is skipped). Experiment day 18 is not in the dataset; new finding, with the epoch types printed for every day.
- **Artefacts:** nine Fra rest epochs and one Bon rest epoch with large LFP artefacts are now excluded, and the per-day envelope statistics leave them out.
- **Readings:** the claims run only on the main reading before are now run under every reading. The pairwise claims use five readings. A variant with CA1 and CA3 units only is shown, and including Fra's CA2 and DG units is stated as an assumption.
- **Diagnostics:** a cell sets candidate counts, place cells, active cells per SWR and SWR durations against the paper's. A peri-SWR firing check confirms the LFP and spikes share a clock. The spike file columns are printed, confirming the amplitude column used.
- **Smaller fixes:** the speed docstring now matches the code, and no SWR has an immobility time of exactly 5 s, so the awake/quiescent overlap changes nothing.
- **Records:** round 1 is recorded under `verifications`. I added three findings at the end of the list (the missing day, the chance level, and a Supplementary Fig. 11 p-value inconsistency). I created `questions/karlsson-2009.yaml` with two questions for a reader: the five-spike comparison, and the tie rule in the claims file's header. README, summary and header are updated.

**Not done**
- The cause of the candidate deficit (about half the paper's counts in every condition) is still not found. Dropping the speed cutoff brings the E1-run counts close to the paper's, but not those in the rest box or in E2.
- isolation-distance-control stays blocked (data_missing), as the verifier confirmed.
