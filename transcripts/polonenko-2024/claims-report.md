I wrote `claims/polonenko-2024.yaml` with 23 claims, and the checker reports 0 problems. The paper's supplement was missing from `paper/`. I went ahead without it, and you may want to review that choice.

## Text read
- **Paper:** the version of record from PubMed Central (PMC11558516), with main text, Methods and figure legends. There was no PDF, so I saw no figures and took no values from them.
- **Code:** `polonenkolab/peaky_pitchshift` at commit `052235e`. It has no data, picked peaks or model output.

## Missing
- **Supplement:** it holds the mixed-model tables and each participant's ABRs with the picked peaks. I did not stop because the Results print the estimates and p-values for nearly every effect, and the Methods and code give the models. This follows `bressan-2026`.
- **What that costs:** the slopes of wave V amplitude and latency on f0 are only in the supplement. Those two claims are judged on direction and p-value, with no expected value. Adding the supplement would fix this.
- **Earlier recordings:** two claims need data from previous studies (`with_inputs`), and the paper does not say where those data are.

## Counts
All 23 claims have a quote and a criterion. Ten have statistics (13 p-values) and nine have expected values.

## Details left open

| Detail | Readings named |
|---|---|
| Wave V peaks, picked by eye with no written rule | the authors' picks if deposited; the code's automatic 6.5 to 10 ms picker; the maximum, then the following trough up to 12 ms |
| Amplitude behind the 1.80 ratio | the code's 2 to 12 ms range; picked peaks |
| ABRs used for the male/female correlation | mean of the odd and even halves (code); all trials |
| Which test of f0 the p-value is | rate coefficient; ANOVA main effect |
| "Speech" in the click comparison | male speech (the code's reference); mean of both narrators |
| Sign of the click slope difference | signed; size only |
| Modeled wave V peaks | the authors' picks; the code's 6 to 12 ms picker; the maximum, then the following trough |
| Wording with no measure given | readings for "distinct" waves I and III, "close" intervals, "much" reduced, no modeled latency change, and talker difference "not replicated" |

## Problems in the paper or code
- **Click slopes:** the paper calls them "similar" but prints p < 0.001. For amplitude, 0.32 ± 0.21 nV/Hz implies p of about 0.13. The claim is judged on direction and size.
- **Correlation medians:** the code's print loop swaps the male/female and split-half labels, so the printed medians may be exchanged. A swapped match is reported but does not count as reproduced.
- **Filtering and tubing delay:** the Methods and code differ on filter order and on the delay (0.9 against 0.8 ms). The criteria follow the Methods. The code's filter order is a variant, and the delay affects no claim.
