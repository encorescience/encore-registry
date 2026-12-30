The reconciliation is written in `attempts/gonzalez-2026-02.yaml`, and `python tools/entry.py check entries/gonzalez-2026` gives 0 errors. No outcome, statement, note or notebook of the blind attempt was changed.

I did not run the whole entry. The four existing notebooks are listed at about 280 minutes, more than the time left. I ran only the new `earlier_findings.ipynb`, in the locked environment, and it passes in 40 s. Re-locking left the lock file unchanged. The workflow still has to run the entry in full.

## 1. Was the author blind?
Yes, so I set `blind: true`. The audit lines are the protocol's own link, the registry's address in the instructions and provenance, and one directory listing. That listing showed the file name `summaries/gonzalez-2026-01.md`. The author noted it, did not open it, and no result from it appears in the transcripts.

## 2. Earlier findings

| Earlier | About | Status | Now |
|---|---|---|---|
| 1 | Two-maze sessions not labelled | Still present | 3 |
| 2 | RSC cell labels against the paper's counts | Still present | 7 |
| 3 | Position scale of M05_ses-20240729 | Still present | 6 |
| 4 | Position conversion factor 0.01 | Still present, on prompt | 13 |
| 5 | Length of the two mazes | Still present, on prompt | 14 |
| 6 | No respiration times in odor sessions | Still present, on prompt | 15 |
| 7 | What half-window subspaces are compared with | Still present | 11 |
| 8 | Dimensions of the sleep subspaces | Still present, on prompt | 16 |
| 9 | Unnamed standard error in cell counts | Still present, on prompt | 17 |
| 10 | 6 s clock offset in M05_ses-20240731 | Still present | 1 |
| 11 | No trials table | Still present, on prompt | 18 |
| 12 | Form of Hill's measure | Still present, on prompt | 19 |

Findings 8 and 12 were checked in the paper's text, as they are not about the files.

## 3. New findings
2, 4, 5, 8, 9, 10 and 12.

## 4. Outcomes that changed
Six claims were tested by both attempts and differ:

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| fig1g | reproduced → partial | `label` | Only reading (b) passes in both. This attempt lowered it for the failing readings and seeds. |
| ed5c | reproduced → partial | `reading` | The earlier attempt kept the full fit's dimensions in each subsample; this one tested them again. |
| fig2d | partial → reproduced | `reading` | The earlier trials left out running near the wells. The evidence supports reproduced. |
| fig3b, bursts | not reproduced → partial | `label` | The numbers are the same and the criterion has no partial clause. The evidence supports partial. |
| fig5b, post-maze | reproduced → partial | `reading` | Counting the bins cut by a ripple's edges moves p from 0.052 to 0.043. |
| fig5b, pre-maze | not reproduced → partial | `data_used` | The CA1-RSC tests use 12 sessions against 11. With 12, this attempt gives p = 0.0497. |

For ed5c, fig2d and the two fig5b claims I ran small checks on the 12 novel-maze sessions, applying both attempts' rules. They are outside the entry, and the notes say so. All confidences are high. I gave no supported outcome for fig1g, ed5c or the two fig5b claims, because each rests on a borderline test or on seeds that disagree.

Thirteen more claims were blocked earlier and tested now:
- **ed7:** an `error` in the earlier attempt, whose summary cell failed on sessions with fewer than ten dimensions.
- **The other twelve:** fig1i, ed9, fig4c, ed14c, ed16, fig4e, fig5d, fig5e, fig5f, ed3b, ed12 and ed8c. The earlier run did not reach them.

## 5. What did not fit the protocol
- No `cause` covers a claim the earlier run did not reach for lack of time. I left the cause out for those twelve, and each note says so.
- `reading` is a loose fit for the ripple edge bins, which are a coding detail and not a choice a reader of the paper would notice.
- Several criteria have no partial clause, which is behind the fig3b difference and part of the fig1g one.
- The two attempts rate the same problem differently: earlier findings 2 and 3 were major, and this attempt has them as minor. The block has no field for that, so it is in the notes.
