## A. Outcomes

The claims file has 40 claims. The notebook tests 15 and treats 25 as blocked.

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-camp-dose-dependent | reproduced | Cell 10: peaks of 79.6, 104.7 and 113.1% for 0.2, 1 and 3 s, against 2.5% in controls at 1 s. The order holds under all four readings. |
| fig1g-j-camp-kinetics-anesthetized | reproduced (fragile) | Cell 13: the ordering holds and 9 of 12 values match under F0a/F0b-peakf-decayb-t0a, exactly the threshold. Three matches sit at the edge of tolerance (B3). |
| fig1f-camp-reproducible | reproduced | Cell 16: the smallest q is 0.20 (family a) and 0.21 (family b) under the reading that best fits Table S1. Significance appears only in filtered, decay-(a) readings (4 of 16 in family a, 2 in family b), which match at most 3 of 12 Table S1 values. n = 3, and the peak falls by 13.4 points. |
| fig3b-camp-awake | partially_reproduced | Cell 18: bPAC exceeds control (90.3 against 7.3%, t = 14.3), but at most 1 of 4 means is within tolerance. |
| fig3cd-camp-awake-stable | reproduced (low confidence) | Cell 20: the only Geisser-Greenhouse test that ran gives p = 0.30, 0.096, 0.34 and 0.35, but it includes duplicated and misassigned files. After de-duplication, the paper's test was never run. The mixed-model p-values below 0.05 come from a different, anti-conservative test (B1). |
| awake-vs-anesthetized-camp-kinetics | partially_reproduced (my reading; the criterion defines no partial outcome) | Cell 22: all three parts hold in 4 of 16 readings (unfiltered peak, decay b). Under the reading that best fits Table S1, awake decay is slower, but the rise is also slower (5.7 against 4.35 s) and the peaks differ by 13.8%. |
| fig4a-e-camp-ip3r2-no-difference | reproduced | Cell 26: under the best readings of fig4-camp-ip3r2-values, every genotype p is at least 0.36. The 4 of 16 significant readings all use the mixed-filter decay (B5). |
| fig4-camp-ip3r2-values | not_reproduced | Cell 24: at most 2 of 8 values match, below the 3 needed for partial. The genotype order of the peaks is reversed (KO 57.4, WT 63.2%). |
| fig5b-d-ca-anesthetized | partially_reproduced | Cell 28: bPAC exceeds control in every recording and recording 4 is below recording 1. The peak and duration ANOVAs give p = 0.028 and 0.013 under F0a-peakf-decaya-t0a. Only 2 of 6 means match. |
| figs4f-g-ca-rise-decay-anesthetized | not_reproduced | Cell 30: at most 1 of 6 means matches. Both ANOVAs are significant in 4 of 16 readings, and none of those matches any mean. |
| fig5e-g-ca-awake | not_reproduced | Cell 32: the peak ANOVA is never below 0.05 (minimum 0.054), "tests hold" is False in all 16 readings, and at most 1 of 4 means matches. |
| fig5h-j-ca-ip3r2-reduced | partially_reproduced | Cell 34, F0b-peakf-decayb-t0b: genotype p = 0.0006 for duration and 0.0003 for decay. KO is smaller and shorter, and peaks fall over recordings. Only 2 of 6 means match, and the rise-time effect is reversed (KO 1.7, WT 3.4 s). |
| fig6c-e-camp-mild | partially_reproduced (weak) | Cell 36: 2 of 4 means match and all paired tests are non-significant. The duration match is accidental: a 27.3 s rise (paper 5.73) plus a 3.9 s decay (paper 22.4). |
| fig6f-h-ca-mild | partially_reproduced | Cell 38: bPAC 99.7% against control -7.6%, with peak p = 0.014 and duration p < 0.001. None of the 4 means matches. |
| figs1p-whisker-camp-length | not_reproduced | Cell 40: with the paper's bleaching correction the peaks are 5.7, 4.7 and 6.7%, not rising, with p = 0.55. One uncorrected reading meets the numbers, but its 0.5 min "peak" is negative (-2.9%), so that order reflects bleaching. The outcome may depend on the peak window (B6). |

### Claims treated as blocked, checked on the archive

