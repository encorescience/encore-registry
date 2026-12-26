`claims/fontenele-2024.yaml` is fit for an attempt: I corrected ten criteria, added one missing claim, and set `ready: true`.

**Checker:** `claims/fontenele-2024.yaml: 44 claims, 42 quotes, 0 statistical values, 0 problems`

The supplement is not under `paper/`, so I fetched it and Figures 1 to 4 from PubMed Central. The supplement and the model code (`mhpSim.m`) both match the md5s in the header. I did not open the dataset or its analysis code. Values below marked "read from the figure" were measured by eye and are approximate.

**Changes, by claim**
- **Header, critical dimension (dc):** the file had one rule, the first drop below 1.5 decades. In Figure 1J the example drops below and then returns to about 1.5, and the Fig. S3 legend gives dc = 5 for that recording. I added a second reading, the number of removed PCs from which the range stays below 1.5. The 208-unit recording decides which reading the dependent claims use.
- **`fig1k-critical-dimension`:** it is now judged under either reading of dc. It also gives the Figure 1K count above 3 dimensions (7 of 19, read from the figure).
- **`fig2gj-scaling-law-above-10-ms`:** the agreement cut-off goes from 10% to 15%. The Figure 2J curves the paper calls in good agreement differ by about 12%, read from the figure.
- **`fig1g-crackling-noise`:** it now compares measured with predicted exponents, as the Methods do, at 15%. The slope ratio it used before is unstable when tau is near 1.
- **`figs2-unrelated-to-running`:** the four tests are now Bonferroni-corrected. The values read from Fig. S2 give p near 0.05 for the two power-law ranges, so an uncorrected test could reject the claim on the paper's own data.
- **`figs5-exponential-without-coarse-graining`:** I added size alone and duration alone as readings of "all experiments except 1".
- **`figs5-lognormal`:** "all recordings" within 10% is 18 of 19, not 17.
- **`figs1-subspace-stable`:** 17 of 19 is 89%, not 90%. The counts from Fig. S1D are now stated.
- **`tables1-previous-studies`:** I added two readings of the "10 positive cases", with their counts, and a rule for partial reproduction. Neither reading gives 10 cases that all have bins above 10 ms.
- **`fig3gh-experiments-match-near-critical-model` (new):** the recordings' power-law ranges agree best with the model at 0.99. This is a main finding that had no claim.

**What remains open**
- The sentence "nearly every recording" above 0.9 is stronger than Fig. S1D, which shows about 14 of 19 at 500 ms and 12 or 13 at 50 ms. The criterion keeps to the sentence, so an attempt that matches the figure would be only partially reproduced.
- Several cut-offs are the reader's because the paper gives none. They are labelled as such in the criteria or the header.
- The paper does not give the fit likelihood, the minimum number of avalanches, the bin grid, the filter type, the model's threshold or the unit of mu. The author should read the analysis code on Figshare 25451788 first, as it may settle some of these.
