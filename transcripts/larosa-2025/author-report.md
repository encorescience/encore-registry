The larosa-2025 attempt is finished through step 6. The entry passes its check, the final clean run passed in 557 s, and the handover package is built in `executed/larosa-2025/handover/`. I did not verify my own work, and nothing is committed or pushed.

The new files are `entries/larosa-2025/` and `attempts/larosa-2025-01.yaml`. The claims file is unchanged.

## 1. Outcomes

The claims file has 38 claims: 22 reproduced, 2 partially reproduced, 5 not reproduced and 9 blocked. "(A)" marks the 10 outcomes that rest on a stated assumption.

| Claim | Outcome |
|---|---|
| figs1b-susceptible-less-interaction | Partially reproduced (A) |
| figs1c-susceptible-more-corner | Partially reproduced (A) |
| figs1d-similar-defeat-experience | Blocked, data_missing |
| fig1c-resilient-smaller-distance | Reproduced |
| fig1c-resilient-smaller-angle | Reproduced |
| fig1d-sit-resilient-closer | Reproduced |
| fig1d-sit-stressed-angle-drops | Reproduced |
| fig1d-sit-session2-group-effects | Reproduced |
| fig2a-stressed-more-close-time | Reproduced |
| figs2a-resilient-less-far-time | Reproduced |
| fig2a-susceptible-more-facing | Reproduced |
| fig2a-susceptible-facing-increases | Reproduced |
| figs2b-no-compass-difference | Reproduced |
| figs2c-stressed-move-less | Reproduced |
| figs2d-resilient-higher-spike-rate | Reproduced |
| ensemble-csi-above-shuffle | Reproduced (A) |
| ensemble-csi-other-vectors | Reproduced (A) |
| fig2d-ensemble40-close-over-far | Reproduced |
| fig2d-ensemble10-no-distance-effect | Not reproduced (A) |
| fig3a-close-over-far-except-susceptible-def2 | Reproduced |
| fig3b-resilient-higher-csi | Reproduced |
| fig3c-resilient-larger-ensemble | Not reproduced |
| fig3d-half-of-neurons-reactivate | Not reproduced (A) |
| fig3d-ensemble-reactivation-comparable | Reproduced (A), narrowly |
| fig3e-susceptible-less-ensemble-reactivation | Not reproduced (A) |
| fig4a-similar-bout-number-cohousing | Reproduced |
| fig4a-susceptible-fewer-sit-bouts | Reproduced, but explained by session length |
| fig4b-stressed-fewer-approaches | Reproduced (A) |
| fig4b-stressed-more-escapes | Blocked, methods_underspecified |
| fig4c-stressed-less-spatial-information | Not reproduced |
| fig4c-sit-susceptible-more-spatial-information | Reproduced (A) |
| figs3, figs4, fig5b (four claims), fig5d | Blocked, data_missing |

- **Two results turn on code that differs from the Methods.**
  - Ensemble size (Figure 3C) gives p = 0.066 with "at least 40%" and p = 0.029 with the code's stricter rule.
  - Spatial information (Figure 4C) gives the paper's result only with `csi.m` as written. Computed as the Methods define it, controls are lowest and there is no group effect.
- **Weak support behind some reproduced claims.**
  - The group effects on path length and spike rate are not significant with one value per mouse.
  - The CSI (ensemble–interaction similarity) group difference disappears once each recording's own shuffles are subtracted.
  - About half of the close-against-far difference comes from choosing the ensemble on the same bouts.
  - The group difference in spatial information in the social interaction test (SIT) also appears in time-shifted activity.

## 2. Dataset, assumptions and questions

**The dataset**
- The measures match the paper's own per-recording values closely, mostly within 2%.
- **SIT session length:** most sessions last about 300 s, not the stated 150 s. Three of six susceptible mice and one control have sessions of 155 to 190 s.
- **Missing data:** the SIT of resilient mouse 3472, and everything behind Figures S1D, S3, S4 and 5.
- **Duplicates:** the SI1 and SI2 files are identical for all 22 mice, and each holds both sessions.
- **Documentation:** columns, session fields, pixel scale and image size are not described.
- **Clock:** the video clock has gaps in 7 recordings.
- **Sync check:** the shared clock of video and imaging could be confirmed individually in 81 of 94 recordings.

**Main assumptions**
- SIT zones are applied to the tracked head, over the first 150 s of each session.
- CellReg was rewritten in Python with its defaults and 0.93 µm per pixel (0.6 and 1.3 were also run).
- Approaches are scored by each animal's own movement in the 25 frames before the event.

**Questions for the paper's authors**
- How is a reactivated neuron defined, and which CellReg settings and pixel scale were used?
- How were approaches and escapes scored?
- Which window, body point and corner size were used for the SIT zones?
- Which frames enter spatial information in the SIT?
- How was CSI compared across vectors, and did every recording pass the shuffle test?
- Which test supports the 10% ensemble being similar at both distances?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Readings that all fail but clearly miss the paper's measure.** No escape rule supported the claim, but controls left first in 43 to 63% of bouts, against 11% in the paper. I blocked the claim instead of calling it not reproduced.
2. **A natural reading the criterion does not list (fig3d).** Neurons found in any other session give 53 to 57%, which would be a partial result. I kept the outcome on the listed readings and reported this one.
3. **When to set `assumed`.** The protocol does not say whether it applies when only one listed reading holds. I set it wherever the outcome depends on that choice.
4. **Sessions that differ from the paper's stated length.** I used 150 s where the criterion says so and the marked sessions elsewhere, and showed both.
5. **Recordings the paper leaves out without saying so.** I followed its n, showed the full set for the main affected measures, and recorded a finding.
6. **`measured` when no reading matches.** I gave the first listed reading.
7. **Severity of duplicated files.** The table's example suggests `critical`. I chose `major`, because the session limits inside the files reveal the duplication.
8. **The paper's supplementary values as a reference.** The protocol does not cover using them for comparison, so I listed them under `inputs`; they decide no outcome.

## 4. Runtime and failures

- The work ran from 05:15 to 07:31 UTC. About six minutes of each full run is streaming the files.
- One development command hung for an hour because of my own mistake (a process waiting for input). No results were affected.
- An empty `.claude` folder made by the sandbox sits in `entries/larosa-2025/`, along with placeholder files at the repo root (`.bashrc`, `scripts` and others). I left them alone; they should not be committed.
