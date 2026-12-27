**Checker:** `claims/balakrishnan-2025.yaml: 78 claims, 76 quotes, 17 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`, entry added under `checks`). I compared it with the main text, the supplement and its figures, and the four code repositories at the commits it cites. No claim id, statement, quote or existing expected value needed changing, and all 60 values from Table S1 match.

**Changes to the shared header**
- **Swim modes:** the code's reversal limit now counts as the main reading, because it equals the Methods' 10 bouts. The rule for which bouts count as persistent is now credited to the code.
- **Model, simulation and imaging details:** I added settings from the code, and the Methods' four network layers. The code also fits the emission models on a different set of trajectories than the Methods describe; this is now a named variant.
- **Contradictions in the paper:** I added two, on which end of the chamber is cold and on whether Figure 3I shows deconvolved activity.

**Changes by claim**
- `fig5hi-turn-emissions`, `fig5jk-displacement-emissions`: the file called these inputs open or used its own (30 degrees, training means). They are now the code's.
- `fig4a-cold-hot-clustered`, `fig4b-tg-novel-clustered`: the shuffle was wrong. The code shuffles over all segmented neurons, not only clustered ones.
- `figs3dj-decorrelated-in-medulla`: the mean absolute correlation now decides. The signed mean was also required, but it barely differs in the paper's own figures (about 0.00 against -0.04, read from the colors).
- `figs1g-nonparametric-hot`, `figs5c-emission-models`, `fig5d-transitions-stimulus-controlled`: places where the code departs from the Methods are now named. The cold simulation claim follows `figs1g`.
- `fig4c-decode-temperature-change`, `fig4c-decode-context`: added the missing rule for deciding the outcome under two readings.
- `figs1de-temperature-change-range`: the two reported numbers are now under `expected`.
- `fig1h-turns-larger-when-heating-in-hot`, `fig4d-types-tile-gradient`: added a reason and a citation.
- The three `fig7c` claims: spacing only.

**Still open**
- The images of main Figures 1 to 7 were not supplied. Significance marks and the KL values in Figures 6B and 6C could not be checked.
- The text says predicted persistence in the cold is longer for cooling, which contradicts Figure 2F. The claim is tested as printed.
- The paper is inconsistent on 72 or 67 cold-regime fish. Its Methods and code differ on a clustering cutoff of 0.5 or 0.71. Both readings are run in each case.
- Some pass/fail bounds are the file's own choices, because the paper gives no measure. Outcomes that turn on them rest on an assumption.
- Two by-eye statements have no claim: response types not confined to specific nuclei (Figure S4A), and simulated trajectories resembling real ones (Figure 6E).

Nothing was committed or pushed.
