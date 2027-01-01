# Verification report, round 2: Hammer et al. (2015) on ds002424 v1.2.0

Counts come from the claims file (55 claims) and the record's `outcomes` (19 reproduced, 10 partially reproduced, 26 not reproduced). Cell numbers are 0-based, in `reproduce_hammer_2015.ipynb` unless marked "seeds" (`registration_seeds.ipynb`). I read the saved outputs and re-ran nothing.

## 1. Outcomes and assumptions

**I agree with all 55 stated outcomes.** Each follows from the criterion applied to the main analysis, and each matches cell 201.

**The one changed outcome is right.** `fig5-group-differences-other-conditions` is now partially reproduced. One of the three conditions has a cluster: SR-noFB, 233 voxels, p[FWE] = 0.0225 (cells 181 and 192). It is fragile:
- It is lost without sub-57.
- It is lost under seeds +1000 and +2000.

**Assumption flags are consistent.** 33 outcomes have `assumed: true`. They are exactly the 33 that at least one variant in cell 201 changes. Each has a stated deviation and a list of the variants that change it.

**The assumptions are reasonable, with one reservation about the sample.**
- The criteria for `strict` are the paper's own, and the departure from O1(b) is stated.
- However, cell 110 finds no set of 17 among the 20 main-sample ADHD boys with all four means within one standard error of Table 1. The wide sample has 5058 such sets.
- So the paper's ADHD group is probably not contained in the main sample, if its scores were computed the same way.
- The claims file says that Table 1 "can check a sample", and the main ADHD sample does not pass that check.
- Cell 109 says this. The README, the Summary and the record do not. The record says only that the main choice is "the one its text best supports".

**Two "reproduced" outcomes are weaker than the label suggests.**
- **`aprime-reward-main-effect`:** p = 0.047. It fails in `wide` and `table1`, and in 96% of the sets that fit Table 1 (cell 110).
- **`fig3c-mfg-group-difference-without-feedback`:** it holds under 2 of 5 seeds and changes in 5 of 10 variants. The seed rule still makes "reproduced" the right entry.

**Claims file against the paper:** I found no misreading.

## 2. Sentences against outputs

**Conclusions, notes and tables agree.**
- I found no wrong number in the 55 "**Result:" conclusions.
- Apart from the seed values that the notes add, the conclusions and the record's notes say the same thing.
- The README table, the Summary table and the record agree on every outcome and flag.
- The Summary counts (19, 10, 26, 33 and 11) are correct.

**Sentences the outputs do not support, or support only in part:**

| Where | Sentence | Problem |
|---|---|---|
| README, Files | "the analysis, about 27 minutes" | Cell 203 prints 20.6 minutes. |
| README, Files | "under four more registration seeds, about 50 minutes" | Seeds cell 5 prints 38.6 minutes. |
| Cell 115 and the matching note | "Signal loss leaves 58% of the r-AntOFC neighbourhood to search." | Cell 114 prints only the share. In `spmstats.py` that share is the overlap of all boys' first-level masks with the grey matter mask, so the cause is not shown. |
| Record, deviations of both Table 4 claims | "The first-level mask leaves 58% …" and "… 14% … 33% …" | Same problem: the grey matter mask also limits the search. The README's "lie outside the mask" is correct. |
| README, Checks made | "Response times, trial counts and volumes per scan agree with the sidecars." | No comparison is printed for response times. The sidecar says 48 trials per task, and the files have 46 and 47 scored ones (cells 3 and 6). |
| README and Summary, About the dataset | "`ADHD_diagnosis` is an earlier diagnosis reported by the parent" | Cell 7 shows the two discordant boys, but not this definition. |

**One reporting imbalance.**
- The note and conclusion for `hit-rate-three-way-interaction` (cell 78) quote the resampling result that favours the paper (68 to 69%).
- The same cell 110 gives 3.5 to 4.0% for the A-prime Reward effect and 1.0 to 1.5% for A-prime Group by Feedback. It gives 45 to 48% for the A-prime three-way trend.
- None of these three appears under its claim.

**"By eye" statements:** the figures in cell 17 and seeds cell 2 support them. The misplacement of sub-67 under +1000 is milder than that of the other three boys.

**My round-1 reasons:** all 55 are in the record word for word, with my outcomes. The summary of my round-1 work is accurate. The old numbers in those reasons are explained by the responses.

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1. Main sample narrower than O1(b) | Resolved as disclosure (cell 10, README, record). The Table 1 mismatch above remains. |
| 2. Boys dropped for movement | Resolved. sub-57 is in the main sample, sub-12 and sub-57 are in `wide`, and the old sample is kept as `movers`. |
| 3. 1-back regressor | Resolved (cell 11, deviations, question to the authors). |
| 4. Dependence on readings | Resolved (cell 201 and every conclusion). |
| 5. Grown regions | Resolved, stated. |
| 6. Winsorising in 13 boys | Resolved, stated. |
| 7. Reference image | Resolved as disclosure. Only the count of large movements was compared, as the README says. |
| 8. Mask coverage | Resolved, apart from the wording about its cause. |
| 9. Onset check | Resolved. It uses 180 scans and 1 s steps, and the best shift is -1 to 0 s (cell 15). |
| 10. r-SPL "cluster" | Resolved, removed. |
| 11. Reporting gaps | Resolved. |

Two items I could not check in round 1 are also settled: registration overlays and seed sensitivity.

**What remains that bears on a conclusion:**
1. **State the Table 1 mismatch outside cell 109.** The README, the Summary and the sample deviation should say that no 17 of the main ADHD boys fit Table 1. It matters most for the two three-way interactions in behaviour and for the A-prime Reward effect.
2. **Add the resampling share to the `aprime-reward-main-effect` note** (about 4%), and preferably to the other two A-prime claims.
3. **Unresolvable here:** the paper's actual boys, and agreement with SPM8. Both are disclosed.

The run times, the mask wording and the sidecar sentence need correcting but affect no outcome.

## 4. Critical findings

**No finding is rated `critical`**, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

The six data findings name these cells:

| No. | Finding | Severity | Cell | Shown? |
|---|---|---|---|---|
| 1 | Sample not marked | major | 9 | The set counts are shown. That the description file lists two papers is not printed. Rating is right. |
| 2 | K-SADS table, HTTP 500 | major | 5 | Shown. `minor` is also defensible, since the mirror copy with a matching hash is an easy workaround. |
| 3 | K-SADS table not UTF-8 | minor | 5 | Shown. Rating is right. |
| 4 | 139 volumes | minor | 14 | The volume count is shown. The six discarded volumes are in cell 6 and the onset statement is in cell 15. Rating is right. |
| 5 | 1-back block | minor | 6 | Shown. Rating is right. |
| 6 | BL and BR descriptions reversed | minor | 7 | Shown. Rating is right. |

Findings 7 to 10 are questions to the authors and carry no severity.
