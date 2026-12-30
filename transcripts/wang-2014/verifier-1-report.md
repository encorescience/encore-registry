# Verifier report, round 1: Wang et al. (doi:10.1038/nn.3904) on CRCNS hc-5

The claims file has 29 claims: 3 simulation claims were tested and 26 were treated as blocked. I did not re-run the notebook or download the dataset. I ran `hc5.simulate` and `hc5.model_measures` separately on synthetic inputs and small seed sets. My runs for theta/no cues and no theta/no cues matched the cell 19 means.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig3c-model-theta-builds-fields | **partially_reproduced** | With theta, sequences are present in 5/5 seeds. Without theta, sequences are in 0/5 and fields last 1.33 cycles (cell 21). The "longer than three cycles" condition is not robustly met: the mean is 3.01, but only 2/5 seeds exceed 3. It is 2.98 with 0/5 seeds at 30 s (cell 22), and 2.88 with 0/5 under common noise. |
| fig3d-model-cues-keep-fields | **reproduced** | Adopted noise, speeds v and 2v: sequences go from 5/5 to 0/5 seeds without theta. Fields stay at 5.90 and 3.32 cycles (5/5 seeds each) and travel at 1.00 times the cue speed (cell 24). Speed v/2 is not a valid test, because sequences are absent there even with theta. Under common noise the field condition is not robust: 2/5 seeds at v, 0/5 at 2v. |
| figs10-model-dc-no-fields | **reproduced** | At I = 6 and 10 the bump moves at 6.36 and 14.85 rad/s, against 2.99 with theta. Fields are 0.224 and 0.147 s, against 0.431 s, in 5/5 seeds (cell 26). I = 4 fails on speed under the adopted noise (2.61 rad/s, 1/5 seeds faster). Supp. Fig. 10c has a DC axis reaching 10, so I = 6 and 10 are within the paper's range. |
| cells-per-recording | **blocked (data_missing)** | The seven alternation sessions have wheel-run medians of 15.3–23.1 s, and the shortest run is 12.1 s (cell 15). The paper's rats ran 9 or 10 s. The count can be computed on rat i01, but only as a variant (see B4). |
| fig1d-theta-power, fig1e-performance, fig1e-performance-restored, figs1-activity-unchanged | **blocked (data_missing)** | These need pre, muscimol and post sessions, and none is identified. |
| fig2c-wheel-field-info, fig2b-wheel-sequence-lost, figs4a-residual-fields-early, fig2d-wheel-rate, fig2e-wheel-theta-sequences | **blocked (data_missing)** | Same reason. |
| fig2h-maze-field-info, fig2i-maze-order-preserved, fig2j-maze-theta-sequences, figs5-compression-lost | **blocked (data_missing)** | Same reason. |
| fig4b-linear-track-info, fig4b-linear-track-theta-modulation, fig4a-linear-track-remap, figs11-control-fields-stable | **blocked (data_missing)** | The archive has no linear-track session. |
| fig5c-platform-info, fig5b-platform-wall-fields, figs14-no-stable-fields, figs15-higher-speed, figs16-small-platform | **blocked (data_missing)** | Five large-platform sessions exist, but none is labelled muscimol, saline or post. The fallback in fig5c (muscimol against post) is also impossible. |
| fig6-repeated-muscimol-low, fig6-repeated-post-normal, fig6-familiar-impervious | **blocked (data_missing)** | There is no muscimol series or familiarization series. |

**Archive check.** I queried the S3 listing, `filelist.txt` and the CRCNS hc-5 page.
- They show the same 13 archives of one rat, plus documentation. They describe alternation, wheel-running and platform tasks and mention no injections or linear track.
- No part of the 26 blocked claims can be tested as its criterion requires. Only single-condition descriptive values could be computed.

## B. Problems

1. **[affects a conclusion: fig3c]** Cells 21–22. The field condition sits on its threshold (0.431 s against 0.429 s), so seed, duration and noise reading decide it. A plain "reproduced" based on the 3.01 mean would be unsafe.

2. **[affects a conclusion: fig3c]** Claims file, fig3c criterion, and the `hc5.py` docstring. Both say the paper gives no measure of model fields or sequences. That is a misreading, because the figures were not rendered.
   - Supp. Fig. 9g plots firing field duration against theta frequency and amplitude. At 7 Hz and amplitude 30, I read about 0.9–1.0 s, or roughly 6–7 cycles.
   - Supp. Fig. 9b and 9g also plot the ratio of theta-sequence speed to field-sequence speed, about 5.
   - The notebook's half-peak width is 0.43 s, less than half the plotted duration, and it never makes this comparison.
   - The edge definition may explain the gap. In my runs the width was 0.43, 0.65, 0.77 and 0.87 s at 50, 20, 10 and 5% of peak.
   - The qualitative claim is therefore probably better supported than the half-peak criterion suggests.

