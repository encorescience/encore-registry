# Romo, Brody, Hernandez & Lemus (1999) from CRCNS pfc-4

Tests the findings of [Romo et al. (1999)](https://doi.org/10.1038/20939) on
[CRCNS pfc-4](https://doi.org/10.6080/K0V40S4D): spike trains from the prefrontal cortex of two monkeys, RR014 and
RR015, that compared two vibrations separated by a 3-s delay. RR014 is probably the paper's fourth monkey; whether RR015 is one of
its four is not known.

| Claim | Outcome |
|---|---|
| Performance per pair with set B, 82 to 95% | Reproduced (RR014 within 2.5 points for all 12 pairs with trials pooled, 3.2 with the mean over sessions) |
| Performance per pair with set A, 91 to 97% | Partially reproduced (six runs of RR014) |
| Base frequency predicts the motor act in set A, not in set B (two claims) | Reproduced |
| Chance rate of the marking procedure, 0.04 | Not reproduced (0.146 to 0.398 under the main reading, 0.071 to 0.413 over all readings) |
| Example neurons of both signs with a soft sigmoid | Reproduced |
| Both signs in each timing group | Reproduced |
| Signal falls after the start of the delay and rises to its end | Partially reproduced |
| Firing depends on elapsed time | Reproduced |
| Set B: monotonic fraction, sign, timing, shape, base and not motor act (five claims) | Blocked: methods underspecified |
| Set A neurons, and their likeness to set B (five claims) | Blocked: dataset missing |
| Early-like neurons in S2 | Blocked: dataset missing |
| 6-s delays; pilot sites outside the inferior convexity; S1 | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The marking procedure of the paper's Methods, under every reading the claims file names, marks more shuffled neurons as
monotonic than the paper reports, from 0.071 (RR014, t test on residuals) to 0.413 (RR015) against 0.04. The paper's marked fraction for set B, and the four claims that depend on it, are therefore blocked, with the numbers shown. By their
own criteria alone, with the claim's seed, "base and not motor act" would be reproduced and "timing" not reproduced, under every reading.
The verifier would record the first of these as reproduced; it stays blocked by the protocol's rule on dependent claims. Synthetic
untuned units with the same trials and rates are marked about as often as shuffled neurons, so the excess comes from the
procedure at these trial counts.

Checks made: MD5 of the streamed archive against the published one; units of the times; delay and stimulus lengths; counts of runs, trials and electrodes; order of the spike times;
trains deposited twice (none); the pulses of auxiliary cell 9 against the frequencies and onsets; dependence of the neurons'
counts on the base frequency before and during the stimulus; a rate change at the base onset in each run (208 of 219; the 11
others are listed in the notebook).

- `reproduce_romo_1999.ipynb`: the analysis, about seven minutes.
- `pwm.py`: loading, spike densities, the marking procedure and its readings.

The attempt record is [`attempts/romo-1999-01.yaml`](../../attempts/romo-1999-01.yaml).
