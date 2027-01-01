# Srirangarajan et al. (2021) from OpenNeuro ds003858

Tests the findings of [Srirangarajan et al.
(2021)](https://doi.org/10.1016/j.neuroimage.2021.118617) on [OpenNeuro
ds003858](https://openneuro.org/datasets/ds003858/versions/1.0.1), version 1.0.1: 12 subjects who
did the Monetary Incentive Delay task three times in one session, at multi-band factors 1, 4 and 8
(MB1, MB4, MB8). The notebook starts from the raw images. Claims from the paper's meta-analysis
are tested on its printed Table 2.

| Claim | Outcome |
|---|---|
| Published NAcc effect sizes are larger in single-band studies | Reproduced |
| Published MPFC outcome effect sizes, single-band against multi-band | Reproduced |
| Publication bias is stronger in multi-band studies | Reproduced |
| Scanner brand and field strength do not matter | Reproduced |
| Peak locations do not differ between single-band and multi-band studies | Blocked |
| Adolescents tend to show smaller effects than adults | Reproduced |
| Effect size against publication date, sample size and flip angle | Reproduced |
| Band is the only significant term of the ANCOVA | Reproduced |
| Effect size against multi-band factor in nine studies | Reproduced |
| NAcc effect size falls with multi-band factor | Not reproduced (proposed: partially) |
| MPFC outcome effect size does not depend on multi-band factor | Partially reproduced (proposed: reproduced) |
| AIns, V1 and left M1 effect sizes exceed 1.5 and do not depend on multi-band factor | Partially reproduced |
| Scan order affects the AIns only | Reproduced (assumption, seed sensitive) |
| At MB1, all five VOIs respond more to large gain | Reproduced (assumption) |
| Mean NAcc activity by condition (Table S2) | Not reproduced (seed sensitive; proposed: partially) |
| Peak between 0.7 and 1 Hz in the multi-band NAcc spectrum | Partially reproduced (assumption) |
| Low-pass filtering does not change the contrast | Reproduced |
| Multi-band effect in NAcc and V1 persists with filtering | Reproduced (assumption) |
| Signal mean and SD are lower in multi-band runs | Reproduced (assumption) |
| TSNR is lower in multi-band runs, above all subcortically | Reproduced (assumption) |
| The TSNR loss remains after downsampling to 2 s | Reproduced (assumption) |
| NAcc activation coefficients are not significantly lower | Reproduced |
| Residual SD is larger in multi-band runs, above all in the NAcc | Reproduced (assumption) |
| Multi-band lowers d and TSNR, and TSNR predicts d | Reproduced |
| With TSNR in the model, the direct effect of multi-band is gone | Reproduced |
| TSNR mediates the multi-band effect on NAcc d | Not reproduced (assumption, seed sensitive; proposed: partially) |
| The mediation holds with downsampled TSNR | Reproduced (assumption; proposed: partially) |
| Runs of the dataset matched to the authors' published table | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

"Proposed" marks a change found after the second verification round, which a third round is to settle.
The authors' published time courses show that their high-pass filter kept one more Fourier bin than the
one used here. With the filter of AFNI's program 3dFourier the time courses agree better with theirs in
170 of 180 cases, and five outcomes change. The notebook shows both.

"Assumption" marks an outcome that rests on a choice the paper does not state, and "seed
sensitive" one that is not the same under all five random seeds. The reasons, and the differences
from the paper's method, are in
[`attempts/srirangarajan-2021-01.yaml`](../../attempts/srirangarajan-2021-01.yaml).

Found in the dataset, and worked around here:

- `mb_order` in participants.tsv is swapped for sub-09 and sub-10, and the demographics of sub-08
  to sub-10 are in doubt.
- Trial labels of sub-10 run-1 are mangled, and +$0 and -$0 are not distinguished there.
- SliceTiming is given once for all subjects and fits only the storage order of sub-01.

Main differences from the paper's method:

- AFNI is replaced by equivalents in Python and ANTs, as it cannot be installed from a lock file.
  Per-run NAcc d correlates 0.84 with the authors' values, V1 0.95, and the MPFC
  0.71 for anticipation and 0.87 for outcome.
- Multi-band runs are aligned through the subject's MB1 run, with an affine per run to the T1 as a
  variant. The step to MNI space was corrected after the first verification round, when a check of
  each T1 against the template showed sub-10 misplaced and the others 2 to 4 mm off along z (the
  notebook prints the check for both forms). Two outcomes changed with it, both to not reproduced: the
  NAcc effect size and the mediation by TSNR. A third, the multi-band effect with filtering, stayed
  reproduced only because its deciding reading was changed from the contrast to the effect size of each
  run, after the contrast had failed.
- Scan order comes from the authors' table, and slice times are reversed for 11 subjects, because
  of the problems in the files described above. With the scan order as listed no outcome changes;
  with the slice times as listed, the Table S2 claim would be partially reproduced.
- Registration is random. It is seeded, and every criterion on the images is applied under five
  seeds.
- The paper does not say how CSF and white matter VOIs were drawn, how the NAcc atlas was cut, or
  whether downsampled TSNR was detrended.

Checks made: image shapes, repetition times and run lengths against the paper; events against the
documented design; duplicate images; differences between versions 1.0.0 and 1.0.1; motion;
alignment of every run, and of every T1 with the template; the high-pass filter against
the authors' time courses; images and events on one clock (consistent, not proven); slice order in
every run; subject identity against the authors' published table; and the statistics code on that
table, where it gives the paper's values, the mediation included.

- `reproduce_srirangarajan_2021.ipynb`: the analysis. It takes about 30 minutes with four
  processes of about 2.6 GB each.
- `midprep.py`: streaming, atlases, preprocessing, the task model and maps.
- `midstats.py`: windows, exclusions, effect sizes, mixed models, group maps and mediation.
- `meta.py`: Table 2 and the authors' published tables.
