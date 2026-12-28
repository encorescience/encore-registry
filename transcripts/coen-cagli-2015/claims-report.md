I've written `claims/coen-cagli-2015.yaml`. The quote checker reports 25 claims, 25 quotes, 40 statistical values and 0 problems. Nothing is committed.

**What I read**
- The accepted author manuscript (PMC4624479, NIHMS721927): main text, Methods and figure legends. I did not read the version of record.
- Supplement 1 (.doc): Supplementary Figures 1 to 7.
- Supplement 2 (PDF): Supplementary Table 1 and Supplementary Modeling 1 and 2.
- Supplement 3: the reporting checklist, which gives the test and n for each figure.
- The paper links no code. The checklist says "The custom code can be provided upon request", so every method in the criteria comes from the text. The only link in the supplement is the natural-image database used to train the Bayesian homogeneity model (Schwartz lab `standard.zip`).

**Claims**
- All 25 have quotes and criteria; none needed an `inferred` note. 17 claims carry statistics, 40 values in all.
- The claims cover:
  - Fig. 1: mean suppression ratio 0.71, correlation with gratings ρ 0.42, normalized ratio 1.48, and 91.5% of significant cases weaker than gratings.
  - Selection of the 126 surround-modulated neurons.
  - Standard model prediction quality 0.53.
  - Surround drive (Fig. 3a and 3b).
  - Flexible model 0.69 against 0.53, and the tertile split.
  - Homogeneous images more suppressive: Fig. 6a and 6b, and 32% against 17%.
  - Fig. 7c, 7d and 7e.
  - Supplementary Table 1, and Supplementary Figs 1, 2a, 2c, 3, 5, 6 and 7.
  - The heuristic from Supplementary Modeling.
- One claim (filters chosen from gratings) is `with_inputs` and one (the heuristic) is `elsewhere`, because both need the model trained on that outside database. The rest use the dataset.

**Details the paper leaves open, and the readings I named**
- **Response criterion:** which SD is meant by "1 SD above spontaneous". Either the SD of the spontaneous rate or the SD of the small-image response.
- **Zero large-image response** (the ratio's log is undefined): drop those cases, or set the rate to 0.5 spikes/s.
- **Geometric mean:** over neurons, or over all neuron-and-image cases pooled.
- **Which grating gives the grating ratio:** the size series has no 1° size. Either the 1° orientation/frequency grating against the 6.25° size grating, or the size nearest 1° against 6.25°.
- **Per-case test in Fig. 1c:** a bootstrap t-test, or a bootstrap interval.
- **Strong vs weak surround drive:** a median split (Results) or above vs below the mean (legend). The order of "0.68 vs. 0.58" and the direction of that one-sided test are also open.
- **Resampling to natural-image proportions:** with or without it. "With" needs the outside training database.
- **Model fit:**
  - Likelihood variance: proportional to the mean with the factor fit, or equal to the mean.
  - Oracle log-likelihood: two forms.
  - Dominant RF orientation and surround filter distance: given no number, so a standard choice is used and recorded.
- **Selecting the 126 neurons:** cross-validated quality, fitted likelihood, or a likelihood-ratio test against a model without surround.
- **Fig. 7d image filter:** "5% of neurons" means 5% of all neurons or of the responsive ones.
- **Smaller undefined details:**
  - Significance threshold for Fig. 6b and 7e: 0.05 is used.
  - What counts as "near" 0 or 1: within 0.1 or within 0.05.
  - Bins in Supplementary Fig. 2c.
  - The random gate in Supplementary Fig. 3.
- **Which animal** had the 150 px surround and which used the annular-grating centering rule: not stated.

**What a claim needed and the paper lacks**
- **Code:** none is linked.
- **Supplementary Fig. 7:** the rule that admits its 41 neurons is an equation lost in the extracted text.
- **Fig. 7c:** the example image's index is not given. It has to be found by matching Fig. 7a, and the claim is not tested if no image matches clearly.
- **Single-unit row of Supplementary Table 1:** needs waveform SNR, which the paper does not report per neuron.
- **Supplementary Figs 2c and 5:** these come from an extra experiment (91 neurons, 1 animal). Their claims are marked as not tested if that experiment is not in the dataset.
