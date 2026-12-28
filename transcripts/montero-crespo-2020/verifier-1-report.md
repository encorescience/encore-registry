## A. Outcomes

My tally over the 59 claims is 12 reproduced, 30 partially_reproduced, 7 not_reproduced and 10 blocked. "Missing layers" means sSP and SR have no target or shape tags, or SR has no usable SAS. "Cap" is the notebook's cell 0 rule: at most partially reproduced when layer-level parts cannot be evaluated.

| Claim | Outcome | Reason |
|---|---|---|
| link-per-case-counts | partially_reproduced | 18 of 21 held case-layer pairs are within 10%, 15 of them exact. The three SR pairs fail on SS (+31 to +71%), and AB2 also fails on AS (cell 25). |
| fig1b-layer-thickness | blocked (data_missing) | No light microscopy files in either archive listing. |
| figs1-2-neuropil-over-90 | blocked (data_missing) | Same. |
| sup1a-neuropil-neurons-by-layer | blocked (data_missing) | Same. |
| synapse-counts | blocked (data_missing) | 12 of 75 stacks are absent, so the totals cannot be formed. |
| density-overall | reproduced | 0.636 under (a). 0.698 under (b) without SR, or 0.702 with SR from (a). Expected 0.67 ± 0.067. |
| fig2a-density-by-layer | partially_reproduced | Order and both stated pairs hold. Under (b), sSP is 1.14 (out of tolerance) and dSP-sSP also differs. (a) passes everything, but SO passes by 0.0003, and (a) omits the paper's artifact correction (B2). |
| figs2-1-random-distribution | not_reproduced | All three functions stay inside the envelope in 1 of 62 stacks. At short range it is also 1 of 62, against 0.725 for random patterns (cell 38). |
| fig2b-intersynaptic-distance | reproduced | Under (a), sSP is 591 and SO 760 nm. They are the extremes and the only pair that differs (p = 0.004). (b) and (c) agree. |
| density-distance-correlation | reproduced | Per subject and layer R² = 0.885, per layer 0.906, negative slope. |
| fig2c-as-ss-ratio | partially_reproduced | p = 4e-39, AS above 85% everywhere and SLM highest in SS. sSP (2.83%) and SR (5.12%) are out of tolerance. |
| fig2c-ss-more-in-slm | reproduced | SLM is higher in all four tests, largest p = 3.9e-9. |
| fig2c-as-lower-in-dsp | partially_reproduced | sSP holds (p = 5e-16). SR gives p = 0.005 and depends on the assumed frame (B1). |
| sup1b-most-synapses-on-spines | partially_reproduced | Spines hold more than half in the three held layers, and SLM is highest on shafts (40.81%). The pooled shaft share is 25.75% against 20.90%. sSP is untestable. |
| sup1b-spiny-over-aspiny-shafts | partially_reproduced | Directions and p < 0.001 hold in SO, dSP and SLM. sSP and SR are missing. |
| fig5-axospinous-as-most-abundant | not_reproduced | Axospinous AS rank first everywhere. In dSP, SS on shafts (224) exceed AS on shafts (202), so the stated ranks fail. Three of four values are out of tolerance. |
| sup1c-axodendritic-more-in-slm | partially_reproduced | All four testable comparisons are significant and both values fit (22.58%, 18.23%). The other four are missing. |
| sup1c-ssp-axospinous-as | blocked (data_missing) | Needs sSP targets, but see B3. |
| sup1d-so-against-dsp | partially_reproduced | Axodendritic AS holds (p = 3.5e-8). Axospinous AS does not (p = 0.0275). |
| sup1c-axospinous-ss-dsp-slm | blocked (data_missing) | Four of six comparisons are missing. The testable two are split: SLM-SO p = 8.5e-6, dSP-SO p = 0.00102. |
| fig4l-as-prefer-spines | partially_reproduced | Spines dominate, heads are at least 99.6%, and SLM fits. The pooled value is 16.36% against 12.78%. |
| fig4m-ss-prefer-shafts | partially_reproduced | Every testable part holds (10.98% on spines, 85.5% on heads). Cap. |
| as-shaft-preference-by-layer | partially_reproduced | SO (165/94) and SLM (82/219) hold. sSP is missing. |
| target-association | partially_reproduced | All tests are significant in three layers. Cap. |
| shaft-types-as-ss | partially_reproduced | Six of six testable directions hold, and dSP has the highest AS share on aspiny shafts. Four of ten are missing. |
| figs5-1c-multisynaptic-spines | partially_reproduced | Several heads 1.38% fits. Several synapses 1.87% is just below 1.899. The criterion defines no partial outcome, so this is my judgement. |
| fig2ef-macular-most | partially_reproduced | Macular exceeds 75% and the second ranks hold. Perforated AS is 9.15%, out of tolerance. |
| fig2e-complex-as-in-slm | partially_reproduced | All four tests against SO and dSP pass. sSP and SR are missing. |
| figs2-2e-slm-complex-on-shafts | partially_reproduced | SLM p = 4.4e-6, and SO and dSP go the other way. Two layers are missing. |
| fig2e-perforated-so-dsp | blocked (data_missing) | Every comparison needs sSP or SR shapes, but see B3. |
| fig2f-ss-shapes-same-across-layers | partially_reproduced | Overall p = 0.23, smallest pairwise p = 0.028. Cap, with seven of ten layer pairs missing. |
| horseshoe-more-in-ss | partially_reproduced | SO and dSP hold; SLM does not (p = 0.0039). Macular is more frequent among AS in dSP (p = 2e-5). This rests on the criterion's second "or" clause. |
| fig6a-as-larger-than-ss | not_reproduced | Both means fit, but MW p = 0.056. The cause is the missing data (B4), so this is not evidence against the paper. |
| fig6a-as-ss-area-by-layer | partially_reproduced | dSP (0.032) and SLM (0.008) hold, SO is not significant. sSP has 3 subjects, so p cannot fall below 0.1. |
| size-same-across-layers | reproduced | The four ANOVAs give p = 0.095 to 0.38. SR is absent and sSP has 3 cases. |
| perimeter-as-ss-no-difference | partially_reproduced | Nothing is significant and both means fit. SR is untestable. Cap. |
| area-perimeter-correlated | reproduced | Linear R² = 0.799, 0.804 and 0.803. |
| size-distribution-skewed | reproduced | All 12 are positive, with median below mean. SR uses two stacks. |
| fig6b-size-distributions-overlap | not_reproduced | 10 of 17 KS tests give p < 0.001, including AS against SS overall (4e-9). |
| figs6-2-lognormal-fit | reproduced | All eight maximum likelihood parameters are within tolerance. |
| fig6c-axodendritic-as-larger-only-slm | partially_reproduced | SLM holds (0.008 for area and perimeter). The overall test is also significant (0.008), and the shaft mean is 130,290. |
| fig6d-axodendritic-ss-larger-only-slm | partially_reproduced | SLM holds (0.032) and both means fit. The overall test is also significant (0.032). |
| fig6e-macular-as-smaller | partially_reproduced | Everything testable holds. sSP and SR are missing. |
| fig6f-macular-ss-not-significant | not_reproduced | Macular against perforated p = 0.0005, against fragmented p = 0.0027. |
| shape-size-same-across-layers | not_reproduced | AS horseshoe perimeter 0.021, SS horseshoe area 0.030, SS fragmented area 0.044. |
| curvature-weakly-correlated | reproduced | All six linear R² are within 0.03. |
| figs6-3a-curvature-no-difference | not_reproduced | SS across layers p = 0.048 (AS 0.051). This is marginal and rests on 3 sSP cases. |
| figs6-1cd-curvature-distribution | partially_reproduced | Skewness holds. 4 of 17 KS tests are significant, so the overlap is not reproduced. |
| figs6-3cd-curvature-targets | partially_reproduced | No test is significant (smallest 0.056). Cap. |
| figs6-3e-fragmented-as-curved | partially_reproduced | Holds overall and in all three testable layers. |
| figs6-3f-fragmented-ss-curved-slm | partially_reproduced | Horseshoe (0.005) and perforated (0.0009) hold. Macular gives p = 0.053. |
| figs6-3e-curvature-shape-by-layer | blocked (data_missing) | Three of four comparisons are missing. The testable one, SLM-dSP, holds (p = 0.0046). |
| sas-area-tracks-junction-size | reproduced | Linear R²: surface 0.944 and 0.968, volume 0.899 and 0.902. |
| sup1o-lm-differences-between-cases | blocked (data_missing) | No light microscopy data. |
| density-differences-between-cases | partially_reproduced | All four SO differences hold under (a) and (b). SR lacks AB4 and M17. |
| sup1t-m17-more-ss-in-slm | reproduced | 15.60%, with p = 0.0005, 3e-6 and 0.0002. |
| sup1y-slm-targets-between-cases | reproduced | All parts hold. AB3 against AB2 gives p = 0.00025. |
| ab4-perforated-as | partially_reproduced | AB4 is highest in all three testable layers, with 10 of 12 tests significant. sSP and SR are missing. |
| sup1r-ab4-larger-as-in-ssp | blocked (data_missing) | AB4 and M17 have no sSP stacks. |

