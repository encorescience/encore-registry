I've built and run the entry for obando-2025 and written the handover. Of 31 claims, 28 reproduced, 2 partially reproduced and 1 is blocked. I did not verify my own work, commit or push.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample-exclusions | reproduced |
| figs3-nondecision-time | reproduced |
| table-s1-accuracy-learning, table-s2-decision-time-learning | reproduced |
| fig3a-learning-curves, fig3b-block2-dt-by-coherence | reproduced |
| fig3e-drift-scales-with-coherence, fig3f-starting-threshold-similar, fig3f-threshold-decreases | reproduced (on the authors' posterior samples) |
| fig3d-evcl-fits-block2-dt, fig4ab-model-threshold-policies | reproduced |
| fig4c-block2-threshold-regression, figs11, figs12, figs14, figs15, ddm-fit-sanity, table-s11-collapsing-bound-dic | reproduced (on the authors' posterior samples and stored fit statistics) |
| table-s6 (3 claims), table-s7-dt-no-interaction | reproduced |
| table-s3, tables-s4-s5 | reproduced |
| figs17, figs18, figs19, figs20 (model) | reproduced |
| figs6-lapses-long-decision-times | partially reproduced, resting on an assumption |
| figs21-decaying-threshold-block2 | partially reproduced |
| figs2-pilot-learning-without-confidence | blocked, `data_missing` |

## 2. What was found

**Dataset.** The project holds the raw data, a combined CSV, the input tables for the drift diffusion model (DDM) fits, the posterior samples of those fits, and the paper's code. All 287 files are at version 1, and the OSF API matches the target list. I rebuilt the trials from the CSV and they match the deposited DDM input table exactly (61,391 rows). The Block 1 estimates carried into Block 2 equal the means of the deposited posterior samples. The paper's code settled every open detail in the claims file except the reading noted under figs6.

**Findings about the data:**
- The Fig. S2 pilot (594 participants, with confidence judgments) is not deposited. The only pilot file has 393 participants, other conditions and no confidence data. Rated major.
- 45 signal-detection trials record response times above the 500 ms limit, and 9 record 0 ms. Minor.
- In the DDM input tables, Block 1 trial 200 is coded as trial 0, so the Block 1 fits treat each participant's last trial as their first. Minor.
- The public files contain each participant's recruitment-platform worker ID. Minor.

**Findings about the paper:**
- The Fig. S15g joint-panel AUCs use the product of two main-effect coefficients in place of the fitted interaction.
- One code cell for Fig. 3D computes the 15% greedy decision time with the 10% parameters. The discount-factor fit uses a different step size from Table S8 and its bounds are ignored.
- The trial row of Table S5 prints the interaction's estimate.

**Assumption.** For figs6, I read the criterion's "lies within 0.05 of [0.5]" as the whole 95% interval inside 0.45 to 0.55. Under that reading the error rates (0.43 to 0.47) are not near chance. The looser reading would give reproduced. I recorded the question for the paper's authors as a `methods_unavailable` finding.

**Questions to a reader:** none.

## 3. Protocol issues

1. The protocol assumes a dataset of recordings. This one also holds the authors' fitted posteriors. HDDM failed to build on Python 3.12 (the locked Python is 3.13), so I tested the posterior claims on the deposited samples, recorded that as a deviation, and checked the samples against their inputs. The protocol does not say whether this is acceptable or should be blocked as `not_runnable`.
2. OSF rate-limited the run (429 errors) after about 200 requests. `docs/archives/osf.md` does not mention this. I added retry with backoff to the helper and compared 20 of the 197 raw files with the CSV, not all of them.
3. The paper's code is inside the dataset, not in a separately linked repository. I treated it as "the code the paper links" and listed no `inputs`.
4. The figs6 criterion's wording was itself ambiguous. The protocol's rules on readings cover the paper's text, not the claims file's wording, so I applied step 1.6 (adopt the better-supported reading as an assumption and show both).
5. Model-only claims have no `data` field in the claims file. I left them at the default.

## 4. Runtime and failures

The session ran from about 00:19 to 01:13 UTC. The notebook takes 4 to 6 minutes; my first local run took 11 minutes because of the OSF rate limiting. `entry.py lock` and `all` pass with 0 errors, and `handover` is written to `executed/obando-2025/handover/`. The HDDM install failed, as noted above; nothing else failed.

The untracked files at the repository root (`.bashrc`, `scripts` and others) are the sandbox's empty placeholders, not mine.
