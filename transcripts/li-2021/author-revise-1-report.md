I've worked through the round-1 report. No outcome changed: the verifier agreed with all 47, and the round is recorded under `verifications` with its reasons and my responses. `python tools/entry.py all entries/li-2021` passes with 0 errors and the notebook runs in 11 s. The counts are unchanged: 37 reproduced, 2 partially reproduced (figs5-2, fig6cd), 1 not reproduced (figs2-1a), 7 blocked as data missing.

**Problem 1 (copied or edited values):** a new cell, `integrity-by-claim`, works out from the integrity checks which anomalous panels each tested claim uses. 15 of the 40 tested claims use one. Each of those now says, in the notebook and in the record notes, that "reproduced" means the deposit gives the paper's printed statistics, not that independent measurements support the claim. Two claims the verifier did not list are also flagged: fig4g, because the female approaching values are the female sniffing values plus whole numbers, and fig5f.

**Other changes:**
- **File digests:** the data check now fetches Dryad's public file list for version 124618 and compares each SHA-256. All 17 match.
- **Parsing:** a new cell, `parsing-listing`, prints each sheet behind the problem-1 panels as read, next to the values the loaders take from it, with animal labels.
- **Chance estimate (problem 7):** the open-field cell now also estimates chance from the values' own distribution, not just a uniform spread:
  - distances: about 0.1 coinciding pairs expected, 88 found;
  - centre times: 14 to 15 expected, 73 found.
  
  Finding 3 is updated to match.
- **Figure 6 (problems 2, 3, 4):** a new cell, `finding-fig6-printed-mismatch`, compares all 60 F values printed for Figure 6 and its supplement 2 with both designs. The between-subjects design (A1) reproduces 52 exactly, the within-animal design (A2) only 2. The 8 that don't match are the male values of 6C and 6D (6D males match none of the printed male F values) and the supplement 2B female distances. I added this as finding 12, rated minor.
- **fig6eh:** the reason for judging under A1 now rests on that 52 of 60 match. The outcome is marked as resting on this choice (`assumed`), because under A2 alone it would be not reproduced.
- **fig6fg:** the verdict now counts both designs, as the criterion says. Neither has p < 0.05, so the outcome is the same.
- **figs5-2 (problem 5):** I kept partially reproduced. The record now says that calling this case partial is my own rule, since the criterion doesn't cover it, and marks the outcome as resting on it.
- **Question for a reader:** I added the Figure 6D point to the new file `questions/li-2021.yaml`. The legend prints 12.622 for both the male treatment F and the male interaction F, and the claims file uses it as the expected interaction F without noting a possible copy. Without that expected value, fig6cd would be reproduced under A1. I did not change the claim.
- I also updated the entry README and the notebook summary.

**Not done:** the photometry windows and baseline still can't be checked, because the deposit holds only per-animal means before and after each behaviour. The report's "Not checked" section raises no other point. Nothing is committed, as instructed.
