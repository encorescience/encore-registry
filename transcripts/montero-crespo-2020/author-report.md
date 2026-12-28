The Montero-Crespo 2020 attempt is written, checked and handed over for verification. Of 59 claims, 13 are reproduced, 29 partially reproduced, 7 not reproduced and 10 blocked. The final run passed with 0 errors, and nothing is committed or pushed.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

## 1. Outcomes

| Outcome | Claims |
|---|---|
| Reproduced (13) | density-overall, fig2a-density-by-layer, fig2b-intersynaptic-distance, density-distance-correlation, fig2c-ss-more-in-slm, size-same-across-layers, area-perimeter-correlated, size-distribution-skewed, figs6-2-lognormal-fit, curvature-weakly-correlated, sas-area-tracks-junction-size, sup1t-m17-more-ss-in-slm, sup1y-slm-targets-between-cases |
| Partially reproduced, only because layers are missing (14) | sup1b-spiny-over-aspiny-shafts, sup1c-axodendritic-more-in-slm, fig4l-as-prefer-spines, fig4m-ss-prefer-shafts, as-shaft-preference-by-layer, target-association, shaft-types-as-ss, fig2e-complex-as-in-slm, figs2-2e-slm-complex-on-shafts, fig2f-ss-shapes-same-across-layers, perimeter-as-ss-no-difference, fig6e-macular-as-smaller, figs6-3cd-curvature-targets, figs6-3e-fragmented-as-curved |
| Partially reproduced, other or mixed reasons (15) | link-per-case-counts, fig2c-as-ss-ratio, fig2c-as-lower-in-dsp, sup1b-most-synapses-on-spines, sup1d-so-against-dsp, figs5-1c-multisynaptic-spines, fig2ef-macular-most, horseshoe-more-in-ss, fig6a-as-ss-area-by-layer, fig6c-axodendritic-as-larger-only-slm, fig6d-axodendritic-ss-larger-only-slm, figs6-1cd-curvature-distribution, figs6-3f-fragmented-ss-curved-slm, density-differences-between-cases, ab4-perforated-as |
| Blocked, `data_missing` (10) | fig1b-layer-thickness, figs1-2-neuropil-over-90, sup1a-neuropil-neurons-by-layer, sup1o-lm-differences-between-cases, synapse-counts, sup1c-ssp-axospinous-as, sup1c-axospinous-ss-dsp-slm, fig2e-perforated-so-dsp, figs6-3e-curvature-shape-by-layer, sup1r-ab4-larger-as-in-ssp |

The seven not reproduced:

| Claim | Why |
|---|---|
| figs2-1-random-distribution | 61 of 62 stacks leave the envelope of random patterns. About two thirds of truly random patterns stay inside it. |
| fig5-axospinous-as-most-abundant | In dSP, symmetric synapses on shafts outrank asymmetric ones. This turns on the tags of one case, AB2. |
| fig6a-as-larger-than-ss | Both means match, but p = 0.056 against the paper's 0.032. This is weak evidence, as layers are missing. |
| fig6b-size-distributions-overlap | 10 of 17 Kolmogorov-Smirnov (KS) tests on single synapses are significant. |
| fig6f-macular-ss-not-significant | Macular SS are significantly smaller than perforated and fragmented SS. |
| shape-size-same-across-layers | 3 of 16 ANOVAs are significant, with p from 0.02 to 0.04. |
| figs6-3a-curvature-no-difference | SS curvature differs between layers, but only just (p = 0.048). |

## 2. What was found

**The datasets**
- They hold 63 of the paper's 75 stacks. sSP and SR of AB4 and M17 are absent.
- Synapse counts match the paper exactly in all 15 case and layer pairs of NRFB-7N5.
- **Critical:** the position files of stack SO AB2 S2 are copies of S1's. I used the right positions from its `.seg` file.
- **Major, missing data:**
  - Eight of nine SR stacks have no counting frame, and seven have no size measures.
  - 6HRE-F2Y has no targets and almost no shapes.
  - There is no light microscopy in either dataset.
- **Major, disagreements:**
  - SR has more symmetric synapses than the paper (4.70 against 3.28%).
  - 55 synapses carry outdated type labels in the SAS sheets.
  - dSP AB2 has 92 symmetric synapses on shafts, where the paper prints 44.
- Four minor findings are in the record.

**Assumptions**
- For SR I assumed a counting frame with the median margins of the other layers' frames. The outcome of `fig2a-density-by-layer` was checked against all 45 deposited frames and holds.
- Eight outcomes are marked `assumed`.
- `fig2a-density-by-layer` is the most fragile of the reproduced claims. Two of its values are inside tolerance by less than 0.001, and it is only partial under the other reading of volume.

**Questions for the paper's authors**
1. What are the fixation artifact factors per stack?
2. What were the counting frame margins in SR?
3. Which settings and stacks gave the F, G and K plots?
4. Were the KS tests run on single synapses or on binned frequencies?
5. Are the printed "corrected" distances corrected? They equal the uncorrected distances in the files.

I asked no reader a question.

## 3. Where the protocol was unclear

1. It does not say how to judge a criterion that spans five layers when three are held. I wrote a rule in the notebook header: at most partial if some parts cannot be evaluated, blocked if most cannot. Two details of it were added after I saw results, and the header says so.
2. "Partially reproduced" does not separate missing data from disagreement. The notes say which applies.
3. Some criteria have no grade for a mixed result, such as matching values with a failed test. I applied them literally, which gave "not reproduced" for `fig5-axospinous-as-most-abundant` and `fig6a-as-larger-than-ss`.
4. When a criterion's own readings disagree, the Reader section says any match counts, while the Author section says to adopt one as an assumption. For `fig2a-density-by-layer` I did both.
5. `measured` accepts only numbers, so a value that cannot be evaluated has no place. I left the field out there and explained in the notes.
6. A pointwise envelope fails about a third of random patterns, so "every stack inside" is nearly unreachable. I followed the criterion and added that reference.
7. The severity table does not cover data the paper used but the dataset never promised. I rated the missing light microscopy major.

## 4. Runtime and failures

- The notebook runs in about 4 minutes, mostly streaming. I finished at 22:07 UTC, and no claim was blocked for time.
- One of my edits briefly made the spatial test look much better than it is, by shrinking a box until it was almost empty. I caught it from the warnings and reverted it before the final runs.
- The file listing failed once and now retries.
- `git status` also shows `scripts` and dotfiles such as `.bashrc` at the top of the repo. These are sandbox placeholders, not mine, and should not be committed.

The record is `attempts/montero-crespo-2020-01.yaml`, the entry is `entries/montero-crespo-2020/`, and the verifier's files are in `executed/montero-crespo-2020/handover/`.
