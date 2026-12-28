Round 1 is answered. The entry passes `entry.py all` (49 minutes, clean environment), and all 25 claims are still tested: 21 reproduced, 2 partially reproduced and 2 not reproduced. Nothing is committed.

## Outcomes
The verifier disagreed on two claims:

- **`fig6b-post-hoc`: changed from partially to not reproduced.** The criterion defines no partial outcome. The authors' own epochs also give 8 subjects with at most one error, not 10.
- **`fig7a-em-dichotomous`: stays reproduced, now resting on an assumption.** The verifier gave partial.
  - Reference 22 normalises each channel, character by character. With that added, both groups appear in 5 of 5 seeds.
  - With a bias term but no normalisation they appear in 1 of 5, and the conclusion says so.

## An error the verifier did not report
My record said 4 of 5 seeds for that EM claim, but the executed notebook showed 1 of 5. In the first characters every EM start fits perfectly, so rounding error picked the winner and results varied by machine. Ties are now broken by draw order, and a new cell shows the curves no longer move with rounding.

## Added or corrected
- **Filter:** the N150 and P300 conclusions now say they hold only under the adopted filter. N150, P300 and AUC from the authors' epochs of all 13 subjects are shown beside Table 1. AUC matches closely but N150 does not, so the filter behind Table 1 is still unknown.
- **Homogeneity test:** the bias from unequal epoch counts is confirmed. On homogeneous data the test rejects 1.7% of target and 11.1% of non-target sets, against a nominal 0.38%. Allowing for this, S8 is no longer significant and S4 is borderline.
- **Figure 2 inputs:** the channel list, a blink check and a new variant are shown. The shortfall for P2 and P3 remains unexplained.
- **S11:** the printed p-values now cover both forms of the test.
- **Findings:** four new ones. One is about this dataset: the amplifier saturated in several recordings, leaving 340 flat epochs at O1 in S3. I also rewrote the existing finding on the authors' filter to cover all 13 subjects.

## Not done
- **EOG and missing channel:** the deposit's `description.pdf` says neither whether EOG was regressed out nor which channel is missing. The near absence of blinks is only consistent with regression.
- **Figure 6B error counts per subject:** not shown, because the claims file does not give them.
- **Reader questions:** none added. The missing normalisation is an omission in the claims file, not a misreading.

The paper should also be listed on Zenodo 192684; `papers/datasets/hubner-2017.yaml` names only 5831826.
