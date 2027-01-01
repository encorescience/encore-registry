# srirangarajan-2021, Srirangarajan et al. 2021

Twelve claims reproduced on the dataset and six partially, none not reproduced
and none blocked. The nine meta-analysis claims, on data elsewhere, are counted
apart, with eight reproduced and `meta-peak-location` blocked as `other`, and so
is the link claim `link-osf-subjects`, which the author added and which
partially reproduced (35 of 36 runs match the authors' trial table on every
response time). Thirteen outcomes rest on an assumption and two,
`tables2-nacc-activity` and `figs5-downsampled-mediation`, are marked seed
sensitive. The first two verification rounds agreed with all 28 outcomes, the
second with conditions on the two mediation claims; the author then proposed
five changes of outcome, and a third round reviewed those and agreed with all
five. It pins version 1.0.1. The paper, Srirangarajan, Mortazavi, Bortolini,
Moll and Knutson, "Multi-band FMRI compromises detection of mesolimbic reward
responses" (NeuroImage, doi:10.1016/j.neuroimage.2021.118617), combines a
meta-analysis of 44 published samples with scans of 12 people who did the
Monetary Incentive Delay task under single-band (MB1), MB4 and MB8 protocols,
and reports that multi-band scanning lowers the nucleus accumbens (NAcc)
response to anticipated gains through a loss of temporal signal to noise (TSNR).
The claims were written from the full text, the supplement and the authors' four
posted scripts, without the images of Figures 1 to 5; none of those scripts
preprocesses the images, so AFNI's steps were replaced by equivalents written
for the entry and by ANTs. Every claim on the scans could be tested, and of the
meta-analysis only the comparison of peak coordinates could not, as they are not
in Table 2, the supplement or the OSF project. From Table 2, the weighted mean
NAcc effect size is 2.390 in single-band and 0.640 in multi-band studies, as
printed. In the scans the NAcc contrast falls with multi-band factor (t = -2.06,
p = 0.039, against -3.00 and 0.004), but the group d of 2.53, 1.73 and 1.84 does
not fall in order and only MB4 is within tolerance (paper 1.98, 1.77 and 1.21).
The same code run on the authors' published table gives their values, so the
difference lies in the preprocessing or the VOI. TSNR is lower in 100% of NAcc
voxels at MB4 and MB8, against 18.2% and 23.6% in V1 and 0.7% and 2.2% in left
M1. The mediated effect is -0.0748 (p = 0.017) with no direct effect left (p =
0.91), and is partial because the share, 104.7%, is above the limit of 97.394%;
with downsampled TSNR the effect is larger and falls outside the printed
interval, and without detrending, which the values of Figure S5 favour, it is
not significant (p = 0.055). The MPFC claim reproduces with d of 1.34, 0.98 and
1.01 from hits minus misses, one of 12 combinations of readings, while +$5 minus
+$0, the contrast of the Methods, shows no outcome response at any protocol. The
control regions are partial because V1 also falls (p = 0.005), and the peak near
1 Hz because the mean periodogram has it at MB4 (0.982 Hz) and not at MB8 (0.359
Hz). That no NAcc voxel has a significantly lower task coefficient is weak
evidence, as the average Z over the NAcc is lower at MB8 (p = 0.013). Round 1
asked for a check of the alignment to the template, which showed sub-10
misplaced and the others 2 to 4 mm off; the correction moved
`fig3a-nacc-effect-size` and `fig5-acme` to not reproduced, and
`figs3-scan-effect-persists` stayed reproduced only on a reading adopted after
the first had failed. After round 2 the author found that the high-pass filter
removed the frequency 0.0103 Hz, which the authors' published time courses keep,
and a filter written after AFNI's 3dFourier gave the five changes, four up and
one down. It was examined after the results were known, and the authors' program
is not identified. With a plain filter at 0.01 Hz, run after round 3 and not
seen by the verifier, the NAcc test fails (p = 0.072) and three of the five
outcomes would be lower. Questions on the claims file went to a reader in
`questions/srirangarajan-2021.yaml`. The notebook took about 15 minutes at first
and the last full run 47 min. An early alignment misplaced some MB4 runs, and
the registration software ignored its seed, so one clean run did not repeat;
both were fixed.

