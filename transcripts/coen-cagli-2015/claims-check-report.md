**Checker result:** `claims/coen-cagli-2015.yaml: 25 claims, 25 quotes, 40 statistical values, 0 problems`. I ran it before and after my edits and got the same result both times.

**Changes, by claim**
- **fig3b-drive-within-class:** I swapped the heterogeneous means to strong 0.58 and weak 0.68. The reporting checklist says the Fig. 3b test is one-sided, testing whether MR at high drive is smaller than at low drive, and gives p = 0.002 for heterogeneous images. That p is only possible if the strong-drive MR is the smaller one. The text's order is kept as a variant, and I removed the line saying the test's direction is not stated.
- **fig2-standard-model:** The criterion put the surround filters one filter diameter from the RF center. That contradicts the Methods, which call for slight overlap and a surround 2 to 3 times the RF. The criterion now uses 0.75 diameter, with 0.5 and 0.9 as variants. I also added an open reading: score only the held-out large image (as the Results say) or the whole held-out pair (as the Methods hold out). The claims that depend on fig2 inherit this.
- **supp-modeling-heuristic:** Supplementary Modeling 2 computes the Supp. Fig. 4 map from Eq. S8 with identity covariances, equal priors and 16+16 filters. It is not a trained MGSM, so I rewrote the criterion. `where` now says the claim uses no data, where it previously pointed to the image database. The heuristic's exponents are an equation missing from the text, so they are named as open.
- **fig1b-grating-correlation:** The criterion averaged grating responses over the 4 phases without a source. That is now an open reading, with the preferred phase as the alternative.
- **fig1c-significant-weaker:** Reading (a) of the per-case test was garbled. It now reads as a two-sided bootstrap test of log NMR against 0.
- **supp-fig1-center-model:** The location-based gains are equations missing from the text. They are now named as open and read as three free gains.
- **supp-fig5-noise-and-scrambling:** The criterion said the phase-scrambled images were shown at 6.7 deg, which the legend does not state. It now says so, and names the images as the 10 most often inferred homogeneous.

**Open**
- The `data` field is inconsistent. Every homogeneity claim depends on an MGSM the paper trained on an outside image database, but only supp-fig7 is marked `with_inputs`. The dataset description says the deposit includes the per-image homogeneity probabilities (P_HOMOG), so the author should settle this.
- The paper leaves these unstated, and the criteria list possible readings for each:
  - the inclusion test that selects the 126 neurons;
  - the per-case test in Fig. 1c;
  - the significance threshold for Figs. 6b and 7e;
  - the supp-fig7 inclusion rule (an equation missing from the text).

All quotes, statistics and Supp. Table 1 values check out. Each main finding has a claim, and none comes from outside the paper.

**Ready:** yes (`ready: true` in the `checks` entry). I changed only the claims file and committed nothing.
