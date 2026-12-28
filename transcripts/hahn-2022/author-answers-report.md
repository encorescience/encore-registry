The reader's answer moves `fig3s2a-adolescent-wake-first-proficiency` from partially reproduced to **reproduced**. The entry is locked, the check gives 0 errors, the notebook ran cleanly, and the handover is in `executed/hahn-2022/handover/`. I did not verify my own work, and nothing is committed or pushed.

## Question: which adolescents the test should use

I asked whether the t-test should use every adolescent with a test after sleep, and not only the 26 with a third test. The reader agreed and amended the criterion. A sleep-first adolescent who missed only the third test is now included, and the result on the 26 is a variant that does not decide the outcome. The statement, the quote, the printed statistics and the p < 0.05 rule are unchanged.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| `fig3s2a-adolescent-wake-first-proficiency` | partially reproduced | **reproduced** |

The data show that both adolescents without a third test were sleep-first, so n is 28 (17 sleep-first, 11 wake-first).

| Adolescents tested | Mean, wake-first against sleep-first (cascades) | Student's t | Welch's t |
|---|---|---|---|
| All 28 with a test after sleep (decides) | 20.5 against 11.5 | t(26) = -2.239, p = 0.034 | t(17.3) = -2.107, p = 0.04999 |
| The 26 with a third test (variant) | 20.5 against 12.8 | t(24) = -1.872, p = 0.073 | t(17.7) = -1.787, p = 0.091 |

- **The result depends on the two added adolescents.** Without them the direction is the same, but the difference is not significant. Welch's p on the 28 is only just under 0.05.
- **The printed degrees of freedom stay unexplained.** The paper prints t(23) = -2.24, p = 0.034. The t and p match Student's test on the 28, but that has 26 degrees of freedom, and the 26 give 24.
- **The cause is not tested.** That the difference comes from the wake-first group's additional performance test is the paper's interpretation.

No other claim uses this test, so no other outcome changed. The attempt now has 16 claims reproduced, 2 partially reproduced and 14 blocked.

## Files changed

- **`entries/hahn-2022/reproduce_hahn_2022.ipynb`**: the header notes the amendment. The claim's section, test cell, conclusion and summary row follow the amended criterion.
- **`entries/hahn-2022/README.md`**: the claim's outcome row.
- **`attempts/hahn-2022-01.yaml`**: the outcome and notes, including what the answer changed. The deviation about testing on the 26 is removed, and the finding on the printed degrees of freedom is extended.

The changes under `tools/` were there before this run, and I left them alone.
