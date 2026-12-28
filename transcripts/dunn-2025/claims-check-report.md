The checker now prints: `claims/dunn-2025.yaml: 29 claims, 29 quotes, 31 statistical values, 0 problems`. Before my changes it passed with 28 claims and 0 problems.

I also cloned the paper's code at commit 98016334 to check what the claims say about it.

**Changes, by claim**
- **rev-headswing-internalized** (added): the paper finds that the headswing oscillation keeps going during reversals, at lower magnitude, and grows again toward the end of the reversal (Results, "Internalized headswing oscillation…", paragraphs 1 and 2). The memory mechanism rests on this, and it had no claim. The paper reports no test for it, so the criterion uses the paper's sine-fit amplitudes and marks the tests it uses as choices.
- **fig2d-command-complex**: the rule "6 of 8 locomotion classes among the top 12" does not come from the paper. It is now marked as a choice.
- **fig2f-headswing-complex**: the paper says "12+ neurons" and the criterion counted classes. It now counts both classes and individual neurons, and either one is enough. The "top three" rule for SMDV is marked as a choice.
- **fig3h-phase-biases-turn**: the code reads the phase from a table smoothed with a Butterworth low-pass filter, while the decoders use a box-smoothed table. Both smoothings are now named and run.
- **fig3i-decode-at-stim**: Table S2 calls set 4 "at REV onset", but in the code its features come from before stimulation onset. I confirmed this in the code, so the expected value 0.135 belongs to the listed features whatever the set is called. I also noted that the coded cross-validation runs without feature scaling.
- **fig6c-model-nesting**: the code shifts the k = 0 durations by +0.5 before the KS test, and the paper does not describe this. The test is now run with and without the shift.

**Checked and kept**
- fig5l: the file's reading of the Figure S6A table gives p = 0.358, matching the printed 0.35. The other layout gives p = 0.0002.
- The Figure 3I/3J set names, the Figure 3H regression and the Figure 4 amplitude measure all match the code.
- Quotes, p-values, n and tolerances agree with the text and Table S2.

**Still open**
- Figure 1B gives two different statistics: 77.32 in the legend and 124.14 in Table S2. The claim accepts either. The paper does not say how the turn angle is measured.
- The paper and code leave several methods open: the sine-fit windows and bounds, the Figure 5K exponential, the Figure 3H phase estimate, the halt labels, and which trials make up Figure S4A. The criteria name these as readings, and those claims' outcomes rest on them.
- Many criteria depend on the paper's manual curation tables (Zenodo 17353307) or its halt/continue dictionary. Each names a reading without them, which may give a different set of trials.

**Ready:** yes. The `checks` entry is recorded with `ready: true`. Only `claims/dunn-2025.yaml` was changed; nothing is committed.
