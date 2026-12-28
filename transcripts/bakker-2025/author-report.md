The entry is written at `entries/bakker-2025` and the record at `attempts/bakker-2025-02.yaml`. `entry.py all` passed with 0 errors and a clean run of 1008 s, and the handover is built. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig2-nvc-present-rest | reproduced (one Sham mouse; assumed) |
| fig2b-hbo-delay-1s | reproduced (HbO 1.000 s, HbT 0.867 s; assumed) |
| fig2-back-to-baseline-5s | reproduced (assumed) |
| fig2a-gcamp-dip-and-undershoot | reproduced (assumed) |
| fig10-unfiltered-similar | reproduced (assumed) |
| fig4b-hbo-detected-curves | reproduced (assumed) |
| fig8cd-detection-matches | not reproduced (63.3% / 31.1% vs 50.5% / 10.8%; assumed) |
| fig8ef-random-matches | not reproduced (1 of 6 values within tolerance; assumed) |
| fig8ab-gcamp-more-events | not reproduced (ratio 2.55 to 2.63 vs about 10; assumed) |
| table1 and the 7 fig3c claims, fig9, table2, fig11, table3, table4, fig13, fig7 | blocked: data_missing |
| the 3 fig6a claims | blocked: metadata_insufficient |

That is 6 reproduced, 3 not reproduced and 18 blocked.

**2. Dataset, assumptions, questions**
- **What the dandiset holds:** version 0.241111.1757 is the only published one, and the draft has the same assets. It contains 2 of the paper's 34 mice (M32 Sham, M34 CaCl), at acquisition A1 only. The files are raw frames: GCaMP, green and red reflectance, plus a binary movement series. There is no A2 or A3, no ultrasound, no atlas, ROI or brain mask, and no dF/F, HbO or HbR.
- **Findings recorded:**
  - data missing (major).
  - The red camera is not coregistered with the other camera; the offset is 35 to 42 columns, with a residual of a few pixels after a translation (major).
  - No atlas, bregma, ROI, mask or left-right flip statement (major).
  - The movement mask is stored as a position in "meters", appears to be already padded, and marks every frame from 9000 on as moved (minor).
  - The GCaMP emission is given as 567 nm where the paper says about 515 nm (minor).
- **Checks that passed:** the clock check (GCaMP rises after movement starts, compared with shifted labels; HbR lags GCaMP by 1.2 to 1.4 s) and the duplicate check.
- **Assumptions:** I rebuilt the whole preprocessing from the Methods. Choices the paper leaves open:
  - coregistration by translation only;
  - the hemodynamic correction as a per-pixel regression on green and red, with the fluorescence divided by the fit;
  - 4th-order zero-phase Butterworth filters;
  - Prahl extinction coefficients at the two LED wavelengths;
  - pathlengths assumed at 0.04 and 0.4 cm;
  - a brain mask drawn from the mean fluorescence;
  - analysis on every second pixel in each dimension.
- **Effect of the pathlength assumption:** the HbO delay holds for pathlength ratios of 5 to 20 and falls outside tolerance at ratios of 1 and 2. The Figure 8 results fail under every variant tried. The random baselines point to HbO events about twice as frequent as the paper's numbers imply.
- **Question for the paper's authors** (recorded as a methods_unavailable finding): which coefficients, pathlengths, correction form and filters did the umIT pipeline use?
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**
1. The dandiset holds raw data, so the whole preprocessing had to be rebuilt from the Methods. The protocol does not say how much reconstruction is acceptable before a claim should count as `methods_underspecified`. I tested the claims, marked every outcome `assumed: true`, and showed variants.
2. Group claims tested on n = 1 per group ("every mouse", "group mean"). I tested them and stated "one Sham mouse" in each outcome.
3. Claims needing both missing mice and a missing atlas have two block reasons. I gave data_missing as the main one and named the other in the notes.
4. The fig8ef criterion asks for the mean of 10 draws, while the protocol asks for five seeds. I did both: 10 draws under each of the five seeds.
5. The 9.4 GB files are uncompressed and stored rows × columns × frames, so reading them through h5py/remfile was slow. I read rows with parallel byte-range requests to the archive's S3 URL. This still streams and downloads nothing to disk, but it is not the `remfile` + `pynwb` route that docs/archives/dandi.md describes.

**4. Runtime and failures**
- The notebook takes about 17 min, with a peak of 7.4 GB.
- The work took about 1 h 25 min in total (20:20 to 21:45 UTC).
- Nothing failed in the final run. During development one singular regression came up, at pixels whose shifted red source fell outside the image. I fixed it by restricting the mask and adding a small ridge term.
