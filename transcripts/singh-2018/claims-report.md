I've written `claims/singh-2018.yaml` from the full text and the authors' own scripts. The quote checker finds 0 problems, and nothing is committed.

## Text and code read
- **Paper:** the full text from PubMed Central (PMC6524769), with Methods, Table 1 and all figure legends. There was no PDF or figure image.
- **Supplement:** not supplied (Table S1, Figures S1 and S2). I went ahead because the main findings rest on the main text. Only two claims point to it: `figs1-itpc-reduced-to-responses` and `figs2-classification-robust`.
- **Code:** the authors' MATLAB scripts dated 2018-03-05, from the PRED+CT share the paper points to. It has no version or commit. I did not open recordings or spreadsheets.
- **Values seen by accident:** the Figure 6 script has per-patient disease durations and theta differences typed into it, so I saw them. I computed nothing from them, and the file's header says so.
- **Other files in the share:** it also holds later, unrelated files from other people, which I listed but did not open.

## Claims

| | Count |
|---|---|
| Claims | 53 |
| With quotes | 53 |
| With statistics | 34 (41 tests) |
| With criteria | 53 |
| With expected values | 7 |

## Details left open, with the readings named
- **Reaction times:** mean or median; correct trials only or all trials with a response. No script covers Figure 1.
- **Error rate:** which trials form the denominator, and whether repeated trials count.
- **"Previous trial":** the last trial shown or the last one with a response. For the Gratton effect, also any previous trial or correct ones only.
- **Blink components:** the authors used a hand-made list, so the two automatic rules in their code are the readings.
- **Participant 824:** the scripts call session 2 bad, and I infer it is the OFF session. Readings are the group mean or session 1 for both states.
- **Within-group cluster test:** swap conditions within a participant, or shuffle as the code does.
- **Post-error ERP:** -55 and 15 ms (Results), or -25 and 25 ms (legend and code).
- **ON against OFF post-error effect:** interaction, main effect of medication, or a paired test.
- **Classifier:** the Abstract and Results swap sensitivity and specificity (69% and 72%), so both are allowed. "Chance" also has two readings.
- **UPDRS correlations:** the post-error difference alone, or all four theta differences.
- **Words without a measure:** "few", "similar", "central" and "highly stable" rest on my readings and are marked as assumptions.

## Problems in the paper to know about
- Several effects printed as p=0.05 work out slightly above it; F(1,54)=3.8 gives about 0.056. The file counts p as found if it rounds to 0.05.
- The Methods and code disagree on wavelet cycles, epoch length, post-error baseline, average-reference order and visit as an ANOVA factor. The Methods are followed, except that the main ANOVAs leave visit out, as the printed degrees of freedom require.
- The code reads the resting EEG from another task's recordings, so this dataset may not hold it. That affects the resting claims and the classifier claims.

## Missing from the paper
- The ANOVA numbers of Figures 7 and 8.
- The direction of the error and post-error main effects.
- The UPDRS and visit-number statistics.
- The contents of Figures S1 and S2.
