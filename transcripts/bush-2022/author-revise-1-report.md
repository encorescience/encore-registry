I've dealt with every point in the verifier's round-1 report. All 37 outcomes stand, and the verifier agrees with each. `python tools/entry.py all entries/bush-2022` passes with 0 errors, and the notebook runs in about 21 s.

**Outcomes**

| Outcome | Claims |
|---|---|
| reproduced | 1 (`fig2c-cno-nrem-six-hours`) |
| partially reproduced, resting on an assumption | 1 (`fig4s1b-more-fragmentation-after-defeat`) |
| blocked, `data_missing` | 24 |
| blocked, `other` | 11 |

- **Changed reason:** the two Figure 2B claims are now blocked as `data_missing` instead of `other`. The CNO days last only 10.9 to 12.1 h, so minutes per 24 h could not be formed even with the group labels.

**Added or corrected**
- **Figure 3 ratio file:** it is now printed in full.
  - It names no phenotype, and none of its mice is a Figure 4 mouse, so it lifts no block.
  - Its "interact" ratios give 5 resilient, 4 susceptible and 4 excluded mice, one susceptible mouse short of the paper's panel. This is new finding 11.
- **Figures 1C and 2E:** the notebook prints the trial and animal labels, which give no group. It also shows which outcomes are possible in each zone, over all groupings for Figure 1C.
- **`fig4s1b`:** the notes explain why this claim is scored while similar ones are blocked, and state that it assumes no deposited mouse was an excluded one. Over the possible phenotype labels, any of the three outcomes could occur. Counting bouts over 24 h does not rescue the failing test (p = 0.25, against 0.064 over 18 h).
- **`fig2c`:** the notebook adds per-mouse NREM minutes and states that the ZT 10 start is inferred and does not match the other cohorts' start times.
- **Figure 4C:** the gap between the deposited mice's recovered sleep and the paper's panel is now discussed. New finding 12 asks the paper's authors how recovery was calculated.
- **Header table:** it no longer shows outcomes, which the verifier had seen before forming its view.
- **Questions for a reader:** `questions/bush-2022.yaml` has two, both on `fig4s1b`: the 24 h or 18 h window, and whether the rise must hold in both phenotypes.

**Not done**
- **Dryad README:** I could not add the text of `README_file.txt`. It was not staged, and an agent cannot download it. The 11 `other` blocks are provisional until someone supplies it. The first author run traced the gap to `tools/build_dryad_targets.py`, which reads only the first 100 files; I did not change that tool.
- **Critical findings:** the two rated `critical` have no verifier review yet, because that happens in round 2.

Nothing was committed or pushed.
