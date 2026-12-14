The claims file is ready for an attempt: the last check entry says `ready: true`. I corrected eight things the paper or Data S1 show were wrong and left three issues open.

**Checker result:** `claims/beinlich-2024.yaml: 54 claims, 54 quotes, 78 statistical values, 41 problems`. All 54 quotes match word for word. The 41 problems are p-values the checker can't find in the text because they come from the Data S1 spreadsheet, not the paper's text. I read each of them against its named sheet, and all 41 are correct.

**Changes, by claim:**
- **Header:** it said the running group in Data S1 has 7 mice. It has 10 (ID23, ID25 and ID26 were missing), as the legend says. I also noted that the whisker-stimulation mice in fig. S15 (FB2311, FB2316 to FB2320) carry the same IDs as the Fig. 2 KX group.
- **figs4-ph-unchanged-by-o2:** the criterion called the follow-up test open and offered a Dunnett reading. Data S1 names it: one-sample t tests per O2 level with Benjamini-Hochberg correction. The degrees of freedom show the test was on per-mouse means (3 mice), not on frames as the criterion said. Rewrote the criterion.
- **figs5-bli-matches-electrode-whisker:** Data S1 says the traces were z-scored, so the divide-by-maximum reading is gone. The claim that the test used the 8-repetition averages doesn't fit the reported degrees of freedom (2, 1176), so which samples were tested is now open, with two readings.
- **figs8b-hypoxic-threshold:** filled in F = 4.949 and added the legend's r² of 0.4 as an expected value. The criterion had left open which fit gives the 20.6% threshold. Data S1's equation for the 10% O2 fit gives −20.5% at a 2 mmHg drop, while the Fig. 1F fit gives −0.3%, so I dropped the Fig. 1F reading.
- **figs10-closer-to-venules:** the legend says awake mice, but Data S1 lists the IDs of the Fig. 2 KX group. Added as an open detail with two readings.
- **figs14d-hyperoxia-raises-po2:** Data S1 means (111.3 and 166.3) make the 55% a difference in points of normalized BLI. The relative increase is 49%. The criterion now names both readings.
- **fig3g-hypercapnia-amplitude, fig3h-hypercapnia-shorter:** added the model's degrees of freedom, (1, 14), from Data S1.
- **figs15-stimulation-like-running:** noted that Data S1 has 1200 values per group, probably per-second means over mice, so the unit the paper tested is open.

**Still open:**
- **figs4:** the recorded statistic is the legend's ANOVA main effect, which is significant. The one-sample tests that actually support "no change" are described in the criterion but not entered as statistics.
- **Text against Data S1:** several pocket numbers in the text disagree with Data S1 (fig. S13D and G, Fig. 4I and J, fig. S14H, Fig. 2I). The claims keep the text's numbers and say where they disagree. The paper's manual curation step can't be repeated, so every pocket result rests on that.
- **fig. S14D:** the legend and Data S1 report different statistics. I kept the legend's.

Every main finding has a claim, and every claim comes from this paper. Only `claims/beinlich-2024.yaml` was changed; nothing is committed.
