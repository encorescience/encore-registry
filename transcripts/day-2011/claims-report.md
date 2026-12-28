I wrote `claims/day-2011.yaml` with 22 claims. It fits the schema and every quote is found word for word. The checker still exits non-zero, because it can't find two p-values in the text.

**The two flagged values:** P < 1.5 × 10⁻⁶ (HVCX) and P < 2.1 × 10⁻⁷ (HVCRA) have garbled signs and exponents in the extracted text. I confirmed both on the rendered PDF page (p. 3213), so I kept them.

**Text read:** the version of record, main text with Methods. The paper refers to no supplement and links no analysis code of its own. I installed a PDF renderer in the temporary directory to read the garbled signs and the figures. I also read the dataset's description, including its table of units and latencies; no claim or criterion comes from it.

**Counts**

| Item | Claims |
|---|---|
| Claims | 22 |
| With a quote | 21 |
| Marked `inferred` (Figure 9C/D bar heights, read from the drawing) | 1 |
| With statistics | 2 |
| With expected values | 15 |
| With a criterion | 22 |

**Details the paper leaves open, with the readings named**
- **Conditional probability (Fig. 9):**
  - The measure is the fraction of the other unit's spikes with a projection spike within ±5 ms, or the number of projection spikes per spike of the other unit.
  - Either train could be the shuffled one.
  - The shuffle is run once, or averaged over 100 runs (100 is my choice).
  - The test's sidedness isn't stated, so it is run two-sided.
- **HVCRA burst rate (248 ± 121 Hz):** there is no burst definition or rate formula. The readings are a maximum interval of 5 ms (from Fig. 4) or 10 ms (not from the paper), two rate formulas, and pooling over bursts or over units. This claim may end up blocked as `methods_underspecified`.
- **Latencies:** these use both stimulation epochs together or each alone. The summary covers the final sample or all adult units that pass the cluster criteria.
- **Final sample:** units over 125 µs are excluded outright, or kept if they passed a collision test.
- **L-ratio and isolation distance:** these use all 12 features or a subset, with or without energy normalisation.
- **Collision test:** the latency window is ±3 SD or the shaded band in Fig. 5.
- **Song response (Fig. 8):** this is the peak of the histogram or the mean firing rate.
- **Judged by eye or by example:** the paper gives no measure for waveform similarity, coclustering, burst capture, population bursts or firing precision. The criteria follow the figures.

**Missing from the paper**
- It doesn't list the 12 units or 12 sessions of the final sample.
- It doesn't identify the birds or times in Fig. 9A and B.
- It doesn't print the Fig. 9C/D values.

**Inconsistencies in the paper, noted in the file**
- 42 birds in the Methods, but 41 in the Results.
- The Fig. 5A stimulus is 110 µA in the text, but 42 µA in the legend.
- The Fig. 9 legend gives P < 0.005, but the Results give much smaller bounds.
