**Verifier report, round 1: Tanmy, Wang & Lu (2026), DANDI:002058 0.261204.1934**

The claims file has 26 claims. The notebook tests 24 and marks 2 as blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-percent-change-consistent | reproduced | Cell 13 finds all three example ROIs, with every Table 1 peak matched to within 1 AU. The % change of the means is NMDA 57.0/58.2 (61.3±6.1), AMPA 19.7/19.9 (19.9±2.0) and DHPG 10.6 (10.4±1.0). The per-cell NMDA baselines do not equal Table 1's, but the result stays within tolerance. |
| fig1h-ap5-blocks-nmda | reproduced | Cell 15: in 4 of 4 recordings the AP5 amplitude is below half the NMDA amplitude (reading a). Reading (b) holds in 3 of 4; sub-24-013-1 has a ratio of 0.44. The window measure is biased toward a block (problem 3). |
| fig1j-nmda-amplitude | reproduced (only under D1b as implemented) | Cell 17, D1b: 33.0/19.3/1.7, all within tolerance; Kruskal-Wallis p<1e-4; order holds. Under D1a, P7 26.3 and P14 13.4 fall outside, which would make it partially reproduced. The D1b match rests on an untested proxy (problem 2). |
| fig1k-nmda-area | partially_reproduced | Cell 21: no reading puts all three means within tolerance. D1a gives P7 73.4 (in), P14 25.3 and P21 9.4 (out). D1b gives P7 100.8 (out), P14 41.2 and P21 2.2 (in). Order and Kruskal-Wallis p<0.05 hold under every reading. |
| fig1-nmda-p7-p14-area-not-amplitude | partially_reproduced | Cell 23. The amplitude part holds: Dunn p 0.15–0.34, not significant. The area part fails: Dunn p 0.076–0.14. The omnibus test is Kruskal-Wallis, so both D5 readings give Dunn; the significant Tukey p (0.007–0.012) is not a valid reading here (problem 4). |
| fig2b-dnqx-blocks-ampa | reproduced | Cell 25: ratios 0.006–0.42, so 4 of 4 meet reading (a) and 2 of 4 meet (b). Same caveat as problem 3. |
| fig2d-ampa-amplitude | not_reproduced | Cell 27: P7 is 12.2 (D1a) or 15.7 (D1b) against 23.0±4.0, and P7 is below P14 under every reading. The omnibus p (0.001) comes from P14>P21; P7–P21 is not significant (Dunn 0.20–0.33). There is no decline from P7 to count as partial. |
| fig2e-ampa-area | not_reproduced | Cell 29: no reading puts all three means within tolerance, and P7<P14 under every reading. Kruskal-Wallis p≈0.001 again reflects only P14>P21. |
| fig2-ampa-pairwise | partially_reproduced | Cell 31. P14–P21 is significant by Dunn for both amplitude and area. P7–P21 is not, for either measure (Dunn ≥0.14). The P7–P14 absence holds, but the data show an increase from P7 to P14, not a modest decline. Two of the four required comparisons hold. |
| fig2-ampa-residual-p21 | reproduced (uninformative) | Cell 33: the P21 AMPA mean (6.1 or 10.0) exceeds the P21 NMDA mean (3.1 or 1.7); Wilcoxon p=6.6e-4. The test cannot fail, though (problem 5). |
| fig3b-mglur-antagonists-block-dhpg | blocked (metadata_insufficient) | No file name, Prism title or asset metadata names LY367385 or MPEP. I checked the asset paths and the metadata of all 44 DHPG assets myself. A partial test is possible only by assumption (problem 13). |
| fig3d-dhpg-amplitude | partially_reproduced | Cell 37, D1a: P7 7.5 and P21 1.6 are within tolerance; P14 5.2 is outside 7.3±1.0. Order holds; ANOVA p=0.014 (the paper gives <0.0001). Under D1b the order fails. |
| fig3e-dhpg-area | partially_reproduced | Cell 39, D1a: Kruskal-Wallis p 0.005–0.02 with order. P21 (3.1–3.3) is always outside 1.30±0.26. With the dedup unit no mean is within tolerance. |
| fig3-dhpg-p7-to-p14 | reproduced (D1a only) | Cell 41, D1a: P14<P7 for both measures; P21/P7 is 0.15–0.22, below 0.25. Under D1b, P14>P7, so the claim fails there. P7–P14 post hoc: Dunn p=1.0, Tukey 0.35–0.98. |
| fig4-relative-contributions | not_reproduced | Cell 43: three of the four conditions hold in every variant. The P14 NMDA–AMPA "comparable" check fails in every main unit (for example 13.4±2.1 against 18.5±3.6). It passes only for D1b area with P13 counted as P14, which is not one of the paper's groups. The criterion gives partial only when all conditions hold for one measure. |
| ampa-declines-less-than-nmda-dhpg | reproduced | Cell 45: the AMPA P21/P7 ratio is the largest under every reading and unit, for both amplitude and area. The ratio values are off; for example D1a amplitude gives 0.118/0.497/0.215 against 0.083/0.40/0.18. The AMPA ratio is helped by the low AMPA P7 mean. |
| fig5b-ap-probability-no-age-difference | partially_reproduced | Cell 67: no omnibus test is significant, per frequency or pooled, at any AP width or train choice, so the absence holds. The mean is 70–76% at widths 0.05 and 0.1 ms, outside 50±5; only 0.2 ms gives 52–60%. P7 is about 87–94% against P14 at about 48–55%, and the two-way variant shows an age effect (p=0.001). Cell counts are 26/22/13 against 29/20/16. Train recovery is suspect (problem 1). |
| fig5-ap-probability-bimodal | not_reproduced | Cell 69, main 0.1 ms width: 0.62 of cells are above 50%, outside 0.45–0.55. Bimodality (0.80) and cells above 100% (33) do hold. Only the 0.2 ms variant gives 0.54. Problem 1 applies. |
| fig5c-frequency-dependence | reproduced (fragile) | Cell 55: the mean rises from 10 to 50 and 10 to 100 Hz in every unit. Saturation reading (b) holds at P7 (0.57 dedup with n=7; 0.63 deposited). It fails over all ages (0.39/0.43), and reading (a) fails everywhere. |
| table3-synaptic-10hz | not_reproduced | Cell 49: amplitude is not significant (Kruskal-Wallis 0.07–0.38) against the paper's p<0.0001. Most means are outside tolerance. The P21 value of 0.68–0.77 supports the 0.8 misprint reading. |
| table3-synaptic-50hz | not_reproduced | Cell 51: no unit matches both significances. Dedup gives amplitude not significant; deposited gives area significant. P7 amplitude is 4.5 or 7.8 against 9.7. |
| table3-synaptic-100hz | not_reproduced | Cell 53: both significances are inverted in both units (amplitude p 0.046/0.004, area 0.07). P7 amplitude is 8.1 or 9.3 against 14.6±2. |
| fig5-synaptic-developmental-decline | partially_reproduced | Cell 57: 4 of 6 series (dedup) or 5 of 6 (deposited) follow the order. P7–P21 Dunn is significant in 1 or 3 of 6. |
| fig6-gaba-glycine-neonatal | not_reproduced | Cell 61: the D1a amplitude order P1>P2>P3>P7 holds, but no omnibus or P1–P3 or P1–P7 post hoc is significant (all p≥0.06). N is 4/7/6/3 against 6/6/8/5. |
| fig6de-gaba-glycine-regression | not_reproduced | Cell 63: R ranges from −0.18 to −0.41, all p≥0.075, against −0.616 and −0.732. |
| agonist-spike-probability | blocked (metadata_insufficient) | The asset metadata of the 10 whole-cell files holds only session names; the API exposes no agonist label. I could not check the embedded AxoGraph file names without streaming the files. |

