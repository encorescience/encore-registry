## A. Outcomes

The claims file has 31 claims. The notebook tests 7, runs 1 without a usable rule, and treats the other 23 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3b-feedback-theta-reduced | partially_reproduced | Cell 17 base: -13.1%, P = .022. The direction and P < .05 hold, but the size is outside 20.8 ± 2.08. It depends on the reading (B1). |
| fig3a-feedforward-theta-unchanged | reproduced | Rule N. Cell 20 base gives P = .336 (+3.8%). Every variant gives P ≥ .288. |
| fig3ab-filter-theta-peaks | partially_reproduced | Cell 22 base: both feedback averages peak in 4 to 9 Hz (8.06 and 8.54 Hz), but in neither case in 4 to 7 Hz. Feedforward control has a 1.7% bump at 6.59 Hz, and feedforward THC has no peak. |
| feedforward-ei-unchanged | reproduced | Rule N. Cell 24 gives P = .236, and .253 and .237 under the two area checks. |
| feedback-ei-increased | partially_reproduced | Cell 26: increase with P = .043 (.032 and .020 in the checks). The size is 0.41 points or 0.43%, against 3.5 ± 0.35. The differences of means (0.83) and medians (1.35) also miss. |
| fig4a-feedforward-gpdm-shapes | reproduced | Cell 28 base: (a) 95.2% of the energy is in bin 1. (b) The highest local maximum is 7.81 Hz, inside 4 to 9 Hz only. (c) Bins 2 to 8 are negative. Part (c) needs a lenient reading (B3). |
| fig4b-feedback-gpdm-shapes | reproduced | Cell 30 base: mode 3 has its trough at 7.81 Hz (8 ± 0.8), and mode 1 has a local maximum at 7.32 Hz, inside 4 to 9 Hz only. The deposited modes agree (7.57 and 7.57 Hz). |
| three-gpdms-sufficient | blocked: methods_underspecified | Cell 32: three modes hold 97.1% (feedforward) and 91.9% (feedback) of the sum of squares. Common rules keep 1 to 6 modes, and the paper gives no rule. |
| mvar-significant-models | blocked: data_missing | The counts 2139 and 707 match exactly (cells 3 and 34). The 1068 models and the 66% cannot be tested, and the criterion turns on the percentage. |
| fig2-example-system | blocked: metadata_insufficient | No session, neuron or model labels. Four of 318 THC feedback filters fit the feedback description (cell 34), which does not identify the example. |
| fig1a-thc-impairs-performance | blocked: data_missing | No behaviour deposited. |
| fig1b-mfr-unchanged, mfr-unchanged-by-epoch-and-cell-type, fig1c-fewer-sample-cells, fig1c-equal-in-ca3-and-ca1, fig1d-cells-lose-sample-firing, theta-rhythmic-cells, fig1e-ca1-theta-reduced, figs2-ca3-theta-reduced, fig1e-reduction-at-5-6-hz | blocked: data_missing | No spike trains or event times deposited. |
| figs3a-sample-cells-behavior-trend, figs3b-ca1-theta-not-related-to-behavior | blocked: data_missing | No spikes or behaviour deposited. |
| thc-fewer-significant-models, thc-fewer-connected-pairs | blocked: data_missing | Only totals per condition exist: 389 against 318 models, and 1151 against 988 pairs. Sessions, insignificant models and recorded pairs are absent. |
| auc-unaltered | blocked: data_missing | No spikes, predictions or AUC values deposited. |
| fig3c-feedforward-ei-behavior-trend, fig3d-feedback-ei-behavior, fig4c-second-feedforward-gpdm-behavior, fig4d-third-feedback-gpdm-behavior | blocked: data_missing | The filters exist, but there are no session labels and no behaviour. |
| figs6-other-feedforward-gpdms, figs6-other-feedback-gpdms | blocked: data_missing | The criterion's correlation needs sessions and behaviour. The strength comparison named as a feedforward variant can be run (B4). |

**Archive check.** I queried the Dryad API. Version 21633 is the only version listed. It holds two files, `THC_Data.mat` (1,653,941 bytes) and `README_for_THC_Data.txt` (994 bytes), and their MD5s equal those in `filters.py`. The metadata's only related work is the article. The notebook is right that the deposit has no spikes, behaviour or labels.

## B. Problems

1. **[affects a conclusion] The fig3b outcome depends on an unspecified spectrum choice (cells 17 and 18, `N_FFT`).**
   - Two transform lengths match the paper's size: 75 points (-19.8%, P = .0003) and 128 points in 4 to 7 Hz (-19.6%, P = .0027). These would be "reproduced".
   - The unnormalised T1 reading gives P = .96, which would be "not reproduced".
   - Cell 18 gives a sound reason for rejecting 75 points: that grid puts the mode 3 trough at 6.67 Hz. It says nothing about 128 points, whose 1.95 Hz grid does show the 7.81 Hz trough but has no point within 3.5 ± 0.35 Hz.
   - I keep "partially reproduced" because Figure 2C supports normalisation and the finer grids converge near -13%. The conclusion must state this dependence.

