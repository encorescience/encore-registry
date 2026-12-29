I wrote both files and changed nothing else. The summary is 119 words, under the 120 limit. The outcome counts come from `python tools/readme_row.py rauscher-2026`: 12 reproduced, 11 partially, 5 not reproduced, 0 blocked. The `catalystneuro` field for 001543 is empty, so the second paragraph does not open with the conversion sentence.

`docs/pilot-notes/rauscher-2026-01.md`:

# rauscher-2026, Rauscher et al. 2026

Twelve claims reproduced, eleven partially, five not reproduced and none
blocked. Fourteen outcomes rest on an assumption: that the standard FOV, which
the paper defines after a registration the files do not hold, is the union of
the 12 Allen masks of the right hemisphere (or of the only hemisphere), and for
most of them that the timing parameters are fitted by a multi-start search,
since the code's single start stops short of the least-squares fit (a higher
Global fit cost in 5 of 16 mice); `fig2fi-double-irf-improves-accuracy` would
be not reproduced from the code's start alone (0.558). The first verification
round agreed with 27 of the 28 outcomes and gave `fig1ef-variant-irf-modest` as
not reproduced where the record had partially reproduced; the author kept
partial, and the second round accepted it and agreed with all 28. Nothing was
proposed after it, so there was no third round. It pins version 0.260130.1715,
the only published version. The paper, Rauscher, Doran, Herrema, Chai,
Bloniasz et al., "The neurovascular impulse response function differentially
reflects intrinsic neuromodulation across cortical regions" (Nature
Neuroscience), images Ca2+ (jRGECO1a), GRAB-NE or GRAB-ACh and HbO, HbR and HbT
across the dorsal cortex of 16 awake mice, and reports that a global Ca2+-only
IRF predicts HbT poorly (r = 0.32), that its performance falls as NE rises,
most in the anterior cortex and the barrel field, that adding NE in a Linear
regression or Double IRF model raises it to about 0.60 with positive Ca2+ and
negative NE weights, that ACh adds little as it follows low-passed Ca2+, and
that high NE raises Ca2+ connectivity between all regions but changes HbT
connectivity region by region. The claims were written from the author
manuscript and its supplement without the figures, so which bars carry
significance marks could not be read; the code at commit d7e38e8 settled
several methods details. At 6.8 TB the dataset could not be read in full, and
the main notebook uses one run per mouse (16 of 164 runs), binned 2 x 2; at
full resolution a run's performance falls by only 0.002 to 0.008. The cohort
counts match Supplementary Table 2 exactly. The Ca2+-only models score above
the paper on one run per mouse (Global 0.374 against 0.32 +- 0.02, SSp 0.332,
Variant 0.471), and these values are provisional: over 2 to 8 runs per NE mouse
the NE mice's Global performance averages 0.311. The Linear regression (0.601)
and Double IRF (0.596) values match, but their KS tests against the Variant
model give p = 0.041 against the required 0.005, so both are partial; the
fitted lags (0.686 and -0.058 s), the uniformity of NE, the prediction of NE
from Ca2+ and the higher coherence of ACh with Ca2+ reproduce. The fall of
performance with NE (-0.249, and -0.475 for Thy1_332), its regional pattern
(SSp-bfd -0.014) and the signs of the weights reproduce on the runs notebook,
all with thin margins. After the adrenergic blockers performance rises from
0.320 to 0.572 with the paper's KS p = 0.033, but both values are just outside
and the IRF has an undershoot, so `ext6-blocker-irf` is not reproduced. Ca2+
connectivity rises in all 66 region pairs and regressing NE removes the
negative pairs (11 to 0), but HbT connectivity between MOs and VISp falls
(-0.032, p = 0.24) where the paper reports a rise, and the low-frequency
account of Extended Data Figs. 7 and 8 fails, with the spectral peak at 0.114
Hz or 0.364 Hz against 0.02. Round 1 found that one run per mouse was
unrepresentative (Thy1_280's NE weight B is positive in its three runs of
24-04-16 and negative in its four later runs), that the binning and the
multi-start fit might bias performance upward, and that the mixed-model p
values were Wald z where fitlme uses t; in reply a third notebook read 27 runs
of the 8 NE mice, which moved `fig1g-performance-falls-with-ne`,
`fig1h-anterior-and-barrel`, `fig2b-weights-dilation-constriction` and
`fig2g-irf-ca-positive-ne-negative` to reproduced, the code-start fit was added
for every model, and the p values were recomputed with t, changing no outcome.
Round 2 found sentences the outputs did not support, among them that 0.573 was
outside the fig2de tolerance and that ACh adds to Ca2+ in an uncounted variant,
which were corrected. The author's session ran from 02:08 to about 05:17 UTC;
the first full run had an optimizer bug that gave degenerate Double IRF fits,
and only the second run's numbers are used. The conclusions were first written
into the executed copies after the last run, and in the second revision the
full re-run hit the 2-hour command limit after the main (48 min) and blocker
(20 min) notebooks, so the runs notebook (57 min) was run on its own and no
clean-run stamp was written.

