**A. Outcomes** (48 claims in the claims file; each one is listed below)

| Claim | Outcome | Reason |
|---|---|---|
| fig2-recorded-neurons | blocked (metadata_insufficient) | The Neuropixels units carry no per-unit region and no curation label. Using the file-level location gives 1515 paired ASt, 885 CeA, 0 TS and 633 unpaired units, far above the paper's 193/145/212/71 (cell 17). Mouse counts: ASt paired 10+5=15 and unpaired 4 match; CeA is 6 against 8; TS has no labels. |
| figs9-sustained-only-cs-shock | partially_reproduced | The ANOVA and Tukey pattern holds in 7 of 8 readings (cell 19), but only on 112 of 193 neurons. The >2 s latency group has 112 neurons in 10 mice against the paper's 96±10 in 9, so the neuron count is outside tolerance and the selection differs from the paper's. |
| fig2q-trajectories-diverge | reproduced | Mean cue distance 7.36 against a baseline maximum of 2.87 (all PCs), and 7.16 against 1.94 at 90% variance (cell 22), on 10 of 15 paired mice. With the full PC space the missing unpaired mice cannot change the distance. Per mouse it holds in only 3 of 10. |
| fig3h-cs-decoded-paired-only | partially_reproduced | Mann-Whitney p = 0.0087 at the declared seed, but p = 0.026 to 0.065 at 4 of 5 other seeds (cell 25). 6 paired mice against the paper's 9. The unpaired part cannot be tested because no unpaired mouse has events. |
| figs8-single-trial-divergence | partially_reproduced | Only reading (c), pooled iterations, gives p < 0.01 (4e-53). Readings (a) and (b) give 0.031 to 0.0625 with 5 animals (cell 27). The unpaired part cannot be tested. |
| figs13-imaging-mice-discriminate | partially_reproduced | I recomputed cell 22's per-mouse values with the archive's own group labels (problem 1): Drd1a paired t = 4.39, p = 0.0018 (n = 10); Drd2 paired t = 1.95, p = 0.087 (n = 9); unpaired p = 0.55 and 0.48. The Drd2 paired test fails. Freezing rests on an assumed pixel scale. |
| fig5j-drd2-cs-shock-responses | blocked (metadata_insufficient) | The ROIs are not curated (1679 and 135 here against the paper's 296 and 257; still 1189 and 625 after regrouping), so the count criterion cannot be met. The notebook's t-tests also use the wrong groups (problem 1). |
| fig5h-drd1-no-difference | blocked (metadata_insufficient) | Same as fig5j. The significant results in cell 16 (p = 0.003 and 0.0003) come from wrong groups and uncurated ROIs. |
| fig5k-drd2-cs-reward-no-difference | blocked (metadata_insufficient) | Same as fig5j (cell 18). |
| fig5m-drd2-rich-clusters-cs-shock | blocked (metadata_insufficient) | The "paired" ROIs include 7 unpaired mice, and none of the claims file's 4 readings passes with the notebook's main normalization. The only passes are under the notebook's own clip variant, with a degenerate tree (one cluster holds 2923 of 2977 ROIs; cell 20). |
| figs15-no-context-encoding | not_reproduced | Drd2 freezing, conditioned against unconditioned, p = 0.062 (n = 5). Drd2 peak rate p = 0.042 under the claims file's 2 SD reading (cell 26). Both break the criterion. Fragility is noted in problems 6 and 7. |
| figs14-us-shock-scaling, figs14q-few-salience-neurons | blocked (data_missing) | Confirmed in the archive: no US-session assets, and the only stimulus events are Reward and Shock (cell 10). |
| fig3fg-no-motor-onset-response, fig3h-behavior-not-decoded | blocked (metadata_insufficient) | The Open Ephys pose shows no shock-locked speed and the files give no clock offset (cell 12). |
| figs7-paired-greater-than-unpaired, figs7-cs-reward-sustained-no-difference, figs7d-paired-more-responsive, figs7f-baseline-rate-no-difference, figs10b-paired-more-defensive, figs10-high-defensive-mice-greater-responses, figs10lm-defensive-trials-greater-responses, fig3j-cs-encoding-glm, fig3k-cs-improves-prediction, fig3l-behavior-encoding-low, fig3m-behavior-no-prediction-gain, fig2e-ast-sustained-clusters | blocked (data_missing) | Confirmed in the archive: the Neuropixels assets list only ElectricalSeries, Units and ElectrodeGroup, with no processing module and no videos. So there are no events for the unpaired or TS units, and no behavior. |
| fig2o-ast-greater-cs-shock-responses, fig2o-region-differs-cs-reward, fig2p-ast-more-responsive, figs5-ephys-mice-discriminate, figs10-no-reward-relationship | blocked (data_missing), with testable parts not run | The TS and unpaired parts are missing, but some parts could have been tested from the Open Ephys files (problem 5). |
| fig1b-ast-distinct-subclusters, fig1j-ast-drd2-enriched, figs2-ast-many-degs | blocked (other) | The data are at GEO GSE211437, outside the dandiset, and the notebook did not attempt them. |
| fig1l, figs4, fig3b, fig3c, fig4eg, fig4df, fig4hi, figs12gh, fig6e, figs16, fig6f, fig6g-j, figs17 | blocked (data_missing) | No RNAscope, optogenetics, rotarod, EPM or RTPP assets (cell 10, confirmed in the asset list and dandiset description). |

I found no place where the claims file misreads the paper in the parts I checked.

**B. Problems**

1. [affects a conclusion] Imaging notebook cell 8 and `astz.imaging_files`: paired or unpaired is taken from the subject name. In the DANDI asset metadata, the session description reads "CS-tone an US delivery are unpaired" for 7 mice the notebook labels paired: G2B1-J915, G2B2-J917, G2B3-K036, G2B4-K054, G4B1-K010, G4B2-J919, G4B3-K029. With the archive's labels the counts are Drd1a 10 paired / 8 unpaired and Drd2 9 / 6, exactly the paper's numbers. The notebook had a sign of this: cell 9 shows no shock-locked speed peak in every G2 and G4 session, and it put that down to clock problems. This invalidates the outputs for fig5j, fig5h, fig5k, fig5m and figs13.
2. [affects a conclusion] Imaging cells 8, 12 and 14 to 20: all ROIs are used. The paper removed neurons by hand in a Neuron Deletion GUI. ROI counts are 2.4 to 4 times the paper's neuron counts even after regrouping. This is not stated as an assumption in the test cells, and it inflates the neuron-level t-tests.
3. [affects a conclusion] fig3h, cells 24 and 25: U = 34 of 36 is close to the smallest attainable p for 6 against 6, and the p < 0.01 criterion fails at 4 of 5 other seeds.
4. [affects a conclusion] figs8, cell 27: with 5 animals, a one-sided signed-rank test cannot go below p = 1/32, so readings (a) and (b) can never meet p < 0.01. Only the pooled reading (c), which treats 500 draws from the same 5 animals as independent, passes. The notebook does not say this.
5. [affects a conclusion] Cell 0 table: claims are blocked more broadly than the data require. These parts could be tested from the Open Ephys files and were not run:
   - fig2o-region-differs-cs-reward: the one-sample t-test of ASt CS-reward phasic z. The values are already computed in cell 15; the cell 19 means are 2.56 and 7.09.
   - fig2o-ast-greater-cs-shock-responses and fig2p: ASt against CeA (22 CeA units, 2 mice).
   - figs5: port entry, from the `port_entry` events of 12 mice.
   - figs10-no-reward-relationship: the paired latency-quartile repeated-measures ANOVA.
   - `astz.signed_rank_class` is defined but never called.
6. [affects a conclusion] figs15, cell 26: `find_peaks` uses only a height threshold, so every local maximum within one transient is counted. The only significant activity test (Drd2, p = 0.042) depends on this; the 3 SD variant gives p = 0.31.
7. [affects a conclusion] `astz.freeze_dart`:
   - Missing (NaN) points count as still.
   - A frame identical to the previous one counts as freezing at any scale; I confirmed both on synthetic input.
   - Drd2 context freezing does not change at 3 decimals under a ±20% scale (cell 26), which suggests the measure mostly picks up zero-displacement frames. This was not checked.
   - The paper's "total displacement of ALL body points" could also be read as a sum, and that reading was not run.
   - This affects figs13 and figs15.
8. [affects a conclusion] figs9, cell 19: every Open Ephys mouse has 26 to 86 trials with latency over 2 s, while the paper has such trials in only 9 of 15 mice. So the notebook's long-latency selection is not the paper's.
9. [does not affect a conclusion] fig2-recorded-neurons, cell 17: it compares "analysable here" counts with the paper's. The criterion asks for units labeled per region in the dandiset (see the table).
10. [does not affect a conclusion] Cell 10: the 12 Open Ephys mice are assumed paired. A direct check was available in the loaded trials tables (`shock_relay` times against CS-shock tone ends) and was not run.
11. [does not affect a conclusion] Cell 12: the "best lag" is the argmax of a noisy speed profile. For the 2019 sessions the peak is 8.6 to 11.9 cm/s against medians of 5.3 to 8.3, so those lags are noise. For the 2018 sessions with clear peaks (3012, 3016, 3024; −7 to −10 s), nobody checked whether one offset per session fits all trials.
12. [does not affect a conclusion] figs13, cell 22: the CS-shock window includes the shock in its last 0.1 s.

I tested `bin_counts`, `z_trace`, `window_mean`, `first_entry_latency`, `ca_traces` and `ca_z` on synthetic data, and they behave as their docstrings say.

**C. What I could not check, and the output that would settle it**

- Whether the imaging PlaneSegmentation has an accepted or curated column: print its column names for one file.
- Whether the Neuropixels units table has KSLabel, quality, depth or channel columns, and the channel count of `ElectricalSeriesAPImec*`, which would show whether the sync channel is kept: print both.
- Neuron-level imaging t-tests with groups taken from the NWB session description: rerun cells 12 to 22 with that grouping.
- Whether freezing comes from repeated frames: per session, the share of frames with zero displacement at every point.
- Whether the Open Ephys mice were paired: per session, `shock_relay` start minus CS-shock tone onset.
- Whether the extra "undefined" trial in the "+TONES" sessions holds US or tone events, which bears on figs14: print the `trials` and `stimulus_events` rows of one such session.
