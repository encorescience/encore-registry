I've worked through every point in the round-1 report. Four outcomes changed, one of them against the verifier's view. The entry passes its checks and ran cleanly with `entry.py all`, and I compared the conclusions with the new outputs. Nothing is committed.

The 33 claims now stand at 6 reproduced, 8 partially reproduced, 7 not reproduced and 12 blocked.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `jackknife-excitation-index` | blocked | not reproduced | V2 alone decides it: the mean is 0.41, 0.41 or 0.35, against 0.186 to 0.314 allowed. It is also outside for every draw of the reserved tenths, for the whole image and at peak latency. |
| `fig4-subclusters` | reproduced | partially reproduced | I now reshuffle the complete sample, as the Methods describe. Only B divides (A has p = 0.309). |
| `fig7-suppression-by-subcluster` | reproduced | partially reproduced | B1 and B2 are tied (0.419 and 0.427, p = 0.92), so B2 is not shown to be strongest. |
| `cluster-a-single-channel` | partially reproduced | not reproduced | The verifier gave "partially", but also objected that I took the more favourable reading. With the first reading it fails under every draw. |

## What I added
- **Readings:** each reading of a cluster or excitation index criterion is now judged separately, for all five draws.
- **Cluster test:** it also calls 38 of 40 simulated single groups "two clusters", so it does not show separate groups.
- **A against B:** the difference in suppression is largely built in. Without the suppressive classes in the clustering, it disappears (p = 0.48).
- **Bimodality:** simulated single groups with the same 12 ties at E = 1 are always rejected too, so this is not evidence for two groups.
- **Other requested outputs:**
  - the excitation index at peak latency
  - chance levels for pooling and diversity
  - a table of all 96 neurons
  - a V2-only version of Figure 9
  - a check for repeated training movies, which found the same three neurons

## What I corrected
- The faulty orientation and scale counts for Figure 5b are fixed.
- Several numbers in the attempt record were left over from an earlier run. They now match the executed notebook.

## Not done
- **Alternative models:** still fitted on one draw only, because the notebook is close to its time limit.
- **Explainable variance formula:** David and Gallant (2005) is still not available, so how far explained variance falls short remains uncertain.
- **Questions for a reader:** none, as the verifier found no misreading that changes an outcome.

**Running time:** the notebook took 58 minutes here, just under the 60-minute limit. The README and `entry.yaml` say about 50. I left that, because editing either would mean another full run.
