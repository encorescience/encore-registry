I wrote `claims/kepecs-2008.yaml` with 34 claims. The quote checker finds 0 problems, and nothing was committed or pushed.

**Text read:** the version of record (main text, Methods Summary, full online Methods) and the Supplementary Information (text, Supplementary Figures 1 to 8), nothing missing. I read Supplementary Figures 1 and 6 from their legends only. The paper links no code. I did not look at the dataset's data, only its CRCNS description.

**Counts**

| Item | Claims |
|---|---|
| Quote | 34 |
| Criterion | 34 |
| Expected values | 15 |
| Statistics | 3 |

Most of the P < 0.05 values only select or count neurons, so I left them out of `statistics`. Three claims are simulations with no data (`elsewhere`).

**Details the paper leaves open, with the readings named**
- **Leaving the port early:** count spikes up to the exit, use the full window, or drop the trial.
- **Permutation test:** two-sided or one-sided.
- **Normalization and tuning curves:** divide by the maximum or the mean; use all trials or correct trials only.
- **The 120 and 66 of 563 neurons:** correct against error trials (Methods) or difficult against easy (Results). The "signed-rank" test needs paired trials, so the criterion uses the rank-sum test.
- **Correlations:** which neurons enter the side-to-side r² (19 or 116), and Pearson or Spearman for the difficulty index.
- **Top 5% of firing rates:** three readings of "within the 95% confidence interval", two for ties.
- **Low and high rate split:** where trials at the median go, and whether the median is taken per stimulus.
- **Regression:** coding of outcome and difficulty, which past trials count, signed or absolute weights, and which past trials "half" covers.
- **Full against reduced model:** which 116 neurons, the error measure, and the permutation scheme.
- **Behaviour:** pooling within a rat, the denominator for reinitiation, and whether aborted trials count towards accuracy.
- **Bin counts and first reward time:** standard choices, with bin variants listed.

**Where the paper contradicts itself (listed in the file header)**
- Which port is rewarded for odour A.
- The Figure 2e,f legend against its panels.
- 21 or 22 positive neurons out of 317.
- The legends of Supplementary Figures 4b and 5a.
- 133 or 116 neurons in the regression.
- The printed race-model calibration falls where the text says it rises.

**Missing for some claims**
- The Figure 2 example neuron is not named; the criterion looks for it by its session's accuracies.
- The paper gives no rule for including the 563 neurons.
- The dataset description does not mention the reinitiation task, so its two claims may lack data.

One command was blocked because it ended with a file deletion. I redid its edits without the deletion, so some scratch files remain in the temp folder, outside the repository.
