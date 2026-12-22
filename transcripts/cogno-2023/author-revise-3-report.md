One outcome changed in round 3, and no proposals are left open.

**Changed outcome**
- **fig1-primary-frequency-below-0p1** goes from partially reproduced to not reproduced. The verifier agreed that both expected values fail under both readings:
  - lowest per-session maximum: 0.0227 Hz (reading a) and 0.0246 Hz (reading b), against an allowed 0.0324–0.0396 Hz;
  - highest per-session maximum: 0.0331 Hz (reading a) and 0.0434 Hz (reading b), against an allowed 0.0513–0.0627 Hz.

  The criterion defines no partial outcome. The `proposed` entry is removed and `assumed: true` is kept.

**Proposals still standing:** none. There was only one. The round-2 disagreement on fig1-oscillatory-cells-calcium had no proposal, so round 3 did not review it and its outcome is unchanged.

**Other updates**
- The attempt record's notes for this claim now match the outcome.
- Round 3 is recorded under `verifications`: the verifier agreed, gave not reproduced, its reason is in its own words, and my response is that I applied it.
- In the MEC notebook, the claim's result cell and the summary table now say not reproduced.
- The proposal cell in the checks notebook now says round 3 agreed.
- The README totals are now 14 reproduced, 12 partially reproduced, 19 not reproduced, 1 blocked.

**Re-run:** `python tools/entry.py all entries/cogno-2023` did not finish:
- The check passed, and the MEC (52 min), MEC checks (38 min) and PaS/VIS (21 min) notebooks ran without errors. These runs were slower than last time.
- The command then hit the tool's 2-hour limit during the Neuropixels notebook.
- I ran the Neuropixels notebook alone in the same environment, and it finished without errors (14 min).
- `entry.py check` passes with 0 errors. Because the full run never completed, its clean-run stamp was not updated. The round-3 record says this.
- Only markdown changed, and the claim's output (mec cell 49) prints the same per-session maxima as before.

Nothing is committed.
