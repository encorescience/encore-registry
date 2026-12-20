I wrote `claims/crandall-2026.yaml` with 20 claims, and the quote checker passes with no problems. Nothing is committed.

**Text read:** the version of record, open access through Europe PMC (PMC13376922): main text, figure legends, Tables 1 to 3, Methods, and data and code availability. All three supplements were there:
- the Supplementary Information, 169 pages, as text only (its PDF was too large to store);
- the description of additional files;
- Supplementary Data 1 (an xlsx of statistics).

There was no PDF of the main article, so I did not see Figures 1 to 6. The numbers the claims test are all printed in the text, Table 3 or the supplement. The supplement numbers some figures one higher than the published article (its "Fig. 5" is the published Fig. 4).

**Code:** none to read. The paper says its code is under a pending patent and not public, so every method in the criteria comes from the Methods and the Supplementary Information.

**Counts:**
- 20 claims, all 20 with quotes.
- 6 claims carry statistics (14 values, all linear-regression r² with p < 0.001).
- 17 have expected values and 17 have criteria.
- One claim uses data held elsewhere: the Graphene-HGCPT results, which are on PhysioNet v1.0.0.

**What the dataset can test:**
- The design of the two synthetic datasets built from PulseDB: the source cohort, the 100k-period selection with its 90k/10k split, and the biological-variability sets.
- Two direct forward-model checks: hematocrit against mean conductivity (Fig. 2b iv), and which parameters change the resistance shape versus its mean (Fig. 3e).
- The BioZ covariance with SBP versus DBP (about 10 times larger) and the systolic versus diastolic BioZ spread (about 9 times larger).
- The linear-regression and MLP baselines (Supplementary Table 12).
- The sPINN results on the synthetic data (Fig. 4 and Table 3). Testing these means retraining the model.

The other claims are the clinical Group 1 and Group 2 results, the red-blood-cell simulation, the finite-element simulation and the watch precision bench test. None of their data are public.

**Details the paper leaves open, and the readings named:**
- **O1, train/test split:** a random split over periods, or a 90/10 split within each subject. Methods says both in different places.
- **O2, how SBP and DBP are taken from a waveform:** its maximum and minimum, or the prediction at the times of the reference maximum and minimum.
- **O3, sPINN sizes:** the paper gives the outline and the parameter counts (376,486 and 379,486), but not kernel sizes, channels, layer widths, batch and collocation counts, the characteristic velocity or scheduler settings. These are recorded as assumptions, and the sPINN outcomes rest on them.
- **O4, velocity reference:** it comes from the forward fluid model. If the dataset holds no velocities, that reference cannot be recomputed without the model's code.
- **O5, Table 3 aggregation over the seven biological-variability test sets:** the test periods pooled, or the mean of the seven per-set values. The printed r² values equal the means of the per-set values.
- **O6, covariance and variance claims:**
  - Covariance: which set (biological-variability training set, the seven test sets pooled, or the nominal set); each waveform as stored or with its mean removed; mohm or ohm.
  - Variance: per-waveform mean or the set-wide mean waveform removed; variance or SD. The printed values give a ratio of 8.0 while the text says about 9, so the ratio criterion accepts 7.2 to 9.9.
- **O7, spread of the parameter draws:** "three SD leave the interval" is read as (max − min)/6, or the nearer or farther distance from nominal to a bound divided by 3.
- **O8, baselines:** sklearn MLP settings beyond the five 100-unit layers are taken as defaults; inputs and outputs unscaled or standardized.
- **Adapting the sensitivity analyses:** the paper perturbs one parameter with the BP fixed, but the dataset varies the parameter across different BP periods. The readings are a rank correlation, and the same after removing the effect of mean BP.

**Missing from the paper:**
- No analysis code.
- Two inconsistencies, both recorded in the claims: Methods gives 2,423 participants, Supplementary Table 9 gives 2,265 subjects for the selected set; and the biological-variability training row of Supplementary Table 10 lists 50 phase-2 epochs although the model was trained in phase 3 only.
- The experimental data needed for the Supplementary Fig. 20 comparison are not public.
- Brachial BP and plasma conductivity are not varied in the dataset, so those parts of the Fig. 3e claim cannot be tested.
