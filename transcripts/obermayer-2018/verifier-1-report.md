**A. Outcomes** (24 claims in the claims file: 1 tested, 23 blocked)

| Claim | Outcome | Reason |
|---|---|---|
| fig8-human-putative-mc | partially_reproduced (weak) | Cell 21 finds cells with sag, a rebound AP and accommodation under all three threshold settings (5 main, 8 lenient, 2 strict). Only the lenient setting gives a candidate with a facilitating input from a non-candidate cell (cell 23: H114_cell1 ch1 from ch3, AP1 −0.051 against AP2–5 0.650 mV, null SD 0.091). The main and strict settings give none. The one time-locked IPSP (cell 27: H115_cell2, drive 0 → cell 1 → target 3, z −8.66) comes from a cell with no step recording, so it is not "such an interneuron". Driving that cell directly gives no response in the target (0.051 mV against null SD 0.079). So there is no complete loop, and even the partial outcome rests on the author's own thresholds (problems 1 to 3). |
| fig7-human-lateral-inhibition | blocked (data_missing) | The criterion needs means at 50, 100 and 150 Hz. The command epoch (cell 6) is 15 pulses at 100 Hz, and the 5th-percentile inter-AP interval of 7.5 ms rules out 150 Hz trains. 50 Hz is not fully excluded (problem 5), but without 150 Hz the criterion cannot be applied either way. |
| fig9-human-ach-lateral-inhibition | blocked (data_missing) | No condition labels, tags or comments (cells 4 and 15). No connectivity file is longer than 12.5 min, so none spans a control period plus a 15 min wash-in. The archive's data descriptor names drugs only in its general Methods and labels no file by condition. |
| fig10e-human-mc-depolarized | blocked (data_missing) | Same reason as fig9 (no ACh condition can be identified). See C for an unrun check. |
| fig10e-human-mc-firing | blocked (data_missing) | Same reason. It also depends on fig8, whose putative MCs are not established. |
| supfig1-two-ipsp-clusters, methods-ipsp-incidence, fig1e-delayed-ipsp-enhanced, fig1f-fast-ipsp-unaffected, supfig2-s1-opto-enhanced, supfig2-bath-ach-ipsp, fig2c-frequency-independent, fig3-nicotinic-not-muscarinic, fig4d-opto-depolarizes-mc, fig4d-bath-ach-depolarizes-mc, fig4e-combined-mc-depolarization, fig4f-linear-summation, fig5b-pc-mc-epsp-unaffected, fig5d-mc-pc-ipsp-unaffected, supfig3-opto-pc-mc-epsp-unaffected, fig6-presynaptic-vm-unchanged, fig6c-mc-ap-delay, fig6c-mc-ap-number, fig6c-mc-threshold-frequency-unchanged (19) | blocked (data_missing) | All mouse claims. I queried the archive myself: the public endpoint and the bucket both list 28 objects (26 `H1xx_cellN_000k.abf` files, the descriptor and the licence). The descriptor covers human temporal cortex only and has no mouse or optogenetic records. Nothing in these claims can be tested. |

No claim states a chance level, so there was none to compare.

**B. Problems**

1. [affects a conclusion] `lateral.per_ap_psp` / `pair_measures` (cells 23 and 25): postsynaptic APs are not excluded. On a synthetic trace, one 80 mV postsynaptic spike after AP 4 turned that AP's measured EPSP from 0.29 into 80.29 mV. H115_cell2 ch0 → ch1 gives AP2–5 = 9.858 mV while ch1 fires 0.82 APs per sweep (cell 27), so this "facilitating EPSP" is very likely spike contamination. It alone makes H115_cell2 ch0 "excitatory" and so removes it from the candidates, and it is the input side of the only loop.
2. [affects a conclusion] Cell 27: the loop evidence is weak and partly contradicted.
   - The cell that fires (H115_cell2 ch1) has no step features (cell 28), so its interneuron identity is untested.
   - The trigger shifted 15 ms earlier already gives −0.352 mV, against a shift-predictor mean of −0.005, so a slow hyperpolarization not locked to the spikes is present.
   - z_vs_control (−4.49) divides by the shift-predictor SD, not by the variability of the control itself.
   - When ch1 is driven directly with 15 APs, ch3 shows nothing (0.051 against null SD 0.079).
   
   The output should not be read as a time-locked IPSP from an interneuron.
