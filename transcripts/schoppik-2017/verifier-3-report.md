# Verifier report, round 3: Schoppik et al. 2017

The claims file has 32 claims. The attempt record gives 23 reproduced, 1 not reproduced and 8 blocked. One outcome carries a `proposed` change, and I reviewed only that one.

| Claim | Proposed outcome | Agree? | My outcome if different | Reason |
|---|---|---|---|---|
| text-ascending-only | blocked (`metadata_insufficient`) | **Agree** | – | The 27 and 0 count what was traced (cells 27, 28). The raw stacks show untraced caudal fibres at several crossings (cells 29, 30). The images do not settle whose fibres they are, and no file names the two bifurcated neurons. The data can neither confirm nor contradict 25 and 2. |

## Checks behind the agreement

**Numbers derive from the data**
- **Traces (cell 27):** the largest caudal run is 37 µm and the smallest rostral run is 100 µm. No cell passes the 50 µm limit. No table description mentions a descending or bifurcated axon.
- **`.traces` files (cell 28):** the paths of all 33 tracings lie on the `processed.mat` traces, so they hold no extra branch.
- **Raw stacks (cell 29):** 25 of the 27 cells have one. At 8 µm depth, four stacks reach 2 noise units: cells 4 (3.1), 15 (3.6), 16 (2.7), and 18 and 19 at 5 dpf (2.3). Cells 8 and 17 pass only at 10 µm. These match the table in cell 32 and the record.

**What I see in the pictures**
- **Cell 15, 4 dpf (cells 29, 30):** an untraced fibre meets the axon at the elbow and runs caudally for about 45 µm. It then turns to the side. A short stub remains at 8 dpf.
- **Cells 4 and 16 (cell 30):** a caudal fibre continues from the elbow, and other processes join it. Its owner is unclear, as stated.
- **Cells 18 and 19, 8 dpf (cell 30):** a bright fibre runs caudally from a spot just above the crossing. Its owner is unclear, as stated.
- **Cell 26 (cell 31):** the process I raised in round 2 passes 34 µm away in depth, with dark slices between (0.21 of its brightness). It leads to another soma. My candidate is ruled out.

**Was the choice made to reach the result?**
- I see no sign of it. The stacks were examined because round 2 asked for it.
- The change moves the outcome from "against the paper" to "no verdict", not to a success.
- The depth, distance and noise limits are the author's own, and the record says so. The block does not depend on their exact values, because the unclear fibres are visible in the pictures.

**Is the criterion applied as written?**
- Yes. The claim has no separate criterion text, only 25 and 2 with zero tolerance.
- On the traces alone the literal result is not reproduced. That would be a verdict on the tracing and not on the neurons.
- Partially reproduced would not fit either, since neither count can be established.
- The claims file quotes the paper correctly. I found no misreading for this claim.

**Is the blocking reason right?**
- Yes. The main gap is that nothing identifies the two neurons. The missing stacks of cells 24 and 25 are a secondary `data_missing` reason, already recorded as a separate finding.

## Corrections to the wording

None of these changes the outcome.

1. **The branch of cell 15 is stated too firmly.**
   - Cell 32 says "At least one of the 27 neurons has a caudal branch that the tracing left out". The README, the record's reason and the finding say much the same.
   - The fibre turns to the side and leaves the stack. It could therefore be a second neuron's axon arriving at the midline and joining this one, the same doubt cell 32 raises for cells 4 and 16.
   - It lies mostly 6 to 14 µm above the elbow, and at 6 µm depth its joined level is 1.7, below the author's limit of 2.
   - The stub at 8 dpf favours a real branch but does not prove it. "A probable branch" would be accurate. The block holds either way.

2. **"Nothing joined" has a narrow meaning.**
   - The measure looks only at the elbow, within 6 to 10 µm of its depth, and 30 µm caudally. A branch leaving elsewhere would be missed.
   - Unlike the trace measure in cell 27, it was not tested on a known or added branch.
   - The statement that most neurons only ascend should carry this limit.

3. **The files of cells 24 and 25 are not shown.**
   - Cell 29 lists `c099.tif` and `c101.tif` in their folders, and the README says such folders hold the raw stacks.
   - The record's finding calls these files masks of the tracing, but no notebook output shows their shape or content. One printed line would settle it.
   - If they were raw stacks, two more cells could be examined. The two bifurcated neurons would still be unidentified.

4. **A relevant sentence of the paper is not discussed in cell 32.**
   - The Methods say neurons were included only if the axon "could be traced unambiguously throughout its entirety". An omitted branch conflicts with that.
   - It belongs beside the question to the authors about whether descending branches were traced.

## Conclusion

I agree with changing text-ascending-only from not reproduced to blocked (`metadata_insufficient`). With that change, the record would stand at 23 reproduced, 0 not reproduced and 9 blocked.
