I wrote `claims/bullock-2026.yaml` with 50 claims. The quote checker finds all 50 quotes and all 45 recorded statistical values in the text, with 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC13710957): main text, figure legends and Methods. No PDF was supplied, so I saw no figures.
- **The supplement was not supplied:** Supplementary Figs. 1 to 11, Tables 1 and 2, and the Source Data files are missing. I went ahead because the main text prints the result for each supplementary claim, and the Methods are complete. If you count this as a supplement the results rest on, the affected claims are the ones whose ids start with `figs`.
- I read the linked code at commit `5172e0b`. Its README says sections are hand-tweaked for each figure, so its settings may not be the ones behind a printed number.
- For the dataset I read only the archive title and description, which say it holds 3 subjects. The paper reports on 23.

**Counts**

| Claims with | Number |
|---|---|
| Quote | 50 |
| Criterion | 50 |
| Statistics | 26 |
| Expected values | 15 |

**Details the paper leaves open, with the readings named**
- **Channel model:** either the coefficient outside the 2.5 to 97.5 percentile range (Methods), or the F-statistic above the 95th percentile (Results and code).
- **Slow drift removal:** time terms fitted alone (Methods), or fitted together with the noise condition (code).
- **Wilcoxon pairs:** averages per run (legend), or channels within runs (code). Claims of absence are judged on the legend's version.
- **Peak-time and GP-against-STN bootstraps:** one channel per draw, or the mean of resampled channels.
- **Typing units as increasing or decreasing:** sliding t-tests, or bootstrapped differences.
- **Spatial clustering null:** resampled sites, or shuffled labels.
- **Barnard's test:** one-sided or two-sided.
- **Decoding threshold:** the 97.5th or 95th percentile of the shuffles.
- **Smaller choices:** pooling of runs in the per-participant test, how the dB increase is computed, and the beta and respiration windows.
- **Findings shown only by eye or without a test:** the criterion states my reading and says the paper gives no measure. Examples are warping sharpness, the stable noise offset, and "few" or "nearly the whole" time points.

**Inconsistencies in the paper, recorded in the file**
- **Speech-modulated units:** the text gives 23 of 55 in total. The code's counts make 23 the speech-only group, which would be 29 of 55. My recalculation gets the printed p = 0.048 only from the code's counts; the text's counts give about 0.34.
- **GP unit centroid:** the printed coordinates show active units more medial, but the sentence says more lateral.
- **Lombard effect:** the p-value is 2.22e-16 in the Results and 1.8e-15 in the legend.
- **Loudness increase:** the printed mean levels differ by 3.3 dB, but the increase is given as 3.6 dB.
- **Smaller mismatches:** the gamma band limits, the warped speech offset time and a Fig. 4 legend label also disagree.

**Missing from the paper**
- How spikes were turned into firing rates.
- The respiration test, which appears only in the code, and how the respiration trace was normalized.
- Numbers for unit quality by region and for waveform shape by response type. These are only in the supplement, so they have no claim.