The region labels stored with the 12 Allen masks disagree with the Methods'
order for 9 of 12 masks in every file, while the masks' positions follow the
Methods (critical, confirmed in round 2): the mask labelled SSs lies at the
posterior medial edge where VISpm is, the one labelled VISpm is the largest
posterior mask (VISp), and the one labelled VISl is medial (VISam), so a user
who selects regions by label analyses the wrong areas. The 2-photon recordings
of Thy1_215 (Extended Data Fig. 4; 8 sessions) are not in the dandiset, though
the Data Availability statement says all data are on DANDI 001543 (major).
Five recordings are each deposited twice, as a resting-state run and as a
blocker baseline, with the same identifier and frames. Hb and HbO carry the
unit 'Delta microMolar' but hold molar values, their descriptions give '525
and 525 nm' where the Methods use 525 and 625 nm, and 'Hb' is HbR without
saying so. Eight resting-state runs are 6800 to 10800 frames (11 to 18 min)
long, where the Methods describe 10-min runs of 6000 frames. The files do not
hold the registration of each run to the standard FOV, so the paper's averages
cannot be repeated exactly. Supplementary Table 2 gives 114 NE-cohort
sessions and the Fig. 3 and Extended Data Figs. 7 and 9 legends give 123; the
dandiset holds 114. Two questions are put to the paper's authors: which pixels
form the standard FOV in each run, and whether the registrations could be
published, and which runs or periods were excluded as sleep or low pupil
fluctuation.

The author's points on the protocol: it offers only `too_large` per claim for
a dataset too large to analyse in full, and one run per mouse was used and
recorded as a deviation on every affected claim; it does not cover writing the
conclusions after a 70-min run, which were inserted into the executed copies
with the outputs unchanged; many criteria define only reproduced, and the
general "holds only in part" was applied; the clock check by shifted labels
does not fit continuous imaging with no trials, and the lag of the peak
cross-correlation between global Ca2+ and whisking, movement and pupil was
used; the severity guide rates one recording deposited as two as critical,
where the shared identifier shows it here, and it was rated minor; and peak
memory was 12.1 GB, at the 12 GB guideline.

`summaries/rauscher-2026-01.md`:

The central finding that norepinephrine shapes how cortical blood volume follows neuronal calcium largely holds up in this data: adding NE to calcium predicts hemodynamics as well as reported, with positive calcium and negative NE weights, and calcium-only models lose accuracy as NE rises. The calcium-only models scored above the paper (0.374 against 0.32), on one run per mouse because the dataset was too large to read in full, so the gain from NE over the pixel-wise calcium model missed the paper's significance threshold. High NE raised calcium connectivity between all regions, but the region-specific rise in hemodynamic connectivity and its low-frequency origin did not reproduce. Acetylcholine and blocker controls held in part, and the 2-photon recordings are missing.
