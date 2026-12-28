I wrote `claims/quarta-2020.yaml`, and the checker finds 0 problems in it. It has 32 claims: 31 have quotes and 1 is marked `inferred` (the GFP control traces). 12 have statistics, all 32 have criteria, and 13 have expected values.

**Text read**
- **Version:** the file headed "preprint" is actually the version of record (J Neurosci 42(5):777-788, 2022, doi:10.1523/JNEUROSCI.0762-20.2021), under a changed title. I read it in full; the preprint's own text was not supplied.
- **Supplement:** I read Table 1, the post hoc comparisons, and extracted all 5151 rows. It covers 34 of the 44 areas.
- **Figures:** I read PDF pages 5 to 10 (Figures 2 to 7), using PyMuPDF installed in the temp directory.
- **Code:** the paper links no code and has no data or code statement.

**File list seen by accident:** looking up the dataset description in `targets/ebrains.json` also printed file names and sizes for two recordings. I opened no data and used none of this; the file's opening comment records it.

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| Removal of non-calcium NMF components (done by eye) | the three rules made repeatable; no removal as a variant |
| 9 Hz filter | zero phase; causal |
| RFA and CFA pixels | shared with overlapped areas; excluded from them |
| Threshold, peak and latency | on the mean trace; on single movements |
| Post hoc test | Bonferroni (Results); Tukey (Methods); 34 or 44 areas |
| Functional connectivity | averaging of trials (plain or Fisher z); input to Ward clustering (matrix rows or 1 minus r); window limits |
| Error divergence at 0.38 s | separated 95% CIs; error mean staying lower |
| Speed peaks | no smoothing; smoothing |
| Correlations | Spearman or Pearson; Benjamini-Hochberg per parameter pair or over all; Bonferroni over 44 areas, which fits the printed adjusted p-values |

Some qualitative claims also rest on my own grouping of areas, for example medial against lateral. These are marked as assumptions.

**Conflicts inside the paper, noted at the claims**
- There are 117 error movements in the Methods and 113 in the Figure 2 legend.
- Figure 4A shows the highest activity in somatosensory areas, but the text says motor areas.
- Figure 4B shows some half-peak latencies after movement onset, but the text says all come before it.
- The RFA's cluster differs between the Results and the Figure 5 legend.
- The distances in Figure 6D do not fit the printed mean.

**Missing from the paper**
- Definition of the "divergence" and "spread" measures
- Pixel-to-mm scale as a number
- Atlas version
- List of removed components
- Movies 1 to 3 (not supplied; no claim rests on them alone)
