# matran-fernandez-2017, Matran-Fernandez et al. 2017

Two claims reproduced, three partially, seventeen not reproduced and four
blocked, all four for missing data. Twenty outcomes rest on an assumption,
most on the SVM's C grid (1e-3 to 1e3, features not scaled) and the
localisation networks' training, which the paper does not give, and on
taking the dataset's ids in order as the paper's participants 1 to 11;
`fig6-gain-tracks-similarity` and `fig9-best-group` are seed sensitive. The
first verification round agreed with 24 of the 26 outcomes and gave
`fig6-gain-tracks-similarity` and `fig7-model-similar-gain` as partially
reproduced where the record had reproduced; the author took both. The second
round agreed with all 26, and nothing was proposed after it, so there was no
third round. It pins version 1.0.0, the only version. The paper,
Matran-Fernandez and Poli, "Towards the automated localisation of targets in
rapid image-sifting by collaborative brain-computer interfaces" (PLOS ONE,
doi:10.1371/journal.pone.0178498), records EEG from 11 participants counting
airplanes in aerial images of London shown in RSVP bursts at 5, 6 and 10 Hz,
and reports an N2pc that is smaller at 10 Hz and peaks earlier at faster
rates, single-user left vs right classification of targets with a linear SVM
(median AUCs 0.72 to 0.77), collaborative BCIs that combine members at the
signal or decision level, reach median AUCs of 0.84 to 0.98 at 6 Hz and beat
the average and the best member, a model of why groups of similar members
gain most, and neural networks that predict the target's horizontal
position, better in groups (correlation 0.72 for the best group). The claims
were written from the version of record, which has no supplement; Figures 4
to 9 were not seen, the equations of two sections were lost in extraction,
and the paper links no code. Every analysis ran on the trials the files
annotate, 17 to 34% of the paper's trials per participant and rate. The N2pc
latency shortens with rate in the 200 to 400 ms window, though not in 170 to
300 ms, and the verifiers called it fragile; the absence of a rate
difference in single-user AUC reproduces (Kruskal-Wallis p 0.447). The N2pc
peaks are -0.86, -1.20 and -1.38 uV at 5, 6 and 10 Hz, largest at 10 Hz,
the reverse of the paper. 7 of 31 single-user AUCs are within the paper's
SD, and no collaborative cell is within tolerance (cell medians 0.373 to
0.790 against 0.84 to 0.98). The cBCIs never beat the best member, falling
6.1 to 35.7 points below it, and decision fusion does not beat signal
fusion. The gain over the best member tracks member similarity, and the
model matches it, only under a reading the verifiers found partly circular
or under a variant the attempt added, so both are partial. Localisation
correlations are far below the paper's and highest at 10 Hz, where the
paper's are highest at 6 Hz; the best group reaches 0.690 with slope 0.542
in one scheme, within tolerance, but at 10 Hz and not of size 7 at 6 Hz,
and under two of the five seeds only. Round 1 found the circular reading of
Figs 6 and 7, that every level mismatch rests on the reduced data, that the
clock check was inconclusive, that the annotation parser dropped a second
annotation in a time stamp, and that the record's localisation numbers came
from a development run the executed notebook did not show; in reply the
variants with the best member chosen by inner-loop AUC were added, the
parser was fixed with a test on a synthetic EDF+, a fine clock scan was
added that can neither find nor exclude a delay of tens of ms, SC-cBCI was
run under the five seeds at 6 Hz, and the question of what Table 2's SDs are
taken over went to a reader in `questions/matran-fernandez-2017.yaml`.
Round 2 found sentences the outputs did not support, among them the share of
trials given as about a third and the unannotated images as two thirds,
which were corrected, and the fig9 runs it asked for under all five seeds
made that claim seed sensitive. The re-run for round 2 was on another
machine in the same locked environment and gave other network values with
the same seeds (scheme a mean correlations 0.024, 0.050 and 0.039 against
-0.033, 0.017 and 0.113); no localisation outcome changed, and the cause was
not established. The author's run used about 4 of its 5 hours, and the
notebooks ran in 1471 s and 1037 s at first and about 46 and 28 min at the
end, against the 30 and 8 min the README and `entry.yaml` state, which were
left as they were to avoid another run. A first parallel run died silently
and cost 17 minutes, and a transient PhysioNet 502 error led to a retry in
the loader.

The annotations stop after 3 to 6 of the 12 bursts of each file (major):
the recorder wrote one image annotation into each one-second data record,
though each record has room for more (at most 58 of its 114 bytes are used),
fell behind and ran out of records, so only 20,814 of the 74,400 images
shown are annotated and about 72% of the trials the paper analysed cannot be
used. The Status channel holds one constant value in every file and cannot
give the missing onsets. The participants' plane counts are not deposited,
and the files hold 8 of the 64 recorded channels, without the frontal
channels (Fp1, F1, Fp2, F2) the paper's blink correction uses (major). The
project page says lateral targets are the ones included, but the annotations
hold 900 central targets of 2069 annotated targets and 18745 non-target
images. Participant id 09 has a P7 channel with an SD of 658 to 3855 uV in
all six files and a nearly flat P8 in five, and participant id 11 a nearly
flat P8 in all six, with no bad channels marked. The file ids (02, 03, 04,
06, 08 to 14) are not mapped to the paper's participants; taking them in
order matches the paper's missing cells. The EDF start date of participant
id 14 is 8 February 2014, where the others fall in February and March 2013,
the paper's recruitment period. In the paper, p = 6.7e-8 is given for 5 vs 6
Hz while the next sentence says those peaks do not differ, Table 1's 186.7
planes at 6 Hz are 77.8% of 240 where 78.8% is printed, and the abstract's
improvements of up to 21% for groups of size 3 appear nowhere in the
Results. Seven questions are put to the paper's authors: the C grid and
feature scaling, what Table 2's SD is taken over, which split's training set
Figs 4 and 5 use, how the localisation networks were trained and
cross-validated, which test trials the member AUCs of Tables 5 and 6 use,
which outputs the LDAs were fitted on, and the N2pc search window.

The author's points on the protocol: background processes are killed when a
command ends, which its foreground rule does not say, and a first parallel
run was lost to it; it does not say whether to show the test of a claim
blocked because it depends on a blocked claim, and it was shown; five seeds
are not feasible for a fit of about 50 minutes per seed, so SC-cBCI and
localisation scheme (b) were first run under the claim's seed only; `measured`
cannot hold a missing value and was left out for three claims with empty
cells; editing the README or `entry.yaml` changes the entry's hash and forces
another run; and it gives no rule for a criterion met only under a reading
in which the measure is tied by construction to what it is tested against,
which was applied as written with the problem stated.

---

Most of the paper's main findings did not hold up in this data, largely because the published files annotate image onsets for only 17 to 34% of the trials the paper analysed. The shorter N2pc latency at faster presentation rates held, though only in one analysis window, while the smaller N2pc at 10 Hz did not. Single-user left vs right classification scored lower than reported, and the collaborative BCIs neither reached the paper's AUCs nor beat the best group member. Neural-network localisation of targets correlated far more weakly with true position than reported, and larger gains for groups of similar members held only in part. The behavioural plane counts could not be tested, as the dataset lacks them.
