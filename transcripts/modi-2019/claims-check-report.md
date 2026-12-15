I checked `claims/modi-2019.yaml` against the paper and it is ready for an attempt. The checker passes, before and after my edits: `claims/modi-2019.yaml: 31 claims, 31 quotes, 43 statistical values, 0 problems`. Nothing is committed or pushed, and only `claims/modi-2019.yaml` was changed.

The claims hold up against the text. Statements, quotes, sources, statistics and expected values match what the paper prints, and all 31 claims come from this paper. The obvious misprints are kept as printed and not used as targets: the CA3 half widths that repeat the CA2 values, and the theta occurrence values of 2.5 against 0.3 Hz.

**Changes, by claim**
- **figs2-open-field-locomotion:** it had no criterion, though it reports a tendency at p = 0.057. I added one that asks for the direction and the means. It sets no p threshold, because the paper gives none for a tendency.
- **fig1b-ko-less-mouse-exploration:** the criterion ignored the claim's expected values. It now requires both means within tolerance, with a partial outcome, like the neighbouring claims.
- **fig2d, fig2e, both fig3b claims, fig3d:** the `n` fields said "recordings", but the Figure 2 and 3 legends give counts with no unit. The `n` fields now say the unit is not stated.
- **figs3-theta-low-gamma-occurrence-unchanged:** added `n` from the Figure S3 legend.
- **fig3b-ca2-gamma-power-reduced:** the Results name EEMD where the Methods name CEEMDAN. The criterion now follows the Methods and shows EEMD as a variant.
- **fig4a-ca2-power-before-spikes-reduced:** "all detected spikes, unsorted" was written as if the paper said it. It is now a named reading, since the paper calls wave_clus a spike sorter and says nothing about which clusters were kept. I also added as open whether the LFP spread used to normalise each bin is that of the whole recording or of the bin.
- **fig5c-ca2-firing-increased:** "cells with at least one burst" could include interneurons firing at high rate. The reading now also excludes cells firing narrow spikes at a high rate, as the Results describe interneurons.

**Still open**
- **Figure 1B and 1D scores:** the sociability and social novelty scores are compared between genotypes only in the figures, with no numbers in the text and no PDF to read them from. They have no claim.
- **Figure 2D pre-spike interval:** the STA from 250 ms before the spike to the spike has no numbers in the text and no claim.
- **Figure 1B pairing:** the KO and control numbers are read as within-genotype comparisons (mouse cage against empty cage). That is the only reading that fits the printed p values, although the sentence's wording suggests a comparison between genotypes.

The other method details the paper leaves open, such as the CEEMDAN settings, the unit of `n` and the burst interval, were already named in the criteria with their possible readings.
