# gherman-2018 · recorder · run 53086791712

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "=== $f"; cat $f; done; python tools/readme_row.py gherman-2018; ls -la transcripts/gherman-2018 summaries | head -60; wc attempts/gherman-2018-01.yaml claims/gherman-2018.yaml; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
    if isinstance(x,dict):
        if 'ds002739' in json.dumps(x) and not any(isinstance(v,(dict,list)) and 'ds002739' in json.dumps(v) for v in x.values()): print(json.dumps(x,indent=1))
        else: [w(v) for v in x.values()]
    elif isinstance(x,list): [w(v) for v in x]
w(d)"
```

**Agent calls Bash**

```bash
cat claims/gherman-2018.yaml
```

**Agent calls Bash**

```bash
cat attempts/gherman-2018-01.yaml
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8345e90-9c3c-4048-b366-fe03b0a8a971/tool-results/bwcq8odl8.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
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

**Agent calls Bash**

```bash
cd transcripts/gherman-2018; for f in *-report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (64.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8345e90-9c3c-4048-b366-fe03b0a8a971/tool-results/bt5vjfp8g.txt

Preview (first 2KB):
# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader).
#
# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
# figure was seen.
#
# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (119.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8345e90-9c3c-4048-b366-fe03b0a8a971/tool-results/bjilet6ke.txt

Preview (first 2KB):
schema_version: 3
id: gherman-2018-01
datasets:
  - archive: openneuro
    id: ds002739
    version: 1.0.0
    doi: 10.18112/openneuro.ds002739.v1.0.0
    relation: primary
paper: doi:10.7554/elife.38293
date: '2026-12-31'
entry: gherman-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 25 more lines not kept]
```

```
<persisted-output>
Output too large (39.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8345e90-9c3c-4048-b366-fe03b0a8a971/tool-results/b818hoc2o.txt

Preview (first 2KB):
=== author-report.md
The attempt is finished: 46 claims tested, none blocked, with 29 reproduced, 7 partially reproduced and 10 not reproduced. The final `check` gives 0 errors and the handover package is built. Nothing is committed, and I did not verify my own work.

**Text changed after the run:** both notebooks passed the full clean run. I then corrected the result and summary text in `fmri.ipynb` to match that run's numbers. The code cells are identical to the executed ones, but the executed copy still has the old text, and there was no time for another 28-minute run.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| link-design | partial | 24 subjects; subject 1 has no EEG |
| link-dryad-behaviour | reproduced | 24 of 24 subjects match |
| behaviour-rt-accuracy | reproduced | 994.3 ms, 75.97% (994, 75) |
| fig1b-full-scale | reproduced | 22 of 24 subjects |
| fig1c-confidence-accuracy | reproduced | R 0.297 (0.30) |
| fig1d-confidence-rt | reproduced | R -0.268 (-0.27) |
| ratings-autocorrelation | reproduced | R2 0.072 (0.07) |
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8345e90-9c3c-4048-b366-fe03b0a8a971/tool-results/bwcq8odl8.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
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
[... 559 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e8345e90-9c3c-4048-b366-fe03b0a8a971/tool-results/b818hoc2o.txt"
}
```