**Archive check.** I listed both datasets through the API.
- 6HRE-F2Y holds sSP and SR for AB1 to AB3 only, 18 stacks. NRFB-7N5 holds 45 stacks.
- No file name suggests light microscopy.
- Three blocked claims are partly testable, as noted above: `synapse-counts` (per-pair counts), `sup1c-axospinous-ss-dsp-slm` (2 of 6 comparisons) and `figs6-3e-curvature-shape-by-layer` (1 of 4).

## B. Problems

1. **[affects a conclusion]** Cells 8 and 40: the SR counting frame is the author's assumption, and its effect on SS counts was never tested.
   - Cell 29 varies the frame over 45 margin sets for density only.
   - For dSP against SR, 134 SS of 2,617 gives p = 0.005. At the same total, about 125 SS or fewer would give p < 0.001.
   - With every held SR synapse, p = 9.9e-5. The outcome of `fig2c-as-lower-in-dsp` therefore turns on the frame.
2. **[affects a conclusion]** Cells 27 and 29: "reading (a)" is not the claims file's (a), which asks for corrected volumes held with the data.
   - The files hold uncorrected volumes. The notebook applies shrinkage only and omits the fixation-artifact factor (0.77 to 1.0, cell 6), without saying so beside the result.
   - This biases densities low. For sSP it offsets the missing low-density cases: the printed mean of the held cases is 1.107, already out of tolerance.
   - A "reproduced" for `fig2a` would rest on this.
