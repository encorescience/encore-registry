**Checker result:** `claims/sorensen-2026.yaml: 72 claims, 72 quotes, 35 statistical values, 0 problems` (it was 70 claims and 0 problems before my edits).

I checked the claims against the full paper text. I checked most of the criteria that cite code against the scripts at the cited commit and ipfx 1.0.2. I did not look at the dataset, and I found no wrong quotes, statistics or expected values.

**The file is ready for an attempt** (`ready: true`, recorded under `checks`). Nothing was committed, and no claim ids changed.

## Changes
- **`ed15e-activity-genes-higher-patchseq`**: the criterion said the paper gives no number for a consistent change and set six of eight subclasses. The code sets seven of eight with a differential expression test, so the criterion now follows it.
- **`t-types-map-to-single-met-type`**: the statement called L5 ET Chrna6 nearly one to one. The paper says that MET-type is composed of a single T-type. Statement, source and criterion are corrected.
- **`et2-hypothalamus`**: now says "tend to", as the paper does.
- **`ed8d-local-axon-classifier`**: added the 32% undersampling of L6 CT-2 cells and the feature sampling setting, both from the script.
- **`ed16a`, `ed16c`, `ed16d`, `ed16f`, `fig6a`, `fig6c` (LGd-co and LP)**: added the regions the code leaves out.
- **`fig5c`, `fig5e`, `fig5g`, `fig5i`**: added that the fits leave out diameter and surface area features.
- **`fig2j-car3-ion-channels`**: named the pooled reference comparison, and where the script differs from the Methods.
- **`ed10-car3-more-contralateral-axon`**: added the denominator of the axon fraction.
- **`ephys-62-spcs`**: added the components kept per category, which sum to 62.
- **`it-axon-fraction-in-visp`**: noted the paper's inconsistency about where L6 IT-3 is found.
- **Header**: added the time constant fit limit and the sag averaging windows.
- **New claims**: `fig3j-et1-et3-ion-channels` and `fig6c-l5et-subcortical-latent-factors`. Both are findings in the Results that had no claim.

## Still open
- **Limits set by the reader:** several criteria use limits the paper does not give, such as 100 spikes/s for a burst. Each is labelled, and outcomes that turn on one rest on an assumption.
- **Untested trends:** where the paper names no test, some criteria accept one reading and others require all.
- **Sweep selection:** neither the text nor the code settles which sweeps entered the feature table. The two readings in the header stand.
- **Missing table:** Supplementary Table 4 was not supplied. The types behind two sets of Dunn tests, and the pair behind the hypothalamus P value, are therefore unknown.
- **Paper's own counts disagree:** 1,053 against 1,090 inferred labels, and 140 + 202 whole neurons against 341.
- **No claim for smaller findings:** these include the morphology UMAPs, Extended Data Fig. 16e, and Figures 6b and 6d.
