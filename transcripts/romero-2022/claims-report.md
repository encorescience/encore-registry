I wrote `claims/romero-2022.yaml`, with 30 claims. Every quote passes the checker, but it still exits non-zero on two p-values that I confirmed by reading.

**Text read**
- I read the version of record in full (PMC9470151, JATS flattened): Results, Methods, Tables 1 and 2, all legends, and the legend of Figure 4 - figure supplement 1.
- That is the only supplement the text cites. No PDF was supplied, so I saw no figure images, and nothing in the file relies on what only a figure shows.
- I also read the Dryad title and description, but opened none of the dataset's files.

**Claims**

| Item | Count |
|---|---|
| Claims | 30 |
| With a quote | 28 |
| Marked `inferred` (Table 1 hyperexcitability rows, which no sentence states) | 2 |
| With statistics | 8 |
| With expected values | 20 |
| With a criterion | 30 |

**The two flagged p-values:** the paper prints "1.06 e−04" (Figure 2A neuron) and "2.741e–04" (Figure 3A neuron). The checker does not recognise those forms. The recorded values are correct.

**Details the paper leaves open** (the claims file names the readings and, for most, the best supported one)
- **Test across neurons:** rank sum (Results and legends) or signed rank (Methods).
- **sTMS response:** net of baseline or raw rate, and with or without the first 12 ms, where the artifact falls.
- **Percent reduction:** ratio of averages, or mean of each neuron's change.
- **Baseline trials:** stimulation trials only, or all trials.
- **Bonferroni:** 6 epochs, 4 epochs or 86 neurons; nine epochs for the 90 min count.
- **Hyperexcitability counts:** the significance rule, how the epochs are ordered, and the denominator for the 6% and 3%.
- **Change in correlation over time:** no test is named. The readings are the Table 2 confidence intervals or a Fisher z comparison.
- **Task-related neurons:** early or late interval, or both; the direction of change; and where the 40 ms peak window is placed. The Methods and the Figure 7 legend also give different interval limits, so I followed the Methods.
- **90 min and 2 hr claims:** which peak is used for normalizing, whether the late rate is net of baseline, and what counts as "no recovery".
- **Fano factor, interspike intervals and power spectrum:** the Methods do not describe these analyses. They are the likeliest to end up as `methods_underspecified`.

**Missing from the paper**
- **Analysis code:** the paper places it only in the Dryad deposit, so I did not read it. The author should check there first, because it may settle many of the points above.
- **Example neurons:** they have no identifiers in the text.
- **Raw signal:** the archive says the continuous recording was not deposited, which probably blocks the waveform claim (`fig3b-waveform-stable`).

**Inconsistencies in the paper**
- Several printed z and p pairs do not agree:
  - the Figure 2B neuron at 60 min
  - the Figure 3 neuron's baseline
  - the population baseline at 20 min
  - the 90 min average, where p looks one-sided
- The "53% hypoexcitation in all epochs" cannot mean significant reduction in every epoch, because Table 1 shows only 43% of neurons changed in the first one.
- Each of these is noted at its claim.
