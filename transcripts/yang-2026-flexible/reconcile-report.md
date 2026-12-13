I've written the reconciliation into `attempts/yang-2026-flexible-02.yaml`. The record check reports 0 errors, and both notebooks ran clean: the main one in 2,342 s, the new `earlier_findings.ipynb` in 74 s. Nothing is committed.

**1. Blind.** Yes, `blind: true`. The audit flagged six lines, and none of them shows the earlier attempt. Four are the protocol's link to the pilot notes, one clones the paper's own code repository, and one is this attempt's own runner URL. When the revision runs listed the `attempts` folder, it held no `yang-2026-flexible-01.yaml`, and the author's report says it saw no earlier results.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | One recording stored under two subjects | still_present | 1 |
| 2 | Four files of subject 636828314 that IPFX can't open | still_present | 3 |
| 3 | No t-type or RNA sample id in the files | still_present (checked here) | 6, `found: on_prompt` |
| 4 | Severity-none record of checks that passed | not_checked (not a problem; pilot-20 stops recording these) | none |
| 5 | Missing IPFX script; meaning of extract_ok | still_present | 4 |
| 6 | Table 2 A_t values depend on how tied ranks are ordered | still_present (checked here) | 7, `found: on_prompt` |
| 7 | Split-half pool depends on a per-cell seed | still_present (checked here) | 8, `found: on_prompt` |

- **Earlier 3:** none of 30 sampled files holds its t-type, t-type id or sample id anywhere in the file.
- **Earlier 4:** I re-ran the counts that need no feature extraction and they are unchanged: 4,435 files, 4,430 joined, and 4,344, 4,139 and 4,422 cells per regime. One difference: this attempt gets a long-pulse k80 of 10, where the earlier attempt and the paper got 11.
- **Earlier 5:** finding 4 doesn't cover the second part, the missing script behind `q3b_primary_null_1000.csv`. I checked it and it still holds: the paper's code at the same commit only reads that file, and none of its 14 code files writes it.
- **Earlier 6:** running the paper's own `q2_anchor.py` unchanged on its published scores gives exactly the earlier numbers: A_t 0.0370, 0.0316 and 0.0106 against the printed 0.0214, 0.0250 and 0.0213.
- **Earlier 7:** the paper's script makes a new seed-0 generator for each cell (line 268). This attempt's main notebook gets 3,598 split cells with seed 0 and 3,256 with the claim's seed.
- The blind author had noticed the issues behind earlier 6 and 7 in its outcome notes but didn't record them as findings, which is why they needed checking here.

**3. New findings.** Findings 2 and 5 of yang-2026-flexible-02 are new: long-square sweeps stopped during the stimulus, and the 83 cells with coarse long squares left out of the paper's long-pulse cohort without saying so.

**4. Outcomes that changed.** Six transcriptomic claims went from blocked to tested:
- fig4ab-rna-tracks-shared-map is now partially_reproduced.
- fig4-alternative-panels, fig4c-joint-excitability-modules, fig4c-kv3-strongest, fig4c-no-module-tracks-rank-range and pvalb-marker-control are now reproduced.

The earlier attempt was blocked only because the NeMO server returned 502 errors or timed out on every request for the count matrix on 2026-11-22; this attempt fetched the same public file. I gave all six `cause: data_used` with high confidence, since no category covers an outside input that was unreachable. For the five reproduced claims I set `supports: reproduced`. I left it out for fig4ab, because its rank-range value (0.095 against 0.083 ± 0.0083) rests on one attempt and on a long-pulse space that keeps 82 cells the paper's join leaves out. wgcna-mobility-within-type is blocked in both attempts.

**5. Where the protocol did not fit**
- `docs/pilot-notes.md` has no sections after pilot-14, so I took the pilot-19 and pilot-20 changes from `docs/protocol.md`. Neither change touches a criterion or an analysis rule.
- Earlier finding 4 is a check that passed, which none of the statuses describe; I used `not_checked` with a note, as other reconciliations have.
- The repository is a shallow clone with one commit, so the `git log`/`git show` recipe returns this attempt's entry, not the earlier one. I used the `earlier-entry/` copy instead.
- The untracked `.bashrc`, `.idea`, `scripts` and similar entries at the repo root are character devices left by the sandbox, not files I created. I left them alone.
