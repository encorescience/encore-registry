# Oude Lohuis, Marchesi, Pennartz & Olcese (2022) from EBRAINS 10.25493/Q8R8-24V

Tests the findings of [Oude Lohuis et al. (2022)](https://doi.org/10.1523/jneurosci.2150-21.2022) that can be
tested on the EBRAINS dataset [Audio-visual change detection task in mice](https://doi.org/10.25493/Q8R8-24V),
version v1.0. The dataset holds sessions of the trained (MST), noncontingently exposed (NE) and visual-only
cohorts, with trial tables and, for about half of them, spike times and pupil video summaries. It does not hold
the psychometric sessions of trained mice or most of the PPC inactivation sessions.

| Claim | Outcome |
|---|---|
| Median reaction times of 324 ms (auditory) and 407 ms (visual) | Reproduced |
| Lick errors of 10.5% (visual spout) and 14.9% (auditory spout) | Not reproduced |
| More PPC neurons respond in trained than in naive mice (Figure 1E) | Partially reproduced |
| Chi-square tests of Figure 1E | Reproduced |
| Larger modulation in trained mice (Figure 1F) | Reproduced |
| No laterality of the rise (Figure 2) | Partially reproduced |
| Tensor components for auditory, visual and hit trials (Figure 5) | Partially reproduced, seed-sensitive |
| V1 inactivation impairs vision, not audition (Figure 7A) | Reproduced, resting on an assumption |
| Trial history predicts choice (Figure 9B) | Partially reproduced |
| Signs of the choice model weights (Figure 9C) | Reproduced |
| Encoding model (Figure 3, four claims) | Blocked: too large |
| Population decoding (Figure 4, Table 1, three claims) | Blocked: too large |
| Psychometric curves, PPC silencing and its behavioural effects (Figures 1A, 6, 7A PPC, 7D, 7F, 8, 9D-H, 10) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/lohuis-2022-01.yaml`](../../attempts/lohuis-2022-01.yaml).

Checks made of the data against its description: session, mouse and cohort counts against the documentation;
unit quality metrics and the paper's neuron counts (428 MST and 214 NE neurons from 22 and 10 sessions of 11 and
3 mice, against 453 and 218 from 32 sessions of 14 mice, with the presence criterion counted over the trials or
over the whole session); trial types and levels of change; photostimulation
onset by area; the V1 light duration against the response; light power per session; the time unit of the session tables; and the clock of spikes and trial events (in 21 of 22 MST
sessions the population responds to the true change times more than to shifted ones; the exception is a
session with one PPC unit, where the clock could not be established this way).

- `reproduce_lohuis_2022.ipynb`: the analysis. It takes about eleven minutes, most of it streaming the session,
  trial and spike files, the tensor and choice model fits, and the observed decoding accuracies shown for the
  blocked Table 1 claim.
- `lohuis.py`: listing and streaming the files, the session, trial and unit tables, the paper's exclusions and
  unit criteria, JZS Bayes factors (two- and one-sided) and the two-alternative signal detection model of the
  authors' deposited code. Other notebooks on this dataset can import it.
