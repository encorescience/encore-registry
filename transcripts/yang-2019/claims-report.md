I wrote `claims/yang-2019.yaml`. The quote checker passes it: 33 claims, 33 quotes, 45 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC7233001). It has the main text, Methods and figure legends, plus the supplementary .docx, which holds Supplementary Table 1 and the legends of Supplementary Figures 1 to 5. Nothing the claims needed was missing. There was no PDF and I read no figures. The paper links no code: it names only its own Igor Pro macros and the SpAcAn tool, so no code was read.

**Claims:** 33, all with quotes and none inferred. 22 have statistics, 32 have criteria and 16 have expected values. Tolerances are the paper's stated SDs. Where an SD is larger than the mean (for example −1.76 ± 4.28 mV), the direction of the change and the paper's test decide the claim. The dataset's archive record also names three other papers from the same lab, so which experiments it holds, including whether it has morphology or staining, is left for the author to find. Each cell's CC or CT class has to come from the dataset's labels or reconstructions, never from its ACh response, which would make the claims circular.

**Details the paper leaves open, with the readings named:**
- **Wilcoxon sidedness:** the paper never says. Its printed exact p-values mix both kinds: 0.0078 (n=7), 0.156 (n=5), 6.1e-5 (n=14) and 0.0002 (n=12) are only possible one-sided, while 0.188 (n=5) and 0.0781 (n=7) are two-sided. The readings are exact two-sided and exact one-sided. With n = 5, a two-sided exact test cannot reach P < 0.05, so for those claims a normal approximation is added as a third reading. Absence claims use the sidedness that the printed p-value shows, where it can be told.
- **Control and ACh windows:** the readings are the steady-state mean against the peak change.
- **Hill fits for the EC50s:** a fit to the mean at each concentration, the mean of per-cell fits, or one fit to all points pooled.
- **Figure 1G,H Mann–Whitney comparisons:** response amplitudes without against with the antagonist, or the percentage remaining against 100%.
- **Morphology sample:** the legend gives 21 CC and 54 CT cells; the text gives 31 and 74.
- **CV and failure rate:** the text and Supplementary Table 1 name different significant changes (the table marks the CC–CC failure rate but not the CC–interneuron CV). Both sets are readings.
- **Synaptic kinetics:** the text says ACh does not affect them, but Supplementary Table 1 marks the CC–CC rise time at P < 0.01. Rise time, latency and decay are not defined, so the usual definitions from the cited Feldmeyer et al. 1999 are used.
- **Intrinsic properties:** the current for the spike train is not stated. The readings are the first step with at least 11 spikes, or rheobase +100 pA.
- **Figure 2D correlation:** Spearman or Pearson, with no coefficient given.
- **"In all connections" (Figure 6):** a pooled test, or every connection changing in the stated direction.
- **Figure 7C:** which comparison is starred.
- **Supplementary Figure 4:** which pair of conditions gives P < 0.05.
- **Mixed-up text:**
  - The paper says tropicamide "increased" the PPR, but its numbers show a decrease; the claim follows the numbers.
  - For the CT DHβE comparison the text gives P < 0.05 and the Figure 4E legend P < 0.01; the text's bound is used.
- **Thresholds I set myself:** the paper gives none for these, and each is labelled in its criterion as a choice made here. They cover persistence and monophasic responses, recovery under tropicamide, and the single pair in Supplementary Figure 5.

**Stated without data:** three findings have no n, data or test in the paper: that atropine has no effect on CT mEPSC frequency, and that pirenzepine and MLA have no effect on CT synapses. Each is judged by the Methods' paired test on whatever cells the dataset holds for that condition.
