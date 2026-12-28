I wrote `claims/larosa-2025.yaml` with 37 claims. It passes the schema, and all 37 quotes match the paper word for word. I have not committed it.

**Text read**
- **Main text:** the version of record (PMC11925529), with Methods and legends.
- **Supplement:** mmc1 (Figs S1–S4), mmc2 (raw data and statistics workbook) and mmc3 (key resources).
- **Code:** `tpwonglab/social-ensemble-analysis` at commit f428913.
- **Dataset:** only its title and description on Zenodo.

**Counts**

| Claims | Quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 37 | 37 | 31 | 37 | 1 |

- **Checker result:** the command you gave exits non-zero with 92 "VALUE NOT FOUND" lines. The legends print only asterisks, so nearly all p-values come from mmc2, and each is marked that way. With a text dump of mmc2 added, the checker reports 0 problems.
- **Use of mmc2:** I read its titles, summary rows and test rows. For Figure 5, scripts compared the per-animal columns to find how the indices were computed, printing only match counts.

**Details the paper leaves open**
- **Tukey's test:** least-squares means, or means pooled over sessions.
- **Printed similarity (CSI) formula:** twice the cosine, or divided by squared norms. The code's plain cosine is the main result.
- **Reactivation (Fig 3D, 3E):** never defined. I list four readings for 3D, two for what counts as a reactivated ensemble neuron, and three for 3E. CellReg settings are also missing.
- **Approach and escape scoring (Fig 4B):** no rule in the text or code. The readings I name are weakly grounded, so these two claims may end as `methods_underspecified`.
- **Fig 2D:** all recordings pooled, or single recordings. No test is reported, so I borrowed Fig 3A's paired t-test, stated as an assumption for the 10% ensemble.
- **Ensemble similarity:** every recording passes the shuffle test, or only the average does. For speed and head direction, raw values or values relative to shuffles.
- **Spatial information in the social interaction test (SIT):** whole recording, or each session.
- **Corner time (Fig S1C):** ratio, or session 2 time.
- **Cup exploration (Fig 5):** scoring not stated. The fallback is a 10 cm zone, marked as an assumption.

**Where the paper disagrees with itself (noted at the claims)**
- **Fig S1C:** the text says susceptible mice spent more time in the corners, but mmc2 gives p = 0.073. The same H value is also printed for Fig S3B.
- **Fig 3D:** the text says about 50%, but the group means are 54–62%.
- **Fig 5B, social novelty:** resilient against control is p = 0.0562, though the text says stressed mice were impaired on all three measures.
- **Fig 5D:** by its column titles, mmc2's "novelty preference" ratio is the familiar mouse's share.
- **Fig S4C:** the Discussion says resilient mice told the two strains apart, but the test gives p = 0.0949.

**Missing**
- There was no main-text PDF, so I did not see Figures 1–5; I used their legends and mmc2 instead.
- mmc2 prints no result for the Fig 3D ANOVA.
- The code has no group statistics, CellReg step, approach or escape scoring, zone timing or social memory analysis.
