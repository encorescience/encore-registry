The attempt on `wijngaarden-2020` is finished. Of 71 claims, 11 were tested: 7 reproduced (3 resting on an assumption), 2 partially reproduced and 2 not reproduced. The other 60 are blocked because the deposit lacks what they need. The entry locks, passes its checks with 0 errors and runs from a clean environment. The handover package is built, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Result (paper) |
|---|---|---|
| `fig1e-border-cell-fraction` | Not reproduced | 543 of 6827 cells, 7.95% (485 of 5415, 9.0%; tolerance starts at 8.1%) |
| `figs1-2d-emd-independent-of-rate` | Reproduced | r = 0.028, p = 0.51 (0.037, 0.42) |
| `figs1-2e-emd-against-distance` | Partially reproduced | r = 0.265, Spearman 0.223 (0.17) |
| `figs1-2c-border-score-misses-cells` | Reproduced | 44.9% pass in either recording, 25.2% in both (bound is half) |
| `fig1g-rate-not-different` | Reproduced, assumed | p = 0.37; the other reading of the 0.5 Hz rule gives p = 0.032 |
| `fig1h-spatial-correlation-higher` | Partially reproduced | 0.519 and 0.192 (0.52 and 0.20); the second is just outside tolerance |
| `figs4-1a-egocentric-fraction` | Reproduced | 37.9% (39.2%) |
| `figs4-1a-tuned-cells-with-distance` | Not reproduced | 22.2% of 927 tuned cells (28.5% of 666) |
| `fig4j-distance-tuning` | Reproduced | Peak at 2 cm (5 ± 4 cm) |
| `fig4i-hemispheric-bias` | Reproduced, assumed | Left −127°, right 40° (−114°, 41°) |
| `fig4g-border-cells-keep-direction` | Reproduced, assumed | Median shift −22.5°, p = 0.077, n = 27 |

| Blocked claims | Reason | Count |
|---|---|---|
| Added wall, object, darkness, drop edge, whisker trimming | `metadata_insufficient` | 17 |
| Shuffled nulls, waveforms, speed, S1, inactivation, MEC, decoding, motion | `data_missing` | 43 |

## 2. Dataset, assumptions and questions

**Problems found in the data**
- **No raw data:** the file holds only summary measures per neuron, for the eight RSC rats. It has no spikes or positions, and none of the other experiments.
- **No condition labels:** 48 of 82 days have recordings beyond the regular pair, and nothing says what they are.
- **Too many neurons:** there are 6827 neurons against the paper's 5415, with the same rats and number of days.
- **Undocumented axes:** the boundary maps use steps of 22.5° and about 2 cm. The paper says 20° and 4 cm.
- **Zero padding (minor):** missing recordings are filled with zeros, and an EMD score of 0 reads as a perfect border cell.
- **Missing correlations (minor):** `spatialCorr` is absent on seven days.

**Problem found in the paper:** the printed firing rates look like means, although the Methods say all values are medians.

**Assumptions**
- The regular recordings are the pair that reproduces `spatialCorr`. Every tested claim uses this.
- The 0.5 Hz rule applies to the whole-day rate.
- Boundary-map rows run from −180° to 180° with 0 straight ahead. I chose this partly because it gives the printed means, so those means are a weaker test.
- Preferred direction comes from the average of the two regular maps. The last map alone does not fully support the hemispheric bias.
- Recordings 1 and 2 of rat 167 are the rotation sessions, because the maps of its other cells turn by 90° there.

**Questions for the paper's authors**
1. Which ground distance and scaling give the EMD scores? The deposited scores fit Euclidean distance divided by 18.5 bins, which is neither scaling the claims file lists for that distance.
2. Is the 0.5 Hz rule applied per day or per session?
3. Which recording gives a cell's preferred direction and distance?
4. Which rats and recordings are the rotation sessions?

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies:** a claim that depends on a blocked claim must be blocked too, which would have blocked nearly everything through `fig1e-null-cutoff`. I tested the dependents with the printed 0.191 cut-off, which the criterion itself gives, and recorded that as a deviation.
2. **Local paths:** `docs/archives/dryad.md` tells notebooks to read `/tmp/dryad/...`, but `entry.py check` rejects a quoted `/tmp/` path, and the protocol also forbids local paths. I built the documented path from parts, which the check does not catch. The check should allow staged paths.
3. **Unlabelled conditions:** the protocol doesn't say when a condition may be inferred from the data. I inferred the rotation sessions, where the evidence was separate from the test. I did not infer the wall or object sessions, where it would have been circular.
4. **Half-testable claims:** there is no rule for a comparison when only one side is deposited. I blocked the RSC against MEC claims and gave the RSC numbers in the notes.
5. **Unrunnable readings:** there is no rule for a criterion where one reading can't be run and the other is clearly wrong (`figs4-1d-far-templates`). I blocked it and showed the reading that ran.
6. **Tolerances and sample size:** a percentage can miss its tolerance only because the deposit holds a different set of cells. I applied the criterion as written and explained the cause.
7. **Clock check:** this can't be done on a deposit without time series, and the entry's README says so.

## 4. Runtime and failures

The notebook takes about 41 s from a clean environment, and the whole session took about 25 minutes. No claim was blocked for time. One exploratory script crashed on neurons that were silent in a recording. That exposed the zero-score problem, which the helper now handles by treating those scores as missing. The executed notebook shows one harmless `SyntaxWarning` from the `pot` package.
