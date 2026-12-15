## Reconciliation report: cowley-2024-02 against cowley-2024-01

The `reconciliation` block is in `attempts/cowley-2024-02.yaml`, and `python tools/entry.py check entries/cowley-2024` reports 0 errors. I added three findings with `found: on_prompt` (numbers 7, 8 and 9). I changed no outcome, statement or notebook of the blind attempt. The new notebook `entries/cowley-2024/earlier_findings.ipynb` is listed in `entry.yaml`, with one line about it in the README. Nothing is committed.

**The entry run is not a clean pass.** `entry.py run` hit the 2-hour command limit while it was on notebook 04, after 01, 02 and 03 had passed (about 10, 59 and 40 min). There was no time for a second full run before 18:08. So I ran 04 and `earlier_findings.ipynb` separately, with the same nbconvert command, environment and kernel that run had built. Both passed (801 s and 198 s), and their outputs match the record. Because of the split run, there is no `.clean-run.json` stamp.

### 1. Blind
`blind: true`. The audit's hits are only these:
- the protocol's link to the pilot notes;
- the clone of the paper's code repository;
- the author writing its own record;
- an `ls attempts | grep cowley` that listed only `cowley-2024-02.yaml`.

The author's report also says it came across no earlier attempt.

### 2. Earlier findings
| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Imaging files name no LC type | still_present | 2 |
| 2 | No stimulus presentation times | still_present | 2 |
| 3 | Whole-frame ROI mask, 30 Hz dF/F, backward timestamps | still_present | 2 (backward timestamps checked here: 7 of 36 files) |
| 4 | Positions labelled meters hold mm | still_present | 3 |
| 5 | Song labels too long, NaN description on an int64 series | still_present | 4 |
| 6 | Female size scale is twice the Methods' | still_present (checked) | 7, new |
| 7 | Test split not published | still_present (checked) | 8, new |
| 8 | Permutation statistic not named | still_present | 6 |
| 9 | Meaning of "clipped to 1" in CLIP | still_present | 6 |
| 10 | No code for the static bank; 0.46 patch height | still_present (checked: r 0.9084 at 0.46, 0.9952 at 0.55) | 9, new |

### 3. New findings of the blind attempt
Findings 1 and 5. Finding 6 also adds questions (2) and (4).

### 4. Outcomes that differ
| Claim | Earlier → now | Cause | Supports |
|---|---|---|---|
| fig1e-distance-changes | not → partially | `label`: same numbers; the earlier attempt adopted the means reading, this one took the better of the two readings the criterion names | partially_reproduced |
| fig1e-sine-proportion | reproduced → partially | `random`: same code; LPLC1's p is at most 0.014 in the earlier draw and 0.023 here | none |
| extfig3d-ko-vs-do-nok-runs | not → reproduced | `data_used`: different test-frame samples; reading b gives 9 and 7 earlier, 8 and 4 here | none |
| fig4-single-inactivation-small | partially → reproduced | `data_used`: the earlier LC10bc sine value is 0.303, at the chosen cut; the largest here is 0.212 | none |
| fig4bc-clip-contributors | partially → not | `data_used`: same code; reading a's set-to-1 rule turns on the signs, which differ with the frames | none |
| extfig2-simulation-recovery | reproduced → not | `error`, in the earlier attempt (details below) | not_reproduced |

On extfig2: the earlier attempt's numpy rewrite departs from the paper's 16-unit script. It trains 15 epochs where the script has 25, on 17 data sets where the script uses 9, and from fresh weights. The script re-seeds before building each network. I checked with the entry's Keras that this makes KO and noKO start at the ground-truth weights.

### 5. What did not fit the protocol
- **Wrong commit from the given command.** The checkout was a shallow clone, so `git log -1 -- attempts/cowley-2024-01.yaml` returned the current commit. That commit holds the blind entry, not the earlier one. I unshallowed the clone and used commit 1393a3c7, from the earlier author run (logged as a failure).
- **`earlier-entry/` was empty.** I filled it from that commit.
- **No verifications in the earlier record.** `cowley-2024-01.yaml` has no `verifications`, though the prompt says both attempts went through verification.
- **A partly reported finding has no status of its own.** Earlier finding 3 is mostly reported in blind finding 2, but not its backward timestamps. The schema allows one `now` per finding, so I pointed it at 2 and put the timestamp check in the note.
- **The entry is too long for one command.** Its total runtime (about 2 h 10 min) is more than the 2-hour limit per command, so `entry.py run` cannot finish in one call.
