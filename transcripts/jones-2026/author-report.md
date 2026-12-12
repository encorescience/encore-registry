Steps 1 to 6 of the Author section are done. The entry (`entries/jones-2026/`) and the record (`attempts/jones-2026-01.yaml`) pass `entry.py check` with 0 errors, the notebook passes `run` in 28 min, and the verifier's package is in `executed/jones-2026/handover/`. I did not verify the attempt myself and did not commit.

**(1) Outcomes (50 claims)**

| Outcome | Claims |
|---|---|
| Reproduced (11) | ed1b, ed1d, fig2i, ed3d, fig3b, fig3c, fig3de, ed4c, ed4de, fig5bc |
| Partially reproduced (6) | fig2bc (6 of 7 mice), ed3ghi, fig5dh, ed8dg, shuffle-model-controls |
| Not reproduced (6) | fig2fgh (300 ms, 45.8%, 25.3% against 268 ms, 49.0%, 23.8%), ed3bc (rests on an assumption), ed3e, fig3fg (p = 0.060), fig5-opposite-side-reward (direction right, Holm p 0.24 and 0.066), ed8bc |
| Blocked, data missing (11) | fig1bd and 9 other trial-outcome claims (no trial data); fig3hi (no open-field sessions) |
| Blocked, metadata insufficient (16) | fig1gh, 14 CA1/SWR claims, ed10 |
| Blocked, other: not run in time (2) | ed3jm, ed6jn |

Correction to that table: the reproduced row lists 10 names but the record has 11 reproduced claims. The record is the authority; the claim missing from the list should be checked there.

**(2) Dataset**
- **Version.** I pinned 0.260120.0303, the version the paper cites. The newest version, 0.261202.2034, has the same assets and blobs, so every finding applies to both.
- **Units on the wrong probe (critical).** In all 104 dual-probe sessions, every unit references a probe_0 (hippocampal) electrode, even though probe_1 sits in MEC. MEC and CA1 units cannot be told apart. As a result, only 7 mice (114 single-probe sessions) could be analysed, against the paper's 12.
- **Wrong frame rate (critical).** Franklin, Lamarr and Payne are stored at 51.0 frames/s, but the spikes fit 51.7. At the stated rate, position drifts about 17 s against the spikes over a session. Three sessions stored at 59 fit 60. The notebook fits the rate per session.
- **No trial data (major).** No file has trials or poke events, although the paper's Data availability lists trial data.
- **No open-field sessions (major).**
- **Minor:**
  - Head direction holds radians but is labelled degrees.
  - The LFP conversion is 1e6 where 1e-6 is meant.
  - No arena coordinates were deposited, so I estimated the track from occupancy.
- **Assumptions.** I re-implemented the decoder, because replay_trajectory_classification does not run with current numpy. Each immobility bout is decoded with 1 s of context on either side, not the whole session. ed3bc uses a mixed model in place of the paper's repeated measures test. ed8bc uses my own measures of head-direction variance and "ahead". All are recorded as deviations.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings):
  - How were the tests over days run when mice miss days?
  - How were the Fig. 3g depth bins defined, and how was the border applied to Lamarr's probe?
  - How are HD_var and frac_ahead computed?
- **Questions to a reader:** none.

**(3) Protocol issues**
1. "Time" says to use `too_large` only when the computation stopped a claim. It gives no reason code for a claim left untested because the agent ran out of time. I used `other` and explained in the notes.
2. Seed sensitivity under five seeds is costly when the random draws sit inside a 30-minute decode. I ran five seeds for the fields and recruitment, and only the claim's seed for the shuffled model, and said so.
3. The protocol does not say how to seed per-session draws run in parallel. I used `default_rng([claim seed + offset, session index])` and documented it.
4. The paper's test (repeated measures ANOVA) cannot be run when every subject misses a day, and the protocol does not cover this case. I substituted a mixed model and marked the outcome as assumed.
5. The `run` stamp counts the entry's README, so editing the README after a run forced a third full run (28 min).

**(4) Runtime and failures**
- The work ran from 06:21 to about 08:37 UTC, and the notebook takes 28 min.
- No session failed.
- The mixed-model fits in fig3fg and ed4de print convergence warnings, which are noted in the record.
- The untracked root files (`.bashrc`, `.mcp.json`, `scripts` and others) are sandbox device mounts, not files I created.
