The reconciliation of `schwab-2020-02` with `schwab-2020-01` is written in `attempts/schwab-2020-02.yaml`. `entry.py check` gives 0 errors, and all three notebooks pass in a clean environment (182, 1126 and 165 s). The blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged. Nothing is committed.

## 1. Was the author blind?
Yes, `blind: true`. `summaries/schwab-2020-01.md` was left in the checkout during author-revise-1. The author noticed it, wrote that they would not open it, and reported that they had not. The other audit lines were links and instruction text.

## 2. Earlier findings

Eleven were checked on version 0.261214.1219. Finding 12 is about the paper alone.

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | The files do not say which units the paper kept | still present | 31 (added) |
| 2 | No identifier across consecutive files | fixed | |
| 3 | Inconsistent location labels | partly fixed; 18 units still "Thalamus" | 6 |
| 4 | Paper's units missing from the curated tables | partly fixed; 391 of 394 found, 13 only among sorted units | 5 |
| 5 | Session dates two days late | fixed | |
| 6 | Sort labels and quality values | fixed | |
| 7 | Error trials and movement ends | fixed | |
| 8 | File without a trials table; a spike train stored twice | still present | 2, and 32 (added) |
| 9 | Files name only the preprint | fixed | |
| 10 | EMG and stimulation mapping absent | still present | 33 (added) |
| 11 | Direction of the z axis | fixed | |
| 12 | Numbers that disagree within the paper | still present | 16 |

Findings 31 to 33 are marked `found: on_prompt`.

## 3. New findings
1, 3, 4, 7 to 15 and 17 to 30. Finding 10 (three missing units) overlaps with earlier finding 4, whose `now` can hold only one number.

## 4. Outcomes that changed
Eleven of the 21 claims tested by both attempts differ.

| Claim | Earlier → now | Cause | Why |
|---|---|---|---|
| `table1-unit-counts` | not → reproduced | claims changed | Paper's unit list (207 and 184), not every labelled unit (268 and 279) |
| `hold-period-ramps` | partially → reproduced | claims changed | Same unit rule; slope difference p = 0.042, now 0.15 |
| `monophasic-more-in-vla` | not → reproduced | claims changed | Same unit rule; p = 0.051, now 2e-06 |
| `integrated-change-positive` | partially → reproduced | claims changed | Same unit rule, plus the units added in the new version |
| `fig3a-vla-leads-gpi` | not → reproduced | claims changed | Same unit rule; p = 0.079, now 0.021 |
| `mvt-responsive-fraction` | reproduced → partially | claims changed | The criterion now also asks for a significant difference between areas |
| `figs3-emg-onset` | blocked → reproduced | claims changed | Onset rules are now named, and the Dryad deposit is a dataset |
| `fig6-simulation` | blocked → reproduced | claims changed | The criterion now tests the stored simulation output |
| `increases-most-common` | partially → reproduced | reading | What the ISI function holds before a trial's first spike and after its last |
| `fig5-vla-decrease-after-gpi-bursts` | not → partially | reading | Whether VLa rates in movement periods enter the averages; the evidence favours neither outcome |
| `fig4-ccf-rare` | not → reproduced | error, earlier attempt | `_lag_counts` in `gpivla.py` uses 1 ms bins that do not fit the sample grid |

For `fig4-ccf-rare`, p goes from 0.043 to 0.230 and 0.412 once spikes are shifted by less than one sample. I tested this on whole recordings with the paper's units only, not on rest, movement or the earlier attempt's own 338 pairs.

## 5. What did not fit in the protocol
- **Leftover summary:** `tools/blind.sh` did not remove `summaries/schwab-2020-01.md`. It should.
- **Missing notes:** `docs/pilot-notes.md` has no headings for pilot-11 or pilot-15 to pilot-20. `docs/protocol.md` covers 18 to 20 only, so the changes of 11 and 15 to 17 are described in neither.
- **Findings with two parts:** `now` takes one number, but earlier findings 4 and 8 each match two. The second number is in the note.
- **One cause per outcome:** `integrated-change-positive` needed both the new unit rule and the new dataset version. The note says so.

I also added `earlier_findings.ipynb` to `entry.yaml` and a line about it to the entry's README.
