I've answered every point in the round-1 report and no outcome changed: 10 claims reproduced, 15 blocked as too large. The final re-run of `python tools/entry.py all entries/mayama-2025` passes: the main notebook takes 32 min and a new companion notebook 20 min. `entry.py check` reports 0 errors.

**Outcomes**
- **fig3e-source-specific-surprise:** still reproduced, but now marked `assumed: true`. Under the Methods' rule for preferring electrodes, its (0,1) test fails (p = 0.63). I adopted the paper's code's rule because the link claim shows the paper's numbers were made with it, and recorded this as a deviation. A new `methods_unavailable` finding asks the authors to confirm the rule.
- **The 15 integrated-information claims:** still blocked as too large. The estimate is now measured, not extrapolated from one min cut:
  - I transcribed the paper's complex-extraction code (HPC.m and coreness.m) into the helper. On 30 random graphs it finds the same complexes as enumerating every subset.
  - The full partition of the largest graph (972 electrodes) took 93.1 s, and all 971 cuts split off a single vertex.
  - Fitting over seven measured sizes gives about 210 h of partitioning plus 16 h of pairwise integrated information (PhiR) on one core, so about 56 h on the runner's 4 cores. The notebook now cites the 60-minute limit from docs/protocol.md.

**Outputs the verifier asked for**
- **Companion notebook `phi_six_experiments.ipynb`:** runs the whole pipeline on every session of the six experiments with fewest preferring electrodes (EXP26, 9, 16, 10, 11, 6).
  - It matches the paper's Source Data for Phi_mc in 600 of 600 sessions, main-complex size in 599 of 600, and coreness in 600 of 600.
  - The per-experiment correlations and t² coefficients match within 0.002.
  - The IQR inside and outside the main complex (Fig. 4i) does **not** match: only 0 to 22 of 100 sessions per experiment agree. The code that builds the paper's main-complex membership is not published, so I added a `methods_unavailable` finding asking the authors how it was made.
- **Negative PhiR:** I counted it in sessions 1 and 100 of all 27 experiments. 26 of the 54 sessions have some, at most 0.84% of pairs. In the six full experiments, setting negative values to 0 changes nothing.
- **Second-order KL expansion:** I checked it exactly on an 8-unit Ising model; its relative error is at most 2.2e-4. The same cell shows the mean-field surprise is up to 79 times the exact value near the critical point. I say so in the notes, but the claim is stated within the mean-field approximation, so the outcome stands.

**Corrections and text**
- **Methods 5.3:** the notebook now says outright that Methods 5.3 do not describe the rule the paper's results use.
- **SDs:** the paper's SDs are population SDs; computed that way they give 359.3, 347.5, 311.0 and a DIV SD of 6.96, all matching the paper.
- **Smaller fixes:** the age check now covers all 27 experiments, the PSTH criterion prints as booleans, and the dangling helper comment is gone.
- **Record and README:** I updated the README, the record's notes and findings, and added the round-1 `verifications` block with the verifier's reasons and my responses.

**Questions for a reader:** I created `questions/mayama-2025.yaml` with two questions:
- The criterion's total of "about 993" counts the 32 stimulation electrodes, which the paper says were not recorded. Over recorded electrodes alone the non-preferring count is 255.7, outside the tolerance.
- Whether M2's main reading should be the code's rule.

**Not done**
- I did not change any claim, as the rules require.
- I could not find why the Fig. 4i IQR inside and outside the main complex differs. I tried several electrode orderings and other scales, and none matched.

`numba` and `threadpoolctl` were added to the entry's requirements and the lock. Untracked dotfiles (`.bashrc`, `.idea`, `scripts` and others) appeared at the repo root; I did not create them on purpose and left them alone, so check that the workflow does not commit them. Nothing was committed or pushed.
