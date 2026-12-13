I've written the reconciliation into `attempts/malfatti-2026-02.yaml`, and `python tools/entry.py check entries/malfatti-2026` reports 0 errors. I added `entries/malfatti-2026/earlier_findings.ipynb` and listed it in `entry.yaml`. The entry was locked and run: both notebooks pass, the new one in 383 s. Nothing is committed.

**1. Blind: yes.** The audit printed 7 lines and none points at an earlier attempt on this paper:
- the pilot-notes link inside the protocol text the author was given;
- the README's encorescience.org links;
- `git clone` / `git log` on the paper's own code repositories on GitLab;
- the record-writing script, which matched only on the registry's GitHub Actions URL.

The author's only look at another attempt was `fouke-2025-01`, a different paper, read as an example of a record. Both author reports say "I did not come across any earlier attempt's results."

**2. Earlier findings**

| Earlier | Topic | Status | Now |
|---|---|---|---|
| 1 | No cell traces, raw miniscope video only | still_present | 3 |
| 2 | Histology and caspase ablation group missing | still_present | 4 |
| 3 | Session6 is a copy of Session5 (13 mice) | still_present | 1 |
| 4 | sub-67111 session 2, Trial1 and Trial2 hold the same behaviour video | still_present (checked) | 18 |
| 5 | LFP clock about 8 s off in 4 control mice | still_present | 2 |
| 6 | LFP in microvolts but labelled volts; sub-67584 scale | still_present | 7 (scale in 9) |
| 7 | All subjects labelled female | still_present | 12 |
| 8 | sub-66415 genotype "unknown" | still_present | 10 |
| 9 | 7 miniscope mice, the paper used 6 | still_present | 13 |
| 10 | Short recordings, poor tracking in miniscope group | still_present | 6 |
| 11 | LFP session 7 missing | still_present | 4 |
| 12 | Counts and frame rate match the paper (a passed check) | not_checked | — |
| 13 | Question: spectrogram settings | still_present | 14 |
| 14 | Question: LED sync of the 4 offset mice | still_present | 2 |
| 15 | Session start times are placeholders | still_present | 11 |
| 16 | BehavOnly.py divides both session 5 halves by the whole recording | still_present (checked) | 19 |

- **Earlier 4, checked in the notebook:** both sub-67111 files have 30384 frames, and the pellet's x positions agree at r = 0.98, a median 0.97 px apart. For sub-67112 the same comparison gives r = -0.035. I added it as finding 18 with `found: on_prompt`, keeping the earlier rating of critical, which the earlier verifier agreed with.
- **Earlier 16, checked in the notebook:** per 10 min of its own half, session 5 has more prehensions than session 2: 123.1 against 88.7 total with the code's detection, 80.9 against 52.6 with the Methods'. I added it as finding 19 with `found: on_prompt`.
- **Earlier 12, checked in the notebook:** the counts and the 50 frames/s rate still match the paper. Tracked positions reach -13.4 px in x and -16.2 px in y, so "inside the frame" holds only to within a few pixels.
- **Earlier 10:** new finding 6 covers the short recordings. Its second part, the low LFinger1 tracking in the miniscope group, is in no finding of the new attempt, and I did not check it again.

**3. New findings:** 5, 8, 16 and 17. Findings 18 and 19 are the two I added on prompt.

**4. Outcomes that changed:** none. All 34 outcomes are the same in both attempts, so there is no `outcomes` list. The only difference is the reason given for the 20 calcium-imaging claims that depend on `pc-selection-counts`, plus that claim itself. The earlier attempt blocked them as `data_missing`, the new one as `too_large`, because it treats the raw video as the data and counts re-extracting traces from it as too much computation. The schema only records differences in the outcome itself, so this is not in the record.

**5. What did not fit the protocol**
- **No pilot notes for the new versions:** `docs/pilot-notes.md` has no sections for pilot-19 or pilot-20; it ends at pilot-14. I took the changes from `docs/protocol.md` instead:
  - pilot-19 asks each data finding for the notebook and cell that show it, and its versions;
  - pilot-20 stops recording checks that passed as findings rated `none`.

  The `protocol` field says this.
- **Earlier finding 12 has no status that fits:** it is a passed check, not a problem. Under pilot-20 it cannot be added as a finding, and the checker requires `now` for `still_present`. I recorded it as `not_checked`, and its note says the checks were run again and still pass. A status such as "not a problem" would fit it better.
