I wrote both files and committed nothing. `targets/dandisets.json` lists DANDI datasets only and has no entry for this EBRAINS dataset, so the notes don't say whether CatalystNeuro converted it. In the heading I used the first author's full surname, Oude Lohuis, as the claims file gives it; the README row says "Lohuis et al.". Some untracked dotfiles at the repository root (`.bashrc`, `.mcp.json`, `scripts` and others) were already there before I started, and I left them alone.

`docs/pilot-notes/lohuis-2022-01.md`:

# lohuis-2022, Oude Lohuis et al. 2022

Five claims reproduced on the dataset, four partially, one not reproduced and
15 blocked, seven as too large to run and eight for missing data. One outcome,
`fig7a-v1-inactivation-impairs-vision`, rests on an assumption: the procedure
of the authors' MATLAB script deposited in the dataset,
`PsychometricCurves_V1PPC_Inhibition.m`, which the paper does not describe. The
first verification round agreed with 23 of the 25 outcomes and gave
`fig5-tca-components` and `fig9b-history-predicts-choice` as not reproduced
where the record had partially reproduced; the author kept both as partial and
recorded the disagreement. The second round agreed with all 25, accepting
partial for both, and nothing was proposed after it, so there was no third
round. It pins v1.0, the only published version. The paper, Oude Lohuis,
Marchesi, Pennartz and Olcese, "Functional (ir)Relevance of Posterior Parietal
Cortex during Audiovisual Change Detection" (J Neurosci 42(26):5229-5245),
records PPC neurons in mice trained to report visual and auditory changes at two
lick spouts (MST) and in noncontingently exposed mice (NE), and reports that
training raises the fraction of neurons responding to visual changes, that PPC
encodes stimuli, reward and history in mixed form and that its population
activity decodes the change and the decision, while optogenetic PPC
inactivation leaves detection, reaction times, psychometric performance,
history effects and conflict choices unchanged and V1 inactivation impairs
visual detection. The claims were written from the version of record, which has
no supplement; its PDF could not be rendered, so values shown only in figure
panels were not read, and the paper links no code, so the deposited MATLAB code
was read for method details. Reaction times reproduce (334.6 and 437.8 ms) but
the lick errors at each spout do not (23.9% and 18.4% against 10.5% and 14.9%).
With 428 MST and 214 NE neurons against the paper's 453 and 218 (the session and
mouse counts match, and the cause of the shortfall was not found), the visual
increase holds under every reading and the NE visual fraction is outside
tolerance under every reading (6.5% against 5 +/- 0.5%); the Figure 1E
chi-square tests hold only at prior r = 1, where the auditory increase has p =
0.028 (0.16 at r = 0.707); and Figure 2 holds for five of its six chi-square
results, with laterality BF 0.37 to 0.55. In the tensor decomposition visual
components appear in only 25% to 33% of sessions under the claim's seed, and
the whole criterion is met only under some other seeds. V1 inactivation lowers
visual d' under every reading, and with response rates of 0 and 1 set to 1/50
and 49/50, as the deposited script does, the auditory factors range from 0.155
to 0.643 under both session selections, both fits and both priors; the maximal
change Cohen's d is below tolerance under every reading (0.882 to 1.041). In the
choice model, on 18016 trials (about 31% of the paper's 58652), sensory history
stays below BF 3 under every seed and reading and none of the five Cohen's d is
within tolerance, while the Figure 9C weight signs all hold. The encoding model
of Figure 3 is blocked at about 51 minutes per seed and 4.2 hours for five, and
the decoding of Figure 4 and Table 1 at about 21 hours; observed decoding
medians and the PPC silencing of the four deposited sessions are shown as
information. Round 1 found that the V1 session selection and fit differed from
the deposited script, that the choice model's convergence and elastic net were
unverified, that the 31% share was not stated beside the result, and that the
blocks of Table 1 and Figure 6 were broader than needed; in reply the script's
rate step and selection were added, which moved
`fig7a-v1-inactivation-impairs-vision` from partially reproduced to reproduced,
the notebook printed scikit-learn 1.10.0 and 0 convergence warnings in 20160
fits, and the partial results were added. Round 2 found sentences the outputs
did not support, among them finding counts of eleven claims and 31 sessions
that should be eight and 23, which were corrected. The author asked a reader no
questions. The author's session took about 2 h 20 min (16:45 to 19:02 UTC), and
the notebook ran in 432 s at first and 825 s at the end. One exploratory command
hung for an hour on numerical integration in the d' fit and was killed by its
timeout, after which the integration was replaced with a fixed grid, and the
scikit-learn solver was non-deterministic until its random state was fixed.

The dataset holds the trained mice's ChangeDetectionConflict sessions and not
the BehaviorConflict sessions that the deposited script reads (major): none of
the trained mice's psychometric sessions is in it, and of the PPC inactivation
experiments it holds 4 sessions with photostimulated trials (mice 2009, 2011,
2013), against 15 sessions in Figures 7 and 10 and 9 psychometric sessions in
Figure 8, with 40 PPC units against the 134 of Figure 6, so eight claims cannot
be tested. The t_unit field of 147 of 186 session tables says s while t_start
and t_stop hold microseconds (minor). Mice 2037, 2044 and 2045 (23 sessions, 16
with spikes) are in none of the cohorts the documentation lists, and five of
their sessions carry an Experiment value, ChangeDetectionConflict2, that it
does not describe (minor). The files do not state the sampling rate of the mean
waveforms, taken as 32 kHz. In the paper, the Figure 9B legend gives the trial
number model Cohen's d 0.67 with BF 41.92 and the sensory history model d 1.34
with BF 4.10, which look swapped, and the Results say choice was not influenced
by sensory history. The Statistics section does not give the prior scale of the
Bayesian t-tests, the Methods do not describe how d' is fitted for Figure 7A,
and the paper does not say which 19 V1 sessions enter Figure 7A, where the
dataset has 25 after the exclusions and the deposited script selects 28. One
question is put to the paper's authors: which prior scale was used, whether the
deposited script is the pipeline of Figure 7A, and which sessions it uses.

The author's points on the protocol: the claims file names shared readings
while only some criteria accept a match under one reading, and step 1.6 with an
assumption was applied to `fig7a-v1-inactivation-impairs-vision`; it does not
say whether the five-seed rule counts towards the time limit, and all five were
counted; it does not say whether holding 4 of the 15 sessions a claim needs is
a deviation or missing data, and those claims were blocked as `data_missing`;
it does not cover code deposited in the dataset when the paper links none,
which was treated as the paper's code; editing only conclusion text changes the
entry's hash and forces a full re-run, which is part of why Figure 3 was not
run; and `too_large` needs a timed estimate while preparation runs may not
supply a number in the record, so the timings were recorded as estimates only.

`summaries/lohuis-2022-01.md` (117 words):

In this data, the rise with training in posterior parietal (PPC) neurons responding to visual changes held up, and so did the loss of visual detection when V1 is silenced, the latter under the authors' deposited analysis script. The paper's central result, that silencing PPC leaves detection, reaction times and choices unchanged, could not be tested, as the dataset holds 4 of the 15 PPC inactivation sessions. The encoding and decoding analyses were too large to run. Choice depended on trial number and the current stimulus but not on sensory history, as the paper's own text also says, and visual tensor components appeared in too few sessions. Reaction times matched; lick errors at each spout did not.
