Round 1 is done. Ten outcomes changed. The entry re-ran cleanly with `python tools/entry.py all entries/millman-2020`: the main notebook took 1720 s and the model notebook 514 s, and `check` reports 0 errors. I checked the executed outputs against every revised conclusion and the record, and they match.

**Outcomes that changed**
- **fig2d-vip-suppressed-by-contrast: partially reproduced → reproduced.** The verifier was right that the legend reading had been run without the family-wise correction the legend asks for. With a Bonferroni correction over each line's cells, Vip is 0.111 and the other lines are 0.006 to 0.018, so the criterion holds. Holm's correction and Bonferroni over all 1495 cells give the same answer, and so do all five seeds. The verifier had marked this claim not reproduced.
- **Partially reproduced → not reproduced:** fig2c-vip-greatest-bias, fig2e-pyramidal-layer-progression, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-sst-running-high-contrast, fig4-glm-sparse-weights, fig5d, fig5i and fig5jl. None of these criteria defines a partial case, and each fails, so I took the verifier's reading. Each claim's notes say which parts still hold.
- **fig5g stays blocked.** I ran the fourth reading of G(0) the verifier suggested, 30·√(2/π). It puts the transition at 54 at every scale below the critical one, and a finer scale grid puts the critical weight at −0.629 to −0.635. But 30·√(2π), which is the sum of the code's own connection profile, puts the transition at 3 to 5. The only thing favouring the new reading is that it matches the figure, so I adopted neither. The question for the authors now lists all four readings.

**Added or corrected**
- **Cells with no events:** these now get p = 1. Neither the 35 sessions nor the 1495 cells include one without events or with events in only 1 to 3 trials, so no number changed.
- **The code's responsive cells** are now run for fig2s1a, both selectivity claims and all Figure 3 claims. No outcome changes. The margins the verifier thought could flip did not: Rbp4's median DSI is 0.467 against Vip's 0.486.
- **Undefined angle in fig2s1a:** the session with a vector sum of length 0 is now marked. Excluding it gives 3 of 5 sessions within 45°, still a fail.
- **Figure 3 counts:** a session now counts only if it contributes at least one condition. The notebook prints how many cells have data, for example 18 of 32 Vip cells.
- **Sst GLM without the 250 µm session** is now fitted. The pattern is the same.
- **statsmodels convergence:** the notebook now shows that statsmodels' fit at maxiter 200 has not converged. Its objective is higher than the converged solver's for every model, and its largest violation of the optimality conditions is 0.04 to 0.85, against 0. I added these numbers to the existing GLM finding.
- **fig5jl bifurcation rule:** the factor-of-two rule is replaced by a 0.01-step ratio grid. The rates change smoothly up to 0.96 and first jump at 0.97, far from the paper's 0.8. The notebook also shows how many finite values each reading's "decreasing" test has, so an empty test is visible.
- **Paper's code beside the ports:** the main notebook has a new cell (tagged `code-ports`) that prints the paper's original functions so they can be compared with the ports.
- The round is recorded under `verifications` with all 31 claims. The two "question for the authors" findings (Figure 5g and 5j to 5l) are updated. Conclusions, summaries, the README and `ssn.py` are updated to match.

**Not done**
- No questions went to `questions/millman-2020.yaml`, because the verifier reported no place where the claims file misreads the paper.
- No critical findings exist, so there was no findings review to record.
- `runtime_minutes` for the main notebook still says 54, although this run took 29 minutes. Changing it now would force the next run to execute again; the model notebook's value is updated to 10.
- Nothing is committed.
