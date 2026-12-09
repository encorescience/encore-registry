I wrote `claims/tanmy-2026.yaml`, and the quote checker finds no problems: 26 claims, 22 quotes, 16 statistical values. Nothing is committed.

**Text read:** the version of record, open-access full text from Europe PMC (PMC13679670). It covers the Methods, Results, the legends of Figures 1 to 7, Tables 1 to 3 and the Discussion. The paper has no supplement. There was no PDF, so I read no figures. The paper links no code ("Code Availability: Not applicable"); the analysis was done in ImageJ and GraphPad Prism.

**Claims:** 26 in all, each with a criterion.
- 22 have quotes; 4 are marked inferred because their numbers appear only in tables (the Table 2 AMPA area and the three frequency rows of Table 3).
- 12 record statistics: the overall ANOVA p-values from Tables 2 and 3, the post hoc results the text states, and the Fig. 6D-E regressions (R = −0.616, p = 0.001 and R = −0.732, p < 0.0001).
- 13 have expected values. Tolerances are the paper's SEMs, or 10% where no spread is given.
- What they cover:
  - the antagonist blocks (AP5, DNQX, LY367385 with MPEP);
  - NMDA, AMPA and DHPG amplitude and area by age, with the pairwise results the text states;
  - the relative contribution of each receptor type at each age (Fig. 4);
  - AMPA declining less than NMDA and DHPG;
  - AP probability not differing with age, and its bimodal spread;
  - how the synaptic response depends on stimulation frequency, and its 10, 50 and 100 Hz values;
  - the GABA/glycine responses in newborn mice and their regression on age;
  - the cell variability in Table 1;
  - the spike counts during agonist application that the paper says are "not shown".

**Details the paper leaves open, with the readings named:**
- **D1, baseline for normalisation:** the first frame, or the mean of the frames before the drug.
- **D2, start and end of a response for the area:** from drug arrival back to baseline, or crossings of baseline plus 2 SD (a standard choice, not from the paper).
- **D3, units of the area:** fractional change × s, % × s, or % × frames. Table 2's values are the check on which one applies.
- **D4, which slice stands for an animal:** the first recorded, or the mean over its slices.
- **D5, normality test and post hoc:**
  - Normality is tested per age group with Kolmogorov–Smirnov, which decides between ANOVA and Kruskal–Wallis.
  - Post hoc is Dunn's throughout (as the Methods say), or Tukey after a parametric ANOVA. Tukey is Prism's usual choice and is not from the paper.
- **D6, which cells form an ROI:** all segmented cells, or only those flagged as used.
- **Per-claim thresholds:**
  - "almost completely abolished": below half, or at most 20%.
  - "saturation at 50 Hz": two readings.
  - "high" AP probability: above 50%.
  - "nearly absent": below 25% of the P7 value.
  - The regression's age: the group day, or each mouse's own day.

**Missing from or inconsistent in the paper:**
- No numbers are printed for Fig. 5B (AP probability) or Fig. 6B-C (GABA/glycine), and the pairwise significance stars could not be read without the PDF.
- Table 3 prints the P21 amplitude at 10 Hz as 8.0 ± 0.2%, which contradicts the text saying responses are weakest at P21. The claim names 8.0 and 0.8 as readings.
- Table 3's own ANOVAs are not significant for the 10 and 50 Hz areas or the 100 Hz amplitude. The text and legend still say the response declines at every frequency; the criterion reports this.
- The NMDA % change in Table 1 (61.3%, one example ROI) is far above the 32.7% P7 group mean in Table 2.
- The paper gives no N for the antagonist experiments, and does not say whether the dataset holds the whole-cell recordings.
