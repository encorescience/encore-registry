I've addressed every point in the round-2 report. The final run used the required command, with a longer time limit (`--max-minutes 75 --timeout 4800`), because the previous run took 59 of the default 60 minutes. It passed in 47.6 minutes; a later `all` with the default limits reused that run and passed, and `check` reports 0 errors. Nothing is committed.

**Outcomes.** None changed: 25 reproduced, 4 partially reproduced, 1 blocked. I propose one change for round 3: **join-link** to reproduced, written under `proposed` on that outcome.

**The verifier's main open point: the 83 extra long-pulse cells.**
- 82 of these cells are the ones that have coarse long squares (stimulus code C1LSCOARSE). No cell in the paper's join long-pulse set has any.
- IPFX's long-square analysis needs a subthreshold minimum. The paper's split-half script, and this attempt, give it -100 pA when the file has no stimulus amplitude. Called with none, as IPFX's `extract_data_set_features` calls it, the analysis fails on all 83 cells that have coarse long squares, because no file's sweep table gives a stimulus amplitude.
- The notebook now also runs that default call as a variant. Leaving out those cells, long-pulse membership agrees with the join for 99.98% of rows, above the criterion's 99%. The long-pulse space then holds exactly the paper's 4,344 cells, with its overlaps (4,054, 4,336, 4,049) and its 4,183 t-typed cells.
- Under this reading, table1-phenotype-spaces, cohort-label-join and split-half-reliability keep their outcomes. Long-pulse k80 stays 10 against the paper's 11, so the IPFX-version question remains in finding 4.
- The analyses of the other claims were not re-run without these cells (1.9% of the long-pulse cells). Their records say so.

**Other changes:**
- **cohort-label-join:** set `assumed: true` and added the sweep-filter deviation. Under the literal filter the long-pulse space would hold at most 3,746 cells, below the 3,765 the tolerance allows.
- **split-half-reliability:** added split counts by group and a same-pool variant. The paper's split script runs on every file, and its same-pool counts that involve long-pulse are 80 and 81 below this attempt's, so its 3,598 split cells can include these extra cells too. In the variant every value stays within tolerance.
- **ttype-beyond-cre:** printed the permutation p of the residual eta squared. It is 0.0099 in long-pulse and ramp, but 0.0198 in brief-pulse, where one shuffle (0.1291) exceeds it. The text now says the brief-pulse value is less clearly detectable.
- **Text fixes:**
  - The README sentence about the partial outcomes now fits join-link.
  - The runtime is now 48 minutes, and the notebook prints the CPU count (4).
  - Finding 2's denominators are now 1,958 of 4,427 cells and 1,960 of 4,431 files.
  - Finding 4's question 4 now reflects the coarse-long-square explanation.
- **New finding 5** (`selection_undocumented`, about the paper): the paper's long-pulse group leaves out the cells with coarse long squares without saying so. Its split-half script treats those cells differently from the phenotype spaces.
- **Round-2 record:** added under `verifications`, with all 30 claims agreed. Finding 1 is agreed as critical and kept.

**Not done:**
- I did not run the IPFX version of the Allen pipeline. The locked environment holds one IPFX version, the paper names none, and the explanation above does not depend on it.
- I added no questions to `questions/yang-2026-flexible.yaml`, because the verifier reported no place where the claims file misreads the paper.
