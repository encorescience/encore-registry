**A. Outcomes**

The claims file has 33 claims. I count 20 reproduced, 6 partially reproduced, 3 not reproduced and 4 blocked. Main analysis means the Methods pipeline P with response reading (a). The paper states no chance level for any selection, so there was none to compare.

| Claim | My outcome | Reason |
|---|---|---|
| preprocessing-epochs-kept | not_reproduced | Mean excluded is 8.67 (a) or 8.53 (b), against a limit of 8.217. The percentage also fails on either base. The other four values pass. Only "amplitude only" (6.93) fits, and O1 does not allow that reading. |
| preprocessing-channels-interpolated | reproduced | Mean 1.533, max 5 (cell 16). |
| supp-c-no-exclusions | reproduced | At most 12 errors, at most 5 bad channels, at least 20 epochs per letter (cell 18). |
| supp-b-ica-64-components-fail | partially_reproduced | 32 components explain 96.08% with one eye component (0.997). 64 components explain 0.00%, not 4.1 ± 0.41, with no eye component. That is less than half of the 32-component value. |
| supp-b-ica-lowpass-similar | reproduced | 96.1% and 96.6% explained. RMS difference 0.376 µV, against 0.861 and 0.914 from the ERP without ICA. The outcome rests on the criterion's assumed measure. |
| fig2d-model-rdm-correlation | reproduced | ρ = 0.583; five fonts give 0.546 to 0.611. I got 0.603 with the real font (B1). |
| fig4-h1-wasserstein-positive | reproduced | Median 0.0525 (limit 0.055), BF about 36,000. The margin is small (B2). |
| fig4-jaccard-correlation | partially_reproduced | Median 0.0424 is outside 0.014 ± 0.022 and the HDI [0.023, 0.063] excludes zero. It is below Wasserstein. |
| fig4-partial-wasserstein | reproduced | 0.0343 [0.014, 0.054], above Jaccard's 0.0145. |
| fig4-partial-jaccard | not_reproduced | +0.0145: wrong sign and outside tolerance. Only 12% of draws are below zero. |
| fig4-h2-wasserstein-above-jaccard | partially_reproduced | Both BFs are 4.39: equal, above 1, below 15. |
| fig4-noise-ceiling | partially_reproduced | 0.235 to 0.387, against 0.085 to 0.297. Only the order holds. |
| supp-f-prior-sensitivity | reproduced | The pattern holds for 50 of 50 eta values. |
| supp-d-controls-do-not-explain | not_reproduced | The Wasserstein partial (-0.005) is below Jaccard's (+0.022), so (a) and (b) both fail. |
| supp-d-visual-size-early | reproduced | HDI is above zero in all five bins from 80 to 130 ms. At the peak, plain 0.118 drops to partial 0.055. |
| supp-d-letter-frequency-late | reproduced | Readings (a) and (b) both hold, with the peak at 660 ms. However, 29 of 50 bins from 0 to 500 ms have an HDI excluding zero, so "no clear effect" rests on the criterion. |
| supp-d-no-phonological-effect | reproduced | All four HDIs include zero. |
| supp-d-all-channels-similar | reproduced | (a), (b), (i) and (ii) hold, but barely: partials are +0.009 and -0.002, both HDIs including zero. The posterior analysis it should resemble fails the same pattern. |
| fig5a-early-peak | partially_reproduced | Times are right (100 and 110 ms) and Wasserstein is 0.155. Jaccard is 0.119, just below the 0.12 limit. |
| fig5b-partial-peaks | partially_reproduced | Wasserstein is 0.116 at 100 ms and is the higher peak. Jaccard peaks at 280 ms, not 110. The criterion defines no partial outcome; this is my reading. |
| fig5a-poi-difference | reproduced | Mean difference +0.022 to +0.023, largest at 140 ms. |
| fig5c-evidence-periods | reproduced | All six bins have BF above 3,000; the later median is 14.9. See B7. |
| fig5a-jaccard-negative-late | reproduced | Median is negative in 56 of 60 bins, HDI below zero in 43. |
| fig7-invariance-no-gain-poi | reproduced | No HDI lies wholly above "-". Jaccard RS misses by about 0.002 (B5). |
| fig7a-p1-gromov-lowest | reproduced | (b) holds for all eight variants, and G-W is lowest (0.109). (a) holds for only 2 of 8. |
| fig7b-p1-jaccard-variability | reproduced | Range 0.107 against 0.050; S is best; six variants fall below "-". |
| fig7b-jaccard-translation-worst | reproduced | T is lowest of eight in every variant. |
| fig7-wasserstein-outperforms-jaccard | reproduced | 5 of 8 and 11 of 16 pairs. This is the narrowest majority under (a). |
| fig7a-gromov-later | reproduced | All three parts hold. The peak is at 155 ms (0.147 against 0.099), and G-W is highest in 66 of 83 later bins. |
| fig8-anns-similar-to-wasserstein | blocked (other) | The inputs were not obtained, but they are obtainable (B3). |
| fig8-architectures-compared | blocked (other) | As above. |
| fig8-deep-not-final-layers | blocked (other) | As above. |
| supp-g-ann-letter-accuracy | blocked (data_missing) | The letter-trained networks are not in the dataset. The paper names no deposit, and the claims file reports none in the repository. |

**B. Problems**

1. **[affects a conclusion] The stand-in font is a weak substitute, and the real one can be had** (`letter_models.FONTS`, cells 0 and 24).
   - The notebook says GIN refused every request with HTTP 403. From here, `raw/master/Arial-Lgt.ttf` returned the font ("Arial Light"). Pinned-commit URLs gave 404.
   - I compared the planned RDMs from both fonts. Rank correlation is 0.956 for Jaccard but only 0.888 for Wasserstein.
   - With the real font, the Jaccard helper matches the authors' stored RDM (ρ = 1.0000, largest difference 0.00013). Wasserstein at 100 px gives ρ = 0.983 with theirs. The helpers are sound; the font is the main error.
   - Every model-RDM claim should be rerun with the real font. Most exposed are H1, H2, both Jaccard claims, the controls, fig5a, and the Figure 7 claims.

