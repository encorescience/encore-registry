# Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021) from ds003516

Tests the findings of [Holtze et al. (2021)](https://doi.org/10.3389/fnins.2021.643705) on
[OpenNeuro ds003516](https://openneuro.org/datasets/ds003516/versions/1.1.3), version 1.1.3: the EEG
of 21 listeners who attended to one of two narratives while their own first name occurred in the
other.

| Claim | Outcome |
|---|---|
| 88.66% of content questions answered correctly | Blocked: data missing |
| All but one participant noticed their name | Reproduced |
| The name elicits a P3, larger than the response to control words | Reproduced |
| No P3 to the control words | Reproduced |
| The P3 is posterior, at 760 ms | Reproduced |
| Detected names and P3 amplitude, rho = 0.37, not significant | Reproduced on rho; significant here (p = 0.035) |
| Attended and ignored tracking above control (two claims) | Reproduced |
| Attended tracking above ignored | Reproduced |
| Attended peak at 156 ms, bilateral temporal | Reproduced |
| Ignored peak at 50 ms, fronto-central | Reproduced, on an assumption |
| No temporal profile for the control envelope | Reproduced |
| Ignored and attended tracking increase after the name (two claims) | Reproduced |
| The two increases do not differ | Reproduced |
| Most participants show an increase | Reproduced |
| P3 amplitude and the changes in tracking, three correlations | Reproduced |
| Fewer names detected at lower intelligibility | Reproduced |
| P3 larger and earlier at higher intelligibility (two claims) | Reproduced |
| No effect of condition on the changes in tracking (two claims) | Reproduced |
| Tracking increases in both conditions | Reproduced, on an assumption |

The tracking claims are tested on the deposited envelopes, as the paper's analysis was. These are not
low-passed at 15 Hz as the Methods describe. With envelopes that are, tracking still exceeds the
control and still rises after the name, but six outcomes would change (see the notebook's summary).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/holtze-2021-01.yaml`](../../attempts/holtze-2021-01.yaml).

Checks made on the files, which passed: participants, ages and exclusions against the paper; five
blocks and 20 names per condition in each included recording; condition orders; name events against
the deposited name times (no difference in 840 names); the number of rejected ICA components; the
montage; no recording deposited twice; the control order pairs no segment with itself; EEG, events
and envelopes share a clock with no shift, checked against the paper's lags and, without them, against
the response to the start of the sound in each block. What did not pass is in the record's findings.

- `reproduce_holtze_2021.ipynb`: the analysis. It takes about five minutes (its last cell prints the
  time), most of it streaming the 21 recordings (6.7 GB), filtering them, and making envelopes from the audio of version 1.1.0.
- `ownname.py`: loading, cleaning, filtering, ERPs, cross-correlation and the signed-rank test.
  Other notebooks on this dataset can import it.
