**A. Outcomes** (37 claims in `barzo-2025.yaml`. The notebook tests 26 and blocks 11.)

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-cohort | blocked (data_missing) | The archive holds 457 recordings from 98 patients. That is exactly the Table 1 per-group cell set (cell 20), not the 498-cell, 109-patient cohort. Patients come out at 98 against 109 ± 10.9, and 5 group counts fall outside tolerance. Applied strictly the criterion gives not_reproduced, but the shortfall is cells that were never deposited, not a contradiction. |
| fig1s1-patient-metadata | blocked (data_missing) | The 98 deposited patients each match a Supplementary file 1 row (98/98, cell 22). Supplementary file 1 itself has 64 F / 45 M. The missing 11 patients make the dandiset counts fail: F 57, parietal 15–16, and middle adulthood has 9 shunt against 8 tumor. |
| fig1e-soma-depth | blocked (data_missing) | Confirmed on the API: 457 NWB files, variableMeasured lists only CurrentClampSeries and CurrentClampStimulusSeries, no relatedResource, and no sibling dandiset turns up in a search. |
| table1-sample-sizes | reproduced | 457 cells, 98 patients (99 ± 9.9), and all 7 Table 1 group counts exact (cell 24). The 331 set, the mean Rs and the Table 2 counts are untestable (O10), as the criterion allows. |
| fig2-subthreshold-kruskal | reproduced | Kruskal-Wallis p ≤ 3.6e-5 for every reading of all four features (cell 26). |
| fig2a-resting-vm-infant | partially_reproduced | The infant mean is the least negative under every reading. Infant differs from at most 5 of 6 groups (vrest_mean, unadjusted); early childhood p=0.077 (cell 29). |
| resting-vm-shift-before-40 | reproduced | Infant is the least negative and young adulthood the most negative of the five groups, both within tolerance, under all readings (cell 31). |
| fig2b-input-resistance | reproduced | Under all readings infant has the highest mean, the infant to early childhood drop is the largest, and Dunn p ≤ 6e-5 (cell 33). |
| fig2c-tau | partially_reproduced | Infant is highest and differs from 6/6 groups under every reading. The criterion also requires the means to be within Table 1 tolerance, and no reading manages that (best 5/7; O3a 1/7, O3b 0/7; cell 35). |
| fig2d-sag-ratio | reproduced | Under sag_a or sag_b with reading (a), infant, late adulthood is highest; Dunn p=9.4e-5 unadjusted, 0.002 Bonferroni (cell 37). |
| sag-increase-with-age | reproduced (rests on O4 a) | Passes under sag_a with exactly the one allowed inversion. Fails under sag_b (2 inversions) and sag_c (late adulthood not highest) (cell 39). |
| aging-rin-tau-increase | reproduced | Middle and late adulthood Rin exceed young adulthood, and late adulthood tau exceeds young adulthood, under all readings (cell 41). |
| figs2-2-infant-first-year | reproduced | Resting Vm, Rin and tau all p < 2e-7 between the first and second half-year. The split is only 4 against 2 patients (cell 43). |
| fig3-suprathreshold-kruskal | reproduced | All four features p < 1e-6, on the O10 set and on the rs_est ≤ 30 variant (cell 45). |
| fig3a-rheobase | reproduced | Adolescence is highest and infant lowest. Dunn p 1e-15 and 5.4e-4 (Bonferroni 0.011). Ratios 2.91 and 1.46, both within tolerance (cell 47). |
| fig3b-ap-half-width | reproduced | Infant is highest; 6/6 childhood against adulthood pairs significant under reading (a) (cell 49). |
| fig3c-ap-upstroke | reproduced | Infant is lowest and differs from 6/6 groups under both O9 readings (cell 51). The infant mean (297) is outside tolerance, which the criterion does not judge. |
| fig3d-ap-amplitude | reproduced | Part 1: infant lowest, 6/6 pairs. Part 2(a): young against late adulthood p=4.9e-4, older group lower (cell 53). |
| fig3f-umap-infant-separate | partially_reproduced | In reading (a), 38 of 72 infant cells form a separate island in every seed, and all 38 come from patients under 0.5 y. The other 34 infant cells sit among the older groups (plot in cell 55; infant neighbour share 0.58 against a chance level of 0.158). |
| fig4b-fi-slope-no-difference | not_reproduced (rests on cell set) | On the O10 set p=0.012 under O7a and 2e-6 under O7b. On the rs_est ≤ 30 variant, O7a gives p=0.078 with all 7 means in tolerance (cell 57). |
| fig4c-first-ap-latency | not_reproduced (rests on cell set) | On the O10 set late childhood (170 ms) is above infant (161 ms), so "infant highest" fails. Kruskal-Wallis and infant against late adulthood both hold. On the variant all three conditions hold (cell 59). |
| fig4d-adaptation | not_reproduced (rests on cell set) | O10 set: under O8a p=0.011 but late childhood has the lowest mean; under O8b p=0.14. The variant with O8a meets the criterion (p=0.0016, early childhood lowest) (cell 61). |
| depth-control | blocked (data_missing) | No soma depth in the archive (see fig1e). |
| pathology-control-passive | reproduced (rests on O3 b) | With tau_b, no infancy to middle adulthood test is significant apart from the allowed young adulthood tau, and shunt tau is lower in young (p=0.007) and late (p=0.0009) adulthood. Under tau_a only part 1 holds (young adulthood p=0.197) (cell 63). |
| pathology-control-active | not_reproduced | Part 1: 5 of 41 extra within-group tests significant, against at most 3 allowed. Part 2: 4/8 named exceptions hold (5/8 under any reading), against at least 6 required (cell 65). |
| pathology-control-morphology | blocked (data_missing) | No reconstructions in the archive. |
| sex-control-passive | not_reproduced | Adolescence resting Vm t-test p=0.33; late childhood Rin p=0.063 (cell 67). |
| sex-control-active | partially_reproduced | 5/10 hold on the main readings, 6/10 under any reading; the partial band is 4–7 (cell 69). |
| sex-control-morphology | blocked (data_missing) | No reconstructions. |
| fig5-morphology-no-change | blocked (data_missing) | No reconstructions. |
| fig5h-apical-terminal-length | blocked (data_missing) | No reconstructions. |
| fig6b-spine-density | blocked (data_missing) | No spine labels. |
| supp2-spine-counts | blocked (data_missing) | No spine labels. |
| fig6-spine-types-older | blocked (data_missing) | No spine labels. |
| fig6-spine-types-infant | blocked (data_missing) | No spine labels. |
| figs6-1-spine-density-per-cell | blocked (data_missing) | No spine labels. |
| burst-firing-fraction | reproduced (rests on assumption) | First ISI under 10 ms: 13.1% under reading (a) and 7.7% under reading (b), both within 10 ± 5 (cell 71). The burst definition is the claims file's, not the paper's. |

