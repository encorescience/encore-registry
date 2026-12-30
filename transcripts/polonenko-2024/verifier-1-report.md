## A. Outcomes

The claims file holds 23 claims. I find 17 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. "Methods" and "code" are the notebook's two filter orders. The claims file makes Methods the main result, so Methods decides here.

| Claim | Outcome | Reason |
|---|---|---|
| fig1b-natural-ratio | reproduced | Ratio is 1.786 (max − min), 1.797 (B3) and 1.778 (B2), against 1.80 ± 0.14 (cell 18). The code variant gives 1.797 ± 0.139. |
| fig1b-natural-male-earlier | reproduced | Male is earlier by 0.5 ms on the grand average and by 0.46 ms on the participant mean, in 15 of 15 (cell 20). |
| fig1b-ratio-as-in-previous-work | blocked (data_missing) | It needs the ABRs of the 11 participants from 2021. They are not in ds005340, and Dryad refuses anonymous downloads. |
| fig3a-correlation-male-female | reproduced | Reading (a) gives 0.944, 0.925, 0.877, all within tolerance (183 Hz only just: 0.077 against 0.08). Reading (b) misses at 183 Hz. The code variant gives 0.895, 0.892, 0.800 (cell 22). |
| fig3a-correlation-split-half | partially_reproduced | The test pattern holds under Methods (adjusted p = 0.013, 0.599, 0.227), but the 183 Hz median is 0.939 against 0.83 ± 0.083. The code variant with reading (a) matches the paper exactly: W = 10, 28, 44 and p = 0.008, 0.109, 0.389 (cell 24). |
| matched-f0-reduces-talker-difference | reproduced | Matched differences are smaller than natural ones at all three f0s, in nV, ratio and ms, under every variant (cell 26). |
| fig3b-male-larger | reproduced | 11.97 nV, p = 0.0094, inside 11.2 to 21.4 but near the lower edge. B2 gives 14.49 (cell 28). |
| fig3b-male-earlier | reproduced | −0.145 ms, p = 9.8e-5, inside −0.20 to −0.14 but near the edge (cell 30). |
| fig3b-talker-difference-largest-at-150 | reproduced | Differences are 3.0, 20.8 and 13.0 nV. The largest is at 150 Hz under all variants (cell 32). The latency difference is largest at 183 Hz, which does not decide. |
| fig3b-amplitude-falls-with-f0 | reproduced | Slopes are −0.85 (male) and −1.00 nV/Hz (female). Both readings of the test give p < 1e-8 (cell 34). |
| fig3b-latency-rises-with-f0 | reproduced | Slopes are +0.0038 (male) and +0.0059 ms/Hz (female). The two readings give p = 0.00038 and 4.9e-10 (cell 36). |
| fig3b-narrator-slopes-similar | reproduced | The interactions have p = 0.41 (amplitude) and 0.14 (latency) (cell 38). |
| fig3b-female-smallest-latest | reproduced | True at every rate under every variant (cell 40). |
| fig3b-clicks-larger | reproduced | Clicks minus male is 36.91 nV, p = 5e-13, inside 30.0 to 40.2. Against mean speech it is 42.9, outside. One reading suffices (cell 42). |
| fig3b-clicks-earlier | partially_reproduced | The test holds, but −0.424 and −0.496 ms are both outside −0.38 to −0.32. The code variant (−0.386) also misses, narrowly (cell 44). |
| fig3b-click-slopes-similar | partially_reproduced | Both click slopes go the right way (−0.539 nV/Hz, +0.0024 ms/Hz) and the amplitude slope difference of 0.308 fits. The latency slope difference of −0.00135 is outside 0.003 ± 0.001, signed or by size (cell 46). |
| fig3a-clicks-distinct-early-waves | not_reproduced | Reading (a) fails at all three rates. Reading (b) also fails at all three: the largest early wave is bigger for clicks, the second is not (cell 48). See B2. |
| click-speech-gap-smaller-than-before | blocked (data_missing) | The criterion needs outside click and speech amplitudes, and neither cited study gives both. Only the matched ratios can be reported (cell 65). |
| fig2-isi-distributions | reproduced | All three click conditions hold. Speech reading (a) holds in all six conditions. Reading (b) fails, with only 29 to 32% of intervals within 10%, but one reading suffices (cell 51). |
| fig4-model-speech-f0-trend | reproduced | Amplitude falls for both narrators. Latency is 7.3, 7.3, 7.5 (male) and 7.3, 7.4, 7.7 ms (female), and the male tie is allowed (cells 53, 56). |
| fig4-model-clicks-larger-earlier | reproduced | Clicks are larger by 57 to 61 nV and earlier by 0.3 to 0.6 ms at each rate (cell 58). |
| fig4-model-click-latency-flat | reproduced | Modeled latencies are 7.0, 7.0, 6.9 ms, a range of one sample. Measured latency rises 0.15 ms (cell 60). |
| fig4-model-no-talker-difference | reproduced | Male minus female is −9.7, 3.8, 12.1 nV, mean 2.1 against 12.0 measured. Both readings hold (cell 62). |

