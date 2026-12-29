I wrote `claims/bush-2022.yaml`, which has 37 claims covering Figures 1 to 6 and their supplements. It is not committed.

**Text read**
- I read the version of record (PMC9586557, flattened XML), including the Methods and all figure and supplement legends.
- There was no PDF. I viewed the published figure images on eLife's server (article version 3) for axes, bins and the p-values that appear only in the plots, and no copies were kept.
- The paper links no code; its Igor Pro functions are custom and not provided.
- On Dryad I read only the title and description.

**Counts**
- All 37 claims have a quote and a criterion. 32 have statistics and 5 have expected values.
- The checker found every quote and no schema errors, but it exits non-zero. It reports four p-values as not in the text: 0.014, 0.011, 0.012 and 0.57.
- I read those four from the Figure 6B plots. The other two prelimbic p-values (0.82 and 0.99) also come from the plots; the checker matched those digits elsewhere in the text.

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| How before/after day enters the ANOVA (2C, 3C, 3E, 5B) | between sets of mice, or within mouse |
| ANOVA type (4E, 5A) | ordinary, or repeated measures |
| t-test sidedness (2D, 2E, 4-S1A) | one- or two-sided |
| t-test pairing (3-S1B) | paired, or unpaired |
| Sleep change with CNO (2B) | mean of days 1, 5 and 10; the same minus baseline; day 10 only |
| Session used for distance moved (1E) | CD1 mouse present, or both sessions |
| EEG lead (3E) | frontal, or parietal |
| Baseline used to normalize (4F) | after defeat, or before |
| Test (4G) | t-test per lead, or two-way ANOVA |
| Time points for percent recovered (4C) | nine 2 h points, or 6 h and 18 h |
| NREM bout (4-S1) | any run of epochs, or at least two epochs |
| Brief arousal (4-S1) | one epoch, or one to two epochs |
| Wave threshold, 70th percentile (5E, 5F) | both hours pooled, or the hour before |
| Range tested (5-S1B, 5-S1C) | 0.5 to 30 or 0.5 to 14 Hz; ZT 7 to 24 or ZT 1 to 24 |
| Unit of the coherence ANOVA (6A) | 10 min bins, or frequency |
| Recovery window (6B) | ZT 6 to 24, or the whole day |

For the absence claims, one reading decides and any others are shown as variants.

**Choices made where the paper is silent or unworkable**
- **Sleep recovered (4C, 4D):** it is undefined, so I took it as the cumulative gain over the same baseline hours, the only reading that fits the plotted size.
- **Sleep lost (4C):** the legend names a paired t-test between different mice, so the criterion uses the unpaired test.

**Inconsistencies in the paper, noted in the criteria**
- **p-values that do not follow from their statistics:** 2D, 4D (printed 0.049, computed 0.087) and 6A prelimbic (printed 0.09, computed 0.67).
- **p-values that fit only a one-sided test:** 2E (two-sided 0.054) and the pre-defeat bout duration in 4-S1A (two-sided 0.091).
- **Degrees of freedom that do not match the printed values or sample sizes:** 1E, 3D and 6B.
- **Text or legend against the panel:** the interaction ratio is inverted in the 1C legend. 5A gives "above 4 Hz" against 5 Hz and below. The 5F legend reports an EEG increase that the panel marks n.s.

**Missing from the paper**
- Statistics for the susceptible mice in 3D, for 4G, and for the non-significant results in 5E.
- F values for 5-S1.

I made no claim for the supplements on aggressive encounters (1-S1) or histology (2-S1), which state no test.
