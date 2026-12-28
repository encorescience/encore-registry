I tested 14 of the 28 claims: 12 reproduced, one partially, one not. The other 15 are blocked as `too_large` because they need the paper's model simulations, which are not deposited. Both notebooks pass `tools/entry.py all`, the check reports 0 errors, and the handover is in `executed/domhof-2021/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| table1-parcel-counts (link claim) | reproduced: all 19 parcel counts match Table 1 in both datasets |
| gamma-better-than-gaussian | reproduced (mean KS, gamma vs normal: SC 0.064 vs 0.070, PL 0.045 vs 0.061, FC 0.028 vs 0.070) |
| fig2a-sc-degree-shape-range | reproduced (1.065 and 8.070, paper 1.1 and 8.1) |
| fig2-sc-pl-shape-scale-opposing | reproduced (r = -0.717 and -0.913) |
| fig2cd-sc-modularity-clustering-granularity | reproduced |
| fig2gh-pl-efficiency-pathlength-opposing | reproduced (r = -0.989) |
| fig3-fc-granularity | reproduced |
| fig3a-fc-shape-atlases-5-11 | reproduced (atlases 5 and 11 are the two largest) |
| fig4-granularity-inverse-better | not reproduced: the linear fit on N has the higher R2 for 7 of 14 measures, by at most 0.095 |
| fig4-granularity-residuals | partially reproduced: the FC modularity ratio is 0.544, above the 0.5 threshold the claims file set |
| fig5-subject-correlations-across-parcellations | reproduced |
| fig5ef-craddock38-lower | reproduced (lowest in 3 of 4 metrics) |
| fig7a-granularity-correlations | reproduced (6 of 6) |
| fig7d-pc1-variance | reproduced (47.98% and 35.64%, paper 48% and 35%) |
| 15 claims on the two models (fig6a/b/c, fig4op, fig7a-metric-gof, fig7b/c/e, figs7, figs8, figs9a, fig8a/d, fig9, fig10) | blocked, `too_large`: about 46.7M simulations per model, timed at about 1.14 million CPU hours |

**2. Dataset, assumptions and questions**
- **Versions:** I pinned 3PMM-FPW v1.2. The version the paper cites (v1.0, 81EV-ZVT) is still served, and its 19 parcellation zips have the same size and hash as in v1.2, so the results hold for both. F9DP-WCQ v1.0 is its only version.
- **The two datasets agree:** every one of the 15,200 session FCs recomputed from the BOLD series, as the paper's Methods describe, equals the deposited FC to 5e-9. Both ways of getting the FC therefore give the same results, and a subject folder holds the same person in both datasets.
- **Findings:**
  - No simulated output is deposited in either dataset (major).
  - There are no HCP subject identifiers, only folders 000 to 199 (minor).
  - The data proxy lists the BOLD files under a `v1.0/` prefix that cannot be read (minor).
  - The paper's atlas indices for the Figure 6A sentence disagree with Table 1.
  - The linear-versus-inverse comparison of Figure 4 is not in the published code.
- **Assumptions:** none. Every method came from the claims file or the paper's code (commit 92db808). My versions of the graph measures match that code exactly on test subjects.
- **Question for the paper's authors:** how were the linear fits of Figure 4 made? It is recorded as a `methods_unavailable` finding.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. The prompt gives one data-proxy URL pattern per dataset, but for F9DP-WCQ the listed file names (with `v1.0/`) return 404. I read the files without the prefix and recorded it as a finding.
2. The protocol says to pin the cited version, while the target and the prompt name v1.2. I pinned v1.2 and showed in the notebook that the files are identical in v1.0.
3. A link claim spanning two datasets has to sit in one notebook. I put it in the BOLD notebook, which reads both datasets.
4. The choice between `too_large` and `not_runnable` for simulations whose software exists but whose cost is huge is not clear-cut. I chose `too_large`, with a timing cell in the notebook, and gave the dependent claims the same reason.
5. The fig4-granularity-residuals criterion defines no partial outcome. I used `partially_reproduced` because 3 of the 4 ratios pass and the fourth is still the lowest of the rest.

**4. Runtime and failures**
- The notebooks take 17 min (main) and 25 min (BOLD); the session ran from 07:59 to 10:28 UTC.
- One full run failed on a transient proxy error for a file that exists. I added retries with backoff to the loader, and the re-run passed.
- The installed scipy rejects `kstest(x, "norm", args)`, so I pass the fitted distribution directly; the statistic is the same.
- `git status` shows untracked files that I did not create (`.bashrc`, `.idea`, `scripts` and others in the repository root). They appear to come from the environment and should not be committed.