```
1	=== author-report.md
2	The attempt is finished: 46 claims tested, none blocked, with 29 reproduced, 7 partially reproduced and 10 not reproduced. The final `check` gives 0 errors and the handover package is built. Nothing is committed, and I did not verify my own work.
3	
4	**Text changed after the run:** both notebooks passed the full clean run. I then corrected the result and summary text in `fmri.ipynb` to match that run's numbers. The code cells are identical to the executed ones, but the executed copy still has the old text, and there was no time for another 28-minute run.
5	
6	## 1. Outcomes
7	
8	| Claim | Outcome | Measured (paper) |
9	|---|---|---|
10	| link-design | partial | 24 subjects; subject 1 has no EEG |
11	| link-dryad-behaviour | reproduced | 24 of 24 subjects match |
12	| behaviour-rt-accuracy | reproduced | 994.3 ms, 75.97% (994, 75) |
13	| fig1b-full-scale | reproduced | 22 of 24 subjects |
14	| fig1c-confidence-accuracy | reproduced | R 0.297 (0.30) |
15	| fig1d-confidence-rt | reproduced | R -0.268 (-0.27) |
16	| ratings-autocorrelation | reproduced | R2 0.072 (0.07) |
17	| ratings-identical-blocks | reproduced | p 0.247 (0.44) |
18	| fig2a-peak-time | **not reproduced** | 488 ms (708) |
19	| fig2a-topography | partial | 2 sites, 3 needed |
20	| fig2s1-rating-locked | reproduced | 0.536 and 0.541, below 0.554 |
[... 464 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/gherman-2018-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: gherman-2018-01
3	datasets:
4	  - archive: openneuro
5	    id: ds002739
6	    version: 1.0.0
7	    doi: 10.18112/openneuro.ds002739.v1.0.0
8	    relation: primary
9	paper: doi:10.7554/elife.38293
10	date: '2026-12-31'
11	entry: gherman-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1781 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/gherman-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
2	# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
7	# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
8	# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
9	# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
10	# figure was seen.
11	#
12	# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
13	# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
14	# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
15	# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
16	# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
17	# settle only the details cited to them below. The same zip holds DATA.mat (per subject: accuracy,
18	# ratings, RT, confidence group, y_CONF, out-of-sample y_CONF, alpha power, Az, peak Az time,
19	# P_repeat, model output, convolved regressors) and ten group maps (.nii). These were listed by name
20	# and size, not opened. They are the authors' derived data, not the dataset. A result computed from
[... 1005 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B12 -A25 'ds002739' targets/dandisets.json | head -80; grep -n -i 'ds002739\|gherman' -r targets | cut -c1-600 | head; cat tools/readme_row.py | head -60; for f in README abramson-2023-01 adams-2017-01 aimon-2019-01 bech-2026-01 ammann-2025-01; do echo "== $f"; cat summaries/$f.md; done; python3 -c "
import yaml
a=yaml.safe_load(open('attempts/gherman-2018-01.yaml'))
from collections import Counter
o=a['outcomes'];print(Counter(x['outcome'] for x in o),sum(1 for x in o if x.get('assumed')),len(o))
print([(x['claim'],x['outcome']) for x in o if not x.get('assumed')])"; ls docs/pilot-notes | grep -i gherman; git status --short
```

