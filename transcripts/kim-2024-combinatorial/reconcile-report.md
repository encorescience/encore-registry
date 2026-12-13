The reconciliation block is in `attempts/kim-2024-combinatorial-02.yaml`. `python tools/entry.py check entries/kim-2024-combinatorial` gives 0 errors, and `entry.py all` passed: `reproduce_kim_2024.ipynb` in 2090 s and the new `earlier_findings.ipynb` in 511 s. Nothing is committed.

**1. Blind: yes.** The audit hits are of two kinds. Some are the protocol's link to `docs/pilot-notes.md`, which appears in every run's prompt. The other is the author's own write of the `-02` record. The author's report also says it saw no earlier attempt. `blind: true`.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Fluorescence and neuropil matrices stored transposed and reshaped (critical) | still_present, checked here | 11 (new, on_prompt) |
| 2 | Trial outcome columns empty | still_present | 1 |
| 3 | No task context or pole position | still_present | 2 |
| 4 | ROI series time base; two BAYLORJH122 files with too few frame counts | still_present | 5 (and 7) |
| 5 | GoodTrials, StimTrials and PhotostimulationType have one value on every trial | still_present, checked here | 12 (new, on_prompt) |
| 6 | voxel_mask_index stored as uint8 | still_present | 3 |
| 7 | Imaging plane location V1 | still_present | 6 |
| 8 | session_start_time is the conversion date; ages inconsistent | still_present, checked here | 13 (new, on_prompt) |
| 9 | 76 fields of view against 78 | still_present | 8 |
| 10 | 52 sessions with the sample epoch at 2.57 s | still_present | 4 |
| 11 | RNN and AFF methods unavailable | still_present | 10 |

The checks in `earlier_findings.ipynb` found:
- **Finding 1:** in the first session of each of the 14 mice, the matrices equal those of version 0.260213.1642 transposed and reshaped. None equals them as stored.
- **Finding 5:** GoodTrials and StimTrials are true, and PhotostimulationType is 1, on all 71,870 trials.
- **Finding 8:** session_start_time is 2024-09-05 in 214 files and 2024-09-04 in 19. Each mouse has one age, and it differs from the newest version's for all 14 mice.

On finding 6, the two records disagree on a detail. The earlier one says every ROI has fewer than 256 pixels, so the index can always be unwrapped. The blind attempt finds 31 files where it cannot.

**3. New findings:** 9 is the only one no earlier finding points at, the fluorescence series carrying the neuropil series' description. Findings 11 to 13 are earlier problems added on prompt, not new ones.

**4. Outcomes that changed:** none. All 37 claims have the same outcome in both attempts:
- methods-imaging-cohort is partially_reproduced in both.
- fig6-rnn-reuses-cd is blocked in both, as methods_underspecified. The blind attempt first recorded it as not_reproduced and changed it to blocked during revision.
- The other 35 are blocked in both.

So the block has no `outcomes` items.

**5. What did not fit the protocol**
- **No history for the earlier entry.** The checkout is one squashed commit, so the `git show $c:` recipe returned the blind attempt's own entry, and `earlier-entry/` was empty. I found the earlier entry (`reproduce_kim_2024_combinatorial.ipynb`, `alm.py`) in commit 10c9660e on `origin/attempt/kim-2024-combinatorial`. That commit added the `-01` record, which is unchanged since. I copied it into `earlier-entry/` to read and emptied it again afterwards, because the folder is not git-ignored and would otherwise be committed.
- **No verifications in the earlier record.** The prompt says both attempts went through verification, but `kim-2024-combinatorial-01.yaml` has no `verifications` block. Its critical finding 1 was therefore never reviewed by a verifier.
- **Finding 11 is critical with no verifier.** I rated it critical because it matches the protocol's definition: the data are wrong and nothing in the files shows it. The site will not show it as critical until a verifier agrees.
- **Finding 1 checked on 14 files, not 233.** Comparing all 233 files took 54 min with an 8.1 GB peak, too much for a notebook. The notebook compares one session per mouse. It mentions the full run as not run here, and no number in the record comes from that run.
- **Finding 11's `fixed_in: 0.260213.1642` rests partly on the blind attempt's notebook.** That the newest version is in frame order comes from the selectivity check in `reproduce_kim_2024.ipynb`, not from `earlier_findings.ipynb`.
