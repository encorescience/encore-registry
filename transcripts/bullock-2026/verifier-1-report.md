# Verifier report, round 1: bullock-2026 (figshare 32209947 v1)

The claims file has 52 claims. The notebook tests 22 and blocks 30, and the ids match. For the 22 tested claims I get 9 reproduced, 6 partially_reproduced and 7 not_reproduced. All results rest on 3 participants: 10 LFP site-runs, 4 units (all STN), and one GP participant.

## A. Outcomes

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| participant-target-link | reproduced | All three ids are in the table with a target. All LFP counts agree (cell 12: trials 144, 77, 79). The DM1015 unit counts disagree (0 against 2 units) because those columns are empty. |
| fig1d-lombard-intensity | reproduced | One-sided paired t-test, p = 0.0138, n = 3 (cell 14). The NOISE increase in the silent gap (0.004–0.008) is far below the speech increase (0.049–0.089), so babble leakage does not explain it. |
| fig1e-lombard-every-participant | reproduced | 3 of 3 participants and 4 of 4 runs pass (cell 16). This covers 3 of the paper's 23. |
| figs1-f0-increase | reproduced | p = 0.018, n = 3 (cell 18). F0 is taken over all voiced speech samples, not vowels, and the notebook says so. |
| epoch-durations | reproduced | 1.98, 1.00 and 1.97 s are all within tolerance (cell 20). SPEECH is 0.33 s short against a tolerance of 0.38. |
| fig1f-warping-aligns-intensity | reproduced | Rise and fall are steeper after warping in both conditions, under all four variants (cell 22). |
| fig2b-lfp-positive-only | reproduced | No task-active site is DEC under any reading or seed (cell 26). Under s1 most active sites are "ns", so that reading is a weak test. |
| fig2d-lfp-speech-activation | partially_reproduced | Reading (b): middle p = 0.017, last p = 0.030, PREP p = 0.61 (cell 28). No INC-site reading passes in full. |
| fig2d-stimulus-no-lfp-response | not_reproduced | STN has runs of 5 to 10 bins above 0 under every reading and seed (cell 30). The evidence is weak (B3). |
| fig2d-stn-gp-divergence | reproduced | Model (b), s2, sample (b): STN is above GP in 14–16 of 20 bins, first at 0.20 s (cell 32). It holds in 4 of 5 seeds. The fifth has one GP site and no test. Sample (a) gives 7 of 20. All GP sites are from one participant, and STN is already above GP in 3 of 10 bins before offset. |
| fig2d-lfp-peak-times | not_reproduced | STN is about 0.38 s (range allowed 0.57–1.13). GP is 0.62–0.81 s (allowed 1.12–1.48) (cell 34). |
| fig2d-gp-lfp-peaks-later | partially_reproduced | The mean is 0.24–0.42 s, within tolerance. The interval excludes 0 only when 20 draws are taken from 2–3 GP sites. It includes 0 under sample (a) and `b_group` (cell 36, B2). |
| fig2c-su-stimulus-modulation | partially_reproduced | s2 meets the criterion (1 INC, 1 DEC, 50% against 20% for LFP). s1 finds nothing in units or LFP (cell 38). The s2 result is not trustworthy (B1). |
| fig3e-lfp-proportions | not_reproduced | SPEECH is 50–60% (a) or 60–80% (b), and NOISE is 0% in every seed (cell 24). Neither is within tolerance and NOISE modulation does not occur. The notebook puts the chance of meeting both tolerances at about 0.09 even if the paper is right. |
| fig4-first-component-condition-independent | partially_reproduced | The first component is condition-independent in both modalities. Its variance is 47–62% (LFP) and 56–58% (units), against 26.3% and 35.6% (cell 40). |
| fig4-secondary-components | not_reproduced | No reading has all four values in tolerance. "Units higher in both" holds in seeds +0 and +1000 only. It fails in the other three seeds and at the paper's lambda (cell 42, B4). |
| fig4a-lfp-component-time-course | partially_reproduced | Parts 1 and 4 hold. The upward crossing is at 2.88 s and the peak at 4.66 s, both outside their bounds, in every run (cell 44). |
| fig4-noise-component-variance | not_reproduced | Units are lower than LFP in every run (4.7–5.0% against 9.9–15.2%) (cell 46). |
| fig4-noise-component-stable | not_reproduced | The majority sign holds in only 63–71 (LFP) and 59–62 (units) of 100 bins (cell 48). |
| fig4-su-noise-decoding | not_reproduced | Mean accuracy is 52–53%, against 77 ± 7.7. At most 8 bins exceed the 97.5th percentile and at most 18 the 95th (cell 50). Shuffles average about 50%, as expected. |
| fig4c-lfp-noise-decoding-weak | partially_reproduced | Few bins are significant (2–6), but only 63–74 bins are above 50%, and 90 are needed (cell 52). Mean accuracy of 51–52% is close to chance. |
| fig4e-lfp-encoding-independent | reproduced | p is 0.0047–0.73, always at or above 0.001 (cell 54). The claim's own seed gives p = 0.009 and an angle of 17°, meaning nearly parallel weights, against 67°. The criterion passes, but independence is not supported. |

