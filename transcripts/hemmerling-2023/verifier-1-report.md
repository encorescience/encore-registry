# Verifier report, round 1: hbm.26458 / ds004616 v1.1.1

**How I chose between readings.** Where readings disagree, I let 3D TFCE decide. It is randomise's default for volumes, and only 3D matches the paper's laterality indices and white-matter shares. For the small samples (O4) I took the weaker of "first n" and "random draws". Cases where 2D TFCE changes the outcome are marked.

My tally over the 29 claims in the claims file is 12 reproduced, 11 partially reproduced, 5 not reproduced and 1 blocked.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| mvc-table-link | reproduced | The implied right-hand MVC is within 5% of Table S2 in 52 of 52 scans. Exchanging sessions, hands or rows gives 22, 17 and 5 (cell 18). The left hand is unchecked. |
| ideal-mvc-regressor-correlation | reproduced | 0.810 and 0.813 with 14 s blocks; the deposited right-hand pair gives 0.810. The paper's 15 s blocks give 0.861 and 0.863, which fail (cell 20). |
| time-to-target-delay | partially_reproduced | Reading (a) gives 2.91 and 2.85 s, and (b) gives 3.33 and 3.13 s. All are outside tolerance but above 2 s. Only the unlisted half-level variant matches, at 2.66 and 2.61 s (cell 22). |
| achieved-mvc | reproduced | 31.41% and 31.53% (cell 24). |
| regressor-cross-correlation-lag | partially_reproduced | With 14 s blocks the lags are within tolerance (3.85 and 3.81 s at the TR). The maxima are 0.977 and 0.974, not 0.86 and 0.87, but exceed the unlagged 0.81. The non-demeaned deposited right-hand pair gives 0.865, a likely explanation (cell 26). |
| mvc-decrease-after-aih | blocked (data_missing) | The dataset has no MVC and no left-hand regressor. The right-hand part is testable and agrees: 4.90 ± 9.53 lbs, within tolerance of both 4.95 and 5.35 (cell 28). |
| group-activation-hand-grasp | reproduced | 3757, 4346, 4717 and 4303 active voxels. Activation is present under every seed, TFCE setting and variant (cell 32). |
| no-deactivation | not_reproduced | %MVC L<0 has 32–36 significant voxels under all five seeds (minimum p 0.0044), and %MVC R<0 has 0–6. The criterion fails on any voxel. 2D TFCE gives none, which would be reproduced (cell 34). |
| laterality-index-ideal | reproduced | 0.960, 0.990, 1.00 and 1.00. Under 2D, R>0 (0.854) and L>0 (0.834) fall outside, which would be partial (cell 36). |
| laterality-index-mvc | reproduced | 0.984, 0.995, 1.00 and 1.00. 2D would be partial (0.866, 0.824) (cell 38). |
| laterality-higher-direct-contrasts | reproduced | Higher in 4 of 4 pairs under every setting, though by only 0.005–0.04 in 3D (cell 40). |
| tsnr-drop-c8 | partially_reproduced | C8 is lowest in both tissues, but at most 2 of 8 values are within 10%. The drop is 3–4%, against the paper's 11.6% and 8.7% (cell 42). |
| ventral-dorsal-index-ideal | partially_reproduced | Masks (b) give 0.620, 0.153, 0.273 and 0.044: both hands positive, 2 of 4 within tolerance. Masks (a) give L>0 = −0.301, which fails even partial (cell 45). |
| ventral-dorsal-index-mvc | partially_reproduced | Masks (b) give 0.225 and −0.147, both outside. It passes only on "closer to 0 than Ideal", and for L>0 by 0.147 against 0.153. Masks (a) fail, and so does the comparison with the 15 s Ideal model (0.130) (cell 47). |
| c7-most-active-segment | not_reproduced | C7 is largest in 1 of 4 maps, and the largest mean is C6 (25.87 against 25.60). 2D gives 3 of 4 and the largest mean, which would be reproduced. This is fragile (cell 49, B1). |
| c8-increase-mvc | partially_reproduced | C8 rises for both contrasts (6.6 to 18.5% and 7.1 to 12.6%). C8 is never the smallest segment, so "minimal" fails. The criterion does not name this combination (cell 51). |
| rostrocaudal-peak-c7 | partially_reproduced | By most probable segment the peak is in C7 in 3 of 4 maps. By the thresholded mask it is 0 of 4, because peaks at 776–779 lie just below the mask (cell 53). |
| direct-contrasts-peak-c7 | partially_reproduced | C7 has the largest share in 4 of 4 maps, but one leads by only 24.6 to 24.2. The margin is larger than against baseline (3.21 against −0.26), not smaller (cell 55). |
| active-voxels-gray-and-white | reproduced | White matter holds 61.5, 61.4, 65.5 and 63.5%, all within tolerance. 2D gives 2 of 4. White matter is 76% of the mask, so active voxels under-represent it (cell 57). |
| sample-size-increases-activation | partially_reproduced | 7 of 8 parts rise. Smoothed C5 stays at 0 for first n and for draws. 2D gives 8 of 8 (cell 61). |
| smoothing-increases-activation | reproduced | 16 of 16 pairs, 4 of 4 ratios, median ratio 2.42 (draws 2.59). 2D gives a ratio of 1.41, which would be partial (cell 63). |
| beta-peak-decreases-with-n | reproduced | 5 of 5 comparable panels are lower, by peak and by mean. Draws and 2D agree (cell 65). |
| second-run-increases-activation | partially_reproduced | More voxels in every comparable pair, but no 0-to-100 step for the first n (the nearest is 3 to 140). The median of draws has one (0 to 366) and 2D has five, so "reproduced" is defensible (cell 67). |
| mvc-right-detectable-small-n | partially_reproduced | Detected at n = 14. The gain is smallest for the first 14 under reading (b), but under no reading for random draws. All four maps are detectable in 20 of 20 draws, so %MVC R>0 is not special (cell 69). |
| two-runs-versus-more-subjects | not_reproduced | 0 of 4 Ideal readings for first n and for the median of draws. 2D gives 1 of 4 (Ideal R>0 unsmoothed, 1840 against 1507) (cell 71). |
| lateralization-sustained-across-n | reproduced | The smallest LI is 0.962 for first n, 0.893 over draws and 0.808 in 2D (cell 73). |
| aih-minimal-effect | reproduced | At most 44 voxels (0.17%) in 3D and 152 (0.57%) in 2D, below 1%. They lie mainly in C6, not C5, and also appear in Ideal L>0 (cell 76). |
| unit-mvc-dice | not_reproduced | 0.95–0.97, 0.56 and 0.56. Only the first is within tolerance, and it is less than twice the others under every reading (cell 78). |
| unit-mvc-ventral-dorsal-equal | not_reproduced | At most 2 of 4 values are within tolerance. The R>0 index is at least 0.20 in size under every reading, above the 0.1 limit (cell 80). |

