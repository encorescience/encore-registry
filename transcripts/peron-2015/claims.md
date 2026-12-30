# peron-2015 · claims · run 52366848972

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/peron-2015.yaml
```

```
<persisted-output>
Output too large (74.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/66b4da4c-d836-482d-a27c-6049f4b04336/tool-results/banvzkg38.txt

Preview (first 2KB):
# Claims for Peron, Freeman, Iyer, Guo & Svoboda (2015), "A Cellular Resolution Map of Barrel Cortex
# Activity during Tactile Behavior", Neuron 86:783-799, doi:10.1016/j.neuron.2015.03.027, tested on
# two datasets: CRCNS ssc-1 (folder crcns-ssc-1, doi:10.6080/K0TB14TN, the deposit the paper names)
# and CRCNS ssc-2 (folder crcns-ssc-2, its extension).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader). It updates the file first written 2026-11-09
# under protocol pilot-14, keeping ids where the finding is the same.
#
# Text read. The version of record with its Supplemental Information, as supplied under paper/
# (10.1016-j.neuron.2015.03.027.txt, PyMuPDF text of the journal PDF followed by the supplement):
# Summary, Results, Discussion, Experimental Procedures, figure legends, and the supplement (legends
# of Figures S1 to S7, Table S1, Supplemental Experimental Procedures). No PDF renderer was available
# in this run either, so figure panels were not viewed. The numbers printed inside Figure 3 survive
# in the extracted text; their order within each population (touch, mixed, whisking) is fixed by the
# L2/3 excitatory values, which match the Results only in that order (principal 12, 5, 12;
# surround 6, 2, 13). The Pearson r and p printed in Figures 8E, 8I and 8K are not in the text and
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; ls; ls datasets 2>/dev/null | grep -i ssc
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^## .*[Rr]eader/{p=1} /^## /{if(!/[Rr]eader/)p=0} p' docs/protocol.md | head -c 28000; ls -la paper; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc claims/peron-2015.yaml; head -c 28000 claims/peron-2015.yaml
```

```
1252 11637 76613 claims/peron-2015.yaml
# Claims for Peron, Freeman, Iyer, Guo & Svoboda (2015), "A Cellular Resolution Map of Barrel Cortex
# Activity during Tactile Behavior", Neuron 86:783-799, doi:10.1016/j.neuron.2015.03.027, tested on
# two datasets: CRCNS ssc-1 (folder crcns-ssc-1, doi:10.6080/K0TB14TN, the deposit the paper names)
# and CRCNS ssc-2 (folder crcns-ssc-2, its extension).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader). It updates the file first written 2026-11-09
# under protocol pilot-14, keeping ids where the finding is the same.
#
# Text read. The version of record with its Supplemental Information, as supplied under paper/
# (10.1016-j.neuron.2015.03.027.txt, PyMuPDF text of the journal PDF followed by the supplement):
# Summary, Results, Discussion, Experimental Procedures, figure legends, and the supplement (legends
# of Figures S1 to S7, Table S1, Supplemental Experimental Procedures). No PDF renderer was available
# in this run either, so figure panels were not viewed. The numbers printed inside Figure 3 survive
# in the extracted text; their order within each population (touch, mixed, whisking) is fixed by the
# L2/3 excitatory values, which match the Results only in that order (principal 12, 5, 12;
# surround 6, 2, 13). The Pearson r and p printed in Figures 8E, 8I and 8K are not in the text and
# were not read; no expected value rests on them. The data descriptors of both datasets
# (paper/ssc-1.data-description.txt, version 0.8; paper/ssc-2.data-description.txt, version 0.51)
# were read for what the datasets are meant to hold, and no claim comes from them.
[... 440 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/peron-2015.yaml | head -c 28000
```

```
ll" fraction pools all
    classes. Reproduced when, under one reading of M3 and M7, all five values are within tolerance and
    the order L2/3 < L5 < GABAergic holds; partially reproduced when the order holds and at least three
    values are within tolerance.
- id: fig4d-sample-epoch-principal
  statement: Activity of L2/3 neurons spans the trial with a bias toward the sample epoch, and in the
    principal column sample-epoch activity is elevated relative to surround columns for all excitatory
    classes.
  source: Results, Task-Related Activity, paragraph 3; Figures 4C and 4D
  quote: Across the population, activity spanned the behavioral trial (Figure 4C), with a pronounced
    bias toward the sample epoch during which the animal interacted with the stimulus. In the principal
    barrel column, activity in the sample epoch was substantially elevated relative to surround
    columns for all excitatory neuron classes examined
  datasets:
  - crcns-ssc-1
  - crcns-ssc-2
  criterion: For task-related ROIs (M3), the peak time of the trial-averaged activity (Figure 4C, 4D),
    principal-column ROIs for the L2/3 bias as in Figure 4C ("Only ROIs from the principal column were
    employed, unless noted");
    the fraction of peaks per unit time in the sample epoch against the rest of the trial. The end of
[... 494 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 claims/peron-2015.yaml; cat schemas/claims.schema.json
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/66b4da4c-d836-482d-a27c-6049f4b04336/tool-results/bil33rdn4.txt

Preview (first 2KB):
mata with neuropil least (0.36).
  source: Results, Spatial Organization of Sensory Coding, paragraph 2; Figure S5
  quote: the correlation between L4 axon and L2/3 neuropil touch maps was highest of the three possible
    pairings (L4-neuropil Pearson's R
  datasets:
  - crcns-ssc-1
  - crcns-ssc-2
  expected:
  - quantity: L4 axon against L2/3 neuropil touch map r
    value: 0.60
    tolerance: 0.06
  - quantity: L4 axon against L2/3 somata touch map r
    value: 0.41
    tolerance: 0.041
  - quantity: L2/3 somata against neuropil touch map r
    value: 0.36
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 claims/peron-2015.yaml | head -c 21000
```

```
mata with neuropil least (0.36).
  source: Results, Spatial Organization of Sensory Coding, paragraph 2; Figure S5
  quote: the correlation between L4 axon and L2/3 neuropil touch maps was highest of the three possible
    pairings (L4-neuropil Pearson's R
  datasets:
  - crcns-ssc-1
  - crcns-ssc-2
  expected:
  - quantity: L4 axon against L2/3 neuropil touch map r
    value: 0.60
    tolerance: 0.06
  - quantity: L4 axon against L2/3 somata touch map r
    value: 0.41
    tolerance: 0.041
  - quantity: L2/3 somata against neuropil touch map r
    value: 0.36
    tolerance: 0.036
  criterion: Arc-row touch fraction maps, 15 x 15 um voxels spanning depth, pooled over mice and folded
    from four quadrants into one about the principal column centre, with the 99th percentile criterion
    (Model-Based Encoding Analysis, paragraph 8); Pearson r over voxels present in both maps. Which
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 14000; cat papers/datasets/peron-2015.yaml; ls questions attempts entries | grep -i -E "peron|ssc"; git log --oneline -5 -- claims/peron-2015.yaml docs/protocol.md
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
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 paper/10.1016-j.neuron.2015.03.027.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27001 paper/10.1016-j.neuron.2015.03.027.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +55001 paper/10.1016-j.neuron.2015.03.027.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +83001 paper/10.1016-j.neuron.2015.03.027.txt | head -c 5000; echo; echo =======SUPP; grep -n -i "supplement" paper/10.1016-j.neuron.2015.03.027.txt | tail -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1610,2072p' paper/10.1016-j.neuron.2015.03.027.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/a; sed -n '1621,2070p' paper/10.1016-j.neuron.2015.03.027.txt | tr -s ' \n' '\n' > $TMPDIR/a/1; sed -n '2074,2490p' paper/10.1016-j.neuron.2015.03.027.txt | tr -s ' \n' '\n' > $TMPDIR/a/2; diff $TMPDIR/a/1 $TMPDIR/a/2 | head -60; which pdftoppm mutool gs; python -c "import fitz" ; python -c "import pypdfium2"; git log --format='%h %ad %s' -8 -- docs/protocol.md; python tools/claims_check.py claims/peron-2015.yaml paper/10.1016-j.neuron.2015.03.027.txt; cat questions/peron-2015.yaml | head -c 6000; ls attempts/peron-2015
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2015.03.027.pdf",
 "pages": "11"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '24,80p' questions/peron-2015.yaml; which gs convert magick inkscape libreoffice chromium google-chrome firefox node; ls node_modules | head -40; python -c "import PIL; print('PIL')"; python -c "import pypdf; print('pypdf')"; python -c "import numpy, matplotlib; print('np mpl')"
cat > $TMPDIR/x.py <<'E'
import re,sys,zlib
for p in sys.argv[2:]:
    d=open(p,'rb').read(); n=0
    for m in re.finditer(rb'<<(?:(?!endobj).){0,1500}?/Subtype\s*/Image(?:(?!endobj).){0,1500}?stream\r?\n',d,re.S):
        h=m.group(0); f=re.findall(rb'/(?:Width|Height|Filter|ColorSpace)\s*[^/>]*/?\w*',h); n+=1
        print(p[-12:],n,m.end(),f[:6])
E
python -I $TMPDIR/x.py - paper/*.pdf | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; P=$OLDPWD/paper; mkdir -p ff shots
timeout 90 google-chrome --headless=new --no-sandbox --disable-gpu --user-data-dir=$TMPDIR/cr --hide-scrollbars --window-size=1500,2000 --virtual-time-budget=15000 --screenshot=$TMPDIR/shots/c12.png "file://$P/10.1016-j.neuron.2015.03.027.pdf#page=11&toolbar=0&navpanes=0&view=Fit" 2>&1 | tail -3
HOME=$TMPDIR timeout 90 firefox --headless --no-remote --profile $TMPDIR/ff --window-size=1500,2000 --screenshot $TMPDIR/shots/f12.png "file://$P/10.1016-j.neuron.2015.03.027.pdf#page=11&zoom=page-fit" 2>&1 | tail -3
ls -la shots; cd $OLDPWD
```

```
[7:31:1228/192639.278850:ERROR:dbus/bus.cc:405] Failed to connect to the bus: Could not parse server address: Unknown address type (examples of valid types are "tcp" and on UNIX "unix")
[7:7:1228/192639.288388:ERROR:dbus/object_proxy.cc:572] Failed to call method: org.freedesktop.DBus.NameHasOwner: object_path= /org/freedesktop/DBus: unknown error type: 
13155 bytes written to file /tmp/claude-1001/shots/c12.png
[204] Sandbox: CanCreateUserNamespace() clone() failure: ENOSPC
*** You are running in headless mode.
total 452
drwxr-xr-x  2 runner runner   4096 Dec 28 19:26 .
drwx------ 14 runner runner   4096 Dec 28 19:26 ..
-rw-r--r--  1 runner runner  13155 Dec 28 19:26 c12.png
-rw-r--r--  1 runner runner 435200 Dec 28 19:26 f12.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/f12.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; P=$OLDPWD/paper
for p in 3 4 6 7 8 9 10 11 23 24 25 26 27; do HOME=$TMPDIR timeout 90 firefox --headless --no-remote --profile $TMPDIR/ff --window-size=2300,2560 --screenshot $TMPDIR/shots/p$p.png "file://$P/10.1016-j.neuron.2015.03.027.pdf#page=$p&zoom=page-width&pagemode=none" >/dev/null 2>&1; done; ls -la shots; cd $OLDPWD
```

```
total 24688
drwxr-xr-x  2 runner runner    4096 Dec 28 19:27 .
drwx------ 14 runner runner    4096 Dec 28 19:27 ..
-rw-r--r--  1 runner runner   13155 Dec 28 19:26 c12.png
-rw-r--r--  1 runner runner  435200 Dec 28 19:26 f12.png
-rw-r--r--  1 runner runner 3607448 Dec 28 19:27 p10.png
-rw-r--r--  1 runner runner  629557 Dec 28 19:27 p11.png
-rw-r--r--  1 runner runner  962981 Dec 28 19:27 p23.png
-rw-r--r--  1 runner runner  720013 Dec 28 19:27 p24.png
-rw-r--r--  1 runner runner 1667507 Dec 28 19:27 p25.png
-rw-r--r--  1 runner runner  503843 Dec 28 19:27 p26.png
-rw-r--r--  1 runner runner  432189 Dec 28 19:27 p27.png
-rw-r--r--  1 runner runner 2056996 Dec 28 19:27 p3.png
-rw-r--r--  1 runner runner 3400812 Dec 28 19:27 p4.png
-rw-r--r--  1 runner runner 2352037 Dec 28 19:27 p6.png
-rw-r--r--  1 runner runner 3301403 Dec 28 19:27 p7.png
-rw-r--r--  1 runner runner 3106542 Dec 28 19:27 p8.png
-rw-r--r--  1 runner runner 2042239 Dec 28 19:27 p9.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p6.png"
}
```

Result: no output.

## Prompt

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p7.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p9.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p8.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p10.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p23.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p24.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p26.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p27.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p4.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/p25.png"
}
```

Result: no output.

**Message**

[Image: original 2300x2560, displayed at 1797x2000. Multiply coordinates by 1.28 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR; P=$OLDPWD/paper
r(){ mkdir -p prof$1; HOME=$TMPDIR/prof$1 timeout 60 firefox --headless --no-remote --profile $TMPDIR/prof$1 --window-size=1500,1100 --screenshot $TMPDIR/shots/z$1.png "file://$P/10.1016-j.neuron.2015.03.027.pdf#page=$2&zoom=$3&pagemode=none" >/dev/null 2>&1; }
r f1 3 200,50,700 & r f5 8 200,50,700 & r f6 9 200,50,700 & r f4 7 200,50,700 & wait
ls -la shots/z*; cd $OLDPWD
```

```
-rw-r--r-- 1 runner runner 486097 Dec 28 19:27 shots/zf1.png
-rw-r--r-- 1 runner runner 732807 Dec 28 19:27 shots/zf4.png
-rw-r--r-- 1 runner runner 997359 Dec 28 19:27 shots/zf5.png
-rw-r--r-- 1 runner runner 498266 Dec 28 19:27 shots/zf6.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/zf1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/zf4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/zf5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/zf6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; P=$OLDPWD/paper
r(){ mkdir -p prof$1; HOME=$TMPDIR/prof$1 timeout 60 firefox --headless --no-remote --profile $TMPDIR/prof$1 --window-size=$4 --screenshot $TMPDIR/shots/y$1.png "file://$P/10.1016-j.neuron.2015.03.027.pdf#page=$2&zoom=$3&pagemode=none" >/dev/null 2>&1; }
r f5 8 page-fit 1400,1850 & r f6 9 page-fit 1400,1850 & r f1 3 page-fit 1400,1850 & wait
r f5b 8 130,20,720 1000,700 & r f6b 9 130,20,720 1000,700 & r f1b 3 130,20,720 1000,700 & wait
ls -la shots/y*; cd $OLDPWD
```

```
-rw-r--r-- 1 runner runner  997123 Dec 28 19:28 shots/yf1.png
-rw-r--r-- 1 runner runner  155329 Dec 28 19:28 shots/yf1b.png
-rw-r--r-- 1 runner runner 1477286 Dec 28 19:28 shots/yf5.png
-rw-r--r-- 1 runner runner  316503 Dec 28 19:28 shots/yf5b.png
-rw-r--r-- 1 runner runner 1024498 Dec 28 19:28 shots/yf6.png
-rw-r--r-- 1 runner runner  186138 Dec 28 19:28 shots/yf6b.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/yf5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/yf6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/shots/yf1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -B2 -A8 "claims_check" .github/workflows/papers.yml | head -70; grep -n -i "rather\|—" claims/peron-2015.yaml; grep -n "0\.003\|0\.358\|0\.008\|< 0\.001" paper/10.1016-j.neuron.2015.03.027.txt; grep -rln "ready: false" claims | head -3; grep -rn -A6 "ready: false" claims | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import re,textwrap,sys
F='claims/peron-2015.yaml'; t=open(F).read()
head,rest=t.split('claims:\n',1)
body,checks=rest.split('\nchecks:\n',1); checks='checks:\n'+checks
blocks=re.split(r'(?m)^(?=- id: )',body); blocks=[b.rstrip('\n')+'\n' for b in blocks if b.strip()]
ids=[re.match(r'- id: (\S+)',b).group(1) for b in blocks]; B=dict(zip(ids,blocks))
KEYS=r'(?=^  [a-z_]+:|\Z)'
def fmt(k,v):
    v=' '.join(v.split()); assert ': ' not in v and ' #' not in v,(k,v)
    return textwrap.fill(f'{k}: {v}',100,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)+'\n'
def setf(i,k,v,raw=False):
    new=v if raw else fmt(k,v); b=B[i]
    r=re.compile(rf'(?ms)^  {k}:.*?'+KEYS)
    if r.search(b): b=r.sub(lambda m:new,b,count=1)
    else:
        m=re.search(r'(?m)^  (depends_on|criterion):',b) if k!='criterion' else re.search(r'(?m)^  depends_on:',b)
        p=m.start() if m else len(b); b=b[:p]+new+b[p:]
    B[i]=b
def sub(i,a,b):
    # whitespace-insensitive replacement inside the criterion or statement
    pat=r'\s+'.join(map(re.escape,a.split())); n=len(re.findall(pat,B[i])); assert n==1,(i,a,n)
    k=None
    for f in ('criterion','statement','source'):
        m=re.search(rf'(?ms)^  {f}: (.*?)'+KEYS,B[i])
        if m and re.search(pat,m.group(1)): k=f; v=re.sub(pat,lambda _:b,m.group(1)); break
    setf(i,k,v)
def add(after,i,**kw):
    b=f'- id: {i}\n'
    for k in ('statement','source','quote','inferred'):
        if k in kw: b+=fmt(k,kw[k])
    if 'statistics' in kw: b+=kw['statistics']
    b+='  datasets:\n'+''.join(f'  - {d}\n' for d in kw['datasets'])
    if 'expected' in kw: b+=kw['expected']
    b+=fmt('criterion',kw['criterion'])
    if 'dep' in kw: b+='  depends_on:\n'+''.join(f'  - {d}\n' for d in kw['dep'])
    ids.insert(ids.index(after)+1,i); B[i]=b
def exp(*q): return '  expected:\n'+''.join(f'  - quantity: {a}\n    value: {v}\n    tolerance: {tol}\n'+(f'    unit: {u}\n' if u else '') for a,v,tol,u in q)
def stat(*q): return '  statistics:\n'+''.join('  - '+'\n    '.join(x)+'\n' for x in q)
S1=['crcns-ssc-1']; S12=['crcns-ssc-1','crcns-ssc-2']

setf('fig1e-days-to-criterion','criterion','''d-prime per training day. The paper does not define d-prime. It is read as the usual
 z(hit rate) minus z(false alarm rate) with one lick side as signal; swapping the sides gives the same value. Trials without a
 response are left out, or counted as not licking the signal side; readings are both. Days to criterion is the first day with
 d-prime > 1.5. Figure 1E starts at session 2 and the Figure 6D legend says that the first training day was a simplified task
 where the metric did not apply, so the first day cannot be the day of criterion; readings of the count are with that first day
 counted as day 1, and with day 1 the first day of the full task. Reproduced when the mean over the mice with training records is
 within tolerance under one reading. Blocked when the data set lacks training sessions.''')
setf('fig1g-early-stereotypy','criterion','''Stereotypy per day as in the Supplemental Experimental Procedures, the R2 of each
 trial's whisker angle vector with the mean vector of its trial type (left or right, correct or error), averaged with weights by
 trials per type; for the three mice with the longest training videography (Figure 1G legend). The window of the angle vector is
 not given; readings are the whole trial, as Figure 1F plots it (0 to 7 s), and the sample epoch. The paper gives no measure of
 "early" or "more gradually". Readings, both on the mean over the three mice, are (a) the share of the change from the first day
 to the final two days that is complete by 5 and 4 days before the end (the day groups of Figure 6) is larger for stereotypy than
 for d-prime, and (b) stereotypy first reaches its final-two-day mean on an earlier day than d-prime does. d-prime starts on day 2
 (Figure 1E). Reproduced when both hold, partially reproduced when one does; each mouse is shown. Blocked when the data set lacks
 training videography.''')
sub('results-whisking-amplitude','averaged per mouse, then over 8 mice.','averaged per mouse, then over 8 mice. The sample epoch is taken from the pole-in-reach times of each trial, as its stated length differs (1 to 2 s in the Figure 1C legend, 1 s in the Supplemental Experimental Procedures).')

setf('figs4-dendrite-soma','statement','''Activity in L5 apical dendrites imaged in deep L3 reports somatic activity; the
 soma-dendrite correlation (0.63 ± 0.11, 42 pairs) did not differ from that of a model with perfect event correspondence (0.69 ±
 0.28, Wilcoxon signed rank p = 0.063).''')
setf('figs4-dendrite-soma','source','Results, Imaging Large Neuronal Populations in Behaving Mice, paragraph 9; Figure S4C')
setf('figs4-dendrite-soma','quote','''the correlation between the somatic and dendritic signals was 0.63 ± 0.11 ... was similar to the
 experimentally measured correlation (Wilcoxon signed rank test, p = 0.063''')
setf('figs4-dendrite-soma','statistics',stat(
 ['about: somatic against dendritic signal correlation',"test: Pearson's R",'p: 0.001','p_relation: "<"','n: 42 pairs'],
 ['about: correlation in the model with perfect event correspondence','p: 0.001','p_relation: "<"','n: 42 pairs'],
 ['about: measured against modelled correlation','test: Wilcoxon signed rank test','p: 0.063','n: 42 pairs']),raw=True)
setf('figs4-dendrite-soma','criterion','''Pearson r of somatic and dendritic dF/F per pair (raw or event-based is not said; readings are
 both). The model convolves each pair's events with compartment-specific kernels and adds compartment-specific noise (Results,
 same paragraph), whose sizes are not given; the reading is kernels and noise SD estimated from each compartment's own trace.
 Whose events drive the model is not said; readings are the somatic events and the dendritic events. Reproduced when both mean r
 are within tolerance and the signed-rank test of measured against modelled r gives p >= 0.05, a claim of absence judged on the
 paper's test. Blocked when the data set lacks the L5-L3 pairs.''')
add('figs4-dendrite-soma','figs4-manual-event-match',
 statement='''By manual inspection of 845 events in 42 dendrite-soma pairs from 3 mice, 91.0% ± 15.1% of somatic events had a corresponding
 dendritic event and 90.9% ± 12.7% of dendritic events had a corresponding somatic event.''',
 source='Results, Imaging Large Neuronal Populations in Behaving Mice, paragraph 9',
 quote='''manual inspection of 845 events (n = 42 dendrite-soma pairs, n = 3 mice) revealed that 91.0% ± 15.1% of somatic events (mean ±
 SD) had corresponding dendritic events, and 90.9% ± 12.7% of dendritic events had corresponding somatic events''',
 datasets=S1,expected=exp(('somatic events with a dendritic event',91.0,15.1,'percent'),('dendritic events with a somatic event',90.9,12.7,'percent')),
 criterion='''The matching was by hand and the paper gives no rule for it (no time window, no choice of events). The claim is tested on the
 hand matches if the data set records them, as the mean over pairs of each fraction; otherwise it is blocked as
 methods_underspecified, or as data_missing when the L5-L3 pairs are absent. No automatic matching rule is supplied here, as none
 could be cited.''')
add('figs4-manual-event-match','figs4d-dendrite-larger-briefer',
 statement='Calcium transients in L5 apical dendrites were larger and briefer than those in the somata of the same neurons.',
 source='Results, Imaging Large Neuronal Populations in Behaving Mice, paragraph 9; Figure S4D',
 quote='dendritic responses were larger and briefer compared to somatic transients',datasets=S1,
 criterion='''Per pair, the peak dF/F and the decay time constant of the dendrite against those of the soma (Figure S4D legend), the
 decay constants being those of the fitted events (Calcium Imaging Analysis, step 5). How events are summarized per ROI is not
 given; readings are the mean and the median over events. The paper reports no test, so the direction is judged. Reproduced when
 the mean over the 42 pairs is higher for peak dF/F and lower for the decay constant in the dendrite; partially reproduced when
 one holds. Blocked when the data set lacks the L5-L3 pairs.''')
sub('fig3a-active-fraction','Reproduced when the L2/3','Figure 3A prints 99% for L1, L2/3 GABAergic and L5 dendrites (n = 777, 3,806 and 2,496) and 67% for L2/3 excitatory. Reproduced when the L2/3')
sub('fig3b-task-related','The "overall" fraction pools all classes.','The "overall" fraction pools all classes; pooling the Figure 3B percentages by their n gives 40%.')

setf('fig4d-sample-epoch-principal','criterion','''For task-related ROIs (M3), the time of the peak of the trial-averaged activity,
 and the distribution of peak times over the 0 to 10 s of trial time that Figures 4C and 4D plot, as a density on one scale for
 principal and surround columns (Figure 4D). Which trials enter the average is "all trials" (Figure 4C legend). Principal-column
 ROIs are used for the L2/3 bias, as Figure 4C does. The epochs come from each trial's pole and reward cue times. Reproduced when,
 for L2/3 excitatory neurons, peaks per unit time are more frequent in the sample epoch than in the rest of the 10 s, and, for each
 excitatory class examined (L2/3, L5, and L4 axons, n = 3 mice, where the data set holds them), the fraction of task-related ROIs
 peaking in the sample epoch is higher in the principal column than in surround columns (M6), pooled across animals as in Figure
 4C. Partially reproduced when the L2/3 parts hold and another class does not. Values per mouse are shown.''')
setf('fig4d-gaba-reward-cue','criterion','''As fig4d-sample-epoch-principal, over the same 0 to 10 s. "Around the reward cue" is not
 bounded; Figure 4D shows a narrow peak at the cue. Readings are 0.5 s and 1 s either side of it. Reproduced when, under one
 reading, the fraction of task-related GABAergic ROIs peaking around the cue exceeds that of L2/3 excitatory neurons for both L1
 and L2/3, and is higher in surround than in principal columns; partially reproduced when that holds for one of the two layers.''')
sub('fig3d-population-encoding','Partially reproduced when at least three','The order of the numbers in Figure 3D (whisking, mixed, touch from top to bottom) was confirmed on the figure. Partially reproduced when at least three')

sub('fig6b-touch-fraction-stable','two sessions per animal per group (Model-Based Encoding Analysis, paragraph 7).','two sessions per animal per group (Model-Based Encoding Analysis, paragraph 7), which Figure 6B labels training days 1, 2, f-5, f-4, f-1 and final.')
setf('fig6d-neurometric-flat','criterion','''Per day and animal, neurons discriminative by M4 that day; 100 groups of ten drawn at
 random; a naive Bayes decoder with Gaussian classes and zero covariance, 5-fold cross-validation (80% train, 20% test), left
 against right correct response, hits and errors (Model-Free Analysis, paragraph 3). The value of a day is that of the best of the
 100 groups (Figure 6D legend); their mean is shown as a variant. The days are 1 and 2, f-5 and f-4, f-1 and final (Figure 6D). Open,
 and able to change the values, is the decoder's input per trial; readings are each neuron's ROC decision variable (M4), its mean
 event-trace response over the sample epoch, and the same up to the reward cue. The test is not named; it is read as the Wilcoxon
 rank-sum test of the preceding paragraphs, over 8 values per group. Reproduced when, under one reading, the three means are within
 tolerance, no pair differs at p < 0.05, and the early neurometric mean exceeds the early psychometric percent correct (day 2, the
 first with a psychometric value).''')
sub('fig6d-psychometric-improves','the first training day is excluded (Figure 6D legend). Readings for "first two days" are training days 2 and 3 (first with the full task), and days 1 and 2 of imaging.',
 'the first training day is excluded (Figure 6D legend), and Figure 6D plots no psychometric value for day 1. "First two days" is then read as day 2 alone (the figure), or as days 2 and 3.')
sub('fig6efg-rfit-vectors-stabilize','Reproduced when, for at least three of four mice under one reading, the mean r of a day with the subsequent days is lower for the first two days than for the days 5 and 4 before the end, for touch.',
 'Figure 6F prints two examples for one animal, r = 0.06 between days 1 and 5 and 0.50 between days 9 and 13. Early and late days are read as the first two days and the days 5 and 4 before the end, as in Figure 6H. Reproduced when, under one reading, the mean r of a day with the subsequent days, averaged over the four mice, is lower for the early than for the late days, for touch and for whisking; partially reproduced when for touch only. Each mouse is shown.')
sub('fig6h-days-different','the touch values are within tolerance and fall from day 1 to 5 days before the end in at least three mice; the whisking values are reported against tolerance.',
 'the four values are within tolerance and both fractions fall from day 1 to 5 days before the end, in the mean over the four mice; partially reproduced when this holds for touch only. Each mouse is shown.')

setf('fig7ab-salt-and-pepper','criterion','''Per mouse and category, within and outside the principal column, the distribution of
 pairwise 3D distances among L2/3 excitatory neurons of the category against 1,000 random draws of the same number of neurons, with
 their mean and 2.5 to 97.5 percentile envelope, over 0 to 500 um (Figure S6). The draws are from all neurons of the same region,
 as the "all" curves of Figure S6 differ between the principal column and the surround. Figure S6 shows touch and whisking only;
 mixed neurons, which the Results name, are added. Classes as M5 at the 95th percentile, since the Methods name no other for this
 analysis. The bin width is not given; 5 um is a standard choice. The paper names no test and no rule, and its own curves leave the
 envelope over parts of the range in some animals (for example an198503 touch in the principal column and an229719 touch in the
 surround), so full containment is not asked. A claim of absence, judged on the paper's comparison. Reproduced when, for each
 category and region, the curve lies inside the envelope in at least 95% of the bins (the share the envelope is built to hold) in
 more than half of the mice. Partially reproduced when that fails but the share of pairs closer than 50 um, a reading of
 "neighboring" (Discussion, paragraph 2), does not exceed the 97.5 percentile of the draws in more than half of the mice. The
 majority of mice and the 50 um are the file's, as the paper gives none.''')
sub('fig4-neuropil-sample-principal','Reproduced when the neuropil exceeds the somata on both, pooled over 8 mice, and in at least six mice for the sample-epoch fraction.',
 'Reproduced when the neuropil exceeds the somata on both, pooled over 8 mice as in Figure 4C; partially reproduced when on one. A second reading of spatial concentration, the ratio of the sample-epoch peak fractions of Figure 4D between principal and surround columns, is shown. Each mouse is shown.')
add('fig4-neuropil-sample-principal','fig4cd-l4-axon-sample-epoch',
 statement='L4 axons and the L2/3 neuropil both had a large fraction of their activity confined to the sample epoch.',
 source='Results, Spatial Organization of Sensory Coding, paragraph 2; Figures 4C and 4D',
 quote='L4 axons and L2/3 neuropil both had a large fraction of activity confined to the sample epoch',datasets=S12,
 criterion='''Peak times of task-related L4 axon ROIs (3 mice) and neuropil ROIs (8 mice) of the principal column, as
 fig4d-sample-epoch-principal. "A large fraction" has no number in the paper. Readings are (a) more than half of the peaks fall in
 the sample epoch, and (b) the fraction is larger than that of L2/3 excitatory somata, the comparison the paragraph makes.
 Reproduced when both ROI types satisfy one reading; partially reproduced when one type does. Blocked for L4 when the data set
 lacks the L4 axon mice.''',dep=['fig4d-sample-epoch-principal'])

setf('fig8b-direction-tuned','criterion','''DI = (P - R) / (P + R), with P and R the values of the curvature nonlinearity f2 of M5 at
 the maximal protraction (negative) and retraction (positive) delta kappa (Model-Based Encoding Analysis, paragraphs 9 and 10;
 Figure 8B inset). The inset takes them at the ends of its axis, about -0.003 and 0.003 per mm, which is the first reading of
 "maximal"; the end knots of the neuron's fitted range are the second. Whether f2 comes from the fit with both variables or with
 curvature alone is not said; readings are both. Touch neurons at the 95th percentile, the Methods' default. "Tuned" and
 "intermediate" have no cutoff in the paper. Figure 8B, in bins of about 0.1, has its two highest bars at DI = -1 (about 0.34 of
 neurons) and DI = 1 (about 0.2) and low values between. Reproduced when, under one reading, the two outermost bins are the two
 highest, more than half of touch neurons have |DI| > 0.5, and the share with DI > 0 is between 40% and 60%; partially reproduced
 when two of these hold. The 0.5 cutoff and the 40 to 60% band are the file's readings of "tuned" and "approximately equal"; a
 cutoff of 1/3 is shown beside 0.5.''')
sub('figs7-direction-stable','The sentence does not say whether 0.425 is the 5th percentile of the shuffled distribution or its grand mean; readings are both.',
 'The sentence does not say what 0.425 is; the colour bar of Figure S7C marks a "shuffled median" near that value and an "actual median" near 0.27, so the centre of the shuffled distribution (median, and mean) is the first reading and its 5th percentile the second.')
sub('figs7-direction-stable','the tent knots are used.','the tent knots are used, and the range Figure S7B plots (about -0.003 to 0.003 per mm) is a second reading.')

setf('fig8de-direction-topography','statement','''Protraction-preferring touch neurons were more abundant in and near the column of
 the whisker anterior to the spared one, retraction-preferring neurons in and near the column of the posterior whisker, giving a
 trend in DI along the whisker row (r = 0.69, p < 0.001).''')
setf('fig8de-direction-topography','statistics',stat(['about: DI against position along the row, L2/3 excitatory neurons','test: Pearson correlation','statistic: R = 0.69','p: 0.001','p_relation: "<"']),raw=True)
setf('fig8de-direction-topography','expected',exp(('Pearson r of DI against row position, L2/3 excitatory',0.69,0.069,None)),raw=True)
setf('fig8de-direction-topography','criterion','''Touch neurons at the 99th percentile (Model-Based Encoding Analysis, paragraph 10),
 DI as fig8b-direction-tuned, averaged in 45 um bins along the row axis from -300 to 300 um, positive toward anterior whiskers;
 Pearson r of bin means against position (Figure 8E). The r and p are printed in the figure only. How the bins are laid out is
 open. Bins of 45 um side by side give about 13 points over 600 um, while Figure 8E shows about twice as many, and r = 0.69 on 13
 points would give p near 0.009, not < 0.001. Readings are 45 um bins stepped by half a bin, and bins side by side. Animals are
 pooled over the 7 mice of the Figure 8D legend; which mouse is left out is not said, so all 8, and each set of 7, are readings.
 Reproduced when, under one reading, r is within tolerance with p < 0.05; partially reproduced when r > 0 with p < 0.05 only. The
 row axis and the principal column centre must come from the data set (M6); if absent, the claim is blocked.''')
setf('fig8e-l4-neuropil-direction-map','statement','''L4 axons (r = 0.68, p = 0.003) and the L2/3 neuropil (r = 0.68, p < 0.001) show a
 directional map along the row similar to that of L2/3 excitatory neurons, so the L2/3 directional topography is likely inherited
 from L4.''')
setf('fig8e-l4-neuropil-direction-map','statistics',stat(['about: L4 axons in L2/3, DI against row position','test: Pearson correlation','statistic: R = 0.68','p: 0.003'],['about: L2/3 neuropil, DI against row position','test: Pearson correlation','statistic: R = 0.68','p: 0.001','p_relation: "<"']),raw=True)
setf('fig8e-l4-neuropil-direction-map','expected',exp(('Pearson r, L4 axons',0.68,0.068,None),('Pearson r, L2/3 neuropil',0.68,0.068,None)),raw=True)
setf('fig8e-l4-neuropil-direction-map','criterion','''As fig8de-direction-topography, with its readings, for L4 axon ROIs (3 mice) and
 L2/3 neuropil ROIs. The r and p are printed in Figure 8E only. Reproduced when both r are within tolerance with p < 0.05; partially
 reproduced when at least one gives r > 0 with p < 0.05. Blocked for L4 when the data set lacks the L4 axon mice.''')

setf('fig8h-passive-active-overlap','expected',exp(('passive-responsive neurons also touch-responsive in behavior',8,0.8,'percent'),('chance overlap',6.5,0.65,'percent'),('neurons with active touch responses only',6.0,0.6,'percent'),('neurons with both responses',0.4,0.04,'percent'),('neurons with passive touch responses only',4.7,0.47,'percent')),raw=True)
setf('fig8h-passive-active-overlap','criterion','''Figure 8H prints, of n = 6,998 L2/3 somata, 6.0% active only, 0.4% both and 4.7%
 passive only. These give the sentence's two numbers, 0.4 / (0.4 + 4.7) = 8%, and as chance the active fraction among all neurons,
 6.0 + 0.4 = 6.4%, so both measures are fixed by the figure. Passive responders are ROIs whose trial-locked mean response exceeds
 the 95th percentile of an event-shuffled null (Model-Based Encoding Analysis, paragraph 11); the event rate above 0.01 Hz is
 stated for the DI, so passive responders with and without it are readings. Active touch neurons by M5 at the 95th percentile. The
 response window is not given; readings are 0 to 2 s after deflection onset, as Figure 8G plots, and 0 to 1 s. Reproduced when,
 under one reading, the 8% and 6.5% are within tolerance; partially reproduced when the overlap is within 2 points of its own
 chance value and below half of either group, which is the finding without its numbers (the 2 points are the file's). The other
 three values are compared and reported. Blocked when the data set lacks the anesthetized mice.''')
setf('fig8i-no-anesthetized-topography','statistics',stat(['about: DI against row position, L2/3 somata under anesthesia','test: Pearson correlation','statistic: R = 0.22','p: 0.358','n: 3 mice']),raw=True)
setf('fig8i-no-anesthetized-topography','criterion','''A claim of absence. DI under anesthesia, (R - F) / (R + F) of peak dF/F to
 rearward and forward deflection for responsive ROIs with event rates above 0.01 Hz (Model-Based Encoding Analysis, paragraph 11),
 averaged in 45 um bins along the row as in Figure 8E; the paper's test is the Pearson correlation, r = 0.22 and p = 0.358 printed
 in Figure 8I. The bins stepped by half are used, the layout that fits the printed p of Figure 8E and 8I, and bins side by side are
 a variant. Reproduced when p >= 0.05, not reproduced otherwise; the r is reported beside 0.22.''')
setf('fig8jk-neuropil-anesthetized','statement','''The neuropil remained direction selective under anesthesia, with forward deflection
 evoking responses in and near the column of the whisker anterior to the deflected one (r = -0.54, p = 0.008), as in anesthetized
 rats; this is the same spatial map as active protraction touch but with opposite lateral force.''')
setf('fig8jk-neuropil-anesthetized','statistics',stat(['about: DI against row position, L2/3 neuropil under anesthesia','test: Pearson correlation','statistic: R = -0.54','p: 0.008','n: 3 mice']),raw=True)
setf('fig8jk-neuropil-anesthetized','expected',exp(('Pearson r of anesthetized DI against row position, neuropil',-0.54,0.054,None)),raw=True)
setf('fig8jk-neuropil-anesthetized','criterion','''As fig8i-no-anesthetized-topography for neuropil ROIs, both bin layouts being
 readings. With DI = (R - F) / (R + F), a forward preference toward anterior columns is r < 0 along the row axis of Figure 8E, as
 Figure 8K prints. The sentence on direction selectivity cites Figure 8J, which shows touch fractions and no measure of selectivity,
 so it is judged through this trend. Reproduced when r is within tolerance with p < 0.05 under one reading; partially reproduced
 when r < 0 with p < 0.05 only. Blocked when the data set lacks the anesthetized mice.''')
add('fig8jk-neuropil-anesthetized','fig8j-neuropil-touch-overlap',
 statement='''Of L2/3 neuropil ROIs, 46.6% showed touch responses in the active condition only, 7.9% in both conditions and 8.9% under
 passive deflection only.''',source='Figure 8J',
 inferred='Numbers printed in Figure 8J (n = 6998); the legend describes the panel and no sentence states the values.',datasets=S1,
 expected=exp(('neuropil ROIs, active only',46.6,4.7,'percent'),('neuropil ROIs, both',7.9,0.79,'percent'),('neuropil ROIs, passive only',8.9,0.89,'percent')),
 criterion='''As fig8h-passive-active-overlap, with its readings, for the neuropil ROI of each neuron. Reproduced when the three values are
 within tolerance under one reading; partially reproduced when two are. Blocked when the data set lacks the anesthetized mice.''',dep=['fig8h-passive-active-overlap'])

setf('figs3d-neuropil-correction','statement','''Without peri-somatic neuropil correction many more neurons are classed as touch than
 with it, in the example plane shown; the corrected result is the one consistent with electrophysiology.''')
setf('figs3d-neuropil-correction','criterion','''The direction is read from Figure S3D, which maps touch R in one example plane; touch
 neurons are widespread without correction and few with it. The legend gives no numbers and does not name the plane, so the claim
 is tested over the L2/3 excitatory neurons of the volume-imaging mice. Correction is F_ROI - 1.0 x F_neuropil (annulus 3 to 13 um
 from the ROI edge, excluding pixels with neighbour correlation above 0.2 and ROI pixels), clipped at baseline; F0 over a 3 min
 window at the 5th percentile for highly skewed, the median for symmetric and an intermediate percentile for other fluorescence
 distributions (Calcium Imaging Analysis, steps 3 and 4). The map from skew to percentile is not given; readings are the 5th
 percentile for all and the median for all, the two ends the paper names. Touch classes by M5 on dF/F from uncorrected and corrected
 traces, both through the same event detection. Reproduced when the uncorrected touch fraction exceeds the corrected one, pooled,
 under both readings; partially reproduced under one. Each mouse is shown. Blocked when the data set holds neither raw ROI and
 neuropil fluorescence nor uncorrected events.''')
sub('discussion-correlation-more-touch','exceeds the M5 touch fraction pooled and in at least six mice.','exceeds the M5 touch fraction, pooled over the 8 mice. Each mouse is shown.')
add('discussion-correlation-more-touch','discussion-no-position-tuning',
 statement='Touch neurons had informative curvature kernels but no discernible whisker angle kernels, so no tuning to whisker position at touch was detected.',
 source='Discussion, paragraph 7; Figure 5C',
 quote='''Our encoding model produced meaningful Dk kernels, but not whisker angle kernels (Figure 5C). Touch neurons with an angular
 preference should have produced a discernible peak in the whisker angle kernel. This implies that we did not detect tuning to
 position-at-touch''',datasets=S12,
 criterion='''A claim of absence, for which the paper gives one example neuron and no test. Per touch neuron, the nonlinearities of angle
 and curvature from the two-variable fit of M5, each scaled by the norm of its temporal kernel (Figure 5C legend). Mixed neurons
 encode angle by definition, so "touch neurons" is read as touch-only neurons. The only test the paper has for an informative angle
 component is that of M5 (angle-only Rfit above the 95th percentile of shuffles), which touch-only neurons fail by selection, so the
 claim cannot be decided by it; the scaled kernels are compared instead. Reproduced when the median over touch-only L2/3 excitatory
 neurons of the angle kernel norm is below that of the same neurons refitted to the time-shuffled traces of M5 at the 95th
 percentile, while the curvature kernel norm is above it; not reproduced when the angle norm is above it. This use of the shuffles
 is the file's, so the outcome rests on an assumption.''',dep=['fig3d-principal-touch-whisking-equal'])

# --- opening comment
def h(a,b):
    global head
    assert head.count(a)==1,a; head=head.replace(a,b)
def hre(start,end,new):
    global head
    i=head.index(start); j=head.index(end,i); head=head[:i]+new+head[j:]
hre('# Written by an agent','# Text read.','''# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md (Reader). It updates the file of 2026-12-08 (first written
# 2026-11-09), keeping ids where the finding is the same. What changed is listed at the end of this
# comment.
#
''')
hre('# of Figures S1 to S7, Table S1','# Code. The paper','''# of Figures S1 to S7, Table S1, Supplemental Experimental Procedures). The main figures and Figures S3
# to S7 were viewed on the PDF pages in this run, for the first time. Numbers taken from a figure alone
# (Figures 6F, 8E, 8H to 8K) are not in the extracted text, so tools/claims_check.py cannot find the
# p-values 0.003 (Figure 8E) and 0.358 (Figure 8I); both were confirmed by reading the figure. The data
# descriptors of both datasets (paper/ssc-1.data-description.txt, version 0.8;
# paper/ssc-2.data-description.txt, version 0.51) are for what the datasets are meant to hold, and no
# claim comes from them.
#
''')
h('trials with a 1 s sample epoch (pole in reach), 1 s delay,','trials with a sample epoch (pole in reach; 1 to 2 s in the Figure 1C legend,\n# 1 s in the Supplemental Experimental Procedures), 1 s delay,')
h('Claims on the L4 axon, anesthetized and L5 soma-dendrite mice list crcns-ssc-1 only,','Claims resting only on the anesthetized or L5 soma-dendrite mice list crcns-ssc-1 only,')
h('neither descriptor mentions those mice. Whether','neither descriptor mentions those mice.\n# Claims that compare the L4 axon mice with the eight list both. Whether')
hre('# M3 Task related.','# M5 Encoding','''# M3 Task related. Per ROI and per correct trial type (left, right), the fraction of trials with an
#    event in each trial-aligned time bin; events shuffled in time 10,000 times; task related when the
#    real peak exceeds the 95th percentile of shuffled peaks for at least one trial type (Model-Free
#    Analysis, paragraph 1). Trial time runs 0 to 10 s (Figure 4B). Open: the bin width (one imaging
#    frame at 7 Hz is the standard choice, and Figure 4B, "a given trial-aligned time point", is drawn
#    at about that step) and the shuffle scope (readings are events shuffled within each trial, and
#    across the whole session).
# M4 Trial-type discrimination. Per neuron, ROC on the decision variable "dot product of the trial's
#    PSTH with the mean respond-left PSTH minus that with the mean respond-right PSTH", PSTH from the
#    event trace without decay, activity up to the reward cue, correct and error trials, no-response
#    trials excluded, AUC above the 95th percentile of 100 label shuffles; pooled across all volumetric
#    sessions (Model-Free Analysis, paragraph 2; Results, Task-Related Activity, paragraph 4). Open:
#    what "respond-left" means on error trials (readings are the side the trial called for, as in "trials
#    where the appropriate response was left or right", which is best supported and is the label the ROC
#    separates, and the side licked); whether the trial itself is left out of the mean PSTH (readings are
#    included, and left out); the time bin of the PSTH (one frame is the standard choice).
''')
h('Open, and able to change the counts: (a)','The kernel is causal, running from 2 s before\n#    the response to 0 (time axis of Figures 5C and 5D). Open, and able to change the counts: (a)')
h('applied to all, and a scale chosen per neuron by cross-validation; (b)','applied to all, which the text describes, and a scale chosen per neuron by cross-validation; the\n#    paper adds that on subsets of data the scale "did not qualitatively change the fractions of neurons\n#    identified as touch or whisking"; (b)')
i=head.index('and at its\n#    quantiles; (c)'); j=head.index('Touch and whisking bouts',i)
head=head[:i]+'''at its
#    quantiles, and equally spaced over the range the figures plot (about -0.003 to 0.003 per mm in
#    Figure 8B, 0 to 50 degrees in Figure 5C) with values beyond it held at the end knots; (c) which
#    frames enter the fit, readings are all imaged frames of the trials, and the first 6 s that Figures 5B
#    and 5E plot; (d) how Rfit is formed from the five folds, readings are one Pearson r over the joined
#    held-out predictions, and the mean of the five r. '''+head[j:]
hre('# M7 Summaries.','# Discrepancies','''# M7 Summaries. Percentages in the Results with "n = 8 mice" are the mean and spread over mice of
#    per-mouse fractions, and Figure 3 prints fractions pooled over all neurons (its 58% and 64% task
#    related GABAergic neurons are 57% and 63% in the Results). Each claim is judged on the form its
#    source uses, and the other is shown. Where the paper does not say, the spread is read as SD (the
#    paper states "mean ± SD" for the behavioral, learning and dendrite numbers); SEM is a variant.
# M8 Decision rules. Where the paper states a finding in words without a number or a test, the rule that
#    turns it into an outcome cannot be cited. The criterion says so, and keeps to the comparison and the
#    pooling the paper shows. Values per mouse are reported and do not decide.
#
''')
h('# L5 apical dendrites are 2,469 in','''# Figure 8H and 8J print n = 6,998 for the three anesthetized mice, whose Table S1 counts sum to 6,510.
# Figure 3D prints n = 14,165 and 74,329 for the neuropil, 88,494 in all, against 82,732 in Figure 3A.
# The Experimental Procedures cite Figures 6C to 6E for the two-session groups; Figures 6B to 6D use them.
# The Results give psychometric performance for the "first two days"; Figure 6D shows only day 2 of them.
# L5 apical dendrites are 2,469 in''')
h('schema_version: 2','''#
# What changed on 2026-12-28.
# - Figures were viewed. Now with numbers from them, fig8de-direction-topography, fig8e-l4-neuropil-
#   direction-map, fig8h-passive-active-overlap, fig8i-no-anesthetized-topography and fig8jk-neuropil-
#   anesthetized. The |DI| > 0.5 cutoff of fig8jk is gone.
# - Settled by a figure, and no longer open, are the direction of figs3d-neuropil-correction, the kernel
#   lags (M5), the trial window of the fig4d claims (0 to 10 s), the region the draws of fig7ab-salt-and-
#   pepper come from, the chance level of fig8h, the points where DI is taken (first reading of fig8b),
#   the day groups of Figure 6, and per-mouse against pooled fractions (M7).
# - Newly named as open are "respond-left" on error trials (M4), how Rfit is formed from folds and a third
#   placement of knots (M5), the bin layout of Figure 8E, the mouse missing from Figure 8D, the fit f2
#   comes from (fig8b), the definition of d-prime (fig1e), and whose events drive the model of figs4.
# - Rules of the file's own that could be dropped were dropped, namely the "at least six mice" and "three
#   of four mice" counts, the 90% rule of fig1g and the 300 um and run rules of fig7ab (M8).
# - figs4-dendrite-soma was split; its manual event matching is now figs4-manual-event-match.
# - New claims are figs4-manual-event-match, figs4d-dendrite-larger-briefer, fig4cd-l4-axon-sample-epoch,
#   fig8j-neuropil-touch-overlap and discussion-no-position-tuning.
# - The sample epoch is described with both lengths the paper gives (questions/peron-2015.yaml).
# - The checks at the end of the file before 2026-12-28 are of the earlier text.
schema_version: 2''')
checks=checks.rstrip('\n')+'''
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: false
  changes:
  - Not a second reader's check. The reader rewrote the file on this date (see the opening comment), so the two checks above are of an earlier text and this one needs a check before an attempt.
'''
open(F,'w').write(head+'claims:\n'+''.join(B[i] for i in ids)+checks)
E
cp claims/peron-2015.yaml $TMPDIR/old.yaml
python $TMPDIR/edit.py && python tools/claims_check.py claims/peron-2015.yaml paper/10.1016-j.neuron.2015.03.027.txt; grep -n -i "\brather\b\|—" claims/peron-2015.yaml; git status --short
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/peron-2015.yaml'))['claims']; o={c['id'] for c in yaml.safe_load(open(__import__('os').environ['TMPDIR']+'/old.yaml'))['claims']}
ids={c['id'] for c in d}
print(len(d),*(sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')),o-ids,ids-o)
print([c['id'] for c in d if 'criterion' not in c], [x for c in d for x in c.get('depends_on',[]) if x not in ids],[c['id'] for c in d if not c.get('datasets')])
E
sed -n '/^# Shared method/,/^# What changed/p' claims/peron-2015.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Only the two figure-only p-values are flagged, as expected. While re-reading I found two wrong Discussion paragraph numbers, so I'll fix those and rewrap M5.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re,textwrap
F='claims/peron-2015.yaml'; t=open(F).read()
i=t.index('# M5 Encoding'); j=t.index('# M6 Columns')
s=' '.join(l.lstrip('# ') for l in t[i:j].splitlines())
t=t[:i]+textwrap.fill(s,100,initial_indent='# ',subsequent_indent='#    ',break_on_hyphens=False)+'\n'+t[j:]
m=re.search(r'- id: discussion-neurons-per-subvolume.*?source: Discussion, paragraph 3',t,re.S)
t=t[:m.end()-1]+'4'+t[m.end():]
t,n=re.subn(r'("neighboring"\s+\(Discussion,\s+paragraph) 2\)',r'\1 3)',t); assert n==1
open(F,'w').write(t)
E
python $TMPDIR/fix.py; python tools/claims_check.py claims/peron-2015.yaml paper/10.1016-j.neuron.2015.03.027.txt; grep -n -A8 "id: discussion-neurons-per" claims/peron-2015.yaml; git diff --stat; ls -la scripts | head -3; git diff claims/peron-2015.yaml | grep '^+' | awk 'length>104'
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/peron-2015.yaml` is updated to the current protocol and nothing is committed. **It needs a second reader's check before an attempt.** I added a `checks` entry with `ready: false`, because the two earlier checks cover the old text.

## Text read
- I read the version of record: main text, Experimental Procedures, legends, and the full supplement (Figures S1 to S7, Table S1). The paper links no analysis code.
- I also viewed Figures 1 to 8 and S3 to S7 on the PDF pages, which earlier runs could not do.
- I did not open any data. The existing questions file mentions one measured value, the median sample-epoch length; no criterion uses it.

## Counts

| | Claims |
|---|---|
| Total | 51 (was 46; no ids removed) |
| With a quote | 49 (the other 2 are `inferred`, from Table S1 and Figure 8J) |
| With statistics | 14 |
| With a criterion | 49 (the other 2 are settled by expected values) |

Every quote passes the checker, but it exits non-zero on two p-values it cannot find: 0.003 (Figure 8E) and 0.358 (Figure 8I). They are printed only in the figures, and I confirmed both by eye.

`methods-event-detection` has no `datasets:` because it rests on another paper's recordings.

## What changed
- **Numbers from Figure 8:** the direction-map claims now have their r and p values, and the passive/active overlap claim has its percentages.
- **Settled by figures:**
  - direction of the neuropil-correction effect
  - kernel lags
  - the 0 to 10 s trial window
  - chance level for the passive/active overlap
  - per-mouse versus pooled fractions
- **New claims:** `figs4-manual-event-match` (split from `figs4-dendrite-soma`), `figs4d-dendrite-larger-briefer`, `fig4cd-l4-axon-sample-epoch`, `fig8j-neuropil-touch-overlap` and `discussion-no-position-tuning`.
- **Removed rules:** several thresholds the paper does not give, such as "at least six mice".
- **Corrections:** both stated sample-epoch lengths are now given, and one Discussion paragraph reference is fixed.

## Details the paper leaves open
- **Encoding model** (can change every class fraction):
  - penalty scale: one for all neurons, or one per neuron
  - tent knots: equal spacing, quantiles, or the plotted range
  - frames fitted: all, or the first 6 s
  - Rfit: joined folds, or the mean of five
- **Task-related shuffle:** within a trial, or across the session.
- **Trial-type ROC:** "respond-left" as the correct side or the licked side; the trial itself kept in or left out of the mean.
- **Directionality index:** taken at ±0.003 per mm or at the end knots; from the full or the curvature-only fit.
- **Figure 8E:** 45 µm bins overlapping or side by side (the printed p suggests overlapping); which mouse is missing from the seven.
- **Learning:** decoder input; which neurons enter the Rfit vectors; how sessions are split; which days are the psychometric "first two days".
- **Others:** d-prime, whisking amplitude, passive response window, reward-cue window, S5 map voxels, the RMS shuffle, the percentile used for baseline fluorescence, and the correlation-based classifier. Each has its readings in its criterion.

## Missing from the paper
- **No rule for hand-matching dendrite and soma events:** that claim is blocked unless the data record the matches.
- **No matching distance or pixel fraction for the nuclei counts:** `fig2e-fraction-imaged` is blocked unless the data hold the counts.
- **No test or cutoff for several findings stated only in words:** the remaining thresholds are the file's own. The main ones are in `fig7ab-salt-and-pepper`, `fig8b-direction-tuned`, `fig8h-passive-active-overlap` (partial outcome only) and `discussion-no-position-tuning`. Check these first.

## End of run

57 turns, 6 minutes, $2.98 at API prices, result: success.
