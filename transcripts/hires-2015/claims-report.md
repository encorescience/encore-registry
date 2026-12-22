I've updated `claims/hires-2015.yaml` to the current protocol (pilot-20). It parses, and the quote checker reports 45 claims, 42 quotes and 2 problems. Both problems are only number formatting: the paper prints "p = 2.30e-5" and "p = 1.0e-5", and the checker reads the YAML numbers as 2.3e-05 and 1e-05. I confirmed both in the text, so nothing was changed for them. Nothing is committed.

**Text read**
- The version of record (PMC4525079) from Europe PMC: main text, Methods, Table 1, all figure and figure-supplement legends, the decision letter and the author response.
- eLife has no supplement beyond the figure supplements, whose legends are in the text. There was no PDF.
- Table 1 is flattened in the text. One cell is garbled: the L5 touch-spikes mean prints as "24.0–18.6%", read as 24.0 ± 18.6% from the Results.
- The CRCNS data description was read only to say what that dataset holds.
- The linked code, HLab_Whiskers, is still at the same commit (cdbc914). It holds no analysis code (no phase decomposition, Fano factors, OPTICS clustering or decoders), so it settles no criterion.

**What changed**
- The opening comment has the new provenance and describes both datasets. The CRCNS description says that dataset also contains MATLAB scripts that rebuild Figures 1, 2, 3 and 5. Those are dataset files, not code the paper links, so I did not read them and nothing here comes from them.
- The single `dataset:` key is removed, and all 45 claims list `datasets: ["000013", crcns-ssc-5]`, since both hold the same 52 recordings. The DANDI description names only layer 4, so whether it holds the 11 layer-5 cells is left to the author.
- The three Table 1 claims had pass rules the paper does not give ("15 of 18 values within tolerance"). They are now reproduced when every value is within tolerance and partially reproduced when only some are.
- `fig4a-touch-detection-outside`: "poor" now has two named readings:
  - (a) with 15 neurons, below C2 with the 95% bounds not overlapping;
  - (b) never reaching 95% detection up to 200 neurons.
- `fig6s1b-clusters-less-variable`: the paper shows the test for one unidentified neuron. The open details are now named:
  - how many random samples, and what "significantly less" means;
  - which cell is judged: the example cell, or more than half of all layer 4 C2 cells;
  - which groups: all five, or the first.
- `fig5-modulation-correlations`: added n = 31 cells to each test.
- All ids are kept and no claim was added or removed.

**Counts**
- 45 claims: 42 with quotes, 3 marked `inferred` (the three Table 1 rows).
- 11 claims carry statistics (16 values); all 45 have criteria.

**Details the paper leaves open, with the readings named**
- **Behaviour:**
  - which trials count (all, or the "performing trials analysed");
  - the unit of the sample-epoch range (pooled trials, or session means);
  - whether "peak-to-peak" means twice the Hilbert amplitude or the range within a cycle, and whether touches break a whisking bout;
  - which trials count touches.
- **Unidentified example cell:**
  - whose values 7.51 (Fano factor), 1.51/0.31 (spikes per touch) and 0.67/0.23 (spikes/s) are: the example cell, the population mean or median, or pooled;
  - whether the Figure 6 neuron is the Figure 1 cell.
- **Latency:** which histogram it comes from (first touches or all touches), and the search window, read as 0 to 50 ms.
- **Touch-window analysis:**
  - the shuffle (uniform, or circular shift);
  - "closest touch onset" (before the spike, or either side);
  - the range the curve is built over (0 to 100 or 0 to 200 ms);
  - the window for cells with no measurable latency;
  - whether the phase window is ±t_w or t_w wide.
- **Decoders:**
  - what counts as a non-touch epoch;
  - the performance measure;
  - what "uncertainty" means (RMS error, half-width of the 95% bound, or 1.96 × RMS);
  - the train/test split and the times the decoder chooses among;
  - smoothing of zero counts;
  - the response per whisk cycle and how phases are shifted.
- **Modulation index:** velocity at the onset frame or the frame before; maximum curvature over the whole touch or 0 to 20 ms; how ties in touch order are binned.
- **Clustering:** OPTICS parameters; whether the inter-contact interval runs from the previous touch's offset or onset; the group size.
- **Fano factors:**
  - which minimum (per group, or across groups);
  - what "close" to the binomial limit means;
  - how the refractory model's rate is matched and how model and data are compared;
  - which touches and windows are used, and where random windows are drawn;
  - whether the correlations are between per-cell indices or tuning curves;
  - the population and the averaging behind "<0.15 spikes/whisk cycle".
- **Tests and fitting:**
  - the significance level is never stated, so 0.05 is used;
  - the paper names the signed-rank test only for L5, and the same test is assumed for L4;
  - the cosine-fit method is not given, so least squares is used as the standard choice.

**Missing from the paper:** nothing a claim needed. Two internal inconsistencies are recorded in the criteria, not resolved:
- The Figure 2 supplement 1 legend contradicts itself on how many L5 cells have a latency, so L5 is not judged there.
- The text and Table 1 give different values for the outside-C2 touch-spike fraction (8.4 ± 13.3% against 9.2 ± 13.7%).
