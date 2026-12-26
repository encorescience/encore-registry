## Claims check: `linde-2025`

**The file is ready for an attempt (`ready: true`).** I checked all 56 claims against the full text and most of the figures. The main findings each have a claim, and no claim comes from outside the paper. No ids changed, and nothing was committed.

**Checker:** `claims/linde-2025.yaml: 56 claims, 56 quotes, 43 statistical values, 2 problems`

It showed 0 problems before my edits. The two "problems" are FDR values I added. Extended Data Tables 1 and 2 print them as 2.70E-06 and 4.90E-05, and the checker does not recognise the trailing zero. I confirmed both by reading the tables, but the checker now exits non-zero on this file.

### Changes, by claim
**Statements**
- **`fig4c-deg-layers-4-6`**: "most prominently" is now "prominent changes", because the paper ranks nothing. The criterion now compares each of the four clusters with the median cluster, marked as this file's reading.
- **`fig4ef-pv-output-shift`**: the rise toward layer 4 is the largest among excitatory targets only; VIP interneurons show a similar one.
- **`edfig3-food-intake`**: added the unchanged water intake.

**Criteria**
- **`edfig2h-alm-visual-weaker`**: it said the stimulus was not fixed, but the Methods name the noise patterns. I added readings for selection, measure and window.
- **`fig5de-incoming-more-altered`**: Figures 5d and 5e each plot 40 increases and 40 decreases, so the count must cover all pairs, not only those plotted.
- **`edfig4-pv-hypothalamus-count`**: the measure is cells per mm² in five named regions, not counts.
- **`fig1g-control-laminar`, `fig1h-lfp-reduced`**: removed two details wrongly credited to Figure 1g.
- **`edfig1b-visual-response-broader`**: smoothing is no longer left to the author.
- **`edfig1f-s1-pv-suppression`**: which knockout peak to measure is now named as open.
- **`fig3e-arena-latency`, `fig3f-home-cage-latency`**: added how the legend defines latency.
- **`fig6e-wfa-density`, `fig6f-enwrapped-fraction`**: the unit of the paired test is now named as open.
- **`fig1f-visual-peak-weaker`, `edfig1c-fewer-responsive`**: noted the count mismatch described below.
- **`edfig2i-alm-pv-inhibition-weaker`**: noted that the legend calls these PFC neurons.

**Statistics and header**
- **`ed-tables-depression-models`**: added the two FDR values.
- **Header**: added two inconsistencies in the paper, the count mismatch and asterisks in Figure 2e and 2f that do not match their p-values.

### Still open
- **Responsive shares:** Figure 1f's neuron counts are 35% and 17% of those in Figure 1c, but the paper reports 31% and 22% responsive. The expected values in `edfig1c-fewer-responsive` may not be reachable.
- **No analysis code:** the spontaneous period, the rules for inhibited and responsive neurons, the ROC comparison and the spectral estimator all rest on named readings.
- **Plots without a test (LFP, CSD, gamma, S1):** the pass rules, mostly SEM overlap, are this file's reading, not the paper's method.
- **NRG1-ERBB4:** the Results say it falls, while Figure 5e shows it rising. The claim follows the Results and says so.
