The claims file for `taylor-2025` is **ready for an attempt** (`ready: true`). I corrected 10 of the 33 claims and three of the opening-comment definitions; no expected value, tolerance or claim id changed.

## Checker result
`claims/taylor-2025.yaml: 33 claims, 32 quotes, 8 statistical values, 1 problems`

- **The one problem is a misprint in the paper.** It prints -0.008 as "-008" in the Jaccard interval, and Figure 4 agrees with -0.008.
- **This result needs the supplement's text**, which I extracted from the PDF. With only the stored `.txt`, the checker reports 9 problems: that value and 8 quotes that exist only in the supplement. One of the 8 is new, from my change to `supp-c-no-exclusions`.

I also checked the file against the paper's code and figures. I did not open the repository's EEG data or derived results.

## Changes
**Opening comment**
- **Image alignment (G):** the file said all untransformed images are aligned at the top left. In the code that is true only for Wasserstein; Jaccard images are centred on each other. Top-left alignment is now a variant.
- **ICA filter (V3):** I removed the remark that Supp. B shows the filter cutoff matters little. The script for that comparison filters both copies from data already cut at 40 Hz.
- **ICA breaks (V6, new):** the Methods leave the breaks between blocks out of the ICA fit, but the code has no such step.

**Claims**
- **`fig7-invariance-no-gain-poi`, `fig7b-p1-jaccard-variability`, `fig7b-jaccard-translation-worst`, `fig7-wasserstein-outperforms-jaccard`:** added the top-left Jaccard variant. The last also gains V5 (translation bounds), and the first no longer calls "-" the paper's reference.
- **`supp-b-ica-64-components-fail`, `supp-b-ica-lowpass-similar`:** now say which data each ICA copy is made from. The second follows the text, with the script's method as a variant.
- **`supp-c-no-exclusions`:** the quote covered only trial numbers, so I replaced it with the Supp. C sentence covering all three criteria.
- **`supp-d-controls-do-not-explain`:** restored "much" unique variance.
- **`supp-d-visual-size-early`:** the criterion credited the paper with an inference it does not make; it is now marked as an assumption.
- **`fig8-deep-not-final-layers`:** the paper does not define "deep", so the cut-off is now marked as an assumption.

I found no main finding without a claim, and no claim from outside this paper.

## Still open
- The paper gives no measure or test for "similar", "clear" or "did not greatly increase". Those outcomes rest on the readings named in the criteria.
- The time window in which a response drops an epoch is ambiguous in the text and missing from the code. Both readings are to be run.
- From reading the source, the code averages over time where the Methods concatenate samples (V1). It also appears to mislabel ß, ä, ö and ü in the neural distance matrices (V2). If so, the printed numbers do not come from the method the paper describes.
