I checked `claims/khazaei-2024.yaml` against the paper, made five corrections and recorded them under `checks`. The file is ready for an attempt (`ready: true`). Nothing was committed.

**Checker result:** `claims/khazaei-2024.yaml: 14 claims, 13 quotes, 40 statistical values, 1 problems`. The one problem is a limit of the checker. It reports 3.9597e-04 (hpi-1back-music, participant 4) as not found, because the table prints the exponent with a leading zero. The value is in Table 2, row 3; I confirmed it by reading.

**Changes, by claim**
- **Header, test used in Tables 1 and 2:** the file left the test open between the sign test and the signed-rank test, and let a claim pass under either. The Methods name a two-sided sign test. I recomputed the tables' p-values: all 40 equal the sign test's normal approximation with continuity correction. 37 fit 176 pairs and three fit fewer pairs, as when tied pairs are dropped. The signed-rank test cannot go below about 1.2e-30 with 176 pairs, so it cannot give the 9.8706e-40 in Table 1. The test is now fixed as the sign test, with the signed-rank test kept only as a variant. I also corrected "9.8706e-40 printed four times" to three times.
- **hai-music-differs, hpi-1back-higher-than-3back, hpi-3back-higher-exciting, hpi-1back-music:** the criteria now name the two-sided sign test instead of "a two-sided test", and the test is no longer listed as an open detail.
- **hpi-1back-music:** the quote ("in most of the cases") does not say that participants 1 to 4 differ and participant 5 does not. I replaced it with an `inferred` note saying the pattern is read from Table 2, row 3.
- **performance-trial-trends:** the thresholds (peak at trial 3 to 20, ends lower by more than the standard error) are not in the paper. The criterion now says they were chosen in this file, since the paper judges the shapes by eye.

The other claims hold up: their statements, sources, p-values and readings match the paper, and every main finding in the abstract and Results has a claim.

**Still open**
- I could not see Figures 4 to 8 or the supplement's figure pages: there is no PDF of the main text, and no PDF renderer is installed here.
- Two HbO claims (hbo-performance-highest-3back and hbo-performance-left-pfc) need the region-to-channel map in Figure 4B.
- Whether the HbO and performance epochs are averaged over the 8 blocks or shown one after another cannot be checked against Figure 7. Averaging is the reading the paper's "ERP-like" description supports.
- The open details the file already names (time bin for arousal, how arousal events are extracted, median taken over the whole experiment or per session, nirsLAB parameters, how HbT energy is defined) remain as the file states them.
