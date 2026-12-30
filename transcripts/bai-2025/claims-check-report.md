`claims/bai-2025.yaml` is ready for an attempt (`ready: true`). I corrected wording in 11 claims and the shared notes; no claim id, expected value, tolerance or p-value changed.

**Checker result**

`claims/bai-2025.yaml: 30 claims, 27 quotes, 24 statistical values, 2 problems`

The two problems are the quotes of `figs1-theta-cz-increase` and `figs2-theta-increase`. They come from the supplement PDF, which the main text file does not include. I compared both with the PDF by eye and they match word for word. With those two sentences transcribed into a second text file, the checker reports 0 problems.

**Changes, by claim**
- **`methods-explained-variance`**:
  - The statement said "adds little", which the paper does not say. It now says no significant increase, gives all the printed values, and covers the single classes.
  - The criterion now says that assigning the values to five, six and seven classes follows the printed order.
- **Eight claims from Figures 1 and 2** (`corrected` field, and note P1): the legends state FDR correction for the asterisks only. The printed "p < 0.01" for t = 2.82 does not fit a Benjamini-Hochberg correction, which gives about 0.013.
- **`occurrence-d-no-increase`**: the criterion said the paper reports no change for the duration of A and D and the coverage of D. The paper only leaves them out of the significant changes, so I reworded it.
- **`fig3c-rt-duration-b`**: Methods 2.6 also lists the number of lapses among the correlated scores, so it is added as a variant.
- **Shared notes**:
  - P0 now explains why the printed standard deviations are not used as tolerances.
  - P3 names one more open detail: whether FCz was put back before the average reference.
  - The opening comment records that the original study the paper cites for procedure details (reference 33) was not read.

The toolbox defaults and definitions cited in P4 and P6 match the MICROSTATELAB code at both cited commits. Every main finding has a claim, and none comes from outside this paper.

**What remains open**
- The paper names no test behind "no significant increase" in explained variance, and no measure or template for "highly similar" maps. Both decision rules are the registry's.
- The paper does not give the six excluded participants, the manual cleaning steps, the clustering settings or the maps used for backfitting. Outcomes for the microstate claims will rest on assumptions, and the allowed readings are listed.
- What was paired in the theta test (t = -26.23) is not stated, so both readings stand.
- The images of Figures 1 to 4 were not supplied, so I checked only their legends and the text.
