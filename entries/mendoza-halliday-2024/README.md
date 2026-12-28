# Mendoza-Halliday et al. (2024) from Dryad 547d7wmfr

Tests the findings of [Mendoza-Halliday et al. (2024)](https://doi.org/10.1016/j.neuron.2023.12.007) on
[DRYAD:547d7wmfr](https://doi.org/10.5061/dryad.547d7wmfr), version id 275629. The deposit has one mean firing
rate per trial for 18,074 neurons in MT, MST, LIP and LPFC of two monkeys, in each of nine task periods. It has no spike
times, rates over time or behaviour, so Figure 3 and the time courses cannot be tested.

Of 56 claims, 21 are reproduced, 7 partially reproduced, 8 not reproduced and 20 blocked. The contrasts between
areas in control trials (Figure 2) are reproduced. The effects of the laser mostly are not: in the file, LPFC-p
rates are higher in laser trials, where the paper reports suppression. The three decoding claims of Figure S4 meet their
criteria, but so do shuffled data, because neurons are chosen on the trials that are decoded.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| Laser stimulation in the test or the delay period lowers the firing rates of LPFC-p neurons during the stimulated period only, without extending into neighboring periods (`fig1gh-lpfc-suppression-specific`) | Not reproduced |
| Optogenetic stimulation significantly changes the firing rate of about one third of LPFC-p neurons, lowering it in 93.5% of these and raising it in 6.5% (`fig1i-one-third-modulated`) | Partially reproduced |
| The percentage of LPFC-p neurons modulated by the laser is similar across recording depths, and somewhat lower at deeper locations (`fig1i-depth`) | Blocked. Metadata insufficient |
| Putative excitatory (broad-spiking) and putative inhibitory (narrow-spiking) LPFC-p neurons show the same mean latency of optogenetic modulation, 19 ms (`latency-broad-narrow`) | Blocked. Data missing |
| Sensory discriminability of motion direction in the cue period, as the percentage of significant neurons and as the mean auROC, is highest in MT and decreases downstream (`fig2bc-sensory-decreases`) | Reproduced |
| WM discriminability in the delay, as the percentage of significant neurons and as the mean auROC, is very low in MT and increases progressively downstream (`fig2bc-wm-increases`) | Reproduced |
| Attentional discriminability in the test period, as the percentage of significant neurons and as the mean auROC, also increases downstream (`fig2bc-attention-increases`) | Reproduced |
| MT neurons show robust attentional discriminability but only rare and weak WM discriminability (`fig2bc-mt-attention-not-wm`) | Reproduced |
| WM coding and feature attentional effects are both much stronger in LIP than in LPFC-p (`disc-lip-stronger-than-lpfc`) | Reproduced |
| The progressions of sensory, WM and attentional discriminability across areas are similar in the two monkeys (`figs2-both-monkeys`) | Partially reproduced |
| Most neurons with a WM or attention signal carry only one of them. "WM & attention" neurons are significantly fewer than "WM-only" and than "attention-only" neurons in every area except LIP (`fig2f-both-is-minority`) | Reproduced |
| The proportion of "WM & attention" neurons differs significantly across areas and is by far the highest in LIP (`fig2f-lip-highest-overlap`) | Reproduced |
| In most "WM & attention" neurons the preferred motion direction is the same in the delay and test periods (`figs3-same-preference`) | Reproduced |
| In "WM-only" populations of LPFC-p, MST and LIP, decoding of the direction in WM is high while decoding of the attended direction is near chance (`figs4a-wm-only-decoding`) | Reproduced |
| In "attention-only" populations of LPFC-p, MST and LIP, decoding of the attended direction is high while decoding of the direction in WM is near chance (`figs4b-attention-only-decoding`) | Reproduced |
| In the combined population of the three classes, decoding of the direction in WM and of the attended direction are both high (`figs4c-combined-decoding`) | Reproduced |
| In LPFC-p, WM and attentional discriminability are not significantly correlated across neurons (`fig2g-lpfc-no-correlation`) | Reproduced |
| In MT and MST, WM and attentional discriminability are significantly but weakly correlated across neurons (r = 0.095 and 0.16) (`fig2g-mt-mst-weak-correlation`) | Reproduced |
| In LIP, WM and attentional discriminability are significantly correlated across neurons, much more than in the other areas (r = 0.40) (`fig2g-lip-strong-correlation`) | Reproduced |
| Bilateral LPFC-p inactivation in the test period lowers the percentage of correct trials in both monkeys, in 100% of sessions for Sh and 93% for St (`fig3a-test-opto-performance`) | Blocked. Data missing |
| Test period inactivation raises the mean reaction time in both monkeys (`fig3b-test-opto-reaction-time`) | Blocked. Data missing |
| In monkey St, which often responded to distractor changes (mean 8% of trials across sessions, maximum 28%), test period inactivation did not reduce distractor responses, which rose slightly and not significantly (`fig3d-distractor-responses`) | Blocked. Data missing |
| Test period inactivation does not change the percentage of early responses in either monkey (`fig3cd-early-errors-unchanged`) | Blocked. Data missing |
| The loss of correct trials with test period inactivation is matched by a comparable increase in no-response errors in both monkeys (`fig3cd-no-response-increase`) | Blocked. Data missing |
| With unilateral inactivation in monkey St, performance is lower when the target change is in the hemifield contralateral to the inactivated hemisphere than when it is ipsilateral (`fig3a-unilateral-contralateral`) | Blocked. Data missing |
| Performance with unilateral inactivation, ipsilateral or contralateral, lies between control and bilateral inactivation (`fig3a-unilateral-intermediate`) | Blocked. Data missing |
| With unilateral inactivation in monkey St, mean reaction times lie between control and bilateral inactivation, and are not significantly higher for contralateral than for ipsilateral targets (`fig3b-unilateral-reaction-time`) | Blocked. Data missing |
| Inactivation in the delay period does not lower the percentage of correct trials in either monkey (`fig3e-delay-opto-performance`) | Blocked. Data missing |
| Inactivation in the delay period does not raise the mean reaction time in either monkey (`fig3f-delay-opto-reaction-time`) | Blocked. Data missing |
| Test period stimulation strongly lowers the test period firing rates of LPFC-p neurons (`fig4i-lpfc-rate-decrease`) | Not reproduced |
| Test period stimulation of LPFC-p also lowers the test period firing rates of neurons in MT, MST and LIP (`fig4i-remote-rate-decrease`) | Not reproduced |
| The firing rate decrease caused by LPFC-p inactivation is weaker in LIP than in MT and MST (`fig4i-lip-weaker-decrease`) | Not reproduced |
| Among neurons with optogenetically modulated rates, test period inactivation lowers attentional discriminability in LPFC-p and in MST (`fig5fh-attention-reduced-lpfc-mst`) | Blocked. Data missing |
| Among neurons with optogenetically modulated rates, test period inactivation does not significantly lower attentional discriminability in MT or in LIP (`fig5gi-attention-unchanged-mt-lip`) | Blocked. Data missing |
| The attention auROC modulation index is shifted toward negative values in LPFC-p and MST, so that discriminability fell in the majority of their neurons (`figs6ac-attention-index-negative`) | Blocked. Data missing |
| In LPFC-p and MST, mean attentional discriminability across neurons with a significant attentional effect is lower in test-opto than in control trials (`fig5j-mean-attention-lower-lpfc-mst`) | Partially reproduced |
| In LPFC-p and MST, a lower percentage of neurons shows significant attentional modulation in test-opto than in control trials (`fig5k-fewer-attention-neurons-lpfc-mst`) | Not reproduced |
| In MT and LIP, test period inactivation does not significantly lower the mean attentional discriminability of neurons with significant attentional effects, nor their percentage (`fig5jk-attention-unchanged-mt-lip`) | Reproduced |
| In LPFC-p, MST and LIP, test period inactivation lowers mean attentional discriminability among "attention-only" neurons (`fig5l-attention-only-reduced`) | Partially reproduced |
| In LPFC-p, MST and LIP, test period inactivation does not significantly lower mean attentional discriminability among "WM & attention" neurons (`fig5l-wm-attention-unchanged`) | Reproduced |
| Delay period stimulation lowers delay period firing rates in LPFC-p and also in MT, MST and LIP (`fig4j-delay-opto-rate-decrease`) | Not reproduced |
| The rate decreases caused by delay period stimulation are absent in the rest of the delay after the laser is off (`figs5i-no-persistence`) | Reproduced |
| Delay period stimulation does not change test period firing rates in LPFC-p, MST or LIP (`fig4k-test-rates-unchanged`) | Reproduced |
| In MT, delay period stimulation causes a significant but very small (1.5%) reduction of test period firing rates (`fig4k-mt-small-decrease`) | Partially reproduced |
| Among MST neurons with optogenetically modulated rates, delay period inactivation lowers WM discriminability (`fig6f-mst-wm-reduced`) | Blocked. Data missing |
| The loss of WM discriminability in MST is temporary and is gone soon after the laser is turned off (`fig6f-mst-effect-temporary`) | Blocked. Data missing |
| In MST, mean WM discriminability across neurons with significant WM coding is lower in delay-opto than in control trials, also when neurons without rate modulation are included (`fig6h-mst-mean-wm-lower`) | Not reproduced |
| In MST, a lower percentage of neurons shows significant WM discriminability in delay-opto than in control trials (`fig6i-mst-fewer-wm-neurons`) | Reproduced |
| In LPFC-p and LIP, delay period inactivation lowers firing rates but does not significantly lower WM discriminability (`fig6eg-wm-unchanged-lpfc-lip`) | Blocked. Data missing |
| The WM auROC modulation index is shifted toward negative values in MST, but not in LPFC-p or LIP (`figs6eg-wm-index`) | Blocked. Data missing |
| Population decoding of the direction in WM from LPFC-p and from LIP is not lowered by delay period inactivation (`figs6j-wm-decoding-unchanged`) | Blocked. Data missing |
| In MST, delay period inactivation lowers mean WM discriminability among "WM-only" neurons but not among "WM & attention" neurons (`fig6j-mst-wm-only-reduced`) | Not reproduced |
| In LPFC-p and LIP, delay period inactivation does not change WM discriminability in "WM-only" or in "WM & attention" neurons (`fig6j-lpfc-lip-no-effect`) | Partially reproduced |
| Delay period inactivation does not significantly lower the strength of attentional effects in any area (`fig6k-delay-opto-attention-strength`) | Partially reproduced |
| Delay period inactivation does not significantly lower the percentage of neurons with significant attentional effects in any area (`fig6l-delay-opto-attention-percentage`) | Reproduced |
| In LPFC-p, the dissociation (test period inactivation lowers attentional modulation, delay period inactivation affects neither WM coding nor attentional modulation) also holds among neurons with a cue response and among neurons with delay activity (`figs6hi-lpfc-response-subsets`) | Reproduced |

Checks made on the data: the paper's sample sizes against the file (most are reproduced to within one
neuron, without the exclusions the Methods state; in delay-opto trials the printed attention numbers need neurons without trials at 45
degrees to be counted, and the printed WM numbers are those of the control trials), direction and laser effects before either could act (a common clock), pooled against
single-direction conditions, the laser effect, sessions and directions per monkey and per session, and units with the same rates.

The attempt record, with the reasons, the assumptions and the questions for the paper's authors, is
[`attempts/mendoza-halliday-2024-01.yaml`](../../attempts/mendoza-halliday-2024-01.yaml).

- `reproduce_mendoza_halliday_2024.ipynb`: the analysis. It takes about eight minutes and 5 GB of memory.
- `wmatt.py`: loading the file, the auROC, ANOVA, decoding and the comparisons, with the readings of each. Other
  notebooks on this dataset can import it.
