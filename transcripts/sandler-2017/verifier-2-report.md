## 1. Outcomes and assumptions

Cell numbers are zero-based positions in the re-executed notebook. The claims file has 31 claims and the record has 31 outcomes, one for each:

- 4 reproduced
- 3 partially reproduced
- 24 blocked: 22 `data_missing`, 1 `metadata_insufficient`, 1 `methods_underspecified`

I agree with all 31.

| Claim | Stated outcome | Agree | Assumption |
|---|---|---|---|
| fig3ab-filter-theta-peaks | partially reproduced, assumed | yes | Stated and reasonable. Theta as 4 to 9 Hz has support in the paper: "high theta range (8–9 Hz)", and the averages are said to generalise that example. With 4 to 7 Hz the outcome is not reproduced, as the record says. |
| fig3b-feedback-theta-reduced | partially reproduced, assumed | yes | Stated and reasonable. Normalised power rests on the Figure 2C legend. The 1024-point transform rests on frequencies the paper reads from its spectra. |
| fig3a-feedforward-theta-unchanged | reproduced | yes | No flag needed. Every reading in cell 23 gives P ≥ 0.288. |
| feedforward-ei-unchanged | reproduced | yes | None. Cell 29 gives P = 0.236. |
| feedback-ei-increased | partially reproduced | yes | None. Cell 32 gives P = 0.043 and 0.41 points. |
| fig4a-feedforward-gpdm-shapes | reproduced, assumed | yes | Stated and reasonable. Four readings are listed: unscaled filters, wide theta band, local peak, first phase. The deposited modes prove the first for the authors' own SVD. |
| fig4b-feedback-gpdm-shapes | reproduced, assumed | yes | Stated and reasonable: unscaled filters, wide band, fine grid. |
| three-gpdms-sufficient | blocked, methods underspecified | yes | None |
| fig2-example-system | blocked, metadata insufficient | yes | None |
| mvar-significant-models | blocked, data missing | yes | None |
| The other 21 claims | blocked, data missing | yes | None |

I found no place where the claims file misreads the paper in a way that affects a tested claim.

## 2. Sentences checked against the outputs

The numbers in the Result cells, Summary, README and record notes match the printed outputs. These sentences go further than the outputs, or cannot be checked against them. None changes an outcome.

1. **Record, deviations of fig3b and feedback-ei-increased:** "Neighbouring columns are more alike than chance, so P is probably too small".
   - Cell 12 shows this clearly for feedforward filters only.
   - For feedback the excess is small: 0.552 against 0.514 in control, and 0.557 against 0.535 under THC, with P = 0.043 to 0.054.
   - Cell 13 describes the feedback result correctly, then says of all filters "The filters are therefore not independent". Both texts should separate the two kinds of filter.
2. **Record, fig3b notes:** "The paper's P < .001 holds in 4 to 7 Hz only for lengths near 75 points (75 and 80 of those printed)". Cell 19 prints P for only 14 of the 182 lengths in the sweep, so "only" is not shown.
3. **Record, fig3ab notes:** exponential decays "give the same series of peaks". Cell 26 shows nearly the same frequencies, and the feedforward THC average has only the first two peaks. Cell 27 has the correct wording, "nearly the same frequencies".
4. **Record, fig3ab deviations:** "Filters are treated as independent, as in the paper's test." No test is run or reported for this claim.
5. **Record, three-gpdms-sufficient notes:** "Two earlier modelling papers of the group were looked for ... could not be read from here". Nothing in the notebook shows this, so I could not check it.
6. **Omission, cell 21 and the fig3b notes:** three other spectra in cell 19 are not significant: normalised amplitude (P = 0.112), Welch (P = 0.278) and multitaper (P = 0.060).
   - Cell 20 explains why Welch and multitaper are unsuitable. Neither the conclusion nor the notes mention the amplitude result.
7. **Omission, cells 27, 36 and 39:** the conclusions say which peaks fall outside 4 to 7 Hz but not what outcome that band would give. It would be not reproduced for fig3ab and partially reproduced for fig4a and fig4b. The record states all three.

