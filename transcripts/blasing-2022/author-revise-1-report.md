I've revised the attempt for verifier round 1, re-run the entry (`tools/entry.py all` passes, the notebook runs in 18 min), and recorded the round under `verifications`. Nothing is committed.

**Outcome changes**
- **table4-misclassification-rates:** changed from partially_reproduced to not_reproduced. The verifier is right that the criterion only defines a reproduced level, and Polar P4 is 0.108% against 0.02% under every variant.
- **morphsq-and-sw-agree:** changed from not_reproduced to reproduced, resting on assumptions. With the raw-file pipeline fixed (below), the Smith-Waterman ranking matches both morphSQ rankings under 29 of the 32 combinations of readings. Under the main reading itself Hexoskin (839 errors) and NeXus (849) are still swapped, by only 10 errors. The criterion counts a match under any of its readings; the notes say how narrow it is.
- **table5-misplaced-dominate:** kept as partially_reproduced; the verifier would give not_reproduced. The criterion gives the partial outcome when one of its two parts holds. The "few participants" part holds (three participants hold 98% of Hexoskin's and all of NeXus's misplaced intervals). The "outnumber" part now holds only for NeXus. The disagreement is recorded.
- All other outcomes are unchanged.

**What I fixed or added**
1. **NeXus sampling rate (problem 1):** the verifier was right. The paper itself says it used "NeXus using 8000 Hz instead of 8192 Hz" (Discussion, paragraph 3). Read at 8000 Hz, the RR intervals match the reference (median ratio 1.000). Read at the 8192 Hz in the file headers, they come out at 0.978 of the reference and produce about 1300 extra paired insertions and deletions. A new cell shows this, and I added it as finding 9 (`metadata_error`, `major`).
2. **R peak placement (problem 2):** the main reading now refines eplimited's positions with the spline only, as the paper describes. My ±150 ms move to the largest bandpassed value is now a variant. New outputs give, per device and participant, the ratio of raw to reference RR intervals (0.9994 to 1.0003) and the spread of their differences, plus the counts with and without the move. The Table 5 counts are now 16|11|7, 419|203|217, 191|94|564, 121|46|98 and 225|226|165, against the paper's 5|0|19, 85|10|765, 40|5|765, 63|0|202 and 28|29|333. At most 2 of 15 are within tolerance, so that claim stays not reproduced. The -1 deletion score stays, since the claims file names it.
3. **eplimited (problem 3):** two other ways of scaling the detector input give the same 6 of 12 Table 4 counts and the same order. I also checked the port on the 48 MIT-BIH Arrhythmia records: it finds 99.38% of beats with 99.48% positive predictivity. That database is listed under `inputs` as a check only.
4. **Bandpass filter for morphSQ (problem 4):** I added an order-4 Butterworth and a FIR filter. Both put all four overall morphSQI values within tolerance, so table3-morphsqi-overall-range depends on the filter. I kept order 2 as the main reading, because the claims file names it as the standard choice. A new cell shows the dataset's own preprocessed channels are only high-pass filtered, so they don't reveal which filter the paper used. This is recorded as an assumption and added to the question for the paper's authors. Under the other filters, the other morphSQ outcomes don't change.
5. **Smaller points:**
   - Misplaced beats (counted from runs of misplaced intervals) are now shown as a variant.
   - Per-channel shares of flat or all-zero stretches are now printed for the O7 coverage question.
   - The SOMNOtouch count in fig5-f1-insufficient-records now reads "3 participants (5 records)".
   - Problems 7 and 8 are answered in the record without code changes: the lead choice follows the paper's "best channel" rule, and the search over reading combinations is what the criteria allow.

**Not done**
- I couldn't compare the port against the R package's own output, because R isn't installed in the run environment.
- The paper says it also corrected Faros and Polar sampling-rate drift using its reference [34], which isn't available, so there is no such correction here. The measured Faros drift is small (ratio 0.9996 to 1.0000).
- No question went to `questions/blasing-2022.yaml`, because the verifier didn't report any place where the claims file misreads the paper.
- No finding is rated `critical`, so there is nothing for the round-2 findings review.
- Some untracked files I didn't create (`.bashrc`, `.idea`, `scripts` and others) are in the checkout; I left them alone.
