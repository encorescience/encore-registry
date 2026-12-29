I've written the reconciliation into `attempts/sylwestrak-2022-02.yaml` and added a new notebook, `entries/sylwestrak-2022/earlier_findings.ipynb`, listed in `entry.yaml`. I locked the entry, `tools/entry.py check` reports 0 errors, and all three notebooks run. No line of the blind attempt's record was removed or changed, and its claims file and notebooks are untouched. Nothing is committed.

**1. Blind: yes.** `tools/blind.sh audit` matched only two lines, and neither shows an earlier attempt:
- `author.md:52` is the link to the pilot notes inside the protocol text the author read. The author never opened it.
- `author.md:2430` is the author writing its own `-02` record. It matched because the record contains the registry's runner URL.

The transcripts show no web fetches, and the only GitHub addresses used are the paper's two code repositories, allenCCF and this attempt's own run URL. The id `sylwestrak-2022-01` never appears.

**2. Earlier findings**

| Earlier | What it reported | Status | `now` | How it was settled |
|---|---|---|---|---|
| 1 | Perturbation pulses stored with width, frequency and power 0 | still_present | 1 | Same problem reported by `-02` |
| 2 | 174_20210910 has no pulse tables | still_present | 2 | Same problem reported by `-02` |
| 3 | Region ids need the structure tree; trials table holds cue onsets only | still_present | 5 | `-02` reports both parts (trials part is its finding 4) |
| 4 | Units kept before the ISI filter | still_present | 3 | Same problem reported by `-02` |
| 5 | Table S1 compares at the poke against omitted trials, which have no poke | still_present | 12 | Same problem reported by `-02` |
| 6 | NeMO STARmap collection lists no files | still_present | 6 | Same problem reported by `-02` |
| 7 | Code and legends differ in measure and window | still_present | 13 (on_prompt) | Figure 3 part is `-02` finding 9; Figure 4C TH window checked in the notebook |
| 8 | Stage 5 sessions, empty rewLat, Figure S4 count | still_present | 14 (on_prompt) | 2860-trial part is `-02` finding 10; checked in the notebook: 6 of 20 ChAT and 1 of 12 LHb sessions are stage 5, and `Int-LHb26.mat` has rewLat NaN for all 2524 trials |
| 9 | Questions for the authors | still_present | 15 (on_prompt) | Four of its parts are `-02` findings 7, 11, 8, 10 and 12; checked in the notebook: neither the paper nor the scripts name the multiple comparison test after the Figure 2 ANOVAs or the FDR family of Figure 4C |

**3. New findings in `-02`:** 1 to 12 all trace back to an earlier finding. No blind finding is new.

**4. Outcomes that differ:** three, all photometry. The two attempts' numbers match on each of them.

| Claim | Earlier → this | Cause | Why |
|---|---|---|---|
| fig3c-th-cue-not-reward | partially_reproduced → reproduced | reading | The paper doesn't name the FDR method. `-01` used Benjamini-Hochberg, where L+NoR against NoL+NoR fails (FDR p 0.063). `-02` assumed Prism's two-stage method, where all four light pairs pass. |
| fig3d-tac1-withheld | partially_reproduced → reproduced | reading | Whether the ANOVA has a sphericity correction. ChAT gives p 0.045 uncorrected and 0.098 with Greenhouse-Geisser (epsilon 0.50). In z scores, the values the script exports to Prism, the ChAT effect is present either way (0.012 and 0.036). |
| fig4bc-tac1-ramping-photometry | not_reproduced → partially_reproduced | label | Same numbers in both: Tac1 paired p 0.026, FDR p 0.078. The Tac1 part fails after correction and the three absence parts hold, which fits the protocol's "holds only in part". I set `supports: partially_reproduced`. |

All three diagnoses are marked high confidence. I left `supports` out for the two reading cases.

**5. What did not fit the protocol**
- **`-01` was never verified.** Its record has no `verifications` block, and the only commit touching it is "author (failure)" (run 48206013459). The prompt says both attempts went through verification, so the earlier outcomes I compared against are unverified.
- **`earlier-entry/` was empty and the clone was shallow.** With only one commit in history, the `git log` recipe would have returned the current entry. I deepened the history and filled `earlier-entry/` from commit 9993cfe7. Its photometry notebook is named `photometry_sylwestrak_2022.ipynb`.
- **Composite findings map to one `now`.** Earlier findings 3, 7, 8 and 9 each split across several blind findings, and the schema allows only one pointer. Following the asari-2009 and kim-2022 precedent, I pointed `now` at the on_prompt finding where one was added and named the other blind findings in the note.
- **Findings 7 to 9 are about the paper's photometry repository and the paper, not the dandiset.** "Checked on version 0.260825.0031" therefore means the repository at the same commit both attempts used.
