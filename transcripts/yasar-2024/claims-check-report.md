`claims/yasar-2024.yaml` is ready for an attempt, and the `checks` entry has `ready: true`.

**Checker:** `claims/yasar-2024.yaml: 40 claims, 37 quotes, 13 statistical values, 0 problems`

I checked it against the full text, the supplement, and the paper's code at the commit the header names. The main figures are not under `paper/`, so I did not see them. No dataset data was opened, and nothing was committed or pushed.

**Changes by claim**
- **`interareal-ensembles-silent-for-weeks`**: new. The Abstract states this finding and no claim covered it.
- **`fig4d-snr-over-weeks`**:
  - The statement said the SNR "held between" two values. It now gives the paper's four time points.
  - I added a second reading of "first week" (days 1 to 6), because the printed n of 95 fits poorly with days 7 to 13.
  - I dropped the variant of one value per unit and week, because the paper's n of 486 exceeds its 445 single units.
- **`fig4d-yield-cortex`, `fig4d-yield-hippocampus`**: I removed the reading that counts single units only. The printed counts reach 530 units in one week, more than the 445 single units in total.
- **`fig4c-impedance-course`**: the stability bound now uses the same baseline day as the printed ratios. I also added a missing dependency.
- **`suppfig4a-snr-single-vs-multi`**: tolerances on the means are now twice the printed s.e.m. The definition of multi-units is stated.
- **`suppfig5a-waveform-correlation`** (and `suppfig5b-smd`, which uses its pairs): added three details from the code that affect the values.
  - Pairs are taken within a bundle.
  - Waveforms are filled on 7 contacts only, with zeros elsewhere.
  - Zero correlations are dropped.
- **`fig5b-member-firing`**: the smoothing was misdescribed. The code averages over about 90 ms and does not apply a 5 ms Gaussian.
- **`fig4f-mouse-units-tracked`**: days must come from the session labels. The script's pairing by position cannot give the printed 277 days.
- **`suppfig9c-mouse-snr`**: removed a condition found in neither the paper nor the code.
- **Smaller fixes**:
  - Claims: `fig5c-silent-then-reactivated`, `suppfig9a-mouse-impedance`, `snr-vs-state-of-the-art`, `fig5a-ensemble-composition`, `fig3a-laminar-order` and `fig3a-cell-attached`.
  - Header notes: D4, O1 and O6 (new).

Some untouched criteria also appear in the diff because their lines were rewrapped.

**Still open**
- "Stable" has no test or threshold in the paper, so four stability claims rest on bounds taken from its own printed or drawn values.
- The samples used in the Kolmogorov-Smirnov tests of Fig. 4g are not stated, and `fig4g-no-glial-reaction` rests on the reading chosen.
- The paper gives no measure for laminar similarity, theta rhythm, head-direction tuning, "primarily", "several days" or "weeks".
- The script behind the Mahalanobis distances is not in the repository, so the covariance it used is unknown.
- The text says same-unit correlations are "lower", which contradicts its own medians. The claims follow the medians.
