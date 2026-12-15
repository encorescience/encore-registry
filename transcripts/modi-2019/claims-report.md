I wrote `claims/modi-2019.yaml` with 31 claims. The quote checker reports 0 problems: every quote matches the text word for word and all 43 statistical values were found in it. Nothing is committed.

**Text read:** the published version as served by Europe PMC (PMC6659102, open-access XML flattened to text). It has the main text, the Methods and the legends of all eight figures and four supplementary figures. The supplement is figures only, and their numbers are in the Results. No PDF was supplied, so no figure was read. The paper links no code; its MATLAB scripts are custom and not published.

**Counts:** 31 claims, all with quotes. 29 have statistics, 29 have expected values and 19 have criteria. Tolerances are the SEM the paper prints with each mean. The exception is where the SEM is smaller than the rounding of the mean (Figure 4B, and the knock-out theta value in Figure 4A); there I used 10% of the value and said why.

**Which dataset each claim uses:**
- **`ebrains-9wbs-pk4`:** 5 claims on the three-chamber sociability and social novelty tests.
- **`ebrains-by0j-9p9`:** 13 claims on the in vivo recordings: spike-triggered LFP, band power, band occurrence, power before spikes, and juxtacellular firing.
- **Neither:** 13 claims on the open field, slice recordings, immunohistochemistry and western blot. These data are not deposited, so those claims have no `datasets:` field.

Two points about `ebrains-by0j-9p9`:
- Its description also covers NLG3 R451C knock-in mice. Only the knock-out mice and their controls belong to this paper.
- The description mentions only field recordings, so it may not hold the juxtacellular recordings of Figure 5. The author has to check.

**Details the paper leaves open, and the readings named:**
- **Three-chamber time:** time in the compartment, or time investigating the cup. The two sociability trials can be averaged, summed or taken separately. Both comparisons are within each genotype; a Wilcoxon signed-rank test is a variant.
- **Unit of n for in vivo data:** one value per recording file, or per animal.
- **Spike-triggered LFP:** the threshold sign (negative-going, or absolute value). The filter type is left open; I used a zero-phase Butterworth as a standard choice.
- **Relative power:**
  - (a) the band centred and divided by the raw LFP's SD, over length in samples;
  - (b) the same over length in seconds;
  - (c) unnormalised mean square in mV²;
  - (d) Welch band power over total power, from the Results.
  - The decomposition settings are not given; I used standard ones.
- **Band occurrence:** counting peaks of the z-scored band, or the Hilbert envelope. The paper does not say whether the printed values are from CA2 or CA3.
- **Power before spikes:** the mean of the 10 bins before the spike, or the last bin before it.
- **Bursts:** a detection interval of 50 ms or 20 ms. Juxtacellular spike detection is a standard 5 SD threshold. Selection is cells with at least one burst, and n is neurons or animals.
- **Intraburst frequency:** spikes minus one over burst duration, or the mean of inverse inter-spike intervals.

**Missing or inconsistent in the paper:**
- **Figure-only values:** the Figure 1 sociability and social novelty scores, the Figure 5F CA3 firing rates and the pre-spike spike-triggered values appear only in figures. There is no claim on the scores, and the CA3 firing claim has no expected values.
- **Ambiguous Figure 1B numbers:** the four exploration times are listed in an order that can be read two ways. I read them as animal against object within each genotype.
- **Duplicated half-widths:** CA2 and CA3 half-widths are printed with identical numbers. They are not used as expected values for CA3.
- **Theta occurrence:** printed as 2.5 against 0.3 Hz with p = 0.17, which looks misprinted. It is not used as an expected value.
- **CA2 theta power:** the Abstract and Discussion say it is reduced, but the Results give p = 0.1. The claim follows the Results.
- **Lost equation:** the IPSC decay-fit equation is missing from the extracted text.
