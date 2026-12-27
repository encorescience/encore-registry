No outcome changed in this round. All 34 claims are still `blocked` (data_missing), and the verifier agreed with every one. The entry re-ran cleanly with `python tools/entry.py all entries/ramachandran-2026`: 0 check errors, notebook passed in 12.3 min. The record passes the checks, and nothing is committed.

**Severity change**
- **Finding 12 (shared spikes):** raised from `major` to `critical`, the verifier's rating. The record lists this under `findings` with `agrees: false`. The protocol rates a finding by its worst problem, and two problems here fit "a spike train that holds another unit's spikes":
  - 16 units have spike trains identical to another unit's.
  - 25 units that are the ultrasound pulses each share more than 90% of their spikes with up to 12 other units in the same file.
- **Finding 6 (BH643 recording deposited twice):** the verifier agreed it is `critical`, and it stays that way.

**Remaining point: the flexible-half measure**
- **Change:** the fig1 criterion asks for a bandpassed trace, so the amplitude measure now uses the trace filtered from 300 Hz to 5 kHz. The band is the paper's (Methods, Electrophysiology, paragraph 1). The filter type and order are a standard choice, recorded as a deviation. The unfiltered measure stays as a variant.
- **Result:** still 3 of 5 subjects at least twice baseline (BH627 4.93, BH633 5.07, BH643 2.74).
- **Already filtered?** The deposited traces carry about as much signal below 300 Hz as above it, which fits traces already high-pass filtered but does not prove it.
- **Artifact or neural?** In BH627 and BH633 the multi-unit crossings in 0 to 67 ms rise sharply, and they lock to the 1500 Hz pulse period (vector strength 0.74 and 0.87). The conclusion, the fig1 notes and finding 9 now say the deflection follows the pulses but may be partly neural, and that the traces cannot tell the two apart. The fig1n variant also reports the bandpassed numbers.

**Wrong sentences corrected**
- **Finding 9:** now says the 1500 Hz ratio is above 3 in 1 of 5 subjects under F2 (stimulation windows) and 3 of 5 under F1 (whole recording). It had said "2 of 5".
- **Finding 1 and the Summary:** now say 24 claims are blocked by the missing waveforms, not 22.
- **disc-sham-no-response note:** now gives the delayed p of the other five recordings (0.31 to 0.69) and the time-locked p of all six (0.19 to 0.40) separately.
- **Cell 14:** no longer says "15 files". Cell 15 prints 13.
- **Summary:** cell 22 now prints each file's identifier, so the Summary names the two files as BH677_30_300_50v and BH696_30_300_50v.
- **Duplicate search:** the duplicate cell now compares every pair of the 55 raw-trace files that share a shape, on their first second of samples, and lists files that share a subject and identifier. It finds only the BH643 pair. The README now says what is compared.
- **Finding 6 wording:** says "identical samples in three 1 s stretches" instead of "sample-identical traces".
- **Runtime:** the README and `entry.yaml` now give 13 minutes instead of 20.

**Recorded:** round 2 is under `verifications`, with the verifier's agreement, outcome, reason and my response for each claim, plus its review of findings 6 and 12.

**Not done**
- No `versions` or `fixed_in` on finding 6: 0.260826.1943 is the only published version, so I left the field unset.
- Nothing added to `questions/ramachandran-2026.yaml`: the verifier reported no place where the claims file misreads the paper.
- Finding 5 (device label) stays `major`, which the verifier called defensible.
