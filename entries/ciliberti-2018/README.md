# Ciliberti, Michon & Kloosterman (2018) from CRCNS hc-19

Tests the findings of [Ciliberti et al. (2018)](https://doi.org/10.7554/eLife.36275) on
[CRCNS hc-19](https://doi.org/10.6080/K0PN93T4): three sessions of tetrode recordings from CA1 of
one rat (RUN1, REST, RUN2), the output of the Falcon closed-loop system that detected replay
content live, and the offline reference bursts with their decoded posteriors.

| Claim | Outcome |
|---|---|
| Reference bursts: counts, durations, rates per epoch (3 claims) | Reproduced |
| Most RUN2 bursts occur at the reward platforms | Reproduced |
| Online hits, fraction inside bursts, out-of-burst rates, detections after onset, false positives while moving (5 claims) | Reproduced |
| Fraction of bursts with replay | Partially reproduced |
| Replay and joint counts per epoch (Table 1) | Not reproduced |
| Detected bursts score higher on replay measures | Partially reproduced |
| Median sensitivity and specificity | Reproduced (resting on an assumption) |
| FOR and FDR | Partially reproduced |
| Performance per epoch (Table 3) | Not reproduced |
| Unbiased measures above chance, chi-squared bound | Partially reproduced |
| Content accuracy (2 claims) | Reproduced |
| Detection latencies (4 claims) | Reproduced |
| Added latency of the closed loop (session 1) | Reproduced |
| Threshold trade-off in playback | Partially reproduced |
| Live parameters suboptimal in REST (Table 4) | Not reproduced |
| RUN2 optimum at the live sharpness and a lower MUA threshold | Partially reproduced |
| Accuracy and latency unaffected by thresholds | Not reproduced |
| Longer windows: higher MCC, later detection | Reproduced |
| Run decoding below 10 cm, RUN1 model valid in RUN2 | Reproduced |
| A few laps suffice to build the model | Not reproduced |
| MUA and sharpness separate better with more tetrodes | Reproduced |
| Compression (Figure 1c, 1d) | Blocked: not attempted in the run's time |
| Stress tests (Figure 1, supplement 2) | Blocked: data missing |
| Tetrode subsampling with optimised thresholds (Figure 6, four claims) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The burst set, the online hits, the out-of-burst rates and the latencies match the paper closely;
the claims about replay content differ where the replay labels, computed here from the stored
posteriors by the Methods, differ from the paper's (more replay bursts in REST, fewer joint
events). The record, with the reasons, is
[`attempts/ciliberti-2018-01.yaml`](../../attempts/ciliberti-2018-01.yaml).

- `reproduce_ciliberti_2018.ipynb`: reference bursts, online detection performance, and the online
  algorithm replayed on the saved Falcon posteriors over the paper's threshold grid. About 8
  minutes, two of them streaming 3.2 GB from the bucket.
- `decoding_ciliberti_2018.ipynb`: run decoding with an uncompressed clusterless decoder, and the
  tetrode subsampling of Figure 6, supplement 2. About 17 minutes.
- `hc19.py`: streaming the archives, parsing the Falcon files, burst detection, replay measures,
  scoring, the playback of the online algorithm, and the decoder.

Checks made on the data: epoch lengths and counts against the paper; spike amplitudes and units;
the Falcon configurations against the live thresholds of the Methods; Events.nev TTLs against
Falcon's detection records (one clock, 10.4 to 16.3 ms apart); the reference bursts recomputed from
the spikes against the stored ones; speed at burst onset against shifted times; the playback at
the live thresholds against the live detections (one for one).

Problems found in the data: session 1 has two Falcon REST runs, undocumented, of which only the
second is in the REST epoch and the first has no output pulse for arm 3; the preprocessed REST
epochs hold no position or speed; about a third of RUN video samples have no linear position,
undocumented.
