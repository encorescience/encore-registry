No outcome changed and none is proposed. The record still has 6 reproduced and 21 blocked. The verifier's main point was that the curve claims had never been run with the filters applied forwards only, and it estimated this would push the HbO delay outside the tolerance. It was right: with forwards-only filters the HbO delay is 1.267 s, against a 1.25 s limit. The entry passed its final check and full run, and every number cited in the text matches the fresh outputs.

**New analysis.** `nvc.py` now runs the whole brain a second time with the same 4th-order filters applied forwards only, detects events on those signals, and works out the curves and Figure 8 counts from them. Each curve claim's cell prints its values under this run. Results:
- **fig2b-hbo-delay-1s:** the HbO delay rises from 1.000 s to 1.267 s in both mice. The unfiltered curves locked to the same events give 1.000 s, so the extra 0.27 s comes from the filters' own delay.
- **fig2a-gcamp-dip-and-undershoot:** the M32 dip becomes -0.0026, which is not below the reference of -0.0028. The unfiltered GCaMP locked to the same events still shows the dip.
- **fig10-unfiltered-similar:** filtered and unfiltered curves no longer agree (HbO correlation 0.710 in M32), so the claim would fail.
- **fig4b-hbo-detected-curves:** all three conditions still hold in M32, the Sham mouse the criterion uses. The HbO and timing conditions fail in M34.
- **fig2-nvc-present-rest and fig2-back-to-baseline-5s:** both still hold.
- **Figure 8, whole brain:** "preceded" is 46.4% and "followed" 14.7%, so three of the six values fall within tolerance. The chance levels are 3.50% for "followed" and 13.99% for "preceded" (paper 5.1% and 25.8%). The GCaMP:HbO ratio readings are 3.62 to 4.68, still short of about 10.

**Why the outcomes stand.** I kept filtering forwards and backwards as the main analysis. The paper says unfiltered data give "very similar results" (Appendix, Figure 10), and that holds with this filtering (correlations of 0.998 or more) but not with forwards-only filters. The record now marks fig2b, fig2a and fig10 as resting on this choice. It also says plainly that fig10 and the choice are not independent, because the paper's statement tested in fig10 is the main evidence for the choice. The three Figure 8 claims stay blocked as methods underspecified: neither way of applying the filters reproduces Figure 8, and the main procedure's chance level for "followed" (9.91%) is about twice the paper's 5.1%.

**Text corrected:**
- The fig8ef "preceded" value of 23.23% is now described as just inside the lower limit of 23.22, not just outside.
- Every claim that forwards-only filtering "moves the values towards the paper's" now says which values move towards it and which move away. It is described as one candidate cause, not the explanation.
- "The same" values at full resolution and on the grid is now "similar".
- The Summary's "change little" now gives the actual shifts: the ratio is 1.89 with equal pathlengths and 2.11 without the correction, against 2.57.
- The README now says the paper describes 34 mice, of which 32 were analysed.
- The movement-mask finding (finding 4) now mentions the final runs of 7 and 10 frames.
- Finding 6 now includes the forwards-only delay and chance levels.
- The README and `entry.yaml` now give a runtime of about 22 minutes.

**Recorded:**
- **Round 2:** the verifier's reason and my response for all 27 claims, under `verifications`.
- **Round 1:** the fig8cd reason now includes problems 4 and 5 in the verifier's round-1 words. The verifier had noted they were missing.
- **No critical findings:** none of the six findings is rated critical, so the round has no `findings` entries. The verifier agreed that finding 2 (red camera offset) is `major`.

**Question for a reader.** I added the verifier's point about fig4b to `questions/bakker-2025.yaml`. The timing test checks HbO at the GCaMP peak, so it would also pass if HbO started rising only after GCaMP had already left zero, which is not what the paper's sentence says. The claim itself is unchanged.

**Not done.** I did not open a third verification round, since no change of outcome is proposed.
