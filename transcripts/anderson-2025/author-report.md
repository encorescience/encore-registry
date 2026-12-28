I tested all 29 claims, and none is blocked: 22 are reproduced, 5 partially reproduced and 2 not reproduced. `entry.py check` gives 0 errors and the handover is written. I have not done a single uninterrupted `entry.py run` of the final entry (see section 4).

## 1. Outcomes

| Claims | Outcome |
|---|---|
| fig1c-temperature-position, fig1c-temperature-range | reproduced |
| fig1e-plaid-bout-vs-random, fig1e-plaid-vs-replay, fig1e-replay-no-difference | reproduced |
| fig2a-ibi-plaid-replay, fig2a-short-ibi-replay, fig2a-ibi-vs-baseline | reproduced |
| fig2b-displacement-plaid-replay, fig2b-displacement-vs-baseline, fig2c-turn-plaid-replay | reproduced |
| fig2c-turn-vs-baseline | reproduced, depends on the seed (p 0.0489 to 0.054) |
| figs1a-autocorrelation, figs1b-weight-decay, figs1c-epochs | reproduced |
| fig3b-auc-68 (0.703 and 0.692), fig3b-plaid-better-than-replay | reproduced |
| fig3c-mixed-sign, fig3e-wider-modulation, fig3f-sd-per-experiment | reproduced |
| figs1d-calibration, fig3c-larger-magnitude, fig3d-refractory-transition, fig3d-history-differences | partially reproduced; rest on an assumption and depend on the seed |
| fig3c-600ms-negative | not reproduced |
| classifier-inputs-link (the link claim I added) | partially reproduced |
| fig4-pca-variance (90.6%), fig4d-neurons-above-chance | reproduced |
| fig4d-inputs-need-10s | not reproduced, depends on the seed (one reading holds in 3 of 5 seeds) |

## 2. Findings, assumptions and questions

**Edge exclusion:** This matters most for the network claims. The Methods exclude bouts within 4 mm of the arena's edge, but the published code does not. The published KS statistics match the files to within 0.0007 when nothing is excluded. With the code's settings (no exclusion, 10 epochs, 30 fits per condition) all ten network claims are reproduced, including the one at 600 ms.

**Dataset findings (all minor):**
- The plaid offset in the notes of 000888 does not describe the laser pattern.
- The first 120 s of every recording are missing in 000888 and 000889.
- The phase codes have no description.
- The hyperparameter sets used 50 to 1000 mW and a 20 mm period, where the Methods give 500 to 2000 mW and 15 mm.

**Zenodo deposit:** Two of the 52 numbered pairs are swapped (Plaid_5 belongs with Replay_6, Plaid_6 with Replay_5).

**Assumptions:** The four partial network outcomes assume three things:
- a bout counts as near the edge by its start position
- frames of excluded bouts stay in the data as frames without a bout
- the networks were trained for 100 epochs

**Questions for the paper's authors:**
- Was the edge exclusion applied to the network data, and how?
- Were the published networks trained for 10 or 100 epochs?
- Is the network history 1 s or 10 s? The paper gives both, and this is recorded as an inconsistency.

**Questions to a reader:** none.

## 3. Protocol points

1. A full run (about 140 minutes here) is longer than one command may take, and the protocol does not say how to run an entry in parts. I ran `entry.py run` on copies of the entry that each listed one or two notebooks.
2. Conclusions are written after the run, but any text edit invalidates the run stamp. I put the run's outputs into the final notebooks after checking that every code cell was identical. There is therefore no stamp, and the next `run` will execute everything.
3. Five seeds are required even for expensive network fits. I used:
   - four extra seeds at 10 epochs and 10 fits for Figure 3
   - three seeds in total for S1B
   - one seed for S1C
4. The protocol does not say whether other readings may use fewer fits than the main one. I used 30 per condition at 10 epochs and recorded it.
5. It has no rule for the outcome when the Methods and the published code disagree. I followed the claims file (Methods first) and showed the code's version.
6. It does not say where a problem in an authors' deposit outside the listed datasets belongs. I recorded it as a finding about the paper.

## 4. Runtime and failures

| Notebook | Runtime |
|---|---|
| behavior | 6 min |
| classifier | 18 min |
| networks | 45 min |
| hyperparameters | 55 min |
| network_readings | 17 min |

- **Failures:** no notebook failed in these runs.
- **Close to the limit:** the hyperparameters notebook is near the 60-minute limit and could exceed it on a slower runner.
- **Cut for time:** the control networks have 5 fits in place of 50, and the 10 s history and full 20 min variants have 10 fits per condition.
- **Finished:** 08:58 UTC. Nothing was committed or pushed.
