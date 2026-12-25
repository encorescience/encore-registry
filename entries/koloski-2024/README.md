# Koloski, Hulyalkar, Barnes, Mishra & Ramanathan (2024) from dandiset 000952

Tests the findings of [Koloski et al. (2024)](https://doi.org/10.3758/s13415-024-01208-6) on
[DANDI:000952](https://dandiarchive.org/dandiset/000952/0.240731.1609), which holds the behavior and the local field potentials of
12 rats in a temporal discounting task. The stimulation experiment of Figure 6 is not in it.

| Claim | Outcome |
|---|---|
| The event codes follow the paper's code (registry check) | Reproduced |
| The LFP columns can be named by the channel numbers in the code (registry check) | Partially reproduced |
| Large choices fall with delay | Reproduced |
| 86.53% large choices at 0.5 s, 21.99% at 20 s | Reproduced |
| Rats differ | Reproduced |
| No delay by rat interaction | Reproduced |
| A session with beta above baseline for both rewards, higher for the large | Reproduced |
| lOFC power higher overall for large rewards at 0.5 s | Reproduced (assumption) |
| Power differs between bands, no interaction with reward size | Reproduced |
| Beta the only band that differs, by 5.19 | Partially reproduced |
| Gamma rises for both rewards alike | Partially reproduced (assumption) |
| Beta depends on delay, and delay by reward size | Reproduced (assumption) |
| Large-reward beta falls with delay in lOFC | Reproduced |
| Small-reward beta does not | Reproduced |
| Large above small at short delays, below at long ones | Partially reproduced (assumption) |
| No difference between electrodes | Partially reproduced |
| The crossover at all 12 electrodes | Reproduced |
| Beta wPLI positive at 0.5 s and weaker at 20 s | Reproduced |
| Stronger wPLI goes with more large choices, never fewer | Not reproduced |
| 25 of 66 pairs significant | Not reproduced |
| Accumbens, lOFC and amygdala are the hubs | Not reproduced |
| The exponential model has the lowest AIC | Not reproduced (assumption) |
| Parameters recovered, k better than beta | Not reproduced (assumption) |
| Simulated choices do not differ from the actual ones | Reproduced (assumption) |
| Modeled value crosses that of the small reward near 5 s | Reproduced |
| A larger discount rate makes value fall faster | Reproduced |
| Beta and value fall together for large rewards only | Reproduced |
| lOFC beta rises with value, slope 0.11 | Reproduced |
| A positive relationship in every rat | Partially reproduced (assumption) |
| Significant at every electrode but ALM | Partially reproduced |
| Value predicts beta better than delay | Partially reproduced |
| 20 Hz stimulation raises large choices | Blocked: data missing |
| Its effect depends on the day | Blocked: data missing |
| It does not change the number of trials | Blocked: data missing |
| Recovery is like baseline | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on a choice between readings the paper leaves open. The notebook shows every reading. The comparison
of discounting models turns on a bound the paper does not state: with the discount rate of the linear model held at or below 1/20, so that
its value stays at or above 0, the paper's order is found. The mean AICs over rats are then within 10% of the paper's for the sessions with LFP, and not for all sessions.

The paper's power measure grows with the number of trials averaged, and large-reward trials become rare as their delay grows. With equal numbers of
trials for the two rewards, the beta difference at 0.5 s is gone and the slope of beta on value is about a third as large. The outcomes follow the
paper's method; the notebook's section "Numbers of trials" shows what is left.

The files name neither the event codes nor the LFP channels, so both come from the paper's published code. In some recordings samples of the
LFP are missing without a mark, so the events point at the wrong samples. The analysis places rewards by a clock check of its own and
shows the results on the files' clock, and in the recordings whose clock a second measure confirms, as variants. The attempt record, with the reasons, the differences from the paper's method and the
problems found in the data, is [`attempts/koloski-2024-01.yaml`](../../attempts/koloski-2024-01.yaml).

Checks made on the data: counts per rat, session and delay; the meaning of the event codes against the timing of rewards; one delay per
session; the clock of every LFP recording, with the activity after port entries on both clocks (it confirms the clock in 95 of the 142 recordings used); frozen and flat signal; recordings deposited twice (identical event times, none found).

- `reproduce_koloski_2024.ipynb`: the analysis. It takes about twelve minutes, most of it streaming the LFP.
- `ddlfp.py`: loading, trials, the clock check, power and connectivity. Other notebooks on this dandiset can import it.
- `ddstats.py`: the mixed model, the ANOVA, and the discounting models.
