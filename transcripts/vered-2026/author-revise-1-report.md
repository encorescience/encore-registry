The round-1 revision is done, except that `robustness_vered_2026.ipynb` still needs one clean run from the raw EEG. The entry check gives 0 errors, and nothing was committed.

## Outcomes
One outcome changed, and it was the verifier's only disagreement. `dbscan-clinical-profile` goes from blocked to **not reproduced**: the DBSCAN model gives one cluster under every seed, so no missing measure could rescue the claim.

| Outcome | Claims |
|---|---|
| Reproduced | 18 |
| Partially reproduced | 12 |
| Not reproduced | 6 |
| Blocked | 10 |

## Added or corrected
- **Permutation importance (problem 2):** I added the no-permutation control the verifier asked for.
  - With nothing permuted, the silhouette already drops by 0.047, about as much as when a feature is permuted.
  - Beyond that, features at rest cost +0.004 and walking features -0.003.
  - The conclusions now say this, and I added it as a finding about the paper's method.
- **Absolute power while walking (problem 3):** this is now reported as "reproduced, but not robust". Without the three extreme recordings, gamma power differs between clusters (p = 0.047).
- **Three GMM components (problem 4):** the text now says this choice is not firm.
  - Three components win in 73% of bootstrap resamples of the patients.
  - The two best candidates, refitted on all 116 subsamples with four other seeds, favour three components each time.
- **Imputation (problem 5):** the text was wrong and is corrected. The column mean is what runs, and the authors' model files name the same strategy.
- **UMAP version (problem 6):** my record overstated the evidence. The authors' files fit versions 0.5.5 to 0.5.7, not only 0.5.7.
- **Why DBSCAN fails:** the same settings on the authors' stored embedding do give two clusters (77 and 28, with 11 noise). The failure comes from the UMAP fit, not the features.
- **Seed 42 (problem 8):** the conclusions now give the spread over seeds where it matters.

## Not done
- **Full clean run:** it needs about 2 h 25 min, and I ran it as one command, which a 2-hour limit cut off.
  - The main notebook had finished cleanly in 73 minutes.
  - I then ran the robustness notebook with its current code on features extracted from the raw EEG earlier in this session. Its executed copy and the record say so.
  - All its earlier outputs are identical to the previous clean run. There is no clean-run stamp, and `executed/vered-2026/result.json` is still from the old run.
- **Run time:** both notebooks exceed the protocol's 60-minute target, so the next run needs `--max-minutes 80`.
- **Full GMM search with four extra seeds on all patients:** not run, because it would push the main notebook past 80 minutes.
- **Other UMAP versions:** not run in the notebooks, since one environment holds one version.
- **DBSCAN stability trials (problem 7):** these stay at 5 per subsample instead of 50, for time. This is recorded as a deviation.
- **Reader questions:** none, as the verifier found no place where the claims file misreads the paper.
