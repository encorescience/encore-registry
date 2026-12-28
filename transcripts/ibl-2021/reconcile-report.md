I've written the `reconciliation` block in `attempts/ibl-2021-02.yaml` and added `entries/ibl-2021/earlier_findings.ipynb` to `entry.yaml`. `python tools/entry.py check entries/ibl-2021` reports 0 errors. One thing is not clean: in both full runs, the blind attempt's own notebook `ibl_2021.ipynb` finished with no errors but took 66 minutes, over the 60-minute limit, so `run` marks it FAIL. The new notebook passed both times (319 s and 335 s). Nothing is committed.

**1. Blind.** Yes (`blind: true`). The audit lines are the author's own statement and links to the pilot notes. The author saw only the claims file, which names ibl-2021-01 as the source of the lab-link claim and cites the "answers of 2026-10-22". That shows the earlier attempt existed and some of its method choices, but none of its results. No transcript reads the earlier record, entry or questions.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | Sessions before 2019-06-11 missing | still_present | 2 |
| 2 | No training status in the files | still_present | 3 |
| 3 | One session deposited under two mice | still_present | 1 |
| 4 | probabilityLeft varies in basic-task sessions | still_present | 5 |
| 5 | session_start_time is local time labelled UTC | still_present | 4 |
| 6 | Wheel data and timestamps differ in length; wheel reversed in ibl_witten_07 | still_present (checked in notebook) | 10 |
| 7 | Missing stimulus onsets; responses before onset | still_present | 9 |
| 8 | ZM_1367 session uses 4% and 8% contrasts | still_present (checked in notebook) | 11 |
| 9 | Paper's proficiency criteria disagree with Appendix 1 | not_checked: about the paper's text, not the files | – |
| 10 | Metadata do not say which mice are the paper's | still_present (checked in notebook) | 12 |

- **Finding 6:** the notebook finds the same 807 mismatched files and 16 with no wheel series. The reversal covers the first five sessions of ibl_witten_07, not just the one session checked before.
- **Finding 7:** finding 9 has the same 257021 trials without an onset. It doesn't mention responses before the onset; the notebook finds those still there (1554 trials in 229 sessions, against 1,541 in 220 as the earlier attempt counted).
- **New entries:** findings 10 to 12 are added to ibl-2021-02 with `found: on_prompt`. Severities are major, minor and minor, matching the earlier record's `findings_review`.

**3. New findings:** 6, 7 and 8. No earlier finding points at these.

**4. Outcomes that differ**

| Claim | 01 → 02 | Cause | Confidence | Supports |
|---|---|---|---|---|
| fig2g-days-differ-across-labs | partially → not reproduced | data_used | high | – |
| fig2bc-threshold-bias-iqr | partially → not reproduced | label | medium | – |
| fig2s2-variability-decreases | partially → reproduced | reading | medium | reproduced |
| fig3s2a-trial-duration | partially → not reproduced | label | high | – |
| fig3s1bc-choice-consistency-full | not → partially reproduced | label | medium | partially_reproduced |
| fig5cf-glm-weights | partially → reproduced | data_used | low | reproduced |

- **fig2g:** ibl-2021-01 kept SWC_030 and got p = 0.029; ibl-2021-02 left it out and got p = 0.05013. The criterion asks for p < 0.001, which neither is near, so the two outcomes split on a 0.05 line the criterion doesn't contain.
- **fig2bc:** on the same rolling median the numbers are close. ibl-2021-02 decided on scipy's medfilt, under which the threshold range doesn't narrow. The criterion defines only "reproduced".
- **fig2s2:** the attempts count training days differently. ibl-2021-02 used the code's training day; ibl-2021-01 numbered only the kept days.
- **fig3s2a:** almost identical numbers (median 420.45 against 419.0 ms), labelled differently.
- **fig3s1bc:** the same result, one part failing and one holding, labelled differently.
- **fig5cf:** under reading (b) the mice differ. ibl-2021-01's basic unrewarded weight is 0.2966, just below 0.297; ibl-2021-02's is 0.303.
  - I also found a mistake in ibl-2021-02: its "visual weights increase with contrast" test leaves out the 50% weight. Under reading (a) the mean 50% weight is 8.048 against 3.616 at 100%, so its statement doesn't hold there.
  - This doesn't change its outcome, which rests on reading (b), so it's in the note and not the cause.

**5. What did not fit the protocol**
- **Earlier entry:** the repository history is squashed into one commit, so `git log -1 -- attempts/ibl-2021-01.yaml` returns HEAD, and `git show $c:entries/ibl-2021/` gives ibl-2021-02's entry. I used the `earlier-entry/` copy for the earlier code instead.
- **Pilot notes:** `docs/pilot-notes.md` has no sections for pilot-11 or pilot-15 to pilot-20. The `protocol` text covers pilot-12 to 14 from those notes and takes the later changes from `docs/protocol.md` and `tools/entry.py`. Without the history I couldn't confirm that the six claims' criteria were worded the same when ibl-2021-01 ran.
- **Notebook time limit:** see the top. The time is mostly spent streaming the files, and it went over the limit in both runs.
- **Finding 9:** this is a finding about the paper, and the not_checked option ("cannot be checked on this version") fits it only loosely.
- **Diagnosis:** I had three helper agents do first-pass diagnoses of the six outcomes while the entry ran. I checked their main points against the notebooks and transcripts myself.
