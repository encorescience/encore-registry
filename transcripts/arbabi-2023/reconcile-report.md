The reconciliation block is written to `attempts/arbabi-2023-02.yaml` and `python tools/entry.py check entries/arbabi-2023` reports 0 errors. Nothing is committed.

**1. Blind.** Yes, `blind: true`. The audit returned four lines and none of them points at arbabi-2023-01. Three are a link to the registry's `docs/pilot-notes.md` in the prompt. The fourth is the author's own GitHub Actions run URL inside the script that wrote the -02 record.

**2. Earlier findings**

| Earlier | Status | Now | Evidence |
|---|---|---|---|
| 1. Human cells are not in 000209 but in 000023 | still_present | 1 | Same cells, same dandisets |
| 2. Methods drop CARM1P1 for the human variance partition, the code does not | still_present | 4 | Same filter and same 244-cell set. The earlier finding says CARM1P1 has 19 cells; its own notes and -02 say 17 |
| 3. Methods replace a term with a random intercept, the code drops it | still_present | 7 (on_prompt) | `earlier_findings.ipynb`: `gsub(V, "1", form_full)` at bb5c0e2 |
| 4. Scala models are REML fits because `REML = FALSE` is passed to `tidy()` | still_present | 8 (on_prompt) | `earlier_findings.ipynb`: lines 256 and 266 of `4a-ephys-analysis-scala.Rmd` |
| 5. Figure 4C scores are 0.81/0.072 in the table, 1.00/0.06 in the text | still_present | 3 | Same sessions and values |
| 6. Ages "9 wks" → P90, "6 wks" → P60 | still_present | 6 | Same mapping. The earlier finding counts 25 cells, -02 counts 15 |
| 7. How were 5.2% and 5.1% computed? | still_present | 5 | Same question, same 4.99% and 5.08% |

Findings 3 and 4 are about the paper's code, so I checked them against the code at the commit the claims file pins. The new notebook `earlier_findings.ipynb` is added to `entry.yaml`. The lock was unchanged, and the entry ran clean twice, all five notebooks passing (the second run after I added cell tags).

**3. New findings.** Number 2 (four files of animal 349020 hold two response series).

**4. Outcomes that changed.** Three claims went from `blocked` (`too_large`) to `reproduced`: fig2f-gouwens-variance-partition, fig4g-gouwens-mixed-models and fig4g-gouwens-fi-slope-trend. I recorded the cause as `error` in the earlier attempt, `supports: reproduced`, confidence medium.
- **Mixed models and f-I slope:** the earlier estimate of 300 min is 4,193 files × 4.29 s, never divided by its 4 workers. This attempt measured 4.35 s per file per process, about 76 min with 4 processes. With 8 processes the extraction took 2603 to 2632 s in my runs. Its betas are within 0.001 of the paper's code output.
- **Variance partition:** the earlier estimate of about 3 hours was likewise not divided by its 8 threads. This attempt read the same values from every file in about 6 minutes.

Confidence is only medium because I could not read the earlier notebooks; the diagnosis rests on the two records.

**5. What did not fit the protocol**
- **Earlier code unavailable.** `earlier-entry/` was empty and the checkout is a shallow clone with a single commit. `git show $c:...` gives only the -02 entry, deepening the clone hung, and the registry's raw files return 404.
- **Correction to earlier finding 4.** It says "the Methods say maximum likelihood", but the paper's text names no estimation method. ML comes from the claims file and from the Berg/Gouwens code. New finding 8 is worded to say this.
- **Dataset version not tested.** Both attempts used the same dataset versions, and all findings still present are about the paper or its code. None of the checks needed a dataset version, so nothing here shows the data changing.
- **Stray files.** `git status` lists untracked `.bashrc`, `.gitconfig`, `scripts` and similar at the repository root. They are character devices created by the sandbox, not files; the commit step should not pick them up.