3. **[affects a conclusion]** `ca1._from_seg` and cells 11 and 44: the absence of sSP target and shape tags is not shown.
   - `_from_seg` hard-codes `tags = None`, and sSP is read only through it. The printed "0 tags in 6HRE-F2Y spreadsheets" is true by construction for sSP.
   - Neither the sSP spreadsheet columns nor any tag records in the `.seg` files are reported.
   - Two blocked claims and many caps depend on this. For SR the zero is real only if the column is named `Tags`.
4. **[affects a conclusion]** Cell 56: the notebook does not show that the `fig6a-as-larger-than-ss` failure comes from missing data.
   - From the paper's printed per-case values, I get p = 0.032 with all layers and p = 0.056 with only the layers used here.
   - Adding back SR for AB1 to AB3 alone restores 0.032.
5. **[affects a conclusion]** Cell 44: dSP AB2 has 92 SS on shafts, against 44 in Supplementary file 1V.
   - 54 of them are in stack S3. The notebook flags the difference but does not explain it.
   - It drives the results for `fig5` and `sup1d`. Dropping S3 (cell 46) does not restore the `fig5` rank.
6. **[affects a conclusion]** Cell 0: the missing-data rule is the author's own. Two details were added after results were seen, which the notebook discloses. They affect `shaft-types-as-ss` (its criterion asks for at least eight directions, and only six are testable) and the skewness claims.
7. **[does not affect a conclusion]** Cell 8, `in_frame`: the rule over-includes in all nine check stacks, 3,912 against 3,706 flagged (+5.6%). SR counts and density are probably inflated. The docstring says 64 orientations were tried; the notebook shows only the chosen one.
8. **[does not affect a conclusion]** Cell 31: centroid types are mixed. SO, dSP and SLM use SAS centroids, while sSP and SR use synaptic-junction centroids. This is not stated. The SO-sSP gap of about 160 nm makes a reversal unlikely.
9. **[does not affect a conclusion]** Cell 38: the "every stack inside" criterion is nearly unattainable. A truly random pattern leaves the envelope about 50% of the time (32.5% in the 40-pattern reference). The observed 1 of 62 is still far below that. Short-range G and K deficits are consistent with synapses having physical size.
10. **[does not affect a conclusion]** Cell 56: with 3 sSP subjects the exact MW minimum is p = 0.1. The notebook does not say that this comparison could not have succeeded.
11. **[does not affect a conclusion]** Cell 33: printed distances match the uncorrected coordinates (ratio 1.001), so the paper's "corrected" distances appear uncorrected. Both versions stay within tolerance.
12. **[does not affect a conclusion]** Cell 60: the binned KS variant also reaches p = 0.0009, below 0.001, for both area and curvature. It does not rescue the overlap claims.
13. **[does not affect a conclusion]** Cell 46 cites "finding-dsp-ss-targets", which does not exist in the notebook.

**Code checks that passed**
- On synthetic points, F, G and K match theory, and clustered and hard-core patterns are flagged in the right direction.
- `mw`, `chi2`, `parse_tags` and `spines` gave the expected results on small inputs.
- The `PRINTED` counts, volumes, densities and distances match Supplementary files 1P to 1T where I compared them by eye.
- No training or test split exists, so leakage does not apply.

**Claims file.** Every quote matches the paper's text in an automated comparison. I found no misreading in the passages and tables I checked, which was not all of them.

## C. What I could not check

- **sSP and SR tags (B3):** print the column names of every 6HRE-F2Y spreadsheet, and any tag entries inside the `.seg` archives.
- **SR frame (B1):** print SS and AS counts, and the dSP-SR p-value, for each of the 45 margin sets.
- **Frame rule:** print the agreement for all 64 orientations.
- **Spine parsing:** cell 19 shows only the 14 commonest tag parts. A list of all parts containing "compa", "cabeza" or a number, with those left unmatched, would show whether 73 spines with several synapses (paper: 94) is a parsing loss.
- **dSP AB2 S3:** a per-stack table of target by type, set against its tags, would help locate the 48 extra SS on shafts.
- **Synapse-to-SAS join:** it assumes numbers are unique within a stack. A count of duplicate numbers per stack would confirm it. The close match to printed SAS means suggests it is sound.
- **spatstat equivalence:** I did not run R, so agreement with spatstat's actual defaults is untested. An F, G and K comparison for one stack would settle it.
- **Raw data and descriptors:** I did not open any dataset file, including the descriptor PDFs, so I relied on the notebook's outputs for their contents.
