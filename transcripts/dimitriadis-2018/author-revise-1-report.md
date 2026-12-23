The round 1 revision is done and no outcomes changed, but the clean run is incomplete: `acute_cmos.ipynb` failed. Google Drive's daily quota for the acute CMOS recordings ran out, partly because of my own runs, and tries from 01:32 to 02:09 UTC all failed.

- **Affected claims:** `noise-active-groups`, `noise-reference-type`, `noise-in-vivo-similar` and `fig1-spikes-three-regions`.
- **Where their numbers come from:** the same cells ran successfully at 23:08 UTC, before I moved them to their own notebook. The main values equal those the verifier reviewed. The record says this for each claim.
- **What is missing:** those four claims have no executed copy, there is no clean-run stamp, and the handover was not built. Before round 2, re-run `python tools/entry.py all entries/dimitriadis-2018` once the quota resets, then run `handover`.

The other two notebooks passed (49 and 9 minutes), their conclusions match the new numbers, and `entry.py check` gives 0 errors.

## Outcomes
The verifier agreed with all 27: 18 reproduced, 3 partially reproduced, 2 not reproduced and 4 blocked. No findings are rated critical, and there are no questions for a reader.

## Added or corrected
- **Three notebooks:** the entry is split into the ultra-dense survey, the chronic recordings and the acute recordings. The single notebook had taken 70 minutes, over the 60-minute limit.
- **Figure 7B:**
  - All ten candidate recordings are now sorted, not five, with a quality table for every good unit.
  - Many "good" cortical units have too many short intervals to be single neurons. The adjacent-electrodes claim also holds on a stricter set of units.
  - Cerebellum now has matching units, but random places match two or more panels in about a third of draws, so the evidence stays weak.
- **Spike spread:** the noise reading now covers all three animals, using each session's own noise. No reading satisfies both halves of the claim.
- **Noise claims:** the text now says they match only in the paper's scale. The deposit's own document states a gain of 1000, which puts the values outside tolerance. I also added RMS values, a channel-order check and a check of the electrode lists.
- **Wording:** PCA is described as matching in direction only, Figure 6B as weak and Figure 6C as fragile.
- **Other outputs:** archive listings behind the blocked claims, region coverage for the variant poke tests, and how 90 deposited pokes become 88.

## Not done
- **Kilosort 1 comparison:** it needs MATLAB and a GPU.
- **t-SNE re-run:** I did not run or time one, so the deposited embeddings are still taken as given.
- **The paper's 83 pokes for Animal 1:** nothing I found in the deposit or the code explains how they were chosen. It remains a question for the paper's authors.
