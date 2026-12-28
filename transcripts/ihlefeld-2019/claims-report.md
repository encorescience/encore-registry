I wrote `claims/ihlefeld-2019.yaml` and the quote checker passes it with 0 problems. Nothing is committed.

**Text read.** I read the version of record from Europe PMC (PMC6802950, open-access JATS): main text, figure legends, Tables 1 and 2, and the Methods. The paper has no supplement and no PDF was supplied. Equation 1, the NLME model all the coefficient claims rest on, was dropped from the flattened `.txt`. I recovered it from the same Europe PMC JATS XML and wrote it into the opening comment.

**Code.** The paper links no repository. Its Matlab models and R statistical model are deposited inside the dataset under test (Dryad t8c381f), which readers may not open, so I read no code. Where a criterion leaves a detail open, the author should follow that deposited code if it settles it.

**Claims.**
- 18 claims, all with criteria.
- 17 have quotes. The one without is the experiment 1 intercept, which appears only in Table 1, so it has an `inferred` note.
- 10 have statistics: the NLME fixed-effect t-tests for both experiments (ITD slope, intensity on laterality, audibility, intensity on slope, intercept).
- What they cover: the two model predictions in Figure 1 (`data: with_inputs`), the training criterion (10 of 12 listeners), the design and trial counts, the medial-bias trends in Figures 2C and 2D, variance explained (80.6% and 80.4%), and each Table 1 and 2 coefficient with its t-value.
- Two claims are of absence: experiment 1 shows no effect of intensity on slope (p = 0.14) and no intercept bias (p = 0.11).

**Details the paper leaves open, with the readings named:**
- **O1, scaling.** ITD and intensity are divided by the SD over trials (R `scale()`) or over the distinct stimulus values with n−1. This changes the size of the coefficients. The text does not say whether PTA (the pure-tone threshold covariate) is scaled; unscaled is the main reading, centred or z-scored are variants.
- **O2, intensity units.** Nominal dB SL (5 to 25) is the only per-trial value the paper gives.
- **O3, asymptote term.** Equation 1 as printed has no fixed term in its numerator besides PTA and intensity. The readings are the equation as printed, or with a fixed αy0 added.
- **O4, variance explained.** Squared correlation or 1 − SSres/SStot, on trials or on listener-by-condition means.
- **Training values.** The failed listeners' "R² = 0.84, 0.87" can be read as r or r². Pairs can enter as 22 runs or as 11 ITD means.
- **Model claims.** The Figure 1 inset compares to 80 dB SPL, but the labelled-line model is simulated only at 10 to 70 dB; the readings are 70 dB or 80 dB if the code simulates it. The paper gives no test for "does not change" or "decreases", so the criteria name readings (a Spearman trend, or a margin in standard errors). Seeds are a standard choice.

**Missing from the paper that a claim needed.** Exact values exist only in Tables 1 and 2; Figures 1 and 2 report no numbers. The training data and audiograms (needed for the PTA covariate and the training claim) are covered only by "all raw data", so whether the deposit holds them is for the author to find.
