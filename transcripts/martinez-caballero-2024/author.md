# martinez-caballero-2024 · author · run 52114288083

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper claims entries attempts docs docs/archives tools targets 2>/dev/null; wc docs/protocol.md README.md docs/design.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (84.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/446cf42c-956c-44b0-afe4-211c374bcd6a/tool-results/bw411v2sv.txt

Preview (first 2KB):
Sun Dec 27 13:31:51 UTC 2026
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
cat claims/martinez-caballero-2024.yaml; cat docs/archives/zenodo.md
```

```
<persisted-output>
Output too large (45.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/446cf42c-956c-44b0-afe4-211c374bcd6a/tool-results/bf5izv9iv.txt

Preview (first 2KB):
# Claims for Martinez-Caballero et al. (2024), Pharmaceuticals 17, 1203, doi:10.3390/ph17091203.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC11435249, open access JATS, flattened
# to text): main text, Methods, figure legends and Tables 1 to 3. No PDF was supplied, so the figures
# were seen only through their legends, and group means drawn as bars (Figures 1 to 4) are not
# recorded here.
# NOT READ: the supplement, which is one figure (Figure S1, object recognition test), cited but not
# supplied. The one claim it illustrates (ort-no-effect) is stated in the Results and its test is in
# the Methods, so it is written from those. The paper links no code (analysis in SPSS 29.0.2.0).
# No dataset file was opened; only the archive's title and description were read.
#
# Data the paper used: 44 male C57BL/6 mice, defeated by 17 male OF1 residents, in four groups by
# treatment (Methods 4.4).
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/martinez-caballero-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for Martinez-Caballero et al. (2024), Pharmaceuticals 17, 1203, doi:10.3390/ph17091203.
2	#
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-27, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC11435249, open access JATS, flattened
7	# to text): main text, Methods, figure legends and Tables 1 to 3. No PDF was supplied, so the figures
8	# were seen only through their legends, and group means drawn as bars (Figures 1 to 4) are not
9	# recorded here.
10	# NOT READ: the supplement, which is one figure (Figure S1, object recognition test), cited but not
11	# supplied. The one claim it illustrates (ort-no-effect) is stated in the Results and its test is in
12	# the Methods, so it is written from those. The paper links no code (analysis in SPSS 29.0.2.0).
13	# No dataset file was opened; only the archive's title and description were read.
14	#
15	# Data the paper used: 44 male C57BL/6 mice, defeated by 17 male OF1 residents, in four groups by
16	# treatment (Methods 4.4).
17	#   Control      vehicle, no stress (empty cage)
18	#   vehicle + SD vehicle 90 min before each defeat, n = 10 (Table 1)
19	#   7-NI7 + SD   7-nitroindazole 7.25 mg/kg 90 min before each defeat, n = 12 (Table 1, whose legend
20	#                prints the dose as 7.5)
[... 779 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/zenodo.md"
}
```

```
1	# Zenodo
2	
3	- **Datasets.** A record on Zenodo (`zenodo.org`), CERN's general-purpose
4	  repository, named by its record id: `https://zenodo.org/records/3924718`,
5	  DOI `10.5281/zenodo.3924718`, is `ZENODO:3924718`, in folders
6	  `zenodo-3924718`. Zenodo holds every GitHub release archived through its
7	  integration, posters and slides as well as data, so the registry's list,
8	  `targets/zenodo.json`, is built from chosen record ids by
9	  `tools/build_zenodo_targets.py`, which reads each record's metadata, files
10	  and versions from Zenodo's public REST API and keeps records whose
11	  `resource_type` is a dataset. The papers are the record's related
12	  identifiers marked `isSupplementTo`, `isDescribedBy` or `isCitedBy` that
13	  are journal articles or preprints; otherwise give the paper's DOI to the
14	  builder (`<record id>=<paper DOI>`), from the paper's data statement.
15	  Related identifiers marked `isSupplementTo` a GitHub repository are listed
16	  under `code`.
17	- **Versions.** Each version of a deposit is a record of its own, with its
18	  own id and DOI, and a deposit's concept record (`conceptrecid`, with its
19	  concept DOI) resolves to the latest version. A record id therefore pins a
20	  version, and `published_version` is the record id. The target list also
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 papers/author-notes questions 2>/dev/null | head -60; cat papers/datasets/martinez-caballero-2024.yaml; wc paper/*; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; ls executed; python - <<'E'
import json
t=json.load(open('targets/zenodo.json'))
def w(o):
    if isinstance(o,dict):
        if '23646193' in json.dumps(o) and not any(isinstance(v,(list,dict)) and '23646193' in json.dumps(v) and len(json.dumps(v))>20000 for v in o.values()): print(json.dumps(o,indent=1,ensure_ascii=False)); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(t)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-400 | head -330; python tools/entry.py -h; python -c "import nbformat; print(nbformat.__version__)"; which uv
```

**Agent calls Bash**

```bash
cat paper/*.txt paper/*.md 2>/dev/null | cut -c1-6000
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
[... 379 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n '^#' *.txt; awk '/^## 2/{p=1} /^## 3/{p=0} p' *.txt | cut -c1-5000
```

```
11:## 1. Introduction
23:## 2. Results
25:## 2.1. Behavioural Analysis during Episodes of Defeat
29:## 2.2. Role of 7-NI in the Short-Term Effects of ISD
39:## 2.3. Role of 7-NI in the Long-Term Effects of ISD
43:## 2.4. Correlations between Behavioural Measurements
47:## 3. Discussion
67:## 4. Materials and Methods
69:## 4.1. Subjects
73:## 4.2. Drugs
77:## 4.3. Experimental Protocols
79:## 4.3.1. Intermittent Social Defeat (ISD)
83:## 4.3.2. Elevated Plus Maze (EPM)
87:## 4.3.3. Social Interaction Test
91:## 4.3.4. Object Recognition Test (ORT)
95:## 4.3.5. Tail Suspension Test (TST)
99:## 4.3.6. Conditioned Place Preference (CPP)
103:## 4.4. Experimental Design
107:## 4.5. Statistical Analyses
1271:## Supplementary Materials
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk '/^## 3/{p=1} /^## 5/{p=0} p' *.txt
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/446cf42c-956c-44b0-afe4-211c374bcd6a/tool-results/bxnpibd46.txt

Preview (first 2KB):
/bin/bash: line 1: cd: paper: No such file or directory
## 3. Discussion

The results of the present study indicate that administration of the selective nNOS inhibitor 7-NI does not modify the short-term behavioural effects of ISD, such as the presence of anxiety-like symptoms in the EPM, the deficit of social interaction and hyperreactivity in a stressful situation (TST). In contrast, 7-NI is able to prevent the increase in latency of immobility in the TST that we observed in defeated mice . More importantly, administration of 7-NI before each experience of defeat during late-adolescence prevents ISD-induced potentiation of the rewarding properties of cocaine in adulthood.

Administration of 7-NI did not induce effects on the behaviour of mice during social defeat episodes, with the exception of a decrease in the latency when avoiding or fleeing the opponent (which consequently showed lower levels of threat) observed in mice treated with the dose of 12.5 mg/kg. Although this behavioural trait of mice treated with the high dose of 7-NI could be interpreted as a more active coping strategy (which could reduce the short-term negative consequences of social defeat, such as anxiety- or depression-like symptoms), this idea is not supported by the results observed. There are no differences between groups of defeated mice regarding other behaviours frequently associated with active coping, such as higher time spent in avoidance/fleeing or lower time spent in defence/submission. In addition, mice of all groups exposed to ISD (irrespective of the treatment with vehicle or any dose of 7-NI) showed a similar behavioural response in every test performed shortly after the last episode of defeat (EPM, social interaction, TST and object recognition).

[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python -I - <<'E'
import urllib.request,hashlib,io,zipfile,re
b='https://zenodo.org/api/records/23646193/files/%s/content'
g=lambda k: urllib.request.urlopen(b%k).read()
d=g('data.csv'); print(hashlib.md5(d).hexdigest()); print(d.decode('latin-1'))
r=g('readme.odt'); print(hashlib.md5(r).hexdigest())
x=zipfile.ZipFile(io.BytesIO(r)).read('content.xml').decode()
print(re.sub('<[^>]+>','',re.sub('</text:(p|h)>','\n',x)))
E
```

```
9fb8db7152b61ff2d6d557387121b02e
ï»¿GROUP;ISI;DIPS;LDIPS;TOA;LOA;EOA;PTOA;PEOA;TOTALE;TIMMO;LIMMO;TGR;LGR;FGR;PREC;POSTC;CPPSCORE;DI;THREAT1;LTHREAT1;ATTACK1;LATTACK1;AVOI1;LAVOI1;SUBM1;LSUBM1;THREAT4;LTHREAT4;ATTACK4;LATTACK4;AVOI4;LAVOI4;SUMB4;LSUMB4
1;,49112759;25;16;72,43;7,5;8;35,66574749;40;20;142,15;56,9;47,64;15,2;10; ; ; ;10,46411069; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,52623512;29;12;46,99;69,5;5;22,31138123;35,71428571;14;113,15;24,6;110,71;6,8;15; ; ; ;39,37240971; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,47733905;34;4;94,33;31,2;11;49,20196119;44;25;119,21;44,8;75,13;30,3;9;456,7;475,6;18,9;24,42510876; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,41158364;31;31;137,57;4,6;8;64,41146175;47,05882353;17;139,71;77,8;109,97;15,9;16;323,3;307,4;-15,9;-1,8133333; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,4819125;21;19;62,7;26,2;7;33,39013739;43,75;16;140,82;60;85,4;2;22;378;360;-18;18,8547486; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,45878921;32;15;65,58;5,1;7;39,84204131;38,88888889;18;160,08;49,9;86,3;,8;26;264,3;342,4;78,1;15,9695817; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,56908914;23;4;81,42;2,4;13;47,32620321;54,16666667;24;142,39;68,7;71,2;11,2;18;438,1;363,7;-74,4;58,677686; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,46314088;26;1;86,78;2,1;7;51,11320532;43,75;16;127,44;90,5;58,1;3,3;15;400,7;351,2;-49,5;46,96969697; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,51344976;40;1;81,26;3,3;9;45,78286101;45;20;138,96;56,5;24,03;21,6;8;336,6;399,7;63,1;48,32535885; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
1;,5023184;30;8;84,24;3,4;8;54,30984463;47,05882353;17;171,98;70,4;26,9;29,6;9;428,7;276,7;-152;44,74708171; ; ; ; ; ; ; ; ; ; ; ; ; ; ; ; 
2;,11215863;38;6;51,55;49,9;6;26,14097363;25;24;81,83;85,8;118,2;1,9;17;306,9;465,3;158,4;19,43371943;19,87;0;54,67;,3;117,02;,5;21,68;6,2;6,86;10,3;12,75;13,8;178,05;14,6;17,77;4,6
2;,39226801;45;3;106,95;27;11;54,19031212;45,83333333;24;123,05;67,3;72,9;98,9;11;434,3;502,7;68,4;-10,7047279;27,71;1;52,77;10,1;73,53;10,3;20,94;5,1;5,56;17,8;84,47;8,4;123,75;6,6;17,13;103,8
2;,24112398;20;6
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '47,125p' paper/*.txt | cut -c1-4500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '107,1290p' paper/*.txt | awk 'NF' | paste -sd'|' | fold -w 6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  date -u; python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:6]+n['cells'][-3:]:
    print('-----',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
head -40 entries/fouke-2025/omr.py; cat questions/README.md; python -c "import scipy,pandas,statsmodels" ; sed -n 330,420p attempts/fouke-2025-01.yaml | cut -c1-200
```

```
Sun Dec 27 13:32:13 UTC 2026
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
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import os; print(os.listdir('schemas'))
print(json.dumps(s,indent=0)[:14000])
E
```

```
['paper-match.schema.json', 'entry.schema.json', 'record.schema.json', 'attempt.schema.json', 'claims.schema.json']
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
[... 597 more lines not kept]
```

**Agent**

The data are one small table (44 mice, 35 columns) that appears to cover every claim. Next I'll read the detailed Methods and set up an exploratory environment.

**Agent calls Bash**

```bash
sed -n '55,105p' paper/*.txt | awk 'NF'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
uv venv -q $TMPDIR/v && uv pip install -q -p $TMPDIR/v/bin/python numpy pandas scipy matplotlib fsspec aiohttp requests odfpy && echo ok; echo $TMPDIR; cat tools/requirements*.txt 2>/dev/null | head; ls entries | grep zenodo; grep -l "zenodo:" entries/*/entry.yaml | tail -2
```

```
ok
/tmp/claude-1001
entries/powell-2021/entry.yaml
entries/uhlmann-2020/entry.yaml
```

**Agent**

The pre-conditioning exclusion rule looks like it matters, and one mouse's grooming values look like the mean of the four rows above. I'm writing the helper now and will test both.

**Agent calls Bash**

```bash
mkdir -p entries/martinez-caballero-2024; cat > entries/martinez-caballero-2024/isd.py <<'E'
"""Loading and tests for the intermittent social defeat data of Zenodo record 23646193.

Martinez-Caballero et al. (2024), Pharmaceuticals 17, 1203, doi:10.3390/ph17091203.

The record holds one table, data.csv (one row per mouse, semicolon separated, decimal commas), and
readme.odt, which names its columns. Both are read into memory from the archive and checked against
the MD5 the record lists.

Where the methods come from:

- One-way ANOVA between four groups, mixed ANOVA of treatment by days, Welch's ANOVA in place of the
  classic one when variances are unequal by Levene's test, Bonferroni post-hoc comparisons, and
  Pearson correlations: Methods 4.5, as the claims' criteria give them.
- Type III sums of squares and post-hoc comparisons with the ANOVA's pooled error: SPSS's defaults,
  as the criteria say (the paper used SPSS 29.0.2.0, Methods 4.5).
- Families of the Bonferroni correction: the readings (a) and (b) each criterion names.
- The 33% to 66% rule of place preference: Methods 4.3.6. The session is 15 min (900 s) there. The
  record holds the time in the drug-paired compartment only, so the rule can be applied to that
  compartment alone.
"""

from __future__ import annotations

import hashlib
import io
import re
import zipfile
from itertools import combinations

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

RECORD = "23646193"  # zenodo:23646193/23646193, DOI 10.5281/zenodo.23646193
URL = f"https://zenodo.org/api/records/{RECORD}/files/{{key}}/content"
MD5 = {"data.csv": "9fb8db7152b61ff2d6d557387121b02e",
       "readme.odt": "facae6b96cf435fbff7528253c4be78b"}

GROUPS = {1: "Control", 2: "Vehicle+SD", 3: "7-NI7+SD", 4: "7-NI12+SD"}  # readme.odt
ORDER = list(GROUPS.values())
DEFEATED = ORDER[1:]
SESSION_S = 900.0  # Methods 4.3.6: 15 min


def read_file(key):
    """One file of the record, in memory, checked against its listed MD5."""
    with fsspec.open(URL.format(key=key), block_size=2**20) as f:
        content = f.read()
    digest = hashlib.md5(content).hexdigest()
    if digest != MD5[key]:
        raise ValueError(f"{key}: MD5 {digest} is not the record's {MD5[key]}")
    return content


def load():
    """The table as deposited, one row per mouse; `row` is the row within the group, from 1."""
    df = pd.read_csv(io.BytesIO(read_file("data.csv")), sep=";", decimal=",", encoding="utf-8-sig",
                     na_values=[" "])
    df.insert(1, "group", pd.Categorical(df.GROUP.map(GROUPS), categories=ORDER))
    df.insert(2, "row", df.groupby("GROUP").cumcount() + 1)
    return df


def readme_text():
    """The text of readme.odt, one paragraph per line."""
    xml = zipfile.ZipFile(io.BytesIO(read_file("readme.odt"))).read("content.xml").decode()
    return re.sub(r"<[^>]+>", "", re.sub(r"</text:(p|h)>", "\n", xml)).strip()


def in_33_66(df):
    """Mice whose pre-conditioning time in the drug-paired compartment is 33% to 66% of the session."""
    share = df.PREC / SESSION_S
    return share.between(0.33, 0.66)


def describe(df, column):
    """n, mean, SD and SEM by group."""
    g = df.dropna(subset=[column]).groupby("group", observed=True)[column]
    return pd.DataFrame({"n": g.size(), "mean": g.mean(), "sd": g.std(), "sem": g.sem()})


def _samples(df, column):
    d = df.dropna(subset=[column])
    return {g: d.loc[d.group == g, column].to_numpy() for g in ORDER if (d.group == g).any()}


def anova(df, column):
    """Classic one-way ANOVA: F, degrees of freedom, p, and the pooled error (mse)."""
    s = _samples(df, column)
    n, k = sum(map(len, s.values())), len(s)
    F, p = stats.f_oneway(*s.values())
    sse = sum(((x - x.mean()) ** 2).sum() for x in s.values())
    return {"F": F, "df1": k - 1, "df2": n - k, "p": p, "mse": sse / (n - k)}


def welch(df, column):
    """Welch's one-way ANOVA (Welch 1951)."""
    s = list(_samples(df, column).values())
    k = len(s)
    n = np.array([len(x) for x in s])
    m = np.array([x.mean() for x in s])
    w = n / np.array([x.var(ddof=1) for x in s])
    centre = (w * m).sum() / w.sum()
    lam = (((1 - w / w.sum()) ** 2) / (n - 1)).sum()
    F = ((w * (m - centre) ** 2).sum() / (k - 1)) / (1 + 2 * (k - 2) / (k**2 - 1) * lam)
    df2 = (k**2 - 1) / (3 * lam)
    return {"F": F, "df1": k - 1, "df2": df2, "p": stats.f.sf(F, k - 1, df2)}


def levene(df, column, center="mean"):
    """p of Levene's test, centred on the group mean (SPSS's first output) or median."""
    return stats.levene(*_samples(df, column).values(), center=center).pvalue


def posthoc(df, column, reference):
    """All pairs, pooled-error t, with p uncorrected, for (a) every pair and (b) pairs with `reference`.

    `diff` is the first group's mean minus the second's; pairs with `reference` have it second.
    `p_b` is given only for the pairs of family (b).
    """
    a, s = anova(df, column), _samples(df, column)
    pairs = [(y, x) if x == reference else (x, y) for x, y in combinations(s, 2)]
    rows = []
    for x, y in pairs:
        diff = s[x].mean() - s[y].mean()
        t = diff / np.sqrt(a["mse"] * (1 / len(s[x]) + 1 / len(s[y])))
        p = 2 * stats.t.sf(abs(t), a["df2"])
        rows.append({"pair": f"{x} - {y}", "diff": diff, "t": t, "p_unc": p,
                     "p_a": min(1, p * len(pairs)),
                     "p_b": min(1, p * (len(s) - 1)) if y == reference else np.nan})
    return pd.DataFrame(rows).set_index("pair")


def mixed(df, first, second):
    """Mixed ANOVA, treatment between mice and two days within mice, type III sums of squares.

    With two days the treatment effect is the one-way ANOVA of each mouse's mean, the interaction
    the one-way ANOVA of its difference (second - first), and the days effect the test that the
    unweighted mean over groups of that difference is zero. Mice need both values.
    Returns the table, and the data with columns `mean` and `diff`.
    """
    d = df.dropna(subset=[first, second]).copy()
    d["mean"], d["diff"] = (d[first] + d[second]) / 2, d[second] - d[first]
    between, inter = anova(d, "mean"), anova(d, "diff")
    s = list(_samples(d, "diff").values())
    k = len(s)
    est = np.mean([x.mean() for x in s])
    F = est**2 / (inter["mse"] * sum(1 / len(x) for x in s) / k**2)
    rows = {"days": {"F": F, "df1": 1, "df2": inter["df2"], "p": stats.f.sf(F, 1, inter["df2"])},
            "treatment": between, "days x treatment": inter}
    return pd.DataFrame(rows).T[["F", "df1", "df2", "p"]], d


def within_group_change(d):
    """Change (second - first) in each group of `mixed`'s data, under the three readings of the
    criterion of fig4a-cpp-only-vehicle-defeated: (a) the ANOVA's pooled within-mouse error, (b) the
    same times the number of groups, (c) a paired t-test times the number of groups."""
    mse, s = anova(d, "diff"), _samples(d, "diff")
    rows = {}
    for g, x in s.items():
        t = x.mean() / np.sqrt(mse["mse"] / len(x))
        p = 2 * stats.t.sf(abs(t), mse["df2"])
        rows[g] = {"n": len(x), "change": x.mean(), "p_a": p, "p_b": min(1, p * len(s)),
                   "p_c": min(1, stats.ttest_1samp(x, 0).pvalue * len(s))}
    return pd.DataFrame(rows).T


def correlate(df, x, y):
    """Pearson correlation over the mice with both values: r, p, n, and Spearman's for comparison."""
    d = df[[x, y]].dropna()
    r, p = stats.pearsonr(d[x], d[y])
    rho, p_rho = stats.spearmanr(d[x], d[y])
    return {"x": x, "y": y, "n": len(d), "r": r, "p": p, "spearman": rho, "p_spearman": p_rho}


def correlations(df, pairs):
    """`correlate` for a list of column pairs."""
    return pd.DataFrame([correlate(df, x, y) for x, y in pairs])
E
cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import isd,pandas as pd,numpy as np
from itertools import combinations
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',500)
df=isd.load(); print(df.dtypes.value_counts(), df.groupby('group',observed=True).count().T)
print((df.POSTC-df.PREC-df.CPPSCORE).abs().max(), (100*df.EOA/df.TOTALE-df.PEOA).abs().max())
# implied closed time
print('closed+open',(df.TOA/df.PTOA*100).describe())
for a in [c for c in df if c.endswith(('1','4')) and c.startswith(('LT','LA','LS'))]: print(a, df[a].max(), (df[a]==0).sum(), end='; ')
print()
for c in ['TOA','EOA','PTOA','PEOA','ISI','TIMMO','LIMMO','LOA','TOTALE','DI','CPPSCORE','DIPS','LDIPS','TGR','LGR','FGR']:
    a=isd.anova(df,c);w=isd.welch(df,c);print('\n==',c,{k:round(v,5) for k,v in a.items()},'welch',round(w['F'],3),round(w['p'],4),'lev',round(isd.levene(df,c),4),round(isd.levene(df,c,'median'),4))
    print(isd.describe(df,c).round(3)); print(isd.posthoc(df,c,'Vehicle+SD' if c=='LIMMO' else 'Control').round(4))
sd=df[df.GROUP>1]
for b in ['THREAT','LTHREAT','ATTACK','LATTACK','AVOI','LAVOI','SUBM','LSUBM']:
    b4=b.replace('SUBM','SUMB')+'4'
    t,d=isd.mixed(sd,b+'1',b4); print('\n##',b); print(t.round(4)); print(pd.concat([isd.describe(sd,b+'1'),isd.describe(sd,b4)],axis=1).round(2)); print(isd.posthoc(d,'mean','Vehicle+SD').round(4))
    for c in (b+'1',b4): print(c,isd.welch(sd,c),'lev',isd.levene(sd,c),isd.levene(sd,c,'median'),'classic',isd.anova(sd,c)['p'])
for nm,s in (('all',df),('rule',df[isd.in_33_66(df)])):
    print('\nCPP',nm); t,d=isd.mixed(s,'PREC','POSTC'); print(t.round(4)); print(isd.within_group_change(d).round(5)); print(isd.describe(d,'CPPSCORE')); print(isd.posthoc(d,'CPPSCORE','Control').round(4)); print(isd.correlations(s[s.GROUP>1],[('CPPSCORE','SUMB4'),('CPPSCORE','LOA')])); print(isd.correlations(s,[('CPPSCORE','LOA')]))
print(df[~isd.in_33_66(df)&df.PREC.notna()][['group','row','PREC','POSTC']])
E1=['TOA','PTOA','EOA','PEOA']
P=[(a,b) for a in ['TOA','PTOA'] for b in ['ATTACK4','AVOI4','SUMB4']]+[('ISI','THREAT1'),('ISI','ATTACK4'),('TIMMO','SUMB4'),('TIMMO','ISI'),('EOA','ISI')]+list(combinations(E1,2))+[('AVOI4','SUMB4'),('THREAT4','SUMB4'),('LATTACK1','LAVOI1'),('LTHREAT1','LATTACK1')]
print(isd.correlations(sd,P).round(4)); print(isd.correlations(df,P).round(4))
num=[c for c in df if c not in('GROUP','group','row')]
for g in range(1,5):
    s=df[df.GROUP==g]
    for c in num:
        v=s[c].to_numpy()
        for i in range(len(v)):
            for a in range(len(v)):
                for b in range(a+3,len(v)+1):
                    if a<=i<b: continue
                    m=np.mean(v[a:b])
                    if abs(m-v[i])<1e-6: print('mean value',g,c,'row',i+1,v[i],'mean of rows',a+1,b)
C=df[num]
for i,j in combinations(range(44),2):
    e=(C.iloc[i]==C.iloc[j]).sum()
    if e>3: print('dup',i,j,e)
E
$TMPDIR/v/bin/python $TMPDIR/x.py entries/martinez-caballero-2024 > $TMPDIR/out.txt 2>&1; wc $TMPDIR/out.txt; head -c 24000 $TMPDIR/out.txt
```

**Agent calls Bash**

```bash
tail -c +24001 $TMPDIR/out.txt
```

```
681  4890 37553 /tmp/claude-1001/out.txt
float64     30
int64        6
category     1
Name: count, dtype: int64 group     Control  Vehicle+SD  7-NI7+SD  7-NI12+SD
GROUP          10          10        12         12
row            10          10        12         12
ISI            10          10        12         12
DIPS           10          10        12         12
LDIPS          10          10        12         12
TOA            10          10        12         12
LOA            10          10        12         12
EOA            10          10        12         12
PTOA           10          10        12         12
PEOA           10          10        12         12
TOTALE         10          10        12         12
TIMMO          10          10        12         12
LIMMO          10          10        12         12
TGR            10          10        12         12
LGR            10          10        12         12
[... 406 more lines not kept]
```

```
.73
7-NI12+SD   12  14.27  14.35  4.14  12  17.54  11.22  3.24
                          diff       t   p_unc     p_a     p_b
pair                                                          
7-NI7+SD - Vehicle+SD  -5.8025 -1.6456  0.1100  0.3299  0.2199
7-NI12+SD - Vehicle+SD -2.3479 -0.6659  0.5104  1.0000  1.0000
7-NI7+SD - 7-NI12+SD   -3.4546 -1.0275  0.3121  0.9364     NaN
SUBM1 {'F': np.float64(1.3774077473032675), 'df1': 2, 'df2': np.float64(19.46653504746002), 'p': np.float64(0.27574923556250674)} lev 0.2049268809621306 0.3867985129860271 classic 0.3959445419300124
SUMB4 {'F': np.float64(0.363543346183807), 'df1': 2, 'df2': np.float64(19.312334476259906), 'p': np.float64(0.6998656337636646)} lev 0.7046911298702331 0.9436157055537606 classic 0.6372835825688927

## LSUBM
                       F  df1   df2       p
days              0.4888  1.0  31.0  0.4897
treatment         0.0927  2.0  31.0  0.9117
days x treatment  1.4414  2.0  31.0  0.2520
             n   mean     sd    sem   n   mean      sd    sem
group                                                        
Vehicle+SD  10  40.71  51.51  16.29  10  73.20  104.47  33.04
7-NI7+SD    12  74.67  89.94  25.96  12  37.86   42.48  12.26
7-NI12+SD   12  65.84  87.98  25.40  12  31.75   39.89  11.52
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/martinez-caballero-2024/isd.py <<'E'


def games_howell(df, column, reference):
    """Games-Howell comparisons with `reference` (separate variances, studentized range over all
    groups). Not named by the paper: a variant, to compare with the levels it prints."""
    s = _samples(df, column)
    y, rows = s[reference], {}
    for g, x in s.items():
        if g == reference:
            continue
        a, b = x.var(ddof=1) / len(x), y.var(ddof=1) / len(y)
        t = (x.mean() - y.mean()) / np.sqrt(a + b)
        dof = (a + b) ** 2 / (a**2 / (len(x) - 1) + b**2 / (len(y) - 1))
        rows[g] = stats.studentized_range.sf(abs(t) * np.sqrt(2), len(s), dof)
    return pd.Series(rows)
E
cat > $TMPDIR/y.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]); import isd,pandas as pd,numpy as np
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',500)
df=isd.load(); df['Q']=100*df.EOA/df.TOTALE
print(df.loc[(df.Q-df.PEOA).abs()>.01,['group','row','TOA','EOA','PTOA','PEOA','TOTALE','Q']])
df['impliedE']=df.EOA/df.PEOA*100
print(df.loc[(df.Q-df.PEOA).abs()>.01,'impliedE'])
print(isd.anova(df,'Q'),isd.levene(df,'Q'));print(isd.describe(df,'Q'));print(isd.posthoc(df,'Q','Control').round(4))
for i in df.index[(df.Q-df.PEOA).abs()>.01]:
    e=df.copy(); e.loc[i,'PEOA']=e.loc[i,'Q']; print(i,isd.anova(e,'PEOA')['F'])
