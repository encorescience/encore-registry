I've finished steps 1 to 6 for self-2013. The clean run of the notebook passes in 467 s with peak memory 0.42 GB, and `check` reports 0 errors. The handover package is in `executed/self-2013/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| recording-sample | reproduced |
| behavior-accuracy | blocked (data_missing) |
| fig2c-visual-latency-laminar | reproduced |
| fig2e-initial-csd-sink | reproduced, rests on an assumption (CSD sign) |
| fig2f-sustained-activity-laminar | partially_reproduced |
| fig3-example-penetrations-fgm-laminar | blocked (data_missing) |
| fig4a-center-fgm-magnitude | reproduced |
| center-fgm-site-fraction | blocked (data_missing) |
| center-fgm-percent-increase | reproduced |
| fig4c-center-fgm-compartments | reproduced |
| fig4c-deep-superficial-similar | reproduced |
| orientation-tuning-control | blocked (data_missing) |
| eye-position-control | blocked (data_missing) |
| fig5a-center-csd-feedback-sinks | partially_reproduced, rests on an assumption (CSD sign) |
| edge-fgm-significant | reproduced |
| fig4d-edge-stronger-early-superficial | reproduced |
| fig6c-edge-fgm-latency | blocked (methods_underspecified) |
| fig6c-center-fgm-latency-uniform | blocked (methods_underspecified) |
| fig6c-center-later-than-edge | blocked (methods_underspecified) |
| fig5b-edge-csd-sink | partially_reproduced |
| figs1e-rf-size-laminar | blocked (data_missing) |
| figs1e-orientation-tuning-laminar | blocked (data_missing) |

**2. The dataset, assumptions and questions**

- **What it is:** one MATLAB file of trial-averaged MUA and CSD plus a descriptor PDF. I pinned v1, the only published version; the paper cites none. The descriptor says the lookup table is 3344×4; the file is 5548×5. The undocumented third column is the block (figure center or edge).
- **Undocumented storage:** excluded sites are stored as rows of zeros. The MUA is already normalized: catch-trial peaks have a median of 1.19, not 1.
- **CSD sign:** no unit or sign convention is given, and the descriptor's formula is garbled. The values are positive where the paper places the layer 4c sink, which is the opposite of the paper's printed formula.
- **Counts:** penetration 17 has CSD but no included MUA site. Leaving it out gives the paper's penetration counts exactly (29/14 center, 16/12 edge, 27 matched). Monkey S has 383 center sites against the paper's 370.
- **What is missing:** single trials, LFP, behaviour, eye position, RF mapping and orientation-split responses. This blocks seven claims.
- **The deposited values are what the paper analysed:** the mixed models reproduce its statistics almost exactly. For example, edge FGM in monkey S gives F(1, 16.3) = 43.6, identical to the paper, and center FGM gives F(1, 27.6) = 89.7 against the paper's F(1, 27.5) = 88.8. I used the deposited MUA as the main reading; applying the paper's normalization again gives the same outcomes.
- **Assumption:** deposited CSD sinks are positive. The basis is the paper's alignment text ("current sources in the deep layers to a current sink in layer 4c"). This affects fig2e and fig5a; fig5b comes out partial under either sign.
- **Questions for the paper's authors** (`methods_unavailable` findings):
  - How were the FGM latency fits started and constrained, and were the traces smoothed? My fits reach a median adjusted r² of 0.36 to 0.43 against the paper's 0.73.
  - What sign convention does the deposited CSD use?
  - Which depths make up the "layer 1" trace in Figure S4A?
- **Questions to a reader:** none.

**3. Where the protocol was unclear**

1. It has no rule for a paper-stated measure of fit quality that the attempt cannot match. I applied the chance-level rule by analogy and blocked the three Figure 6C claims as `methods_underspecified`, with every reading's result in the notes.
2. It does not say what to do when the deposited data are already processed with one of the paper's methods (normalization). I used the deposited values as the main reading, ran the stated rule again as a variant, and recorded it as a deviation.
3. The "trust the data" rule does not cover a sign convention that can only be inferred from the paper's physiology. I recorded it as an assumption (`assumed: true`), a major data finding and a question for the authors.
4. The rule that a `major` finding must cite a tagged cell also applies to `data_missing` findings. That forced me to add a cell listing the file's variables.

**4. Runtime and failures**

The work took about 50 minutes; the notebook runs in under 8 minutes, most of it the 2058 latency fits on 4 processes. The first `all` failed one check, a major finding without a cell, which I fixed. Several untracked dotfiles (`.bashrc` and others) and a `scripts/` folder at the repository root were not created by me, and I left them alone.
