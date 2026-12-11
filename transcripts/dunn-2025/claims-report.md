I wrote `claims/dunn-2025.yaml`, and `tools/claims_check.py` reports 0 problems: every quote matches the text word for word and all 31 p-values are found in the paper. Nothing is committed.

**Text read.** The accepted author manuscript from PubMed Central (PMC12829590): Results, Discussion, STAR Methods and figure legends. The supplement (mmc2.pdf, pages 18–28) was read from its extracted text: Figures S1–S6, Table S1 and Table S2. No PDF renderer was available, so the S6A table layout was lost. Only one arrangement of its counts gives the printed p = 0.35 (uncorrected χ² gives 0.358), and that is how I read it. Table S1 numbers the figures as an earlier draft did; the file notes this.

**Code read.** github.com/focolab/2025-dunn-et-al-curr-biol at commit 98016334. It disagrees with the Methods in five places. The Methods are the main reading each time and the code's choice is named as a variant:
- **Headswing projection:** the code fits it only on reversal segments longer than 10 s, not on forward segments of at least 4 s.
- **Fig 3E–F control:** the code builds it from the AWA recordings, not the unstimulated control worms.
- **Fig 5 decoders:** 5-fold cross-validation over 10 seeds in the code, 20-fold over 100 in the Methods.
- **Fig 1B permutation:** the code shuffles the wrong vector.
- **Fig 3I/J feature-set names:** two names are swapped, so Table S2's "proj(headswing) at REV onset" is actually the stimulation-onset set.

**Counts.** 28 claims, all with quotes. 17 carry statistics (31 entries), 20 have expected values, and all 28 have criteria. One claim, the Fig 6C model, uses no recorded data (`data: elsewhere`, pointing to the model notebook).

**Details the paper leaves open, and the readings named:**
- **Command projection for correlations:** integrated PC1 of the derivatives, or PC1 of ΔF/F.
- **Fig 1B:** the statistic is 77.32 in the legend and 124.14 in Table S2; either counts. How the turn angle is measured is unstated; I read it as the heading change across the turn, dorsal positive.
- **Fig 2J:** the code's peak-interval ratios, or the legend's state durations over each worm's mean headswing period.
- **Fig 3C:** each neuron's average as a row (code), or each trial as a row.
- **Fig 3E–F:** every stimulation onset in the forward state, or the last one only. Also run with and without the paper's manual trial curation.
- **Fig 3H phase:** the phase of the headswing projection's derivative, or of the projection itself.
- **Fig 4 sine fits:** smoothing width, forward window and frequency bounds are read from the code's diagram and filters.
- **Fig 5K exponential:** time in seconds, or time scaled to each reversal.
- **Fig S4A trial set:** correctly predicted trials (Results), or turns toward the stimulated side (legend).
- **Fig S6A test:** uncorrected χ² as the paper's test, Fisher's exact as a variant.
- **Thresholds I chose where the paper gives none** (each marked as a choice in the file): the 90% share of recordings, the 0.25 window around integer ratios, the 0.54 chance-band edge, and the 5 s cutoff for an immediate reversal end when not using the paper's manual labels.

**Missing from the paper and its code:**
- **Code not in the repository:** the code that made the Fig 4 sine fits, the phase and feature columns used in Fig 3H–J, the Fig 5K exponential fit, and the Fig S4A analysis.
- **Labels only in the Zenodo tables (17353307), not in the dataset:** the manual trial curation, the decoder outcomes, and the halt/continue labels. Each affected criterion gives a reading that works without them.
- **Numbers typed into the notebooks:** Figure 1B's turn counts and the Fig 5I/5J/5M decoder accuracies are entered by hand.
- **Fig 1B data:** these come from freely crawling recordings, and the dandiset's description (whole-brain imaging) may not include them.
