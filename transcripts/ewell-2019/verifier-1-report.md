The claims file is not in the directory. Neither are `docs/protocol.md`, the page in `docs/archives/`, or the attempt record. I therefore checked the analysis against the paper's text and against the claim quotes, criteria and tolerances the notebook prints. I could not check the M1 to M6 and O1 to O14 notes, or whether the claims file misreads the paper. Outcomes that depend on an unseen criterion are marked †.

## A. Outcomes

The 24 tested claims are counted from the notebook, because the claims file is missing.

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-amplitude-variability † | partially_reproduced | The CVs match (0.31 and 0.51; paper 0.3 and 0.5). The paper's unpaired t-test gives p = 0.065 (paper 0.04) with 11 epileptic sessions instead of 12. It is below 0.05 in one of five windows, and the rank-sum test in four of five (cell 15). If the criterion covers only the CVs, this is reproduced. |
| fig1s2b-no-hfo-in-radiatum † | partially_reproduced | Radiatum detections are near zero in 9 of 12 sessions but frequent in session 6 (80/86), 14 (17/40) and 15 (55/129). Overall that is 159/813, or 20% (same threshold, fraction 0.88, cell 17). The threshold is borrowed from the cell layer. |
| fig1s2cd-simulated-artifacts † | partially_reproduced | Oscillations do appear after filtering. No artifact is detected with 0.23 to 2 s traces, but most are at 10 s, and 76 to 100% are when the recording's own threshold is used (cell 19). The result depends on a trace length the paper does not give. |
| fig2ab-two-event-clusters | reproduced | The default kernel gives one control peak and two epileptic peaks, each epileptic peak inside one of the paper's interquartile ranges (cell 21). Lighter smoothing gives 3 or 4 epileptic peaks. |
| fig2ce-ripple-like-overlap † | partially_reproduced | Frequency (182.9 Hz) and the control values pass. The envelope is 279.4 μV against a printed upper limit of 279.2 μV (cell 23). 350 of 1616 events are missing. |
| fig2ce-phfo-values | reproduced | 243.8 Hz and 533.8 μV are both within tolerance (cell 23). |
| fig2df-roc-phfo | reproduced | AUC is 0.965 for frequency and 0.853 for envelope. Both exceed the paper's 0.8 level, and the network agrees (cell 26). |
| fig2df-roc-ripple-like | reproduced | AUC is 0.443 and 0.491, and 0.57 to 0.65 with the network, all below 0.8 (cell 27). Single rats range from 0.23 to 0.74. |
| fig2s1d-both-types-each-rat | reproduced | Every epileptic rat has at least two sessions with both types (cell 29). |
| fig3a-phfo-all-speeds | reproduced | Median 4.8 against 0.84 cm/s, Tukey p ≈ 0, with events in every speed bin (cells 31, 55). |
| fig3a-ripple-like-immobility | partially_reproduced | Ripple-like events occur mostly at low speed (median 0.34 cm/s; paper 0.5). The stated lack of a difference from controls fails: p = 0.0006, and 0.0001 to 0.04 across variants (cell 31). See problem 2. |
| fig3d-speed-unchanged-around-phfo † | reproduced | Changes are 0.42 and -0.04 cm/s, which round to the paper's 0 and 0. n = 222 against 231 (cell 33). |
| Figure 4C (id not shown) | reproduced | 32/35, 91.4%, under all readings (cell 35). |
| fig4d-fewer-ripple-like-modulated | reproduced | 59/127, chi2 = 22.54, p = 2.06e-6. My recomputation agrees (cell 37). |
| fig4e-sparser-in-phfo | reproduced | 34/153 = 22.2%, within 18.9 to 23.1% and below 46% (cell 39). |
| fig5d-distinct-subnetworks | reproduced | 59.7, 11.9 and 28.4% (cell 41). |
| fig6c-fewer-active-neurons | reproduced | 73/177 against 30/35, chi2 = 23.1, p = 1.5e-6 (cell 43). |
| fig6d-lower-spatial-information † | partially_reproduced | The direction and test hold (p = 1.4e-7), and the epileptic median of 0.54 passes. The control median is 1.91, outside 1.53 to 1.87, under the printed criterion. Three of the four other ways of choosing a map pass (cell 45). |
| fig6e-information-by-modulation | reproduced | H = 59.7 (paper 59.1). Both epileptic groups are below control, also with one value per neuron (cell 47). |
| fig6f-stability-by-modulation | reproduced | Both groups are lower. H = 80.2 against 66.2 in the paper, unexplained (cell 48). |
| fig6g-dispersion-by-modulation | reproduced | Both groups are more dispersed. H = 50.0 against 53.0 (cell 49). |
| fig6efg-similar-across-event-types | reproduced | The smallest p is 0.695 and the medians are close (cell 51). |
| fig7d-no-difference-with-phfos | reproduced | Medians 0.53 and 0.49, p = 0.99 (cell 53). |
| fig7d-epileptic-below-control | reproduced | H = 87.4, p = 1.1e-19 and n = 93, 83, 59 match the paper (cell 53). |

