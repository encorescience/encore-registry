# callaghan-2014, Callaghan et al. 2014

Twenty-five claims reproduced on the dataset, eight partially and three not
reproduced, and five blocked for missing data; the one claim that also uses
published values printed in the paper (`with_inputs`),
`table1-r2s-lower-than-literature`, is counted apart and reproduced. Three
outcomes rest on an assumption: `fig6-r2s-decrease` and `genu-not-splenium`,
that the corpus callosum is its part within 15 mm of the midline, and
`scanner-no-effect-maps`, on the intracranial volume and the smoothness
estimate used. The first verification round agreed with 40 of the 42 outcomes.
It gave `hippocampus-no-r2s-increase` as not reproduced where the record had
reproduced, which the author took, and `genu-not-splenium` as partially
reproduced, where the author kept reproduced with the disagreement recorded.
The second round agreed with all 42 and nothing was proposed after it, so there
was no third round. It pins version 1.0.1. The paper, "Widespread age-related
differences in the human brain microstructure revealed by quantitative magnetic
resonance imaging" (Neurobiology of Aging,
doi:10.1016/j.neurobiolaging.2014.02.008), maps R2*, R1, MT saturation and
effective proton density (PD*) in 138 healthy volunteers aged 19 to 75, and
reports grey matter loss led by the frontal lobe, R2* increases that indicate
iron in the deep nuclei and cortex, and MT decreases that indicate
demyelination, mainly in white matter. The claims were written from the full
text without the figure images, and the paper links no code. Every claim on the
brain could be tested, with SPM8's regression and thresholds re-implemented in
Python; the five on the spinal cord could not. The range of significant R2*
increases is 0.0301 to 0.2217 per second per year against 0.03 to 0.22, and
that of MT decreases 0.00128 to 0.00309 per year against 0.0013 to 0.0031, each
with slopes averaged over the significant voxels of an area. MT falls in 13.38%
of the white matter mask and 6.92% of the grey. Significant voxels occur in 115
of the 116 AAL areas, where the paper has all. `fig7-mt-decrease-white-matter`
is partial because parietal white matter does not lead together with frontal,
and `table1-r2s-peran` because 8 of 12 values are within 10%; the red nucleus
is at 23.83 and 23.46 per second against 17.39 and 16.36, a gap no outline
tried explains. `motor-cortex-iron-not-myelin` is not reproduced, as 12.21% of
the precentral voxels also show an MT decrease, nor is `nonlinear-r2s-putamen`,
whose quadratic age term has p = 0.968 and 0.822. The hippocampus claim fails
on one voxel in the white matter mask (t = 6.18, limit 4.98), and no grey
matter voxel is significant. The two callosum claims pull in opposite
directions: with the whole JHU label and the Juelich tracts `fig6-r2s-decrease`
would be reproduced and `genu-not-splenium` would not, and the 15 mm limit was
set after the results were seen. `scanner-no-effect-maps` is partial by one PD*
voxel at F = 28.222 against a limit of 28.210. Round 1 found that two tract
outlines cover only part of their structure, that the hippocampus result hung
on a mask choice the criterion does not list and that the red nucleus labels
were not checked against the WFU toolbox's; in reply the corticospinal tract
was extended, the callosum was cut at five widths and the red nucleus outline
was shifted, eroded and dilated, but no pinned public copy of the WFU atlas was
found. Round 2 found that the scanner limit also depends on how many residual
images set the smoothness, and sentences the outputs did not support; with 64
images in file order, as SPM8 would take them, the limit is 28.092 and the
outcome stays, and the sentences were corrected, with a count of 604 voxels
outside the AAL atlas that became 458. Neither verifier had the protocol text.
The author asked a reader no questions. The entry ran in 272 s at first and 477
s at the end, with up to 12 GB of memory, close to the protocol's limit. Early
script errors were fixed before the author's final run, one of them a wrong F
threshold whose correction changed `scanner-no-effect-maps` from reproduced to
partially reproduced.

The spinal cord is not in the dataset: the maps are in MNI space and end at z =
-72 mm, and there is no table of cord area, MT or R2*, so the paper's five
findings on the cord cannot be tested (major). The other findings on the data
are minor, and all hold for version 1.0.0 too. The parameter maps have no
sidecar files and no stated units; from their values R2* is per millisecond and
R1 per 1000 seconds, where the paper uses per second for both. The 138
`T1w.nii` files hold one zero byte each, and the README says that no raw data
are provided but not that these files are placeholders. The JSON description of
the white matter mask says its threshold is on the probability "to be GM",
while the mask holds white matter. The Dartel flow fields carry two positions
with the same code, the MNI grid in the sform and the head's position in the
scanner in the qform (2 to 32 degrees and 16 to 65 mm away), which is not
documented; software that reads the qform misplaces the fields, but it is the
only record of head position. `participants.json` calls the scanners "quatro
machine" and "trio machine", where the paper says both were Siemens TIM Trio
systems. The questions put to the paper's authors are which atlas or outlines
were used for the white matter structures and lobes and how far from the
midline the genu and splenium extend, whether the hippocampus was judged on its
grey matter voxels only, and whether the intracranial volume in
`participants.tsv` is the model's regressor and in what order the people were
entered.

The author's points on the protocol: it does not say whether an atlas is an
outside input that changes a claim's `data` class, and the class was left alone
with the atlases listed under `inputs`; no pinned public copy of the WFU atlas
was found, and FSL's copy of the Talairach labels, its source, was used; the
criteria allow structures "identified anatomically", which an agent can only do
by rule, and only the callosum was drawn this way; for claims of absence the
paper's test alone decides, but it does not say what to do when that test
leaves the voxels or a covariate open; some criteria accept a match under any
one reading while the shared methods need all to agree, and "any" was applied
within a criterion and "all" across the shared methods; it has no rule for an
outcome decided by a tiny margin that is not random, and the criterion was
applied with the margin stated; it does not say when re-implementing software
the paper names, here SPM8, is acceptable, and this was recorded as a
deviation; the OpenNeuro page asks for the id of every file read, over 1,500
here, and only those of four shared files were printed; and "do not re-run
whole notebooks" is hard to follow when all claims share one load, so the full
analysis was run in memory a few times.
