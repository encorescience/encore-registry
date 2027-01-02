# kamps-2025 · claims · run 53268796589

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; ls claims | wc -l; wc paper/*.txt claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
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
 "file_path": "tools/claims_check.py"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00424.txt"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-imag_a_00424.supp-imag_a_00424-supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are present. The paper names ds005374, not ds005783, so I'll check the archive's description, then the linked code.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl "kamps-2025\|ds005783" --include=* . 2>/dev/null | grep -v '^./.git/' | head; cat papers/datasets/kamps-2025.yaml 2>/dev/null; which pdftotext; python -c "import fitz" ; python -c "import pypdf"
```

**Agent calls Bash**

```bash
for d in ds005783 ds005374; do curl -sS -m 60 -H 'content-type: application/json' https://openneuro.org/crn/graphql -d "{\"query\":\"{dataset(id:\\\"$d\\\"){latestSnapshot{tag description{Name Authors DatasetDOI ReferencesAndLinks} readme}}}\"}"; echo; done
```

```
Exit code 1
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
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
V=53ba7725d61343a29a2e3e6da5d75f28; curl -sS -m 60 "https://api.osf.io/v2/nodes/6yehp/?view_only=$V" | head -c 3000; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/6yehp/files/osfstorage/?view_only=$V&page%5Bsize%5D=100" | head -c 6000; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/6yehp/children/?view_only=$V" | head -c 3000
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cat > $TMPDIR/s/ls.py <<'E'
import json,urllib.request as u,sys
V="view_only=53ba7725d61343a29a2e3e6da5d75f28"
def g(x):
    if V not in x: x+=("&" if "?" in x else "?")+V
    return json.load(u.urlopen(x,timeout=60))
def walk(url,d=0):
    while url:
        r=g(url)
        for f in r["data"]:
            a=f["attributes"]
            if a["kind"]=="folder":
                print(a["materialized_path"]); 
                n=f["relationships"]["files"]["links"]["related"]["href"]
                if d<5: walk(n,d+1)
            else: print(a["materialized_path"],a["size"],f["links"].get("download"),a["date_modified"])
        url=r["links"].get("next")
def node(i):
    print("NODE",i); walk(f"https://api.osf.io/v2/nodes/{i}/files/osfstorage/?page%5Bsize%5D=100")
    for c in g(f"https://api.osf.io/v2/nodes/{i}/children/")["data"]: print(c["attributes"]["title"]); node(c["id"])
node("6yehp")
E
python -I $TMPDIR/s/ls.py > $TMPDIR/s/list.txt; wc -l $TMPDIR/s/list.txt; grep -viE '\.(mp4|avi|mov|png|jpg)' $TMPDIR/s/list.txt | head -150
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds005783.yaml; grep -n -A12 'imag_a_00424' papers/manifest.yaml | head -40; sed -n '/"data": {/,/"where"/p' schemas/claims.schema.json; grep -n -A25 '"allOf"' schemas/claims.schema.json
```

```
249 /tmp/claude-1001/s/list.txt
NODE 6yehp
Representation of navigational affordances and ego-motion in the occipital place area
NODE 6mbrc
/preregistration/
/preregistration/PreregExp1_10-25-22.pdf 2351509 https://osf.io/download/qtwb5/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2022-10-25T18:45:57.923559
/preregistration/PreregExp1_11-13-22.pdf 2353846 https://osf.io/download/p2smu/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2022-11-13T17:37:56.868001
/preregistration/PreregExp1_3-1-23.docx 2030093 https://osf.io/download/3grdh/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2023-03-01T17:56:23.792008
/data/
/data/multivariate_results.csv 24240 https://osf.io/download/qa437/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-03-05T19:46:51.342510
/data/univariate_results.csv 24922 https://osf.io/download/7kp4z/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-03-05T19:47:15.916883
/scripts/
/scripts/experimental presentation scripts/
/scripts/experimental presentation scripts/experiment/
/scripts/experimental presentation scripts/psy_record_keypresses.m 828 https://osf.io/download/wbqfj/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-03-05T19:28:14.189322
/scripts/experimental presentation scripts/runANA.m 7571 https://osf.io/download/xj2r3/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-03-05T19:28:14.337036
/scripts/analysis scripts/
/scripts/analysis scripts/stats_egomotion.R 20816 https://osf.io/download/rsm9z/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-04-30T21:05:33.529969
/scripts/analysis scripts/stats_affordance.R 25951 https://osf.io/download/9pzse/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-04-30T21:05:33.541937
/scripts/analysis scripts/stats_expectation.R 20208 https://osf.io/download/dmafj/?view_only=53ba7725d61343a29a2e3e6da5d75f28 2024-04-30T21:05:34.048184
[... 6 more lines not kept]
```

```
# Whether each paper OpenNeuro:ds005783 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005783
date: '2027-01-02'
papers:
- doi: 10.1162/imag_a_00424
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others:
    - OpenNeuro:ds005374
    - OSF:6yehp
  verdict: primary
  by: agent
  reason: The dataset has the paper's title, authors, subject count (16), 14-condition navigation task and localizer, and its metadata
    asks users to cite this paper. The OpenNeuro accession printed in the paper (ds005374) is an unrelated healthy aging study by
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p dl; V='?view_only=53ba7725d61343a29a2e3e6da5d75f28'; for p in rsm9z:ego.R 9pzse:aff.R dmafj:exp.R xj2r3:runANA.m 3grdh:prereg.docx kmpxc:dict.xlsx; do curl -sSL -m 120 -o dl/${p#*:} "https://osf.io/download/${p%%:*}/$V"; done; ls -l dl; sha256sum dl/*; cat dl/aff.R
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s/ox.py <<'E'
import zipfile,re,sys,html
z=zipfile.ZipFile(sys.argv[1]); 
for n in z.namelist():
    if n in("word/document.xml",) or n.startswith("xl/sharedStrings"):
        t=z.read(n).decode(); t=re.sub(r"</w:p>|</si>","\n",t); print(html.unescape(re.sub(r"<[^>]+>","",t)))
E
python -I s/ox.py dl/prereg.docx; echo =====DICT; python -I s/ox.py dl/dict.xlsx; echo ====RUN; cat dl/runANA.m
```

Result: the fetched text is not kept.

```
Traceback (most recent call last):
  File "/tmp/claude-1001/s/ox.py", line 2, in <module>
    z=zipfile.ZipFile(sys.argv[1]);
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1432, in __init__
    self._RealGetContents()
    ~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1499, in _RealGetContents
    raise BadZipFile("File is not a zip file")
zipfile.BadZipFile: File is not a zip file
=====DICT
Traceback (most recent call last):
  File "/tmp/claude-1001/s/ox.py", line 2, in <module>
    z=zipfile.ZipFile(sys.argv[1]);
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1432, in __init__
    self._RealGetContents()
    ~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/zipfile/__init__.py", line 1499, in _RealGetContents
    raise BadZipFile("File is not a zip file")
zipfile.BadZipFile: File is not a zip file
====RUN
[... 6 more lines not kept]
```

**Agent**

OSF returned 500s. I'll retry with parallel downloads, without the view-only key since the project is public.

**Agent calls Bash**

```bash
cd $TMPDIR; V='?view_only=53ba7725d61343a29a2e3e6da5d75f28'
get(){ id=${1%%:*}; out=dl/${1#*:}; for u in "https://osf.io/download/$id/" "https://osf.io/download/$id/$V" "https://osf.io/download/$id/"; do c=$(curl -sSL -m 15 -o $out -w '%{http_code}' "$u"); [ "$c" = 200 ] && break; sleep 1; done; echo "$1 $c"; }
for p in rsm9z:ego.R 9pzse:aff.R dmafj:exp.R xj2r3:runANA.m 3grdh:prereg.docx kmpxc:dict.xlsx; do get $p & done; wait; ls -l dl; head -c 300 dl/aff.R
```

```
xj2r3:runANA.m 500
rsm9z:ego.R 500
kmpxc:dict.xlsx 500
3grdh:prereg.docx 500
dmafj:exp.R 500
9pzse:aff.R 500
total 24
-rw-r--r-- 1 runner runner 265 Jan  2 08:12 aff.R
-rw-r--r-- 1 runner runner 265 Jan  2 08:12 dict.xlsx
-rw-r--r-- 1 runner runner 265 Jan  2 08:12 ego.R
-rw-r--r-- 1 runner runner 265 Jan  2 08:12 exp.R
-rw-r--r-- 1 runner runner 265 Jan  2 08:12 prereg.docx
-rw-r--r-- 1 runner runner 265 Jan  2 08:12 runANA.m
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s/dl.py <<'E'
import json,urllib.request as u,concurrent.futures as cf
V="view_only=53ba7725d61343a29a2e3e6da5d75f28"
F=dict(rsm9z="ego.R",**{"9pzse":"aff.R"},dmafj="exp.R",xj2r3="runANA.m",**{"3grdh":"prereg.docx"},kmpxc="dict.xlsx")
def one(k):
    out=[k]
    try:
        d=json.load(u.urlopen(f"https://api.osf.io/v2/files/{k}/?{V}",timeout=20))["data"]
        p=d["attributes"]["path"]
    except Exception as e: return k,"api",str(e)
    for url in (f"https://files.osf.io/v1/resources/6mbrc/providers/osfstorage{p}?{V}",f"https://files.osf.io/v1/resources/6mbrc/providers/osfstorage{p}"):
        try:
            b=u.urlopen(url,timeout=25).read(); open("dl/"+F[k],"wb").write(b); return k,F[k],len(b)
        except Exception as e: out.append(str(e))
    return out
with cf.ThreadPoolExecutor(6) as x:
    for r in x.map(one,F): print(r)
E
python -I s/dl.py
```

```
['rsm9z', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['9pzse', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['dmafj', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['xj2r3', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['3grdh', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['kmpxc', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
Shell cwd was reset to
```

**Agent**

OSF file storage is failing server-side. I'll retry for a bounded time while fetching Figure 3A (the hypothesis matrices) and setting up supplement text extraction.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3; do python -I s/dl.py | tee s/o; grep -q 'HTTP Error' s/o || break; sleep 15; done
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p fig; curl -sSL -m 30 -A 'Mozilla/5.0' -o fig/pmc.html https://pmc.ncbi.nlm.nih.gov/articles/PMC12319941/; ls -l fig; grep -oE 'https://cdn[^" ]+\.jpg' fig/pmc.html | sort -u; head -c 300 fig/pmc.html; curl -sS -m 30 "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC12319941"
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -m venv v >/dev/null && v/bin/pip install -q pypdf 2>&1 | tail -2; v/bin/python - <<'E'
import pypdf
r=pypdf.PdfReader("paper/10.1162-imag_a_00424.supp-imag_a_00424-supp.pdf")
t="\n".join(p.extract_text() for p in r.pages); open("supp.txt","w").write(t); print(len(t)); print(t[1800:3800])
E
```

```
['rsm9z', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['9pzse', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['dmafj', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['xj2r3', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['3grdh', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['kmpxc', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['rsm9z', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['9pzse', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['dmafj', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['xj2r3', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['3grdh', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['kmpxc', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['rsm9z', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['9pzse', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['dmafj', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['xj2r3', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['3grdh', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
['kmpxc', 'HTTP Error 500: Internal Server Error', 'HTTP Error 500: Internal Server Error']
Shell cwd was reset to
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0163/12319941; for f in 62194a7c0ccf/imag_a_00424_fig3 617da75974f1/imag_a_00424_fig4 8d7110c17bb5/imag_a_00424_fig6 d002f2d15f8f/imag_a_00424_fig5; do curl -sSL -m 20 -A 'Mozilla/5.0' -o fig/$(basename $f).jpg $B/$f.jpg & done; wait; file fig/*.jpg; pwd; echo $TMPDIR; timeout 40 python -I s/dl.py
```

**Agent calls Bash**

```bash
for u in "https://web.archive.org/web/2025id_/https://osf.io/download/rsm9z/" "https://api.github.com/search/repositories?q=kamps+navigational+affordances"; do curl -sSL -m 20 "$u" | head -c 400; echo; done; curl -sS -m 20 "https://api.osf.io/v2/files/rsm9z/versions/" | head -c 1500
```

```
fig/imag_a_00424_fig3.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 734x394, components 3
fig/imag_a_00424_fig4.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 763x541, components 3
fig/imag_a_00424_fig5.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 750x372, components 3
fig/imag_a_00424_fig6.jpg: JPEG image data, JFIF standard 1.01, resolution (DPI), density 96x96, segment length 16, baseline, precision 8, 678x273, components 3
/tmp/claude-1001
/tmp/claude-1001
('rsm9z', 'ego.R', 20816)
('9pzse', 'aff.R', 25951)
('dmafj', 'exp.R', 20208)
('xj2r3', 'runANA.m', 7571)
('3grdh', 'prereg.docx', 2030093)
('kmpxc', 'dict.xlsx', 11080)
Shell cwd was reset to
```

Result: the fetched text is not kept.

**Agent**

OSF recovered. Reading the code, preregistration and figures.

**Agent calls Bash**

```bash
cd $TMPDIR; sha256sum dl/*; cat dl/aff.R | head -c 29000
```

```
0827ad925f90ecf6d46b6ab40b8d31ee08d644b801069621095cdc951b10edd1  dl/aff.R
13d3e89e584362ec4ce85a8f4085eb2969dbbdf3462efb5c8aff70031ed53c3a  dl/dict.xlsx
70b42e3973aac330ed134ecf8533838a31168f4d62c83d47bb4fc8e8a9d744cb  dl/ego.R
198f579c0d8561868c2b373db1a3f8cac79ee563460a5ac3231a30d28ad9e1a3  dl/exp.R
1253cfc49d7474014fb9334a4d5d7491572fd8defef3bd3728ef5c958724f4f4  dl/prereg.docx
03183e1960fe5e15c35c7d5b964117552ca6edfacc233687ee0de88f3220305b  dl/runANA.m
library(lme4)
library(ggpubr)
library(tidyverse)
library(rstatix)

#load data
unidata <- read.csv('[removed: a home directory path]/Documents/Projects/MIT/ANA/Analyses/uni/univariate_results.csv')
multidata <- read.csv('[removed: a home directory path]/Documents/Projects/MIT/ANA/Analyses/multi/multivariate_results.csv')



################################################################################
### Two doors vs. one door ###

[... 498 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -I s/ox.py dl/prereg.docx; echo =====DICT; python -I s/ox.py dl/dict.xlsx; echo ====RUN; cat dl/runANA.m
```

```
<persisted-output>
Output too large (60.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45ad72b0-8122-46f8-8d04-1fdfe8f64802/tool-results/bebmhjrfd.txt

Preview (first 2KB):
Amendment 2 (2-19-23)

This document is a second amended version of our initial preregistration (https://osf.io/6yehp/?view_only=53ba7725d61343a29a2e3e6da5d75f28). Prior to analyzing the experimental data, we made two minor changes to our analysis plan, summarized below. Portions of text deviating from the original preregistration are highlighted in red. 

Visual inspection of the localizer data revealed a significant percentage of subjects with strong activation near, but just outside, the search space for OPA (our primary region of interest). Additionally, a small number of subjects appeared to have weak or no significant activation in the vicinity of OPA. In order to ensure that our ROI definition captured peak OPA voxels, and discriminated between subjects who do or do not have a clear OPA, we hand-defined scene-selective voxels for each scene region in each subject based on the contrast of scenes > objects (using the original parcel search spaces as a loose anatomical guide). The localizer data were thresholded at p < 10-3, and only voxels surviving this threshold were included. OPA, PPA, and RSC were then defined as the top 50 voxels within the hand-defined mask in each hemisphere. For univariate analyses, responses from all voxels, and from both hemispheres, were averaged together. For multivariate analyses, responses from the 50 voxels in each hemisphere were concatenated, creating a 100-voxel array of responses to each condition. Participants were excluded from the analysis if they did not show at least 50 significant voxels in each hemisphere. This approach resulted in the loss of 2 subjects (one subject was missing OPA in the left hemisphere only; a second was missing OPA bilaterally), resulting in a final sample size of N=14
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/imag_a_00424_fig3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/imag_a_00424_fig6.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/imag_a_00424_fig5.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; python -I s/ox.py dl/prereg.docx | sed -n '4,400p' | grep -v '^\s*$' | head -c 27000
```

```
This document is a second amended version of our initial preregistration (https://osf.io/6yehp/?view_only=53ba7725d61343a29a2e3e6da5d75f28). Prior to analyzing the experimental data, we made two minor changes to our analysis plan, summarized below. Portions of text deviating from the original preregistration are highlighted in red. 
Visual inspection of the localizer data revealed a significant percentage of subjects with strong activation near, but just outside, the search space for OPA (our primary region of interest). Additionally, a small number of subjects appeared to have weak or no significant activation in the vicinity of OPA. In order to ensure that our ROI definition captured peak OPA voxels, and discriminated between subjects who do or do not have a clear OPA, we hand-defined scene-selective voxels for each scene region in each subject based on the contrast of scenes > objects (using the original parcel search spaces as a loose anatomical guide). The localizer data were thresholded at p < 10-3, and only voxels surviving this threshold were included. OPA, PPA, and RSC were then defined as the top 50 voxels within the hand-defined mask in each hemisphere. For univariate analyses, responses from all voxels, and from both hemispheres, were averaged together. For multivariate analyses, responses from the 50 voxels in each hemisphere were concatenated, creating a 100-voxel array of responses to each condition. Participants were excluded from the analysis if they did not show at least 50 significant voxels in each hemisphere. This approach resulted in the loss of 2 subjects (one subject was missing OPA in the left hemisphere only; a second was missing OPA bilaterally), resulting in a final sample size of N=14. 
Prior to discovering the above issues with our ROI analysis, we analyzed the data as planned in our original preregistration, and found only weak evidence for our hypotheses. One possibility is that the strength of the predicted effects was diminished due
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -I s/ox.py dl/dict.xlsx | grep -v '^\s*$' | head -c 14000; echo; echo ====RUN; cat dl/runANA.m
```

```
variable
file
description
unit
participantID
excluded_runs_EXP
excluded_runs_LOC
participant_info.csv
participant ID number
experimental runs that were excluded (e.g., due to excessive motion) after preprocessing
localizer runs that were excluded (e.g., due to excessive motion) after preprocessing
univariate_results.csv
*_contralat_door
*_expected
*_ipsilat_door
*_contralat_turn
*_ipsilat_turn
*_expected_contralat
*_unexpected_contralat
*_expected_ipsilat
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in ego exp; do echo "#### $f"; grep -nE '^#|t\.test|region *==|region *!=|p.adjust|correction|abs\(|within *=' dl/$f.R | head -c 14000; done
```

```
#### ego
6:#load data
12:################################################################################
13:### Forward vs backward ###
15:#t tests
16:t.test(unidata$OPA_forward,unidata$OPA_backward, paired = TRUE, alternative = "two.sided")
17:t.test(unidata$PPA_forward,unidata$PPA_backward, paired = TRUE, alternative = "two.sided")
18:t.test(unidata$RSC_forward,unidata$RSC_backward, paired = TRUE, alternative = "two.sided")
19:t.test(unidata$EVC_forward,unidata$EVC_backward, paired = TRUE, alternative = "two.sided")
21:#paired t tests comparing regions
22:t.test(unidata$OPA_forward-unidata$OPA_backward,unidata$PPA_forward-unidata$PPA_backward, paired = TRUE, alternative = "greater")
23:t.test(unidata$OPA_forward-unidata$OPA_backward,unidata$RSC_forward-unidata$RSC_backward, paired = TRUE, alternative = "greater")
24:t.test(unidata$OPA_forward-unidata$OPA_backward,unidata$EVC_forward-unidata$EVC_backward, paired = TRUE, alternative = "greater")
26:#ANOVA - 2 affordance x 3 region
40:#ANOVA - follow up 2 affordance x 3 region (OPA vs. PPA vs. MPA)
41:df_opa_ppa_mpa <- df[(df$region!="EVC"), c("region","doorside","beta","subject")]
43:                      within = c(doorside, region))
48:#ANOVA - follow up 2 affordance x 2 region (OPA vs. PPA)
49:df_opa_ppa <- df[(df$region=="OPA" | df$region=="PPA"), c("region","doorside","beta","subject")]
51:                      within = c(doorside, region))
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -I s/ox.py dl/prereg.docx | grep -v '^\s*$' > prereg.txt; python - <<'E'
t=open('/tmp/claude-1001/prereg.txt').read()
i=t.find('we will find stronger decoding of affordance direction'); print(t[i:i+14000])
E
grep -n -i -oE '.{80}(smooth|FWHM|room type|texture|V1|one-back|high-pass).{120}' prereg.txt | head -30
sed -n 300,400p dl/exp.R | head -50
```

```
we will find stronger decoding of affordance direction (i.e., calculated as within- minus between-correlations for the left, right, and both conditions) for the forward conditions than the backward conditions, tested with a paired samples t-test (one tailed). We further predict this effect will be stronger in OPA than other scene regions (PPA, RSC; tested using a repeated measures ANOVA with factors for region and condition) and early visual cortex (EVC; again  tested using a repeated measures ANOVA with factors for region and condition).  
Navigational predictions
        Successfully predicting future states and updating these predictions based on ongoing sensory input is fundamental to successful visually-guided action. However, given its anatomical location relatively early in the visual hierarchy (adjacent to area V3), most studies have only explored OPA responses to bottom-up visual information. Does OPA support navigational predictions? We address this general question in two ways.
        First, if OPA represents navigational predictions, then OPA responses will differ depending on whether the depicted navigation follows an expected path versus an unexpected path. To test this prediction, we will analyze conditions 11, 12, 13, and 14, which depict left or right turns in the direction of either an open doorway that affords further navigation (i.e., an “expected” direction) or away from a doorway toward a wall containing a painting, which does not afford further navigation (i.e., an “unexpected” direction). For univariate analyses, we predict a difference between conditions, but do not predict a particular direction of the effect, since an effect in either direction would be meaningful (e.g., we might observe greater responses to the expected than unexpected condition since it is possible to predict further into the future in the expected case; or we might observe greater responses to the unexpected than the expected condition since the unexpected condition wo
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/*2025* | head -5; grep -l "data: elsewhere" claims/*.yaml | head -3; for f in $(grep -l "fMRI\|openneuro" claims/*.yaml | head -60); do grep -q "ROI" $f && echo $f; done | head -5
```

```
claims/amjad-2025.yaml
claims/ammann-2025.yaml
claims/anderson-2025.yaml
claims/ashworth-2025.yaml
claims/bai-2025.yaml
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/allen-2026.yaml
claims/aminoff-2015.yaml
claims/arsenault-2019.yaml
claims/aubonnet-2026.yaml
claims/bezmaternykh-2021.yaml
claims/bierlich-2024.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/imag_a_00424_fig4.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -B3 -A12 'claims_check\|supp' .github/workflows/papers.yml | head -120; grep -rln 'pdftotext\|supp.*\.pdf' tools docs claims | head; grep -l "supplement PDF\|supplementary PDF" claims/*.yaml | head
```

```
docs/pipeline.md
docs/pilot-notes/lanfranco-2025-01.md
claims/settell-2021.yaml
claims/yu-2016/crcns-ssc-7.yaml
claims/gu-2026.yaml
claims/windolf-2025.yaml
claims/fan-2024.yaml
claims/xiao-2026.yaml
claims/sabatini-2024.yaml
claims/churchland-2010/000138.yaml
claims/allen-2026.yaml
claims/ashworth-2025.yaml
claims/athalye-2023.yaml
claims/bai-2025.yaml
claims/bellet-2021.yaml
claims/bonnevie-2013.yaml
claims/boran-2019.yaml
claims/bouchard-2013.yaml
claims/calvigioni-2023.yaml
claims/campbell-2023.yaml
```

**Agent calls Bash**

```bash
head -60 claims/aubonnet-2026.yaml; python - <<'E'
t=open('/tmp/claude-1001/prereg.txt').read()
i=t.find('Modeling',t.find('Copyright Waiver')); print(t[i-200:i+5000])
E
```

```
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
# Code. None is linked ("Analysis scripts are available from the corresponding author upon
# reasonable request"), so none was read. No data file of either dataset was looked at.
#
# Data the paper used, as it reports them. 138 people from the two OpenNeuro datasets (versions
# 1.0.1 of each), retrieved November 29, 2023: 78 with first-episode psychosis (FEP; 23 female) and
# 60 controls (CTR; 26 female). FEP is split into medicated (51) and unmedicated (27, being 14
# drug-free and 13 drug-naive, Table S1). One 5 min resting EEG with eyes open per person, 60-channel
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -oE '/stimuli/[^ ]+( [^ /]+)*\.(mov|mp4)' s/list.txt | sed -E 's/room[0-9]/roomN/' | sort | uniq -c | head -60; mkdir -p px; python -I - <<'E'
import zipfile
z=zipfile.ZipFile('/tmp/claude-1001/dl/prereg.docx')
for n in z.namelist():
    if 'media' in n: open('/tmp/claude-1001/px/'+n.split('/')[-1],'wb').write(z.read(n)); print(n,z.getinfo(n).file_size)
E
curl -sSL -m 20 -A 'Mozilla/5.0' -o fig/fig2.jpg https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0163/12319941/8ed1b8b89558/imag_a_00424_fig2.jpg; sed -n 146,158p dl/ego.R
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/px/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/fig2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/gen.py <<'E'
import yaml
HEAD = '''# Claims for Kamps, Chen, Kanwisher & Saxe (2025), "Representation of navigational affordances and
# ego-motion in the occipital place area", Imaging Neuroscience, doi:10.1162/imag_a_00424,
# tested on OPENNEURO:ds005783.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The article as served by PubMed Central (PMC12319941, JATS flattened to text), with
# Methods, and its supplement (PDF, 6 pages: deviations from the preregistration, Supplemental
# Figures 1 to 4 and the preregistered analyses). No PDF of the article was supplied; Figures 2 to 6
# were viewed on PubMed Central. The supplement exists only as a PDF, so quotes whose source starts
# with "Supplement" are checked against text extracted from that PDF, not against the article text.
#
# CODE READ. OSF project 6yehp, component 6mbrc (no commits; files by name, date and sha256):
# stats_affordance.R (2024-04-30, 0827ad92), stats_egomotion.R (2024-04-30, 70b42e39),
# stats_expectation.R (2024-04-30, 198f579c), runANA.m (stimulus presentation, 2024-03-05, 03183e19),
# data_dictionary.xlsx (2024-03-06, 13d3e89e) and the preregistration with both amendments
# (PreregExp1_3-1-23.docx, 1253cfc4). The R scripts hold the t-tests and ANOVAs only. They start from
# per-participant tables; no code for preprocessing, the GLM, ROI definition or the distances is there.
# Those tables (data/univariate_results.csv, data/multivariate_results.csv) and
# metadata/participant_info.xlsx (the excluded runs of each participant) are in the same component.
# They are data of the paper and were not opened.
#
# DATASET. The paper prints OpenNeuro ds005374 as its data, which is an unrelated study of healthy
# aging. ds005783 carries the paper's title and authors. Only its title and description were read.
# The description says 17 participants; the paper reports 16.
#
# DATA THE PAPER USED. 16 adults (9 female, mean age 29.3), 3 T Siemens Prisma, 2 mm isotropic BOLD,
# 46 slices, TR 2 s, one T1w image each. Two tasks. Localizer: 3 runs of 158 volumes, 15 s blocks of
# dynamic Scenes, Objects, Faces and Scrambled Objects. Experimental: 8 runs of 228 volumes,
# event-related, 14 conditions x 4 repetitions per run, one-back task. Usable runs (Data exclusion;
# the preregistration lists them as experimental/localizer by participant number): 1002 6/3,
# 1007 5/1, 1012 5/3, 1013 5/2, and 8/3 for 1003 to 1006, 1008 to 1011 and 1014 to 1017. In five
# participants one run froze near its end and was kept, with events modelled up to that point.
#
# CONDITION NUMBERS. The Methods and Results number the conditions one way; Figure 2 as published,
# the preregistration and the stimulus script (runANA.m) number them another way. Criteria therefore
# name conditions by content. Text number (figure and script number): two doors forward 1 (1), left
# door forward 2 (2), right door forward 3 (3), two doors backward 4 (6), left door backward 5 (7),
# right door backward 6 (8), left door left turn 7 (11), right door left turn 8 (13), left door right
# turn 9 (12), right door right turn 10 (14), left door with inverted right door, forward 11 (4),
# right door with inverted left door, forward 12 (5), the same two in the other room layout 13 (9)
# and 14 (10). The author must establish which numbering the dataset's event codes follow. In the
# script, code 16 is a one-back repeat of the previous movie and 0 and 15 are fixation.
#
# SHARED METHOD, named in the criteria by letter.
# A  Preprocessing (Methods, Functional data preprocessing): fMRIPrep 21.0.1, BOLD in
#    MNI152NLin6Asym space.
# B  GLM per run (Methods, Modeling): condition boxcars convolved with a double-gamma HRF; nuisance
#    regressors for frame-wise motion, anatomical CompCor from white matter and CSF, and one impulse
#    per volume flagged by ART (0.4 mm total displacement, or intensity more than 3 s.d. from the
#    mean); high-pass filter on design and smoothed data; FSL FILM. Raw betas, not percent signal
#    change (Supplement, Deviations).
# C  ROIs (Methods, ROI definition; Figure 1 legend), from localizer runs only: OPA, PPA and MPA are
#    the top 50 voxels per hemisphere for scenes > objects, within a hand-defined cluster
#    thresholded at p < 10^-3, not required to be contiguous. EVC is the top 50 voxels per hemisphere
#    for all conditions > fixation within a search space from Wang et al. (2015). One participant
#    lacks OPA and a second lacks PPA and MPA. The preregistration (Amendment 2) says a region needs
#    at least 50 significant voxels in each hemisphere.
# D  Univariate response (Methods, Univariate analyses): mean beta over the ROI's voxels per run, then
#    over runs, then over hemispheres. For contralateral and ipsilateral measures each hemisphere is
#    taken first (left is contralateral for a right-hemisphere ROI), then the two are averaged.
# E  Multivariate distance (Methods, Multivariate analyses): runs split in half in every possible way
#    (2 against 3 runs when five are usable); mean beta per voxel in each half; Euclidean distance
#    between every condition in one half and every condition in the other; mean over splits. The two
#    hemispheres' voxels are concatenated into one 100-voxel pattern (preregistration, Amendment 2).
#    "Within" and "between" are the plain means of the distances over the named condition pairs
#    (data_dictionary.xlsx; cells in Figure 3A). Decoding is between minus within. No normalisation
#    of patterns is described.
# F  Tests (Results; the R scripts): paired t-tests over participants who have the region, one-tailed
#    in the predicted direction unless stated, alpha 0.05, no correction for multiple comparisons.
#    Region effects are the interaction in a repeated measures ANOVA (rstatix anova_test, region x
#    condition) over participants who have all regions compared, with the default of
#    get_anova_table: Greenhouse-Geisser correction when Mauchly's test is significant.
#
# OPEN DETAILS that neither the paper nor its code fixes, with the readings the text allows. They
# apply to every claim unless a claim is named. The outcome is the one all readings give; otherwise
# the author follows docs/protocol.md, Reader, step 3.
# O1 The hand-drawn clusters are not described further and no masks are named as shared. The
#    preregistration says the original parcels (Julian et al., 2012) were "a loose anatomical guide"
#    and the supplement says peak OPA activation often fell outside them. Readings: (a) per hemisphere
#    the contiguous suprathreshold cluster that overlaps or lies nearest to the parcel, allowed to
#    extend beyond it; (b) all suprathreshold voxels within the parcel after enlarging it to take in
#    the nearby peak. The unenlarged parcel is the plan the authors rejected, a variant only.
# O2 Ranking of the top 50 voxels: (a) by the contrast's t or z statistic; (b) by its beta estimate.
# O3 Smoothing. Modeling says "the smoothed data" without a kernel; the only kernel in the paper is
#    the 6 mm FWHM of fMRIPrep's ICA-AROMA step. Readings: (a) the preprocessed BOLD smoothed at 6 mm;
#    (b) the non-aggressively denoised ICA-AROMA series, smoothed at 6 mm by fMRIPrep.
# O4 The high-pass filter is printed as "120 Hz", impossible at TR 2 s. Read as a 120 s cutoff.
# O5 Motion regressors: (a) the six realignment parameters; (b) framewise displacement. The number of
#    CompCor components is not given; fMRIPrep's retained set (50% of variance) is what is described.
# O6 Event duration: (a) 2.5 s, the stated presentation time; (b) 3 s, the stated clip length.
# O7 One-back repeats: (a) modelled with the condition they repeat; (b) a regressor of no interest.
# O8 EVC search space within the Wang et al. atlas: (a) V1 (dorsal and ventral); (b) V1, V2 and V3.
#    Applies to claims on EVC.
# O9 Room texture (fig5b claims): how responses to room types were estimated is not said. Readings:
#    a separate GLM with one regressor per room type, over (a) trials of the ten main conditions, as
#    the Results say, with the inverted-door trials in their own regressor; (b) all 14 conditions, as
#    the Methods say.
# O10 Which participants enter which test. The printed degrees of freedom disagree: PPA and MPA have
#    t(14) in most tests but t(15) for turns and conflict, and some region ANOVAs have n = 15, not 14.
#    The Methods (one participant without PPA and MPA) are followed: 15 participants for OPA, PPA and
#    MPA, 16 for EVC, 14 for all three scene regions. Keeping the participant who lacks PPA and MPA
#    where enough voxels exist is a variant.
#
# EXPECTED VALUES. Each finding is that a test is or is not significant in a given direction, so the
# criteria rest on that. The paper's t, F and p are under `statistics`; no effect sizes or means are
# printed as numbers, so `expected` is left out.
'''
T='paired samples t-test, one-tailed'; T2='paired samples t-test, two-tailed'; A='repeated measures ANOVA, interaction'
n14='14 participants'; n15='15 participants'; n16='16 participants'
def s(about,test,stat,p,rel=None,n=None):
    d={}
    if about: d['about']=about
    d['test']=test
    if stat: d['statistic']=stat
    d['p']=p
    if rel: d['p_relation']=rel
    if n: d['n']=n
    return d
def t(r,v,p,rel=None,df=14,test=T): return s(r,test,f't({df}) = {v}',p,rel,f'{df+1} participants')
def f(about,df,v,p,rel=None): return s(about,A,f'F({df}) = {v}',p,rel)
L=[]
def C(id,st,src,q,stats,crit,dep=None):
    d=dict(id=id,statement=st,source=src,quote=q,statistics=stats,criterion=crit)
    if dep: d['depends_on']=dep
    L.append(d)
PRES='Reproduced when p < 0.05 in that direction.'
def ABS(x): return f'A claim of absence, judged on the paper\'s own test. Reproduced when {x}; not reproduced otherwise. The size of the effect is given either way.'
def REG(x): return ('Reproduced when the region x condition interaction (F) over OPA, PPA and MPA has p < 0.05 and the 2 x 2 interactions of OPA with PPA and of OPA with MPA each have p < 0.05 with the larger effect in OPA; partially reproduced when the three-region interaction and one of the two hold. '+x).strip()
AO='Shared method A to C, E and F. Conditions with forward or backward motion only (two doors, left door, right door). Within is the mean distance over pairs with the same door layout, including pairs that differ in motion direction; between is the mean over pairs with different layouts (Figure 3A, first matrix).'
AG='Shared method A to C, E and F. As for the overall test, but only pairs in which one condition moves forward and the other backward (Figure 3A, second matrix).'
P='Results, OPA represents navigational affordances in dynamic scenes, '
M2=P+'Multivariate analyses, paragraph 2; Figure 3B'
# --- affordance multivariate
C('fig3b-affordance-overall-opa','Activity patterns in OPA carry information about navigational affordances. Patterns are more similar between conditions with the same door layout (left, right or both) than between conditions with different layouts.',M2,
 'paired samples t-tests (one tailed) revealed significant navigational affordance decoding in OPA (t (14) = 3.42, p = 0.002)',[t('',3.42,0.002)],AO+' One-tailed paired t-test in OPA, within < between. '+PRES)
C('fig3b-affordance-overall-ppa','Navigational affordance decoding over all condition pairs is also significant in PPA, with a smaller effect than in OPA.',M2,
 'a smaller but significant effect in PPA (t (14) = 2.15, p = 0.03)',[t('',2.15,0.03)],AO+' One-tailed paired t-test in PPA, within < between. Reproduced when p < 0.05 and the mean of between minus within is smaller in PPA than in OPA; partially reproduced when only the test holds.',['fig3b-affordance-overall-opa'])
C('fig3b-affordance-overall-mpa-absent','Navigational affordance decoding over all condition pairs is not significant in MPA.',M2,
 'no significant effect in MPA (t (14) = 1.28, p = 0.11)',[t('',1.28,0.11)],AO+' One-tailed paired t-test in MPA, within < between. '+ABS('p is 0.05 or more'))
C('fig3b-affordance-overall-regions','Overall navigational affordance decoding differs between the scene regions and is stronger in OPA than in PPA and in MPA.',M2,
 'a 3 (region: OPA, PPA, MPA) x 2 (affordance: within, between) repeated measures ANOVA revealed a significant region x affordance interaction (F (1.22,15.85) = 5.65, p = 0.03), driven by stronger responses to affordance information in OPA than in both PPA ... and MPA',
 [f('OPA, PPA and MPA','1.22,15.85',5.65,0.03),f('OPA against PPA','1,13',5.76,0.03),f('OPA against MPA','1,13',6.21,0.03)],
 AO+' '+REG('The paper also reports no difference between PPA and MPA (F(1,14) = 1.48, p = 0.24), which is shown.'))
C('fig3b-affordance-generalize-opa','Affordance decoding in OPA generalizes over ego-motion. It holds when only pairs that differ in motion direction (forward against backward) are compared.',M2,
 'Paired samples t-tests (one tailed) again revealed significant navigational affordance decoding in OPA (t (14) = 3.45, p = 0.002)',[t('',3.45,0.002)],AG+' One-tailed paired t-test in OPA, within < between. '+PRES)
C('fig3b-affordance-generalize-ppa','Affordance decoding that generalizes over ego-motion is also significant in PPA, with a smaller effect than in OPA.',M2,
 'a smaller but significant effect in PPA (t (14) = 2.80, p = 0.007)',[t('',2.80,0.007)],AG+' One-tailed paired t-test in PPA, within < between. Reproduced when p < 0.05 and the mean of between minus within is smaller in PPA than in OPA; partially reproduced when only the test holds.',['fig3b-affordance-generalize-opa'])
C('fig3b-affordance-generalize-mpa-absent','Affordance decoding that generalizes over ego-motion is not significant in MPA.',M2,
 'no significant effect in MPA (t (14) = 0.22, p = 0.42)',[t('',0.22,0.42)],AG+' One-tailed paired t-test in MPA, within < between. '+ABS('p is 0.05 or more'))
C('fig3b-affordance-generalize-regions','Affordance decoding that generalizes over ego-motion differs between the scene regions and is stronger in OPA than in PPA and in MPA.',M2,
 'a significant region x affordance interaction (F (2,26) = 6.67, p < 0.001), driven by stronger responses to affordance information in OPA than in both PPA ... and MPA',
 [f('OPA, PPA and MPA','2,26',6.67,0.001,'<'),f('OPA against PPA','1,13',6.64,0.02),f('OPA against MPA','1,13',8.21,0.01)],
 AG+' '+REG('The printed p < 0.001 does not follow from F(2,26) = 6.67, which gives about 0.005; the criterion uses 0.05.'))
# --- affordance univariate
U1=P+'Univariate analyses, paragraph 1; Figure 4A'
AU='Shared method A to D and F. Conditions with one door and a painting, moving forward or backward. For each hemisphere, the mean response when the door is in the contralateral field and when it is in the ipsilateral field (the painting is then contralateral), averaged over hemispheres.'
C('fig4a-doors-opa','OPA responds more when an open doorway, and not a painting, is in the contralateral visual field.',U1,
 'We found stronger responses to contralateral doors than paintings in OPA (t (14) = 3.84, p < 0.001)',[t('',3.84,0.001,'<')],AU+' One-tailed paired t-test in OPA, contralateral door > ipsilateral door. '+PRES)
C('fig4a-doors-ppa-mpa-absent','A greater response to contralateral doors than paintings is not significant in PPA or in MPA.',U1,
 'but not in PPA (t (14) = 1.73, p = 0.05) or MPA (t (14) = 1.57, p = 0.07)',[t('PPA',1.73,0.05),t('MPA',1.57,0.07)],AU+' One-tailed paired t-test in each region, contralateral door > ipsilateral door. The PPA value is at the threshold (t(14) = 1.73 gives p = 0.053). '+ABS('p is 0.05 or more in both regions')+' It is partially reproduced when that holds in one region only.')
C('fig4a-doors-regions','The preference for contralateral doors differs between the scene regions and is stronger in OPA than in PPA and in MPA.',U1,
 'revealed a significant region x affordance interaction (F (1.13,15.85) = 8.73, p = 0.008), with a stronger contralateral affordance preference in OPA than in both PPA ... and MPA',
 [f('OPA, PPA and MPA','1.13,15.85',8.73,0.008),f('OPA against PPA','1,14',10.10,0.007),f('OPA against MPA','1,14',8.40,0.01)],
 AU+' '+REG('The paper also reports no difference between PPA and MPA (F(1,15) = 0.27, with p misprinted as 6.13), which is shown.'))
# --- EVC affordance
EP='Results, OPA responses to navigational affordances are dissociable from those in EVC, paragraph '
C('fig3b-affordance-evc-absent','Navigational affordance decoding is not significant in EVC, over all pairs or when generalizing over ego-motion.',EP+'1; Figure 3B',
 'we first tested overall navigational affordance decoding, and failed to find a significant effect in EVC (t (15) = 1.63, p = 0.06) ... navigational affordance decoding in EVC was again not significant (t (15) = 1.62, p = 0.06)',
 [t('overall',1.63,0.06,df=15),t('generalizing over ego-motion',1.62,0.06,df=15)],AO+' The generalizing test uses only pairs in which one condition moves forward and the other backward. One-tailed paired t-tests in EVC, within < between. '+ABS('p is 0.05 or more in both tests')+' It is partially reproduced when that holds in one test only.')
C('fig3b-affordance-opa-evc-no-difference','Affordance decoding in OPA does not differ significantly from that in EVC, over all pairs or when generalizing over ego-motion.',EP+'1',
 'failed to reveal a significant affordance x region interaction (F (1,14) = 1.10, p = 0.31) ... failed to reveal a significant affordance x region interaction (F (1,14) = 2.20, p = 0.16)',
 [f('overall','1,14','1.10',0.31),f('generalizing over ego-motion','1,14','2.20',0.16)],AO+' The generalizing test uses only pairs in which one condition moves forward and the other backward. 2 x 2 ANOVA (F) over OPA and EVC. '+ABS('the region x affordance interaction has p of 0.05 or more in both tests')+' It is partially reproduced when that holds in one test only.')
C('fig4a-doors-evc-absent','A greater response to contralateral doors than paintings is not found in EVC.',EP+'1; Figure 4A',
 'greater responses to contralateral doors than paintings were not detected in EVC (t (15) = -0.10, p = 0.54)',[t('',-0.10,0.54,df=15)],AU+' One-tailed paired t-test in EVC, contralateral door > ipsilateral door. '+ABS('p is 0.05 or more'))
C('fig4a-doors-opa-evc','The preference for contralateral doors over paintings is stronger in OPA than in EVC.',EP+'1; Figure 4A',
 'revealed a significant region x affordance interaction (F (1,14) = 7.31, p = 0.02), with stronger responses to contralateral affordance information in OPA than EVC',[f('','1,14',7.31,0.02)],AU+' 2 x 2 ANOVA (F) over OPA and EVC. Reproduced when the interaction has p < 0.05 and the preference is larger in OPA.')
TX='Shared method A to C, E and F, with patterns per room type (eight) in place of conditions; open detail O9 applies. Within is the mean distance between a room type and itself across halves, between is the mean over different room types.'
C('fig5b-texture-all-regions','Activity patterns carry information about room texture (which of eight room types was shown) in EVC and in all three scene regions.',EP+'2; Figure 5B',
 'showed significant decoding in EVC as well as all three scene regions (EVC: t (15) = 4.15, p < 0.001; OPA: t (14) = 2.90, p = 0.006; PPA: t (14) = 2.34, p = 0.02; MPA: t (14) = 1.93, p = 0.04)',
 [t('EVC',4.15,0.001,'<',15),t('OPA','2.90',0.006),t('PPA',2.34,0.02),t('MPA',1.93,0.04)],TX+' One-tailed paired t-test per region, within < between. Reproduced when p < 0.05 in all four regions; partially reproduced when it holds in EVC and in one or two scene regions. Figure 5B labels its axis same minus different, but its legend and positive values mean different minus same.')
C('fig5b-texture-evc-stronger','Sensitivity to room texture is stronger in EVC than in OPA, PPA and MPA.',EP+'2; Figure 5B',
 'significantly stronger sensitivity to room texture information in EVC than in OPA (repeated measures ANOVA, region x room type interaction: F (1,14) = 7.49, p = 0.02), as well as in PPA (region x room type interaction: F (1,14) = 13.54, p = 0.002) and in MPA',
 [f('EVC against OPA','1,14',7.49,0.02),f('EVC against PPA','1,14',13.54,0.002),f('EVC against MPA','1,14',13.12,0.003)],TX+' A 2 x 2 ANOVA (F) for EVC with each scene region. Reproduced when all three interactions have p < 0.05 with the larger effect in EVC; partially reproduced when the one with OPA holds and another does not.')
# --- ego multivariate
G='Results, OPA represents ego-motion in dynamic scenes, '
EM=G+'Multivariate analyses, paragraph 2; Figure 3B'
EO='Shared method A to C, E and F. The ten main conditions, grouped as forward, backward, left turn and right turn. Within is the mean distance over pairs with the same ego-motion, whatever the doors; between is the mean over forward against backward pairs and left against right turn pairs only (Results; Figure 3A, third matrix).'
EG='Shared method A to C, E and F. As for the overall ego-motion test, but only pairs of conditions with different door layouts, in both within and between (Figure 3A, fourth matrix; data_dictionary.xlsx).'
C('fig3b-egomotion-overall-scene-regions','Activity patterns carry information about ego-motion direction (forward, backward, left turn, right turn) in OPA, PPA and MPA.',EM,
 'Paired samples t-tests revealed significant ego-motion decoding in OPA (t (14) = 2.43, p = 0.01), as well as in PPA (t (14) = 2.71, p = 0.008) and in MPA (t (14) = 2.25, p = 0.02)',
 [t('OPA',2.43,0.01),t('PPA',2.71,0.008),t('MPA',2.25,0.02)],EO+' One-tailed paired t-test per region, within < between (one-tailed in stats_egomotion.R). Reproduced when p < 0.05 in all three regions; partially reproduced when it holds in OPA and not in all.')
C('fig3b-egomotion-overall-regions-no-difference','Overall ego-motion decoding does not differ significantly between OPA, PPA and MPA.',EM,
 'failed to reveal a significant interaction between region and ego-motion (F (2,26) = 1.16, p = 0.33)',[f('','2,26',1.16,0.33)],EO+' 3 x 2 ANOVA (F). '+ABS('the region x ego-motion interaction has p of 0.05 or more'))
C('fig3b-egomotion-generalize-opa-ppa','Ego-motion decoding that generalizes over door layout is significant in OPA and in PPA.',EM,
 'Paired samples t-tests revealed significant ego-motion decoding in OPA (t (14) = 1.99, p = 0.03) and PPA (t (14) = 2.41, p = 0.02)',
 [t('OPA',1.99,0.03),t('PPA',2.41,0.02)],EG+' One-tailed paired t-test per region, within < between. Reproduced when p < 0.05 in both; partially reproduced when it holds in one.')
C('fig3b-egomotion-generalize-mpa-absent','Ego-motion decoding that generalizes over door layout is not significant in MPA.',EM,
 'but not in MPA (t (14) = 1.57, p = 0.07)',[t('',1.57,0.07)],EG+' One-tailed paired t-test in MPA, within < between. '+ABS('p is 0.05 or more'))
C('fig3b-egomotion-generalize-regions-no-difference','Ego-motion decoding that generalizes over door layout does not differ significantly between OPA, PPA and MPA.',EM,
 'failed to reveal a significant interaction between region and ego-motion (F (2,26) = 2.18, p = 0.13)',[f('','2,26',2.18,0.13)],EG+' 3 x 2 ANOVA (F). '+ABS('the region x ego-motion interaction has p of 0.05 or more'))
# --- ego uni
FB='Shared method A to D and F. Mean response to the three forward conditions (two doors, left door, right door) and to the three backward conditions.'
TU='Shared method A to D and F. The four turn conditions. For each hemisphere, the mean response to turns toward the contralateral side and toward the ipsilateral side, whatever the door, averaged over hemispheres.'
C('fig4b-forward-scene-regions','OPA, PPA and MPA each respond more to forward than to backward ego-motion.',G+'Univariate analyses, paragraph 1; Figure 4B',
 'we found a significantly greater response to forward motion than backward motion in OPA, as well as in PPA and MPA (all t\u2019s > 2.52, all p\u2019s < 0.03)',
 [s('each of OPA, PPA and MPA',T2,'t > 2.52',0.03,'<')],FB+' Two-tailed paired t-test per region. Reproduced when p < 0.05 with forward higher in all three; partially reproduced when it holds in OPA and not in all.')
C('fig4b-forward-regions','The preference for forward over backward ego-motion differs between the scene regions and is stronger in OPA than in PPA and in MPA.',G+'Univariate analyses, paragraph 1; Figure 4B',
 'revealed a significant region by ego-motion interaction (F (2,26) = 6.22, p = 0.006), driven by a stronger forward ego-motion preference in OPA than in both PPA ... and MPA',
 [f('OPA, PPA and MPA','2,26',6.22,0.006),f('OPA against PPA','1,13',8.92,0.01),f('OPA against MPA','1,13',5.36,0.04)],FB+' '+REG('The paper also reports no difference between PPA and MPA (F(1,14) = 0.55, p = 0.47), which is shown.'))
C('fig4c-turns-scene-regions','OPA, PPA and MPA each respond more to turns toward the contralateral than toward the ipsilateral visual field.',G+'Univariate analyses, paragraph 2; Figure 4C',
 'We found stronger responses to contralateral than to ipsilateral turns in OPA (t (14) = 4.27, p < 0.001), as well as in PPA (t (15) = 4.22, p < 0.001) and MPA (t (15) = 4.21, p < 0.001)',
 [t('OPA',4.27,0.001,'<'),t('PPA',4.22,0.001,'<',15),t('MPA',4.21,0.001,'<',15)],TU+' One-tailed paired t-test per region, contralateral > ipsilateral. Reproduced when p < 0.05 in all three; partially reproduced when it holds in OPA and not in all.')
C('fig4c-turns-regions-no-difference','The preference for contralateral turns does not differ significantly between OPA, PPA and MPA.',G+'Univariate analyses, paragraph 2',
 'did not reveal a significant region by ego-motion interaction (F (2,26) = 2.70, p = 0.09)',[f('','2,26','2.70',0.09)],TU+' 3 x 2 ANOVA (F). '+ABS('the region x turn interaction has p of 0.05 or more'))
# --- ego EVC
V='Results, OPA responses to ego-motion are dissociable from those in EVC, paragraph '
C('fig3b-egomotion-overall-evc','Overall ego-motion decoding is significant in EVC.',V+'1; Figure 3B','found significant sensitivity to ego-motion direction in EVC (t (15) = 2.94, p = 0.005)',[t('',2.94,0.005,df=15)],EO+' One-tailed paired t-test in EVC, within < between. '+PRES)
C('fig3b-egomotion-generalize-evc-absent','Ego-motion decoding is not significant in EVC when it must generalize over door layout.',V+'1; Figure 3B','decoding of ego-motion direction was no longer significant in EVC (t (15) = 0.80, p = 0.22)',[t('','0.80',0.22,df=15)],EG+' One-tailed paired t-test in EVC, within < between. '+ABS('p is 0.05 or more'))
C('fig3b-egomotion-opa-evc-no-difference','Ego-motion decoding does not differ significantly between OPA and EVC, overall or when generalizing over door layout.',V+'1; Figure 3B',
 'failed to find a significant ego-motion by region interaction (F (1,14) = 0.03, p = 0.88) ... failed to reveal a significant region by ego-motion interaction (F (1,14) = 2.30, p = 0.15)',
 [f('overall','1,14',0.03,0.88),f('generalizing over door layout','1,14','2.30',0.15)],EO+' The generalizing test uses only pairs with different door layouts. 2 x 2 ANOVA (F) over OPA and EVC. '+ABS('the region x ego-motion interaction has p of 0.05 or more in both tests')+' It is partially reproduced when that holds in one test only.')
C('fig4b-forward-evc','EVC also responds more to forward than to backward ego-motion.',V+'2; Figure 4B','we found a preference for forward over backward motion in EVC (paired samples t-test, t (15) = 2.70, p = 0.02)',[t('','2.70',0.02,df=15,test=T2)],FB+' Two-tailed paired t-test in EVC. Reproduced when p < 0.05 with forward higher.')
C('fig4b-forward-opa-evc-no-difference','The preference for forward motion does not differ significantly between OPA and EVC.',V+'2; Figure 4B','with no difference in response between OPA and EVC (region by ego-motion interaction; F (1,14) = 0.42, p = 0.53)',[f('','1,14',0.42,0.53)],FB+' 2 x 2 ANOVA (F) over OPA and EVC. '+ABS('the region x ego-motion interaction has p of 0.05 or more'))
C('fig4c-turns-evc-absent','EVC shows no significantly greater response to contralateral than to ipsilateral turns.',V+'2; Figure 4C','we found no significant difference in the response to contra- than to ipsilaterally presented turns in EVC (t (15) = 0.55, p = 0.70)',[t('',0.55,'0.70',df=15)],TU+' One-tailed paired t-test in EVC, contralateral > ipsilateral (stats_egomotion.R). The printed p = 0.70 and the negative bar in Figure 4C mean that t is -0.55. '+ABS('p is 0.05 or more'))
C('fig4c-turns-opa-evc','The preference for contralateral over ipsilateral turns is stronger in OPA than in EVC.',V+'2; Figure 4C','revealed a significant region x turn interaction (F (1,14) = 10.95, p = 0.005)',[f('','1,14',10.95,0.005)],TU+' 2 x 2 ANOVA (F) over OPA and EVC. Reproduced when the interaction has p < 0.05 and the contralateral preference is larger in OPA.')
# --- integration
I='Results, Integration of navigational affordances and ego-motion, paragraph '
CM='Shared method A to C, E and F. The four turn conditions, labelled consistent (left door with left turn, right door with right turn) or inconsistent (left door with right turn, right door with left turn). Within is the mean distance over consistent-consistent and inconsistent-inconsistent pairs, between is the mean over consistent-inconsistent pairs. The paper does not show the cells. Readings of within are (a) all such pairs, including a condition with itself, as in Figure 3A and the preregistration; (b) only pairs of different conditions.'
C('fig6b-conflict-opa-ppa','Activity patterns in OPA and in PPA distinguish turns toward an open doorway (consistent) from turns away from it (inconsistent).',I+'2; Figure 6B',
 'Paired samples t-tests revealed a significant effect in OPA (t (14) = 2.20, p = 0.02) and PPA (t (14) = 2.56, p = 0.01)',[t('OPA','2.20',0.02),t('PPA',2.56,0.01)],CM+' One-tailed paired t-test per region, within < between (stats_expectation.R). Reproduced when p < 0.05 in both; partially reproduced when it holds in one.')
C('fig6b-conflict-mpa-evc-absent','Patterns in MPA and in EVC do not significantly distinguish consistent from inconsistent turns.',I+'2; Figure 6B',
 'but not in MPA (t (14) = 0.65, p = 0.26) ... no significant effect was found in EVC (paired samples t-test, t (15) = 0.56, p = 0.29)',[t('MPA',0.65,0.26),t('EVC',0.56,0.29,df=15)],CM+' One-tailed paired t-test per region, within < between. '+ABS('p is 0.05 or more in both regions')+' It is partially reproduced when that holds in one region only.')
C('fig6b-conflict-regions-no-difference','Decoding of consistent against inconsistent turns does not differ significantly between the three scene regions, or between OPA and EVC.',I+'2',
 'did not find a significant region x decoding interaction (F (1.26,16.4) = 1.96, p = 0.18) ... direct comparison between EVC and OPA did not reveal a significant region x decoding interaction (F (1,14) = 0.44, p = 0.52)',
 [f('OPA, PPA and MPA','1.26,16.4',1.96,0.18),f('OPA against EVC','1,14',0.44,0.52)],CM+' 3 x 2 ANOVA over the scene regions and 2 x 2 ANOVA over OPA and EVC (F). '+ABS('the region x decoding interaction has p of 0.05 or more in both')+' It is partially reproduced when that holds in one only.')
CU='Shared method A to D and F. The four turn conditions. For each hemisphere, responses to turns toward its contralateral side and toward its ipsilateral side, each split into consistent (turn toward the door) and inconsistent (turn toward the painting), averaged over hemispheres.'
I3=I+'3; Figure 6C'
C('fig6c-contralateral-opa','For turns toward the contralateral visual field, OPA responds more to consistent turns (toward a doorway) than to inconsistent turns (toward a painting).',I3,
 'we found greater OPA responses to consistent than to inconsistent turns toward the contralateral visual field (paired samples t-test, t (14) = 4.48, p < 0.001)',[t('',4.48,0.001,'<')],CU+' One-tailed paired t-test in OPA on contralateral turns, consistent > inconsistent (stats_expectation.R). '+PRES)
C('fig6c-ipsilateral-opa-absent','For turns toward the ipsilateral visual field, OPA responds no differently to consistent and inconsistent turns.',I3,
 'no difference in response was found for consistent vs. inconsistent ipsilateral turns (paired samples t-test, t (14) = 0.05, p = 0.52)',[t('',0.05,0.52)],CU+' One-tailed paired t-test in OPA on ipsilateral turns, consistent > inconsistent (stats_expectation.R; the printed p fits that tail). The two-tailed test is shown as a variant. '+ABS('p is 0.05 or more'))
C('fig6c-contralateral-ppa-mpa','PPA and MPA also respond more to consistent than to inconsistent contralateral turns.',I3,
 'The preference for consistent contralateral turns, but not ipsilateral turns, was also observed in PPA and MPA (paired samples t-tests; contralateral: both t\u2019s (15) > 3.68, both p\u2019s < 0.002',[s('each of PPA and MPA',T,'t(15) > 3.68',0.002,'<',n16)],CU+' One-tailed paired t-test per region on contralateral turns, consistent > inconsistent. Reproduced when p < 0.05 in both; partially reproduced when it holds in one.')
C('fig6c-ipsilateral-ppa-mpa-absent','PPA and MPA show no significant preference for consistent over inconsistent ipsilateral turns.',I3,
 'The preference for consistent contralateral turns, but not ipsilateral turns, was also observed in PPA and MPA ... ipsilateral: both t\u2019s (15) = 1.06, p = 0.15',[s('each of PPA and MPA',T,'t(15) = 1.06',0.15,None,n16)],CU+' One-tailed paired t-test per region on ipsilateral turns, consistent > inconsistent. '+ABS('p is 0.05 or more in both regions')+' It is partially reproduced when that holds in one region only.')
C('fig6c-field-by-region-absent','The difference between consistent and inconsistent turns shows no significant interaction between visual field and scene region.',I3,
 'This analysis failed to reveal a significant interaction between visual field and region (F (2,28) = 2.70, p = 0.09)',[f('','2,28','2.70',0.09)],CU+' The consistent minus inconsistent difference per visual field, in a 2 (visual field) x 3 (OPA, PPA, MPA) repeated measures ANOVA (F). '+ABS('the interaction has p of 0.05 or more'))
C('fig6c-contralateral-evc-reversed','EVC shows the opposite pattern, with a greater response to inconsistent than to consistent turns in the contralateral visual field.',I3,
 'EVC responded more to inconsistent than to consistent turns in the contralateral visual field (paired samples t-test, t (15) = 2.27, p = 0.04)',[t('',2.27,0.04,df=15,test='paired samples t-test')],CU+' Paired t-test in EVC on contralateral turns, two-tailed, as the printed t and p imply. stats_expectation.R tests the opposite direction only (consistent > inconsistent, one-tailed), shown as a variant. Reproduced when p < 0.05 with inconsistent higher.')
C('fig6c-ipsilateral-evc-absent','EVC shows no significant difference between inconsistent and consistent turns in the ipsilateral visual field.',I3,
 'no significant difference in response to inconsistent than to consistent turns in the ipsilateral visual field (paired samples t-test, t (15) = 1.88, p = 0.08)',[t('',1.88,0.08,df=15,test='paired samples t-test')],CU+' Paired t-test in EVC on ipsilateral turns, two-tailed, as the printed t and p imply; the one-tailed test of stats_expectation.R is a variant. '+ABS('p is 0.05 or more'))
# --- supplement
SA='Supplement, Additional preregistered analyses of navigational affordance representation, paragraph '
SE='Supplement, Additional preregistered analyses of ego-motion representation, paragraph '
C('figs2a-two-doors-absent','With forward motion only, responses to scenes with two doors and with one door do not differ significantly in OPA, PPA, MPA or EVC.',SA+'1; Supplemental Figure 2A',
 'we found no evidence of differential responses to 2-door versus 1-door scenes ... in OPA (t(14) = 1.45, p = 0.17), nor in PPA (t(14) = 1.86, p = 0.08), MPA (t(14) = 0.30, p = 0.77), or EVC (t(15) = 1.40, p = 0.18)',
 [t('OPA',1.45,0.17,test=T2),t('PPA',1.86,0.08,test=T2),t('MPA','0.30',0.77,test=T2),t('EVC','1.40',0.18,df=15,test=T2)],
 'Shared method A to D and F. Response to the forward condition with two doors against the mean of the forward conditions with a left and a right door (painting opposite). Two-tailed paired t-test per region. The supplement uses forward conditions only; data_dictionary.xlsx says the deposited columns use forward and backward conditions, which is shown as a variant. '+ABS('p is 0.05 or more in all four regions')+' It is partially reproduced when that holds in OPA and not in all.')
C('figs2b-affordance-forward-only-absent','With forward motion only, navigational affordance decoding is not significant in OPA, PPA, MPA or EVC.',SA+'1; Supplemental Figure 2B',
 'we failed to find significant results in OPA (t(14) = 1.51, p = 0.08), PPA (t(14) = 1.55, p = 0.07), MPA (t(14) = 0.80, p = 0.22) and EVC (t(15) = 1.20, p = 0.12)',
 [t('OPA',1.51,0.08),t('PPA',1.55,0.07),t('MPA','0.80',0.22),t('EVC','1.20',0.12,df=15)],
 'Shared method A to C, E and F. The three forward conditions (two doors, left door, right door). Within is each condition with itself across halves, between is each with the others. The supplement text says correlations, but its figure and the code use Euclidean distance. One-tailed paired t-test per region, within < between. '+ABS('p is 0.05 or more in all four regions')+' It is partially reproduced when that holds in OPA and not in all.')
C('figs3b-inverted-door-direction','When the control side is an inverted doorway, patterns distinguish left from right open doors in PPA and EVC but not significantly in OPA or MPA, and the effect is weaker in OPA than in EVC.',SA+'2; Supplemental Figure 3B, left',
 'We failed to find a significant effect in OPA (t(14) = 1.36, p = 0.10) and MPA (t(14) = 0.66, p = 0.26), but did find significant effects in PPA (t(14) = 1.93, p = 0.04) and EVC (t(15) = 2.83, p = 0.006). The effect in OPA was significantly weaker than that in EVC',
 [t('OPA',1.36,'0.10'),t('MPA',0.66,0.26),t('PPA',1.93,0.04),t('EVC',2.83,0.006,df=15),f('OPA against EVC','1,14',5.23,0.04)],
 'Shared method A to C, E and F. The two forward conditions with an open door on one side and an inverted door on the other, in the main room layout. Within is each condition with itself across halves, between is one with the other. One-tailed paired t-test per region, within < between, and a 2 x 2 ANOVA (F) over OPA and EVC. Reproduced when PPA and EVC have p < 0.05, OPA and MPA do not, and the interaction has p < 0.05 with the larger effect in EVC; partially reproduced when OPA has p of 0.05 or more and at least one of the PPA, EVC and interaction effects holds.')
C('figs3b-generalize-distractor','Affordance coding that generalizes from scenes with paintings to scenes with inverted doors is not significant in OPA, MPA or EVC and is significant in PPA.',SA+'2; Supplemental Figure 3B, middle',
 'This analysis failed to reveal a significant effect in OPA (t(14) = 0.08, p = 0.53), MPA (t(14) = 0.40, p = 0.65), and EVC (t(15) = 0.75, p = 0.77), although a significant effect was observed in PPA (t(14) = 1.96, p = 0.03)',
 [t('OPA',0.08,0.53),t('MPA','0.40',0.65),t('EVC',0.75,0.77,df=15),t('PPA',1.96,0.03)],
 'Shared method A to C, E and F. Distances between forward conditions with a painting and forward conditions with an inverted door, main room layout. Within is pairs with the open door on the same side, between is pairs with it on opposite sides. One-tailed paired t-test per region, within < between. Reproduced when PPA has p < 0.05 and OPA, MPA and EVC do not; partially reproduced when OPA does not and one of the other three differs from the paper.')
C('figs3b-other-layout','In a second room layout with an open and an inverted doorway, patterns distinguish the side of the open door in PPA but not significantly in OPA, MPA or EVC.',SA+'2; Supplemental Figure 3B, right',
 'We did observe a significant effect in PPA (t(14) = 2.01, p = 0.03), but not in MPA (t(14) = 1.36, p = 0.10) nor EVC (t(14) = 1.17, p = 0.13)',
 [t('OPA',0.18,0.43),t('PPA',2.01,0.03),t('MPA',1.36,'0.10'),t('EVC',1.17,0.13)],
 'Shared method A to C, E and F. The two forward conditions in the other room layout (open door on one side, inverted door on the other). Within is each condition with itself across halves, between is one with the other. One-tailed paired t-test per region, within < between. Reproduced when PPA has p < 0.05 and OPA, MPA and EVC do not; partially reproduced when OPA does not and one of the other three differs from the paper. EVC is printed with 14 degrees of freedom here and 15 elsewhere.')
C('figs4-forward-backward-patterns','Patterns distinguish forward from backward motion in OPA and EVC but not significantly in PPA or MPA.',SE+'1; Supplemental Figure 4, left',
 'revealed a significant difference in OPA (t(14) = 1.99, p = 0.03) and EVC (t(14) = 2.40, p = 0.01), but not PPA or MPA (both t\u2019s < 1.63, both p\u2019s > 0.06)',
 [t('OPA',1.99,0.03),t('EVC','2.40',0.01),s('each of PPA and MPA',T,'t < 1.63',0.06,'>')],
 'Shared method A to C, E and F. The three forward and three backward conditions. Within is pairs with the same direction, whatever the doors, between is forward against backward pairs. One-tailed paired t-test per region, within < between. Reproduced when OPA and EVC have p < 0.05 and PPA and MPA do not; partially reproduced when OPA holds and another region differs from the paper.')
C('figs4-left-right-patterns','Patterns distinguish left from right turns in PPA and MPA but not significantly in OPA or EVC.',SE+'2; Supplemental Figure 4, middle',
 'failed to find a significant difference in OPA (t(14) = 1.61, p = 0.07) and ... EVC (t(15) = 1.74, p = 0.051), but did find significant differences in PPA (t(14) = 2.56, p = 0.01) and MPA (t(14) = 2.42, = 0.01)',
 [t('OPA',1.61,0.07),t('EVC',1.74,0.051,df=15),t('PPA',2.56,0.01),t('MPA',2.42,0.01)],
 'Shared method A to C, E and F. The four turn conditions. Within is pairs with the same turn direction, between is left against right turns. The supplement numbers these conditions 2, 3, 5 and 6, which are not turns in any numbering; the column names and the preregistration show that the turn conditions are meant. One-tailed paired t-test per region, within < between. Reproduced when PPA and MPA have p < 0.05 and OPA and EVC do not; partially reproduced when three of the four regions agree with the paper.')
C('figs4-affordance-forward-vs-backward-absent','Affordance decoding is not significantly stronger during forward than during backward motion in any of the four regions.',SE+'3; Supplemental Figure 4, right',
 'We failed to find evidence of this effect in all four regions (all t\u2019s < 1.31, all p\u2019s > 0.10)',
 [s('each of OPA, PPA, MPA and EVC',T,'t < 1.31',0.10,'>')],
 'Shared method A to C, E and F. Affordance decoding (between minus within over two doors, left door and right door) computed from the forward conditions alone and from the backward conditions alone. One-tailed paired t-test per region, forward > backward. '+ABS('p is 0.05 or more in all four regions')+' It is partially reproduced when that holds in OPA and not in all.')
SI='Supplement, Additional preregistered analyses of the integration of navigational affordances and ego-motion, paragraph 1'
CC='Shared method A to D and F. Mean response, over both hemispheres, to the two consistent turns (left door with left turn, right door with right turn) and to the two inconsistent turns.'
C('supp-consistent-overall-regions','Without regard to visual field, consistent turns evoke a greater response than inconsistent turns in PPA and a weaker one in EVC, with no significant difference in OPA or MPA.',SI,
 'We found no evidence for greater response to consistent than inconsistent turns in OPA (t(14) = 2.07, p = 0.06), nor MPA (t(14) = 1.91, p = 0.08), but did find a significantly greater response to consistent than inconsistent turns in PPA (t(14) = 4.24, p < 0.001), and a significantly weaker response to consistent than inconsistent turns in EVC (t(15) = 2.36, p = 0.03)',
 [t('OPA',2.07,0.06,test=T2),t('MPA',1.91,0.08,test=T2),t('PPA',4.24,0.001,'<',test=T2),t('EVC',2.36,0.03,df=15,test=T2)],
 CC+' Two-tailed paired t-test per region. Reproduced when PPA has p < 0.05 with consistent higher, EVC has p < 0.05 with inconsistent higher, and OPA and MPA have p of 0.05 or more; partially reproduced when three of the four agree with the paper.')
C('supp-consistent-overall-opa-evc','The difference in response between consistent and inconsistent turns differs between OPA and EVC.',SI,
 'did reveal a significant region x condition interaction (F(1, 14) = 19.19, p < 0.001)',[f('','1,14',19.19,0.001,'<')],CC+' 2 x 2 ANOVA (F) over OPA and EVC. Reproduced when the interaction has p < 0.05 and consistent minus inconsistent is higher in OPA.')
for c in L:
    for x in c['statistics']: x['p']=float(x['p'])
body=yaml.dump(dict(schema_version=2,paper='doi:10.1162/imag_a_00424',claims=L),sort_keys=False,allow_unicode=True,width=96)
open('claims/kamps-2025.yaml','w').write(HEAD+body)
for c in L:
    for k in('statement','source','criterion'):
        if ': ' in c[k]: print('COLON',c['id'],k)
txt=HEAD+body
print(len(L),'dash' if '\u2014' in txt else '', [l for l in txt.split('\n') if 'rather' in l.lower()])
E
python $TMPDIR/s/gen.py; M=paper/10.1162-imag_a_00424.txt
python tools/claims_check.py claims/kamps-2025.yaml $M; echo ---; python tools/claims_check.py claims/kamps-2025.yaml $M $TMPDIR/supp.txt; head -c 300 <(sed -n '/^schema_version/,$p' claims/kamps-2025.yaml); git status --short; awk 'length>105' claims/kamps-2025.yaml | head; ls tests 2>/dev/null | head; grep -c "about: ''" claims/kamps-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import os,re
p=os.environ['TMPDIR']+'/s/gen.py'; t=open(p).read()
t=t.replace("for c in L:\n    for x in c['statistics']","""for c in L:
    k=c['criterion']; m=re.search(r' It is (partially reproduced when .*?)\\.(?= |$)',k)
    if m and '; not reproduced otherwise.' in k:
        k=k.replace(m.group(0),'').replace('; not reproduced otherwise.','; '+m.group(1)+'; not reproduced otherwise.')
    c['criterion']=k
for c in L:
    for x in c['statistics']""",1).replace("import yaml\n","import yaml,re\n",1)
t=t.replace("As for the overall test, but only pairs in which one condition moves forward and the other backward (Figure 3A, second matrix).","Conditions with forward or backward motion (two doors, left door, right door), using only pairs in which one condition moves forward and the other backward. Within is the mean distance over such pairs with the same door layout, between is the mean over such pairs with different layouts (Figure 3A, second matrix).")
t=t.replace("As for the overall ego-motion test, but only pairs of conditions with different door layouts, in both within and between (Figure 3A, fourth matrix; data_dictionary.xlsx).","The ten main conditions, grouped as forward, backward, left turn and right turn, using only pairs with different door layouts. Within is the mean distance over such pairs with the same ego-motion; between is the mean over such pairs that are forward against backward or left against right turn (Figure 3A, fourth matrix; data_dictionary.xlsx).")
t=t.replace("'We did observe a significant effect in PPA (t(14) = 2.01","'Again, we failed to find a significant effect in OPA ... (t(14) = 0.18, p = 0.43). We did observe a significant effect in PPA (t(14) = 2.01")
open(p,'w').write(t)
E
python $TMPDIR/s/gen.py; python tools/claims_check.py claims/kamps-2025.yaml paper/10.1162-imag_a_00424.txt $TMPDIR/supp.txt
python tools/claims_check.py claims/kamps-2025.yaml paper/10.1162-imag_a_00424.txt | tail -1
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/kamps-2025.yaml'))['claims']
print(len(d),sum('statistics'in c for c in d),sum('criterion'in c for c in d),len({c['id']for c in d}))
for c in d:
    if c['id'] in('fig3b-affordance-evc-absent','fig4a-doors-ppa-mpa-absent','figs3b-other-layout','fig6b-conflict-mpa-evc-absent'): print(c['id'],c['criterion'],'\n')
E
ls -la scripts; git status --short claims papers docs tools
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/kamps-2025.yaml` is written: 53 claims, and nothing the claims needed was missing enough to stop the run.

## Text and code read
- **Article:** the full text with Methods, as served by PubMed Central (PMC12319941). No article PDF was supplied, so I viewed Figures 2 to 6 on PubMed Central.
- **Supplement:** the 6-page PDF.
- **Code:** OSF 6yehp/6mbrc, which has three R statistics scripts, the stimulus script, the data dictionary and the amended preregistration. No preprocessing, GLM, ROI or distance code is there.
- **Not opened:** the per-participant result tables on OSF and anything in the dataset beyond its title and description.

## Claims
- All 53 claims have a quote, statistics (102 p-values) and a criterion. 43 come from the main text and 10 from the supplement.
- `expected` is left out because the paper prints only test results, not effect sizes or means.
- **Quote check:** there are 0 problems when the article text and text extracted from the supplement PDF are checked together. Against the article text alone, the checker reports 14 problems, all from supplement claims, because the supplement exists only as a PDF.

## Details left open, with the readings named
| Detail | Readings |
|---|---|
| Hand-drawn ROI clusters | nearest cluster above threshold; or voxels above threshold in an enlarged parcel |
| Ranking of the top 50 voxels | t or z statistic; or beta |
| Smoothing | 6 mm on preprocessed BOLD; or the ICA-AROMA output |
| Motion regressors | six parameters; or framewise displacement |
| Event duration | 2.5 s; or 3 s |
| One-back repeats | modelled with their condition; or separately |
| EVC search area | V1; or V1 to V3 |
| Room texture responses | trials of the 10 main conditions; or all 14 |
| Within-pairs for consistent vs inconsistent turns | with or without a condition paired with itself |

Two more points had a single defensible reading. The "120 Hz" high-pass filter is read as 120 s. Where the degrees of freedom disagree on PPA and MPA participants, the Methods are followed.

## For the author and second reader
- **Condition numbers conflict.** Figure 2, the preregistration and the stimulus script number the conditions differently from the Methods and Results. The criteria name conditions by content, and the opening comment has the mapping. Check which numbering the event codes use.
- **Wrong accession in the paper.** It prints ds005374, an unrelated aging study. ds005783 carries this paper's title and authors, but its description says 17 participants and the paper says 16.
- **Likely misprints**, noted in the criteria:
  - p = 6.13 for PPA against MPA.
  - p < 0.001 for F(2,26) = 6.67, which gives about 0.005.
  - A missing minus sign on the EVC turn t-value.

## Missing from the paper
The ROI masks, and the GLM and ROI code. Results that depend on ROI definition will rest on an assumption.

## End of run

41 turns, 8 minutes, $2.45 at API prices, result: success.