**Blocked claims (14, by the notebook's table).** I agree with `data_missing` for all of them. Dryad's API lists one version with two files: the 187 MB zip, whose MD5 matches the helper's, and a 6 KB README. For the zip's contents I rely on the field lists in cell 10.

| Blocked claims | Could any part be tested? |
|---|---|
| Foraging speed; 3B rates; Figure 6 time per bin | No. Speeds exist only around events, so they are a biased sample. Event counts by speed exist, but not the time spent at each speed. |
| 3D theta power (two); 3 supplement 1C and 1E | No. Only 250 ms of LFP exists on each side of an event, and the theta windows reach 2 s. |
| 4 supplement 1C, 1D, 1F | No. No waveforms or cluster quality fields are listed. |
| 7C | Only the number of qualifying periods: 10 in CA1 plus 1 in the CA3 session, against 11. |
| 7F, 7G, 7H | Only the selection: 21 maps, 14 [8, 20] spikes, an exact match to the paper. The information change cannot be computed without positions. |

## B. Problems

1. **[affects a conclusion]** Claims file absent. Every criterion, tolerance and M/O citation is taken from the notebook or `phfo.py` and is unverified.
2. **[affects a conclusion]** Cell 31, "Bound". This is not a bound.
   - Placing all 54 missing events at the top reverses the rank difference. From the printed ranks it goes from +112 to about -63, so p = 0.081 describes ripple-like events being faster than controls.
   - p is not monotone in the missing speeds. On synthetic data built from the printed quartiles and bin counts, all 54 events at 3 to 5 cm/s gave p ≈ 0.75 to 0.81.
   - A mix that gave quartiles of 0.23, 0.50 and 2.8 (paper 0.2, 0.5 and 3.1) gave p ≈ 0.18.
   - The missing CA3 session could therefore fully explain the paper's "n.s.". Any conclusion that it could only barely do so is wrong. The failure on the deposited data stands.
3. **[affects a conclusion]** Cells 9, 13 and 23. The paper's event totals include session 13, which the README excludes as CA3, and the true session 6 sleep2, which is overwritten by a copy of sleep1.
   - This removes 350 ripple-like and 61 pHFO events.
   - The ripple-like envelope misses tolerance by 0.2 μV, so that outcome depends on the gap. No run with the copied period kept is shown.
4. **[affects a conclusion]** Cell 17. The radiatum threshold comes from the cell layer. This is stated and varied, but not validated.
   - Events are not restricted to large radiatum spikes, which the claim is about. In sessions 5 and 12 the radiatum spike is smaller than the cell layer spike.
   - The cell does not separate filter ringing from real radiatum oscillations in sessions 6, 14 and 15.
5. **[affects a conclusion]** Cell 19. In short traces the artifact inflates the mean and SD used to detect it, so zero detections there is weak evidence. A statistic from a full 10 min recording would be close to reading (b), where artifacts are detected.
6. **[affects a conclusion]** Cell 45. The criterion's way of choosing a map is an inference from the legend of Figure 6C. "Mean over maps" (1.77, p = 2.9e-8) and "highest mean rate" (1.65, p = 2.6e-8) are closer to the paper's 1.7 and 3.0e-8.
7. **[does not affect a conclusion]** `detect` uses the deposited code's 10 ms merge and 6 ms minimum duration. The Methods' 5-point window and 6 ms merge were not run for the two Figure 1 supplement 2 claims. In cell 4, the 5-sample window was tried at one onset offset only.
8. **[does not affect a conclusion]** Cell 23. k-means depends on its start: two of ten random starts gave 41 pHFOs instead of 815. The authors' hand-picked centroids are not deposited. Readings (a) and (b) of O5 are identical here because the maxima are the same.
9. **[does not affect a conclusion]** Cell 26. Features are standardized over training and test events together. The leakage is trivial for one unlabelled feature.
10. **[does not affect a conclusion]** Cells 15, 31 and 37 to 53. Events, maps and neurons are pooled over few rats, as in the paper. Control neurons come from three rats, not four. Cells 47 to 49 give a per-neuron check, but no test accounts for rat.
11. **[does not affect a conclusion]** Cell 4. The inclusion rule disagrees with the stored flag in 3.3% of events, unexplained.
12. **[does not affect a conclusion]** Cell 41. The paper says 59 neurons were modulated by at least one type; the notebook finds 67 (40 + 8 + 19). The percentages match only with 67, and the notebook does not mention this.
13. **[does not affect a conclusion]** Cell 34. The Figure 4C claim has no id or quoted text, unlike the others.

**Helper checks that passed on synthetic inputs:**
- `signed_rank` equals SciPy, exact and with ties.
- `kruskal_tukey` has a 5.2% family-wise error rate under the null.
- `chi2_shares` returns the paper's values.
- `modulation` and `auc` behave as expected.
- `bandpass` meets its stated bands.
- `detect` finds an inserted 200 Hz burst and nothing in noise.

## C. Not checked

- **Claims file and protocol:** criteria, tolerances, ids, M/O notes and any misreading of the paper. This needs `claims/ewell-2019.yaml` and `docs/protocol.md`.
- **Deposited code and README:** the parameters attributed to `detectHFO.m`, `bp.m` and the README. Printing those files in the notebook would settle this.
- **Zip contents:** cell 10 lists only `.mat` base names. A full file listing would confirm the blocked claims.
- **Session 6 sensitivity:** cell 23 medians with the copied period kept.
- **Missing speeds:** cell 31 p-values over a range of speeds for the 54 missing events, including sets that match the paper's quartiles.
- **Radiatum detections:** example raw and filtered radiatum traces from sessions 6, 14 and 15, and rates by radiatum spike size.
- **Figure 6F:** group medians and n beside the paper's Figure 6 source data, to locate the gap between H = 80.2 and 66.2.
- **Origin of deposited values:** event detection, information and sparsity cannot be rederived without continuous LFP and occupancy. Matches on those show agreement with the authors' processed values only.