`participants.tsv` gives the scan order of sub-09 and sub-10 the wrong way round
(critical): response times match each dataset subject to one subject of the
authors' published trial table, which has order 814 for sub-09 (listed 148) and
148 for sub-10 (listed 814). Dataset sub-08, sub-09 and sub-10 are the authors'
sub10, sub08 and sub09, so their gender and age may be misassigned too, which
the files cannot settle. Nothing in the dataset shows the error, and that the
listed order is the wrong one rests on the authors' table being right; no
outcome here depends on it. One slice timing list per protocol serves all
subjects but fits only sub-01, as the images of the other 11 are stored from the
top of the head down (critical): applied as stored, a slice's time is wrong by
up to 0.98 s at MB1 and 0.38 s at MB4. In all 33 runs of those 11 neighbouring
slices agree better with the reversed list, though at MB1 the differences are
only 0.004 to 0.055, and with the listed times the MPFC claim would be partially
reproduced. The finding was rated major and raised to critical in round 2. The
events file of sub-10 run-1 writes trial types as $5, ($5), $1, ($1) and $0 in
place of the documented signed labels, so its 24 $0 trials cannot be told apart
as gain or loss controls in the file; they can be restored from the trial
sequence, which is the same in all runs (minor, lowered from major in round 2).
The authors' OSF file of time courses is cut off at 1,048,576 rows, the most a
spreadsheet can hold, and lacks the last 3 of the 72 trials of sub12 at MB8. In
the paper's code, the MPFC outcome contrast is +$5 hits minus +$5 misses, where
the Methods and the legend of Figure 3 give +$5 against +$0, and the printed d
values follow from the code's. In the paper, some meta-analysis statistics do
not follow from Table 2: scanner brand gives F = 0.04 where 2.15 is printed, the
Egger tests z = 7.55 and 19.50 where 2.64 and 5.64 are printed, and voxel size r
= 0.18 where -0.03 is printed; the stated conclusions do not change, except that
the single-band bias is not significant in a mixed effects model. The text says
that scan order has p > 0.20 outside the AIns, where the authors' table gives p
= 0.107 for the NAcc and 0.18 for V1; it prints -3.25 for both the total and the
direct effect, where their table gives -0.22 for the direct one; and Table 2
dates Demidenko et al. 2021 where the OSF table, from which the F of Table 3
follows, has 2020. The questions put to the paper's authors are whether they
could share the AFNI preprocessing script; which AFNI program made the high-pass
filter, and with what options; whether the downsampled TSNR was detrended and
whether the first 100 volumes start after the calibration volumes; how the atlas
was cut to give the NAcc and which regions gave the CSF and white matter
signals; by what rule TSNR loss was judged subcortical and the peak near 1 Hz
present; where the peak coordinates of the 44 samples are; and which outcome the
model of Figure S3B uses.

The author's points on the protocol: an author may add link claims but not
`depends_on` to the claims that need them, which was said in the notes; a claim
on data elsewhere that are deposited nowhere cannot be `data_missing`, and
`other` was used; the claims file counts a finding as reproduced when any one
reading holds, while the protocol asks for agreement or an assumption, and the
claims file was followed with `assumed` marked; the criterion of
`fig3a-nacc-effect-size` has no outcome for a test that holds with d out of
order, and the protocol's definition of partial was used; the seed rule covers
claims and not a random step they all share, so one seed was derived from the
name `registration` and every imaging criterion was applied under five; nothing
covers a method corrected after results were seen, which was disclosed with the
old version kept as a variant; AFNI cannot be installed from a Python lock file,
so equivalents were written and listed; and it is unclear whether an author may
open the paper's OSF data, which was done and listed under `inputs`.