for c in ['EOA','PEOA','Q','TOA','PTOA','ISI','TIMMO','CPPSCORE']: print(c,isd.games_howell(df,c,'Control').round(5).to_dict())
print('LIMMO',isd.games_howell(df,'LIMMO','Vehicle+SD').round(5).to_dict())
sd=df[df.GROUP>1]; print(isd.correlations(sd,[(a,'Q') for a in ['TOA','PTOA','EOA','ATTACK4','ATTACK1']]+[('PEOA','ATTACK4')]))
a,b=[df[df.GROUP==g] for g in (3,4)]
print(a.LDIPS.tolist(),b.LDIPS.tolist())
num=[c for c in df if c not in('GROUP','group','row','Q')]
for x,y in((1,2),(3,4)):
  X,Y=[df[df.GROUP==g] for g in (x,y)]
  print({c:int((X[c].values==Y[c].values).sum()) for c in num if (X[c].values==Y[c].values).sum()>2})
print(df.loc[(df[['THREAT4','LTHREAT4']]==0).any(axis=1)|(df[['SUBM1','SUMB4','THREAT1']]==0).any(axis=1),['group','row','THREAT1','LTHREAT1','SUBM1','LSUBM1','THREAT4','LTHREAT4','SUMB4','LSUMB4','ATTACK4','LATTACK4']])
print(sd[['ATTACK1','AVOI1','SUBM1','ATTACK4','AVOI4','SUMB4']].describe(), (sd.AVOI1+sd.SUBM1).max(),(sd.AVOI4+sd.SUMB4).max())
# drop the long latency mouse
o=sd[~((sd.GROUP==2)&(sd.row==10))]
t,d=isd.mixed(o,'LAVOI1','LAVOI4');print(t,isd.posthoc(d,'mean','Vehicle+SD')); print(isd.correlations(o,[('LATTACK1','LAVOI1'),('LTHREAT1','LATTACK1')]))
E
$TMPDIR/v/bin/python $TMPDIR/y.py entries/martinez-caballero-2024
```

```
group  row    TOA  EOA       PTOA       PEOA  TOTALE          Q
16  Vehicle+SD    7  30.41    3  34.038505  42.857143      16  18.750000
23    7-NI7+SD    4  80.44   12  42.979269  40.000000      21  57.142857
16     7.0
23    30.0
Name: impliedE, dtype: float64
{'F': np.float64(4.621969411006693), 'df1': 3, 'df2': 40, 'p': np.float64(0.0072194359283391605), 'mse': np.float64(145.51300211047936)} 0.0063838671336702004
             n       mean         sd       sem
