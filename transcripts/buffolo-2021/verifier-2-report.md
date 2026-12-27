# Round 2 verifier report

Cell numbers are 0-based positions in the round-2 notebook. I did not download the dataset or re-run the notebook. From the values printed in cells 5 and 16 I recomputed the t tests for Figures 1e, 1h and 3 (24 h). I did the same for the three Figure 6b contrasts, with and without the block factor. All match the printed results. I did not recompute the Dunn, Mann-Whitney and Kolmogorov-Smirnov values in this round.

## 1. Outcomes and assumptions

The claims file has 42 claims and the attempt record has 42 outcomes with the same ids: 2 reproduced, 2 not reproduced, 38 blocked. The summary table in cell 34 agrees with the record on every row.

| Claim | Stated outcome | Agree? | Assumption |
|---|---|---|---|
| fig1e-neuron-rest-protein-up | not_reproduced | Yes. Cell 20: 1.267 vs 1.000, t test p = 0.0541, Mann-Whitney 0.109 to 0.132. | None marked. The column-to-panel match is stated and reasonable. |
| fig1h-neuron-nuclear-bcatenin-up | reproduced, assumed | Yes, for the deposited values. Cell 23: p = 0.0004. | One value is one data point. It is stated, with the pseudoreplication risk. It is acceptable only with that limit, because the claims file reads four points per group and the record has 26 and 30. |
| fig6b-control-excitatory-density-down | not_reproduced, assumed | Yes. Cell 27: uncorrected p = 0.157, corrected 0.31 to 0.94. | Same assumption, stated and reasonable. No listed variant of the ANOVA or Dunn's test reaches 0.05. |
| fig6b-rest-ko-occludes-excitatory-density | reproduced, assumed | Yes, by the letter of the criterion. Cell 29: uncorrected p = 0.143. | Same assumption, stated and reasonable. It is not evidence of occlusion, and the record says so. |
| The other 38 claims | blocked: data_missing | Yes. | None. |

**One assumption is not stated.** The Figure 6b sheet is headed only "VGLUT puncta" (cell 3). The criterion's measure is VGLUT1/Homer1 double-positive boutons. Cell 6 matches the sheet to Figure 6b without mentioning this, and cell 26 titles the plot "VGLUT1/Homer1 puncta". The records for 1e and 1h list their column match as a deviation, but the Figure 6b records do not. The match is reasonable, because Figure 6b is the only panel with these groups and this marker.

**Claims file against the paper.** I found no misreading that changes an outcome. Two points from round 1 stand:
- The Figure 6b criterion says the legend does not settle whether a point is a count or a mean. It does not mention the legend's "mean number of excitatory boutons".
- The Figure 5 and 6 criteria omit the Methods' rule of Kruskal-Wallis/Dunn for non-normal data.

## 2. Sentences checked against the outputs

The numbers in the "Result" conclusions, the Summary, the README and the notes match the outputs. These sentences go further than the outputs do:

1. **Cell 30, Result:** "the decreases in the two viruses do not differ (interaction p = 0.754)". A non-significant interaction does not show equality. "Do not differ significantly" is supported. Cell 29 also prints relative changes of -57% (ΔCre) and -24% (Cre), which no conclusion or note mentions. They lean the paper's way and should be given.
2. **Cell 34, Summary:** "Four blank cells among the ΔCre vehicle VGLUT values stand where the normalisation implies counts of 1, 0, 0 and 0." The caveat in cell 14 and finding 3, that this is an inference from divisors found in the data, is missing here.
3. **README:** "every nonzero VGLUT and β-catenin value is a whole number divided by the control mean of one block". For VGLUT blocks 1 and 3 the divisor is not the mean of the deposited controls (cell 13: 23/8 against 22/6, and 19/9 against 19/7). It is the control mean only if the inferred missing counts are added.
4. **Finding 2:** "The unit decides whether that comparison is significant." Cell 23 gives p = 0.19 for two block means per group, a test with almost no power, and the blocks are not known to be experiments. The fig1h notes give the power caveat and the finding does not.
5. **Finding 7 (and cells 18 and 34):** "The spread of the controls is lost". This holds for protein. For mRNA, two of the eight controls differ from the repeated value (cell 17: 1.159 and 0.915 times it), so setting each control to 1 does not explain all eight.
6. **Response to fig6b-rest-ko-occludes:** "The conclusion, the summary, the notes and the README now say that it is reproduced by the letter of the criterion only". Only the conclusion and the README use that wording. The notes and Summary make the same point in other words, and the Summary table says only "reproduced (rests on an assumption)".

Two kinds of statement rest on no printed output:
- The Zenodo search is not shown in the notebook. My own title search in round 1 found no companion record.
- `questions/buffolo-2021.yaml` is not among my materials, so I cannot confirm the questions said to be there.

**My round-1 reasons.** They are recorded faithfully, mostly verbatim, with these gaps:
- The cell numbers in them (16, 18, 21, 22, 24) refer to the first notebook. The same material is now in cells 20, 23, 27, 29 and 32, and the record does not say so.
- B5 is cut to "`two_way(block=True)` is never called", without my estimates (p about 0.29 and 0.07).
- B3 leaves out my statement that Lilliefors rejects normality in three of four groups.
- B1 leaves out the four plotted points per group.
- B6 and B9 are not recorded as reasons. B10 appears only in a response. The substance of B6 is in finding 3.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, unit for fig1h | Resolved as disclosure (cells 22 and 24, notes, README). The unit itself is still unknown. |
| B2, occlusion wording | Resolved (cell 30, notes, README). |
| B3, normality rule | Resolved. Cells 25, 26 and 28 quote the rule and print both forms of the test and Dunn's test. |
| B4, fig6bd implication | Resolved (cell 33 and notes). |
| B5, block-adjusted ANOVA | Resolved (cells 26, 27, 29 and 32). I reproduced the values. |
| B6, missing controls and data-derived steps | Resolved in cells 12 and 14, except for the Summary wording (section 2, item 2). |
| B7, control variance | Resolved (cell 33 and notes). |
| B8, column headings | Resolved for the IL-1β protein columns (cells 6 and 10). |
| B9, hand-typed table | Resolved by disclosure (cell 0). |
| B10, claims file | Open. The record says it was sent to a reader as two questions. |
| Raw values and block assignment not printed | Resolved (cells 5 and 16). The block given to each zero is reasonable, and both choices for the two ambiguous zeros are run. |

**What remains that bears on a conclusion:**
- **Data point:** what one deposited value is in Figures 1h and 6b. This limits both reproduced outcomes and the Figure 6b non-reproduction. Only the paper's authors can settle it.
- **Match to the published panels:** whether the deposited values are the plotted ones. Cell 6 says this cannot be checked.
- **Marker in Figure 6b:** the unstated step from "VGLUT puncta" to VGLUT1/Homer1 boutons (section 1).

None of these changes a stated outcome on the present materials.

## 4. Critical findings

No finding is rated `critical`. Findings 1 to 4 are `major`, 5 to 7 are `minor`, and 8 and 9 have no severity. None gives `versions` or `fixed_in`.

I would not raise any to `critical`. The nearest is finding 3, the blank ΔCre vehicle controls. Cell 13 shows what it states, and `major` is right for these reasons:
- The blanks and the control mean of 1.20 are visible in the file.
- The omission is an inference.
- Filling the values in changes neither tested Figure 6b outcome (cells 27 and 29). It does make the excitatory half of the blocked claim fig6bd significant under every family (cell 32).
