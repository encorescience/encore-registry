**The file is ready for an attempt (`ready: true`).** I made four small corrections and changed no criterion, expected value or id.

**Checker result**
- **Against the main text:** `claims/aminoff-2015.yaml: 30 claims, 30 quotes, 42 statistical values, 4 problems`. All four are "QUOTE NOT FOUND", for `tables2-missed-trials-runs-1-2`, `tables3-movement-runs`, `figs2-adaptation-decrease` and `figs2-adaptation-lh-opa`.
- **With the supplement added:** 0 problems. Those four quotes come from the S1 Supporting Methods PDF. I had no PDF text extractor, so I read the PDF and typed out the passages by hand for the checker.

I also recomputed the p-values from the printed F, t and r values. They match the printed bounds or fall close to them.

**Changes**
- **`gradient-individual-participants`:** the statement said the gradient "is not a product of group averaging". The paper says only that it "does not appear to be a by-product", so the statement now says that.
- **Header, run timing:** added that the printed timings disagree. Fixation blocks of 10 s give 482 s, the Methods say 452 s, and 224 volumes last 448 s. Block onsets should come from the dataset.
- **Header, M5:** the reason for no sphericity correction now also cites the printed p-values, which match the uncorrected degrees of freedom.
- **Header, thresholds:** it said every criterion uses .05. It now names the exception, .0555 for the left PPA in `pattern-scenes-over-objects`.

**Coverage:** each main finding has a claim, and no claim comes from outside this paper.

**What remains open**
- **ROI and map methods:** the paper does not give the looser ROI threshold, the ROI borders, the FDR variant, the parahippocampal labelling procedure or the extent of the lingual section. The header lists the readings, except for the looser threshold's level, which it notes is not given.
- **Learning groups:** the rule for "above chance" in one participant and the number of test trials are not given. This affects `group-effect-rsc-opa` and `fig2b-above-chance-group`. Only a rule that gives groups of 6 and 9 fits the paper.
- **Claims with no test in the paper:** the criteria for `gradient-individual-participants`, `fig3b-cumulative-extent`, `fig3a-gradient-within-halves` and `s1fig-rh-spatial-gradient` are the file's own rules, and each says so.
- **Figures not supplied:** the images of Figures 1 to 3, S1 Fig and S1 Table were missing, so I checked those claims against the text and legends only.