The claims file states no chance level for any selection, so there was none to compare.

## B. Problems

1. **[affects a conclusion] Rostrocaudal registration is the author's own method, and its coverage differs from the paper's** (`template.fit_height`, `register`; cells 12, 15).
   - The group mask covers 37% of C5 and 91% of C8. The paper says C8 is the segment cut by the field of view, and Figures S3 and S4 show the plotted range reaching above C5 and ending inside C8.
   - SCT's own C2–C3 label lies below the fitted position in 24 of 25 participants, excluding sub-13, whose label is 88 mm off. The median is −1.5 mm. At C7–T1 it is about −1.0 mm (22 of 24). This suggests the fit places the data slightly too low.
   - The penalty pulls the lowest *masked* slice to the C7–T1 disc. The paper puts the bottom of the *volume* there, and the mask omits the bottom slice (3 mm). The penalty is weak.
   - An upward shift of a few template voxels would move the 776–779 peaks into the C7 mask, whose lower edge is about 782.
   - Claims exposed: c7-most-active-segment, c8-increase-mvc, rostrocaudal-peak-c7, direct-contrasts-peak-c7, tsnr-drop-c8, and the C5 part of sample-size-increases-activation. The docstring admits the deviation, but no sensitivity test was run.

2. **[affects a conclusion] FEAT's grand-mean scaling is left out of the main maps** (`cordfmri.scan`, `fit_slice`; `pipeline.main_jobs`).
   - FEAT normally scales each run to a mean of 10000, and M4 specifies FEAT. Cord signal varies twofold between scans (589 to 1181), so this reweights participants.
   - A scaled variant was run, but only its R>0 and L>0 voxel counts are printed (3970, 4052, 4782, 3991). Its deactivation, segment shares, VDI and Dice are not shown.
   - The closest results could flip: no-deactivation, C6 against C7, and VDI L>0. The notebook does not state this as an assumption.

