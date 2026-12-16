The checker's result line after my edits: `claims/zerlaut-2017.yaml: 18 claims, 18 quotes, 1 statistical values, 0 problems`. Before the edits it was 17 claims with 0 problems.

I went through the statements, sources, quotes and statistics against the paper. I also cloned the paper's code at commit e98d61f, the commit the file cites, to check what the criteria say about it. Those code details are correct: the example-cell indices and the 1e-4 Hz cell cut in `nice_plot.py`, how the responses are defined and the -54 mV default in `simple_coupling.py`, the bins and grid in `minimization.py`, and the four model sizes in `get_calib.py`.

**Changes, by claim**
- **New claim, `fig2c-input-resistance-range-firing-dataset`:** the paper's sentence also says the 30 cells of the firing response dataset span almost one order of magnitude in input resistance (Fig 2C). No claim covered that. These data are in the code repository, not the dataset.
- **`table1-mean-model-fit`:** the Methods ask for branch numbers 2 to 7 in five grid points, which can't be done with whole numbers. Both the code's 2 to 6 and all six values 2 to 7 are now readings, and either one counts.
- **`fig2b-phase-variation-underestimated`:** the comparison of spreads per cell came from the previous writer, not the paper. It is now one of two readings. The other compares ranges over the four model sizes the Fig 2B code uses.
- **`fig3-analytical-vs-numerical`, `fig4-fluctuations-per-protocol`, `s5-active-dendrites`:** these had qualitative parts that nothing tested. I added criteria taken from the figure legends and the Results. For "barely changes" and "near linear" in Fig 4 the paper gives no number, so the bounds I used are labelled as standard choices.
- **`fig5-example-cells`:** the 0.1 Hz bound for a baseline of "about 1e-2 Hz" is now labelled as a reading.
- **`fig6a-baseline-excitability`:**
  - Which cells are dropped now follows the S3 Fig legend (below 1e-3 Hz). The code's 1e-4 Hz cut is the second reading; in the code, the 1e-3 Hz cut is commented out.
  - The span of 2 to 3 orders of magnitude is now widened by 10% at both ends (1.8 to 3.3); before, only the upper end was.
  - "No correlation" is now judged on the paper's own bound, c < 0.4 and p > 0.01.
- **`fig6bde-excitability-controls-response`:** the statement says the responses span two orders of magnitude, but nothing tested it. The criterion now requires 1.8 to 2.2 orders.
- **`fig6c-proximal-speed-sensitivity`:** "no correlation with excitability" said "c < 0.4 or p > 0.01". It now says "and", as the paper writes it.

All of this is recorded under `checks`, with no claim id changed.

**Still open**
- The Fig 6 correlation values and p-values are printed only inside the figure, and no PDF of the main article was supplied, so they could not be read. The threshold for a "strong" correlation (|c| of 0.4 or more, p below 0.01) is my reading, built as the reverse of the paper's "no correlation" bound.
- Three readings have no number in the paper behind them:
  - the lower bound of 5 for "almost one order of magnitude";
  - the 50 to 200 Hz window for "around 100 Hz";
  - the unit of the leak conductance (325 or 32.5 µS/cm²).
- The paper doesn't say how the membrane time constant in the Methods was measured.

**Ready:** yes, `ready: true`. Only `claims/zerlaut-2017.yaml` was changed; nothing is committed or pushed.
