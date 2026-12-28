The round 2 revision of `ewell-2019-01` is finished. No outcome changed and none is proposed for change: the verifier agreed with all 38 (21 reproduced, 2 partially reproduced, 1 not reproduced, 14 blocked). The entry re-ran cleanly in 71 s with 0 errors, and the earlier results are the same.

**Added to the notebook**
- **Ripple-like speed (Figure 3A):** I compared rat 443 and the other three epileptic rats separately. Ripple-like events are slower than control ripples in rat 443 (189 of 239 events). In the other three rats they are faster (50 events, p = 1.8e-8). The sentence saying they belong to immobility is replaced.
- **Control ripple speed:** the lower quartile is 0.36 cm/s in the files, where the paper prints 0.6. This is new finding 16, rated minor. The missing session cannot explain it, because it is from an epileptic rat.
- **Simulated artifacts:** I ran the Methods' window and merging with the recording's own threshold. The one-sample artifact meets the cycle criteria in 72% of stretches, against 76% with the code's settings, so "the same shares" is corrected.
- **Smaller outputs:** the notebook now prints a comparison of every field of the copied period in session 6. It also prints how many coverage flags are set (10 control, 26 epileptic), the rat of session 13, and firing by bin around events.

**Corrected in the text**
- The summary no longer says all neuron counts match, and it names Figure 1D among the results the missing events affect.
- The notes for Figures 1 supplement 2B, 2A/2B and 6D are more complete, and the unsupported sentence about session paths is removed.
- Findings 1, 2 and 6 are reworded or extended. The verifier agreed that findings 1 and 2 are `critical`.

**Record and questions**
- Round 2 is recorded under `verifications`, with the review of both critical findings.
- `questions/ewell-2019.yaml` is new and holds the verifier's three points about the claims file. On the third, "12 sessions" in the header, the Figure 2B legend supports the claims file, so the question quotes both passages.

**Not done**
- The larger H in Figure 6F and the 3.3% of events whose inclusion flag differs from the stated rule remain unexplained.
- No test accounts for rat, which the summary states.
- Nothing was committed or pushed.
