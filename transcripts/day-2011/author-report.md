The day-2011 attempt is finished through step 6. The full run and check pass with 0 errors, and the handover is in `executed/day-2011/handover/`. I have not verified my own work or committed anything.

## 1. Outcomes
There are 22 claims: 11 reproduced, 6 partially reproduced, 1 not reproduced and 4 blocked. "(A)" marks an outcome that rests on an assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| results-antidromic-yield | blocked, data missing | needs all 41 birds |
| results-final-sample | partially (A) | 13 units, 6 HVCX, 7 HVCRA, 9 animals (12, 5, 7, 9) |
| results-units-and-sessions | partially (A) | 127 units, 12 sessions, 4 to 21 each (134, 12, 5 to 21) |
| fig2-hvcx-ensemble | partially | 21 units (15) |
| fig3-hvcra-ensemble | partially | 17 units (15) |
| fig4-hvcra-burst-captured | reproduced (A) | 4 of 4 bursts complete |
| results-hvcra-burst-rate | blocked, methods underspecified | no named reading gives 248 ± 121 Hz |
| fig5a-example-latency | reproduced | 8.09 ms, 120 us (8.09, 119) |
| fig5b-collision | reproduced | antidromic spike in 0 of 31 collision trials, 49 of 52 others |
| results-latency-hvcx | reproduced (A) | 3.38 to 9.92, mean 5.34 ± 2.32 ms (3.4 to 9.9, 5.1 ± 2.4) |
| results-latency-hvcra | reproduced (A) | 3.52 to 8.09, mean 5.40 ± 1.80 ms (3.5 to 8.1, 5.4 ± 1.7) |
| results-latency-variability | reproduced (A) | 0.081 ± 0.032 and 0.073 ± 0.027 ms (0.078 ± 0.035, 0.072 ± 0.027) |
| fig6ab-hvcra-cluster-isolated | partially | passes the cut-offs, but not the printed values on 12 features |
| fig6c-waveforms-similar | reproduced | 49, 30 and 274 spikes (53, 30, 274) |
| fig6d-coclustering | partially | 97% of collided and 69% of antidromic spikes within the spontaneous cloud |
| fig7-three-hvcx-simultaneous | reproduced | 9.47, 10.85, 6.68 ms (same) |
| fig8-unit-prefers-bos | blocked, data missing | bird R-493 absent |
| fig8-hvcx-precise-to-bos | blocked, data missing | bird R-493 absent |
| fig9ab-active-in-population-bursts | reproduced (A) | 6 of 6 HVCX, 4 of 7 HVCRA |
| fig9c-hvcx-conditional-probability | reproduced | 83 pairs (86); holds in all readings and seeds |
| fig9d-hvcra-conditional-probability | reproduced | 53 pairs (43); holds in all readings and seeds |
| fig9cd-probability-values | not reproduced | medians 0.0069 and 0.0172 (0.034, 0.027) |

The latency variability match is fragile: the HVCX SD fails under every other choice of trials I tried.

## 2. Data set, assumptions and questions
**Major findings**
- **Spike times:** `spktimes` covers different periods on different tetrodes in eight sessions. In session 1649 they do not overlap at all.
- **Stimulus times:** some are marked about 0.8 ms late in sessions 6741, 8588 and 6644, which shortens latencies.
- **Stimulus details:** the target and current of each stimulus are not given.
- **Missing session:** the Fig. 8 playback session is not in the deposit.

**Minor findings**
- The README latency for 6741 is 3.67 ms, but its spikes give 4.17 ms. Other README values also disagree with the files.
- The zip name of 6293 carries the wrong date.
- File variables and formats are poorly described.
- The paper's sample is not documented.

**Assumptions**
- The sample is the 12 adult sessions recorded before the paper was accepted.
- Cluster quality uses the 12 deposited features.
- Latencies use the authors' own trial lists. Session 6741 has none, so it uses a 3 SD window.
- The rule for "the unit's waveform" in Fig. 4 is mine.
- The population-burst window comes from the claims file.
- Spontaneous spikes come from the full spike trains, not `spktimes`.

**Questions for the authors**
1. Which 12 units are in the sample, and was isolation computed on energy and first component only? That set gives 0.00097 and 120.87, against the printed 0.001 and 120.9.
2. How are a burst and its rate defined? Limits of 7 to 9 ms would match.
3. How were antidromic spikes selected for the latency measures?
4. Which conditional probability and shuffle were used, and which 43 pairs are in Fig. 9D?
5. Are the bars of Fig. 9 means with SD? The HVCX bars match means, although the Methods say medians.

I asked no reader any questions.

## 3. Protocol and setup points
1. **Fixed feature set (fig6ab):** the claims file makes 12 features decisive although 8 give the printed values. I followed it and showed the 8 as a variant.
2. **Sessions after acceptance:** the protocol does not say whether they may be excluded. I excluded five and showed them as a variant.
3. **All named readings fail but one in between matches (burst rate):** it is unclear whether this is not reproduced or blocked. I blocked it.
4. **Undefined isolation distance:** clusters holding over half of a tetrode's events have none. I counted all three as passing.
5. **Zero tolerance on counts (Figs. 2 and 3):** partially or not reproduced is a judgement. I chose partially, as the neuron and its large ensemble are there.
6. **"Within the cloud" (fig6d):** this has no number. I used Mahalanobis distance, with the farthest spontaneous spike as the edge.
7. **Medians only (fig9cd):** the means can only be a variant, so I recorded not reproduced and reported the match as a finding.
8. **`crcns.md`:** it has no advice on large raw files and expects a `docs/` folder, but am-1 keeps its documentation at top level. I read each raw file with one range request.

## 4. Runtime and failures
- **Runtime:** the notebook took 7.2 minutes in the last run and 8.8 in the one before, with identical results. Streaming raw recordings took 5 to 7 of those, so I declared 9 minutes.
- **Failed run:** the first full run stopped on an undefined name in the Fig. 6D cell, now fixed.
- **Corrected text:** my Fig. 6D conclusion said no other event lay as close as the farthest spontaneous spike. The output shows 8 of 20,124 do, so I corrected the notebook and record and re-ran. The outcome did not change.

The new files are `entries/day-2011/` and `attempts/day-2011-01.yaml`.
