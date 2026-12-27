**A. Outcomes**

There are 34 claims in the claims file. The notebook's status table has the same 34 ids, with 1 tested and 33 blocked. No attempt record was supplied, so I could not compare counts with one.

| Claim id | My outcome | Reason |
|---|---|---|
| pyr-resting-potential-in-vivo | not_reproduced (weak test) | Reading (a), the first 1 s, gives -57.2 ± 7.1 mV. Reading (b), between gratings, gives -63.5 ± 3.3 mV. Both have n = 4 and both miss -70.2 ± 1.8 mV (cell 20). The criterion has no partial outcome, and every variant of both readings in cells 20 and 21 also fails. The sample is 4 assumed cells against the paper's 16, and the series resistance exclusion could not be applied. |
| fig1c-uipsc-amplitude-in-vivo, fig1d-uipsc-slope-in-vivo, fig1e-uipsc-decay-in-vivo, fig1f-uipsc-charge-in-vivo, fig1ab-2ab-example-pairs-in-vivo | blocked: data_missing | These need voltage-clamp currents. All 36 recordings are membrane potentials (cell 4), and the archive describes only current-clamp recordings. |
| fig2c-pipsc-amplitude-in-vivo, fig2d-pipsc-slope-in-vivo, fig2e-pipsc-decay-in-vivo, fig2f-pipsc-charge-in-vivo, pipsc-saturated, fig3-charge-ratio-in-vivo, figs4-pv-som-most-inhibition | blocked: data_missing | Same reason: no currents. There are also no light intensities. |
| figs1-light-selective-spikes | blocked: metadata_insufficient for the SOM part, data_missing for the rest | SST/05-28_5 and SST/05-28_10 do appear to hold the light protocol (cell 18, and B2 below). Pulse times and laser intensity are absent, and the criterion requires 18 or 20 mW/mm². No PV recording and no ChR2-negative cell shows the protocol. |
| figs1l-light-spike-latency | blocked: metadata_insufficient for the SOM part, data_missing for PV | Latency needs the pulse onset, and the files hold only `data` and `fs` (cell 3). |
| figs2ef-chr2-expression-specific | blocked: data_missing | No histology or cell counts are in the file list. |
| figs3-ttx-blocks-pipsc, fig4c-uipsc-amplitude-slices, fig4d-uipsc-slope-slices, fig4e-uipsc-decay-slices, fig4f-uipsc-charge-slices, fig4ab-5ab-example-pairs-slices, fig5cf-pipsc-means-slices, fig5-pipsc-not-different, fig6-charge-ratio-slices | blocked: data_missing | None of the paper's slice recordings are deposited. The archive says `in_vitro.zip` holds Allen Cell Types Database neurons. |
| fig7-pv-suppression-example, fig8a-fs-activation-example, fig8c-pv-suppression, fig8c-pv-activation | blocked: data_missing | The only simultaneous PV and pyramidal pair is 06-08_14. It lasts 14.8 s and has no "during" recording (cells 10 and 15). |
| fig8c-som-suppression, fig8c-som-activation | blocked: data_missing | One of the 11 SOM pairs (07-06) is present. Its three recordings have no state labels and interneuron medians within 1 mV (cell 15). The five- and six-pair counts cannot be tested. |
| fig8-pv-solo-som-chorus | blocked: data_missing | It depends on the four Figure 8c claims. |
| figs5-no-effect-on-neighbor-pv | blocked: data_missing | No two PV recordings share a name, and no injected current is stored. Figure S5 is a slice experiment. |
| pyr-resting-potential-slices | blocked: data_missing | The only slice data are Allen neurons, not the paper's 28 cells. |

**Archive check.** I queried the Figshare API.
- There is one version with nine files, and the eight MD5s the notebook lists for the files it loads match.
- The description says the recordings and protocol are those of Safari et al. 2017, sampled at 20 kHz, in mV, from double current-clamp recordings.
- Nothing listed would unblock a claim. Only the SOM part of the two Figure S1 claims comes close.

**B. Problems**

1. [does not affect a conclusion] **"One date is one cell" conflicts with the notebook's own output (cells 8 and 19).**
   - `AP.sav` has PV neurons with 418 and 1273 spikes. The 06-11 recordings have 418, and 517 + 757 = 1274, so that date appears to hold two PV neurons.
   - SST 06-24 probably also holds two, since its 65 spikes are close to a listed 67. `AP.sav` lists 8 pyramidal neurons for 7 dates.
   - Cell 9 cites only the matches that support the assumption.
   - The outcome holds. If 06-11 is split, my calculation gives about -57.6 mV for (a) and -63.0 mV for (b). Counting each recording separately gives -61.0 and -62.5 mV (cell 21).

