I've written the `reconciliation` block for `ramachandran-2026-02` and added two `found: on_prompt` findings (13 and 14). `python tools/entry.py check entries/ramachandran-2026` reports 0 errors. `entry.py run` passed both notebooks: `reproduce_ramachandran_2026.ipynb` in 747 s and the new `earlier_findings.ipynb` in 256 s. The new notebook is listed in `entry.yaml`, and I added a line about it to the README. Nothing is committed. The changes under `tools/` were already in the working tree before I started; I didn't make them.

**1. Blind.** Yes, `blind: true`. The audit printed four lines. Two are the runner URL, one appearing inside the record the author was writing. The other two are the pilot-notes link in the protocol text. None shows an earlier attempt's record, entry or results.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Units hold spike_times only, no waveforms | still_present | 1 |
| 2 | 84 files of 6 subjects have no trials | still_present | 2 |
| 3 | Recordings deposited more than once across subjects or conditions | still_present (checked) | 13 (on_prompt) |
| 4 | BH643_4500_67_50V raw file deposited twice | still_present | 6 |
| 5 | Stimulation parameters coded only in identifiers | still_present | 4 |
| 6 | Units files name a rigid silicon probe | still_present | 5 |
| 7 | Trial counts against 505; trial durations 2.2 s and 1.5 s | still_present | 7 |
| 8 | 18 subjects against 10 rats; ages all P24W, sex U | still_present | 10 |
| 9 | Methods give TBD 300 µs for 30 Hz, 0.6% (that is 0.9%) | still_present (checked) | 14 (on_prompt) |

- **Earlier 3:** the blind finding 12 is about spikes shared between units inside one file, not about files repeated across subjects. My check found 36 pairs of files whose spike counts correlate at 0.457 to 0.904, against at most 0.254 for every other pair. These cover all the pairs the earlier attempt named. The four pairs among files with trials also have identical trial tables. Two further pairs not in the earlier statement both involve BH703_1500_300_10v (0.496 and 0.511); I included them in finding 13.
- **Earlier 7 and 8:** the blind findings 7 and 10 only cover part of each, so I checked the rest in the notebook. The trial durations, the identical ages and the sex U entries are all still there; the notes say so.

**3. New findings:** blind findings 3, 8, 9, 11 and 12 match no earlier finding.

**4. Outcomes that changed:** none. Both attempts recorded all 34 claims as blocked with data_missing, so there are no `outcomes` items.

**5. What did not fit the protocol**
- The `earlier-entry/` copy was empty and the clone is shallow, so the `git show $c:...` route returns the blind entry, not the earlier one. Since no outcome differs, I didn't need the earlier code. A reconciliation where outcomes do differ would be stuck here.
- One status per earlier finding doesn't fit well when a blind finding covers only part of it, as with earlier 7 and 8. I marked both `still_present`, pointed them at the partial match, and put the uncovered parts in the note instead of adding separate findings.
- The first `entry.py run` failed on a transient connection reset while streaming. With fewer download threads (6) the rerun passed.
