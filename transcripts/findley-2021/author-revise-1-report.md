I've addressed every point in the round-1 report and re-run the entry: the checks show 0 errors and the notebook passes in 411 s. I compared each number quoted in the conclusions and the record against the new outputs. Nothing is committed.

**Outcome changes** (round 1, so changes were still allowed):
- **fig2b-exceed-80-within-four**: from partially reproduced to blocked (`data_missing`), as the verifier said. The expected value is a count over the paper's 26 mice, and 6 of them can't be counted here. Here 16 of 22 mice exceed 80%, the same 73% as the paper's 19 of 26.
- **fig2c-omission-slower-tortuous, fig2d-duration-tortuosity-80-60, fig2d-100-0-longer**: from blocked to partially reproduced. Trial duration holds and tortuosity isn't tested.
- **fig3a-sniff-time-course**: from blocked to partially reproduced. The time course holds and the sniff-rate map isn't tested.
- **fig3-sampling-omission-changes**: from blocked to partially reproduced. I tested the sniffing half, as the verifier found possible:
  - On 0:0 trials the sniff rate and the fraction of sniffs above 8 Hz are both higher than on 80:20 trials (p = 4.4e-15 and 5.6e-26), in all 5 mice.
  - Neither measure differs across the three gradient conditions (4 mice, p 0.39 to 0.77). With 4 mice the test can't go below p = 0.021, so this absence is weak evidence.
  - Head turns and the naris-occlusion conditions are not tested.
- fig3a and fig3-sampling are now marked as resting on the assumed sniff-detection prominence, like fig3bc.

**Fixes and added outputs:**
- **Omission test (problem 2):** the notebook now computes what the code's contamination rule does when mice are at chance. It would drop 47.0 of 201 sessions (61 are dropped) and leave 45.11% correct, so the code variant's p = 0.9997 comes from the exclusion. The outcome stays not reproduced; finding 11 says this.
- **Post-session tail (problem 3):** the helper no longer counts the time after the last trial as inter-trial interval. fig3bc still holds in every mouse under every reading (largest p 3.8e-10).
- **Signal assignment (problem 4):** the notebook states that assigning copied sniff signals uses the same direction fig3bc tests. It also prints that no kept signal leans the other way (smallest z 2.12).
- **Mouse count for Figure 2D (problem 5):** added a per-mouse table of sessions kept and dropped, with the reason. 18 mice have a kept session against the paper's 15, and the files can't show which ones the paper left out. This is a new finding (14) about the paper; findings 1 to 13 keep their order.
- **Mouse 2054's interleaved session 3 (problem 6):** this session is now kept in the Figure 2 analyses. Figure 2D now gives 75.89 / 70.46 / 54.78%, every pair p < 0.02, still reproduced.
- **Duration, 80:20 against 60:40 (problem 7):** added a paired test. It finds a difference (p = 0.018), so the result calls the absence weak evidence.
- **Problem 8:** the "first held session" variant is now described as not using first sessions.
- **Trial duration (what the verifier couldn't check):** I added the gap from each trial's stop to the next start. It is never under 3 s and is longer after incorrect trials in nearly every experiment type, which fits the paper's longer interval after an error. Whether `stop_time` is the reward poke still can't be told.
- **Mineral-oil folder:** the sessions hold all four conditions in about equal shares, and the mice are near 50% at every one, so they are not the 80:20 vanillin sessions. fig2s2a stays blocked.
- **fig3a printout:** the rate around initiation is now printed. After initiation it slows to 7.32 Hz at 0.14 s, then bursts to 9.83 Hz.
- I updated the README, the notebook header and summary, and added the round-1 `verifications` block with the verifier's reasons and my response for every claim.

**Not done:** I added nothing to `questions/findley-2021.yaml`, because the verifier reported no place where the claims file misreads the paper. There are no critical-finding reviews to record yet, since those come in round 2.