group                                         
Control     10  43.938749   5.098343  1.612238
Vehicle+SD  10  29.830882  10.992546  3.476148
7-NI7+SD    12  30.687683  17.512390  5.055392
7-NI12+SD   12  25.387079  10.115406  2.920066
                           diff       t   p_unc     p_a     p_b
pair                                                           
Vehicle+SD - Control   -14.1079 -2.6151  0.0125  0.0751  0.0376
7-NI7+SD - Control     -13.2511 -2.5655  0.0142  0.0849  0.0425
7-NI12+SD - Control    -18.5517 -3.5918  0.0009  0.0053  0.0027
Vehicle+SD - 7-NI7+SD   -0.8568 -0.1659  0.8691  1.0000     NaN
Vehicle+SD - 7-NI12+SD   4.4438  0.8604  0.3947  1.0000     NaN
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/23646193 | python -c "
import json,sys; r=json.load(sys.stdin); print(r['id'],r['conceptrecid'],r['metadata'].get('version'),r['metadata']['publication_date'],r['metadata']['relations']); print([(f['key'],f['size'],f['checksum']) for f in r['files']]); print(r['metadata'].get('related_identifiers'))"
curl -s "https://zenodo.org/api/records?q=conceptrecid:23646192&all_versions=true" | python -c "import json,sys; r=json.load(sys.stdin); print(r['hits']['total'],[h['id'] for h in r['hits']['hits']])"; head -c 1500 papers/author-notes/README* 2>/dev/null; ls papers/author-notes 2>/dev/null | grep -i martinez
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

Result: the fetched text is not kept.

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/0a86dd726cc7cefa84cc7ead6ab3060f/dataviz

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

**Agent**

Group names go on the x axis, so the figures need only one colour. Building the notebook now.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat as nbf, sys, hashlib
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip('\n')))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n'))
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(cid,quote,body,result,pre=''):
    md(f"### {cid}\n\n> {quote}\n\n{pre}")
    code(body,f"claim:{cid}")
    md(result)

md('''
# Reproducing Martinez-Caballero et al. (2024) from Zenodo record 23646193

**Paper.** Martinez-Caballero MA et al. (2024). Inhibition of Nitric Oxide Synthesis Prevents the
Effects of Intermittent Social Defeat on Cocaine-Induced Conditioned Place Preference in Male Mice.
*Pharmaceuticals* 17, 1203. [doi:10.3390/ph17091203](https://doi.org/10.3390/ph17091203). The claims
file was written from the version of record as served by Europe PMC (PMC11435249), without the
supplement (Figure S1).

**Dataset.** [Zenodo record 23646193](https://zenodo.org/records/23646193), DOI
10.5281/zenodo.23646193, published 2026-10-25. A Zenodo record id pins a version. This is the only
version of the deposit, and the paper, which offers its data on request, cites none.

| File read | MD5 |
|---|---|
| `data.csv` | 9fb8db7152b61ff2d6d557387121b02e |
| `readme.odt` | facae6b96cf435fbff7528253c4be78b |

**What it holds.** One row per mouse (44) and 35 columns, the group and 34 measures: every measure
the paper reports, and the hole-board and splash tests, which it does not report.

No random numbers are drawn in this notebook. Nothing comes from outside the record. Values
printed in the paper, used for comparison, are those of the claims file and of the paper's Table 1.

All 23 claims are tested; none is blocked.

| Claims | Status |
|---|---|
| defeat-threat-declines, defeat-threat-lower-7ni12, defeat-avoid-latency-shorter-7ni12, defeat-welch-latencies-ns, defeat-coping-times-no-difference | tested |
| fig1a-open-arm-entries, fig1b-open-arm-entries-percent, fig1c-open-arm-time, fig1d-open-arm-time-percent, epm-latency-total-entries-ns | tested |
| fig2-social-interaction, fig3a-tst-immobility, fig3b-tst-latency, short-term-7ni-no-rescue, ort-no-effect | tested |
| fig4b-cpp-score, cpp-score-7ni-vs-vehicle-ns, fig4a-cpp-time-anova, fig4a-cpp-only-vehicle-defeated | tested |
| table3-open-arm-time-defeat-behaviour, table3-isi-defeat-behaviour, table3-defence-immobility-cpp, table3-immobility-isi, cpp-open-arm-latency, table3-open-arm-entries-isi, table3-open-arm-measures-intercorrelated, table2-defeat-behaviours-correlated | tested |
'''.replace('All 23 claims','All NCLAIMS claims'))
code('''
from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import isd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
pd.set_option("display.float_format", lambda v: f"{v:.4g}")

df = isd.load()
sd = df[df.group != "Control"]      # the 34 defeated mice
cpp = df.dropna(subset=["CPPSCORE"])  # reading (i): every mouse with a CPP value
rule = cpp[isd.in_33_66(cpp)]         # reading (ii): those within 33% to 66% before conditioning
print(f"Zenodo record {isd.RECORD}: {len(df)} mice, {len(sd)} defeated, {len(cpp)} with a CPP value, "
      f"{len(rule)} of them within the 33% to 66% rule")


def show_anova(data, column):
    a, w = isd.anova(data, column), isd.welch(data, column)
    print(f"{column}: classic F({a['df1']},{a['df2']}) = {a['F']:.3f}, p = {a['p']:.4g}; "
          f"Welch F({w['df1']},{w['df2']:.1f}) = {w['F']:.3f}, p = {w['p']:.4g}; "
          f"Levene p = {isd.levene(data, column):.3g} (mean-centred), "
          f"{isd.levene(data, column, 'median'):.3g} (median-centred)")


def show_oneway(data, column, reference="Control"):
    show_anova(data, column)
    print(isd.describe(data, column).to_string())
    print(isd.posthoc(data, column, reference).to_string())


def dots(ax, data, column, label):
    """Every mouse as a dot, with the group mean as a bar."""
    groups = [g for g in isd.ORDER if (data.group == g).any()]
    for i, g in enumerate(groups):
        y = np.sort(data.loc[data.group == g, column].dropna().to_numpy())
        x = i + np.linspace(-0.18, 0.18, len(y))
        ax.scatter(x, y, s=28, color="#2a78d6", edgecolor="white", linewidth=0.8, zorder=2)
        ax.hlines(y.mean(), i - 0.3, i + 0.3, color="#222222", lw=2, zorder=3)
    ax.set_xticks(range(len(groups)), [g.replace("+", "\\n+ ") for g in groups], fontsize=8)
    ax.set_ylabel(label)
    ax.spines[["top", "right"]].set_visible(False)
''')
md('''
## Data check

Each check of the description against the values is stated under its output.
''')
code('''
print("Mice per group, and mice with a value, by block of measures:")
blocks = {"mice": "GROUP", "maze (TOA)": "TOA", "social interaction (ISI)": "ISI", "tail suspension (TIMMO)": "TIMMO",
          "object recognition (DI)": "DI", "place preference (CPPSCORE)": "CPPSCORE", "defeat 1 (THREAT1)": "THREAT1",
          "defeat 4 (THREAT4)": "THREAT4", "hole board (DIPS)": "DIPS", "splash (TGR)": "TGR"}
print(pd.DataFrame({k: df.groupby("group", observed=True)[c].count() for k, c in blocks.items()}).T.to_string())
measures = [c for c in df.columns if c not in ("GROUP", "group", "row")]
print(f"\\n{len(measures)} measures; range of each (times and latencies in seconds, as the paper gives them):")
print(df[measures].agg(["count", "min", "max"]).T.to_string())
print("\\nDuplicated rows:", int(df[measures].duplicated().sum()))
''','sanity')
code('''
print("CPPSCORE against POSTC - PREC, largest difference:", f"{(df.POSTC - df.PREC - df.CPPSCORE).abs().max():.2g} s")
closed_open = 100 * df.TOA / df.PTOA
print(f"Open plus closed arm time implied by TOA and PTOA: {closed_open.min():.1f} to {closed_open.max():.1f} s of a 300 s test")
print(f"TIMMO + LIMMO, largest: {(df.TIMMO + df.LIMMO).max():.1f} s of a 360 s test")
print(f"AVOI + SUBM, largest: {(sd.AVOI1 + sd.SUBM1).max():.1f} s (episode 1), {(sd.AVOI4 + sd.SUMB4).max():.1f} s (episode 4), of a 300 s confrontation")
# Paper, Table 1: means of the 24 cells (vehicle, 7-NI7, 7-NI12; episode 1 then 4), printed to two decimals
table1 = {"AVOI": "117.39 168.72 142.87 155.49 96.5 125.21", "LAVOI": "26.52 5.15 4.64 4.32 2.69 2.67",
          "SUBM": "15.64 20.86 9.5 15.39 14.27 17.54", "LSUBM": "40.71 73.2 74.67 37.86 65.84 31.75",
          "THREAT": "15.89 10.32 14.01 8.32 6.84 6.4", "LTHREAT": "23.48 43.56 15.26 25.39 22.46 41.32",
          "ATTACK": "40.96 36.47 35.1 29.09 31.18 26.04", "LATTACK": "22.28 6.98 3.78 3.73 2.67 4.6"}
rows = []
for name, text in table1.items():
    paper = [float(v) for v in text.split()]
    ours = [sd.loc[sd.group == g, name.replace("SUBM", "SUMB") + "4" if e == 4 else name + "1"].mean()
            for g in isd.DEFEATED for e in (1, 4)]
    rows.append([name, *ours, max(abs(a - b) for a, b in zip(ours, paper))])
print("\\nMeans of the defeat episodes, and the largest difference from the paper's Table 1:")
print(pd.DataFrame(rows, columns=["measure"] + [f"{g} {e}" for g in ("VEH", "NI7", "NI12") for e in (1, 4)] + ["max diff"]).to_string(index=False))
''','sanity')
md('''
The groups have 10, 10, 12 and 12 mice, as the paper implies. The CPP score is post-C minus pre-C
in every mouse. The times fit inside the lengths of the tests in Methods 4.3. All 48 group means of the
defeat episodes agree with Table 1 to its rounding, so the group codes and the defeat columns are
those of the paper. Four problems follow, each in a cell of its own.
''')
code('''
ni7, ni12 = (df.loc[df.group == g].reset_index(drop=True) for g in ("7-NI7+SD", "7-NI12+SD"))
print("LDIPS, 7-NI7+SD :", ni7.LDIPS.tolist())
print("LDIPS, 7-NI12+SD:", ni12.LDIPS.tolist())
same = pd.Series({c: int((ni7[c] == ni12[c]).sum()) for c in measures})
print(f"Rows with equal values in the two groups, of 12: LDIPS {same['LDIPS']}; most in any other column {same.drop('LDIPS').max()}")
''','finding-ldips-copied')
md('''
The latency to the first dip in the hole board (`LDIPS`) is the same list of 12 values, in the same
order, in both 7-NI groups. One group's values stand in place of the other's, and nothing in the
files says which. No claim uses this column.
''')
code('''
check = df.assign(recomputed=100 * df.EOA / df.TOTALE)
off = (check.PEOA - check.recomputed).abs() > 0.01
print(f"PEOA agrees with 100 x EOA / TOTALE in {int((~off).sum())} of {len(df)} mice; the others:")
print(check.loc[off, ["group", "row", "EOA", "TOTALE", "PEOA", "recomputed"]].to_string(index=False))
print("Total entries that PEOA and EOA imply:", (100 * check.EOA / check.PEOA)[off].round(2).tolist())
''','finding-peoa-inconsistent')
code('''
veh = df[df.group == "Vehicle+SD"].reset_index(drop=True)
for c in ("TGR", "LGR", "FGR"):
    print(f"{c}: mouse 5 of vehicle + SD has {veh[c][4]:g}; mean of mice 1 to 4 is {veh[c][:4].mean():g}")
print("FGR (a count) that is not a whole number:", df.loc[df.FGR % 1 != 0, ["group", "row", "FGR"]].values.tolist())
''','finding-splash-imputed')
code('''
print("Behaviours with a time of 0 s, and the latency given with them:")
for t in ("THREAT1", "SUBM1", "THREAT4", "ATTACK4", "SUMB4"):
    for _, m in sd[sd[t] == 0].iterrows():
        print(f"  {t} = 0 with L{t} = {m['L' + t]:g} ({m.group}, mouse {m.row})")
''','finding-zero-latency')
code('''
print("Mice without a CPP value:", df.loc[df.CPPSCORE.isna(), ["group", "row"]].astype(str).agg(" mouse ".join, axis=1).tolist())
out = cpp[~isd.in_33_66(cpp)]
print(f"Mice with a CPP value: {len(cpp)}; pre-C from {cpp.PREC.min()} to {cpp.PREC.max()} s, "
      f"{100 * cpp.PREC.min() / 900:.1f}% to {100 * cpp.PREC.max() / 900:.1f}% of 900 s")
print("Of these, below 33% or above 66% of the 900 s session:")
print(out.assign(percent=100 * out.PREC / 900)[["group", "row", "PREC", "percent"]].to_string(index=False))
''','finding-cpp-exclusions')
md('''
Five mice have no CPP value, where Methods 4.3.6 excludes three; the table gives no reason for any.
The 39 that remain are the number the paper's degrees of freedom imply. Two of them are below 33% of
the 15 min session in the drug-paired compartment. The time in the other compartment, and which of
the three pre-conditioning days `PREC` is, are not in the record, so the rule can be applied only to
the drug-paired compartment (reading ii below).

The readme lists `SUBM4` and `LSUBM4`, which the table names `SUMB4` and `LSUMB4`. It does not list
`DIPS`, gives no units, and there is no mouse identifier; rows are named here by group and position.
''')
code('''
readme = isd.readme_text()
listed = {line.split("–")[0].split(" - ")[0].strip() for line in readme.splitlines()}
print("Columns of data.csv the readme does not list:", [c for c in measures if c not in listed])
print("Names the readme lists that are not columns:", sorted(n for n in listed if n.isupper() and " " not in n and n not in df.columns))
print("The readme mentions seconds or a unit:", any(w in readme.lower() for w in ("second", "(s)", "unit")))
print("It says which pre-conditioning day PREC is:", "day" in readme.lower())
''','finding-readme-gaps')

