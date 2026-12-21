I answered all five questions and changed the claims file for each one. `python tools/claims_check.py` reports 22 claims, 22 quotes and 30 statistical values with 0 problems. Nothing is committed or pushed.

The supplement's Materials and Methods and figure legends are already in `paper/10.1126-science.abm1891.txt`, so the checker finds the new supplement quotes. The claims file was first written without the supplement, so I added a note to its header saying it was amended after reading it.

1. **fig2b-theta-trough-gain: changed.** Theta phase now comes from the CA1 stratum oriens channel with the highest theta power, filtered at 6 to 12 Hz and taken at each pulse onset. Pulses go into eight 45-degree bins, split into a trough half and a peak half, as the supplement says. The test is the same as before.
2. **figs11-place-cell-fraction: changed.** The header now uses the supplement's place field rule in place of the buzcode defaults: fields 8.75 to 75 cm wide, peak at least 3 Hz, spatial coherence above 0.7, from maps of times with speed above 1 cm/s. Every place-field claim inherits it. The supplement does not define coherence, so the header names the usual definition (each bin's rate correlated with the mean of its neighbours).
3. **cohort-counts: changed.** Pyramidal cells and interneurons now come from the paper's own classification (fig. S4A), using the cell types deposited with the units. The old rule (first-epoch rate below 5 Hz) is kept only as a fallback, recorded as a deviation. Criteria now say "the sessions with pulse times" instead of "the two sessions". cohort-counts gains a third reading: the sessions the dandiset's description names. 822 cells at 43.3 per session implies 19 sessions.
4. **fig1i-swr-decrease: changed.** Figs. S4D and S11E say only cells that doubled their rate under light ("high light-responsive") went into further analysis, and 611 − 126 = 485 is the n of Fig. 1I. The header now defines that subset, and fig1i, fig2b, fig2e, figs12, fig3c, fig3e to fig3g, fig3h and fig4d use it.
   - fig3c also gets a per-direction reading of its denominator, because 2 × 485 − 553 place fields = 417, the paper's number.
   - fig1e and figs11 still use all 611 responsive cells, as the main text counts them, and fig3a still uses every tested cell.
5. **figs9-excitatory-vs-inhibitory-swr: changed.** The four claims that said they needed methods "in the supplement" now have criteria taken from it:
   - **figs9:** SPW-R fold change of pyramidal cells against interneurons, Kruskal-Wallis test (fig. S9B).
   - **fig3h:** single-neuron Max Corr position decoder with 70/30 lap splits.
   - **fig4ef:** the PCA/ICA assembly method, with non-partner pairs as chance.
   - **fig4gh:** Bayesian replay decoding with 1000 circular shuffles.

   Where the supplement leaves a choice open, each criterion names the one it makes. Two are guesses, not settled by the paper: the replay criterion counts an event as significant above the 95th percentile of its shuffles and uses sessions by direction as the Friedman blocks.
