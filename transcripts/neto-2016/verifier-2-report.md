**Verifier report, round 2: Neto et al. 2016 (doi:10.1152/jn.00103.2016), CRCNS spe-2**

The claims file has 20 claims and the attempt record has 20 outcomes: 4 blocked, 14 reproduced, 1 partially reproduced and 2 not reproduced. I read every printed output of the re-executed notebook, the attempt record, the README and the paper text. I could not see the paper's figures, because `paper/` holds only text.

### 1. Outcomes and assumptions

I agree with every stated outcome. No outcome in the record carries `assumed: true`. The fig5c flag was removed. Three outcomes rest on choices that are stated in notes or deviations but not flagged:

- **fig5e-localized-signature (reproduced).** This rests on reading (b) applied to neighbour pairs with at least one site in the group. Read literally, (b) fails: in cell 64 the largest ratio is 1.65, which gives partially_reproduced. The choice is reasonable, and it is stated and asked of a reader. Because it decides the outcome, it should be marked `assumed: true`. The flaw is in the claims file's criterion.
- **fig4e-hard-detection (reproduced).** This rests on reading "largest" as "not exceeded". In cell 53, channel 9 ties with channels 22, 23, 28 and 29 at 36. If largest must be unique, the channel condition fails. The partial rule then cannot apply, because all values are within tolerance, so the outcome would be not_reproduced. The choice is stated as a deviation and is reasonable, and fig4d is handled consistently with it. It should still be flagged.
- **fig5c-propagation-velocity (reproduced).** This rests on reading Fig. 5B's asterisks as sites 29 and 21 (cell 60). That is the criterion's own definition, so it is not really an assumption. I cannot check the figure. The paper text (legend: "the indicated electrodes") is consistent with it. The arithmetic matches: 200 um over 0.367 ms gives 0.545 m/s.

### 2. Text against the printed outputs

- **Cell 32**, table1-distances: "the six pairs of 21 and 28 August 2015 … then differ by 11 to 170 um". Cell 30 gives 10.7 to 182.0 um. 2015_08_28_Pair2.2 is 265.4 against 83.4 um.
- **Summary (cell 81)**: "Spike counts, JTA amplitudes and distances are recovered exactly from the files." The README says the same: "come out of the files exactly". Only the spike counts are exact (cell 24, 34 of 34):
  - Distances match 33 of 34 within 10.5 um, with offsets of up to 2.7 um and 8.7 um for 2013_12_20, and one miss at 54.8 against 68.5 um (cell 30).
  - The 128-channel P2P values differ by a median of 0.06 uV and by up to 0.59 uV (2015_08_21_Pair3.1 is 18.79 against 19.38 uV; cell 27).
- **Cell 28 and the table1-p2p-amplitudes notes**: "agree to within 0.0001 uV". Only the median is printed (0.0000), so the maximum is not shown.
- **Cell 69**: "(822.1 to 1,815.3 um) under both sets". Under set (b) the range is 917.0 to 1,815.3 um (cell 67).
- **README** ("takes about 25 to 30 minutes") and **cell 10** ("in all the second pass takes 25 to 30 minutes"): cell 11 prints 34.7 min and cell 82 prints 34.9 min.
- **Cell 57 and the fig4d notes**: over four SpikeDetekt variants, channel 18 is "largest alone once … ties once … second twice". This is literally true but misleading. Each 16-sample-window variant reproduces its default run exactly (77,115 and 76,300 events and the same counts; cells 53 and 55). The overrides are passed through (`neto.py:493`), so the extraction window does not change detection or masks. It is therefore not a stability test. The one informative variant, a threshold per channel, puts channel 18 tied (graph a) or second (graph c), never first alone. This does not change the outcome.

Every other "Result:" sentence, the remaining Summary text, the README and the record's notes agree with the outputs. The record states my round-1 reasons faithfully and in my own words. It folds my general points B4, B5, B6, B7, B8 and B9 into the per-claim reasons, which is accurate.

### 3. Round-1 points

**Resolved:**

- **B1 (fig4d):** the outcome is now not_reproduced. Graph (c) is a variant, and cell 54 shows it equals the authors' function: 135 edges, none differing.
- **B2 (fig5c):** the sites now come from the figure, so the result no longer depends on the tie-break, and the least-squares figure is no longer cited.
- **B4 and B9 (noise floor):** cells 15 and 49 now use 20 shifted controls.
- **B6 (animals):** stated and asked of a reader.
- **B7 (find_peaks):** a variant is shown in cell 38.
- **B8 (DataSummary against Table 1):** compared column by column in cell 16.
- **C, my requests for output:** cell 18 now screens the ADC channels for test pulses, cell 60 prints the per-site peak times, and cell 64 gives channel 127's position (180 um).

B5 and B10 needed no change.

**Remaining points that bear on a conclusion:**

- **fig5e:** the outcome depends on the non-literal reading of (b) (open question, not flagged).
- **fig4e:** the outcome depends on reading a five-way tie as "largest" (not flagged).
- **fig5c:** the site identification comes from a figure I cannot see.
- **fig4d/4e stability:** only one SpikeDetekt setting has really been varied (see section 2). The outcome is not affected.

### 4. Critical findings

No finding in the record is rated `critical`.

I checked whether any should be:

- **Finding 4** (the 2014_10_17_Pair2.0 ReadMe gives 66 um, which is the missing pair's distance) might suggest data filed under the wrong pair. It does not. That archive gives exactly Table 1's 771 spikes (cell 24), 14.99 uV (cell 27) and 97.7 um with closest channel 14 (cells 30 and 79). Only the ReadMe field is wrong, so minor is right.
- **Findings 2 and 3** (cells 68 and 76) can be seen from the values, so minor is right.
- **Finding 8**, the 60-sample length mismatch (cell 78), is minor. The clock checks in cells 14 and 15 show the expected spike at 0 ms.
