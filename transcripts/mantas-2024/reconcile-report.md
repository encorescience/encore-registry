The reconciliation block is in `attempts/mantas-2024-02.yaml`. The entry check gives 0 errors, and both notebooks pass in a clean run (122 s and 37 s). The blind attempt's outcomes, notes, 21 findings, claims file and notebooks are unchanged. Nothing is committed.

## 1. Blindness
The author was blind (`blind: true`). The audit's lines are links in the README and protocol, the prompt's own ban on looking, this attempt's run address, and one `git log` that printed nothing. The author saw that version 0.261020.1002 exists, but no results from it.

## 2. Earlier findings

| Earlier finding | Status | Now |
|---|---|---|
| 1. Histology, nosepoke, qPCR and cMfn2KO data missing | still present | 11 (GEO part in 20) |
| 2. Arrow maze files hold pose only | still present | 3 |
| 3. Open field sessions named `tmaze` | partly fixed (87 files, now explained in each) | 22, on prompt |
| 4. Groups only in free text | partly fixed (now a metadata field; names still differ) | 23, on prompt |
| 5. Conflicting genotypes and groups | partly fixed (one genotype per mouse) | 4 (group conflicts in 24, on prompt) |
| 6. Motif labels are not the paper's | still present | 1 |
| 7. Motif labels early in time | fixed (labels now start at 0.5 s, not 0 s) | |
| 8. Smoothing and lag of z-scored photometry undocumented | still present | 25, on prompt |
| 9. Recording counts differ from the legends | partly fixed (maze now has 18 controls) | 8 |
| 10. Experiments not in the preprint | partly fixed (cohorts now named) | 26, on prompt |
| 11. Arch light label on day 1 | still present | 9 |
| 12. Wrong session descriptions | partly fixed (GCaMP text corrected) | 5 |
| 13. Water drop files described as reaching | partly fixed (explained only in the dandiset description) | 27, on prompt |
| 14. Seven short photometry recordings | still present | 7 |

The check for finding 5 turned up a second mouse with conflicting groups. Mouse 730156 is a TeTx mouse in the open field and a control in the arrow maze, so it bears on both the Figure 5 and Figure 6 groups.

## 3. New findings
2, 6, 10, 12, 13, 14, 15, 16, 17, 18, 19 and 21. Finding 20 also has no pointer, but its content is in earlier finding 1.

## 4. Outcomes that changed

| Claim | Earlier → now | Cause | Confidence |
|---|---|---|---|
| `fig3e-dlight-dcp-ccp-reward` | not → partially reproduced | label | high |
| `fig4b-speed-correlation-dcp` | not → partially reproduced | label | high |
| `fig6c-maze-locomotion` | not → partially reproduced | label | medium |
| `fig6d-maze-preference-learning` | blocked → partially reproduced | reading | high |
| `fig6d-maze-efficiency` | blocked → reproduced | reading | high |

- **`fig3e` and `fig4b`:** the same half fails in both attempts. The earlier one treated that half as the point of the claim, and this one counted the other half as a partial result.
- **`fig6c`:** both attempts find a group effect with the cleaned tail base and no day 4 difference. The added control mouse is not the reason: the earlier code gives the same pattern with it. The earlier attempt also weighed three readings that keep tracking jumps, hence medium confidence.
- **`fig6d` (both):** neither version has end-zone entries. The earlier attempt blocked the claims, and this one rebuilt the entries from pose. The efficiency result is fragile, as 17 of 36 variants meet the whole criterion.

I left `supports` out of all five. The first three turn on a labelling rule the protocol does not settle, and the last two on a choice only the paper's authors can confirm.

## 5. What did not fit in the protocol
- **Partial or not reproduced:** there is no rule for a claim whose main half fails while the other holds. That alone explains `fig3e` and `fig4b`, and most of `fig6c`.
- **One `now` per finding:** earlier finding 5 continues in both 4 and 24. I pointed it at 4, so 24 has no pointer but is not new.
- **Blocked, then tested:** no cause describes this well. I used `reading`.
- **Pilot notes:** `docs/pilot-notes.md` stops at pilot-14, so I took the later changes from `docs/protocol.md`. No outcome clearly traces to a protocol change, though the newer rule on assumptions fits the two `fig6d` claims.
- **Checks outside the notebook:** the `fig6c` and `fig6d` reruns without the added control mouse were run only for this diagnosis. Their numbers are in the outcome notes, not in a notebook.
