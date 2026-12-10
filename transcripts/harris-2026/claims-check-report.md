Checker result: `claims/harris-2026.yaml: 36 claims, 36 quotes, 34 statistical values, 0 problems`. It said 35 claims before I added one.

**Changes, by claim**
- **Header, hierarchy statistics:** the main reading of the group-level permutation p is now two-sided, using absolute values as the code does. Taken literally, the Methods' "greater than" gives p near 1 for the negative taus the paper reports with p < 10^-6 (Fig. 3d, 5b). The Fig. 2e legend also calls the test two-sided. The one-sided form stays as a variant.
- **Sources that were one paragraph off:** fig3d-onset, fig3d-offset, the three fig3f claims, fig3g, fig4b, fig4d, supp16 and supp2 now point at the paragraph that holds the quote.
- **fig2-gamma-depth-hierarchy:** part (3) is now labelled as a reading of "weak correlation".
- **fig3f-lda-pre-offset:** added the Results' "probe-shuffled" null as a third reading next to the legend's and the code's.
- **supp3-task-engagement:** the statement no longer says downward events beat the null, because no sentence in the paper says that; it is now reported only. The active-minus-passive comparison was an untested "separate part" and is now part (2) of the outcome.
- **supp2-offset-theta-frequency:** the 6.5 Hz expected value is now labelled as the highest area median frequency. It had been called a range.
- **supp13-15-band-and-filter-variants:** part (1) had treated the hierarchy tau as the paper's "behavioral correlations", which it is not. That part now rests on decoding accuracy alone. The causal-filter shift is now accepted at 125 ms (Methods) or 150 ms (Supplementary Fig. 15 title).
- **fig6eg-hit-firing-rate:** the timing window for "~90 ms" goes from 60–120 ms, which had no stated reason, to 75–105 ms (one 15 ms bin either side).
- **New claim fig3e-flash-order-parameter:** Figure 3e had no claim. It covers point (iv) in the Results summary, that offset propagation is present without task engagement.

I checked the main code citations against the code at the cited commit (SpatiotemporalMotifs.jl 2acf9b4), and they agree.

**Still open** (recorded in `checks`)
- The Fig. 6g legend says the correction is across units, but the code corrects across time bins. The criterion follows the code.
- The paper reports no test for figure panels 3a, 3b, 3e, 5b and 6a/6b, so the tests used for those claims are standard choices.
- I did not re-read the other code citations or the external packages.

**Ready:** yes. The file is fit for an attempt, and the last entry under `checks` has `ready: true`.
