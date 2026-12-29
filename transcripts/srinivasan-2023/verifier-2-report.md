**Verifier report, round 2: doi:10.1371/journal.pbio.3002206, DANDI:000167 version 0.220928.1306**

Cell indices count every cell from 0. The claims file has 50 claims. The attempt record has 50 outcomes: 34 reproduced, 12 partially reproduced, 4 not reproduced. I re-ran nothing.

## 1. Outcomes and assumptions

**I agree with all 50 stated outcomes.** They match the README and the notebook summaries. The three I disputed in round 1 (mouse-fig2g-overlap-low, mouse-figf-mixed-reliability, fly-fig6abe-learning) are now partially reproduced, as I argued.

**Fifteen outcomes carry `assumed: true`. Each assumption is stated and reasonable.**
- **13 mouse outcomes** rest on the smoothing and baseline of dF/F. The four mice of Table E, which played no part in the choice, support it (cells 30 and 33).
- **model-fig3c-feedforward-noise-implausible** rests on an APL gain of 10.
- **model-figk-size-independent** rests on averaging 200 circuits.

**Two flags are missing.**
- **figb-mouse-more-variable-than-fly** rests on using different size measures for the two species.
  - With the threshold subtracted in both, over significant trials, the fly has the higher mean CV: 0.766 against 0.757 (fly cell 39, rows 2 and 12). Its squared CV is also higher, 0.724 against 0.711.
  - The mouse stays higher with window means (0.426 against 0.396) and over all trials.
  - I accept "reproduced" for the sizes of the paper's code, but it should be marked as assumed.
- **mouse-odor-name-link** is partially reproduced with `suite2p` and `trial` in the summary table (mouse cell 123), yet it is not marked. The Summary and README say that every outcome that would change is marked. Either mark it or state the exception: its criterion names the paper's trace.

**Claims file**
- Every quote is in the paper's text, and I found no misreading of the paper.
- Three gaps in the criteria remain:
  - figb-mouse-more-variable-than-fly does not say which size measure applies to the fly. Its reference to mouse-figb-variability can be read as threshold-subtracted for both species, which would reverse the result.
  - mouse-fig2g-overlap-low does not say whether self pairs can settle it.
  - mouse-figf-mixed-reliability requires an excess at 4 or 5 responses. The paper does not state this, and its own data fail it.

## 2. Sentences against the printed outputs

The result texts agree with the outputs except as listed here. The record's notes repeat the result texts, so each correction applies to both.

**Contradicted or not supported**

1. **Record, responses for figb-mouse-more-variable-than-fly, fly-fig5ef-decoding and fly-fig6abe-learning:** "The new output is not available yet. Zenodo refused the entry's download with status 403 during this revision, so the fly notebook could not be run again, and the numbers in its text are those of the first run."
   - This is out of date. Fly cells 30, 33 and 39 print the new tables.
2. **Record, deviation of figb-mouse-more-variable-than-fly:** "with a like measure the difference disappears."
   - This holds only for threshold-subtracted sizes over significant trials. Window means still give 0.426 against 0.396, and all trials give 1.804 against 1.511 (fly cell 39).
3. **Mouse cell 53:** "windows a and c give 0.253 and 0.277 with dff, or more, all above the critical value."
   - Neither number is printed. Cell 52 shows one `suite2p` row in window c below the critical value.
4. **Mouse cell 40:** "Windows a and c miss the scale (0.211 and 0.293)."
   - Cell 39 prints only counts for these windows, so the two values cannot be traced.
5. **Mouse cell 119 and finding 8:** the video is "described as registered and motion corrected".
   - Cell 118 prints the title, frame counts and residual shifts, but no description. The outcome does not depend on it, but the statement that the shifts cannot be recovered does. Print the description.
6. **README:** "Most mouse outcomes turn on one step."
   - The record marks 13 of 33 mouse outcomes, or 14 with the link claim. "Many" would be accurate.
7. **README:** "With it nearly all printed values are met."
   - By my count 57 of the 69 expected mouse values are met. The misses are in mouse-fig2g-overlap-low, mouse-fig4g-overlap-dissimilar, mouse-fig5f-lda-auc, mouse-figc-knn-svm and mouse-figc-auc-similar-dissimilar.
