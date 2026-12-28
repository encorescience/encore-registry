I've written `claims/chen-2013.yaml`. The quote checker reports 28 claims, 26 quotes, 7 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record (PMC3777791): main text, figure legends and Methods. The supplement PDF's extracted text is garbled by its font encoding. So I rendered its pages and read Supplementary Tables 1 to 4 and the legends of Supplementary Figures 6 to 15 from them; Table 5 wasn't needed. Because the checker can't search that garbled text, claims resting on the supplement quote the main text, or use `inferred` where no sentence states them. The paper links no analysis code; its Methods only name software (ImageJ TurboReg, MATLAB, ScanImage).

**Claims:** 28 in total. 26 have quotes and 2 use `inferred`: the in-vivo rise and decay times, and the GCaMP6m row, both of which appear only in Supplementary Table 3. 5 claims carry statistics and 11 have criteria.

- **Testable on cai-1:** 9 claims on Figure 3 and Supplementary Figures 10 and 15 (GCaMP6s, GCaMP6f and GCaMP5K cells). They cover single-spike amplitude, the "more than 6 times GCaMP5K" ratio, detection efficiency, rise and decay times, the Fig. 3e event counts, temporal resolution and neuropil subtraction.
- **Not in the dataset:** GCaMP6m cells (one claim), plus the culture screen, protein biophysics, fly and fish experiments, population imaging, chronic imaging, spines and interneuron dendrites. These are included so the main findings are covered.

**Details the paper leaves open, with the readings named:**
- **F0 for single-spike ΔF/F0:** (a) the 10 frames before the spike; (b) the 2 s before the grating.
- **Peak:** (a) from the cell's average trace; (b) per event, then averaged. Per-cell summary is mean or median, since the Fig. 3d legend says "Median".
- **Rise and decay times in vivo:** not defined. Rise is spike to peak; half-decay is measured from (a) the peak or (b) the spike.
- **Isolating single spikes:** (a) no spike within 1 s on either side; (b) none within the 70-frame window.
- **Noise segments:** (a) non-overlapping; (b) at every frame offset. **Threshold:** (a) per cell; (b) pooled per sensor.
- **GCaMP5K frame rate** is not given (the data are from ref. 16). The detection windows are kept either as frame counts or as 0.17 s and 1 s.
- **Fig. 3e "250 ms bin":** (a) tiled bins; (b) bins starting at a burst's first spike, after a quiet period.
- **Supplementary Figure 10 resolution** is judged by eye in the paper, and the criterion keeps it that way.
- **Neuropil claim:** the paper shows only one example cell. The comparison measure in the criterion (correlation with the spike train) is a standard choice the paper doesn't make, and the outcome is marked as resting on it.

**Missing from the paper:** Supplementary Table 3 doesn't say whether its ± values are s.e.m. I used them as tolerances, reading them as s.e.m. from the Figure 3f legend. The paper also gives no per-row n beyond the Figure 3d cell counts.
