**A. Outcomes**

The claims file has 34 claims. The notebook treats all 34 as blocked, and I agree with each block. For every block I also checked the archive through the API: all 268 assets are `.nwb`. Their `variableMeasured` is ElectricalSeries+ElectrodeGroup (5 subjects), Units+ElectrodeGroup (7 subjects) or Units alone (6 subjects). No asset holds waveforms, temperature or simulation output.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-flexible-no-artifact | blocked (data_missing) | No rigid-electrode trace exists. The files whose device is the rigid NeuroNexus A1x32-Poly3 probe hold spike times only (cells 7, 11), and the criterion says the claim is then not testable. The flexible half (cell 24) argues against the claim: 3 of 5 recordings at 1300 kPa have a trial-averaged peak-to-peak of at least twice baseline (2.7 to 5.0), and none of these files has units. |
| fig1m-vibration-peak | blocked (data_missing) | No rigid traces. Flexible recordings at 1300 kPa: the peak ratio is above 10 in none, and above 3 in 1 of 5 (F2) and 2 of 5 (F1, 20 s approximation) (cell 24). |
| fig1n-artifact-linear | blocked (data_missing) | No rigid traces. Cell 27 is a flexible-electrode variant only. |
| figs1c-snr-over-weeks | blocked (data_missing) | No subject has weekly recordings. BH589 was recorded on two dates three months apart; every other raw-trace subject on one day (cell 4). |
| fig2i, fig2jl, fig2m, fig2no | blocked (data_missing) | These are simulation outputs. All assets are NWB recordings, which I confirmed on the archive. |
| fig7a-cell-type-sorting | blocked (data_missing) | Every units table has only `spike_times` (cell 7). No file has both units and raw traces (cells 7, 9). The archive metadata shows no waveform series. |
| fig4-cell-type-pattern, fig4a, figs3a, fig4efh, fig4ae, fig4bf, disc-30hz-delayed-dominant, fig4dh, fig5-dc-1300-factor, fig5-dc-1300-60-highest, fig5-dc-100, fig5-dc-pressure-factor, disc-dc-profile-shift, fig5cg, fig6-prf-factor, fig6-prf-1300-highest, fig6-prf-100, fig6cg, disc-prf-rise-then-rsu-decline, disc-high-pressure-makes-effective, disc-sham-no-response, disc-no-cumulative-trend (22) | blocked (data_missing) | Each `depends_on` fig7a, and each criterion is stated per RSU or FSU (including disc-sham Z1 and disc-no-cumulative). Without cell types no criterion can be applied. |
| figs2-arf-spike-rate-correlation | blocked (data_missing) | It needs RSU time-locked means through fig4a. |
| figs5-temperature, figs5d-temperature-time-course | blocked (data_missing) | The archive has no temperature series. |

No claim states a chance level, so there was none to compare.

**B. Problems**

1. [does not affect a conclusion] The units in the rigid-labelled files (kind B, device "A1x32-Poly3-10mm-50-177-A32", a NeuroNexus rigid silicon probe) may contain artifact.
   - **Phase locking:** time-locked spikes lock to individual ultrasound pulses, with vector strength up to 0.81 and circular SD about 50 to 150 µs at PRF 1500 to 4500 Hz. Locking appears from 700 kPa up; baseline values are at most 0.041 (cells 19, 20).
   - **Why it matters:** the paper says rigid electrodes produce vibration artifact at high pressure, so these units may include sorted artifact.
   - **Unit counts:** BH674, BH675 and BH680 have exactly 64 units in nearly every file, and the units-only files (kind C) have exactly 96. That suggests per-channel units, not curated single units.
   - **Notebook coverage:** these points are not checked or tied to the paper in the visible cells. Any future cell-type-free use of time-locked responses from these files would be affected.
2. [does not affect a conclusion] `series_of` / cell 22: the 1500 Hz, 30% DC, 100 kPa group pools the pressure-series `1500_200_10V` files with the `1500_300_10V` files from the DC and PRF days. That gives 9 files from 7 subjects, against 3 subjects at the other pressures. The same group also enters the dc_100kPa and prf_100kPa series. Cell 22 also includes 90% DC, which the paper does not test, and pools all shams (S2 only; S1 is not shown). The table is descriptive only.
3. [does not affect a conclusion] `raw_windows` indexes samples as `onset × rate`. It never reads the ElectricalSeries `starting_time` value or the `conversion` attribute. BH589 and BH625 show no rise in the multi-unit (MUA) rate in the time-locked window (cell 24), so trace-to-trial alignment for those two subjects is unverified. Cell 18 says the raw-trace clock is checked, but that check only holds for BH627, BH633 and BH643.
4. [does not affect a conclusion] Cell 24 approximates reading F1 (whole recording) with a 20 s stretch. It is stated as a deviation. The stretch contains only about 10 stimulation windows, so a stimulus-locked peak is diluted. This matters only for a blocked claim.
5. [does not affect a conclusion] `unit_responses` (cells 15, 22) uses every trial in a file, from 346 to 502. That matches neither T1 nor T2 for files with fewer than 500 trials. Descriptive only.
6. [does not affect a conclusion] Cell 27 selects subjects with F2 > 1.5. That threshold is the author's own and is not stated as an assumption. It is a variant only.
7. `parse_identifier` makes two assumptions: the second identifier field is read as µs or as cycles, and 10 to 50 V maps to 100 to 1300 kPa. I tested it on synthetic identifiers and it behaves as documented: `1500_600` is 90% at 50 V and 60% at 10 V, `4500_67` gives 30.1% and so falls outside every series, and `300_15000` gives NaN. Both readings fit the dataset description and are reasonable. The helpers `unit_responses`, `psth`, `vector_strength` and `peak_ratio` returned the correct values on synthetic spike trains and sinusoids.

**C. Not checked**

- **Kind B units:** I could not tell whether the rigid-labelled units are real neurons or artifact, or whether they are the paper's units. Two outputs would have settled it: per-unit inter-spike-interval violations, and spike times compared across units of the same file (duplicates or coincident spikes at pulse phase).
- **Raw-trace alignment:** I could not check it for BH589 and BH625. Printing `ElectricalSeries/starting_time` and `data.attrs['conversion']` for the raw-trace files (kind A) would have.
- **Sham on its own:** whether the sham shows no response in all units pooled (a cell-type-free version of disc-sham Z1) is not computed. A signed-rank test of the sham units' responses against 100% would show it; per-file sham means of 96.9 to 104.1 (cell 15) suggest it would not be significant. It would not change the blocked outcome, because the criterion is per cell type.
