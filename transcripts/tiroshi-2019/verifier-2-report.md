**Verifier report, round 2: Tiroshi & Goldberg 2019 on CRCNS snr-1**

The claims file has 17 claims and the attempt record gives 17 outcomes. I read the re-executed notebook's outputs, `snr.py`, the README and the attempt record. One check was new this round: I ran `snr.prc_cell` on a simulated pacemaker whose PRC is zero, in `$TMPDIR`.

### 1. Outcomes

| Claim | Record | Agree? |
|---|---|---|
| soma-diameter | blocked (data_missing) | Yes (cell 16). |
| fig2e-phase-shift-full-field-larger | reproduced | Yes. Clustered p is 1.2e-6 to 1.7e-8 (cell 20). |
| fig2f-amplitude-comparable | partially_reproduced, assumed | Yes. The per-cell assumption is stated and reasonable, since Fig 2F shows n = 6 box plots. The 1.5 Hz correlation (p = 0.005) breaks the criterion as written (cell 23). |
| figs1-voltage-independence | reproduced, assumed | Yes, under the criterion. The holding-potential variant is not required and is reported as failing (clustered p = 0.029). The assumption is the same as fig2f's and is stated. |
| table1-cable-fit | not_reproduced | Yes (cell 29). |
| figs1-rho-minus60 | not_reproduced | Yes (cell 32). |
| fig3c-rise-time-larger-full-field | reproduced | Yes. The constrained fit and the model-free measures agree (cell 37). |
| figs2-decay-not-different | reproduced | Yes, under the Eq 9 test (p 0.49 to 0.97). Caveat: two model-free decay measures differ (p = 0.017 and 0.014, cell 40), and the record reports this. |
| fig3d-prc-distinct-earlier-peak | reproduced | Yes, as the criterion is written: reading a, θ 0.802 and 0.733. The outcome rests only on OLS tests that treat each cell's 50 bins as independent. Clustered by cell p is 0.23 to 0.26, and the paired SRT gives p = 0.31 with 10 of 19 cells in the claimed direction (cell 46). The record says this, but the README's "Reproduced" does not. |
| fig3d-prc-type-one | not_reproduced | Yes under the criterion. See point 3, new item (a). |
| fig4b-barrage-raises-rate | partially_reproduced | Yes (cell 54). |
| fig4b-rates-similar-across-conditions | reproduced | Yes (cell 57). |
| fig4c-psth-peak-delayed | reproduced, assumed | Yes, narrowly. The delay passes only on reading b (model peaks, 16 ms), the edge of 12 ± 4. The empirical argmax gives 20 ms, and only about 20% of cell resamples fall in 8 to 16 ms (cell 60). The onset assumption is stated and reasonable; the first-pulse reading would give partial. |
| fig5-current-entrainment | partially_reproduced | Yes. Note that the criterion defines no partial outcome, so partial is a judgment. That judgment follows my round 1. |
| fig6-model-locking-phases | reproduced | Yes (cell 70). |
| fig6i-full-field-locks-later | reproduced | Yes, under one reading only (wcirc). The bootstrap is now consistent (cell 73). |
| fig6i-entrainment-efficacy | reproduced | Yes (cell 76). |

Assumptions not flagged as such: the record's deviations for fig5 and fig6i call the time-gap grouping of trials into cells an assumption, but neither outcome is marked `assumed`. Neither outcome depends on the grouping, so this is acceptable.

### 2. Statements the outputs do not support

- **Cell 47:** "5e-21 to 9e-24 for the trimmed variant". Cell 46 prints 4.91e-21, 4.33e-19, 9.03e-24 and 4.59e-20, so the range is 4e-19 to 9e-24.
- **Cell 77 and the fig6i-entrainment-efficacy notes:** "among trials with detuning below 0.3 the order holds (locked fractions 1.00, 1.00 and 0.67)". Cell 76 prints 0.636 for proximal.
- **Cell 68 and the fig5 notes:** "the detuning of each current-injection trial from the nearest multiple of f0 is at most 0.33, so no trial was driven far from f0 and its multiples". Cell 67 shows 1:1 locking at about 1 spike per stimulus cycle (0.92 to 1.09) well away from f0:
  - cell 3, trials Cell1–Cell3 at f/f0 1.27 to 1.40;
  - cell 4, trial Cell13 at f/f0 1.95 (0.92 spikes per cycle);
  - cell 5, trial Cell15 at f/f0 1.55.

  That is not locking at a harmonic. The f0 behind this is reading (b), which is circular.
