The round-1 revision of `mather-2020-01` is finished. The attempt now stands at 30 claims reproduced, 3 partially reproduced and 3 blocked, which matches the verifier's outcome on every claim. The final clean run passes in 28 minutes and its numbers match the conclusions. The entry check gives 0 errors, and nothing is committed or pushed.

## Outcomes changed
- **`fpn-responds-to-oddball-and-novel`: reproduced → partially reproduced.** Two sets of 12 regressors fit the paper's description. Standard tones are non-significant with one (z = 0.6) but significant with the other (z = 2.3). The first set also needs head motion averaged over participants, which the paper never mentions.
- **`fig7a-lc-contrast-fpn-connectivity`: not reproduced → blocked (`methods_underspecified`).** It uses the same rebuilt connectivity scores as the other blocked LC claim. Those scores correlate at only .16 to .36 with the authors' own.

## Corrected
- **First-segment pupil effect:** it is now described as fragile, because it depends on six of 56 participants. Our round-1 explanation, which the report repeated, was half wrong. Cleaning loses only three of the six; the other three have no dark-screen maximum in the authors' table, so their traces cannot be scaled.
- **LC reference region:** it was shifted to the wrong side when the gap between the two LC was odd. Fixing it barely changed the automatic contrast.
- **Circular choices:** the conclusions now say that the preprocessing and component were chosen using the authors' loadings. The lower loading in older women is significant only under some preprocessing.
- **New finding about the paper:** it says all other effects in the handgrip pupil ANOVA have F < 1, but the group effect has F = 3.41, p = .042.

## Added
- Overlays of the scan registration, and maps of the adopted component, the rejected one and network 15.
- Convergence of all 15 ICA runs at 500 and 5,000 steps. None meets MELODIC's tolerances. The smoothed reading never settles; the other two do.
- Results under each choice of preprocessing and component, and the model fit with and without motion.
- Missing pupil data by participant, and results at six blink thresholds.
- LC connectivity in 30 versions.
- The contents of the unopened OSF workbook (the same participant table plus one column) and the time span of the raw traces.

## Not done, and why
- **Figure 2 block reason:** it stays `other`, not the verifier's `data_missing`, because the registry does not accept that reason for data held elsewhere. The notes say the data are missing.
- **Questions for a reader:** none added, as the verifier found no misreading that changes a criterion.
- **Seed sensitivity of `fig6b-older-lower-fpn`:** all five seeds now agree (p = .002), but I kept the mark because one seed gave p = .075 in round 1. I did not trace what moved it.
- **Record date:** the field held a broken placeholder (`.35DATE`), so I set it to 2026-12-31.