No claim states a chance level for a selection.

## B. Problems

1. **[does not affect a conclusion] Cell 0; claims file, Methods A(1).** Both say only the trial weights differ between the two filter orders. That is wrong.
   - The code variant applies the 1–2000 Hz filter and then the 150–2000 Hz filter, so it has an extra first-order low-pass at 2000 Hz.
   - I computed an extra delay of about 0.07 ms at 150 to 800 Hz. A synthetic wave V moved one sample later and lost about 7% of its amplitude.
   - This probably explains part of the later code-variant latencies (clicks 7.28 against 7.22 ms). The text should be corrected.

2. **[does not affect a conclusion, but limits what the negative means] Cell 48, `early`; fig3a-clicks-distinct-early-waves.**
   - The measure is the registry's, not the paper's.
   - Reading (a) has no minimum size, so ripples of 0.0 to 0.3 nV count as waves.
   - Reading (b) at 0 to 6.5 ms often ranks a speech deflection near 1 ms, which comes before the click ABR's first clear wave.
   - From 2 ms, a check outside the criterion, (b) holds at 123 and 150 Hz but still fails at 183 Hz.
   - The cell 49 figure shows clear click waves near 2.9 and 5.4 ms, which fits the paper's description. The outcome should be worded as "fails the registry's measure", not as evidence against the paper.

3. **[does not affect a conclusion] Cell 24.** The split-half shortfall comes from the pipeline, not the data. The paper's numbers evidently come from the code's filter order, since W and p match exactly. This also speaks against the exchanged-labels concern in the claims file. The conclusion should say both.

4. **[does not affect a conclusion] Cells 53 and 56, model fit.**
   - The best grid point lies on grid edges: m5 = 4.9 and shift5 = 0.3 in both variants, and shift1 = 0 in Methods.
   - The residual is 0.72 of 1.81 µV, so the fit is loose.
   - The male latency trend is fragile. It needs the one-tie allowance, and it is flat (7.2, 7.2, 7.2) in the unadjusted model.

5. **[does not affect a conclusion] Cells 52 and 53, `_model_rates`.**
   - The stored `anm` replaces a new run of the nerve model. The dataset README says `anm` was not part of the article.
   - The substitution is reasonable. `create_regressors.py` and `create_model.py` use the same nerve-model settings, and the later stages are linear.
   - No stored trace was compared with a fresh model run.

6. **[does not affect a conclusion] Cell 51.** Two speech conditions pass reading (a) only just: male_mid at −9.85% and female_high at +9.90%, against a 10% limit. With 200 bins all six still pass.

7. **[does not affect a conclusion] Cell 10.** Amplifier saturation is examined only for sub-02. Cell 3 shows values near ±8150 µV in sub-05, sub-13 and sub-14 too. Inverse-variance weighting should limit the effect.

**Checks that passed**
- `derive`, `pulse_train`, clock correction, odd/even split, click normalization and the wave V windows match the paper's repository at the cited commit.
- On synthetic data, `derive` recovered a known kernel to within one sample and 2% for speech and clicks. `pick_b3`, `pick_b2` and `pick_window` returned the expected values.
- `lmm` matched a statsmodels REML fit on simulated data, and 115 degrees of freedom is right for this balanced design.
- I found no hard-coded results. There is no training/test split, so leakage does not arise.
- I found no place where the claims file misreads the paper's text. Item 1 concerns its description of the code.

**Blocked claims, checked at source**
- **ds005340 1.0.4:** 924 files: raw EEG, events, metadata and 810 stimulus files. There are no picked peaks, derived ABRs, modeled ABRs or 2021 data, so reading B1 is unavailable, as the notebook says.
- **fig1b-ratio-as-in-previous-work:** Dryad lists `Exp2_Peaky_Speech_Narrators_Dataset.zip` (4.78 GB). Anonymous requests returned 401 from the API and 403 from the web link. Only this study's 15 ratios can be computed.
- **click-speech-gap-smaller-than-before:** The quoted sentence is in Maddox and Lee (2018). A keyword search of the 2021 eLife text found click ABRs mentioned only from other work.

## C. What I could not check

- **The EEG and stimulus results themselves.** I did not download data or re-run the notebook. Printing the 15 × 9 wave V amplitudes and latencies would let the mixed models, ratios and orderings be recomputed.
- **Individual wave V picks.** Cell 15 shows no peak on a window edge, but not whether each is the "most prominent" wave V. Per-participant waveforms with picks marked would show this.
- **Correlation tests.** Printing the per-participant male/female and split-half coefficients would let W and p be recomputed.
- **Model input.** A fresh nerve-model run for one click and one speech trial, compared with the stored `anm`, would settle B5.
- **Model latencies below 0.1 ms.** Interpolated peak latencies would show whether the male tie in fig4-model-speech-f0-trend is a real rise.
- **Saturation.** Seconds beyond 8000 µV inside trials, for sub-05, sub-13 and sub-14, would settle B7.
- **The supplement.** It was not supplied, so the authors' picks and mixed-model tables could not be compared.
