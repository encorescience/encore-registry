# schneider-2019, Schneider et al. 2019

Two claims reproduced on the dataset, two partially reproduced and 19 blocked,
16 for missing data and three, `fig4d-columnarity-physical`,
`figs10-directional-autocorrelation` and `tables3-cortical-thickness`, as not
runnable. All four tested outcomes rest on an assumption: the hMT+ ROI is taken
as the localizer-significant voxels at least 25, 30 or 35 mm from the midline in
place of the hand-drawn grey-matter ROI, and the periods of physical motion come
from the stimulus axis changes. The first verification round agreed with all 23
outcomes, though it would have given the three not-runnable claims another
blocked reason, which the author kept; the second round also agreed with all 23,
and nothing was proposed after it, so there was no third round. It pins EBRAINS
WQQ0-PSR v1, whose files return HTTP 403, and read the same files from the
paper's own Zenodo deposit (record 1489228, version 1.0.1), which EBRAINS names
as its source. The paper, Schneider, Kemper, Emmerling, De Martino and Goebel,
"Columnar clusters in the human motion complex reflect consciously perceived
motion axis" (PNAS 116(13)), records 7 T fMRI at 0.8 mm in five subjects and
reports that clusters in hMT+ tuned to horizontal or vertical physical motion
track the perceived axis of an ambiguous motion quartet, that physical motion
preferences are organized in columns, and control experiments on axis tuning,
retinotopic matching and pRF coverage. The claims were written from the version
of record and its SI Appendix, with the authors' stimulus and preprocessing code
(MSchnei/motion_quartet_scripts), which holds no statistics code. The hMT+
localizer reproduces, with FDR thresholds within 10% in all five subjects and a
lateral cluster in each hemisphere. Horizontal and vertical physical motion
clusters are found in every subject, but thresholds are within tolerance in at
most four (S1, S7, S8 and S9, only under OLS with the largest-cluster ROI), and
S3 is outside under every reading (OLS 4.05 to 4.45 against 3.01).
`fig2b-physical-similar-pattern` reproduces in 107 of 192 readings on all runs,
but the outcome rests on S3, whose clusters hold 0 to 12 voxels per fold. In
Table S2 all 20 signs match, but at most 4 of 20 values are within the paper's
standard errors against the 16 required, with per-period means larger than the
paper's (median ratio 1.56 to 2.76). The 11 ambiguous motion and behaviour
claims, the paper's main result among them, lack the button presses, the five
control experiment claims lack their sessions, and the columnarity and
thickness claims need BrainVoyager grid sampling of a hand-polished
segmentation; an automatic segmentation of the deposited T1w and PDw images
could test them in part and was not attempted. Round 1 found that S3's
session-1 runs register poorly (r = 0.60 and 0.59), that the ROI proxy is
larger than Table S1, that only OLS was run, and that an empty cluster passed the
sign test; in reply session-2-only readings, a largest-cluster ROI and an AR(2)
GLM were added and the bug was fixed, and no outcome changed, while S9 came
within tolerance. Round 2 found that the notebook's printed outputs did not
match the prose, as S3's registration had landed on different optima in
different executions (r = 0.574 or 0.587) because the correlation cost varied
with the CPU's vector kernels; the cost is now rounded to 1e-9, two full runs
gave identical outputs, and every number was re-derived. The author's session
took about 3 h (16:52 to 19:52 UTC), and the notebook ran in 19 to 39 minutes
depending on Zenodo's speed, with peak memory 6.5 to 7.1 GB. Along the way
EBRAINS refused every file, a Zenodo HTTP 500 while reading the zip index led
to retries, and a first registration misaligned sub-07 (r = 0.43) until it was
bounded and searched along the slab normal.

EBRAINS WQQ0-PSR v1 is marked free access and lists its files anonymously, but
every file, the README included, returns HTTP 403 ("the underlying bucket is not
public"); the Zenodo deposit holds the same files with the same names and sizes,
with two small JSON files of sub-01 only on EBRAINS (major). The dataset holds
no events, behaviour or log files, so the button presses that define every
perceptual period of the ambiguous motion experiment are missing, though the
paper's code repository refers to stimulus information in `*.tsv` files; also
missing are the session-1 localizer run, control experiments I to III, and the
hand-drawn hMT+ ROI and polished segmentation (major). No file gives the timing
of the conditions; the physical motion design was rebuilt from the stimulus
script, and which of four condition files each localizer run used was found by
fitting (run 1 file 1, run 2 file 2 in every subject) (minor). The four
session-1 ambiguous and physical motion runs of sub-01 have 301 volumes where
the SI states 300, and sub-07's session-1 phase1 field map has 6 volumes where 5
are stated (minor). The SI describes physical motion in 40 s blocks, but the
stimulus code builds 80 s blocks of eight alternating periods, which gives the
stated 300 volumes; on the data the code's design finds clusters in every
subject and the 40 s design finds none. Two questions are put to the paper's
authors: whether the ROI masks or the segmentation could be deposited, and
which predictors the physical motion GLM held, as the reported dof (1492 and
1792) imply eight parameters whatever the number of runs. One question went to
a reader in `questions/schneider-2019.yaml`, whether the fig2b criterion should
also require the comparison with ambiguous motion.

The author's points on the protocol: it has no case for a target whose files
are unreadable while an identical copy exists elsewhere, and the site build
crashed unless the attempt's datasets included EBRAINS, so both were listed and
Zenodo also put under `inputs`; when the dataset has no events the design must
come from the paper's code while the claims' `data` field stays `dataset`, and
the code was recorded under `inputs` only; `docs/archives/zenodo.md` says
nothing about throughput, which needed 16 parallel range requests; editing only
the entry README invalidated the stamp and forced a full 19-minute re-run;
conclusions written in the executed notebook need two full runs of a long
notebook; the clock check assumes trial tables, and a shifted design was used
instead; and the rule for `measured` does not cover the case where no reading
matches, so the reading with the most thresholds within tolerance was recorded.

---

The paper's main finding, that clusters in hMT+ tuned to horizontal or vertical motion track the consciously perceived axis of an ambiguous display, could not be tested, because the button presses that define the perceptual periods are not in the dataset. The columnar organization of motion preferences could not be tested either, as it rests on a hand-polished segmentation that is not deposited and on commercial software that could not be run. The hMT+ localizer reproduced in every subject. Horizontal and vertical clusters for physical motion appeared in every subject, with thresholds matching the paper in four of five. Their responses had the expected signs but were larger than reported, and the pattern rests on one subject's tiny clusters.

---

`targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/ebrains.json`, where the `catalystneuro` field is empty, so the findings paragraph doesn't open with the conversion sentence.
