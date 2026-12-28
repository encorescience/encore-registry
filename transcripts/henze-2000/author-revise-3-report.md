**No outcome changed in round 3.** The verifier reviewed the only proposal and did not agree with it. After the edits, `python tools/entry.py all entries/henze-2000` gives 0 errors and the notebook passes in 518 s. Nothing is committed.

**Proposal that stands: `fig4bc-burst-attenuation`, partially reproduced to not reproduced**
- The outcome stays `partially_reproduced` with `assumed: true`. `proposed` is still in the record, with the verifier's view added to its reason.
- The verifier found the counts correct, but the proposal rests on a 100 ms step-length cut that neither the paper nor the claims file gives.
- That step length is a median over all depolarizing segments, not the steps that evoked the trains. One more cell passing the cut would restore the majority for the amplitude parts, and D8211 misses it by 2.65 ms.

**What I updated**
- **Attempt record:** round 3 is under `verifications`, with one result for the one claim reviewed. I also corrected this claim's notes, one of its deviations, the last sentence of the proposal and the question to the authors, as the verifier asked.
- **Notebook conclusion, summary and README:** they now say the proposal was reviewed and not accepted, and explain the limits of the step-length measure.
- **Notebook cell 58:** I added a short printout that restores each of the five cells removed by the 100 ms cut, one at a time:

| Cell restored | Amplitude parts hold | Full set holds |
|---|---|---|
| D8211 | 4 of 7 | 3 of 7 |
| D7211, D7212 or D8131 | 4 of 7 | 4 of 7 |
| D5611 | 3 of 7 | 3 of 7 |

The full-set majorities go beyond what the verifier reported. They are another sign of how much the result depends on the cut, and the text now says so.

**Left for a new attempt:** the verifier described a sounder test. It would measure only the steps that evoke trains reaching a 5th action potential, with fragments joined and a range around 350 ms fixed in advance. I did not run it.