8. **Finding 11:** "With Eq 3 simulated, cells of reliability 1 do not gain most in the main fly or in mouse 164."
   - For the fly this holds only with the 2.33 SD calls. With the deposited p-values, reliability 1 gains most (1.69 against 1.12 and 1.50; fly cell 33, rows 8 and 11). The finding cites only the mouse cell.

**True but incomplete, where the omission matters**

9. **Fly cell 40:** 'The rows "threshold subtracted" give the fly the mouse's measure.' The text does not say that these rows put the fly above the mouse.
10. **Fly cell 31:** "the last table shows what the decoder gives with shuffled odors." No result is given.
    - Shuffled odors give reliable KCs an accuracy of 0.481 against 0.571 observed (p 0.333).
    - The lead over unreliable KCs is 0.320 shuffled against 0.286 observed (cell 30).
    - The fly accuracy with the code's split is therefore no evidence that reliable KCs carry more odor information.
11. **Fly cell 34:** the text does not say that with the deposited p-values the gain is largest at reliability 1 in all 8 readings (cell 33). Cells 13 and 16 do report both call rules.
12. **Mouse cell 93:** the p value for unreliable cells is missing. Their AUC of 0.628 has p 0.050 with the code's split, and 0.535 has p 0.358 with 5 folds (cell 92). The paper's claim that unreliable cells carry information rests on this value.
13. **Mouse cell 99:** "negatively related with 5 folds under all five seeds" holds for trial-pair correlations. With averaged vectors only one of five seeds reaches p below 0.05 (cell 98).
14. **Finding 6:** mouse 163 is left out. It is given as 16 weeks and is about 31 by its dates (cell 15).

**Round-1 reasons.** The record gives all 50 outcomes and reasons in my own words, with the related problems quoted. It places them correctly.

I cannot check the notes on earlier outcomes and "the reader's answer". `questions/srinivasan-2023.yaml` is not in my materials.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 decoder leakage | Resolved for the mouse. For the fly the null is run but not reported (item 10). |
| B2 video | Resolved, except for the unprinted description (item 5). |
| B3 two fly call rules | Resolved. |
| B4 tie in the fly gain | Resolved. Cell 33 prints the exact tie and uses a strict test. |
| B5 unlike sizes | Partly resolved. The rows were added, but their result is not stated (item 9). |
| B6, B7 criteria | Outcomes resolved. The claims file is unchanged, and the record says both questions are with a reader. |
| B8 tuned trace, pre-odor calls | Resolved. |
| B9, B10, B11 model choices | Resolved by the added runs (model cells 9, 12 and 18). |
| B12 rows without pairs | Resolved for Figure 6 and Figure I. In mouse cell 79, window a with dff still shows `no_pairs` 0, although cell 80 says no pair passes the cut-off. The outcome is unaffected. |
| C, R code | The docstrings now quote R lines. I cannot check them against the source. |
| C, 918 units | Still undefined in the paper, and stated as such. |

**What remains that bears on a conclusion**
- The like-for-like CV result and the missing assumption flag for figb-mouse-more-variable-than-fly.
- The fly decoder null, which cell 31 should state in numbers.
- The weak evidence for unreliable cells in mouse-fig5f-lda-auc.
- The two criterion questions, either of which could move an outcome to reproduced.

None of these changes an outcome under the criteria as written.

## 4. Critical findings

**No finding is rated `critical`.** Of the 23 findings, 1 is `major`, 9 are `minor` and 13 have no severity.

I see no finding that must be `critical`. One rating deserves a second look:
- **Finding 4** combines the area label V1 with template optical fields and is rated `minor`.
- Mouse cell 15 shows V1 in version 0.220928.1306 and PCX in 0.230720.2001, so `fixed_in` is supported.
- The template microscope names are evident from their values. V1 looks like a real area, and a search by brain region would misfile these recordings.
- I would make the V1 label its own finding and rate it `major`. It falls short of `critical` because the template values beside it and the odor series warn the user.