| Claims | My outcome | Can any part be tested? |
|---|---|---|
| figs4z-startle-ca-ip3r2 | not blocked; untested | Yes, in full. There are 4 KO and 3 WT files, each 1860 frames at 5 Hz, 5.1 GB in total. The SI gives a 30 s baseline, so the shock is at frame 150. |
| figs1n-startle-camp-awake-higher | not blocked; untested | Yes. The 3 anesthetized files have 1860 frames at 5 Hz. The 12 awake files have 7440 frames, also labelled 5 Hz. That is exactly four times as many, so the true rate may be 20 Hz. Both rates can be run, with the shock at 30 s. |
| figs5i-twophoton-ca-camp-correlation | blocked, metadata_insufficient; partly testable | 11 of 12 files hold both channels, and all have ROIs (9, 12 and 12 per mouse). The channels are identified: "607/70 for R(A), 525/50 for G(B)". The stated 30 Hz is impossible for 180 to 299 frames over about 5 min, so timing must be assumed. Peak-against-peak regression needs little timing. |
| figs1k-twophoton-camp | blocked, metadata_insufficient; partly testable | Labelled baseline and post-LED images exist, without ROIs. A whole-image or hand-drawn ROI comparison is possible. |
| fig1k-astrocyte-expression | blocked, metadata_insufficient; partly testable | A slice image exists (2 x 1600 x 1200, series `mouse519_bPAC_PF`). The criterion is judgement by eye, so it could have been displayed. |
| 20 arteriole and dependent claims | blocked; "too_large" is not supported | The arteriole files total 114.9 GB. The notebook streamed 190.6 GB in 26.8 min, so size is not the obstacle. The real one is methods_underspecified: the rotated copies in the sampled files hold only values 0 to 2, and no rotation angle is stored. |

Four of those 20 have parts that need no arteriole data:
- **fig4j-ip3r2-lower-than-wt:** the cAMP half already holds in cells 18 and 24 (57 and 63% against 90%).
- **fig6b-timing-mild:** the cAMP and Ca2+ times-to-peak.
- **fig2i-camp-predicts-dilation:** the cAMP ranks.
- **figs5a-d-ca-transient-camp-sustained:** Ca2+ against cAMP decay.

## B. Problems

1. **[affects a conclusion] Wrong test for fig3cd (cell 20, `rm_tests`).**
   - De-duplication leaves one mouse with all four recordings, so every `p_GG` is NaN. The line "RM ANOVA 0" of 16 readings significant is therefore empty, not evidence of no effect.
   - The fallback is a Wald chi-square on 5 mice with no small-sample or Geisser-Greenhouse correction, which the criterion requires.
   - My rough conversion (15 recordings, F with 3 and 7 df) gives about 0.044, 0.041 and 0.085 for peak, rise and decay. With epsilon 0.35 it gives about 0.14, 0.14 and 0.19.
   - A "not reproduced" based on `p_mixed` would be unsafe.

2. **[affects a conclusion] ROI and Blood Offset are the author's assumptions and were not varied (`astro_trace`, `dff`).**
   - The docstring calls the whole frame "a variant", and the trace is computed, but no cell uses it.
   - Peak scales inversely with the Adjusted Offset. In my synthetic test (true signal 1500 counts), moving the Blood Offset by 200 counts changed a 90% peak to 80 or 104%.
   - This bears on every claim judged on peak values.

3. **[affects a conclusion] The across-recording correction is omitted (module docstring).**
   - The fig1b criterion names Corrected dF/F0. The notebook's cells never mention the omission.
   - fig1g-j passes with exactly 9 matches. The 0.2 s peak is 79.59 (limit 80.0), the 0.2 s duration 35.60 (limit 35.5) and the 3 s rise 0.25 (limit 0.25).
   - Losing any one of these makes the claim partial. Correcting for the decline would probably raise the 0.2 s peak.

4. **[affects a conclusion] `led_frames` can delete real signal.**
   - It takes the last large downward step within 20 frames, so a fast Ca2+ decay counts as LED light.
   - On a synthetic 0.2 s recording with one lit frame and a fast transient, it removed 17 frames.
   - Cell 6 shows the same pattern: 17 lit frames for 0.2 s, and 18 or 19 for 1 s, in the Ca2+ data. This removes about 3 s around the peak and shifts time zero.
   - Cell 7 says the lengths match the stated durations and does not mention these files. fig5b-d, figs4f-g and fig5e-g are exposed.

