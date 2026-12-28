Round 1 is answered and recorded. The verifier agreed with all 42 outcomes, so none changed: 2 reproduced, 2 not reproduced and 38 blocked for missing data. The entry was re-run and passes its checks with 0 errors. Nothing is committed.

**Corrected**
- **Normality of the VGLUT values:** I had written that three of the four groups fail the Kolmogorov-Smirnov test. That holds only for the Lilliefors form; the plain form rejects one group. The notebook and record now give both.
- **Nuclear β-catenin (Figure 1h, reproduced):** the text now names the risk of pseudoreplication. The result holds for the deposited values and is not shown for independent experiments.
- **REST-knockout synapse density (Figure 6b, reproduced):** it is now described as reproduced by the letter of the criterion only. The decrease it depends on, in control neurons, was not reproduced, and the interaction p is 0.754, so it does not show occlusion.
- **Methods' rule for non-normal data:** it is now quoted beside the ANOVA. Dunn's test gives the same outcomes.
- **Other disclosures:**
  - The normalisation steps were found from the data.
  - The four missing control values are an inference.
  - The IL-1β controls understate the variance.
  - The IL-1β protein columns do not name IL-1β.

**Added**
- Printouts of every sheet by row, and of the block and count given to each VGLUT value.
- An ANOVA with the normalisation block as an added factor. It changes no tested outcome.
- More on the excitatory half of `fig6bd-rest-ko-synapse-density-up`, which stays blocked. By the criterion's test on the deposited values, at most a partial reproduction was possible. That is sensitive to the method: adjusting for block, or filling in the four missing controls, makes this half significant under every correction.
- Two questions for a reader in `questions/buffolo-2021.yaml`: whether the Figure 6b legend fixes the data point as a mean, and whether the rule for non-normal data belongs in the Figure 5 and 6 criteria.

**Not done**
- **Comparison with the published panels:** the main figures are not under `paper/`, and the paper prints no means. The notebook says this and notes that the claims file reads four points per group in Figure 1h, against 26 and 30 deposited values.
- **Means per coverslip, and the true sample size for Figure 1h:** the record names no coverslip, cell or preparation. This remains a question for the paper's authors.
- **Claim status table:** it is still typed by hand, and the notebook now says so. The list of measures is now computed from the data, though the panel names beside it are matched by hand.
