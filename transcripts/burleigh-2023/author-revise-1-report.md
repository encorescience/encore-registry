The round 1 revision of `burleigh-2023-01` is finished, and four skin conductance (SCR) outcomes changed. The final clean run passed in 29 minutes and `check` reports 0 errors. I compared the numbers in every conclusion with the executed copy. Nothing is committed or pushed.

## Outcomes
There are now 37 reproduced, 5 partially reproduced, 10 not reproduced and 3 blocked. 21 rest on an assumption. The verifier agreed with all 55 original outcomes, so these four changes are mine and round 2 should look at them first.

| Claim | Was | Now | Why |
|---|---|---|---|
| `scr-imagery-acquisition` | partial | reproduced | both means within tolerance, one by only 0.002 |
| `scr-visual-acquisition` | reproduced | partial | no reading has both means within tolerance |
| `scr-other-pairs-not-different` | reproduced | partial | one of nine pairs has p = .040 |
| `scr-bayes-acquisition` | not reproduced | partial | Bayes factors 3.03 and 3.45, just above 3 |

All four come from replacing my own 1 Hz SCR filter, the verifier's first problem. [Burleigh et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021123/), which the paper cites for the same paradigm, names its filter: a first-order Butterworth band-pass, 0.01 to 5 Hz. I adopted it before seeing its results. It is still an assumption, and these four outcomes are close calls.

## Corrected
- **Classifier fault:** a rounding error could shift the decision offset when all of a person's training trials were at the cost limit. It is fixed, and no outcome changed.
- **Mismatched text:** several classification numbers in the notebook and record came from an earlier run. They now match the executed copy.
- **Unsupported statement:** I withdrew the claim that earlier pipeline versions changed no outcome.
- **Functional-space variant (M5):** it now uses each person's own functional voxels.
- **Visual-phase trials set aside:** the deviation now says this departs from the claims file, and why.

## Added
- **Imaging:** registration outlines for every person, and recovery tests with known displacements.
- **SCR:** the noise spectrum, a comparison of filters on the shock response, a per-person table of shock response and noise, and the main tests at seven cut-offs.
- **Classification:** a table of how each result moves when the region shifts by 1 mm. `mvpa-ain-no-imagery-to-view-generalization` (P = .022) crosses .05 in three of six directions.
- **Dataset:** the trigger match for the two recovered sets, the habituation onsets and shared orders, and a slice-timing check.
- **Findings:** one new minor finding, that the SCR files contain unfiltered scanner noise.

## Not done
- **Comparison with FSL:** FSL cannot be installed in the entry's locked environment. The recovery tests check consistency, not agreement with FSL.
- **Independent check of the 27 people:** SCR supports leaving out sub-19 and sub-07, but not clearly sub-05. sub-28 has no SCR file, so the choice still rests on Table S2.
- **Smaller samples:** the missing files cannot be recovered.
- **Reader questions:** none added, as the verifier found no misreading that changes an outcome.

One command, re-reading a saved tool output, was denied by the permission system. I printed the same numbers from my own test files instead.

Sources: [Burleigh et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC13021123/), [Greening et al. 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC8770773/)
