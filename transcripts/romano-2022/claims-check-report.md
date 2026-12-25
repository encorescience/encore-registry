I checked the 22 claims against the paper and made nine corrections. The file is ready for an attempt.

**Checker:** `claims/romano-2022.yaml: 22 claims, 22 quotes, 5 statistical values, 0 problems`. I got the same result before and after my edits.

**Changes, by claim:**
- **fig1b-in-phase-at-high-coherence:** the criterion limited the phase to 3 to 30 Hz, but the Figure 1B legend names no frequency band. That band is now an open choice, with readings 3 to 30 Hz or all frequencies. The bins started at -π, which put zero on a bin edge, so "the bin holding zero" meant nothing. The bins are now centred on zero.
- **fig1f-coherence-zscore-counts:** the criterion said the Methods use the Figure S1B shuffle for Figures 1 to 4. They only say CS times were shuffled for those figures, and S1B describes the shuffle for Figure 2. I reworded it.
- **fig2e-crosscorr-zscore-counts:** reading (b) used "the five windows centred on the CS". The 25 ms windows have an edge at the CS, so no five windows are centred on it. Reading (b) now runs as -50 to +75 ms and as -75 to +50 ms.
- **fig2g-symmetry-change-after-cs:** the criterion took "maximum change" as the largest absolute change without saying the legend leaves this open. I added the largest positive change as a second reading. I also named the open question of what time a change between two windows gets (their shared edge, or the centre of the later window). That choice decides whether a change across the CS counts as after it.
- **fig3-subset-larger-faster-protractions:** "a subset" was set to at least one cell. That threshold is the file's choice, not the paper's, and it is now marked as fixed here.
- **fig4-cells-with-three-issr-groups:** under the Methods reading of the middle group (within 1 SD), it overlaps the low and high groups between 0.5 and 1 SD. The criterion now says such protractions count in both.
- **figs6-cnn-bidirectional-around-cs:** the fixed window of 0 to 50 ms after the CS ignored the Figure S6A legend, which says the nuclei modulation starts before the CS. I added -50 to +50 ms as a second reading and stated the 10 ms bins.
- **fig7-contralateral-projections:** the criterion accepted nuclear *or* cortical labeling, but the paper reports both for injections outside medial Crus2. It now requires both.
- **figs7-glutamatergic-contralateral:** the statement had dropped the paper's hedge "likely". I restored it.

Every statistic is a result rather than a counting threshold. The expected values and tolerances match the paper. Each of the paper's main findings has a claim (the Highlights, symmetry, the spatial map, the effect of simple spike rate, the nuclei neurons, the optogenetics and the tracing). No claim comes from outside this paper.

**Still open (logged under `checks`):**
- The paper never defines a whisking epoch, its onset, or what makes an epoch "with CSs". This affects fig1d and the claims built on it, plus fig6. The readings in fig1d borrow numbers from other parts of the paper (200 ms, 500 ms, the 3° protraction threshold). They are labelled as readings, but they are not the paper's.
- Nothing in the paper says which of the archive's 233 units are its 127 Purkinje cells, whether the whisker traces are given separately for left and right, or whether each cell's electrode position is given (needed for fig2h).
- The archive's description does not list the nuclei neuron, optogenetic or tracing data, so those claims probably cannot be tested on this dataset.

As instructed, I changed only `claims/romano-2022.yaml` and did not commit or push.