- **fig4b-rates notes:** "The proximal and full-field recordings of each CellN are the same neuron recorded minutes apart (file times)". No printed output shows the barrage file times. The fig3d paired SRT and the cluster variant rely on this pairing.
- **README:** "the separation of spikes from noise in every cell-attached and perforated-patch recording". Cell 43 shows it in 95 of 97 entrainment trials; Proximal Cell25 and Cell36 overlap.
- **README:** "seven of them streaming". Cell 1 prints 270 s for streaming.
- **fig4c `measured`:** lists σ = 0.05 for both conditions. That is the fit's lower bound in all 8 fits, not a measured value (cell 60).

All other numbers in the "**Result:**" cells, the Summary, the README and the record's notes match the outputs. The record's `verifications` section states my round-1 reasons faithfully, and every numbered problem plus the chance-level point and section C appear under the right claims.

### 3. Round-1 points

**Resolved**
- **1 (spike detection).** Detection is shown and the threshold is now 0.2. My hypothesis that missed spikes cause the offset is refuted: C stays at about −0.02.
- **3 (merged Eq 9 fits).** Addressed by the constrained fit and the model-free measures.
- **6 (pseudoreplication).** Clustered variants are added.
- **7 (bootstrap).** Each resample is now averaged as the observed statistic, centred on the resamples' own centre (`snr.py:719`).
- **9 (Spearman pooling).** A within-condition variant is added.
- **10 (trials below 2.5 Hz).** A 2.5 to 21 Hz variant is added.
- **Chance level.** Per-trial levels are now shown.
- **Section C, equations.** Written out in cell 2.
- **Section C, grouping gaps.** Printed in cell 10.

**Remaining, bearing on conclusions**
- **2 (fig3d).** The per-cell θ order now holds (0.674 vs 0.660), but both are outside tolerance. The condition difference is not significant at the level of cells (p 0.23 to 0.31).
- **4 (fig4c).** The delay is at the tolerance edge and poorly determined. With σ fixed at Table 1's values, full-field θ is 0.808, just outside tolerance.
- **5 (fig5).** f0 is circular, and there is 1:1 locking far from f0 (see point 2).
- **8 (claims file, fig3d-prc-type-one).** The criterion still judges the PRC against zero; the question has been sent to a reader.

**New: the PRC offset is an artifact of the method (affects fig3d-prc-type-one, and A and C)**
- Pulse counts per phase bin grow with ISI length, so regressing ISI on those counts gives a positive coefficient in every bin even with no PRC at all.
- I simulated pacemakers with no PRC (ISI 80 ms, CV 0.16, 25 repetitions of 5 s) and ran `snr.prc_cell` on them. The fitted C was −0.014 with pulses every 2.2 ms (proximal-like) and −0.017 with pulses every 6 ms (full-field-like). The notebook's C is −0.021 and −0.025.
- So the uniform negative offset behind the not_reproduced outcome mostly comes from the method, not the data. The paper's C (−0.004) suggests it corrected for this somehow.
- The outcome under the criterion stands, but the notes should name this cause, and it strengthens point 8.

### 4. Critical findings

No finding in the record is rated `critical`. I would rate **finding 1** (metadata_error, entrainment "cells", cell 10) critical instead of major:
- Cell 10 shows what it states: 97 "CellN" entries, each a single trial, which group into 6 recording blocks with within-block gaps of at most 6.1 min and between-block gaps of 40.7 and 49.7 min.
- Trials are filed as cells, and the description calls them "the various cells recorded". That is one unit deposited as many, under a wrong label.
- No identifier in the files shows this; the cells can only be recovered by inference from file times. An analysis that takes CellN as a cell gets n, per-cell natural rates and the per-cell statistics wrong.

The other findings' ratings are right. Finding 7 (cell 14) names the same three neurons as different cells at −60 and −50 mV. It only matters for cross-voltage pooling, which the paper does not do, so minor is acceptable. The Cell6 split is visible from the File1/File2 names.
