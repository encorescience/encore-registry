I've worked through all six points in the round-1 report and re-run the entry with `python tools/entry.py all entries/gou-2024`. It passes: 0 errors, and the notebook runs in about 3 minutes. Every conclusion, the summary, the README and the attempt record now match the new numbers. Nothing was committed.

**Outcomes**
- **figs3-lnl-model**: still reproduced, but it now rests on an assumption (`assumed: true`) and is no longer marked seed sensitive. The noise check the verifier asked for changed the picture:
  - With time in seconds, the 1/30 light response does not dip below baseline after its peak. In a 1/30 run of 360,000 frames the dip is -1.2% to 1.3% of the peak, within 1.6 standard errors, so the first version's pass under that reading came from noise.
  - With time in milliseconds, the dip is 10.5% to 16.5% of the peak (7 to 11 standard errors).
  - With discrete 30 Hz filters it is marginal: above 2 standard errors in 2 of 5 seeds.
  - The impulse test now asks the dip to be more than 2 standard errors below zero. Because the readings now give different outcomes, I adopted milliseconds, the only unit the Methods give for tau, as the assumption. Under it, all five seeds pass every part.
  - The notebook shows every reading. With time in seconds the claim would be partially reproduced (three of its four parts hold).
- **figs1e-ln-model-no-change**: still reproduced, resting on a long model stimulus.
- **fig1b-natural-sparsity-varies**: still blocked, with `blocked_by: other`. The verifier would give `data_missing`. I kept `other` because the database is public and the claim's data are elsewhere, and the protocol does not allow `data_missing` for such a claim. The disagreement is recorded.
- The other 39 claims are unchanged (blocked, data missing). The verifier agreed with them.

**Added or corrected**
- **Shape index (problem 1)**: the first lobe is now the first lobe that reaches 20% of the filter's peak. The old 5% rule is shown alongside, and the first version's shape index and contrast failures at 3600 frames disappear under the new rule.
- **Image database access (problem 2)**: a new cell reads the database's public DataCite record (doi:10.4119/unibi/2689637, ODC-By licence, 9 RAR archives) and requests the landing page and download address. In the notebook's run both returned HTTP 403. Earlier in this session they returned a bot-check page, which I did not try to get around.
- **Narrow passes (problem 3)**: added the per-seed noise table and the 360,000-frame 1/30 run.
- **Why the long LN stimulus (problem 4)**: a new cell fits the odd and even parts of the LN response separately. The odd-part filters are identical at every fill fraction (distance at most 5.4e-11), and the even part's contribution shrinks as 1/√N, so the spread between filters is sampling error.
- **Claims file remark (problem 5)**: the claims file says the paper's text garbles the f1 and f2 formulas, but they are legible. I added this as a question in the new `questions/gou-2024.yaml`. It cannot change an outcome, and the claim is unchanged.
- The `methods_unavailable` finding now says that the time unit decides whether the light response dips after its peak.
- Round 1 is recorded under `verifications`, with a reason and a response for each of the 42 claims. No finding is rated `critical`, so there is no findings review.

**Not done**
- The claim's statement says the LNL model gets the ordering of filter peak sizes wrong. I did not compare that ordering with the data. The model's peaks are printed, but the data's ordering is shown only in Figure 1G, which is not in the paper text under `paper/`, and the criterion does not test it.
- Problem 6 needed no change.