md('''
## Which post-hoc test fits the paper's printed levels

Methods 4.5 names Bonferroni and not its family. The criteria name two readings, (a) all pairs of
groups and (b) the comparisons with the reference group. The two differ in outcome for the social
interaction index, so this section compares the levels the paper prints with those that the data
give under (a), (b), no correction, and Games-Howell, SPSS's test for unequal variances, which the
paper does not name.
''')
code('''
printed = {  # significance bounds printed in Results 2.2 and 2.3, against the reference group
    "EOA": ("Control", {"Vehicle+SD": 0.05, "7-NI7+SD": 0.05, "7-NI12+SD": 0.01}),
    "PEOA": ("Control", {"Vehicle+SD": 0.05, "7-NI7+SD": 0.05, "7-NI12+SD": 0.001}),
    "TOA": ("Control", {"Vehicle+SD": 0.05, "7-NI7+SD": 0.05, "7-NI12+SD": 0.01}),
    "PTOA": ("Control", {"Vehicle+SD": 0.05, "7-NI7+SD": 0.05, "7-NI12+SD": 0.01}),
    "ISI": ("Control", {"Vehicle+SD": 0.05, "7-NI7+SD": 0.01, "7-NI12+SD": 0.01}),
    "TIMMO": ("Control", {"Vehicle+SD": 0.01, "7-NI7+SD": 0.001, "7-NI12+SD": 0.01}),
    "LIMMO": ("Vehicle+SD", {"Control": 0.05, "7-NI7+SD": 0.01, "7-NI12+SD": 0.01}),
    "CPPSCORE": ("Control", {"Vehicle+SD": 0.01})}


def level(p):
    """The strictest of the paper's levels that p is under (1 when not significant)."""
    return next((x for x in (0.001, 0.01, 0.05) if p < x), 1)


rows = []
for column, (reference, bounds) in printed.items():
    ph, gh = isd.posthoc(df, column, reference), isd.games_howell(df, column, reference)
    for g, bound in bounds.items():
        r = ph.loc[f"{g} - {reference}"]
        rows.append({"measure": column, "comparison": f"{g} - {reference}", "printed": bound,
                     "a_all_pairs": r.p_a, "b_reference": r.p_b, "uncorrected": r.p_unc, "games_howell": gh[g]})
levels = pd.DataFrame(rows)
print(levels.to_string(index=False))
tests = ["a_all_pairs", "b_reference", "uncorrected", "games_howell"]
match = pd.DataFrame({t: levels[t].map(level) == levels.printed for t in tests}).groupby(levels.measure, sort=False).agg(["sum"])
match.columns = tests
match["of"] = levels.groupby("measure", sort=False).size()
print("\\nComparisons whose level is the printed one:")
print(match.to_string())
print("Total:", match.sum().to_dict())
''','finding-posthoc-test')
md('''
For open arm time, its percentage, both tail suspension measures and the CPP score, every printed
level is the one that Bonferroni over all six pairs gives. For the latency to immobility
only that reading does: the comparison with control is p = 0.018 over six pairs and 0.0092 over three,
and the paper prints p < 0.05 there beside p < 0.01 for the other two. SPSS's Bonferroni
option also corrects over all pairs. Reading (a) is therefore the better supported one, and is adopted
where the readings disagree.

For open arm entries, their percentage and the social interaction index, neither Bonferroni reading
gives the printed levels. Games-Howell gives all of them for the last two, and two of three
for entries. The paper may have used it there; it does not say so.
''')

T1="Mice spent more time under threat from the opponent in the first than in the last episode of defeat"
md('## Behaviour during the defeat episodes')
code('''
def episodes(first, fourth, paper=None):
    """Mixed ANOVA of the two episodes, the cell means, and the comparison of treatments."""
    table, d = isd.mixed(sd, first, fourth)
    print(table.to_string())
    means = pd.concat({1: isd.describe(sd, first), 4: isd.describe(sd, fourth)}, names=["episode"]).reorder_levels([1, 0])
    print(means.to_string())
    print("Treatments over both episodes together:")
    print(isd.posthoc(d, "mean", "Vehicle+SD").to_string())
    return table, d
''')
claim('defeat-threat-declines',T1,'''
table, d = episodes("THREAT1", "THREAT4")
expected = {("Vehicle+SD", 1): (15.89, 2.77), ("Vehicle+SD", 4): (10.32, 2.17), ("7-NI7+SD", 1): (14.01, 3.33),
            ("7-NI7+SD", 4): (8.32, 1.84), ("7-NI12+SD", 1): (6.84, 1.53), ("7-NI12+SD", 4): (6.4, 1.59)}
for (g, e), (value, tol) in expected.items():
    m = sd.loc[sd.group == g, f"THREAT{e}"].mean()
    print(f"{g}, episode {e}: {m:.3f} against {value} +/- {tol}: {'within' if abs(m - value) <= tol else 'outside'}")
print(f"All defeated mice: {sd.THREAT1.mean():.2f} s in episode 1, {sd.THREAT4.mean():.2f} s in episode 4; "
      f"lower in episode 4 in {(d['diff'] < 0).sum()} of {len(d)} mice")
print("Mean change (s) by group:", d.groupby("group", observed=True)["diff"].mean().round(2).to_dict())
print("Paper: days F(1,31) = 4.696, treatment F(2,31) = 4.694, interaction not significant")
''','''
**Result: reproduced.** Days has F(1,31) = 4.696, p = 0.038, the paper's F. Mean threat time
is higher in the first episode in all three groups, and the six means are within tolerance. The interaction is not significant (p = 0.39). The fall
is small in the 7-NI12 group (0.44 s, against 5.58 and 5.69 s in the other two).
''')
claim('defeat-threat-lower-7ni12','the 7-NI12 + SD group spent less time under threat from the opponent than the vehicle + SD group','''
print(table.loc[["treatment"]].to_string())
print(isd.posthoc(d, "mean", "Vehicle+SD").to_string())
print("Threat time by treatment, both episodes together:", d.groupby("group", observed=True)["mean"].mean().round(2).to_dict())
for g, e in (("Vehicle+SD", 1), ("Vehicle+SD", 4), ("7-NI12+SD", 1), ("7-NI12+SD", 4)):
    value, tol = expected[g, e]
    print(f"{g}, episode {e}: {sd.loc[sd.group == g, f'THREAT{e}'].mean():.3f} against {value} +/- {tol}")
print("Paper: F(2,31) = 4.694, p < 0.05; post-hoc p < 0.05")
''','''
**Result: reproduced.** Treatment has F(2,31) = 4.694, p = 0.017, the paper's F. The 7-NI12 group is
6.49 s below vehicle, corrected p = 0.019 over three pairs (a) and 0.012 over two (b). The four
means are within tolerance.
''')
claim('defeat-avoid-latency-shorter-7ni12','mice in the 7-NI12 + SD group showed lower latency to avoid or flee the opponent than those in the vehicle + SD group','''
table_l, d_l = episodes("LAVOI1", "LAVOI4")
for g, e, value, tol in (("Vehicle+SD", 1, 26.52, 13.71), ("Vehicle+SD", 4, 5.15, 1.53),
                         ("7-NI12+SD", 1, 2.69, 0.55), ("7-NI12+SD", 4, 2.67, 0.91)):
    m = sd.loc[sd.group == g, f"LAVOI{e}"].mean()
    print(f"{g}, episode {e}: {m:.3f} against {value} +/- {tol}: {'within' if abs(m - value) <= tol else 'outside'}")
print("Paper: treatment F(2,31) = 4.349, p < 0.05; post-hoc p < 0.05")
slow = sd.LAVOI1.idxmax()
print(f"\\nVariant without the slowest mouse ({sd.group[slow]}, mouse {sd.row[slow]}, LAVOI1 = {sd.LAVOI1[slow]} s; "
      f"next slowest {sd.LAVOI1.nlargest(2).iloc[1]} s):")
t2, d2 = isd.mixed(sd.drop(slow), "LAVOI1", "LAVOI4")
print(t2.to_string())
print(isd.posthoc(d2, "mean", "Vehicle+SD").to_string())
''','''
**Result: reproduced.** Treatment has F(2,31) = 4.349, p = 0.022, the paper's F. The 7-NI12 group is
13.2 s faster than vehicle, corrected p = 0.029 (a) and 0.019 (b), and the four means are within
tolerance. One vehicle mouse waited 134.3 s in the first episode; without it the difference is 7.34 s
and still significant (p = 0.0096 and 0.0064).
''')
claim('defeat-welch-latencies-ns','As data for latency of avoidance/flee in the first episode of defeat and of latency of defence/submission in the fourth episode have unequal variances we performed ANOVA–Welch, the results of which are not significant.','''
for column in ("LAVOI1", "LSUMB4"):
    show_anova(sd, column)
    print(isd.describe(sd, column).to_string())
''','''
**Result: reproduced.** Welch's ANOVA gives p = 0.17 for the latency of avoidance/flee in episode 1
and p = 0.52 for the latency of defence/submission in episode 4. Mean-centred Levene tests find
unequal variances in both (p = 0.0014 and 0.0069), as the paper says. The classic ANOVA would be
significant for the first (p = 0.038).
''')
claim('defeat-coping-times-no-difference','There are no differences between groups of defeated mice regarding other behaviours frequently associated with active coping, such as higher time spent in avoidance/fleeing or lower time spent in defence/submission.','''
print("Avoidance/flee")
episodes("AVOI1", "AVOI4")
print("\\nDefence/submission")
_ = episodes("SUBM1", "SUMB4")
''','''
**Result: reproduced.** Treatment has p = 0.16 for avoidance/flee and p = 0.26 for
defence/submission; the interactions have p = 0.70 and 0.94. The largest differences from vehicle over both episodes
are 32.2 s less avoidance/flee (7-NI12) and 5.80 s less defence/submission (7-NI7).
''')

