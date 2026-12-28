# Round 2 verification: fayat-2024-01

I worked from the printed outputs, the claims file and the paper text. I did not download the dataset, re-run the notebooks or run the helpers. `docs/protocol.md` and `questions/fayat-2024.yaml` were not supplied, so I could not check what the record says about them. I count 56 claims in both files: 29 reproduced, 6 partially reproduced, 2 not reproduced and 19 blocked.

## 1. Outcomes and assumptions

**I agree with all 56 stated outcomes.** This includes the two where my round-1 outcome differed and the author kept theirs:

- **fig6a-hmm-16-states, reproduced (seed-sensitive).** I now accept this.
  - The criterion makes Viterbi training the main reading, and the claim's own seed gives 17, within tolerance.
  - The support is weak, and the notebook says so. Only 2 of 5 Viterbi seeds and 2 of 5 Baum-Welch seeds are within tolerance (`sequences` cell 5).
- **fig6b-transitions-within-categories, reproduced (assumed, seed-sensitive).** I now accept this.
  - Summed emission fits the Fig 6 legend ("dominant main behavioral category"), and all five Baum-Welch models meet both parts (cell 10).
  - Only 2 of 5 Viterbi seeds do. With the most likely cluster as category, the outcome would be partial. Both facts are stated.

**The changed outcomes are right.**
- fig5c is not reproduced: the main anG,x peak is at 7.85 Hz.
- kpms-misses is partially reproduced: overlap is 0.50, and the main syllable is shared in three rats.

**The ten outcomes marked `assumed: true` state their assumption, and each is reasonable:** segmentation-durations, pca-30, fig1c-outliers, s2, s3, fig2a, fig3a-fastest, fig4b, fig6b and kpms-misses.

**Three outcomes rest on an assumption but lack the flag.** The text discloses it each time, and no outcome changes.
- **cluster-identity-link:** all 45 shares match only if S6 Table leaves outliers out of its totals. With all segments, 43 of 45 match on segments and 34 of 45 on time (`clusters` cell 10), which would be partial. The assumption is well supported.
- **fig2b-constant-rotation-angle and fig2b-duration-falls-with-speed:** both leave out the sparse clusters, the choice flagged as assumed in fig2a. No values with them included are printed.

**Where the claims file misreads or under-specifies the paper:**
- **pca-30:** it says the number is "the minimum of the cross-validation error". `estim_ncp` returns the component before the first rise. The minimum is at 38, outside tolerance, while the function returns 30. The paper used the function, so the outcome stands, but the criterion's wording should be reported.
- **fig4b:** it copies the printed °/s correctly, but its readings omit that WaveletComp standardises the signal.
- **fig5c:** it takes the anG,x axis from a figure whose panels appear exchanged. The quoted text names no axis.

## 2. Sentences against outputs

**Not supported by the numbers:**

1. `model_selection` cell 17: "These steps take about 5 minutes here". The record's note on dissect-faster-than-kpms says the same: "take about 5 minutes without UMAP". Cell 16 prints **4.0 min** (26 + 82 + 125 + 5 s).
2. Record, finding 2: "values reach 4.09 g on each axis". `clusters` cell 6 prints 4.044, 4.014 and 4.088 g. Only z reaches 4.09. The Summary's "Accelerations reach 4.09 g" is correct.
3. Record, finding 11: "the only one that gives back most deposited change points". In `segmentation` cell 5, five other recordings also share more than half (0.638, 0.623, 0.550, 0.509, 0.503 and 0.502, which is six counting the last). "By far the largest share (94.8%, next 63.8%)" would be supported.

**Stronger than the outputs allow, or incomplete:**

4. `clusters` cell 59: "The score of Fig 4B was therefore computed with radians and the unit is misprinted". The match within 0.004 is strong evidence, but this is an inference. The record's "most likely a misprint" is the right wording.
5. `clusters` cell 90: "Figs 2 and 3A leave out the sparse clusters, without saying so". The outcomes treat this as an assumption, and finding 14 asks the authors about it.
6. `sequences` cell 11: "one only the second and two neither". For seed +4000 the rearing–locomotion value is `nan`, as that model has no locomotion state. The second part is undefined there, not failed.
7. `sequences` cell 6 and the fig6a note do not say that 277 to 280 of 300 Baum-Welch fits stopped at the 100-iteration cap (cell 5). The paper also used 100 iterations, so this is a caveat, not an error.

I found no other mismatch in the "**Result:" conclusions, the Summaries, the README or the record's notes. The README's claim groupings (four, six, eight and ten) match the claims file.

**My round-1 reasons** are in my own words, with only punctuation changed and problem numbers added. Some points are left out:
- **fig6a:** my synthetic result (9, 6 and 10 states against a true 6) and the BIC gap of about 28,000. The response does confirm the point with new simulations.
- **fig1c:** my split of the non-shake outliers at 1 s. The note reports it.

Neither omission misrepresents me.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig4b, rad/s | Resolved. Medians are tabulated beside Fig 4B, and the dependence on the reading is stated. |
| 2. fig5c, exchanged panels | Resolved. Outcome changed, and the inconsistency is recorded. |
| 3. Viterbi and the number of states | Resolved as disclosure. Five Baum-Welch seeds, simulations and fixed 16-state models were added. |
| 4. Collapsed states | Resolved. Distinct sequences are counted, and one-to-one naming was added. |
| 5. fig6b category rule | Resolved. The choice is justified, and the alternative outcome is stated. |
| 6. s3 measures | Resolved. Independent bursts, the example shake and the 0.1 default were added. |
| 7. s12a bin edge | Resolved. It was already shown. |
| 8. kpms 0.5% cut | Resolved. Cuts from 0 to 5% are shown. |
| 9. fig1c neighbours | Resolved. |
| 10. s2 grid | Resolved for the adopted reading, with ten fits at all four K. The grid still has only four values, as disclosed. |
| 11. Missing samples | Resolved. It is now finding 1. |
| 12. Eighth cluster | Resolved. |
| Section C: figure-scale spectra, best run, CPU timing | Resolved, apart from the timing figure in item 1 above. |

**What remains that bears on a conclusion:**
- **Training method (fig6a, fig6b, fig6c, s11).** Only the authors can say which was used. With 16 states fixed, one Baum-Welch model of five meets fig6b, fig6c, s8 and s11 together (`sequences` cell 22). The partial and negative outcomes for fig6c and s11 may therefore reflect the training, not the paper.
- **Criterion wording (fig4b, fig5c).** With rad/s, fig4b would be fully reproduced. With ω,x instead of anG,x, the peaks at 3.92 and 7.58 Hz would meet fig5c.
- **s3** still has no measure from the paper, and its two measures disagree in direction.
- **S1–S14 Figs** were not supplied, so claims on them rest on legends and text.

The text errors in section 2 should be corrected. None changes an outcome.

## 4. Critical findings

**No finding is rated `critical`.** The record lists 22 findings. Five carry a severity: 1, 4 and 5 are major, and 2 and 3 are minor. None gives `versions` or `fixed_in`.

I would not raise any to critical. The nearest candidate is **finding 1** (missing samples):
- `clusters` cells 3 and 5 show what it states: 14 of 32 blocks, 3.4% of steps skipping, and 18,005 counts against about 17,400 rows.
- The deposited counter reveals the gaps, so the files do show the problem.
- `major` is defensible, because the description omits it and row-based times are off by about 3.5%. It did not change any outcome here.
