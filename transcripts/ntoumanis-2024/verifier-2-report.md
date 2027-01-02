## 1. Outcomes

The claims file has 34 claims and the attempt record has 34 outcomes: 17 reproduced, 2 partially reproduced, 9 not reproduced and 6 blocked. The ids match, and the README and Summary tables agree with the record.

**I agree with all 34 stated outcomes.** Four differ from my round-1 outcomes, and the new outputs support each change:

| Claim | Round 1 → now | Basis |
|---|---|---|
| fig2-higher-order-isc | partially → not reproduced | Neither ACC ROI is significant (P = 0.289 and 0.138), in any seed or window (cell 51). The criterion needs one in each region. |
| figs1-isc-negative-correlation | partially → not reproduced | Under T1 the P-values are 0.081, 0.866 and 0.675 (cell 63). |
| figs1-acc-rol-not-significant | reproduced → not reproduced | The preACC has P = 0.009, and at most 0.028 in every window and variant (cell 66). |
| spatial-isc-no-group-difference | not reproduced → reproduced | The smallest corrected P under K1 is 0.143, or 0.104 to 0.187 over seeds (cell 72). |

**Assumptions.** No outcome carries `assumed: true`.
- **figs1-isc-negative-correlation should carry it, or the record should say why not.** Under T3 (204 volumes), a listed reading, the precuneus is significant (r = -0.317, P = 0.025), which would give partially reproduced. The choice of T1 is stated and reasonable, since the claims file names it the main reading, but the outcome rests on it.
- No other outcome that was tested under the alternative windows changes with the window.

**Fragile outcomes:**
- **tables3-significant-rois:** 11 of 20 are significant, one above the threshold of "more than half". With the paper's own noise components it is 9 of 20, which would be not reproduced. The notes give the 9 but not that consequence.
- **spatial-isc-no-group-difference:** the aligned spatial ISC is close to zero (about 0.000 to 0.0013 in the cell 72 plot), and alignment lowers it (cell 78). The absence of a difference is therefore weak evidence. Cell 61 gives this kind of caveat for fig3-none-higher, but cell 73 does not.

**Claims file against the paper:** the only misreading I found is the known one in shared method T ("plus 5 volumes"; `crop.py` adds 4). It is still in the file. The SI was not in my materials, so I could not check values taken from it.

## 2. Sentences the numbers do not support

**Wrong:**
1. **Record, isfc-vmpfc deviations:** "the code's Holm correction gives the opposite outcome and is shown". Holm leaves vmPFC–ACC significant (P = 0.043; "Holm 1", cell 84), so the outcome is the same. The notes of the same claim say so. This is left over from round 1.
2. **Record, finding 4:** "11 of the 166 atlas regions are out of view in at least one". Cell 7 lists 12, and cell 90 has 154 ROIs in view.
3. **Record, figs2 and figs5 deviations:** "Starting one TR later and 208 volumes are shown as variants". Cells 75 and 78 show no window variant.
4. **Cell 101:** "No outcome depends on this one TR", and **finding 3:** "No outcome of this attempt depends on it". This was not tested for figs2 and figs5. It holds for the other window-based claims.
5. **Record, figs4c and table2 deviations:** "the variant with the paper's own components is shown". Cells 99 and 87 show no such variant.

**Overstated or incomplete:**

6. **Cell 52 and record:** "with the paper's own noise components none is". In cell 54, with another seed, Precuneus_R (0.043) and Frontal_Med_Orb_L (0.044) are significant under that variant. The count depends on the seed. The round-1 response repeats the sentence.
7. **Cell 58 and record:** "The paper reports an uncorrected P so small that all five share the corrected 0.003". The paper reports only corrected values, so this is an inference.
8. **Cell 73 and record:** "Every difference is inside the paper's bound of 0.004". This is true of K1 only. Under K2 the precuneus is 0.0093 and the preACC -0.0048 (cell 72).
9. **Cell 79 and record:** "the same code raises it from 0.001 to 0.975". That used 10 features. With the 100 features used in the analysis it is 0.756, and 0.040 with more noise (cell 72).
10. **Cell 101:** "The behaviour reproduces to the printed digits … except for the printed median". The smallest corrected P of Table S2 is 0.092 here and .094 in the paper.
11. **Cell 101:** "The correlation of ISC with persuasion is significant in the preACC … and not in the three regions the paper names". This holds for the main reading. The precuneus is significant in three of the six other readings (cell 63).
12. **Cell 0:** "results that depend on draws are repeated under four more seeds". K2 is not repeated, and figs5 is repeated for one ROI only.
13. **Cell 11:** the number of noise components agrees with the paper's run, but the text omits that only 0.64 of the variance of the components found here lies in the space of the paper's (cell 8). Agreement in number is not agreement in content.
14. **README:** "found a mean of 43; the correction changed four outcomes". This matches my round-1 report, but the notebook does not print it. Cell 5 says only "several outcomes changed".

