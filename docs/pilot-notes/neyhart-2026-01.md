# neyhart-2026, Neyhart et al. 2026

Fifteen claims reproduced on the dataset, eight partially, three not
reproduced and four blocked, all four as too large; the claim on Supplemental
Figure 1D, tested on DANDI:001176, the dataset of the paper's reference 23
(`data: elsewhere`), is counted apart, partially reproduced, as that dataset
holds no ACh-mut scans. Twenty outcomes rest on assumptions, chiefly which runs
enter the run-offset traces, a pupil scale of 140 px/mm, that the deposited
`predicted_NEmut_model3` is the paper's full model, and the deconvolution
settings. The first verification round agreed with 24 of the 31 outcomes. The
author took its view of `supp2a-scaling-in-uncorrected` (not reproduced) and
`fig2c-dilation-scaling` (partially reproduced), rebuilt the axon
deconvolution, after which `supp5b-deconvolved-peak-timing` moved from not
reproduced to reproduced, re-blocked the four retraining claims as
`too_large`, and kept `fig2d-sustained-after-offset` as reproduced with the
disagreement recorded. The second round also agreed with 24 of 31: it would
call `fig4e-peak-timing` and `fig4c-axon-ne-run` not reproduced, as their
criteria define no partial outcome, which the author kept as partial with the
disagreement recorded, and it would call `supp5d-deconvolved-fast-clearance`
reproduced, which was written under `proposed`. A third round reviewed only
that proposal and did not agree, as at lambda x10 the fit without an offset
gives 0.72 and 0.87 s, so the outcome stays partially reproduced and the
question of one lambda or all went to a reader. It pins version 0.260610.2136,
the only published version; the paper cites none. The paper, Neyhart, Munn,
Zhou, Yang, Feng, Li, Shine and Reimer, "Inferring norepinephrine dynamics from
partial observations reveals the temporal structure of elevations during
arousal" (bioRxiv, 2026), images NE sensors (GRAB-NE and rNE) with an inert
reporter (NE-mut) in mouse cortex during running and pupil dilation, removes
the shared artifact by regression on a control channel or on LSTM predictions
of NE-mut, and reports corrected NE rising with running and dilation, scaling
with run duration and dilation size, lagging locus coeruleus axon activity and
clearing more slowly, with a behaviour model that predicts NE in young and aged
mice. The claims were written from version 2 of the preprint as the PMC text
and its supplement; the main-figure PDF was not available, the paper links no
code, and its Methods refer to reference 23 for locomotion, pupil and
deconvolution details. The artifact claims, the corrected run and dilation
responses, the sustained elevation after offset, the NE lag behind axons and
the deconvolved peak timing reproduce; scaling with run duration and dilation
size, the model correction during runs, the axon decay after offset, the decay
time constants and the peak locations are partial; the mApple correction
claim fails, and NE-mut itself rises with run duration and dilation size, so
the two control claims fail. The four LSTM performance claims are blocked: the
notebook times training at 1.12 to 1.17 s per batch on the runner's 4 CPUs,
about 35 minutes for one split of the four hemodynamic models, 39 for the
behaviour model and 50 for the corrected-NE model, and the criteria ask for
several splits and seeds. The aged cohort claim is partial on the deposited
predictions, with the 12-month median r 0.323 and RMSE 1.591 SD within
tolerance. In round 1 the author replaced a run rule of their own, which the
verifier said was fitted to the paper's quartile edges, with the rule of
reference 23 (0.5 s median filter, runs less than 3 s apart grouped), which
moved `fig1d-corrected-run` and `fig2a-regions` to reproduced under the offset
selection and `fig3c-model-correction-run` to partial; every run-based claim
is also shown on raw speed and with the old 5 s rule, under which several
results change. The author's run took about 1 h 20 min (01:55 to 03:14 UTC),
about 19 minutes of it lost when an import re-ran the 18-minute metadata
survey; the notebook ran in about 2 to 3.5 minutes at first, 242 s with 1.2 GB
peak memory after round 1 and 165 s at the end. Nothing failed at the end.

Two findings are critical. Three files labelled as legacy GRAB-NE scans of
sub-22708 hold one plane of a multi-depth scan that is also deposited in its
own file, with fluorescence timestamps 5, 5 and 3 times too dense, so their
fluorescence ends at 620, 650 and 814 s while treadmill, pupil and predictions
run to 1,808, 1,604 and 1,769 s. The GRAB-NE field of each of the six
segregated-ROI files is deposited again as a legacy GRAB-NE file with identical
raw data, so pooling the GRAB-NE recordings counts these six fields twice.
Pupil radius is in pixels with no conversion to mm, and the eyelid corner
points reference 23 uses to convert it are not in the files, so dilations
cannot be found as the paper defines them without assuming a scale; 140 px/mm
finds 366 dilations in the rNE + NE-mut scans against the paper's 3,787, and 23
files have no pupil series (major). The LSTM predictions are not described
well enough to use: `predicted_NEmut_model0` to `model3` are not mapped to the
paper's four input sets, `predicted_NE` does not say whether it predicts raw or
corrected NE, and nothing marks the held-out recordings (major). The aged
cohort holds 24 recordings from 6 mice aged 335 to 457 days; the 20-month
cohort is missing and the paper has 29 recordings at 12 months (major). The
axon + rNE scans label the rNE variant as rNE1.0 in V1 and rNE0.3 in SS/MO,
where the Methods give rNE0.5 in VIS and rNE1.0 in SS/MO, and the supp5d result
changes with the assignment (major). Every file's treadmill timestamps begin
with NaN values (2 to 119 per file), and the rNE + NE-mut scans come from 5
mice where the paper reports 6, with 2 mice in V1 (both minor). The clock of
the mApple scans could not be established per session, so the supp1e result
rests on a clock that was not shown. The author noted that DANDI:001176 shares
subjects with this paper's aged and legacy cohorts. Three questions are put to
the paper's authors: which runs enter the offset traces of Figures 1D, 2A, 3C
and 4C, what pixel-to-mm conversion applies to each scan, and which CNMF
settings and lambda per scan were used. The paper names the test of Figures 2B
and 2C as Mann-Whitney in the Results and Kruskal-Wallis in the legends, and
the Figure 2C legend says all pairs differ except Q1 vs Q2 while printing p =
0.062 for Q2 against Q3. Three questions went to a reader in
`questions/neyhart-2026.yaml`: reading (b) of supp1e, the control-on-sensor
regression direction, which is dimensionally inconsistent, and whether supp5d
is judged at one lambda or all.

The author's points on the protocol: it gives two rules for readings, any
reading matching and adopting the best-supported one, and the first was used
where the criterion names the readings and the second for method details;
`measured` cannot hold null, so it was left out for fig5e; it does not say what
outcome an `elsewhere` claim gets when only part of its data is public, and
supp1d was recorded as partial; it does not say whether an unstated parameter
may be calibrated against a number the paper reports, which was done with the
assumption stated and variants shown; it does not cover using the authors'
deposited model outputs in place of retraining, which was done; it is silent
on caching reduced data locally during development; and the severity table was
applied literally to duplicates carrying two cohort labels, which were rated
critical.
