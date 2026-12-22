I wrote `claims/fiorilli-2024.yaml`. The quote checker passes it with 0 problems: 36 claims, 36 quotes and 59 statistical values. I did not commit anything.

**Text read**
- **Version:** the version of record, open access, from Europe PMC (PMC10847907, JATS flattened to text). It has the main text, Methods and figure legends. No PDF was supplied.
- **Supplement:** only Table S1 (unit counts per rat and area). Supplementary Figures S1 to S5, their legends and the SI video were not supplied. No claim rests on them alone, but Fig. S4 holds the per-modality time courses for choice decoding, so that claim's per-modality part is only a variant.
- **Code:** the paper links none, so every method in the file comes from the Methods, the Results and the legends.

**Claims**
- All 36 claims have a quote and a criterion, and 25 have statistics.
- They cover:
  - unit counts
  - behaviour (Fig. 1d, 1e)
  - when cells peak in the trial (Fig. 2)
  - responses to light onset (Fig. 3) and to touch (Fig. 4)
  - CA1, CA3 and DG pooled
  - object coding by single cells (GLM, Fig. 5) and by populations (Fig. 6, 7)
  - choice-side coding (Fig. 8)
  - the initial outcome period, from the reward poke to the first lick (Fig. 9a)
  - outcome coding (Fig. 10d, f, g, h)
- All claims use the dataset itself (`data: dataset`).

**Details the paper leaves open, with the readings named**
- **z-test formula:** missing from the text. The reported Fig. 10g value (Z = 3.285 for 18 of 23 cells) is matched only when the observed proportion goes in the standard error, so that form is taken.
- **Chance level for proportions:** either 0.05 or the fraction of cells significant on shuffled labels.
- **Bonferroni family:** either the 4 areas, or the 4 areas times the number of contrasts.
- **Which cells count:** either all single units of an area or a subset. For object coding the subset is the 237 V2L cells shown in Fig. 5d.
- **GLM significance:** either the Wald z of the coefficient or a comparison of the full fit with one lacking the predictor. Also open: the span Benjamini-Hochberg correction runs over, and whether trials are all or correct only.
- **Reward-phase GLM:** with or without choice side as a predictor.
- **Time warping:** the extent of the warped trial axis, which sets chance for the Fig. 2 peak-time fractions.
- **Touch window:** first to last touch (Methods) or sampling start to retraction (Results and legends).
- **Decoding significance:** the maximum accuracy compared with shuffled accuracies pooled over bins, or with the per-shuffle maximum. Also open: the trial counts for cross-modal decoding, whether "at most 4 splits" means split nodes or depth, and the time range after the reward poke.
- **Initial outcome period:** its duration is not reported, and trials can be pooled or taken per session.
- **Fig. 10d:** which pre-poke baseline window, and which groups enter the ANOVA.
- **Fig. 10f:** the window used for chance.
- **Fig. 10g:** whether the 23 cells are those peaking in the initial outcome period or those significant at some bin in it.
- **Behaviour t-tests:** tested against 0.5 or against catch-trial performance. T(27) implies 28 values but there are 27 sessions.
- **V2L AUROC t-test (df 618):** the paper does not say what the 620 values are.
- **Fig. 8b:** no test is given for the percentages of cells over time.
- **Standard choices I set, where the paper gives none:** the touch-count binning, a 50 ms bin for lick rates, and isolated significant bins not counting as decoding.

**Inconsistencies in the paper (any of the printed values counts)**
- **V2L light onset:** the legend gives 34.0% and 30.9%; the Results give 39.0% and 31.0%, with the contrasts labelled the other way round.
- **PER peak after the reward poke:** 0.281 in one place, 0.294 in another.
- **Touch onset:** PER is 5.3% in the Results and 5.0% in the legend; HPC is 2.7% and 2.5%.
- **Table S1:** its HPC single units sum to 180 against 179 in the text, and its V2L units to 489 against 488.
- **Impossible p-value:** one Bonferroni-corrected value is printed as P = 3.995, so I left it out of the statistics.
- **12.2% and 8.0%:** neither is a whole number of the 191 PER units.

**Missing from the paper:** the z-test formula, the length of the initial outcome period, the supplementary figures and their legends, and analysis code.
