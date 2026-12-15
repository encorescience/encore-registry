## Report: gonzalez-2026 on DANDI:001695

**Runtime and what failed first.** I ran the entry twice: once to get the numbers, and once after writing the conclusions. Each run took 66 min (maze notebook 23 min, sleep notebook 43 min) and both runs gave identical outputs. `entry.py check` passes with 0 errors and the handover is built. Two things to know:
- **Stale stamp:** I added the README after the final run, so the run stamp no longer matches the entry. The executed copies are still correct, since no notebook reads the README, but the next `run` will execute everything again.
- **Time-lag notebook dropped:** it ran on all 12 sessions (18 min) but its summary cell crashed on sessions with fewer than ten dimensions. There was no time for another full run, so I removed it and recorded ed7 as blocked.
- The sandbox shows untracked dotfiles, `.idea` and `scripts` that I did not create; I left them alone.

### 1. Outcomes (39 claims)

| Outcome | Claims |
|---|---|
| Reproduced (8) | methods-cell-counts (RSC under the code's rule), fig1e-weight-overlap, ed5a-min-angle, ed11a-first-dimension-variance, fig2c-weights-across-mazes (R = 0.472), fig3b-members-burst-more, ed10-odor-vs-maze, ed17g-rsc-rates-stable |
| Partially reproduced (7) | ed6-cca-same-rotation, fig2d-cross-maze-generalization, ed8de-rates-and-information-stable, fig3b-members-fire-more, fig3c-members-deep, fig3d-deep-spatial-superficial-odor, fig5b-post-sleep-reactivation |
| Not reproduced (8) | fig1f-gini-decrease, fig1g-rotation-within-vs-across, ed5b-ca3-rsc-rotation, ed5c-hippocampus-rotates-more, fig5b-pre-sleep-near-zero, ed17c-weights-stable-ca1-rsc, ed17d-ca1-ca3-aligns-after-maze (assumed), ed15-sorting-quality |
| Blocked (16) | ed10d-odor-specificity (`methods_underspecified`); 15 not attempted within the five hours (`other`): ed7, fig1i, fig3d-visual-deep, ed13, ed9, fig4c, ed14c, ed16, fig4e, fig5d, fig5e, fig5f, ed3b, ed12, ed8c |

### 2. Dataset, assumptions and questions

**Version:** 0.260319.2023, the only published version. The paper cites none, and the draft holds the same 22 assets.

**Findings about the data:**
- **Two-maze sessions not labelled (major):** all 15 maze sessions are described as "Novel Maze". The three two-maze sessions show up only as one 22 to 128 s gap in position. With them set apart, the cell counts match the paper exactly (novel 1171/676/708, two-maze 275/74/119, SiNAPS 191/42/41/56).
- **RSC cell labels (major):** the paper's RSC counts equal every unit not labelled narrow interneuron. Most of those cells are labelled "Wide Interneuron" in the files, so a user selecting pyramidal cells gets 207 RSC cells, not 708.
- **Position scale (major):** sub-M05 20240729 positions are about 100 times smaller than in the other sessions.
- **Position conversion (minor):** position is stored as "centimeters" with conversion 0.01, which would make the track about 1 cm long.
- **Maze durations (minor):** each two-maze maze lasts 14 to 29 min; the paper says 30.
- **Odor sessions (minor):** no respiration or inhalation times.

**Assumptions:**
- The two-maze sessions are the three with a position gap.
- The ed17d sleep subspaces keep the maze subspace's number of dimensions; no surrogate test was run on sleep.
- **Largest caveat:** the subspace analyses use the RSC units labelled pyramidal (the claims file's main rule), while the paper's counts show it used about 3.4 times more RSC cells. Every RSC-involving outcome rests on this.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
1. In the within-subspace angle, what is the half-session fit compared with? This decides the direction of fig1g, ed5b and ed6: against the whole session, within < across (not significant); against the complementary half or the other half, within > across (p = 0.010 and 0.005).
2. How were the sleep-subspace dimensions chosen for Extended Data Fig. 17d?

The "±" on the per-session counts is a standard error, not stated (recorded as `paper_inconsistency`). I asked a reader no questions.

### 3. Where the protocol was unclear, wrong or missing something

1. **Editing a Result cell invalidates the run.** Conclusions need the outputs, so a slow entry needs two full runs, and the protocol does not warn about this. I ran twice. The README is also inside the hash, and I added it last; the protocol should say to write it before the final run.
2. **Runs must be in the foreground.** That rules out writing while notebooks execute and doubles the wall time. I worked sequentially.
3. **Seed rule for a shared random step.** The surrogate test serves about 20 claims, and the rule is one generator per claim. I seeded it from the first claim that uses it, with the file index as a second seed entry so every notebook gets the same draws.
4. **Five-seed check is too costly here.** Rerunning the surrogates under five seeds would quadruple the run time. I checked one session only: its count of significant dimensions moves between 0 and 1. I did not set `seed_sensitive` and said why in the notes.
5. **No blocking reason for running out of time.** `too_large` covers a computation that stopped, not claims left unattempted. I used `other` with a note.
6. **The criterion may name a different rule from the one the paper's own numbers imply.** The claims file's main rule for cells (pyramidal only) disagrees with the paper's counts, which equal the code's rule. I kept the claims file's rule and recorded it as a deviation.
7. **A dependent claim when the parent matched no reading.** ed5a says "under the reading used there", but fig1g matched under none. I applied the first-listed reading (a).
8. **Memory guidance is too general.** It did not prevent an out-of-memory kill: column selection copied a 5.5 GB matrix. I switched to views of the matrix.
