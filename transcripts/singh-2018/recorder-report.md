# singh-2018, Singh et al. 2018

Thirty-seven claims reproduced on the dataset, six partially and four not
reproduced; none is blocked. The two claims that also use the resting EEG of
OPENNEURO:ds003490 (`with_inputs`) are counted apart, with
`fig9-combined-classification` reproduced and `figs2-classification-robust`
partially reproduced. The five claims on ds003490 alone (`data: elsewhere`) are
left out of these counts, four reproduced and `fig2a-rest-alpha-higher-in-pd`
not reproduced, and so is the link claim `link-rest-participants`, which the
author added and which is reproduced: all 50 participants of ds003490 are in
this dataset. Of the 55 outcomes, 14 rest on an assumption and two are marked
seed sensitive. The first verification round agreed with 54 outcomes and gave
`fig4m-response-conflict-topography` as partially reproduced where the record
had not reproduced; the author kept it with the disagreement recorded. The
second round agreed with all 55 and nothing was proposed after it, so there was
no third round. It pins version 1.1.0. The paper, Singh, Richardson, Narayanan
and Cavanagh, "Mid-frontal theta activity is diminished during cognitive control
in Parkinson's disease" (Neuropsychologia,
doi:10.1016/j.neuropsychologia.2018.05.020), records EEG in a Simon task from 28
people with Parkinson's disease (PD), ON and OFF medication, and 28 controls,
and reports less theta power at Cz in PD after cues and around responses, a
smaller rise with response conflict, attenuated theta on trials after errors that
goes with disease duration, and a classifier with 69% sensitivity and 72%
specificity. The claims were written from the full text and the authors'
scripts, without the figure images or the supplement. Every claim could be
tested, those on resting EEG with 25 and 25 of the 28 and 28 people. Theta is
lower in PD in all four contrasts (p = 0.041 for cues, 0.014 for responses,
0.030 for errors and 0.0005 for post-error trials), and OFF medication as well,
but the cue effect is found with one of the two automatic blink rules (p = 0.036
to 0.045) and just missed with the other (0.058 to 0.069). The response conflict
interaction reproduces and is fragile (p = 0.044, and 0.05 or more in 21 of 56
cases when one participant is left out); the post-error interaction holds under
all 16 readings (p = 0.0094). The correlation with disease duration is not
reproduced with the script's rule for the trial before (rho = 0.344, p = 0.073,
against 0.4) and is larger than the paper's with the trial shown just before
(rho = 0.548, p = 0.0025). `fig5ef-error-no-interaction` fails on a cluster in
the full map (p = 0.002) that is absent with the wider set of epochs the script
cleans (p = 0.10), and `fig4c-response-erp-conflict` gives p = 0.23 against
0.051. `fig4m-response-conflict-topography` hangs on one electrode (CP1, p =
0.0495) and is reproduced under all 8 readings without control 895, whose AFz is
bad. Resting alpha is higher in PD but inconclusive (p = 0.066), as the authors'
own values give p = 0.081 on the same 50 people. Among the partial outcomes, the
patients also show a significant response conflict cluster when conditions are
swapped within participants, and prior congruency has a large effect on reaction
time that does not interact with group. The combined classifier gives 65.8% of
patients and 72.6% of controls, but 12 of 16 readings reproduce it only
partially; `fig9-single-theta-classification` holds in 6 of 16 readings and only
with a range for chance chosen after both results were seen, which the record
states. Round 1 found that the rule for p-values near 0.05 was not applied to
effects that should be absent, that the choices deciding two claims had no
stated reason and that the effect of the cleaned epochs had been run for one
reading and one seed; in reply these were corrected or run in full and the
processor routines of the ICA were fixed. Round 2 found statements the outputs
did not support, among them a lowest p of 0.058 that is 0.0511, and that
participant 827 has no usable error trial ON, which eight claims did not list.
The author then withdrew the explanation that processor differences had flipped
`fig4m-response-conflict-topography`. The author asked a reader no questions.
The main notebook took 40 minutes and the variant notebook 29 at first, and 32
and 16 minutes at the end. One 29-minute trial of the variant crashed on control
911 during development, which was fixed before the full runs.

