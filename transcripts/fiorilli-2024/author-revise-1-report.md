Round 1 is handled. Five outcomes changed, the entry re-runs cleanly from a fresh environment, and round 1 is recorded under `verifications` in `attempts/fiorilli-2024-01.yaml`. `python tools/entry.py all entries/fiorilli-2024` gives 0 errors. The notebook now takes 41 minutes, up from 17, almost all of it the new GLM permutation tests running in 4 processes. Nothing is committed.

## Outcome changes

The record now has 5 reproduced, 6 partially reproduced, 8 not reproduced and 17 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| fig2e-per-post-npr-preference | partially | **not reproduced** | Verifier's point accepted: S1BF also peaks after the NPR, at a higher fraction, so the preference is not PER's alone. |
| fig9a-licking-defines-iop | not reproduced | **partially** (assumed) | Verifier's point accepted. Licking starts alike and lick rates differ after the initial outcome period (IOP), but they already differ inside it. |
| fig5f-v2l-visual-object-cells | blocked | **not reproduced** (assumed) | Under the GLM test as now run, V2L is 8.5% in visual trials. That is inside the tolerance but not above chance (p×4 0.30), and tactile trials are also 8.5%. |
| fig5f-no-object-cells-other-areas | blocked | **not reproduced** (assumed) | HPC is above chance in visual and tactile trials. |
| v2l-object-auroc-control | blocked | **reproduced** (assumed) | On the 22 object-coding V2L cells, object AUROC exceeds choice AUROC under both readings. |

fig3e-v2l-touch-suppresses-light keeps "partially reproduced" but is now marked as resting on an assumption, because the two possible light-onset windows give different outcomes.

## What I added or corrected

- **GLM test (point 1).** I ran the Methods' permutation test with 500 permutations.
  - With p values from a normal Z, as the Methods describe, 18.5% of units come out significant on shuffled labels, against the paper's implied 5%.
  - With empirical permutation p values, 3.3% do. I adopted that reading as an assumption for the object claims.
  - For the six claims aligned on the nose poke, no reading I could run has a usable chance level. The normal Z flags 83 to 94% on shuffled labels, and empirical p values would need about 26,000 permutations per unit. They stay blocked.
- **Light onset (point 2).** In VT trials, sampling starts at the first touch in about two thirds of trials, and the light follows by up to 0.73 s. I added the light-onset alignment as a variant. Under it, the V2L suppression in fig3e is no longer significant. I kept the Methods' window as the main reading and added a question for the paper's authors.
- **Area labels (point 3).** I compared tetrodes per area with the data descriptor's Table 1, and they disagree in three of the four rats. The data check now prints every unit annotation key, the files' unit criteria, and rat-16's 48 left-out units.
- **Noise trials (point 4).** 251 trials are flagged by the dataset's own loader rule. I ran fig2 and fig3d without them; no outcome changes.
- **fig9a (point 5).** Licks are now bounded to their own trial, and each session's own IOP is applied.
- **fig4e (point 6).** I added per-rat tables and a check of touch timing. The mean S1BF rate shows no response after touch onsets, so whether the video and the spikes share a clock could not be established. The notes say so.
- **Kernel centring (point 8).** Kept as elephant's default, as stated before.
- **hpc-subfields-pooled (point 9).** I added the other readings; still no subregion differences.
- **Per-rat tables** were added for fig3d, fig4c and fig4e.
- **Findings.** Finding 6 (the GLM question for the paper's authors) is rewritten with the new results. I added finding 8 (tetrode counts per area do not match the descriptor, major), finding 9 (what `sample_start` marks is not documented, major), and finding 10 (a question for the paper's authors about the light-onset window).

## What I did not do

- **Decoding claims (point 7).** The ten decoding claims stay blocked as `too_large`. The reduced run the verifier suggested is now estimated in the notebook: about 7.5 h on 4 cores for fig6a, or 0.9 h for V2L in visual trials alone. Even the smallest does not fit beside the 41-minute notebook.
- **Questions file.** I added nothing to `questions/fiorilli-2024.yaml`, because the report names no place where the claims file misreads the paper.
- **Handover.** I did not rebuild the handover package. Round 2 is given the full executed notebook.