2. [does not affect a conclusion] **The light-protocol evidence is under-reported (cells 17 and 18, status table).**
   - Both 05-28 recordings show 24 locked events, 500 ms apart within a pair, at 0.166 Hz. That is 12 paired sweeps, which matches Figure S1 (0.16 Hz, 12 sweeps superimposed).
   - "Data missing" is therefore not the best reason for the SOM part of these claims.
   - Each event has 3 to 5 spikes within 30 ms and none has exactly one, which runs against the claim's "single spike".
   - This is not a refutation. The paper varied intensity from 10 to 20 mW/mm² and duration from 0.1 to 10 ms, and the setting here is unknown.
   - The count uses 30 ms, while the criterion suggests 10 ms after the pulse. The 10 ms count is not shown.

3. [does not affect a conclusion] **The grating schedule in reading (b) is inferred from the same traces it is applied to (cell 12, `FIRST_GRATING`, `PERIOD`).**
   - It is stated as an assumption, and it conflicts with the 6 s cycle in the Methods.
   - The 4 s cycle is well supported: median fold ratio 2.57, against 0.81 at 6 s.
   - The inferred windows fall in the hyperpolarized half of the cycle, which biases (b) toward the paper's value. It still fails.

4. [does not affect a conclusion] **Six of 19 pyramidal recordings (3 of 7 dates) are left out for scale (cells 6 and 7).**
   - The exclusion is reasonable and disclosed, and the variant scaled by 10 also fails.
   - It contradicts the archive's statement that units are mV, and it cuts the sample to 4 cells.
   - `AP.sav` holds spike thresholds in mV per neuron, which could have tested the scale. It was not used for that.

5. [does not affect a conclusion] **The size of the miss in (a) depends on one poor recording.** Pyr/07-12_13 sits near -30 mV. Without 07-12, (a) is -64.0 mV and (b) is -65.3 mV (cell 21), and both still fail.

6. [does not affect a conclusion] **The 5th percentile gives -70.4 mV, inside tolerance (cell 20).** It is not a reading in the claims file, and it falls outside tolerance in all four variants of cell 21. It must not be used as support. It does suggest that a down-state definition of rest could explain part of the gap.

7. [does not affect a conclusion] **"No current was injected in the pyramidal cells" is assumed and cannot be checked (cell 19).** It is stated as an assumption. The liquid junction potential is also unknown, as the criterion says.

8. [does not affect a conclusion] **The 07-06 pair is dismissed on medians and firing rates only (cells 15 and 16).** Three consecutive 51 s paired recordings could be a before, during and after set. Interneuron spikes go 129, 85, 97 and pyramidal spikes 37, 34, 29. The conclusion of no clear suppression is reasonable, but the during-grating responses are not shown.

9. [does not affect a conclusion] **`fold_ratio` is described as 1 under no locking, which holds only for uncorrelated noise.** On simulated slow noise its median was about 0.5 at 4 s and 0.6 at 6 s, with 95th percentiles of 1.2 and 1.4. The threshold of 2 is therefore conservative.

**Checks that passed**
- On synthetic traces, `spikes`, `no_spike`, `between_gratings`, `binned` and `circular_correlation` behaved correctly.
- The probability of 0.38 and the 3.6 and 1.9 SEM figures in cell 21 are right.
- Every reported number derives from the loaded files, and the expected values match the claims file. There is no training or test split, so leakage does not arise.
- Every quote in the claims file is in the paper or supplement text. I found no misreading of the paper.

**C. What I could not check**

1. Which recordings belong to which cell. A table matching each recording's spike count and threshold to the `AP.sav` neurons would help.
2. The true scale of the six excluded recordings. The same `AP.sav` thresholds, printed beside thresholds measured from the traces, would test it.
3. Whether `Demo.zip`, `in_vitro.zip` or the code contain stimulus or state information. Cell 3 prints only file counts by folder. File names and variable lists would settle it.
4. The contents of `Read Me.pdf`. The notebook says it was read and not used, and does not quote it.
5. The shape of the 05-28 light responses. A plot of the 24 events at a millisecond scale, with counts in a 10 ms window, would show whether the extra spikes are real or detection artifacts.
6. Whether the 07-06 pair includes a manipulation. Per-grating spike counts and depolarization areas for both cells in recordings 4, 5 and 6 would show it.
7. Series resistance, injected current and which 16 cells the paper averaged. None of these is in the notebook's outputs or the archive's description.
