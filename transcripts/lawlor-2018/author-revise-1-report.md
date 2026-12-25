I've revised the attempt for every point in the round-1 report. The entry was re-run from a clean environment: it passed in 26 minutes, and `entry.py check` and the attempt schema both report no errors. Nothing is committed.

**Outcome changes**
- **figs6-convergence: partially reproduced → reproduced.** Problem 6 was a real bug: the Methods' "150 ms" filter was built 160 ms wide. With that fixed, Monkey M's fit stops at iteration 5 and the training log likelihood rises at every step. The claims file's rule applied to training log likelihood also stops at 5. Round 2 reviews this change.
- **tab1-shuffle-control** keeps partially reproduced but is now marked `seed_sensitive`. On reach set (i), seed + 2000 meets every condition under groupings (a) and (b).
- **All other outcomes are unchanged in category.** The numbers moved:

| Claim | Before | Now |
|---|---|---|
| tab1-basic-time-warp-median, Monkey M | 0.00571 | 0.00603 (now outside tolerance) |
| tab1-comprehensive-time-warp | 0.00460 / 0.00517 | 0.00335 / 0.00549 |
| fig7-single-reach-corrections | 251 of 368 reaches | 247 of 368 |
| figs5-bin-duration, 40 ms ratio | 1.92 | 1.38 |

**Corrected or added**
- **Basis widths (problems 5 and 6):** the Methods' widths are now exact in milliseconds at every bin width, through a new `movement_cols_exact` in `lntwp.py`. At 10 ms it matches the code's filter to 1e-15. The code's rounded widths stay as a variant.
- **Code printout (section C):** a new cell prints the relevant lines of the paper's Matlab code at the pinned commit. They confirm that model_num 10 keeps only speed (it drops velocity and acceleration), that `LLHD_mean` is computed on held-out predictions, and the bootstrap call.
- **glum check (problem 8):** a cell minimizes the `lassoglm` objective directly. It matches glum on three neurons, with objectives equal to 8 digits.
- **Fig. 8 path shape:** the distance from the diagonal and the slope are now printed. Reach 28's path is the 10th closest to the diagonal of 368, which contradicts the verifier's reading of the plot. The outcome stays not reproduced, because the criterion as written fails.
- **Boundary values (problem 3):** medians and the figs4 interval margin are now printed at full precision. The figs4 margin is now 7.7e-4 to 8.5e-4, no longer about 3e-5.
- **figs6:** the claims file's stopping rule is now also applied to training log likelihood, and every decrease is listed.
- **Handover (problem 10):** the summary cell now has its `## Summary` heading, so the handover drops it; I checked this.
- **Questions:** I created `questions/lawlor-2018.yaml` with two questions for a reader. One is the contradiction in the untuned-model definition (problem 1). The other is whether the share of diagonal steps is the right test of "relatively diagonal" in fig8 (problem 2).
- **Record:** all notes, measured values, deviations, three findings, the README and the notebook conclusions now match the new numbers. Round 1 is recorded under `verifications`, with the verifier's reasons in its own words and my responses.

**Not done, and why**
- **Simulation claims:** they stay blocked as `not_runnable`, not `data_missing` as the verifier gave. The claims file marks them `data: elsewhere`, and the protocol forbids `data_missing` for those; the check tool enforces this. The disagreement is recorded.
- **Full-support reading of the basis formula:** not run. The verifier itself judged the half-maximum reading reasonable.
- **Per-neuron comparison with Fig. 9/10:** not done, because the paper publishes those values only as plotted points.
- **Problems 4 and 9:** no change; the replies are in the record. The tied-rate handling in problem 9 matches the paper's code, and the docstring now says so.

Some untracked dotfiles (`.bashrc`, `.gitconfig`, `.idea`, `scripts` and others) are in the repository root. I did not create them on purpose and left them alone; the workflow's commit should not pick them up.
