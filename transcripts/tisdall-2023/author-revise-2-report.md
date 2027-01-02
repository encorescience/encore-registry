## Round 2 revision: `tisdall-2023-01`

**No outcome changed and none is proposed for change**, so no third round is needed. The record still has 26 reproduced, 11 partially reproduced and 2 not reproduced. The verifier agreed with all 39 claims, and no finding is rated `critical`.

The entry ran clean (46 and 47 minutes) and the check reports 0 errors. All 39 outcomes and the `measured` values in the record match the printed output.

### Why text and outputs disagreed
Most of the mismatches the verifier listed had one likely cause. `numpy` uses AVX-512 processor instructions where they exist, which shifts the images slightly, and the helper had not fixed this. It now does, and the text's own numbers come back (for example 4.15, 0.82 and "6 to 11"). The round-1 replies now also explain why some counts moved between copies.

### Corrected
- **Summary:** it no longer says the behavior reproduces "to the printed digits". It now names eight outcomes that depend on a choice or the seed, and four that hold under only one reading.
- **Alignment:** the text now says alignment and signal loss cannot be fully separated. A second alignment measure, unaffected by signal loss, was added.
- **`fig5-age-covariates`:** the notebook now prints the n = 168 values as measured.
- **Excluded participants:** the finding now points to the cell that shows head motion.
- **README:** the dangling "see below" is fixed.

### Plots
I added or changed the plots the verifier asked for and looked at each one:
- The four voxels behind each "no voxel differs" claim are circled.
- The accumbens and occipital pole are outlined.
- Sub-013 is shown for both tasks.
- The missing correlations are plotted, and labels and legends are fixed.

**New from the plots:** only 61 of the 153 accumbens voxels have data in every participant. An effect in the rest could not be seen, and the text and notes now say so.

### Also changed
OSF returned server errors during the runs. The helper now falls back to OSF's storage service for the same table and checks its md5.

### Not done
- **Three more registration seeds:** each needs about 50 minutes.
- **SPM12 comparison:** it needs MATLAB, so the accumbens gap to the paper stays unexplained.
- **Event timing in the BART:** still not proven for every run.
- **The unlisted scoring in reading E1:** already in `questions/tisdall-2023.yaml` for a reader. No new question was needed.
