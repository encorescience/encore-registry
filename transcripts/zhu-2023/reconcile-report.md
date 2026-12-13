I've written the `reconciliation` block in `attempts/zhu-2023-02.yaml` and added `entries/zhu-2023/earlier_findings.ipynb` to `entry.yaml`. The entry is locked (lock file unchanged), `python tools/entry.py check entries/zhu-2023` reports 0 errors, and the clean run passed both notebooks. Nothing is committed. I changed none of the blind attempt's outcomes, statements, notes, claims file or notebooks.

**1. Blind: yes (`blind: true`).** The audit printed three lines: two links to the pilot notes in the protocol text, and the run's own GitHub Actions URL. When the author listed `attempts/` during the first revision, `zhu-2023-01` was not there. Its report says it did not look for earlier attempts.

**2. Earlier findings**

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | No unit positions | still_present | 6 |
| 2 | Parts of the paper's data missing | still_present | 7 |
| 3 | Units recorded over part of a session only | still_present (checked) | 16, added `on_prompt` |
| 4 | PhotostimulationType description wrong; experiment_description disagrees with trial tables | still_present (disagreement checked: 50 files) | 3 |
| 5 | Laser power trace has two scales | still_present | 5 |
| 6 | Spike-series electrode references past the end of the electrodes table | still_present (checked) | 17, added `on_prompt` |
| 7 | Fields described only by their names; CueTime columns; epoch lengths | still_present (unreported parts checked) | 10 |
| 8 | Counts differ from the paper's; BAYLORNL58Z genotype | still_present (genotype checked) | 8 |
| 9 | Question: which trials per unit | still_present | 12 |
| 10 | Question: Figure 5c recordings | still_present | 11 |
| 11 | Question: CS z-score | still_present | 12 |

What the direct checks found:
- **Finding 3:** 585 of 1,701 unit rows (34.4%; the earlier record says 37%) span less than half of their file's trials. Within that span they fire at a median 41.9 Hz, and they have no spikes in a median of 252 other trials.
- **Finding 6:** 372 of 1,966 spike series, in all 289 files, point past the end of the electrodes table. The references look like 1-based electrode ids where NWB expects 0-based row indices.

**3. New findings of zhu-2023-02:** 1, 2, 4, 9, 13, 14 and 15. Finding 15 (13 files with no laser reading) overlaps the NaN-trace part of earlier finding 4.

**4. Outcomes that changed (9)**
- **fig2e-selective-counts** (reproduced, now partially reproduced): cause `error` in this attempt, medium confidence, supports reproduced. This attempt tests each unit on every trial of its file and gets 27, 101 and 271 selective units. The earlier attempt limited each unit to the trials between its first and last spike and got 40, 127 and 388; over all trials it got 25, 96 and 265, close to this attempt. The finding 3 check shows those other trials were not recorded, and this attempt never checked for that.
- **fig2e-selectivity-dynamics** (partially, now reproduced) and **fig2e-response-collapse** (partially, now reproduced): cause `reading`. The earlier attempt left the region or lobule part untested. This attempt tested it with each unit placed in the lobule its recording craniotomy targeted. For response-collapse the other numbers agree, and the evidence supports reproduced.
- **ed2ei-functional-alm-input**, **ed6a-fraction-conjunction**, **fig3c-selectivity-conjunction**, **fig7b-ss-selectivity**, **fig7b-cs-no-selectivity**, **fig7d-cs-types-not-localized** (all blocked before): cause `reading`, the same choice. The earlier attempt blocked them because no unit has a position; this attempt assigned regions by recording site. Its adopted site mapping (reading b) was picked because it matches the paper's Purkinje cell counts per region, which the record itself says makes that split no independent test.

**5. What did not fit the protocol**
- `earlier-entry/` was empty and the clone was shallow. `git log -1 -- attempts/zhu-2023-01.yaml` returns this attempt's own last commit, because `blind.sh` restores the file there. I fetched more history and used commit c75ea107. I filled `earlier-entry/` from it and emptied it again at the end.
- The earlier attempt comes from an author run marked "failure", and its record has no verification rounds, although the task says both attempts went through them.
- The site-assignment choice is about handling missing metadata, not a method the paper leaves open. `reading` is the closest cause available, but it fits loosely.
- One `now` per earlier finding cannot point at a second partial match: finding 4 is split across new findings 3 and 15, and I said so in its note.
- `tools/runner/chain.sh` was already modified before I started; I did not touch it.
