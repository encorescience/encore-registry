A. Outcomes per claim (28 claims in the claims file; the notebook tests 8 and marks 20 blocked)

| Claim | My outcome | Reason |
|---|---|---|
| subject-groups | blocked (data_missing) | The archive holds 39 subjects, which the project page describes as "equally divided into the three PROP taster status classes" and as the recordings "used in" a later classifier study. It is a balanced subset, not the paper's 43 recruited and classified subjects. The counts in cell 17 (12 NT, 13 MT, 12 ST, 2 labelled `T`) describe that subset and cannot test 13/15/15 or the 2-of-45 exclusion. |
| genotype-counts | blocked (data_missing) | Headers hold only Gender and Prop Taster Category (cell 5). The archive listing has 39 .hea, 39 .dat and RECORDS; there is no info.txt and no genotype file. |
| fig1-bitterness-by-genotype | blocked (data_missing) | No ratings and no genotypes in the archive. |
| fig1-pav-homo-het-no-difference | blocked (data_missing) | As above. |
| table1-genotype-by-taster | blocked (data_missing) | No genotypes. |
| table1-frequencies | blocked (data_missing) | No genotypes. |
| table1-pairwise-only-nontasters | blocked (data_missing) | No genotypes. |
| fig2-papillae-by-taster | blocked (data_missing) | No papilla densities. |
| fig2-papillae-by-genotype | blocked (data_missing) | No papilla densities or genotypes. |
| fig2-papillae-pav-no-difference | blocked (data_missing) | As above. |
| fig3-negative-monophasic | reproduced | Cell 19: under every O2/O3 reading all 39 records fall by more than 5 mV. Mean amplitude rises from 2.5 to 15 s (e.g. 47.1 to 79.5 mV, O2b O3a) and the rate falls under every O4 reading. The cell 13 figure shows monophasic negative waveforms. |
| fig3-amplitude-range | not_reproduced | Cell 21: the smallest amplitude is 9.0 to 19.6 mV and always in an MT record (d13), never 5.8 mV in an NT; the smallest NT value is at least 17.1 mV. The largest amplitude matches (138.2 mV in ST d33, O2a O3b), but the criterion needs both ends. Four of the paper's subjects are not deposited, so the 5.8 mV subject may simply be absent. |
| fig3c-representative-derivatives | not_reproduced | Cell 23: no ST subject reaches 130 ± 13 mV/s under either O2 reading (ST maximum 111.0 under O2a, 107.5 under O2b). The MT and NT hits under O2b say little, because those groups' ranges (10 to 79 and 3 to 68 mV/s) cover the targets anyway. |
| fig3e-controls | blocked (data_missing) | Records run from about 6 s before PROP to about 20 s after. The paper's controls are 15 s each and at least 15 s before PROP, so they fall outside every record. |
| fig4a-amplitude-vs-papillae | blocked (data_missing) | No papilla densities. |
| fig4b-amplitude-vs-bitterness | blocked (data_missing) | No ratings. |
| fig4c-derivative-vs-papillae | blocked (data_missing) | No papilla densities. |
| fig4d-derivative-vs-bitterness | blocked (data_missing) | No ratings. |
| fig5a-amplitude-by-taster | reproduced | Cell 25, O2b with O3a or O3b: F = 11.61 and 11.84 (tolerance 11.55 to 14.12), p ≤ 0.0001, NT < MT < ST, Newman-Keuls p 0.012 to 0.016 and 0.024 to 0.028. The F margin is thin: other readings give 8.6 to 11.3, and assigning the two `T` records as d8 NT, d9 ST gives 8.13 (cell 26). n = 37, not 43. |
| fig5a-amplitude-by-genotype | blocked (data_missing) | No genotypes. |
| fig5b-derivative-by-taster | not_reproduced | Cell 28: F = 1.39 and 2.21 against 7.63, p = 0.26 and 0.13, Duncan NT vs ST p = 0.15 and 0.056. Cell 29: the onset-rule variants give F 1.99 to 2.66, all p > 0.05. |
| fig5b-derivative-by-genotype | blocked (data_missing) | No genotypes. |
| fig6a-amplitude-time-taster-parallel | not_reproduced | Cell 33: the group by time interaction is significant under all four readings and both corrections (GG p 0.008 to 0.011, HF p 0.007 to 0.009). The paper reports p = 0.161. The group means are ordered NT < MT < ST at every time. |
| fig6a-amplitude-time-genotype | blocked (data_missing) | No genotypes. |
| fig6b-rate-time-taster | partially_reproduced | Cell 36: the interaction is significant in 30 of 30 readings, and the post hoc pattern (ST and MT fall to 10 s, NT only to 5 s, ST > NT at 2.5 s) holds in 16 of 30. F is 3.93 to 6.22 against 7.48 ± 0.75, so the F tolerance fails in every reading. |
| fig6b-rate-time-genotype | blocked (data_missing) | No genotypes. |
| rate-2p5s-twice | partially_reproduced | The notebook marks it blocked, but cell 37 already prints the ST/NT ratio of mean rate at 2.5 s: 2.04 (O2b, every O4 reading) and 2.08 to 2.09 (O2a), within 2.0 ± 0.2. The PAV/PAV to AVI/AVI half is blocked by missing genotypes. |
| no-two-pav-advantage-early | blocked (data_missing) | No genotypes. |

