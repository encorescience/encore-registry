`claims/hassall-2022.yaml` is written with 32 claims. It passes the schema, and all 29 quotes are found word for word in the main text.

**Text read**
- **Article:** the published version from PubMed Central (PMC9618087), with main text, legends and Methods.
- **Supplement:** the SI Appendix (Tables 1 to 8, Figs. 1 to 9). It exists only as a PDF, so I extracted its text and viewed the pages I needed.
- **Code:** `chassall/temporalscaling` at commit `8d7b8a4`.

**Checker result:** run on the main text alone, `claims_check.py` exits non-zero with 78 "VALUE NOT FOUND (confirm by reading)" lines. These are confidence bounds from the supplement's tables. With the extracted supplement text added, it reports 0 problems.

**Claims**

| | Count |
|---|---|
| Total | 32 |
| With quotes | 29 |
| Marked `inferred` | 3 |
| With statistics | 20 |
| With criteria | 30 |
| With expected values | 10 |
| Testable on ds004200 (production and perception tasks) | 19 |
| `data: elsewhere` (prediction, decision making, simulation) | 13 |

The two claims without a criterion are settled by their expected values.

**Details left open, with the readings named**
- **Perception scaled regressor:** the Methods run it from cue to probe. The code runs it from cue to target time, cut off at the probe, and SI Fig. 9 fits the code. Both are run, with the Methods as the main result.
- **Scaling index formula:** the code's function `myrsquare` is not in the repository. The readings are 1 − SSE/SST or squared correlation.
- **PCA electrodes:** three accounts conflict:
  - seven midfrontal channels (Methods)
  - P3, CP5 and CP1 (SI Fig. 4)
  - all 32 channels, scored at P3 (code)
- **Model error:** it is called a mean, but the code sums it, and the printed values fit a sum. Both are run.
- **Production intervals:** computed with or without the code's response-time exclusion.
- **Time windows:** the ERP ramping and pre-event activity claims have two windows each.
- **Findings the paper judges by eye or without a measure:** I fixed measures or bounds for these and labelled them as not from the paper:
  - simulation recovery
  - "central" and "distinct" topographies
  - matching component shapes
  - "many" participants
  - "nearly all" variance inflation points

**Missing or inconsistent in the paper**
- The main figures were not supplied, only their legends. Figure 4 might have settled the scaling index formula.
- The reported demographics (mean age 23.40, five male, two left-handed) match only sub-01 to sub-10 in the code's participant table. It lists sub-11 to sub-20 as aged 39 to 77. This is noted in the file's header.
