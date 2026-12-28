I've added the `reconciliation` block and six new findings to `attempts/calvigioni-2023-02.yaml`, and the new notebook `entries/calvigioni-2023/earlier_findings.ipynb` to `entry.yaml`. Both notebooks ran cleanly (the main one in 1156 s, the new one in 120 s) and `entry.py check` reports 0 errors. Nothing is committed.

**(1) Blind: yes.** The audit lines point only at the registry README, the pilot-notes link, the clone of the paper's code, the author's own record, and the dataset version the paper cites (0.230417.1502). None of these is an earlier attempt. In the revision runs, the listing of `attempts/` shows only `calvigioni-2023-02.yaml` and `goncalves-2013-01.yaml`. The author's report says it saw no earlier attempt.

**(2) Earlier findings**

| Earlier | Topic | Status | Now |
|---|---|---|---|
| 1 | Genotype labels of 216300 and 216301 | still_present | 1 |
| 2 | Sex labelled F for 10 mice | still_present | 3 |
| 3 | Four mice with no mPFC units | still_present | 8 |
| 4 | opto_power is 0; light power far below 6 mW | still_present | 4 |
| 5 | Undescribed blocks, odd trial counts | still_present | 6 |
| 6 | opto_pulse_ts has no unit, values ×11,574.1 | still_present (checked) | 15 |
| 7 | Extra tone events | still_present (checked) | 16 |
| 8 | airpuff_duration 20 ms against 50 ms | still_present (checked) | 17 |
| 9 | Stimulation site 'LHA' in all files | still_present (checked) | 18 |
| 10 | 'LFP saturation' period silences block 3 of 147463 | still_present (checked) | 19 |
| 11 | GLM period in the code | still_present | 10 |
| 12 | Code's GLM outputs omit units its rules select | still_present | 9 |
| 13 | Question on GLM period and saturation series | still_present | 10 |
| 14 | Question on response latency | still_present | 12 |
| 15 | Patch-seq type codes not mapped | still_present | 13 |
| 16 | Pupil data missing | still_present | 2 |
| 17 | Supplementary Table 6 mouse counts | still_present | 8 |
| 18 | Clustering quality control | still_present (checked) | 20 |
| 19 | No curation label; eye_area trace | still_present | 7 |

Nothing was fixed. The processed files are the same assets in both versions, so this was expected. Findings 15 to 20 were added with `found: on_prompt`. The checks turned up two things the earlier statements did not say:
- **Finding 7:** most of the extra tone events do fall at trial starts, in blocks 5 to 12, which those three files mark as tone trials. Only 151 events (101 in 268951, 50 in 273858) fall at no trial start.
- **Finding 9:** every file describes the stimulation as targeting Vglut2 neurons, including the Npy, Esr1 and control mice. I rated it major.

**(3) New findings in calvigioni-2023-02:** 5, 11 and 14.

**(4) Outcomes that changed**

| Claim | Earlier → now | Cause | Supports | Confidence |
|---|---|---|---|---|
| code-outputs-link | partially_reproduced → not_reproduced | reading | partially_reproduced | high |
| fig4g-glm-units | reproduced → not_reproduced | reading | reproduced | high |
| fig4h-opto-clusters | partially_reproduced → reproduced | label | left out | high |
| fig4i-activity-modes | reproduced → partially_reproduced | reading | reproduced | high |
| fig2d-markers | blocked → partially_reproduced | reading | left out | medium |

- **code-outputs-link and fig4g-glm-units:** the earlier attempt fitted the GLM over blocks 1 to 4, this one over the whole session.
  - Over the whole session both attempts get 2,195 units.
  - Over blocks 1 to 4 the earlier attempt got 1,995, and matched the code's own fitted-unit lists exactly in 18 of 25 sessions. That is why the evidence favours blocks 1 to 4.
- **fig4h-opto-clusters:** both attempts found two clusters that meet the 90% rule, and both kept too many units (1,995 and 2,189 against 1,770 ± 177). The earlier attempt let the unit count make the outcome partial; this one, with its verifier, did not.
- **fig4i-activity-modes:** the attempts trained the 'state' mode on different samples. The earlier one used each trial's baseline rate, as the paper's code does; this one used time bins of the trial averages.
  - I ran a small check on all 4,159 units: the trial-based axis gives no overlap between blocks, and the time-bin axis gives one overlapping pair.
- **fig2d-markers:** the deposit names the cell types only by number. The earlier attempt would not assume a mapping and blocked the claim. This one assumed the numbers follow the paper's order of types.

**(5) What did not fit**
- **Pilot notes:** `docs/pilot-notes.md` has a heading for pilot-14 only, nothing for pilot-15 to pilot-20. I took those changes from `docs/protocol.md` and `tools/entry.py`. They change how findings are recorded, not how claims are tested, so none explains a changed outcome.
- **Git history:** the repository has a single commit, so `git show $c:...` returns the current entry. I used `earlier-entry/` for the earlier code. That copy holds no executed outputs, so the earlier numbers come from its record.
- **One pointer per finding:** earlier findings 13, 16, 17 and 19 each cover two problems, but `now` can name only one new finding. The notes say where the other part went, or that the new attempt does not report it.
