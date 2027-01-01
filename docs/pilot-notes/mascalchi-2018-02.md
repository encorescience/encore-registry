# mascalchi-2018, Mascalchi et al. 2018, second attempt

Ten claims reproduced on the dataset, two partially, two not reproduced and two
blocked, both for missing data. One outcome, `baseline-cerebrum-no-difference`,
rests on an assumption: that voxels without a diffusion value are counted, as 0.
No verifier has reviewed this attempt, so its outcomes are unverified and there
is no agreement to report. The transcripts of the first attempt were still at
the top of `transcripts/mascalchi-2018/`, so the second revision was given that
attempt's round 2 report; it noticed, changed nothing and recorded no round, and
the verifier reports in that folder are about mascalchi-2018-01. The author run
saw nothing of the first attempt, but that revision read its outcomes and
numbers, so the reconciliation records the attempt as not blind. It pins version
00003. The paper, "Histogram analysis of DTI-derived indices reveals
pontocerebellar degeneration and its progression in SCA2" (PLOS ONE,
doi:10.1371/journal.pone.0200258), examines 9 patients with SCA2 and 16 controls
twice with diffusion MRI, and reports that histogram metrics of MD, AD, RD, FA
and MO differ at baseline only in the brainstem-cerebellum and that there the MD
median rises faster in patients. The claims were written from the full text, S1
Appendix and the figures; the paper links no code. All claims on the images
could be tested, but with unedited SynthSeg 1.0 labels in place of FreeSurfer
5.3 with manual editing and with re-implementations of the FSL and CAMINO steps;
the correlation with clinical data and the comparison of response means with
the clinical scales could not. FA is lower in SCA2 (median 0.142 against 0.198,
corrected p 2.9e-05), and the MO median and the peak locations of MD, AD, RD and
FA also reproduce. The MD, AD and RD medians are all higher in SCA2, but only
two of six values are within tolerance (MD 1.246 in patients against 1.11 in the
paper), and the peak heights of MD, AD, RD and MO are all lower with three of
eight within tolerance, so both claims are partial. At follow-up all 14 metrics
differ in the paper's direction. In the cerebrum the smallest corrected p is
0.056, and 0.045 with only tensor voxels counted; in the reconciliation's run
both were 0.086, a shift whose cause was not tested and which the record's notes
do not yet reflect. The MD median rises by 0.0188 x 10^-3 mm2/s per year in
patients against -0.0035 in controls (corrected p 5.6e-04), but the AD and RD
medians also rise faster (corrected p 0.0038 and 0.0013), so the claim that no other rate
differs fails; their rates correlate with that of MD at 0.963 and 0.984, one
change seen in three related indices. The standardised response mean is 1.56 on
the change and 1.53 on the yearly rate, against 1.2 +/- 0.12. The averaging over
the mirrored image was added to the segmentation after group results of a first
version had been seen, which the record states; without it the cerebrum claim
would fail (0.036) and the response mean would pass (1.26 on the rate). Two
outcomes differ from the first attempt, both put down to a choice of reading
with medium confidence: `rate-bc-md-median` went from partially reproduced to
reproduced, as the patients' rate was 0.0288 there with a limit of 0.024, and
`srm-bc-md-median` from reproduced to not reproduced, where exchanging the
region labels alone reverses each outcome and the value runs from 0.90 to 2.03
over all exchanges, so neither outcome is firm. The author asked a reader no
questions. The author's work ran from 03:47 to 08:04 UTC, and the final run took
2588 s on four cores; during development the T1-to-diffusion registration failed
in about 13 examinations, the tensor fit crashed on non-finite values, brain
extraction stalled and one step ran out of memory, all fixed.

No clinical data are shared: the number of triplets, disease duration, IACRS and
ICARS are in no file, which blocks two claims (major). The diffusion images of
the two visits differ in both groups and nothing documents it: at the first
visit a median of 11.1% of voxels in a central block are exactly zero in some
weighted volume, against 0.07% at the second, and the MD of CSF is higher in 23
of 25 subjects, by 0.21 x 10^-3 mm2/s on average, which matters for any
longitudinal use (major; found on prompt from the first attempt). The other
findings on the data are minor. The diffusion series of sub-SCA206 ses-02 has 11
of the 15 directions, which neither the README nor the paper mentions. The
follow-up diffusion images of two controls do not cover the bottom of the
cerebellum and miss 10.3% (sub-control07) and 3.6% (sub-control03) of the region
(found on prompt). The intervals between examinations are 1.64 to 4.61 years in
controls, where the paper gives 1.9 to 4.7, and 3.40 +/- 0.56 years in SCA2,
where it gives 3.6 +/- 0.7, and the controls' mean age is 49.8 against 50.3. The
T1 images are described as sagittal, but the files hold 160 slices along the
axis that runs foot to head. The diffusion images have no JSON sidecar, so the
phase-encoding direction and echo spacing are not given, and the 50 T1w.json
sidecars are one identical file that is not valid UTF-8, whose address the
archive answers with an error 500 (found on prompt). All ten findings of the
first attempt are still present, though the missing coverage it reported for
sub-control16 was not confirmed (0.3% against 4%). In the paper, the edited
segmentations and the in-house scripts are not shared, and the abstract gives
the peak heights of MD, AD and RD a unit of 10^-3 mm2/s/year where the height of
a normalized histogram is a fraction of voxels (found on prompt). The questions
put to the paper's authors are whether voxels without a diffusion value are
counted and as what value, which tests form the family of the Holm-Bonferroni
correction, whether the response mean is computed on the change or on the yearly
rate, and whether the edited masks and scripts can be shared.

The author's points on the protocol: it does not clearly separate substituting
software that cannot be locked (FreeSurfer, FSL, CAMINO) from `not_runnable`,
and the software was substituted with the deviations recorded; "the outcome all
readings give" and "reproduced under any reading" are not reconciled with step
1.6, and each claim's criterion was followed, with `assumed` set for the
cerebrum claim; it has no rule for changing a pipeline after seeing results,
which was disclosed with the old version kept as a variant; correcting a number
in the prose forces a full rerun, as the run stamp covers the whole entry; and
`entry.py check` flags `/data/` inside a URL as a local path, so the string was
reworded.
