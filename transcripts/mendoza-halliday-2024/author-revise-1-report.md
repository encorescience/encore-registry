The round 1 revision is finished: one outcome changed, `figs6hi-lpfc-response-subsets`, from blocked to reproduced. The entry re-ran cleanly in 505 s with 0 check errors, and the conclusions match the new numbers. The 56 claims now stand at 21 reproduced, 7 partially reproduced, 8 not reproduced and 20 blocked.

**Why `figs6hi` changed:** the verifier was right that its criterion needs no time bins. The outcome depends on pooling control trials over both session types, so it is marked as assumed. With control trials from the same sessions it would not be reproduced.

**Fixed or added**
- **Code bug:** the MT attention against WM test now prints "reproduced". The recorded outcome was already right.
- **Decoding (Figure S4):** the three claims stay reproduced because they meet their criteria, but the evidence is weak. Shuffled data meet the criteria in 17 to 20 of 20 repeats. With neurons classed on held-out trials, S4A passes in 0 of 20 repeats, S4B in 1 and S4C in 15.
- **Laser direction:** a table of every session shows LPFC-p rates rising in most of them. Swapped labels would not give the paper's 93.5% of changed neurons reduced. One session, 2018-02-28, does show the strong suppression the paper describes.
- **Figures 6H and 6J:** the neurons behind the paper's printed sample sizes were tested. Choosing them on control trials produces a large drop in every area, so it does not explain the paper's result.
- **Figure 5K:** the notebook now argues for following the Methods over the deposited code's extra cuts, and shows how the result varies with them.
- **Smaller additions:** I added the script lines and README conditions relied on, rates for 5001 to 7700 ms, and a run without 8 near-duplicate units. That run changed no outcome among the claims it was tried on.
- **Record:** the round is recorded for all 56 claims. There are two new findings: the unilateral sessions are not marked in the file, and more questions for the paper's authors.

**Not done, and why**
- **`figs6j` stays blocked:** a whole-period version with 500 permutations finds no decrease, but the claim is judged on a test in each time bin.
- **2 s laser window for Figure 4I:** it cannot be formed from the file.
- **Unilateral sessions:** nothing in the file or README identifies them.
- **Questions for a reader:** I added none, because the verifier reported no misreading of the paper.
- **Critical findings:** none are rated critical, so there was nothing to record there.

I committed nothing. The changes under `tools/` were there before this run and I left them alone.
