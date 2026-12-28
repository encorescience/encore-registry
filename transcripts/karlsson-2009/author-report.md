I finished steps 1 to 5 and ran the handover (step 6). `tools/entry.py all` passes with 0 check errors, and the handover package is in `executed/karlsson-2009/handover/`. Nothing was committed.

**1. Outcomes (44 claims)**

| Outcome | Claims |
|---|---|
| Reproduced (16) | figs3-distinct-representations, e1-local-replay-first-run, e1-local-replay-second-run (only under the decoding on arms laid end to end), choice-point-replay (by a small margin), rest-awake-e1-replay, rest-awake-equals-e1-run, e2-remote-replay-of-e1, e2-local-replay-of-e2, ca3-gt-ca1-pairwise, ca3-ca1-awake-gt-quiescent, joint-replay-pvalues-uncorrelated, e1-pvalue-vs-e2-cells, e1-replay-direction-in-e1, joint-replay-direction-uncorrelated, rest4-replay-both-environments, first-spike-asymmetry-control |
| Reproduced, continued | no-remote-replay-outside-swr (4 candidates, 1 significant, as in the paper), rest4-independence, instability-control |
| Partially reproduced (11) | behavior-alternation, rest-awake-e1-replay-per-animal, fig3c-fewer-cells-quiescent, fig3d-pairwise-awake-gt-quiescent, decay-control, e2-immobility-cutoffs, fig4m-pairwise-e1-in-e2, rest4-e1-decline, rest1-minimal-replay, supp15-replay-low-theta, different-tetrode-control |
| Not reproduced (13) | fig3a-quiescent-less-replay, quiescent-60s-less-replay, fig3b-quiescent-higher-swr-rates, supp-table1-rest2-rest3, joint-replay-counts (8 against 24), e1-replay-direction-in-e2, rest4-pairwise-no-decline, rest4-quiescent-lower, fig5-first-cell-higher-local-rate-e2, fig5-first-cell-rest4-awake-not-quiescent, supp12-e2-replay-first-cell-rest4, supp11-five-spike-local-rate, physically-possible-trajectories |
| Blocked (1) | isolation-distance-control (data_missing: no four-channel spike features) |

The reproduced row runs over two lines, so it holds 19 claims, not 16. The totals are 19 + 11 + 13 + 1 = 44. The main negative result: quiescent replay is as frequent as awake replay (0.414 against 0.436, p = 0.58), and most place cells fire more in awake SWRs, not quiescent ones (77 of 243 higher in quiescence).

**2. Dataset, assumptions, questions**
- **Which animals:** Con, Bon and Fra. Con is animal 1 (3 days of E2 before E1). Bon and Fra had 6 days, and Bon is animal 2 by its candidate count. I used the days that follow the paper's schedule: 3, 8 and 10 days; Fra day 4 does not follow it.
- **Version:** CRCNS has no versions, so the record says `unversioned` with the MD5 sums from `checksums.md5`. The `live` copy is the only published one.
- **Findings about the data, all rated minor:**
  - In Con and Bon the track coordinates in the task files are mirrored in x relative to the positions.
  - Bon day 5 has two extra epochs of positions and LFP that the task files don't describe.
  - In seven Fra rest epochs, large LFP artefacts leave almost no SWRs under the paper's threshold.
  - Fra's units are labelled CA2 and DG, which the paper doesn't mention, and there are no cell-layer or cell-type labels.
  - Spikes carry only one amplitude, which is why the isolation-distance claim is blocked.
- **Candidate counts** are 24 to 62% of the paper's, while the number of E1 place cells in the rest analysis (243) is close to the paper's 244. So the paper's SWR or candidate definitions likely differ from mine in a way its Methods don't show.
- **Assumptions:**
  - SWR tetrodes are the CA1 and CA3 tetrodes with clustered units that day, standing in for "cell layer".
  - Interneurons are units with a mean rate of 7 Hz or more (5 and 10 Hz give the same result).
  - The main reading uses the first-listed option of each open detail (O1 to O7), and all readings are shown.
  - For rest4-pairwise-no-decline I adopted same-SWR spike pairs; the other reading reverses the result.
- **Questions for the paper's authors:** recorded as one `methods_unavailable` finding (SWR statistics and tetrodes, the regression variables, which E1 maps for remote events, interneuron criteria, same-SWR pairs).
- **Questions to a reader:** none.

**3. Where the protocol was unclear or didn't fit**
1. docs/archives/crcns.md assumes zip files. hc-6 is one tar.gz per animal, which can't be opened in place. I streamed each file sequentially, twice: once for metadata, then for the LFP. Fra's LFP files are in random order inside its tar.
2. "Develop on a subset" doesn't work when every read streams a whole 1.7 to 4.9 GB file. I cached reduced arrays in `$TMPDIR` during development only; the notebook streams everything.
3. Seeds are per claim, but one significance test feeds many claims. Each fraction claim uses its own seed, and claims that depend on another reuse its p-values.
4. "Run every reading" gives 32 or more combinations. I ran the full set for the fraction claims and the main reading plus the claim's named readings for the others.
5. Several criteria judge only the fraction while `expected` also lists an event count. I followed the criterion and reported the count gap in the notes.
6. The rule for marking `assumed` is unclear when the criterion itself says "under one reading". I set it wherever an outcome rests on the tetrode or interneuron choice.
7. Absence claims are "judged on the paper's test alone", but this one's measure (O7) has two readings that disagree. I adopted one as an assumption.
8. When the direction holds but the p-threshold fails, partial versus not reproduced is unclear. I used partially_reproduced.
9. Editing a markdown conclusion invalidates the run stamp, so writing the conclusions cost two extra 17 to 20 min runs.

**4. Runtime and failures**
- The notebook takes 16.5 to 19.3 min, about 15 of it streaming. Peak memory in the main process was 3 GB.
- Fixed along the way:
  - The first EEG pass took 35 min because of the 1 s Gaussian smoothing at 1500 Hz.
  - Float16 envelopes overflowed.
  - Bon day 5's extra epochs broke the per-day SWR detection.
- Nothing failed in the final run.
- Untracked files I did not create appeared at the repo root (`.bashrc`, `.profile`, `.idea`, `.vscode`, `.mcp.json`, `scripts/` and others). I left them alone; they should not be committed with the entry.
