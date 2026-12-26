I corrected `claims/itti-2006.yaml` and added the check entry with `ready: true`. Nothing was committed.

**Checker:** `21 claims, 20 quotes, 23 statistical values, 16 problems`

The result is the same before and after my edits. All 16 problems are "VALUE NOT FOUND" for p < 1e-10, because the text extraction garbles the exponent. I confirmed those p-values, and every number in Tables 1 and 2, on the rendered PDF pages. All quotes match.

**Changes to the opening comment, used by many criteria**
- **[K]:** both readings of the foveation constant contradicted Figure 2. They are replaced by two that fit it: the coarsest level is reached at 400 or at 530 pixels.
- **[levels], new:** the Methods say four pyramid levels, but Figure 2 draws five. Four is followed and five is a variant.
- **[refresh]:** both readings now cite the passages that support them.
- **[implementation]:** the paper does not cite the author's toolkit, so using it is now marked as an assumption.
- **Model:** added the across-scale competition and the 0.1 ms integration step.
- **Sign tests:** added a direction rule, so a significant result the wrong way no longer counts as support. The paper prints only p, so this rule is mine.
- **Data and dataset notes:** noted the paper's inconsistent observer counts, and corrected an unsupported "later software revision".

**Changes by claim**
- `table1-three-humans-predict-one`: added the reading where three selected traces predict a fourth trace of the same clip.
- `table1-random-at-chance`: the statement now says "on average over frames".
- `shifting-improves-salience`: most samples must now be lower, as `foveation-improves-salience` already required.
- `table2-variant-barely-affects-random`: the statement gives the printed p-values, not a "not significant" verdict the text never states.
- `intensity-least-affected`: "second" is now "a far second".

Every main finding has a claim, and none comes from outside the paper.

**Still open**
- The paper does not list its 15 clips, 45 traces or clip categories.
- K, the filters and the competition strength are not given, and the cited model papers were not supplied. Absolute scores therefore rest on assumptions.
- The sampling border is three map pixels in the text but about four in Figure 4a to 4c. The text is followed.
- The room photograph for the shifted variant (S.F) appears only in Figure 3, so claims that need it may be blocked.
- For random salience, Table 2 prints p ≥ .02 while the text also says p < .02. F = 3.82 gives 0.022, which fits the table.
- The Figure 5 tail measure is the reader's own, and `saccade-transients-seldom-in-saliency-map` has no method in the paper.

**Ready for an attempt:** yes.
