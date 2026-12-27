I've written `claims/nardo-2022.yaml`, and the quote checker reports 16 claims, 14 quotes and 0 problems. Nothing was committed.

**Text read:** the version of record, open access from Europe PMC (PMC9269699, JATS flattened to text). That covers the main text, Methods, Results, Discussion, figure legends and Tables 1 and 2. The paper has no supplement and links no code. No PDF was supplied, so I saw only the legends of Figures 1 to 10, not the figures. No claim rests on numbers read from them.

**Claims:** 16 in all.
- **Quotes:** 14 claims have one. The other 2 have an `inferred` note: the Table 1 time-delay values and the Table 2 per-subject SNR values, which no sentence states.
- **Statistics:** 4 claims carry them, each a bound at 0.05: the 5 dB absolute error higher than at other SNRs, the SNR improvement from denoising, no CWT vs DT difference in any subject, and the 0.05 bound inside the Table 2 summary quote.
- **Criteria:** all 16 have one.
- **Simulation claims:** 6 test the simulated signals. They are marked `data: elsewhere` because the simulated signals were never deposited and must be regenerated from Methods 2.2.
- **Walking-data claims:** 10 test the PhysioNet recordings. They cover:
  - SNR improvement and the Table 2 summary and per-subject values
  - the 16,315 stride count
  - CWT vs DT agreement for the whole population and for each subject (both claims of absence, judged on the paper's own test)
  - CWT and DT finding the same number of intervals
  - co-contraction in early stance and late swing (Figure 7)
  - maximum frequency higher in swing (Figure 9)
  - minimum frequency varying more in stance (Figure 10)

**Details the paper leaves open, with the readings named:**
- **Subjects:** the paper uses 30 and the dataset describes 31, with no subject mapping. Readings: the 30 records of version 1.0.0, or records in number order; matching by the Table 2 values is a variant.
- **Leg:** the paper does not say which leg's TA and GL it used. Readings: right, left, or both averaged.
- **Denoising:** readings are a 6-level db4 discrete transform with a soft universal threshold and one noise estimate, the same with a noise estimate per level, or thresholding the CWT and inverting it.
- **Coscalogram 1% threshold:** readings are the absolute coscalogram summed over scales, any single absolute time-frequency point, or the signed value.
- **Frequency content:** readings are points above the stride-level threshold, or 1% of the peak within the interval.
- **SNR noise estimate:** readings are inside vs outside the DT activations over the whole signal, or per stride. Taking noise from the lowest-energy windows is a variant.
- **Grouping co-contractions across strides (Figures 7, 9, 10):** readings are by gait phase and order within it, or by clustering onsets.
- **Early stance (Figure 8):** read as the first co-contraction of the stride with onset in the heel-contact or flat-foot phase.
- **Standard choices stated as assumptions:** the 20 to 450 Hz filter type and order, the CWT scales and scale-to-frequency mapping, and the DT detector's parameters (the paper names the method but gives no settings).
- **Simulation settings left to the author:** the number of signals, the ranges of σ and α, the filter order and how the two activations overlap.

Some cut-offs are set in the file because the paper gives none, and each criterion says so: the per-subject agreement thresholds, the gait-phase split for occurrence rate, and the swing vs stance frequency comparisons (the paper reports no test for those).

**Missing from the paper:** no code and no simulated data, so the 6 simulation claims depend on regenerating the signals from the text. The per-subject values in Figures 7 to 10 exist only as bar plots I did not see. The DT parameters are not given.