3. **[affects a conclusion: fig3c]** `hc5.simulate`, sigma. Reading sigma = 5 as the stationary s.d. is stated as an assumption, but no other reading was run. "Driven by white noise with a standard deviation 5" also allows a stationary s.d. of 5/√2.
   - With 5/√2 and per-unit noise I get 3.01 cycles, with 4/5 seeds above 3 instead of 2/5.
   - With an s.d. of 0.5, all 5 seeds exceed 3.
   - The no-theta loss of sequences and long fields held for per-unit noise at every value I tried.
   - The fig3d no-theta fields and the figs10 result at I = 6 and 10 also held at 0.5 and 5/√2.

4. **[does not affect a conclusion]** Cell 17, cells-per-recording. The criterion allows a match to any of the three rats, so it could have been run on rat i01. I agree with blocking it, but the counts should have been shown as a variant.

5. **[does not affect a conclusion]** Cells 16–17. The descriptor says some of these data were included in this paper. The notebook attributes the sessions to the other two papers without addressing that conflict. The 2008 dates, the wheel-run lengths and the "RC Electronics" system (the paper used Amplipex) support its view.

6. **[does not affect a conclusion]** Cells 13 and 16. "No session shows the loss of theta" is stronger than the evidence.
   - An 81% reduction needs a pre-injection reference, and there is none.
   - Some values are low: `i01_maze15.002` has a running theta/delta of 1.47 (0.99 in its first third), and `i01_maze8.006` has a running/stillness ratio of 1.07.
   - `i01_maze16.002` rises from 3.87 to about 20 across thirds, with no comment.
   - The blocking rests on the metadata, not on this check.

7. **[does not affect a conclusion]** Claims file and cell 23, cue speeds. The criterion says the Figure 3d speeds are not given, but they can be estimated from the panels.
   - Using the 8 Hz trace as the clock, I read about 1.9 rad/s (slow) and 4 rad/s (fast). The notebook ran 0.63, 1.26 and 2.51.
   - At 1.9 rad/s without theta I get 4.2 cycles (5/5 seeds), so fig3d still holds.
   - At 4.2 rad/s the half-peak field is below 3 cycles both with theta (2.6) and without (2.1). The three-cycle rule therefore fails at the fast speed regardless of theta.

8. **[does not affect a conclusion]** `model_measures` and `seq_present`. With cues and no theta, `frac_cycles_forward` is 95–100% at v and 2v because the cue itself moves the bump. The loss of sequences is decided entirely by `pop_min_over_max` < 0.1. Under common noise that measure also responds to noise, giving a false "sequence" in 1/5 no-theta seeds with bump concentration 0.00.

9. **[does not affect a conclusion]** Noise reading, cells 18–19. Per-unit noise departs from the printed eta(t) but is reasonable: Fig. 3c shows scattered single-unit activity without theta. The variant was run and shown. `simulate` defaults to `noise="common"`, the non-adopted reading, which is a trap for reuse.

10. **[does not affect a conclusion]** fig3d "strong enough" cue. Only I_L = 5 was run, as the criterion says. The dependence on cue strength in the claim's statement is untested.

11. **[does not affect a conclusion]** Claims file, fig2h and fig2i sources. The Results cite Fig. 2g for maze information and Fig. 2h,i for field order. The claims file gives 2f–h and 2g,i.

12. **[does not affect a conclusion]** Smaller points.
    - Cell 0 gives a runtime of about 20 minutes, but the inventory alone took 1,799 s.
    - The MD5 sums are printed from `checksums.md5`, not verified against the streamed bytes.
    - `theta_run_shifted` is computed but never reported.

**Checks that passed**
- The equations, network parameters and Supplementary Table 1 currents match the supplement.
- `model_measures` recovers the speed of synthetic bumps. It also recovers field width, except when the bump crosses a unit faster than the one-cycle smoothing window.
- The model's field-sequence speed (2.99 rad/s) agrees with my reading of Fig. 3c, about 3 rad/s.
- There is no training/test split, so leakage does not arise.

## C. What I could not check

- **Injection status of each session.** It is inferred from missing labels. A per-session table of acquisition system, wheel-run rule and any laboratory notes would help. Only the three platform archives with `.meta` files show the acquisition system.
- **Episode-cell and place-cell counts for rat i01.** A variant output with the default detection parameters would show whether they resemble any of the paper's three rats.
- **Whether the sequence thresholds were set before the model was run**, as cell 18 says. No output can show this. A sweep of the 0.1 and 90% thresholds would make it unimportant.
- **Agreement with the paper's own model measures.** Three outputs would allow it: field duration at several edge thresholds against Supp. Fig. 9g, the theta/field speed ratio against Supp. Fig. 9b, and speed and coherence against DC and noise for Supp. Fig. 10c.
- **Visual match to Fig. 3c,d and Supp. Fig. 10b.** The notebook has no rate raster. One per condition, with the theta trace, would allow a direct comparison.
- **My figure readings are approximate**, taken by eye from rendered pages. The time-axis labels in the lower panels of Fig. 3 are unevenly spaced, so I used the theta cycles as the clock.
