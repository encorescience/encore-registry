The round-3 verifier agreed with all four proposed changes, so all four are applied and no proposals remain open.

**Outcomes that changed:**
- **fig3b-spatial-width-correlations**: reproduced → not reproduced, still marked assumed. The criterion is met only under the main ridge penalty. Under the 1000 × variance penalty the decrease is 5.1% (p = 0.11), and the paper's rule for choosing the penalty barely separates the two (held-out r 0.420 against 0.437).
- **fig3c-surround-correlations**: reproduced → not reproduced, still assumed. Under 1000 × variance the effect is gone under both surround readings. The notes now also give reading (b), 12.1% with p = 0.068, which the verifier pointed out.
- **fig3d-temporal-width-contrast**: partially reproduced → not reproduced. The white-noise test misses p < 0.001 (p = 0.011), and the criterion's partial outcome needs both tests to hold.
- **surround-temporal-correlation**: partially reproduced → reproduced, still assumed. Both measures now come from the 128 Hz RFs, as in the paper, giving r = -0.466. I added a deviation stating this reading. The notes carry the verifier's caveats: the per-animal value for Expt2, the dependence on which RF is used, the untested 128 Hz penalty and the 15 × 15 window.

The totals are now 15 reproduced, 5 partially reproduced and 18 not reproduced, with none blocked. The `proposed` blocks are removed, and the outcome notes, the notebook conclusions and summary, and the README all say the same thing. Round 3 is recorded under `verifications` with the four results, the verifier's reasons and my responses.

**Still open:** the verifier noted that the fig3c claims were never tested with the 128 Hz surround/center ratio. That needs an analysis not yet run, so the record says it waits for a new attempt.

**The re-run:**
- `python tools/entry.py all entries/lesica-2007` failed, as it did in round 2: the main receptive-field pass took longer than the 3600 s cell limit on this slower 4-core machine.
- With the limits raised (`--timeout 9000 --max-minutes 160`) the notebook passed in 93.9 min. The values behind the four claims match the record.
- The README and the round-3 entry say the default-limit run failed and how the passing run was made.
- `entry.py check` reports 0 errors.

Nothing is committed.
