**Checker result:** `claims/forger-2011.yaml: 24 claims, 24 quotes, 0 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). Only `claims/forger-2011.yaml` changed, and no claim ids changed. I read the text, Text S1 and Figures 2 to 7, S1 and S2 from the journal's site. I also ran the paper's model equations to check its printed values. I did not look at the dataset.

**Changes, by claim**
- **All seven model claims** (`fig2b-depolarizing-rms`, `fig2b-oscillatory-component`, `fig2c-rebound-rms`, `figs1-endogenous-similar`, `fig5a`, `fig5b`, `fig5c`): phi = 1 is added as a reading beside the stated 1.5. The printed end state (V, m, n) follows from the equations with phi = 1, not 1.5.
- **`fig2b-depolarizing-rms`**: the criterion fixed h at the printed 0.5954, probably a misprint. The equations give 0.535, and Figure 2A also draws h well below rest. The model's own end state is added as a reading.
- **`fig2b-depolarizing-rms`, `fig2c-rebound-rms`**: mean squared current is added as a variant that does not decide the outcome (see the first open item).
- **`fig3c` (both claims)**: there is now a rule for when the example axon cannot be identified. The same-RMS check now has two readings, the last 20 msec or the whole applied stimulus.
- **`seven-axons-confirmed`**: the Gaussian histogram is added, since the paper confirms all of Figure 3B to 3D. The unsupported word "consistent" is removed.
- **`fig5c-revised-model-matches`**: the comparison with the original model now cites the Discussion.
- **`fig7a-short-excite-long-inhibit`**: the only measure, a mean over 5 to 10 msec, is not in the paper, and the paper's own figure would fail it against the early-level baseline. A second reading, based on the legend, is added.
- **`fig7b-correlations`**: the statement no longer credits the text with a conclusion about long-PSC spikes that only the figure shows.
- **`fig7c-high-ph-shapes`**: the omitted weaker fluctuation in the long-PSC signal is added.
- **Opening comment**: the description of where Figure 3C cuts the stimulus is corrected. Two disagreements within the paper are added: eight traces in Figure 4 for seven axons, and a stimulus about 35 msec long in Figure 3C against 20 msec in the text.

Each main finding has a claim, and every claim comes from this paper.

**Still open**
- **RMS or mean square:** it is unclear which the paper's percentages describe. This is a question for the paper's authors.

| Traces | Paper says | As RMS | As mean square |
|---|---|---|---|
| Figure 2B | 40% | about 22% | about 40% |
| Figure 2C | 22% | about 10% | about 19% |

- **Phi:** which value was used for Figures 2, 5, S1 and S2 is also a question for the authors.
- **The 38% in Figure 5A:** the figure cannot confirm it, because the green curve looks scaled to itself, against the legend.
- **Thresholds:** the paper gives none for "close", "similar" or "a few msec", and no axon counts for Figures 6 and 7. The file's values for these are the first reader's choices and are named as such.
