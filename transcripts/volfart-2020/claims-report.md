I wrote `claims/volfart-2020.yaml`. The checker passes it with 0 problems: every quote and all 64 statistical values were found in the text.

**Text read**
- **Paper:** the version of record (PubMed Central XML, PMC7159237), with main text, Methods and the S1 to S9 Fig legends. The article has no other supplement.
- **Figures:** no PDF was supplied, so no figure was opened and no number comes from one.
- **Code:** the paper links no analysis script, only its toolbox, Letswave. I read the baseline, FFT and segmenting functions of Letswave 5 (d56679cf) and the baseline function of Letswave 6 (7932ccfd). They settle the type of standard deviation, how extreme bins are dropped and how amplitude is scaled. They do not hold the bin settings the authors used.

**Claims:** 39 in total. All 39 have quotes, 29 have statistics, 38 have criteria and 14 have expected values. The one without a criterion (Experiment 1 task accuracy and face recognition) is settled by its expected values.

**Details the paper leaves open, with the readings named**
- **Baseline bins (scalp):** bins 2 to 11 or 2 to 12 on each side, before the two extremes are dropped.
- **Z-score bins (scalp):** bins 1 to 11 or 2 to 12 on each side.
- **Averaging over identities:** all sequences together before the FFT, or per identity with the spectra averaged after.
- **Artifact handling:** the participants corrected by ICA, the components removed and the interpolated channels are not named. The readings are the deposited data as they are if already preprocessed; otherwise no correction, or ICA above the 0.15 blinks per second threshold.
- **Noise level:** taken on the summed harmonics or around 0.571 Hz alone. For scalp data, it is averaged over participants or taken from the grand average.
- **Noise tests:** not named for Experiment 2a or the intracerebral data. For 2a, the unpaired test over electrodes decides and a paired one is shown. For the intracerebral contacts, a one-way ANOVA decides.
- **Left-right post hoc tests:** Bonferroni over one pair or over three conditions.
- **Scalp post hoc p-values (Friedman test):** the paper does not say if they are adjusted. The adjusted ones decide and the raw ones are shown.
- **68% and 80% shares:** ratio of group means, or mean of individual ratios.
- **Experiment 2a base harmonics:** all channels, or the two regions of interest.
- **Intracerebral task ANOVA:** its degrees of freedom imply nine units, not seven patients. The readings are one value per patient, or per patient and session.

The paper shows two scalp maps without a test, so I judged them on its own regions of interest. That pass rule is my reading. The paper does not define "±", so all nonzero tolerances are 10%.

**Inconsistencies in the paper, recorded in the file**
- F(2,38) = 5.996 is printed with p < 0.001 and d = 2.27, but that F gives p = 0.0055. The criterion rests on the tests' significance, not on the printed F.
- The posterior temporal contacts are said to come from 7 participants in the Results and 4 in the Methods.
- The S2 Fig legend swaps the left and right electrode labels.

**Missing from the paper**
- Anatomical labels for all contacts, including the 26 behind the 3/26 share. That claim and the contact counts depend on labels in the deposit.
- A list of the 12 adjacent contacts used in the noise comparison.
- The time window in which a key press counts as a detection.