3. [affects a conclusion] Cells 21 to 25: "interneuron" means intrinsic features plus no detected excitatory output, and the notebook itself says these features also occur in pyramidal cells. With no labels, no morphology and noisy nulls (null SD 3.3 mV for H116_cell2 ch3, 1.46 mV for H114_cell1 ch2), absence of a detected EPSP output does not show the cell is inhibitory. The sag, ISI-ratio and rebound thresholds are the author's own, and the lenient setting alone produces the facilitating-input candidate. They are labelled as standard choices and run three ways, which is appropriate, but the partial outcome depends on them.
4. [affects a conclusion] Cells 12 and 18: the same cluster and channel are assumed to be the same cell across the two files. For H115_cell2 the files are 57 min apart and channels 1 and 2 swap between "cell" and "no cell", which suggests re-patching. The notebook flags the mismatch but still uses that cluster's ch0 features. The fig8 candidates in that cluster are therefore uncertain.
5. [does not affect a conclusion] Cells 6, 10 and 15: "every train at 100 Hz" rests on the sweep-0 epoch table and on AP intervals restricted to 195 to 360 ms. Intervals of 18 to 22 ms occur (the 95th percentile is 20.18 ms). The clock check compares against 100 Hz onsets, which a 50 Hz train would also match. Per-sweep pulse periods were never read. fig7 stays blocked whatever they show, because 150 Hz is absent.
6. [does not affect a conclusion] `step_features`: the step is assumed to be epoch index 2 in every file, including the different protocol `Step_Antonio` (H114_cell1_0001), where the most negative step is −1000 pA against −250 pA elsewhere. Sag at −1000 pA is inflated (0.29 and 0.38), and the strict-setting candidate H114_cell1 ch2 depends on it.
7. [does not affect a conclusion] `slow_psp`:
   - It reproduces the Methods measures on a synthetic alpha IPSP (delay 104 ms and duration 195.72 ms, both exact).
   - The offset search runs to 1000 ms, past the recovery pulse at 847 ms and the −100 pA step at 949 ms, so durations can be capped at 800 ms (H114_cell2 2→0).
   - The variables `before` and `above` are dead code.
   
   Its outputs are used only for fig7 context.
8. [does not affect a conclusion] Cell 30: the 44 "listed" pairs come from the author's own detection rule (3 SD, delay ≥ 20 ms), stated as context only. Their mean delay is 253.9 ms against the paper's 131.5 ms, and n is 44 against the paper's 5. Since the paper's pair selection is not reproduced, these numbers should not be compared with Fig. 7.

**C. What I could not check, and which output would have let me**

- Whether ACh periods exist inside the connectivity files: a per-sweep plot or table of each channel's baseline potential (0 to 190 ms) over time for each file. A sustained shift of about 3 mV in a cell would indicate a wash-in. This bears on fig9 and both fig10e claims.
- Train frequency in every sweep: pyabf `sweepEpochs` pulse period and pulse count printed for every sweep and channel, or the last train AP time per sweep.
- The time-locked IPSP: the raw spike-triggered average and the shift-predictor band for H115_cell2 0→1→3, with the ch1 spike times relative to ch0's train.
- EPSP facilitation with spike sweeps removed: per-AP EPSP tables recomputed excluding sweeps, or AP windows, in which the postsynaptic cell fires.
- The step-file epoch tables (levels and durations per sweep) for `Step_Antonio` and one `Human_step` file, to confirm that epoch index 2 is the step.
- Example traces of the fig8 candidates (sag, rebound and accommodation sweeps), to judge whether the features are as described.
