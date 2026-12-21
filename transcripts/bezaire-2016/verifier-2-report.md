**Round 2 verification report: Bezaire et al. 2016 on CRCNS sim-1 (attempt bezaire-2016-01)**

The claims file has 31 claims, and the attempt record has 31 outcomes: 24 reproduced, 3 partially reproduced, 3 not reproduced and 1 blocked (data missing).

## 1. Outcomes and assumptions

I agree with all 31 outcomes as the claims file defines them. The printed outputs support each one: cells 23–118, one cell per claim.

Ten outcomes are marked `assumed: true`. Each assumption is stated in its deviations.
- **resources-4s:** equal memory per process. This is now reasonable. Cell 32 shows the cells spread evenly over processes (host = gid mod 3584, 94–95 CA1 cells per process). Host 0's memory times the processor count stays at 2.74–3.02 TB across the benchmark runs.
- **fig4-pyr-theta-peak, fig6a, fig6b, fig6-supp1b, fig6e, fig6f-converge-to-pv, fig6g:** these rest on reading (ii) and on the point 2000;500;120 for runs that record none. The assumption is stated and reasonable: the receipts of the other runs and the run names both point to it. The stated basis is incomplete, though (see the LFP point in section 3).
- **fig4a-theta-stable:** follows the criterion as written. That is reasonable, but the criterion's in-band test cannot fail. It takes the theta peak within 5–10 Hz and then requires it to lie within 5–10 Hz. This is a defect in the claims file to report, not to correct. Under the attempt's stricter test the claim fails (cell 51).

## 2. Statements the numbers do not support

- **Cell 61 (table5-modulation):** "neurogliaform or SC-A are not significant (p = 0.02 to 0.70)". Cell 60 gives neurogliaform p = 0.024 under (i) xy, which is significant. The non-significant values run from 0.50 to 0.70. The record's note has this right.
- **Record, fig6h-gabab-theta notes:** "In every claims-file reading and control choice … 23 to 24% … 142 to 152% … p = 9e-06 to 1.1e-05 … 5.8e-05 to 7.1e-05 … 5.7e-05 to 0.0017".
  - Cell 111 gives 23–25% for GABA-A only; (ii) at 200;100 is 0.25.
  - GABA-A strong is 142–148%.
  - The 152%, 1.1e-05, 7.1e-05 and 5.7e-05 come from the 100 µm variant, which is not a claims-file reading.
  - The largest two-group p under the claims-file readings is 0.00196, not 0.0017.
  - Cell 112 states these numbers correctly.
- **Record, fig6a deviation:** "Around the code's default point or the Methods' point the pattern fails, which would make the claim not_reproduced". Cell 84 shows the pattern holds under reading (i), which is 100 µm around the Methods' point (4/12 values). Without the assumed point the outcome would therefore be partially_reproduced. Summary cell 119 ("for fig6a and fig6b, not reproduced") can be read the same wrong way. For fig6b the statement is correct.
- **README:** "At 100 um the spectral peaks and patterns match". At 100 µm the fig6c pattern fails in every reading (cell 93), and the fig6b pattern fails under (i) (cell 87).
- **Cells 40 and 119, record fig4-pyr deviation, findings:** "the LFP analog does not locate the electrode / does not pick that point". This understates cell 21.
  - In all three runs that record 2000;500;120, the gamma-band correlation is far higher at an edge point (0.79–0.94) than at 2000;500 (0.09–0.61).
  - In the runs that record no point, 2000;500 wins in 24 of 29.
  - The Methods put the LFP electrode at longitudinal 200, transverse 500 µm. So one reading is that the test works and the receipts' ElectrodePoint is not where the LFP analog was computed. The outputs fit that reading as well as the attempt's conclusion that the test is unreliable.
- **Cell 85, record fig6a:** "about 500 times below Table 7". This is loose: the printed ratios run from about 160× (0.5 Hz) to about 840× (0.4 Hz).

Everything else checks against the outputs. That covers the remaining Result cells, the Summary's other sentences, the other record notes and the README table.

The record restates my round-1 reasons faithfully in its own words. It leaves out three items:
- C item "mikkofilter against MATLAB": neither stated nor answered.
- Problem 10 (halfPC's empty tail): it appears in the fig6c notes but not in the reasons.
- Problem 11 (the header count of 11 claims): now fixed in cell 0.

## 3. Round-1 points

**Resolved:**
- Problem 3: the 100 µm variant around (2000, 500) is shown everywhere.
- Problem 4: reported as a finding about the paper.
- Problem 5: the load-balance argument is replaced by evidence.
- Problems 6 and 7: both are now stated as the attempt's own choices.
- Problem 8: the difference is 1.953125 Hz, so it holds without the 1e-9 slack.
- Problems 9, 10 and 11.
- C items: the OSF receipt is printed (cell 13), the 100 µm variant is shown, and every window's peak frequency is printed.

**Remaining, bearing on conclusions:**
- **Problem 1, the radius gap in open detail 4:** this has been put to a reader and is still open. Table 5's levels and p values, and the absolute values for fig6c and fig6d, match only at 500 µm around (2000, 500). That is why table5-modulation, fig6c and fig6d fall short of reproduced. Cell 13 shows the OSF control matches the descriptor's run in every parameter set but differs in name and RunTime.
- **Problem 2, the assumed point:** it is still an assumption, and the basis is now stated. The cell 21 result above should be reported in full, not as "cannot settle it". It also deserves a question or finding: the receipts' ElectrodePoint may not be the LFP's location. This bears on the seven outcomes that rest on the point.
- **Open, not affecting conclusions:** the SimTracker default at the time could not be checked (the repository history starts in 2017). The mikkofilter-against-MATLAB comparison is still untested. ModelDB was not read.
- **Claims-file defect to report:** the fig4a-theta-stable criterion cannot fail as written.

## 4. Critical findings

None of the findings is rated `critical`: three are major, four minor, and five carry no severity. Nothing in the outputs calls for a critical rating. The possible mismatch between the receipts' ElectrodePoint and the LFP's location (cell 21) is not established. It should be raised as a question or finding, not rated critical on this evidence.
