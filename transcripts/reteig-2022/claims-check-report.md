`claims/reteig-2022.yaml` is **ready for an attempt**. I found one error, in the replication Bayes factor criterion, and corrected it.

**Checker, after the edits:** `claims/reteig-2022.yaml: 27 claims, 23 quotes, 26 statistical values, 0 problems`

I compared every claim with the paper: main text, Tables 1 to 3, and the supplement. I checked the criteria against the authors' code at the cited commit, and the Bayes factor against its source on OSF. No behavioural data were opened. I did list file names on OSF, which confirmed that `tDCS_AE.csv` is there.

**Changes**
- **`replication-bayes-factor`**: the criterion gave the density ratio upside down.
  - Prior over posterior density at 0 is BFr0, about 0.10. The paper's source inverts it (`1/repBfR0`) to get BF0r.
  - The criterion now gives the right ratio. With the rounded printed correlations it yields about 10.0, within tolerance of the paper's 9.66.
- **Header, text read**: notes that I viewed S1 Fig, and that its printed intensity counts agree with S1 Table.
- **Header, left out**: names the Discussion's remark that the attentional blink was smaller in study 2 than in study 1. The paper gives no number or test for it, so it has no claim.
- **`checks`**: entry added at the end of the file.

No claim ids, statements, expected values or statistics changed. The main findings all have a claim, and no claim comes from outside this paper.

**Still open** (the paper does not settle these, and the criteria already handle them)
- **`pooled-lag3-comparable`**: the printed 0.64 for lag 3 in study 2 contradicts Table 1. It fits the mean over both lags (0.637), but no code computes it, so both readings stay.
- **`t2-learning-across-sessions` and `t2-learning-stronger-anodal-first`**: the paper does not say which blocks the change is taken over or, for the second claim, which measure.
- **`t1-no-group-tdcs-effect`**: the paper names no specific term for a tDCS effect on T1 accuracy, so the criterion requires both candidate terms.
- **`fig4-no-correlation-post`**: r = .08 and p = .616 are printed only inside Figure 4. I confirmed them on the code repository's image, not on the published figure.
