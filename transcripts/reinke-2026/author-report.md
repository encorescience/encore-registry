The attempt is finished: of the paper's 57 claims, 31 are reproduced, 19 partially reproduced, 6 not reproduced and 1 blocked. The link claim I added is also reproduced. The entry passes its checks, the final locked run passed, and the handover package is built. I have not verified my own work.

## 1. Outcomes
Outcomes come from the raw recordings, which I preprocessed again. Two comparisons sit beside every claim:

| Basis | Reproduced | Partial | Not |
|---|---|---|---|
| **Raw recordings, claims file's handedness rule (recorded)** | 31 | 19 | 6 |
| Raw recordings, paper's group sizes | 35 | 16 | 5 |
| Authors' own amplitudes, paper's group sizes | 56 | 0 | 0 |

| Outcome | Claims |
|---|---|
| Reproduced | `link-osf-participants` (added), `fig1-typical-most-common`, `fig1-no-group-difference`, `fig1-faces-mixed-male-residual`, `fig1-no-other-group-above-chance`, `fig2-tfs-most-common`, `fig2-crowding-common`, `fig2-rtfs-not-rarest`, `fig2-two-reversals-not-rarer`, `disc-language-faces-same-hemisphere`, `disc-emotional-faces-left`, `fig3-two-handedness-no-difference`, `fig3-tfs-share-two-handedness`, `table1-left-no-pattern-difference`, `table1-right-rtfs-rarer`, `fig4-three-handedness-no-difference`, `table2-left-no-pattern-difference`, `table2-right-rtfs-rarer`, `fig5-sex-no-difference`, `fig5-shares-by-sex`, `table3-females-pattern-difference`, `table3-males-pattern-difference`, `fig6-males-handedness-no-difference`, `fig6-males-tfs-by-handedness`, `table4-mixed-females-tfs-over-rtfs`, `table4-other-groups-no-pattern-difference`, `fig7-language-reversal-most-common-1rfs`, `fig7-males-eight-patterns-no-difference`, `supa-p1-handedness-no-difference`, `supb-p2p-words-no-lateralization`, `supb-mean-faces-reversal`, `supb-mean-mixed-males-unchanged` |
| Partially reproduced | `fig1-words-typical-two-groups`, `disc-atypical-majority-groups`, `fig2-pattern-distribution`, `disc-faces-emotional-faces-same-hemisphere`, `fig4-tfs-share-three-handedness`, `fig4-rtfs-least-common`, `table2-mixed-tfs-over-rtfs`, `disc-right-handers-model-order`, `fig6-mixed-females-tfs`, `fig6-males-2rfs-most-common`, `table4-right-males-tfs-over-rtfs`, `fig7-males-2rfs-left-crowding`, `fig7-females-2rfs-left-crowding`, `fig7-females-eight-patterns-residuals`, `supa-p1-right-handers-right`, `supa-p1-pattern-distribution`, `supb-p2p-pattern-distribution`, `supb-mean-pattern-distribution`, `supb-tfs-reduced-by-group` |
| Not reproduced | `fig1-emotional-faces-female-residuals`, `fig1-words-no-residual`, `fig6-females-handedness-difference`, `fig7-females-eight-patterns-difference`, `supa-p1-mixed-females-emotional-faces`, `supa-p1-males-all-right` |
| Blocked (`data_missing`) | `task-compliance` |

- **Overall picture:** it returns from the raw data. My amplitudes correlate at 0.96 to 0.99 with the authors', and 85 of 98 participants keep the same pattern.
- **Small groups:** many results on groups of 10 to 22 people are fragile, because one or two participants decide them. Outcomes that change with the random seed are flagged `seed_sensitive`.

## 2. Dataset, assumptions and questions
**Findings about the data**
- **Critical:** the README swaps the sex of the open-mouth happy faces (codes 113/213 and 123/223). Target counts and the brain response to targets both show it.
- **Major:** there are no key presses.
- **Major:** there are no EHI (handedness) scores, and age, weight and height are empty.
- **Minor:**
  - The sub-044 emotions recording is deposited twice.
  - sub-099 has 29 channels at 1000 Hz.
  - The sub-071 faces recording has 144 of 160 stimuli.
  - Every event is listed twice.
  - The "raw" recordings are already filtered.

**Assumption.** All 56 tested findings are marked `assumed`. The authors chose ICA components and corrected peaks partly by hand, and I ran only the automatic part. Of the 16 readings I ran, the main one is closest to the authors' own amplitudes.

**Questions for the paper's authors**
1. Which ICA components were removed by hand?
2. How were the peaks corrected?
3. Which trials entered the averages?
4. Which rejection rule was used?

**Question for a reader.** The claims file puts EHI scores of exactly ±60 in the mixed group, which contradicts the paper's group sizes. It affects three participants and changes 6 outcomes. I tested the file's rule as written.

**Missing dataset link.** The paper should also be listed on **OSF:g74vq**, which holds its EHI scores and amplitudes.

## 3. Protocol points
1. **Is the authors' OSF project a dataset of the paper or outside data?** The claims file and step 1.4 point different ways. I used it for EHI scores, the link claim, comparison, and to identify the excluded participant. I left each claim's `data` field unchanged.
2. **A claims-file rule that contradicts the group sizes in the same file.** The protocol doesn't cover this. I applied the rule, showed the alternative and asked. I had already seen the effect on the authors' amplitudes, but not on the raw data.
3. **Preprocessing shared by all claims has no seed rule.** I used the seed of the first claim that rests on it.
4. **Five seeds for a whole preprocessing pipeline take most of the runtime.** I ran them for the main reading only.
5. **It is unclear whether a cited study's preprint counts as "the paper" for method details.** I used it and listed it under `inputs`.
6. **The `critical` example "one recording deposited as two" doesn't fit an evident duplicate.** I rated the sub-044 case minor.
7. **There is no schema for questions files.** I followed `questions/README.md`.

## 4. Runtime and failures
- The final run took 28 minutes on 4 CPUs. Two complete runs gave identical claim outputs.
- One earlier run hit the 1-hour command limit because of thread oversubscription, which I fixed. A background job was also lost and rerun.
- Nothing is committed. New or changed files are `entries/reinke-2026/`, `attempts/reinke-2026-01.yaml`, `questions/reinke-2026.yaml` and `claims/reinke-2026.yaml` (only the link claim and `depends_on` lines).
- `git status` also lists `scripts` and several dotfiles. `scripts` is an empty sandbox placeholder and the dotfiles look the same, so none of them should be committed.
