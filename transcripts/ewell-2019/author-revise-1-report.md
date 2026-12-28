I've finished the round-1 revision of `ewell-2019-01`. No outcome changed: 21 reproduced, 2 partially reproduced, 1 not reproduced and 14 blocked. The entry re-ran from a clean environment with 0 errors in 79 s, and the conclusions, README and record match the new numbers. Nothing is committed.

The verifier reported that it did not have the claims file, the protocol or the attempt record, which explains most of the disagreements.

**Disagreements, all kept and recorded with reasons**

The verifier would give all four of these "partially reproduced".

| Claim | Outcome kept | Why |
|---|---|---|
| Figure 1D | reproduced | The criterion accepts either of the paper's two tests, and the rank-sum test gives p = 0.037. |
| Figure 1 supplement 2B | reproduced | The criterion needs one session with no radiatum detection, and 10 of 12 have none. |
| Figure 1 supplement 2C and 2D | reproduced | The step and the lasting biphasic artifact are never detected. |
| Figure 3A, ripple-like events | not reproduced | The criterion allows only reproduced or not reproduced, and the paper's test finds a difference (p = 0.0006). |

**Corrected**
- **FFT check:** my first version left out the last step of the paper's detection method.
  - Radiatum detections fall from as much as 93% of events in a session to 3.1% at most.
  - The artifact outcome no longer rests on an assumed short trace, so I removed that assumption. A biphasic artifact of one sample per phase is still detected in long traces.
- **Figure 3A "bound":** it was wrong and is gone. Hypothetical speeds for the 54 missing events that match the paper's quartiles give p of 0.45 to 0.80, so the missing session could explain the difference from the paper.
- **ROC network:** the feature is now scaled on the training events only.

**Added**
- **Requested outputs:**
  - radiatum example traces and detections by spike size
  - artifact traces up to 10 minutes
  - the window and merging given in the Methods
  - the session 6 result with the copied period kept
  - the list of files in the zip, and the key lines of the deposited code and README
- **New finding, rated minor:** many radiatum traces in sessions 14 and 15 are clipped at 2000 and 3000 μV.

**Not done**
- The gap in H for Figure 6F (80.2 against 66.2) is still unexplained. The source data table needed to trace it is not in the paper's text.
- No test accounts for rat, which the summary now says.
- I added no question for a reader, because the verifier reported no misreading of the paper.