3. **[affects a conclusion] The TFCE setting changes several outcomes.** Both readings were run, as required. No-deactivation, c7-most-active-segment, both laterality indices, active-voxels-gray-and-white, sample-size, second-run, smoothing and two-runs all depend on it. The conclusions must say which setting decides and why.

4. **[affects a conclusion] The dorsal–ventral line decides both VDI claims** (`template.regions`, cell 43). At height 794, reading (a) gives 5 ventral and 8 dorsal rows, and (b) gives 6 and 7. The paper's drawing has 8 and 7. Reading (b) is closer, but neither matches.

5. **[affects a conclusion] 14 s blocks replace the paper's 15 s.** The choice is well supported: the deposited files match 14 s at r > 0.9999 (cell 5), and it is disclosed. Still, ideal-mvc-regressor-correlation and the lag part of the cross-correlation claim hold only with 14 s. The left hand is assumed to follow the same rule.

6. **[does not affect a conclusion] The version history is incomplete** (cells 0, 7, 8). The notebook names only the events and one image as changed since 1.0.0. The archive shows all 104 mask files (cord and "not cord") also changed between 1.0.0 and 1.1.0, and the README says "minor change to event and mask files". The masks used may therefore differ from the version the paper cites.

7. **[does not affect a conclusion] Second-session placement relies on image matching** (cell 13). The two functional headers are identical in all 26 participants, so one session is aligned by image correlation (r 0.92–0.98, shifts up to 5 mm). This is reasonable and disclosed, but its error is not quantified.

8. **[does not affect a conclusion] Cardiac peaks are not checked.** The highest pulse rate, 132 per minute, equals the 2.2 Hz upper limit of the search in `cardiac_peaks`. At least one scan may be mis-detected. The paper verified peaks by hand.

9. **[does not affect a conclusion] Seed sensitivity is understated.** %MVC L>0 at n = 26 gives 4303–4310 voxels in cell 32 but 4565 in cell 61, for the same data with another seed. Five seeds do not capture the full spread.

10. **[does not affect a conclusion] Some "readings" are not separate tests.** The SPM and FSL HRFs are numerically the same function, both peaking at 5.0 s although O1 says 6 s. The two tissue-mask readings also select identical voxels.

11. **[does not affect a conclusion] Small departures from the criteria.** The cross-correlation uses 10 Hz, not 100 Hz. Random draws use 1000 permutations, not 5000. Both are disclosed.

12. **[does not affect a conclusion] Claims file.** I found no misreading of the paper that changes an outcome. There are two gaps:
    - c8-increase-mvc does not say what follows when the increase holds but "minimal" fails.
    - The criteria rarely say how to decide when O2 or O4 readings disagree.

**Checks that passed**
- TFCE matches a brute-force version exactly in 2D and within 1% in 3D.
- Family-wise error on null data is 4.3% (3D) and 5.0% (2D) over 300 runs each.
- Motion correction recovers known shifts (slope 1.00, r > 0.999).
- `fit_slice` recovers known coefficients without detectable bias.
- Cardiac phase is exact for a regular pulse.
- I found no hard-coded results. Train/test leakage does not apply.

**Blocked claim, checked at the archive.** Snapshot 1.1.1 holds images, events, physiology, masks and two regressor files per scan, with no MVC file. `participants.tsv` has only id, age and sex (cell 3). The block is justified for the left hand, and the right hand was tested as far as possible.

## C. What I could not check

- **Registration accuracy and its effect.** Needed: the segment tables of cells 49–55 repeated with all heights shifted by about ±2, ±4 and ±8 template voxels, and again using SCT's disc labels directly.
- **Effect of grand-mean scaling.** Needed: deactivation counts, LI, VDI, segment shares and Dice for the `scaled` jobs, including R>L and L>R.
- **In-plane alignment after warping.** Needed: the group mean functional image over the template cord and gray-matter outlines, by segment.
- **Mask changes between versions.** Needed: the voxel overlap of the 1.0.0 and 1.1.1 masks.
- **Cardiac and respiratory peak quality.** Needed: pulse rate and interval spread per scan, with a few traces showing detected peaks.
- **The %MVC L<0 cluster.** Needed: its t map, and whether it survives leaving out single participants.
- **Left-hand MVC link.** The dataset has nothing to test it against.
- **Figures 2 to 7 of the paper.** They were not supplied, so I could not compare the maps or the Figure 4 percentages.
- **docs/protocol.md.** It was not among my materials, so my handling of conflicting readings is my own rule, stated at the top.
