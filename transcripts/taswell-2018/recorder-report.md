# taswell-2018, Taswell et al. 2018

Thirty claims reproduced on the dataset, 12 partially, 10 not reproduced and
one, `inverse-temperature-by-task-not-group`, blocked as
`methods_underspecified`. Twelve outcomes rest on an assumption, among them
that the learning correlation is taken on each animal's accuracy averaged over
sessions, that a model's performance is its fitted choice probability, and
that the pairwise comparisons use the six conditions of Figure 7. The first
verification round agreed with 51 of the 53 outcomes and gave
`fig3-null-vs-minus1-learning` as reproduced and `figs5-other-fits-unbiased` as
partially reproduced where the record had partially reproduced and not
reproduced; the author kept both, as the verifier, without a copy of the
protocol, had taken the best outcome among the open readings. The second round
agreed with all 53 and called the upper bound of 50 on the inverse temperature
arbitrary; the author repeated that test with eleven bounds and proposed to
block the claim, and a third round reviewed that one claim and agreed. It pins
version 0.261126.1721, the only published version. The paper, Taswell, Costa,
Murray and Averbeck, "Ventral striatum's role in learning from gains and
losses" (PNAS 115(52):E12398-E12406), has three monkeys with ventral striatum
(VS) lesions and four controls choose between images that add or remove tokens
in four tasks, and reports no group difference in the two deterministic tasks
1 and 2, an impairment of the VS group with stochastic outcomes (task 3) and
with a large loss (task 4), driven by choices between two gains, lower learning
rates for the gain cues in the VS group, and a model with one learning rate per
cue (CUE) that fits better than one with a rate per valence (VALENCE). The
claims were written from the version of record and its supplement; the paper
links no code. All 53 claims could be tested, the blocked one with an outcome
that turns on the bound: in the reading that decides it, it is reproduced for
bounds of 30 to 100, partially reproduced for 2 to 20 and not reproduced for
200 to 1000. The central result is not reproduced: with the animal as the unit
the group effect has p = 0.71 in task 3 and 0.50 in task 4, and it appears only
when sessions stand in for animals (p = 0.046 and 0.0008). The paper prints 70
and 31 denominator degrees of freedom for these tests, where seven and six
animals give 5 and 4, and no set of random terms tried gives its printed
values. The same error term leaves the group effects in the familiar blocks of
tasks 2 to 4 unconfirmed, so those claims are partial. The condition effects,
the absence of a group difference in tasks 1 and 2 and the overprediction of
the VALENCE model in the 2 vs. 1 condition reproduce.
`deficit-specific-to-gain-pairs` meets its criterion on weak support, as the
2 vs. 1 deficit is not significant after correction in either task and task 2
has one of the same size (0.062). No single level of the learning correlation
gives the paper's pattern for all six learning claims. The CUE model has the
lower BIC in 56.8% of sessions, against the paper's 57%, but the preference is
not significant (p = 0.38), with 45.9% in controls and 71.3% in the VS group.
The learning rates do not differ between groups (p = 0.48), but those of the
gain cues are a quarter to a half of the rates in Figure 6C and a parameter
ends at a bound in 123 of 528 sessions, so the failed learning-rate claims are
weak evidence against the paper. Round 1 found that the criterion misreads the
printed degrees of freedom of Group, that the bars of Figure 7A and 7B are not
the measure the legend describes, and that the scale of the learning rates was
not mentioned; in reply other error terms, both learning readings and other
fits were shown, and the author found and fixed a numerical error in the
pairwise comparisons that the report had not mentioned, with no verdict
changed. Round 2 found twelve sentences the outputs did not support, which were
corrected. Questions went to a reader in `questions/taswell-2018.yaml`, on the
error term of Group, the abort measure and the definition of an abort. The
author's attempt ran from 01:08 to about 03:03 UTC, and the notebook ran in
1,014 s at first and 1,099 s at the end. Three things failed along the way and
were fixed: the first model optimizer stopped at poor solutions in many
sessions, an early version of the session-based group test was wrong, and the
first attempt record was not valid YAML.

All seven findings about the data are minor. Novel and familiar blocks are not
labelled, and the image names are reused in every session; accuracy on the
first presentation of a pair, 0.83 to 0.94 for image sets 10 to 12 and 0.49 to
0.61 for sets 1 to 9, shows which are familiar. The recorded hold time is 315 to
420 ms in 40 sessions of the control Sparkles, all of this animal's sessions in
tasks 1 and 2, where the paper gives 500 ms, and leaving them out changes the
group pattern of three task 2 learning claims. In 50 of 528 sessions, most of
them Sparkles', the gaze trace leaves fixation only after the marker of image
acquisition on more than 5% of completed trials, and the cause could not be
established. Some image sets come twice in a session with nothing marking them
(47 novel blocks in 41 sessions of task 1, 6 blocks in task 2 and 15 in task
3). Most sessions hold fewer than the nine novel and three familiar blocks the
paper describes: all twelve are complete in 55 of 146 sessions of task 1, 18 of
133 of task 2, 18 of 146 of task 3 and 0 of 103 of task 4. Tokens are cashed out
after four to six completed trials, where the paper says four to seven, and the
sex and age of the animals are recorded as unknown. In the paper, the bars of
Figure 7A and 7B match each condition's share of a session's aborted trials,
while the legend describes the fraction of trials aborted; a share has a task
effect by construction, which may explain the printed F(3,23) = 4,653, and
`fig7-loss-loss-aborts-familiar-higher` changes outcome with the measure in one
reading. Nine questions are put to the paper's authors: which measure of aborts
entered the tests, how the denominators for Group arise, the level of the
learning correlation, the optimizer, bounds and starting points of the fits
with the fitted inverse temperatures, whether model performance was fitted or
simulated and arcsine transformed, how reaction time was defined and which
interactions with Monkey were random, which conditions entered the pairwise
comparisons, whether the 17.5% of zero-token choices in task 2 includes the
null cue (17.21% with it, 10.71% without), and whether the test under Figure S3
is against chance or a correlation with trial.

The author's points on the protocol: one rule calls a claim reproduced if any
reading matches and another asks for the outcome all readings give; all
readings must be run, so the author sees the results before adopting one; the
claims file says the printed degrees of freedom support reading (a), which does
not reproduce them exactly, least of all for Group; it does not say whether an
optimizer or a bound counts as a reading; it is unclear whether fetching a
whole file into memory counts as streaming; five seeds multiply the run time of
model fits, which took the notebook past the ten-minute target; no kind of
finding fits files that differ from the paper's description, and `other` was
used; dependence is covered for a blocked claim but not for one that was not
reproduced; `docs/design.md` describes a layout that differs from the actual
one; and the example record follows pilot-5 and lacks the current findings
fields, so the author departed from the instructions and read part of
`attempts/alvarez-estevez-2022-01.yaml` for the format.

---

The paper's central finding, that monkeys with ventral striatum lesions choose worse when outcomes are stochastic or a loss is large, did not reproduce in this data. With animals as the unit of analysis the group difference is not significant (p = 0.71 and 0.50), and the paper does not explain the error term of its test. The lower learning rates for gain cues after lesions did not reproduce either, but the paper omits its fitting settings. The absence of a lesion effect in the two deterministic tasks held up, as did learning to choose the smaller of two losses across all animals. The preference for a model with one learning rate per cue was not significant.
