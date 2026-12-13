**Verification report, round 2: Neyhart et al. 2026 on DANDI:001865**

The claims file has 31 claims. The attempt record has 31 outcomes: 15 reproduced, 9 partially reproduced, 3 not reproduced and 4 blocked. 20 of them are marked `assumed: true`.

### 1. Outcomes

**I agree, and the assumption is stated and reasonable:**

| Claim | Assessment |
|---|---|
| supp1a-uncorrected-run-dip | Agree (cell 23). |
| supp1a-uncorrected-dilation | Agree (cell 26). At 140 px/mm the result needs the wider window. At 70 px/mm it holds everywhere. The header leaves the window open. |
| supp1b-artifact-depth | Agree (cell 29). Both readings hold, but the base is one mouse with 22 or 16 runs per depth. |
| supp1c-static-fluorophores | Agree with the letter of the criterion (cell 32). The NE-mut "rise" is +0.0002, which is weak. |
| supp1c-artifact-wavelength | Agree (cell 35). |
| supp1d-ach-artifact-small | Agree (cell 97). |
| supp1e-mapple-undercorrection | Agree (cell 38). |
| fig1e, fig3d, fig4f, supp5c | Agree (cells 44, 71, 89, 105). |
| supp2a-scaling-in-uncorrected | Agree (cell 53). Under the raw-speed variant both halves hold (cell 111). The record states this. |
| supp2b-nemut-no-dilation-scaling | Agree (cell 60). |
| fig3c-model-correction-run | Agree with partial (cell 68). |
| fig4c-ne-lags-axons | Agree (cell 77). |
| supp5b-deconvolved-peak-timing | Agree (cell 102). The result holds under every λ and T_off. |
| fig5e-aged-cohort | Agree (cell 92). |

**I agree, but the assumption is fragile:**

- **fig1d-corrected-run and fig2a-regions (reproduced, assumed offset selection).** The assumption is stated. The support for it is circumstantial:
  - The ratios match Figures 3C and 4C (cell 41).
  - Figure 2D's 56 to 57 runs per bin imply a ratio of about 0.54 of 422, against 0.73 here.
  - The within-SEM test gets easier as n falls. For example, SS1 control-on-sensor is +0.0086 ± 0.0083 with all runs and +0.0085 ± 0.0111 with quiet-after runs: the same mean, and only the SEM changed.
  - The return fails under the raw-speed rule. Under the 5 s rule it fails in M1 and in one direction (cell 111).
- **fig2d-sustained-after-offset (reproduced, assumed).** Seven of eight combinations are ordered (cell 63), so I now agree. The variants compute only the mean level, not the half-decay time.
- **fig2b-run-duration-scaling (partial, assumed).** I agree under reading (a) (cell 50). NE-mut also "scales" under that reading.
- **fig2c-dilation-scaling (partial, assumed).** I accept partial, but the result depends on the readings:
  - At 140 px/mm, 1 of 8 combinations is partial and 7 are "not" (cell 57).
  - At 70 px/mm, two combinations meet the full criterion (quiescence b; cell 57). The record does not mention this.
- **fig4d-offset-decay (partial).** I accept partial with a caveat. The criterion asks for NE tau > axon tau "under the readings". The fits without an offset give axon > NE (200 and 60.7 s, cell 80), and the raw-speed rule gives NE 2.91 against axon 3.48 s over 10 s (cell 111).

**I disagree:**

- **supp5d-deconvolved-fast-clearance: I would record reproduced (assumed deconvolution), not partial.** The fit without an offset is a reading the fig4d criterion allows. Under it, λ×1 with T_off by area gives 0.35 and 0.38 s, which is at most 0.45 s (cell 108). The mean trace falls from +0.0189 at 0 s to −0.0004 at 1 s. The stated reason for adopting free-offset fits (the axon fit in fig4d hits its bound) concerns the axon, not the deconvolved NE fit. The record itself says "without an offset the outcome would be reproduced".
- **fig4e-peak-timing and fig4c-axon-ne-run (partial).** Neither criterion defines a partial outcome. Read strictly, both are not reproduced:
  - fig4e: medians 14.7% and 63.0%, both outside tolerance (cell 83).
  - fig4c-axon-ne-run: the axon trace is −0.0007 at offset and falls below baseline (cell 74).

  Partial is acceptable only if the protocol allows it where a criterion does not define one.
- **fig3b, fig5b, fig5cd, supp6 (blocked, too_large).** The reason is plausible, but the timing (1.6 s per batch) was measured outside the notebook and no printed output shows it. The arithmetic checks out: about 12, 56 and 70 minutes. One fig3b model (about 12 minutes) or one fig5b split would test part of the criterion.

**Assumptions not marked:** the README table and the Summary (cell 113) leave "(assumed)" off fig4c-axon-ne-run, fig4d, fig4e, fig4e-by-duration and fig4f, all of which are `assumed: true` in the record.

### 2. Sentences the printed outputs do not support

