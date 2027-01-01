I answered every point in the verifier's round-1 report and re-ran the entry from scratch. Both notebooks ran without errors (24 and 47 minutes) and the entry check gives 0 errors. Every number in that run matches the ones I wrote the conclusions from. Nothing is committed.

## Outcomes
The result is now **19 reproduced, 10 partially reproduced and 26 not reproduced**. The verifier's 55 outcomes all matched the ones on record, so there is no disagreement to record.

One outcome changed: `fig5-group-differences-other-conditions` goes from not reproduced to partially reproduced. With a boy I had dropped for movement back in the sample, one of its three conditions (small reward, no feedback) shows a group difference, p[FWE] = 0.023. This result is fragile: it goes back to not reproduced without that boy, and under two of the four extra registration seeds.

## What I corrected or added
- **Movement exclusion (problem 2):** I dropped it, because neither the paper nor the claims file states one. The main sample is now 20 and 20 boys, and the old sample is kept as a variant.
- **Main sample (problem 1):** I kept it. The notebook now says it departs from O1(b) and quotes the paper's passages that support it.
- **Assumptions and variants (problems 3 and 4):**
  - A table lists every assumption, including the 1-back block.
  - Each claim is now judged under every variant. 33 outcomes are marked as resting on an assumption.
  - The hit-rate three-way interaction is not reproduced in the main sample but is in the wide one.
- **Registration seed:** a second notebook runs all 40 boys under four more seeds.
  - 11 outcomes are now marked seed sensitive.
  - Under two of those seeds, two boys' brains each were visibly misplaced. Six of the 11 change only under those two seeds.
  - None looks misplaced under the main seed.
- **Smaller points (problems 5 to 11):**
  - The event timing check now covers all 180 scans, and every boy has a registration overlay.
  - The stand-in regions for Figure 5E are replaced.
  - The grown regions, outlier rule, reference image and mask coverage are now stated, and the reporting gaps are filled.
- **Questions to the authors:** I updated two of them in the findings.

## Not done
- **SPM8 comparison:** this needs Matlab.
- **The paper's own 34 boys and its figure-only p-values:** the files don't give them. No set of 17 boys with ADHD in the main sample fits Table 1 closely.
- **Slightly different imaging numbers from an earlier run on another machine:** I could not find the cause. Fixing the processor settings did not explain it.
- **Question for a reader:** none added, as the verifier found no misreading in the claims file.
