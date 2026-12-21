**Round-2 verification: Baker et al. (2024), attempt baker-2024-01**

**1. Outcomes**

The claims file has 20 claims and the attempt record has 20 outcomes. I agree with all 20 as stated:

- **Reproduced (14):** trial-counts, fig3, fig4a summation, fig4a dipper pattern, fig4bc summation, facilitation and handle slopes, fig4bc dichoptic masking, fig5h, fig6, fig6b, summation range, table1-simplex-fits, fig7, table1-m-range, fig8-swan.
- **fig8-cross-pathway-weights:** reproduced, marked `seed_sensitive`.
- **Partially reproduced:** fig5, table1-simplex-s-exponents (`seed_sensitive`), figa3.
- **Not reproduced:** fig4def.

Notes on individual outcomes:
- **table1-simplex-s-exponents.** The criterion defines only "reproduced". Partial is a fair call: at the claim's seed two of three values are within tolerance and the order holds (main cell 61).
- **fig8-cross-pathway-weights.** Reproduced follows the criterion's procedure, which fixes the parameters from the fig7 seed. But with the parameters from one of the other four Experiment 1 seeds (875282985) the claim fails: wRgB is 0.62 and reading (a) fails (Bayes cell 24). The `seed_sensitive` flag and the README's "depends on the Experiment 1 seed" are therefore needed, and they are present.

No outcome rests on `assumed: true`. The record has none; the two earlier assumptions (reading (b) for fig5 and for figa3) were withdrawn.

**Possible misreading of the paper in the claims file (reported, not corrected):** fig4def. The paper says slopes "reduced to around β = 1.3 (Foley & Legge, 1981; Meese, Georgeson, & Baker, 2006)". That 1.3 comes with citations, so it may be the literature's typical value rather than a measured one. The claims file treats it as a measured value with a ±0.13 tolerance, which is part of why the claim fails.

**2. Sentences the outputs do not support**

- **Main cell 50 (fig6 result):** "the monocular and binocular thresholds converge (4.48 dB apart at detection, -0.47 dB at the highest pedestal)". Cell 49 prints 3.41 dB at detection for discs; 4.48 is the achromatic value. The attempt record's fig6 notes give the right 3.41.
- **Attempt record, fig4a-achromatic-summation deviation:** "one point (P3, S-(L+M), dichoptic, 2% pedestal) differs by 2.68 dB". Cell 16 locates the point at index (2,2,3,3), which is pedestal level 3. In `dipper_arrays` that is the fourth level, 4% of maximum, not 2%.
- **Attempt record, table1-simplex-fits notes:** "The port of the code's error function returns the deposited simplexfits.RData error exactly … (checked while preparing, not run in the notebook)". No output shows this, and cell 3 lists simplexfits.RData as "not read".
- **Attempt record, fig4def notes ("The slopes fitted here match those the code deposited (median difference 0.007 dB)") and main cell 65 summary:** both leave out that cell 16 shows the largest Experiment 1 slope difference is 14.41 dB, at the same P3 S-(L+M) dichoptic point. That point is not used by any slope reading, so no outcome changes.
- **Finding 3:** "reach the same RMSE (1.453 to 1.497 dB …)" and "rests on one of many equivalent fits". The best RMSEs differ by up to 0.044 dB, and only 1 to 6 of 100 starts reach the per-seed best (cells 58, 63). That fits an optimiser that does not converge at least as well as a flat error surface. "Not determined by the data" is stronger than the outputs show.
- **Bayes cell 0:** "Every fit is run under the claim's seed and four more". The achromatic refit, the condition-9 variant and the six fixed-parameter variants run at one seed only (cells 13, 22, 24).
- **README:**
  - The stated run times (about 8 and about 30 minutes) differ from the printed 11.2 and 41.9 minutes (main cell 66, Bayes cell 31).
  - table1-simplex-s-exponents is not marked as seed-dependent, although the record flags it `seed_sensitive`.

Everything else I checked matches the printed outputs: the other "**Result:**" cells, both Summary sections, the rest of the README and the rest of the record's notes.

The verifications block states my round-1 reasons faithfully, nearly word for word, with problems 1 to 8 attached to the right claims. My "What I could not check" items appear only in the `reviewed` text.

**3. Round-1 points**

Resolved:
- **Problem 1 (S-(L+M) simplex fit):** the fit on the deposited thresholds separates the seed from the psignifit version (cell 63).
- **Problem 2 (fig5 reading (a)):** the deposited thdelev shows reading (a) fails there too (cell 43), and the outcome is now partial.
- **Problem 3 (achromatic Bayesian fit):** the achromatic refit converges (Bayes cell 13), and the fig8 sensitivity runs were added (cell 24).
- **Problem 4 (sampling size):** kept as a recorded deviation.
- **Problems 5 to 8:** fixed (main cells 13 and 16, the docstring in `dippers.py`, Bayes cell 28).
- **Port fidelity:** the Stan chunks are now printed (Bayes cell 9). Checked against `bayes.py`, the bounds, priors, likelihood, conditions and the condition-9 S/q swap all match.

Remaining, bearing on a conclusion:
- **fig8:** under one of the four alternative Experiment 1 seeds the outcome would be not reproduced. That variant had 542 divergent transitions, and the diagnostics of the Experiment 1 fits at the other seeds are never printed. So it is open whether the 0.62 comes from a poorly mixed Experiment 1 fit or from real sensitivity.
- **table1-simplex-s-exponents:** whether pracma's Nelder–Mead would behave like scipy's is untested. Finding 3's identifiability wording goes beyond the evidence (see section 2).
- **table1-m-range:** the simplex m values are printed for one seed only; only the S-(L+M) m is shown across seeds (1.03 to 1.15, still within tolerance).

**4. Critical findings**

No finding in the record is rated `critical`. Finding 1 (undocumented codes, minor) is shown by main cell 12, and minor is right. Findings 2 to 5 carry no severity and name no cell. None of them describes data that are wrong, so none would be critical.
