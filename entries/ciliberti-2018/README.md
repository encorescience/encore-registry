# Ciliberti, Michon & Kloosterman (2018) from CRCNS hc-19

Tests the findings of [Ciliberti et al. (2018)](https://doi.org/10.7554/eLife.36275) on
[CRCNS hc-19](https://doi.org/10.6080/K0PN93T4): three sessions of tetrode recordings from CA1 of
one rat (RUN1, REST, RUN2), the output of the Falcon closed-loop system that detected replay
content live, and the offline reference bursts with their decoded posteriors.

| Claim | Outcome |
|---|---|
| Reference bursts: counts, durations, rates per epoch (3 claims) | Reproduced |
| Most RUN2 bursts occur at the reward platforms | Partially reproduced |
| Online hits, fraction inside bursts, out-of-burst rates, detections after onset, false positives while moving (5 claims) | Reproduced |
| Fraction of bursts with replay | Partially reproduced |
| Replay and joint counts per epoch (Table 1) | Not reproduced |
| Detected bursts score higher on replay measures | Reproduced (resting on an assumption) |
| Median sensitivity and specificity | Reproduced (resting on an assumption) |
| FOR and FDR | Partially reproduced |
| Performance per epoch (Table 3) | Not reproduced |
| Unbiased measures above chance, chi-squared bound | Partially reproduced |
| Content accuracy (2 claims) | Reproduced |
| Detection latencies (4 claims) | Reproduced |
| Added latency of the closed loop | Partially reproduced (resting on an assumption) |
| Threshold trade-off in playback | Reproduced (resting on an assumption) |
| Live parameters suboptimal in REST (Table 4) | Not reproduced |
| RUN2 optimum at the live sharpness and a lower MUA threshold | Partially reproduced |
| Accuracy and latency unaffected by thresholds | Not reproduced |
| Longer windows: higher MCC, later detection | Reproduced |
| Run decoding below 10 cm, RUN1 model valid in RUN2 | Reproduced |
| A few laps suffice to build the model | Not reproduced |
| MUA and sharpness separate better with more tetrodes | Reproduced |
| Compression (Figure 1c, 1d) | Blocked: not attempted in the run's time |
| Stress tests (Figure 1, supplement 2) | Blocked: data missing |
| MCC and content accuracy rise with tetrodes, most from 10 up | Partially reproduced (resting on an assumption) |
| Latency falls with tetrodes, REST non-burst rate stays low | Reproduced (resting on an assumption) |
| Sensitivity, FDR and FOR drive the rise in MCC | Reproduced (resting on an assumption) |
| Run decoding only weakly related to detection | Partially reproduced (resting on an assumption) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The burst set, the online hits, the out-of-burst rates and the latencies match the paper closely
(the hits inside bursts exactly, and the median latencies of all detected bursts, overall and per
epoch, to the hundredth; those of replay bursts and of long bursts are within tolerance, 52.7 ms
against 51.0 and 62.0 ms against 58.3);
the claims about replay content differ where the replay labels, computed here from the stored
posteriors by the Methods, differ from the paper's (more replay bursts in REST, fewer joint
events). The record, with the reasons, is
[`attempts/ciliberti-2018-01.yaml`](../../attempts/ciliberti-2018-01.yaml).

- `reproduce_ciliberti_2018.ipynb`: reference bursts, online detection performance, and the online
  algorithm replayed on the saved Falcon posteriors over the paper's threshold grid. About 20 to
  40 minutes, most of it loading the data (818 s and 1970 s in two runs), which streams the raw
  archives of sessions 2 and 3 up to their Events.nev.
- `decoding_ciliberti_2018.ipynb`: run decoding with an uncompressed clusterless decoder, and the
  MUA and sharpness of tetrode subsets (Figure 6, supplement 2). About 13 to 45 minutes.
- `subsampling_ciliberti_2018.ipynb`: the online algorithm replayed on the posteriors of tetrode
  subsets over the threshold grid, and the run decoding of each subset (Figure 6). About 10 to 13 minutes.
- `hc19.py`: streaming the archives, parsing the Falcon files, burst detection, replay measures,
  scoring, the playback of the online algorithm (also compiled over a threshold grid), and the
  decoder.

Checks made on the data: epoch lengths and counts against the paper; spike amplitudes and units;
the Falcon configurations against the live thresholds of the Methods; Events.nev TTLs of all three sessions
against Falcon's detection records (one clock, 10.4 to 16.3 ms apart); the archive listings (no
stress-test files, Events.nev in the preprocessed archive for session 1 only); the `info.yaml`
epochs against the preprocessed epochs; the reference bursts recomputed from
the spikes against the stored ones; speed at burst onset against shifted times; the playback at
the live thresholds against the live detections (nearly one for one: in session 1 one simulated
detection more than the live ones per epoch, 120 against 119 in REST; in sessions 2 and 3 all but
one live detection per epoch, 198 of 199 in session 2 REST).

Problems found in the data: session 1 has two Falcon REST runs, undocumented, of which only the
second is in the REST epoch and the first has no output pulse for arm 3; the preprocessed REST
epochs hold no position or speed; about a third of RUN video samples have no linear position,
undocumented.
