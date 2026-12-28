I answered every point in the round-1 report and changed one outcome: fig4c (distance largest in maintenance) goes from partially reproduced to reproduced, marked as resting on an assumption and as seed sensitive. The final `python tools/entry.py all entries/boran-2022` run passed in 52 minutes with 0 check errors. Its numbers match the conclusions, the summary, the README and `attempts/boran-2022-02.yaml`. Nothing was committed.

**Outcome change: fig4c-distance-largest-in-maintenance**
- The verifier said each way of handling the trial edges biased the result (problem 5). So I now also measure speed and distance only at time points at least 3 kernel SD from the trial edges, where the edge handling cannot matter.
- On those points, with neurons subsampled and the 200 ms kernel, maintenance is the largest period under both edge treatments (5.39 against fixation 5.26, p = 0.003; truncated 5.40 against 5.32). It also exceeds encoding, p = 0.001.
- It is fragile:
  - Maintenance is the largest in only 47% of runs.
  - With the claim's seed plus 3000, fixation is larger.
  - With trials subsampled, fixation is larger.
- The record says all of this.

**Outcomes kept, with what changed behind them**
- **fig4b (speed lowest in maintenance), still reproduced:** maintenance is slowest in every combination (p = 0.001). Encoding is highest on the edge-free points only with the 167 ms kernel, which I now also run (22.8 against 21.0, p = 0.031). So the result no longer depends on my edge correction alone.
- **Region assignment (problem 2):** I added a per-session table of shafts, their atlas labels and coordinates, and unit counts.
  - The verifier's mixed reading (participant 8's amygdala-named units counted as hippocampus) does give 439 / 217 / 151, all within tolerance.
  - I did not adopt it. Participants 1 and 3 have the same pattern (3 and 46 units), and nothing in the paper or files singles out participant 8.
  - A version of that rule applied to all participants gives 493 / 168 / 146, with entorhinal outside tolerance.
  - In fig2c that all-participant rule puts all three counts within tolerance. It fails neurons-recorded, whose region reading the per-region claims must use, so fig2c stays partial.
- **Trial alignment (problem 3):**
  - Units are modulated from 360 ms after the memory array, at 10 ms resolution.
  - No circular shift of the set-size labels (1 to 173 trials) makes set size visible.
  - This rules out a whole-session shift of the labels, but not some other reordering. The "no set-size signal" finding now says so.
- **Decoding (problems 6 and 7):**
  - I corrected the description of the "own" trial-count variant.
  - The paper's reading (all correct trials per session, unbalanced, 20 folds) gives 44.6 to 57.9%, with no session significant.
  - A properly matched null (medians over runs) gives p = 0.94 for workload.
  - The performance decoder's null has a 95th percentile of 57.8%, so the "not decoded" result is weak evidence. The notes say so.
- **Response-time slope:** I added the slope on the set-size step as a variant (118.1 ms with medians) and per-session percentiles of the response timestamps.

**Questions for a reader:** `questions/boran-2022.yaml` asks two:
- whether "118 ms/item" is a slope per set-size step (problem 1);
- whether the claims file's SNR reading (a) is the paper's "noise" (problem 4).

These two claims stay as tested, partially reproduced and not reproduced.

The record now has a round-1 `verifications` block: the verifier agreed with all 17 outcomes, and each entry has its reason and my response. I also updated the dPCA notes: in this fit dPCs 2 to 4 are time components (problem 8).

**Not done**
- I did not compare with the original files on G-Node GIN. GIN is not an archive the registry reads, and the claims file does not name those files as an input.
- I did not repeat the 167 ms kernel runs over the other seeds; they use 200 runs each. The 200 ms edge-free reading was checked over all five seeds.
