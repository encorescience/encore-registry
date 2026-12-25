I stopped before writing any claims, so `claims/connolly-2024-seizure.yaml` does not exist. The supplement the results rest on is missing from `paper/`. The task and step 1 of the Reader section both say to stop in that case.

**Text read**
- I read `paper/10.1371-journal.pone.0307906.txt`, the version of record from PubMed Central (PMC11356443). It has the main text, Methods and figure legends.
- There is no PDF and no supplement. `papers/manifest.yaml` agrees, with `pdf: false` and `supplements: 0`. A search of the checkout found no copy of the supplement.

**Missing**

The text keeps only the titles of the supplementary files, all DOCX:

| File | Content | Findings that cite it |
|---|---|---|
| S1 Table | Spectral values, pre-ictal, onset, offset and post-ictal (its title names only the SN) | 3.1, Fig 2 |
| S2 Table | Coherence in the same four periods | 3.2, Fig 3 |
| S3 Table | Spectral values and HPC/SN coherence, LAF and HAS onsets | 3.3, Fig 4 |
| S4 Table | Spectral values and HPC/SN coherence, ARR, RHY and BS offsets | 3.4, Fig 5 |
| S5 Table | Spectral values and HPC/SI coherence, LAF and HAS onsets | 3.5, Fig 6 |
| S6 Table | Spectral values and HPC/SI coherence, ARR, RHY and BS offsets | 3.5, Fig 6 |
| S1 File | Staining method | Histology only, not needed for the claims |

**Why the results rest on these tables**
- The main text gives almost every power and coherence result as a direction only ("increased", "lower"), with no means, SEMs, test statistics or per-comparison p-values. Its numbers are mostly seizure counts, percentages and two Chi-square results.
- The figures would show significance stars, but no figures were supplied either.
- Some findings are only loosely stated in the text. For example, coherence outside 13–25 Hz was "either decreased or unchanged (S2 Table)", without saying which band or animal.

**To supply**
- S1 to S6 Tables are essential. They should be downloadable from the article's supporting information at PLOS ONE or PMC11356443.
- The article PDF would also help, for Figures 2 to 6.
- The stored text has no data or code availability statement and no code link. Please check the article page for one, because the protocol wants any linked code read before criteria are written.

**Details to look for in the supplement**

These are gaps in the main text, not settled readings:
- **Post hoc test:** the Methods say Dunnett's, but the legends of Figures 2 and 3 say Tukey.
- **Spectral settings:** the multitaper tapers, the signal normalisation, and any power scaling are not given.
- **Post-ictal window:** the Methods do not define it, though the abstract refers to 3-second segments.
- **Bonferroni correction:** the number of comparisons is not stated.
- **Offset counts in SI:** the text gives 35 ARR, 9 RHY and 12 BS for NHP 2.

**Counts:** 0 claims, 0 quotes, 0 statistics, 0 criteria. The claims checker was not run because there is no file to check. Once the tables are in the paper store, the `claims` role can be run again.
