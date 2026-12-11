I've written the entry at `entries/inagaki-2022`, the record `attempts/inagaki-2022-02.yaml`, and a question for a reader in `questions/inagaki-2022.yaml`. Of the 57 claims, 30 were tested: 16 reproduced, 2 partially reproduced and 12 not reproduced. The other 27 are blocked, mostly because the dandiset lacks the data they need. Lock, check and the clean run all passed, and the handover is built. I did not come across any earlier attempt's results.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-selective-neurons | partially reproduced (4762 cells; 1404 and 2103 selective, against 1926 and 2641) |
| fig1-selectivity-switch | not reproduced (104 against 177) |
| fig1d-population-selectivity-correlation | reproduced |
| fig1f-selectivity-explained | not reproduced, rests on an assumption (39.9% against 71.2%) |
| figs1i-activity-explained | not reproduced, rests on an assumption (67.6% against 87.4%) |
| fig1g-mode-latencies | reproduced (20.5 and 30.4 ms, against 20.0 and 30.4) |
| figs1h-mode-angles, figs1j-mode-decoding, figs1l-trial-correlation | reproduced |
| fig2c-ptlower-silencing-licks, figs2d-ptlower-lick-recovery, fig2g-ptlower-cdresponse-not-dgo | reproduced |
| figs2g-network-effect | reproduced, rests on an assumption |
| fig2e-ptlower-modulated-cells, fig2-silenced-cell-depth | not reproduced (too many modulated cells; depth matches) |
| figs2ij-no-response-trials | partially reproduced |
| fig6b-stimulation-triggers-licks | reproduced, but depends on the seed |
| figs6h-stim-licks-decline | reproduced |
| figs6k-population-similarity | reproduced, rests on an assumption |
| fig6e-stimulation-mode-switch | not reproduced, rests on an assumption |
| fig6e-no-lick-and-omitted, figs6n-dgo-predicts-licks | not reproduced |
| fig7b-perturbation-blocks-licks, fig7c-alm-go-response-lost (44 of 635, exact), figs8f-sinusoidal-modulation | reproduced |
| fig7f-onset-not-correlated | reproduced, rests on an assumption |
| figs8c-licks-reduced-after-perturbation, fig7d-modes-go-response-lost | not reproduced |
| fig7c-ppn-cells-perturbed | not reproduced, rests on an assumption |
| fig7e-attenuation-predicts-no-lick | not reproduced, rests on an assumption, depends on the seed |
| 23 claims needing thalamus, M1, auditory-task, video, whole-cell, slice, anatomy or muscimol data, or lick direction | blocked, data_missing |
| fig5a, figs5d, fig5g, figs6op | blocked, metadata_insufficient |

### 2. Dataset, assumptions, questions

**Version:** I pinned 0.220307.1320. The paper cites no version, and the two published versions have identical assets.

**Problems found in the data** (each has its own notebook cell):
- **Critical:** one session is deposited twice. `sub-HI159_ecephys+ogen.nwb` is byte-identical to the file for session HI159-090418.
- **Major:**
  - 19 midbrain sessions hold fewer units than the paper's code spreadsheet lists (2442 against 2808).
  - None of the thalamus, M1, auditory-task, video, whole-cell or anatomy data is in the dandiset.
  - Midbrain units carry no area labels beyond "MB" and "SC".
  - Only the first lick time is recorded. Early-lick trials have no trial type, and that includes every stimulation-triggered lick.
  - Stimulation code 9 is undocumented.
  - The description of the perturbation codes puts the laser 600 ms after the Go cue; the spike data show it starts 600 ms before, as the Methods say.
- **Minor:**
  - Unit coordinates are labelled mm but hold micrometres.
  - Trial start and stop times are all 0.
  - One session has spikes in a trial that is not in its trial table.
  - The waveform series index the electrodes table from 1.

**Assumptions I made:**
- **Fig 1F and S1I smoothing:** I used the 10 ms boxcar the Methods give for projections. A 100 ms boxcar puts both values inside the paper's intervals (75.4% and 89.0%).
- **fig7c PPN/MRN cells:** I took the "MB" units of the CamKII+ sessions as PPN/MRN cells.
- **Smaller method choices in figs2g, fig6e, figs6k, fig7e and fig7f:** each is stated in that claim's deviations.

**Questions for the paper's authors** (recorded as findings):
- How were the rates smoothed for Fig 1F and S1I?
- How were the cells counted for Fig 2E?
- Which 21 sessions form Fig 6E, and how were trial types assigned to stimulation-lick trials?

**Question for a reader:** the figs8c criterion counts trials whose first lick falls 0.6 to 1.5 s after the Go cue. In control trials mice lick before 0.6 s, so the measure cannot show reduced licking after the laser.

### 3. Where the protocol was unclear
1. The duplicate file's own session id shows the duplication, but the severity table lists a double deposit as critical. I rated it critical; the verifier reviews it in round 2.
2. When the seed drives both the trial split and the bootstrap, the protocol does not say which to vary across the five seeds. I varied both.
3. figs5d is blocked only because it reuses fig5a's method. I applied the rule that a claim depending on a blocked claim is blocked.
4. For Fig 1F, the readings straddle the paper's value. I adopted the best-supported reading as an assumption instead of blocking the claim; that is a judgement call.
5. It is unclear whether `measured` should be given when a claim has no expected values. I gave one for figs1l only.
6. The figs8c criterion cannot work with first-lick-only data. I tested it as written, showed a variant, and asked a reader.

### 4. Runtime and failures
The notebook runs in about 13 minutes with a peak of 3.2 GB, executed twice from a clean environment with identical outputs. Work ended at 11:30 UTC, well before the 14:24 cut-off. Nothing failed. The first versions of the helper hit two problems, an unexpected experiment description and a spike trial id beyond the trial table, and both are fixed. Nothing is committed.
