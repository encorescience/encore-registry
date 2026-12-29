I've corrected the beh-world-change-cost result, which the verifier showed was wrong. The rerun of `python tools/entry.py all entries/wimmer-2023` passed with 0 errors in 24.2 min, and `entry.py check` also passes. Nothing is committed.

**Outcomes.** No outcome changed. beh-world-change-cost stays `partially_reproduced (assumed)`, as round 2 requires. Under `proposed` I recorded a change to `reproduced (assumed)` for round 3 to review:
- The paper's SI says to use correlated random effects where the model converges and uncorrelated ones otherwise. The rerun shows the correlated option model (reading b) does not converge: its largest gradient is 0.20, where 0.01 is required.
- So reading (b) is the uncorrelated fit: −0.0473, z = −2.33, p = 0.020. That is negative, significant and within tolerance of the paper's −0.0482.
- Reading (a), the stay model, converges with correlated effects and gives p = 0.054, just missing p < 0.05.
- The criterion is met when either named reading matches, so the claim is reproduced under reading (b). The verifier would give this outcome.

The earlier figure of −0.0449, p = 0.062 matched no notebook output, so I removed it. That non-converged fit now gives −0.0450, p = 0.060, shown for reference only.

**Corrected or added:**
- **Helper (`wimmer.py`):** `glmm` now keeps the fit that did not converge, so the notebook can show it.
- **Cell 44:** now prints the failed fit's convergence details and its interaction next to the fallback. It also prints the result under the SI's rule for each reading.
- **Text that rested on the error:** corrected in cells 0, 43 and 45, the Summary row and sentence, the README row, and the claim's notes and deviation in the attempt record. The notes now state that (a) gives p = 0.054. Finding 10 now also covers the option model and asks which regression carried the world change term.
- **Minor points:**
  - Cell 28 now says the 0/1 RT fit reports `converged False`.
  - The README and `entry.yaml` now give the runtime as about 25 minutes.
  - Cell 52 and the record note that the same-start trial interaction is about a third of the paper's (0.081 against 0.234) while the half-split effects match, and that this is not explained.
- **Round 2 under `verifications`:** all 34 claims, with the verifier's reasons and my responses. It disagreed on beh-world-change-cost and agreed on the other 33.

**Not done:**
- No round-2 `findings` entries, because no finding is rated `critical`; the verifier agreed none should be.
- No question added to `questions/wimmer-2023.yaml`, because the verifier reported no misreading of the paper.
- The unexplained lower NLLs in the RL fits are still unexplained. The record says so, and a finding asks the authors.
