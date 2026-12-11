There was one question, and I changed the claims file to answer it.

**dataset-groups-link: changed.** The question is right. The Fig. 1 legend lists 393, 272, 358 and 435 traces under panel n (AG sniffs), but the AG sniff model has "F 1,901". The non-AG model has "F 1,1454", and Supplementary File 1 (sheet Figure 1, rows o to s) gives the same df. With four fixed effects, those df fit 905 AG traces and 1458 non-AG traces. Those are the sums of the panel q list and the panel n list, so the legend has the two lists swapped.
- **Criterion:** it now expects AG sniff counts within 10% of 269, 160, 219 and 257, and reports the counts printed under panel n as a variant.
- **Source:** it now also cites panels o and r and Supplementary File 1.
- **Answer:** I wrote it in `questions/long-2026.yaml` and set `answered: 2026-12-10`.

`python tools/claims_check.py` found 0 problems: 50 claims, 50 quotes, 52 statistical values. Both YAML files parse.

Three things I left alone:
- **`n` fields:** the claims `fig1n-p-ag-sniff-female-activity-lower` and `fig1q-s-non-ag-sniff-no-difference` still list the counts as the legend prints them. No criterion uses them, and the answer says so.
- **Panel p statistic:** Supplementary File 1 gives F(1,901) = 13.08, p = 0.00032 for the panel p AUC interaction. This confirms the file's open note that the legend's "F 1,901 = 7.14, p = 0.0077" for panel p is a copy of panel o. No question raised it.
- **Stale comments:** the header and the `checks` note still say Supplementary File 1 is not under `paper/`. It is there now, as the MOESM4 xlsx.

Nothing is committed or pushed. Untracked dotfiles, `.idea`, `.vscode` and `scripts/` appear in the repository root; I didn't create them and left them alone.
