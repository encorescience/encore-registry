# campbell-2023, Campbell et al. 2023

Seventeen claims reproduced on the dataset, three partially and three not
reproduced, and two are blocked for missing data. Nine outcomes rest on an
assumption: `fig2c-hd-higher-alcohol-bonus` on taking the p-value without the
correction the Methods state, and the eight P3 claims on automatic rules in
place of the authors' visual rejection of EEG data and on the two variables of
the outlier rule. Both verification rounds agreed with all 25 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 1.0.0, the only one published. The paper, Campbell et al.,
"Electrophysiological Markers of Aberrant Cue-Specific Exploration in Hazardous
Drinkers" (Computational Psychiatry 7(1), doi:10.5334/cpsy.96), records EEG
while 27 hazardous drinkers and 26 controls play a three-armed bandit with
alcohol and non-alcohol images, and reports that hazardous drinkers explore
novel alcohol cues more, give them a higher exploration BONUS in a POMDP model,
and show P3a and P3b amplitudes related to choice and to the model's values.
The claims were written from the full text and the supplement, without the
images of Figures 1 to 5 and without reading the deposited code. Every claim
could be tested except the two on the pleasantness ratings of the images. The
group by cue type interaction in exploration is -0.469 with tied alternatives
left out and -0.424 with either tied image as best, against -0.416, and all 20
readings by the type of the inserted image are within tolerance; by the type of
the chosen image the effect is absent. The model claims are a recomputation from
the authors' own trial table, with weights equal to the deposited ones to 4e-05.
The BONUS interaction (-0.126, p .041) is fragile, as leaving out one participant
puts p above .05 in 18 of 53 cases and separate fits per cue type reverse it, and
the higher BONUS for alcohol cues in hazardous drinkers has p .032 uncorrected
and .064 corrected. Participants did not choose the best alternative
significantly more often than the novel image under any reading (0.061, p .118,
in the one nearest the paper, against 0.063, p .008); the novel image against
the worst alternative (0.119 against 0.064) and the correlation of BDI with
AUDIT (rho 0.388 against 0.445) are partial, being significant but outside
tolerance. The two claims of Figure 3 are not reproduced: the three-way
interaction with P3a is 0.112 (p .179) against 0.155, and significant in none of
47 readings or 360 further ones. The rebuilt P3a correlates at 0.66 with the
deposited one, which with the choices rebuilt here gives 0.156 (p .041), so the
record calls these failures no strong evidence against the finding, and every P3
outcome a limited test. BONUS is related more strongly to P3a for alcohol cues,
in hazardous drinkers only, and IEV to P3b as reported, but none of these holds
with the insertion trial as the pre-insertion trial, and the P3b result is not
significant with the authors' own component numbers (p .117), which leave the
blinks in 14 participants. `fig4-iev-p3a-three-way` is partial at -0.322, just
outside the limit of -0.309, and would be met in full without any outlier
removal, which is what the authors' code ends up with. Round 1 found that the
tuning constant of the robust model had been chosen to match the printed
standard errors, that several conclusions hang on the correction, the outlier
rule and the cue type, and that blink removal had not been checked; in reply the
constant was read from the source of robustlmm, which corrected a wrong
statement about its default, a new blink rule was chosen before any claim was
run with it, and 848 further models were run, with no outcome changed. Round 2
found sentences the outputs did not support, among them that both Figure 3
estimates have the finding's direction, where the contrast between groups is
-0.023, and these were corrected. The author asked a reader no questions. The
author's session ran from 14:35 to 16:45 UTC, and the notebook took 276 s at
first and about 17 minutes at the end. One draft run outside the notebook took
55 minutes because a test script set the thread limit too late.

The model value files `code/Model/<Original_ID>_aud_pomdp_itrl_values.txt` end
with rows of another participant in 47 of the 53 participants' files, up to 34
rows, with nothing to mark them, and their BONUS columns of options 1 and 2 are
swapped against the order given in the script's comment (critical); no outcome
uses these files. The pleasantness ratings of the 36 images are not in the
dataset, though the paper says all its data are, which blocks two claims
(major). In sub-026, sub-027 and sub-028 each event code above 15 is split into
two rows, so an analysis by `trial_type` finds no cues and counts missed
responses as button presses (major). The events do not say which images were
shown, their cue type, their reward probability or whether one was newly
inserted; this is only in `code/Model/model_dat_aud_bandit.csv`, which no
description links to the events, though by order the two agree on every
response, image and outcome (major). In the authors' analysis table,
`megadf_long.csv`, 37 of 50 columns are named in no README, JSON file or script,
and `pexploit_postins`, half of the main behavioural measure, is not obtained
from the trials by any of five readings of ties (best correlation 0.89) (major).
In six recordings (sub-004, sub-005 and sub-020 to sub-023) the eye channels are
named FT9 and FT10 and the mastoid channels TP9 and TP10, with scalp positions
(major). What was rejected from the EEG is deposited only in part, with no list
of rejected epochs and with component numbers of decompositions that are not in
the dataset, so the paper's P3 amplitudes cannot be rebuilt exactly (major). The
other findings on the data are minor: `AUD_allsubspomdpparamfit.csv` has shifted
lines; the EEG sidecars give the ground as AFz, which is also a recorded channel,
and count all 66 channels as MISC; 9 of the 27 hazardous drinkers have an AUDIT
score at or below the paper's criterion for the group, the lowest 3, and the
files do not say which of two scorings they hold; and the model fit of
participant 10615 in the authors' table is that of participant 10617. The
deposited code departs from the paper in several places: the R script takes the
P3 of the insertion trial where the printed results come from the post-insertion
trial, the ERP script overwrites the averages without outliers by averages of
all trials, the model fit applies the non-alcohol weights to alcohol images,
which gives the printed SD of 0.267 where the fitted weights give 0.185, no false
discovery rate correction is requested, and the ERPs are sorted by the inserted
cue type where the Results say "chosen cue type". In the paper, the BONUS by P3a
result for hazardous drinkers is printed as b = 0.04, SE = 0.037, p = 0.003,
which cannot all hold, the estimate and SE being those of controls; the contrasts
0.133 and 0.171 are described as between groups but are within hazardous
drinkers; and Supplemental Figure 1A and 1B do not match the trial data or
Figure 2B. The questions put to the paper's authors are which electrodes, epochs
and components were removed, by what rule, and which trials the Mahalanobis rule
removed, on which two variables; how the best alternative was chosen when two
images tied (31.8% of insertions), whether trials without a response counted and
which values went into the t-tests of Figure 2A; and whether the printed p-values
of the paired comparisons are corrected.

The author's points on the protocol: "reproduced if any reading matches" and
"adopt the best-supported reading" can conflict, and the first was used only
where the criterion says so; the Methods come first, but the printed p-values
show that the stated correction was not applied, and the printed version was
adopted as an assumption; it does not say whether the authors' derived tables
inside the dataset can decide an outcome, and they were used only as checks; it
offers `not_runnable` for software that cannot be installed but does not mention
reimplementing the method, and the R estimator was written in Python and checked
against the printed numbers; it is unclear whether a choice settled by deposited
code counts as assumed, and those were not marked; `measured` is undefined when
no reading matches, and the reading nearest the paper was recorded; the seed
rules do not cover a fully deterministic analysis, and it was stated that none
are used; the handover tool removes only the Result cells, so interpretation
elsewhere reaches the first verifier, and one such paragraph was moved into a
Result cell; and "Step 6" can mean step 1.6 or the handover step.
