The reconciliation of `hristova-2025-02` with `hristova-2025-01` is written in `attempts/hristova-2025-02.yaml`. The entry locks, checks with 0 errors, and both notebooks run clean. The blind attempt's outcomes, statements and notes are unchanged, and nothing is committed.

## 1. Blindness
I recorded `blind: false`. The author opened no earlier record, entry, notebook, question, summary or transcript. It did read the claims file's opening comment, which the protocol lets it keep. That comment gives two earlier values for `figs5b-transition-percent` (36.3% and 22.9%) and the earlier data-check results. The author disclosed this.

## 2. Earlier findings

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | 2 of 9 WT; drug, blot, development and visual-score data missing | partly fixed (all 24 rats present) | 7 |
| 2 | GRIN2B-132 without genotype or sex | fixed | |
| 3 | Analysed rats not stated; GRIN2B-228 unlike the paper | partly fixed (rats stated, 228 still differs) | 12 |
| 4 | Code 4 in the sleep scores' description | fixed | |
| 5 | Per-epoch SWD table misdescribed | fixed | |
| 6 | Hourly count columns | fixed | |
| 7 | Stored spectra misdescribed | fixed | |
| 8 | Raw offset and lost-sample code undescribed | fixed | |
| 9 | Assets summary count | fixed | |
| 10 | Scorer removes only part of the SWD epochs | still present | 13 |
| 11 | Figure 5 statistics inconsistent | still present | 14 |
| 12 | Figure 3 legend on wake contradicts itself | still present | 15 |
| 13 | Scoring channels not recorded | fixed | |
| 14 | Band limits and other method details missing | still present | 8 |

Findings 12 to 15 were added with `found: on_prompt`. The checks are in the new notebook `earlier_findings.ipynb`. I also added it to `entry.yaml` and the entry's README.

## 3. New findings
Findings 1, 2, 3, 4, 5, 6, 9, 10 and 11 are new.

## 4. Outcomes that changed
Ten outcomes differ, and the cause is `dataset_changed` for all of them. The version adds six WT and one Het, and gives GRIN2B-132 a genotype. For the SWD and sleep measures whose outcome changed, this attempt's code gives the earlier numbers on the earlier 16 animals.

| Claim | Earlier | Now | What decides it |
|---|---|---|---|
| `fig2b-swd-hourly` | reproduced | partially | Hour effect p = .069, now .0484; fragile, .17 without GRIN2B-132 |
| `fig2c-swd-mean-duration` | partially | reproduced | p = .16, now .0003 |
| `disc-het-swd-minutes` | partially | reproduced | WT mean 1.37 min, now 0.79 (limit 1) |
| `fig2e-swd-delta-power` | blocked | not reproduced | One WT with SWDs, now three usable; delta not higher |
| `fig3g-rem-bout-duration` | partially | reproduced | p = .067, now .035 |
| `fig3h-nrem-bouts` | partially | reproduced | Bout count p = .10, now .030 |
| `fig3i-wake-total` | partially | reproduced | p = .35, now .0019 |
| `fig3i-wake-bouts` | partially | reproduced | Count p = .067, now .0001 |
| `fig4a-rem-spectrum` | reproduced | not reproduced | Genotype p = .073, now < .0001 |
| `fig5a-het-more-nrem-swds` | blocked | reproduced | One WT with SWDs, now seven |

- **Confidence:** it is high for all except `fig4a-rem-spectrum`, which is medium. There the earlier code also flips on the new data, but this attempt's code already gives p = .021 on the earlier 16 animals.
- **Supported outcome:** I left `supports` out for `fig2b-swd-hourly`, `fig2e-swd-delta-power` and `fig4a-rem-spectrum`. For the other seven it is `reproduced`.
- **Check outside the entry:** the run of the earlier spectral code was a side check and is not in a notebook. The record says so.

## 5. What did not fit in the protocol
- The claims file's opening comment carries earlier results, so a repeat attempt that keeps it cannot be fully blind.
- `tools/blind.sh` leaves `summaries/hristova-2025-01.md` in the checkout, and its `audit` does not flag the claims file's comment.
- `docs/pilot-notes.md` has no section for pilot-11 or for anything after pilot-14. What pilot-11 and pilot-15 to pilot-17 changed is recorded as not known.
- Finding 14 covers several problems and only part of it is reported by finding 8. The rest is in its note, as the block allows one `now` per finding.
- The description of the stored spectra still says the scoring channel is not recorded, though the epochs table now gives it. No earlier finding covers this, so it is only in the note on finding 13.
