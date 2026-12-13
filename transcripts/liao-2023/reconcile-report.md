I've written the reconciliation block into `attempts/liao-2023-02.yaml` and added `entries/liao-2023/earlier_findings.ipynb` to the entry. The entry is locked, both notebooks ran clean (main 1045 s, new notebook 255 s), and `python tools/entry.py check entries/liao-2023` reports 0 errors. Nothing is committed.

**1. Blind: yes.** The audit flagged five lines in this attempt's author transcripts. Three are the protocol's link to the pilot notes, one is the author cloning the paper authors' own code repository, and one is the author writing its own record. None of them shows anything from liao-2023-01.

**2. Earlier findings**

| Earlier finding | Status | Now |
|---|---|---|
| 1 Unnamed columns of `data_36columns` | still_present | 1 |
| 2 Trial epochs for 12 of 33 rats, tracking for 19, status columns undescribed | still_present (checked in the new notebook) | 7 |
| 3 SLR107/108 right CM columns hold zeros | still_present | 2 |
| 4 Percentile labels undocumented | still_present | 1 |
| 5 Arena ellipse stored as undescribed text | still_present | 1 |
| 6 pi against pi/2 (Results vs Figure 2E legend) | still_present | 4 |
| 7 Questions for the authors | still_present | 5 |

Finding 2 was the only one liao-2023-02 had not reported. The notebook finds 12 of 33 rats with trial rows (1,425 rows) and 19 rats with tracking (302 of 495 files). The status columns take the values 0, -1 and -2 and no file describes them. I added this as finding 7 with `found: on_prompt`.

**3. New findings:** 3 (the uncorrected 9.5 ms sensor delay) and 6 (the CW/CCW split of `figure_2_D.m` puts a peak at lag 0 by itself).

**4. Outcomes that changed (earlier → now)**
- **fig1f** (not → reproduced) and **fig1h** (partial → reproduced): `claims_changed`, high confidence. The reader replaced the least-squares fit with the cross-entropy fit from the authors' code before this attempt. Under least squares both attempts miss the fig1h SDs. For fig1f the two least-squares fits also differ from each other (-31.19/18.93 against -17.1/none); I did not separate why.
- **fig6bc** (partial → reproduced): `error` in the earlier attempt, high confidence. It did not apply the authors' 9.5 ms sensor delay, which neither the files nor the paper states. I reran the blind attempt's analysis without the shift as a check; the script is not committed. It gives modes at exactly the earlier 1.77 and 4.91 rad, against 0.98 and 4.12 with the shift. The two attempts' inspiration onsets agree within 0.5 ms.
- **figs3cdef** (not → reproduced): `error` in the earlier attempt, medium confidence. The same check gives 5/11/16 rats with the shift and 3/9/16 without it. The earlier attempt's even lower locomotion count (5) also comes from placing tracking frames without the Video Boundary from `general/notes`.
- **figs3ab** (partial → reproduced): `unclear`, low confidence. With the code's peak-interval rule, the shift decides the result (CCW p 4.74e-05 with it, 0.261 without). Without the rule or the shift the check gives p 0.0055, so the earlier p of 0.356 also depends on other choices I did not separate.
- **fig2d-yaw-lag-difference** (partial → not): `reading`, medium confidence. The earlier attempt rectified each sample to split CW and CCW (+1 to +2 ms). The blind attempt assigned each snippet by the sign at onset, as `figure_2_D.m` does (-1.6 to +0.8 ms), then set that split aside as biased.
- **fig5b-neck-phase-shifts** (not → partial): `data_used`, medium confidence. The attempts used different channels and segments. Only the blind attempt's segment counts match the legend. Its partial outcome rests on CT clearing its bound by 0.005 pi.

**5. What did not fit the protocol**
- **No earlier history:** the checkout was a one-commit shallow clone, so the prescribed `git log -1 -- attempts/liao-2023-01.yaml` returned the current commit. That would have made `earlier-entry/` a copy of this attempt's entry, and the folder was empty anyway. I ran `git fetch --unshallow` and took the earlier entry from commit 6115457 (`liao.py`, not `liao2023.py`). `earlier-entry/` is not gitignored, so the workflow should keep it out of the commit.
- **Earlier attempt never verified:** the commit that holds liao-2023-01 is marked "author (failure)", and the record has no `verifications` block. This contradicts "both have been through their verification rounds".
- **Not independent of the code:** the blind attempt used the paper authors' code, which the dandiset's description links. Several outcome differences come from following that code, not from a different reading of the paper.
- **Claims changed:** the claims file changed between the attempts, which the prompt did not mention.