No claim involves a selection with a chance level.

### B. Problems

1. **[affects a conclusion]** `tanmy.chart_events`: events more than 1 ms apart are counted separately. The train rate test then drops or relabels trains when the AP follows the stimulus artifact by 1 ms or more, a typical latency for midline stimulation. In synthetic tests with latency 1.0–2.5 ms:
   - 10 and 100 Hz trains of a reliably firing cell are discarded.
   - 50 Hz trains are relabelled 100 Hz, with the probability halved to 0.5.
   - Partial firers (rate 1.3–2× nominal) are also rejected.
   
   This can bias fig5b (mean, age comparison) and fig5-bimodal. The notebook does not report the latencies or the rejected event groups.
2. **[affects a conclusion]** `tanmy.baseline_value('pre')`: D1b is not the claims file's reading (mean of the frames before drug onset). It is the mean of 5 frames ending at the minimum within 40 frames before the peak. PRE_WIN and N_ONSET are the author's own choices and were not varied. On a clean synthetic response (true 20%) it gives 17.4%, because the window starts inside slow rises. fig1j is reproduced only under this reading, and fig3d, fig3e and fig3-dhpg flip between readings.
3. **[affects a conclusion]** Cells 15 and 25 (`window_amp`): the antagonist amplitude is the maximum over the window's own first value, while the agonist amplitude is taken from the first frame of the full trace. If a window starts on the decaying agonist response, the amplitude is about 0 by construction (synthetic: 0.0). No drug times exist, the windows start at 4–18.5 min, and nothing shows what the trace does just before them. The bias favours the "block" outcome of fig1h and fig2b.
4. **[affects a conclusion]** Cell 23 (and 31, 41): Tukey p is shown next to Dunn even where the omnibus test is Kruskal-Wallis, so D5 reading (b) also prescribes Dunn. The significant Tukey p for the NMDA P7–P14 area must not be read as a valid reading.
5. **[affects a conclusion]** Cell 33: the claims file's one-sample test against 0 cannot fail. Amplitude is max − baseline, which is ≥0 by construction, and noise alone gives about 1.4–1.6% (synthetic). P21 NMDA would also "remain detectable". This is a flaw in the claims-file criterion, reported here, not corrected.
6. **[affects a conclusion]** Cell 3: one bath trace has a frame interval of 1.0 min instead of 0.05, probably an x column in frames. Its pct_min area would be 20× too large. Its file and group are not printed.
7. **[does not affect a conclusion]** Cell 47: the stimulation dedup drops every copy of a window shared by files of the same age. The bath dedup in cell 11 keeps one copy. This cuts P7 at 50 and 100 Hz from 19 to 8. Means stay far outside tolerance in both units.
8. **[does not affect a conclusion]** Cells 3, 5–8: there is substantial copy contamination in the authors' Prism projects:
   - identical traces filed under different agonists or ages;
   - 26 stimulation windows shared across 28 files, one in 6 files spanning P7 to P21;
   - only 99 of 189 trace lengths match their file's movie;
   - inconsistent subject_ids.
   
   Dedup handles the visible duplicates. It cannot establish that the remaining traces belong to their files, and no measure comes from the movies.
