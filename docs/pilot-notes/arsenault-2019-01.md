# arsenault-2019, Arsenault et al. 2019

Eight claims reproduced, one partially and eleven blocked, ten for missing data
and one, `fig1-all-sessions`, as `metadata_insufficient`. Three outcomes rest on
an assumption: `supptable1-prediction-error-sign`, that trials pair across the
time windows by their row order in the file, `suppfig4a-sensitivity-index-all-rounds`,
that the index is taken bin by bin, and `fig4g-c-criterion-interaction`, on the
random-effects structure. The first verification round agreed with all 20
outcomes, the second round agreed with all 20, and nothing was proposed after
it, so there was no third round. It pins version v1. The paper, Arsenault and
Vanduffel, "Ventral midbrain stimulation induces perceptual learning and
cortical plasticity in primates" (Nature Communications 10:3591), pairs
microstimulation of the ventral tegmental area (VTA) with task-irrelevant
visual stimuli in two macaques and reports VTA multi-unit responses that scale
with reward probability, increased fMRI activity and classification for the
paired stimulus (Experiments 1 and 3), and better motion discrimination in the
paired visual field (Experiment 2). The claims were written from the version
of record and its Supplementary Information; the paper links no code, and no
page image was read, as no PDF renderer was available. The dataset holds six
files, three of them CSV tables of MUA and behavior, so the MUA and behavior
claims could be tested and the fMRI and color task claims could not. The
Kruskal-Wallis tests of Fig. 1 give the paper's chi-square 5.141 and 1211.41
exactly, all ten pairs differ, and the response means equal Supplementary
Table 1 to four decimals. The detection response is significant over all
23,538 trials, but z is 22.74 against each trial's -100 to 0 ms mean and 36.83
against 1, where the paper gives 17.79; the -1000 to 0 ms baseline of each
trial is not in the dataset, so `fig1-detection-response` is partial. The
d-prime mixed model gives F = 5.511 on 698.0 df, p = 0.01917, the paper's
values. The c-criterion model reproduces the paper's F, df and AIC for both
the slopes and the intercepts models only with one grouping factor for each
coherence level of each round of each monkey; under the claims file's readings,
separate terms for monkey, round and coherence, the slopes models give singular
fits with F = 2.68 to 4.41, p = 0.10 to 0.39, and none below 0.05. That reading
was adopted because it matches the printed numbers, and whether the criterion
should list it is asked of a reader in `questions/arsenault-2019.yaml`.
`exp2-parathreshold-dprime-level` is blocked, as the d-prime table holds one
coherence; the part that can be computed is in range (3.43 for M1 and 3.42 for
M2). Its dependents, `fig4f-dprime-interaction` and
`suppfig4a-sensitivity-index-all-rounds`, were tested all the same. The models
were fitted with a Python implementation of lme4's REML criterion and
lmerTest's Satterthwaite df, as R is not available, and Kenward-Roger df were
not computed. Round 1 found that the c-criterion reproduction rests on a
structure outside the claims file's readings, that the nested and crossed
slope fits were unreliable, that the d-prime coherence was never checked, that
the notebook did not argue which sensitivity index reading the paper used, and
that it did not read the data descriptor; in reply the slopes models were
refitted from four starts with BOBYQA, a cross-check of the d-prime against
the c-criterion table was added and became a new finding, the bin-by-bin
reading was adopted from the Supplementary Fig. 4 legend, and the descriptor's
text was printed. Round 2 found sentences on the c-criterion df and fit ranges
that the outputs did not support, carried over from an earlier run; the last
digits of the slope fits differ between machines (47.39 df in the run the
round-2 verifier read, 47.42 in the re-run), and the text now says so. It also
suggested flagging `supptable1-prediction-error-sign` as assumed, which the
author did. The author's run
took about 55 minutes (05:11 to 06:05 UTC), and the notebook ran in 309 s with
peak memory 0.27 GB; the first fit of the nested slopes model took 15.6
minutes, and changing the optimizer brought it to about 3 minutes. Limiting
linear-algebra threads to one after round 1 made runs repeat on one machine
and cut the entry run from 810 s to 90 s.

The dataset holds only part of the paper's data (major): the per-trial MUA
window means behind Fig. 1b and Supplementary Table 1 and the per-bin d-prime
and c-criterion behind Fig. 4f, g and Supplementary Fig. 4, with no fMRI data
for Experiments 1 and 3, none of the color task data and not the PSTH of Fig.
1a; the paper places Supplementary Tables 2 and 3 in its Source Data file, and
the data descriptor says the fMRI data are not openly accessible. Eleven of
the twenty claims cannot be tested on it. The d-prime table cannot be matched
to the c-criterion table at any coherence (major): a bin with d' = 7.438 must
have c = 0 and one with d' = 3.719 must have |c| = 1.8595, but at 12% for M1, 9
of 12 cells have more d' bins of 3.719 than c bins of the implied value, at 6%
for M2, 4 of 12 cells do so for 7.438, and the empty bins do not line up, so
the table is not at the coherences the paper names or was not computed from
the same bins. The MUA table has no trial, session or electrode column, and
neither the README nor the data descriptor says how its rows are ordered
(major); the per-session test cannot be run, and the windows are paired by row
order, which the data are consistent with (same-row correlation 0.48 against
0.41 one row apart). The d-prime table has no coherence column, and the two
tables name the round column `rd` and `round`. The d-prime table keeps 18 empty
M1 bins as blanks, while the c-criterion table leaves out 104 M2 bins (3496 of
3600 rows) with no marker. The README describes a file
`fig_1_tbl_s1_exp_1_mua.csv` that is not in the dataset, and the data
descriptor misnames the d-prime file. Three questions are put to the paper's
authors: the random-effects formula of the mixed models, whether hit and
false-alarm rates of 0 or 1 were set to 0.0001 and 0.9999 (103 of 702 d' bins
are 7.438) and applied before the models, and which baseline and software gave
the detection response z of 17.79.

The author's points on the protocol: it blocks the dependents of a blocked
claim, though `fig4f-dprime-interaction` and
`suppfig4a-sensitivity-index-all-rounds` need only the table the paper
analysed, and they were tested; it has no outcome for a claim whose testable
part holds and whose other part cannot be tested, and blocked was used with the
measured values in the notes; where the claims file's readings and the best
supported reading give different outcomes, the latter was adopted as an
assumption with every reading shown; it does not cover a journal Source Data
file outside the registry's archives, which was not used; and lme4 cannot be
installed in the locked environment, so its REML criterion and lmerTest's
Satterthwaite df were implemented in the helper.
