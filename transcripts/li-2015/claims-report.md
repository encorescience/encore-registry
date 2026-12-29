I've written `claims/li-2015.yaml` with 38 claims across the three datasets. It passes the schema, and all 38 quotes match the text. The checker still exits non-zero on one value: P = 0.004, which is printed only inside Extended Data Fig. 2c. I read it there from the PDF.

**Text read:** the version of record, meaning the main text, Methods and all figure legends; there is no other supplement. I also read the figures from the PDF, except Extended Data Fig. 4, using a renderer installed in the temp folder. The paper links no code. The MATLAB scripts in the CRCNS sets are dataset files, so I didn't open them, nor the earlier attempts or transcripts.

| | Count |
|---|---|
| Claims | 38 |
| With quotes | 38 |
| With statistics | 12 |
| With criteria | 38 |
| With expected values | 18 |

**Datasets:**
- **Electrophysiology** claims name `000010` and `crcns-alm-1`.
- **Imaging** claims name `000010` and `crcns-alm-2`.
- **Overall performance** names all three.
- `000010` appears to hold the same recordings as the two CRCNS sets. I inferred this from its description only.

**What the figures settled or corrected:**
- **Fig. 3f, j insets:** they count selective neurons only, 24 of 38 PT (pyramidal tract) and 10 of 23 IT (intratelencephalic). The paper's bootstrap on 10 of 23 gives its printed P = 0.74.
- **Fig. 2d:** it contradicts the text, which swaps the 389 and 304 groups. Both readings are named.
- **Extended Data Fig. 1c:** more fast-spiking neurons are selective (80%) than pyramidal ones (73%), so "less selective" must mean something else.
- **Extended Data Fig. 6b:** the dose response is judged per mouse, because mice were tested at different powers.
- **"About a quarter" selective:** the printed counts give about a third. The counts are what is tested.

**Details left open, with the readings named:**

| Detail | Readings |
|---|---|
| Response epoch | 1.3 or 1.5 s; also 3 s for imaging |
| Trials: spikes | early-lick trials and tagging-light trials, each kept or dropped |
| Trials: imaging | correct only, or all with a report |
| 78.4% performance | averaged over mice, sessions or trials; with or without photostimulation and no-lick trials |
| Population correlation | neurons, vector, normalization, bin at the cue |
| Error trials | at least 1, 5 or 10 of each type |
| P = 0.13 bias test | neurons and window |
| "Large" differences; fast-spiking selectivity | two readings each |
| Antidromic spikes | which pulses and which spikes count |
| 570 ms onset and % modulation | neurons, test window, divisor rate, window label |
| Reaction time | mice, trials, mean or median, threshold rule |
| Imaging | task bins, F0 start, response compared, preference rule |
| Spatial tests | neighbour pool, shuffle scope, mean or median |
| PT stimulation powers | 0.12 to 0.8 mW, or under 0.25 mW |
| Smaller sample-epoch bias; activity change after PT stimulation; double-label denominator | two or three readings each |

**Missing from the paper or the dataset descriptions:**
- **Data not described:** no dataset description names the photoinhibition, photoactivation, Extended Data Fig. 7 recordings or anatomy. Those claims name `000010` and `crcns-alm-1`, and the author must check whether the data are there.
- **Rules not given:** there is no numerical rule for passing the collision test, for reaction time or for selectivity onset. Several qualitative findings have no reported test, and the criteria mark the rules I set for them.
