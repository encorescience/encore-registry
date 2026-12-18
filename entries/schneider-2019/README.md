# Schneider, Kemper, Emmerling, De Martino & Goebel (2019) from the paper's data deposit

Tests the findings of [Schneider et al. (2019)](https://doi.org/10.1073/pnas.1814504116) that the
deposited data allow. The target is EBRAINS [WQQ0-PSR](https://doi.org/10.25493/WQQ0-PSR) (v1),
whose file list is public but whose files return HTTP 403 to an anonymous request. EBRAINS names
the paper's Zenodo deposit as its source. Its 98 files, which EBRAINS lists with the same names
and sizes (EBRAINS has two small JSON files more), are read from Zenodo record
[1489228](https://doi.org/10.5281/zenodo.1489228) by HTTP range requests into memory. The deposit holds the hMT+ localizer, ambiguous motion and physical motion
runs of the five analysed subjects, with anatomical images and field maps, but no event,
behaviour or sidecar files.

| Claim | Outcome |
|---|---|
| Bilateral localizer responses at q(FDR) < 0.05 (thresholds t = 2.68 to 3.00) | Reproduced (assumption) |
| Physical motion reveals horizontal and vertical clusters at q(FDR) < 0.05 | Partially reproduced (assumption) |
| Leave-one-run-out physical motion responses show the expected pattern | Reproduced (assumption) |
| Table S2, physical motion trough-to-peak modulations | Partially reproduced (assumption) |
| Ambiguous motion and behaviour (11 claims) | Blocked: data missing (no button presses) |
| Control experiments I to III (5 claims) | Blocked: data missing |
| Columnarity, spatial autocorrelation, cortical thickness (3 claims) | Blocked: not runnable (BrainVoyager; an automatic segmentation was not attempted) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The condition timing comes from the paper's stimulus code (github.com/MSchnei/motion_quartet_scripts
at commit 68aa2c40). The paper's hMT+ ROI was drawn by hand and is not deposited, so the ROI is
the localizer-significant voxels at least 25, 30 or 35 mm from the midline, all of them or the
largest connected cluster per hemisphere; every outcome rests on that assumption. The physical
motion GLM is run with OLS and with AR(2), on all runs and on the session-2 runs alone. Preprocessing is simpler than the paper's (translation per volume and rigid
alignment of run means, no slice-time or distortion correction).

Checks made in the notebook: the EBRAINS listing against the Zenodo zip (names and sizes), the
shape, voxel size and TR of every NIfTI file from its header, the acquisition times in the
headers (no run deposited twice), which localizer condition file each run used (identified by
fit), within-run motion and the registration of every run, the alignment of the design to the
volumes (the cluster preference with the design shifted by -6 to +6 volumes), the code's 80 s
blocks against the 40 s blocks of the SI text, where the extra volume of the 301-volume runs
lies, whether S3's poor session-1 registration explains its small clusters (it does not: the
session-2 runs alone give the same), and whether the registration repeats on CPUs with
different vector kernels (it does once its correlation cost is rounded to 1e-9; unrounded, S3's
session-1 runs registered differently on different machines, and its fig2b result with them).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/schneider-2019-01.yaml`](../../attempts/schneider-2019-01.yaml).

- `reproduce_schneider_2019.ipynb`: the analysis. It takes about 30 to 45 minutes, most of it
  streaming about 12 GB from Zenodo.
- `mq.py`: reading the deposit, the designs from the stimulus code, preprocessing, the GLMs with
  FDR, and the event-related measures. Other notebooks on this dataset can import it.
