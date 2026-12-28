I've written the `reconciliation` block in `attempts/hires-2015-02.yaml` and added the new notebook `entries/hires-2015/earlier_findings.ipynb`, listed in `entry.yaml`. Relocking left the lock file unchanged. The entry check passes, and the full run passes: the main notebook took 3134 s and the new one 624 s. Nothing is committed.

**1. Blind: yes.** The audit printed five lines. Three are the protocol and README text, which mention the registry's website. One is the README line naming the site. The last is the author writing its own record. Nothing in the transcripts fetches the website or opens an earlier record or entry.

**2. Earlier findings.** All nine are still present. This is the same dataset version, so nothing could have been fixed.

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1. Voltage timestamps 10 ms after spike timestamps in 36 files | still_present | 15 (new, major) | L4 C2 touch peak is 21.5 ms on the voltage clock vs 8 ms elsewhere |
| 2. Voltage conversion off by 1000 in 38 files | still_present | 16 (new) | 38 files span 1.9 to 26.0 µV, 14 span 3.2 to 28.4 mV |
| 3. `theta_filt` is not the source of the stored amplitude and phase in 38 files | still_present | 17 (new) | up to 47.5 deg apart |
| 4. `set_point` has the wrong description | still_present | 18 (new) | see below |
| 5. `pole_position` scales | still_present | 5 | same field |
| 6. Genotypes missing, 23 subject ids vs 21 mice | still_present | 3 (and 2) | same subjects |
| 7. Files named "ogen" with no stimulus | still_present | 19 (new) | 30 files declare a stimulation site but hold no stimulus series |
| 8. `first_lick_time` vs the lick series | still_present | 20 (new) | 102 of 3426 trials differ by more than 100 ms; 47 and 136 trials have only one of the two |
| 9. Analysis code not public | still_present | 10 (findings 10 to 14 ask for the same methods) | paper finding, not checked in the notebook |

- **Finding 4 was partly miscounted by the earlier attempt.** `set_point` has missing values in one file (Cell 42), not 23. The 23 are files whose `theta_at_base` has missing values in its first 20 s.
- **The finding 1 check also bears on the blind attempt's finding 1.** Cells 20 and 40 are the only two files without the 10 ms offset whose voltage and `theta_filt` look like those of the 36 offset files.
- **Severity of the six new findings:** I rated the clock finding (15) major, since the files show the two series disagree, and the other five minor. None of these ratings has been through a verifier.

**3. New findings in hires-2015-02** (no earlier finding points at them): 1, 4, 6, 7, 8, 9, 11, 12, 13, 14.

**4. Outcomes that differ (9 claims):**

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| recordings-mice | not_reproduced → partially_reproduced | label | same numbers |
| behavior-whisking-bouts | not_reproduced → partially_reproduced | label | same numbers |
| behavior-touches-reaction | not_reproduced → partially_reproduced | label | touch count 3.00 vs 3.457 because the earlier attempt also counted trials with no touch; both fail |
| latency-determinable | not_reproduced → partially_reproduced | label | 7 vs 6 outside cells, both against 4 |
| table1-l4-c2 | reproduced → partially_reproduced | claims_changed | earlier criterion passed at 15 of 18, now all 18 are needed; supports partially_reproduced |
| table1-l4-outside | blocked → partially_reproduced | claims_changed | supports partially_reproduced |
| fig6s1b-clusters-less-variable | reproduced → partially_reproduced | claims_changed | criterion now also tests the example cell and all five groups |
| fig4c-phase-decoding | not_reproduced → blocked | label (medium confidence) | see below; supports blocked |
| fig5-modulation-correlations | blocked → reproduced | label (medium confidence) | see below |

- **fig4c:** the earlier attempt reached 76% correct only by drawing its test responses from the same rates the classifier used. Both attempts are far from the paper's values. The outcomes differ because the two attempts applied the criterion's "else methods_underspecified" differently.
- **fig5:** the numbers are similar, and in both attempts the claim holds under some combinations of readings and fails under others. The earlier attempt blocked it; this one recorded reproduced without marking the outcome as resting on an assumption.

**5. What did not fit the protocol:**
- **Missing protocol notes.** `docs/pilot-notes.md` has notes only for pilot-12 to pilot-14, and none for pilot-15 to pilot-20. I described those versions from the protocol text and the commit history. The commit history calls the blind-repeat version pilot-11 where the notes say pilot-12.
- **Rewritten claims file.** The claims file was rewritten under pilot-20, after the earlier attempt. That is the cause of three of the differing outcomes. I had to fetch git history to recover the old criteria, because the checkout is shallow.
- **The commit to read the earlier entry from is this run's own commit.** Because of the shallow checkout, `git log` on the earlier record gives the latest commit (e4cfabf6), whose entry is the blind attempt's. I used the `earlier-entry/` copy instead.
- **Runtime.** The main notebook took 52 minutes, close to the 60-minute limit, although `entry.yaml` says 30.
