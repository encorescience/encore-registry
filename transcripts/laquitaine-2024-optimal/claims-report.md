I wrote `claims/laquitaine-2024-optimal.yaml` with 53 claims. The checker finds 0 problems against the stored text. Nothing was committed.

**Text read**
- I read the version of record (PMC11380695): main text, Methods and legends.
- **The stored text has no supplement.** The main results and Methods are in the main text, but several claims and method details rest on Figs. S1 to S17 and Tables S1 to S3.
- I fetched the supplement, the peer review file and the Figure 1 to 4 images from Europe PMC and read them (the review file by search and selected passages). They are not under `paper/`, so please add the supplement to the paper store for the second reader.
- The Reporting Summary gave no extractable text and was not read.
- No code was read, because the paper offers it only on request.
- I saw the names of three dataset files by accident in `targets/figshare.json`. No criterion uses them, and the file header says so.

**Counts**

| Item | Claims |
|---|---|
| Quote | 52 |
| `inferred` note instead (no STN coupling, stated only in the Fig. S4 legend) | 1 |
| Statistics | 36 |
| Expected values | 14 |
| Criterion | 53 |

The per-patient p-values of Table S3 are summarised in that claim's criterion, not under `statistics`, because they appear only in the supplement.

**Details the paper leaves open, with the readings named**
- **Baseline z-score:** each trial's own baseline, or pooled over trials.
- **Cluster test:** a one-sample t across contacts, or the mean T; on the time-frequency map, or on the band average.
- **Contact selection:** all trials, or correct trials only; two possible high-gamma windows.
- **Peak latency and theta onset:** two search intervals for peaks, two definitions of onset.
- **Hit-rate regressions:** deciles within each trial type, or over all trials; two power windows. The slopes are in arbitrary units, so their size does not decide a claim.
- **Drift-diffusion models:** two power windows, and contacts averaged or entered separately. The paper never says what DIC difference is significant.
- **Single claims:** the ANOVA type, the coupling scale and pairing, the STN laterality contrast and window, the trials used for beta anticipation, and the insula beta band.

**Missing or inconsistent in the paper**
- No window is printed for the response-locked theta and high-gamma clusters.
- No statistics are printed for two absence claims: STN high-gamma by accuracy, and STN theta on non-switch trials.
- STN laterality is printed as p = 0.03 two-tailed, but t(7) = 2.15 gives 0.069.
- Fig. 3e shows an unexplained significance bar that may contradict the text.
- Fig. S17 shows low-frequency insula activity that the text does not mention.
- Several degrees of freedom do not match the stated contact counts, and one STN latency difference does not match its means. These are listed in the file header.
