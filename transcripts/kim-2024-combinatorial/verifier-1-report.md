## A. Outcomes

The claims file has 37 claims. The notebook tests 2 and treats 35 as blocked (cells 0 and 31).

| Claim | My outcome | Reason |
|---|---|---|
| methods-imaging-cohort | partially_reproduced | Cell 27 finds 14 mice (expected 14, exact) but 76 FOVs (expected 78, tolerance 0), so the FOV count fails. The criterion has no partial rule; read strictly, this is not_reproduced. As a side check, the imaging span per mouse (26 to 233 days, mean 96.86) matches the paper's 26 to 233. |
| fig6-rnn-reuses-cd | blocked (methods_underspecified) | Cells 29 and 30 give a mean CD(1)·CD(2) between -0.27 and 0.31 under every reading run, against the >0.8 bound. But the result depends on an unstated scale that was never varied (B1), and one allowed reading passes. The notebook's own diagnostic shows its networks are not in the paper's regime: cos(CD1, readout) is 0.245, while the paper says "RNN activity mostly followed the network output". |
| fig6-aff-new-and-reactivated-cd | blocked (methods_underspecified) | The AFF governing equations, stabilization weights and update rules are display equations missing from the text, and no code is published. I agree. |
| fig1f-faster-reversals, ed1c-context-specific-saving | blocked (data_missing) | There are no home-cage training logs. The archive lists 233 NWB ophys files only. |
| ed10d-distinct-cd-faster-relearning | blocked (data_missing) | Needs trials to criterion (missing) and also CD dot products (blocked as below). |
| fig1i-alm-photoinhibition | blocked (data_missing) | All 14 subjects are GP4.3; no GAD2 mice are in the archive. Cell 6 shows a single photostimulation type and StimTrials true on every trial. |
| ed1ab-movements-consistent | blocked (data_missing) | No video or tracking. The archive's variableMeasured lists only ProcessingModule, TwoPhotonSeries, OpticalChannel, PlaneSegmentation and ImagingPlane. |
| fig3-performance-similar-across-contexts | blocked (data_missing) | Cell 12: every outcome flag is 0 across all 71,870 trials of the cited version, and no session carries a task-context label (cells 14 and 15). |
| The 28 other imaging claims (methods-matched-neurons-within-context through ed12d-stimulus-activity-predicts-reorganization, excluding the three above) | blocked (data_missing; task context is arguably metadata_insufficient) | Each needs trial types and outcomes, which are absent in the cited version (cell 12), and the context of each session (cell 15). |

I checked the archive myself for the blocked claims. The cited version has 233 assets, every path parses to subject, FOV and date, and there are 14 subjects. The asset-level variableMeasured contains no behavioural or image series. No part of the blocked claims can be tested against its criterion.

The only fragment within reach is CellReg matched-neuron counts. They could be built on the 202 files whose footprint index is recoverable, but without context labels they cannot be assigned to the claim's 50 within-context FOVs or 58 across-context FOVs. ROIs per session (mean 1741) is near the expected 1690 neurons per FOV, but that comparison cannot be restricted to expert-early sessions.

## B. Problems

1. [affects a conclusion] `rnn_model.train_network`, readout scale. The Methods give only "Gaussian random readout vectors". The code fixes entries at N(0, 1/N) and varies only the ramp amplitude, by a factor of 2 either way. The readout scale relative to the bounded tanh rates decides how much of CD_Delay lies along the output. I copied the module and ran 10 networks per reading:
   - entries scaled ×0.1: mean dot 0.865, cos(CD1, readout) 0.80, final loss ≤0.075
   - ×0.3: mean dot 0.457
   - ×√N (N(0,1) entries, the plain reading of "Gaussian"): mean dot 0.110

   An allowed reading meets the criterion, so not_reproduced is not supported.
2. [affects a conclusion] Cells 29 and 30. The notebook prints cos(CD1, readout) = 0.245 and still treats the runs as a test of the paper's RNN. The paper describes activity that "mostly followed the network output", so the main reading does not reproduce the model's described regime. That makes it a weak basis for judging the claim.
3. [does not affect a conclusion] `rnn_model.loss_grad`. The BPTT gradients are correct. A finite-difference check on 5 random weights matched to 4 significant figures in both the "rate" and "current" forms.
4. [affects a conclusion] Cell 27. A FOV is taken to be a (subject, FOV label) pair, and this is never checked: no comparison of imaging depth or mean images across sessions sharing a label. A 2-FOV shortfall could come from a label covering two physical FOVs, or from FOVs not deposited. The labels have gaps (BAYLORJH130 has no FOV1, 3, 6, 9 or 10), so they do not settle it.
5. [does not affect a conclusion] Cell 31 and cell 18. The statement that co-registration would have to be rebuilt "from footprints whose index is broken" overstates the problem. By the notebook's own count, the index is recoverable by counting wraps in 202 of 233 files. Missing trial outcomes block these claims regardless.
6. [does not affect a conclusion] Cell 9. This uses a later version (0.260213.1642) and an ad hoc dF/F (`np.maximum(abs(f0), 1)`). It is a timing check only and feeds no claim.
7. [does not affect a conclusion] I found no misreading of the paper in the claims file for the claims tested. "n = 78 fields of view, 14 mice" is from Statistics and reproducibility, and the RNN criterion's 0.8 bound is marked as chosen.

## C. What I could not check, and the output that would settle it

- Whether any NWB group outside the trial table and ophys holds lick or trial-type information. The archive's variableMeasured suggests not. A printed `h.visit` tree of one cited-version file would settle it.
- Whether the 76 (subject, FOV label) pairs are 76 physical FOVs. A per-FOV table of imaging-plane depth or origin coordinates, and a mean-image correlation between sessions sharing a label, would settle it.
- Whether the RNN outcome is robust to the readout and input scales. A sweep of readout s.d. (and input s.d. relative to tanh saturation) with mean dot, cos(CD1, readout) and final loss, run in the notebook on 50 networks per reading, would settle it.
- The identity of the 15th, removed mouse. A per-subject comparison of the dandiset's subjects with Extended Data Fig. 1g's timeline would settle it, but that needs the figure, which was not supplied.
