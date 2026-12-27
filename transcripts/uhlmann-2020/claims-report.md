I wrote `claims/uhlmann-2020.yaml`. `tools/claims_check.py` reports 25 claims, 24 quotes, 25 statistical values and 0 problems. Nothing was committed.

**Text read**
- I read the published open-access article as served by Europe PMC (PMC7268012), including the Methods, both fMRI tables and the full text of supplement Appendix S1.
- No PDF was supplied, so I saw the main figures only through their legends. No claim uses a value read from a plot.
- The paper links no analysis code. I read the public Psignifit4 repository (commit 5f7241f) for the toolbox defaults only.
- Of the dataset, I saw only the title and description on the archive.

**Claims**

| | Count |
|---|---|
| Claims | 25 |
| With a quote | 24 |
| Marked `inferred` (two questionnaire means, Supplementary Table 1) | 1 |
| With statistics | 18 |
| With a criterion | 24 |

The claim without a criterion is the questionnaire one, which its expected values settle. The claims cover:
- behaviour in the scanner and preparatory sessions
- movement durations
- hand ratings
- the fMRI main effects, interaction, overlap and baseline results

**Details the paper leaves open**
- **Psychometric fit:** the paper does not say how the guess and lapse rates were handled. The readings are (a) Psignifit4 defaults, both free, or (b) both fixed at 0.
- **Group fMRI model:** the paper does not say whether it had a subject factor. The readings are (a) none or (b) included. The printed threshold of T = 3.19 fits (a), with 88 degrees of freedom; (b) would give 3.22. Reading (a) decides and (b) is shown.
- **Movement durations:** the session is not stated. The readings are (a) preparatory or (b) fMRI.
- **Agency effect within each hand identity:** the test is not named. F(1, 22) implies a paired comparison with its own error term, which is what the criterion uses.
- **Figure 5b eigenvariates:** adjustment is not stated. Unadjusted values are used, as an assumption.
- **Posterior superior temporal sulcus:** the paper does not say how it was identified, and it is not a region of the AAL atlas used for labelling. It is reported but does not affect the outcome.
- **Smaller settings:** the variance assumptions, cluster connectivity, AAL version and slice timing are listed in the opening comment.

**For the second reader to check**
- The paper gives no rule for matching clusters between maps. I set one: the reported peak lies inside a cluster, or a local maximum lies within 8 mm of it. The file labels this as its own judging rule. The cut-offs for "partially reproduced" are also mine.
- The supplement's effect size for hand identity on preparatory slopes (0.089) does not follow from its F value, which gives 0.045. It equals partial eta squared, so it is noted and left out of the outcome.

**Missing from the paper:** nothing that stopped a claim from being written. The Psignifit4 options and the full group model specification are the gaps most likely to matter for the author.
