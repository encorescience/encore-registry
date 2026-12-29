# Verifier report, round 3: Johnson et al. 2017 on CRCNS pfc-5 (attempt johnson-2017-01)

The claims file has 22 claims and the attempt record has 22 outcomes. Only one outcome has a `proposed` entry: accuracy-no-hemifield-condition-effect. I agree with the proposed change.

| claim id | proposed outcome | agree | my outcome if different | reason |
|---|---|---|---|---|
| accuracy-no-hemifield-condition-effect | reproduced (from not_reproduced) | yes | — | See below. The deciding evidence is in cell 30; the conclusion is in cell 31. |

### Reason

**The numbers come from the data.** Cell 30 fits the third Table S3 model to all 204 subject × hemifield × condition cells (built in cells 10 and 24). The model has hemifield, condition and their interaction as numeric predictors and a random intercept per subject. The residual degrees of freedom are 200, which matches Table S3.

With the data's codes (hemifield 1/2, condition 1 to 3), cell 30 prints:
- **Linear model:** hemifield F = 0.01, p = 0.915; condition F(1,200) = 0.27, p = 0.602; interaction F = 0.13, p = 0.715.
- **Binomial logit model:** hemifield F = 0.11, p = 0.743; condition F = 2.32, p = 0.129; interaction F = 0.62, p = 0.432. The fit converged, with largest gradient 6.1e-06.

These are exactly the values in the proposal, the notes and cell 31.

**The criterion is applied as written.** The claim is reproduced when all three effects have p > 0.05 in "the paper's test", using the model readings of accuracy-patients-impaired. That passes under both reading (a) linear and reading (b) binomial. Condition enters as one number, as the criterion's reading of the degrees of freedom requires. The recorded outcome rested on centred predictors, which replace that test rather than fill a gap in it. Changing to the paper's test therefore corrects how the criterion was applied.

**The coding was not chosen to reach the result.** Two checks support this:
- **"The data's own codes" is literally true.** In cell 10, coding A takes trial-table hemifield 2 as lesioned. So `vhf12 = lesion_vhf + 1` reproduces the raw hemifield column for every subject, and condition 1 to 3 is the raw column.
- **There is a reason for this coding that does not depend on the outcome.** Of all the readings shown, its binomial F values are the closest to Table S3: 0.11, 2.32 and 0.62, against 0.46, 1.74 and 0.39. The 0/1 binomial model gives condition F = 20.71, which is far from Table S3's 1.74.

Every result is shown alongside, including the failing ones: 0/1 binomial (p < 0.001), centred (p = 0.007 and < 0.001), condition as a factor, codings B and S1, and the full-model variant. The centred result is kept as a finding.

### Caveats (none change the outcome)

1. **The verdict depends on the coding, so it should be flagged as an assumption.** A test on raw codes is not invariant to how the codes are chosen. With hemifield coded 0/1, the binomial reading fails (condition p < 0.001), though the linear reading still passes (p = 0.094). The paper does not say which codes it passed to fitglme.

   The Summary (cell 86) says the proposed outcome "rests on none". I would instead mark it `assumed: true`, with the assumption stated as "fitglme given the data's raw codes (hemifield 1/2)". The proposal's own reason says the 1/2 codes are chosen because they are the data's and because they fit Table S3 best, so the outcome does rest on that choice.

2. **One reading of the criterion fails, which I report as a point about the claims file, not a correction.** By reference, the criterion includes reading (c) of accuracy-patients-impaired: condition as a three-level factor. Under that reading, spatial differs from identity (F(1,198) = 12.64, p < 0.001, cell 30). That model was run only with hemifield 0/1, and no omnibus condition F was given.

   The claims file's own degrees-of-freedom argument (200, which implies condition has one degree of freedom) rules reading (c) out as the paper's test. But the criterion does not say whether a claim of absence must pass under one reading or under all of them. Read as "all readings", the claim would not be reproduced.

3. **The finding on the centred models stands.** The subject means do differ by condition: 0.879, 0.956 and 0.922 (cell 30). The paper's sentence "no differences between ... conditions" is supported only by the parametrisation of its test. The full-model variant gives condition p = 0.038 (linear, 0/1) and p = 0.183 (linear, 1/2).