```
targets/openneuro.json:37939:   "id": "ds002739",
targets/openneuro.json:37941:   "url": "https://openneuro.org/datasets/ds002739/versions/1.0.0",
targets/openneuro.json:37942:   "doi": "10.18112/openneuro.ds002739.v1.0.0",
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

[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.txt <<'EOF'
Twenty-eight claims reproduced on the dataset, four partially and twelve not reproduced; none is blocked. The two link claims are counted apart: `link-dryad-behaviour`, which also uses the authors' Dryad deposit (`with_inputs`), reproduced, with all 24 deposited subjects matching the dataset trial by trial over 7377 valid trials, and `link-design` is partial because subject 1 has no EEG. Twenty-nine outcomes rest on an assumption, mostly that the decoder trains on every sample of its window, that the peak window ends at least 100 ms before each subject's mean response time, and that ratings and amplitudes enter the fMRI model uncentred and without derivatives (reading cba). Both verification rounds agreed with all 46 outcomes; after the first the author corrected the decoder, which changed three of them, the second agreed with the changed ones, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only snapshot. The paper, Gherman et al., "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife, 2018, doi:10.7554/elife.38293), records EEG and fMRI together in 24 people who judge the direction of moving dots and rate their confidence, derives a single-trial confidence signal (y_CONF) from the EEG before the response, and reports that it peaks 708 ms after the stimulus and that activity in the ventromedial prefrontal cortex (VMPFC) rises with it over and above reported confidence. The claims were written from the full text, the supplementary tables and the authors' plotting script, without the figures; the deposit holds no decoder, model fit or GLM code. Every claim could be tested, but those that need the EEG on 23 subjects. The behavioural claims reproduce (mean response time 994.3 ms, 75.97% correct, confidence with accuracy R 0.297), and y_CONF is graded over Low, Medium and High trials, also out of sample, and predicts accuracy. Its peak is at 509 ms, and at 433 to 587 ms over the other readings, outside 708 +/- 70.8; of the 202 ms between this attempt's peaks and the windows the authors used, 88 come from different Az curves and 114 from the choice of window. The race model fits as reported (R 0.752 for accuracy, 0.969 for response times), but the correlation of its confidence with y_CONF (R 0.140 against .48) and the mediation do not reproduce, and with the authors' own y ten new fits give R from 0.003 to 0.458. No VMPFC or precentral cluster passes in any of the 12 readings of the fMRI model, and five further claims on y_CONF maps fail with them. As a variant, the authors' windows with y shifted so that its lowest value is 0 give a VMPFC cluster of 1736 voxels, 7 mm from the paper's peak; with y as it is there is none, and with missed trials in a regressor of their own it is weaker (963 voxels, Z 2.7). The maps of reported confidence largely match, with 7 of 12 and 5 of 5 peaks in the decision phase and 23 of 25 and 4 of 5 in the rating phase, but all four outcomes change with demeaned ratings. `vmpfc-not-in-ratings` is reproduced at its edge (highest Z 2.538 against a threshold of 2.57) and is no evidence of an absence, and `fig6-ppi` finds three of four regions from a sphere at the printed peak, as the VMPFC cluster it should start from was not found. `component-autocorrelation` misses its tolerance by 0.0002, and `fig2a-topography` passes with three centroparietal sites where about six are expected by chance. Round 1 found that the averaged-window decoders were not validly computed, that four ratings-map outcomes depend on the reading and that the VMPFC effect appears to depend on counting missed trials as lowest confidence; in reply every fold was refitted, all 12 readings were shown and a model with missed trials apart was added, and the author found that the EEG channels are linearly dependent, which had moved some peaks. With that corrected, `fig2a-topography` went from partial to reproduced, `component-autocorrelation` from reproduced to not reproduced and `fig2g-repeat-same-direction` from partial to not reproduced (ANOVA p = 0.063). Round 2 found sentences the outputs did not support, among them that the failed fMRI claims share one cause, which were corrected; two more registration seeds, where the protocol asks for four, then left 13 of 14 map claims unchanged, and `ratings-positive-rating-phase` was marked seed sensitive. FSL could not be installed, so registration uses ANTs and FSL's statistics were rewritten. The first full run failed after 92 minutes on an edited plot title, and the coupling cell hung until the one-hour limit; the final run of the first session took 863 s and 1653 s for the two notebooks. In round 2 a full run launched in the background was lost after about 90 seconds and was repeated in the foreground.

EEG files are filed under the wrong subjects (critical): both runs named sub-02 repeat those of sub-03, with the same size and the same bytes in all five places compared, and both runs named sub-01 hold subject 2's recording, which answers to the stimulus times of sub-02 (z 11.7 and 12.5) and not to those of sub-01 (z -0.9 in both). Nothing in the files shows the error, and an analysis that trusts the labels would come out wrong. Subject 1's own EEG is not in the dataset (major). The other findings on the data are minor. The time of the confidence prompt on the EEG clock, `tconf`, is the constant 10 in 38 of 48 event files, but can be rebuilt from the fMRI events. The README gives the dot directions as 1 and 2 where the files hold 0 and 180, and there is no participants file, no channel table and no unit for the EEG. In four runs (sub-05 run 2, sub-14 runs 1 and 2, sub-15 run 2) the EEG clock lacks 10 or 20 s against the fMRI clock from one trial on, so one offset per run does not align the two recordings. The channels of every EEG recording are linearly dependent, with three empty combinations in 22 subjects and two in one, which the files do not say and which a decoder without a penalty can turn into false signal. In the paper, the fMRI results are said to be unchanged with out-of-sample amplitudes, but in the deposited map of that analysis the precentral cluster has 108 voxels, below the paper's limit of 162, and the distance of the EEG window from the mean response time is 271 ms in the Figure 2 legend and 287 ms in the Methods, where the deposited windows give 287. Five questions are put to the paper's authors: how each subject's EEG window was chosen, as the stated rule on their own Az curves gives a mean of 598 ms and the window they used in 10 of 24 subjects; whether a constant was added to y_CONF before convolution, as the deposited regressors show a positive offset in all 48 runs, and how missed trials and centring were handled; how many voxels were kept as the coupling seed and by which correlation; whether the race model was fitted once per subject, and with what seed; and how trials were equalised and paired in the analysis of repeated choices. One question went to a reader in `questions/gherman-2018.yaml`, on the rule for the peak window.

The author's points on the protocol: it does not say what to do when a subject lacks one data type, and 23 subjects were used and recorded as a deviation; it covers claims that depend on a blocked claim but not on one that was not reproduced, and these were tested anyway; the coupling criterion gives no fallback when the VMPFC cluster is not found, and the sphere that other criteria name was used; some criteria accept any single matching reading while the protocol wants all readings to agree; some criteria fix demeaned amplitudes although the evidence favours uncentred ones, and both were shown; the seed rules cover random draws only, and `seed_sensitive` does not fit registration that varies between runs; registration belongs to no claim, so a fixed seed of 1 was used; the protocol treats an authors' deposit as one of the paper's datasets while the claims file limits its use, and the claims file was followed; and nothing says how to correct text after the last run, where only text was changed and this was reported.
EOF
{ echo "# gherman-2018, Gherman et al. 2018"; echo; python3 - <<'EOF'
import textwrap,os
t=open(os.environ['TMPDIR']+'/n.txt').read().strip().split('\n\n')
print('\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in t))
EOF
} > docs/pilot-notes/gherman-2018-01.md
cat > summaries/gherman-2018-01.md <<'EOF'
The paper's central finding, that activity in the ventromedial prefrontal cortex (VMPFC) rises with an early confidence signal decoded from EEG, did not hold up in this data. The most likely reason is that the paper does not fully describe how each subject's EEG window was chosen or how the signal entered the fMRI model. The EEG signal itself held up, separating low, medium and high confidence and predicting accuracy, but it peaked at 509 ms, not 708 ms. Its links to a decision model's confidence and to repeating a choice did not reproduce. Reported confidence behaved as described and largely showed the same brain maps, while VMPFC coupling with other prefrontal regions was found only in part.
EOF
wc -w summaries/gherman-2018-01.md docs/pilot-notes/gherman-2018-01.md
grep -nwi 'rather\|—' docs/pilot-notes/gherman-2018-01.md summaries/gherman-2018-01.md
python3 -c "
import json
d=json.load(open('targets/openneuro.json'))
def w(x):
    if isinstance(x,dict):
        if x.get('id')=='ds002739': print({k:str(v)[:200] for k,v in x.items()})
        for v in x.values(): w(v)
    elif isinstance(x,list): [w(v) for v in x]
w(d)"; grep -c catalystneuro targets/dandisets.json targets/openneuro.json; cat questions/gherman-2018.yaml | head -40; git status --short docs summaries
```

