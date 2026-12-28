I wrote `claims/zhu-2026.yaml` with 28 claims. The file passes the schema and all 28 quotes are found word for word. The checker still reports one problem: it can't parse the p-value printed as "1.1*10 –6" (`glm-bown-asymmetry`). I confirmed that value by reading, and the checker exits non-zero because of it.

## Text and code read
- **Paper:** the version of record (Europe PMC JATS, PMC12774416), covering the main text, Methods and all legends.
- **Code:** `szhu-007/zhu_v1_interlaminar-signal-flow`, commit `7df0a2a`. It starts from stored indices and stored significant cross-correlograms (CCGs). It has no code for the ownership index, its ANOVA, the CCG smoothing or the asymmetry.

## Claims

| Total | Quotes | Statistics | Criteria | Expected values |
|---|---|---|---|---|
| 28 | 28 | 16 | 28 | 21 |

## Missing from the paper text
- **Supplementary files 1 to 3:** only their titles are present. I went ahead because the Results print the main numbers of files 1 and 3.
- **Supplementary file 2 and Figure 4 supplement 1:** the per-recording asymmetries and the figure's shifts and p-values are not in the text. Four claims are therefore judged on direction and test only: `asymmetry-shift-each-recording`, `fig4s1a-peak-lag-shift`, `fig4s1b-all-pairs-shift` (which also has expected pair counts) and `fig4s1cd-stricter-criterion`.

## Printed numbers that disagree
- **CRF interlaminar pairs:** the total is given as 2573, but the four recordings sum to 2323. Both are readings. 2323 also falls within 10% of 2573, so the author must state which one matches.
- **pen4 ownership fraction:** 8.4% is impossible with 148 neurons. The other numbers imply 15 neurons, which is 10.1% of 148 or 8.4% of 179 (pen2's size). The readings are the printed value and the count over 179.
- **Laminar counts:** they sum to 569 neurons and 123 selective ones, not 621 and 133. The file notes this.

## Details left open, with the readings named
- **Population's optimal orientation:** the one nearest the grating preference, or the one with the largest mean response to the ownership stimuli.
- **ANOVA observations:** one value per trial is the only workable reading. The sums of squares type is not stated, so MATLAB's default is used.
- **Trials in nCRF CCGs:** all 8x8 objects, all objects including 4x4, or 8x8 at the optimal orientation.
- **PSTH kept by the jitter correction:** pooled over trials, or within each condition.
- **Minimum flank SD:** the code requires one but gives no value, so zero is used.
- **Mode of orientation differences:** whole degrees, or bins of 2 or 10 degrees.
- **Example neurons:** they are not identified, so a match shows only that such neurons exist.
- **"Unimodal" and lag growing with distance:** the paper names no test. The readings are stated, and the outcomes are marked as resting on an assumption.
- **"Consistent" across recordings:** all 16 comparisons shift, or each recording shifts when pooled.
- **LC index:** no formula is given, so the ownership formula is used with side and contrast exchanged.
- **GLM R²:** ordinary or adjusted.
- **Receptive field overlap (Figure 1C):** no measure and no usable reading, so it is likely `methods_underspecified`.
- **0.05 level:** the paper states it only for the ANOVA and in the Figure 2 legend. It is applied to the other tests as a convention.

I did not look at the dataset's files or its README, and nothing was committed.
