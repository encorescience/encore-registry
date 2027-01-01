The claims file's answered question changed the handedness grouping, and 6 of the 36 claims that use it now have a different outcome. The entry is locked, passes its check and ran cleanly (28 minutes), and the handover package is built. I have not verified my own work, and nothing is committed or pushed.

## The question and its answer
**Question (one, asked on `fig4-tfs-share-three-handedness`):** should Edinburgh Handedness Inventory scores of exactly 60 count as right-handed and exactly -60 as left-handed, not as mixed?

**Answer:** the claims file was changed. The groups are now the ones that match the paper's six printed sizes, and the other reading is shown as a variant.

The notebook now shows the counts the reader asked for, in the cell `finding-ehi-boundary`. The answer moves three participants: sub-042 (-60), sub-061 (60) and sub-066 (60).

| Reading | Left / mixed / right | Matches all six printed sizes |
|---|---|---|
| 60 is right, -60 is left (now used) | 27 / 31 / 40 | yes |
| both mixed (first run) | 26 / 34 / 38 | no |

## Overall counts

| 56 tested findings | Reproduced | Partial | Not |
|---|---|---|---|
| Now | 35 | 16 | 5 |
| First run | 31 | 19 | 6 |

- `task-compliance` is still blocked (`data_missing`), and the added link claim is still reproduced.
- On the authors' own amplitudes, all 56 are reproduced with the new grouping.

## Outcomes that changed

| Claim | Earlier | Now | Why |
|---|---|---|---|
| `fig1-words-no-residual` | not reproduced | reproduced | Largest residual is 1.99 (was 2.10; limit 2). |
| `fig4-rtfs-least-common` | partial | reproduced | Two reversals in left-handers is 37.0% (was 34.6%; paper 40.7%). |
| `fig6-males-2rfs-most-common` | partial | reproduced | Two reversals now leads in left-handed males, 6 to 5; it was tied. |
| `supa-p1-right-handers-right` | partial | reproduced | All six values are within tolerance (was five). |
| `supa-p1-males-all-right` | not reproduced | partial | All three shares are within tolerance (was none), but only one of three residuals passes. |
| `table4-right-males-tfs-over-rtfs` | partial | not reproduced | p = 0.070 (was 0.0497). |

These changes are fragile:
- **Three of the four newly reproduced claims:** `fig1-words-no-residual`, `fig6-males-2rfs-most-common` and `supa-p1-right-handers-right` hold under only 4 to 6 of the 16 preprocessing readings.
- **`fig4-rtfs-least-common`:** it holds under 7 of 16.
- **`table4-right-males-tfs-over-rtfs`:** three of its five seeds give reproduced, so it is marked `seed_sensitive`.

## Affected claims with the same outcome (earlier = now)
- **Reproduced (15):**
  - Figure 1: `fig1-no-group-difference`, `fig1-faces-mixed-male-residual`, `fig1-no-other-group-above-chance`
  - Figure 4 and Table 2: `fig4-three-handedness-no-difference`, `table2-left-no-pattern-difference`, `table2-right-rtfs-rarer`
  - Figure 6 and Table 4: `fig6-males-handedness-no-difference`, `fig6-males-tfs-by-handedness`, `table4-mixed-females-tfs-over-rtfs`, `table4-other-groups-no-pattern-difference`
  - Figure 7: `fig7-language-reversal-most-common-1rfs`, `fig7-males-eight-patterns-no-difference`
  - Supplements: `supa-p1-handedness-no-difference`, `supb-p2p-words-no-lateralization`, `supb-mean-faces-reversal`, `supb-mean-mixed-males-unchanged`
- **Partially reproduced (10):** `fig1-words-typical-two-groups`, `disc-atypical-majority-groups`, `fig4-tfs-share-three-handedness`, `table2-mixed-tfs-over-rtfs`, `disc-right-handers-model-order`, `fig6-mixed-females-tfs`, `fig7-males-2rfs-left-crowding`, `fig7-females-2rfs-left-crowding`, `fig7-females-eight-patterns-residuals`, `supb-tfs-reduced-by-group`
- **Not reproduced (4):** `fig1-emotional-faces-female-residuals`, `fig6-females-handedness-difference`, `fig7-females-eight-patterns-difference`, `supa-p1-mixed-females-emotional-faces`

The 20 tested findings that do not use three handedness groups gave identical results.

## Other changes to the record
- **Notes:** each of the 36 affected claims now says what the answer changed, with its earlier outcome.
- **Exact p-values:** I added these beside the simulated ones in the within-group tests. The claims file asks for them near 0.05, and my first run had left them out. They decide no outcome.
- **Finding on the ±60 scores:** it is now a question for the paper's authors (`methods_unavailable`), not an inconsistency in the paper.
