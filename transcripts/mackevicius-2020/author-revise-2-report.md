I've worked through the round-2 report, re-run the entry and recorded the round. The final `python tools/entry.py all entries/mackevicius-2020` passed: the analysis notebook took 2619 s and the models notebook 1179 s. The checks report 0 errors. Nothing is committed.

**Outcomes:** none changed and none is proposed. The verifier agreed with all 23, and round 2 is recorded under `verifications` with its reasons and my response for each claim. No finding is rated critical, so the round has no `findings` entries.

**Points that bore on a conclusion:**
- **Possible duplicate units (rows 52/53 and 296/297):** each pair is two units, so there is no critical finding.
  - Each pair is two different spike events of its recording, stored in different files.
  - Few spikes coincide: 1 and 13, against about 3 and 8 expected by chance.
  - The cross-correlograms show no peak at zero lag.
  - The check is now in notebook cell 13.
- **fig3cd, which HVC spikes are used:**
  - Every am-3 file holds a single spike event, and its selection flags keep a median 76% of the detected events. Very few of the kept intervals are under 1 ms (above 1% in only 47 of 1126 neurons), so these are sorted units, not threshold crossings.
  - I added two HVC neuron sets: HVC-RA and HVC-X without HVCp, and neurons with clean intervals. The claim still holds in 32 of 32 combinations.
- **fig3cd, the 1 ms protosyllable margin:**
  - A resampling test shows the narrower NIf spread is firm, but the earlier NIf median holds in only 51% and 58% of resamples in the protosyllable stage.
  - I kept "reproduced" because the criterion asks only for an earlier median. The notes now say "much earlier" does not hold in that stage.
- **Row 23:** its tutoring p is now printed: 0.0005 against a threshold of 0.000485. It is locked under 3 of the 4 other seeds, and the record gives these values.

**Text corrected:**
- **README:** the locking check now says 52 units against 2 of 89, and the models notebook time says 15 to 25 minutes. The runtimes in `entry.yaml` are updated to match.
- **Finding 10:** now 35/68, Fisher p = 0.022 and t-test p = 0.0070.
- **Dip result (cell 71, summary, notes):** the dip change is within tolerance under baseline (b); only the increase fails under every baseline.
- **fig6d:** the criterion's rule picks row 60 by a narrow margin (0.690 against 0.693 for row 7), and row 60 is also the unit the paper's code plots.
- **Cell 21:** the two counts disagreed (18 against 12) because floating-point rounding pushed exact 1 ms differences above 1. Counting on whole milliseconds makes them agree at 11 singing and 8 tutoring units. As a result, the fig2e latency notes now say 3 locked units differ from the spreadsheet, not 4, none a projector.
- **fig9:** now marked `assumed: true`, with the models notebook's result and summary saying so.

**Not done:**
- The neuron listed twice in the am-3 list is not a finding, only a note. am-3 enters this attempt as an input, not one of its datasets, so a finding would appear on am-4's page. I recorded this in the response.
- The half-bin offset of the even-length kernels (round-1 point 7) is left as it is, because the 19-bin boxcar decides every outcome.
- No new question went to a reader, since the report names no new place where the claims file misreads the paper.