md('## Elevated plus maze')
code('''
fig, axes = plt.subplots(2, 4, figsize=(15, 7))
panels = [("EOA", "Open arm entries"), ("PEOA", "Open arm entries (%)"), ("TOA", "Open arm time (s)"), ("PTOA", "Open arm time (%)"),
          ("ISI", "Social interaction index"), ("TIMMO", "Time immobile (s)"), ("LIMMO", "Latency to immobility (s)"), ("DI", "Discrimination index (%)")]
for ax, (column, label) in zip(axes.flat, panels):
    dots(ax, df, column, label)
fig.suptitle("Every mouse (dots) and group means (bars); no point is outside the axes")
fig.tight_layout()
plt.show()
print(df[[c for c, _ in panels]].agg(["min", "max"]).to_string())
''')
EP="Post-hoc comparison of the treatment variable showed a reduction in these measurements in all stressed mice in comparison with the control group, irrespective of whether they received treatment with vehicle or 7-NI."
claim('fig1a-open-arm-entries',EP,'''
show_oneway(df, "EOA")
print("Games-Howell against control (variant):", isd.games_howell(df, "EOA", "Control").round(4).to_dict())
print("Paper: F(3,40) = 3.801, p < 0.05; vehicle and 7-NI7 p < 0.05, 7-NI12 p < 0.01 against control")
''','''
**Result: partially reproduced.** The ANOVA is the paper's, F(3,40) = 3.801, p = 0.017. Under
reading (a) only 7-NI12 is below control (p = 0.024; vehicle p = 0.065). Under (b) vehicle is too
(p = 0.032 and 0.012). The 7-NI7 group (6.5 entries against 8.3) does not differ from control under
either, nor without correction (p = 0.15), where the paper prints p < 0.05.
''')
claim('fig1b-open-arm-entries-percent','percentage of entries in open arms [%EOA F(3,40) = 5.526; p < 0.01] ... '+EP.split('of the treatment')[0]+'of the treatment variable showed a reduction in these measurements in all stressed mice in comparison with the control group','''
print("Deposited column PEOA")
show_oneway(df, "PEOA")
print("Games-Howell against control (variant):", isd.games_howell(df, "PEOA", "Control").round(5).to_dict())
print("\\nRecomputed as 100 x EOA / TOTALE (differs in two mice)")
show_oneway(check, "recomputed")
print("\\nPaper: F(3,40) = 5.526, p < 0.01; vehicle and 7-NI7 p < 0.05, 7-NI12 p < 0.001 against control")
r = isd.correlate(sd, "PEOA", "ATTACK4"), isd.correlate(sd.assign(recomputed=check.recomputed), "recomputed", "ATTACK4")
print(f"%EOA and attack 4, printed r = 0.342 (Table 3): deposited {r[0]['r']:.3f}, recomputed {r[1]['r']:.3f}")
''','''
**Result: partially reproduced.** With the deposited percentages the ANOVA gives F(3,40) = 5.256,
p = 0.0037 (the paper prints 5.526). The 7-NI7 and 7-NI12 groups are below control under both
readings (a: p = 0.027 and 0.0028), and vehicle is not (p = 0.16 for a, 0.080 for b).

Two mice have percentages that do not follow from their entries. Recomputed, F is 4.622, only 7-NI12 differs from
control under (a), and all three groups do under (b) (p = 0.038, 0.042 and 0.0027). The outcome
rests on two choices: the deposited column, because it gives the paper's Table 3 correlation (0.342) and
the recomputed one does not (0.308), and reading (a), for the reasons in the section on post-hoc tests.
''')
claim('fig1c-open-arm-time','time in open arms [TOA F(3,40) = 5.521; p < 0.01] ... Post-hoc comparison of the treatment variable showed a reduction in these measurements in all stressed mice in comparison with the control group','''
show_oneway(df, "TOA")
print("Paper: F(3,40) = 5.521, p < 0.01; vehicle and 7-NI7 p < 0.05, 7-NI12 p < 0.01 against control")
''','''
**Result: reproduced.** F(3,40) = 5.521, p = 0.0029. Vehicle, 7-NI7 and 7-NI12 are 33.9, 31.7 and
43.8 s below control, corrected p = 0.037, 0.043 and 0.0021 over six pairs (a), and 0.018, 0.022 and
0.0010 over three (b).
''')
claim('fig1d-open-arm-time-percent','percentage of time in open arms [%TOA F(3,40) = 5.452; p < 0.01] were significant. Post-hoc comparison of the treatment variable showed a reduction in these measurements in all stressed mice in comparison with the control group','''
show_oneway(df, "PTOA")
print("Paper: F(3,40) = 5.452, p < 0.01; vehicle and 7-NI7 p < 0.05, 7-NI12 p < 0.01 against control")
''','''
**Result: reproduced.** F(3,40) = 5.452, p = 0.0031. Vehicle, 7-NI7 and 7-NI12 are 17.0, 17.5 and
21.5 points below control, corrected p = 0.039, 0.022 and 0.0029 (a), and 0.020, 0.011 and 0.0015
(b). The closed arm time is not in the record, so the percentage is used as deposited.
''')
claim('epm-latency-total-entries-ns','ANOVAs for latency to enter into the open arms (LOA) and number of total entries into the arms (TotalE) did not reveal significance.','''
for column in ("LOA", "TOTALE"):
    show_anova(df, column)
    print(isd.describe(df, column).to_string())
''','''
**Result: reproduced.** Levene's test finds no unequal variances for either measure, mean- or
median-centred, so the classic ANOVA applies: p = 0.31 for the latency and p = 0.064 for total
entries. Welch's ANOVA, which the paper's rule does not call for here, would give p = 0.045 for the latency (controls
15.5 s, defeated groups 44.1 to 61.8 s) and p = 0.11 for total entries.
''')
md('## Social interaction, tail suspension and object recognition')
claim('fig2-social-interaction','Post-hoc comparison of the treatment variable revealed a reduction of the index of social interaction (ISI) in comparison with controls among mice in the vehicle + SD, 7NI7 + SD and 7-NI12 + SD groups','''
show_oneway(df, "ISI")
print("Games-Howell against control (variant):", isd.games_howell(df, "ISI", "Control").round(4).to_dict())
print("Paper: F(3,40) = 4.802, p < 0.01; vehicle p < 0.05, 7-NI7 and 7-NI12 p < 0.01 against control")
''','''
**Result: partially reproduced.** The ANOVA is the paper's, F(3,40) = 4.802, p = 0.0060. All three
defeated groups have a lower mean index (0.357, 0.310 and 0.338 against 0.489). Over six pairs (a), 7-NI7 and 7-NI12 are below control
(p = 0.0058 and 0.028) and vehicle is not (p = 0.097). Over three (b) all are (vehicle
p = 0.049), which would make the claim reproduced. Reading (a) is adopted as an assumption, for the
reasons in the section on post-hoc tests. With Games-Howell, which gives the printed levels, all three
differ from control (p = 0.029, 0.0056 and 0.0094).
''')
claim('fig3a-tst-immobility','mice in the vehicle + SD, 7NI7 + SD and 7-NI12 + SD groups spent less time immobile than controls','''
show_oneway(df, "TIMMO")
print("Paper: F(3,40) = 7.261, p < 0.001; vehicle and 7-NI12 p < 0.01, 7-NI7 p < 0.001 against control")
''','''
**Result: reproduced.** F(3,40) = 7.261, p = 0.00053. Vehicle, 7-NI7 and 7-NI12 are 41.6, 46.4 and
39.2 s below control, corrected p = 0.0047, 0.0008 and 0.0055 (a); all are smaller under (b).
''')
claim('fig3b-tst-latency','post-hoc comparison revealed that all the groups differed from the vehicle + SD group ( p < 0.05 vs. control; ps < 0.01 vs. 7-NI7 + SD and 7-NI12 + SD groups)','''
show_oneway(df, "LIMMO", "Vehicle+SD")
print("Paper: F(3,40) = 5.714, p < 0.002; vehicle against control p < 0.05, against each 7-NI group p < 0.01")
''','''
**Result: reproduced.** F(3,40) = 5.714, p = 0.0024. Vehicle mice take 31.8 s longer to become
immobile than controls and 33.8 and 34.7 s longer than the 7-NI7 and 7-NI12 groups, corrected
p = 0.018, 0.0071 and 0.0053 (a), and 0.0092, 0.0035 and 0.0027 (b).
''')
claim('short-term-7ni-no-rescue','administration of the selective nNOS inhibitor 7-NI does not modify the short-term behavioural effects of ISD, such as the presence of anxiety-like symptoms in the EPM, the deficit of social interaction and hyperreactivity in a stressful situation (TST)','''
rows = []
for column in ("EOA", "PEOA", "recomputed", "TOA", "PTOA", "ISI", "TIMMO"):
    ph = isd.posthoc(check, column, "Control")
    for g in ("7-NI7+SD", "7-NI12+SD"):
        r = ph.loc[f"Vehicle+SD - {g}"]
        rows.append({"measure": column, "comparison": f"Vehicle+SD - {g}", "diff": r["diff"], "p_uncorrected": r.p_unc, "p_six_pairs": r.p_a})
print(pd.DataFrame(rows).to_string(index=False))
print("('recomputed' is %EOA from the entries, a variant)")
''','''
**Result: reproduced.** None of the twelve comparisons is significant; every corrected p is 1, and the
smallest uncorrected one is 0.17 (%EOA, vehicle against 7-NI12). The recomputed %EOA gives the same. The groups have 10 and 12 mice, so
this shows no detected difference, not that the groups are equal.
''')
claim('ort-no-effect','ANOVA of the object recognition data did not show values to be significant','''
show_anova(df, "DI")
print(isd.describe(df, "DI").to_string())
''','''
**Result: reproduced.** F(3,40) = 0.160, p = 0.92 (Welch p = 0.91), with no unequal variances by either
form of Levene's test. The group means run from 24.6 to 30.6%.
''')
md('''
## Cocaine-induced place preference

`PREC` is one value per mouse, so it is the pre-C value the criteria ask for. The mice are read two
ways: (i) all 39 with a value, and (ii) the 37 left by the 33% to 66% rule, applied to the
drug-paired compartment over a 900 s session.
''')
code('''
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
dots(axes[0], cpp, "CPPSCORE", "CPP score, post-C - pre-C (s)")
axes[0].axhline(0, color="#999999", lw=0.8, zorder=1)
for i, g in enumerate(isd.ORDER):
    for _, m in cpp[cpp.group == g].iterrows():
        axes[1].plot([i - 0.2, i + 0.2], [m.PREC, m.POSTC], "-o", color="#2a78d6", ms=5, lw=1, alpha=0.7)
axes[1].set_xticks(range(4), [g.replace("+", "\\n+ ") for g in isd.ORDER], fontsize=8)
axes[1].set_ylabel("Drug-paired compartment (s), pre-C to post-C")
axes[1].spines[["top", "right"]].set_visible(False)
fig.tight_layout()
plt.show()
print(cpp[["PREC", "POSTC", "CPPSCORE"]].agg(["min", "max"]).to_string(), "\\nNo point is outside the axes.")
''')
claim('fig4b-cpp-score','Post-hoc comparison of the treatment variable revealed that only the vehicle + SD group obtained a higher CPP score than the control group','''
for name, data in (("(i) all 39 mice", cpp), ("(ii) 33% to 66% rule", rule)):
    print(name)
    show_oneway(data, "CPPSCORE")
    print()
print("Paper: F(3,35) = 4.157, p < 0.05; vehicle against control p < 0.01")
''','''
**Result: reproduced.** With all 39 mice F(3,35) = 4.157, p = 0.013, the paper's F. Vehicle mice score 97.9 s
above controls, p = 0.0084 (a) and 0.0042 (b); the 7-NI groups do not differ from control (p = 0.40
and 0.93 for a, 0.20 and 0.46 for b). With 37 mice the result is the same (vehicle
p = 0.0023 and 0.0012; no 7-NI group below 0.13).
''')
claim('cpp-score-7ni-vs-vehicle-ns','there are not significant differences between the CPP score of mice exposed to ISD treated with vehicle or 7-NI','''
for name, data in (("(i) all 39 mice", cpp), ("(ii) 33% to 66% rule", rule)):
    print(name)
    print(isd.posthoc(data, "CPPSCORE", "Control").loc[["Vehicle+SD - 7-NI7+SD", "Vehicle+SD - 7-NI12+SD"], ["diff", "t", "p_unc", "p_a"]].to_string())
''','''
**Result: reproduced.** Vehicle mice score 44.4 s above 7-NI7 (p = 0.62) and 57.6 s above 7-NI12
(p = 0.20), corrected over six pairs; with 37 mice p = 0.36 and 0.17. The second is below 0.05
without correction (0.033 and 0.028).
''')
claim('fig4a-cpp-time-anova','ANOVA of the time spent in the drug-paired compartment ( Figure 4 b) revealed that the days variable [F(1,35) = 9.259, p < 0.01] and the interaction days X group variable [F(3,35) = 4.157, p < 0.05] were significant, while the treatment variable was not significant.','''
changes = {}
for name, data in (("(i) all 39 mice", cpp), ("(ii) 33% to 66% rule", rule)):
    t, changes[name] = isd.mixed(data, "PREC", "POSTC")
    print(name)
    print(t.to_string())
    print(data.groupby("group", observed=True)[["PREC", "POSTC"]].mean().to_string(), "\\n")
''','''
**Result: reproduced.** With all 39 mice days has F(1,35) = 9.259, p = 0.0044, and the interaction
F(3,35) = 4.157, p = 0.013, both the paper's values; treatment has p = 0.13. With 37 mice
p = 0.017, 0.0043 and 0.30.
''')
claim('fig4a-cpp-only-vehicle-defeated','Post-hoc comparison of the interaction variable showed that only stressed mice treated with vehicle (and not those treated with 7-NI) developed CPP ( p < 0.001; significant difference in the time spent in the drug-paired compartment in pre-C vs. post-C in the vehicle + SD group).','''
for name, d_c in changes.items():
    print(name)
    print(isd.within_group_change(d_c).to_string(), "\\n")
print("p_a: pooled within-mouse error, one pair per group; p_b: the same times four groups; p_c: paired t-test times four")
''','''
**Result: reproduced.** Vehicle mice gain 79.1 s after conditioning, p = 0.00017 (a), 0.00068 (b) and
0.0047 (c). No other group changes under any reading: 7-NI7 gains 34.7 s (smallest p = 0.073), 7-NI12
21.5 s (0.24), and controls lose 18.7 s (0.38). With 37 mice it is the same (smallest p outside
vehicle 0.14).
''')
md('''
## Correlations

Pearson correlations over the 34 defeated mice (Methods 4.5), or all 44 where the criterion names
that reading. Spearman's coefficient is shown beside each, as a check on the weight of single mice.
''')
code('''
def compare(data, pairs):
    """Correlations beside the printed r (None when the paper prints none), within 10% or not."""
    out = isd.correlations(data, [(x, y) for x, y, _ in pairs])
    out.insert(3, "printed", [v if v is not None else np.nan for *_, v in pairs])
    out["within_10pct"] = [None if v is None else abs(r - v) <= 0.1 * abs(v) + 1e-12 for r, (*_, v) in zip(out.r, pairs)]
    return out
''')
claim('table3-open-arm-time-defeat-behaviour','TOA and %TOA correlated positively with attack and avoidance/flee, but negatively with defence/submission (ps < 0.05)','''
print(compare(sd, [("TOA", "ATTACK4", 0.401), ("PTOA", "ATTACK4", 0.363), ("TOA", "AVOI4", None), ("PTOA", "AVOI4", 0.366),
                   ("TOA", "SUMB4", -0.496), ("PTOA", "SUMB4", -0.431)]).to_string(index=False))
r = isd.correlate(sd, "TOA", "AVOI4")["r"]
print(f"Reading (a), 0.366 belongs to TOA: measured {r:.3f}, {'within' if abs(r - 0.366) <= 0.0366 else 'outside'} 0.366 +/- 0.0366")
print("Within each group, r with ATTACK4, AVOI4 and SUMB4:")
print(pd.DataFrame({g: {f"{x}-{y}": isd.correlate(s, x, y)["r"] for x in ("TOA", "PTOA") for y in ("ATTACK4", "AVOI4", "SUMB4")}
                    for g, s in sd.groupby("group", observed=True) if len(s)}).to_string())
''','''
**Result: reproduced.** All six pairs have the stated sign with p < 0.05 (0.0029 to 0.035). The five
printed r are found to their three decimals, with 0.366 belonging to %TOA (reading b). TOA and avoidance/flee, whose r
is missing from the table, has r = 0.425. The correlation with attack is weak by rank (Spearman 0.22 and 0.19, not
significant).
''')
claim('table3-isi-defeat-behaviour','ISI negatively correlated with threat in the first episode of defeat and attack in the fourth episode of defeat (ps < 0.05)','''
print(compare(sd, [("ISI", "THREAT1", -0.356), ("ISI", "ATTACK4", 0.369)]).to_string(index=False))
''','''
**Result: partially reproduced.** The index falls with threat in episode 1 (r = -0.356, p = 0.039). With attack
in episode 4 it rises, r = +0.369, p = 0.032: the value printed in Table 3 (reading b), and the
opposite of the sentence in the Results. The sentence is in error, not the table.
''')
claim('table3-defence-immobility-cpp','immobility in the TST and CPP score correlated positively with defence/submission in the fourth episode of defeat (ps < 0.05)','''
print(compare(sd, [("TIMMO", "SUMB4", 0.345), ("CPPSCORE", "SUMB4", 0.371)]).to_string(index=False))
print("CPP score with the 33% to 66% rule (reading ii):")
print(compare(rule[rule.group != "Control"], [("CPPSCORE", "SUMB4", 0.371)]).to_string(index=False))
''','''
**Result: reproduced.** Defence/submission in episode 4 correlates with time immobile (r = 0.345,
p = 0.046, 34 mice) and with the CPP score (r = 0.371, p = 0.040, 31 mice), the paper's values. Under
the 33% to 66% rule the second is 0.405 (p = 0.027, 30 mice), also within tolerance.
''')
claim('table3-immobility-isi','positive correlations were observed between immobility in the TST and ISI ( p < 0.01)','''
for name, data in (("(a) 34 defeated mice", sd), ("(b) all 44 mice", df)):
    print(name)
    print(compare(data, [("TIMMO", "ISI", 0.443)]).to_string(index=False))
''','''
**Result: reproduced.** Over the 34 defeated mice r = 0.443, p = 0.0087, the paper's value (reading a).
Over all 44 mice it is 0.580 (p = 3.7e-05), outside the tolerance, as controls are high on both.
''')
claim('cpp-open-arm-latency','positive correlations were observed ... between CPP score and LOA ( p < 0.01)','''
for name, data in (("(a) defeated mice, (i) all with a value", cpp[cpp.group != "Control"]), ("(b) all mice, (i)", cpp),
                   ("(a) defeated mice, (ii) 33% to 66% rule", rule[rule.group != "Control"]), ("(b) all mice, (ii)", rule)):
    print(name)
    print(isd.correlations(data, [("CPPSCORE", "LOA")]).to_string(index=False))
''','''
**Result: reproduced.** r = 0.479, p = 0.0064 over the 31 defeated mice with a CPP value, and 0.475,
p = 0.0022 over all 39. Under the 33% to 66% rule p = 0.0088 and 0.0025. The rank correlation in the
defeated mice is weaker (Spearman 0.35, p = 0.052).
''')
claim('table3-open-arm-entries-isi','Read from Table 3 (row EOA, column ISI): r = -0.381, p < 0.05.','''
for name, data in (("(a) 34 defeated mice", sd), ("(b) all 44 mice", df)):
    print(name)
    print(compare(data, [("EOA", "ISI", -0.381)]).to_string(index=False))
''','''
**Result: reproduced.** Over the 34 defeated mice r = -0.381, p = 0.026, the paper's value (reading
a). Over all 44 mice there is no correlation (r = -0.058, p = 0.71), as controls are high on both measures.
''')
claim('table3-open-arm-measures-intercorrelated','Read from Table 3 (rows TOA, %TOA and EOA): six r from 0.821 to 0.96, each p < 0.001.','''
pairs = [("TOA", "PTOA", 0.96), ("TOA", "EOA", 0.878), ("TOA", "PEOA", 0.821), ("PTOA", "EOA", 0.852), ("PTOA", "PEOA", 0.888), ("EOA", "PEOA", 0.825)]
for name, data in (("(a) 34 defeated mice", sd), ("(b) all 44 mice", df)):
    out = compare(data, pairs)
    out["r - printed"] = out.r - out.printed
    print(name)
    print(out.to_string(index=False))
print("Variant: (a) with %EOA recomputed from the entries, in place of PEOA")
print(compare(check[check.group != "Control"], [(x, "recomputed", v) for x, y, v in pairs if y == "PEOA"]).to_string(index=False))
''','''
**Result: reproduced.** Over the 34 defeated mice all six r differ from the printed ones by less than
0.001, with p < 0.001 (reading a); over all 44 mice they are also within tolerance. This uses %EOA as
deposited, which these values show to be the paper's column. Recomputed from the entries, %EOA against entries gives 0.912, just
outside 0.825 +/- 0.0825, and the claim would be partially reproduced.
''')
claim('table2-defeat-behaviours-correlated','Read from Table 2, the four pairs with r above 0.6 in size.','''
pairs = [("AVOI4", "SUMB4", -0.731), ("THREAT4", "SUMB4", 0.613), ("LATTACK1", "LAVOI1", 0.937), ("LTHREAT1", "LATTACK1", 0.638)]
print(compare(sd, pairs).to_string(index=False))
slow = sd.LATTACK1.idxmax()
print(f"\\nVariant without {sd.group[slow]} mouse {sd.row[slow]}, attacked after {sd.LATTACK1[slow]} s "
      f"(the next latest after {sd.LATTACK1.nlargest(2).iloc[1]} s; LTHREAT1 = {sd.LTHREAT1[slow]}, LAVOI1 = {sd.LAVOI1[slow]}):")
print(compare(sd.drop(slow), pairs).to_string(index=False))
''','''
**Result: reproduced.** The four r are the paper's (-0.731, 0.613, 0.937 and 0.638), each p < 0.001.
The last rests on one mouse whose encounter began late (threat, attack and flight all after 126 to 134 s): without it the
latencies of threat and attack are uncorrelated (r = 0.161, p = 0.37), and attack against
avoidance/flee falls to 0.598.
''')
md('''
## Checks of the paper's own numbers

These use the same data and bear on the paper, not on the files.
''')
code('''
a = isd.anova(df, "PEOA")
print(f"%EOA: F = {a['F']:.3f} from the deposited column, 5.526 in the Results")
print("Variances unequal by the mean-centred Levene test, though the paper prints the classic F(3,40):",
      [f"{c} p = {isd.levene(df, c):.3f}" for c in ("EOA", "PEOA", "TOA", "PTOA", "ISI", "TIMMO", "LIMMO") if isd.levene(df, c) < 0.05])
for c in ("THREAT1", "THREAT4", "LAVOI1", "AVOI1"):
    x = sd.loc[sd.group == "Vehicle+SD", c]
    print(f"{c}, vehicle: SD/sqrt(n) = {x.std() / np.sqrt(len(x)):.2f}, SD/sqrt(n - 1) = {x.std() / np.sqrt(len(x) - 1):.2f}")
print("Table 1 prints 2.77, 2.17, 13.71 and 31.24 for these SEMs")
''','finding-paper-numbers')
md('''
Two measures with unequal variances (%EOA and the social interaction index) were reported with the classic ANOVA, where
Methods 4.5 calls for Welch's. Welch's ANOVA is significant for both (above), so this does not change their main effect. The SEMs of Table 1
are the SD divided by the square root of n - 1.
''')
md('''
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

SUMMARYTABLE

**How the analysis differs from the paper's.** It is the paper's analysis on the paper's data, in
Python in place of SPSS. Two assumptions carry an outcome. The Bonferroni family is not stated, and all
six pairs are assumed, which decides the social interaction claim. The percentage of open arm entries is used
as deposited, though it disagrees with the entries in two mice.

**The three partial outcomes on group differences and correlations.** The paper's F values for
entries and social interaction, and its table value for attack, are found exactly. What differs is
which post-hoc comparisons pass a Bonferroni correction, and, for attack in episode 4, the sign given
in the text.

**What was found about the dataset.**

- `LDIPS`, the hole-board latency, holds the same 12 values in the two 7-NI groups.
- `PEOA` does not follow from `EOA` and `TOTALE` in two mice.
- Three splash test values of one vehicle mouse are the means of the four mice above it.
- Five mice have no CPP value, without a reason, and two that have one are below the paper's 33% bound.
- One mouse with no threat has a latency of 0 s, where such cases otherwise have 300 s.
- The readme leaves out `DIPS`, units and the pre-conditioning day, and misnames two columns.
''')
import yaml
at=yaml.safe_load(open(sys.argv[1])); cl=[c['id'] for c in yaml.safe_load(open('claims/martinez-caballero-2024.yaml'))['claims']]
o={x['claim']:x for x in at['outcomes']}
assert list(o)==cl,(set(cl)^set(o),)
tags=[c.metadata['tags'][0][6:] for c in cells if c.cell_type=='code' and c.metadata.get('tags',[''])[0].startswith('claim:')]
assert tags==cl,[a for a in zip(tags,cl) if a[0]!=a[1]]
tab='| Claim | Outcome |\n|---|---|\n'+'\n'.join(f"| {c} | {o[c]['outcome'].replace('_',' ')}{', on an assumption' if o[c].get('assumed') else ''} |" for c in cl)
for i,c in enumerate(cells):
    c.source=c.source.replace('SUMMARYTABLE',tab).replace('NCLAIMS',str(len(cl))); c.id=hashlib.md5(f'{i}{c.source}'.encode()).hexdigest()[:8]
    if c.cell_type=='markdown' and i and cells[i-1].metadata.get('tags',[''])[0].startswith('claim:') :
        k=cells[i-1].metadata['tags'][0][6:]; assert c.source.startswith('**Result: '+o[k]['outcome'].replace('_',' ')+'.**'),k
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
nbf.write(nb,'entries/martinez-caballero-2024/reproduce_martinez_caballero_2024.ipynb')
print(len(cl),tab)
PYEOF
grep -c '^- id:' claims/martinez-caballero-2024.yaml; date -u
```

```
27
Sun Dec 27 13:37:00 UTC 2026
```

**Agent**

Now the attempt record and entry files, then lock and run.

**Agent calls Bash**

```bash
sed -i 's/The three partial outcomes on group differences and correlations\./The four partial outcomes./; s/The paper.s F values for$/The paper'"'"'s F values for/' $TMPDIR/build.py
E=entries/martinez-caballero-2024
cat > $E/entry.yaml <<'E'
schema_version: 1
name: martinez-caballero-2024
type: reproduction
title: Nitric oxide synthesis inhibition and social defeat in mice (Martinez-Caballero et al. 2024)
description: Tests the findings of Martinez-Caballero et al. (2024) on Zenodo record 23646193, which
  holds one row of behavioural measures for each of 44 mice, 34 of them defeated by an aggressive
  resident after vehicle or 7-nitroindazole. It repeats the ANOVAs, post-hoc comparisons and
  correlations for the defeat episodes, the elevated plus maze, social interaction, tail
  suspension, object recognition and cocaine-induced place preference.
