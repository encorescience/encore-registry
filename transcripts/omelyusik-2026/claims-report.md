I wrote `claims/omelyusik-2026.yaml` with 56 claims. It is not committed.

**Text and code read**
- **Paper:** the PubMed Central full text (PMC13143355), including Methods, tables and figure legends.
- **Supplement:** the docx, with its SI Methods, Figures S1 to S18 (images opened, except S2) and Tables S1 and S2.
- **Code:** `FT-bursting-WM` at `ba9ab09` and the package it requires, `burst_toolbox`, at `bc43e00`.
- **Exposure to data:** listing the notebooks also printed the first rows of their LFP and power tables. I made no use of them and did not open the stored figure outputs. From the archive I read only the title and description.

**Counts**

| | Claims |
|---|---|
| Quote | 56 of 56 |
| Criterion | 56 of 56 |
| Statistics | 40 |
| Expected values | 16 |

**Quote check:** there are 0 problems when the main text and text extracted from the supplement are checked together. Against the main `.txt` alone, the checker reports 15 problems: 9 quotes and 6 p-values. All 15 are supplement-only and match there. The second reader will need the docx extracted to text.

**Where the Methods and the code disagree** (Methods are the main result, code is the variant)
- **Cluster test:** the published code passes its null distributions with windows and permutations swapped, which is not the Maris and Oostenveld test the Methods cite. The code's threshold quantile also changed after the paper (0.95 to 0.975).
- **Filter order:** 5 in the Methods, 6 in the code.

**Details left open, with the readings named**
- **Broadband-modulated channels:** three readings of what the SD is taken over and how stimulus power is summarised.
- **Mixed models (GLME):** reference coding (the MATLAB default) or effects coding. The response distribution of the behavioural models is also open.
- **Spearman correlations:** the time span, which channels are counted, and which are averaged.
- **Trial-by-trial burst rate:** where the delay ends, and how bursts crossing a period border are counted.
- **Directed phase lag index (dPLI):** wrapped phase difference (the cited method) or raw unwrapped difference (the code).
- **Rayleigh test:** Bonferroni over pairs, or over pairs times 4500 as in the code.
- **Phase-burst coupling (PBC):** the baseline for correct against incorrect trials, and the ranking behind the top 20%.
- **Phase locking within RMTG:** ordered pairs (166, as printed) or distinct pairs (83).
- **Mutual information:** two estimators named, but neither can reach the roughly 1.5 bits shown in Figure S12. This claim may end up blocked as underspecified.
- **Behaviour:** whether percentages cover all trials or only those kept for analysis.
- **Mean RMTG beta burst rate (0.04):** over the delay or the whole trial.
- **No measure or threshold in the paper:** I chose one for the "parallel" burst rates (S8b), the short-window correlations (S5) and the scaling with number correct (S16). Each criterion says so.

**Missing or inconsistent in the paper**
- **Main figures:** no PDF was supplied, so I did not see the images of Figures 1 to 5. No claim depended on them alone.
- **Missouri RMTG correlation:** the Results give r = -0.008 in 8 of 14 channels and call it "opposite". Figure S15c gives r = -0.04 in 8 of 12 and calls it anticorrelated. Both values are named as readings.
- **Subject count:** the paper has 14 subjects including MU7, while the archive describes 13. The three MU7 claims, and part of the per-patient PBC claim, may not be testable.
