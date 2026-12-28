**`claims/hubner-2017.yaml` is ready for an attempt (`ready: true`).** The checker's final result was `25 claims, 25 quotes, 1 statistical values, 0 problems`. It started at 23 claims, also with 0 problems.

I checked every claim against the text, viewed Figures 2 to 7 on the publisher's site, and recomputed the noise amplification factors and the Table 1 means. They match the expected values. I also recounted Figure 6 by script, and read the toolbox files and reference 22 behind the main method details.

**Changes**
- **Header:**
  - Figure 6 draws 62 columns, not 63, so counts from it cover 2418 characters.
  - The toolbox script cited for the 20 dB filter uses order 5, while the Methods say third order. The Methods are followed.
- **`homogeneity-bootstrap`:** the statement said the responses "are the same". It now says one of 26 tests found a significant difference.
- **`fig5c-mean-convergence`:** the jumps in frontal and central channels, from the same sentence of the paper, are now reported but not judged.
- **`fig6a-accuracy-after-ramp-up`:** the figure counts were slightly off. They are now 90.1% with 7 characters left out and 89.8% with 6. The claim that the figure settles "around 7" is removed. The expected 90.2% is unchanged.
- **`s11-low-snr`:** now says no explicit homogeneity violation was observed, which is all the paper says.
- **`fig7a-em-dichotomous`:** the reading with a bias term is marked best supported, because reference 22 adds one.
- **Added `s4-performs-well-despite-violation`:** S4 performed well despite the violation. The paper says this twice.
- **Added `fig7a-llp-and-em-lead-at-different-times`:** each algorithm leads in a different part of the experiment (Discussion and Conclusion).

**Still open (recorded in the file)**
- The paper does not say which character Figure 6 leaves out. A last character spelled correctly in nearly all sentences would fit both 84.5% and 90.2%.
- It does not say whether the bootstrapping t-test is paired, or which channels "all channels" means. All four combinations are run.
- It does not give the filter's attenuation and direction, or which classifier decodes each character online. The readings are named in the header.
- Where the paper judges by eye or in words, the limits are the registry's and are labelled so.

I did not check what the header says about the two Zenodo records. Nothing was committed or pushed.