2. **[affects a conclusion] The "mean removed" peaks in cell 22 are artefacts, and the notebook does not say so.**
   - I ran `spectrum(..., "mean removed")` on a pure decaying exponential with no oscillation. It gave peaks at 2.20, 5.86, 9.52, 12.94, 16.36 and 19.78 Hz.
   - These are nearly the frequencies reported for the feedback filters (2.20, 5.86, 9.52, 13.18, 16.60, 19.78). They come from removing the mean of a 300 ms window.
   - The "in 4-7: True" flags on those four rows are therefore not evidence for fig3ab, and that variant must not be used to call it reproduced.
   - The unnormalised amplitude spectrum also puts all four averages in 4 to 9 Hz (8.06 to 8.54 Hz). Amplitude is the author's addition, not a Block T reading. Under T1 "none" with power, the feedforward peaks are at 9.28 and 9.52 Hz, just outside the band. The conclusion should mention both.

3. **[affects a conclusion] fig4a part (c) depends on how "negative at its start" is read (cell 28).**
   - The first bin of mode 3 is slightly positive in the base (+0.0074) and in the deposited mode (+0.0102). The negative lobe starts at bin 2.
   - Read strictly, (c) fails and the claim is partially reproduced. I accept it because the first bin is tiny beside the lobe (summed area -0.69), and the paper speaks of an initial "phase".
   - The notebook prints the values but does not state which reading it uses.

4. **[does not affect a conclusion] A variant that can be run was left out.** The figs6-other-feedforward-gpdms criterion asks for a Mann-Whitney test of gPDM strength, control against THC. The Results attach P = .76 and .60 to exactly that. Per-filter strengths need only the deposited filters and modes, yet cell 0 lists the claim as data missing without qualification. The outcome stays blocked, but this partial test should be shown.

5. **[does not affect a conclusion] The deposited modes come from the THC filters alone (cell 14).** This contradicts the paper's "all (control and THC)". The notebook reports it correctly, and both sets give the same outcomes for fig4a and fig4b. The unit-norm reading would change both outcomes, but the numerical match to unscaled filters rules it out for the deposited modes.

6. **[does not affect a conclusion] Theta-band support is for 4 to 9 Hz only.** This applies to the feedback averages in fig3ab, to mode 2 in fig4a and to mode 1 in fig4b. In the last two, the spectrum is higher at zero frequency than at the theta peak (ratios 0.35 and about 0.55). The criteria allow this, but "strong theta peak" should be qualified.

7. **[does not affect a conclusion] Mode 1 is plotted upside down (cell 28, `signed`).** The feedforward mode 1 appears with a first bin near -1. Detail G2 in the claims file says the text fixes it as excitatory. The energy and spectrum are unaffected.

8. **[does not affect a conclusion] Filters are treated as independent.** Several filters share a model, and neurons recur across sessions, so the P values are probably too small. This follows the paper's test. Cell 11 says repeats cannot be recognised but does not draw the consequence for P. It matters most for feedback EI, at P = .043.

**Helper checks on synthetic inputs, all passed:**
- `laguerre` matches the standard recurrence to 1e-15.
- `excitatory_index` and `lobes` return the expected values.
- The `compare` ratio interval covered the true value in 95.5% of 400 runs, and its false positive rate was 4.4% in 1000 runs.
- The plain spectrum finds a damped 8 Hz oscillation at 8.30 Hz and no peak in a pure exponential.

Every reported result derives from the loaded files or is a quoted paper value. There is no train and test step, so leakage does not arise. No tested claim has a chance level.

**Claims file against the paper.** I found no misreading that changes a tested claim. Its reading of "Same format and analysis as Fig 1a" as Figure 1E is reasonable and is labelled as a reading.

## C. What I could not check

- **The protocol and the archive notes.** `docs/protocol.md`, `docs/archives/` and the attempt record were not among my files. I could not apply the protocol's rule for method readings that disagree, which bears on B1 and B2. I used the base reading.
- **The paper's figures.** They were not supplied, so I could not compare the spectra of Figures 3 and 4, or mode signs, with the notebook's plots.
- **The numbers on the real data.** I did not download the data or re-run the notebook, as instructed. I checked the code and the printed outputs only.
- **Whether column order carries structure.** The notebook says there are no labels but does not test whether neighbouring columns belong together. A comparison of adjacent-column similarity with a shuffled order would show this.
- **How close the fig3b match is on nearby grids.** A table for transform lengths between 75 and 256, with the grid frequencies inside the band, would show whether the match at 75 and 128 points is a grid effect.
- **gPDM strengths by condition.** Printing the Mann-Whitney results for all six modes would settle B4.
