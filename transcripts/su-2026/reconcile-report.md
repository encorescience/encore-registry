> **Names changed after this report was written.** The attempt this report calls `su-2026-02` is now `su-2026-03`, and the one it calls `su-2026-01` (dandiset 001893) is now `su-2026-02`. The name `su-2026-01` belongs to the published attempt on dandiset 001950, which was not compared here.

# Reconciliation of `su-2026-02` with `su-2026-01`

The `reconciliation` block is written in `attempts/su-2026-02.yaml`, along with six findings marked `found: on_prompt`. The entry has a new notebook, `earlier_findings.ipynb`. The entry's checks give 0 errors, and all four notebooks pass in a clean environment. Nothing was committed, and no blind outcome, statement, note or notebook was changed.

## 1. Was the author blind?
Yes. The audit's lines are the task prompt's own warning, `git log` on the paper's code repositories, the record's own runner URL, a `git show` that printed nothing, and one directory listing. That listing showed the file name `summaries/su-2026-01.md`, and I found no sign that the file was opened.

## 2. Earlier findings
All ten are still present, and dandiset 001893 is at the same version in both attempts.

| Earlier | Subject | Now | Found by |
|---|---|---|---|
| 1 | 8 spinal cord cells with genotype wt/wt | 27 | this check |
| 2 | Methods' sweep rule not applied in the code | 16 | blind attempt |
| 3 | 32 of 96 cells without a transcriptome | 14 | blind attempt |
| 4 | NeMO collection holds no files itself | 28 | this check |
| 5 | Time constant table lacks 14 cells | 29 | this check |
| 6 | Filter field reads PLACEHOLDER | 30 | this check |
| 7 | Donor with empty fields in `participants.tsv` | 13 | blind attempt |
| 8 | Wrong URL in `datasets.tsv` | 31 | this check |
| 9 | Silhouette score at K = 1 undefined | 21 | blind attempt |
| 10 | 17 sweeps without a bias current | 32 | this check |

The first one matters most. Without those 8 cells, spinal cord against cortex goes from p = 0.0099 to 0.14 without the sweep rule, and from 0.00018 to 0.0079 with it. Spinal cord against cerebellum is no longer significant either way (0.17 and 0.19). I rated this finding `major`.

## 3. New findings
1 to 12, 15, 17 to 20, and 22 to 26.

## 4. Outcomes that changed
No claim that both attempts tested changed outcome. Eleven claims that the earlier attempt left blocked now have a result:

- **Reproduced (10):** `axon-length-and-branching`, `single-neuron-primary-targets`, `markov-renewal-model`, `mapseq-consistent`, `dorsal-ventral-projection-targets`, `retrograde-dorsal-cortex-ventral-spinal`, `pseudospace-graded-genes`, `merfish-pseudospace-dorsal-ventral`, `retroseq-projection-gene-space` and `projection-and-expression-axes`.
- **Partially reproduced (1):** `lc-definition`. I gave no supported outcome, because the count in sub-coeruleus depends on an outline the paper does not give.

The cause is `data_used` for all eleven, with high confidence. This attempt read the paper's files in a public bucket. The earlier one blocked eight claims because the Code Ocean data have no DOI or fixed version. It blocked the other three because it looked only at NeMO, which does not mark the paper's 4,743 nuclei.

## 5. What did not fit in the protocol
- **Pinning rule:** outside data must have a DOI or a commit, and the public bucket has neither. Read strictly, those eleven claims would still be blocked, so the `supports` values rest on the evidence and not on that rule. The protocol should say whether dated folder names are enough.
- **Blocked against tested:** the instructions compare claims "tested by both attempts", but the schema accepts `blocked` as an earlier outcome. I included these claims. No listed cause describes this case exactly.
- **Renamed claims:** ten earlier claims on behaviour, spiking and photometry, all blocked then, have new ids and could not be compared by id.
- **A second earlier attempt:** `docs/pilot-notes/su-2026-01.md` describes an attempt on dandiset 001950 with 39 claims, but there is no record of it in `attempts/`. Its outcomes are not compared here.
- **Severity:** the protocol asks for a severity on findings added here, but this attempt's blind findings predate that rule and have none.
- **Entry metadata:** locking the entry added `python: "3.13"` to `entry.yaml`. The locked packages did not change.
