I've written `claims/grootswagers-2024.yaml` with 33 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC10798643), covering the main text, Methods, Table 1 and all legends.
- **Supplement:** only the captions of S1 to S8 Figs are in the text. The two supplied `.docx` files are the reviewers' comments and the authors' response.
- **Code:** `Tijl/features-eeg` at commit `dfc05dc`, plus the LDA classifier source in the CoSMoMVPA toolbox. I viewed five main figures and two supplementary ones as image files in that repository. I did not open its `results/` files or the dataset.

**Counts**

| Claims with | Number |
|---|---|
| Quote | 29 |
| `inferred` note (Table 1 numbers only) | 4 |
| Statistics | 7 |
| Expected values | 7 |
| Criterion | 33 |

- **Data used:** the behaviour-only claim is `elsewhere`, because the triplet data are in the GitHub repository. The two claims linking EEG to behaviour are `with_inputs`.
- **Tolerances for Table 1 times:** I used the further bound of the paper's interval, with a 4 ms minimum. Many printed intervals have zero width, and 4 ms is the stated time resolution.

**Open details with readings named**
- **Onset "<90ms":** all four features, or all but orientation. Table 1 gives orientation 92 and 96 ms.
- **Higher accuracy at 6.67 Hz:** at the peak, or averaged over the epoch.
- **"Central occipital" sensors:** a narrow or a broad set of channel labels.
- **Double peak and sustained EEG–behaviour correlation:** 6.67 Hz only, or both rates.
- **Two stages in time generalisation:** a block-mean test, or the block mean's sign plus at least one point with BF > 10.
- **Individual participants:** all four features in all 16, or a majority for orientation.
- **How long decoding lasts:** three readings for single features, two for conjunctions.
- **Orientation above chance in every subset:** by the means, or by Bayes factor.

Some cut-offs have no source in the paper, such as participant counts, "more than half" of time points, 100 ms for "very early" and most partial-reproduction limits. Only some are labelled in the file as the registry's, so the second reader should check them.

**Settled from the code where the Methods are silent**
- LDA regularisation is 0.01.
- The Bayes factor null interval ends at an effect size of 0.5.
- Neural dissimilarity uses two folds, odd and even sequences.
- Conjunction decoding leaves one sequence out.

**Where the paper and code disagree**
- **Time generalisation:** the code uses two folds, but the Methods imply leave-one-sequence-out. The Methods are followed and the code is a variant.
- **Confidence intervals:** the "95%" intervals are the 5th and 95th percentiles in the code.
- **Interaction time courses:** the code tests them against 0.5, not the stated chance level of 0.25. The claim uses 0.25.

**Missing from the paper**
- The S1 to S8 image files were not supplied. I did not view S2, S3, S4, S5, S7 or S8.
- The Methods mention correlations between neural and feature models but report no result, so there is no claim for them.
