# even-chen-2019, Even-Chen et al. 2019, third attempt

Eleven claims reproduced, three partially, nine not reproduced and one,
`j-sessions-complete`, blocked for missing data. One outcome,
`arc-error-distance-independent`, rests on an assumption, that the SVMs used
hyperparameters tuned on held-out 3-rings trials as the Methods describe, and
is marked seed sensitive. The first verification round agreed with 20 of the
24 outcomes; it gave `r-trial-counts`, `delays-and-times` and
`distance-error-and-plane-projection` as partially reproduced where the record
had not reproduced, and the author took all three, and it gave
`arc-error-distance-independent` as partially reproduced where the record had
reproduced, which the author kept under the protocol's rule of the claim's
seed and the reading the paper best supports. The second round agreed with all
24, accepting that outcome with two caveats (seed sensitivity, and that the
tuned reading tests about half the trials), and nothing was proposed after it,
so there was no third round. It pins version 0.261209.0511, the newest
published version; the paper cites none. The paper, Even-Chen, Sheffer, Vyas,
Ryu and Shenoy, "Structure and variability of delay activity in premotor
cortex" (PLoS Comput Biol 15(2):e1006808), records multiunit threshold
crossings on a 96-electrode PMd array in two monkeys, J and R, making delayed
reaches to targets in four configurations (ring, horizontal and vertical lines,
3-rings), and reports that the delay activity holds a spatial plane that maps
target x and y, a speed axis, single-trial variability larger along the reach
than across it, and SVM accuracies for direction and distance. The claims file
was rewritten from the version of record before this attempt, removing the
choices an earlier file had taken from a check of the data; the paper has no
supplement and links no code, and seven details are left open (O1 to O7),
among them the day's average rate subtracted from each channel, movement onset
and the SVM hyperparameters. Jenkins is analysed on the 8 of his 16 sessions
that the dandiset holds. The channel count (73 and 80 against 74 and 80), the
PCA variances, the direction and distance structure, the kinematic
correlations of on- and off-axis deviations, the speed axis within distance
(10 and 11 of 12, under O1 a only), distance after removing speed, the ellipse
orientation, on-axis exceeding off-axis deviation (under the trial-level Welch
reading, with p-values far smaller than the paper's) and the fall of relative
deviation with distance reproduce. The spatial plane's share of variance fails
under every reading, Jenkins's 3-rings share being 46.0 to 52.0% against 68.2%;
the distance to the converged state never falls below 10% of its onset value,
though a split-half check puts the measure's noise at 11 to 12% (J) and 18 to
19% (R) of that distance; Reggie's x and y axes are 58.4 to 65.6 degrees apart;
the distance to speed projection ratio is 0.92 to 1.14 for J against about
0.5; the plane explains 16.1 to 17.1% (J) and 8.0 to 8.2% (R) of single-trial
variance; J's ring direction accuracy is 27.0 to 28.3% and R's distance
accuracy 16.9 to 18.6%, below their bands; Reggie's 4 cm ring accuracy is
below its band under every reading; and the plane-projected distance error is
lower than the arc error of the 8 and 12 cm rings in both monkeys, where the
paper finds no difference. With scikit-learn defaults the arc errors differ between rings (J p
= 0.035, R p = 0.0004); tuned, they do not (J p = 0.088, R p = 0.195). Round 1
found that the 912-trial block selection of Reggie's 3-rings session and the
O1 b reading had not been run for the SVMs, that the 1 ms delay trials were
left out of the no-delay share, that hand speed reading (a) resampled the
tracker at an arbitrary phase, and that the projected classifier's plane was
fit with the test folds' labels; in reply these were run or fixed, and no
outcome changed beyond the three above. Round 2 found sentences the
outputs did not support, among them the distance-error gap and the PCs needed
for 95%, which were corrected, and finding 3 was lowered from major to minor.
The attempt was reconciled blind with even-chen-2019-02: the rewritten claims
file explains almost every changed outcome, and all seven earlier findings are
still present. The reconciler found the earlier entry to be -01's and read
-02's code from its transcript, as the clone was shallow and a deeper fetch
timed out. The notebook ran in 11.3 min at first and about 12 min at the end;
the first full run failed on an indexing error in a finding cell, and a
distance-rounding bug that had inflated the 3-rings accuracies was fixed during
development, before any outcome was recorded.

The dataset was converted by CatalystNeuro (Saksham Sharda of CatalystNeuro is
listed as a contributor). The dandiset holds 8 of the 16 Jenkins sessions the
paper analyses, two of each configuration, about half of J's trials (major);
2015-09-29, 09-30, 10-07, 10-08, 10-26, 10-27, 2016-01-29 and 02-02 are
missing, the release notes say they are not in the source, and the paper's Data
Availability link answers 403 Forbidden. Reggie's line sessions do not match
the Methods (major): those dated as vertical (2017-01-15 and 16) hold targets
on the x axis and those dated as horizontal (2017-01-17 and 18) on the y axis,
and the x-axis targets are at 0.52 to 12 cm, 1.04 cm apart, where the Methods
say 1 cm; the dandiset description notes the axis difference. 2017-01-17 also
holds an 8-target ring block of 99 trials, which gives 138 conditions for R
where the Methods give 132. Reggie's files hold no outward trial without a
delay, apart from 32 decoder trials of 2017-01-19, where the paper says 10%
had none (minor). Reggie's delays run from 400 to 1000 ms (13.5% of trials
above 900 ms) against 400 to 900 ms, and Jenkins's files hold, besides the
10% of trials with a 0 ms delay, 9.6% with a delay of exactly 1 ms, which
neither the paper nor the files describe; the rig's is_delay_task flag is true
for both (minor). In Jenkins's files reaction time barely depends on the delay
(r = -0.020 to -0.045), and trials with a 0 or 1 ms delay have median reaction
times within the range of the delayed trials, where Reggie's fall from 421 to
425 ms to 287 to 294 ms; whether go_cue_time marks the go cue in Jenkins's
files could not be established (minor). In the paper, the 912 trials of
Reggie's 3-rings session are the successful delayed trials of its save_tag
blocks 6, 8 and 10, out of 1340, a selection the paper does not describe, nor
which 2237 trials formed the held-out set for the SVM hyperparameters. The
dandiset's release notes list conversion fixes such as swapped M1/PMd unit
labels, and in every file units 96 to 191 are the PMd group. Two questions are
put to the paper's authors: which SVM hyperparameters were used and whether the
held-out trials were left out of the 3-rings tests, and how the distances of
Reggie's two line tasks were grouped.

The author's points on the protocol: it does not say whether a match under any
reading extends to readings named only in the claims file's opening comment
(O1 to O7), which it was taken to do, with the notes naming the readings each
outcome rests on; `measured` cannot hold a value that does not exist, such as
the convergence time, which was left out and given in the notes; it does not
say whether a session missing from a dandiset blocks a claim or adds a
deviation, and the J count claim was blocked and the other J claims tested on
8 sessions; and it does not say how many draws each further seed needs, so the
claim's seed got 10000 permutations and the others 2000 each.
