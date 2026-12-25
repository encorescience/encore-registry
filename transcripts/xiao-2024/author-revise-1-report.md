I've revised the round-1 attempt and re-run the whole entry with `python tools/entry.py all entries/xiao-2024`. It passes in 34 minutes with 0 check errors, and I ran it twice with identical outputs. Every conclusion, the summary, the README and the record now match the new numbers. Nothing is committed.

**Outcome changes**
- **fig1g-fr-follows-presentation**: changed from partially_reproduced to not_reproduced, as the verifier gave it. The criterion covers every area and has no partial case, and it holds in only 2 of 6 areas. In V1 the rate neither rises nor returns to baseline: the paired difference is 0.018 with a CI that includes zero, and the rate after offset is above the presentation rate. I recorded this round with `agrees: false` for this claim.
- **fig4c-no-integration**: was blocked for time, now tested and not_reproduced. Return > same-image > distant holds in all 30 windows only in V4 and CIT, and in 23 to 29 of 30 windows elsewhere. The confidence intervals are separate in every window in no area. PIT has too few units (13 against a minimum of 25) to be judged. The result is the same under all five seeds.
- All other outcomes are unchanged, with updated numbers. The tally is 9 reproduced, 2 partially reproduced, 3 not reproduced and 15 blocked.

**Added or corrected, by verifier point**
- **Permutations (point 1)**: the fig3c return against same-image test now uses 10,000 permutations. 65.7% are significant, still within tolerance. The selection test (r > 0) stays at 1,000 permutations; the reason is under "Not done" below.
- **ED 2b,c (point 2)**: the paper's code (script_2d with `ifix_sel 1`, plus script_0a's numbering) keeps every fixation after the zeroth, which is what the notebook already did; this is now a cited deviation. The notebook now shows pair counts per unit, r with a minimum of 50, 200 or 1,000 zeroth pairs, and the first-nonzeroth-only reading. None of these puts both r values within tolerance, so it stays partially reproduced.
- **Code's time-course reading (point 4)**: the 10-ms reading is now run for fig3h and ed2a. Both still hold, and under it ed2a also holds in every area separately.
- **Raster start time (point 5)**: it is 0 s in all 679 sessions. Its `rate` attribute is 0.001 where NWB expects Hz (1,000 here). This is a new minor finding (number 6, cell `finding-raster-rate`).
- **Presentation positions (point 6)**: they run from -11 to 11 and are consistent with dva. Finding 4 now gives these numbers.
- **Saccade size (point 7)**: without fixations far off the screen it is 5.33 ± 0.96 dva (within 50 dva of centre) and 5.27 ± 1.00 (within 30 dva), both within tolerance.
- **50% unit rule (point 8)**: how I read "more than 50% different" is now stated in the helper and as a deviation. Both readings give the same outcomes.
- **fig1g extras (point 9)**: the notebook now prints per-monkey values, the paired-difference CIs and the offset-to-next-onset intervals, and the plot now drops rare monkeys as the code does.
- **Sessions matched by time order (point 10)**: on those days the sessions share tracker lag and regions, but their per-unit latencies differ, so a wrong order would affect only those 19 sessions.
- **Other requested outputs**: unit counts per monkey in CIT and AIT, and the fig3b selection without the 11 sessions whose clock was not established (41.6% selective).
- The record has a round-1 `verifications` block with all 29 claims.

**Not done**
- **Selection test at 10,000 permutations**: with 10,000 for both tests the main pass was estimated at about an hour, too close to the 60-minute limit. The largest P the selection rejects (0.012) is above the 1,000-permutation floor (0.001), which the notebook now prints.
- **Still blocked for time**: the face-neuron claims, fig5ab, fig5c and fig5hi. I agree with the verifier that the data allow them; the time went to the requested outputs and to fig4c.
- **Latency re-estimation**: reading (a) of the latency method is still not run.
- **Questions file**: I added no `questions/xiao-2024.yaml`, because the verifier reported no place where the claims file misreads the paper.
- **No critical findings**: none is rated critical, so this round has no `findings` review.

Two things to know:
- The first full run timed out at 60 minutes. I made the analysis faster and split the permutation counts before the run that passed.
- `tools/runner/chain.sh` was already modified before this run and I left it as it was.
