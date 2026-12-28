The revision after verification round 1 is done. **No outcome changed:** 29 claims are reproduced, 2 partially reproduced, 1 not reproduced and none blocked. The verifier agreed with all 32 outcomes and found no misreading in the claims file, so I added no question for a reader. The final `entry.py all` run passed with 0 errors (notebook 342 s), and the revised conclusions match its numbers.

**Added or corrected, by the verifier's point numbers**
- **Spatial randomness (B1, B9):**
  - The conclusion now gives the count under all four readings; none reaches the 22 stacks needed.
  - I added a per-stack table of misfits and the descriptor's own sentences. Random patterns would reach 22 stacks with probability 0.39, and 16 or fewer with probability 0.008.
- **SS size by shape (B2):** the Kruskal-Wallis results are now in the conclusion.
- **Untagged synapses counted on spine heads (B3):** the text now says that matching Table 5 is not independent support for this assumption.
- **ANOVA unit (B4):** the layer III "no difference" result is more fragile than I had written.
  - It rests on one large neck synapse in case AB3. Without it, P = 0.001 for area and 0.004 for perimeter.
  - No single unit gives all the P values the paper prints.
- **"Dos cabezas" notes (B5):** I now count these notes and state how they are read: one spine with two heads, with a synapse on each. Counting the two heads as one gives the same outcome.
- **Test choice (B7):** a new table shows which test the Methods' rule would pick. A t-test would find fragmented AS larger in layer III (P = 0.043 for area, 0.046 for perimeter). The outcome stays because the criterion names Mann-Whitney. I added a finding asking the paper's authors which tests they used.
- **Misnamed tables (B8):** the "by chance" statement is replaced by a count of matches with every other stack.

The round is recorded under `verifications` in the attempt record, and the README now names the three fragile outcomes.

**Not done, and why**
- **spatstat is not in the notebook,** because the locked environment has no R. I compared it outside the entry:
  - G and K agree closely.
  - spatstat's F is a voxel approximation that runs below its own theoretical curve.
  - Its full envelope test on the counting-frame points gives the same outcome. The record says this without using its numbers.
- **The paper's exact volumes (B6)** cannot be recomputed, because the artifact correction for each stack is not deposited.

Nothing is committed or pushed.
