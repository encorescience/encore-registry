I checked `claims/bezaire-2016.yaml`, corrected what the paper shows is wrong, and recorded a check entry. The file is ready for an attempt.

**Checker result** (before and after my edits): `claims/bezaire-2016.yaml: 31 claims, 30 quotes, 5 statistical values, 0 problems`

I compared every expected value against Tables 1, 2, 5, 6 and 7 and the text, and all match. I also checked the header's analysis methods against the paper's analysis code (SimTracker, at the commit the header names). The Gaussian kernel with SD 3 ms, the Welch settings, the fixed 2000 ms window, the theta, gamma and overall peak ranges, the 30 phase bins, the spike phases interpolated between troughs and the Rayleigh test are all as the header says.

**Changes, by claim**
- **network-size**: the criterion said Table 1 sums to about 5.19e9. It sums to 5.14e9, and rounding cannot explain the gap. The synapse total now has the default 10% tolerance, and the run's total is reported against both numbers.
- **fig6d-pv-vs-som-disinhibition** and the header: the Methods say only one Figure 6D simulation ran for 1600 ms, not both. Each run is now analysed over its own length, up to 2000 ms.
- **fig4b-celltype-theta**: the statement went beyond the legend ("every cell type" peaks at 7.8 Hz), so I reworded it to match the legend. I also added a reading from the Methods, which take the dominant frequency from the LFP spectrum.
- **fig4d-gamma-71hz**: added the same LFP-spectrum reading for the 71 Hz gamma peak.
- **fig4a-theta-stable**: the Methods also compute the spectrogram of the spike density function, so that result is now reported next to the LFP one.
- **table5-modulation**: the Schaffer collateral-associated tolerance (0.003) did not follow the claim's own rule (the larger of 10% and 0.005). It is now 0.005.
- **table5-firing-rates**: the note said the Table 5 header was garbled. It is readable and heads the first column "Firing rate (Hz)", so I corrected the note.
- **table1-synapse-counts** and **fig6b-muting-cell-types**: the 90% partial threshold and the 10% bound for "no effect" are not the paper's. Both are now marked as the reader's own.
- **fig6c-pyr-pyr-connections**: added the doubled run's theta peak (9.8 Hz against 7.8 Hz in the control) and its test. Figure 6 supplement 1C says doubling raised the theta frequency, and this was missing.
- **fig6f-converge-to-pv**: the note on the order of the conversion steps contradicted itself. It now says the Results put the synaptic kinetics in step 2 and the Figure 6F legend puts them in the last step.

Every main finding has a claim, and every claim comes from this paper.

**Still open (recorded in the check entry)**
- What the "5.19 billion synaptic connections" counts, since Table 1 gives 5.14e9.
- Which Figure 6D run lasted 1600 ms, and which control run Table 7 and Figure 6H use.
- The weight ratio of 270 under **gabaa-weight-300x** comes from the model's parameter files, which I did not open again.

I made no commit.
