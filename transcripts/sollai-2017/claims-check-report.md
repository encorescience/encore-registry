The claims file is ready for an attempt. I made five corrections and found no wrong numbers. Nothing is committed.

**Checker result:** `claims/sollai-2017.yaml: 28 claims, 28 quotes, 35 statistical values, 1 problems`. The one problem is the p-value bound 1e-8 in `table1-genotype-by-taster`. The paper prints it as "1.00e-008", which the checker doesn't recognise. I confirmed it by reading and left it as is.

All quotes, sources (including paragraph numbers), statistics, F/r values and 10% tolerances match the paper. Every main finding has a claim, and every claim comes from this paper.

**Changes, by claim**
- **Shared open-details note, item O6** (the bitterness rating): it now also says the paper doesn't state whether super-tasters' ratings are raw or normalized by their heaviness ratings (Methods, PROP Taster Status, paragraph 2). This bears on `fig1-bitterness-by-genotype`, `fig1-pav-homo-het-no-difference`, `fig4b` and `fig4d`.
- **Shared note, item O7** (Fisher's method in Genepop): the printed chi2 values equal −2 ln P on 2 degrees of freedom (15.804 gives P = 0.00037). So chi2 is a transform of P and not a contingency chi-square, which supports reading O7a for the two Table 1 claims.
- **`fig3e-controls`:** the criterion now says its windows, the median over subjects and the comparison with each subject's own PROP response are standard choices. The paper gives no measure for the controls.
- **`fig6a-amplitude-time-taster-parallel`:** the statement claims a "parallel shift toward proportionally increased values", but the criterion only tested whether the group-by-time interaction was absent. The ordering of group means (non-tasters < medium < super-tasters at every time) now decides it; if only the ordering fails, the claim counts as partially reproduced.
- **The four `fig6` repeated-measures claims:** the sphericity correction was filed under `corrected`, which the schema keeps for multiple-comparison corrections. I moved it into `about`.

**Still open (recorded in `checks`)**
- The 1e-8 format mismatch described above.
- `fig3e-controls`: the paper says control 1 produced "no potential changes" but gives no measure of no change. The criterion only requires that the median change is not negative.
- The paper reports 43 subjects and the dataset's description names 39. Expected values stay the paper's.

The `checks` entry has `ready: true`.
