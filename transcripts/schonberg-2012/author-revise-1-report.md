The round-1 revision is finished and **no outcome changed**. The verifier gave the same outcome as the record on all 32 claims: 20 reproduced, 2 partially reproduced, 1 not reproduced and 9 blocked. The entry passes its checks and a clean run (`behaviour.ipynb` 2 minutes, `imaging.ipynb` 54). Nothing is committed or pushed.

## Added at the verifier's request
- **Pump RT (`no-run-effect`):** the effect of run does not come from slow presses. It holds without response times over 5, 3 or 2 s, and on medians (p = 0.035). The conclusion now says the outcome rests on this one variable, and that the paper's exact test was run only for the two counts.
- **Onset timing (F5):** I added a model with onsets at 0 s.
  - 13 of the 20 imaging outcomes would differ, and only 3 of the 33 Table 2 peaks would match, against 24 at -4 s.
  - A new check that uses no result of the paper supports -4 s. Visual cortex responds to cash-outs and explosions at -4 s, but falls below baseline at 0 s.
- **vmPFC against baseline:** the loss with motion regressors is a near miss. The peak keeps its height, but the cluster shrinks from 431 to 282 voxels.
- **vmPFC at explosions:** signal loss is not the cause, as every participant has full coverage there.

## Corrected
- "Every model gives the same outcome" now says which models it covers.
- Two misleading labels are fixed.
- The NeuroSynth conclusion now says the result does not show an association with "losses".
- The search for balloon colour now covers all 1340 files of the original deposit, not one participant's.

## For round 2 to look at
- **Single participants matter:** I also fitted the group without sub-08 (lost frontal signal) and without sub-15 (motion of 2.06 mm). Four reproduced claims would be weaker without one or both:

| Claim | Without sub-08 | Without sub-15 |
|---|---|---|
| `fig3a-temporal-decrease` | partially reproduced | partially reproduced |
| `vmpfc-decrease-vs-baseline` | not reproduced | reproduced |
| `cash-parametric` | reproduced | partially reproduced |
| `fig4b-cash-rt` | reproduced | partially reproduced |

- **Timing is not marked as an assumption:** the claims file says to settle it from the data. The verifier may see this differently.
- **A slip in the report:** it gives 0.93 as the smallest corrected p for vmPFC at explosions in any model. The notebook shows 0.58 with motion regressors, and my response says so.

## Not done
- **Exploding press as a separate pump event (F1a):** it cannot be run, because the dataset has one event for both. It is named as an untested possible cause.
- **Imaging without the slowest response times:** no model was refitted this way, and the notebook says so.
- **Questions for a reader:** none, as the verifier found no misreading of the paper.
- **Repository unit tests:** `pytest` is not installed here. The record does validate against its schema.