```
118 summaries/gherman-2018-01.md
1411 docs/pilot-notes/gherman-2018-01.md
1529 total
{'id': 'ds002739', 'name': 'Simultaneous EEG-fMRI - Confidence in perceptual decisions', 'url': 'https://openneuro.org/datasets/ds002739/versions/1.0.0', 'doi': '10.18112/openneuro.ds002739.v1.0.0', 'published_version': '1.0.0', 'git_commit': 'f71dbc400bbbfb803e5330ec8673ef77e5909fb7', 'versions': '1', 'latest': 'True', 'published': '2020-05-05', 'license': 'CC0', 'bids_version': '1.1.1', 'modalities': "['mri']", 'subjects': '24', 'sessions': '[]', 'tasks': "['main']", 'asset_count': '222', 'size_gb': '45.423', 'snapshot_size_gb': '7.6342', 'data_standards': "['BIDS', 'MATLAB', 'NIfTI']", 'validation': "{'errors': 1, 'warnings': 3307, 'codes': ['EVENT_ONSET_ORDER', 'GZIP_HEADER_FILENAME', 'GZIP_HEADER_MTIME', 'JSON_KEY_RECOMMENDED', 'NOT_INCLUDED', 'SIDECAR_KEY_RECOMMENDED', 'TSV_ADDITIONAL_COLUMNS_U", 'events': '48', 'derivatives': '[]', 'layout': "{'CHANGES': {'files': 1, 'size': 1219}, 'EEG_data_sub-01_run-01.mat': {'files': 1, 'size': 782152983}, 'EEG_data_sub-01_run-02.mat': {'files': 1, 'size': 790927472}, 'EEG_data_sub-02_run-01.mat': {'fi", 'files': "[{'path': 'CHANGES', 'size': 1219, 'id': 'dbc17ad073c311ab9cd18200a483c5cb88807266', 'git_sha1': 'dbc17ad073c311ab9cd18200a483c5cb88807266'}, {'path': 'README', 'size': 6800, 'id': 'c630d35d7e34e6804f", 'readme': 'True', 'species': "['Human']", 'approaches': '[]', 'keywords': '[]', 'papers': "[{'doi': '10.7554/elife.38293', 'title': 'Human VMPFC encodes early signatures of confidence in perceptual decisions', 'relation': 'metadata', 'resource_type': 'JournalArticle', 'preprint': False, 'pm", 'catalystneuro': '[]'}
targets/dandisets.json:460
targets/openneuro.json:161
# Questions from attempt gherman-2018-01 (author revision after verifier round 1, 2026-12-31) about
# the claims file claims/gherman-2018.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applie
[... 20 more lines not kept]
```

