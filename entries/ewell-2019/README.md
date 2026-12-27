# Ewell et al. (2019) from DRYAD:c89124p

Tests the findings of [Ewell et al. (2019)](https://doi.org/10.7554/eLife.42148) on their
[Dryad dataset](https://doi.org/10.5061/dryad.c89124p) (version id 23836). It holds 500 ms of LFP around each
high-frequency oscillation the authors detected, with its features, class and running speed, and the rate maps and event
responses of 212 neurons. It has no continuous LFP, positions or spike waveforms. The events and most map measures are
the authors' own values, so a match shows that the deposited values support the paper's statistics.

Of 38 claims, 21 are reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked.

| Claims | Outcome |
|---|---|
| Event amplitudes vary more in epileptic rats (Figure 1D) | Reproduced, by the legend's rank-sum test (p = 0.037; the t-test gives 0.065) |
| No false detections in stratum radiatum (Figure 1 supplement 2B) | Reproduced, on an assumed threshold (no detection in 10 of 12 sessions, at most 3% of events in the others) |
| Simulated artifacts are not detected (Figure 1 supplement 2C, 2D) | Reproduced; the paper's FFT check rejects them, except a biphasic artifact of one sample per phase |
| One cluster of events in control rats, two in epileptic rats (Figure 2A, 2B) | Reproduced, on an assumed smoothing |
| Ripple-like events overlap control ripples (Figure 2C, 2E) | Partially reproduced (envelope median 279.4 μV, bound 279.2) |
| Values of pHFOs, both ROC analyses, both types in each rat (Figure 2, four claims) | Reproduced |
| pHFOs at all running speeds; speed unchanged around them (Figure 3A, 3D) | Reproduced |
| Ripple-like events at the same speed as control ripples (Figure 3A) | Not reproduced on the deposited events (0.3 against 0.8 cm/s, p = 0.0006); the 54 missing events could explain it. 189 of the 239 events are from one rat, and in the other three the difference is reversed |
| Shares of neurons modulated by each event type (Figures 4C to 4E, 5D) | Reproduced |
| Fewer active neurons in epileptic rats (Figure 6C) | Reproduced |
| Lower spatial information in active neurons (Figure 6D) | Partially reproduced, on an assumed choice of map |
| Place coding by type of modulation (Figure 6E to 6G, four claims) | Reproduced |
| Spatial information with and without pHFOs (Figure 7D, two claims) | Reproduced |
| Foraging speed, rates by state, theta, coherence, phase, cluster quality, exploration, pHFO locations, spike removal (14 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Problems found in the files: one rest period of session 6 is a copy of the other; some LFP layers are copies of another
layer (sessions 1, 4, 14 and 16); many radiatum traces of sessions 14 and 15 are clipped; the events of a CA3 session that the paper's counts include are not deposited; the fields
described as significance flags hold p-values; and the speeds at control ripples have a lower quartile of 0.36 cm/s where
the paper prints 0.6.

Checks made: counts of events, neurons and maps against the paper and between the files; stored peak frequency, inclusion,
modulation p-values, peak rates and within-session correlations against the stored traces, rates and maps; the detection
threshold of each period, recovered from its events; identical traces between periods and between layers.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ewell-2019-01.yaml`](../../attempts/ewell-2019-01.yaml).

- `reproduce_ewell_2019.ipynb`: the analysis. It takes about a minute and a half.
- `phfo.py`: loading the events and neurons, the authors' band-pass filter and detection, k-means classes, the modulation
  test, and the Kruskal-Wallis test with Tukey-Kramer comparisons.
