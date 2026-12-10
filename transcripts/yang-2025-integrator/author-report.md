I finished steps 1 to 6 by 01:03 UTC. The entry is `entries/yang-2025-integrator/`, the record is `attempts/yang-2025-integrator-01.yaml`, and the handover is built. The check reports 0 errors, all three notebooks pass from a clean environment, and nothing was committed.

**1. Outcomes** (DANDI:001610, version 0.251125.0504, the only published version)

| Claim | Outcome |
|---|---|
| fig2c-block-adaptation | reproduced |
| fig3bcd-population-scaling | reproduced |
| ed3l-mode-temporal-scaling | reproduced |
| ed4-alm-str-coupling | reproduced |
| fig4ab-alm-delay-silencing-shift | reproduced |
| fig4jm-str-during-alm-silencing | reproduced (rests on an assumption) |
| fig5cd-d1-inhibition-behaviour | reproduced |
| fig5cd-unilateral-half | reproduced |
| fig4fghi-alm-recovery | partially reproduced (assumption) |
| ed7c-alm-decodability-recovers | partially reproduced |
| fig5hk-str-rewind | partially reproduced |
| fig5lo-alm-rewind | partially reproduced |
| fig6bc-timer-model | partially reproduced (assumption; simulation, no data) |
| ed1-network-models | partially reproduced (the paper's own model code) |
| ed2-single-cell-ramping, ed3-three-modes-explain, str-cell-types, ed4k-alm-str-ramp-timing, ed2k-iti-predicts-lick, fig4c-str-decrease-alm-silencing, fig5e-inhibition-efficacy | not reproduced |
| ed2-temporal-scaling-cells | not reproduced (assumption) |
| fig2d, fig2e, ed2l, ed5d, ed5k; ed4-trial-history-predicts-slope and ed3m through their dependencies | blocked, data missing |
| fig6-onset-and-hazard, ed10, ed12, ed6, suppfig7 | blocked, metadata insufficient |
| ed11-rewind-direction | blocked, other: only one state in the D1-SPN sessions under the claim's own rule |
| ed9-feedforward-models | blocked, not runnable (MATLAB) |

No outcome changes under the four extra seeds, so none is marked seed-sensitive.

**2. Dataset, assumptions and questions**
- **Duplicated units (rated critical):** on 16 optrode days, all 370 striatal units also appear in the ALM file of the same day, labelled as ALM (`MOs`). I dropped the copies from the ALM analyses.
- **Stimulation codes (major):** `PhotostimulationType` 0 to 3 has no definition. I worked out the timing from when ALM activity is silenced: 1 is precue, 2 is delay at 0.6 s, and 3 starts at the cue, which the paper does not describe. On 6 days the "Others" file gives code 3 to trials that the other file of that day labels 1, 2 and 3. Laser power, onset, duration and target are not recorded.
- **Missing conditions (major):** only switching-delay sessions are deposited. There are no constant-delay, random-delay, cue-intensity or clear-skull sessions.
- **Unit counts (major):** more units pass the paper's stated selection than it reports (5,712 ALM against 4,467; 3,273 striatal against 1,972), and the files have no quality-metric column to narrow them.
- **Trial table (minor):** start and stop times are all 0, column descriptions are placeholders, spike windows overlap so a spike appears in two neighbouring trials, 7,177 cue trials have no `CueOnset`, and one label is misspelled ("Fast siking").
- **Assumptions,** each recorded as a question for the paper's authors:
  - how the rate of a warped window is computed (ed2-temporal-scaling-cells);
  - how the after-silencing slope is defined (fig4fghi);
  - whether the 0.35 decodability selection applies to Extended Data Fig. 7e-h (fig4jm);
  - whether the timer model's r_decay is one value or set per trial (fig6bc).
- **Questions to a reader:** none.
- **Supplementary Information:** it is under `paper/` (Supplementary Table 1 and Figs. 3 and 7), though the claims file says it was not supplied. I used it for method details.

**3. Where the protocol was unclear or wrong**
1. The rule that a claim depending on a blocked claim is blocked too stopped ed4-trial-history-predicts-slope, even though the switching-delay regression it needs runs fine. I applied the rule and said so in the notes.
2. Several criteria have no "partially reproduced" clause, but the results held only in part (ed7c, fig5hk, fig6bc, ed1). I used `partially_reproduced` under the protocol's general definition and gave the reasons.
3. Running every random result under five seeds would push one notebook past 60 minutes. I added two seed notebooks with a `SEED_OFFSET` in the helper.
4. The README changes the entry hash, so writing it after the run forced a full 90-minute re-run. The protocol does not say to write the README before running.
5. The local-path check flagged a string in the paper's own code that I only replace, never read. I changed it to a regex that matches the save folder.
6. The prompt names the harness "Claude Code" while the example record uses "Claude Code (GitHub Actions)". I followed the prompt.

**4. Runtime and failures:** the main notebook takes about 20 minutes and the two seed notebooks about 31 and 40 minutes. Nothing failed. The repository root has untracked files I did not create (`.bashrc`, `.gitconfig`, `scripts/` and others); I left them alone.
