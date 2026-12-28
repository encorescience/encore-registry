I finished steps 1 to 6 of the Author section. The notebook runs from a clean environment in 8.4 min (1.14 GB peak), `entry.py all` reports 0 errors, and the handover package is built. Nothing is committed. I asked no reader questions and opened no `questions/` file.

The main thing to know: hc-22 holds binned rate maps per cell, not spike times. That rules out all of the paper's shuffle-based significance tests, so 11 of the 22 claims are blocked.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| recorded-and-analysed-neurons | reproduced: 1244 recorded (exact match); 729 analysed under selection reading (b), within 697 ± 69.7 |
| fig1a-place-variance-small | reproduced, resting on an assumption: median variance explained by place 10–19% |
| model-fit | reproduced: 729 cells fitted, 73.8% converged |
| fig3b-preferred-angle-zero | reproduced: 461 of 729 angles in the zero bin, V-test p < 1e-16 |
| supfig3-angular-sampling | not reproduced: tuning gets *weaker* when only the most evenly sampled bins are kept (0.37 vs 0.42) |
| fig2cd-variance-increase | not reproduced: mean fractional increase 0.23 (expected 0.12), largest 6.4 (expected 0.6) |
| fig3a-negative-modulation | not reproduced: 59% of cells have negative g (expected 38%) |
| fig3c-reference-point-locations | not reproduced: 78% inside, 10% near, 12% distal (expected 64/7/29) |
| fig3e-no-central-clustering | not reproduced: the paper's own test finds significant clustering (25 of 100 bins) |
| fig3g-no-place-reference-correlation | not reproduced, resting on an assumption: r = 0.29 and 0.25 for points inside the box |
| fig1a-spatial-information, fig1d, fig1f, fig2b, supfig4 | blocked, data missing (spike times) |
| fig3f-distal-south-east | blocked, metadata insufficient (which way is north) |
| other-environments-similar, significant-cells-same-parameters, supfig9 (×3), cutoff-robustness | blocked, because they depend on blocked claims |

### 2. The dataset, assumptions and questions

**Pinned file.** `hc-22/live/RatesNew10BinsEnvABC.mat` (description v0.71). It is the newest file, and the archive says the older v0.61 zip "had errors". I listed the older file's layout but did not analyse it.

**Problems found in the data (8 findings recorded):**
- **No spike times or raw positions**, although the paper says raw data are at CRCNS (rated major). I rebuilt the heading shuffle from per-bin spike counts. The share of significant cells then ranges from 8% to 98%, depending on how many spikes share a video frame, which the file cannot tell. The time-shift test flips the same way.
- **Trajectory columns are mis-described.** The descriptor calls them bin indices; they are continuous positions in unstated units, plus angles in degrees.
- **Counts and session lengths differ.** The descriptor says 1326 neurons; the file holds 1244 (the paper's number). 13 sessions run longer than 40 min.
- **Arrays are missing.** Several arrays the descriptor lists are absent, and only the zero time-delay is present.
- **The reference-point rate arrays can't be matched to cells** (rated major). They hold 4008 cells against 1244.
- **Whether +y is north or south is not documented** (rated major). This is why fig3f is blocked: if +y is south the claim holds; if north, it doesn't.
- **A speed filter was applied but not documented**, and frames are at 29.97 Hz (the paper says 1/30 s).
- **48 trajectories contain NaN frames** (432 in all).

**Assumptions:**
- For "most significant neurons" (fig1a-place-variance-small), I used the cells with the highest spatial information, since significance can't be computed.
- For fig3g, I counted only reference points inside the box, as the Results text says. Using all fitted cells instead (the legend's wording) would reproduce the claim.

**Variants run:** the model was also fitted with θ averaged over positions within each bin, and under two other readings of the occupancy rule. These did not change any outcome.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
1. What exactly were the criteria for the 697 analysed neurons?
2. How was the sign of g fixed, given that g and θp can trade off (g cos x = −g cos(x − 180°))? And how was a reference point sitting on a bin centre handled?
3. Which neurons enter the Fig. 3g correlation: those with reference points inside the box, or all fitted neurons?

### 3. Where the protocol was unclear, wrong or missing something
1. **Missing data can be reconstructed under an assumption.** The protocol gives no rule for rebuilding a shuffle from binned counts. I showed the reconstruction across 1, 2 and 3 spikes per frame and blocked as `data_missing` because the outcome flips.
2. **The dependency rule blocks testable work.** supfig9c/9d and cutoff-robustness could partly be run on the Environment B and C fits, but the rule blocks them. I followed it.
3. **CRCNS versions.** `crcns.md` says the archive is unversioned, but the bucket keeps an older version under `old/ver061`. I pinned the live file and described the old one in the notebook header.
4. **The clock check doesn't fit binned data.** It assumes trial tables or continuous sessions. I used the whole-number spike counts and the zero-shift peak instead, and stated it as "consistent with" a shared clock.
5. **Seeds for parallel work.** The protocol doesn't say how to seed per-session parallel streams. I derived child streams from the claim's seed (`SeedSequence.spawn`).
6. **Five-seed runs for blocked claims.** Not specified; I ran the claim seed only.
7. **Absence claims.** The protocol says to judge an absence claim on the paper's test alone, yet the fig3g criterion lists two readings that disagree. I adopted one as an assumption under step 1.6.
8. **Severity of missing orientation metadata.** Not covered by the table; I rated it major because it blocks a claim.
9. **Notebook authoring.** No tooling is given. I wrote a percent-format script and converted it to `.ipynb`.

### 4. Runtime and failures
- The notebook takes 8.4 min. The author run took about 1 h 15 min (05:04 to 06:20 UTC).
- Nothing failed in the final runs. One crash during development, from NaN trajectory frames, was fixed by dropping those frames and recording how many there were.
- `git status` lists `.bashrc`, `scripts` and other dotfiles in the repo root. These are sandbox mounts created at 05:03, before I started; I left them alone.
