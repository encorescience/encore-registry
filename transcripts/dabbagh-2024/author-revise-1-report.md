The round 1 revision of `dabbagh-2024-01` is finished. Two outcomes changed, the full run passed (21 and 44 minutes), and `entry.py check` gives 0 errors. Nothing is committed or pushed.

The counts are now 21 reproduced, 13 partially reproduced, 2 not reproduced and 2 blocked.

## Outcomes that changed
Both changes come from one correction. My first version left the built-in zeros of the motion metrics out of the outlier threshold; the paper's code keeps them, so they are now kept.

| claim | before | now | why |
|---|---|---|---|
| `fig3-average-response` | partially reproduced | reproduced | 63 voxels (paper 61 ± 6.1), was 99 |
| `combined-runs-overlap` | reproduced | partially reproduced | 80 shared voxels (paper 94 ± 9.4), was 86 |

- **Fragile result:** `fig3-average-response` is marked as assumed and seed sensitive. One of five seeds gives 68 voxels, just over the limit, and every variant falls outside tolerance.
- **Also assumed:** `combined-runs-overlap` is marked as assumed, because leaving the zeros out would make it reproduced.

**Disagreement recorded:** the verifier would call `fig3-day1-more-caudal` not reproduced. I kept it blocked, because Day 1 has no significant voxel to compare.

## Added or corrected
- **Variants:** every BOLD claim is now judged under four other readings, with a table of outcomes in each notebook:
  - the C6 slices of the claims file
  - outliers at 2 SD
  - outliers without the zeros
  - the 4th spinal disc read as C4/C5
- **Outlier rate:** 2 SD gives 1.92% of volumes (at most 5.6%), which matches the paper's printed 2% (0.6 to 5.6%). 3 SD gives 0.20%. I asked about this in `questions/dabbagh-2024.yaml`.
- **Vertebral levels:** agreement between days and the cord's cross-section both support C5/C6. Reading the disc as C4/C5 would change 12 outcomes.
- **Voxel counts at p < 0.001:** these now use a million permutations and barely move with the seed.
- **Smoothness:** the estimate is rewritten from the AFNI source. `mppca-raises-tsnr` stays reproduced, on the assumption that the series were detrended.
- **Also shown:** EPI axes, the slices where little cord was found, and the limits of the normalization test.

## Not done
- **T2w images of snapshot 1.3.0:** the archive no longer serves them. I show how far the face mask lies from the searched strip instead.
- **Comparison with FSL or SCT:** no session was processed with the original tools, which cannot be installed in the entry's environment.
- **One plot flaw left:** in the map of active C6 voxels (`fig4-c6-c5-left-dorsal`), grey background dots partly cover the coloured ones. It was there before this round, the printed numbers are unaffected, and fixing it needs another 65-minute run.
