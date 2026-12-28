I made five corrections to `claims/sippel-2020.yaml`, and the file is ready for an attempt. The checker's result line, before and after the edits, is `claims/sippel-2020.yaml: 34 claims, 34 quotes, 38 statistical values, 0 problems`. Nothing was committed.

**What holds up as written:**
- **Quotes and sources:** every quote, source and paragraph number points at the right place.
- **Statistics:** all p and r values match the text, and none of them is a unit-counting threshold.
- **Sample sizes:** working back from each r and p, Fig. 5E to 5G pool both groups (20 mice), and Fig. 6B, Fig. 7 and the strategy correlation use the 10 WT mice.
- **Code:** I cloned and read the two linked repositories. What the file says about the SO and spindle detection code (commit e543705) and the coupling code (phac-python v0.0.1, commit 355c2b9) is accurate.
- **Coverage:** every main finding has a claim, and all of them come from this paper.

**Changes, by claim:**
- **fig5c-baseline-density-similar:** the statement said the lower counts "follow from" shorter NREM sleep. The paper only says they were "most likely due to" it, so the statement now carries that hedge.
- **fig3c-fewer-hippocampal-strategies:** the criterion also required KO mice to use all three hippocampus-dependent strategies less, which the Discussion sentence about "the most efficient" strategies does not claim. It now lists two readings: focal search plus direct swimming, or direct swimming alone.
- **fig4e-baseline-arousal-index:** I dropped the reading that divides arousals by the whole 24 h. The Results define the index as the rate of arousals during total sleep time, so the denominator is total sleep time.
- **suppfig1c-swim-speed:** the paper does not define speed. Path length over trial duration is now labelled a standard choice.
- **no-other-sleep-mwm-correlations:** which days the strategy ranking covers now follows the readings in nrem-search-strategy-correlation.

**Still open (recorded under `checks`):**
- **Single-day group test:** the paper never names the test for comparing groups on one water maze day, unadjusted or Bonferroni-adjusted. mwm-day1-similar claims no difference, so if the two readings disagree, its outcome rests on which one is used.
- **WT day 1 strategy ranking:** it is printed as 0.7 ± 0.04. Only 0.07 fits the reported p = 0.333, but the paper never corrects it, so both readings stay.
- **Analysis details the paper leaves open:** which EEG channel, what data the detection thresholds are computed over, the density denominator, how the coupling measure combines NREM stretches, which recording the Fig. 5E to 5G correlations use, and what counts as an arousal. Each has named readings in the claims.
- **no-other-sleep-mwm-correlations:** the paper doesn't list which sleep parameters it tested, so the claim uses a chosen set. It also runs many uncorrected tests, as the paper did.
- **Ki67 counts:** three claims (fig2, fig6a, fig6b) need the histology counts, and the dataset description does not mention them.
