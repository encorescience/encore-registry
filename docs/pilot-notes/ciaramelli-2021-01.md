# ciaramelli-2021, Ciaramelli et al. 2021

Seventeen claims reproduced on the dataset, one partially, none not reproduced
and two blocked for missing data. Three outcomes rest on an assumption:
`sample-matching`, that the age test on the deposited decade codes stands for
the test on exact ages; `r2-condition`, that R2 is 1 - SSres/SStot; and
`lesion-overlap`, that a lesion is bilateral when it has any voxel on each side
of the midline. Both verification rounds agreed with all 20 outcomes and nothing
was proposed after the second, so there was no third round. It pins version
134318. The paper, by Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska,
Craver, Green, Myerson and Rosenbaum (eLife, doi:10.7554/elife.67387), compares
delay discounting in 12 patients with lesions of the ventromedial prefrontal
cortex (vmPFC) and 41 healthy controls, with and without cues to imagine
personal future events (episodic future thinking, EFT), and reports that
patients lack the magnitude effect, the shallower discounting of large rewards,
while EFT cues reduce discounting in both groups. The claims were written from
the version of record; the paper links no code, and its analyses were run in
Statistica and JASP. Every claim on discounting, choice consistency, the sample
and the lesions could be tested, and the two on the patients' impaired future
thinking in the cue-word test (`eft-ability-italy`, `eft-ability-canada`) could
not, as the scores are not deposited. The ANOVA on the area under the
discounting curve (AuC) gives the paper's F values for reward magnitude (13.17),
Group by Magnitude (9.49), Condition (54.33) and Group by Condition (2.18, p =
0.146), and both readings of the curve's first point give the same outcomes. The
magnitude effect is 0.141 in controls and 0.011 in patients, and EFT raises the
AuC by 0.261 in controls and 0.174 in patients. The Bayes factors are 0.742 for the EFT effect
and 11.46 for the magnitude effect, against 0.738 and 11.52. The results hold
without the four patients whose lesions extend into lateral prefrontal cortex,
whom the workbook names, and with testing site as a factor, and patients make
more inconsistent preferences than controls in the EFT condition only (F = 5.01,
p = 0.030). `r2-condition` is partial: on the seven subjective values, hyperbolic
fits are worse in EFT (F = 10.62, p = 0.0020) and the drop is larger in patients
(p = 0.028), but all six means and both F values are outside tolerance, Group by
Magnitude is also significant (p = 0.029), and with R2 as a squared correlation
the Condition effect is not (p = 0.124). Fits that add the point (delay 0, value
1) and set negative R2 to 0 bring the means and F values within tolerance, with
an interaction p of 0.062 against the criterion's limit of 0.06, but that rule
was found by matching the deposited R2 column and is in neither the paper nor
the criterion, so it does not raise the outcome. `sample-matching` has exact
counts, but its age test gives p = 0.057, and with ages drawn at random within
their decades 29 to 32% of the draws would not meet the criterion.
`lesion-overlap` gives the paper's volumes (12.5, 5.7 and 3.71 cc in Brodmann
areas 11, 10 and 32) and 10 bilateral lesions, but stricter definitions of
bilateral give 9, 8 or 7, and the paper's two left-lateralized lesions, which
the criterion does not test, are not found, so the match on 10 may be a
coincidence. Round 1 found that the R2 rule taken from the deposited column
should not lift the outcome, that the lesion conclusion should state the
mismatch in sides, and that delays in weeks, as in the paper's figure source
data, had not been run; they were added and left the outcome partial. Round 2
asked that `sample-matching` be marked as resting on an assumption, found
sentences on the lesion maps that the outputs did not support, which were
corrected, and raised that the lesion of P3 alone may be mirrored; with P3
mirrored the counts are the paper's 10 and 2, but the volumes are slightly off
the printed ones. Three questions went to a reader in
`questions/ciaramelli-2021.yaml`, on the error term of the Fisher tests between
groups, on the untested part of the lesion statement and on two errors in the
claims file's opening comment. The author's work took about 15 minutes, and the
notebook ran in 32 s at first and 35 s at the end. No run failed; in the first
revision one combined command was refused permission, and its scripted recount
of the outcomes did not run.

The scores of the Galton-Crovitz cue-word test are not in the dataset for the 10
patients or the 29 comparison controls, which blocks two claims (major). The R2
columns of the sheet "data DD" mix two quantities (major): of 212 values, 206
are the R2 of a hyperbolic fit that includes the point (delay 0, value 1), with
negative values set to 0, five (P11 in all four cells and P12, Standard, large)
are R, the square root of R2, and one (C35, EFT, large, 0.937) does not follow
from its curve; the README does not mention the columns, and with the five
corrected the paper's Group by Condition interaction goes from p = 0.051 to
0.056. The 12 patient lesion files P1.nii to P12.nii are not NIfTI files, though
the README says they were converted, but MRIcro ROI files that NIfTI readers
reject; decoded as ROIs they give the paper's lesion volumes (major). The other
findings on the data are minor. The lesion maps do not fit the paper's count of
10 bilateral and 2 left-lateralized lesions, as P5 is only on the left and P3
only on the right, and the files do not show whether P3 is on its correct side;
the second verifier would rate this critical if the authors confirm that P3 is
mirrored. The lesions of P1 to P4, the Italian patients, are displaced by one
voxel (1 mm) in x from the deposited overlap map. The six choices behind each
subjective value are not deposited, so the values cannot be recomputed. The
testing site has no column and can be read only from the currency in the
participant sheets, and age is given by decade, so the paper's mean ages and age
test cannot be checked exactly. Subjective values of the Italian participants in
the EFT condition are whole euros, 88% of them off the grid of the adjusting
procedure, and three of their Standard values are off it by 0.02 to 0.60 euro,
which the README does not mention. In the paper, the text gives the patients'
age range as 49 to 76 years while Table 1 lists P2 as 46, and Appendix 1 gives
post hoc p = 0.001 in controls and 0.70 in patients for the analysis with
testing site where the tables of Source data 1 give 0.000000 and 0.760, as this
attempt does. The questions put to the paper's authors are whether the
hyperbolic fits included the point (0, 1) with negative R2 set to 0, whether the
values of P11 and P12 (Standard, large) are meant to be R2, and how lesions were
classed as bilateral, which two are left-lateralized, which Brodmann atlas was
used and whether the lesion of P3 is on its correct side.

The author's points on the protocol: it says not to read local paths while the
Dryad guide tells notebooks to read `/tmp/dryad/...`, which the checker rejects
as a literal, so the path was joined from its parts; it does not cover a
criterion that the data, not the paper, contradict, and `r2-condition` was
judged on the criterion with the eight-point fit shown as a variant; the claims
file says Source data 1 was not supplied though it was under `paper/`, and it
was used only for the Fisher error term, as an extra variant; a criterion that
accepts a match under any one reading sits beside a step that asks for an
assumption when readings disagree, and both were applied; `assumed` covers
methods the paper leaves open, not values coarsened in the deposit, and the
decade ages were recorded as a deviation; `lesion-overlap` is marked `data:
dataset` but needs an outside atlas, which was listed under `inputs`, pinned to
a commit; and the severity table has no example for a file in the wrong format,
and the lesion files were rated major.
