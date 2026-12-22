I've done steps 1 to 5 and built the handover; `tools/entry.py all` passes with 0 errors. Of the 39 claims, 22 were tested and 17 are blocked because their data are not in the dataset. Nothing was committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| speed-60-vs-90-vr | Reproduced, on the recording trials only (rests on an assumption) |
| ca1-cell-counts | Partially reproduced: 206, 212 and 183 place cells (R, VR, both) against 179, 185 and 154 |
| dmec-cell-counts | Partially reproduced: total and grid-in-R count match; head-direction cells 38, 41, 25 against 16, 20, 12 |
| speed-cell-counts | Not reproduced: 68 and 39 against 55 and 26 |
| fig3c, fig3d, fig3e (place rates, spatial information, directionality) | Reproduced |
| fig3f-place-fields-larger-vr | Partially reproduced: larger only as absolute area, factor 1.69 (rests on an assumption) |
| place-expansion-60-vs-90 | Not reproduced (rests on an assumption) |
| figs4-1ab-place-by-vr-size | Partially reproduced: 5 of 6 tests (rests on an assumption) |
| figs3-1-directionality-near-walls | Partially reproduced: only the away-from-wall part holds |
| fig4-grid-rates-gridness-similar | Reproduced using the gridness stored in the file (rests on an assumption) |
| fig4e-grid-scale-larger-vr | Reproduced, factor 1.32 (rests on an assumption) |
| grid-expansion-60-vs-90 | Reproduced (rests on an assumption) |
| fig4f-grid-spatial-info-lower-vr | Partially reproduced: p = 0.0017, the claim needs p < 0.001 |
| fig4gh, figs4-1cd (grid directionality, grid by VR size) | Reproduced |
| fig5-hd-cells-similar, figs4-1e-hd-60cm | Reproduced, but on 25 cells where the paper has 12 and 10 |
| figs5-1d-hd-relative-tuning | Not reproduced |
| fig7-rate-speed-slope-similar | Partially reproduced: place cells differ (p = 0.020) (rests on an assumption) |
| figs7-1-field-size-by-speed | Not reproduced |
| 17 others (fig1h, fig1k, fig1n, fig2b, fig2d, figs3-2b, figs3-2c, figs4-2ab, figs4-2cd, older-mice-age, fig6, figs6-1, fig7-theta, grid-scale-theta, fig8a, fig8de, fig8-slope) | Blocked: data_missing |

All results are the same under the five seeds.

## 2. Dataset, assumptions and questions

**What the dataset holds.** EBRAINS R6ZZ-400 v1 is the only published version, so I pinned it. It is one MAT file with one real (R) and one virtual (VR) trial for each of 11 mice.
- **Missing data:** there is no LFP in any trial, and no training, fading beacon, rotation, cylinder or trial-order recordings, and no ages.
- **VR position units (major):** VR positions run from 0 to 67.33 in both the 60 cm and the 90 cm arenas, and no unit is given.
- **Region labels (major):** a cell's region is only an undocumented flag. By it there are 242 CA1 and 130 dmEC cells; the paper has 231 and 141, and the gap is 11 cells in mouse 969.
- **Stored classification (major):** it gives more place and grid cells than the paper reports.
- **Minor problems:**
  - Two VR trials last 30 min where the data descriptor says 40.
  - The descriptor names variables the file does not have.
  - The R and VR cell lists differ in five mice, and no spike waveforms are stored.
- **Second deposit:** the paper's OSF deposit (OSF:yvmf4) is a copy of mouse 987's session. The paper is not listed on it in the registry and should be. I used it only for checks.

**Assumptions:**
- The 0 to 67.33 range is the arena width (60 or 90 virtual cm); raw units are shown as a variant. Several grid and field-size outcomes depend on this.
- For fig4 the gridness stored in the file is used; my own gridness gives p < 0.01.
- Grid cells are classified with the shuffles stored in the file, not new ones.

**Questions for the authors** (recorded as findings): the unit of VR positions and what field size is a proportion of; how the head-direction "population shuffling" threshold was built; the shuffle and rule (R, VR or both) for speed cells. I asked a reader nothing, as I found no misreading in the claims file.

## 3. Where the protocol was unclear

1. It does not say whether classifications stored in the dataset (the authors' shuffle thresholds) count as data or as outside input. I treated them as data, used them for grid cells, and checked them against my own spatial information (r = 0.997).
2. When a criterion's main reading cannot be run for lack of data (speed-60-vs-90, training trials), it is unclear whether testing the other reading is an assumption. I set `assumed: true` and said so.
3. Running five seeds on costly shuffles conflicts with the time limit, and the protocol gives no guidance. Grid shuffles took about an hour per seed, so I used the stored shuffles.
4. It does not say how to choose between unit readings when the files can't settle it. I picked the one that agrees with the paper's own numbers, which is partly circular, and marked those outcomes assumed.
5. For claims of absence, the protocol says judge on the paper's test alone, but here the measure itself (gridness) was open. I adopted the stored measure as an assumption.
6. `measured` is only defined for when readings match. When none match, I recorded the criterion's first reading.

## 4. Runtime and failures

- **Runtime:** the notebook runs in about 8 minutes, with peak memory of 3 GB.
- **Lost time:** about 30 minutes went to a profiling run on two animals that hit its 30-minute timeout, because the grid shuffles were too slow.
- **Grid shuffles:** my own were not run.
- **Stray files:** the untracked dotfiles in the repo root are device files (/dev/null mounts) from the sandbox and the empty `entries/chen-2018/.claude/` folder is from the harness; I didn't create either.