For the 11 claims the notebook blocks, I checked the archive directly. No part of any of them can be tested from DANDI:001281.

**B. Problems**

1. [affects a conclusion] Cell 18 (`AP` against `RS30`) and cells 45–71: the claims on the 331-cell set run on all 457 cells (O10). That set includes the high-Rs cells the paper excluded. The outcomes of fig4b, fig4c and fig4d reverse between the O10 set and the rs_est ≤ 30 variant, and the notebook never says which set decides. The variant is not the paper's set either: 308 cells, infant 38 against 51, and `rs_est` is the voltage 0.1–0.3 ms after onset, which depends on sampling rate and filtering.
2. [affects a conclusion] `cell_features`: the traces are not bridge-balanced (cell 12). The claims-file readings O3(a) and O4 therefore include the electrode drop. In a synthetic test with Rm 100 MΩ, Rs 25 MΩ and a true tau of 10 ms, `tau_a` returned 7.7 ms and `tau_c` 9.8 ms. This explains the tau means failing tolerance in fig2c and the low sag_a values. It also makes sag-increase-with-age fragile, since it passes by exactly one allowed inversion. Rs-corrected readings are mostly reported as variants (`tau_c`, `rin_d`); no Rs-corrected sag was computed. The claims file's O2 to O4 do not anticipate unbalanced traces.
3. [does not affect a conclusion] `cell_features`, `rin_b`: this fits absolute steady-state voltage against current, so baseline drift between sweeps enters the slope. The minimum is −35.9 MΩ (cell 4) and nothing screens it out.
4. [does not affect a conclusion] `cell_features`: the 63% crossing for `tau_a` is found on a trailing 1 ms running mean, which adds about 0.5 ms.
5. [does not affect a conclusion] Cell 22: the Figure 1-figure supplement 1D region counts (reading b) are never compared. Parietal (15–16 against 19) fails under that reading too.
6. [does not affect a conclusion] Cells 27 and 45: on patient means the four subthreshold Kruskal-Wallis tests give p 0.06–0.13 and up-stroke gives 0.39. The significance therefore depends on treating cells as independent (median 4 and up to 23 cells per patient). M1 fixes cells as the unit, so the outcomes stand.
7. [does not affect a conclusion] Cell 55: the UMAP runs on 457 cells, not 331. The separated infant cluster comes entirely from 4 patients under 0.5 y.
8. [does not affect a conclusion] Cell 63: late childhood has only 2 shunt cells, yet the `rin_b` test there gives p=0.032. Under O2(b), part 1 would fail on that test alone.

I found no place where the claims file misreads the paper. Methods restrict the Rs > 30 MΩ exclusion to the fast AP parameters, but the Results give n=331 for the firing analysis too (paper line 329), so M4 holds.

**C. What I could not check, and the output that would settle it**

- Whether `general/slices`, `experiment_description`, the electrode description or `bias_current` carry soma depth, a break-in Vm (O1a) or Rs. Cell 15 lists the keys but not their contents. Printing these fields for a few files would settle it.
- Whether counting spikes at 0 mV misses small immature APs. Infant AP amplitudes go down to 22 mV, and missed spikes would push rheobase and latency up. Needed: per cell, the number of dV/dt > 20 mV/ms events that never cross 0 mV, by group.
- What drives the 170 ms late childhood latency in fig4c. Needed: the highest latencies with `rs_est`, `step_ms`, `hold`, `rate` and the step increment.
- Group composition of the 61 cells with 10 pA steps, the 5 with 1000 ms steps and the 37 with a holding current. Needed: a cross-tab by group.
- How reliable `rs_est` is. Needed: its distribution by sampling rate, and rin_c − rs_est per cell against Table 1 spread.
- The asterisks in the paper's figure panels. No figure images are available, as the claims file also notes.
