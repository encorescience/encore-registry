I've revised the attempt for every point in the round-1 report and re-run the entry. `python tools/entry.py all entries/neyhart-2026` passes: 0 check errors, 242 s, 1.2 GB peak memory. Nothing is committed.

**The biggest change.** Where the Methods refer to reference 23 (Neyhart et al. 2024) for "full methodological details", I read its Methods (PMC10862699). It fixes three things this paper leaves open, and the notebook now follows it:
- **Runs:** a 0.5 s median filter, runs of at least 1 cm/s for at least 1 s, and runs less than 3 s apart grouped. This finds 414 runs in the rNE + NE-mut scans against the paper's 422. It replaces my own 5 s smoothing, which the verifier rightly said was fitted to the quartile edges.
- **Pupil:** the radius is low-passed at 1 Hz, which I had assumed. The conversion to mm uses the eyelid corners, which the files don't hold, so the 140 px/mm scale stays an assumption. 70 px/mm is now shown for every dilation claim.
- **Wiener λ:** set per scan by standardizing the signal and raising λ until the reconstruction error is 10% of its maximum. I run that value and a decade either side.

**Outcome changes:**
- **fig1d-corrected-run** (partial → reproduced) and **fig2a-regions** (not reproduced → reproduced). Both are marked assumed. The deciding choice is which runs enter the offset traces. The paper's separate onset and offset counts (0.69 and 0.75 ratios) match keeping only runs with 20 s of no running after offset (0.71 and 0.76 here). With that selection the return to baseline holds; with all runs it fails. A finding asks the paper's authors.
- **supp2a-scaling-in-uncorrected:** partial → not reproduced, as the verifier said. No reading satisfies both halves.
- **fig2c-dilation-scaling:** not reproduced → partial, matching the verifier. It is now partial at 140 px/mm too.
- **fig3c-model-correction-run:** reproduced → partial. Under the new run rule the corrected trace dips slightly below baseline at 0.3 s.
- **supp5b-deconvolved-peak-timing:** not reproduced → reproduced, marked assumed. I rebuilt the axon deconvolution: it now runs on the unfiltered native-rate trace, estimates noise and the decay coefficient the way CaImAn does, and uses the noise constraint. A synthetic check is now in the notebook. NE peaks at 44.9 to 52.3% against 23.2% for axons under every setting. CaImAn's default is a two-step decay model (AR(2)); I used a one-step model (AR(1)), stated as an assumption.
- **fig3b, fig5b, fig5cd, supp6:** still blocked, now as `too_large`. The verifier was right that missing held-out marks don't stop retraining. The verifier also reported the 10 intensity-bin traces as missing, but they are in the files under `brightness_binned_fluorescence`. The obstacle is time: one training batch took 1.6 s, so one split takes about 50 minutes for fig3b's four models, 56 for fig5b and 70 for supp6, and the criteria ask for several splits. That timing was done outside the notebook with PyTorch.
- **fig2d-sustained-after-offset:** kept as reproduced; it now holds under both measures and both directions. I recorded the verifier's disagreement.

**Also added or corrected:**
- **supp1b-artifact-depth:** each run now counts once per depth. Growth with depth is now monotonic, so both readings hold.
- **Variants:** every run-based claim is re-run under the raw-speed rule and the old 5 s rule.
- **Fits and dilations:** fits that hit the 200 s bound are flagged. The dilation pattern is also shown with both the rise and the fall clear of the SEM.
- **Other checks the verifier asked for:**
  - extreme regression betas inspected
  - unit attributes for every file
  - which target `predicted_NE` correlates with
  - per-model scores in the legacy scans
  - per-session clock checks: consistent for the depth files, but not established for the mApple files
- **Text:** the stale header table, findings 3, 4, 9, 10 and 11, the README, the summary, and the `verifications` round-1 block with the verifier's reasons and my responses.
- **Questions for a reader** in `questions/neyhart-2026.yaml`: the supp1e reading (b) comparison, and the control-on-sensor regression reading.

**Not done:**
- No LSTM retraining, for the time reasons above.
- The figure values printed only in the main-figure PDF are still unchecked; that PDF isn't under `paper/`.
- The critical findings get their review in round 2, so I didn't touch their severity.

Sources: [Neyhart et al. 2024, PMC10862699](https://pmc.ncbi.nlm.nih.gov/articles/PMC10862699/)
