# lerousseau-2022, Pesnot Lerousseau et al. 2022

Eight claims reproduced on the dataset, 13 partially and 11 not reproduced, and
four blocked, three as `not_runnable` and one as `methods_underspecified`.
Twenty-nine outcomes rest on an assumption, mostly on the preprocessing and the
settings of the encoding model, which the paper leaves open. Both verification
rounds agreed with all 36 outcomes; round 1 gave `other` as the reason for the
three `not_runnable` blocks, which the author kept and round 2 accepted. No
change of outcome was proposed after the second, so there was no third round. It
pins version 1.0.1. The paper, Pesnot Lerousseau, Parise, Ernst and van
Wassenhove, "Multisensory correlation computations in the human brain identified
by a time-resolved encoding model" (Nature Communications,
doi:10.1038/s41467-022-29687-6), records MEG in 13 participants who judge the
causality or the temporal order of the same six audiovisual sequences, and
reports that the two outputs of a Multisensory Correlation Detector (MCD),
MCD_CORR and MCD_LAG, predict the two judgments, that evoked responses are
larger in causality blocks and follow MCD_CORR, and that the model's units
predict the MEG over time. The claims were written from the version of record,
the supplement and the peer review file, with Figures 2 to 4 read from their
legends. The behavioral and sensor-level claims could be tested; the three
source claims could not, as FreeSurfer cannot be installed from the Python
package index, though the MRIs are in the archive, and the absence of a source
for MCD_LAG has no named test. MCD_LAG predicts temporal order judgments as
published (beta 0.994, R2 0.763, against 1.02 and 0.81). MCD_CORR predicts
causality judgments, but no reading matches both values: Table 1's time
constants give beta 1.631 and R2 of 0.67 to 0.71, refitted ones beta 2.162 and
R2 of 0.93 to 0.98, against 1.80 and 0.92. The task clusters near 700 ms are on
both sides with the paper's polarity but much shorter, left 736 to 876 ms and
right 712 to 832 ms against 260 to 1250 and 540 to 1025 ms, and the response is
larger in causality blocks only on the left. Activity in them rises with
MCD_CORR in causality blocks by 1.86 fT per SD (p = 0.043) against 9.66, with no
significant interaction with task (p = 0.17). It predicts the causality reports
(p = 0.011) and not the order reports, the latter narrowly (p = 0.051 against
0.90). A late cluster is there on both sides but ends before the epoch does;
without the 1 Hz high-pass that the Methods state it would be a full
reproduction. In the encoding model MCD_A and MCD_V predict the MEG in
their own localizer and in both tasks, in 13 of 13 participants, with a rho
above the printed one, while MCD_CORR has no significant cluster in either task (smallest p = 0.40
and 0.16). MCD_LAG has one in causality blocks, where the paper has none, and
none in temporal order blocks (p = 0.11), where the paper has one; with time
zero at the trigger that last criterion is met in full. Other settings changed
alone give MCD_CORR small clusters, none on both sides with a rho near the
published one. The first full analysis trusted the dataset's EOG and ECG labels
and left blinks in the data, which was fixed before any outcome was settled; the
author calls the outcomes that changed with it fragile. Round 1 found that a
variant on unscaled signals, which seemed to give MCD_CORR clusters of 91 and 92
sensors, was a numerical artefact, that the finger analysis mixed the finger
with the stimulus, and that the settings of the encoding model were not stated
as assumptions. In reply the variant was corrected and then matched the base,
balanced cells and other checks were added, and blink removal was found doubtful
in four participants: without them the left cluster is not significant (p =
0.27) and activity does predict the order reports (p = 0.006). Round 2 found
sentences the outputs did not support, among them one on the time constants that
rested on searches that had not converged, and a wrong matching rule for
MCD_LAG; all were corrected. The author asked a reader no questions. The
notebook took 37 minutes at first and 54 at the end, close to the 60-minute
limit. One development run was killed, most likely for lack of memory, and the
first full run of round 1 hung while loading the data and timed out, which a
change in how worker processes start resolved.

Two of the six stimuli have exchanged names in the two places that name them
(critical): codes ending in 2 are DC and codes ending in 5 are AV in all 130
events files and the README, and the reverse in
`sourcedata/behavioral_data.txt`, so joining MEG and behavior by name mixes two
stimuli, while the numeric codes agree trial by trial. Run-05 of sub-Mp150285 is
a byte-identical copy of run-03, so using all runs counts 150 trials twice
(critical). In the 11 participants with EOG and ECG channels the labels do not
match the contents (major, lowered from critical in round 2): EOG063 carries the
heartbeat in 11 of 11, ECG064 is the clearest heartbeat in nobody, and EOG062 is
probably the eye channel, on weak evidence. The custom code that the paper says
is deposited in the dataset is not there (major). Sub-Jl150443 has two temporal
order blocks in place of three, and sub-Mm150194 has no behavior for its second
causality block; in all there are 19,274 MEG trials where the paper states
19,500 (major). The times of the sounds and flashes, and which code is which
sequence, are not in the dataset; they were taken from Supplementary Table 1 and
the photodiode channel (major). In `sourcedata/fig4.csv` the MCD_LAG scores
labeled as causality blocks are the same numbers as those labeled auditory only
and visual only, with a mean of -0.030 where the paper prints 0.01 (major). The
other findings on the data are minor. Sub-Ab140232 and sub-Mm150194 have no EOG
or ECG channels, and no MEG channel is marked as bad, though the README says
otherwise on both. `participants.tsv` lists the empty room recording as a
participant of 88 years, and without it there are 9 women and a mean age of
24.8, where the paper states 10 and 25.8. `sourcedata/fig3b.csv` gives slopes of
4.50 and 0.93 fT where the paper prints 9.66 and 2.37, and holds negative values
though the legend calls the activity a root mean square. In the paper, the fit
of MCD_A in causality blocks is 0.14 in the Results and 0.16 in the legend of
Figure 4, and the MCD_LAG cluster is on the left in one passage and on the right
in another. The questions put to the paper's authors are whether the 1 Hz
high-pass and a baseline were applied to the evoked responses; which sequence
each stimulus code was taken to be in the model fit and who is each row of Table
1, as Table 1 fits the judgments better with sequences 2 and 6 swapped (negative
log likelihood 5325 against 5797); what the lags, penalty, scaling, unit of test
and sensors of the encoding model were; how the activity of Figure 3B and 3C was
measured, which test relates the late cluster to reaction time and which sensors
and components were removed; what the observations of the finger analysis were
and how sequences spread unevenly over the fingers were handled; and by what
test the MCD_LAG fit was found to have no consistent source.

The author's points on the protocol: it says to check metadata against the data
but does not mention EOG and ECG channels, and a check was added that changed
results; it does not say what to do when a claim relies on a cluster that only
partly reproduced, and the attempt's own clusters were used and recorded as a
deviation; running every reading is not feasible in combination for the encoding
model, and one setting was varied at a time from a stated base; some criteria
accept a match under any reading while the protocol wants one adopted reading,
and the criterion was followed where explicit and the base used and marked
`assumed` elsewhere; five preprocessing seeds are required, but five runs of ICA
do not fit the time limit, and ICA used one seed and the tests five; it gives no
guidance for software outside PyPI such as FreeSurfer, and `not_runnable` was
used; it is unclear whether names that differ between two files are `critical`
when neither can be shown wrong, and they were rated so; and numbers from
outside the notebook cannot go in the record, so the effect of the first
cleaning is described there without values.
