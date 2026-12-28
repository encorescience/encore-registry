**Round 1 verification report, Yasar et al. 2024 (doi:10.1038/s41467-024-49226-9), Zenodo record 11236154**

There are 40 claims in the claims file; the notebook tests 26 and blocks 14. My tally for the 26 is 15 reproduced, 7 partially reproduced and 4 not reproduced.

Cell 44 still contained the author's results for two claims, fig5c-silent-then-reactivated and interareal-ensembles-silent-for-weeks. I saw them, so my outcomes for those two are not fully blind. I based them on cells 42 and 43.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2b-impedance-in-vitro | reproduced | Cell 13: 53.78 ± 16.07 kOhm, n = 243, against 54 ± 16 and 243. |
| fig2b-broken-channels | reproduced | Cell 13: 4 of 256 (1.56%), and 9 uncoated. |
| fig4c-impedance-rat1 | reproduced | Cell 15: medians 257.5, 262.0 and 313.0 match exactly. IQRs are 294, 453 and 437, and n is 184, 181 and 185. |
| fig4c-impedance-rat2 | reproduced | Cell 15: medians, IQRs and n all match under the code's rule. The variant that drops every outlier also stays within tolerance. |
| fig4c-impedance-course | partially_reproduced | Cell 16: all three conditions hold in Rat 2. In Rat 1 condition (3) fails on day 92 only (1.379 against 1.34). |
| suppfig7b-impedance-phase | reproduced | Cell 18: -12.5 to -10.0 degrees in Rat 1 and -17.0 to -11.0 in Rat 2. No session is outside -19 to -7. |
| suppfig4b-isi-single-vs-multi | reproduced (Rat 2 only) | Cell 20: medians 0.190% and 1.473%, p = 3.6e-40, on 420 of 790 clusters. Part of the difference is built in by the 2% limit, but it persists against multi-units at or below 2% (p = 2e-22). |
| fig4d-yield-cortex | partially_reproduced (Rat 2 only) | Cell 22: weeks 4 and 8 are within 10%. Week 1 (1.624 against 1.41) and week 12 (1.060 against 1.50) are outside. The pooled two-rat value cannot be formed. |
| fig4d-yield-hippocampus | reproduced (Rat 2 only) | Cell 22: 0.847, 0.895, 0.782 and 0.734 are all within 10%. They cover 124 of the 249 contacts. |
| fig4e-tracking-durations | partially_reproduced (Rat 2 only) | Cell 24, reading (a): 37.1, 62.9 and 89.0% are within tolerance, and 16.7% at three months is just outside 19.1 ± 1.91. Reading (b) also misses two months. |
| fig4f-mouse-units-tracked | reproduced | Cell 26: units with spans of 277 and 257 days exist, using days from the session labels. |
| suppfig9d-mouse-tracking-durations | reproduced | Cell 26, reading (a): 25.4, 15.5, 9.9, 5.6 and 1.4%, all exact. |
| suppfig9a-mouse-impedance | reproduced | Cell 28: the five contact counts match and both readings hold. |
| suppfig9c-mouse-snr | reproduced | Cells 28 and 29: session means are 5.23 to 13.68, inside 4.7 to 15.2. The slope is not different from 0 (p = 0.64). |
| fig4g-neuron-density | not_reproduced | Cell 33: the ring's own pixels, as the Methods describe, give -11.6 to -15.6% over five seeds. The sign is opposite to +10.9%. Only the code's swapped indices give about +10%. |
| fig4g-no-glial-reaction | not_reproduced | Cell 34: KS p is at most 8.5e-07 for IBA-1 and 1.4e-30 for GFAP. p is also below 0.05 with swapped pixels, normalised values, 40000 pixels and the deposited samples. The fluorescence is not raised near the tract (GFAP is lower), so what fails is the paper's "no difference" test. |
| fig5a-ensemble-counts | partially_reproduced | Cell 36: 34 eigenvalues exceed the bound in Rat 2, a count made from spikes. The paper gives 45 for Rat #2 and 34 for Rat #1, so the literal criterion fails for Rat 2. The number 34 is recovered with the rat labels exchanged. The 45 is only a stored matrix size. |
| fig5a-ensemble-composition | not_reproduced | Cell 38: 18 and 6 under (a), 36 and 15 under (b), against 11 and 3. "All members" is the strictest share and already gives 18, so no share threshold gives 11. |
| fig5b-member-firing | reproduced | Cell 40: 20028 events. All six means are within the stated s.d. and p is 9.56e-08, 9.33e-07 and 9.09e-10. IL has two members and fails with neurons as samples (p = 0.40). |
| fig5c-silent-then-reactivated | partially_reproduced | Cell 42: three ensembles show one silent session with all members detectable. None shows two in a row. |
| interareal-ensembles-silent-for-weeks | reproduced, under reading (a) only | Cell 43: four inter-areal ensembles have gaps of 16, 16, 24 and 28 days. Under (b) there are none, so silence cannot be separated from lost units. |
| fig5d-ensemble-vs-neuron-lifetime | reproduced | Cell 46: medians 4.0 and 24.0 days, rank-sum p = 1.39e-12. |
| fig5e-swr-activation | not_reproduced (Rat 2 only) | Cell 48: 0 of 34 ensembles pass reading (a), and the largest is 0.88 s.d. Rat 1's 45 ensembles cannot be tested (see problem 2). |
| fig5f-activation-short-vs-long | reproduced | Cell 50, reading (a): 26.47 against 0.781, threshold 18.93 days, p = 0.0027, n = 5 and 9. The short-lived group is selected for high activation. Under (b), the text's wording, there is no difference (p = 0.46). |
| fig5f-lifetime-high-vs-low | partially_reproduced | Cell 51, reading (a): 5.5 against 33.5 days, p = 0.0045, n = 6 and 8. The mean + s.d. threshold is 9.35, not 2.9. |
| fig5f-composition | partially_reproduced | Cell 53: 83.3% and the 5, 3 and 1 counts match. One of the five short-lived, high-activation ensembles is not purely hippocampal (Rat 2 ensemble 8, 8 of 9 members). |
| silent-contacts | blocked, data_missing | No LFP or raw signal. Cell 3 only restates the code's list for Rat 2 (15 of 256, 5.9%), which the criterion says is not a test. |
| fig3a-high-snr-units | blocked, data_missing | No noise level or raw signal. Mean waveforms pooled over sessions exist for Rat 2, so only amplitudes could be compared. |
| fig3a-cell-attached | blocked, data_missing | The polarity test needs LFP. Parts could be tested (see problem 4). |
| fig3a-laminar-order | blocked, data_missing | No LFP in the record. |
| fig3a-rsc-tuning | blocked, data_missing | No head direction. The theta half was explored in cell 55. |
| suppfig4a-snr-single-vs-multi, fig4d-snr-over-weeks | blocked, data_missing | No SNR or noise level for either rat. |
| snr-vs-state-of-the-art | blocked, data_missing | There is no rat SNR. The mouse SNR is not the claimed quantity. |
| suppfig4c-distance-single-vs-multi | blocked, data_missing | No spike-level principal components. |
| suppfig5a-waveform-correlation, suppfig5b-smd, per-unit-stability | blocked, data_missing | The only waveforms are one mean per cluster, on one contact, over all sessions (cell 7). |
| supptable1-insertion-success | blocked, data_missing | No insertion trial data. The table itself is only in the supplement. |
| fig1a-footprint | blocked, methods_underspecified | The glue and shuttle areas are not printed. The paper gives only the fibre section (7 × 2.4 um, 16.8 um²) and mesh figures of 600 um and 72% fill. |