**Blocked claims**

I checked the figshare API. There is one version with six files, and the names, sizes and MD5s match the notebook. The item has no other content.

| Claims | My outcome | Reason |
|---|---|---|
| lombard-spl-increase, figs1-vowel-duration-increase, figs1-vowel-space-expansion, figs2-respiration-depth, figs7-beta-desynchronization | blocked (data_missing) | The columns printed in cell 6 hold no calibrated audio, vowel timing, formants, respiration or beta band. |
| fig2f-lfp-not-clustered, fig2g-su-clustered, fig2g-stn-su-centroid, fig2g-gp-su-centroid | blocked (data_missing) | There are no coordinates in the deposit. The code repository's file list shows none for these three participants either. |
| figs4-updrs-off-no-correlation, figs4-updrs-medication-no-correlation, figs5-targets-similar-behavior | blocked (data_missing) | With n = 3, only "reproduced" is possible. |
| fig2e-su-peak-times, fig2e-su-peak-no-region-difference, fig3b-su-no-loudness-scaling, fig3d-su-no-group-noise-effect | blocked (data_missing) | There is no GP unit. |
| fig3a-lfp-no-loudness-scaling, figs10-gp-loudness-mid-sentence, fig3c-gp-noise-baseline, fig3c-gp-noise-speech, fig3c-stn-no-noise-effect, figs11-shuffled-labels-no-effect | blocked (data_missing) | p < 0.05 is out of reach with the pairs available. |
| fig3f-su-proportions, fig4-su-encoding-independent | blocked (data_missing) | No multiple of 25% is within tolerance. The smallest Kendall p with 4 units is 0.083. |
| fig3f-su-anticorrelated | blocked (data_missing) | I computed a smallest one-sided Barnard p of 0.0625 with 4 units. |
| fig3e-lfp-independent | blocked (other) | No NOISE site exists under the claim's model, so the table has an empty row. |
| fig2c-su-inc-dec-counts | blocked (data_missing) for "reproduced" | The partial outcome is testable (B5). |
| fig3a-gp-inverted-u | blocked (data_missing) for "reproduced" | The order part is testable, and it fails (B5). |
| noise-coding-more-common-in-units | blocked only through its dependency | It is testable by its own criterion (B5). |
| figs9-su-noise-both-signs | blocked through its dependency | Only one unit is NOISE-modulated, so the test would carry no information. |

## B. Problems

1. **[affects a conclusion] The s2 sliding test is not calibrated** (`sliding`, cells 26 and 38).
   - It treats every 10 ms sample as independent. I ran it on synthetic null sites with 80 trials each.
   - With lag-1 autocorrelation of 0.8, 0.9 and 0.95, s2 called 38%, 54% and 80% of null sites modulated around speech. During the stimulus it called 18%, 32% and 55%.
   - s1 called 0% in every case. s2 also called 0% on white noise.
   - s2 is what A04v5 does, so running it is right. Adopting it as the deciding reading is not safe for fig2c-su-stimulus-modulation, where s1 finds nothing.
   - It also selects the sites for the divergence and peak-time claims.

2. **[affects a conclusion] Sample (b) in `boot_peaks` draws 20 sites from only 2–3 GP sites** (cells 34 and 36).
   - This makes the interval too narrow. For the seed +0 peaks, 20 draws give [0.20, 0.64], while group-size draws give [−0.12, 0.96].
   - A04v5's own comment says 20 "should be set according number of channels in each group", so `b_group` is the faithful version here.
   - The literal criterion would read "reproduced" for fig2d-gp-lfp-peaks-later. I do not accept that.
   - GP has only two distinct peak values visible (1.3 and 0.3 s), one per run of the same participant.

3. **[affects a conclusion] The stimulus rule is weak with so few sites** (`above`, cell 30).
   - A percentile bootstrap over 2–5 sites is too narrow. On independent null sites with autocorrelation 0.95, a run of 5 or more bins occurred in 46% (n = 2), 20% (n = 3) and 13% (n = 5) of draws.
   - At autocorrelation 0.8 the rates were 23%, 3% and 1%.
   - Sites from the same participant are not independent, which makes this worse.
   - "not_reproduced" follows the criterion but should be worded as weak. The 5-bin run length is the claims file's choice, not the paper's.

