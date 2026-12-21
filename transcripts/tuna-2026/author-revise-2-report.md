No outcome changed. The round-2 verifier agreed with all 24 outcomes and found no finding rated `critical`, so nothing goes under `proposed` and the round has no `findings` entries. The entry re-ran from a clean environment (`python tools/entry.py all`: 0 errors, 24.2 min) and the numbers came out the same; I spot-checked the ones the conclusions cite. Nothing is committed.

**Text corrected where the verifier found it unsupported by the outputs:**
- **Signal starting times** (cell 7, the Summary, the README, finding 1): on the file's own clock, no stimulation bout falls inside the recording in 15 of the 16 files. In TTFM7-2 extinction the first 7 bouts fall inside it, but at the wrong samples. Finding 1 now says the bouts run from 176 to 1960 s, where it said 1 to 1960.
- **Clock check** (cell 13, the Summary, the README, finding 1): the claim is now limited to what cell 12 shows.
  - It is clear in the four ChR2 extinction sessions.
  - It is less clear in the 5-trial ChR2 baseline sessions, and weak for TTFM2.
  - The mCherry baseline sessions vary as much in single seconds.
  - The mCherry clock is stated as assumed.
- **fig5ij counting** (cells 48, 49, 53, the notes, the deviation): the code now counts the claims file's partial clause, which requires the mCherry z to be at most 1.68.
  - IL-dHPC: 48/112 pairs meet the full condition and 46/112 the partial clause. Neither is a majority alone, but 94/112 meet one or the other, so the median pair is partial.
  - The counts and the outcome (partially reproduced) are as before.
- **README run time**: now about 25 minutes, 6 of them to stream the files.

**Outputs added for statements that had none:**
- The bouts that fall inside each recording on the file's own clock (cell 6).
- The TTFM7 file note "Complete available source recording preserved" (cell 8).
- The coherence of five random phases, about 0.40, which is why the 5-trial baseline sessions are noisy (cell 12).
- The correlation of TTFM7 channels 21 and 30 (0.999994 in baseline, 0.72 in extinction), with the session dates and subject descriptions of TTFM7 and TTFM7-2 (cell 14). Cell 15's text now matches these.

**Record:** I added round 2 under `verifications`, with the verifier's reason for each claim in its own words and my response. Round-1 problems 9 and 10 apply to no single claim, so I recorded them in round 1's `reviewed` text.

**Not changed:** the points the verifier left open are still open, as it said, and none changes an outcome under the claims file:
- the majority-of-channels rule;
- the psd-8hz-peak local-peak reading, which is already a question in `questions/tuna-2026.yaml`;
- ART reading a;
- the power-null calibration.

The record's schema has no field for fixes that belong to no claim. The text corrections above are named only in round 2's `reviewed` text and in the fig5ij response.
