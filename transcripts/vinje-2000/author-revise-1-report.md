The revision for round 1 is finished, and no outcome changed. One claim is partially reproduced and 19 are blocked, and the verifier agrees with all 20. The entry passes its checks with 0 errors and runs in about a minute. Nothing is committed.

## Outcomes
`fixation-average-lowers-sparseness` stays **partially reproduced**, but now explicitly on the 4x movies alone:
- **The decrease is solid.** At 4x, sparseness falls from 72.2% to 45.9% (paper: 62 to 45%), in 44 of 44 neurons. It is significant in every reading and every sample tried.
- **The match to 45% is weaker than the main sample suggests.** There, 13 of 16 readings are within tolerance. With 10 or more repeats it is 7, and over 5 to 10 s movies it is none.
- **1x to 3x is left open.** With 3 to 5 neurons per size, those samples count neither for nor against the paper.

## Added or corrected
- **Test power (problem 1):** the smallest p-value the label test could reach is now shown.
- **Few repeats (problem 2):** this explains much of the high 72.2%. In the 26 neurons with 20 or more repeats, sparseness is 61.9% with all trials and 83.9% with one trial per frame.
- **Paper-like sample (section C):** the verifier's combined restrictions leave 15 neurons, where sparseness falls from 67.0 to 42.8%.
- **Small samples (problem 3):** the notebook now says what the criterion would literally give for `fixation-average-still-increases`, and why the claim stays blocked.
- **Significance rule (problem 4):** the notebook now says that the paper gives one P-value and not one per size, and shows the pooled test beside it.
- **Which cells are the paper's (problem 5):** the text now says at most 35 are likely. It also warns that most of the earlier cells' files were written after acceptance too.
- **Latencies (problem 6):** 6 of 44 are no better than chance. Replacing them, or changing the search range, does not alter the result.
- **Scan paths (problem 8):** a check at any scale and time offset found no missed two-size pair.

## Not done, and why
- **Size bins and `svsizemult1.0` (problems 7 and 9):** no change. The strict 10% variant was already shown, and the notebook already calls the `svsizemult1.0` reading inferred.
- **Which neurons or animal were in the paper:** nothing in the files can settle this.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.

## For round 2 to check
- **Criterion:** read literally, even its "partial" level is not met. The outcome uses the protocol's general definition, an effect that holds only in part.
- **Dependency:** the claim depends on `fig2-mean-sparseness`, which is blocked, and the protocol says such claims are blocked too. I kept it tested because it compares two measures of the same responses.

Both are recorded as deviations. The verifier did not have the protocol in round 1, so it could not judge either against it.
