No outcome changed and nothing is proposed. The re-run gives the same four outcomes the verifier agreed with: hmt-localizer-bilateral reproduced, physical-clusters partially reproduced, fig2b-physical-similar-pattern reproduced, and tables2-physical-modulation partially reproduced. The other 19 claims stay blocked.

**Why the results moved between executions (point A).** S3's registration was the cause. The registration's correlation score changes in its last digits depending on which CPU instructions numpy and OpenBLAS use. S3's session-1 runs fit about equally well at several nearby alignments, so those tiny differences sent the search to a different one on different machines (r = 0.574 or 0.587). Setting one thread could not fix this.
- **Fix in `mq.register_rigid`:** the score is now rounded to 1e-9, and the search is restarted from its own result until it stops improving.
- **New check in cell 12:** it registers S3's second session-1 run with and without AVX-512 instructions. Unrounded, the two give r = 0.58741 and 0.58823. Rounded, both give 0.58680.
- **Repeat test:** I ran the revised entry twice with `python tools/entry.py all entries/schneider-2019`, and every output except timings and peak memory was identical. Both runs were on this one machine. The two instruction sets were compared here by switching AVX-512 off, not on a second machine.

**Numbers brought into line with the new outputs.** I rewrote cells 18, 21, 24 and 27, the Summary, and the notes and `measured` values of all four tested claims from this execution. Some numbers changed:
- fig2b now passes in all five subjects in 107 of 192 readings, against 82 in the round-2 execution.
- Signs all match in 283 of 384 readings for tables2.
- With the session-2 runs only, up to 7 tables2 values are within tolerance (was 6), and up to two physical-clusters thresholds (was one).

The "141 files" in the README, cell 0 and `mq.py` is corrected to what cell 3 prints: 98 shared files, plus two JSON files only on EBRAINS. Finding 6 is corrected: S9's threshold is within tolerance only with the largest-cluster ROI, not only at 25 mm.

**Points B to D.**
- **B (fig2b depends on S3):** the notes and cell 24 now say plainly that the outcome rests on S3. Its clusters hold 0 to 12 voxels per fold against 43 to 793 in the others, and 3 of its 5 folds are empty under the first reading. They also say that in the round-2 execution S3 failed that reading (HH −0.14%). I still cite the first reading as passing, because it passes in this execution, which now repeats. I did not stop citing it as the verifier asked, and the record says why.
- **C (AR(2) reading):** the text now says only the OLS reading has four subjects within tolerance and every cluster non-empty; under AR(2), S3 has an empty cluster.
- **D (ITS position):** still unchecked, as already disclosed.

**Recorded.** Round 2 is under `verifications`: 23 claims, all agreed, with the verifier's reasons and my responses. There is no `findings` list for the round, because no finding is rated critical and the verifier saw no reason for one. I kept the round-1 responses as written, and the round-2 `reviewed` text says their numbers came from the earlier execution.

**Not done.** The ITS position is still not checked against the anatomy. No claims-file misreadings were reported this round, so `questions/schneider-2019.yaml` is unchanged. I bumped `runtime_minutes` to 40 because the new check adds a few minutes. Nothing is committed.