9. **[does not affect a conclusion]** Cell 21: area units pct_min were added beyond the claims file's three readings. This is justified (the Prism x columns are in minutes) and stated. None of the three claims-file readings matches the P7 value, so nothing changes. The computed areas were never compared with the authors' Prism `totalArea`, even though `parse_prism` reads it.
10. **[does not affect a conclusion]** `tanmy.area`: the docstring says that with 'pre' the run starts no earlier than the onset frame. The code does not do this.
11. **[does not affect a conclusion]** Cell 13: the per-cell Table 1 NMDA baselines (34109, …) match neither D1 reading (first frame 35252, …). The paper's baseline frame is therefore neither reading, but the result stays within tolerance.
12. **[does not affect a conclusion]** fig4 "comparable": `|diff| ≤ min(SEM)` is a correct literal reading of "within each other's SEM range".
13. **[does not affect a conclusion]** Cell 35: three DHPG files with "only" sheets were flagged but not inspected. The bath files with 400–600-frame movies (the Methods' 30-min agonist-plus-antagonist protocol) are not listed by agonist. These could support a labelled-by-assumption partial test of fig3b.

### C. What I could not check

- **Area function against the authors' values.** I could not confirm the area computation against the authors' own areas. Needed: a per-file table of computed area and peak against Prism `totalArea` and `peakY`, for the same sheet.
- **The dt=1.0 bath trace (problem 6).** Needed: its path, agonist, group and area.
- **Whole-cell train recovery (problem 1).** Needed:
  - a histogram of artifact-to-AP latency;
  - the count and rates of 4–6 s event groups rejected by the rate test;
  - per-cell train counts by frequency.
- **D1b robustness (problem 2).** Needed: fig1j, fig2d and fig3d means with PRE_WIN and N_ONSET varied (for example 20/40/80 and 1/5/10).
- **Antagonist windows (problem 3).** Needed: the full 30-min traces with the AP5 and DNQX windows overlaid, plus the trace level just before each window.
- **fig3b.** Needed: the sheet titles and frame counts of the DHPG files with long movies or "only" sheets.
- **agonist-spike-probability.** I could not confirm the absence of agonist labels inside the AxoGraph source names without streaming the files. Needed: a printed list of all `original_name`s.
