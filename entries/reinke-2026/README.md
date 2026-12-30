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

| Claim | Outcome | With scores of 60 and -60 mixed (first run) | On the authors' amplitudes |
|---|---|---|---|
| task-compliance | blocked, data missing | | |
| fig1-typical-most-common | reproduced | same | reproduced |
| fig1-no-group-difference | reproduced | reproduced | reproduced |
| fig1-emotional-faces-female-residuals | not reproduced | not reproduced | reproduced |
| fig1-faces-mixed-male-residual | reproduced | reproduced | reproduced |
| fig1-words-no-residual | reproduced | not reproduced | reproduced |
| fig1-words-typical-two-groups | partially reproduced | partially reproduced | reproduced |
| fig1-no-other-group-above-chance | reproduced | reproduced | reproduced |
| disc-atypical-majority-groups | partially reproduced | partially reproduced | reproduced |
| fig2-tfs-most-common | reproduced | same | reproduced |
| fig2-pattern-distribution | partially reproduced | same | reproduced |
| fig2-crowding-common | reproduced | same | reproduced |
| fig2-rtfs-not-rarest | reproduced | same | reproduced |
| fig2-two-reversals-not-rarer | reproduced | same | reproduced |
| disc-language-faces-same-hemisphere | reproduced | same | reproduced |
| disc-faces-emotional-faces-same-hemisphere | partially reproduced | same | reproduced |
| disc-emotional-faces-left | reproduced | same | reproduced |
| fig3-two-handedness-no-difference | reproduced | same | reproduced |
| fig3-tfs-share-two-handedness | reproduced | same | reproduced |
| table1-left-no-pattern-difference | reproduced | same | reproduced |
| table1-right-rtfs-rarer | reproduced | same | reproduced |
| fig4-three-handedness-no-difference | reproduced | reproduced | reproduced |
| fig4-tfs-share-three-handedness | partially reproduced | partially reproduced | reproduced |
| fig4-rtfs-least-common | reproduced | partially reproduced | reproduced |
| table2-left-no-pattern-difference | reproduced | reproduced | reproduced |
| table2-right-rtfs-rarer | reproduced | reproduced | reproduced |
| table2-mixed-tfs-over-rtfs | partially reproduced | partially reproduced | reproduced |
| disc-right-handers-model-order | partially reproduced | partially reproduced | reproduced |
| fig5-sex-no-difference | reproduced | same | reproduced |
| fig5-shares-by-sex | reproduced | same | reproduced |
| table3-females-pattern-difference | reproduced | same | reproduced |
| table3-males-pattern-difference | reproduced | same | reproduced |
| fig6-males-handedness-no-difference | reproduced | reproduced | reproduced |
| fig6-females-handedness-difference | not reproduced | not reproduced | reproduced |
| fig6-mixed-females-tfs | partially reproduced | partially reproduced | reproduced |
| fig6-males-tfs-by-handedness | reproduced | reproduced | reproduced |
| fig6-males-2rfs-most-common | reproduced | partially reproduced | reproduced |
| table4-right-males-tfs-over-rtfs | not reproduced | partially reproduced | reproduced |
| table4-mixed-females-tfs-over-rtfs | reproduced | reproduced | reproduced |
| table4-other-groups-no-pattern-difference | reproduced | reproduced | reproduced |
| fig7-males-2rfs-left-crowding | partially reproduced | partially reproduced | reproduced |
| fig7-females-2rfs-left-crowding | partially reproduced | partially reproduced | reproduced |
| fig7-language-reversal-most-common-1rfs | reproduced | reproduced | reproduced |
| fig7-males-eight-patterns-no-difference | reproduced | reproduced | reproduced |
| fig7-females-eight-patterns-difference | not reproduced | not reproduced | reproduced |
| fig7-females-eight-patterns-residuals | partially reproduced | partially reproduced | reproduced |
| supa-p1-right-handers-right | reproduced | partially reproduced | reproduced |
| supa-p1-mixed-females-emotional-faces | not reproduced | not reproduced | reproduced |
| supa-p1-pattern-distribution | partially reproduced | same | reproduced |
| supa-p1-handedness-no-difference | reproduced | reproduced | reproduced |
| supa-p1-males-all-right | partially reproduced | not reproduced | reproduced |
| supb-p2p-words-no-lateralization | reproduced | reproduced | reproduced |
| supb-p2p-pattern-distribution | partially reproduced | same | reproduced |
| supb-mean-faces-reversal | reproduced | reproduced | reproduced |
| supb-mean-mixed-males-unchanged | reproduced | reproduced | reproduced |
| supb-mean-pattern-distribution | partially reproduced | same | reproduced |
| supb-tfs-reduced-by-group | partially reproduced | partially reproduced | reproduced |
| link-osf-participants | reproduced | | |

**Checks made on the data.** Numbers of stimuli, targets and expressions per recording, stimulus timing, sampling rates and
channels, units and filters, sex and hand against the authors' table, the evoked responses (which show that events and
recordings share a clock), and the amplitudes per electrode against the authors' own (r 0.96 to 0.99).

**Files.** `segregation.py` reads and preprocesses the recordings, classes the participants and holds the tests.
`criteria.py` holds the criterion of each claim. The notebook runs in about 30 minutes on 4 CPUs.
