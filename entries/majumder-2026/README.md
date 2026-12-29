# Majumder et al. (2026) from dandiset 001848

Tests the findings of [Majumder et al. (2026)](https://doi.org/10.1038/s41467-026-74869-1) on
[DANDI:001848](https://dandiarchive.org/dandiset/001848/0.260705.1606), silicon-probe recordings of the anterior
lateral motor cortex in mice that learn to delay a lick after a cue. The dandiset holds 46 mice: 10 control mice
on training days 0 to 3, 23 mice with CaMKII blocked in PTupper, PTlower or IT neurons, and 13 expert mice, of
which 5 are used here. The claims on behaviour without recording use the paper's Source Data file.

Of 65 claims, 29 are reproduced, 13 partially reproduced, 10 not reproduced and 13 blocked.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| Mice learn to delay their first lick over delay training; the lick time reaches 1.36 s (SEM 0.11) in six days (34 mice). | Reproduced |
| The delay in lick time is mainly explained by withholding of the tongue and jaw movement after the cue, with orofacial kinematics changing little. | Blocked, data missing |
| Blue light on ALM during delay training blocks learning in mice expressing paAIP2 in ALM; their median lick times are shorter than those of light-off mice on days 2 and 3. | Reproduced |
| In mice without paAIP2, blue light on ALM does not alter learning. | Reproduced |
| The same paAIP2 manipulation in M1 does not block learning. | Reproduced |
| Restricting the blue light to 1 s after each reward still blocks learning in mice expressing paAIP2 in ALM. | Reproduced |
| paAIP2 manipulations do not change the coefficient of variation of lick time, in ALM as a whole or in any cell type. | Reproduced |
| The standard deviation of lick time grows linearly with its mean, with similar slopes for control and ALM paAIP2 mice during learning (0.49 and 0.53). | Partially reproduced |
| ALM paAIP2 manipulation does not interfere with cue association. | Reproduced |
| In expert mice, ALM paAIP2 manipulation does not change lick time. | Partially reproduced |
| paAIP2 manipulation in expert mice does not change ongoing ALM spike rates or cue responses. | Blocked, data missing |
| Knocking out CaMKII-alpha in adult ALM leaves cue association intact and prevents mice from delaying their lick. | Reproduced |
| paAIP2 manipulation of PT neurons in ALM, and of the PTupper or PTlower subtype alone, blocks delay learning. | Reproduced |
| paAIP2 manipulation of IT (layer 2/3 or 5) or CT neurons does not block learning. | Reproduced |
| About 2,700 PT, 5,464 IT and 4,601 CT neurons per animal express paAIP2. | Blocked, data missing |
| Glutamate uncaging enlarges spines of both PT and IT neurons persistently, and blue light on paAIP2 blocks this structural LTP in both. | Blocked, other |
| CRISPR/Cas9 knockout of CaMKII-alpha in PTupper neurons blocks delay learning, with no effect on cue association; knockout in IT neurons does not affect learning. | Reproduced |
| Light inactivation of Cofilin in PTupper neurons blocks learning, against both no light and light on unconjugated SuperNova. | Reproduced |
| Inactivating Cofilin in IT or CT neurons does not affect learning. | Reproduced |
| Knocking out CaMKII-alpha in PT neurons across the neocortex prevents mice from increasing the delay. | Reproduced |
| Knocking out CaMKII-alpha in most IT neurons across the neocortex does not prevent learning. | Reproduced |
| paAIP2 with blue light does not change the excitability of PTupper neurons, their spine density or their spine volume. | Blocked, data missing |
| ALM recordings hold 8,251 putative pyramidal neurons from 30 control mice in training, 1,623 from 5 expert mice, and 826, 986 and 741 from mice with paAIP2 in PTupper (6 mice), PTlower (7) and IT (10) neurons. | Partially reproduced |
| The proportion of task-modulated neurons stays similar across learning stages, between about two thirds and three quarters of pyramidal neurons (Supplementary Table 3). | Reproduced |
| During delay training, later licks follow weaker cue responses, and cue responses are weakest in trials without a lick. | Partially reproduced |
| On days 1 and 2, delaying the lick by one second goes with an average fall of 11.4 spikes/s (SEM 1.7) in the cue response. | Not reproduced |
| The slope of cue response against lick time moves toward zero with training, differing from days 1-2 by days 5-6 and in experts. | Not reproduced |
| The predicted cue response at zero lick time (Y-intercept) falls over training. | Partially reproduced |
| The maximum possible lick time, where the regression line meets the no-lick cue response, grows from days 1-2 to days 5-6. | Blocked, data missing |
| Spike rate at lick onset does not depend on lick time in training and its intercept does not change across days. | Reproduced |
| In expert mice cue responses are weaker than during delay training and hardly depend on lick time. | Partially reproduced |
| In experts, activity between cue and lick is similar across lick times once time is scaled, except for licks before 0.3 s; earlier in training scaling does not align it. | Not reproduced |
| The proportion of neurons whose cue response encodes lick time is at chance on day 0, rises in delay training and returns toward chance in experts. | Reproduced |
| The proportion of neurons encoding trial number stays stable across learning stages. | Not reproduced |
| The baseline level of the cue response (bias, beta0) decays across training. | Not reproduced |
| The spread of the lick-time coefficient across cells (median absolute deviation) shrinks over training. | Partially reproduced |
| Shuffling the trial order of cue responses gives smaller regression coefficients than the data. | Reproduced |
| The magnitude of the trial-number coefficient is smaller in expert mice than at the start of training. | Reproduced |
| The shrinking of the lick-time coefficient over training persists when tongue, jaw and nose motion energy are added as regressors. | Blocked, data missing |
| The across-trial coefficient of variation of cue responses does not change significantly across training stages. | Not reproduced |
| Baseline and pre-lick activity show no change in level over training and no lick-time encoding above chance, though both include cells that encode trial number. | Partially reproduced |
| ALM population activity is highly correlated across time points after the cue, between trials with different lick times. | Reproduced |
| Along the predictive mode activity jumps after the cue by an amount that is larger for earlier licks, then builds to a common level before the lick; in no-lick trials the response is weaker and decays. | Reproduced |
| Along the invariant mode the cue response varies little with lick time, and activity attenuates and stays sustained, without ramping to the lick. | Partially reproduced |
| The two modes together account for over half of population activity (55.1%). | Not reproduced |
| Spontaneous licks without a cue reach the lick state without the strong early activity along either mode that cued licks show. | Reproduced |
| In the plane of the two modes, the state 0.2 s after the cue turns away from the lick state and shrinks in amplitude as lick time gets later. | Not reproduced |
| A two-dimensional model with a baseline and a lick attractor reproduces the ALM pattern; smaller cue inputs, turned away from the lick state, give later licks, and too weak an input gives none. | Reproduced |
| In the model, turning the cue input away from the lick state lengthens the maximum possible lick time. | Reproduced |
| Opto-tagging finds 149 putative PTupper neurons among 2,988 cells of 12 mice and 108 putative PTlower neurons among 2,460 cells of 8 mice. | Blocked, data missing |
| A larger proportion of both PTupper and PTlower neurons than of untagged neurons is task-modulated. | Blocked, data missing |
| PTupper neurons show a transient cue response and then attenuated, sustained activity until the lick, while PTlower neurons ramp up from cue to lick. | Blocked, data missing |
| A higher proportion of PTlower neurons than of PTupper or untagged neurons encodes lick time in the cue response. | Blocked, data missing |
| The predictive mode explains almost none of PTupper activity and the invariant mode almost none of PTlower activity. | Blocked, data missing |
| PTlower neurons need fewer principal components than untagged neurons to explain 80% of the variance. | Blocked, data missing |
| In the recorded mice too, paAIP2 in PTupper or PTlower neurons blocks learning by day 3, and in IT neurons it does not. | Reproduced |
| On day 3 of paAIP2 manipulation the proportions of task-modulated, lick-time encoding and trial-encoding neurons, and the size and CV of the cue response, do not differ between conditions. | Partially reproduced |
| Blocking plasticity in PTlower neurons keeps the lick-time coefficient large on day 3; its distribution differs from control, and the paper names this condition only. | Reproduced |
| The trial-number coefficient is similar across manipulation conditions on day 3. | Reproduced |
| Activity along the predictive mode is preserved under paAIP2 manipulation of PTupper, PTlower or IT neurons. | Reproduced |
| Activity along the invariant mode is reduced when plasticity is blocked in PTupper neurons, not in PTlower or IT neurons. | Partially reproduced |
| With plasticity blocked in PTupper neurons, the angle of the cue response in the two-mode plane does not change with lick time, unlike in controls. | Not reproduced |
| With plasticity blocked in PTlower or IT neurons, the angle of the cue response still increases with lick time. | Partially reproduced |
| Blocking plasticity in IT neurons lowers the variance explained by the first principal component of ALM activity and raises its dimensionality, against control and both PT conditions. | Not reproduced |
| Putative GABAergic (fast-spiking) neurons show activity similar to pyramidal neurons, with cue responses that weaken for later licks. | Partially reproduced |

Checks made on the data: counts by group and day, the trial flags against the lick times, the spike clock against the
cue (cue and no-cue trials), the cell class label against the spike width, duplicated sessions and units, late licks
against the span of the recorded spikes, and the mice and training days against the paper's Source Data.

The attempt record, with the reasons, the assumptions and the differences from the paper's method, is
[`attempts/majumder-2026-01.yaml`](../../attempts/majumder-2026-01.yaml).

- `reproduce_majumder_2026.ipynb`: the analysis. It takes about nine minutes on 4 CPUs, and prints its run time at the end.
- `alm.py`: loading the files, cue responses, regressions, population modes, the bootstrap and the two-attractor
  model. Other notebooks on this dandiset can import it.