No claim involves a chance level.

B. Problems

1. [affects a conclusion] Cells 16 to 17 (subject-groups). The claim is treated as testable by counts, but the archive is a deliberately class-balanced 39-subject subset. A mismatch with 13/15/15 reflects how the subset was chosen, not an error in the paper. It should be blocked (data_missing).
2. [affects a conclusion] Cell 0 table (rate-2p5s-twice). The claim is marked blocked although its taster half is computed in cell 37 and falls within tolerance. It should be tested in part and reported, with only the genotype half blocked.
3. [does not affect a conclusion] Cell 14 says the onsets are "consistent with application at about 6 s followed by a short latency". In fact 38 of 39 detected onsets come before 6 s (cell 13; only d33 is later, at 6.19 s; median 5.38 s). Under reading O2a, time zero and the fit start therefore fall about 0.6 s into the descent. O2a results, such as fig5a F = 11.29 and fig5b, should be weighed as a biased reading. O2b is also run, so no outcome changes.
4. [does not affect a conclusion] `etg.rates`, reading b. The rate at 2.5 s uses amplitude 0 at time zero instead of the amplitude at time zero. Under O3a with O2a or O2c, the amplitude at 6 s is not zero, because the fall has already begun. Fixing this would move those fig6b F values (6.15) toward the O3b values (3.97), further from tolerance.
5. [does not affect a conclusion] `etg.posthoc` and `etg.rm_posthoc`. Newman-Keuls p values are computed per pair without the step-down stopping rule. None of the decisive comparisons in fig5a depends on this: the NT vs ST range is significant.
6. [does not affect a conclusion] `etg.oneway`. The docstring says Levene's test is median-centred, but `levene_p` uses `center="mean"`. Every Levene p is above 0.05 (0.057 to 0.48), so Duncan's test is never chosen.
7. [does not affect a conclusion] The `T` records (d8, d9). The project page's 13 per class, together with the header counts, implies one is NT and one is ST. That variant is run for the one-way ANOVAs (cells 26, 28) but not for fig3-amplitude-range or the repeated measures ANOVAs (cells 33, 36). The repeated measures results have p around 0.01 and are unlikely to flip.
8. [does not affect a conclusion] `fit_exp2`. The maximum derivative sits at the fit start in 38 of 39 records (cell 15), so it is the fit's initial slope and depends on where the fit begins. The notebook varies the fit start (O2a/O2b, cell 29) and fig5b stays far from the paper. On synthetic signals the fit recovers known two-exponential parameters, beats a fine grid search, and its maximum derivative tracks the filtered signal's peak descent rate. `detect_onset` recovers a known onset to within 0.03 s.
9. [does not affect a conclusion] Checked and correct: `rm_anova` matches pingouin `mixed_anova` (F, GG epsilon, GG p), and the post hoc p for a three-mean range matches Tukey HSD. There is no training/test split, so leakage does not apply. Units are mV and mV/s, as in the paper.

C. What I could not check

- Whether any of the 39 two-exponential fits are degenerate (for example b ≈ d with large opposite-sign coefficients). Per-subject fit parameters, and a model-free peak descent rate of the filtered signal next to `max_deriv`, would show whether the fit causes the fig5b and fig3c failures.
- Whether fig6a, fig6b and fig3-amplitude-range change with d8 and d9 assigned as NT and ST. The `t_variants` table run on the repeated measures ANOVAs and the amplitude extremes would settle it.
- rate-2p5s-twice under O3b and O2c. The cell 37 ratio is printed only for O2b O3a and O2a O3a.
- How large the fig6b post hoc pattern's dependence on the `span` assumption is beyond the two readings shown. Nothing in the paper says how STATISTICA was configured, so this cannot be resolved from the paper.
- Which 4 of the paper's 43 subjects are missing from the archive. Neither the archive nor the paper says, so I cannot tell whether the 5.8 mV non-taster or the representative Figure 3 super-taster was left out.
