The reconciliation block is written into `attempts/dard-2022-02.yaml`. The entry check reports 0 errors and all four notebooks pass a clean run. The new notebook is `entries/dard-2022/earlier_findings.ipynb` (runs in 95 s), added to `entry.yaml` and the README. The lock file did not change. Nothing is committed; the changes under `tools/` were already in the checkout and are not mine.

**1. Blind: yes.** The audit's hits are a link to the pilot notes, the author grepping its own record and transcripts, and cloning the paper's code. Each author report says "I came across no earlier attempt."

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Undocumented movement labels | still_present | 1 |
| 2 | No hemisphere recorded | still_present | 2 |
| 3 | Electrophysiology, histology, axon imaging before P9 missing | still_present | 3 |
| 4 | No DF/F series; axon ROIs undescribed | still_present (checked) | 14 |
| 5 | No noise class | still_present (checked) | 15 |
| 6 | 190927_a000: 11,873 frames, 12,500 timestamps | still_present (checked) | 16 |
| 7 | Two epochs stop before they start | still_present | 4 |
| 8 | Methods vs code (SCE peak rule, immobility test, post-movement measure) | still_present | 7 (immobility part only) |
| 9 | How PMTH significance is read | still_present | 10 |
| 10 | Test for 2S1B and label mapping | still_present | 11 |
| 11 | Legend counts disagree with the tables | still_present | 12 |
| 12 | Figure 5 code uses all 53 sessions, not the 43 marked 5C | still_present (checked) | 17 |

Findings 14 to 17 are new entries in `-02`'s findings, marked `found: on_prompt`.

**3. New findings of `-02`:** 5, 6, 8, 9, 13.

**4. Outcomes that changed**

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| fig1b | partial → reproduced | reading | Earlier took SCE peaks strictly above the threshold (48.8 / 49.2 / 29.1%). Its own variant keeping peaks at the threshold, as CICADA's `find_peaks` does, was already within tolerance. `-02` keeps them and uses CICADA's per-cell count (55.0 / 55.1 / 33.4%). |
| fig2a | partial → reproduced | reading | Same numbers. Earlier judged the 0 to 2 s window mean, `-02` single bins. |
| fig2s1a | not → reproduced | reading | Same as fig2a; the window means agree to about 0.002. |
| fig2b | partial → reproduced | error, earlier | Only P10 differs: 34.3% against 35.4%, lower bound 35.1. The earlier helper's window does not follow the CICADA code the criterion cites (that code includes the end frame and drops windows across imaging pauses). I reran both functions on that session and got both values. Supports reproduced, high confidence. |
| fig5c-crosscorrelogram | partial → reproduced | reading | Earlier used the paper's lag axis, which `-02` shows is half a frame off (P5-8 peak at +0.167 s against +0.083 s). At T = 1 s the P5-8 asymmetry still fails the criterion's half-of-P9-12 test, so `-02`'s outcome also depends on reading T = 1, 2 and 5 s as alternatives. |
| fig5b-model, fig5c-model | blocked → reproduced | error, earlier | Earlier blocked both as `too_large` without estimating the time. `-02` built and ran the LIF model in about 45 minutes. Medium confidence; supports reproduced for fig5b only. |

**5. What did not fit**
- **Earlier attempt not verified.** The prompt says both attempts went through verification, but `dard-2022-01` was written by an author run marked "failure" (commit `3b680c30`), and its record has no verifications.
- **Wrong commit for the earlier entry.** The checkout was shallow and `earlier-entry/` was empty. The suggested `git log -1 -- attempts/dard-2022-01.yaml` returned HEAD, which is `-02`'s entry. I deepened the history and took the earlier entry from `3b680c30`, then emptied `earlier-entry/` again so it is not committed.
- **No cause fits an untested claim.** None of the causes covers a claim blocked because the author ran out of time. I used `error` for the two model claims; a cause like "not tested for time" would describe them better.
- **One earlier finding, several problems.** Earlier findings 8, 10 and 11 each bundle several problems, and `-02` reports only some of each. `now` takes a single number, so the parts it did not report are described in the notes.
