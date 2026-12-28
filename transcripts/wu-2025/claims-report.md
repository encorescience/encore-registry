I've written `claims/wu-2025.yaml` with 37 claims. It passes the checker with 0 problems when the SI Appendix text is supplied alongside the main text.

**Two quotes fail against the main text alone.** `figs2cd-opposite-directions` and `appendix2-space-time-symmetric-null` quote the SI Appendix, and `paper/` holds that only as a PDF. The second reader will need its extracted text.

## Text and code read
- **Paper:** the version of record (PMC11912477) and the full 26-page SI Appendix. I extracted the SI text with a PDF library in a temporary directory.
- **Code:** ClarkLabCode/TimeReversalSymmetry, commit `7ebd6d6`.
- **Data exposure:** that repository includes a copy of the NWB files, and listing it showed me their names. I opened no data files or notebook outputs. The Figure 1 and 4 panel images I read do show individual-fly points.

## Counts

| | Claims |
|---|---|
| Total | 37 |
| With quotes | 35 (the other 2 are marked `inferred`) |
| With statistics | 20 |
| With criteria | 37 |
| With expected values | 11 |
| Marked `data: elsewhere` | 12 (9 network, 2 analytical, 1 on stimulus definitions) |

By the code that writes it, the deposit covers only the 24 edge-tile stimuli. The Figure 1 and S2 claims may therefore not be testable on it.

## Details left open, with readings named
- **Holm-Bonferroni correction:** the legend says 6 comparisons per stimulus; the code uses fewer after pooling. Both are readings.
- **S20 time metric:** either tested separately (Figure 4B, not significant) or pooled (Figure S4A, p < 0.05).
- **"Typical" network fit:** the median r² over all models, or only over those above 0.8.
- **Number of network initializations:** 500 (Results and code) or 100 (SI Methods).
- **No threshold or test given:** "many" stimuli, "negligible" or "nonzero" network responses, and the depth trend. I used figure counts, signs or rank order. The cut-off of 6 of 8 cases for the depth trend is mine and is labelled so.

The code settled the 50 ms window offset, the handling of pooled values and the regression details; alternatives are listed as variants.

## Where the paper contradicts itself
- The Discussion says S4 strongly breaks time symmetry, but Figure S4A shows no significance mark for it.
- The Results say the six strongest contrast-time responses have no net edges, but the sixth in Figure S4B is S8, with +2 and +2.
- Two sentences disagree on whether Gaussian-trained networks break symmetry for S14.

## Missing from the supplied paper
- **Main figures:** these were not supplied. I read the Figure 1E–H and 4A–B significance marks from the repository's images, which may differ from print.
- **Edge-tile means:** the paper gives these only graphically, so I read them by eye from Figures S3 and S4, with the drawn SEM as tolerance.
- **Figures 6 and 7:** the text gives no numbers for symmetry breaking in the networks.
