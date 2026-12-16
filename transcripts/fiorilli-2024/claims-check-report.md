I checked and corrected `claims/fiorilli-2024.yaml`. It is ready for an attempt (`ready: true`). Nothing was committed or pushed.

**Checker:** `claims/fiorilli-2024.yaml: 36 claims, 36 quotes, 59 statistical values, 0 problems` (the same before and after my edits).

All 36 statements, quotes, sources and expected values match the paper, and every main finding in the abstract has a claim. The changes are to criteria, driven mostly by the paper's own printed Z and P values. Those show the proportion z-tests are one-sided, with P equal to the one-tailed p multiplied by the number of comparisons corrected for, and not capped at 1.

**Changes, by claim:**
- **Header:** added how the tests are run and how many comparisons each Bonferroni correction covers: 4 for Figs. 2, 3e and 5f, 8 for Fig. 4c, about 7 for the Fig. 3d HPC value, and 1 (none) for Fig. 10f.
- **fig2d (and fig2c, fig2e):** the reported Z values imply a chance level of about 0.125 for the second after the reward poke. That means a time axis of about 8 s, which rules out the 13 s reading (it gives 0.077). The 8 s reading is now the one taken; the 13 s one is kept as a variant.
- **fig3d light onset:** the choice between spike count and smoothed rate was fixed as a "standard choice" although it could change the outcome; it is now two readings. I added the cell counts the Z values imply (fewer than all single units) as evidence on the open readings.
- **fig3e:** correction over 4 comparisons, settled from all four Z and P pairs.
- **fig4c:** correction over 8 comparisons, settled from three of the four pairs.
- **fig4e:** noted that a chance level of 0.05 fits the Z values.
- **fig5f, fig6a and the claims that reuse their readings:** removed the "correct trials only" reading. Each object is tied to one reward side, so in correct trials object and choice side cannot be told apart.
- **fig7b:** the trial readings now state that same confound.
- **fig7c, fig1e, fig9a:** each had a method choice labelled "standard" that could change the outcome (how isolated significant time bins count, how touch counts are binned, the lick-rate test). Each is now named as open with readings.
- **fig10f:** the text says Bonferroni-corrected, but the printed P values are uncorrected one-sided values. Corrected, PER's P would be 0.075, which is not significant. The claim is now judged at the printed level, with the corrected result reported alongside.

**Still open (recorded in the file):**
- The extent of the Fig. 2 time axis is fixed only through the implied chance levels; the paper never states it.
- One Fig. 4c pair (V2L, Z = 2.22, P = 0.152) fits no correction size.
- The Fig. 3d cell counts are implied, not stated.
- The 620 values behind the t-test in v2l-object-auroc-control (T(618)) are unexplained.
- Supplementary Figs. S1 to S5 were not supplied.

**Not changed:** the paper prints P ≤ 0.001 for tactile trials in fig1d, but the schema has no "≤" option, so it stays recorded as "<".
