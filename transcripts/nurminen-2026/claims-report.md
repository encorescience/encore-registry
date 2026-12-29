I wrote `claims/nurminen-2026.yaml` with 52 claims. The checker reports 0 problems, with every quote and statistical value found in the text. Nothing is committed.

**Text read:** the eLife version of record (PMC12931924), with Methods, all legends, and Appendix 1 (supplementary methods and results). No PDF was supplied, so I looked at no figures. On Dryad I read only the title and description.

**Code read:** `nurminenlab/variability-sizetuning-analysis` at `056d7f8` and `nurminenlab/Preprocessing` at `c9f57d9`. I did not open the precomputed results in the first repository. One script has a pasted single-unit test output in a comment, which I saw; the file discloses it at the claim it affects.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With a quote | 52 |
| With statistics | 36 |
| With expected values | 34 |
| With a criterion | 52 |

**Details left open, with the readings named**
- **Rate and Fano-factor fits:** the code fits five parameters per ratio-of-Gaussians function. They are read with or without an additive offset.
- **Per-neuron surround:** the slope has risen by 10% of its minimum, or has recovered to 0.1 times the minimum (the code's version).
- **Factor Analysis counts:** one 300 ms count per trial, or 80 ms bins over 400 ms (from the code). Each is run with and without a square root.
- **RF diameter for normalized sizes (Figures 2G, 3C):** the fitted peak, or the tested diameter with the highest response.
- **Suppression by response class:** the index is taken from fitted or measured rates.
- **Size of significant increases and decreases:** changes at 26°, or the code's variable, which later tests overwrite.
- **Unit with a 564% change (Figure 2K):** kept or removed.
- **Small-stimulus tests:**
  - Figure 3B: one-sided or two-sided test.
  - Amplifier counts: any diameter, or only those below the RF.
  - Figure 3C: outliers kept or removed.
  - Figure 3D: paired or independent t-test, one-sided or two-sided.
- **Mean matching, smallest stimulus:** each unit's smallest diameter, or 0.2°.
- **Single-unit sample:** all tuned units, or the code's hand-picked set.

Where the Methods and code disagree, the Methods are followed and the code is a named variant. The main case is the baseline window: the code's runs to 120 ms after stimulus onset.

**Missing or unreadable in the paper**
- The helper library `data_analysislib` is not public. It holds the fit functions, mean matching and outlier rule.
- The amplifier baseline-rate p-value is garbled ("2 –12"), so it is not recorded.
- The IG single-unit median and interval ("1.8, 2.6, 5.3") cannot be read as printed.
- The SG mean-matched comparison at 26° prints one value where two are needed.
- The single-unit exclusions do not add up: 24 minus 8 is given as 17.
- The example units and the Figure 4 penetration are identified only in the code.
- The abstract and Discussion say large stimuli raise shared variability in SG layers. The main test in Figure 5F is not significant, and only the mean-matched analysis and the Figure 4 example support it.
