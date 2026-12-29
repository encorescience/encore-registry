I've revised the attempt in reply to the round-1 report. Two outcomes changed and the rest stand. `python tools/entry.py all entries/tiroshi-2019` passes with 0 errors (notebook 336 s), and the conclusions, summary, README and record match the new outputs. Nothing is committed.

**Outcomes changed, both to the verifier's outcome:**
- **fig2f-amplitude-comparable:** not reproduced → partially reproduced, still marked as resting on an assumption. My first version applied a Bonferroni correction that the criterion doesn't have. Without it, one frequency (1.5 Hz, p = 0.005) breaks the "no significant correlation" half.
- **fig5-current-entrainment:** not reproduced → partially reproduced. The locking phase (0.559) is inside the claim's range. The "unlocked away from f0" half can't be tested, because every current-injection trial is locked.

**Main correction: spike detection.** The verifier was right that spikes were being missed. The old threshold (0.5 of the 99th percentile of candidate heights) missed 3,426 spikes in 12 barrage recordings, 11 of them proximal, where spike heights fall to 0.3–0.5 of that level. The threshold is now 0.2, which sits in the gap between noise and spikes in every recording. A new notebook cell shows the evidence: heights per recording, ISI histograms and example traces. The largest ISI CV drops from 1.19 to 0.53. The barrage outcomes are shown under thresholds 0.2, 0.3 and 0.5, and none changes:
- **fig3d peak:** θ is 0.802 / 0.733, and the per-cell fits now keep the same order.
- **PRC offset:** C stays near −0.02, so missed spikes don't explain it.
- **fig4b percentages:** still partially reproduced. The proximal increase now matches (31.6%), the full-field one doesn't.
- **fig4c PSTH:** two proximal bins now tie (45 spikes each), so the empirical delay is 12 or 20 ms. The model-peak delay is 16 ms, right at the edge of 12 ± 4. Resampling cells puts the delay's 95% interval at about −20 to 68 ms, so the data barely determine it; the notes say so. I kept the outcome reproduced under the criterion's model-peak reading.

**Other outputs added at the verifier's request:**
- **ChR2 fits:** the fitted A values (none hit the bound), a fit that keeps τ rise below τ decay, and model-free rise and decay times.
- **Decay claim:** two model-free decay measures do differ between conditions (p ≈ 0.015). They aren't the paper's measure and don't separate decay from the slower rise, so I noted this but kept the outcome.
- **PSTH fit:** θ with σ fixed at Table 1's values read in s^-1/2.
- **Entrainment:** a chance level per trial (every locked trial passes its own), spikes per stimulus cycle (locking near twice f0 at 17–19 Hz), and the file-time gaps behind grouping the trials into 6 cells.
- **Equations:** the forms I used (Eq 2, 3, 6–9) are written out in the notebook so they can be checked.
- **Clustered statistics:** a variant of each ANCOVA with standard errors clustered by cell. The phase effects stay significant. The PRC difference does not (p 0.23–0.26, and a paired test gives p = 0.31); this is recorded in that claim's notes.
- **Bootstrap fix:** each resample is now averaged the same way as the observed mean. fig6i's p against proximal becomes 3.2e-4 (two-sided 8.1e-4, against the paper's 9.2e-4), consistent across all five seeds.

**Errors I fixed in my own text:**
- The table1 cable-fit notes misstated the separate-time-constant result: proximal ρ is 0.108 under that reading, not about 0.
- The table1 residuals I quoted were wrong.
- Some −60/−50 mV p-value ranges were wrong.

**Question for a reader:** the verifier's point that the fig3d-prc-type-one criterion is stricter than the paper is in the new `questions/tiroshi-2019.yaml`. The paper's own Table 1 triangle fails that criterion too. I didn't change the claim, and its outcome stays not reproduced.

**Recorded but not changed:** round 1 is under `verifications`, with each verifier reason and my response. A paired-test variant suggests the figs1 holding-potential effect is weaker than reported (clustered p = 0.029 and 0.065); this is in the notes, and the outcome stays reproduced as the criterion requires.

**Not done:** no critical findings exist, so there was nothing for the verifier to review there. I left the untracked files in the repo root alone (`.bashrc`, `.idea`, `scripts` and others); they are empty device files the sandbox made before the run started.
