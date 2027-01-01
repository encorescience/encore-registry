# lu-2023 · recorder · run 53110078222

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py lu-2023; ls -la transcripts/lu-2023 summaries | head -40; wc attempts/lu-2023-01.yaml claims/lu-2023.yaml transcripts/lu-2023/*.md; grep -n -A25 ds002718 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat attempts/lu-2023-01.yaml
```

**Agent calls Bash**

```bash
cat claims/lu-2023.yaml
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc14dce0-0935-4355-bb18-10c462fb256c/tool-results/b53lm2rd2.txt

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

**Agent calls Bash**

```bash
cat transcripts/lu-2023/*report.md
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc14dce0-0935-4355-bb18-10c462fb256c/tool-results/bnm6knhzz.txt

Preview (first 2KB):
# Claims for Lu & Ku (2023), "Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of
# facial repetition suppression", iScience 26, doi:10.1016/j.isci.2023.108501, tested on
# OPENNEURO:ds002718.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The full text as served by PubMed Central (PMC10711494, JATS, flattened): main text,
# STAR Methods, figure legends. The supplement (Document S1, Figures S1 to S3) was read as a PDF.
# Figures 1, 2 and 4 were read as images from the same PMC article. Of the dataset, only the title
# on the archive was seen ("Face processing EEG dataset for EEGLAB", snapshot 1.1.0).
#
# Code read. OSF project unhzm (https://osf.io/unhzm), files dated 2022-12-26, no version tag. Read:
# analysis_info.md and the Python scripts in eeg.zip, eeg-dcnn.zip, eeg-model.zip, dcnn-model.zip,
# plot.zip and pre.zip. The archives also hold derived results (.h5, .txt, images); the reader opened
# none. The checker listed models.zip (model RDMs, not used in the paper) and figures.zip as well, and
# looked at the authors' result images in plot.zip and figures.zip, but at no .h5 or .txt result.
[... 9 more lines not kept]
```

```
<persisted-output>
Output too large (116KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc14dce0-0935-4355-bb18-10c462fb256c/tool-results/b0viym9xy.txt

Preview (first 2KB):
schema_version: 3
id: lu-2023-01
datasets:
  - archive: openneuro
    id: ds002718
    version: 1.1.0
    doi: 10.18112/openneuro.ds002718.v1.1.0
    relation: primary
paper: doi:10.1016/j.isci.2023.108501
date: '2026-12-31'
entry: lu-2023
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc14dce0-0935-4355-bb18-10c462fb256c/tool-results/b3pwgd52i.txt

Preview (first 2KB):
The attempt on Lu and Ku (2023) is finished through step 6: all 23 claims were tested and none is blocked. 6 are reproduced, 14 partially reproduced and 3 not reproduced. `check` gives 0 errors, both notebooks ran from a clean environment, and the handover is built. I did not verify my own work, and nothing is committed.

## 1. Outcomes

"A" marks an outcome that rests on an assumption, and "S" one that changes with the random seed. Times are in ms.

| Claim | Outcome | Measured | Reported |
|---|---|---|---|
| fig2a-new-immediate-faces | partial, A | familiar 260-1500, unfamiliar 200-1500 | 200-1500 for both |
| fig2a-new-immediate-scrambled | partial | 280-1060 | 360-1500 (figure: about 1060) |
| fig2a-new-immediate-familiar-over-unfamiliar | partial | 680-1000, with a gap | 620-1220, with gaps |
| fig2a-new-immediate-faces-over-scrambled | partial | 420-1500; 280-1500 with gaps | 240-1500; 240-960 |
| fig2a-new-delayed-familiar | partial, S | 680-900, with a gap | 660-1160, with gaps |
| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | none | none |
| fig2a-new-delayed-familiar-over-scrambled | partial, A | 460-1160 | 580-800 |
| fig2a-immediate-delayed-above-chance | partial, A | 280-1160; 240-1500 with a gap; 520-600 | 280-1180; 240-980; 560-900 |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc14dce0-0935-4355-bb18-10c462fb256c/tool-results/b53lm2rd2.txt"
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
[... 546 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cc14dce0-0935-4355-bb18-10c462fb256c/tool-results/b3pwgd52i.txt"
}
```

```
1	The attempt on Lu and Ku (2023) is finished through step 6: all 23 claims were tested and none is blocked. 6 are reproduced, 14 partially reproduced and 3 not reproduced. `check` gives 0 errors, both notebooks ran from a clean environment, and the handover is built. I did not verify my own work, and nothing is committed.
2	
3	## 1. Outcomes
4	
5	"A" marks an outcome that rests on an assumption, and "S" one that changes with the random seed. Times are in ms.
6	
7	| Claim | Outcome | Measured | Reported |
8	|---|---|---|---|
9	| fig2a-new-immediate-faces | partial, A | familiar 260-1500, unfamiliar 200-1500 | 200-1500 for both |
10	| fig2a-new-immediate-scrambled | partial | 280-1060 | 360-1500 (figure: about 1060) |
11	| fig2a-new-immediate-familiar-over-unfamiliar | partial | 680-1000, with a gap | 620-1220, with gaps |
12	| fig2a-new-immediate-faces-over-scrambled | partial | 420-1500; 280-1500 with gaps | 240-1500; 240-960 |
13	| fig2a-new-delayed-familiar | partial, S | 680-900, with a gap | 660-1160, with gaps |
14	| fig2a-new-delayed-none-unfamiliar-scrambled | reproduced | none | none |
15	| fig2a-new-delayed-familiar-over-scrambled | partial, A | 460-1160 | 580-800 |
16	| fig2a-immediate-delayed-above-chance | partial, A | 280-1160; 240-1500 with a gap; 520-600 | 280-1180; 240-980; 560-900 |
17	| fig2a-immediate-delayed-faces-over-scrambled | partial, A | 440-1160; 400-1200, with gaps | 440-840; 440-780 |
18	| fig2b-new-immediate-most-pronounced | reproduced | 3 of 3 face types | |
19	| fig2b-new-delayed-minimal | reproduced | 3 of 3 face types | |
20	| fig2b-familiar-more-substantial | partial, A | 2 of 3 pairs | |
[... 384 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lu-2023-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: lu-2023-01
3	datasets:
4	  - archive: openneuro
5	    id: ds002718
6	    version: 1.1.0
7	    doi: 10.18112/openneuro.ds002718.v1.1.0
8	    relation: primary
9	paper: doi:10.1016/j.isci.2023.108501
10	date: '2026-12-31'
11	entry: lu-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1456 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/lu-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Lu & Ku (2023), "Bridging the gap between EEG and DCNNs reveals a fatigue mechanism of
2	# facial repetition suppression", iScience 26, doi:10.1016/j.isci.2023.108501, tested on
3	# OPENNEURO:ds002718.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The full text as served by PubMed Central (PMC10711494, JATS, flattened): main text,
8	# STAR Methods, figure legends. The supplement (Document S1, Figures S1 to S3) was read as a PDF.
9	# Figures 1, 2 and 4 were read as images from the same PMC article. Of the dataset, only the title
10	# on the archive was seen ("Face processing EEG dataset for EEGLAB", snapshot 1.1.0).
11	#
12	# Code read. OSF project unhzm (https://osf.io/unhzm), files dated 2022-12-26, no version tag. Read:
13	# analysis_info.md and the Python scripts in eeg.zip, eeg-dcnn.zip, eeg-model.zip, dcnn-model.zip,
14	# plot.zip and pre.zip. The archives also hold derived results (.h5, .txt, images); the reader opened
15	# none. The checker listed models.zip (model RDMs, not used in the paper) and figures.zip as well, and
16	# looked at the authors' result images in plot.zip and figures.zip, but at no .h5 or .txt result.
17	# Those in plot/eeg/decoding/tbt_results match Figure 2A, so the deposited decoding and plotting
18	# scripts are those of Figure 2A. Those in plot/eeg-dcnn (2021-03 and 2022-09, both parameter sets)
19	# do NOT match Figure 4A or 4B, so the deposited similarity results are not those of the paper.
20	# EEGdata.zip (2.2 GB, by its name and by eeg/decoding.py the authors' preprocessed epochs) was not
[... 726 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/lu-2023 summaries | head -60; for f in $(ls -t summaries/*.md | head -3); do echo; echo "== $f"; cat $f; done
```

```
summaries:
total 3436
drwxr-xr-x  2 runner runner 36864 Jan  1 08:01 .
drwxr-xr-x 19 runner runner  4096 Jan  1 08:02 ..
-rw-r--r--  1 runner runner   213 Jan  1 08:01 README.md
-rw-r--r--  1 runner runner   719 Jan  1 08:01 abramson-2023-01.md
-rw-r--r--  1 runner runner   762 Jan  1 08:01 adams-2017-01.md
-rw-r--r--  1 runner runner   767 Jan  1 08:01 aerts-2018-01.md
-rw-r--r--  1 runner runner   706 Jan  1 08:01 agarwal-2018-01.md
-rw-r--r--  1 runner runner   734 Jan  1 08:01 aimon-2019-01.md
-rw-r--r--  1 runner runner   758 Jan  1 08:01 aksenov-2026-01.md
-rw-r--r--  1 runner runner   701 Jan  1 08:01 alagapan-2016-01.md
-rw-r--r--  1 runner runner   721 Jan  1 08:01 alasfour-2024-01.md
-rw-r--r--  1 runner runner   701 Jan  1 08:01 alatorre-cruz-2022-01.md
-rw-r--r--  1 runner runner   716 Jan  1 08:01 ali-2023-01.md
-rw-r--r--  1 runner runner   756 Jan  1 08:01 allen-2026-01.md
-rw-r--r--  1 runner runner   715 Jan  1 08:01 alonso-2020-01.md
-rw-r--r--  1 runner runner   735 Jan  1 08:01 alvarez-estevez-2022-01.md
-rw-r--r--  1 runner runner   764 Jan  1 08:01 aminoff-2015-01.md
-rw-r--r--  1 runner runner   666 Jan  1 08:01 amjad-2025-01.md
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d.get('targets',d))
print(type(d), list(d)[:5] if isinstance(d,dict) else len(d))
def w(o,p=''):
    if isinstance(o,dict):
        if any('ds002718' in str(v) for v in o.values() if isinstance(v,(str,))): print(p,json.dumps(o)[:2500])
        for k,v in o.items():
            if 'ds002718' in str(k): print(p,k,json.dumps(v)[:2500])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/%d'%i)
w(d)
E
cat summaries/README.md; grep -rl ds002718 targets docs/pilot-notes | head; grep -h "^# " docs/pilot-notes/*.md | grep -v "et al" | head; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
targets/openneuro.json
# 000127, Chowdhury, Glaser & Miller 2020 (2026-10-13)
# 001754, Knierim, McNaughton and Poe 2000
# 001754 again, on the fixed draft (2026-10-15)
# 000130, Sohn, Narain, Meirhaeghe and Jazayeri 2019
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
```

**Agent calls Bash**

```bash
cat tools/readme_row.py; grep -n '"catalystneuro"' targets/dandisets.json | sort | uniq -c | head -5
```

```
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

ROOT = Path(__file__).resolve().parents[1]
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A30 '"ds002718"' targets/openneuro.json | head -60; grep -c catalystneuro targets/openneuro.json
```

```
35597:   "id": "ds002718",
35598-   "name": "Face processing EEG dataset for EEGLAB",
35599-   "url": "https://openneuro.org/datasets/ds002718/versions/1.1.0",
35600-   "doi": "10.18112/openneuro.ds002718.v1.1.0",
35601-   "published_version": "1.1.0",
35602-   "git_commit": "6e16b2ac15385eff5be51926d006f457d6ed5e6d",
35603-   "versions": 7,
35604-   "latest": true,
35605-   "published": "2025-11-08",
35606-   "license": "CC0",
35607-   "bids_version": "v1.2.0",
35608-   "modalities": [
35609-    "eeg",
35610-    "mri"
35611-   ],
35612-   "subjects": 18,
35613-   "sessions": [],
35614-   "tasks": [
35615-    "FaceRecognition"
35616-   ],
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
for t in d['targets']:
    if t.get('id')=='ds002718': print(json.dumps(t,indent=1)[:6000])
E
grep -m3 -n catalystneuro targets/openneuro.json; grep -ln "OpenNeuro\|openneuro" docs/pilot-notes/*.md | wc -l; grep -il "converted by CatalystNeuro" docs/pilot-notes/*.md | wc -l
```

```
{
 "id": "ds002718",
 "name": "Face processing EEG dataset for EEGLAB",
 "url": "https://openneuro.org/datasets/ds002718/versions/1.1.0",
 "doi": "10.18112/openneuro.ds002718.v1.1.0",
 "published_version": "1.1.0",
 "git_commit": "6e16b2ac15385eff5be51926d006f457d6ed5e6d",
 "versions": 7,
 "latest": true,
 "published": "2025-11-08",
 "license": "CC0",
 "bids_version": "v1.2.0",
 "modalities": [
  "eeg",
  "mri"
 ],
 "subjects": 18,
 "sessions": [],
 "tasks": [
  "FaceRecognition"
[... 401 more lines not kept]
```

**Agent**

The dataset is listed in `targets/openneuro.json`, not `dandisets.json`. I'm checking its `catalystneuro` field there, then writing both files.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
t=[t for t in d['targets'] if t.get('id')=='ds002718'][0]
print({k:v for k,v in t.items() if k not in('layout','validation')}.get('catalystneuro','ABSENT'), list(t))
E
cat > docs/pilot-notes/lu-2023-01.md <<'E'
# lu-2023, Lu et al. 2023

Seven claims reproduced on the dataset, six partially and none not reproduced;
none is blocked. The nine claims that also use the VGG-Face network
(`with_inputs`) are counted apart, with two reproduced, five partially and two
not reproduced, and `layer2-pca-307`, which uses no EEG (`data: elsewhere`), is
not reproduced. Seventeen of the 23 outcomes rest on an assumption and three are
marked seed sensitive. Both verification rounds agreed with all 23 outcomes as
they stood; after the first the author changed three from partially reproduced to
reproduced, the second agreed with these, and nothing was proposed after it, so
there was no third round. It pins version 1.1.0. The paper, Lu and Ku, "Bridging
the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
suppression" (iScience 26, doi:10.1016/j.isci.2023.108501), decodes new,
immediately repeated and delayed presentations of familiar, unfamiliar and
scrambled faces from the EEG of 18 participants, compares the EEG with VGG-Face
activations modified by a Fatigue or a Sharpening model, and reports that
repetition suppression weakens with delay and that fatigue is its more likely
mechanism. The claims were written from the full text, the supplement, Figures
1, 2 and 4 and the authors' code. Every claim could be tested, but the scripts
that extract and modify the network's activations are not deposited, so the
Figure 4 claims rest on a network that is not shown to be the paper's. New
against immediate is the most strongly decoded pair for all three face types,
and new against delayed has 13 significant bins of 75 against 64 for familiar
faces, 0 against 66 for unfamiliar and 0 against 49 for scrambled ones. The six
partial outcomes of Figure 2 have windows that overlap the paper's with at least
one edge out of tolerance; familiar faces, new against delayed, are decoded from
660 to 920 ms where the paper's last interval ends at 1160 ms. Familiar faces
show the largest differences by number of significant cells, but by mean accuracy
in only one of three pairs. The three changed outcomes come from the band-pass
filter, which the Methods do not describe: round 1 suspected slow drift, and the
authors' deposited epochs match a filter that keeps nothing outside 0.1 to 30 Hz
(epoch means correlate at 0.953 to 0.997) and not EEGLAB's default (0.605 to
0.966), which the claims file names and the first version used. The choice was
made on the signals but not blind to the outcomes, as round 1 had already shown
two of the three as reproduced on those epochs, and the record says so; with the
default filter all three are partially reproduced. VGG-Face layer 2 gives 214
components against 307, or 286 if the nodes are standardised, which the Methods
do not mention. Fatigue has significant similarity with the EEG in 8 layers and
159 bins and Sharpening in 5 layers and 40 bins, so the paper's conclusion holds
on these counts but not for the pattern of Figure 4A: 124 of the 159 bins lie
before 500 ms, layer 16 is significant from 120 to 460 ms where the paper has
200 to 1320 ms, layers 6 and 8 are significant where the paper shows nothing,
and Sharpening is significant in layers 8 to 16 where the paper has one short
interval in layer 8. With activations taken before the ReLU the conclusion is
not reproduced, and weak Sharpening at layer 16 depends on the ranking of
negative activations and on how the untrained network is set up. Round 1 also
found that the cluster test is liberal, that undefined results were read as not
reproduced and that the decoding is biased below chance; in reply the usual
cluster test was carried through for every claim but `layer2-pca-307`, and with
the adopted readings it changes no outcome. Round 2 found sentences the outputs
did not support and that the record did not say the filter choice was not blind,
which were corrected, and all seven snapshots were then checked. The author
asked a reader no questions. The first full run failed because OSF refused it
with error 429 after hundreds of small requests, and the reader now sends about
20. The final run took 57 minutes at first, and the two notebooks 20 and 49
minutes at the end, on another machine, where the ICA differs slightly and a few
edges moved by one bin with no outcome changed.

In snapshots 1.0.2 to 1.0.5, `electrodes.tsv` gives channel positions for
sub-008 and sub-014 that are rotated by 90 degrees against those of the other 16
participants, up to 12 and 13 cm from the positions in the `.set` files (major);
no README or change log before 1.1.0 names them, and 1.1.0 corrected them. The
other findings on the data are minor. The README of 1.1.0 warns that the
locations in the `.set` files of these two subjects are wrong, but in 1.1.0 the
two sources agree within 0.005 cm, so the warning does not apply. Snapshot 1.1.0
has no `participants.tsv` or `participants.json`, so age and gender must be
taken from an older snapshot. The events dictionary describes a column `value`
that the tables call `trial_value`, gives the onset in milliseconds where the
values are seconds, and does not describe duration, sample or response_time,
which hold no value in any participant. Every participant has 882 to 889 trials
where the paper says 900, with 11 to 18 images shown once and 60 to 84 trials
per repeat condition where the paper says 75, and the authors' own epochs have
the same counts. In the paper's code and deposit, the epochs show no sign of the
ICA the Methods describe: they equal the recordings after a band-pass filter
alone, with a correlation above 0.999 from 1 to 28 Hz, and keep their full rank
of 70. The cluster test the code calls keeps the observed clusters fixed in
every permutation, which the Methods do not say, and finds a cluster in 13.3% of
300 draws without an effect, against 6.3% for the usual test. The Methods state
100 decoding iterations and 5000 permutations and no smoothing, where the
scripts use 10 and 1000 and smooth over 5 x 5 bins. The scripts for Figure 4A
use a t-test per bin without cluster correction where the legend names a cluster
test, and their deposited output is not the published figure. The decoding splits
trials without balancing the conditions, so shuffled labels give a mean accuracy
of 0.473 to 0.489 and not 0.5, which makes the tests conservative. In the paper,
the text ends the decoding of new against immediate scrambled faces at 1500 ms
and Figure 2A at about 1060 ms, Equation 1 and the section on the modified RDMs
give alpha and beta opposite meanings, and ranking layer 16 by value, as
Equation 1 does, gives the Sharpening RDMs blocks that Figure S3 does not show.
The questions put to the paper's authors are whether ICA was applied to the data
behind the figures and by what rule, which filter was applied, which iterations,
permutations and smoothing are behind the published figures, which port of
VGG-Face and image preparation were used and whether the nodes were
standardised, how the untrained network was set up, whether layers 2 to 14 were
taken after the ReLU and all nodes or only active ones counted, how layer 16 was
ranked, which values the Fatigue parameters had, and which test and data made
Figure 4A.

The author's points on the protocol: the entry check rejects any image reader,
though here the images are stimuli, and their bitmap bytes were decoded with
numpy; one seed per claim does not say what to do when claims share a costly
step, and the seed of the first claim that needs it was used; the rule against
downloading files to disk does not say whether temporary caches are allowed
during development, and some were kept in the temporary directory; the 60 minute
limit needed two notebooks, which repeats the preprocessing; the claims file
places the images on OSF, but the dataset holds them and they were read from
there; the claims file's rule for time windows takes the last significant bin,
so a stray late interval moves the offset, and it was followed with the result
for overlapping intervals also shown; `measured` needs one value per expected
value, which is impossible when a window has no interval, and it was left out
for `fig4a-fatigue-layers-10-12`; and any edit to the entry, even to its README,
forces a full rerun, so the conclusions were written before the final run and
then checked against it.
E
cat > summaries/lu-2023-01.md <<'E'
The paper's main EEG findings on facial repetition suppression hold up in this data, while its network findings hold only in part. New and immediately repeated faces were the easiest to tell apart, and the effect weakened with delay for familiar, unfamiliar and scrambled faces, though several time windows differed from the paper's. The Fatigue model matched the EEG better than the Sharpening model, with significant similarity in 8 layers against 5. The layers and times of that match differed from the paper's, and the finding that Sharpening shows almost no similarity did not reproduce. The most likely reason is that the network used here differs from the paper's, whose scripts for modifying it are not deposited.
E
wc -w summaries/lu-2023-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/lu-2023-01.md summaries/lu-2023-01.md; awk 'length>80' docs/pilot-notes/lu-2023-01.md; git status --short docs summaries
```

```
[] ['id', 'name', 'url', 'doi', 'published_version', 'git_commit', 'versions', 'latest', 'published', 'license', 'bids_version', 'modalities', 'subjects', 'sessions', 'tasks', 'asset_count', 'size_gb', 'snapshot_size_gb', 'data_standards', 'validation', 'events', 'derivatives', 'layout', 'files', 'readme', 'species', 'approaches', 'keywords', 'papers', 'catalystneuro']
117 summaries/lu-2023-01.md
they stood; after the first the author changed three from partially reproduced to
show the largest differences by number of significant cells, but by mean accuracy
test, and their deposited output is not the published figure. The decoding splits
?? docs/pilot-notes/lu-2023-01.md
?? summaries/lu-2023-01.md
```

**Agent**

I wrote both files and changed nothing else. The brief points to `targets/dandisets.json` for the dataset entry, but ds002718 is listed in `targets/openneuro.json`. Its `catalystneuro` field there is empty, so the notes have no conversion sentence.

`docs/pilot-notes/lu-2023-01.md`:

# lu-2023, Lu et al. 2023

Seven claims reproduced on the dataset, six partially and none not reproduced;
none is blocked. The nine claims that also use the VGG-Face network
(`with_inputs`) are counted apart, with two reproduced, five partially and two
not reproduced, and `layer2-pca-307`, which uses no EEG (`data: elsewhere`), is
not reproduced. Seventeen of the 23 outcomes rest on an assumption and three are
marked seed sensitive. Both verification rounds agreed with all 23 outcomes as
they stood; after the first the author changed three from partially reproduced to
reproduced, the second agreed with these, and nothing was proposed after it, so
there was no third round. It pins version 1.1.0. The paper, Lu and Ku, "Bridging
the gap between EEG and DCNNs reveals a fatigue mechanism of facial repetition
suppression" (iScience 26, doi:10.1016/j.isci.2023.108501), decodes new,
immediately repeated and delayed presentations of familiar, unfamiliar and
scrambled faces from the EEG of 18 participants, compares the EEG with VGG-Face
activations modified by a Fatigue or a Sharpening model, and reports that
repetition suppression weakens with delay and that fatigue is its more likely
mechanism. The claims were written from the full text, the supplement, Figures
1, 2 and 4 and the authors' code. Every claim could be tested, but the scripts
that extract and modify the network's activations are not deposited, so the
Figure 4 claims rest on a network that is not shown to be the paper's. New
against immediate is the most strongly decoded pair for all three face types,
and new against delayed has 13 significant bins of 75 against 64 for familiar
faces, 0 against 66 for unfamiliar and 0 against 49 for scrambled ones. The six
partial outcomes of Figure 2 have windows that overlap the paper's with at least
one edge out of tolerance; familiar faces, new against delayed, are decoded from
660 to 920 ms where the paper's last interval ends at 1160 ms. Familiar faces
show the largest differences by number of significant cells, but by mean accuracy
in only one of three pairs. The three changed outcomes come from the band-pass
filter, which the Methods do not describe: round 1 suspected slow drift, and the
authors' deposited epochs match a filter that keeps nothing outside 0.1 to 30 Hz
(epoch means correlate at 0.953 to 0.997) and not EEGLAB's default (0.605 to
0.966), which the claims file names and the first version used. The choice was
made on the signals but not blind to the outcomes, as round 1 had already shown
two of the three as reproduced on those epochs, and the record says so; with the
default filter all three are partially reproduced. VGG-Face layer 2 gives 214
components against 307, or 286 if the nodes are standardised, which the Methods
do not mention. Fatigue has significant similarity with the EEG in 8 layers and
159 bins and Sharpening in 5 layers and 40 bins, so the paper's conclusion holds
on these counts but not for the pattern of Figure 4A: 124 of the 159 bins lie
before 500 ms, layer 16 is significant from 120 to 460 ms where the paper has
200 to 1320 ms, layers 6 and 8 are significant where the paper shows nothing,
and Sharpening is significant in layers 8 to 16 where the paper has one short
interval in layer 8. With activations taken before the ReLU the conclusion is
not reproduced, and weak Sharpening at layer 16 depends on the ranking of
negative activations and on how the untrained network is set up. Round 1 also
found that the cluster test is liberal, that undefined results were read as not
reproduced and that the decoding is biased below chance; in reply the usual
cluster test was carried through for every claim but `layer2-pca-307`, and with
the adopted readings it changes no outcome. Round 2 found sentences the outputs
did not support and that the record did not say the filter choice was not blind,
which were corrected, and all seven snapshots were then checked. The author
asked a reader no questions. The first full run failed because OSF refused it
with error 429 after hundreds of small requests, and the reader now sends about
20. The final run took 57 minutes at first, and the two notebooks 20 and 49
minutes at the end, on another machine, where the ICA differs slightly and a few
edges moved by one bin with no outcome changed.

In snapshots 1.0.2 to 1.0.5, `electrodes.tsv` gives channel positions for
sub-008 and sub-014 that are rotated by 90 degrees against those of the other 16
participants, up to 12 and 13 cm from the positions in the `.set` files (major);
no README or change log before 1.1.0 names them, and 1.1.0 corrected them. The
other findings on the data are minor. The README of 1.1.0 warns that the
locations in the `.set` files of these two subjects are wrong, but in 1.1.0 the
two sources agree within 0.005 cm, so the warning does not apply. Snapshot 1.1.0
has no `participants.tsv` or `participants.json`, so age and gender must be
taken from an older snapshot. The events dictionary describes a column `value`
that the tables call `trial_value`, gives the onset in milliseconds where the
values are seconds, and does not describe duration, sample or response_time,
which hold no value in any participant. Every participant has 882 to 889 trials
where the paper says 900, with 11 to 18 images shown once and 60 to 84 trials
per repeat condition where the paper says 75, and the authors' own epochs have
the same counts. In the paper's code and deposit, the epochs show no sign of the
ICA the Methods describe: they equal the recordings after a band-pass filter
alone, with a correlation above 0.999 from 1 to 28 Hz, and keep their full rank
of 70. The cluster test the code calls keeps the observed clusters fixed in
every permutation, which the Methods do not say, and finds a cluster in 13.3% of
300 draws without an effect, against 6.3% for the usual test. The Methods state
100 decoding iterations and 5000 permutations and no smoothing, where the
scripts use 10 and 1000 and smooth over 5 x 5 bins. The scripts for Figure 4A
use a t-test per bin without cluster correction where the legend names a cluster
test, and their deposited output is not the published figure. The decoding splits
trials without balancing the conditions, so shuffled labels give a mean accuracy
of 0.473 to 0.489 and not 0.5, which makes the tests conservative. In the paper,
the text ends the decoding of new against immediate scrambled faces at 1500 ms
and Figure 2A at about 1060 ms, Equation 1 and the section on the modified RDMs
give alpha and beta opposite meanings, and ranking layer 16 by value, as
Equation 1 does, gives the Sharpening RDMs blocks that Figure S3 does not show.
The questions put to the paper's authors are whether ICA was applied to the data
behind the figures and by what rule, which filter was applied, which iterations,
permutations and smoothing are behind the published figures, which port of
VGG-Face and image preparation were used and whether the nodes were
standardised, how the untrained network was set up, whether layers 2 to 14 were
taken after the ReLU and all nodes or only active ones counted, how layer 16 was
ranked, which values the Fatigue parameters had, and which test and data made
Figure 4A.

The author's points on the protocol: the entry check rejects any image reader,
though here the images are stimuli, and their bitmap bytes were decoded with
numpy; one seed per claim does not say what to do when claims share a costly
step, and the seed of the first claim that needs it was used; the rule against
downloading files to disk does not say whether temporary caches are allowed
during development, and some were kept in the temporary directory; the 60 minute
limit needed two notebooks, which repeats the preprocessing; the claims file
places the images on OSF, but the dataset holds them and they were read from
there; the claims file's rule for time windows takes the last significant bin,
so a stray late interval moves the offset, and it was followed with the result
for overlapping intervals also shown; `measured` needs one value per expected
value, which is impossible when a window has no interval, and it was left out
for `fig4a-fatigue-layers-10-12`; and any edit to the entry, even to its README,
forces a full rerun, so the conclusions were written before the final run and
then checked against it.

`summaries/lu-2023-01.md`:

The paper's main EEG findings on facial repetition suppression hold up in this data, while its network findings hold only in part. New and immediately repeated faces were the easiest to tell apart, and the effect weakened with delay for familiar, unfamiliar and scrambled faces, though several time windows differed from the paper's. The Fatigue model matched the EEG better than the Sharpening model, with significant similarity in 8 layers against 5. The layers and times of that match differed from the paper's, and the finding that Sharpening shows almost no similarity did not reproduce. The most likely reason is that the network used here differs from the paper's, whose scripts for modifying it are not deposited.

## End of run

15 turns, 1 minutes, $1.32 at API prices, result: success.
