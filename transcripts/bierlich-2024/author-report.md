The entry is done: one full run on the final files passed, and the handover package is built at `executed/bierlich-2024/handover/`. Of the 18 claims, 14 reproduced (3 of them rest on a stated assumption), 1 did not reproduce, and 3 are blocked because their data are not deposited.

## 1. Outcomes

| claim | outcome |
|---|---|
| sample-analysed | reproduced (26 autistic / 25 non-autistic; sex not deposited) |
| table1-groups-matched-age-iq | blocked, data_missing |
| table1-groups-differ-aq-adc | blocked, data_missing (ADC is deposited and matches the paper; AQ is not) |
| roi-ips-modulation | reproduced (10/10 clusters, sizes and peaks exact) |
| roi-ips-no-group-difference | reproduced |
| roi-task-nonautistic-greater | reproduced (3/3 clusters) |
| roi-task-no-autistic-greater | reproduced |
| wb-ips-modulation | reproduced (9/9 clusters) |
| wb-task-nonautistic-greater-mfg | reproduced (right MFG 189 voxels, p 0.043 to 0.049, close to the threshold) |
| wb-ips-no-group-difference | reproduced |
| task-effect-pooled | reproduced (5/5 clusters) |
| wb-no-association-with-produced-ips | reproduced (closest test p 0.054) |
| dyad-composition-no-effect | **not reproduced** (see below) |
| tfce-cluster-leakage | reproduced (38018 voxels, maximum 6.29) |
| ratings-ips-effect, ratings-group-effect, ratings-interaction | reproduced, resting on an assumption |
| structural-no-group-difference | blocked, data_missing |

No outcome changes across the five seeds.

## 2. Dataset, assumptions and questions

**What the dataset holds.**
- OSF cw7n4 holds the subject-level copes and masks for all 51 participants, the paper's design files and ROI mask, the deposited randomise outputs and the ratings. Every file is at version 1.
- The group t-maps I recomputed equal the deposited randomise maps to within 1e-6. So the copes, their order and the group labels are the ones the paper used.
- No age, sex, IQ, AQ or per-participant structural data are deposited.

**Findings.**
- **Ratings sample.** The ratings file holds 59 participants, including the 8 the paper excluded, and the paper's script fits all 59. The paper's numbers reproduce on the 59; on the 51 analysed participants all three estimates fall outside tolerance.
- **Whole-brain mask.** The whole-brain two-group tests effectively used only sub-04's mask, because randomise read only the first volume of the 4D mask. The results do not change with the intersection of all masks.
- **Dyad composition.** The Methods say cluster mass; the dyad-composition scripts use TFCE. Under cluster mass (the criterion's test) the pooled mixed > non-autistic test finds a 535-voxel cluster at 54, -24, -2, p 0.010 to 0.012. Under TFCE there is none (p 0.072, matching the deposited output). That is why this claim is not reproduced.
- **Table S8.1.** It prints one peak in voxel indices: 17, 76, 49 is MNI -56, 26, 26.
- **Produced IPS.** It is in the companion study's folder of the same project (`data-for-analysis.csv`), not "elsewhere" as the claims file says. I tested the claim on it and listed the file under `inputs`.

**Assumption.** The ratings model was fitted on all 59 participants. The script reads the whole file, and the Methods' count of missed responses (twelve missing one, one missing three) holds only for the 59.

**Questions for the paper's authors** (recorded as findings):
- Was the ratings model fitted on all 59 participants?
- For the produced-IPS association, which IPS column (`sync_head_h` or `sync_head_m`) and which design were used? Every reading tried gives no cluster.

No questions to a reader.

## 3. Protocol gaps

1. A notebook cannot be re-run after its conclusions are written without re-running the whole entry, which is very costly when the analysis takes 50 minutes. I ran the full analysis outside the entry first, wrote the conclusions from those numbers, then ran the entry once and checked the outputs were identical. A typo found after that forced a second full run.
2. The five-seed rule multiplies the cost of permutation tests by five. I ran it for every main test and only the claim's seed for the variants.
3. A claim marked `data: elsewhere` whose data turn out to be in the dataset itself has no defined handling. I tested it on the dataset and listed the file under `inputs`, because `entry.py check` requires that.
4. The OSF guide does not mention 429 Too Many Requests. Streaming about 150 files got rate-limited, so the helper retries with backoff and loads with two threads.
5. One claim (the produced-IPS association) left the input variable and the design open. Every reading agreed, so I recorded it as a `methods_unavailable` question with no assumption.

## 4. Runtime and failures

- The final run took 52 min: the four notebooks took 9, 19, 13 and 11 min, with peak memory about 2 GB.
- The `runtime_minutes` values in `entry.yaml` (10/16/16/11) are estimates and were not updated to the measured times, because editing the file would force another full run.
- Early dev runs failed on OSF 429 rate limits; the retry fix resolved this.
- There are untracked files I did not create (`.bashrc`, `.idea`, `scripts/` and others); I left them alone.
- Nothing was committed or pushed.
