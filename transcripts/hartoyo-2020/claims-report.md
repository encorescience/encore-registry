I wrote `claims/hartoyo-2020.yaml`. It passes the schema and quote checker with 0 problems; nothing was committed.

**Text read**
- **Paper:** the version of record (PMC7217488), S1 Appendix (Figs A to D) and the reviewer response.
- **Figures:** the article PDF was not supplied, and the text lacks the numbers printed inside Figures 1 to 5. I read those figures on the journal's site.
- **Code:** the linked repository at commit `49c4f5b`, code files only. Its data files were not opened.
- **Cited methods:** ref 33 (Hartoyo 2019), which this paper defers to. It gives the Oz electrode, 4 s Hamming windows with 50% overlap, and selection by a clear alpha peak.

**Claims: 20** (19 findings and one registry link check)
- **Quotes:** 17 claims have one. Two are marked `inferred` because their numbers appear only in figure panels, and the link check has neither.
- **Statistics:** none. The paper reports no p-values or confidence intervals, only slopes with errors.
- **Criteria:** all 20 claims have one, and 8 also have expected values.

**Paper and code disagree**
- The code's regularization penalty is half that of Eq 12 at the same lambda. Eq 12 is the main result and the code's version is a variant. The paper's printed regularized numbers come from the code, so this could change outcomes.

**Left open, with the readings named**

| Detail | Readings or choice |
|---|---|
| Preprocessing | none mentioned, so none applied |
| Welch detrending | none, or segment mean removed |
| Run longer than 60 s | first 60 s, or whole run |
| Subject labels | taken as the dataset's subject numbers |
| Alpha magnitude (Figs 1 and 5) | band power, or peak PSD |
| "Generally" within the quantiles (Fig 2) | most bins pooled, or most bins in each spectrum |
| "Increases monotonically" | slope above its error, and positive rank correlation; both required |
| "Essentially zero" | slope within two errors of zero (my choice) |
| p_ee trend "restricted to low values" | low D_JS, or small response |
| Seeds per lambda (Fig D) | 100, or 1000 |
| Eyes-open gamma_i fit | with eta, or without |

Other limits the paper does not set are marked in the criteria as choices made here. Examples are the 0.9 alpha ratio, the p < 0.05 rank test and the dominance margin.

**Missing from the paper**
- The code that turns the EEG into spectra is not in the repository.
- The gamma_i eyes-open claim has no figure or number behind it, and "detectable peak" is undefined. Its criterion relies on subjects 25 and 80, the only suitable cases the paper describes.

**For the author:** the full fit is 82 subjects × 1000 swarm runs for each of two lambda values, plus the 19-value lambda scan. The authors used a supercomputer.
