I wrote `claims/maffei-2020.yaml` with 42 claims. The quote checker reports 0 problems.

**Text read:** the version of record from Europe PMC (PMC7304574, flattened JATS), with its Methods, Results, legends and Table 1. The supplement is only four example video clips, and no result rests on them. No PDF was supplied, so I read no figure image and took Figures 1 to 5 from their legends and the Results. The paper links no code.

**Counts:** 42 claims, all with quotes and criteria. 36 have statistics and 18 have expected values. They split into 1 stimulus, 12 behavioural and 29 fMRI claims.

**Settled from the text:**
- **Group ANOVA:** it removes a participant effect, because the paper reports F(11,209) and 209 = 11 x 19.
- **Hit and false-alarm rates:** these are taken over 40 clips. The printed denominator of 80 could not give the negative biases the paper reports.

**Left open, with the readings named:**

| Detail | Readings |
|---|---|
| Non-sphericity correction | the deposited SPM settings; otherwise repeated measures with equal or unequal variance |
| Post-hoc t-test per bin | across participants, t(19); or a contrast in the group model |
| Bin numbering | bin 1 is the first FIR bin; or the second (T = 1 on the axis) |
| ROI correction level | peak; or cluster |
| ROI cluster size | voxels inside the sphere; or the whole cluster |
| PMvi interaction test | small-volume test in the spheres; or F at the rendering-mode peak |
| What the marked IFG-triang bins test | Forward against Backward within a language; or the interaction |
| Hit or false-alarm rates of 0 or 1 | 1/(2N); log-linear; participant left out |
| d' per participant when comparing tasks | all 160 trials; or the mean of the two conditions |
| Preliminary against fMRI t-test | two-sample; or paired, as the printed t(19) implies |
| Region labels in Figure 2 | AAL; or Harvard-Oxford |
| All-trials analysis | the exact voxel; or the highest F within 8 mm |

Three standard choices are also stated: Benjamini-Hochberg FDR, SPM's peak listing, and leaving out missed trials (counting them as errors is also shown). Where the paper gives no measure, the criterion says how I read it, for example a similar time course or "general de-activation". Matching peaks within 8 mm is my tolerance, with the reason given.

**Missing or inconsistent in the paper:**
- Table 1 has no interaction row for PMvi, although the text cites it for that result.
- The line colours in the text on the precuneus contradict the Figure 4 legend.
- The fMRI bias for Italian clips (-0.36 ± 0.05) does not match its printed t of 4.05.
- No result is given for the right BA6/BA44 region.

**Dataset link:** the paper cites Zenodo 3881470, not 4575702. The two are separate Zenodo records with the same title and nearly the same description. The registry lists only 4575702 for this paper, so 3881470 may need adding. I read only their titles and descriptions. These mention only SPM analyses, so the behavioural claims may not be testable from this dataset.
