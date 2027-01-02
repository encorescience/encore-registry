# moerel-2025 · claims · run 53332768360

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 24,198p docs/protocol.md
```

```
the paper before anyone analyses the data, and every method the analysis uses
comes from the paper. Where the paper leaves a method open, the choice made is
stated as an assumption, and the outcome is marked as resting on it.

Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
workflow (roles `claims`, `claims-check` and `answer`), the only runs that
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader
[... 154 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-scan-nsaf101.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls -la paper
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 337 more lines not kept]
```

**Agent**

The main text and Methods are complete. Next, the linked code on OSF.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf; cd $TMPDIR/osf; curl -sSL -m 60 "https://api.osf.io/v2/nodes/yjxkn/files/osfstorage/?page[size]=100" -g | head -c 300; echo; python3 - <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(u,timeout=60))
def walk(u,p):
    while u:
        d=g(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder': print(p+a['name']+'/'); walk(x['relationships']['files']['links']['related']['href'],p+a['name']+'/')
            else: print(p+a['name'],a['size'],a['date_modified'],a['extra']['hashes'].get('sha256','')[:12],x['links']['download'])
        u=d['links'].get('next')
walk("https://api.osf.io/v2/nodes/yjxkn/files/osfstorage/","")
d=g("https://api.osf.io/v2/nodes/yjxkn/"); print(d['data']['attributes']['title'],d['data']['attributes']['description'])
for k in ('children','registrations'): print(k,[ (x['id'],x['attributes']['title']) for x in g(f"https://api.osf.io/v2/nodes/yjxkn/{k}/")['data']])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for p in 5dq83:step1.m nvdpt:step2a.m 5c9xt:step2b.m 4b6ef:step3a.m vw4dg:step3b.m p9tkr:bfwrap.m grvtf:Figure1.png qh2bn:Figure2.png 5wh6e:Figure3.png; do curl -sSL -m 120 -o ${p#*:} https://osf.io/download/${p%%:*}/; done; ls -l; pwd; cat step1.m step2a.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat step2b.m bfwrap.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat step3a.m
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat step3b.m
```

Result: the fetched text is not kept.

```
%% RPS markov chain
% 
% Predict the response of the player based on N previous trials. We use the
% accuracy as a measure of predictability of the player. We use different
% window sizes of 5 - 100 previous trials.
%
% Toolboxes needed: n/a
%
% Notes:
%   - We excluded pair 10 (major CMS issues for ppt 2), 23 (no triggers),
%   and 24 (major CMS issues for ppt 2 - first 32 trials only)

clearvars; clc;

%% Set the path
path_to_data = '../data';

%% Set parameters
pair_ids = [1:9,11:22,25:34];   % Pair IDs (Pair 10 (major CMS issues for ppt 2), 23 (no triggers), and 24 (major CMS issues for ppt 2 - first 32 trials only) were excluded)
num_pairs = size(pair_ids,2);   % Number of pairs
[... 333 more lines not kept]
```

```
%% Plot the behavioural responses
%
% Toolboxes needed: 
% daviolinplot: https://www.mathworks.com/matlabcentral/fileexchange/136524-daviolinplot-beautiful-violin-and-raincloud-plots
%
% Notes:
%   - We excluded pair 10 (major CMS issues for ppt 2), 23 (no triggers),
%   and 24 (major CMS issues for ppt 2 - first 32 trials only)

clearvars; clc;

%% Set the path
path_to_data = '../data';
if ~exist(fullfile(path_to_data,'derivatives','plots'),'dir')
    mkdir(fullfile(path_to_data,'derivatives'),'plots');
end

%% Set parameters
pair_ids = [1:9,11:22,25:34];   % Pair IDs (Pair 10 (major CMS issues for ppt 2), 23 (no triggers), and 24 (major CMS issues for ppt 2 - first 32 trials only) were excluded)
num_pairs = size(pair_ids,2);   % Number of pairs
[... 292 more lines not kept]
```

```
%% Plot decoding
%
% Toolboxes needed: fieldtrip (we used version 20240110 here), cosmomvpa,
% bayesfactor wrapper (included, see https://github.com/LinaTeichmann1/BFF_repo).
%
% Notes:
%   - We excluded pair 10 (major CMS issues for ppt 2), 23 (no triggers),
%   and 24 (major CMS issues for ppt 2 - first 32 trials only)

clearvars; clc;

%% Set the path
path_to_data = '../data';
if ~exist(fullfile(path_to_data,'derivatives','plots'),'dir')
    mkdir(fullfile(path_to_data,'derivatives'),'plots');
end

%% Set parameters
pair_ids = [1:9,11:22,25:34];   % Pair IDs (Pair 10 (major CMS issues for ppt 2), 23 (no triggers), and 24 (major CMS issues for ppt 2 - first 32 trials only) were excluded)
num_pairs = size(pair_ids,2);   % Number of pairs
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; python3 -c "
from PIL import Image
for i in (1,2,3):
    im=Image.open(f'Figure{i}.png').convert('RGB'); print(im.size); im.thumbnail((1900,1900)); im.save(f'f{i}.png')
" || (which convert magick; pip list 2>/dev/null | grep -i -E "pillow|opencv|imageio|matplotlib")
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/Figure1.png"
}
```

Result: no output.

## Prompt