license: Apache-2.0
notebooks:
- path: reproduce_martinez_caballero_2024.ipynb
  title: Reproducing Martinez-Caballero et al. (2024) from Zenodo record 23646193
  runtime_minutes: 1
helpers:
- isd.py
related:
- id: zenodo:23646193/23646193
  relation: uses_data
- id: doi:10.3390/ph17091203
  relation: reproduces
E
printf 'aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\nrequests\nscipy\n' > $E/requirements.in
cat > attempts/martinez-caballero-2024-01.yaml <<'E'
schema_version: 3
id: martinez-caballero-2024-01
datasets:
- archive: zenodo
  id: "23646193"
  version: "23646193"
  doi: 10.5281/zenodo.23646193
  relation: primary
paper: doi:10.3390/ph17091203
date: 2026-12-27
entry: martinez-caballero-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52114288083
outcomes:
- claim: defeat-threat-declines
  outcome: reproduced
  measured: [15.896, 10.321, 14.01, 8.32, 6.84, 6.4]
  notes: Days F(1,31) = 4.696, p = 0.038, the paper's F. Threat time is higher in episode 1 in all
    three groups and the six means are within tolerance. Interaction p = 0.39. The fall is 0.44 s in
    the 7-NI12 group against 5.58 (vehicle) and 5.69 s (7-NI7).
- claim: defeat-threat-lower-7ni12
  outcome: reproduced
  measured: [15.896, 10.321, 6.84, 6.4]
  notes: Treatment F(2,31) = 4.694, p = 0.017, the paper's F. 7-NI12 is 6.49 s below vehicle,
    corrected p = 0.019 over three pairs (a) and 0.012 over two (b).
- claim: defeat-avoid-latency-shorter-7ni12
  outcome: reproduced
  measured: [26.52, 5.15, 2.69, 2.67]
  notes: Treatment F(2,31) = 4.349, p = 0.022, the paper's F. 7-NI12 is 13.2 s faster than vehicle,
    corrected p = 0.029 (a) and 0.019 (b). One vehicle mouse waited 134.3 s in episode 1; without it
    the difference is 7.34 s, p = 0.0096 and 0.0064.
- claim: defeat-welch-latencies-ns
  outcome: reproduced
  notes: Welch p = 0.17 for the latency of avoidance/flee in episode 1 and 0.52 for the latency of
    defence/submission in episode 4. The classic ANOVA would give p = 0.038 for the first.
    Mean-centred Levene p = 0.0014 and 0.0069.
- claim: defeat-coping-times-no-difference
  outcome: reproduced
  notes: Treatment p = 0.16 for avoidance/flee and 0.26 for defence/submission; interactions p = 0.70
    and 0.94. Largest differences from vehicle over both episodes, 32.2 s less avoidance/flee (7-NI12)
    and 5.80 s less defence/submission (7-NI7).
- claim: fig1a-open-arm-entries
  outcome: partially_reproduced
  notes: F(3,40) = 3.801, p = 0.017, the paper's F. Over six pairs (a) only 7-NI12 is below control
    (p = 0.024, vehicle 0.065, 7-NI7 0.88); over three (b) 7-NI12 and vehicle are (0.012 and 0.032).
    7-NI7 does not differ from control even without correction (p = 0.15), where the paper prints
    p < 0.05. Both readings give the same outcome.
- claim: fig1b-open-arm-entries-percent
  outcome: partially_reproduced
  assumed: true
  notes: With the deposited percentages F(3,40) = 5.256, p = 0.0037 (printed F 5.526). 7-NI7 and 7-NI12
    are below control (a, p = 0.027 and 0.0028; b, 0.013 and 0.0014) and vehicle is not (0.16 and
    0.080). Recomputed from the entries, which differ in two mice, F is 4.622; only 7-NI12 is
    below control under (a), and all three groups are under (b) (0.038, 0.042, 0.0027), which would be
    reproduced. Question for the authors, which value is right in those two mice, and which post-hoc
    test was used (see findings).
  deviations:
  - Assumed that %EOA is the deposited column PEOA, though it disagrees with EOA and TOTALE in two mice.
    It gives the r of 0.342 with attack in episode 4 that Table 3 prints; the recomputed one gives 0.308.
  - Assumed that Bonferroni is over all six pairs (reading a). Methods 4.5 says only that post-hoc
    comparisons "were performed with Bonferroni". This is SPSS's option, and the only one of the two
    readings that gives the levels printed for the latency to immobility.
