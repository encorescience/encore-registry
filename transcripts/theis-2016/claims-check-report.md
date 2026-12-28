I checked `claims/theis-2016.yaml` against the paper. It is ready for an attempt, with the open points below.

**Checker:** after my changes it reports `claims/theis-2016.yaml: 24 claims, 24 quotes, 12 statistical values, 0 problems`. Before them it found 23 claims and 0 problems.

**Changes, by claim**
- **stm-correlation-improvement:** the statement now says SI08 and PP13 are the STM's "two closest competitors", as the quoted sentence does.
- **fig3-stm-best-fine-bins:** the "in particular for small bin widths" part must now hold on all four datasets to count as reproduced, and on two or three for partial. The paper cites all of Figure 3, and the earlier "at least three" came from nowhere.
- **fig3-vp10-fine-bins:** a wrong cross-reference now reads "same section, paragraph 4".
- **fig4-nn-marginal-gain:** I rewrote the rule for the two hidden-layer sizes in plain terms. Figure 4 shows one network and doesn't give its size, so both sizes are run and a reading must hold for at least one. The intended outcome is unchanged.
- **stm-insensitive-k-m:** the source now points to the paragraph after the STM equation, since paragraph counts around the equations are unclear in the text.
- **fig8b-simulated-performance:** the statement says OD13 and VP09 were "the weakest on real data", but nothing checked it. It is now reported from the fig2a values, and the claim depends on fig2a-stm-best-correlation. I also marked "top three" as this file's own reading of "among the top-performing".
- **Header:** I added that information gain is in bits per bin in the Methods and bits per second in the code. I cloned the paper's code (c2s, commit 9f12398) and its other statements about the code hold.
- **New claim `supervised-among-best`:** covers the Discussion's finding that two of the three best algorithms are supervised, which had no claim. Its criterion names the readings for how results are pooled across datasets and which measure ranks the algorithms.

**Still open**
- **Sign of the AUC difference (figs1-auc-similar):** the paper doesn't say which way it is taken. The verdict doesn't depend on it, because it only asks whether both intervals include 0.
- **Figures I couldn't read:** which algorithms appear in Figures 6, 7, S5 and S6, and the significance markers in Figures 2 to 8, remain unknown. The supplement PDF could not be opened as images here either.
- **Simulated data (fig8b, fig8c):** these claims use data simulated from the paper's model, which no `data` value describes. They keep the default, and their criteria say so.
- **Figure 1 observations:** remarks on single example cells (YF06 noisy, VP10 and PP13 missing single spikes) have no claim.

**Ready:** yes. A `checks` entry with `ready: true` lists these changes and open points. Nothing was committed.
