The round-1 revision of `kim-2010-01` is finished. One outcome changed, and all 11 now match the verifier's. The entry was re-run from a clean environment and passes with 0 errors.

## Outcome changed
- **`table2-age-effect-all-frequencies`** goes from reproduced to partially reproduced.
- The verifier was right that the paper's rule on asymmetric hearing (more than 15 dB between the ears) is not ambiguous. The 140 subjects who break it are now left out, and the remaining 3,944 decide every claim.
- The 1 and 2 kHz coefficients then fall just below tolerance: 0.309 against a minimum of 0.315, and 0.394 against 0.398.
- The conclusion, notes and README say that keeping those subjects would give reproduced. The outcome no longer rests on an assumption.

## Added
- **Table 1:** full tables for both samples, listing the means that miss.
- **Subsamples:** drawn from the screened sample and from all rows, now with replacement.
- **Table 2 sex effect:** standard errors that allow unequal variances, and the residual spread by sex. Neither changes an outcome.
- **Figure 3:** all six slopes set beside the paper's values, which I read by eye from the figure image to about 0.02 dB per year.
- **Repeat testers:** keeping one row of each set of subjects with identical thresholds changes no outcome that rests on the regressions.

## Corrected
- **Wording:** the text now describes a larger, overlapping sample. It says the two failed claims of absence do not show the paper's calculation was wrong.
- **Low power:** a sample of the paper's size would find men's faster change at 4 and 8 kHz in only 18 to 38% of draws. This is now stated beside that grade.
- **Withdrawn:** I removed an earlier sentence that the paper's women heard slightly better than a random draw would, because the screened numbers do not support it.

## Question for a reader
`questions/kim-2010.yaml` asks what "and vice versa" means in the Table 2 caption. If it means a second model with age as the grouping factor, the low-frequency sex claim would move from not reproduced to partially reproduced. The claims file is unchanged.

## Not done
- The paper's own 1,116 subjects cannot be tested, because the archive does not mark them.
- The file does not explain why the 140 asymmetric subjects are in it. For 101 of them the largest difference is 20 dB, one step over the limit.
- Nothing was committed. The three modified files under `tools/` were already changed when I started, and I left them alone.