- **Cell 42, and the fig1d deviation:** "so the paper's offset traces count such runs only". This is an inference stated as fact. Figure 2D's bin counts give a different ratio (0.54).
- **Cell 33, and the supp1c notes:** "The rise is clear of the SEM only in GFP". This is true at 140 px/mm only. At 70 px/mm the mApple rise is SEM clear (cell 32).
- **fig2c notes and cell 58:** "At 70 px/mm the result is partial under both peak windows and both directions". This holds for quiescence (a) only. Under (b), two combinations give the full outcome (cell 57).
- **Cell 113:** "their fluorescence ends after a fifth or a third of the session". Cell 8 shows the fluorescence spans about a fifth or a third of the session but ends at 620, 650 and 814 s of sessions that run to 1,808, 1,604 and 1,769 s.
- **Cell 113:** "the axon deconvolution is CaImAn's OASIS method". It is a reimplementation in `ne.py` (`constrained_foopsi_ar1`), not CaImAn itself.
- **Missing variant results:** the fig2b response says the variants are shown "for every run-based claim", but the fig4d and fig4e-by-duration notes leave out results that change them:
  - fig4d under raw speed: NE tau 2.91 s, below the axon's 3.48 s.
  - fig4e-by-duration under raw speed: the axon median is above NE in Q1 (0.38 against 0.30 s), so the criterion fails (cell 111).
- **Timing in the fig3b, fig5b and supp6 notes:** not shown in any printed output.
- **Finding 1 says the pupil runs to 1,808, 1,604 and 1,769 s.** Cell 8 prints the treadmill and prediction spans, not the pupil span.

Everything else I checked matches the outputs: the remaining Result cells, the Summary, the README, and the numbers in the record's notes.

**Round-1 reasons:** the record states my round-1 reasons faithfully, in my words, for all 31 claims. The second half of my problem 15 is not recorded anywhere in the attempt record: the control-on-sensor regression, followed by subtracting beta times the control, is dimensionally inconsistent.

### 3. Round-1 points

**Resolved:**
- **1, axon deconvolution:** it now runs on the native, unfiltered trace with a noise constraint. The synthetic check gives r 0.961 against 0.825 (cell 100). AR(1) in place of AR(2) is stated.
- **2, run rule:** taken from reference 23 now, with both variants run.
- **5, block reasons:**
  - I was wrong in round 1 that the brightness-bin traces are absent: cell 3 shows 10 per file in the legacy, dual and axon files.
  - Retraining is no longer blocked as metadata_insufficient. All four retraining claims are now blocked as too_large, which section 1 covers.
- **6, offset selection:** both selections are now run.
- **8, stale status table:** cell 0 is updated.
- **9, `rise_then_fall`:** the SEM-clear variant is now printed.
- **11, depth pooling:** same-depth fields are now averaged.
- **12, `fit_tau`:** fits at the 200 s bound are now counted.
- **13, betas:** the out-of-range betas are now listed.
- **14, fig5e RMSE:** the choice of the unscaled RMSE is now justified.
- **Section C:** units (cell 3), the predicted_NE target (cell 95), clock checks (cell 5), and k=70 for supp1c and fig4f.

**Remaining, bearing on a conclusion:**
- **Pupil scale (problem 3).**
  - 140 px/mm finds a tenth of the paper's dilations.
  - The per-file lower bound (median 34 px/mm, cell 21) does not pin the scale.
  - fig2c ranges from not reproduced to reproduced across scale and readings.
- **Offset-selection evidence for fig1d and fig2a:** the within-SEM test is lenient and the raw-speed variant fails (section 1).
- **supp5d outcome:** see section 1.
- **λ centre (problem 4):** reference 23's rule replaces the claims file's "minimizes ringing" centre, and the record does not flag the departure. It matters for supp5d only. The axon AR decay times run up to 7.55 s, which is implausible for GCaMP8s.
- **Control-on-sensor direction (problem 15):** not recorded. It affects claims judged "under both directions".
- **Partial outcomes where the criterion defines none:** fig4e and fig4c-axon-ne-run.
- **mApple clock:** not established (3 of 14 GRAB-NE series within 5 s, cell 5). This affects supp1e.

### 4. Critical findings

Neither finding's `output` label (`finding-legacy-plane-clock`, `finding-duplicate-fields`) exists in the notebook: the cells have no tags and the labels are not printed. The cells that show the content are identified below.

**Finding 1 (legacy plane on a wrong clock): shown, and critical is right.**
- Cell 8 shows the three sub-22708 legacy files:
  - Raw data identical to one depth field (r = 1.000).
  - Frame intervals 5.00, 5.00 and 3.00 times shorter than the depth file.
  - Fluorescence 328–620, 416–650 and 348–814 s, against treadmill to 1,808, 1,604 and 1,769 s and predictions to 1,785, 1,583 and 1,748 s.
- Cell 7 shows the duplication.
- This is one recording deposited as two, with signals on different clocks. Nothing labels it.
- Version 0.260610.2136 is the version run (cell 0). No `fixed_in` is given.

**Finding 2 (six duplicated GRAB-NE fields): shown, and critical is right.**
- Cells 7 and 13 show six segregated-ROI GRAB-NE fields identical to six legacy files (rank r 1.0, identical True).
- The identity check covers only the first 3,000 raw samples. The statement says "identical raw data".
- One recording deposited as two inflates pooled counts silently.
- Version 0.260610.2136 is the version run. No `fixed_in` is given.

**Not rated critical, but possibly critical:** the axon-indicator label finding (rated major; cell 15). If the files' rNE1.0/rNE0.3 labels are wrong, this is data filed under the wrong label, which would be critical. Since which assignment is correct was not established, major is defensible.
