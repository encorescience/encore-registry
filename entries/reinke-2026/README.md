# Reinke et al. (2026) from OpenNeuro ds007172

Tests the findings of [Reinke et al. (2026)](https://doi.org/10.3389/fpsyg.2026.1879495) on early hemispheric
segregation from the raw EEG of [OPENNEURO:ds007172](https://openneuro.org/datasets/ds007172/versions/1.0.0)
(98 of 100 participants, words, faces and emotional faces tasks). The handedness scores come from the authors' project
[osf.io/g74vq](https://osf.io/g74vq).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Of 56 tested findings, 35 are reproduced, 16 partially and 5 not. All 56 are reproduced from the authors' own
amplitudes. The paper does not say in which handedness group a score of exactly 60 or -60 belongs. The groups here have
its printed sizes (40 right, 31 mixed, 27 left). The first run of this attempt counted those scores as mixed, which gave
31, 19 and 6, and a reader's answer (`questions/reinke-2026.yaml`) changed the rule.

| Claim | Outcome | Readings with this outcome (of 16) | Seeds with this outcome (of 5) | Without sub-084 | With scores of 60 and -60 mixed (first run) | On the authors' amplitudes |
|---|---|---|---|---|---|---|
| task-compliance | blocked, data missing | |  | | | |
| fig1-typical-most-common | reproduced | 16 | 5 | same | same | reproduced |
| fig1-no-group-difference | reproduced | 16 | 5 | same | reproduced | reproduced |
| fig1-emotional-faces-female-residuals | not reproduced | 14 | 1 | same | not reproduced | reproduced |
| fig1-faces-mixed-male-residual | reproduced | 8 | 3 | same | reproduced | reproduced |
| fig1-words-no-residual | reproduced | 4 | 5 | not reproduced | not reproduced | reproduced |
| fig1-words-typical-two-groups | partially reproduced | 16 | 3 | same | partially reproduced | reproduced |
| fig1-no-other-group-above-chance | reproduced | 16 | 5 | same | reproduced | reproduced |
| disc-atypical-majority-groups | partially reproduced | 14 | 5 | same | partially reproduced | reproduced |
| fig2-tfs-most-common | reproduced | 10 | 5 | same | same | reproduced |
| fig2-pattern-distribution | partially reproduced | 11 | 4 | same | same | reproduced |
| fig2-crowding-common | reproduced | 16 | 5 | same | same | reproduced |
| fig2-rtfs-not-rarest | reproduced | 14 | 5 | same | same | reproduced |
| fig2-two-reversals-not-rarer | reproduced | 9 | 5 | same | same | reproduced |
| disc-language-faces-same-hemisphere | reproduced | 12 | 5 | same | same | reproduced |
| disc-faces-emotional-faces-same-hemisphere | partially reproduced | 12 | 3 | same | same | reproduced |
| disc-emotional-faces-left | reproduced | 16 | 5 | same | same | reproduced |
| fig3-two-handedness-no-difference | reproduced | 15 | 4 | same | same | reproduced |
| fig3-tfs-share-two-handedness | reproduced | 10 | 5 | same | same | reproduced |
| table1-left-no-pattern-difference | reproduced | 5 | 5 | same | same | reproduced |
| table1-right-rtfs-rarer | reproduced | 13 | 5 | same | same | reproduced |
| fig4-three-handedness-no-difference | reproduced | 16 | 5 | same | reproduced | reproduced |
| fig4-tfs-share-three-handedness | partially reproduced | 14 | 4 | same | partially reproduced | reproduced |
| fig4-rtfs-least-common | reproduced | 7 | 4 | same | partially reproduced | reproduced |
| table2-left-no-pattern-difference | reproduced | 14 | 5 | same | reproduced | reproduced |
| table2-right-rtfs-rarer | reproduced | 7 | 2 | same | reproduced | reproduced |
| table2-mixed-tfs-over-rtfs | partially reproduced | 12 | 1 | same | partially reproduced | reproduced |
| disc-right-handers-model-order | partially reproduced | 12 | 5 | same | partially reproduced | reproduced |
| fig5-sex-no-difference | reproduced | 16 | 5 | same | same | reproduced |
| fig5-shares-by-sex | reproduced | 4 | 2 | same | same | reproduced |
| table3-females-pattern-difference | reproduced | 16 | 3 | same | same | reproduced |
| table3-males-pattern-difference | reproduced | 4 | 1 | same | same | reproduced |
| fig6-males-handedness-no-difference | reproduced | 15 | 5 | same | reproduced | reproduced |
| fig6-females-handedness-difference | not reproduced | 16 | 5 | same | not reproduced | reproduced |
| fig6-mixed-females-tfs | partially reproduced | 10 | 3 | same | partially reproduced | reproduced |
| fig6-males-tfs-by-handedness | reproduced | 16 | 5 | same | reproduced | reproduced |
| fig6-males-2rfs-most-common | reproduced | 6 | 5 | same | partially reproduced | reproduced |
| table4-right-males-tfs-over-rtfs | not reproduced | 6 | 1 | partially reproduced | partially reproduced | reproduced |
| table4-mixed-females-tfs-over-rtfs | reproduced | 15 | 4 | same | reproduced | reproduced |
| table4-other-groups-no-pattern-difference | reproduced | 13 | 5 | same | reproduced | reproduced |
| fig7-males-2rfs-left-crowding | partially reproduced | 15 | 5 | same | partially reproduced | reproduced |
| fig7-females-2rfs-left-crowding | partially reproduced | 16 | 2 | same | partially reproduced | reproduced |
| fig7-language-reversal-most-common-1rfs | reproduced | 9 | 2 | same | reproduced | reproduced |
| fig7-males-eight-patterns-no-difference | reproduced | 15 | 5 | same | reproduced | reproduced |
| fig7-females-eight-patterns-difference | not reproduced | 9 | 5 | same | not reproduced | reproduced |
| fig7-females-eight-patterns-residuals | partially reproduced | 16 | 4 | same | partially reproduced | reproduced |
| supa-p1-right-handers-right | reproduced | 4 | 4 | same | partially reproduced | reproduced |
| supa-p1-mixed-females-emotional-faces | not reproduced | 14 | 5 | same | not reproduced | reproduced |
| supa-p1-pattern-distribution | partially reproduced | 16 | 4 | same | same | reproduced |
| supa-p1-handedness-no-difference | reproduced | 16 | 5 | same | reproduced | reproduced |
| supa-p1-males-all-right | partially reproduced | 16 | 5 | same | not reproduced | reproduced |
| supb-p2p-words-no-lateralization | reproduced | 8 | 4 | same | reproduced | reproduced |
| supb-p2p-pattern-distribution | partially reproduced | 12 | 5 | same | same | reproduced |
| supb-mean-faces-reversal | reproduced | 7 | 5 | partially reproduced | reproduced | reproduced |
| supb-mean-mixed-males-unchanged | reproduced | 3 | 5 | same | reproduced | reproduced |
| supb-mean-pattern-distribution | partially reproduced | 16 | 3 | same | same | reproduced |
| supb-tfs-reduced-by-group | partially reproduced | 16 | 4 | same | partially reproduced | reproduced |
| link-osf-participants | reproduced | | 2 | | | |

**How firm the outcomes are.** Many are not. The five seeds disagree for 24 of 56 claims and the 16 readings
for 38. The seeds of the preprocessing are the cause in all of them, and in table3-females-pattern-difference the seed of the
simulated p matters too. For 8 claims three or four of the five seeds give another outcome, so these are undetermined at this
precision, neither firm successes nor firm failures: fig1-emotional-faces-female-residuals,
table2-right-rtfs-rarer, table2-mixed-tfs-over-rtfs, fig5-shares-by-sex, table3-males-pattern-difference,
table4-right-males-tfs-over-rtfs, fig7-females-2rfs-left-crowding and fig7-language-reversal-most-common-1rfs.
They are counted in the totals above under the outcome of the first seed, so the totals should be read with this paragraph.
For 11 claims fewer than half of the readings give the outcome, which so rests on the assumed main reading:
fig1-words-no-residual, table1-left-no-pattern-difference, fig4-rtfs-least-common, table2-right-rtfs-rarer,
fig5-shares-by-sex, table3-males-pattern-difference, fig6-males-2rfs-most-common,
table4-right-males-tfs-over-rtfs, supa-p1-right-handers-right, supb-mean-faces-reversal and
supb-mean-mixed-males-unchanged. Without sub-084 three outcomes change: fig1-words-no-residual (not
reproduced), table4-right-males-tfs-over-rtfs (partially reproduced) and supb-mean-faces-reversal (partially
reproduced). The added link claim is undetermined too, with three of five seeds below its limit of 95%. 11
claims have the same outcome under all readings and seeds. 9 of them are reproduced (fig1-typical-most-common,
fig1-no-group-difference, fig1-no-other-group-above-chance, fig2-crowding-common, disc-emotional-faces-left,
fig4-three-handedness-no-difference, fig5-sex-no-difference, fig6-males-tfs-by-handedness and
supa-p1-handedness-no-difference), 1 partially (supa-p1-males-all-right) and 1 not
(fig6-females-handedness-difference).

The five claims that are not reproduced are no evidence against the paper's analysis, which gives its results
on the authors' own amplitudes. They show that a classification without a threshold is sensitive to the
preprocessing.

**Checks made on the data.** Numbers of stimuli, targets and expressions per recording, stimulus timing, sampling rates and
channels, units and filters, sex and hand against the authors' table, the evoked responses (which show that events and
recordings share a clock), and the amplitudes per electrode against the authors' own (r 0.96 to 0.99),
the power above 40 Hz in all 294 analysed recordings, the codes of all events before any filter, and the valid epochs of the excluded participant sub-099.

**Files.** `segregation.py` reads and preprocesses the recordings, classes the participants and holds the tests.
`criteria.py` holds the criterion of each claim. The notebook runs in 30 to 80 minutes on 4 CPUs, depending on the
processor.
