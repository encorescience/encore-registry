I wrote `claims/aimon-2019.yaml`. The quote checker passes it: 27 claims, 27 quotes, 0 problems. Nothing is committed.

**Text read:** the version of record (PMC6395010), as flattened JATS XML. That covers the main text, Methods, the Fig 1 to 8 legends and the legends of S1 to S29 Figs and S1 to S7 Movies. The supplementary figure images, the movies and S1 Data (the xlsx of underlying numbers) were not supplied. Since no claim depends on a value found only in those files, I went ahead. No PDF was supplied.

**Code read:** github.com/sophie63/FlyLFM at commit bd25fcf. It settles several details the Methods leave out:
- **Behaviour classes:** walk, groom and rest are defined by thresholds on the behaviour columns (`AverageDifferencesMaps.m`).
- **Turning components:** each component is regressed on z-scored left and right regressors, and those with a coefficient above 0.85 of the largest are kept (`100106_for_turning_components.ipynb`).
- **Lag:** the peak of `np.correlate` between two component time series.
- **Component filter:** fewer than 5 regions, fewer than 200 objects, plus a hand pass (`972Large_FlyLFMpaperOdorLight.ipynb`).

**Claims:** 27, all with quotes.
- **Statistics:** none. The paper reports no statistical test, only means with SD or SEM, counts and medians.
- **Expected values:** 13 claims have them (PSF ranges, photobleaching, R² for walking in 6 pan-neuronal flies and in the Cha-Gal4 fly, turning R, the 68 ms and 80 ms lags, component counts, S25 spectra, S28 counts, two-photon counts, 4 of 5 grooming flies). Where the paper gives an SD or SEM I used it as the tolerance; otherwise 10%.
- **Criteria:** 25 claims have one. The two-photon claim is settled by its numbers alone, and the PSF claim also has a criterion.
- **Data elsewhere:** two claims. The PSF beads are in S1 Data. The two-photon data are from reference 26, Mann and colleagues.

**Details the paper leaves open, and the readings named:**
- **Walking regressor for the global ΔF/F R² (0.37, and 0.49 for Cha-Gal4):** the hand-annotated walk column, the ball forward speed, or the sum of the ball columns. Which flies make up N = 6 is also not said.
- **Photobleaching:** the 30 s counted from the first frame or from 5 s (after the discarded seconds), and the intensity as one frame or a 1 s mean. Which recordings make up N = 12 and N = 6 is also not said.
- **Component counts (N = 12 and N = 6):** the deposited components or the automatic filter alone, and all GCaMP6 flies or only those with stimuli.
- **Turning components:** the 0.85 rule, or the top component of each shape per side.
- **Stimulus onset regressor:** a single onset sample or the whole on-period, and ΔF/F or the preprocessed values.
- **S25 spectra:** squared FFT or a multitaper estimate, with or without differencing the series, and which fly of that genotype is meant.
- **Behaviour columns:** the code takes columns 1 and 2 as left and right, but the data description puts forward speed in column 1, right in 2 and left in 3. The criterion uses the data description, with the code's version as a variant.
- **Qualitative claims:** the paper gives no measure for "global scale", "local", "antisymmetric", "similar", "spontaneously active", "switches" or "spike-like". For these I fixed counts or thresholds in the criteria and labelled each as my choice, not the paper's. This covers 10 of 12 regions, the top 3 small regions, sign opposition between hemispheres, the Spearman correlation or same-top-region test, the 0.1 correlation threshold (borrowed from S14B), and the step and transient detectors.

**Missing from the paper:**
- **References:** the reference list is empty in the extracted text, so reference 26 and where its data live cannot be identified.
- **Supplementary files:** S1 Data and the supplementary figure images were not supplied.
- **Code:** it does not contain the global R² computation, the photobleaching percentages, the S14 onset correlations or the S25 spectra. Those details are recorded as open in the criteria.
- **A count conflict:** the grooming result says 4 of 5 flies in the text, but S8 Fig has N = 4.
