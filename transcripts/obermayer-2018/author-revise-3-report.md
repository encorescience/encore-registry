I've applied the round-3 result. The verifier agreed with the only proposal, so the outcome has changed and no proposals remain.

**Outcome changed**
- `fig8-human-putative-mc` went from partially_reproduced to not_reproduced, and I removed its `proposed` block. The verifier reads the criterion's partial clause as needing one cell with all four features: sag, rebound spike, accommodation and a facilitating input. No cell meets that under any threshold setting.

**Outcomes unchanged**
- The other 23 claims stay as they were. Round 3 did not review them.

**Text updated to match**
- **Record:** the claim's notes and the deviation about how the partial clause is read now give not_reproduced. They still say that counting the features across different cells would give partially_reproduced.
- **Notebook and README:** the notebook's result cell and summary row, and the entry README's outcome row and paragraph, now say not reproduced.
- **Baseline figure (the verifier's point 5):** where the text compared 0.82 APs per sweep with a baseline of 0.11 from other sweeps, it now uses 0.31 per 645 ms in the 0 to 190 ms baseline of the same sweeps, as cell 34 prints. This doesn't affect the outcome.
- **Round 3 entry:** recorded under `verifications` with one result for this claim: agreed, not_reproduced, the verifier's reasons and my response.

`python tools/entry.py all entries/obermayer-2018` passed with 0 errors; the notebook ran in 106 s, and the cell 34 numbers didn't change. Nothing is committed.

There are untracked dotfiles and folders in the repo root (`.bashrc`, `.idea`, `scripts` and others) that I didn't create, and I left them alone.
