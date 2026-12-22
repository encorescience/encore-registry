I checked `claims/adams-2017.yaml` against the paper, corrected what the paper shows is wrong, and marked the file ready. Nothing is committed or pushed.

**Checker result**
- Before my changes: `claims/adams-2017.yaml: 14 claims, 14 quotes, 2 statistical values, 0 problems`
- After: `claims/adams-2017.yaml: 15 claims, 15 quotes, 2 statistical values, 0 problems`

**Changes**
- **Opening comment, open details:**
  - **O1 (how Group A was evaluated):** added a fifth reading, (e), in which the metrics are computed in each of the ten folds and then averaged. The paper says "results from the ten k-folds were then averaged to produce a single estimation". `table7-fig6-group-a` now runs O1 readings a to e.
  - **O3 (scikit-learn defaults):** the file named only version 0.19, which came out after data collection ended in March 2017. It now names the 2017 releases, 0.18 or 0.19.
  - **O7 (Group B recordings):** it said, from outside the paper, that one Group B cohort "typed at two visits". The paper says nothing about visits, so it is now the open question of how to treat a subject with more than one recording.
  - **O8 (Group B key mapping):** it put the semicolon and slash among the right-hand keys. Table 6 says punctuation keys were removed from Group B, so the mapping now covers letter keys only.
  - **Folds:** the file fixed the folds as unshuffled and called this unable to change the outcome. Fold assignment can change it, and the paper says the data were separated "randomly". Folds and the 65:35 split are now drawn at random with the stated seeds.
- **`table3-all-participants`:** the statement gave the Medium (70) and Severe (24) counts, but the expected values lacked them. I added both from Table 3, with 10% tolerance.
- **`table3-analysis-subset`:** I added 27 female and the sidedness counts (7 left, 8 right, 5 none) to the expected values, for the same reason.
- **`ensemble-better-than-single-models`, `lda-improves-accuracy`, `weight-1-2-optimal`:** the source said "paragraph 3", which is ambiguous because of a bulleted list. It now says "the paragraph after the list".
- **New claim `abstract-two-groups-combined`:** the abstract's headline result had no claim: 96% sensitivity, 97% specificity and an AUC of 0.98 over both groups. The paper doesn't say how the two groups were combined, so the claim allows two readings: the mean of the two groups' values, or counts pooled over all 103 subjects.

The other claims' statements, quotes, statistics, expected values and tolerances match the paper. The two Welch F tests are results, not thresholds.

**Still open**
- Eq 1 and Eq 2 were lost when the text was extracted, and no PDF was available. The exact form of the weighted mean that combines the two feature groups (O2) still can't be read.
- Fig 3, the keyboard area the software captured, is only an image. The Group B key mapping rests on a standard touch-typing split.
- Several analyses the paper describes without detail use readings the claims file chose: the weights tried, the preliminary single-feature analysis, and the "less than 400 words" figure. Each criterion says so.

**Ready:** yes. The `checks` entry is added with `ready: true`.
