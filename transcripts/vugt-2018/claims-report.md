I wrote `claims/vugt-2018.yaml`. The quote checker (`tools/claims_check.py`) passes it with 0 problems: 24 claims, 24 quotes and 17 statistical values found in the text. Nothing is committed.

**Text read:** the version of record of the Science paper, from the Amsterdam UMC repository PDF, plus its supplementary PDF (Materials and Methods, Table S1, Figs. S1 to S9). Two parts of the supplement were not supplied: Matlab files S1 and S2 (the model code, `Model_5_Areas.m` and `sigmoid.m`) and Instruction files S1 and S2. No analysis code was read. The paper says its code is curated with the data on the Human Brain Project platform, which is this dataset, and the protocol does not let the reader open the dataset's files.

**Claims:** 24, all with quotes. 17 carry statistics, 13 have expected values, and all 24 have criteria. They cover:
- recording counts, contrast thresholds and false-alarm rates;
- Fig. 1E, contrast response;
- Fig. 2, hits against misses (early and late windows), the miss fractions for V1/V4 and V4/dlPFC, easy misses against difficult hits, consistency across monkeys (fig. S4), and false-alarm activity before the saccade and before the stimulus;
- Fig. 3, prestimulus activity and choice-probability AUROCs, the combined prestimulus measures J, B and S, and the J quintiles;
- Fig. 4, the V4 response to V1 microstimulation, hits against misses, the miss fraction, and the phosphene thresholds and pair counts;
- the model. This one is marked `data: elsewhere`, pointing to Matlab files S1 and S2.

**Details the paper leaves open, with the readings named:**
- **Psychometric function** behind the two contrast thresholds (40% and 80% accuracy): fitted logistic, fitted Weibull, or linear interpolation.
- **"Peak" of the normalizing response:** raw maximum in 0 to 150 ms, or after the 40 ms smoothing used in Fig. 3C. Window activity is read as the mean over the window, with the window peak as the other reading.
- **Miss fraction of an area:** mean of per-site ratios, or ratio of across-site means.
- **Sites with too few trials:** dropped per category or from all categories.
- **Fig. 1E t tests:** paired or unpaired, and which pairs of categories.
- **V1 against V4 difficult t test:** the printed df of 46 does not match 27 + 26 − 2 = 51, so pooled-variance and Welch are both named.
- **Prestimulus false-alarm activity:** how raw prestimulus MUA is scaled (texture peak, or z-score per site).
- **AUROC aggregation:** mean of session AUROCs, or trials pooled across sessions. Also whether single-marker AUROCs are contrast-balanced.
- **Genetic algorithm settings** for J, B and S: Matlab `ga` defaults named as the standard choice. Whether B's training trials are balanced.
- **S bound:** whether the shuffled-null limit is the null's mean or its 95th percentile.
- **J quintiles:** within session or pooled.
- **Tests behind two microstimulation results:** the current effect (Fig. 4C) and the miss-fraction t tests (Fig. 4E). For Fig. 4E: between successive categories, or each category against 100%.
- **Alpha band:** 10–15 Hz in the Methods but 5–15 Hz in the Fig. 3A legend. The Methods band is used and the legend band is a variant.

**Missing for a claim:** the model claim needs Matlab files S1 and S2, which were not supplied. The paper gives no test for the claims on easy misses against difficult hits, consistency across monkeys, the J/B/S quintile activity, and the model, so their criteria compare directions or means.
