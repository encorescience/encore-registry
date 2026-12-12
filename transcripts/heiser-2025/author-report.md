I've done steps 1 to 5 of the Author section and built the handover with `python tools/entry.py handover entries/heiser-2025`. Of the 45 claims, 16 were tested and 29 are blocked because the data are not in the dandiset. `entry.py check` reports 0 errors, and `entry.py all` passes; the full notebook takes 36 minutes. The entry is at `entries/heiser-2025/` and the record at `attempts/heiser-2025-02.yaml`. I pinned version 0.240829.1458: the paper cites it and it is the only published version. I did not verify my own work, and I did not come across any earlier attempt.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig3a-outcome-groups | partially reproduced (mouse 108 fits no group under the rule) |
| fig3a-performance-time-course | reproduced (interaction F(22,183) = 6.16) |
| fig1e-expert-licking | reproduced (88.8% of licks in reward zones; all 20 mice above 60%) |
| figs2-no-licking-speed-change | reproduced, rests on an assumption (see below) |
| fig1g-performance-neural-correlations | partially reproduced (firing rate not testable) |
| fig3d-decoder-healthy-above-chance | partially reproduced (Recovery accuracy p = 0.089 after Bonferroni) |
| fig3de-decoder-early-loss | partially reproduced, rests on an assumption |
| fig3de-decoder-recovery-late | partially reproduced, rests on an assumption |
| fig5b-mean-correlation-unchanged | reproduced |
| fig5c-synchronous-pairs-place-cells | partially reproduced |
| fig5d-synchronous-place-cell-pairs | not reproduced |
| figs5b-noncoding-synchronous-pairs | partially reproduced, rests on an assumption |
| fig5e-spatial-synchrony-decline | partially reproduced |
| fig5g-sham-reward-zones | reproduced (under reading c of "close") |
| fig5g-recovery-close-fields | partially reproduced |
| figs5a-distance-synchrony | reproduced (r = -0.032) |
| 18 claims on cells tracked across sessions, 8 histology claims, 2 sensorimotor claims, figs8 | blocked, data_missing |

**2. The dataset, assumptions and questions**

What the dataset is missing or gets wrong:
- **Missing data (major):** no cross-session cell matches, no CASCADE spike rates, no raw or red-channel imaging, no histology and no sensorimotor tests.
- **Wrong position scale (major):** in 18 sessions (mice 63, 89 and 95) position runs 0 to 170 cm instead of 0 to 400 cm. The reward-zone layout is the same scaled down, so I rescaled those sessions by 4/1.7 and recorded that as a deviation.
- **Minor problems:**
  - 9 mice lack the last session that Table S2 lists.
  - One session (mouse 115, day 12) has NaN for every timestamp; I left it out.
  - A few ROIs in four sessions have dF/F values up to about ±5×10^5.
  - Mouse 121 is in the dataset but not in the paper; I left it out.
  - No file names a mouse's outcome group; the groups come from Table S2.
  - The files' `si_perf` cannot be recomputed from the licks with the Methods formula.

On the paper side, I recorded one inconsistency (mouse 108's grouping) and one place where the code differs from the Methods (the place-cell smoothing and transient criterion).

Assumptions (marked `assumed: true`):
- The Tukey family is "groups within each phase, phases within each group".
- Within-group comparisons across phases are paired t-tests with Bonferroni over three pairs.

Questions for the paper's authors (a `methods_unavailable` finding):
- Which comparisons form the Tukey family.
- Which Bonferroni family the decoder chance tests use, and which Recovery mouse was excluded from Fig. 3D to F, by what test. Every mouse here is above chance.
- Why the sensitivity chance is 43.75%, when one-bin-widened zones cover 52.5% of the bins.
- How "close" to a reward zone is defined.

I asked a reader no questions.

**3. Where the protocol was unclear or missing something**
1. **Claims that are only partly testable.** fig1g has one untestable metric out of three; I used the criterion's partial clause and said in the notes that the third was not tested, not that it failed. For figs8, four of its five measures cannot be tested, so I blocked it.
2. **Outcomes no criterion clause covers.** figs5b (values within tolerance, one of two comparisons holding) and fig3d (5 of 6 tests pass, and the criterion has no partial clause): I used the protocol's general definition of `partially_reproduced`.
3. **Chance levels that are not about a selection.** The rule on stated chance levels covers selections only. My decoder sensitivity chance (53%) is far from the paper's 43.75%; I reported this and did not block.
4. **Seed sensitivity was checked on a subset.** Re-running every session under five seeds would take about two hours, so I repeated six sessions under the five seeds. Place-cell counts changed by at most 5 per session and decoder chance stayed at 1.26 to 1.30%; I set `seed_sensitive` false on that basis.

**4. Runtime and what failed**
- **Notebook:** 36 minutes, 29 of them streaming all 295 sessions with 4 processes.
- **Lost work:** a first full processing run of about 28 minutes was lost to an empty-bin indexing bug, which I fixed before re-running.
- **Clock:** I finished the record and the handover at 09:29, three minutes past the 09:26 cutoff.
- **Blocked tool call:** one read-only grep of a saved output file was denied by the permission system (no approval surface). I used the dedicated Grep tool instead.
