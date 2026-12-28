The round-1 revision of `day-2011-01` is done. Two outcomes changed, and all 22 now match what the verifier would give. The entry runs clean (about 5 minutes), its check reports 0 errors, and nothing is committed.

## Outcomes changed
- **`fig2-hvcx-ensemble` and `fig3-hvcra-ensemble`** went from partially reproduced to not reproduced. The criterion is exactly 15 units, and the sessions have 21 and 17.

## Checks added at the verifier's request
None of these moved an outcome.
- **Final sample:** the collision-test reading is now actually run, and it gives the same counts in every case.
- **Latency variability:** with one HVCX left out, the match holds in four of six cases, as the verifier found. The notebook now lists the units whose epoch falls back on all trials.
- **Fig. 9C and D:** Fig. 9C holds with any one HVCX left out, including 6741. Both panels hold without double-detected spikes. With one value per neuron, P is 0.031 for each.
- **Fig. 4:** the channel mapping is confirmed and the rejected crossings are listed. There is one near miss, not in the example burst. The bird's other session has no burst of four spikes.
- **Fig. 5B:** the four early spikes are drawn against the unit's waveform. What they are stays open.
- **Fig. 6D:** the text now says why it is partial. The `hvc.py` docstring errors are fixed.

## New findings
- **README latency for 6741:** the 3.67 ms comes from superseded stimulus times still in the deposit. Those times give an SD of 366 µs, but the README prints 37. The paper's HVCX variability matches the README values only with the 37, so it may rest on a misprint. This is recorded as a finding.
- **Cluster-quality features:** `Toolbox.zip` has no code for the two measures. The method paper cited for them (Schmitzer-Torbert et al. 2005) uses the eight-feature set that gives Fig. 6's printed values. I kept twelve features because the claims file fixes them. Eight would match the 12-unit sample but lose the 9.9 ms latency.
- **Burst rate:** the authors' own burst files use limits of 5, 10, 20 and 50 ms but don't show which one the paper used, so the claim stays blocked.

## Not done
- **Reader question:** I added one to `questions/day-2011.yaml`, asking whether the Fig. 6 criterion should name the eight features. The verifier reported no misreading; this one is mine.
- **Fig. 9 pair counts:** the paper's 5 HVCX units and 86 pairs can't both be met with this data, since any five units give 63 to 73 pairs.
- **Critical findings:** none are rated critical, so round 2 has none to review.
