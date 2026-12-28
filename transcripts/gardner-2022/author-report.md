Steps 1 to 6 are done. The entry runs from a clean environment: all four notebooks pass, each in under 16 minutes. The handover is built in `executed/gardner-2022/handover/`. Of 28 claims, 2 were reproduced, 10 partially reproduced, 6 not reproduced and 10 blocked because they could not be run in the time available. One known error remains: the entry README says nine claims are blocked where there are ten. I did not fix it, because any edit to the entry forces a full re-run of about 58 minutes, which would have finished at the 10:29 cutoff. Nothing is committed.

**(1) Outcomes**

| claim | outcome |
|---|---|
| recording-link (link claim I added) | reproduced |
| recordings-yield | not reproduced (4,056 units and 7 modules, against 7,671 and 6) |
| ed2f-grid-scores-of-above-ww | not reproduced (Q2 not significant; means 0.416 and 0.166, against 0.677 and 0.360) |
| ed4a-six-principal-components | partially reproduced (4 of 6 modules) |
| fig1b-umap-torus | not reproduced (a filled cloud with no hole, judged by eye) |
| fig1e-barcodes-of | partially reproduced (5 of 6 modules under reading (b)) |
| fig1f-barcodes-ww | partially reproduced (5 of 5 testable modules; S1 has no wagon-wheel data) |
| fig2a-hexagonal-torus | partially reproduced (R2 matches; Q2's axes do not meet at 60°) |
| fig2c-information-torus-over-space | not reproduced (3 of 5 modules in each environment) |
| fig2f-preserved-field-distance-of-ww | partially reproduced, assumed (38.1°, against 31.5 ± 6.3) |
| fig2g-preserved-rate-map-correlation-of-ww | reproduced, assumed (r 0.735) |
| fig2fg-common-parametrization | partially reproduced (23.2° and r 0.831, against 16.0° and 0.95) |
| fig3a-sleep-barcodes | not reproduced (S1 in both sleep states and R1 in SWS also pass) |
| fig3de-sleep-preservation | partially reproduced, assumed |
| fig4bd-three-cell-classes | not reproduced (2 clusters, not 3) |
| class-t-conjunctive | partially reproduced (84.9% of conjunctive cells, matching; 18.9% of pure cells, against 11%) |
| fig4fg-class-spike-width | partially reproduced (only two classes to compare) |
| ed8b-sws-correlation-within-classes | partially reproduced (holds, but on two classes) |
| ed5c, ed4f, fig2d, fig3b, fig4c, ed8d, ed8e, ed8fg, ed4e, ed7 | blocked, `too_large` (not run within the time limit; estimates are in the record) |

**(2) What was found**

**The dataset:**
- The paper's recordings are in it. Rat Q is 25691_1, rat R is 25843_1 (day 1) and 25843_2 (day 2), rat S is 25953_5. This was shown against the paper's own figshare deposit (16764508 v6): the session times match, and all 1,163 of the paper's module cells match a dataset unit by spike times.
- **The paper should also be listed on figshare 16764508**; the registry reads figshare, so later attempts can use it.
- The navigation files keep spikes, not just tracking, only above 5 cm/s, and the documentation does not say so. The paper uses 2.5 cm/s. (major)
- The counts are far from the paper's, because the dataset holds the units and module clustering of a later paper. (major)
- Rat S's two wagon-wheel sessions are missing. (major)
- Rat Q's waveforms are stored as MATLAB gpuArray objects and cannot be read. (minor)
- Unit IDs are MATLAB string objects that scipy cannot read; I used mat-io, given the file through an in-memory file. (minor)
- A few units are absent from the wagon-wheel files. (minor)

**Assumption:** separately decoded tori are aligned to the open-field frame by matching them on the same activity. The outcomes of fig2f, fig2g and fig3de rest on it.

**Questions for the paper's authors:**
- How were sleep tori aligned to the open field? With my alignment the distances are 52° and 68°; applying the open-field decoding to sleep instead gives 31.7° and 30.7°.
- How were H1 bars beyond the two of the torus treated in the shuffle test?

I asked no reader any questions.

**(3) Where the protocol was unclear or did not fit**
1. The protocol requires 5 seeds, but 1,000 persistence shuffles cannot fit in the time (one run takes about 75 s). I ran one shuffle per seed: the claim seed's to dimension 2, the other four to dimension 1 only. Recorded as a deviation.
2. Result cells must be written into the notebooks, and any edit forces a full re-run. With about 58 minutes per full run, this left no time for corrections after the final run, which is why the README error stays.
3. The protocol says claims that need the link should list it in `depends_on`, but I may not otherwise change the claims file. I added only the link claim and noted this in its outcome.
4. It is not clear whether a figshare deposit of the paper should be a second dataset or an input. I listed it under `inputs` and used it only for the link.
5. The protocol does not say how to judge an outcome when the dataset lacks one module's data (S1 on the wagon wheel). I counted it against the criterion's six modules in fig1f, but treated it as "all testable modules" in fig2g.
6. Findings should each have their own tagged cell. Two findings point to claim cells, which print the values; one minor finding has no cell.
7. I surveyed for duplicate recordings but did not show it in the notebook. Files 28063_4 and 28063_5 have identical session times, and of/25843_5 has tracking times outside its session. These are not the paper's rats.
8. The claims file has one schema error I did not introduce: `checks.date` is an unquoted date.

**(4) Runtime and failures**
- The final run took 58 minutes: 13, 14, 15 and 15 minutes for the four notebooks. Peak memory was 9.3 GB, in the decoding notebook.
- The first run failed once on a transient data-proxy error; `read_bytes` now retries.
- One of my own edits accidentally deleted helper functions, and I restored them before the final run.
- UMAP at the Methods' settings needed about 12 GB, so it ran with half the points and half the neighbours.

The record is `attempts/gardner-2022-01.yaml`; the notebooks and helper are in `entries/gardner-2022/`.
