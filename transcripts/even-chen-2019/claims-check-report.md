The file is ready for an attempt. I made seven corrections and left two problems open that the paper cannot settle.

**Checker:** `claims/even-chen-2019.yaml: 24 claims, 24 quotes, 18 statistical values, 0 problems`. The first run also reported 0 problems, with 19 statistical values; the one fewer is the entry removed below.

**Changes, by claim:**
- **speed-axis-within-distance:** I removed the statistics entry. The p < 0.05 there is the threshold used to count distances (11 of 12), so it is a method, not a result.
- **spatial-plane-variance:** The paper never names the test behind p < 1e-4, but the file presented a made-up permutation test as the only one. That test is now one of two named readings; the other compares the fitted plane with random 2-D planes.
- **r-trial-counts and j-sessions-complete:** The task is center-out-and-back, and the paper doesn't say which trials it counts. I added a reading that counts the return reaches.
- **distance-error-below-direction:** The criterion required the result in both monkeys, but the text names no monkey and Fig 4 shows monkey J only. J now decides and R is reported. Reading (a) now says the distance error must be lower than each ring's error.
- **arc-error-distance-independent:** The paper gives the drop in angular error only for Fig 4c, which is monkey J. That part is now required in J only. The F test (p > .05) is still required in both monkeys, as the text says.
- **distance-after-speed:** The file named Pearson as the test, though the paper names none. I added Spearman as a second reading.
- **Opening comment:** It called the 2237 held-out 3-rings trials "further" trials. The paper doesn't say whether they are part of the reported counts, so I made the wording neutral.

**Open:**
- **Two claims that something is absent** (arc-error-distance-independent, projected-distance-error-matches-direction). The paper doesn't fix the test: it doesn't say which F test, or whether the arc errors are limited to the range possible on the 4 cm ring (as in the Fig 4d inset). The criteria judge the limited one-way ANOVA and the Welch t-test, and show the alternatives.
- **Thresholds the paper doesn't give.** These are "nearly identically", "nearly orthogonal", "most conditions", the divergence and convergence times, reach time and movement onset. Each criterion names its readings and calls them open.

All other statements, sources, statistics, expected values and tolerances match the paper. Each of the paper's main findings has a claim, and every claim comes from this paper.

I changed only `claims/even-chen-2019.yaml` and did not commit. Some untracked dotfiles (`.bashrc` and similar) appeared in the repo root during the run. I didn't touch them.