4. **[affects a conclusion] The dPCA lambda is unstable** (cells 40 and 42).
   - Cross-validation flips between 0.215 and 0.464, two neighbouring grid values. The error curve is almost flat (0.9269 at the minimum, 0.9281 at 1e-7).
   - This moves the LFP first component from 47% to 62% and flips fig4-secondary-components.
   - The write-up should not rest on seed +0 alone.

5. **[affects a conclusion] The blocking rule in cell 0 is applied unevenly** (cells 0 and 58).
   - noise-coding-more-common-in-units compares two percentages, and the data could have gone either way. The result is 25% against 0% under both readings, which meets "reproduced", though it rests on one unit.
   - fig2c-su-inc-dec-counts allows a partial outcome when both types occur and INC outnumbers DEC. s2 with the Methods drift gives 2 INC and 1 DEC, and s1 gives 1 INC and 0 DEC. With the code's drift, s2 gives 1 INC and 2 DEC. The bootstrap reading was never run.
   - fig3a-gp-inverted-u allows a partial outcome on order alone. Averaging the GP rows of cell 57 gives middle > soft > loud, not the paper's order.
   - Either test these or state that partial outcomes do not count under the rule.

6. **[does not affect a conclusion] DM1037's neural clock was not confirmed.** Cell 2 says so. That participant supplies 3 of the 6 STN LFP sites and 2 of the 4 units, so the caveat belongs beside the timing claims.

7. **[does not affect a conclusion] Results are described over sites, but they are not independent.** The 10 site-runs come from 3 participants. In cell 28, DM1037 alone shows no sustained activation (middle −0.005, last −0.006).

8. **[does not affect a conclusion] The blocked table does not mention the paper's Source Data files.** The Data availability section says the plotted datapoints are there. They are not in this deposit, but they are a public route to some blocked claims.

9. **[does not affect a conclusion] Small undocumented or unused items.**
   - `sliding(boot=...)` is never called.
   - The gap start `bsln` from `windows` is computed but never checked.
   - `channel_model` merges adjacent blocks of the same condition, where A04v5's commented-out block shuffle uses fixed blocks of 10 trials.
   - The notebook does not mention the 30% artifact rule. LFP sites pass it (at most 9 of 80 trials empty). Units have 40–75% of trials empty, but the Methods state the rule under LFP only.

**Checks that passed**
- `windows` recovered known event times exactly, and the warp stayed within −1 to 5.3 s.
- The channel model's false-positive rates were 2–7% on null data with drift.
- `dpca`, `optimize_lambda` and `decode` match the toolbox source in the parts I compared. On synthetic data they recovered a planted noise offset (82% decoding, 50% when shuffled).
- Held-out trials are excluded from training, so I found no leakage.
- I found no hard-coded result in the tested claims. Paper values appear only as comparisons, apart from the labelled "paper lambda" variant.

**Claims file.** Every quote is verbatim in the paper text, and I found no misreading that changes a test. Three criteria leave room for dispute: fig2d-gp-lfp-peaks-later fixes 20 draws whatever the group size, fig2c-su-stimulus-modulation does not say what happens when s1 and s2 disagree, and fig4-secondary-components does not say how to treat seeds that disagree.

## C. What I could not check

- **Autocorrelation of the real signals.** This decides how bad B1 and B3 are. Printing the lag-1 to lag-50 autocorrelation of the drift-corrected activity per site, or the s2 hit rate on sign-flipped or time-shifted trials, would settle it.
- **Whether −1 to 0 s is really the silent gap.** Printing the distribution of `bsln`, and the share of baseline samples marked `beh_itg`, would show it.
- **Whether speech is one unbroken segment per trial.** `windows` takes only the first run of `beh_sentence`. DM1015's SPEECH is short (1.77–1.79 s against 2.3 s). The number of speech runs per trial would rule out truncation.
- **Whether one unit dominates the unit dPCA.** Rates are not normalized, as in A06. Encoder weights and variance per unit would show it.
- **Why the noise component is unstable.** A plot of the NOISE and QUIET projections over time, for both modalities, would help.
- **The bootstrap reading of unit types** for fig2c-su-inc-dec-counts. Its output is not in the notebook.
- **The raw data.** I did not download the dataset or re-run the notebook, as instructed, so I take the printed outputs as given.
