I made 9 corrections to the claims file. The file is fit for an attempt (`ready: true`), with three problems left open.

**Checker result** (the same before and after my edits): `claims/joshi-2026.yaml: 29 claims, 29 quotes, 28 statistical values, 0 problems`

**Changes, by claim** (each is also logged with its reason under `checks`):
- **fig2c-stim-triggered-mua:** the criterion took the ~10 ms latency to be the time of the peak, which the paper never says. I added a second reading: the first time the targeted mean rises above its pre-onset CI. The Results give 5–10 ms for Figure 2A–C.
- **figs3a-wtrack-mua:** the 5–15 ms window was made up. I replaced it with an expected 10 ms ±1 ms and the same two readings, matching the linear-track claim, since the paper uses the same "~10 ms" wording for both.
- **fig2d-crosscorr-offsets-linear:** the criterion left out the Methods' peak finding (scipy `find_peaks`, 80 ms distance), so I added it. The statement says the hierarchical bootstrap is not significant, so the rule now requires hierarchical p ≥ 0.05 (the paper reports 0.15).
- **fig3e-outbound-repeats-at-chance:** "two or more repeat lengths" below the chance band was made up. It now needs one or more lengths below the band, following the Methods sentence on long repeat sequences.
- **fig3f-running-speed:** the reward-port exclusion used the code's 10 cm, where the Methods say 20 cm. The rule now uses 20 cm, with 10 cm as a variant.
- **figs3bc-crosscorr-offsets-wtrack:** the statement said control offsets are consistent and targeted ones are not. The paper says "more" and "less" consistent, so I reworded it.
- **fig4i-ahead-behind-theta-peak:** the Methods bands (6–10 Hz against 2–6 and 10–14 Hz) and the Figure 4I legend bands (8–12 Hz against 4–8 and 12–15 Hz) are both the paper's and could change the outcome. Both are now readings, where before the legend's were only a variant.
- **figs4-rhythmic-stim-shifts-decode-rhythm:** the claim required the control peak to stay within 6–10 Hz at every stimulation frequency; that band was made up. The paper states the control peak only for 6 Hz stimulation (Supplementary Figure S4A legend), so the rule now checks only that case and reports the others.
- **fig5c-replay-content:** the rule added a chi-square or mixed-model test the paper does not use. The decision now rests on the legend's "overlapping distributions", and those tests are variants.

**Open:**
- I did not read the paper's code (ms_stim_analysis), so I could not verify the details the file takes from it. These include the commit, the code's printed p-values, the 5–20 cm field limit and the early-epoch selection for Figure 3F.
- Two statements have no claim, because the paper gives no measure or test for either: that endogenous theta is unaffected during stimulation-off intervals, and that about 2/3 of trials were stimulated.
- In figs3g-nonlocal-extent-choice-point (a "no difference" claim), the paper names no test, so the t-test there is a chosen default.

Every other claim matches the paper, and every main finding has a claim. Nothing was committed.
