I've brought `claims/peron-2015.yaml` up to the current protocol. It now has 46 claims, and the quote checker reports 0 problems.

**Text read:** the version of record with its Supplemental Information (Figures S1 to S7 legends, Table S1, Supplemental Experimental Procedures), from `paper/10.1016-j.neuron.2015.03.027.txt`. The full text, Methods and supplement are all there. I also read both dataset descriptions (ssc-1 version 0.8, ssc-2 version 0.51), for what the datasets hold only. The paper links no analysis code, so no repository was read.

**Counts:**
- 46 claims; 45 have quotes and one has an `inferred` note (Table S1 counts, which no sentence states).
- 10 claims carry statistics, 18 values in all.
- 30 claims have expected values and 44 have criteria.

**What changed:**
- **Datasets:**
  - Every claim on the eight volume-imaging mice now lists `crcns-ssc-1` and `crcns-ssc-2`.
  - The L5 soma-dendrite claim and the three anesthetized-mice claims (8H, 8I, 8J/K) list `crcns-ssc-1` only. The paper names that deposit for all of Table S1, and neither description mentions those mice.
  - `methods-event-detection` stays `data: elsewhere` (Chen et al. 2013b), with no datasets.
- **Opening comment:** rewritten with the new provenance and both datasets. It also says what each description holds and notes a new discrepancy: the Results cite Figure S4 for the RMS stability analysis, which is actually in Figure S7.
- **Three new claims** for reported numbers the earlier file missed:
  - `results-imaging-sampling`: 32 ± 7 trials per subvolume visit, 4.0 ± 1.2 sessions per subvolume, 128 ± 30 trials per neuron.
  - `discussion-neurons-per-subvolume`: "about 1,200 neurons". Table S1 works out to about 850 per subvolume, so this may match no count in the data.
  - `table-s1-learning-mice`: 7, 10, 13 and 17 sessions; 1,612, 1,913, 1,552 and 1,301 neurons.
- **`fig3d-population-encoding`:**
  - The Figure 3 panel numbers survive in the extracted text. Their order (touch, mixed, whisking) is confirmed because the L2/3 excitatory values match the Results only in that order.
  - Neuropil touch beats whisking in the principal column (81% against 64%) but not in surround columns (49% against 55%). The principal column is therefore the reading the figure supports; all columns pooled is shown as the second reading.
- **`results-whisking-amplitude`:** the quote now reaches the 55.5 ± 13.3 value; it is cut around the degree signs, which the extraction garbled.
- All other ids, statements and criteria are unchanged. The earlier `checks` history is kept, but its `ready: true` was given to the previous version of the file. These changes need a new check before an attempt.

**Details the paper leaves open, with the readings named:**
- **Task-related test (M3):** shuffle scope, within each trial or across the session.
- **Discrimination (M4):** whether a trial is left out of its own mean PSTH.
- **Encoding model (M5):**
  - Penalty scale: one cross-validated scale for all neurons, or one per neuron.
  - Tent knots: equally spaced, or at quantiles.
  - Kernel lags: causal, or centred on zero.
  - Frames fitted: all imaged frames, or trial frames only.
- **Summaries (M7):** mean of per-mouse fractions or pooled fractions; spread as SD, with SEM as a variant.
- **Per claim:**
  - Days to criterion: which day counts as the first.
  - Whisking amplitude: three measures.
  - Stereotypy: the window used.
  - Learning tests and unnamed tests: read as the rank-sum test named nearby, with a test on per-mouse means as a variant for `fig6b-touch-fraction-stable`.
  - Neurometric decoder: its input and the best-of-100 groups against their mean.
  - Psychometric denominator.
  - Which neurons enter the Rfit vectors, and how the pseudo-session splits are made.
  - The null for the salt-and-pepper test.
  - DI "maximal" delta kappa.
  - RMS shuffle null.
  - Passive-response window and event-rate rule.
  - The F0 skew-to-percentile mapping.
  - The correlation-based classifier.
  - Map voxel inclusion.
  - Fraction imaged: which 5 volumes.
  - New this run: what the "1,200 neurons" counts.

**Missing:**
- No PDF renderer was available, so Figures 8E, 8I and 8K (their r and p) were not read; those claims use p < 0.05 as the bound.
- Several decision rules (the 90% stereotypy level, bin counts for the salt-and-pepper test, the |DI| cutoffs) are the file's own, not the paper's, and the file says so.
- The 2,469 against 2,496 L5 dendrite count, and the 18,590-ROI gap between Table S1 and the core counts, are recorded as discrepancies in the paper.
