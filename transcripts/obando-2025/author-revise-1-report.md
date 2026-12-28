I've revised the attempt for round 1. One outcome differs from the verifier's: I kept figs21 as partially reproduced where the verifier said not reproduced, and recorded the disagreement. No other outcome changed. The entry re-ran cleanly (7.3 min) and `tools/entry.py check` passes with 0 errors.

**figs21: kept as partially reproduced.** The verifier gave not reproduced because the model's conditions start Block 2 in a different order from the data's (5 < 15 < 10% in the model against 5 < 10 < 15% in the data).
- The notebook now runs the paper's own Fig. S21 model from its code. It gives exactly our values (0.868, 0.975, 0.932 s), so the paper's model has the same wrong order.
- Under the looser reading of "near 0.5", the data's error rates are near 0.5 in all 24 bins. So two of the criterion's three conditions hold and only the order fails.
- The order depends on Block 1 starting thresholds that come from the code's fit and are not in Tables S8 or S10. Equal thresholds reverse the order, and raising the 15% one from 1.07 to 1.095 puts 15% above 10%.
- I asked a reader whether "qualitatively matched" includes the order, and added a finding asking the paper's authors about the missing thresholds.

**Other outcomes, unchanged:**
- **figs6 (partially reproduced):** the notebook now states the chosen reading of "near chance", the literal one. A bootstrap over participants, run under five seeds, brings the 5% interval to 0.5 but not the 10% or 15% ones, so the outcome holds under every seed. The ambiguous bound is asked of a reader.
- **figs2 (blocked, data missing):** the notebook now reports what the earlier pilot file `evcl1-pilot8` holds: survey answers by condition, accuracy and reaction time trends at 5% and 15%, and no participants shared with the 197. It is still not the 594-person pilot with confidence judgments that the criterion names.
- **Tables S3 to S5 (reproduced):** with errors clustered by participant, the decision time effect is not significant (p = 0.088, 0.13, 0.28), and with one row per participant the slope is -0.059 (p = 0.27). The outcomes stand because the criterion uses the paper's own regression. I added this as a finding about the paper.

**Other additions and corrections:**
- **Fit details:** the notebook prints each deposited fit's formulas, data subset, parameter bounds and sampler settings from the paper's fit notebooks.
- **Model check:** the paper's own model code now runs in the notebook, with numpy standing in for torch, and our port matches it exactly. The check found one bug in our port: it reset the error rate above 0.499 where the code only resets 0.5 or more. I fixed it; no outcome or order changed.
- **Raw files:** all 197 are now compared with the combined CSV, not 20, and none differ.
- **Smaller requests:** signal detection times are shown to be stable over the 50 trials, and 42 of the 45 times over the 500 ms limit are between 501 and 550 ms. A proxy shows the trial-200 coding error moves each participant's Block 1 slopes only slightly. Posterior medians are shown alongside means.
- **Record:** the round is recorded under `verifications` for all 31 claims. There were no critical findings to review, and the two new findings are at the end of the list. Two questions are in the new `questions/obando-2025.yaml`, and the README and summary are updated.

**Not done:**
- The HDDM fits were not re-run; that package still won't build here.
- I did not compute the Satterthwaite p-values the verifier mentioned; the record keeps Wald z as a stated deviation (e.g. 0.105 against 0.107).
- I did not use the deposited fit over all conditions, because it is a different model from the pooled reading in the claims file.
- `entry.yaml` says 12 minutes of runtime, from the first of the two runs; the final run took 7.3.

Several untracked dotfiles and folders (`.bashrc`, `.idea`, `scripts`, …) appeared in the repository root during the session. I didn't create or touch them, so check them before the workflow commits.
