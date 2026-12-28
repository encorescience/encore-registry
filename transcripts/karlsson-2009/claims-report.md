I wrote `claims/karlsson-2009.yaml` with 44 claims, and the quote checker passes: 44 quotes, 37 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record (PMC2750914, from the Europe PMC full-text XML), with the main text, Methods and the legends of Figures 1 to 5. I also read both supplements as extracted text: supplement-1 has Supplementary Figures 1 to 15, Supplementary Table 1 and the Supplementary Results; supplement-2 has the cluster legends. The paper links no code (it was custom Matlab), so every method comes from the paper and its supplement.

**Claims:** 44 in total.
- All 44 have quotes; none are inferred.
- 27 record statistics, 28 have expected values, and all 44 have criteria.
- Ten are claims of absence, judged on the paper's own test.
- They cover replay rates (E1 runs, awake and quiescent rest, E1 and E2 replay during E2, Rests 1 and 4), Figure 3b to d, the pairwise R² values (including CA3 against CA1 and the decay and different-tetrode controls), joint replay and its direction, Figure 5 and Supplementary Figures 11 and 12 (local rate of the first cell), behaviour, place-field overlap, and the isolation-distance and amplitude-stability controls.

**Open details and the readings named for each:**
- **O1, which E1 map is used outside E1 runs:** (a) the day's two E1 runs pooled; (b) the closest E1 run before the event.
- **O2, immobility:** speed below 2 cm/s is the reading; speed smoothing is a standard choice.
- **O3, the replay regression:** location is (a) the distance from the center well or (b) a linearised track with the arms laid end to end. Bin number is (i) the bin's index counting empty bins or (ii) its rank among decoded bins.
- **O4, SWR detection:** the envelope mean and SD come from each session or the whole day; the 2 cm/s cutoff applies at the SWR's start or to its mean speed.
- **O5, interneuron exclusion:** the paper gives no thresholds, so the dataset's own labels are used, or a cutoff the author states and shows across a range.
- **O6, the Z tests:** none is named. From the paper's own counts:
  - A one-sample z with the observed proportion's standard error gives the printed 20.85 and 14.45, but not 15.48 or 12.67.
  - A pooled two-proportion z gives the printed 1.01, 3.36 and 2.07.
  - A Fisher z on the R² values gives the printed 4.90, but not 8.57 or 0.50.
  - Claims are judged on direction and p, not on matching Z.
- **O7, pairwise spike pairs:** the two spikes come from the same SWR, or from any SWRs within 500 ms.
- **Per-claim gaps:**
  - What counts as being "at an endpoint" for replay direction: within 5 or 10 cm of a well.
  - The rate definition and the unnamed test for Figure 3b.
  - Candidate events against all SWRs for Figure 3c.
  - All E1 place cells against cells with no E2 field for the 0.1164 baseline.
  - The overlap test for Supplementary Figure 3: rank-sum or t-test.
  - Zones for the choice-point claim and thresholds for "nearly 100%" inbound performance.
  - The feature set for isolation distance.

**Missing or questionable in the paper:**
- I could not view any figure, because no PDF renderer is installed. So the recording schedule in Supplementary Figure 2 (days per animal) is unknown, and claims shown only in figures (Supplementary Figure 3 overlap values, Figure 5 rates) have no expected values.
- The Results print "all p's > 10−10" for Rest 1. I recorded it as "<" (Z of 8.30 and above) and said so in the claim.
- The paper does not say which animals in the dataset are its animals 1 to 3. The criteria match them by candidate-event counts.
- The isolation-distance and stability controls need spike waveform features, which the dataset may not hold.
