The round-1 revision is finished: every outcome stays as it was, at 14 reproduced, 6 partially reproduced and 15 not reproduced. The verifier's outcomes match all 35. The final full run and the entry check pass, and the text, tables and record match that run. Nothing is committed.

**Changes to flags**
- **`figs4-no-demographic-effects`** is now also marked seed sensitive. Its region effect in ictal data has BF 6.9, but one of the five seeds goes just above 10. It also now rests on how first passage time is read, which is recorded as an assumption.
- **`fig5a-betweenness`** stays not reproduced and seed sensitive. Averaged over all 50 draws, ANM (BF 7.52) and CDS (BF 9.86) both stay just below 10.

**Errors corrected**
- **Spectral measures:** the package comparison the verifier asked for showed that DTF, DCOH and PDCOH were off by up to 0.05, because each pair was factorised in one order only. All ten measures those packages provide now agree with them.
- **Repeatability:** two runs of the same code gave slightly different numbers, because numba's relaxed arithmetic depended on its cache. With strict arithmetic, the last two full runs gave identical numbers and plots.
- **Blinding:** the summary sat inside a conclusion cell, so it reached the verifier. It is now split off, and the handover removes it.
- **Stale text:** several conclusions did not match the numbers, and all were rewritten.

**Added**
- **Wording:** results that depend on how the matrices or path lengths are read now say they hold under the claims file's main reading and are not evidence against the paper.
- **Classifier:** I added the joint readings, and class scores now appear in the summary. The above-chance conclusions now rest on folds split by contact, because the pooled comparison is not valid by itself.
- **Data checks:** contact spacing is now reported. All claims were repeated without HUP133 and HUP144, with HUP111's duplicate seizure, without the filter's edge effect, and over all 50 draws. Only `fig5a-betweenness` changes: it becomes partially reproduced without the edge effect.
- **Questions for a reader:** `questions/karimi-rouzbahani-2025.yaml` asks about the two places where the verifier found the claims file wrong or incomplete.

**Not done**
- PySpi's kernel estimator was not run; I estimated it at about 13 hours.
- The classifier still uses 10 repeats where the paper used 1,000.
- Agreement between different machines was not tested.
- The code cells still print the outcome under each reading and seed, because that shows how much each result depends on them. A blind verifier would still see those lines.
