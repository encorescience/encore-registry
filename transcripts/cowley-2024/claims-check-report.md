The checker line is the same before and after my changes: `claims/cowley-2024.yaml: 36 claims, 36 quotes, 12 statistical values, 0 problems`.

All quotes, sources and statistics match the paper. The counts by line agree with the Methods table, and Supplementary Table 1 confirms that LC31 has two driver lines.

**Changes, by claim**
- **fig1gh-mean-change-prediction**: I removed "among others" from the statement. The legend reports P < 0.002 only for forward velocity and sine song.
- **extfig3d-ko-vs-do-nok-runs**: the legend doesn't say that "outperformed" means a significant test. A higher mean R2 is now a second reading.
- **fig1f-behaviour-prediction**: Extended Data Figure 3c shows one R2 per LC type, so the mean of those per-type values is added as a reading beside pooled frames.
- **fig2-artificial-responses**: the paper doesn't say how response size is measured. The peak or mean minus the pre-stimulus baseline is now marked as a choice.
- **extfig8d-linear-mapping**: the 0.1 margin for "similar" is now marked as a choice.
- **fig4-single-inactivation-small, fig4e-pslow-all-but-two, fig4d-size-forward-sufficient-necessary**: the 0.30 cut was presented as the paper's. Figure 5a uses 0.30 only as the cut for a unit's contribution in the cumulative inactivation, so here it is now marked as a choice. For fig4d I also added the Methods' normalization (dividing by the change with all units inactivated) as a reading; the criterion had left it out.
- **fig4bc-clip-contributors**: the criterion read the paper's "clipped to 1" as "no negative contribution", which the paper doesn't say. Both readings are now named and run: the literal one (the change is set to 1) and the other (the change is set to 0).
- **fig4f-simple-stimuli-contributors**: the statement said LC12 contributes nothing only for the vary-size sequence. It now covers all the simple sequences, as the paper says and as the criterion already tested.
- **fig5bc-connectome-sharing**: the criterion said the 538 presynaptic and 956 postsynaptic partner types are counted over all 57 LC types. The Methods don't say whether that is over the 57 or the 28, so both are now readings.

**Still open (recorded in `checks`)**
- The paper's untrained networks share each run's starting weights, which are not released. The untrained comparison in fig2e and extfig8b therefore uses fresh starting weights and stays a variant.
- fig4e takes the vary-rotation sequence from the paper's code. I did not read the code to confirm it.
- The noise-corrected R2 (ref. 59) and the d' (ref. 58) are not spelled out in the text, and there is no reference list. The author has to take them from the cited papers.
- Two findings have no claim, and neither is a main finding:
  - The Figure 3g examples for LC11 and LPLC2 are too loosely defined to write a criterion for.
  - The Extended Data Figure 7a,b comparison uses another study's data on females, which isn't in this dataset.

**Ready:** yes. The checks entry is appended with `ready: true`. Only `claims/cowley-2024.yaml` was changed, and nothing is committed or pushed.