**Agent**

# gherman-2018, Gherman et al. 2018

Twenty-eight claims reproduced on the dataset, four partially and twelve not reproduced; none is blocked. The two link claims are counted apart: `link-dryad-behaviour`, which also uses the authors' Dryad deposit (`with_inputs`), reproduced, with all 24 deposited subjects matching the dataset trial by trial over 7377 valid trials, and `link-design` is partial because subject 1 has no EEG. Twenty-nine outcomes rest on an assumption, mostly that the decoder trains on every sample of its window, that the peak window ends at least 100 ms before each subject's mean response time, and that ratings and amplitudes enter the fMRI model uncentred and without derivatives (reading cba). Both verification rounds agreed with all 46 outcomes; after the first the author corrected the decoder, which changed three of them, the second agreed with the changed ones, and nothing was proposed after it, so there was no third round. It pins version 1.0.0, the only snapshot. The paper, Gherman et al., "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife, 2018, doi:10.7554/elife.38293), records EEG and fMRI together in 24 people who judge the direction of moving dots and rate their confidence, derives a single-trial confidence signal (y_CONF) from the EEG before the response, and reports that it peaks 708 ms after the stimulus and that activity in the ventromedial prefrontal cortex (VMPFC) rises with it over and above reported confidence. The claims were written from the full text, the supplementary tables and the authors' plotting script, without the figures; the deposit holds no decoder, model fit or GLM code. Every claim could be tested, but those that need the EEG on 23 subjects. The behavioural claims reproduce (mean response time 994.3 ms, 75.97% correct, confidence with accuracy R 0.297), and y_CONF is graded over Low, Medium and High trials, also out of sample, and predicts accuracy. Its peak is at 509 ms, and at 433 to 587 ms over the other readings, outside 708 +/- 70.8; of the 202 ms between this attempt's peaks and the windows the authors used, 88 come from different Az curves and 114 from the choice of window. The race model fits as reported (R 0.752 for accuracy, 0.969 for response times), but the correlation of its confidence with y_CONF (R 0.140 against .48) and the mediation do not reproduce, and with the authors' own y ten new fits give R from 0.003 to 0.458. No VMPFC or precentral cluster passes in any of the 12 readings of the fMRI model, and five further claims on y_CONF maps fail with them. As a variant, the authors' windows with y shifted so that its lowest value is 0 give a VMPFC cluster of 1736 voxels, 7 mm from the paper's peak; with y as it is there is none, and with missed trials in a regressor of their own it is weaker (963 voxels, Z 2.7). The maps of reported confidence largely match, with 7 of 12 and 5 of 5 peaks in the decision phase and 23 of 25 and 4 of 5 in the rating phase, but all four outcomes change with demeaned ratings. `vmpfc-not-in-ratings` is reproduced at its edge (highest Z 2.538 against a threshold of 2.57) and is no evidence of an absence, and `fig6-ppi` finds three of four regions from a sphere at the printed peak, as the VMPFC cluster it should start from was not found. `component-autocorrelation` misses its tolerance by 0.0002, and `fig2a-topography` passes with three centroparietal sites where about six are expected by chance. Round 1 found that the averaged-window decoders were not validly computed, that four ratings-map outcomes depend on the reading and that the VMPFC effect appears to depend on counting missed trials as lowest confidence; in reply every fold was refitted, all 12 readings were shown and a model with missed trials apart was added, and the author found that the EEG channels are linearly dependent, which had moved some peaks. With that corrected, `fig2a-topography` went from partial to reproduced, `component-autocorrelation` from reproduced to not reproduced and `fig2g-repeat-same-direction` from partial to not reproduced (ANOVA p = 0.063). Round 2 found sentences the outputs did not support, among them that the failed fMRI claims share one cause, which were corrected; two more registration seeds, where the protocol asks for four, then left 13 of 14 map claims unchanged, and `ratings-positive-rating-phase` was marked seed sensitive. FSL could not be installed, so registration uses ANTs and FSL's statistics were rewritten. The first full run failed after 92 minutes on an edited plot title, and the coupling cell hung until the one-hour limit; the final run of the first session took 863 s and 1653 s for the two notebooks. In round 2 a full run launched in the background was lost after about 90 seconds and was repeated in the foreground.