The record gives my round-1 reasons faithfully, in my words or close condensations. Two details were dropped:

- **fig3b:** my remark that the 128-point grid shows the 7.81 Hz trough but has no point within 3.5 ± 0.35 Hz.
- **fig4a and fig4b:** my remark that unit-norm scaling would change both outcomes.

The notebook and notes cover both, so nothing is misrepresented.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. fig3b depends on the spectrum choice | Resolved. Cells 19 to 21 state it in both directions and add the sweep of lengths. |
| 2. "Mean removed" peaks are artefacts | Resolved. Cell 26 adds decaying test filters, and cell 27 says these peaks are no evidence. I ran the helper on the same decays and got the same frequencies. |
| 3. fig4a part (c) depends on the reading | Resolved. Cell 35 prints both readings, and cell 36 says which is used and what the other gives. |
| 4. Mode strengths by condition not shown | Resolved. Cell 41 has all six modes. |
| 5. Deposited modes come from THC filters | No change was needed. It is reported in cells 16 and 17 and in finding 4. |
| 6. Theta support is for 4 to 9 Hz only | Resolved in cells 27, 36, 39 and 49. |
| 7. Feedforward mode 1 upside down | Resolved. The first bin is now +0.976 (cell 35 and its plot). |
| 8. Filters treated as independent | Resolved as far as the files allow (cells 12, 13, 33). |
| Column order untested | Resolved in cell 12. |
| Nearby transform lengths untested | Resolved in cell 19. |

I tested the new helper `dependent_p` on synthetic data with the feedback sample sizes, 1500 runs per case:

| Synthetic filters | Mann-Whitney false positives | `dependent_p` false positives, reach 5 to 20 |
|---|---|---|
| Independent | 6.3% | 6.3 to 7.3% |
| Related in blocks of 10 | 35% | 16 to 9% |

The check works in the right direction but does not fully correct strong dependence, so its P values may still be too small.

What remains that bears on a conclusion:

- **fig3b, size.** The size and the significance depend on a spectrum the paper does not describe. Only the authors can settle this.
- **fig3b, grid argument.** The grid explanation is sound but incomplete. By my calculation, 50 of the 182 lengths have a single grid frequency in 4 to 7 Hz, and 30 of them match. The matches occur where that frequency lies between about 5.4 and 6.7 Hz. A single frequency is therefore not enough for a match, and the text could say so.
- **feedback-ei-increased.** P = 0.043 does not survive the allowance for related neighbours (0.065 at a reach of 5). The conclusion says this. The outcome correctly follows the paper's test.

## 4. Findings

No finding is rated `critical`, and I would not raise any to `critical`. No finding gives `versions` or `fixed_in`.

| No. | Rating | Does the named cell show it? | My rating |
|---|---|---|---|
| 1, no recordings | major | Yes, cell 8. The count of 22 blocked claims matches the record. | major |
| 2, no identifiers | major | Partly. Cell 10 shows the missing labels. The cosines (0.247 against 0.153, 0.216 against 0.136) are in cell 12, which the finding does not name. | major |
| 3, modes in reverse order | minor | Yes, cell 14. | minor |
| 4, modes from THC filters only | minor | Yes, cell 16. The cosines are 1 and the largest differences are 7.8e-16 and 4.4e-16. | minor |
| 5 to 8, methods unavailable | none | They name no cell. Their numbers match cells 19 (finding 5), 16 (6), 5 (7) and 32 (8). | none needed |

Finding 4 comes closest to `critical`, because nothing in the files says the modes come from THC filters alone. I keep it at minor: the modes differ little from those of all filters (lowest cosine 0.979), and both sets give the same outcomes for fig4a and fig4b.

I did not download the data or re-run the notebook. `docs/protocol.md` and the paper's figures were not among my files, so I could not check the record's reference to protocol step 1.6 or compare the plots with Figures 3 and 4.