[Image: original 6648x8641, displayed at 1538x2000. Multiply coordinates by 4.32 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/Figure2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/Figure3.png"
}
```

Result: no output.

**Message**

[Image: original 10935x10911, displayed at 1932x1928. Multiply coordinates by 5.66 to map to original image.]

Result: no output.

**Message**

[Image: original 10926x10892, displayed at 1932x1926. Multiply coordinates by 5.66 to map to original image.]

**Agent calls Bash**

```bash
cd  ls papers/datasets | grep moerel; cat papers/datasets/moerel-2025.yaml; grep -l "Bayes" claims/*.yaml | head; grep -A12 "^# " claims/zhang-2025.yaml 2>/dev/null | head -60; grep -h -i -A6 "bayes factor" claims/*.yaml | head -40
```

```
moerel-2022.yaml
moerel-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/scan/nsaf101
title: Neural decoding of competitive decision-making in Rock–Paper–Scissors
datasets:
- archive: openneuro
  id: ds006761
  relation: primary
claims/aksenov-2026.yaml
claims/ammann-2025.yaml
claims/armstrong-2026.yaml
claims/arsenault-2019.yaml
claims/ashworth-2025.yaml
claims/atanas-2023.yaml
claims/baden-2016.yaml
claims/baker-2024.yaml
claims/bayles-2018.yaml
claims/bayles-2019.yaml
[... 40 more lines not kept]
```

**Agent**

The paper gives no numeric evidence threshold, so I'm measuring the plotted Bayes factors in the full-size figures to see what level the authors treat as evidence.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m pip install -q --target $TMPDIR/pylib pillow numpy scipy 2>&1 | tail -2; mkdir -p scr; cat > scr/m.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/pylib')
import numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
for f,lim in ((2,8),(3,6)):
    im=np.asarray(Image.open(f'{sys.argv[1]}/osf/Figure{f}.png').convert('RGB')).astype(int)
    H,W,_=im.shape; k=W/1932
    rows=[(630,712,'AB'),(1612,1694,'CD')] if f==2 else [(a+o,a+o+56,n+g) for a,n in((656,'AB'),(1638,'CD')) for o,g in((0,' win'),(76,' los'),(151,' dif'))]
    for y0,y1,n in rows:
        for side,(x0,x1) in enumerate(((134,878),(1046,1792))):
            s=im[int(y0*k):int(y1*k),int(x0*k):int(x1*k)]
            # axis zero line: long dark row
            dark=(s.max(2)<40); rs=np.where(dark.mean(1)>.25)[0]
            g=(abs(s-127).max(2)<=6)  # grey ring of circles
            lab,_=nd.label(g,np.ones((3,3)))
            out=[]
            for sl in nd.find_objects(lab):
                h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
                if 90<h<190 and .85<h/w<1.15: out.append(((sl[1].start+sl[1].stop)/2,(sl[0].start+sl[0].stop)/2))
            out.sort()
            # split dark rows into lines
            ls=np.split(rs,np.where(np.diff(rs)>1)[0]+1) if len(rs) else []
            c=[l.mean() for l in ls]
            print(f,n[side]+n[2:],'H',s.shape,'lines',[round(x,1) for x in c],len(out),[round(o[1],1) for o in out],flush=True)
E
time python3 -I scr/m.py $TMPDIR
```

```
2 A H (464, 4211, 3) lines [np.float64(19.5), np.float64(297.0), np.float64(441.0)] 20 [334.5, 278.5, 267.5, 290.5, 314.5, 359.5, 366.5, 372.5, 264.5, 195.5, 220.5, 259.5, 275.5, 279.5, 280.5, 301.5, 325.5, 256.5, 224.5, 271.5]
2 B H (464, 4222, 3) lines [np.float64(19.5), np.float64(297.0), np.float64(441.0)] 17 [398.5, 403.5, 399.0, 400.5, 381.5, 390.5, 390.5, 355.5, 354.5, 351.5, 397.0, 364.5, 379.5, 279.5, 211.5, 239.5, 289.5]
2 C H (464, 4211, 3) lines [np.float64(17.5), np.float64(294.5), np.float64(439.0)] 2 [387.5, 394.5]
2 D H (464, 4222, 3) lines [np.float64(17.5), np.float64(294.5), np.float64(439.0)] 1 [390.5]
3 A win H (317, 4208, 3) lines [np.float64(153.0), np.float64(297.0)] 20 [185.5, 154.5, 139.5, 154.5, 174.5, 210.5, 224.5, 227.5, 139.5, 89.5, 142.5, 164.5, 179.5, 184.5, 174.5, 197.5, 197.5, 159.5, 124.5, 141.5]
3 B win H (317, 4219, 3) lines [np.float64(153.0), np.float64(297.0)] 19 [250.5, 216.5, 251.5, 241.5, 225.5, 237.5, 234.5, 212.5, 223.5, 208.5, 211.5, 186.5, 233.5, 208.5, 232.5, 109.5, 102.5, 85.0, 119.5]
3 A los H (317, 4208, 3) lines [np.float64(150.5), np.float64(295.0)] 1 [69.5]
3 B los H (317, 4219, 3) lines [np.float64(150.5), np.float64(295.0)] 8 [248.5, 240.5, 250.5, 250.5, 239.5, 242.5, 235.5, 238.5]
3 A dif H (317, 4208, 3) lines [np.float64(154.5), np.float64(299.0)] 0 []
3 B dif H (317, 4219, 3) lines [np.float64(154.5), np.float64(299.0)] 0 []
3 C win H (317, 4208, 3) lines [np.float64(154.5), np.float64(299.0)] 1 [237.5]
3 D win H (317, 4219, 3) lines [np.float64(154.5), np.float64(299.0)] 1 [236.5]
3 C los H (316, 4208, 3) lines [np.float64(152.5), np.float64(297.0)] 1 [252.0]
3 D los H (316, 4219, 3) lines [np.float64(152.5), np.float64(297.0)] 2 [235.5, 247.5]
3 C dif H (316, 4208, 3) lines [np.float64(156.0), np.float64(300.0)] 20 [175.5, 214.5, 224.5, 209.5, 223.5, 223.5, 218.5, 218.5, 187.5, 205.5, 213.5, 224.5, 206.5, 164.5, 210.5, 186.5, 224.5, 222.5, 218.5, 215.5]
3 D dif H (316, 4219, 3) lines [np.float64(156.0), n
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > scr/m2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/pylib')
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
for f in (2,3):
    im=np.asarray(Image.open(f'{sys.argv[1]}/osf/Figure{f}.png').convert('RGB')).astype(int)
    k=im.shape[1]/1932
    rows=[(630,712,'AB'),(1612,1694,'CD')] if f==2 else [(a+o-3,a+o+56,n+g) for a,n in((656,'AB'),(1638,'CD')) for o,g in((0,' win'),(76,' los'),(151,' dif'))]
    px=17.33 if f==2 else 23.1
    for y0,y1,n in rows:
        for side,x0 in enumerate((168,1081)):
            s=im[int(y0*k):int(y1*k)]
            dark=s[:,int((x0-20)*k):int((x0+700)*k)].max(2)<40; rs=np.where(dark.mean(1)>.25)[0]
            ls=np.split(rs,np.where(np.diff(rs)>1)[0]+1); ax=[l.mean() for l in ls if 100<l.mean()<400][0]
            out=[]
            for i in range(20):
                xc=int((x0+i*35.5)*k); best=None
                for d in range(-25,26,5):
                    c=s[:,xc+d]; nb=(c.min(1)<238)
                    idx=np.where(nb)[0]
                    for r in np.split(idx,np.where(np.diff(idx)>1)[0]+1):
                        if 85<len(r)<150 and (best is None or len(r)>best[0]): best=(len(r),r.mean())
                out.append('NA' if best is None else '%.2g'%10**((ax-best[1])/px))
            print(f,n[side]+n[2:],'D',*out[:8],'| R',*out[8:16],'| F',*out[16:],flush=True)
E
python3 -I scr/m2.py $TMPDIR
```

```
2 A D 0.0073 12 54 2.5 0.1 0.00042 NA NA | R 80 7.7e+05 2.8e+04 1.6e+02 19 11 9.6 0.59 | F 0.024 2.3e+02 4.9e+03 32
2 B D 3.2e-07 1.5e-07 1.6e-06 2.3e-07 8.2e-07 1.5e-06 1.2e-06 1.4e-05 | R 4.3e-06 4.3e-06 0.00045 0.00051 0.00077 1.9e-06 NA 1.9e-05 | F 11 9.2e+04 2.2e+03 2.9
2 C D 0.0078 0.039 0.034 0.044 7.8 0.026 0.03 6.9 | R 4.6e-06 0.11 4.6 1.8 4 0.63 0.034 0.94 | F 1.8e-06 0.00042 NA 0.075
2 D D 44 2.5e+02 4.3e+03 26 5.3 0.55 9 20 | R 3.1e-06 0.013 0.0016 0.0031 0.0053 0.0024 0.006 0.0011 | F 2.1e-05 0.0053 0.25 0.05
3 A win D 0.041 0.91 4 0.91 0.12 0.0034 NA NA | R 4 4.6e+02 3 0.33 0.075 0.045 0.12 0.012 | F 0.012 0.55 18 3.3
3 B win D 6.6e-05 2.2e-05 0.0031 6e-05 0.00016 NA 0.00023 0.00031 | R 0.0029 NA 0.0042 0.0031 0.037 0.00033 0.0042 0.00033 | F 80 1.6e+02 5.9e+02 30
3 A los D 0.026 2.6 3.1 0.52 0.12 0.008 0.018 0.0097 | R 4.7 4.8e+02 3.4e+03 2.3e+02 84 76 19 10 | F 0.47 1e+02 2.8e+02 2.1
3 B los D 6.3e-05 0.00013 5.2e-05 5.2e-05 0.00015 0.00011 0.00022 0.0053 | R 0.00016 0.00031 0.011 0.014 0.0036 0.00031 0.0032 0.004 | F 0.024 1.9e+02 0.58 0.029
3 A dif D NA NA NA NA NA NA 0.004 0.004 | R NA 0.0088 0.26 0.02 0.064 0.096 0.016 0.079 | F 0.0032 0.039 0.0059 NA
3 B dif D NA 0.0072 0.0097 NA NA 0.0029 NA 0.0036 | R 0.0048 NA 0.0031 0.0036 0.0032 NA NA 0.0032 | F 1.6 NA 0.32 0.058
3 C win D 0.64 0.14 0.096 0.35 1.9 0.064 0.035 0.95 | R 0.016 0.043 0.35 0.86 0.39 0.0097 0.024 0.022 | F 0.00027 0.0036 0.012 0.02
3 D win D 3.1 0.43 3.8 0.86 1.6 0.026 0.013 0.21 | R 0.0003 0.78 0.11 0.43 3.5 3.8 3.1 0.35 | F 0.00028 0.0053 0.0097 0.008
3 C los D NA 0.035 0.048 0.016 0.78 0.058 0.12 1.6 | R 5.4e-05 0.32 2.3 0.43 1.9 11 0.21 5.7 | F 0.00031 0.011 0.0032 1.2
3 D los D 3.1 1.9e+02 2.5e+03 7.7 0.64 2.6 1.3e+02 26 | R NA 0.0029 0.0029 NA 0.00027 8.5e-05 0.00031 NA | F 0.0065 0.17 4.2 0.86
3 C dif D 0.15 0.0031 NA 0.0051 NA NA 0.0029 0.0029 | R 0.045 0.0076 0.0034 NA 0.0068 0.45 0.0046 0.05 | F NA NA 0.0029 0.0029
3 D dif D NA 0.083 0.041 NA 0.0029 0.02 0.5 0.011 | R 0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/moerel-2025.yaml <<'E'
# Claims for Moerel et al. (2025), "Neural decoding of competitive decision-making in
# Rock-Paper-Scissors", doi:10.1093/scan/nsaf101. Data: OPENNEURO ds006761.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-02, protocol as stated in docs/protocol.md. No data of the dataset were looked at.
#
# TEXT READ. The full text as served by PubMed Central (PMC12628313, JATS flattened), with main text,
# Methods and figure legends. It names no supplement. No PDF was supplied. The figures were read from
# the authors' own PNG files in the OSF project below (figures/Figure1.png to Figure3.png).
#
# CODE READ. OSF project yjxkn (doi:10.17605/OSF.IO/YJXKN), folder code/, files dated 2025-01-10. OSF
# has no commits, so the first 12 characters of each sha256 are given. Called [S1] and so on below.
#   [S1]  step1_preprocessing.m      897eddd1d3cc   epoching, channel repair, down-sampling
#   [S2a] step2a_decoding.m          04da3c1d1144   baseline, time bins, decoding, searchlight
#   [S2b] step2b_markovchain.m       8dad11fbfa3c   Markov chain
#   [S3a] step3a_plot_Fig1.m         10699e7e94bf   behavioural measures and Figure 1
#   [S3b] step3b_plot_Fig2_Fig3.m    d77b10794a23   Bayes factors, Figures 2 and 3
#   [BF]  helper_files/bayesfactor_R_wrapper.m  a8a7f97f9bb5   call to ttestBF in R
# The project also holds example data and derivatives of pair 1. They were not opened.
#
# DATA THE PAPER USED. 68 participants in 34 pairs were recorded and 3 pairs excluded, leaving 31 pairs
# (62 participants; 38 female, 22 male, 2 non-binary; mean age 27.85, SD 6.73). [S1] names the excluded
# pairs as 10 and 24 (CMS problems for one player) and 23 (no triggers), and uses pairs 1-9, 11-22, 25-34.
# Each pair played 480 games in 12 blocks of 40. A game is Decision (0-2 s), Response (2-4 s) and
# Feedback (4-5 s). EEG: BioSemi, 64 channels per player, 2048 Hz, both players in one BDF file per
# pair. By [S1], player 1 is channels 2-A1 to 2-B32 and player 2 is channels 1-A1 to 1-B32, a
# deliberate swap. By [S2a] the events file gives each player's response (1 Rock, 2 Paper, 3 Scissors,
# not above 0 when there was none) and the outcome (1 draw, 2 player 1 wins, 3 player 2 wins), with
# trial onsets in samples; the participants file lists the noisy channels of each player.
#
# [WINNER] Overall match winner: the player with more wins over all 480 games (Results, Behavioural
# strategies and biases, paragraph 3). A game with one missing response is won by the other player
# (Methods, Stimuli and experiment) and counts here, as in [S3a] and [S3b].
#
# [DECODING] The method shared by all claims of Figures 2 and 3.
#   1. Pre-processing (Methods, EEG acquisition and pre-processing). Common average reference over the
#      64 channels; epochs from -200 to 5000 ms around Decision onset; no filter; the listed noisy
#      channels interpolated from neighbours (ft_channelrepair, distance 0.5 in normalised space);
#      down-sampling to 256 Hz. The Methods re-reference first. [S2a] re-references after the repair
#      and down-sampling. The Methods' order is the main result and the code's order is a variant.
#   2. Separate epochs for Decision, Response and Feedback, each baseline corrected on the 200 ms before
#      its own screen, then averaged into 250 ms bins, 20 in all (Methods). Samples on a bin edge are
#      left out ([S2a]).
#   3. The first game of every block is removed for all four analyses, as it has no previous game
#      ([S2a]; the Methods do not mention it). Games where the decoded response is missing are removed
#      (Methods); by [S2a] only the decoded response counts, so a game stays when another one is missing.
#   4. Per participant and bin: 10 folds balanced over the three responses (cosmo_chunkize, [S2a]); in
#      each fold and response 20 pseudo-trials, each the mean of 4 trials (Methods; drawn at random by
#      cosmo_average_samples, [S2a]); LDA with regularisation 0.01 on the 64 channel voltages, trained on
#      nine folds and tested on the tenth; accuracy averaged over the three responses (Methods).
#      Chance is 1/3. Toolbox: CoSMoMVPA 1.1.0.
#   5. The random draws: [S2a] sets rng(pair index) and seed 1 for the averaging. Outside MATLAB these
#      cannot be repeated exactly. One fixed seed is the standard choice; other seeds are shown as
#      variants, as a Bayes factor near a cut may move across it.
#
# [BAYES] Evidence against chance, per bin, over the 62 participants (Figure 2) or the 31 winners and 31
# losers (Figure 3). Methods, Statistics: directional Bayesian t-tests in the R BayesFactor package with
# a null interval from d = 0 to d = 0.5. The Methods do not say what the denominator is or give the
# prior; [S3b] and [BF] settle both: ttestBF(x = accuracy - 1/3, mu = 0, rscale = "medium",
# nullInterval = c(0.5, Inf)), first value, which is d > 0.5 against the point d = 0. The
# ratio of d > 0.5 to 0 < d < 0.5, another reading of "null interval", is shown as a variant.
#
# [CUT] OPEN: the Bayes factor that counts as information being present. The legend of Figure 2 says
# only that values above 1 show evidence for above chance decoding, and no numeric cut is stated. The
# legend's line of 1 cannot be the one the Results use, since Figure 3D shows winners above 1 in several
# bins while the text says winners did not encode previous trials. The Results call a maximum of 4
# "anecdotal" and a maximum of 8 "evidence", so the cut lies between. The readings are
#   (a) low cut, a Bayes factor that rounds to more than 4 (4.5 or above);
#   (b) high cut, a Bayes factor that rounds to 8 or more (7.5 or above).
# A claim that information is present, or present in losers only, is run under both. A claim of absence
# alone is judged on the low cut, the stricter one for it. The customary cut of 3 (in the work the
# Methods cite, Kass and Raftery 1995) is a variant only: read off Figure 3D, winners reach about 3 to 4.
# "Present in a phase" means at least one bin of that phase passes, as the paper reports the maximum.
#
# PRINTED BAYES FACTORS are in the criteria and must be shown beside the computed maxima. They are not
# in `expected`, because a Bayes factor of this kind moves by far more than 10% with the random
# pseudo-trials. The paper reports no p-value and no numeric interval, so no claim has `statistics`.
#
# VALUES READ FROM FIGURE 1 carry an absolute tolerance, given with its reason in the criterion, since
# 10% of a percentage near chance would be wider than the effects shown.
#
# TENSION WITHIN THE PAPER, for the author to know: the Abstract says losers "uniquely" represented prior
# trials, while the Results say the direct comparison of winners and losers mostly favours no
# difference. Both are claims here (fig3c, fig3d and fig3-no-group-difference).
schema_version: 2
paper: doi:10.1093/scan/nsaf101
claims:
- id: fig1c-winner-loser-close
  statement: Although some pairs had a clear winner, the overall match winner and loser performed very
    similarly in many pairs.
  source: Results, Behavioural strategies and biases, paragraph 3; Figure 1C
  quote: although there was a clear winner for some pairs, the overall match winner and loser performed
    very similar in many pairs
  expected:
  - quantity: median over pairs of the percentage of games won by the overall match winner (read from Figure 1C)
    value: 35.1
    tolerance: 0.5
    unit: percent
  - quantity: median over pairs of the percentage of games won by the overall match loser (read from Figure 1C)
    value: 31.7
    tolerance: 0.5
    unit: percent
  - quantity: median over pairs of the percentage of draws (read from Figure 1C)
    value: 33.5
    tolerance: 0.5
    unit: percent
  criterion: Winner as in [WINNER]. Per pair, the percentage of games won by the winner, won by the loser
    and drawn (Methods, Behavioural analysis). By [S3a] games in which either player gave no response are
    left out of these percentages; the text does not say so, and the other reading keeps all 480 games.
    The paper gives no number for "very similar" or "many", so the claim is judged on the
    distribution it shows. Reproduced when the three medians match Figure 1C under either reading;
    partially reproduced when one or two do. The tolerance is 0.5 points, the accuracy of reading
    the white median lines. The winner minus loser difference of every pair is shown.
- id: fig1d-rock-most-played
  statement: There was a bias towards Rock. 51.61% of participants had Rock as their most played response,
    33.87% Paper and 14.52% Scissors.
  source: Results, Behavioural strategies and biases, paragraph 3; Figure 1D, left pie chart
  quote: there was a bias towards Rock, 51.61% of participants had Rock as their most played response,
    followed by Paper (33.87%). Only 14.52% of participants had Scissors as their most played response
  expected:
  - quantity: participants whose most played response is Rock
    value: 51.61
    tolerance: 5.161
    unit: percent
  - quantity: participants whose most played response is Paper
    value: 33.87
    tolerance: 3.387
    unit: percent
  - quantity: participants whose most played response is Scissors
    value: 14.52
    tolerance: 1.452
    unit: percent
  criterion: Per participant, the response chosen most often (Methods, Behavioural analysis), then the
    share of the 62 participants for each response. The printed values are 32, 21 and 9 of 62. The games
    counted are open in the text. The readings are (a) games in which both players responded, as in
    [S3a]; (b) all games in which the participant responded. Ties go to the first of Rock, Paper,
    Scissors, as the sort in [S3a] does; any tie is reported. Reproduced when all three values are within
    tolerance under one reading; partially reproduced when only the order Rock, Paper, Scissors holds.
- id: fig1d-response-bias-spread
  statement: Participants varied in how strongly they were biased towards one response option, as shown by
    how often their most, mid and least chosen responses were played.
  source: Results, Behavioural strategies and biases, paragraph 3; Figure 1D, raincloud plots
  quote: The data illustrate that there was a spread in participants’ bias towards one option
  expected:
  - quantity: median over participants of the percentage of the most played response (read from Figure 1D)
    value: 35.7
    tolerance: 0.5
    unit: percent
  - quantity: median over participants of the percentage of the mid played response (read from Figure 1D)
    value: 33.6
    tolerance: 0.5
    unit: percent
  - quantity: median over participants of the percentage of the least played response (read from Figure 1D)
    value: 30.7
    tolerance: 0.5
    unit: percent
  criterion: Per participant, the percentages of Rock, Paper and Scissors sorted from most to least played
    (Methods, Behavioural analysis), with the two readings of the games counted given in
    fig1d-rock-most-played. The paper gives no measure of "spread", so the claim is judged on the
    distribution it shows. Reproduced when the three medians match under one reading; partially
    reproduced when one or two do. The tolerance is 0.5 points, the accuracy of reading the white median
    lines. The range of the most played percentage is reported beside the figure's (about 34 to 46).
- id: fig1d-scissors-under-selected
  statement: Scissors was generally under-selected.
  source: Discussion, paragraph 1; Figure 1D, pie charts
  quote: There were variations between players, but Rock was generally over-selected and Scissors
    under-selected
  criterion: The paper's evidence is the pie charts of Figure 1D, which show for the most, mid and least
    chosen responses the share of participants for each option. Computed as in fig1d-rock-most-played,
    with its two readings and its rule for ties. Reproduced when, under one reading, Scissors has the
    smallest share of the most played pie and the largest share of the least played pie, as in the figure;
    partially reproduced when one of the two holds. The paper reports no test.
- id: fig1e-bias-to-change
  statement: Many participants were biased towards changing their response from one game to the next,
    whether the previous game was won, lost or drawn.
  source: Results, Behavioural strategies and biases, paragraph 3; Figure 1E
  quote: Many participants were biased towards changing their response, regardless of the outcome of the
    previous game
  expected:
  - quantity: median over participants of the percentage of response changes after a win (read from Figure 1E)
    value: 75.5
    tolerance: 1
    unit: percent
  - quantity: median over participants of the percentage of response changes after a loss (read from Figure 1E)
    value: 72.7
    tolerance: 1
    unit: percent
  - quantity: median over participants of the percentage of response changes after a draw (read from Figure 1E)
    value: 72.9
    tolerance: 1
    unit: percent
  criterion: Per participant, the percentage of games whose response differs from that of the game before,
    split by the participant's outcome in the game before (Methods, Behavioural analysis). By [S3a] the
    first game of each block is skipped, as is any pair of games in which either player missed a
    response. Chance is 66.7% (Figure 1 legend). The paper reports no test and no number for "many"; it is
    read as more than half of the 62 participants, which the figure's medians show. Reproduced when
    the median is above 66.7% after wins, losses and draws and all three medians are within tolerance;
    partially reproduced when they are above 66.7% but not all within tolerance, or above it for
    only one or two outcomes. The tolerance is 1 point, the accuracy of reading the white median lines on
    this wider axis.
- id: fig1f-markov-above-chance
  statement: Most participants were not completely unpredictable. A Markov chain predicted their next
    response with above-chance accuracy.
  source: Results, Behavioural strategies and biases, paragraph 3; Figure 1F
  quote: The data show that most participants were not completely unpredictable, as the Markov chain accuracy
    was above chance
  expected:
  - quantity: mean accuracy over participants, window of 5 games (read from Figure 1F)
    value: 35.5
    tolerance: 1
    unit: percent
  - quantity: mean accuracy over participants, window of 100 games (read from Figure 1F)
    value: 39.7
    tolerance: 1
    unit: percent
  criterion: A Markov chain predicts each response from the participant's previous games, for windows of 5 to
    100 games in steps of 1 (Methods, Behavioural analysis). The Methods give no more, so the rest follows
    [S2b], including its starting counts of 1 per transition and 3 per response, its use of all games so
    far until the window is filled, its prediction of the most frequent follower of the last given
    response (ties to the first of Rock, Paper, Scissors), its treatment of missing responses, and accuracy over
    games 3 to 480. Chance is 33.3%. The paper names no test and no window for "most participants". The
    readings are more than half of the 62 participants above 33.3% (a) at every window; (b) in
    accuracy averaged over windows; (c) at the longest window, 100. Reproduced when one reading holds, the
    lower bound of the 95% confidence interval of the group mean (t-based, [S3a]) is above 33.3% at every
    window, as in the figure, and the two means are within tolerance; partially reproduced when a
    reading holds but another part fails. The tolerance is 1 point, for reading the thick line.
- id: fig2a-own-response-decision
  statement: The player's own response was encoded in the EEG during the Decision phase, before they were
    asked to respond.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2A
  quote: information about the player’s own response was encoded in the EEG signal during the Decision phase
    (max BF = 57)
  criterion: Decoding of the participant's response in the current game as in [DECODING], Bayes factors
    over 62 participants as in [BAYES]. Reproduced when at least one of the eight Decision bins (0 to 2 s)
    passes, under both readings in [CUT]; if the two readings differ, both are shown and the outcome
    rests on an assumption. Not reproduced when none passes. Shown beside the printed maximum
    of 57, which Figure 2A places at 0.5 to 0.75 s with a mean accuracy of about 35.7%.
- id: fig2a-own-response-response
  statement: The player's own response was encoded in the EEG during the Response phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2A
  quote: information about the player’s own response was encoded in the EEG signal during the Decision phase
    (max BF = 57) as well as the Response phase (max BF = 729,735)
  criterion: As fig2a-own-response-decision, for the eight Response bins (2 to 4 s). Shown beside the
    printed maximum of 729,735, which Figure 2A places at 2.25 to 2.5 s with a mean accuracy of about 38.5%.
- id: fig2a-own-response-feedback
  statement: The player's own response was encoded in the EEG during the Feedback phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2A
  quote: information about the player’s own response was encoded in the EEG signal ... and the Feedback phase
    (max BF = 16,028)
  criterion: As fig2a-own-response-decision, for the four Feedback bins (4 to 5 s). Shown beside the
    printed maximum of 16,028, which Figure 2A places at 4.5 to 4.75 s with a mean accuracy of about 36.8%.
- id: fig2b-opponent-response-absent-before-feedback
  statement: There was no information about the opponent's response during the Decision and Response phases.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2B
  quote: There was no information about the other player’s response during the Decision and Response phases
  criterion: A claim of absence, judged on the paper's test. Decoding of the opponent's response in the
    current game as in [DECODING], Bayes factors over 62 participants as in [BAYES]. Reproduced when none
    of the 16 bins from 0 to 4 s passes the low cut in [CUT]; not reproduced when any does. The
    largest Bayes factor and accuracy are given either way, with the number of bins below 1 (evidence for
    chance by the legend of Figure 2; the figure shows all 16 below 1).
- id: fig2b-opponent-response-feedback
  statement: The EEG contained information about the opponent's response during the Feedback phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2B
  quote: the EEG signal contained information about the other player’s response during the Feedback phase (max
    BF = 87,847)
  criterion: Decoding of the opponent's response in the current game, judged as in
    fig2a-own-response-decision for the four Feedback bins (4 to 5 s). Shown beside the printed
    maximum of 87,847, which Figure 2B places at 4.25 to 4.5 s with a mean accuracy of about 37.6%.
- id: fig2c-own-previous-decision
  statement: The player's own previous response was encoded during the Decision phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2C
  quote: there was evidence that the player’s own previous response was encoded during the Decision phase (max
    BF = 8)
  criterion: Decoding of the participant's response in the game before, judged as in
    fig2a-own-response-decision for the eight Decision bins (0 to 2 s). The printed maximum is 8, at the
    edge of the high cut in [CUT], so the two readings may differ. Figure 2C places it at 1 to
    1.25 s with a mean accuracy of about 35.2%.
- id: fig2c-own-previous-response-anecdotal
  statement: There was anecdotal evidence that the player's own previous response was encoded during the
    Response phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2C
  quote: the player’s own previous response was encoded during the Decision phase (max BF = 8), and anecdotal
    evidence during the Response phase (max BF = 4)
  criterion: Decoding of the participant's response in the game before as in [DECODING], Bayes factors over
    62 participants as in [BAYES], eight Response bins (2 to 4 s). "Anecdotal" is above 1 (the legend
    of Figure 2) and not past the cut in [CUT]. Reproduced when the largest Bayes factor is above 1 and
    does not pass, under either reading; partially reproduced when it passes both, which is stronger
    evidence than the paper reports; not reproduced when no bin is above 1. The printed maximum is 4.
- id: fig2d-opponent-previous-decision
  statement: The opponent's previous response was encoded during the Decision phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2D
  quote: there was information about the other player’s previous response during the Decision phase (max BF =
    16,659)
  criterion: Decoding of the opponent's response in the game before, judged as in
    fig2a-own-response-decision for the eight Decision bins (0 to 2 s). Shown beside the printed maximum
    of 16,659, which Figure 2D places at 0.5 to 0.75 s with a mean accuracy of about 37.0%.
- id: fig2-topographies
  statement: Encoding of current and previous decisions in the Decision and Response phases is distributed
    across the scalp, while in the Feedback phase posterior channels contribute strongly.
  source: Results, Neural decoding of player and opponent decisions, paragraph 1; Figure 2, topographies
  quote: the encoding of current and previous decisions during the Decision and Response phases is driven by
    distributed responses across the brain. This contrasts with the Feedback phase, where we see a strong
    contribution of posterior channels to the above chance decoding
  criterion: Channel searchlight, which repeats [DECODING] for each channel with its neighbours, averaged
    over participants and into 1 s bins (Figure 2 legend). The Methods use the main channel and 4 or 5
    neighbours; [S2a] asks cosmo_meeg_chan_neighborhood for a count of 4, which is a variant if it
    gives other clusters. The paper compares the maps by eye, with no measure or list of posterior
    channels, so the measure here is an assumption. It is the mean accuracy of posterior channels
    minus that of all others. The readings of "posterior" are (a) the P, PO, O and I channels; (b) the
    PO, O and I channels only. Reproduced when in Feedback the difference is above zero for both the own and
    the opponent's current response, and is larger there than in each 1 s bin of the Decision and Response
    phases for the own response, and than in each Decision bin for the own and opponent's previous
    responses. Partially reproduced when only the first part holds. Both readings are run. The maps are
    shown on the figure's scale (33.3 to 36%).
- id: fig3a-own-response-both-groups
  statement: The player's own response was encoded during the Response and Feedback phases in both overall
    match winners and losers.
  source: Results, Neural decoding of player and opponent decisions, paragraph 2; Figure 3A
  quote: The player’s own response was encoded in the EEG signal during the Response and Feedback phases for
    both winners (max BF = 573) and losers (max BF = 3,337)
  criterion: Accuracies of fig2a split by [WINNER], Bayes factors within the 31 winners and the 31
    losers as in [BAYES]. Reproduced when each group has at least one passing bin in Response (2 to 4 s) and
    at least one in Feedback (4 to 5 s), under both readings in [CUT]; partially reproduced when one
    to three of these four cells pass. If the two readings differ, both are shown and the outcome rests
    on an assumption. The printed maxima, 573 and 3,337, both lie in the Response phase in Figure 3A. The
    Decision phase, which the sentence leaves out, is reported as well.
- id: fig3b-opponent-response-feedback-only
  statement: In both winners and losers the opponent's response was encoded during the Feedback phase only.
  source: Results, Neural decoding of player and opponent decisions, paragraph 2; Figure 3B
  quote: Both groups showed neural information about the other player’s response during the Feedback phase only
  criterion: Accuracies of fig2b split by [WINNER], Bayes factors within each group as in [BAYES].
    Reproduced when each group has at least one passing bin in Feedback (4 to 5 s) and none of the 16 bins
    from 0 to 4 s, under both readings in [CUT]; partially reproduced when this holds for one group only. If
    the two readings differ, both are shown and the outcome rests on an assumption. The paper prints no
    Bayes factor for this finding.
- id: fig3c-own-previous-losers-only
  statement: Only losers showed encoding of their own previous response, during the Response phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 2; Figure 3C
  quote: only losers showed neural encoding of their own previous response during the Response phase (max BF =
    11)
  criterion: Accuracies of fig2c split by [WINNER], Bayes factors within each group as in [BAYES].
    Losers must have at least one passing bin in Response (2 to 4 s) and winners none. Where winners must
    have none can be read as (i) the Response phase, as this sentence says; (ii) all 20 bins, as the
    same paragraph ends with "whereas winners did not". Each is run under both cuts in [CUT]. Reproduced when
    it holds under (i) or (ii) at both cuts; partially reproduced when losers pass and winners pass too;
    not reproduced when losers have no passing bin. If the two cuts differ, both are shown and the outcome
    rests on an assumption. The printed maximum for losers is 11. That one group passes and the other
    does not is no test of their difference, which is fig3-no-group-difference.
- id: fig3d-opponent-previous-losers-only
  statement: Only losers showed encoding of the opponent's previous response, during the Decision phase.
  source: Results, Neural decoding of player and opponent decisions, paragraph 2; Figure 3D
  quote: only losers showed neural encoding of ... the other player’s previous response during the Decision
    phase (max BF = 2,382)
  criterion: Accuracies of fig2d split by [WINNER], Bayes factors within each group as in [BAYES]. Losers
    must have at least one passing bin in Decision (0 to 2 s) and winners none, in (i) the Decision phase or
    (ii) all 20 bins, with the readings, cuts and outcomes of fig3c-own-previous-losers-only. The printed
    maximum for losers is 2,382. Read off Figure 3D, winners reach about 3 to 4 in some Decision and Response
    bins, close below the low cut, so the winners' largest value is reported with other random seeds.
- id: fig3-no-group-difference
  statement: The direct comparison gave no evidence of strong differences between winners and losers, and most
    Bayes factors favoured no difference.
  source: Results, Neural decoding of player and opponent decisions, paragraph 2; Figure 3A to 3D, Difference rows
  quote: inter-group Bayes Factors did not provide direct evidence of strong differences between winners and
    losers—indeed, most Bayes Factors showed evidence for no difference between these groups
  criterion: A claim of absence, judged on the paper's test, a two-tailed Bayesian t-test per bin (Methods,
    Statistics). The Methods do not say whether it is paired or has a null interval; [S3b] settles both. It
    takes winner minus loser within each pair and calls ttestBF with mu = 0, rscale = "medium" and
    nullInterval = c(-0.5, 0.5), second value, which is an effect beyond 0.5 in either direction
    against d = 0. Reproduced when none of the 80 bins (20 bins, four analyses) passes the low cut in
    [CUT] and more than half are below 1 (evidence for no difference, by the legend's rule); not
    reproduced otherwise. The number below 1/3 and the largest value are reported; the figure shows nearly
    all bins below 1. The same test with no null interval, and with independent groups, are variants.
E
python tools/claims_check.py claims/moerel-2025.yaml paper/10.1093-scan-nsaf101.txt; grep -nE "—|\brather\b" claims/moerel-2025.yaml; python -c "
import yaml;c=yaml.safe_load(open('claims/moerel-2025.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/losers—indeed, most/losers ... indeed, most/; s/strategies and biases, paragraph 3/strategies and biases, paragraph 2/' claims/moerel-2025.yaml
grep -n "biases, paragraph\|^# strategies" claims/moerel-2025.yaml; grep -n "paragraph 3" claims/moerel-2025.yaml
python tools/claims_check.py claims/moerel-2025.yaml paper/10.1093-scan-nsaf101.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/moerel-2025.yaml` with 20 claims. The checker finds every quote and the schema is valid, with 0 problems. Nothing is committed.

**Text read**
- I read the PubMed Central full text (PMC12628313): main text, Methods and legends. It mentions no supplement.
- No PDF was supplied, so I read the figures from the authors' own PNG files on OSF.
- I read all five scripts and the Bayes factor wrapper in OSF project yjxkn. OSF has no commits, so the file records hashes and dates.
- I did not open the example data and derivatives in that project, or the dataset.

**Claims**

| | Number |
|---|---|
| Claims | 20 (6 behavioural, 9 on Figure 2, 5 on Figure 3) |
| With quotes | 20 |
| With criteria | 20 |
| With expected values | 5 |
| With statistics | 0 |

- **No statistics:** the paper reports only Bayes factors, with no p-values or numeric intervals.
- **Bayes factors:** the printed maxima are in the criteria, not in `expected`, because they shift by far more than 10% with the random pseudo-trials.
- **Values read from figures:** the Figure 1 medians and means were read off the plots. They carry tolerances of 0.5 or 1 point, with the reason stated.

**Details the paper leaves open, and the readings named**
- **Bayes factor that counts as evidence:** no cut is stated. The text calls 4 "anecdotal" and 8 "evidence", so the readings are a value that rounds to above 4, or to 8 or more. Claims of absence alone use the lower cut. This matters most for "losers only", because winners reach about 3 to 4 in Figure 3D.
- **Scope of "winners did not":** the same phase, or all 20 time bins.
- **Games counted for outcomes and response shares:** games where both players responded (the code), or all games (the participant's own responses, for the shares).
- **"Most participants" above chance in the Markov chain:** at every window, averaged over windows, or at window 100.
- **Posterior channels in the topographies:** P, PO, O and I, or PO, O and I only. The paper compares the maps by eye, so the measure is an assumption.
- **"Many", "very similar" and "spread":** no number is given, so these are judged on the plotted distributions.
- **Random seeds:** the MATLAB draws cannot be repeated exactly in other software.

**Settled by the code:** the Bayes factor prior and null intervals, the paired comparison of winners and losers, the removal of each block's first game, and the Markov chain details. The code re-references after channel repair while the Methods do it first, so the code's order is a variant.

**Missing from the paper:** numeric values for Figure 1C, 1E and 1F and the Figure 1D distributions, and a Bayes factor for Figure 3B. None of these stopped a claim from being written.

The Abstract says losers "uniquely" represent prior trials, but the paper's direct comparison of the groups mostly favours no difference. Both are recorded as claims.

## End of run

27 turns, 4 minutes, $1.57 at API prices, result: success.
