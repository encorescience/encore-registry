The checker passes after my edits: `claims/ramachandran-2022.yaml: 23 claims, 23 quotes, 9 statistical values, 0 problems`. The prompt's path `paper/<text>.txt` didn't exist; the paper is at `paper/10.1088-1741-2552-ac889f.txt`.

**Changes, by claim**
- **fig3a-psth-shape:** the 10 ms bin was called a standard choice that can't affect the result. The paper gives no bin width, and the width can change whether the quiet period shows, so 5, 10 and 20 ms are now each run.
- **fig3b-sham-no-increase:**
  - I extended the quote with "..." to cover the outlier neurons and the majority with no change, which the statement relies on.
  - I dropped the requirement that the median be at or below 0, since the paper doesn't say that much; the median is now reported.
  - The paper doesn't define an outlier. Besides the 1st-percentile rule, I added a second reading, the standard box-plot rule on the Figure 3B quartiles.
  - "Majority with no significant change" is now marked as not judged, because the paper never defines a significant change for one neuron.
- **fig3c-increase-duration and fig4ce-correlation-duration:** the expected 15 ± 7 min gave 8 to 22 min. Widening 10 to 20 min by 10% of each bound gives 9 to 22, so the value is now 15.5 ± 6.5.
- **fig4ce-correlation-duration:** the paper doesn't say when a change ends, and the claim gave only one rule. I added a second, "back to the pre-ultrasound mean", matching fig3c.
- **fig4a-100hz-highest:** the claim required both the highest mean and the highest median, which is more than "significantly higher" says. It now accepts a higher mean or a higher median.
- **fig4b-significant-change-ratio:** the paper doesn't say how sessions were combined. Both readings are now named: pairs pooled over sessions, or the mean of per-session fractions.
- **fig4-mixed-changes:** the paper's sentence comes before it defines significant changes. So "all pair changes" is a valid reading, not just a variant. Both are now readings, with a note that this one tests little.

**Still open** (recorded under `checks`)
- **large-correlation-change-with-firing-change:** the paper never defines a significant firing change for a neuron. Its two readings are analogies to other thresholds in the paper, so any result there rests on an assumption.
- **Shared methods (file header):** the text doesn't settle these:
  - the significance level;
  - which comparisons the Bonferroni correction covers;
  - the Figure 1B layer boundaries (no PDF was supplied);
  - the conflict between "thirty sessions analyzed" and the 60 ultrasound plus 30 sham sessions in the Methods.
- **No claim added:** two side remarks in the Discussion have no test behind them. One is that sham shows more and larger decreases; the other is that neurons whose correlation rose and neurons whose correlation fell both showed excitation.

Every main finding has a claim, and all of them come from this paper.

**Ready:** yes. The checks entry has `ready: true`. The file is not committed.