2. **[affects a conclusion] Wasserstein is computed at 100 px, not 250** (`planned_rdms`, cells 24 and 26).
   - The check does not show that rank order is preserved. 75 against 100 px gives only 0.962, and 150 px was tried on 40 pairs only.
   - One cause is that the cross-correlation peak jumps. For the stand-in font, 15 of 435 pairs align differently (by more than 0.03 em) at 100 px than at 250 px.
   - At 75 px the H1 median is 0.0562, outside tolerance, so H1 would become partial. "Arimo regular" (0.0633) does the same.

3. **[affects a conclusion] The three Figure 8 claims are blocked only by access** (cell 74).
   - I confirmed through the OpenNeuro API that snapshot 1.0.3 (135 files) holds no fonts, stimuli or ANN RDMs.
   - The authors' repository lists folders for all six networks under `stim_sim/ANNs`. I opened one listing, `cornet-z_letters`, which has files for V1, V2, V4 and IT.
   - All three claims therefore look testable. The ImageNet-only networks are also public (Supp. G gives the sources) and would allow a partial test.
   - `not_runnable` is not one of the allowed reasons.

4. **[affects a conclusion] Text and code differ, and this decides several outcomes** (cells 26 to 36 and 50).
   - With V1 (averaging over time), H2 has BF 644 and the Jaccard median is 0.009 with an HDI including zero. The Jaccard partial is -0.019, and the control pattern holds.
   - The noise ceiling becomes 0.094 to 0.302, close to the printed values.
   - The Methods decide, so my outcomes stand. The conclusion must say these mismatches probably reflect the paper's text and code disagreeing, not the data.

5. **[affects a conclusion] Marginal outcomes were not tested for robustness** (cells 40, 61 and 63).
   - The fig5a Jaccard height misses by about 0.001 and passes under "code V1+V2".
   - fig7-invariance flips for Jaccard under V2, where RS lies wholly above "-".
   - Neither was run with other fonts, other seeds, or O1 reading (b). The one-sample bin shift was not tried for fig5a.

6. **[does not affect a conclusion] The 64-component fit is degenerate** (`_mne_fit`, cell 20).
   - It explains exactly 0.00%. The "cleaned" ERP is 0.000 µV although no component was removed, so the back-projection itself returns zero.
   - The paper's fit gave 4.1% and a small non-zero ERP. The fit is also cut at 60 passes on an unshown claim that the weights no longer move.
   - The required V6 variant was not run.

7. **[does not affect a conclusion] The per-bin Bayes factors are not specific** (cell 46).
   - The 0 to 10 ms bin already has an infinite BF for Wasserstein above Jaccard, and 47 of 77 later bins exceed 15.
   - The paper's pooled model treats 6,525 rows as independent. "Clearest evidence at 70 to 100 and 130 to 160 ms" is therefore weaker than the pass suggests, and the notes should say so.

8. **[does not affect a conclusion] The Wasserstein optimiser is imperfect** (`wasserstein_variant`, cell 60).
   - In up to 22 of 435 pairs the "optimised" distance exceeds the default one, which a true minimum cannot do. Taking the minimum with the default would fix it.
   - The alternating scheme is a stated departure from the paper.

9. **[does not affect a conclusion] Required variants are incomplete.**
   - V2 alone is missing for the control models, and V1 and V2 alone for the control time course.
   - V5 is argued from the largest shift (0.46), not run, which is reasonable.
   - Only one extra ICA seed was run.

10. **[does not affect a conclusion] ICA cleaning differs sharply between pipelines** (cell 11). P removes 2 to 17 components per person and "code" removes 1 to 4. Amplitude rejections are 60 and 71. Which components were removed, and their labels, is not shown.

11. **[does not affect a conclusion] Labels.** Cell 0 calls the Figure 4, 5 and 7 claims "dataset", although they used a stand-in font. Cells 50, 56 and 58 print garbled row names ("quency r").

I found no place where the claims file misreads the main text or the supplement's text. It gives no partial rule for fig5b.

**Checks that passed**
- On synthetic data the sampler recovers the mean Spearman correlation and the expected posterior width.
- `neural_rdm` matches a direct calculation.
- `wasserstein_images` gives the exact distance for a shifted bar.
- The rotation variants recover a 180° turn: the Wasserstein distance falls to 0.
- Averaging the per-participant correlations in cell 26 gives the reported medians.

**C. What I could not check**

- **Effect of the real font on the EEG results.** Needed: cells 26, 40, 50 and 61 rerun with `Arial-Lgt.ttf`, or the per-participant neural RDMs saved.
- **Wasserstein at 250 px.** Needed: a comparison over all 435 pairs, or with the authors' `stim_sim/preregistered/ot.csv`.
- **Why 130 epochs were excluded and not about 112.** Needed: a list of excluded epochs with reason, channel and key-press time.
- **Whether the removed ICA components are artefacts.** Needed: ICLabel class and probability per removed component, with topographies for sub-12.
- **The compiled infomax against MNE's own.** Needed: one participant fitted with both, comparing explained variance and cleaned ERPs.
- **Convergence of the 64-component fit.** Needed: weight change per pass and the singular values used in the inverse.
- **Values the claims file read from figures** (noise ceiling, HDI widths, Supp. Figures 7, 9 and 10). I had no way to render the PDF pages here.
- **V1 to V6 as descriptions of the authors' code.** I did not read that code.
