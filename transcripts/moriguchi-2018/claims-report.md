I wrote `claims/moriguchi-2018.yaml`. The quote checker passes: 17 claims, 17 quotes, 25 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record, as open-access JATS from Europe PMC (PMC5944963). It has the main text, the Methods, the figure legends and Tables 1 to 3. No PDF was supplied. The paper links no code; the analysis was done in R 3.2.5.

**Supplement missing:** only the captions of S1 Table (DOCX) and S2 (XLSX) are in the text. S1 Table holds the Figure 3 durations (HS-FF, FF, FF-TO and their sums). The main results are all in the text, so I wrote claims and did not stop. Supply S1 Table if the three Figure 3 claims should have expected values.

**Claims:** 17, all with quotes and none inferred.
- 14 have statistics, 25 entries in all.
- All 17 have a criterion.
- 15 have expected values. Tolerances are 10% of each mean or median. The paper's mean ± SD is the spread across subjects and is wider than the pre-to-post changes, so it can't be the tolerance.
- The findings covered:
  - Peak pressure (PP) and pressure time integral (PTI) decrease under the forefoot, rear foot and total surface (6 claims).
  - Midfoot unchanged; ankle dorsiflexion range unchanged; gait parameters unchanged (Table 2).
  - Figure 3 durations: HS-FF up and FF down; forefoot contact down; rear foot contact down (this one is stated only in the Discussion).
  - The order in which the two muscles switch on and off during stance.
  - GM onset and GM peak delayed.
  - GM and TA measures unchanged.

**Details the paper leaves open, with the readings named for each:**
- **O1, which foot for pressure:** right foot, or both feet averaged.
- **O2, which gait cycle:** one mid-walk cycle per trial, or the mean of all complete cycles.
- **O3, region boundaries:** the paper cites Sartor et al. (ref. 22) without giving proportions. Readings are thirds of foot length, or 30/30/40%. If ref. 22 can be read, it wins.
- **O4, PTI definition:** integral of the region's peak pressure over time, the highest per-sensor integral, or the integral of the region's mean pressure.
- **O5, which test per variable:** the normality test is not named. The test is read from how the tables present each variable (mean ± SD means paired t-test, median means Wilcoxon). Choosing by Shapiro-Wilk is a variant.
- **O6, EMG filtering and RMS window step:** not given. A standard choice is used, said not to change the outcome.
- **O7, %IEMG windows:** two readings for the walking and maximum-contraction segments.
- **O8, which TA burst:** onset and cessation are the first crossings within stance, or those of the longest burst.
- **O9, units of the Figure 3 durations:** seconds, or % of stance.
- **O10, speed and stride length formulas:** two readings each.
- **Figure 3 tests:** paired t-test or Wilcoxon, since S1 Table shows both.
- **Muscle sequence claim:** "in all gait trials" is judged as at least 90% of trials. This margin is my own assumption, not the paper's, and is marked as one.

**Missing from the paper that a claim needed:** S1 Table's values and tests for the Figure 3 claims, and the region proportions, which sit only in ref. 22.