- claim: fig1c-open-arm-time
  outcome: reproduced
  notes: F(3,40) = 5.521, p = 0.0029, the paper's F. Vehicle, 7-NI7 and 7-NI12 are 33.9, 31.7 and 43.8 s
    below control, p = 0.037, 0.043 and 0.0021 (a), 0.018, 0.022 and 0.0010 (b). The levels printed
    in the paper hold.
- claim: fig1d-open-arm-time-percent
  outcome: reproduced
  notes: F(3,40) = 5.452, p = 0.0031, the paper's F. Vehicle, 7-NI7 and 7-NI12 are 17.0, 17.5 and 21.5
    points below control, p = 0.039, 0.022 and 0.0029 (a), 0.020, 0.011 and 0.0015 (b).
  deviations:
  - The percentage is used as deposited, since closed arm time is not in the record.
- claim: epm-latency-total-entries-ns
  outcome: reproduced
  notes: Classic ANOVA p = 0.31 for the latency and 0.064 for total entries. Levene's test finds no
    unequal variances, mean- or median-centred. Welch's ANOVA, not called for by the paper's rule,
    would give p = 0.045 for the latency (controls 15.5 s, defeated groups 44.1 to 61.8 s) and 0.11.
- claim: fig2-social-interaction
  outcome: partially_reproduced
  assumed: true
  notes: F(3,40) = 4.802, p = 0.0060, the paper's F. Means 0.489 (control), 0.357 (vehicle), 0.310
    (7-NI7) and 0.338 (7-NI12). Over six pairs (a) 7-NI7 and 7-NI12 are below control (p = 0.0058 and
    0.028) and vehicle is not (0.097). Over three (b) all are (0.049, 0.0029 and 0.014), which would be
    reproduced. Games-Howell, which the paper does not name, gives the printed levels (0.029, 0.0056
    and 0.0094). Question for the authors, over which pairs Bonferroni was taken, and whether another
    test was used here.
  deviations:
  - Assumed that Bonferroni is over all six pairs (reading a). Methods 4.5 says only that post-hoc
    comparisons "were performed with Bonferroni". This is SPSS's option, and the only one of the two
    readings that gives the levels printed for the latency to immobility.
- claim: fig3a-tst-immobility
  outcome: reproduced
  notes: F(3,40) = 7.261, p = 0.00053, the paper's F. Vehicle, 7-NI7 and 7-NI12 are 41.6, 46.4 and 39.2 s
    below control, p = 0.0047, 0.0008 and 0.0055 (a), smaller under (b). The printed levels hold.
- claim: fig3b-tst-latency
  outcome: reproduced
  notes: F(3,40) = 5.714, p = 0.0024, the paper's F. Vehicle mice take 31.8 s longer than controls and 33.8
    and 34.7 s longer than 7-NI7 and 7-NI12, p = 0.018, 0.0071 and 0.0053 (a), 0.0092, 0.0035 and
    0.0027 (b).
- claim: short-term-7ni-no-rescue
  outcome: reproduced
  notes: None of the twelve comparisons is significant; every corrected p is 1 and the smallest
    uncorrected one is 0.17. %EOA recomputed from the entries gives the same. With 10 to 12 mice per
    group this is no detected difference, not equality.
- claim: ort-no-effect
  outcome: reproduced
  notes: F(3,40) = 0.160, p = 0.92 (Welch 0.91). Group means 24.6 to 30.6%. No unequal variances by either
    form of Levene's test.
- claim: fig4b-cpp-score
  outcome: reproduced
  notes: With all 39 mice F(3,35) = 4.157, p = 0.013, the paper's F. Vehicle is 97.9 s above control,
    p = 0.0084 (a) and 0.0042 (b); the 7-NI groups are not different (0.40 and 0.93, a; 0.20 and
    0.46, b). With the 37 mice left by the 33% to 66% rule, vehicle p = 0.0023 and 0.0012 and no 7-NI
    group is below 0.13.
  deviations: &cpp
  - The record holds one pre-C value per mouse, which is used. It does not say which of the three
    days it is.
  - The 33% to 66% rule (Methods 4.3.6) is applied to the drug-paired compartment over a 900 s session,
    as the time in the other compartment is not in the record.
- claim: cpp-score-7ni-vs-vehicle-ns
  outcome: reproduced
  notes: Vehicle is 44.4 s above 7-NI7 (p = 0.62) and 57.6 s above 7-NI12 (p = 0.20), corrected over six
    pairs; with 37 mice p = 0.36 and 0.17. Without correction the second is below 0.05 (0.033 and
    0.028).
  deviations: *cpp
- claim: fig4a-cpp-time-anova
  outcome: reproduced
  notes: With all 39 mice days F(1,35) = 9.259, p = 0.0044, and interaction F(3,35) = 4.157, p = 0.013,
    the paper's values; treatment p = 0.13. With 37 mice p = 0.017, 0.0043 and 0.30.
  deviations: *cpp
- claim: fig4a-cpp-only-vehicle-defeated
  outcome: reproduced
  notes: Vehicle gains 79.1 s, p = 0.00017 (a), 0.00068 (b) and 0.0047 (c). 7-NI7 gains 34.7 s (smallest
    p = 0.073), 7-NI12 21.5 s (0.24), and controls lose 18.7 s (0.38). With 37 mice the smallest p
    outside vehicle is 0.14.
  deviations: *cpp
- claim: table3-open-arm-time-defeat-behaviour
  outcome: reproduced
  measured: [0.401, 0.363, 0.366, -0.496, -0.431]
  notes: All six pairs have the stated sign with p from 0.0029 to 0.035. The printed 0.366 is that of %TOA
    (reading b); TOA and avoidance/flee, missing from Table 3, has r = 0.425, p = 0.012. The
    correlations with attack are not significant by rank (Spearman 0.22 and 0.19).
  deviations:
  - The row of avoidance/flee in Table 3 has one cell too few; both readings of 0.366 are shown and (b)
    matches.
- claim: table3-isi-defeat-behaviour
  outcome: partially_reproduced
  measured: -0.356
  notes: ISI and threat 1, r = -0.356, p = 0.039. ISI and attack 4, r = +0.369, p = 0.032, the value of
    Table 3 (reading b) and the opposite of the sign in the Results. The sentence is in error, not
    the table.
- claim: table3-defence-immobility-cpp
  outcome: reproduced
  measured: [0.345, 0.371]
  notes: Time immobile r = 0.345, p = 0.046 (34 mice). CPP score r = 0.371, p = 0.040 (31 mice), and 0.405,
    p = 0.027 under the 33% to 66% rule (30 mice).
  deviations: *cpp
- claim: table3-immobility-isi
  outcome: reproduced
  measured: 0.443
  notes: r = 0.443, p = 0.0087 over the 34 defeated mice (reading a). Over all 44 it is 0.580, outside the
    tolerance (reading b).
  deviations: &mice
  - The paper does not say in the sentence or the table which mice are meant; both readings of the
    criterion are shown.
- claim: cpp-open-arm-latency
  outcome: reproduced
  notes: r = 0.479, p = 0.0064 over the 31 defeated mice with a CPP value, and 0.475, p = 0.0022 over all 39.
    Under the 33% to 66% rule p = 0.0088 and 0.0025. By rank it is weaker in the defeated mice
    (Spearman 0.35, p = 0.052).
  deviations: *cpp
- claim: table3-open-arm-entries-isi
  outcome: reproduced
  measured: -0.381
  notes: r = -0.381, p = 0.026 over the 34 defeated mice (reading a). Over all 44 there is no correlation
    (r = -0.058, p = 0.71, reading b).
  deviations: *mice
- claim: table3-open-arm-measures-intercorrelated
  outcome: reproduced
  assumed: true
  measured: [0.960, 0.878, 0.821, 0.852, 0.888, 0.825]
  notes: All six r are within 0.001 of the printed ones over the 34 defeated mice (reading a), and within
    tolerance over all 44. With %EOA recomputed from the entries, r with entries is 0.912, just
    outside the tolerance, which would be partially reproduced.
  deviations:
  - Assumed that %EOA is the deposited column PEOA, though it disagrees with EOA and TOTALE in two mice.
    The r it gives are those of Table 3, so it is the column the paper used.
- claim: table2-defeat-behaviours-correlated
  outcome: reproduced
  measured: [-0.731, 0.613, 0.937, 0.638]
  notes: The four r are the paper's, each p < 0.001. One vehicle mouse, whose encounter began late (threat,
    attack and flight after 126 to 134 s), carries the last; without it the latencies of threat and
    attack have r = 0.161, p = 0.37, and those of attack and avoidance/flee r = 0.598.
findings:
- kind: metadata_error
  severity: critical
  statement: LDIPS, the latency to the first dip in the hole-board test, holds the same 12 values in the
    same order in the 7-NI7 + SD and 7-NI12 + SD groups. No other column repeats more than a few
    values between them. One group's data are missing and the other's stand in their place, and the
    files do not say which. The paper does not report this test.
  output: finding-ldips-copied
- kind: other
  about: data
  severity: major
  statement: PEOA, the percentage of open arm entries, does not follow from EOA and TOTALE in two mice (vehicle
    + SD mouse 7, 42.86 against 18.75; 7-NI7 + SD mouse 4, 40.00 against 57.14). It agrees in the
    other 42. Which of the three values is wrong cannot be told. The correlations of Table 3 use the
    column as deposited, and the comparison of the groups changes when it is recomputed.
  output: finding-peoa-inconsistent
- kind: metadata_insufficient
  severity: minor
  statement: The splash test values of vehicle + SD mouse 5 (TGR 98.1, LGR 25.975, FGR 17.25) are the means of
    mice 1 to 4 of the group, so they look filled in, not measured. The readme does not say so. The
    frequency, a count, is not a whole number.
  output: finding-splash-imputed
- kind: selection_undocumented
  about: data
  severity: minor
  statement: Five mice (2 control, 2 7-NI7 + SD, 1 7-NI12 + SD) have no place preference values and the files
    give no reason; the paper excludes three. Two mice that have values were in the drug-paired
    compartment for less than 33% of the 900 s session before conditioning (264.3 and 296.0 s), the
    paper's bound for exclusion, and the paper's degrees of freedom show they were analysed.
  output: finding-cpp-exclusions
- kind: metadata_error
  severity: minor
  statement: One mouse (7-NI12 + SD mouse 5) has no threat in episode 4 (THREAT4 = 0) with a latency of 0 s,
    where the other mice with a behaviour that did not occur have the full 300 s. The mean of Table 1
    includes the 0.
  output: finding-zero-latency
- kind: metadata_insufficient
  severity: minor
  statement: The readme does not describe DIPS, gives no units, and does not say which of the three
    pre-conditioning days PREC is. It names SUBM4 and LSUBM4 the columns that the table calls SUMB4 and
    LSUMB4. The table has no mouse identifier.
  output: finding-readme-gaps
- kind: methods_unavailable
  statement: Question for the authors. Over which pairs of groups was the Bonferroni correction taken, and was
    another post-hoc test used for open arm entries, their percentage and the social interaction
    index? For the other measures the printed levels are those of Bonferroni over all six pairs. For
    these three neither six nor three pairs gives them, while Games-Howell gives all of them for the
    percentage and the index and two of three for entries. Six pairs were assumed here.
  output: finding-posthoc-test
- kind: methods_unavailable
  statement: Question for the authors. Which value is the pre-conditioning time (the third day, or a mean of
    the three), to what time do the 33% and 66% of Methods 4.3.6 refer, and why do five mice lack a
    place preference score when three were excluded? The outcomes are the same with and without the
    two mice below 33% of 900 s.
  output: finding-cpp-exclusions
- kind: other
  about: paper
  statement: The Results give p < 0.05 for fewer open arm entries in the 7-NI7 + SD group than in controls. The
    data, which give the paper's F(3,40) = 3.801 exactly, have 6.5 against 8.3 entries, p = 0.15 before
    any correction.
  output: claim:fig1a-open-arm-entries
- kind: paper_inconsistency
  statement: The Results say that the index of social interaction correlated negatively with the resident's
    attack in the fourth episode. Table 3 prints r = 0.369 and the data give +0.369, so the sign in the
    text is wrong.
  output: claim:table3-isi-defeat-behaviour
- kind: paper_inconsistency
  statement: Methods 4.5 calls for Welch's ANOVA when variances are unequal, but the percentage of open arm
    entries and the social interaction index are reported with the classic F(3,40), though Levene's
    test (mean-centred) gives p = 0.012 and 0.034. Welch's ANOVA is significant for both, so the main
    effects stand.
  output: finding-paper-numbers
- kind: other
  about: paper
  statement: Small differences in printed numbers. The F for the percentage of open arm entries is 5.526 in the
    Results and 5.256 from the data, which looks like two digits exchanged. The SEMs of Table 1 are the SD
    divided by the square root of n - 1. Table 3 lacks the correlation of open arm time with
    avoidance/flee in episode 4 (r = 0.425) and that of the CPP score with open arm latency
    (r = 0.479), both of which the Results report.
  output: finding-paper-numbers
E
python - <<'E'
import re
p='attempts/martinez-caballero-2024-01.yaml'; s=open(p).read(); nb='notebook: reproduce_martinez_caballero_2024.ipynb'
s=re.sub(r'(- claim: (\S+)\n  outcome: \S+\n)',lambda m:m[1]+f'  {nb}\n  output: claim:{m[2]}\n',s)
s=re.sub(r'\n  output: finding',f'\n  {nb}\n  output: finding',s)
h,f=s.split('\nfindings:\n'); f=re.sub(r'\n  output: claim',f'\n  {nb}\n  output: claim',f)
s=h+'\nfindings:\n'+f
# write anchors out in full
import yaml
for a in('cpp','mice'):
    m=re.search(r'deviations: &%s\n((?:  .*\n)+?)(?=- claim)'%a,s); s=s.replace(f'deviations: &{a}\n','deviations:\n').replace(f'deviations: *{a}\n','deviations:\n'+m[1])
