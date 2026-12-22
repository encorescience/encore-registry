I checked `claims/liu-2025.yaml` against the paper, made 11 corrections and marked the file ready for an attempt. The only file I changed is the claims file. Nothing is committed or pushed.

**Checker:** `claims/liu-2025.yaml: 21 claims, 21 quotes, 0 statistical values, 0 problems`. It gave the same line before and after my edits.

**Changes, by claim:**
- **Header, model fitting:** the file called MATLAB's fit defaults a standard choice that could not matter. They can: MATLAB starts custom-model fits from random points by default. The start values must now be fixed and stated, and the paper's code is used if the dataset holds it.
- **Header, regions of reduced slow dynamics (SSD):** the paper gives no pixel threshold for these regions. The file fixed one at half of baseline, but the core averages sit near half of baseline (Figs 3d and 4d), so that threshold would cut the region through the core. I added a second reading, three quarters of baseline. It now applies in `fig3b-permanent-ssd-region-contracts`, `fig4b-transient-ssd-region-contracts` and `fig4b-transient-ssd-falls-then-recovers`.
- **Header, OCT time points:** these are now named as open. The paper does not list them, OCT could not be taken during the occlusion, and the Methods do not mention a pre-stroke scan.
- **`fig1c-tau-c2-epi-vs-oblique` and `fig2c-rho2-not-zero-in-vessels`, statements:** both stated as fact what the paper only offers as "suggesting". They now use the paper's wording.
- **`fig1d-fit-accuracy`:** "the median pixel" of a map was undefined. It is now the median of the per-pixel fit accuracy R, and this rule is named as fixed by the reader.
- **`fig2b-rho2-lower-in-vessels`:** the 10% bound for "similar" was wrongly called the protocol's default tolerance. That default is for reported numbers. It is now named as an assumption.
- **`fig3a-permanent-fsd-reduced`:** the sentence allows two readings: either the reduction of more than 80% itself persists, or the flow stays below baseline after first dropping by 80%. Both are now named; the file had only the second.
- **`fig3c-permanent-core-expands`:** the file said the first OCT time point is 3 h, which the paper does not say. Both thresholds also needed a pre-stroke OCT map that the Methods never mention. I added a stated fallback for that case.
- **`fig4b-transient-ssd-region-contracts`:** the criterion now also requires the reduced region to be present at 30 and 60 minutes, as the statement says. "Closely matching the stroke core" is reported but not judged, because no OCT exists during the occlusion and the paper gives no measure of the match.
- **`fig4-reperfusion-fsd-recovers`:** the file required vessel flow below 20% of baseline at 90 minutes, carrying over the core-wide 80% drop to the vessels. The paper gives no size for the vessels, so this is now a reduction of more than 10%. How long after the release the 1.5 h measurement was taken is named as open.

**Still open (recorded in the file):**
- The paper does not say which mouse had which stroke, or which mouse and session Figures 1 and 2 show.
- Several criteria rest on measures and thresholds the reader fixed, because the paper shows maps only: the vessel percentile in Fig 1b, the "near zero" cut-off, the OCT outline thresholds and the 10% area for "returned to baseline". Each is labelled as an assumption, and outcomes that depend on it will be marked that way.
- The three display equations come from Europe PMC's XML version of the paper, not from the supplied text. They still need checking against the published version.

The paper reports no statistical tests, and all its main findings have a claim.

**Ready:** yes.