I checked the live Zenodo record. It has one version and 20 files, and their names, sizes and MD5s match cell 3. No file holds raw recordings, LFP, position, rat SNR or insertion trials.

## B. Problems

1. **[affects a conclusion]** Rat 1 is missing from fig4d-yield-cortex, fig4d-yield-hippocampus, fig4e-tracking-durations and suppfig4b-isi-single-vs-multi (cells 20, 22, 24). The paper's values pool two rats, so the outcomes describe Rat 2 alone. The three-month miss in cell 24 is weak evidence: 35 of 210 does not differ from 19.1% (my binomial test, p = 0.43).
2. **[affects a conclusion]** fig5e-swr-activation, cell 48. The criterion needs two ensembles out of 79, but only 34 could be tested. Rat 1 holds the two strongest ripple-activated ensembles in the code's ripple selection (33.4 and 30.9, cell 53).
   - The outcome also depends on the reading. Three ensembles pass over the code's selected ripples, and 15 of 34 exceed their mean by 3 s.e.m.
   - The negative result applies to Rat 2 under reading (a), not to the paper's general sentence.
3. **[affects a conclusion]** Cell 36. The Results' rat labels appear exchanged relative to Figure 4 and the deposit: rat2 has days 24, 59 and 90 but 34 ensembles. The claims file lists no such discrepancy under D1 to D6, so a literal reading marks a matching count as a failure.
4. **[does not affect a conclusion]** fig3a-cell-attached is blocked without its testable parts. `waveform` (41 × 422) could show whether an RSC single unit has a positive main peak near 441 uV. `rat2_impedances.csv` could show whether an RSC contact reads 7.88 MOhm, which the criterion asks to be reported if the data hold it. The rat is not named, so a negative result would not be decisive.
5. **[does not affect a conclusion]** Cell 44 was not stripped of its results. The table in cell 0 gives only tested or blocked status.
6. **[does not affect a conclusion]** Cells 31 to 34 support the not_reproduced outcomes for histology.
   - The script's line lies on the visible track, while the swapped pixels come from a distant part of the slice.
   - The deposited samples match the swapped pixels in all 20 rings, so the published Nissl figure was not measured at the tract.
   - The deposited GFAP samples give -1.7%, not the printed +0.8%. Their KS p values (3.2e-07 and 5.2e-07) are not 0.33 and 0.99.
