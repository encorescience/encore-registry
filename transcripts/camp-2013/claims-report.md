`claims/camp-2013.yaml` is written and passes the quote checker with 0 problems. Nothing was committed.

**Text read:** the version of record, version 1 (15 May 2013), full text with Methods. I viewed the PDF for Table 1 and Figures 5, 6, 7, 9, 10 and 11. The paper has no supplement and links no analysis code.

**Counts**

| | Claims |
|---|---|
| Total | 25 |
| With quotes | 23 |
| Marked `inferred` (the two sets of Table 1 values) | 2 |
| With statistics (32 correlation p-values each) | 2 |
| With expected values | 9 |
| With criteria | 25 |

Two claims, on dye coupling and GABA staining, rest on the confocal images in figshare 695020 and are marked `elsewhere`.

**Details the paper leaves open, and the readings named**
- **Unbinned Spearman correlation:** the paper does not say how spike lists of different length are paired.
  - s1: spike-time columns padded with zeros to the longest unit.
  - s2: spike presence in 1 ms bins.
  - From the printed numbers alone, s1 fits all 29 values in the recordings with 3 to 5 units to within 0.02, so it is preferred. This is my inference, not the paper's statement. If s1 is right, these values reflect differences in spike count, not simultaneous spiking.
- **"No tendency" class:** no limit is given. A limit of 0.15 on the size of rho reproduces the table.
- **Spike sorting:** thresholds are not given, and the filter is 220 Hz only "in most cases". Stored units come first; a new sorting rests on an assumption.
- **Unit numbering:** either the stored code order or a match to the rows of Figure 5.
- **Stimulus responses:** these were judged by eye, with no test. The rate is read over 0 to 4 s or 0 to 0.5 s, against the 2 s before onset.
- **Response strength and spikelet amplitude:** neither is defined; the readings are in the criteria.
- **Numeric limits:** a few limits the paper does not give are marked as assumptions. The limits for partial reproduction are also my choice, and most are not marked.
- **Oscillatory activity:** no measure is given, so this claim is likely `methods_underspecified`.

**Contradictions in the paper, noted in the file**
- Table 1's second "Antisynchrony (s), Synchrony (l)" row lists pairs that are antisynchronous on both timescales.
- The text says 23 units came from five recordings; Figure 5 shows seven.
- Text, legend and figure disagree on the odour responses in Figure 9 and on which unit's rate rises in Figure 10.
- The Figure 10 legend says 18 traces but lists 17 stimuli.

**Missing from the paper:** the amplifier gain, the number of injections, and the total time of two recordings (n90122ri and n90120ri).

**Exposure to the dataset:** a search of the repository's own metadata showed me the archive listing for 695021, with two file names and their sizes. I opened no data and used neither in the claims.
