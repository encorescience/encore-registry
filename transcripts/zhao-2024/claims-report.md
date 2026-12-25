I wrote `claims/zhao-2024.yaml`, and the quote checker reports 0 problems. A second reader still has to check it. I did not commit it or look at any data files.

**Text read**
- **Paper:** I read the version of record from Europe PMC (PMC11263694), with the Methods, legends and Tables 1 and 2.
- **Fetched from the publisher:** `paper/` has no PDF, so I viewed Figures 2 to 7 online. I also read the Reporting Summary, which is the only supplementary file.
- **Correction (8 August 2024):** it adds only a grant number.
- **Code:** the paper links none; the Reporting Summary names only Matlab R2021b.

**Claims**

| | Count |
|---|---|
| Claims | 34 |
| With quotes | 34 |
| With statistics | 19 (29 values) |
| With criteria | 34 |
| With expected values | 7 |

**Details the paper leaves open, and the readings named**
- **HMM time step:** 0.5 s, or about 7 s, which the printed dwell times and transition probabilities imply.
- **Accelerometer signal:** norm of the sample-to-sample change, or SD of the norm within each step.
- **Low-likelihood tracking frames:** kept, or interpolated.
- **Dwell time:** from the transition matrix, or from Viterbi run lengths.
- **ANOVA groups for the transitions:** per starting state or only the pair compared, or all nine together.
- **Test for animal 1777's Lo/Hi symbol:** ANOVA with Tukey's test, or a t test.
- **Overlap with manual scoring:** by time or by epochs, and over HMM time or behaviour time.
- **Power in dB:** converted after averaging, or before.
- **t tests in Fig. 4:** paired, or two-sample. The delta test (Fig. 6b) is unnamed, and "active" states are pooled or tested separately.
- **Granger causality:** band-averaged spectral, or time-domain on filtered LFP. The unit of the Wilcoxon test and how sessions combine are also open.
- **Gamma and delta amplitude in µV:** Hilbert, or FFT. For Fig. 5c, epochs are weighted equally or by time.
- **Bimodality coefficient:** sleep epochs or all epochs, with or without small-sample correction.
- **High-delta percentage (Fig. 6f):** mean over sessions, or epochs pooled.
- **Delta-gamma coupling:** amplitude or power, mean or sum per phase, and filtering before or after selecting states.
- **Standard choices:** post hoc tests, filter order, phase bins and the 5/9 bimodality cut-off, none of which the paper gives.

**Missing from the paper**
- Example sessions are not identified.
- There are no exact P values for high-gamma power, delta power, coupling or preferred angle.
- There is no test for the two Granger statements in the Discussion (VP and AC in both directions, MD to VP over the reverse).

**Inconsistencies in the paper, noted in the file**
- The Fig. 7 legend letters do not match the image.
- The thick AC/VP arrow in Fig. 4f points opposite to the text and Fig. 4g.
- The Reporting Summary gives N=4 animals; the paper says three.
- For DMN behaviours, the text orders VP before MD in preferred angle, but Fig. 7g does not mark that pair as different.
