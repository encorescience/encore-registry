I've written `claims/dabbagh-2024.yaml` with 38 claims. All 34 quotes match the paper word for word, and the file passes the schema check. Nothing was committed.

**Text read**
- **Article:** the PubMed Central full text (PMC12290578), including Methods and Table 1. No article PDF was supplied, so I didn't see the main figures.
- **Supplement:** the 8-page PDF.
- **Code:** `eippertlab/pain-reliability-spinalcord` at commit `9d49bcd`. It contains no printed results.

**Counts**

| Field | Claims |
|---|---|
| Quote | 34 |
| Marked `inferred` (results only in supplementary tables) | 4 |
| Statistics | 24 |
| Expected values | 27 |
| Criterion | 38 |

**Checker:** run against the article text alone, it reports 41 values not found, so it exits with an error. All 41 are p-values or interval bounds printed only in the supplement PDF. It reports 0 problems once I add my own transcription of those tables, which I did not keep.

**Details the paper leaves open**
- **Combined-runs Dice of 0.80:** the printed voxel counts (94, 285, 94 shared) give 0.50. The readings are corrected p < 0.05, uncorrected p < 0.05 and uncorrected p < 0.01.
- **tSNR test, F(1,38):** the paper doesn't name it, and 40 participants would give 39 degrees of freedom. I read it as the day effect in a day by slice repeated-measures ANOVA. The code's t-test over slices is a variant.
- **Which 35 participants had active voxels:** on both days, or on at least one day.
- **"At the dorsal surface":** outside the cord mask, or also counting its outermost layer.
- **MP-PCA gain in tSNR:** before or after motion correction, and classic or ACF smoothness.
- **"Robust" physiological responses:** no test is reported, so I used the mean and standard error shown in Figure 2.
- **Standard choices:** 5000 permutations (the software default) and a Butterworth filter for skin conductance and pupil data.

**Where the Methods and code disagree**

The Methods are the main result and the code is a variant:
- **Motion outliers:** 3 SD in the Methods, 2 SD in the code.
- **Pupil window:** 0 to 4 s in the Methods, 0 to 8 s in the code.
- **Heart period:** the code uses a different sampling rate and re-zeroes at onset. For the combined runs it takes the maximum, not the minimum.

For the group Dice threshold, the Methods print 0.5. I used the 0.05 given in the Results and the code.

**Missing from the paper**
- **Manual steps:** manual vertebral labels and some hand corrections are only partly recorded in the code.
- **Possible misprints:** four printed ICC intervals look lopsided. For two of them (dilated right ventral quadrant, peak and top 10%), I set the tolerance to half the interval width.
