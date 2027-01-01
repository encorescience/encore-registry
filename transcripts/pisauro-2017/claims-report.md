I wrote `claims/pisauro-2017.yaml` with 34 claims. The quote and schema checker reports 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC5472767): main text, Methods and legends.
- I read the full Supplementary Information PDF: Figures 1 to 5, Tables 1 and 2, and the Supplementary Methods.
- I used the Peer Review File only where the file cites it for a method detail.
- The paper links no code (available on request), so none was read.
- While looking up the archive title, a search of `targets/openneuro.json` also showed me the dataset's modality tag (`mri`) and subject count (22). I did not use either in any claim.

**Counts**

| Item | Claims |
|---|---|
| Quote | 28 |
| `inferred` note (supplement tables or legend only) | 6 |
| Statistics | 11 (13 p-values) |
| Expected values | 18 |
| Criterion | 34 |

**Details the paper leaves open, with the readings named**
- **Behavioural regressions:** run on single trials or on the four level means.
- **Mean reaction time (RT):** mean of participant means, or all trials pooled.
- **Model fit:** simulated trials slower than 1.25 s are kept or dropped.
- **Model accumulation profile:**
  - Error trials are sign-flipped, or only correct trials are averaged.
  - The decision is placed 100 ms before the response, or at the response.
- **BIC:** the number of observations is the trials or the eight fitted terms. The step of the threshold parameter is also not given.
- **Common boundary:** level at the response, or in a 50 ms window 100 ms before it.
- **Slope against RT:** averaged within participants or pooled, with log or raw RT.
- **fMRI model:** VD (value difference) and RT regressors demeaned or not, and the 76-voxel threshold in 2 mm or 3 mm voxels.
- **Coefficient comparisons:** regressors as built or scaled to equal height. The boundary regressor is placed at stimulus, response or decision window.
- **Short and long RT predictors:** in one model or two.
- **PPI (connectivity) analysis:** with or without the main regressors, and with or without deconvolution.
- **vmPFC modulated by VD:** a cluster in the VD map, or the mean coefficient in the PPI cluster.
- **Reward-based task:** no VD regressor, or a learned-value difference.

**Rules that are mine, not the paper's**
- Peaks match within 8 mm (the smoothing width), and whole-table claims need about 90% of peaks matched.
- Where the paper names no test, I supplied one or judged on direction. This covers Figure 2a and 2b, passive viewing, the perceptual task and the reward-task build-up. The criteria say so.
- The weak slope-RT claim uses a conventional bound of 0.3 for partial reproduction.

**Missing from the supplied files**
- The text drops the equations and main figures. I read equation 2 and Figures 1 to 3 from the open-access images. Equation 1 is in the supplement. The r = 0.53 in Figure 2c is printed only in the figure.
- The paper gives no coordinates for the PPI clusters, no head-movement threshold and no identity for the three excluded subjects.

**Inconsistencies in the paper, noted in the file**
- Supplementary Table 1 lists a pMFC cluster for stimulus onset, although the text says there was none in the other regressors.
- The same table has no vmPFC cluster for VD, although the text says there was modulation.
- The table lists three EEG clusters, but the text discusses one.