EEG files are filed under the wrong subjects (critical): both runs named sub-02 repeat those of sub-03, with the same size and the same bytes in all five places compared, and both runs named sub-01 hold subject 2's recording, which answers to the stimulus times of sub-02 (z 11.7 and 12.5) and not to those of sub-01 (z -0.9 in both). Nothing in the files shows the error, and an analysis that trusts the labels would come out wrong. Subject 1's own EEG is not in the dataset (major). The other findings on the data are minor. The time of the confidence prompt on the EEG clock, `tconf`, is the constant 10 in 38 of 48 event files, but can be rebuilt from the fMRI events. The README gives the dot directions as 1 and 2 where the files hold 0 and 180, and there is no participants file, no channel table and no unit for the EEG. In four runs (sub-05 run 2, sub-14 runs 1 and 2, sub-15 run 2) the EEG clock lacks 10 or 20 s against the fMRI clock from one trial on, so one offset per run does not align the two recordings. The channels of every EEG recording are linearly dependent, with three empty combinations in 22 subjects and two in one, which the files do not say and which a decoder without a penalty can turn into false signal. In the paper, the fMRI results are said to be unchanged with out-of-sample amplitudes, but in the deposited map of that analysis the precentral cluster has 108 voxels, below the paper's limit of 162, and the distance of the EEG window from the mean response time is 271 ms in the Figure 2 legend and 287 ms in the Methods, where the deposited windows give 287. Five questions are put to the paper's authors: how each subject's EEG window was chosen, as the stated rule on their own Az curves gives a mean of 598 ms and the window they used in 10 of 24 subjects; whether a constant was added to y_CONF before convolution, as the deposited regressors show a positive offset in all 48 runs, and how missed trials and centring were handled; how many voxels were kept as the coupling seed and by which correlation; whether the race model was fitted once per subject, and with what seed; and how trials were equalised and paired in the analysis of repeated choices. One question went to a reader in `questions/gherman-2018.yaml`, on the rule for the peak window.

The author's points on the protocol: it does not say what to do when a subject lacks one data type, and 23 subjects were used and recorded as a deviation; it covers claims that depend on a blocked claim but not on one that was not reproduced, and these were tested anyway; the coupling criterion gives no fallback when the VMPFC cluster is not found, and the sphere that other criteria name was used; some criteria accept any single matching reading while the protocol wants all readings to agree; some criteria fix demeaned amplitudes although the evidence favours uncentred ones, and both were shown; the seed rules cover random draws only, and `seed_sensitive` does not fit registration that varies between runs; registration belongs to no claim, so a fixed seed of 1 was used; the protocol treats an authors' deposit as one of the paper's datasets while the claims file limits its use, and the claims file was followed; and nothing says how to correct text after the last run, where only text was changed and this was reported.

---

Summary (`summaries/gherman-2018-01.md`):

The paper's central finding, that activity in the ventromedial prefrontal cortex (VMPFC) rises with an early confidence signal decoded from EEG, did not hold up in this data. The most likely reason is that the paper does not fully describe how each subject's EEG window was chosen or how the signal entered the fMRI model. The EEG signal itself held up, separating low, medium and high confidence and predicting accuracy, but it peaked at 509 ms, not 708 ms. Its links to a decision model's confidence and to repeating a choice did not reproduce. Reported confidence behaved as described and largely showed the same brain maps, while VMPFC coupling with other prefrontal regions was found only in part.

---

`targets/dandisets.json` has no entry for ds002739. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

## End of run

11 turns, 1 minutes, $1.34 at API prices, result: success.
