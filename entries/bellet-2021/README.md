# Bellet et al. (2024) from EBRAINS CJ9N-6CZ

Tests the findings of [Bellet et al. (2024)](https://doi.org/10.1101/2021.10.04.463064) on
[EBRAINS CJ9N-6CZ](https://doi.org/10.25493/CJ9N-6CZ) v1, multi-unit recordings from the ventrolateral
prefrontal cortex of two macaques in the visual local-global paradigm, and on the control experiment the
paper deposited at [Figshare](https://doi.org/10.6084/m9.figshare.24311929.v1).

| Claim | Data | Outcome |
|---|---|---|
| tables2-trial-counts | dataset | reproduced |
| fig2d-selectivity-types | dataset | partially reproduced |
| fig2-selectivity-variables | dataset | reproduced |
| figs2-informative-channels | dataset | not reproduced |
| fig3af-stimulus-identity | dataset | partially reproduced |
| fig3bg-serial-position | dataset | reproduced |
| fig3bg-first-item-reactivation | dataset | reproduced |
| figs3-last-item-incomplete-trials | dataset | reproduced |
| fig3ch-global-context | dataset | reproduced |
| tables3-s4-context-channels | dataset | reproduced |
| figs4ab-example-channels | dataset | reproduced |
| fig3di-local-deviance | dataset | reproduced |
| figs4gh-unpredicted-local-deviants | dataset | reproduced |
| fig3ej-global-deviance | dataset | reproduced |
| fig3ej-biphasic | dataset | reproduced |
| figs4cd-global-deviance-by-sequence | dataset | reproduced |
| figs4ef-cross-condition | dataset | partially reproduced |
| figs4gh-local-axis-no-global | dataset | reproduced |
| figs5ab-eye-velocity-local | dataset | blocked: data missing |
| figs5ab-eye-velocity-global | dataset | blocked: data missing |
| figs5ab-deviance-without-eye-movements | dataset | blocked: data missing |
| participation-ratio | dataset | partially reproduced |
| figs5cd-interactions-main-effects | dataset | partially reproduced |
| figs5cd-interactions-decoded | dataset | reproduced |
| fig4a-d-context-after-any-trial | dataset | reproduced |
| fig4ef-context-weakened | dataset | reproduced |
| fig4ef-context-restored | dataset | reproduced |
| fig4gh-habituation-slope | dataset | partially reproduced |
| fig4ij-context-on-deviance-axis | dataset | reproduced |
| fig4ij-rare-xx-extra-deviation | dataset | reproduced |
| fig5-generalization-context | dataset | reproduced |
| fig5-generalization-local-deviance | dataset | reproduced |
| fig5-generalization-global-deviance | dataset | reproduced |
| fig6b-deviance-decoder | elsewhere (Figshare) | reproduced |
| fig6c-deviance-not-adaptation | elsewhere (Figshare) | reproduced |
| figs6-change-decoder | elsewhere (Figshare) | reproduced |
| fig6a-change-response-declines | elsewhere (Figshare) | reproduced |
| fig6d-diverse-mua | elsewhere (Figshare) | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Five outcomes change under some of the five seeds: fig3ej-global-deviance,
figs4cd-global-deviance-by-sequence, figs4ef-cross-condition, fig4ef-context-weakened and participation-ratio.
In monkey H, context generalizes over sessions only weakly, and the further deviation of rare xx trials is not
told from zero. Context decoding uses folds that mix trials of the same blocks; with whole blocks held out it is
not seen before the sequence.
The contrast of fig6c-deviance-not-adaptation is significant with the training of the paper's code, and not with the
restriction on training images that the Methods state.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bellet-2021-01.yaml`](../../attempts/bellet-2021-01.yaml).

Checks made on the data: sessions, trials, blocks and image pairs against the paper, the first 50
trials of each block, onset intervals, reward times, the range of the spike times, copies between
channels, and the clock of every session (decoding of local deviance is at chance before the last
onset and rises after it). The problems found are in the cells tagged `finding-` of the first notebook.

- `reproduce_bellet_2021.ipynb`: all claims on the EBRAINS dataset, about 10 minutes.
- `control_experiment.ipynb`: Figures 6 and S6, about 21 minutes. It streams 7.3 GB and holds up to
  about 4.5 GB in memory.
- `localglobal.py`: loading, rates, population axes, AUROC and the cluster test. Other notebooks on this dataset
  can import it.
- `claims_mua.py`, `claims_more.py`: one function per claim. `control.py`: the control experiment.