All other result sentences and notes match the outputs.

**My round-1 reasons** are given faithfully, close to my wording, with one omission. I rated figs1-acc-rol "reproduced, fragile", and the record gives only `reproduced`. Its reason does keep the evidence for the fragility.

## 3. Round-1 points

**Resolved:**
- **B1 (AROMA count):** the cause was found, and the mean is now 164 against 159.
- **B2 (window):** now follows the code, with the other start as a variant.
- **B3 (tSNR mask):** four masks were run, and none brings tSNR near the paper's value.
- **B4 (spatial ISC by denoising):** run with the paper's components and without AROMA.
- **B5 (figs2 against chance):** tested and stated.
- **B6 (substitute preprocessing):** stated in cell 5.
- **B7 (registration and ICA quality):** printed, with an overlay.
- **B8 (figs5, deterministic model):** added.
- **B9 (K2 permutation):** group means are now formed again each time.
- **C1 to C4:** answered by the same additions.

**Open:**
- **B10:** the claims file is unchanged. The record points to a questions file I do not have.
- **C5 (narrative start):** supported, not proven. See finding 3 in section 4.
- **C6 (choices fixed before results):** still cannot be checked. Cell 5 now says the slice timing was changed after the first results. The reason given is technical and sound, and the changes did not all favour the paper.
- **C7:** `docs/protocol.md` was not in my materials, so I could not check its rule for combining readings.

**What still bears on a conclusion:**
- the T1 or T3 choice for figs1-isc-negative-correlation;
- the denoising choice for tables3-significant-rois;
- the near-zero spatial ISC behind spatial-isc-no-group-difference;
- the untested window for figs2 and figs5.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** The four rated findings:

1. **No trial events (major): agree.** Cell 13 shows 0 product rows and 83% of scan time without events. Cell 2 shows that the events files are the same in 1.0.0 and 1.0.1.
2. **No bids, ratings or questionnaires (major): agree.** Cell 13 shows no behaviour files and only four columns in `participants.tsv`.
3. **Onsets one TR late (minor): agree, because it is unproven.** Cell 15 shows the fit of -2.50 s (-3.50 to -1.50). However, the finding uses the even onsets as a sign of doubling, and the paper says "we locked the narrative onset to the scanner triggers (indicating TR onsets)". With a TR of 2 s, true onsets in seconds would be even as well. The evenness is therefore no evidence, and the finding and cell 16 should say so. If the authors confirm the offset, the rating should be reconsidered, since nothing in the files shows it.
4. **Lower cerebellum out of view (minor): agree, but the count should be 12.** The output it names, `sanity`, is a tag shared by six cells (2, 4, 7, 8, 9 and 10). The evidence is in cell 7.

For the unrated finding on pairing by position, the named cell (57) shows the ISC part only. The connectivity part is in cell 81.

## 5. Plots

I opened all 34 images. None contradicts the printed numbers in a way that changes a conclusion.

| Cell | Problem |
|---|---|
| 72 | Shows each participant's spatial ISC with all 49 others, not the within-group ISC that K1 tests. The gap seen for the precuneus is about 0.0009, and the tested difference is 0.0019. The title does not say so. |
| 69 | Shows the ISC matrices and one model, not the result. A plot of r by model form against the paper's values is missing. The third matrix is drawn smaller than the other two. |
| 81 | Black numbers on the darkest cells (4.94, 5.05, 5.12) can hardly be read. The colour scale stops at 5, below two of them. |
| 18 | Axes labelled "participant" count from 0, so each is one below the participant number. |
| 75 | The five panels of the time course have different y ranges. |
| 84 | The only reference line is for uncorrected P = 0.05, while the outcome uses corrected P. It is labelled correctly. |
| 9 | The mean EPI of sub-4 is dark at the occipital pole, which suggests signal loss, misalignment or the edge of the field of view. Cell 11 does not mention it. |

**Missing plots:** finding 4 (field of view) has none, and a map or bar of coverage by ROI would show it. All tested claims have a plot, as do the two `major` findings, which share cell 13. That plot shows the missing events only.
