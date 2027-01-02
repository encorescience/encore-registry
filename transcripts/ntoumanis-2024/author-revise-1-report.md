The round-1 revision of `ntoumanis-2024-01` is finished, and four outcomes changed. The full clean run passed in 44.5 minutes, `entry.py check` gives 0 errors, and nothing is committed.

## An error of mine behind problem 1
The verifier noted that my AROMA step flagged 43 noise components per scan, against 159 in the paper's run. The cause was my slice-timing filter. It damped fast signals, which are what AROMA mostly uses to recognise noise.

With Fourier interpolation, the method fMRIPrep uses, the mean is 164, and 49 of 50 participants are within 15 of the paper's count. I chose the fix because of this count, before retesting any claim, and then reran every imaging claim.

## Outcomes
There are now 17 reproduced, 2 partially reproduced, 9 not reproduced and 6 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2-higher-order-isc` | partial | not reproduced | neither ACC region is significant (P = 0.29 and 0.14) |
| `figs1-isc-negative-correlation` | partial | not reproduced | precuneus P = 0.081; it is significant in three variants |
| `figs1-acc-rol-not-significant` | reproduced | not reproduced | ACC P = 0.009, and below 0.05 in every window and variant |
| `spatial-isc-no-group-difference` | not reproduced | reproduced | precuneus corrected P = 0.143 |

The verifier agreed with all the earlier outcomes, so round 2 needs to review these four.

## Added or corrected
- **Call window (problem 2):** it now starts one TR earlier, as the paper's code has it. The auditory response supports this, placing the start of the call 2.5 s before the stored onset. No outcome depends on that TR any more.
- **tSNR (problem 3):** it now uses an EPI brain mask like fMRIPrep's. The value is 124.4 against the paper's 95.39, so it is no longer a near miss.
- **Spatial ISC (problems 4, 8 and 9):** I added the other denoising variants and the deterministic model, and the K2 permutation test now recomputes the group averages.
- **Figure S2 (problem 5):** the claim still counts as reproduced, but permuted group labels meet the criterion 89% of the time. The conclusion now says this is what chance gives.
- **Preprocessing (problems 6 and 7):** the notebook now states that it replaces fMRIPrep and shows noise counts by rule, ICA convergence and a registration overlay.
- **Claims file (problem 10):** its misreading of `crop.py` is now a question for a reader in `questions/ntoumanis-2024.yaml`.
- **Stability:** two runs of the first version on different runners gave slightly different results, so I fixed the processor settings. Two runs here matched exactly, but I could not test another type of processor.

## Not done
- **Spatial ISC with 204 volumes:** not run, because the second half of the call is too short for 100 features.
- **Narrative start:** the response fit supports the earlier start but does not prove it, so it stays a question for the paper's authors.
- **Choice of main denoising:** nothing can show that it was fixed before any results were seen, so I removed that statement.
