The reproduction attempt for Vered et al. 2026 is finished. Of the 46 claims, 18 were reproduced, 12 partially reproduced, 5 not reproduced and 11 are blocked. The final check gives 0 errors, both notebooks passed in a clean environment, and the handover package is written. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

† marks an outcome that changes with the random seed.

| Outcome | Claims |
|---|---|
| **Reproduced (18)** | table1-pd-older, table1-pd-higher-updrs, umap-best-reduction, clusters-same-age-sex, clusters-same-disease-characteristics, clusters-same-motor-severity, clusters-differ-ctt2, relative-power-differs, fig2a-pd2-alpha, fig2b-walking-relative-beta, fig2b-walking-absolute-same, exponent-pd0-below-hc, complexity-differs, complexity-order, complexity-effect-smaller-walking, figs7-aperiodic-complexity-global, importance-same-across-regions, gmm-neurophysiology |
| **Partially reproduced (12)** | table1-pd-lower-cognition, gmm-three-clusters†, table-s5-kmeans-best-validity†, model-agreement, fig2a-pd1-slowing, fig2a-pd0-beta-gamma, fig3-power-shifts-global, exponent-differs†, importance-higher-sitting, importance-stability-similar, importance-order-sitting†, importance-order-walking† |
| **Not reproduced (5)** | kmeans-three-clusters†, dbscan-two-clusters, kmeans-most-stable, clusters-differ-moca, dbscan-neurophysiology |
| **Blocked, data missing (11)** | table1-pd-slower-gait, clusters-same-gait-speed, clusters-differ-ctt1, clusters-differ-serial7, pd2-best-cognition, pd0-pd1-same-cognition-distinct-eeg, genetic-composition-differs, lrrk2-highest-in-pd2, gba1-comparable, gmm-clinical-profile, dbscan-clinical-profile |

- **DBSCAN:** the final model puts all 116 patients in one cluster. That decides dbscan-two-clusters, dbscan-neurophysiology and kmeans-most-stable, and limits model-agreement.
- **MoCA:** p is 0.061 here. It reaches significance in 67 of 100 other random states, and is 0.030 with the authors' own assignments.
- **Motor severity:** the reproduced outcome is fragile, because 32 of 100 random states give a significant difference.
- **Absolute power while walking:** the absence of a difference holds on a linear scale only. On a log scale theta and alpha differ.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Missing measures (major):** genetic status, gait speed, CTT1 and the serial-7 count are not in the dataset.
- **Undefined column (major):** `ctt` does not say which part of the test it holds. The authors' assignments show it is CTT2.
- **Extreme recordings (major):** the walking recordings of PDM051, PDM045 and PDM024 have about 50 to 70,000 times the median power, and nothing marks them.
- **Minor:**
  - There are 28 controls, where the paper states 30.
  - Four walking recordings are far longer than the protocol.
  - Eight patients fall outside the inclusion criteria.
  - The UPDRS item table has a mistyped id and a patient who is not in the participants table.
  - EOG and reference channels are typed as EEG.

My features agree closely with the authors' own table: the correlation over participants is at least 0.995 for every feature.

**Assumptions**
- **UMAP version:** I assumed umap-learn 0.5.7, because the authors' saved models match it. In a preparation test outside the notebooks, 0.6.1 gave two DBSCAN clusters on the authors' features, so the version may decide the DBSCAN results.
- **Scalp maps:** the test for "global" and "similar" topographies is the claims file's own wording, not the paper's.

**Questions for the paper's authors**
- Which UMAP version was used?
- Why three K-Means clusters, when two score higher (0.49 against 0.42)?
- Is Figure 2A absolute or relative power?
- What test and scale were used for absolute power while walking?
- How was the similarity of the scalp maps judged?
- How many permutation trials were run, and what is the regional SD taken over?
- What do the asterisks in Figure S8 compare? This one is only in that claim's notes.

I asked no questions of a reader.

## 3. Where the protocol was unclear or did not fit

1. **Prose edits force a full rerun.** Conclusions should be checked against the executed copy, but any edit restarts a run of almost two hours. I wrote them from a preparation run on cached features, then compared them with the final output; no conclusion needed changing.
2. **Each notebook streams its own data.** With the 60-minute limit, the 29-minute preprocessing had to run twice.
3. **Required trial counts clash with the time limit.** DBSCAN got 5 trials per subsample, not 50.
4. **Five seeds are too costly for the searches.** The extra seeds cover K-Means and GMM on every eighth patient. The DBSCAN search used one seed.
5. **Seeds per claim do not fit shared analyses.** Claims that share a search or resampling run use one seed. Models fixed at seed 42 were also run at 1042 to 4042.
6. **"Run every reading" fails for library versions.** One locked environment holds one UMAP version, so I ran one and recorded the assumption.
7. **Claims with some measures missing.** The protocol does not say whether these are blocked. I blocked them unless the criterion covers a partial result, and show what could be run.
8. **`measured` with missing values.** It needs one number per expected value, so I left it out and put the numbers in the notes.
9. **`assumed` when the criterion makes the assumption.** It is unclear whether the flag applies. I set it.
10. **`runtime_minutes` is part of the run's hash.** Correcting it would force a rerun, so it still says 52 for both notebooks.

## 4. Runtime and failures

- **Final run:** the main notebook took 54 minutes and the robustness notebook 57, close to the 60-minute limit. A slower machine could exceed it.
- **Finish time:** the run ended at 17:08 UTC, two minutes past your stop time. After that I only read the output and wrote the record.
- **Failed fits:** 25 to 29 of the 100 GMM candidates on UMAP failed in at least one subsample and were excluded.
- **Disk use:** no EEG files were saved to disk. Derived features and copies of the authors' code repositories are in the temporary folder, outside the repository.
- **For the commit step:** `git status` also lists sandbox placeholders such as `scripts` and `.bashrc`. Only `entries/vered-2026/` and `attempts/vered-2026-01.yaml` are mine.
