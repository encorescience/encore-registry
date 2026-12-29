I've worked through every point in the round-1 report. All 34 claims are still blocked (`data_missing`), and the verifier agreed with each block, so no outcome changed. The entry was re-run with `python tools/entry.py all`: the notebook passes in about 18 minutes and `check` reports 0 errors. Nothing is committed.

**Outputs the verifier asked for:**
- **Raw-trace timing:** all 55 raw-trace files have `starting_time` 0, `conversion` 1 and `offset` 0, so the old sample indexing was correct. `raw_windows` now reads these values anyway. The notebook now says the trial alignment can only be confirmed for BH627, BH633 and BH643, not for BH589 and BH625.
- **Are the units real single units (new cell `finding-shared-spikes`):**
  - Every unit's shortest gap between spikes is at least 1.27 ms. That looks like a dead time built into the spike detector, so a check for spikes closer than 1 ms cannot find duplicates.
  - In 211 of 213 unit files, two units of the same file share a spike (same or next sample) more than twice as often as chance.
  - In files where spikes lock to the ultrasound pulses, these shared spikes rise during stimulation (18 of 28 files, against none of the 56 other files).
  - In three 30 Hz files with no trials table (BH696 at 30 V and 50 V, BH703 at 50 V), 25 units are the ultrasound pulses themselves. About half their spike intervals equal the 33.3 ms pulse period, and up to 12 units share the same events.
  - 16 tiny units (1 to 5 spikes) in two of those 30 Hz files are exact copies of other units. No spike train repeats across files.
- **Sham alone (new cell `sham-alone`):** the 242 sham units, all pooled, do not differ from baseline (signed-rank test against 100%: p = 0.41 time-locked, p = 0.83 delayed). Of the six recordings, only BH672's delayed response differs (p = 0.003).

**Corrections:**
- **Point 2, condition grouping:** each 100 kPa, 1500 Hz, 30% duty-cycle file now goes only into the series it was recorded with. This follows the paper's statement that each series was recorded on one day (Methods, "Ultrasound setup and experimental design", paragraph 3). It is recorded as an assumption, and the notebook prints the recording dates per series. The 90% duty cycle, which the paper does not test, is left out. The sham comparison is shown both ways the claims file allows: shams of the same animals only, and all shams pooled.
- **Point 4, spectrum of the whole recording:** this reading now uses the whole recording, not a 20 s stretch. It drops well under 0.01% of samples at the end so the FFT runs fast. The 1500 Hz peak ratio is now above 3 in 3 of 5 flexible-electrode recordings, up from 2, and above 10 in none. Notes and conclusions are updated.
- **Point 5, trials:** responses now use the first 500 trials. Using all trials changes a unit's response by at most 0.96 points.
- **Point 6, subject selection:** the pressure-series check (relevant to fig1n) now runs on all five raw-trace subjects instead of a threshold I had chosen myself.
- **README:** it said unit spike trains were compared across files, but no cell did that. A cell now does.
- **Other fixes:** a wrong file count in the summary (56 changed to 55), the descriptive numbers in the notes, and the runtime in `entry.yaml` (20 minutes).

**Record:** a round-1 `verifications` block is added. Each claim has the verifier's reason (lightly reworded only to remove colons, which break the record format) and my response. One new finding is added at the end, rated `major`, so the existing finding numbers still hold. I did not rate it `critical`: the pulse units sit in files with no trial times, and the wider shared spikes can't be pinned on duplicate units or artifact because the units tables name no channel.

**Not done:**
- I made no change for point 7, which the verifier said needs none.
- I added no question to `questions/`, because the verifier reported no place where the claims file misreads the paper.
- Alignment of the BH589 and BH625 recordings to their trials remains unconfirmed; the traces show no change at trial start to check against.
