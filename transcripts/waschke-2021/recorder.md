# waschke-2021 · recorder · run 52795157466

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py waschke-2021; ls transcripts/waschke-2021 summaries | tail -n 40; wc attempts/waschke-2021-01.yaml claims/waschke-2021.yaml transcripts/waschke-2021/*.md; grep -n -A40 ds004010 targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cat attempts/waschke-2021-01.yaml
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24893af-3300-4a50-b395-0a9986a68f6c/tool-results/bm9dpmk5j.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (119KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24893af-3300-4a50-b395-0a9986a68f6c/tool-results/bq1sph2u0.txt

Preview (first 2KB):
schema_version: 3
id: waschke-2021-01
datasets:
- archive: openneuro
  id: ds004010
  version: 1.0.0
  doi: 10.18112/openneuro.ds004010.v1.0.0
  relation: primary
paper: doi:10.7554/elife.70068
date: '2026-12-30'
entry: waschke-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/waschke-2021.yaml
```

```
<persisted-output>
Output too large (67.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24893af-3300-4a50-b395-0a9986a68f6c/tool-results/blc9ie5ag.txt

Preview (first 2KB):
# Claims for Waschke, Donoghue, Fiedler, Smith, Garrett, Voytek & Obleser (2021), eLife,
# doi:10.7554/elife.70068, "Modality-specific tracking of attention and sensory statistics in the
# human electrophysiological spectral exponent".
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data were looked at.
#
# TEXT READ. The full text as served by PubMed Central (PMC8585481, open access JATS): main text,
# Materials and methods, all figure and figure supplement legends; and Supplementary files 1 and 2
# (mixed model tables for electrodes Cz and Oz). No PDF was supplied, so the figures themselves were
# not seen; what only a figure shows is named as open below.
#
# CODE READ. The paper's Data availability names https://osf.io/wyzrg/, whose parent project is
# OSF xchkq ("MAVIS"). Its code component is OSF 75tqe, which has no commits; every file is at version
# 1. Read: MAVIS_fooof_EEG.py (OSF xejsq, 2021-11-18), and in OSF xf8rk
# MAVIS_reproduce_EEG_tracking_results.m (2021-11-18; "the main script" below), MAVIS_run_model.m,
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/waschke-2021/author-report.md; for f in $(ls transcripts/waschke-2021/*-report.md | grep -v author-report); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (42.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24893af-3300-4a50-b395-0a9986a68f6c/tool-results/bx1hozpxd.txt

Preview (first 2KB):
# Waschke et al. (2021) on ds004010: author run finished

The clean-environment run passed, `entry.py check` gives 0 errors, and the handover package is built. Of 38 claims (37 from the paper plus one link check I added), 15 are reproduced, 7 partially, 12 not reproduced and 4 blocked. I committed nothing and did not verify my own work.

## 1. Outcomes

† rests on an assumption, ‡ depends on the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| link-osf-trials (added) | Reproduced | all 24 participants, every trial |
| fig1b propofol, fig1b ketamine, fig1a, fig1s2 | Blocked, data missing | recordings have restricted access |
| fig2c visual more accurate | Reproduced | 73.2% against 70.4% |
| fig3b attention main effect † | Reproduced | F(1,92) = 12.57 (paper 12.98) |
| fig3b attention x region † | Reproduced | p = 0.046; 0.060 in the other form of the test |
| fig3b occipital † | Reproduced | d = 0.94 (paper 1.52) |
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24893af-3300-4a50-b395-0a9986a68f6c/tool-results/bm9dpmk5j.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 553 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24893af-3300-4a50-b395-0a9986a68f6c/tool-results/bx1hozpxd.txt"
}
```

```
1	# Waschke et al. (2021) on ds004010: author run finished
2	
3	The clean-environment run passed, `entry.py check` gives 0 errors, and the handover package is built. Of 38 claims (37 from the paper plus one link check I added), 15 are reproduced, 7 partially, 12 not reproduced and 4 blocked. I committed nothing and did not verify my own work.
4	
5	## 1. Outcomes
6	
7	† rests on an assumption, ‡ depends on the random seed.
8	
9	| Claim | Outcome | Main numbers |
10	|---|---|---|
11	| link-osf-trials (added) | Reproduced | all 24 participants, every trial |
12	| fig1b propofol, fig1b ketamine, fig1a, fig1s2 | Blocked, data missing | recordings have restricted access |
13	| fig2c visual more accurate | Reproduced | 73.2% against 70.4% |
14	| fig3b attention main effect † | Reproduced | F(1,92) = 12.57 (paper 12.98) |
15	| fig3b attention x region † | Reproduced | p = 0.046; 0.060 in the other form of the test |
16	| fig3b occipital † | Reproduced | d = 0.94 (paper 1.52) |
17	| fig3b central † | Partial | right direction, p = 0.21 |
18	| fig3a clusters †‡ | Not reproduced | central p = 0.061 (0.047 to 0.074 over seeds), no occipital cluster |
19	| fig4a auditory electrodes † | Not reproduced | largest t 3.06, corrected p = 0.14 |
20	| fig4a visual electrodes † | Not reproduced | largest t 2.96, corrected p = 0.20 |
[... 462 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/waschke-2021-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: waschke-2021-01
3	datasets:
4	- archive: openneuro
5	  id: ds004010
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004010.v1.0.0
8	  relation: primary
9	paper: doi:10.7554/elife.70068
10	date: '2026-12-30'
11	entry: waschke-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1687 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/waschke-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Waschke, Donoghue, Fiedler, Smith, Garrett, Voytek & Obleser (2021), eLife,
2	# doi:10.7554/elife.70068, "Modality-specific tracking of attention and sensory statistics in the
3	# human electrophysiological spectral exponent".
4	#
5	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
6	# Actions"), 2026-12-30, protocol as stated in docs/protocol.md. No data were looked at.
7	#
8	# TEXT READ. The full text as served by PubMed Central (PMC8585481, open access JATS): main text,
9	# Materials and methods, all figure and figure supplement legends; and Supplementary files 1 and 2
10	# (mixed model tables for electrodes Cz and Oz). No PDF was supplied, so the figures themselves were
11	# not seen; what only a figure shows is named as open below.
12	#
13	# CODE READ. The paper's Data availability names https://osf.io/wyzrg/, whose parent project is
14	# OSF xchkq ("MAVIS"). Its code component is OSF 75tqe, which has no commits; every file is at version
15	# 1. Read: MAVIS_fooof_EEG.py (OSF xejsq, 2021-11-18), and in OSF xf8rk
16	# MAVIS_reproduce_EEG_tracking_results.m (2021-11-18; "the main script" below), MAVIS_run_model.m,
17	# MAVIS_prepare_table.m and MAVIS_run_PLS.m (2021-11-22). They hold the spectral parameterization, the
18	# attention and tracking statistics, the model comparisons and the PLS. They do not hold the
19	# preprocessing, the computation of the spectra, the ERP tests, the temporal response functions, the
20	# stimulus parameterization or the anaesthesia analysis. The project's data components (Stimuli
[... 1107 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any('ds004010' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(p,json.dumps(o,indent=1)[:2500])
        for k,v in o.items():
            if 'ds004010' in k: print(p,k,json.dumps(v)[:2500])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])
E
grep -rl ds004010 targets docs | head; sed -n 1,60p tools/readme_row.py; git status --short
for f in $(ls -t summaries/*.md | head -3) summaries/abramson-2023-01.md summaries/aksenov-2026-01.md summaries/aimon-2019-01.md; do echo "== $f"; cat $f; done
grep -ln "OPENNEURO\|OpenNeuro" docs/pilot-notes/*.md | head
```

```
<class 'dict'> ['schema_version', 'generated', 'source']
targets/openneuro.json
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def w(o):
    if isinstance(o,dict):
        if any('ds004010' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o)[:2500])
        for k,v in o.items():
            if 'ds004010' in k: print(k,json.dumps(v)[:2500])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
d=json.load(open('targets/dandisets.json'))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in d.items()}); print('catalystneuro' in open('targets/openneuro.json').read())
E
cat docs/pilot-notes/anjum-2024-01.md; head -30 docs/pilot-notes/liebherr-2021-01.md; grep -h -A3 -i "converted by" docs/pilot-notes/*.md | head -8; ls -la scripts; ls transcripts/waschke-2021 | grep -v md
grep -n -i "minutes\|min \|background" transcripts/waschke-2021/author-revise-*-report.md
```

```
{"id": "ds004010", "name": "MAVIS", "url": "https://openneuro.org/datasets/ds004010/versions/1.0.0", "doi": "10.18112/openneuro.ds004010.v1.0.0", "published_version": "1.0.0", "git_commit": "33ec7c45a66e485ce10030fd53409340eefe47ec", "versions": 1, "latest": true, "published": "2022-01-11", "license": "CC0", "bids_version": "1.2.0", "modalities": ["eeg"], "subjects": 24, "sessions": [], "tasks": ["MAVIS"], "asset_count": 102, "size_gb": 24.8449, "snapshot_size_gb": 24.8449, "data_standards": ["BIDS", "EEGLAB"], "validation": {"errors": 1, "warnings": 459, "codes": ["JSON_KEY_RECOMMENDED", "SIDECAR_KEY_RECOMMENDED", "SIDECAR_WITHOUT_DATAFILE", "TSV_ADDITIONAL_COLUMNS_UNDEFINED"]}, "events": 24, "derivatives": [], "layout": {"CHANGES": {"files": 1, "size": 38}, "README": {"files": 1, "size": 299}, "channels.tsv": {"files": 24, "size": 22608}, "dataset_description.json": {"files": 1, "size": 769}, "eeg.json": {"files": 24, "size": 21784}, "eeg.set": {"files": 24, "size": 24840437856}, "events.json": {"files": 1, "size": 4770}, "events.tsv": {"files": 24, "size": 4374589}, "participants.json": {"files": 1, "size": 473}, "participants.tsv": {"files": 1, "size": 470}}, "files": [{"path": "CHANGES", "size": 38, "id": "54a2e91632e1a3c3666d18c337f1cee3b44922db", "git_sha1": "54a2e91632e1a3c3666d18c337f1cee3b44922db"}, {"path": "README", "size": 299, "id": "62f6fb40194ec0dda7df08c3eaff42e5757f01bf", "git_sha1": "62f6fb40194ec0dda7df08c3eaff42e5757f01bf"}, {"path": "dataset_description.json", "size": 769, "id": "eef88a033e05f8f0be7a23a2f5e6022f85302097", "git_sha1": "eef88a033e05f8f0be7a23a2f5e6022f85302097"}, {"path": "participants.json", "size": 473, "id": "b62359bafe1e283d01fd8840841d4ccc37e49dcd", "git_sha1": "b62359bafe1e283d01fd8840841d4ccc37e49dcd"}, {"path": "participants.tsv", "size": 470, "id": "337440ae25efc9070ef9b7b4eab3ae2968890c82", "git_sha1": "337440ae25efc9070ef9b7b4eab3ae2968890c82"}, {"path": "task-MultisensoryDetectionTask_events.json", "size": 4770, "id":
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import textwrap,re
P=["""Three claims reproduced on the dataset, none partially, none not reproduced and four blocked for missing data; the 30 claims that also use the authors' files on OSF (`with_inputs`) are counted apart, with 19 reproduced, six partially and five not reproduced. The link claims `link-osf-trials` and `link-osf-epochs`, which the author added to show that those files describe the dataset's trials and recordings, are left out of these counts and reproduced; the thresholds of the second were written after its fit had been seen. Thirteen outcomes rest on an assumption and two are marked seed sensitive. The first verification round agreed with 35 of the 38 outcomes then recorded and differed on `fig3b-attention-roi-interaction` and `fig4s4-backward-model-visual-only`, which it gave as partially reproduced where the record had reproduced, and on `fig4s1-erps-do-not-track-exponents`, which it gave as reproduced where the record had not reproduced; the author kept all three. The second round agreed with all 39, some with reservations, and nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Waschke, Donoghue, Fiedler, Smith, Garrett, Voytek and Obleser, "Modality-specific tracking of attention and sensory statistics in the human electrophysiological spectral exponent" (eLife, doi:10.7554/elife.70068), records EEG in 24 participants who detect targets in auditory or visual noise, and reports that the EEG spectral exponent rises under propofol and falls under ketamine, that it is lower under visual than under auditory attention, most at occipital electrodes, that it follows the spectral exponent of the sounds at central and of the visual stimuli at occipital electrodes, and that this tracking goes with performance. The claims were written from the full text, the two supplementary tables and the authors' code, without the figure images. The four anaesthesia claims could not be tested, as they use another dataset (Zenodo 806176) whose files are under restricted access; all the others could.""",
"""Round 1 found that the authors' cleaned epochs, spectra and spectral fits are public on OSF and that the notebook neither used nor mentioned them. The analysis had cleaned the recordings with ICLabel, and its exponents correlated with the authors' at a median of 0.44 over participants; started from their epochs it reaches 0.95, and ten outcomes changed, eight of them to reproduced and two from not to partially reproduced. The attention effect is now d = 1.45 at occipital and 0.54 at central electrodes, against 1.52 and 0.54 in the paper, and all four auditory and all three visual tracking electrodes are significant, where with ICLabel's cleaning or none no electrode is. `fig3a-attention-clusters` is not reproduced (p = 0.073 and 0.202) but fragile, as both clusters pass with voltage. `fig4b-auditory-attention-improves-tracking` is not reproduced at the 0.5 Hz resolution the Methods state (p = 0.125 and 0.119 in the two readings), while the authors' own exponents, made at 0.25 Hz, give 0.026; the record says that this outcome and the partial one of `fig4s2-parameterization-fit` (lowest R2 0.837 against 0.84) are no evidence against the paper. `fig4s1-erps-do-not-track-exponents` fails at p = 0.049 under the claim's seed and would be reproduced under three of the five seeds. The two other failures concern alpha power: it explains visual stimulus exponents better at 29 or 17 electrodes, not one, also in the authors' own fits (32 and 15), and its attention effect correlates with that of the exponent at Pz, FT8 and P2, which depends on small differences between fits and on the alpha range. `fig5a-pls-latent-variable` is reproduced by the paper's test only (p = 0.027), which rests on the assumption that each permuted solution is rotated to the original one; without the rotation p is 0.21, and with it 82% of 400 data sets with unrelated behaviour have p below 0.05, so the four claims on tracking and performance carry almost no evidence either way. Round 2 found sentences the outputs did not support, among them that two failures come from the EEG side, and that the toolbox version read for the rotation refuses the setting in the authors' script; in reply the sentences were corrected and a toolbox from a co-author's group that accepts the setting was found, which rotates in the same way, and no outcome changed. The toolbox itself was not run, as it needs MATLAB. The author asked a reader no questions. The notebook took 36.5 minutes at first and 3518 s at the end, close to the 60-minute limit. One development run crashed on trials with an empty window, which was fixed, and one command was started in the background against the instructions, stopped and run again in the foreground.""",
"""The target and catch times in the events tables are wrong by up to 0.51 s (critical): all 20731 events equal the experiment's own schedule, which is on OSF, rounded to a whole second, and neither the sidecar nor the README says so. The responses follow the schedule; measured from the events, response times of hits have an SD of 0.308 s and 11.4% are below 150 ms, against 0.185 s and 0.8% from the schedule, so any analysis locked to targets or of response times is affected. The spectral exponent of each trial's auditory and visual noise, the variable the experiment manipulates, is not in the dataset (major); the noise level is only in numeric codes inside the .set files, the columns trial_type, response_time and stim_file are empty in all tables, and the exponents, noise and response times are on OSF. In 8 of 24 recordings electrodes 33 to 64 are named only by their number (major); the authors' epochs list the labels, in the same order in all 24 participants. The other findings on the data are minor. Participant 1's events table holds every event twice, the eeg.json files state an average reference that none of the 24 recordings has, there are no electrode positions, and 23 of 24 participants have 1 to 10 more "Visual noise onset" rows than trials. In the authors' code, the columns for attention and region are swapped in the ANOVA table, so the printed F of 12.98 for attention is close to the interaction, where the main effect on their own exponents is 29.90; the script and the deposited spectra have 0.25 Hz resolution where the Methods state 0.5 Hz; trials without an alpha peak are filled with power on another scale; the behavioural measures of the partial least squares differ from the Methods; and a misspelled option leaves the minimum of three neighbours in the cluster test without effect. In the paper, 5 ± 7 rejected trials per participant are reported where the deposited list gives 10.0 ± 6.8, no alpha peak is said to be found in 11.2% of trials where the deposited fits give 22.9%, five participants per drug are given in one place and four in another, and the printed intercept at Cz (1.743) and resting exponent effects do not follow from the deposited exponents (1.443 at Cz). If the authors' toolbox rotates as the two that were read do, the p of the latent variable and its correlations are no evidence for a relation, and the intervals called 95% are probably 90% intervals, a finding added after round 2 and not verified. The questions put to the paper's authors are which components were removed, as the cleaned epochs keep only 10 to 27 of 63 dimensions, whether the reported results use 0.25 Hz, whether the window ends at the first scheduled target or catch time of either modality, which definition of behaviour, toolbox version and interval limits Figure 5 uses, how a p-value was formed for models with equal numbers of parameters, which settings the evoked potential test and the response functions had, and which resting exponents entered the printed models.""",
"""The author's points on the protocol: the claims file marked the four anaesthesia claims as data elsewhere where the protocol wants data that are not public as `dataset` with `data_missing`, and the field was changed; the claims file did not mark the claims that need OSF files, so `with_inputs` and the link claim were added; outside data may supply only what the dataset lacks, which does not cover values the dataset has wrong and the authors hold correctly, and the OSF target schedule was used with the dataset's events as a variant; it does not cover evidence that the paper departs from its Methods, which were kept as the main reading; the claim's own seed decides even when the other four disagree, and the rule was applied and the case flagged; and it is unclear whether using the authors' list of rejected trials makes a claim `with_inputs`, so the accuracy and attention evoked potential claims were left as `dataset` with the list given as a deviation."""]
w=lambda t:textwrap.fill(t,79,break_long_words=False,break_on_hyphens=False)
# results belong to the first paragraph
P=[P[0]+" "+P[1],P[2],P[3]]
open('docs/pilot-notes/waschke-2021-01.md','w').write("# waschke-2021, Waschke et al. 2021\n\n"+"\n\n".join(map(w,P))+"\n")
S="""Two of the paper's main findings held up in this data, starting from the authors' own cleaned EEG: spectra flatten under visual attention, most at occipital electrodes, and the EEG spectral exponent tracks that of sounds at central and of visual stimuli at occipital electrodes. The scalp clusters of the attention effect were not significant, which depends on analysis settings. Auditory attention did not significantly improve auditory tracking at the spectral resolution the Methods state, but did with the authors' own exponents. The link between tracking and performance matched in part but is weak evidence, as the test, as understood here, also finds one in 82% of simulated data sets with unrelated behaviour. The propofol and ketamine effects could not be tested because those recordings are access-restricted."""
open('summaries/waschke-2021-01.md','w').write(S+"\n")
print(len(S.split()))
for t in P+[S]: print(len(t.split()), re.findall('—|–|rather|\\*\\*',t))
E
python3 $TMPDIR/w.py; git status --short docs summaries; wc -w docs/pilot-notes/{aimon-2019-01,aksenov-2026-01,waschke-2021-01}.md; python - <<'E'
import yaml
r=yaml.safe_load(open('attempts/waschke-2021-01.yaml'))
print(sum(bool(o.get('assumed')) for o in r['outcomes']),sum(bool(o.get('seed_sensitive')) for o in r['outcomes']),len(r['outcomes']))
print([sum(x['agrees'] for x in v['results']) for v in r['verifications']])
E
```

```
127
759 []
524 []
166 []
127 []
?? docs/pilot-notes/waschke-2021-01.md
?? summaries/waschke-2021-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1422 docs/pilot-notes/aksenov-2026-01.md
 1455 docs/pilot-notes/waschke-2021-01.md
 4107 total
13 2 39
[35, 39]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('w.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("and the intervals called 95% are probably 90% intervals, a finding added after round 2 and not verified.","and if they used the default limits of the one that accepts their settings, the intervals called 95% are 90% intervals, a finding added after round 2 and not verified.")
r("so `with_inputs` and the link claim were added;","so `with_inputs` and the dependence on the link claim were added;")
i=s.index('S="""'); j=s.index('"""',i+5)
s=s[:i]+'''S="""Two of the paper's main findings held up in this data, starting from the authors' own cleaned EEG: spectra flatten under visual attention, most at occipital electrodes, and the EEG spectral exponent tracks that of sounds centrally and of visual stimuli occipitally. The scalp clusters of the attention effect were not significant, which depends on analysis settings. Attention to sounds did not significantly improve their tracking at the spectral resolution the Methods state, but did with the authors' own exponents. The link between tracking and performance matched only in part and is weak evidence, as the test as rebuilt here also finds one in 82% of data sets with unrelated behaviour. The propofol and ketamine effects could not be tested because those recordings are access-restricted.'''+s[j:]
open('w.py','w').write(s)
E
cd - >/dev/null; python3 $TMPDIR/w.py; cat docs/pilot-notes/waschke-2021-01.md; echo; cat summaries/waschke-2021-01.md; git status --short docs summaries attempts claims entries
```

```
125
759 []
536 []
169 []
125 []
# waschke-2021, Waschke et al. 2021

Three claims reproduced on the dataset, none partially, none not reproduced and
four blocked for missing data; the 30 claims that also use the authors' files
on OSF (`with_inputs`) are counted apart, with 19 reproduced, six partially and
five not reproduced. The link claims `link-osf-trials` and `link-osf-epochs`,
which the author added to show that those files describe the dataset's trials
and recordings, are left out of these counts and reproduced; the thresholds of
the second were written after its fit had been seen. Thirteen outcomes rest on
an assumption and two are marked seed sensitive. The first verification round
agreed with 35 of the 38 outcomes then recorded and differed on
`fig3b-attention-roi-interaction` and `fig4s4-backward-model-visual-only`,
which it gave as partially reproduced where the record had reproduced, and on
`fig4s1-erps-do-not-track-exponents`, which it gave as reproduced where the
record had not reproduced; the author kept all three. The second round agreed
[... 109 more lines not kept]
```

**Agent**

The notes are done. The summary is still over the 120-word limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/waschke-2021-01.md <<'E'
Two of the paper's main findings held up in this data, starting from the authors' own cleaned EEG: spectra flatten under visual attention, most at occipital electrodes, and the EEG spectral exponent tracks that of sounds centrally and of visual stimuli occipitally. The scalp clusters of the attention effect were not significant, which depends on analysis settings. Attention to sounds did not significantly improve their tracking at the Methods' spectral resolution, but did with the authors' own exponents. The link between tracking and performance matched only in part and is weak evidence, as the test rebuilt here finds one in 82% of data sets with unrelated behaviour. The propofol and ketamine effects could not be tested because those recordings are access-restricted.
E
wc -w summaries/waschke-2021-01.md; git status --short docs summaries attempts claims entries targets
```

```
121 summaries/waschke-2021-01.md
?? docs/pilot-notes/waschke-2021-01.md
?? summaries/waschke-2021-01.md
```

**Agent calls Bash**

```bash
sed -i 's/because those recordings are access-restricted/as access to those recordings is restricted/; s/held up in this data, starting from/held up in this data, using/; s/ and is weak evidence, as the test rebuilt here finds one/ and is weak evidence: the test rebuilt here finds one/; s/The scalp clusters of the attention effect were/The attention effect'"'"'s scalp clusters were/' summaries/waschke-2021-01.md; wc -w summaries/waschke-2021-01.md; cat summaries/waschke-2021-01.md
```

```
119 summaries/waschke-2021-01.md
Two of the paper's main findings held up in this data, using the authors' own cleaned EEG: spectra flatten under visual attention, most at occipital electrodes, and the EEG spectral exponent tracks that of sounds centrally and of visual stimuli occipitally. The attention effect's scalp clusters were not significant, which depends on analysis settings. Attention to sounds did not significantly improve their tracking at the Methods' spectral resolution, but did with the authors' own exponents. The link between tracking and performance matched only in part and is weak evidence: the test rebuilt here finds one in 82% of data sets with unrelated behaviour. The propofol and ketamine effects could not be tested as access to those recordings is restricted.
```

**Agent**

# waschke-2021, Waschke et al. 2021

Three claims reproduced on the dataset, none partially, none not reproduced and four blocked for missing data; the 30 claims that also use the authors' files on OSF (`with_inputs`) are counted apart, with 19 reproduced, six partially and five not reproduced. The link claims `link-osf-trials` and `link-osf-epochs`, which the author added to show that those files describe the dataset's trials and recordings, are left out of these counts and reproduced; the thresholds of the second were written after its fit had been seen. Thirteen outcomes rest on an assumption and two are marked seed sensitive. The first verification round agreed with 35 of the 38 outcomes then recorded and differed on `fig3b-attention-roi-interaction` and `fig4s4-backward-model-visual-only`, which it gave as partially reproduced where the record had reproduced, and on `fig4s1-erps-do-not-track-exponents`, which it gave as reproduced where the record had not reproduced; the author kept all three. The second round agreed with all 39, some with reservations, and nothing was proposed after it, so there was no third round. It pins version 1.0.0. The paper, Waschke, Donoghue, Fiedler, Smith, Garrett, Voytek and Obleser, "Modality-specific tracking of attention and sensory statistics in the human electrophysiological spectral exponent" (eLife, doi:10.7554/elife.70068), records EEG in 24 participants who detect targets in auditory or visual noise, and reports that the EEG spectral exponent rises under propofol and falls under ketamine, that it is lower under visual than under auditory attention, most at occipital electrodes, that it follows the spectral exponent of the sounds at central and of the visual stimuli at occipital electrodes, and that this tracking goes with performance. The claims were written from the full text, the two supplementary tables and the authors' code, without the figure images. The four anaesthesia claims could not be tested, as they use another dataset (Zenodo 806176) whose files are under restricted access; all the others could. Round 1 found that the authors' cleaned epochs, spectra and spectral fits are public on OSF and that the notebook neither used nor mentioned them. The analysis had cleaned the recordings with ICLabel, and its exponents correlated with the authors' at a median of 0.44 over participants; started from their epochs it reaches 0.95, and ten outcomes changed, eight of them to reproduced and two from not to partially reproduced. The attention effect is now d = 1.45 at occipital and 0.54 at central electrodes, against 1.52 and 0.54 in the paper, and all four auditory and all three visual tracking electrodes are significant, where with ICLabel's cleaning or none no electrode is. `fig3a-attention-clusters` is not reproduced (p = 0.073 and 0.202) but fragile, as both clusters pass with voltage. `fig4b-auditory-attention-improves-tracking` is not reproduced at the 0.5 Hz resolution the Methods state (p = 0.125 and 0.119 in the two readings), while the authors' own exponents, made at 0.25 Hz, give 0.026; the record says that this outcome and the partial one of `fig4s2-parameterization-fit` (lowest R2 0.837 against 0.84) are no evidence against the paper. `fig4s1-erps-do-not-track-exponents` fails at p = 0.049 under the claim's seed and would be reproduced under three of the five seeds. The two other failures concern alpha power: it explains visual stimulus exponents better at 29 or 17 electrodes, not one, also in the authors' own fits (32 and 15), and its attention effect correlates with that of the exponent at Pz, FT8 and P2, which depends on small differences between fits and on the alpha range. `fig5a-pls-latent-variable` is reproduced by the paper's test only (p = 0.027), which rests on the assumption that each permuted solution is rotated to the original one; without the rotation p is 0.21, and with it 82% of 400 data sets with unrelated behaviour have p below 0.05, so the four claims on tracking and performance carry almost no evidence either way. Round 2 found sentences the outputs did not support, among them that two failures come from the EEG side, and that the toolbox version read for the rotation refuses the setting in the authors' script; in reply the sentences were corrected and a toolbox from a co-author's group that accepts the setting was found, which rotates in the same way, and no outcome changed. The toolbox itself was not run, as it needs MATLAB. The author asked a reader no questions. The notebook took 36.5 minutes at first and 3518 s at the end, close to the 60-minute limit. One development run crashed on trials with an empty window, which was fixed, and one command was started in the background against the instructions, stopped and run again in the foreground.

The target and catch times in the events tables are wrong by up to 0.51 s (critical): all 20731 events equal the experiment's own schedule, which is on OSF, rounded to a whole second, and neither the sidecar nor the README says so. The responses follow the schedule; measured from the events, response times of hits have an SD of 0.308 s and 11.4% are below 150 ms, against 0.185 s and 0.8% from the schedule, so any analysis locked to targets or of response times is affected. The spectral exponent of each trial's auditory and visual noise, the variable the experiment manipulates, is not in the dataset (major); the noise level is only in numeric codes inside the .set files, the columns trial_type, response_time and stim_file are empty in all tables, and the exponents, noise and response times are on OSF. In 8 of 24 recordings electrodes 33 to 64 are named only by their number (major); the authors' epochs list the labels, in the same order in all 24 participants. The other findings on the data are minor. Participant 1's events table holds every event twice, the eeg.json files state an average reference that none of the 24 recordings has, there are no electrode positions, and 23 of 24 participants have 1 to 10 more "Visual noise onset" rows than trials. In the authors' code, the columns for attention and region are swapped in the ANOVA table, so the printed F of 12.98 for attention is close to the interaction, where the main effect on their own exponents is 29.90; the script and the deposited spectra have 0.25 Hz resolution where the Methods state 0.5 Hz; trials without an alpha peak are filled with power on another scale; the behavioural measures of the partial least squares differ from the Methods; and a misspelled option leaves the minimum of three neighbours in the cluster test without effect. In the paper, 5 ± 7 rejected trials per participant are reported where the deposited list gives 10.0 ± 6.8, no alpha peak is said to be found in 11.2% of trials where the deposited fits give 22.9%, five participants per drug are given in one place and four in another, and the printed intercept at Cz (1.743) and resting exponent effects do not follow from the deposited exponents (1.443 at Cz). If the authors' toolbox rotates as the two that were read do, the p of the latent variable and its correlations are no evidence for a relation, and if they used the default limits of the one that accepts their settings, the intervals called 95% are 90% intervals, a finding added after round 2 and not verified. The questions put to the paper's authors are which components were removed, as the cleaned epochs keep only 10 to 27 of 63 dimensions, whether the reported results use 0.25 Hz, whether the window ends at the first scheduled target or catch time of either modality, which definition of behaviour, toolbox version and interval limits Figure 5 uses, how a p-value was formed for models with equal numbers of parameters, which settings the evoked potential test and the response functions had, and which resting exponents entered the printed models.

The author's points on the protocol: the claims file marked the four anaesthesia claims as data elsewhere where the protocol wants data that are not public as `dataset` with `data_missing`, and the field was changed; the claims file did not mark the claims that need OSF files, so `with_inputs` and the dependence on the link claim were added; outside data may supply only what the dataset lacks, which does not cover values the dataset has wrong and the authors hold correctly, and the OSF target schedule was used with the dataset's events as a variant; it does not cover evidence that the paper departs from its Methods, which were kept as the main reading; the claim's own seed decides even when the other four disagree, and the rule was applied and the case flagged; and it is unclear whether using the authors' list of rejected trials makes a claim `with_inputs`, so the accuracy and attention evoked potential claims were left as `dataset` with the list given as a deviation.

---

Two of the paper's main findings held up in this data, using the authors' own cleaned EEG: spectra flatten under visual attention, most at occipital electrodes, and the EEG spectral exponent tracks that of sounds centrally and of visual stimuli occipitally. The attention effect's scalp clusters were not significant, which depends on analysis settings. Attention to sounds did not significantly improve their tracking at the Methods' spectral resolution, but did with the authors' own exponents. The link between tracking and performance matched only in part and is weak evidence: the test rebuilt here finds one in 82% of data sets with unrelated behaviour. The propofol and ketamine effects could not be tested as access to those recordings is restricted.

---

`targets/dandisets.json` has no entry for ds004010. I read its entry in `targets/openneuro.json` instead, where `catalystneuro` is empty, so the notes carry no conversion sentence.

## End of run

15 turns, 2 minutes, $1.59 at API prices, result: success.