7. **[does not affect a conclusion]** Cell 50. The printed 2.9 equals the mean activation (2.92), not mean + s.d. (9.35). The claims file takes the paper's label at face value. The notebook prints both numbers without saying so in the cells I have.
8. **[does not affect a conclusion]** Cell 46. The printed p of 1.41e-10 comes from the paired signed-rank test, not the rank-sum test the paper names. Both are significant.
9. **[does not affect a conclusion]** Cell 40. The IL p value is 9.33e-07 against the printed 9.33e-08, probably a misprint. The t-test treats 7 bins smoothed over about 90 ms as independent, and members help define the events, so p is not a fair measure of evidence.
10. **[does not affect a conclusion]** `active_sessions` assigns a bin that starts exactly on a session boundary to the earlier session (confirmed on synthetic input). Smoothing across boundaries can also carry activity into the next session. The medians, thresholds and group sizes match the paper, so lifetimes are probably computed as the authors did. The gap counts in cell 42 were not tested for this.
11. **[does not affect a conclusion]** Cell 11 finds 190 ripple pairs with centres within 20 ms, and 19.3% of centres outside their own interval. No analysis was repeated without duplicates.
12. **[does not affect a conclusion]** Cell 8. The mouse columns for 8/21/2020 and 9/4/2020 are identical, so one is wrong. Day 24 is the reference in reading (b) of suppfig9a-mouse-impedance, but reading (a) does not use it.
13. **[does not affect a conclusion]** Cell 16. The stability bound comes from the paper's own drift. Rat 2 passes although its later medians rise steadily (rho 0.93, p = 3e-08). A pass there does not show stability.
14. **[does not affect a conclusion]** fig1a-footprint has no cell. The criterion asks for the Discussion's 32.5 ratio as a variant, and it is not reported.
15. **[does not affect a conclusion]** Cell 55. The peak-frequency measure for theta is the author's own and is stated as such. The best autocorrelogram is noisy, with no clear theta rhythm by eye.
16. **[does not affect a conclusion]** Coverage of the claims file. The Abstract says some inter-areal ensembles have "months-long lifetimes", and no claim tests this. Cell 51 shows a longest lifetime of 61 days.

**Helper tests.** On synthetic inputs, `tracking_days`, `span_days`, `silent_gaps`, `presence`, `isi_violations`, `event_response` and `rings` behaved as documented. Ring distances were correct to the micrometre, and the response peak fell at the event. The notebook's own checks of `otsu_members`, `activation` and `lowess_matrix` against stored variables are exact or near machine precision. I found no train/test leakage issue, as nothing is fitted and then evaluated.

## C. What I could not check

- **Agreement with the authors' code.** The repository was not among my materials, so `TO_DELETE_RAT2`, the tract line, the kernel and the ripple selection rest on the claims file and `ufte.py`. Quoting the relevant code lines in the notebook would settle this.
- **Bin-to-session assignment.** Printing the bin starts and session edges of both rats, and the gap counts with boundary bins dropped, would settle problem 10.
- **Silent versus undetected ensembles.** For the four gaps of 14 days or more, the lowest share of detectable members in each silent session would show how much the result depends on lost units.
- **Cell-attached unit.** A table of RSC single units with waveform polarity, amplitude and contact impedance would allow the partial test in problem 4.
- **Duplicate ripples.** Cells 48 to 53 repeated with ripples within 20 ms merged would show whether they matter.
- **Rat 1.** Its ripple values cannot be compared with 2 s.d. of its trace, and its ensemble count, yields, tracking durations and interval violations cannot be recomputed. The record has no spikes, weights or full trace for this rat.
- **Journal Source Data and Supplementary Data.** The paper and the Zenodo description say these hold the remaining figure data. They are not in the record or in my materials. They might open some blocked claims, notably the SNR, Mahalanobis distance, correlation and SMD ones.
