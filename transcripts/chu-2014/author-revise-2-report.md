The round-2 revision is done and recorded, and no outcome changed. The verifier agreed with all 54, so nothing is under `proposed`: 15 reproduced, 13 partially reproduced, 12 not reproduced and 14 blocked, all for monkey M1 only. The clean re-run took 18.5 minutes and passed with 0 errors. The new numbers match the text, and all earlier outputs are unchanged.

## Corrected
- **Main claim (`fig11ef-distance-adds-nothing`):** the text now says the deposited values don't all agree. Without strengths under 0.0005, the paper's own test still finds no effect of distance. The likelihood ratio test does find one for correlation strength (p = 0.031), and model selection keeps distance.
- **`model-selection-three-factors`:** now marked as resting on an assumption. With the z-test p-values the outcome would be not reproduced.
- **Overstated sentences:** I fixed all 11 the report listed, in the notebook, record or README.
- **Round 1 record:** it now includes the verifier's "Could not check" list.

## Added
- An MD5 of the file as read, which equals the published one.
- More seeds for three claims. In `table1-cp-single-factor-variance`, the order of SF/phase/orientation and distance changes with the seed in two of the three pair sets, but not in the main one.
- The six model claims not yet repeated on correlations recomputed from the spikes. Five would keep their outcome. `distance-equal-sampling` would become not reproduced, because distance alone then predicts correlation probability (p = 0.023 to 0.047).

## Kept as it was
- **`firing-rates` and `color-strongest-predictor`:** not marked as assumptions, because one matching reading is enough for them. The text now says both depend on the reading, and why that rule doesn't cover `fig6lm-cs-weak-decline`.
- **Deposited correlations:** they still decide the outcomes, which the verifier called reasonable.

## Not done
- **`fig8-od-pair-types`:** the verifier again says the claims file misreads the paper. The question to a reader is still open in `questions/chu-2014.yaml`, and I did not change the claim.
- **Critical findings:** none is rated critical, so there was no review of one to record.
- **Repository tests:** not run, because `pytest` is not installed here. The entry's own checks passed.
- **Commit:** nothing is committed. `git status` also lists `scripts` and some dotfiles that I didn't create and that should be left out.
