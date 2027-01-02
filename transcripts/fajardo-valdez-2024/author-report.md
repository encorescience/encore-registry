The attempt is incomplete: the task notebook has no executed copy, and the handover (step 6) failed because of that. The clean run hit my 100-minute limit at 21:45 UTC. The first notebook finished in 75 minutes and the second was cut off partway. I also missed your 21:00 cut-off: the run was still going, and I wrote the record at 21:46 from the finished notebook.

The record covers all 37 claims: 4 reproduced, 6 partially reproduced, 12 not reproduced and 15 blocked. It passes the attempt schema, and the entry passes `entry.py check`.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open.

| Claim | Outcome |
|---|---|
| fig2-scores-lower-in-tle | partially reproduced |
| fig2-controls-at-norm | reproduced |
| fig2-memory-indexes-lowest | reproduced |
| s2-subsamples-same-differences | partially reproduced |
| fig3-nbs-dmn-decrease | partially reproduced, assumed |
| fig3-nbs-tpn-decrease | not reproduced |
| fig3-nbs-dmn-tpn-anticorrelation-lost | not reproduced |
| fig3-edges-fdr | not reproduced |
| s3-covariates | not reproduced |
| fig4a-glm-associations | not reproduced (49 pairs, 16 of the paper's 53) |
| fig4a-sign-within-between | reproduced, assumed |
| fig4a-example-correlations | partially reproduced |
| inter-hippocampal-fc-delayed-memory | reproduced, assumed (r = 0.44) |
| ihipp-iprg-fc-negative | partially reproduced, assumed |
| fig4a-edges-also-differ-between-groups | not reproduced |
| fig4b-ancova-interactions | not reproduced |
| fig4b-correlated-in-tle-only | not reproduced |
| pcc-cpos-fc-negative-in-tle | not reproduced (one p = 0.054) |
| ps-negative-fc-pairs-in-tle | not reproduced |
| fig6c-insula-seeds | partially reproduced, assumed, seed-sensitive (one voxel) |
| fig6c-ismg-ifp-seeds | not reproduced |
| fig6c-hippocampal-seeds | not reproduced |
| accuracy-no-group-difference, accuracy-wmi-correlation, accuracy-load-effect, accuracy-controls-2-vs-4, accuracy-no-interaction | blocked, `data_missing` |
| rt-group-effect, rt-load-effect-controls, rt-no-interaction | blocked, `data_missing` |
| fig5b-retention-activation, fig5c-iprg-iins-lower-in-tle, contralateral-frontal-operculum-greater, fig5c-controls-greater-everywhere | blocked, `other` (no executed copy) |
| fig6a-bold-score-correlation, fig6b-bold-score-group-interaction, fig6b-positive-in-tle-only | blocked, `other` (no executed copy) |

The authors' own connectivity matrices, joined to the dataset's scores, return all 53 associations, all 8 interactions and both edges that pass FDR. This points to preprocessing as the source of the differences. The authors' files also guided my choice of head-motion measure, filter order, model order and component size. No outcome is computed from them.

Some outcomes are fragile. The DMN component and PCC-C.POS outcomes changed between my development run and the clean run, which differ in registration randomness that I have since fixed.

## 2. Dataset, assumptions and questions

**Dataset**
- **Sclerosis labels (critical):** the two `hasMTS` codes are described the wrong way round in `participants.json`.
- **Task events (major):** the files hold no memory load, responses or reaction times.
- **Resting runs (minor):** four runs have 130 volumes where the paper states 200.
- **Participants table (minor):** eight rows have no images, and nothing marks them.

**Assumptions**
- NBS component size is intensity.
- Connectivity enters the score models before group.
- Seed maps are compared as Fisher z.

**Questions for the paper's authors**
- Which framewise displacement definition was used, and was filtering done before or after regression?
- What was the order of terms in the score models?
- Was NBS size intensity or extent, and over which edges?
- What onset value did controls get?
- What were the timing of the load regressors, the task smoothing and the high-pass cut-off?
- How were missed trials scored?
- Why do three printed results differ from what the dataset and matrices give: the Bonferroni label in Figure 2, the 5e-6 bound, and "no edge passes FDR" with covariates?

I asked a reader no questions.

## 3. Protocol points

1. **No outcome category for "analysis written, no executed copy":** I used `blocked` with `other`.
2. **Handover needs every notebook executed:** there is no partial handover, so I left it undone.
3. **Any text edit invalidates the executed copies:** correcting a conclusion after a long run means running it again. I corrected the source notebook only, so the executed copy still carries older conclusion text for five claims and the summary.
4. **Criteria that name readings without ranking them:** I took the plainest reading, or the one the paper best supports, and showed the others.
5. **Five seeds for costly permutation tests:** the protocol sets no number of permutations. I used 5000 for the claim's seed and 200 for each of the other four.
6. **A single voxel meets the seed-map criterion:** I applied it as written and said the evidence is weak.

## 4. Runtime and failures

- **First notebook:** it ran without errors, but 75 minutes is over the default 60-minute limit in `entry.py`, so `entry.py` would mark it as failed. Pass a higher `--max-minutes`.
- **Task notebook:** it ran to the end once in development (42 minutes). Its result cells describe that run and say so, and no outcome is taken from them.
- **Plots:** I looked at the first notebook's plots in the executed copy, as a contact sheet. I saw the task plots only from the development run.

**To finish**, allow about two and a half hours:
1. Run `python tools/entry.py all entries/fajardo-valdez-2024 --max-minutes 120`.
2. Update the seven task claims in the record, the task notebook's result cells and the README from that run. Editing the notebook or README means the run has to be repeated (point 3).
3. Run the handover.
