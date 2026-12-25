I've revised the attempt against the round-1 report and re-ran the entry with `python tools/entry.py all entries/nardo-2022`. It passed with 0 errors, and every conclusion matches the new numbers. Nothing is committed.

**Outcome changes**
- **fig9-max-frequency-swing-higher: reproduced → partially reproduced**, as the verifier proposed. 39–78% of maximum frequencies sit exactly on the 450 Hz top of the scale grid. On a wider grid (10–1000 Hz) they move to the new top, averaging 826 Hz, which is above the 450 Hz band-pass. So the "peak higher" condition measures the grid, not the signal. Only the "mean higher" condition is measured, and it holds in 28 of 48 combinations.
- **fig10-min-frequency-variable-in-stance: kept as reproduced**, with the verifier's disagreement recorded (it would give not reproduced). On the wider grid the minimum frequency is no longer pinned at the bottom edge, and the same single combination still passes. The criterion counts one passing reading as reproduced. The record says the evidence is weak: 1 of 48 combinations on each grid, the opposite in the other 47.
- **No other outcome changed.**

**What I fixed or added**
- **Double-threshold (DT) reference (problem 1):**
  - The noise level now comes from the band-passed signal, not the denoised one.
  - The first threshold and r0 are set from the signal-to-noise ratio, as the claims header describes Bonato's method.
  - The first round's DT setting is kept as a variant.
  - Active share is now 0.49 for GL and 0.67 for TA, against 0.75 and 0.83 before.
  - A new cell shows activation timing across the gait cycle for every subject: GL is more active in stance and TA in swing in 30 of 30.
  - The comparison claims still fail. CWT finds 44.6% fewer intervals than DT. The early-stance offsets are 369 ms against 68 ms.
- **Simulation (problems 3, 4, 10):**
  - I ran the verifier's amplitude reading of σ, where the signal is cut by a rectangular window in time.
  - Under it, precision is 92–97%, so the detection claim would be reproduced. But the error claims then fail: 0–1 of 6 comparisons hold, and time delays are biased by 10–20 ms.
  - I kept the Gaussian-envelope reading. The paper gives a "time support 2×α×σ", which only has units of time if σ does, and Figure 2 draws a "truncated Gaussian function". This is recorded as an assumption, and the question is added to the simulation finding for the paper's authors.
  - Also added: precision without the 30 ms merging rule (49–66%), a strict precision that counts one true positive per pair (78.5%), and a plot of one simulated pair under each reading.
  - The text now says which outcomes would drop under other random seeds.
- **Other outputs the verifier asked for:**
  - Share of each stride covered by intervals: CWT about 80%, DT about 29%.
  - Stride count with S28 included: 14,358, still below the paper's range.
  - Cycles per minute per record, which are normal, so the shortfall comes from short recordings.
  - Shares of frequencies sitting on the grid edges, and the fig9/fig10 rerun on the wider grid.
  - Notes that the paper's subject 28 recording is missing from the dataset and that S31 has no subject data.
  - A note on how "raw" SNR is defined.
- **Record and README:** the attempt record now has updated notes and measured values, two revised findings, and the round-1 `verifications` block. The README table is updated and the runtime is now 5 min.

**Things to know**
- physionet.org stopped answering from this runner partway through, even outside the sandbox. I switched reading to PhysioNet's public S3 bucket (`physionet-open`), which the registry's archive notes say physionet.org redirects to. Whole files are still checked against `SHA256SUMS.txt`. Revert this if physionet.org should stay the source.
- I left the CWT time shift (problem 9, under 3 ms) as it was.
- I added no question for a reader, because the verifier found no place where the claims file misreads the paper.
- There are untracked files at the repository root (`.bashrc`, `.idea`, `scripts` and others) that I did not create. I left them alone.
