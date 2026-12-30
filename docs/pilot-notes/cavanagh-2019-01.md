# cavanagh-2019, Cavanagh et al. 2019

Twenty-four claims reproduced on the dataset, two partially and two not
reproduced, and 18 blocked for missing data; the four source claims of Figure 5
that also need the sLORETA head model (`with_inputs`) are counted apart and are
blocked, three as `not_runnable` and `fig5be-dep-depression-source` for missing
data. Nine outcomes rest on an assumption, most of them on which ICA components
are removed as blinks or on the order of re-referencing, and three are marked
seed sensitive. Both verification rounds agreed with all 50 outcomes, and
nothing was proposed after the second, so there was no third round. It pins
version 1.1.0. The paper, Cavanagh, Bismark, Frank and Allen, "Multiple
Dissociations Between Comorbid Depression and Anxiety on Reward and Punishment
Processing: Evidence From Computationally Informed EEG" (Computational
Psychiatry, doi:10.1162/cpsy_a_00024), records EEG in 75 controls (CTL) and 46
students with high depression scores (DEP) during a probabilistic selection
task, and reports that within DEP anxiety goes with better learning from
punishment and a stronger EEG response to it, and depression with a smaller
reward positivity (Rew-P). The claims were written from the version of record,
without the figure images, and the authors' scripts. The claims on anxiety,
group differences and the learning model could be tested; the 19 that use the
depression score could not, as it is computed from BDI subscales that the
dataset lacks, and nor could the three that need only sLORETA, a stand-alone
Windows program whose page did not answer from the runner. Anxiety predicts the
bias toward NoGo learning (rho -0.377 against -0.37) and NoGo accuracy (0.347
against 0.35), and theta power after punishment is related to anxiety in a
cluster that covers the whole predefined region and to the learning bias
(-0.355 against -0.38). `fig3c-frn-pe-anxiety` is partial: the coupling of the
EEG with negative prediction errors rises with anxiety at rho 0.303 (p = 0.041)
with the baseline of the Methods, outside the tolerance around 0.43, and at
0.413 with the baseline of the authors' code, inside it. `frn-pe-go-not-nogo`
is partial because the Go correlation is stronger than the paper's (-0.484
against -0.37); five of the ten variants with the code's order of
re-referencing would reproduce it. `table1-gain-learning-rate` is a borderline
failure, with medians of 0.097 in DEP and 0.227 in CTL but p = 0.052, and 0.017
to 0.068 over five seeds. `fig4e-theta-nogo-not-go` fails, as theta power is
related to Go learning (rho -0.327, p = 0.027) and not significantly to NoGo
learning (0.224, p = 0.13), where the paper reports the reverse. The absence of
a correlation between FRN amplitude and anxiety is close to the threshold
(0.283, p = 0.057), and with runica, the authors' ICA algorithm, in place of
Picard it is significant (p = 0.042). With the BDI total in place of the
depression score, which decides nothing, rho with the Rew-P is -0.220 (p =
0.14) against -0.36. Round 1 listed ten problems, none affecting a conclusion,
among them a distance formula in the bad channel rule that was not FASTER's, a
testable comparison that had not been run and recordings with channels
interpolated before deposit; all were answered, and runica was run on the 46
DEP recordings as a check. Round 2 found that the EEG numbers in the text did
not come from the run it was given and that six conclusion sentences were
contradicted by the outputs. The likely cause is the processor, as the ICA
amplifies rounding differences; the numerical libraries are now held to AVX2
instructions and the text was rewritten from the new run. The author asked a
reader no questions. The notebook ran in 31 minutes at first and 58 minutes at
the end, and the copy reviewed in round 2 took about 74 minutes against a limit
of 80. Two bugs were fixed before the author's first final run, an ERP filter
that mixed samples across trials and an unstable channel interpolation, the
second of which cost a full pass of 47 minutes.

In every events.tsv the response keys are labelled the wrong way round (major):
keypad1 is called "Left response" and keypad2 "Right response", while with
keypad2 as left the choice of the better stimulus of A/B, C/D and E/F is called
correct in 79.8, 69.5 and 58.8% of trials, the task's 80, 70 and 60%, against
19.5, 29.2 and 38.5% with the files' labels. An analysis that trusts the labels
inverts every accuracy; the finding was rated critical and lowered to major in
round 2, because the authors' code and `Triggers.docx`, both in the dataset,
have the keys right. The BDI cognitive and affective subscales are not in the
dataset, which holds only the BDI total, and 19 claims cannot be tested for
this (major). The paper's other deposit, PRED+CT d006, is a shared folder with
no version or DOI; a plain request for it returned HTTP 401 and it was not
pursued. The other findings on the data are minor. The reinforcement learning
scripts that `STEP2_PROCESS.m` calls are missing, so the deposited code does
not run as it is. The HEOG channel is flat or nearly so in 15 recordings and
VEOG in 5, and HEOG is larger than VEOG in 95 of 122, which fits the README's
remark that the labels may be swapped, but the files do not say in which
recordings. The README says that some files had channels interpolated before
deposit without naming them, and 56 of 122 recordings have a rank below the 61
that 62 channels referenced to FCz can have. Every channels.tsv gives n/a as
type and units, every eeg.json counts the eye channels as miscellaneous, the
levels of sex are named "one" and "two" in participants.json, and the age of
sub-064 is missing. The code departs from the Methods in the ERP baseline (-300
to -200 ms against -200 to 0 ms), the cluster threshold (200 pixels against
500), the mastoid reference, taken before the ICA and not after it, and the
edges of the frequency regions. In the paper, the rho of -0.26 for anxiety with
Go minus NoGo reaction time has the sign of NoGo minus Go, which is what the
code computes. The paper does not say how the 10 starting points of each model
fit were drawn or how blink components were chosen, and the code reads a
hand-made list of components without the decomposition it refers to; five
outcomes change with the component rule. Four questions are put to the paper's
authors: which baseline the published ERP and coupling values use, whether the
mastoid reference was taken before or after the ICA, from what ranges the
starting points were drawn, and which components were removed in each recording
and whether the decomposition is available.

The author's points on the protocol: no blocking reason fits data that are
public but in an unversioned folder, and `data_missing` was used with the notes
explaining it; where the Methods and the code disagree and only the code
matches the paper, the rule is to follow the Methods, so the claim was recorded
as partially reproduced with the code's result as a variant; there is no
outcome for a claim of which only some tests can run, and these were blocked
with the testable parts reported; it does not say whether substitute measures
may be shown for blocked claims, and the BDI total was shown, marked as
deciding nothing; seeds are defined per claim though the model fits serve many
claims, and the seed of `model-comparison` was used throughout; it is unclear
when to set `assumed` if the criterion already names a reading, and it was set
where the result changes with the component rule or the criterion itself says
"assumption"; and "Do not download files" and "read only what a claim needs"
conflict with an ICA, which needs whole recordings, so they were read into
memory only.
