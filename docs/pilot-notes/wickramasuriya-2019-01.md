# wickramasuriya-2019, Wickramasuriya et al. 2019

Nine claims reproduced on the dataset, two partially and two not reproduced;
none is blocked. Twelve outcomes, all but `table1-participants`, rest on an
assumption, the settings of the sparse recovery, which the paper does not give,
and `table2-impulse-counts` is marked seed sensitive. The first verification
round agreed with the four outcomes then tested and gave the other nine as
blocked too, but rejected the recorded reason, `too_large`; all nine were then
run. The second round agreed with 12 of the 13 outcomes, eight Figure 4 claims
and `table3-simulated-recovery` conditionally, and gave `table2-time-constants`
as not reproduced where the record had partially reproduced. The author then
proposed changing three outcomes, `table2-time-constants` and
`table3-simulated-recovery` from partially to not reproduced and
`table2-impulse-counts` from not to partially reproduced, and a third round
reviewed those three and agreed, weakly for the last. It pins version 1.0.0,
the only published one. The paper, Wickramasuriya, Amin and Faghih, "Skin
Conductance as a Viable Alternative for Closing the Deep Brain Stimulation Loop
in Neuropsychiatric Disorders" (Frontiers in Neuroscience,
doi:10.3389/fnins.2019.00780), takes wrist skin conductance from six of the
dataset's 20 subjects, deconvolves its phasic part into neural impulses with
rise and decay times for each subject, estimates an arousal state and a high
arousal index (HAI) from the impulses, and reports that HAI is high during
cognitive stress, drops in relaxation and rises moderately at the start of a
horror movie. The claims were written from the version of record as flattened
text, without the equations or the images of Figures 2 to 4; the paper has no
supplement and links no code. Every claim could be tested in the end, but the
Figure 4 claims rest on measures chosen in the claims file, as the paper
describes the figure only in words, and the choice of six subjects was not
retested, as no rule for it is given. The cognitive mean of HAI exceeds the
emotional mean in all six participants under every reading, seed and variant.
The profiles of participants 1, 3, 4, 5 and 6 reproduce, those of 1 and 3 only
when "remains above 90%" is read as more than half of the bins, and participant
3 by a small margin (54% of the bins); participant 2 is partial, as no peak
appears in the middle of relaxation in the window where the other parts hold.
That the arousal state follows HAI is expected, as HAI is computed from it. In
the paper's order of steps, FOCUSS+ once per start, 3 of the 12 rise and decay
times are within 10% of Table 2, and 0 to 5 in all 16 runs, where 6 are needed
for a partial outcome. The impulse counts are 68, 59, 46, 41, 79 and 58 against
20, 17, 14, 8, 35 and 28, and the partial outcome shows only that participant 4
is lowest and participant 5 highest, which holds under one of five seeds at p =
0.5 and three of five at p = 1. R2 is 0.9879 to 0.9970, above the paper's own
values, in line with the larger number of impulses fitted, and says little
about whether the paper's fits were found. In the simulated recovery only the
R2 part holds, in all five noise draws. Both failures may belong to this
implementation and not to the paper, since in the paper's order it recovers
known impulses in at most 4 of 12 simulated cases at any setting tried; it
passes all 12 only at p = 0.5 with FOCUSS+ in every round, a departure from the
paper that the recorded R2 and Figure 4 values use. In the paper's order at p =
0.5 the Figure 4 outcomes stay the same, participant 5's under one of the two
resampling readings only. Round 1 found that the sparse recovery detected 31 to
144 impulses on synthetic data with 8 to 35 true ones, that the input to cvxEDA
was not z-scored and that only one seed was run; in reply the settings were
chosen on simulated data and the z-scored input and five seeds were added.
Round 2 found that the record wrongly said the paper leaves the use of FOCUSS+
open, and the paper's order was then run in a second notebook,
`paper_order.ipynb`, though without the z-scored input. One question went to a
reader in `questions/wickramasuriya-2019.yaml`, whether the claims header
should say that p is below 1, and the answer changed nothing. The author's
first full run was cut off at 75 min with no output kept, so nine claims were
blocked at first, and a development run hung for 55 min; two later runs failed
on HTTP 502 errors from PhysioNet, and a retry was added. The first notebook
kept ran in about 12 min with peak memory 0.35 GB, and at the end the two
notebooks took 29 min each.

The findings on the data are all minor. The 40 s instruction period before the
cognitive tasks is annotated "EmotionalStress", the same label as the horror
movie period, and the counting and Stroop tasks share one "CognitiveStress"
annotation, 346 to 364 s long where the description gives 5 min, with no
boundary between them, so an analysis of the counting task has to assume its
first 3 min; wrist movement rises at 180 to 210 s in all six recordings, which
is consistent with that. The unit of the EDA channel is "NU" in every WFDB
header; the values (0 to 9.15) are in the range of microsiemens, but no file or
the project page says so. The emotional stress period lasts 355 to 368 s in 18
subjects but 610 s in subject 11 and 601 s in subject 20, with no explanation.
The annotation files of subjects 9 and 13 are identical, which was noted as
unremarkable and not recorded as a finding. In the paper, the p of the lp
penalty, the FOCUSS+ and GCV-FOCUSS+ settings, the number of random starts, the
stopping rule of the coordinate descent, the scale of the input to cvxEDA and
the EM starting values are not given, and these settings change the number of
impulses in a 3 min segment several-fold (20 to 325 over the settings of the
main notebook, against the paper's 8 to 35). The question put to the paper's
authors is which p, lambda_max, number of starts and input scale produced Table
2, and whether the code could be published.

The author's points on the protocol: the time rule gives no way to check the
length of a full run before committing to it, and a run that is cut off keeps
no output; the 60 min notebook limit and the rule to run every reading under
five seeds multiply beyond what fits for slow, iterative methods, with no order
given for what to cut; editing an entry's README forces a full re-run (12 min
here), and it is not said whether an edit outside the notebook needs one; it is
unclear whether choices written in the header of a claims file, like p = 1,
bind the author or are open method details, and the header was followed and a
reader asked; and the schema validator reads the unquoted `date` as a date
object and not a string, which was left as in the example record.
