I've answered every point in the round-1 report, but two of them are still open: I didn't rework the fits (B1) or fix the mixed-model optimizer (B3). The entry ran cleanly with `python tools/entry.py all` (16:31 to 17:48 UTC): the main notebook took 56 minutes and the new simulation notebook 21 minutes. `entry.py check` gives 0 errors.

After that run I changed only text: the main notebook's summary table (in both the source and the executed copy), the README, and `entry.yaml`. So the next `run` will execute the whole entry again, and there was no time left to run it before the 18:21 cutoff.

**Outcomes that changed (all simulation claims)**
- I added `simulations_belal_2026.ipynb` and a helper, `belal_sim.py`. They fetch the paper's NEURON model at commit 003dbfe8 and run its own code. I used NEURON 9.0.1, not the paper's 8.2.6, because 8.2.6 has no Python 3.13 wheel.
- **fig4cd-fast-gaba-augments-subthreshold:** now reproduced, resting on an assumption. Only 7 of the paper's 214 Δt values were run. The attenuation part holds only on one of the two ratios the paper's analysis notebook computes, so I marked it `assumed`.
- **figs2-m1-lowers-spike-threshold:** now not reproduced. With fast GABA the thresholds come out at 12 and 10, against the paper's 11 and 9; with slow GABA there is no spike at either expected count. I added a finding that Figure 4 and Figure S2 contradict each other.
- **figs1-model-rheobase:** now reproduced. The iSPN rheobase is 117 to 140 pA and the dSPN 141 to 170 pA, both inside tolerance, with the iSPN lower.
- **The other 8 simulation claims:** now blocked as `too_large` in place of the disallowed `not_runnable`. One model run takes about 200 s, and these claims need hundreds of runs (estimated 0.9 to 38.8 hours each); each claim's notes give its estimate.
- **All other outcomes are unchanged.** The verifier agreed with every one of them, including partially reproduced for disc-fast-slow-decay-order-of-magnitude.

**Added or corrected**
- **Header counts:** fixed to 26 electrophysiology claims and 44 in all.
- **Figure 2 fits:** the paper's per-cell Figure 2 decay and amplitude tables are now printed beside the port's fits. The paper's dSPN fast decay median is 6.69 ms against the port's 17.75; the iSPN values match.
- **Paper's values in the notes:** the notes now say that the paper's own fits would make disc-fast-slow not reproduced, and that its amplitudes give 5 of 10 cells for fig2e.
- **Figure 7 checks:** per-ROI peaks are compared with the paper's Figure 7 table, and the per-ROI time to peak and the frames around the stimulus are printed. The peak is in the first frame at or after the stimulus in 29 of 30 control ROIs and 19 of 26 MCI-Park ROIs. These outputs can't rule out a stimulus artifact.
- **rlmer:** the deviation now explains why the robust model wasn't run: R can't be installed in the entry's locked Python environment, and `robustlmm` has no Python port.
- **Questions for a reader:** the verifier's four misreading reports are now in `questions/belal-2026.yaml` (fig9e, fig3jl, fig3e, fig11b cell counts).
- **Record:** the model repository is listed under `inputs`, a new finding is added at the end, and round 1 is recorded under `verifications` for all 44 claims.

**Not done**
- **B1 fits:** I didn't rework the port's two-component fits. Building the simulation notebook took 2.3 hours, and I waited on it in place of working in parallel, which left no time.
- **B3 optimizer:** I didn't fix the stopping point in `lmm_reml`. The verifier judged it unlikely to flip an outcome.
- **B2 rlmer:** not run, for the reason above.

The main notebook now takes 56 minutes, close to the 60-minute limit per notebook. The paper should also be listed on the model's Zenodo record (10.5281/zenodo.20705696) if the registry reads Zenodo.