5. **[affects a conclusion] Mixed filtering in `params`.**
   - For "unfiltered" readings, decay is the time until the filtered trace falls below a fraction of the unfiltered peak.
   - With a 50-frame filter and a fast transient, the filtered trace is already below 80%, so decay is one frame. Cell 32 shows this: decay is exactly 0.20 s with p = 1.0.
   - The unfiltered decay-(a) readings are therefore invalid for awake Ca2+. They also produce the only significant genotype effects in cell 26.
   - Decay measured on the unfiltered trace was never run.

6. **[affects a conclusion] The peak search window is an unstated choice (`astro_params`, `window_s=t[-1]`).**
   - The peak is the maximum over the whole recording. Weak responses then pick up late noise or drift.
   - Examples are the 27 s mean rise for mild cAMP (cell 36) and control rises of 43 to 130 s (cell 18).
   - For whisker stimulation, the maxima of the mean traces within the puffs do rise (4.4, 4.9, 5.6%, cell 40), unlike the per-mouse peaks. A stimulus-limited window should be run.

7. **[affects a conclusion] The startle claims are blocked inconsistently (cells 0 and 41).** Missing stimulus times are the stated reason, yet the whisker files also lack them and were analysed from the SI baseline.

8. **[affects a conclusion] The "too large" reason for the arteriole claims is contradicted by the notebook's own streaming rate (cells 0, 2 and 42).**

9. **[does not affect a conclusion] Duplicate handling keeps the first file by path (cells 7 and 8).**
   - The text says the true mouse "cannot be told", but file sizes fall steadily within each session and usually identify it.
   - The PF10 rec1 / PF9 rec4 movie fits PF9, so the wrong copy was dropped (both are controls). PF507 rec4 / PF594 rec1 fits PF507, and PF5 rec3 / PF6 rec1 fits PF5, both as kept. PF2 rec4 / PF3 rec1 is ambiguous.
   - The all-files variant is shown only for fig3cd, not for fig3b, awake-vs-anesthetized or fig4.

10. **[does not affect a conclusion, unconfirmed] Possible leftover LED light.**
    - Files with no detected step lose frames 325 to 329, though detected onsets are often at 326. One lit frame could remain.
    - Awake Ca2+ controls peak at 56% unfiltered and 15% filtered (cell 32), which this or movement could explain.

11. **[does not affect a conclusion] figs4f-g direction is reported for one reading only (cell 30).** Under time origin (b), rise time increases with stimulation length. Under origin (a) it falls (2.48, 1.82, 0.12 s), as in Table S4, and both ANOVAs can be significant there.

12. **[does not affect a conclusion] False or unsupported statements.**
    - Cell 41 calls the two-photon channels unnamed, but the optical-channel metadata names them.
    - Cell 42 prints only 8 of the 18 two-photon and single-image files, and the Figure 1K file is not among them.

13. **[does not affect a conclusion] Claims file against the paper.**
    - The Figure 1E legend defines decay as the time "to decay to 80% of its peak value", which is reading (a). Reading (b) contradicts those words, though only (b) approaches Table S1. The notebook should say its matches rely on (b).
    - For fig6c-e, the claims file offers recordings 1 and 4, or all four. The archive holds 1 and 6, as Table S1 says, and the notebook's substitution is right.

I found no invented data, unit errors or training/test leakage. No tested claim involves a chance level.

## C. What I could not check

I did not re-run the notebook or download movies. My tests of the helper functions used synthetic traces. These outputs would have settled the open points:

- **ROI placement and Blood Offset:** first-frame images with the disc and darkest pixels marked, plus all value tables for the whole-frame ROI and for several blood percentiles.
- **LED removal:** a per-file table of onset, frames removed and fallback use, with raw traces for frames 315 to 350, especially the files with 17 to 20 "lit" frames.
- **fig3cd:** per-mouse, per-recording values after de-duplication, and a mixed model with a Geisser-Greenhouse or small-sample correction.
- **fig1g-j:** the 12-value table with an across-recording correction under a stated assumption.
- **Mild cAMP and whisker claims:** per-recording traces with the chosen peak marked, and results for a limited peak window.
- **Photobleaching fits:** the fitted curves, and a count of recordings that fell back to the quadratic in `dff`, which is currently silent.
- **Motion:** any displacement measure. The SI applies TurboReg "when needed". The notebook applies no motion correction and does not say so.
- **Arteriole files:** whether the 0-to-2 values hold for all 177 files. Only four were sampled.
