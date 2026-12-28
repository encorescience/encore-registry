I wrote `claims/kroon-2019.yaml`, and the quote checker passes it: 27 claims, 27 quotes, 24 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record, the open access JATS copy from Europe PMC (PMC6637283): main text, Table 1, figure legends and Methods. The paper mentions no supplementary material, there was no PDF, and it links no code (analysis was custom Matlab, statistics in Prism 7). The flattened text drops the figure labels, so I matched each legend to its figure (1 to 5) by content. The Results, the Methods and the Figure 5 legend letter the evoked EPSC panels differently (5G to 5J against 5H to 5J); I followed the legend and said so in the opening comment.

**Claims.**
- 27 claims, all with quotes and none inferred.
- 17 have statistics, 25 have criteria and 8 have expected values.
- 4 use outside data (`data: elsewhere`): the GRM1/GRM5 expression claims for Figures 2H, 3G, 4D and 5C rest on the Allen Institute human single-nucleus RNA-seq data (Hodge et al. 2018). The paper does not say which release it used.
- The last claim is the authors' overall conclusion, judged on the eight claims it depends on.
- The dataset is described as current-step recordings of L1 and L2/3 interneurons, used to classify them. The paper uses such step responses only to identify cell types, so most claims (the responses to DHPG, the drug used to activate the receptors) may not be testable on it. That is for the author to find.

**Details the paper leaves open, and the readings named:**
1. **Pre, DHPG and Post windows:** (a) the last 5 min of baseline, the 5 min of DHPG and the 5 min after it; (b) the same with Post as the last 5 min recorded.
2. **Event detection:** no threshold is given. A standard detector is used and its settings reported.
3. **Rise and decay time:** 10 to 90% rise with a single exponential decay; or 20 to 80% rise with time to 37% of peak.
4. **Membrane time constant:** how it was measured is not stated. Readings are an exponential fit to a small hyperpolarizing step, or to the responses at the start and end of the session.
5. **Martinotti cell depolarization and fast-spiking cell membrane potential:** averaging windows of 30 s or 60 s.
6. **Figure 2F, connected pair:** the value the Mann-Whitney test compares, either the post-event minimum or the voltage at the time of the average peak. Jitter is read as the standard deviation of latencies. The 5 ms baseline and 20 ms window are a standard choice.
7. **L1 holding current shift:** more than 3 standard deviations of baseline, or more than 10 pA.
8. **"Transiently increased sEPSCs" (6 of 14 cells):** the whole DHPG window, or the 1-min bin of highest frequency.
9. **Figure 5G:** the legend says frequency, but the Discussion suggests amplitude. Both are run.
10. **Evoked EPSC baseline:** the last 5 min, or the whole stable baseline.
11. **Fast-spiking correlation:** whether the increase in IPSP frequency is a difference or a ratio. The difference is used and the ratio is a variant.
12. **Allen data:** what counts as "strong", "rarely" and "virtually all" (fraction of nuclei with any expression, and median CPM), and which layers the cells come from.

**Missing from the paper.**
- Sample sizes for the Figure 1, 3D and 5G tests are given only through the degrees of freedom (6, 11 and 13 cells).
- The tests in Figures 2F and 4G have no stated windows or measure beyond what is listed above.
- No figure values could be read, since there was no PDF.
