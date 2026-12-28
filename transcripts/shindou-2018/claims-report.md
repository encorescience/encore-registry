I wrote `claims/shindou-2018.yaml` with 26 claims covering Figures 1 to 5. The quote checker reports 0 problems. Nothing is committed.

**Text read**
- **Article:** the published open access article (PMC6585681, Europe PMC), with full Methods, Results and legends.
- **Supplement:** EJN-49-726-s001.pdf, which is the peer review history. It adds no methods or results.
- **Code and data:** the paper links no code. I did not open the dataset; I saw only its title, description extracts and one file name, as quoted in the repository's match file.

**Counts**

| Field | Claims |
|---|---|
| Quote | 26 |
| Statistics | 19 (30 tests) |
| Expected values | 22 |
| Criterion | 25 |

The claim without a criterion (theta stimulation, Figure 5d) is settled by its expected value.

**Details left open, with the readings named**
- **Paired t-tests:** run on EPSPs in mV (best supported) or on normalised values.
- **Between-group t-tests:** run on percentage change (best supported) or on change in mV. Several printed t values do not follow from the printed means and SEMs. For example, NAS gives 1.78 where 2.23 is printed.
- **Nimodipine control group:** the text gives n = 8, but the degrees of freedom imply 9 in Figure 3d and 7 in Figure 4e and 4g. The readings are the group the dataset gives with each figure, or the 8 cells of Figure 3a.
- **Supralinearity (Fig 2b):** judged on group means or per spine.
- **Nonlinearity (Fig 2c):** no formula is given. A ratio is inferred from the printed means.
- **ANOVA (Fig 2c):** the effect behind F(1,20) is not named. The readings are the interaction (best supported) or either main effect.
- **Rectification index (Fig 4a):** tested on normalised or absolute values, with a multivariate ANOVA (which fits F(2,6)) or a univariate one. The printed spreads fit standard deviations, not SEMs, so I set the tolerances at spread/√8.
- **Uncaged dopamine profile (Fig 4b):** from a single trace or an average.
- **APV reduction of dopamine (Fig 5f):** a ratio of group means or a mean of per-recording reductions.
- **"No dopamine release was detected" (Fig 5f):** zero in every recording, or a mean within one SEM of zero. The second rule is my operational choice and is marked as an assumption.
- **EPSP amplitude:** how it is measured from traces is not described. This matters only if the dataset holds traces without amplitudes.

**Main result to watch:** for dopamine at +2 s with nimodipine (Fig 4e), the paper prints t(12) = 2.16 with P = 0.009. The two-sided P for that t is 0.052. The criterion fixes the two-sided test at 0.05 in advance and records the disagreement.

**Missing from the paper or the files supplied**
- The article lists two supporting files, and only one was supplied.
- There was no PDF of the article, so I did not see the figures. No claim uses a value read from a plot.
- Figure 4f has no printed means or group sizes. I inferred the sizes from the degrees of freedom.
- The "no change" at +2 s in Figure 4f has no reported test, so the criterion uses the paired t-test from the Methods.
- The dopamine release measurements in Figure 5 have no reported tests. The control condition also has no group size or detection limit.
