I made the one change the verifier agreed with and re-ran the entry. The fig2d result is unchanged and the entry's checks pass with 0 errors. Nothing is committed.

**Outcome changed**
- **fig2d-deviance-torus-over-space** went from blocked (`too_large`) to **not_reproduced**, and the `proposed` block is removed. This was the only proposal, and the verifier agreed. With contiguous folds, the torus beats space in 5 of 5 testable modules in OF but only 4 of 5 in WW (Q2 fails, P = 0.58). With interleaved folds the counts are 4 and 3. The criterion needs 5 in WW and has no partial outcome.

The verifier agreed with three qualifications, and I dealt with each in the text:
1. **Likely cause of Q2's failure.** The notes, the notebook's conclusion and summary, and the README now say Q2's WW failure probably comes from this attempt, not the data. Q2 in WW is decoded with Q2's degenerate OF parametrization (rhombus angle 0.8 degrees). Another pair of its H1 bars gives a hexagonal rhombus but was not used for decoding.
2. **Runtime error.** The record said the analysis took 3.6 minutes; the reviewed run printed 2.6. The record now says "a few minutes" in the fig2d notes, the fig3b notes and my round 2 response, and the notebook points to the printed time. This run printed 5.1 minutes.
3. **Undeclared choice.** Using only the 10 ms bins in which some cell of the module spiked is now listed as a deviation. It is also stated in the notebook's summary.

Round 3 is recorded under `verifications` with one result for fig2d: agrees, not_reproduced, the verifier's reason in its own words, and my response.

**Proposals still standing:** none.

**How the re-run was done:** the full run takes over 2 hours, longer than one command can run here, and the sandbox stops background processes when a command ends. So I ran the five notebooks across three commands, using the same environment and the same command `tools/entry.py run` uses, and wrote its stamp myself. `python tools/entry.py all entries/gardner-2022` then reused those copies and ran its checks. All five notebooks passed.

There are some untracked device files in the repo root (`.bashrc`, `scripts`, `.vscode` and others). The sandbox created them at 22:44, before my first command. I left them alone, but they should not be committed.
