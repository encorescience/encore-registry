# stevenson-2020 · author · run 51899918916

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives; cat docs/protocol.md
```

```
<persisted-output>
Output too large (79.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45af8e67-23a5-466e-930b-66290f99e86d/tool-results/biy7l5tkb.txt

Preview (first 2KB):
Sat Dec 26 05:10:51 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/stevenson-2020.yaml; cat docs/archives/figshare.md; ls -R paper entries/fouke-2025
```

```
<persisted-output>
Output too large (57.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45af8e67-23a5-466e-930b-66290f99e86d/tool-results/b4rchhq0v.txt

Preview (first 2KB):
# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
# the figures were not seen; no claim rests on a value read from a figure. The paper has two
# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
#
# What the reader knew of the data: the text file ends with a note on the Excel file giving its
# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
# reading. No values were seen, and no criterion below is drawn from that note.
#
# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/protocol.md docs/design.md README.md claims/stevenson-2020.yaml; head -c 26000 docs/protocol.md
```

**Agent calls Bash**

```bash
tail -c +26001 docs/protocol.md | head -c 27000
```

**Agent calls Bash**

```bash
tail -c +53001 docs/protocol.md
```

```
)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
[... 383 more lines not kept]
```

```
819   8295  50016 docs/protocol.md
   286   2163  14077 docs/design.md
   158   1429  10245 README.md
   801   8598  55595 claims/stevenson-2020.yaml
  2064  20485 129933 total
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 402 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
head -c 28000 claims/stevenson-2020.yaml
```

**Agent calls Bash**

```bash
tail -c +28001 claims/stevenson-2020.yaml; cat docs/archives/figshare.md; ls -R paper entries/fouke-2025
```

```
# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
# the figures were not seen; no claim rests on a value read from a figure. The paper has two
# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
#
# What the reader knew of the data: the text file ends with a note on the Excel file giving its
# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
# reading. No values were seen, and no criterion below is drawn from that note.
#
# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
# one-week Western-style (WS) diet or to their habitual diet (control). 110 completed Day 1, 105
# Day 8 and 102 Day 29. Table 1 and the degrees of freedom give 105 analysed, 54 WS-diet (33 female,
# 21 male) and 51 control (30 female, 21 male). Measured: age, body mass index, waist, DASS total,
# WS-diet score, IPAQ activity, TFEQ restraint, disinhibition and hunger, sleep quality, matrix
[... 386 more lines not kept]
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/45af8e67-23a5-466e-930b-66290f99e86d/tool-results/bq1e633pa.txt

Preview (first 2KB):
istics:
  - about: Rating type by Day by Group interaction, want more against liking and wanting against want
      more
    test: three-way mixed-design ANOVA
    p: 0.13
    p_relation: ">"
  criterion: A claim of absence, judged on the ANOVA of wl-rating-type-main-effect with Rating type
    limited to each of the two pairs, at alpha 0.05. Reproduced when both interactions have
    p > 0.05; not reproduced when either has p < 0.05. Whether both exceed 0.13 is reported.
- id: fig1f-ws-group-day1-vs-day8
  statement: Within the WS-diet group, the difference between the changes in wanting and liking across
    breakfast was significantly smaller on Day 8 than on Day 1.
  source: Results, Appetitive control, paragraph 2; Figure 1f
  quote: This effect was significant, F 1,53 = 6.59, MSE = 183.18, p = 0.013, d = 0.71, indicating that
    the difference between wanting and liking ratings were significantly reduced across breakfast on
    Day 8 relative to Day 1, in the WS-diet group
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29500 claims/stevenson-2020.yaml | head -c 14500
```

```
text describes as whether the
    pre- to post-breakfast change in wanting and liking differed between days, and whose degrees of
    freedom are 1 and 53. Reproduced when p < 0.05 with a smaller wanting minus liking difference in
    change on Day 8, and F is within tolerance; partially reproduced when only F is out of
    tolerance.
- id: fig1e-controls-unchanged
  statement: In controls, the difference between the changes in wanting and liking across breakfast did
    not change between Day 1 and Day 8.
  source: Figure 1 legend, panel e; Results, Relationship between HDLM and appetitive control measure,
    paragraph 1 (confidence interval)
  quote: the difference between changes in wanting and liking across breakfast are significantly smaller
    in the WS-diet group following the intervention (Day 8), while remaining unchanged in controls
  statistics:
  - about: control group, Day 8 minus Day 1 appetitive control score
    ci: {level: 0.95, low: -11.4, high: 4.4}
  criterion: A claim of absence. The paper prints no test for controls alone, so the test it used within
    the WS-diet group (fig1f-ws-group-day1-vs-day8) is applied to the control group at alpha 0.05;
    this is equivalent to asking whether the 95% t interval of the control group's score, which the
    paper prints as -11.4 to 4.4, includes zero. Reproduced when p > 0.05; not reproduced when
    p < 0.05.
[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +44001 claims/stevenson-2020.yaml
```

```
nit: words}
  - {quantity: "Day 1 trial 3, control group", value: 10.2, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 delayed trial, WS-diet group", value: 9.6, tolerance: 0.6, unit: words}
  - {quantity: "Day 1 delayed trial, control group", value: 9.6, tolerance: 0.5, unit: words}
  - {quantity: "Day 1 delayed retention, WS-diet group", value: 93.1, tolerance: 2.6, unit: "%"}
  - {quantity: "Day 1 delayed retention, control group", value: 93.8, tolerance: 2.7, unit: "%"}
  - {quantity: "Day 8 trial 1, WS-diet group", value: 6.3, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 trial 1, control group", value: 6.5, tolerance: 0.4, unit: words}
  - {quantity: "Day 8 trial 2, WS-diet group", value: 8.9, tolerance: 0.6, unit: words}
  - {quantity: "Day 8 trial 2, control group", value: 9.5, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 trial 3, WS-diet group", value: 9.9, tolerance: 0.6, unit: words}
  - {quantity: "Day 8 trial 3, control group", value: 10.3, tolerance: 0.5, unit: words}
  - {quantity: "Day 8 delayed trial, WS-diet group", value: 9.3, tolerance: 0.6, unit: words}
  - {quantity: "Day 8 delayed trial, control group", value: 10.0, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 1, WS-diet group", value: 6.7, tolerance: 0.6, unit: words}
  - {quantity: "Day 29 trial 1, control group", value: 6.7, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 2, WS-diet group", value: 9.4, tolerance: 0.6, unit: words}
  - {quantity: "Day 29 trial 2, control group", value: 9.2, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 3, WS-diet group", value: 10.5, tolerance: 0.5, unit: words}
  - {quantity: "Day 29 trial 3, control group", value: 10.1, tolerance: 0.6, unit: words}
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/figshare.md; ls -R paper entries/fouke-2025; wc paper/*; cat papers/datasets/stevenson-2020.yaml; ls papers/author-notes questions | head -20; ls questions | grep stev; ls questions | grep fouke
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -c 10300; echo; echo =======; head -c 14100 docs/design.md
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 426 more lines not kept]
```

**Agent**

Now the paper and the entry formats.

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml README.md requirements.in; head -c 6000 omr.py; cat ../../questions/README.md
```

```
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 28000
```

```
cat: attempts/fouke-2025-01.yaml: No such file or directory
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:12]+n['cells'][-3:]:
    print('-----',c['cell_type'],c.get('metadata'),c.get('id')); print(''.join(c['source'])[:2500])
E
python3 tools/entry.py --help; ls schemas
```

```
Exit code 2
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'entries/fouke-2025/reproduce_fouke_2025.ipynb'
python3: can't open file 'entries/fouke-2025/tools/entry.py': [Errno 2] No such file or directory
ls: cannot access 'schemas': No such file or directory
```

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/11841708/versions; echo; curl -s https://api.figshare.com/v2/articles/11841708/versions/1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  head -c 24000 attempts/fouke-2025-01.yaml
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:9]+n['cells'][-3:]:
    print('-----',c['cell_type'],c.get('metadata'),c.get('id')); print(''.join(c['source'])[:2000])
E
python3 tools/entry.py --help; ls schemas; date -u
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown {} 55a2264c
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/x; cat > $TMPDIR/x/look.py <<'E'
import fsspec,io,hashlib,openpyxl,pandas as pd
with fsspec.open("https://ndownloader.figshare.com/files/21697299",block_size=2**20) as f: b=f.read()
print(len(b),hashlib.md5(b).hexdigest())
wb=openpyxl.load_workbook(io.BytesIO(b))
for ws in wb:
    print(ws.title,ws.dimensions,ws.sheet_state)
    for r in ws.iter_rows():
        for c in r:
            if c.comment: print(c.coordinate,c.comment.text)
wbf=wb.worksheets[0]
fm=[c.coordinate for r in wbf.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('=')]
print('formulas',len(fm),fm[:10])
df=pd.read_excel(io.BytesIO(b))
print(df.shape)
for i,c in enumerate(df.columns):
    s=df[c]; n=pd.to_numeric(s,errors='coerce')
    print(i,repr(c),s.dtype,'n',s.notna().sum(),'min',n.min(),'max',n.max(),'mean',round(n.mean(),3), 'nonnum',s[n.isna()&s.notna()].unique()[:5], s.head(3).tolist())
E
uv run --no-project --with pandas --with openpyxl --with fsspec --with aiohttp --with scipy --with statsmodels python -I $TMPDIR/x/look.py
```

```
Downloading pandas (11.4MiB)
Downloading numpy (15.0MiB)
Downloading scipy (33.7MiB)
Downloading aiohttp (1.8MiB)
Downloading statsmodels (11.5MiB)
 Downloaded aiohttp
 Downloaded statsmodels
 Downloaded numpy
 Downloaded pandas
 Downloaded scipy
Installed 25 packages in 62ms
52994 4c287d1e431a070c4215573236d89652
Sheet1 A1:CL106 visible
formulas 0 []
(105, 90)
0 'Subject_Number' int64 n 105 min 1 max 110 mean 55.952 nonnum [] [1, 2, 3]
1 'Group' str n 105 min nan max nan mean nan nonnum <StringArray>
['Control', 'Treatment']
Length: 2, dtype: str ['Control', 'Treatment', 'Treatment']
2 'Age' int64 n 105 min 18 max 34 mean 22.295 nonnum [] [23, 20, 22]
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/stevenson-2020; cat > entries/stevenson-2020/wsdiet.py <<'E'
"""Loading and tests for the Western-style diet data of Stevenson et al. (2020).

Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten & Davidson (2020), Royal Society Open
Science 7: 191338, doi:10.1098/rsos.191338. Data: Figshare item 11841708, version 1
(doi:10.6084/m9.figshare.11841708.v1), one workbook with one sheet, one row per participant.
The workbook is read from Figshare into memory; nothing is written to disk.

Where the parameters come from:

- Difference scores (pre minus post breakfast) of ratings averaged over the six foods: Method,
  Analysis, paragraph 1. The workbook holds these scores already computed (`prepos1_want` and so
  on); it does not hold the ratings before and after breakfast.
- The tests (independent t-tests, univariate ANCOVAs, mixed-design ANOVAs): Method, Analysis,
  paragraph 2. No sphericity correction: the claims file, from the printed degrees of freedom.
- Type III and type II sums of squares are the two readings of the claims file. With one between
  factor and complete within-participant data they differ only for effects without Group: type III
  weighs the two group means equally, type II weighs participants equally.
- Cohen's d = 2 * sqrt(df1 * F / df2): the claims file.
- Column meanings are read from the column names and checked against Tables 1 to 3 in the notebook,
  because the workbook has no description of its columns.
- The bootstrap (resampling participants, 5000 resamples, percentile and bias-corrected and
  accelerated intervals) uses standard choices, as the claims file says; the paper says only that
  bootstrapping was used.
"""

from __future__ import annotations

import hashlib
import io
import json
import urllib.request

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

ARCHIVE_ID = "figshare:11841708/1"
VERSION_API = "https://api.figshare.com/v2/articles/11841708/versions/1"
FILE_URL = "https://ndownloader.figshare.com/files/{}"

WS, CONTROL = "Treatment", "Control"      # the Group column; WS is the WS-diet group
N_BOOT = 5000                             # a standard choice (see above)

# Our name for each column used: (name in the sheet, occurrence of that name from the left).
# The sheet repeats names across its three session blocks, so the occurrence matters.
COLUMNS = {
    "id": ("Subject_Number", 1), "group": ("Group", 1), "age": ("Age", 1), "gender": ("Gender", 1),
    "weight": ("Weight", 1), "height": ("Height", 1), "waist": ("Waist", 1),
    "ipaq": ("IPAQmetmins", 1), "sleep": ("Sleep quality", 1), "wsdiet": ("Western-style diet", 1),
    "tfeq_res": ("TFEQ-RES", 1), "tfeq_dis": ("TFEQ-DIS", 1), "tfeq_hun": ("TFEQ-HUN", 1),
    "matrix": ("Matrix reasoning", 1), "dass": ("DASS total", 1),
    "dass_s": ("DASS-S", 1), "dass_d": ("DASS-D", 1), "dass_a": ("DASS-A", 1),
    "like_1": ("Like BREKKY 1", 1), "like_8": ("Like BREKKY 2", 1),
    "filling_1": ("Filling BREKKY 1", 1), "filling_8": ("Filling BREKKY 2", 1),
    "span_1": ("Digit_Span1", 1), "span_8": ("Digit Span2", 1), "span_29": ("Digit Span3", 1),
    "ret_1": ("%Del Ret 1", 1), "ret_8": ("%Del Ret 2", 1), "ret_29": ("%Del Ret 3", 1),
    "want_1": ("prepos1_want", 1), "liking_1": ("prepos1_like", 1), "more_1": ("prepos1_wantmore", 1),
    "want_8": ("prepos2_want", 1), "liking_8": ("prepos2_like", 1), "more_8": ("prepos2_wantmore", 1),
    "glucose_1": ("change_Bloodgluc1", 1), "glucose_8": ("change_Bloodgluc2", 1),
    "hunger_1": ("D1chhung", 1), "fullness_1": ("D1chfull", 1), "thirst_1": ("D1chthir", 1),
    "hunger_8": ("D8chhung", 1), "fullness_8": ("D8chfull", 1), "thirst_8": ("D1chthir", 2),
    "energy_1": ("Brek1_energy", 1), "energy_8": ("Brek8_energy", 1),
    "volume_1": ("Brek1_vol", 1), "volume_8": ("Brek8_vol", 1),
    "diary_energy": ("Diary_totenergy", 1), "diary_protein": ("Diary_%prot", 1),
    "diary_fat": ("Diary_%fat", 1), "diary_satfat": ("Diary_%satfat", 1),
    "diary_carb": ("Diary_%Carb", 1), "diary_sugar": ("Diary_%Sugar", 1),
    "ret_diff": ("Del_diff12", 1), "wl_diff": ("Want_Likediff12", 1),
}
# Mood and arousal: two ratings a day on Days 1 and 8 (1 before and 2 after breakfast, read from the
# order of the general ratings in the Method, Day 1), one on Day 29.
for _m in ("happy", "sad", "relaxed", "alert"):
    COLUMNS.update({f"{_m}_1_pre": (f"{_m}1", 1), f"{_m}_1_post": (f"{_m}2", 1),
                    f"{_m}_8_pre": (f"{_m}1", 2), f"{_m}_8_post": (f"{_m}2", 2),
                    f"{_m}_29": (f"{_m}1", 3)})


def read_workbook() -> tuple[openpyxl.Workbook, dict]:
    """The pinned workbook and its entry in Figshare's file list, checked against its MD5."""
    with urllib.request.urlopen(VERSION_API) as response:
        (entry,) = json.load(response)["files"]
    with fsspec.open(FILE_URL.format(entry["id"]), block_size=2**20) as f:
        content = f.read()
    if hashlib.md5(content).hexdigest() != entry["computed_md5"]:
        raise ValueError("the file does not match its MD5 in Figshare's list")
    return openpyxl.load_workbook(io.BytesIO(content), data_only=True), entry


def load(workbook: openpyxl.Workbook) -> pd.DataFrame:
    """One row per participant, with the names of COLUMNS. A lone "." is a missing value."""
    header, *rows = workbook.worksheets[0].iter_rows(values_only=True)
    seen, position = {}, {}
    for i, name in enumerate(header):
        if name is not None:
            seen[name] = seen.get(name, 0) + 1
            position[(name, seen[name])] = i
    df = pd.DataFrame({new: [row[position[key]] for row in rows] for new, key in COLUMNS.items()})
    numeric = df.columns.drop("group")
    df[numeric] = df[numeric].replace(".", np.nan).astype(float)
    return df


def group_means(df: pd.DataFrame, columns: list[str], sign: float = 1) -> pd.DataFrame:
    """Mean and 95% t interval of each column in each group."""
    rows = []
    for c in columns:
        for g, label in ((WS, "WS-diet"), (CONTROL, "control")):
            x = sign * df.loc[df.group == g, c].dropna()
            half = stats.t.ppf(0.975, len(x) - 1) * x.sem()
            rows.append({"variable": c, "group": label, "n": len(x), "mean": x.mean(),
                         "ci_low": x.mean() - half, "ci_high": x.mean() + half})
    return pd.DataFrame(rows)


def against_paper(means: pd.DataFrame, expected: list[tuple[float, float]]) -> pd.DataFrame:
    """Add the paper's value and tolerance (claims file), row by row, and whether the mean fits.

    A small allowance of 1e-9 keeps a value on the bound inside it despite floating point.
    """
    out = means.copy()
    out["paper"], out["tolerance"] = zip(*expected, strict=True)
    out["within"] = (out["mean"] - out["paper"]).abs() <= out["tolerance"] + 1e-9
    return out


def ttest(df: pd.DataFrame, column: str, equal_var: bool = True) -> dict:
    """Independent t-test, WS-diet against control."""
    a = df.loc[df.group == WS, column].dropna()
    b = df.loc[df.group == CONTROL, column].dropna()
    r = stats.ttest_ind(a, b, equal_var=equal_var)
    sp = np.sqrt(((len(a) - 1) * a.var() + (len(b) - 1) * b.var()) / (len(a) + len(b) - 2))
    return {"variable": column, "test": "pooled" if equal_var else "Welch", "t": r.statistic,
            "df": r.df, "p": r.pvalue, "d": (a.mean() - b.mean()) / sp}


def _contrasts(k: int) -> np.ndarray:
    """Orthonormal contrasts among k levels, one per column."""
    return np.linalg.svd(np.eye(k) - 1 / k)[0][:, : k - 1]


def mixed_anova(df: pd.DataFrame, cells: list[str], factors: dict[str, int], ss_type: int = 3,
                covariates: list[str] | None = None, between: bool = True) -> pd.DataFrame:
    """Mixed-design ANOVA with Group between and complete within-participant factors.

    `cells` lists the columns of the within-participant cells, the last factor of `factors` (name to
    number of levels) varying fastest. Each within effect is tested on its orthonormal contrasts,
    against the participants' variation in those contrasts within groups (the univariate test, with
    no sphericity correction). `covariates` are centred and enter as between-participant covariates.
    With between=False, Group is left out (a repeated-measures ANOVA of one group). Participants
    with a missing cell or covariate are dropped.
    """
    covariates = covariates or []
    data = df[["group", *cells, *covariates]].dropna()
    y = data[cells].to_numpy(float)
    n = len(y)
    z = data[covariates].to_numpy(float)
    z = z - z.mean(axis=0)
    ones = np.ones((n, 1))
    g = np.where(data.group == WS, 1.0, -1.0)[:, None]      # effect coding
    full = np.hstack([ones, g, z]) if between else np.hstack([ones, z])

    def rss(x, v):
        return ((v - x @ np.linalg.lstsq(x, v, rcond=None)[0]) ** 2).sum() if x.shape[1] else (v ** 2).sum()

    rows = []
    names = list(factors)
    for mask in range(2 ** len(names)):
        used = [f for i, f in enumerate(names) if mask >> i & 1]
        m = np.ones((1, 1))
        for f in names:
            k = factors[f]
            m = np.kron(m, _contrasts(k) if f in used else np.ones((k, 1)) / np.sqrt(k))
        v = y @ m
        q = m.shape[1]
        error, df_error = rss(full, v), q * (n - np.linalg.matrix_rank(full))
        tests = []
        if used:      # the within effect itself: is the mean contrast zero?
            if ss_type == 3 or not between:
                tests.append((" x ".join(used), rss(full[:, 1:], v) - error))
            else:
                tests.append((" x ".join(used), rss(z, v) - rss(np.hstack([ones, z]), v)))
        if between:
            tests.append((" x ".join([*used, "Group"]), rss(np.hstack([ones, z]), v) - error))
        for name, ss in tests:
            f_value = (ss / q) / (error / df_error)
            rows.append({"effect": name, "df1": q, "df2": df_error, "F": f_value,
                         "MSE": error / df_error, "p": stats.f.sf(f_value, q, df_error),
                         "d": 2 * np.sqrt(q * f_value / df_error), "n": n})
    return pd.DataFrame(rows)


def grand_mean_test(df: pd.DataFrame, columns: list[str], ss_type: int = 3) -> dict:
    """Is the grand mean of the change scores zero, in their ANOVA by Day and Group?

    This is the main effect of state (before, after) in the State by Day by Group ANOVA.
    """
    data = df[["group", *columns]].dropna()
    m = data[columns].mean(axis=1)
    by = m.groupby(data.group)
    n, mean = by.size(), by.mean()
    mse = ((m - by.transform("mean")) ** 2).sum() / (len(m) - 2)
    if ss_type == 3:
        estimate, var = mean.mean(), mse * (1 / n).sum() / 4
    else:
        estimate, var = m.mean(), mse / len(m)
    f_value = estimate ** 2 / var
    return {"mean change": estimate, "F": f_value, "df2": len(m) - 2,
            "p": stats.f.sf(f_value, 1, len(m) - 2), "n": len(m)}


def ancova(df: pd.DataFrame, outcome: str, covariate: str) -> dict:
    """Univariate ANCOVA: outcome on Group with one covariate. Raw and adjusted group means."""
    data = df[["group", outcome, covariate]].dropna()
    y, c = data[outcome].to_numpy(), data[covariate].to_numpy()
    g = (data.group == WS).to_numpy(float)
    x = np.column_stack([np.ones(len(y)), g, c])
    beta = np.linalg.lstsq(x, y, rcond=None)[0]
    dfe = len(y) - 3
    mse = ((y - x @ beta) ** 2).sum() / dfe
    f_value = beta[1] ** 2 / (mse * np.linalg.inv(x.T @ x)[1, 1])
    raw = {k: y[g == v].mean() for k, v in (("WS", 1), ("control", 0))}
    return {"F": f_value, "df2": dfe, "MSE": mse, "p": stats.f.sf(f_value, 1, dfe),
            "d": 2 * np.sqrt(f_value / dfe), "coef": beta[1],
            "raw_WS": raw["WS"], "raw_control": raw["control"],
            "adj_WS": beta[0] + beta[1] + beta[2] * c.mean(), "adj_control": beta[0] + beta[2] * c.mean(),
            "n": len(y)}


def bootstrap_group(df: pd.DataFrame, outcome: str, covariate: str, seed: int) -> dict:
    """95% bootstrap intervals of the ANCOVA's group coefficient, resampling participants."""
    data = df[["group", outcome, covariate]].dropna()
    xy = np.column_stack([data[outcome], data.group == WS, data[covariate]]).astype(float)

    def coef(rows):
        x = np.column_stack([np.ones(len(rows)), rows[:, 1:]])
        return np.linalg.lstsq(x, rows[:, 0], rcond=None)[0][1]

    rng = np.random.default_rng(seed)
    n = len(xy)
    boot = np.array([coef(xy[rng.integers(0, n, n)]) for _ in range(N_BOOT)])
    estimate = coef(xy)
    jack = np.array([coef(np.delete(xy, i, axis=0)) for i in range(n)])
    dev = jack.mean() - jack
    accel = (dev ** 3).sum() / (6 * (dev ** 2).sum() ** 1.5)
    z0 = stats.norm.ppf((boot < estimate).mean())
    za = z0 + stats.norm.ppf([0.025, 0.975])
    bca = np.quantile(boot, stats.norm.cdf(z0 + za / (1 - accel * za)))
    pct = np.quantile(boot, [0.025, 0.975])
    return {"seed": seed, "coef": estimate, "pct_low": pct[0], "pct_high": pct[1],
            "bca_low": bca[0], "bca_high": bca[1]}


def compare_correlations(r1: float, n1: int, r2: float, n2: int, numerator: float) -> tuple[float, float]:
    """Z and two-sided p for two independent correlations; variance numerator/(n - 3) each."""
    z = (np.arctanh(r1) - np.arctanh(r2)) / np.sqrt(numerator / (n1 - 3) + numerator / (n2 - 3))
    return z, 2 * stats.norm.sf(abs(z))
E
cat > $TMPDIR/x/ex.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import wsdiet as w, pandas as pd, numpy as np
from scipy import stats
pd.set_option('display.width',200); pd.set_option('display.max_rows',300); pd.set_option('display.max_columns',30)
wb,e=w.read_workbook(); d=w.load(wb); print(e['name'],d.shape)
print(pd.crosstab(d.group,d.gender)); d['bmi']=d.weight/(d.height/100)**2
print('dass sum mismatch',(d.dass!=d.dass_s+d.dass_d+d.dass_a).sum())
T1=['age','bmi','waist','dass','wsdiet','ipaq','tfeq_res','tfeq_dis','tfeq_hun','sleep','matrix']
print(w.group_means(d,T1).round(2).to_string()); print(pd.DataFrame([w.ttest(d,c) for c in T1]).round(3))
A=['energy','volume','glucose','hunger','fullness','thirst','like','filling','span','ret','want','liking','more']
print(w.group_means(d,[f'{a}_{k}' for k in (1,8) for a in A]+['span_29','ret_29']+[c for c in d if c.startswith('diary')]+['wl_diff','ret_diff']).round(2).to_string())
for a in A[:8]: print(a); print(w.mixed_anova(d,[a+'_1',a+'_8'],{'Day':2}).round(4)); print(w.grand_mean_test(d,[a+'_1',a+'_8']))
for m in ('happy','sad','relaxed','alert'):
    for k in (1,8): d[f'{m}_{k}']=d[f'{m}_{k}_post']-d[f'{m}_{k}_pre']
    print(m,'change\n',w.mixed_anova(d,[m+'_1',m+'_8'],{'Day':2}).round(4)); print(w.mixed_anova(d,[f'{m}_{k}_{s}' for k in (1,8) for s in ('pre','post')],{'Day':2,'State':2}).round(4)); print(w.ttest(d,m+'_29'))
for c in [c for c in d if c.startswith('diary')]: print(w.ttest(d,c),w.ttest(d,c,False)['p'])
def cells(s): return [f'{x}_{k}' for x in s for k in (1,8)]
for s in (['want','liking','more'],['want','liking'],['more','liking'],['want','more']):
  for t in (3,2): print(s,t);print(w.mixed_anova(d,cells(s),{'Rating':len(s),'Day':2},t).round(4))
for g in (w.WS,w.CONTROL):
    x=d[d.group==g]; print(g);print(w.mixed_anova(x,cells(['want','liking']),{'Rating':2,'Day':2},between=False).round(4)); print(w.mixed_anova(x,['want_8','liking_8'],{'R':2},between=False).round(4))
for k in (1,8): print(k,w.mixed_anova(d,[f'want_{k}',f'liking_{k}'],{'R':2}).round(4))
d['wlc']=(d.want_1-d.liking_1)-(d.want_8-d.liking_8); print('score diff',(d.wlc-d.wl_diff).abs().describe(), d.loc[(d.wlc-d.wl_diff).abs()>.03,['id','wlc','wl_diff']])
d['rd']=d.ret_8-d.ret_1; print('ret diff',d.loc[(d.rd-d.ret_diff).abs()>.03,['id','group','ret_1','ret_8','rd','ret_diff']]); print(d.loc[(d.rd+d.ret_diff).abs()>.03].shape)
for cv in (['energy_1'],['energy_8'],['em'],['energy_1','energy_8']):
    d['em']=(d.energy_1+d.energy_8)/2
    print(cv,[w.mixed_anova(d,cells(s),{'Rating':len(s),'Day':2},3,cv).query('effect=="Rating x Day x Group"').d.item() for s in (['want','liking','more'],['want','liking'])], w.mixed_anova(d,['want_8','liking_8'],{'R':2},3,cv).round(4).iloc[-1].to_dict())
for k in ('ret','span'):
  for q in (8,29): print(k,q,w.ancova(d,f'{k}_{q}',f'{k}_1'))
print(w.bootstrap_group(d,'ret_8','ret_1',1))
for nm,x in (('all',d),('ws',d[d.group==w.WS]),('c',d[d.group==w.CONTROL])): print(nm,stats.spearmanr(-x.rd,x.wlc),stats.spearmanr(x.ret_diff,x.wl_diff))
print(d.duplicated(subset=d.columns.drop('id')).sum()); print(d.isna().sum()[lambda s:s>0]); print(sorted(set(range(1,111))-set(d.id)))
E
uv run --no-project --with pandas --with openpyxl --with fsspec --with aiohttp --with scipy python -I $TMPDIR/x/ex.py entries/stevenson-2020
```

```
Installed 17 packages in 49ms
rsos191338_si_001.xlsx (105, 74)
gender     0.0  1.0
group              
Control     30   21
Treatment   33   21
dass sum mismatch 0
    variable    group   n     mean   ci_low   ci_high
0        age  WS-diet  54    22.02    20.89     23.15
1        age  control  51    22.59    21.44     23.73
2        bmi  WS-diet  54    22.04    21.36     22.72
3        bmi  control  51    21.70    21.06     22.35
4      waist  WS-diet  54    77.75    74.93     80.57
5      waist  control  51    77.35    75.39     79.32
6       dass  WS-diet  54    10.44     8.30     12.59
7       dass  control  51    10.45     8.38     12.53
8     wsdiet  WS-diet  54    50.65    48.10     53.19
9     wsdiet  control  51    52.88    50.13     55.63
10      ipaq  WS-diet  54  9121.50  5930.21  12312.79
11      ipaq  control  51  8166.16  3693.39  12638.92
[... 421 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x/ex2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import wsdiet as w, pandas as pd, numpy as np
pd.set_option('display.width',220); pd.set_option('display.max_columns',40)
wb,e=w.read_workbook(); d=w.load(wb); d['bmi']=d.weight/(d.height/100)**2
ws=d[d.group==w.WS]; co=d[d.group==w.CONTROL]
def loo(g,targets,k=1):
    import itertools
    for c in itertools.combinations(g.index,k):
        s=g.drop(index=list(c)); r=[round(s[a].mean()+1e-9,1) for a in targets]
        if all(abs(x-t)<.06 for x,t in zip(r,targets.values())): print('  drop',g.loc[list(c),'id'].tolist(),r, [round(1.96*s[a].sem(),2) for a in targets])
print('like/fill WS'); loo(ws,{'like_1':64.9,'filling_1':95.9,'like_8':67.1,'filling_8':101.1})
print('span8 WS');loo(ws,{'span_8':14.3})
print('ret29');loo(ws,{'ret_29':92.4})
x=ws.dropna(subset=['diary_energy']); dv={'diary_protein':23.3,'diary_fat':23.3,'diary_satfat':9.6,'diary_carb':53.4,'diary_sugar':25.0}
print('diary WS');loo(x,dv);loo(x,dv,2)
cv={'diary_protein':26.5,'diary_fat':19.5,'diary_satfat':6.8,'diary_carb':54.1,'diary_sugar':20.4}
print('diary C');loo(co,cv)
print('zeros span',d.loc[(d[['span_1','span_8','span_29']]<5).any(axis=1),['id','group','span_1','span_8','span_29','ret_1','ret_8']])
print(d.loc[(d.hunger_8<-20)|(d.fullness_8<-20)|(d.fullness_1<-20)|(d.hunger_1<-20),['id','group','hunger_1','fullness_1','thirst_1','hunger_8','fullness_8','thirst_8','filling_1','filling_8']])
print('bmi',d.bmi.min(),d.bmi.max(),(d.bmi>26).sum(),(d.bmi<17).sum(),'wsd>=61.5',(d.wsdiet>=61.5).sum(),'dass>=25',(d.dass>=25).sum(), d[d.wsdiet>=61.5].group.value_counts().to_dict())
print('energy max',d.groupby('group').energy_1.max(),d.groupby('group').energy_8.max(),(ws.energy_1>4023).sum(),(ws.energy_8>4023).sum(),(co.energy_1>2954).sum(),(co.energy_8>2954).sum())
print(d.ipaq.nlargest(4).tolist())
print('macro sum',(d.diary_protein+d.diary_fat+d.diary_carb).describe())
print(d.loc[((d.diary_protein+d.diary_fat+d.diary_carb)-100).abs()>.5,['id','group','diary_protein','diary_fat','diary_carb','diary_satfat','diary_sugar']])
print(d.loc[d.diary_energy.isna(),['id','group']], d.loc[d.ret_29.isna(),['id','group']])
num=d.columns.drop(['id','group'])
for c in ['want_1','want_8','energy_1','energy_8','diary_energy','ipaq','more_1','more_8']: 
    v=d[c].dropna(); print(c,'dups',v[v.duplicated(keep=False)&(v!=0)].shape)
print(d.loc[d.happy_29==d.happy_8_pre,'id'].tolist())
print(w.mixed_anova(d,['fullness_1','fullness_8'],{'Day':2},2)); 
print(w.group_means(d,['alert_1_pre','alert_1_post','alert_8_pre','alert_8_post']))
E
uv run --no-project --with pandas --with openpyxl --with fsspec --with aiohttp --with scipy python -I $TMPDIR/x/ex2.py entries/stevenson-2020
```

**Agent calls Bash**

```bash
cat schemas/attempt.schema.json | head -c 9000; grep -n "assumed\|related\|relation" -A6 schemas/entry.schema.json | head -60; ls tools; cat questions/README.md | tail -5; grep -n "figshare" -r entries/*/entry.yaml | head -5; grep -ln "Data accessibility\|blocked" docs/*.md | head
```

```
like/fill WS
  drop [7.0] [np.float64(64.9), np.float64(95.9), np.float64(67.1), np.float64(101.1)] [np.float64(8.32), np.float64(6.74), np.float64(8.05), np.float64(5.58)]
span8 WS
  drop [35.0] [np.float64(14.3)] [np.float64(0.92)]
ret29
  drop [7.0] [np.float64(92.4)] [np.float64(3.12)]
diary WS
diary C
  drop [50.0] [np.float64(26.5), np.float64(19.5), np.float64(6.8), np.float64(54.1), np.float64(20.4)] [np.float64(1.8), np.float64(1.51), np.float64(0.73), np.float64(2.26), np.float64(2.38)]
  drop [106.0] [np.float64(26.5), np.float64(19.5), np.float64(6.8), np.float64(54.1), np.float64(20.4)] [np.float64(1.8), np.float64(1.5), np.float64(0.73), np.float64(2.26), np.float64(2.38)]
zeros span       id    group  span_1  span_8  span_29  ret_1  ret_8
75  80.0  Control     0.0     0.0      0.0  100.0   90.0
      id      group  hunger_1  fullness_1  thirst_1  hunger_8  fullness_8  thirst_8  filling_1  filling_8
6    7.0  Treatment       2.0         6.0       5.0      -7.0       -23.0       8.0       61.0       70.0
17  19.0  Treatment      74.0       -39.0      25.0      29.0        19.0      26.0       92.0       56.0
71  76.0  Treatment      43.0       -36.0      24.0      77.0        84.0      20.0      101.0      110.0
73  78.0  Treatment      32.0        34.0      23.0     -98.0      -104.0     -11.0      112.0      112.0
bmi 16.673240345655994 26.91106176370959 7 2 wsd>=61.5 18 dass>=25 8 {'Control': 9, 'Treatment': 9}
energy max group
Control      3070.05
[... 45 more lines not kept]
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 368 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/e11e068e346ba6d8bf8d1b73462e6dc0/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
grep -n "sanity\|finding-\|literal\|Result:\|Summary\|em dash\|MAX_\|figshare" tools/entry.py | head -60; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'])[:5000])
E
cat .gitignore | head -40; git status --short | head
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
22:- no notebook or helper embeds a large literal array or an encoded image, or
37:markdown cell that begins "**Result:" and everything from the "## Summary"
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
498:        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
696:        if cell.cell_type == "markdown" and text.startswith("## Summary"):
698:        if cell.cell_type == "markdown" and text.startswith("**Result:"):
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/x/ex3.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import wsdiet as w, pandas as pd, numpy as np
wb,e=w.read_workbook(); d=w.load(wb)
print(d.loc[d.id==78].T.to_string())
print(d.loc[d.ipaq>50000,['id','group','ipaq']])
f=lambda x,c:w.mixed_anova(x,c,{'Day':2})
b=f(d,['fullness_1','fullness_8']).p[1]
ps=[(f(d[d.id!=i],['fullness_1','fullness_8']).p[1],i) for i in d.id]; print(b,min(ps),max(ps),sum(p>.05 for p,_ in ps))
ps=[(f(d.assign(alert_1=d.alert_1_post-d.alert_1_pre,alert_8=d.alert_8_post-d.alert_8_pre)[d.id!=i],['alert_1','alert_8']).p[2],i) for i in d.id]; print(min(ps),max(ps),sum(p>.05 for p,_ in ps))
E
uv run --no-project --with pandas --with openpyxl --with fsspec --with aiohttp --with scipy python -I $TMPDIR/x/ex3.py entries/stevenson-2020
```

```
73
id                   78.0
group           Treatment
age                  19.0
gender                0.0
weight               52.0
height              164.0
waist                72.0
ipaq              25215.0
sleep                 4.0
wsdiet               39.0
tfeq_res              2.0
tfeq_dis              2.0
tfeq_hun              1.0
matrix                5.0
dass                 13.0
dass_s                4.0
dass_d                6.0
dass_a                3.0
like_1               17.0
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references; grep -n -i "categorical\|slot\|surface\|ink" palette.md | head -40; cat protocol.lock; date -u
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
47:## Categorical palette
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
70:chart forms carry a series cap: **the first three slots validate all-pairs
73:facet: the fourth slot puts yellow and orange on screen
76:both modes, so re-ordering cannot raise the cap. Four light-mode slots (orange,
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
79:steps sit in the dark band (OKLCH L ~ 0.48-0.70), clear 3:1 on the dark surface,
83:The slot **ordering** is the CVD-safety mechanism, not cosmetic - candidate
93:once, the second takes the next categorical slot's hue (orange), each as its own
105:to recede toward the surface. For an **ordinal** ramp (discrete ordered marks -
106:funnel stages, tiers - validated with `--ordinal`), the step nearest the surface
119:| role | hex | light-surface contrast | dark-surface contrast |
126:Dark: same four steps - all clear 3:1 on the dark surface (`#191919`), and good
127:is the same green as dark slot 6. On the light surface, warning and
[... 18 more lines not kept]
```

**Agent**

The workbook reproduces the paper's main ANOVA, ANCOVA and correlations almost exactly. It lacks the raw ratings and HVLT trials that some claims need. I'm building the notebook now.

**Agent calls Bash**

```bash
sed -n 50,64p /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md
cat > $TMPDIR/x/build.py <<'PY'
import nbformat, json, os, sys
from nbformat.v4 import new_notebook, new_code_cell, new_markdown_cell
here=os.path.dirname(os.path.abspath(__file__))
R=json.load(open(here+'/results.json')) if os.path.exists(here+'/results.json') else {}
cells=[]; 
def md(s): cells.append(new_markdown_cell(s.strip()))
def code(s,*tags): cells.append(new_code_cell(s.strip(), metadata={'tags':list(tags)} if tags else {}))
import yaml
C={c['id']:c for c in yaml.safe_load(open('claims/stevenson-2020.yaml'))['claims']}
def claim(cid,src,extra=''):
    c=C[cid]; md(f"### {cid}\n\n> {' '.join(c['statement'].split())}\n\nSource: {' '.join(c['source'].split())}. {extra}".strip()); code(src,'claim:'+cid); 
    md(R.get(cid,'**Result: pending.**'))
exec(open(here+'/content.py').read())
nb=new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbformat.write(nb,'entries/stevenson-2020/reproduce_stevenson_2020.ipynb')
PY
cat > $TMPDIR/x/content.py <<'PY'
md(R.get('header','# header'))
code('''
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import wsdiet
from wsdiet import CONTROL, WS

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
pd.set_option("display.float_format", lambda v: f"{v:.4g}" if abs(v) < 1000 else f"{v:.1f}")

ALPHA = 0.05
workbook, file_entry = wsdiet.read_workbook()
df = wsdiet.load(workbook)
df["bmi"] = df.weight / (df.height / 100) ** 2
print(file_entry["name"], "file id", file_entry["id"], "MD5", file_entry["computed_md5"], "size", file_entry["size"])


def seed(claim, k=0):
    return zlib.crc32(f"stevenson-2020/{claim}".encode()) + 1000 * k


def day_anova(name, ss_type=3, data=None):
    """Day (1, 8) by Group ANOVA of one measure."""
    return wsdiet.mixed_anova(df if data is None else data, [f"{name}_1", f"{name}_8"], {"Day": 2}, ss_type)


def wl_anova(scales, ss_type=3, covariates=None, days=(1, 8), data=None, between=True):
    """ANOVA of the difference scores of the wanting and liking test, by Rating type, Day and Group."""
    factors = {"Rating": len(scales)} | ({"Day": len(days)} if len(days) > 1 else {})
    return wsdiet.mixed_anova(df if data is None else data, [f"{s}_{k}" for s in scales for k in days],
                              factors, ss_type, covariates, between)
''')
md('''## Data check

The archive gives no description of the columns. What each one means is read from its name and
checked here against the paper's tables and against the other columns.''')
code('''
for sheet in workbook.worksheets:
    print(f"Sheet {sheet.title!r}: {sheet.max_row} rows, {sheet.max_column} columns, state {sheet.sheet_state}")
header = [c.value for c in workbook.worksheets[0][1]]
print("Columns, in order:", header)
print("\\nParticipants by group and gender code:")
print(pd.crosstab(df.group, df.gender).to_string())
print("Table 1: WS-diet 33 female and 21 male, control 30 female and 21 male")
print("Subject numbers unique:", df.id.is_unique, "; absent between 1 and 110:", sorted(set(range(1, 111)) - set(df.id.astype(int))))
print("Rows identical apart from the subject number:", int(df.drop(columns="id").duplicated().sum()))
missing = df.isna().sum()
print("\\nMissing values:", missing[missing > 0].to_dict())
print("Participants with Day 29 retention:", int(df.ret_29.notna().sum()), "(paper: 102); with a diary:", int(df.diary_energy.notna().sum()), "(paper: one not returned)")
print("\\nRange of every column used:")
print(df.drop(columns="group").agg(["count", "min", "median", "max"]).T.to_string())
''','sanity')
code('''
# Internal checks: scores that can be recomputed from other columns.
print("DASS total differs from the sum of its three subscales in", int((df.dass != df.dass_s + df.dass_d + df.dass_a).sum()), "participants")
macro = df.diary_protein + df.diary_fat + df.diary_carb
print(f"Diary protein + fat + carbohydrate: {macro.min():.2f} to {macro.max():.2f} %")
score = (df.want_1 - df.liking_1) - (df.want_8 - df.liking_8)
print(f"Want_Likediff12 against (want - like, Day 1) - (want - like, Day 8): largest difference {(score - df.wl_diff).abs().max():.3f}")
print(f"Del_diff12 against retention Day 1 - Day 8: largest difference {(df.ret_1 - df.ret_8 - df.ret_diff).abs().max():.3f}")
print("Breakfast energy above the KJ served (WS-diet 4023, control 2954; Method, Stimuli):")
for g, served in ((WS, 4023), (CONTROL, 2954)):
    e = df.loc[df.group == g, ["energy_1", "energy_8"]]
    print(f"  {g}: {int((e > served).to_numpy().sum())} of {e.size} breakfasts, highest {e.to_numpy().max():.1f}")
print("Retention above 100%: Day 1", int((df.ret_1 > 100).sum()), ", Day 8", int((df.ret_8 > 100).sum()), ", Day 29", int((df.ret_29 > 100).sum()))

# Check of the helper's ANOVA against nested least-squares models with a term per participant.
scales = ["want", "liking", "more"]
y = df[[f"{s}_{k}" for s in scales for k in (1, 8)]].to_numpy()
n = len(y)
r, k = np.repeat(np.arange(3), 2), np.tile(np.arange(2), 3)
P = np.kron(np.eye(n), np.ones((6, 1)))
RP = np.kron(np.eye(n), np.eye(3)[r])
KP = np.kron(np.eye(n), np.eye(2)[k])
cell = np.tile(np.eye(6), (n, 1))
gcell = np.repeat((df.group == WS).to_numpy(float), 6)[:, None] * cell
def rss(*parts):
    x = np.hstack(parts)
    fit = x @ np.linalg.lstsq(x, y.ravel(), rcond=None)[0]
    return ((y.ravel() - fit) ** 2).sum(), np.linalg.matrix_rank(x)
small, large = rss(P, RP, KP, cell), rss(P, RP, KP, cell, gcell)
dfe = y.size - large[1]
f_nested = (small[0] - large[0]) / (large[1] - small[1]) / (large[0] / dfe)
f_helper = wl_anova(scales).set_index("effect").loc["Rating x Day x Group", "F"]
print(f"\\nThree-way interaction, nested models: F({large[1] - small[1]}, {dfe}) = {f_nested:.4f}; helper: {f_helper:.4f}")
''','sanity')
md('''Counts agree with the paper: 105 participants, 54 and 51 by group, 102 on Day 29 and one diary
missing. Gender 0 is female and 1 male, by Table 1's counts. The derived scores agree with the columns
they come from, to rounding. The few breakfasts above the energy served exceed it by at most 4%.

The next cells each show one problem in the data. Each can be copied and run beside `wsdiet.py`.''')
code('''
# Which of the paper's measurements the workbook does not hold: search every column name.
import wsdiet
book, _ = wsdiet.read_workbook()
names = [str(c.value) for c in book.worksheets[0][1] if c.value is not None]
for what, words in {"wanting and liking ratings": ["want", "like"], "HVLT": ["ret", "hvlt", "trial", "recall"],
                    "blood glucose": ["gluc"], "hunger, fullness, thirst": ["hung", "full", "thir"],
                    "weight, height, waist": ["weight", "height", "waist"],
                    "receipts, photographs, target food eaten": ["receipt", "photo", "waffle", "fast", "compl"],
                    "everyday memory, food craving": ["memory", "emq", "crav", "fcq"]}.items():
    print(f"{what}: {[n for n in names if any(w in n.lower() for w in words)]}")
''','finding-missing-measures')
code('''
# Direction of the change columns, which nothing states: mean change by group beside Table 2 (post minus pre).
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
means = data.groupby("group")[["hunger_1", "thirst_1", "fullness_1", "glucose_1"]].mean().round(1)
print(means.to_string())
print("Table 2, WS-diet, post minus pre: hunger -52.5, thirst -6.5, fullness 56.7, glucose 1.9")
''','finding-undocumented-columns')
code('''
# The same column name in more than one session block; Day 8 thirst is named as Day 1.
import wsdiet
from collections import Counter
sheet = wsdiet.read_workbook()[0].worksheets[0]
names = [c.value for c in sheet[1]]
print("Repeated names:", {n: c for n, c in Counter(n for n in names if n).items() if c > 1})
start = names.index("Session 2 (D8)")
print("Day 8 block:", names[start:start + 14])
data = wsdiet.load(wsdiet.read_workbook()[0])
print("Second D1chthir column, mean by group:", data.groupby("group").thirst_8.mean().round(1).to_dict(), "; Table 2, Day 8: WS-diet -13.2, control -13.9")
''','finding-day8-thirst-label')
code('''
# Digit span of 0 on every day for one participant.
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
span = data[["id", "group", "span_1", "span_8", "span_29", "ret_1", "ret_8", "ret_29"]]
print(span[(span[["span_1", "span_8", "span_29"]] == 0).any(axis=1)].to_string(index=False))
others = data[data.span_1 > 0]
print("Lowest digit span in the other participants, Days 1, 8 and 29:", others[["span_1", "span_8", "span_29"]].min().tolist())
''','finding-digit-span-zero')
code('''
# Weekly activity that a week cannot hold: vigorous activity (8 MET) for all 24 h of 7 days.
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
print("Upper bound, 8 MET x 60 min x 24 h x 7 days =", 8 * 60 * 24 * 7, "MET min per week")
print(data.nlargest(4, "ipaq")[["id", "group", "ipaq"]].to_string(index=False))
control = data[data.group == "Control"].ipaq
print(f"Control mean {control.mean():.1f}; without the highest value {control.drop(control.idxmax()).mean():.1f}; control median {control.median():.1f}")
''','finding-ipaq-impossible')
code('''
# One participant hungrier and much less full after breakfast on Day 8, who rated it very filling.
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
odd = data[(data.hunger_8 < -50) | (data.fullness_8 < -50)]
print("hunger is pre minus post, fullness post minus pre")
print(odd[["id", "group", "hunger_1", "fullness_1", "hunger_8", "fullness_8", "filling_8", "energy_8"]].to_string(index=False))
rest = data.drop(odd.index)
print("Lowest Day 8 values in the others: hunger", rest.hunger_8.min(), ", fullness", rest.fullness_8.min())
''','finding-reversed-ratings')
code('''
# Diary energy in the workbook against Table 2 and the p-value of the Results.
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
print(wsdiet.group_means(data, ["diary_energy"]).round(1).to_string(index=False))
print("Table 2: WS-diet 10127.4 (9338.9 to 10916.3), control 8548.8 (7745.1 to 9292.5); Results: p = 0.003")
print({k: round(float(v), 4) for k, v in wsdiet.ttest(data, "diary_energy").items() if k in ("t", "p", "d")})
''','finding-diary-energy')
code('''
# Participants outside the inclusion criteria of the Method, Participants, on the Day 1 values.
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
bmi = data.weight / (data.height / 100) ** 2
print("BMI below 17:", int((bmi < 17).sum()), "; above 26:", int((bmi > 26).sum()), f"; range {bmi.min():.1f} to {bmi.max():.1f}")
print("DASS total of 25 or more:", int((data.dass >= 25).sum()), "; highest", data.dass.max())
print("WS-diet score at or above the normative mean of 61.5:", int((data.wsdiet >= 61.5).sum()), "; highest", data.wsdiet.max())
outside = (bmi < 17) | (bmi > 26) | (data.dass >= 25) | (data.wsdiet >= 61.5)
print("Participants outside at least one:", int(outside.sum()), "of", len(data), outside.groupby(data.group).sum().to_dict())
''','finding-inclusion-criteria')
md('## Group and manipulation checks')
claim('table1-groups-matched-at-baseline','''
measures = ["age", "bmi", "waist", "dass", "wsdiet", "ipaq", "tfeq_res", "tfeq_dis", "tfeq_hun", "sleep", "matrix"]
expected = [(22.0, 1.2), (22.6, 1.2), (22.0, 0.7), (21.7, 0.6), (77.8, 2.9), (77.4, 2.0), (10.4, 2.2), (10.5, 2.1),
            (50.7, 2.6), (52.9, 2.8), (9121.5, 3191.3), (8166.2, 4472.7), (8.3, 1.2), (8.0, 1.3), (5.7, 0.8), (5.9, 0.9),
            (5.5, 1.1), (5.8, 1.0), (4.3, 0.4), (4.4, 0.4), (6.3, 0.5), (6.7, 0.6)]
table1 = wsdiet.against_paper(wsdiet.group_means(df, measures), expected)
print(table1.to_string(index=False))
tests = pd.DataFrame([wsdiet.ttest(df, m) for m in measures])
print("\\n", tests.to_string(index=False))
counts = pd.crosstab(df.group, df.gender)
for correction in (True, False):
    print(f"Gender, chi-squared with correction={correction}: p = {stats.chi2_contingency(counts, correction=correction).pvalue:.3f}")
print(f"\\nSmallest p of the t-tests: {tests.p.min():.4f}; means within tolerance: {int(table1.within.sum())} of {len(table1)}")
print(f"IPAQ without the impossible value (subject 69): p = {wsdiet.ttest(df[df.id != 69], 'ipaq')['p']:.3f}, d = {wsdiet.ttest(df[df.id != 69], 'ipaq')['d']:.3f}")
''','Body mass index is computed from weight and height.')
claim('ws-diet-score-below-norm','''
for label, x in (("(a) all participants", df.wsdiet), ("(b) WS-diet group", df[df.group == WS].wsdiet), ("(b) control group", df[df.group == CONTROL].wsdiet)):
    print(f"{label}: mean {x.mean():.2f}, distance below the norm {(61.5 - x.mean()) / 13.5:.3f} s.d.")
print("Tolerance: (a) 0.63 to 0.77, (b) 0.59 to 0.81")
''')
claim('table2-breakfast-energy-higher','''
print(wsdiet.against_paper(wsdiet.group_means(df, ["energy_1", "energy_8"]), [(3495.5, 114.3), (2485.6, 77.8), (3437.6, 116.6), (2507.4, 79.7)]).to_string(index=False))
for t in (3, 2):
    print(f"\\nType {t} sums of squares\\n", day_anova("energy", t).to_string(index=False))
''')
claim('table2-breakfast-volume-same','''
print(wsdiet.against_paper(wsdiet.group_means(df, ["volume_1", "volume_8"]), [(557.7, 18.0), (549.9, 15.9), (548.5, 18.2), (553.5, 16.0)]).to_string(index=False))
for t in (3, 2):
    print(f"\\nType {t} sums of squares\\n", day_anova("volume", t).to_string(index=False))
''')
claim('glucose-rises-across-breakfast','''
for t in (3, 2):
    print(f"Type {t}:", {k: float(f"{v:.4g}") for k, v in wsdiet.grand_mean_test(df, ["glucose_1", "glucose_8"], t).items()})
''','The workbook holds the change scores only, so the test is the one the criterion calls the same: the grand mean of the change scores against zero.')
claim('table2-glucose-change-same','''
print(wsdiet.against_paper(wsdiet.group_means(df, ["glucose_1", "glucose_8"]), [(1.9, 0.3), (1.7, 0.3), (1.9, 0.2), (1.9, 0.3)]).to_string(index=False))
for t in (3, 2):
    print(f"\\nType {t} sums of squares\\n", day_anova("glucose", t).to_string(index=False))
''','One control has no Day 1 value and is left out of the ANOVA.')
claim('hunger-fullness-thirst-change-across-breakfast','''
rows = []
for name, sign in (("hunger", -1), ("fullness", 1), ("thirst", -1)):     # to post minus pre
    for t in (3, 2):
        r = wsdiet.grand_mean_test(df, [f"{name}_1", f"{name}_8"], t)
        rows.append({"rating": name, "type": t, **r, "mean change": sign * r["mean change"]})
print("Mean change, post minus pre\\n", pd.DataFrame(rows).to_string(index=False))
''','The workbook holds hunger and thirst as pre minus post and fullness as post minus pre (data check).')
claim('table2-hunger-fullness-thirst-change-same','''
parts = [wsdiet.against_paper(wsdiet.group_means(df, [f"{m}_{k}" for k in (1, 8)], sign), exp) for m, sign, exp in (
    ("hunger", -1, [(-52.5, 7.8), (-55.6, 7.9), (-47.2, 10.7), (-58.8, 7.4)]),
    ("fullness", 1, [(56.7, 10.3), (60.4, 7.9), (62.5, 10.1), (70.2, 6.6)]),
    ("thirst", -1, [(-6.5, 9.6), (-16.3, 8.9), (-13.2, 8.7), (-13.9, 7.0)]))]
print(pd.concat(parts).to_string(index=False))
for name in ("hunger", "fullness", "thirst"):
    for t in (3, 2):
        print(f"\\n{name}, type {t}\\n", day_anova(name, t).to_string(index=False))
day_p = pd.Series({int(i): day_anova("fullness", data=df[df.id != i]).set_index("effect").p["Day"] for i in df.id})
print(f"\\nDay effect on fullness leaving out one participant at a time: p {day_p.min():.4f} (without {day_p.idxmin()}) to {day_p.max():.4f} (without {day_p.idxmax()})")
for g in (WS, CONTROL):
    x = df[df.group == g]
    r = stats.ttest_rel(x.fullness_8, x.fullness_1)
    print(f"Fullness change, Day 8 minus Day 1, {g}: {(x.fullness_8 - x.fullness_1).mean():.2f}, paired p = {r.pvalue:.3f}")
''')
claim('table2-breakfast-evaluations-same','''
expected = {"like": [(64.9, 8.5), (65.6, 8.0), (67.1, 8.3), (66.3, 7.2)], "filling": [(95.9, 6.9), (100.0, 4.4), (101.1, 5.8), (100.1, 4.1)]}
for name in ("like", "filling"):
    print(wsdiet.against_paper(wsdiet.group_means(df, [f"{name}_1", f"{name}_8"]), expected[name]).to_string(index=False))
    for t in (3, 2):
        print(f"\\n{name}, type {t}\\n", day_anova(name, t).to_string(index=False), "\\n")
''')
code('''
# A search made after seeing that all four WS-diet means differ slightly from Table 2: leave out one participant.
import wsdiet
data = wsdiet.load(wsdiet.read_workbook()[0])
ws = data[data.group == "Treatment"]
columns, printed = ["like_1", "filling_1", "like_8", "filling_8"], [64.9, 95.9, 67.1, 101.1]
print("All 54:", ws[columns].mean().round(2).tolist(), "; Table 2:", printed)
for i in ws.id:
    m = ws[ws.id != i][columns].mean()
    if all(abs(m - printed) <= 0.0501):
        print(f"Without subject {i:.0f}:", m.round(2).tolist())
''','finding-breakfast-evaluation-subject')
claim('mood-arousal-no-group-differences','''
rows = []
moods = ("happy", "sad", "relaxed", "alert")
data = df.copy()
for m in moods:
    for k in (1, 8):
        data[f"{m}_{k}"] = data[f"{m}_{k}_post"] - data[f"{m}_{k}_pre"]
    a = day_anova(m, data=data)
    b = wsdiet.mixed_anova(df, [f"{m}_{k}_{s}" for k in (1, 8) for s in ("pre", "post")], {"Day": 2, "State": 2})
    rows += [{"rating": m, "reading": label, **r} for label, res in (("(a) change", a), ("(b) ratings", b))
             for r in res[res.effect.str.contains("Group")].to_dict("records")]
mood = pd.DataFrame(rows)
print(mood.to_string(index=False))
print("\\nEffects with p < 0.05:\\n", mood[mood.p < ALPHA].to_string(index=False))
print("\\nMean change in alertness, post minus pre\\n", wsdiet.group_means(data, ["alert_1", "alert_8"]).to_string(index=False))
for k in (1, 8):
    print(f"Alertness change on Day {k} between groups:", {a: float(f"{v:.3g}") for a, v in wsdiet.ttest(data, f"alert_{k}").items() if a in ("t", "p", "d")})
drop = pd.Series({int(i): day_anova("alert", data=data[data.id != i]).set_index("effect").p["Day x Group"] for i in data.id})
print(f"Alertness Day x Group leaving out one participant at a time: p {drop.min():.3f} to {drop.max():.3f}, above 0.05 in {int((drop > ALPHA).sum())} of {len(drop)}")
print("\\nVariant, Day 29 ratings\\n", pd.DataFrame([wsdiet.ttest(df, f"{m}_29") for m in moods]).to_string(index=False))
''','Change here is after minus before breakfast.')
md('''The next two claims use the diaries. The workbook holds one value per participant, taken as the mean of
the two diary days (Method, Analysis, paragraph 2: "intakes were averaged across the two record days").''')
DIARY='''
print(wsdiet.against_paper(wsdiet.group_means(df, {cols}), {exp}).to_string(index=False))
print("\\n", pd.DataFrame([wsdiet.ttest(df, c, ev) for c in {cols} for ev in (True, False)]).to_string(index=False))
'''
claim('table2-diary-intake',DIARY.format(cols='["diary_energy", "diary_satfat", "diary_sugar"]',exp='[(10127.4, 788.9), (8548.8, 803.7), (9.6, 0.5), (6.8, 0.8), (25.0, 1.7), (20.4, 2.5)]'))
claim('table2-diary-macronutrients',DIARY.format(cols='["diary_protein", "diary_fat", "diary_carb"]',exp='[(23.3, 1.3), (26.5, 1.9), (23.3, 1.1), (19.5, 1.6), (53.4, 1.7), (54.1, 2.4)]'))
md('''## Appetitive control: the wanting and liking test

All tests use the difference scores (pre minus post breakfast) in the workbook, so a larger value is a
larger fall across breakfast.''')
claim('wl-rating-type-main-effect','''
scales = ["want", "liking", "more"]
for t in (3, 2):
    print(f"Type {t} sums of squares\\n", wl_anova(scales, t).to_string(index=False), "\\n")
cell_means = wsdiet.group_means(df, [f"{s}_{k}" for k in (1, 8) for s in scales])
print("Mean fall across breakfast\\n", cell_means.to_string(index=False))
''')
code('''
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True, facecolor="#ffffff")
styles = {"want": ("#257de0", "o", "wanting"), "liking": ("ORANGE", "s", "liking")}
for ax, g, title in zip(axes, (CONTROL, WS), ("Control (n = 51)", "WS-diet (n = 54)")):
    for s, (color, marker, label) in styles.items():
        m = [df.loc[df.group == g, f"{s}_{k}"].mean() for k in (1, 8)]
        e = [df.loc[df.group == g, f"{s}_{k}"].sem() for k in (1, 8)]
        ax.errorbar([0, 1], m, yerr=e, color=color, marker=marker, markersize=8, linewidth=2, label=label)
    ax.set_xticks([0, 1], ["Day 1", "Day 8"], color="#666666")
    ax.set_xlim(-0.3, 1.3)
    ax.set_title(title, color="#191919", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylim(0, 50)
axes[0].set_ylabel("fall across breakfast (mean, s.e.)", color="#666666")
axes[0].legend(frameon=False, loc="lower left")
plt.tight_layout()
plt.show()
print("Every mean and s.e. lies inside the axes (0 to 50); the means are in the table above.")
''')
claim('wl-three-way-interaction','''
for t in (3, 2):
    print(f"Type {t}:", wl_anova(["want", "liking", "more"], t).set_index("effect").loc["Rating x Day x Group"].round(4).to_dict())
''')
claim('wl-no-other-effects','''
for t in (3, 2):
    res = wl_anova(["want", "liking", "more"], t)
    print(f"Type {t}\\n", res[~res.effect.isin(["Rating", "Rating x Day x Group"])].to_string(index=False))
''')
claim('fig1ef-wanting-liking-interaction','''
print(wl_anova(["want", "liking"]).set_index("effect").loc["Rating x Day x Group"].round(4).to_dict())
gap = df.assign(gap_1=df.want_1 - df.liking_1, gap_8=df.want_8 - df.liking_8)
print("\\nWanting minus liking difference in the fall\\n", wsdiet.group_means(gap, ["gap_1", "gap_8"]).to_string(index=False))
''')
claim('wl-other-pairs-no-interaction','''
for pair in (["more", "liking"], ["want", "more"]):
    print(pair, wl_anova(pair).set_index("effect").loc["Rating x Day x Group"].round(4).to_dict())
''')
WITHIN='''
x = df[df.group == {g}]
print(wl_anova(["want", "liking"], data=x, between=False).to_string(index=False))
gap = pd.DataFrame({{"Day 1": x.want_1 - x.liking_1, "Day 8": x.want_8 - x.liking_8}})
print("\\nWanting minus liking difference in the fall:", gap.mean().round(2).to_dict())
'''
claim('fig1f-ws-group-day1-vs-day8',WITHIN.format(g='WS'))
claim('fig1e-controls-unchanged',WITHIN.format(g='CONTROL'))
BETW='''
print(wl_anova(["want", "liking"], days=({k},)).to_string(index=False))
gap = df.want_{k} - df.liking_{k}
print("\\nWanting minus liking difference in the fall, Day {k}:", gap.groupby(df.group).mean().round(2).to_dict())
'''
claim('fig1ef-day8-group-difference',BETW.format(k=8))
claim('day1-no-group-difference',BETW.format(k=1))
claim('ws-group-day8-equivalent-decline','''
x = df[df.group == WS]
print("Mean fall on Day 8, WS-diet group: wanting", round(x.want_8.mean(), 2), ", liking", round(x.liking_8.mean(), 2))
print(wl_anova(["want", "liking"], days=(8,), data=x, between=False).to_string(index=False))
''','Judged on reading (a), the literal sense, as the criterion says.')
claim('energy-covariate-enlarges-effects','''
data = df.assign(energy_mean=(df.energy_1 + df.energy_8) / 2)
tests = {"three ratings": (["want", "liking", "more"], (1, 8), "Rating x Day x Group"),
         "wanting, liking": (["want", "liking"], (1, 8), "Rating x Day x Group"),
         "Day 8 difference": (["want", "liking"], (8,), "Rating x Group")}
readings = {"none": None, "(a) Day 1": ["energy_1"], "(b) Day 8": ["energy_8"], "(c) mean": ["energy_mean"], "(d) both days": ["energy_1", "energy_8"]}
rows = []
for reading, cov in readings.items():
    for label, (sc, days, effect) in tests.items():
        c = ["energy_8"] if cov and len(days) == 1 else cov       # Day 8 test: that day's own intake
        r = wl_anova(sc, covariates=c, days=days, data=data).set_index("effect").loc[effect]
        rows.append({"covariate": reading, "test": label, "F": r.F, "df2": r.df2, "p": r.p, "d": r.d,
                     "partial eta2": r.df1 * r.F / (r.df1 * r.F + r.df2)})
effects = pd.DataFrame(rows)
print(effects.to_string(index=False))
base = effects[effects.covariate == "none"].set_index("test").d
print("\\nd with the covariate minus d without:")
print((effects[effects.covariate != "none"].pivot(index="covariate", columns="test", values="d") - base).round(4).to_string())
''')
md('''## Neuropsychological testing

The workbook holds per cent retention already computed, so the two retention formulas the criterion lists
cannot be compared, and are not needed.''')
ANC='''
result = wsdiet.ancova(df, "{o}", "{c}")
print("(a) ANCOVA F test:", {{k: float(f"{{v:.5g}}") for k, v in result.items()}})
print("\\nRaw means\\n", wsdiet.against_paper(wsdiet.group_means(df, ["{o}"]), {e}).to_string(index=False))
print(f"Adjusted means: WS-diet {{result['adj_WS']:.2f}}, control {{result['adj_control']:.2f}}")
boot = pd.DataFrame([wsdiet.bootstrap_group(df, "{o}", "{c}", seed("{cid}", k)) for k in range(5)])
print(f"\\n(b) {{wsdiet.N_BOOT}} bootstrap resamples, 95% interval of the group coefficient, five seeds (the claim's own first)\\n", boot.to_string(index=False))
'''
claim('table3-hvlt-day8-retention',ANC.format(o='ret_8',c='ret_1',e='[(92.0, 3.5), (97.0, 2.9)]',cid='table3-hvlt-day8-retention'))
Z='''
z = wsdiet.ancova(df[df.id != 80], "{o}", "{c}")
print(f"\\nWithout subject 80 (digit span 0 on every day): F = {{z['F']:.3f}}, p = {{z['p']:.3f}}, d = {{z['d']:.3f}}, raw means WS-diet {{z['raw_WS']:.2f}}, control {{z['raw_control']:.2f}}")
'''
claim('digit-span-day8-same',ANC.format(o='span_8',c='span_1',e='[(14.3, 1.0), (14.7, 1.4)]',cid='digit-span-day8-same')+Z.format(o='span_8',c='span_1'))
claim('table3-hvlt-day29-retention-same',ANC.format(o='ret_29',c='ret_1',e='[(92.4, 3.0), (94.2, 2.8)]',cid='table3-hvlt-day29-retention-same'))
claim('digit-span-day29-same',ANC.format(o='span_29',c='span_1',e='[(14.5, 1.1), (14.9, 1.3)]',cid='digit-span-day29-same')+Z.format(o='span_29',c='span_1'))
md('## Relationship between memory and appetitive control')
claim('appetitive-control-score','''
# (liking - wanting after) - (liking - wanting before) = fall in wanting - fall in liking
day = {k: df[f"want_{k}"] - df[f"liking_{k}"] for k in (1, 8)}
scores = df.assign(a=day[8] - day[1], b=day[1] - day[8])
print("(a) liking minus wanting, (b) wanting minus liking; Day 8 minus Day 1")
print(wsdiet.against_paper(wsdiet.group_means(scores, ["a", "b"]), [(9.5, 7.4), (-3.5, 7.9)] * 2).to_string(index=False))
print("Printed intervals: WS-diet 2.1 to 16.8, control -11.4 to 4.4")
''','The score needs only the difference scores: the liking minus wanting difference after breakfast, less that before, is the fall in wanting less the fall in liking.')
CORR='''
loss = (df.want_1 - df.liking_1) - (df.want_8 - df.liking_8)      # positive: a loss of appetitive control
fall = df.ret_1 - df.ret_8                                        # positive: a fall in HVLT retention
who = {who}
r = stats.spearmanr(fall[who], loss[who])
print(f"n = {{int(who.sum())}}, Spearman's rho = {{r.statistic:.4f}}, p = {{r.pvalue:.3g}}")
'''
claim('hvlt-appetitive-correlation-all',CORR.format(who='df.group.notna()'))
claim('fig2b-correlation-ws-group',CORR.format(who='df.group == WS'))
claim('fig2a-no-correlation-controls',CORR.format(who='df.group == CONTROL'))
code('''
loss = (df.want_1 - df.liking_1) - (df.want_8 - df.liking_8)
fall = df.ret_1 - df.ret_8
fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), sharex=True, sharey=True, facecolor="#ffffff")
for ax, g, title in zip(axes, (CONTROL, WS), ("Control", "WS-diet")):
    who = df.group == g
    ax.scatter(fall[who], loss[who], s=64, color="#257de0", edgecolor="#ffffff", linewidth=1.5)
    slope, intercept = np.polyfit(fall[who], loss[who], 1)
    ax.plot([-60, 60], [intercept - 60 * slope, intercept + 60 * slope], color="#666666", linewidth=2)
    ax.set_title(title, color="#191919", fontsize=10)
    ax.set_xlabel("fall in retention, Day 1 to 8 (points)", color="#666666")
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_xlim(-60, 60)
axes[0].set_ylim(-80, 80)
axes[0].set_ylabel("loss of appetitive control", color="#666666")
plt.tight_layout()
plt.show()
print(f"Range plotted: fall {fall.min():.2f} to {fall.max():.2f}, loss {loss.min():.2f} to {loss.max():.2f}; points outside the axes:", int(((fall.abs() > 60) | (loss.abs() > 80)).sum()))
''')
claim('correlations-differ-between-groups','''
loss = (df.want_1 - df.liking_1) - (df.want_8 - df.liking_8)
fall = df.ret_1 - df.ret_8
rho = {g: stats.spearmanr(fall[df.group == g], loss[df.group == g]).statistic for g in (WS, CONTROL)}
print("rho:", {g: round(float(r), 4) for g, r in rho.items()})
for label, numerator in (("(a) 1/(n - 3)", 1.0), ("(b) 1.06/(n - 3)", 1.06)):
    z, p = wsdiet.compare_correlations(rho[WS], int((df.group == WS).sum()), rho[CONTROL], int((df.group == CONTROL).sum()), numerator)
    print(f"{label}: Z = {z:.3f}, two-sided p = {p:.4f}")
''')
md(R.get('blocked','## Blocked claims'))
md(R.get('summary','## Summary'))
PY
O=$(sed -n 53,56p /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | grep -i orange | grep -o '#[0-9a-f]\{6\}' | head -1); echo orange $O; sed -i "s/ORANGE/$O/" $TMPDIR/x/content.py
cat > entries/stevenson-2020/requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
scipy
E
cat > entries/stevenson-2020/entry.yaml <<'E'
schema_version: 1
name: stevenson-2020
type: reproduction
title: A one-week Western-style diet, memory and appetitive control (Stevenson et al. 2020)
description: Tests the findings of Stevenson et al. (2020) on the per-participant workbook deposited
  with the paper (Figshare 11841708), which holds 105 adults given a Western-style diet or their
  habitual diet for a week. It repeats the group and breakfast checks, the ANOVAs of the wanting and
  liking test, the ANCOVAs of verbal memory retention and digit span, and the correlation between the
  changes in memory and in appetitive control.
license: Apache-2.0
notebooks:
- path: reproduce_stevenson_2020.ipynb
  title: Reproducing Stevenson et al. (2020) from Figshare 11841708
  runtime_minutes: 1
helpers:
- wsdiet.py
related:
- id: figshare:11841708/1
  relation: uses_data
- id: doi:10.6084/m9.figshare.11841708.v1
  relation: references
- id: doi:10.1098/rsos.191338
  relation: reproduces
E
python3 $TMPDIR/x/build.py && python3 tools/entry.py lock entries/stevenson-2020 && python3 tools/entry.py run entries/stevenson-2020; date -u
cat > $TMPDIR/x/show.py <<'E'
import json,base64,sys
n=json.load(open('executed/stevenson-2020/reproduce_stevenson_2020.ipynb')); k=0
for c in n['cells']:
    if c['cell_type']=='code':
        print('=====',c['metadata'].get('tags'))
        for o in c['outputs']:
            if 'text' in o: print(''.join(o['text']))
            elif 'data' in o and 'image/png' in o['data']:
                k+=1; open(sys.argv[1]+f'/fig{k}.png','wb').write(base64.b64decode(o['data']['image/png']))
            elif o['output_type']=='error': print(o['ename'],o['evalue'])
E
python3 $TMPDIR/x/show.py $TMPDIR/x > $TMPDIR/x/out.txt; wc $TMPDIR/x/out.txt; echo $TMPDIR
```

```
dark surface, not a separate palette:

| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |

This order passes every hard gate in both modes on the default *adjacent*
pairlist (stacks, bars, lines): worst adjacent CVD Delta E 11.8 light / 10.1 dark
orange #f47230
wrote stevenson-2020/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-stevenson-2020 in executed/stevenson-2020/.venv/share/jupyter/kernels/registry-stevenson-2020
pass  reproduce_stevenson_2020.ipynb  (30 s)
Sat Dec 26 05:16:34 UTC 2026
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 19000 $TMPDIR/x/out.txt
```

```
===== None
rsos191338_si_001.xlsx file id 21697299 MD5 4c287d1e431a070c4215573236d89652 size 52994

===== ['sanity']
Sheet 'Sheet1': 106 rows, 90 columns, state visible
Columns, in order: ['Subject_Number', 'Group', 'Age', 'Gender', 'Weight', 'Height', 'Waist', 'IPAQmetmins', 'Sleep quality', 'Western-style diet', 'TFEQ-RES', 'TFEQ-DIS', 'TFEQ-HUN', 'Matrix reasoning', 'DASS total', 'Session1 (Day 1)', 'Like BREKKY 1', 'Filling BREKKY 1', 'Digit_Span1', '%Del Ret 1', 'prepos1_want', 'prepos1_like', 'prepos1_wantmore', 'change_Bloodgluc1', 'D1chhung', 'D1chfull', 'D1chthir', 'Brek1_energy', 'Brek1_vol', 'DASS-S', 'DASS-D', 'DASS-A', 'happy1', 'sad1', 'relaxed1', 'alert1', 'happy2', 'sad2', 'relaxed2', 'alert2', 'Session 2 (D8)', 'Like BREKKY 2', 'Filling BREKKY 2', 'Digit Span2', '%Del Ret 2', 'prepos2_want', 'prepos2_like', 'prepos2_wantmore', 'change_Bloodgluc2', 'D8chhung', 'D8chfull', 'D1chthir', 'Brek8_energy', 'Brek8_vol', 'DASS-S', 'DASS-D', 'DASS-A', 'happy1', 'sad1', 'relaxed1', 'alert1', 'happy2', 'sad2', 'relaxed2', 'alert2', 'Session 3 (D29)', 'Digit Span3', '%Del Ret 3', 'DASS-S', 'DASS-D', 'DASS-A', 'happy1', 'sad1', 'relaxed1', 'alert1', 'DIARY', 'Diary_totenergy', 'Diary_%prot', 'Diary_%fat', 'Diary_%satfat', 'Diary_%Carb', 'Diary_%Sugar', None, None, None, None, None, 'CORRELATIONS', 'Del_diff12', 'Want_Likediff12']

Participants by group and gender code:
gender      0   1
group            
Control    30  21
Treatment  33  21
Table 1: WS-diet 33 female and 21 male, control 30 female and 21 male
Subject numbers unique: True ; absent between 1 and 110: [17, 28, 32, 63, 90]
Rows identical apart from the subject number: 0

Missing values: {'span_29': 3, 'ret_29': 3, 'glucose_1': 1, 'diary_energy': 1, 'diary_protein': 1, 'diary_fat': 1, 'diary_satfat': 1, 'diary_carb': 1, 'diary_sugar': 1, 'happy_29': 3, 'sad_29': 3, 'relaxed_29': 3, 'alert_29': 3}
Participants with Day 29 retention: 102 (paper: 102); with a diary: 104 (paper: one not returned)

Range of 
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +19001 $TMPDIR/x/out.txt
```

```
.1        4.1    True

filling, type 3
      effect  df1  df2      F   MSE      p      d   n
      Group    1  103 0.4484 575.1 0.5046  0.132 105
        Day    1  103  1.886 199.7 0.1727 0.2706 105
Day x Group    1  103  1.724 199.7 0.1921 0.2587 105 


filling, type 2
      effect  df1  df2      F   MSE      p      d   n
      Group    1  103 0.4484 575.1 0.5046  0.132 105
        Day    1  103  1.992 199.7 0.1612 0.2781 105
Day x Group    1  103  1.724 199.7 0.1921 0.2587 105 


===== ['finding-breakfast-evaluation-subject']
All 54: [65.07, 95.24, 67.11, 100.48] ; Table 2: [64.9, 95.9, 67.1, 101.1]
Without subject 7: [64.91, 95.89, 67.06, 101.06]

[... 322 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/fig2.png"
}
```

Result: no output.

**Agent**

Everything runs, and the outcomes are clear. Next I'll speed up the bootstrap (same random stream, solved in batch), then write the conclusions and the record.

**Agent calls Bash**

```bash
md5sum paper/*.xlsx
python3 - <<'E'
p='entries/stevenson-2020/wsdiet.py'; s=open(p).read()
a=s.index("    def coef(rows):"); b=s.index("    estimate = coef(xy)")
s=s[:a]+'''    def coef(rows):
        """Group coefficient of the ANCOVA for each sample; rows has shape (samples, n, 3)."""
        x = np.concatenate([np.ones((*rows.shape[:2], 1)), rows[:, :, 1:]], axis=2)
        xt = x.transpose(0, 2, 1)
        return np.linalg.solve(xt @ x, xt @ rows[:, :, :1])[:, 1, 0]

    rng = np.random.default_rng(seed)
    n = len(xy)
    boot = coef(xy[rng.integers(0, n, (N_BOOT, n))])
'''+s[b:]
s=s.replace("    estimate = coef(xy)\n","    estimate = coef(xy[None])[0]\n").replace("    jack = np.array([coef(np.delete(xy, i, axis=0)) for i in range(n)])","    jack = coef(np.stack([np.delete(xy, i, axis=0) for i in range(n)]))")
open(p,'w').write(s)
import os
c=os.environ['TMPDIR']+'/x/content.py'; t=open(c).read()
t=t.replace("md(R.get('blocked','## Blocked claims'))","""md(R.get('blocked','## Blocked claims'))
code('''
print("What the workbook holds of Table 3 beside Day 8 and Day 29 retention: Day 1 retention")
print(wsdiet.against_paper(wsdiet.group_means(df, ["ret_1"]), [(93.1, 2.6), (93.8, 2.7)]).to_string(index=False))
''')""")
open(c,'w').write(t)
E
cat > $TMPDIR/x/text.py <<'PY'
import json,os
here=os.path.dirname(os.path.abspath(__file__))
H={'reproduced':'reproduced','not_reproduced':'not reproduced','blocked':'blocked: data missing'}
# claim: (outcome, conclusion/notes, measured or None, deviations)
CS="The workbook holds change scores only, so the difference scores are used as deposited; their averaging over the six foods could not be checked."
SS="The type of sums of squares is not stated; type III and type II are shown and give the same outcome."
O={}
def r(c,o,n,m=None,d=()): O[c]=(o,n,m,list(d))
r('table1-groups-matched-at-baseline','reproduced',"No measure differs between groups. The smallest p of the 11 t-tests is 0.2335 (WS-diet score, d = -0.234), above the printed 0.23, and gender gives p = 0.968 with and 0.811 without continuity correction. All 22 means are within tolerance. The control group's activity interval is 3693.4 to 12638.9; the paper prints 3963.4. Without one impossible activity value (subject 69) activity still does not differ (p = 0.169).",
 [22.02,22.59,22.04,21.70,77.75,77.35,10.44,10.45,50.65,52.88,9121.5,8166.2,8.31,8.04,5.74,5.88,5.46,5.82,4.28,4.35,6.33,6.65],["Body mass index is computed from the workbook's weight and height, as it holds no such column."])
r('ws-diet-score-below-norm','reproduced',"Both readings hold. Over all participants the mean of 51.73 is 0.723 s.d. below the norm; the WS-diet group is 0.804 and the control group 0.638 s.d. below.",0.723,["The paper gives one figure for two groups; both readings of the criterion are shown and both match."])
r('table2-breakfast-energy-higher','reproduced',"Energy intake is higher in the WS-diet group (F(1,103) = 227.7, p = 7.7e-28), with no effect of Day (p = 0.531) or Group by Day (p = 0.169). All four means are within tolerance.",[3495.5,2485.5,3437.6,2507.3],[SS])
r('table2-breakfast-volume-same','reproduced',"No effect of Day (p = 0.598), Group (p = 0.895) or Group by Day (p = 0.227, d = 0.239). All four means are within tolerance.",[557.6,549.9,548.5,553.4],[SS])
r('glucose-rises-across-breakfast','reproduced',"Blood glucose rises by a mean of 1.84 mmol/l (F(1,102) = 649.5, p = 5.0e-46) in the 104 participants with both days.",None,["The levels before and after breakfast are not in the workbook. The grand mean of the change scores is tested against zero, which the criterion gives as the same test.","One control has no Day 1 value and is left out.",SS])
r('table2-glucose-change-same','reproduced',"No effect of Day (p = 0.150), Group (p = 0.472) or Group by Day (p = 0.278, d = 0.216) in 104 participants. All four means are within tolerance.",[1.87,1.66,1.91,1.93],["One control has no Day 1 value and is left out of the ANOVA.",SS])
r('hunger-fullness-thirst-change-across-breakfast','reproduced',"Hunger falls by 53.5 (p = 2.0e-38) and thirst by 12.5 (p = 2.1e-06), and fullness rises by 62.5 (p = 7.1e-43).",None,["The ratings before and after breakfast are not in the workbook. The grand mean of the change scores is tested against zero, the same test.","The direction of the change columns is not documented; it is read from Table 2 (hunger and thirst are stored as pre minus post, fullness as post minus pre).",SS])
r('table2-hunger-fullness-thirst-change-same','not_reproduced',"The change in fullness differs between days (F(1,103) = 5.61, p = 0.020, d = 0.467; p = 0.021 with type II sums of squares). It is larger on Day 8 in both groups, by 5.8 in the WS-diet group (p = 0.290) and 9.8 in controls (p = 0.009). Leaving out any one participant keeps p between 0.003 and 0.034. The other eight effects are absent (smallest p = 0.160), including every effect that involves Group, and all 12 means match Table 2 within tolerance. The part of the claim that compares the groups holds; the absence of a day effect does not hold for fullness.",
 [-52.48,-55.59,56.74,60.37,-6.46,-16.31,-47.20,-58.76,62.54,70.20,-13.20,-13.92],["The direction of the change columns is not documented; it is read from Table 2.",SS])
r('table2-breakfast-evaluations-same','reproduced',"No effect on liking (smallest p = 0.592) or on how filling (smallest p = 0.173 with type III and 0.161 with type II, Day). All eight means are within tolerance. The four WS-diet means differ slightly from Table 2 (65.07, 95.24, 67.11 and 100.48 against 64.9, 95.9, 67.1 and 101.1).",[65.07,65.55,95.24,100.02,67.11,66.29,100.48,100.14],[SS])
r('mood-arousal-no-group-differences','not_reproduced',"The change in alertness across breakfast shows a Day by Group interaction (F(1,103) = 4.04, p = 0.047, d = 0.396), the same effect in both readings. On Day 8 alertness falls by 6.6 in the WS-diet group and rises by 2.6 in controls (p = 0.0485); on Day 1 the groups do not differ (p = 0.822). This is one of the eight group effects of reading (a), with no correction for their number, and p lies just under 0.05; leaving out one participant puts it above 0.05 for 44 of 105. No other group effect is found for happiness, sadness, relaxedness or alertness (smallest p = 0.110), nor on Day 29 (smallest p = 0.118). The outcome follows the criterion's threshold and is weak evidence against the paper's statement.",None,["The paper names no test. Both readings of the criterion are run and give the same outcome.","The first of a day's two ratings is taken as before breakfast and the second as after, the order of the general ratings in the Method, Day 1 (\"completed the general ratings, followed by breakfast ... After a further set of general ratings\"); the columns are only numbered."])
r('table2-diary-intake','reproduced',"Energy (p = 0.019), saturated fat (p = 5.3e-08) and sugar (p = 0.0042) are higher in the WS-diet group, with the same outcome under Welch's test, and all six means are within tolerance. The energy values are not the paper's. The means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and p is 0.019 where the paper prints 0.003.",[10244.7,8836.7,9.44,6.81,24.59,20.39],["Whether variances are pooled is not stated; both tests are shown and agree.","The workbook holds one value per participant, taken as the mean of the two diary days (Method, Analysis, paragraph 2, \"intakes were averaged across the two record days\")."])
r('table2-diary-macronutrients','reproduced',"Protein is lower (p = 0.0086) and total fat higher (p = 0.00024) in the WS-diet group, and carbohydrate does not differ (p = 0.687). Welch's test agrees. All six means are within tolerance.",[23.44,26.42,23.01,19.46,53.55,54.12],["Whether variances are pooled is not stated; both tests are shown and agree.","The workbook holds one value per participant, taken as the mean of the two diary days (Method, Analysis, paragraph 2)."])
r('wl-rating-type-main-effect','reproduced',"The main effect of Rating type is F(2,206) = 78.01, MSE = 259.9, p = 6.0e-26 with type III sums of squares and 77.38 with type II. Liking falls less than wanting and want more in all four cells (16.6 to 19.3 against 27.5 to 39.8).",78.01,[SS,CS])
r('wl-three-way-interaction','reproduced',"The three-way interaction is F(2,206) = 3.555, MSE = 154.98, p = 0.030, d = 0.37, the paper's values to rounding.",3.555,[CS])
r('wl-no-other-effects','reproduced',"The five other effects all have p > 0.05 under both types of sums of squares; the smallest is 0.155 (Rating type by Group, d = 0.27).",None,[SS,CS])
r('fig1ef-wanting-liking-interaction','reproduced',"The interaction is F(1,103) = 5.80, MSE = 189.39, p = 0.018. The wanting minus liking difference in the fall drops from 18.1 to 8.6 in the WS-diet group and goes from 16.7 to 20.2 in controls.",5.803,[CS])
r('wl-other-pairs-no-interaction','reproduced',"The interaction has p = 0.196 for want more against liking (d = 0.26) and p = 0.131 for wanting against want more (d = 0.30), both above the printed 0.13.",None,[CS])
r('fig1f-ws-group-day1-vs-day8','reproduced',"In the WS-diet group F(1,53) = 6.588, MSE = 183.2, p = 0.013; the wanting minus liking difference in the fall drops from 18.1 on Day 1 to 8.6 on Day 8.",6.588,[CS])
r('fig1e-controls-unchanged','reproduced',"In controls F(1,50) = 0.79, p = 0.377, d = 0.25; the difference is 16.7 on Day 1 and 20.2 on Day 8.",None,[CS])
r('fig1ef-day8-group-difference','reproduced',"On Day 8 the Rating type by Group interaction is F(1,103) = 8.107, MSE = 216.1, p = 0.0053; the wanting minus liking difference in the fall is 8.6 in the WS-diet group and 20.2 in controls.",8.107,[CS])
r('day1-no-group-difference','reproduced',"On Day 1 the interaction has F(1,103) = 0.09, p = 0.763, d = 0.06; the difference is 18.1 in the WS-diet group and 16.7 in controls.",None,[CS])
r('ws-group-day8-equivalent-decline','not_reproduced',"On Day 8 wanting falls by 27.5 and liking by 18.9 in the WS-diet group, a significant difference (F(1,53) = 8.93, p = 0.0042, d = 0.82). The literal sense of the Discussion's sentence does not hold in the data. This agrees with the paper's own Results, which say that liking changed less than wanting in each group on each day.",None,["The paper prints no test. The criterion's reading (a), the literal sense, decides; reading (b) is judged by fig1ef-day8-group-difference.",CS])
r('energy-covariate-enlarges-effects','reproduced',"Every named effect is larger with the covariate under every reading. For the interaction of the three ratings d rises from 0.372 to between 0.455 and 0.551, and for wanting against liking from 0.475 to between 0.571 and 0.696. The Day 8 group difference barely changes (0.561 to 0.565). Partial eta squared orders them the same way.",None,["Which day's intake was the covariate, which analyses were repeated and which effect size was used are not stated. All of the criterion's readings are run and give the same outcome, so no assumption is needed.",CS])
RET="The workbook holds per cent retention already computed, so the criterion's two retention formulas are not used."
BT="Resampling participants 5000 times with percentile and bias-corrected and accelerated intervals is a standard choice, as the paper does not describe its bootstrap."
r('table3-hvlt-day8-retention','reproduced',"The group effect is F(1,102) = 4.716, MSE = 138.29, p = 0.032, d = 0.43. Raw means are 92.00 and 97.05, adjusted means 92.03 and 97.02. The bootstrap intervals of the group difference (-4.99) exclude zero by both methods under all five seeds (lower bounds -9.82 to -9.45, upper bounds -0.89 to -0.51).",[4.716,92.00,97.05],[RET,BT])
r('digit-span-day8-same','reproduced',"No group effect (F(1,102) = 1.49, p = 0.225, d = 0.24), and every bootstrap interval includes zero under all five seeds. Raw means are 14.15 and 14.73, adjusted means 14.10 and 14.78, all within tolerance. Without subject 80, whose span is 0 on every day, p = 0.171.",[14.15,14.73],[BT])
r('table3-hvlt-day29-retention-same','reproduced',"No group effect in the 102 participants with Day 29 data (F(1,99) = 0.83, p = 0.363, d = 0.18), and every bootstrap interval includes zero under all five seeds. Raw means are 92.28 and 94.22, adjusted means 92.35 and 94.15, all within tolerance.",[92.28,94.22],[RET,BT])
r('digit-span-day29-same','reproduced',"No group effect (F(1,99) = 0.69, p = 0.409, d = 0.17), and every bootstrap interval includes zero under all five seeds. Raw means are 14.54 and 14.86, adjusted means 14.48 and 14.92, all within tolerance. Without subject 80, p = 0.331.",[14.54,14.86],[BT])
r('appetitive-control-score','reproduced',"Under reading (b), wanting minus liking, the score is 9.46 (2.07 to 16.84) in the WS-diet group and -3.49 (-11.37 to 4.38) in controls, beside the printed 2.1 to 16.8 and -11.4 to 4.4. Reading (a), the order of the words in the text, gives the opposite signs.",[9.46,-3.49],["The text's order of subtraction gives the opposite sign to the printed means; both readings are shown and (b) matches.",CS])
r('hvlt-appetitive-correlation-all','reproduced',"Spearman's rho is 0.249 (p = 0.010) over 105 participants, a larger fall in retention going with a larger loss of appetitive control.",0.249,[])
r('fig2b-correlation-ws-group','reproduced',"Spearman's rho is 0.458 (p = 0.00049, below the printed bound of 0.001) in the 54 WS-diet participants.",0.458,[])
r('fig2a-no-correlation-controls','reproduced',"Spearman's rho is 0.0095 (p = 0.947) in the 51 controls; the paper prints 0.01.",None,[])
r('correlations-differ-between-groups','reproduced',"Z is 2.416 (p = 0.016) with variance 1/(n - 3) and 2.347 (p = 0.019) with 1.06/(n - 3). Both are within tolerance, and the second is nearer the printed 2.35.",2.416,["The form of the Z test is not stated; both forms of the criterion are shown and both match."])
LOOK=" The paper's data statement names only this workbook, Figshare has one version of it, and the copy in the paper's supplement is the same file."
B={'anthropometrics-stable-across-days':"The workbook holds weight, height and waist once per participant, matching Day 1 of Table 1. The Day 8 and Day 29 values are not in it.",
'compliance-with-intervention':"The workbook has no column for the target food eaten, the fast-food receipts or the photographs.",
'prebreakfast-lower-ratings-ws':"The wanting and liking test is in the workbook only as pre minus post differences. The ratings before breakfast are not in it and cannot be recovered from the differences.",
'prebreakfast-no-group-interactions':"Needs the ratings before breakfast, which are not in the workbook (see prebreakfast-lower-ratings-ws).",
'table3-hvlt-scores':"The learning trials and the delayed trial are not in the workbook, only per cent retention. Of the 22 expected values, only the two for Day 1 retention can be computed; they are 93.11 (WS-diet) and 93.83 (control), within tolerance of 93.1 and 93.8.",
'memory-and-craving-questionnaires-same':"The workbook has no column for the everyday memory scale or the food craving measure."}
for k,v in B.items(): O[k]=('blocked',v+LOOK,None,[])
N='reproduce_stevenson_2020.ipynb'
def f(kind,s,about=None,sev=None,tag=None):
    d={'kind':kind}
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=s
    if tag: d['notebook']=N; d['output']=tag
    return d
F=[
f('data_missing',"The workbook leaves out measurements the paper reports. It has no wanting, liking or want more ratings before and after breakfast (only their differences), no HVLT learning or delayed trials (only per cent retention), no weight, height or waist for Days 8 and 29, nothing on compliance (food eaten, receipts, photographs), and no everyday memory or food craving scores. Six claims cannot be tested for this reason, among them the group difference in ratings before breakfast.",'data','major','finding-missing-measures'),
f('metadata_insufficient',"No column has a description. The change columns do not say their direction, and they differ; hunger, thirst and the wanting and liking scores are pre minus post, fullness and blood glucose are post minus pre. The gender codes (0 female, 1 male) and the order of the two mood ratings of a day are not stated either. Table 1 and Table 2 of the paper settle the directions and the gender codes.",'data','minor','finding-undocumented-columns'),
f('metadata_error',"The change in thirst on Day 8 is named D1chthir, the name of the Day 1 column. Its position in the Day 8 block and its group means (13.2 and 13.9, as in Table 2 for Day 8) show that it is the Day 8 value. The mood and DASS columns also repeat their names in each session block.",'data','minor','finding-day8-thirst-label'),
f('other',"Subject 80 (control) has a digit span score of 0 on Days 1, 8 and 29, with retention of 90 to 100%, while no one else scores below 6. The zeros look like missing values entered as 0; the file does not say. The digit span results do not change without this participant.",'data','minor','finding-digit-span-zero'),
f('other',"Subject 69 (control) has an activity of 101544 MET min, more than a week of vigorous activity at 8 MET for 24 hours a day (80640). It raises the control mean from 6298.6 to the 8166.2 of Table 1.",'data','minor','finding-ipaq-impossible'),
f('other',"Subject 78 (WS-diet) is 98 points hungrier and 104 points less full after the Day 8 breakfast than before it, yet rated that breakfast 112 for how filling it was. No one else is more than 8 points hungrier or 23 points less full on that day. The ratings before and after may be exchanged; the file cannot settle it.",'data','minor','finding-reversed-ratings'),
f('other',"The diary energy intakes in the workbook are not those of Table 2. The group means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and the t-test gives p = 0.019 where the paper prints 0.003. The direction and significance hold.",'data','minor','finding-diary-energy'),
f('other',"On the Day 1 values, 30 of 105 participants fall outside an inclusion criterion of the Method (body mass index 17 to 26, DASS below 25, below-average WS-diet score); 18 have a WS-diet score at or above the normative mean of 61.5. The workbook does not say whether screening used other values.",'data','minor','finding-inclusion-criteria'),
f('selection_undocumented',"The four WS-diet means of the breakfast evaluations in Table 2 are those of the workbook without subject 7 (64.9, 95.9, 67.1 and 101.1), and not those of all 54. The paper does not mention the omission. This was found by leaving out one participant at a time, after seeing the mismatch; subject 7 is the only one that fits all four.",'paper',None,'finding-breakfast-evaluation-subject'),
f('other',"The Results say that the change in fullness across breakfast did not differ by days. The workbook's values, whose means match Table 2, give an effect of Day (F(1,103) = 5.61, p = 0.020), larger on Day 8.",'paper',None,'claim:table2-hunger-fullness-thirst-change-same'),
f('other',"The Method says that the mood and arousal ratings showed no group-related differences. In the workbook the change in alertness has a Day by Group interaction at p = 0.047, one of eight group effects tested without correction.",'paper',None,'claim:mood-arousal-no-group-differences'),
f('paper_inconsistency',"The Discussion says that the WS-diet group reported an equivalent decline in wanting and liking when sated. The Results say that liking changed less than wanting in each group on each day, and in the workbook the two declines differ in that group on Day 8 (27.5 against 18.9, p = 0.0042).",None,None,'claim:ws-group-day8-equivalent-decline'),
f('paper_inconsistency',"The appetitive control score is described as the difference between liking and wanting after breakfast minus that before, Day 8 minus Day 1. In that order the WS-diet group's mean is -9.46; the printed 9.5 is wanting minus liking.",None,None,'claim:appetitive-control-score'),
f('paper_inconsistency',"The lower bound of the control group's activity in Table 1 is printed as 3963.4; the workbook gives 3693.4, which fits the printed mean and upper bound, so two digits were exchanged.",None,None,'claim:table1-groups-matched-at-baseline'),
f('methods_unavailable',"Questions for the authors, none of which changes an outcome here. How was HVLT per cent retention computed from the trials (some values exceed 100%)? What was bootstrapped in the ANCOVAs, and how? Which day's energy intake was the covariate in the repeated wanting and liking analyses, and which analyses were repeated? Which test was used for the mood and arousal ratings, and for fullness across days?"),
]
order=[c['id'] for c in __import__('yaml').safe_load(open('claims/stevenson-2020.yaml'))['claims']]
assert set(order)==set(O),set(order)^set(O)
FAIL='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
R={c:f"**Result: {H[O[c][0]]}.** {O[c][1]}" for c in order if O[c][0]!='blocked'}
from collections import Counter
cnt=Counter(O[c][0] for c in order); print(cnt)
R['header']="""# Reproducing Stevenson et al. (2020) from Figshare 11841708

**Paper.** Stevenson RJ, Francis HM, Attuquayefio T, Gupta D, Yeomans MR, Oaten MJ, Davidson T (2020).
Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet.
*Royal Society Open Science* 7: 191338. [doi:10.1098/rsos.191338](https://doi.org/10.1098/rsos.191338).
The claims file was written from the open-access full text (PMC7062097).

**Dataset.** [Figshare 11841708](https://doi.org/10.6084/m9.figshare.11841708.v1), version 1. It is the
only published version, and the paper cites none (its data statement points to the electronic
supplementary material, which is this file). One file is read, `rsos191338_si_001.xlsx` (file id 21697299,
MD5 4c287d1e431a070c4215573236d89652). It is streamed into memory and checked against that list's MD5.

**What it holds.** One row for each of 105 adults, 54 given a Western-style (WS) diet for a week and 51
controls, with derived scores for Days 1, 8 and 29. The group is `Treatment` for the WS diet.

Random numbers are used only for bootstrap intervals, seeded from the claim.

| Claim | Status |
|---|---|
"""+"\n".join(f"| {c} | {'blocked: data missing' if O[c][0]=='blocked' else 'tested'} |" for c in order)
R['blocked']="## Blocked claims\n\nThe cell `finding-missing-measures` above lists the columns that exist for each of these.\n\n"+"\n".join(f"- **{c}**: {B[c]}".replace('**','`') for c in order if c in B)+"\n\n"+LOOK.strip()
R['summary']=f"## Summary\n\n{FAIL}\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| {c} | {H[O[c][0]]} |" for c in order)+"""

**How the analysis differs from the paper's.** The wanting and liking ratings, the general ratings of
hunger, fullness and thirst, and blood glucose are used as the change scores deposited, and HVLT retention
as deposited. Where the paper leaves a choice open (sums of squares, pooled variances, the covariate, the
direction of a score, the form of the Z test) every reading of the claims file is shown; no outcome rests
on an assumption. The three claims that were not reproduced are an effect of day on fullness (p = 0.020),
an interaction for alertness just under the threshold (p = 0.047), and a sentence of the Discussion that
the paper's own Results contradict. None of them bears on the paper's main findings, which match its
printed statistics.

**What was found about the dataset and the paper.**

"""+"\n".join('- '+x['statement'] for x in F)
json.dump(R,open(here+'/results.json','w'))
import yaml
outs=[]
for c in order:
    o,n,m,d=O[c]; e={'claim':c,'outcome':o}
    if o=='blocked': e['blocked_by']='data_missing'
    else: e['notebook']=N; e['output']='claim:'+c
    if m is not None: e['measured']=m
    e['notes']=n
    if d: e['deviations']=d
    outs.append(e)
rec={'schema_version':3,'id':'stevenson-2020-01','datasets':[{'archive':'figshare','id':'11841708','version':'1','doi':'10.6084/m9.figshare.11841708.v1','relation':'primary'}],
'paper':'doi:10.1098/rsos.191338','date':'2026-12-26','entry':'stevenson-2020','provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/51899918916'}},'outcomes':outs,'findings':F}
open('attempts/stevenson-2020-01.yaml','w').write(yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True))
short=lambda c:' '.join(next(x for x in yaml.safe_load(open('claims/stevenson-2020.yaml'))['claims'] if x['id']==c)['statement'].split())
open('entries/stevenson-2020/README.md','w').write(f"""# Stevenson et al. (2020) from Figshare 11841708

Tests the findings of [Stevenson et al. (2020)](https://doi.org/10.1098/rsos.191338) on the workbook
deposited with the paper, [Figshare 11841708, version 1](https://doi.org/10.6084/m9.figshare.11841708.v1).
It holds one row for each of 105 adults who ate a Western-style diet or their habitual diet for a week.

Of {len(order)} claims, {cnt['reproduced']} are reproduced, {cnt['not_reproduced']} are not reproduced and {cnt['blocked']} are blocked because the workbook lacks the data.
The analyses behind the paper's main findings give its printed statistics.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {short(c)} | {H[O[c][0]].capitalize()} |" for c in order)+f"""

{FAIL}

Checks made on the data: counts by group, gender and day against the paper; the group means against
Tables 1 to 3; the DASS total against its subscales; the diary percentages against 100; the two
derived difference columns against the columns they come from; and the helper's ANOVA against nested
least-squares models. The problems found are in the attempt record,
[`attempts/stevenson-2020-01.yaml`](../../attempts/stevenson-2020-01.yaml), with the reasons for each
outcome and the differences from the paper's method.

- `reproduce_stevenson_2020.ipynb`: the analysis. It takes under a minute.
- `wsdiet.py`: reads the workbook, names its columns, and holds the ANOVA, ANCOVA, bootstrap and
  correlation tests. Other notebooks on this dataset can import it.
""")
PY
cp $TMPDIR/x/out.txt $TMPDIR/x/out0.txt
python3 $TMPDIR/x/text.py && python3 $TMPDIR/x/build.py && python3 tools/entry.py lock entries/stevenson-2020 && python3 tools/entry.py all entries/stevenson-2020 && python3 tools/entry.py handover entries/stevenson-2020
python3 $TMPDIR/x/show.py $TMPDIR/x > $TMPDIR/x/out.txt; diff $TMPDIR/x/out0.txt $TMPDIR/x/out.txt
grep -nP "—|–|\brather\b" -i -r entries/stevenson-2020 attempts/stevenson-2020-01.yaml | grep -v lock.txt | head; ls executed/stevenson-2020 executed/stevenson-2020/handover; git status --short | grep steven; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/between 0.571 and 0.696/between 0.570 and 0.696/; s/d = 0.37, the paper.s values to rounding\./d = 0.37; the paper prints F = 3.56 and MSE = 154.97./' $TMPDIR/x/text.py
python3 $TMPDIR/x/text.py && python3 $TMPDIR/x/build.py && python3 tools/entry.py all entries/stevenson-2020 && python3 tools/entry.py handover entries/stevenson-2020
python3 $TMPDIR/x/show.py $TMPDIR/x | diff $TMPDIR/x/out.txt - && echo same outputs
grep -c "0.570 and\|prints F = 3.56" attempts/stevenson-2020-01.yaml; grep -c "Result:" executed/stevenson-2020/handover/*.ipynb; git status --short | grep -v '^??'; date -u
```

```
Counter({'reproduced': 29, 'blocked': 6, 'not_reproduced': 3})
Installed kernelspec registry-stevenson-2020 in executed/stevenson-2020/.venv/share/jupyter/kernels/registry-stevenson-2020
0 error(s)
pass  reproduce_stevenson_2020.ipynb  (25 s)
wrote executed/stevenson-2020/handover
597d596
< 
1
0
Sat Dec 26 05:21:07 UTC 2026
```

**Agent**

The attempt on Stevenson et al. (2020) is finished: of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked for missing data. The entry passes its checks and runs cleanly, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-groups-matched-at-baseline | reproduced | smallest p 0.2335; 22 of 22 means fit |
| ws-diet-score-below-norm | reproduced | 0.72 s.d. |
| table2-breakfast-energy-higher | reproduced | Group F = 227.7 |
| table2-breakfast-volume-same | reproduced | all p ≥ 0.227 |
| glucose-rises-across-breakfast | reproduced | +1.84 mmol/l |
| table2-glucose-change-same | reproduced | all p ≥ 0.150 |
| hunger-fullness-thirst-change-across-breakfast | reproduced | all p < 0.001 |
| table2-hunger-fullness-thirst-change-same | **not reproduced** | fullness differs by day, p = 0.020 |
| table2-breakfast-evaluations-same | reproduced | all p ≥ 0.16 |
| mood-arousal-no-group-differences | **not reproduced** | alertness Day by Group, p = 0.047 (marginal) |
| anthropometrics-stable-across-days | blocked | no Day 8 or Day 29 values |
| compliance-with-intervention | blocked | no such columns |
| table2-diary-intake | reproduced | energy p = 0.019 (paper 0.003) |
| table2-diary-macronutrients | reproduced | protein p = 0.0086, fat p = 0.00024 |
| wl-rating-type-main-effect | reproduced | F = 78.01 (paper 78.01) |
| wl-three-way-interaction | reproduced | F = 3.555 (paper 3.56) |
| wl-no-other-effects | reproduced | smallest p 0.155 |
| fig1ef-wanting-liking-interaction | reproduced | F = 5.80 (paper 5.81) |
| wl-other-pairs-no-interaction | reproduced | p = 0.196 and 0.131 |
| fig1f-ws-group-day1-vs-day8 | reproduced | F = 6.59 (paper 6.59) |
| fig1e-controls-unchanged | reproduced | p = 0.377 |
| fig1ef-day8-group-difference | reproduced | F = 8.11 (paper 8.11) |
| day1-no-group-difference | reproduced | p = 0.763 |
| ws-group-day8-equivalent-decline | **not reproduced** | 27.5 against 18.9, p = 0.0042 |
| prebreakfast-lower-ratings-ws | blocked | no pre-breakfast ratings |
| prebreakfast-no-group-interactions | blocked | no pre-breakfast ratings |
| energy-covariate-enlarges-effects | reproduced | larger under every reading |
| table3-hvlt-day8-retention | reproduced | F = 4.72, p = 0.032 |
| digit-span-day8-same | reproduced | p = 0.225 |
| table3-hvlt-day29-retention-same | reproduced | p = 0.363 |
| digit-span-day29-same | reproduced | p = 0.409 |
| table3-hvlt-scores | blocked | no trial scores |
| memory-and-craving-questionnaires-same | blocked | no such columns |
| appetitive-control-score | reproduced | 9.46 and -3.49 |
| hvlt-appetitive-correlation-all | reproduced | rho = 0.249 |
| fig2b-correlation-ws-group | reproduced | rho = 0.458 |
| fig2a-no-correlation-controls | reproduced | rho = 0.0095 |
| correlations-differ-between-groups | reproduced | Z = 2.42 or 2.35 |

The third failure is a sentence in the Discussion that the paper's own Results contradict. None of the three bears on the paper's main findings.

## 2. Dataset, assumptions and questions

**Data problems**
- **Missing measures (major):** the workbook has no raw pre- and post-breakfast ratings, HVLT trials, later body measurements, compliance data or questionnaires.
- **Labels (minor):** no column is described, change scores run in different directions, and Day 8 thirst carries the Day 1 name.
- **Suspect values (minor):**
  - Subject 80 has a digit span of 0 on all three days.
  - Subject 69 has an impossible activity value.
  - Subject 78 may have exchanged ratings on Day 8.
- **Mismatches with the paper (minor):** diary energy means differ from Table 2, and 30 of 105 participants fall outside an inclusion criterion on Day 1 values.

**Paper problems**
- Table 2's breakfast evaluations for the WS-diet group match the data only without subject 7. I found this by a search made after seeing the mismatch.
- The appetitive control score is described in the order that gives the opposite sign to the printed means.
- One confidence bound in Table 1 has two digits exchanged.

**Assumptions:** no outcome rests on one, because all readings that could be run agreed or the criterion settled the choice.

**Questions for the paper's authors:**
- How was HVLT retention computed?
- What was bootstrapped in the ANCOVAs, and how?
- Which day's energy intake was the covariate, and in which analyses?
- Which tests were used for mood and arousal, and for fullness across days?

**Questions to a reader:** none.

## 3. Protocol points

1. **Statistics that contradict the text.** No finding kind fits a paper whose stated result disagrees with its own deposited data. I used `other`, about the paper.
2. **Marginal absence claims.** One of eight uncorrected tests at p = 0.047 forces "not reproduced". I followed the criterion and called it weak evidence in the notes.
3. **Partly testable value tables.** The protocol does not say what to do when 2 of 22 expected values can be computed. I blocked the claim and reported the two values.
4. **Open details that change nothing.** It is unclear whether these need a `methods_unavailable` finding. I recorded one combined finding.
5. **Bootstrap seeds.** The five-seed rule asks for the range of the measured value, but here only the interval varies. I gave the range of the interval bounds.
6. **Severity of a wrong session label.** The table lists data under the wrong session as `critical`, but here the column's position shows the error. I rated it `minor`.
7. **README out of step.** It says the example records and protocol files come from a separate repository, while the prompt treats them as local. They were present, so I used them.

## 4. Runtime and failures

The notebook runs in 25 s, and the whole attempt took from 05:10 to 05:21 UTC. No analysis or entry check failed. While viewing the example files, a few commands failed because the shell was in another folder, and I re-ran them.

## End of run

36 turns, 11 minutes, $2.99 at API prices, result: success.
