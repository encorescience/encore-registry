## Report: long-2026-01 (DANDI:001700, pinned at 0.260729.2330)

Steps 1 to 5 of the Author section are done and the handover is built (step 6); I did not verify my own work. The entry passes `check`, and a clean `run` passed in 18.5 min, with outputs identical between two runs apart from timings. Nothing is committed. I pinned 0.260729.2330 because the paper cites no version and it is the only published one; the draft holds the same 494 assets.

### 1. Outcomes (50 claims)

| Outcome | Count | Claims |
|---|---|---|
| Reproduced | 30 | fig1f, fig1g-i, fig1j, fig1k, fig1m, fig1q-s, fig1 side-by-side bouts, supp4e-k, supp5, supp5d, supp5c, supp5h-q, supp6g-l (assumed), supp6m-x, fig2b, supp7c, fig3b, fig3c distribution, fig3c subgroups, supp9c-f, fig3f-h SPref, fig3i, fig3j-k, fig4b, fig4c, fig4e, fig4f-h, fig4l-m, fig4r-t, supp12f-m |
| Partially reproduced | 11 | dataset-groups-link, fig1n-p (holds for AUC only), supp5e-g, fig2c, fig2f-h, fig2l-n, fig3f-h WT/PPref, fig4n-o, fig4p-q, supp11y-bb, supp12o-r (assumed) |
| Not reproduced | 8 | supp6, fig2d-e, fig2i-k, supp8, supp11, fig4i-k, side-by-side-preceded-by-sniffs, supp12a-e (assumed) |
| Blocked | 1 | survival regression (`not_runnable`: the paper's mixed-effects Cox model is R coxme, which can't be installed in the entry's Python environment) |

Where the trace counts and statistics can be compared, they mostly land within a few traces of the paper's. Three examples:
- Fig. 1h rank F = 28.05 (paper 28.05).
- Markov AG sniff → side-by-side: F = 14.20 and Sidak p = 0.0043 (both the paper's values).
- Fig. 4f-h: 599 traces, as the paper's F(2,596) implies.

### 2. Dataset findings, assumptions and questions

**About the data:**
- **Critical: the annotations are not on the photometry clock.** They are BORIS media times at an assumed 20 frames/s, but the video ran at 19.4 to 19.85 frames/s on the photometry clock. Taken as session times they lag the dF/F by up to 121 s. The mean AG-sniff response of WT females is 0.075 z with the stored times and 1.375 z after conversion. I applied the paper's own conversion (`getInterpTimes.m`) throughout.
- **Critical: six sessions are deposited twice** (three PPTs, three sociability tests). One pair (V9936) has different dF/F lengths.
- **Minor:** V6413's PPT is split over two files with nothing linking them.
- **Minor:** `exclude_flag` is False in every file. The paper's exclusions are listed only in Supplementary File 1.
- No other dataset by the paper's authors was found.

**About the paper:**
- The Fig. 1 legend's trace counts for the AG and non-AG panels are swapped; the legend's own F-test degrees of freedom show it.
- The Fig. 1p AUC statistic is a copy of the peak statistic, and the Fig. 3c EMD of 0.068 is a misprint; Supplementary File 1 gives 0.0003 and 0.675.
- Code mismatch: for PPT chamber entries and exits, the legend's counts fit the code's event filter, not the Methods' filter that the criterion makes the main reading.

**Assumptions** (outcomes marked `assumed: true`):
- supp6g-l: mount onsets taken without the 2 s clear-baseline rule.
- supp12a-e: rest analysed in the introduction only, because its 37 animals match the paper's t(36). Over all five assays the decrease holds.
- supp12o-r: the tdTomato channel demodulated with a standard lock-in instead of the paper's FFT-band method.

**Questions for the authors** (recorded as a `methods_unavailable` finding): how rest was scored and which assays entered; whether mounts needed a clear 2 s baseline; how the 73.8% figure was computed (no reading tried gives more than 61%); and the survival regression's code and its definition of a sniff-initiated bout.

**Question to a reader** (`questions/long-2026.yaml`): whether the link claim's expected counts should be the swapped legend values. Under those counts the link claim would be reproduced.

### 3. Where the protocol was unclear or missing something

1. Supplementary File 1 was under `paper/`, though the claims file says it was missing. The protocol doesn't say how to handle supplement content the readers never saw. I took method details from it with citations and still ran every reading the criteria name.
2. The link claim's expected values come from a legend that contradicts itself. It isn't clear whether that is a misreading by the claims file or a paper inconsistency, so I did both: a question to a reader and a paper finding.
3. The protocol has no rule for applying a correction to the data's clock. I applied the paper's code's conversion, recorded it as a deviation on every claim, and filed the critical finding.
4. For software that can't be installed (R coxme), I wasn't sure whether to block or substitute a model. I blocked the claim and showed a stratified Cox model that doesn't decide the outcome.
5. The severity table rates "one session deposited as two" critical, even when the file names hint at it. I rated it critical; the verifier reviews it in round 2.
6. The criterion's main reading (the Methods' filter) is contradicted by the paper's own counts, which fit the code. I followed the criterion and reported the code's reading as a variant.
7. Seeds are only defined for claims. For the clock check, which is not a claim, I used `crc32("long-2026/clock-check")`.
8. Some criteria define no partial outcome even when part of the claim holds (supp11y-bb). I used `partially_reproduced` and gave the reason.
9. The per-assay exclusion list from the supplement is embedded in the helper as a cited constant. I treated it as a method detail, not embedded data.

### 4. Runtime and failures

- **Runtime:** the session took about 2 h 10 min (05:35 to 07:45 UTC). The notebook takes about 18.5 min: 12 min streaming the 250 files, 2.5 min for the tdTomato channel, and the rest analysis.
- **Failures fixed during development:**
  - statsmodels' MixedLM failed to converge, so I replaced it with an exact maximum-likelihood random-intercept fit.
  - `np.trapz` no longer exists in the NumPy version used; switched to `np.trapezoid`.
  - The generalized Poisson GLM call needed a different import.
- **Not done:** peak memory was not measured on a subset, as the protocol asks.
- **Git status:** apart from my three paths, it shows untracked dotfiles (`.bashrc`, `.idea`, etc.) and a `scripts` directory that predate my work. I left them alone.
