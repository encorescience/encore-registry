I finished steps 1 to 6 of the Author protocol and ran `handover`. Of the 29 claims, 13 were tested and 16 are blocked. The entry passes `check`, and a clean `all` run passed: the notebook took 28 minutes, with 1.5 GB peak memory per worker. The quote checker found 0 problems in the claims file. I verified nothing myself, as the protocol asks, and committed nothing.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| code-db-link (link claim I added) | reproduced | 679/679 sessions matched; 98.8% of the code's visually selective units are also selected here |
| dataset-scale | reproduced | 679 sessions, 13 monkeys, 883.4 h, 4.56 M fixations during presentations |
| areas-per-monkey | not reproduced | CIT 9 and AIT 8 monkeys, paper says 8 and 7; V4, V1, V2 and PIT match |
| presentation-design | reproduced | 418 sessions with 1.5-s presentations, 487 with 16×16 dva images |
| fig1cde-eye-movements | reproduced | fixation 275.8±48.5 ms, saccade 49.7±4.7 ms, 5.42±0.93 dva |
| fig1g-fr-follows-presentation | partially reproduced | rates rise after onset in all 6 areas, but the full criterion holds in only 2 |
| fig3b-visually-selective | reproduced | 26,261/63,734 (41.2%); with the code's unit rule 27,024/66,745 |
| fig3c-gaze-specific | reproduced | 96.4% higher for return fixations, 66.1% significantly |
| fig3e-example-neuron | reproduced | 0.562 / 0.281 / 0.594 / 0.341 (plain pairs); all within tolerance under all five seeds |
| fig3h-gaze-specific-dynamics | reproduced | holds in every area |
| ed2a-within-between | reproduced | holds with areas pooled; between-presentation pairs fail in PIT only |
| ed2bc-zeroth-vs-nonzeroth | partially reproduced | same-image r is 0.272 against 0.35; the other three values and both tests hold |
| fig4a-spatial-precision | partially reproduced | in V1 and PIT the 0.5-dva value is highest, by less than the bootstrap m.a.d. |
| Face claims (fig2b ×3, fig2e ×2, ed1, fig5f), fig4c, fig5ab, fig5c, fig5hi | blocked: `other` | not implemented within the time limit |
| fig6b, fig6d, fig6f, fig7d, ed9b | blocked: `not_runnable` | ViT-large features (about 200 GB cache per the code's README) on 4 CPUs; not attempted |

## 2. Dataset, assumptions, questions

- **Pinned version:** 0.240501.1912. The paper cites no version, and all five published versions have the same 2,037 assets and the same byte count.
- **Contents:** each session has three files: spike rasters, a file with presentations, trials and fixations, and the raw eye traces. The raw eye traces were not needed, and nothing was downloaded to disk.
- **Findings about the data:**
  - Major: the raster files have no electrode, array or region metadata, and their descriptions read "TODO". Unit regions exist only in the code's `db/` tables.
  - Minor: session names differ from the paper's code. 19 sessions can only be matched to the code's names by time order.
  - Minor: some fixation positions lie thousands of dva off screen, giving 877 saccades over 100 dva.
  - Minor: presentation positions have no unit, and the images are not in the dandiset (they are on OSF).
- **Finding about the paper:** its own code's tables give 9 CIT and 8 AIT monkeys, not the 8 and 7 the paper states (`code_mismatch`).
- **Clock check:** neither check passed in 12 sessions, so the shared clock is not established there. They are named in the README.
- **Outside input:** the code's `db/` tables at commit 8b0c4af.
- **Deviations:**
  - 1,000 permutations per unit instead of 10,000.
  - Latencies are the code's precomputed table (reading b); I did not re-estimate them (reading a).
  - One pass over all sessions, seeded per session from the fig3b claim's seed.
- No outcome rests on an assumption. I wrote no questions for the paper's authors and asked no reader.

## 3. Protocol gaps

1. The seed rule expects one generator per claim section. A single pass over the sessions serves several claims here, so I used `default_rng([fig3b seed, session index])` and recorded it as a deviation.
2. Running costly permutation tests under five seeds would have multiplied the runtime by five. The extra seeds re-draw the pairs and use a t-test P instead; the permutations ran under the claim's seed only.
3. There is no `blocked_by` reason for "not implemented in time". `too_large` applies only when the computation is the limit, so I used `other` and explained it.
4. The protocol says the author adds link claims, and that dependent claims list them in `depends_on`. It also says only reader runs write the claims file. I added `code-db-link` and its `depends_on` entries to five claims.
5. The entry check that forbids reading figures (`Image.open`/`imread`) would also block reading the face-ROI PNG masks, which are data inputs. This is one reason the face claims were not attempted.
6. There is no clock-check recipe for continuous free viewing. I used two checks: the rate rising after image onset, and self-consistency rising after fixation onset.
7. Some criteria have no partial rule (fig1g, ed2bc). I used `partially_reproduced` and said why in the notes.
8. `not_runnable` asks to "say what was tried". I did not try the model, so I said so, citing the code README's 200 GB estimate.
9. The prompt says the run started at 02:05, but `date -u` read 02:15 at my first call. I timed the run from `date -u`.

## 4. Runtime and failures

The work ran from about 02:15 to 04:07 UTC. That includes two full 26 to 28-minute notebook runs and one development pass. Nothing failed; the network retry path was never triggered.

The dev environment's working directory contained untracked dotfiles (`.bashrc`, `.vscode` and so on) that I did not create, and I left them alone.
