I wrote `claims/brondi-2020.yaml`. The quote checker passes: 37 claims, 37 quotes, 116 statistical values, 0 problems. The file has no plain scalars containing ": ", no em dashes and no "rather". Nothing was committed.

**Text read.** I read the version of record: the open-access JATS text from Europe PMC (PMC7043026), with the main text, STAR Methods and the legends of Figures 1 to 7. I also read the Supplemental Information, Document S1 (legends of Figures S1 to S9), which is in the same `.txt` file after the main text. Document S2 is the article plus the supplement and added nothing. No figure page was opened, because no PDF renderer was available, so no number is read from a figure.

**Code.** The paper links none. It says data and code are "available from the corresponding author on request", so every method detail is cited to the Methods, the legends or the supplement.

**Claims.**
- **Coverage:** 37 claims, all with quotes and none needing `inferred`. They cover pixel SNR and ROI selection (Fig 2), stability and precision of the trajectories (S2, S4, S5), acquisition rate (S6), motion artifacts and pixel reassignment (Fig 3), neuropil (Fig 4), SNR, responsive cells and single-AP accuracy (Fig 5, S7), photodamage, ensemble and event rates (Fig 6, Fig 7, S8), NMF modules and sparseness (S9), SVM decoding and expression (S1).
- **Statistics:** 30 claims carry them, 116 p-values in all.
- **Expected values:** 17 claims have them. The tolerance is the paper's stated SD, or 10% where no spread is given.
- **Criteria:** 33 claims have one. Five are claims of absence, judged on the paper's own test: the Fig 3F X direction, scan duration, photodamage, and the raster 30 Hz against SLS 30 Hz comparison in Fig 5H, plus the pixel count, judged on the paper's F-test.

**Details the paper leaves open, with the readings named:**
- **SNR trace (detail S):** raw fluorescence or dF/F0 after neuropil subtraction, and for SLS, which of the three neuropil strategies (global, local or weighted ROI PC1).
- **Event rise time (detail T):** "compatible with GCaMP6s" has no number. The readings, chosen here, are at most 0.5 s and at most 1 s.
- **Ensembles (detail E):** the 3 SD is that of the NMF trace or CaImAn's noise estimate. The rate counts every frame above threshold, or each run of frames once.
- **Downsampling for ensembles:** 0.5 s bins for both methods, or SLS binned to the raster frame period.
- **ROI SNR curve (Fig 2E):** the mean of ranked pixel SNRs cannot peak, so it is read as the Methods' ROI SNR. Two noise terms are named.
- **Single-AP accuracy:** the Methods state the ratio upside down (APs over events). Readings are the fraction of APs with an event (with 1 s and 2 s windows) or the ratio as printed.
- **Responsive fraction:** per cell across stimuli, or per FOV.
- **Neuropil scaling:** what the 0.7 multiplies, since an SVD time vector has arbitrary scale.
- **Sparseness formula:** as printed it cannot equal 1 for a single ROI. Readings are Σw²/(Σw)², or weights scaled to a maximum of 1.
- **Uniform reference in the KS test (Fig 2C).**
- **Random-pixel control (Fig 3F).**
- **Normalization of small-event amplitude, and the percentile pool that defines "small".**
- **NMF input normalization.**
- **SVM:** the stimulus frames, input trace, train/test split and kernel.
- **"Strong" correlation (Fig 4C/D):** no number given.
- **Legend inconsistency (Fig 4C):** the legend compares surround 3 against 4 although the panel spans 0 to 3.
- **Downsampling method (S7):** regular or random removal.
- **Smaller items:** the Fig 3B AR(2) fitting, the pairing in the duration test, the noise level in S5, and the running state in Fig 3A.

**Missing for some claims.**
- **Hand-drawn ROIs and boxes:** the manual Fiji ROIs and the hand-placed segmentation boxes (Figs 2B and 2E, and the manual-ROI comparison) are not described as deposited. They would have to be redrawn by hand, which is stated as an assumption.
- **Raster data:** the archive says it holds only "an example of a raster acquisition", so most SLS-against-raster comparisons (Figs 5D/E, 6, 7, S8, S9) may not be testable.
- **Calibration and histology data:** the galvo signals, pollen grain, fluorescent grid, cortical slice and histology (S1, S4 to S6) are probably not in the dataset.
