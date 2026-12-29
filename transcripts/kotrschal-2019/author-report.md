Seven of the eight claims are reproduced and one is partially reproduced; none are blocked. The entry is locked, passes its checks with 0 errors, runs from a clean environment, and is handed over. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Here | Paper |
|---|---|---|---|
| large-brained-higher-death-hazard | **Partially reproduced** | coefficient 0.841, s.e. 0.292, p = 0.004 | 0.544, s.e. 0.196, p = 0.005 |
| small-brained-live-22-percent-longer | Reproduced | 21.99% | 22% |
| group-mean-lifespans | Reproduced | 1044.3 ± 68.1 and 1273.9 ± 94.6 days | 1044 ± 68 and 1274 ± 95 days |
| fig1b-effect-in-all-replicates | Reproduced | 3 of 3, by mean and by median | 3 of 3 |
| no-sex-difference-in-lifespan | Reproduced | p = 0.785 | p = 0.900 |
| selection-effect-similar-in-both-sexes | Reproduced | p = 0.552 | p = 0.56 |
| overall-mean-lifespan | Reproduced | 1151.2 days | about 1152 days |
| last-survivor-small-brained-male | Reproduced | 1952 days, small-brained male | the same |

The hazard coefficient is positive and significant under all six readings (0.765 to 0.841). It is outside the tolerance (0.348 to 0.740) in every one.

## 2. The dataset, assumptions and questions

**Dataset**
- The file holds 58 fish, the paper's 60 less the two excluded. Its group means and standard errors match the paper's.
- The key gives sex as 1 and 2, but the column holds 1 and 0. I read 0 as female (minor finding).
- Seven ID numbers are absent, and the file does not say why (minor finding).

**Paper**
- Table 1's standard errors (0.196 and 0.195) are too small. With 58 deaths and covariates coded 0 and 1, the smallest possible is 0.263.
- Coding the factors as ±0.707 would give values close to Table 1. That is only a possible explanation and did not decide the outcome.
- The Abstract's "22% shorter" is 18% shorter on these data; 22% is how much longer the small-brained fish live.

**Assumptions:** no outcome is marked as assumed, because every reading of the Cox model gives the same outcome.

**Questions for the paper's authors**
- How were selection regime and sex coded in the model of Table 1?
- How many rows and deaths did that model have?
- How was the "individual" random effect defined?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear or incomplete

1. **R packages.** `entry.py` locks only Python packages, and the protocol does not say what to do when the paper's method is an R package. I implemented coxme's method in Python and recorded it as a deviation.
2. **Checks against reference software.** I compared the Python fits with coxme 2.2.22 in a temporary environment, and they agreed to about three decimals. The protocol does not say how to record such a check. The notebook header mentions it as not run there, and it supplies no number in the record. The notebook itself checks the fit without random effects against statsmodels.
3. **Data in the paper folder.** The paper's text and supplement contain the full data, so the reader saw the lifespans despite the rule that readers never do. The claims file discloses this. I read the data from Figshare only.
4. **A possible scale mismatch in an expected value.** The protocol does not cover a paper's number that may be on a different scale from the criterion's. I applied the criterion as written and showed the other codings as variants.
5. **Wrong cross-reference.** The opening of the Author section says "(step 6)" for method details, but it means step 1.6. I followed step 1.6.

## 4. Runtime and failures

The notebook runs in 18 seconds, and the full check and run took 33 seconds. The analysis finished at about 04:18 UTC. No run or check failed.

Files are in `entries/kotrschal-2019/` and `attempts/kotrschal-2019-01.yaml`. The checkout also shows untracked sandbox placeholders such as `.bashrc` and `.mcp.json`. They are not part of this work, so the workflow should add files by name.
