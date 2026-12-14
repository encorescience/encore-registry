I did steps 1 to 6 of the Author protocol on DANDI:001790, pinned at 0.260921.2038, the only published version. The entry passes `check` with 0 errors, and `run` executes the notebook in 97 s from a clean environment. The verifier's package is in `executed/bressan-2026/handover/`. Nothing was committed.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1e-peak-frequency | not reproduced: the Control Baseline spectrum peaks at 2.57 Hz under both of the criterion's frequency ranges; below 1 Hz all eight spectra peak at 0.26 to 0.32 Hz |
| fig2d-control-stim-005hz-peak | not reproduced, assumed (peak at 0.065 Hz with the Stim hour; it reproduces with three 200 s segments) |
| figs5-fft-peak | not reproduced |
| fig2b-bfi-no-change | reproduced |
| fig2b-bfi-trends | reproduced |
| fig3b-sex-bfi | partially reproduced (-0.0455 against -0.04 ± 0.005, p = 0.009) |
| fig3c-genus-stim-vs-baseline | partially reproduced, assumed (0.118, p = 0.048, against 0.26) |
| fig3c-genus-vs-control-stim | reproduced, assumed (0.29, p < 1e-4 under every reading) |
| fig3c-drop-stim-to-0min | not reproduced, assumed (-0.06, p = 0.39) |
| fig3c-genus-30min-vs-baseline | reproduced, assumed (0.172, p = 0.004) |
| fig3c-genus-vs-control-30min | reproduced, assumed (0.21, p = 0.001) |
| fig2e-control-stim-vop-trend | reproduced |
| fig3d-sex-vop-ns | reproduced, assumed (p = 0.064; significant under the Baseline-mean normalization) |
| figs6-vop-stable-during-stim | reproduced, assumed |
| fig5b-24h-vop | partially reproduced |
| fig3d-craniotomy-age-vop, figs7-whisking-not-different, fig5c-variability-control, figs11-isoflurane | blocked: data missing |
| fig4a-bfi-posterior-decrease, fig4d-vop-during-stim-both-groups, fig4d-vop-30min-all-regions | blocked: metadata insufficient |

### 2. Dataset, assumptions and questions

**What the dataset holds.** Counts match the paper: 50 sessions, 18 GENUS and 32 Control, 18 mice (9 male, 9 female), and 24 h data in 11 GENUS and 24 Control sessions. Each file has the region-of-interest blood flow series: 200 s each for Baseline, 0 min, 30 min and 24 h, and the whole Stim hour. No recording is deposited twice.

**Findings about the data.**
- **Interpolated Stim series (major):** 26 Stim series (7 GENUS, 19 Control) are interpolated from 2 Hz, where the paper says 7 and 7. Nothing in the files marks them.
- **No craniotomy dates (major):** Model 2's days-after-craniotomy covariate cannot be formed.
- **Maps not registered (major):** they have no mask, scale, landmarks or transform, so the atlas parcels of Figure 4 cannot be repeated.
- **Missing recordings (major):** no whisker video, no isoflurane recording, and no 48 to 120 h recordings.
- **Minor:**
  - One GENUS session has no Stim or 0 min series.
  - 21 Stim series contain runs of near-zero dark frames.
  - Nine Stim series are shorter than an hour.
  - Map timestamps are labelled seconds but hold minutes.

**Assumptions** (the Model 2 claims carry `assumed: true`):
- Mouse age in days stands in for days after craniotomy, with no covariate and session count shown as variants.
- Stim is measured over the whole deposited hour, with three 200 s segments shown as a variant.
- Normalization is each series by its own mean, as the Methods say.
- Tests of a marginal mean against zero are unadjusted.

The result under every reading is printed in the notebook.

**Questions for the paper's authors** are recorded as one `methods_unavailable` finding: which part of the Stim hour was used, which normalization, whether the tests against zero were adjusted, how the dark frames were handled, and the frequency range and FFT settings for the spectral peaks. A `paper_inconsistency` finding records three conflicts in the paper: 23 vs 24 Control at 24 h, the longitudinal timepoints, and a repeated confidence interval.

**Question to a reader** (`questions/bressan-2026.yaml`): should fig1e's peak search be bounded above, around 1 Hz, so that a 2.5 Hz respiratory peak is not counted? The answer decides between not reproduced and partially reproduced.

### 3. Where the protocol was unclear
1. Reading (a) in the claims file, "as deposited", assumes the dataset marks the 200 s it used; it deposits the whole Stim hour instead. I treated the whole hour as reading (a) and stated why it is the best-supported choice.
2. The protocol does not say what to do when a model covariate is missing from the data but the claim is still testable. I substituted a proxy as a stated assumption, ran variants, and blocked only the claim about the covariate itself.
3. Step 2 asks for a clock check using conditions or trial tables; here there are no events, and each series starts at its own t = 0. I stated that alignment cannot be checked beyond the period labels and the map timestamps.
4. The rule for claims of absence ("judged on the paper's test alone") does not say what to do when a measurement reading (the normalization) flips the result. I applied the adopted reading, marked it assumed, and showed both.
5. The criterion's quantity sometimes conflicts with a reading the protocol allows. For fig5b, one normalization matches the value but misses a test, and the other passes the tests but misses the value; neither satisfies the criterion's partial rule. I recorded partially reproduced since the effect is present under both, and said so in the notes.

### 4. Runtime and failures
- About 35 minutes of work; the notebook runs in 97 to 99 s, mostly streaming the files.
- No seeds were needed, since nothing uses random draws.
- R is not installed, so the mixed-model tests (Satterthwaite degrees of freedom, Tukey adjustment) are my own Python implementation. Its estimates matched statsmodels on synthetic data; that check was run while preparing and is not in the notebook.
- Two small failures, both fixed:
  - The first notebook run got a 403 from S3 on a HEAD request.
  - One `entry.py` call failed because the dev virtualenv shadowed the system Python.
- A shell read of a tool-result file was denied; I read it with the Read tool instead.
- The repo root shows untracked dotfiles and a `scripts` entry (`.bashrc`, `.mcp.json`, and others). These are `/dev/null` placeholders the sandbox created at 10:15, before I started. I left them alone, but the commit step should not pick them up.
