I've revised zhong-2026-01 for round 1. The entry re-ran cleanly with `python tools/entry.py all entries/zhong-2026` (notebook passes in about 6 minutes) and `check` reports 0 errors. Nothing is committed.

**Outcome changes**
- **fig3a, fig3b, fig3c**: still blocked, but the reason is now `metadata_insufficient` instead of `methods_underspecified`, as the verifier gave it. The paper uses the boundary and onset neurons that Zheng et al. classified, and the dataset doesn't say which units those are. My own re-selection's chance rate is about a tenth of theirs, so it isn't their selection; the notes keep that as a second reason.
- **All other outcomes are unchanged.** The verifier agreed with the outcome of all 13 claims.

**Added or corrected, by verifier point**
1. **Unsorted spike times:** only one unit of 565 is affected (TWH116 unit 8: 3 spikes out of order, by at most 4.1 ms). The helper now sorts spike times on loading, and the data check prints this. No printed result changed. I added it as a `format_error` finding.
2. **No onset response in 11 sessions:**
   - The data check now shows that `start_time` equals the stimulus-on marker in the session's event channel for every clip, and that the fixation cross comes 0.9 to 1.1 s before it.
   - In those 11 sessions the population is not time-locked to clip onset in any way (p 0.065 to 0.975).
   - Shifting the onsets across the whole session never gives an onset contrast above 4.61. The other 7 sessions reach 12.72 to 43.96 near zero shift.
   - So no constant offset explains it, and I still can't tell whether those sessions share the trial clock. The finding is updated.
3. **Re-selection results:** the conclusions now say they are not evidence either way.
4. **NB reference:** the notebook now counts dips at the edge of the search window (8 of 64 over the subjects whose clock is shown, 1 of 64 over all included) and the NB readings where no ramp can be fitted (32 of 32). The text says this reference tests only the dip.
5. **Late onset peak:** in the 7 sessions whose clock is shown, the population rate rises 0.25 to 0.5 s after onset and stays raised from about 0.75 s. The peak near 850 ms is the top of that sustained rise. The ramp window is under 150 ms in 78 of 80 readings, so the criterion's ramp test doesn't work on these data, and the notes say so.
6. **Table S2 sums:** I checked my transcription cell by cell against page 16 of Zheng et al.'s supplementary PDF, outside the notebook. Every value matches, so the 943 against 985 is a mismatch inside their table. The out-of-brain-region column sums (8 and 9) now print and match their headers.
9. **18 vs 19 subjects:** this is now a reader question in `questions/zhong-2026.yaml`. The claim itself is unchanged.

**Not done, and why**
- **Figure 4 claims:** I kept `blocked_by: other`. The verifier would give `data_missing`, but the claims file marks these claims `data: elsewhere`, and the protocol forbids `data_missing` for those. The disagreement is recorded in the verifications.
- **Verifier points 7 and 8** needed no change.
- I also wrote README and notebook text to match, and recorded round 1 under `verifications` for all 13 claims.