The paper's resting EEG is not in ds003509 (major): it is in ds003490 of the
same laboratory for 50 of the 56 participants, neither the paper nor ds003509
points to it, and patients 801, 802 and 803 and controls 894, 908 and 8010 are
missing there. The ON recording of participant 824 has an unusable Cz, the
electrode of the paper's analyses, for the first 92 of its trials, which the
metadata do not say (major). The medication state of participant 820 is given
two ways, ON in session 1 in `participants.tsv` and the reverse in `ONOFF.mat`
and `PD_CONFLICT_VARS.xlsx`, and the data cannot settle which is right (major).
The recordings of participant 814 OFF and control 896 hold two of the four
training blocks, without a note (major). Three behaviour files are copies of
others, 803_B4 of 803_B1 and 8032_B1 and 8032_B2 of 803_B2 and 803_B3 (major;
round 2 considered critical, but one block of one person is affected and the EEG
events show it). The other findings on the data are minor. Session 1 of patient
803 has three full blocks and one broken off after 61 correct responses. The
VEOG channel holds no usable eye signal at the scale of the EEG in nearly every
recording, with a median SD above 1000 uV in 82 of 84. AFz of control 895
exceeds 200 uV in 69 of 347 epochs and dominates the group mean there. The sex
codes of patients 801, 802 and 803 are reversed in `PD_CONFLICT_VARS.xlsx`, the
files do not say for whom the response deadline was doubled, and the
`channels.tsv` files give no channel types or units. The check that events share
the EEG's clock passes in full in 65 of 83 recordings and stays open in the
other 18. In the paper's code, the values typed into the script of Figure 6 have
the group mean for participants 824 and 827 and give rho = 0.402, p = 0.034,
while the deposited sheet has -2.21 dB for 827 and gives rho = 0.329, p = 0.088;
the cluster script permutes only the first 50 of 56 maps and shuffles condition
labels between participants for paired tests; and the scripts differ from the
Methods in wavelet cycles, post-error baseline and the epochs cleaned. In the
paper, the 85% called sensitivity for resting alpha is the share of controls
classified correctly, the Abstract and the Results give the two combined values
in opposite order, and the latencies of the post-error ERP differ between the
Results and the legend of Figure 6C. The questions put to the paper's authors
are which rule or ICA weights identified the blink components, how participants
824 and 827 were handled and which session of 820 was ON, which trial counts as
the one before, how labels were shuffled in the paired tests, which latencies
were used for Figure 6C, whether the sentence on prior congruency means only the
interaction with PD, what counts as chance and whose accuracy is called
sensitivity, and what limits were meant by "few", "similar", "central" and
"highly stable".

The author's points on the protocol: findings about a second dataset that does
not list the paper have no clear home, and the missing resting recordings were
filed under ds003509; it is unclear whether every reading of a seed-sensitive
claim needs five seeds, and they were run for the adopted reading only; it does
not address choosing between a criterion's readings after seeing results, which
was disclosed for the chance level; no field exists for a variant that changes
an outcome but does not decide it, as in `fig5ef-error-no-interaction`, so it
went in the notes and the summary; changing one sentence in the notebook forces
a full rerun, which cost 70 minutes, so conclusions were drafted from cached
results and then checked against the executed copy; and for claims that use the
second dataset, `elsewhere` was used for Table 1, resting EEG and alpha alone
and `with_inputs` for the mixed classifiers.

---

The paper's central finding held up in this data: mid-frontal theta power was lower in people with Parkinson's disease than in controls after cues and around responses, on or off medication. Patients' smaller theta increase with response conflict held narrowly, and their lower theta after errors held. The correlation of post-error theta with disease duration missed significance (p = 0.073), most likely because the paper does not define the preceding trial. Higher resting alpha in patients was inconclusive, as six participants' recordings are not public, and error-specific activity, unlike in the paper, differed between groups, depending on which epochs were cleaned. A classifier combining theta and resting alpha performed about as reported, but only under some readings.