open(p,'w').write(s); d=yaml.safe_load(s); print(len(d['outcomes']),len(d['findings']))
E
python $TMPDIR/build.py attempts/martinez-caballero-2024-01.yaml
cat > $TMPDIR/readme.py <<'E'
import yaml
o=yaml.safe_load(open('attempts/martinez-caballero-2024-01.yaml'))['outcomes']
T={c['id']:' '.join(c['statement'].split()) for c in yaml.safe_load(open('claims/martinez-caballero-2024.yaml'))['claims']}
t='\n'.join(f"| `{x['claim']}` | {x['outcome'].replace('_',' ').capitalize()}{' (assumption)' if x.get('assumed') else ''} |" for x in o)
open('entries/martinez-caballero-2024/README.md','w').write(f'''# Martinez-Caballero et al. (2024) from Zenodo record 23646193

Tests the findings of [Martinez-Caballero et al. (2024)](https://doi.org/10.3390/ph17091203) on
[Zenodo record 23646193](https://zenodo.org/records/23646193), one table with the behavioural
measures of 44 mice in four groups: controls, and mice exposed to intermittent social defeat after
vehicle or one of two doses of 7-nitroindazole.

| Claim | Outcome |
|---|---|
{t}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The outcomes marked as resting on an assumption depend on which pairs the Bonferroni correction
covers, which the paper does not state, or on the percentage of open arm entries being used as
deposited, though it disagrees with the entries in two mice.

Checks made on the data: group sizes; the ranges of all 34 measures; CPP score against post-C minus
pre-C; times against the lengths of the tests; the 48 means of Table 1; repeated rows and columns;
%EOA against the entries. The problems found, the reasons for each outcome and the differences from
the paper's method are in
[`attempts/martinez-caballero-2024-01.yaml`](../../attempts/martinez-caballero-2024-01.yaml).

- `reproduce_martinez_caballero_2024.ipynb`: the analysis. It takes under a minute.
- `isd.py`: loading the table, and the ANOVAs, post-hoc comparisons and correlations.
''')
E
python $TMPDIR/readme.py
python tools/entry.py lock $E 2>&1 | tail -5; time python tools/entry.py all $E 2>&1 | tail -30
```

```
27 12
27 | Claim | Outcome |
|---|---|
| defeat-threat-declines | reproduced |
| defeat-threat-lower-7ni12 | reproduced |
| defeat-avoid-latency-shorter-7ni12 | reproduced |
| defeat-welch-latencies-ns | reproduced |
| defeat-coping-times-no-difference | reproduced |
| fig1a-open-arm-entries | partially reproduced |
| fig1b-open-arm-entries-percent | partially reproduced, on an assumption |
| fig1c-open-arm-time | reproduced |
| fig1d-open-arm-time-percent | reproduced |
| epm-latency-total-entries-ns | reproduced |
| fig2-social-interaction | partially reproduced, on an assumption |
| fig3a-tst-immobility | reproduced |
| fig3b-tst-latency | reproduced |
| short-term-7ni-no-rescue | reproduced |
| ort-no-effect | reproduced |
| fig4b-cpp-score | reproduced |
| cpp-score-7ni-vs-vehicle-ns | reproduced |
[... 18 more lines not kept]
```

**Agent**

Checks pass and the notebook runs in 12 s. Next I'll compare the executed outputs with my written conclusions and look at the figures.

**Agent calls Bash**

```bash
python - <<'E'
import nbformat,base64,os
n=nbformat.read('executed/martinez-caballero-2024/reproduce_martinez_caballero_2024.ipynb',4); k=0
for c in n.cells:
    if c.cell_type=='markdown' and c.source.startswith('**Result'): print('   >>',c.source); continue
    if c.cell_type!='code': continue
    print('=====',c.metadata.get('tags'))
    for o in c.outputs:
        if 'text' in o: print(o.text)
        elif 'data' in o and 'image/png' in o.data: k+=1; open(os.environ['TMPDIR']+f'/f{k}.png','wb').write(base64.b64decode(o.data['image/png']))
E
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/446cf42c-956c-44b0-afe4-211c374bcd6a/tool-results/bap8176eo.txt

Preview (first 2KB):
===== None
Zenodo record 23646193: 44 mice, 34 defeated, 39 with a CPP value, 37 of them within the 33% to 66% rule

===== ['sanity']
Mice per group, and mice with a value, by block of measures:
group                        Control  Vehicle+SD  7-NI7+SD  7-NI12+SD
mice                              10          10        12         12
maze (TOA)                        10          10        12         12
social interaction (ISI)          10          10        12         12
tail suspension (TIMMO)           10          10        12         12
object recognition (DI)           10          10        12         12
place preference (CPPSCORE)        8          10        10         11
defeat 1 (THREAT1)                 0          10        12         12
defeat 4 (THREAT4)                 0          10        12         12
hole board (DIPS)                 10          10        12         12
splash (TGR)                      10          10        12         12
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/446cf42c-956c-44b0-afe4-211c374bcd6a/tool-results/bap8176eo.txt; sed -n '55,330p' $F | cut -c1-190
```

```
Duplicated rows: 0

===== ['sanity']
CPPSCORE against POSTC - PREC, largest difference: 4.6e-14 s
Open plus closed arm time implied by TOA and PTOA: 89.3 to 213.6 s of a 300 s test
TIMMO + LIMMO, largest: 242.4 s of a 360 s test
AVOI + SUBM, largest: 249.4 s (episode 1), 285.5 s (episode 4), of a 300 s confrontation

Means of the defeat episodes, and the largest difference from the paper's Table 1:
measure  VEH 1  VEH 4  NI7 1  NI7 4  NI12 1  NI12 4  max diff
   AVOI  117.4  168.7  142.9  155.5    96.5   125.2     0.005
  LAVOI  26.52   5.15  4.642  4.317   2.692   2.675     0.005
   SUBM  15.64  20.86  9.505  15.39   14.27   17.54     0.005
  LSUBM  40.71   73.2  74.67  37.86   65.84   31.75  0.003333
 THREAT  15.89  10.32  14.01  8.319   6.838   6.403     0.005
LTHREAT  23.48  43.56  15.26  25.39   22.46   41.32     0.005
 ATTACK  40.96  36.47   35.1  29.09   31.18   26.04  0.004167
LATTACK  22.28   6.98  3.783  3.733   2.675   4.608  0.008333

===== ['finding-ldips-copied']
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/446cf42c-956c-44b0-afe4-211c374bcd6a/tool-results/bap8176eo.txt; sed -n '331,900p' $F | cut -c1-190; ls $TMPDIR/f*.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

```
either, nor without correction (p = 0.15), where the paper prints p < 0.05.
===== ['claim:fig1b-open-arm-entries-percent']
Deposited column PEOA
PEOA: classic F(3,40) = 5.256, p = 0.003752; Welch F(3,20.9) = 12.118, p = 8.187e-05; Levene p = 0.012 (mean-centred), 0.0217 (median-centred)
             n  mean    sd   sem
group                           
Control     10 43.94 5.098 1.612
Vehicle+SD  10 32.24 10.94 3.458
7-NI7+SD    12 29.26 15.77 4.553
7-NI12+SD   12 25.39 10.12  2.92
                         diff      t     p_unc      p_a      p_b
pair                                                            
Vehicle+SD - Control    -11.7   -2.3   0.02673   0.1604  0.08018
7-NI7+SD - Control     -14.68 -3.015  0.004446  0.02668  0.01334
7-NI12+SD - Control    -18.55  -3.81 0.0004684 0.002811 0.001405
Vehicle+SD - 7-NI7+SD   2.982 0.6126    0.5436        1      NaN
Vehicle+SD - 7-NI12+SD  6.855  1.408    0.1669        1      NaN
7-NI7+SD - 7-NI12+SD    3.872 0.8341    0.4092        1      NaN
Games-Howell against control (variant): {'Vehicle+SD': 0.04024, '7-NI7+SD': 0.03987, '7-NI12+SD': 0.00019}

[... 440 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python - <<'E'
import os
b=os.environ['TMPDIR']+'/build.py'; a='attempts/martinez-caballero-2024-01.yaml'
def sub(p,rs):
    s=open(p).read()
    for x,y in rs:
        assert x in s,(p,x); s=s.replace(x,y)
    open(p,'w').write(s)
sub(b,[('p = 0.0037 (the paper','p = 0.0038 (the paper'),('against 5.58 and 5.69','against 5.57 and 5.69'),('has r = 0.425. The','has r = 0.426. The'),
('''neither Bonferroni reading
gives the printed levels.''','''neither Bonferroni reading
gives all the printed levels.'''),
('The paper may have used it there; it does not say so.','''The paper may have used it there; it does not say so.

The support for (a) is not decisive. Over all 22 comparisons (b) matches 16 printed levels and (a) 15,
because for entries and the interaction index (b) puts vehicle mice below control at p < 0.05, as printed.
Results under both readings are given for every claim.''')])
sub(a,[('p = 0.0037 (printed','p = 0.0038 (printed'),('against 5.58 (vehicle)','against 5.57 (vehicle)'),('r = 0.425','r = 0.426'),('15.896','15.895'),
('No other column repeats more than a few\n    values between them.','No other column has more than one\n    row in common between them.'),
('readings that gives the levels printed for the latency to immobility.','readings that gives all the levels printed for the latency to immobility. The support is not decisive;\n    over the 22 printed comparisons (b) matches 16 levels and (a) 15.')])
E
E=entries/martinez-caballero-2024
python $TMPDIR/build.py attempts/martinez-caballero-2024-01.yaml | head -1; python $TMPDIR/readme.py
python tools/entry.py all $E 2>&1 | tail -4 && python tools/entry.py handover $E 2>&1 | tail -5
ls executed/martinez-caballero-2024/handover; grep -c 'Result:' executed/martinez-caballero-2024/handover/*.ipynb
grep -nwi 'rather' $E/*.{py,md,ipynb,yaml} attempts/martinez-caballero-2024-01.yaml; grep -n '—' $E/*.{py,md,ipynb,yaml} attempts/martinez-caballero-2024-01.yaml; git status --short | head; date -u
```

```
27 | Claim | Outcome |
Installed kernelspec registry-martinez-caballero-2024 in executed/martinez-caballero-2024/.venv/share/jupyter/kernels/registry-martinez-caballero-2024
0 error(s)
pass  reproduce_martinez_caballero_2024.ipynb  (12 s)
wrote executed/martinez-caballero-2024/handover
isd.py
martinez-caballero-2024.yaml
reproduce_martinez_caballero_2024.ipynb
0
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
Sun Dec 27 13:40:06 UTC 2026
```

**Agent**

The attempt on martinez-caballero-2024 is finished: of 27 claims, 23 are reproduced, 4 partially reproduced, and none blocked or failed. The entry passes its checks with 0 errors and runs clean, and the handover package is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| defeat-threat-declines | reproduced |
| defeat-threat-lower-7ni12 | reproduced |
| defeat-avoid-latency-shorter-7ni12 | reproduced |
| defeat-welch-latencies-ns | reproduced |
| defeat-coping-times-no-difference | reproduced |
| fig1a-open-arm-entries | **partially reproduced** |
| fig1b-open-arm-entries-percent | **partially reproduced** (assumption) |
| fig1c-open-arm-time | reproduced |
| fig1d-open-arm-time-percent | reproduced |
| epm-latency-total-entries-ns | reproduced |
| fig2-social-interaction | **partially reproduced** (assumption) |
| fig3a-tst-immobility | reproduced |
| fig3b-tst-latency | reproduced |
| short-term-7ni-no-rescue | reproduced |
| ort-no-effect | reproduced |
| fig4b-cpp-score | reproduced |
| cpp-score-7ni-vs-vehicle-ns | reproduced |
| fig4a-cpp-time-anova | reproduced |
| fig4a-cpp-only-vehicle-defeated | reproduced |
| table3-open-arm-time-defeat-behaviour | reproduced |
| table3-isi-defeat-behaviour | **partially reproduced** |
| table3-defence-immobility-cpp | reproduced |
| table3-immobility-isi | reproduced |
| cpp-open-arm-latency | reproduced |
| table3-open-arm-entries-isi | reproduced |
| table3-open-arm-measures-intercorrelated | reproduced (assumption) |
| table2-defeat-behaviours-correlated | reproduced |

This is the paper's own data. The printed F and r values I compared come back to rounding, except the F for `%EOA`, and so do all 48 group means of Table 1.

**Why four are partial:**
- **fig1a:** the 7-NI7 group does not differ from control even without correction (p = 0.15), but the paper prints p < 0.05.
- **fig1b and fig2:** vehicle mice miss significance when Bonferroni covers all six pairs.
- **table3-isi:** the correlation with attack is +0.369, as in Table 3. The Results text calls it negative.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** `LDIPS` (hole-board latency) holds the same 12 values, in the same order, in both 7-NI groups. The files do not say which group they belong to. The paper does not report this test.
- **Major:** `PEOA` (`%EOA`) does not follow from the entry counts in two mice.
- **Minor:**
  - Three splash-test values of one mouse are the means of the four mice above it.
  - Five mice have no place preference score and no reason is given.
  - Two mice that were analysed fall below the paper's 33% bound, taken over a 900 s session.
  - One mouse with no threat has a latency of 0 s, where other absent behaviours have 300 s.
  - The readme has gaps and misnames two columns.

**Assumptions**
- **Bonferroni covers all six pairs.** This decides fig2, which would be reproduced with three pairs. The support is not decisive: six pairs match 15 of the 22 printed significance levels and three pairs match 16. Only six pairs give all the levels printed for latency to immobility.
- **`%EOA` is used as deposited.** It gives the paper's Table 3 correlations; the recomputed values do not. fig1b rests on both assumptions, and table3-open-arm-measures on this one.

**Questions for the paper's authors**
- Which pairs did Bonferroni cover, and was another test used for `EOA`, `%EOA` and `ISI`? Games-Howell gives every printed level for `%EOA` and `ISI`, and two of three for `EOA`.
- Which pre-conditioning day is `PREC`, how was the 33% to 66% rule applied, and why do five mice lack a score when three were excluded?

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **Two rules for multiple readings.** Under Reader, a match under any reading counts for an ambiguous number; for a method detail, all readings must agree. I treated the Bonferroni family as a method detail.
2. **Data that contradict themselves.** Nothing says which to use when a deposited column disagrees with its own source columns. I used the deposited one, showed both, and marked it as an assumption.
3. **Severity of an error in an unreported measure.** The scale does not consider whether the paper uses the column. I rated `LDIPS` critical because nothing in the files shows the error.
4. **Paper contradicted by its own data.** No finding kind fits when the files are sound but a printed p value cannot follow from them. I used `other`, about the paper.
5. **Evidence for an assumption reaches the verifier.** Handover removes only "Result" cells and the summary, so my post-hoc comparison section stays in. I left it, since the verifier has to judge the assumption.

## 4. Runtime and failures

The notebook runs in 12 s, and the work ended at 13:40 UTC. No analysis failed. `git status` lists untracked dotfiles in the repository root, such as `.bashrc` and `.mcp.json`. They look like sandbox placeholders, so the workflow should stage files by name.

The files to commit are `entries/martinez-caballero-2024/` and `attempts/martinez-caballero-2024-01.yaml`.

## End of run

32 turns, 9 minutes, $3.08 at API prices, result: success.
