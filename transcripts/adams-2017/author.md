# adams-2017 · author · run 47007491818

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (68.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/850c11dd-b26d-491e-a869-7e7c02752a95/tool-results/blr8jlk9l.txt

Preview (first 2KB):
Thu Dec  3 01:05:00 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/850c11dd-b26d-491e-a869-7e7c02752a95/tool-results/blr8jlk9l.txt"
}
```

```
1	Thu Dec  3 01:05:00 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 1011 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/adams-2017.yaml; ls paper; ls entries/fouke-2025; cat papers/datasets/adams-2017.yaml; ls targets | head; grep -rl tappy targets | head
```

```
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
#
# Data the paper used.
# - Group A, the Tappy cohort (the dataset). 217 participants who installed the Tappy keylogger on
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -80; grep -n -A40 "PhysioNet" docs/archives.md | head -120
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
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/design.md; head -c 6000 docs/design.md
```

```
286 docs/design.md
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
[... 114 more lines not kept]
```

**Agent**

Now the example entry.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; head -c 3000 omr.py; python -c "
import json;nb=json.load(open('reproduce_fouke_2025.ipynb'))
for c in nb['cells'][:12]: print(c['cell_type'],c.get('metadata',{}).get('tags'),''.join(c['source'])[:1500]);print('----')
"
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
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/fouke-2025-01.yaml | head -150; ls questions | head -3; python -c "
import json;d=json.load(open('targets/physionet.json'));
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'tappy' in json.dumps(x)[:300]]
print(json.dumps(t,indent=1)[:5000])"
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
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^[a-z_]*:" attempts/fouke-2025-01.yaml; sed -n '/^findings:/,/^verifications:/p' attempts/fouke-2025-01.yaml | head -60; ls schemas; cat questions/README.md | head -40; ls tools
```

```
1:schema_version: 3
2:id: fouke-2025-01
3:datasets:
9:paper: doi:10.1016/j.cub.2025.04.027
10:date: 2026-10-14
11:entry: fouke-2025
12:provenance:
23:inputs:
35:outcomes:
244:findings:
314:verifications:
626:findings_review:
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
[... 110 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Bash**

```bash
cd  wc -c paper/*; sed -n '1,400p' paper/10.1371-journal.pone.0188226.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '400,700p' paper/10.1371-journal.pone.0188226.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; python -c "import pandas, fsspec, sklearn, scipy; print(pandas.__version__, sklearn.__version__)"; which uv; python --version; curl -sIL https://physionet.org/files/tappy/1.0.0/Archived-users.zip | grep -iE "^(HTTP|location|content-length)"; curl -s https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt | head -50; curl -s https://physionet.org/api/v1/project/published/ | python -c "import json,sys; d=json.load(sys.stdin); [print(x['slug'],x['version'],x.get('access_policy')) for x in d if x['slug'] in ('tappy','nqmitcsxpd','nqmitcsxpd')]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env && . env/bin/activate && uv pip install -q pandas numpy scipy scikit-learn fsspec aiohttp requests matplotlib 2>&1 | tail -2; python -c "import sklearn;print(sklearn.__version__)"; curl -s https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt | grep -v data_MIT; curl -s https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt | wc -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import io, zipfile, hashlib, requests, pandas as pd
base="https://physionet.org/files/tappy/1.0.0/"
for f,sha in [("Archived-users.zip","a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd"),("Archived-Data.zip","d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580")]:
    b=requests.get(base+f).content
    print(f,len(b),hashlib.sha256(b).hexdigest()==sha)
    z=zipfile.ZipFile(io.BytesIO(b)); n=z.namelist(); print(len(n), n[:5], n[-3:])
    open(f,'wb').write(b)  # temp exploration only
z=zipfile.ZipFile("Archived-users.zip")
nm=[x for x in z.namelist() if x.endswith('.txt')]
print(z.read(nm[0]).decode())
print(z.read(nm[1]).decode())
z=zipfile.ZipFile("Archived-Data.zip")
nm=[x for x in z.namelist() if x.endswith('.txt')]
print(z.read(nm[0])[:1500].decode())
EOF
```

```
Archived-users.zip 73032 True
228 ['Archived users/', 'Archived users/User_0EA27ICBLF.txt', 'Archived users/User_0QAZFRHQHW.txt', 'Archived users/User_0WTDIGPSBZ.txt', 'Archived users/User_1HOEBIGASW.txt'] ['Archived users/User_ZWHGXDUDLG.txt', 'Archived users/User_ZY9CCHSPF2.txt', 'Archived users/User_ZYWLN4JVLA.txt']
Archived-Data.zip 89176393 True
623 ['Tappy Data/', 'Tappy Data/0EA27ICBLF_1607.txt', 'Tappy Data/0EA27ICBLF_1608.txt', 'Tappy Data/0NMZ9JBBHI_1608.txt', 'Tappy Data/0NMZ9JBBHI_1609.txt'] ['Tappy Data/ZY9CCHSPF2_1612.txt', 'Tappy Data/ZY9CCHSPF2_1701.txt', 'Tappy Data/ZYWLN4JVLA_1701.txt']
BirthYear: 1952
Gender: Female
Parkinsons: True
Tremors: True
DiagnosisYear: 2000
Sided: Left
UPDRS: Don't know
Impact: Severe
Levadopa: True
DA: True
MAOB: False
Other: False

BirthYear: 1959
Gender: Female
Parkinsons: False
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import io, zipfile, pandas as pd, numpy as np, time, resource
t=time.time()
z=zipfile.ZipFile("Archived-Data.zip")
nm=[x for x in z.namelist() if x.endswith('.txt')]
tot=sum(i.file_size for i in z.infolist()); print('uncompressed MB',tot/1e6, len(nm))
bad=0; ncols={}
frames=[]
for n in nm:
    txt=z.read(n).decode('latin-1')
    lines=txt.splitlines()
    for l in lines:
        k=len(l.rstrip('\t').split('\t')); ncols[k]=ncols.get(k,0)+1
print(ncols, time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
```

```
uncompressed MB 549.701714 622
{8: 9316856, 7: 2} 6.345292329788208 0.17708
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import io, zipfile, pandas as pd, numpy as np, time, resource
t=time.time()
z=zipfile.ZipFile("Archived-Data.zip")
nm=[x for x in z.namelist() if x.endswith('.txt')]
dfs=[]
for n in nm:
    d=pd.read_csv(io.BytesIO(z.read(n)),sep='\t',header=None,names=['user','date','ts','hand','hold','dir','lat','flight','x'],dtype=str,on_bad_lines='warn',encoding='latin-1')
    d['file']=n.split('/')[-1]
    dfs.append(d)
df=pd.concat(dfs,ignore_index=True)
print(len(df), time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(df.hand.value_counts().head(20))
print(df['dir'].value_counts().head(30))
for c in ['hold','lat','flight']:
    v=pd.to_numeric(df[c],errors='coerce'); print(c, v.isna().sum(), v.describe().round(1).to_dict()); print(df.loc[v.isna(),c].value_counts().head(5))
print('x col nonnull', df.x.notna().sum(), df.x.dropna().unique()[:5])
fu=df.file.str.split('_').str[0]; print('user!=filename', (fu!=df.user).sum()); print(df.loc[fu!=df.user,['user','file']].drop_duplicates().head(10))
df.to_pickle('raw.pkl')
EOF
```

```
9316858 8.037119150161743 2.15566
hand
L             4389390
R             3309159
S             1617987
161128              6
161116              6
170221              5
160822              4
160830              4
160831              4
160905              4
160912              4
160816              4
161016              4
QEYMRM1ZSM          4
170220              3
160823              3
160826              3
160924              3
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import io, zipfile, pandas as pd, numpy as np
z=zipfile.ZipFile("Archived-users.zip")
rows=[]
for n in z.namelist():
    if not n.endswith('.txt'): continue
    d={'id':n.split('User_')[1][:-4]}
    for l in z.read(n).decode('latin-1').splitlines():
        if ':' in l:
            k,v=l.split(':',1); d[k.strip()]=v.strip()
    rows.append(d)
u=pd.DataFrame(rows); print(len(u), u.columns.tolist())
for c in u.columns[1:]:
    print(c, u[c].value_counts(dropna=False).to_dict() if u[c].nunique()<30 else u[c].nunique())
u.to_pickle('users.pkl')
df=pd.read_pickle('raw.pkl')
fu=df.file.str.split('_').str[0]
ids=set(fu); print('data users',len(ids),'users files',len(set(u.id)),'data w/o user',len(ids-set(u.id)),'users w/o data',len(set(u.id)-ids))
print(sorted(ids-set(u.id))[:20])
print(pd.crosstab(u.Parkinsons,u.Impact))
EOF
```

```
227 ['id', 'BirthYear', 'Gender', 'Parkinsons', 'Tremors', 'DiagnosisYear', 'Sided', 'UPDRS', 'Impact', 'Levadopa', 'DA', 'MAOB', 'Other']
BirthYear 45
Gender {'Male': 123, 'Female': 104}
Parkinsons {'True': 169, 'False': 58}
Tremors {'False': 123, 'True': 104}
DiagnosisYear {'------': 55, '2016': 38, '2015': 25, '': 19, '2014': 13, '2013': 12, '2012': 10, '2017': 8, '2008': 7, '2009': 6, '2010': 5, '2004': 5, '2007': 5, '2006': 4, '2000': 2, '2003': 2, '1996': 2, '2005': 2, '2011': 2, '1998': 1, '1995': 1, '1992': 1, '1991': 1, '2002': 1}
Sided {'None': 108, 'Right': 60, 'Left': 59}
UPDRS {"Don't know": 219, '3': 3, '2': 2, '4': 2, '1': 1}
Impact {'Medium': 74, 'Mild': 70, '------': 55, 'Severe': 24, '': 4}
Levadopa {'False': 115, 'True': 112}
DA {'False': 194, 'True': 33}
MAOB {'False': 212, 'True': 15}
Other {'False': 158, 'True': 69}
data users 266 users files 227 data w/o user 49 users w/o data 10
['0NMZ9JBBHI', '1BMKGIOSHF', '3HYXJCTCNT', '4IE6CIRI0V', '55KMBQR3HH', '6VH7AFDQ32', '7OIX84KINL', '9ALACHPPUR', '9IA0YLPHU2', 'A0K1FZANZN', 'AEKGFUEQUU', 'EAGGQIYQYT', 'GDGG19NBH7', 'HSOCXZDCZM', 'JZVDCNBT1S', 'KE21ILBSOI', 'KLM4CVXNRB', 'L9ULZGDITG', 'LIPRETG9WY', 'M6MUS5WY6N']
Impact         ------  Medium  Mild  Severe
Parkinsons                                 
False       0      55       0     3       0
True        4       0      74    67      24
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
u=pd.read_pickle('users.pkl'); df=pd.read_pickle('raw.pkl')
df['fu']=df.file.str.split('_').str[0]
valid=(df.user==df.fu)&df.hand.isin(list('LRS'))&df['dir'].isin(['LL','LR','RL','RR','LS','SL','RS','SR','SS'])
for c in ['hold','lat','flight']: df[c]=pd.to_numeric(df[c],errors='coerce')
valid&=df[['hold','lat','flight']].notna().all(1)
print('invalid rows',(~valid).sum())
d=df[valid]
print('hold quantiles',d.hold.quantile([0,.001,.01,.5,.99,.999,1]).round(1).tolist())
print('neg hold',(d.hold<=0).sum(),'hold>2000',(d.hold>2000).sum(), 'lat>800', (d.lat>800).mean())
# flight vs lat-hold(prev)
print('lat - flight - prevhold', ((d.lat - d.flight) - d.hold.shift()).abs().describe().round(2).to_dict())
print('unique hold fractional', np.unique(np.round(d.hold.values[:100000]%1,1))[:20])
cnt_all=df.groupby('fu').size(); cnt_valid=d.groupby('fu').size()
cnt_LR=d[d.hand.isin(['L','R'])].groupby('fu').size()
u=u.set_index('id')
u['n_all']=cnt_all; u['n_valid']=cnt_valid; u['n_LR']=cnt_LR
uw=u[u.n_all.notna()]
print('users with data and metadata',len(uw)); print(uw.Parkinsons.value_counts().to_dict(), pd.crosstab(uw.Parkinsons,uw.Impact), uw.Gender.value_counts().to_dict())
for col in ['n_all','n_valid','n_LR']:
    s=uw[(uw[col]>=2000)&(uw.Levadopa=='False')&((uw.Parkinsons=='False')|(uw.Impact=='Mild'))]
    pd_=s[s.Parkinsons=='True']
    print(col,len(s),'PD',len(pd_),'ctrl',(s.Parkinsons=='False').sum(), s.Gender.value_counts().to_dict(),'trem',(pd_.Tremors=='True').sum(), pd_.Sided.value_counts().to_dict())
u.to_pickle('users2.pkl')
EOF
```

```
<stdin>:6: Pandas4Warning: Starting with pandas version 4.0 all arguments of all will be keyword-only.
invalid rows 834
hold quantiles [-86399920.0, 0.0, 15.6, 101.6, 296.9, 445.3, 13594420.0]
neg hold 14145 hold>2000 779 lat>800 0.0
lat - flight - prevhold {'count': 9316023.0, 'mean': 105.92, 'std': 63613.68, 'min': 0.0, '25%': 0.0, '50%': 0.1, '75%': 31.3, 'max': 86400061.0}
unique hold fractional [0.  0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9]
users with data and metadata 217
{'True': 162, 'False': 55} Impact         ------  Medium  Mild  Severe
Parkinsons                                 
False       0      52       0     3       0
True        4       0      70    64      24 {'Male': 116, 'Female': 101}
n_all 52 PD 19 ctrl 33 {'Male': 26, 'Female': 26} trem 10 {'Right': 8, 'Left': 7, 'None': 4}
n_valid 52 PD 19 ctrl 33 {'Male': 26, 'Female': 26} trem 10 {'Right': 8, 'Left': 7, 'None': 4}
n_LR 50 PD 19 ctrl 31 {'Female': 26, 'Male': 24} trem 10 {'Right': 8, 'Left': 7, 'None': 4}
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
u=pd.read_pickle('users2.pkl')
print(u[(u.Parkinsons=='True')&(~u.Impact.isin(['Mild','Medium','Severe']))])
print(u[(u.Parkinsons=='False')&(u.Impact=='Mild')])
print(u[u.n_all.isna()][['Parkinsons','Impact','Levadopa']])
df=pd.read_pickle('raw.pkl'); lat=pd.to_numeric(df.lat,errors='coerce')
print('lat>800 count',(lat>800).sum(), (lat>800).mean(), 'lat>=1000',(lat>=1000).sum(), lat.quantile([.9,.99,.999,.9999]).tolist())
EOF
```

```
BirthYear  Gender Parkinsons  ...     n_all   n_valid      n_LR
id                                       ...                              
3MZWDTW7CC            Female       True  ...   49020.0   49011.0   41766.0
QDV7XQWLI7      1938    Male       True  ...     412.0     412.0     347.0
WY25WHLA9D              Male       True  ...    1510.0    1510.0    1273.0
ZEA4RST93H              Male       True  ...  128069.0  128066.0  105528.0

[4 rows x 15 columns]
           BirthYear  Gender Parkinsons  ...    n_all  n_valid     n_LR
id                                       ...                           
LA6KW35OXK      1958  Female      False  ...  79456.0  79452.0  74642.0
UH6FQWXIZI      1936    Male      False  ...  16591.0  16586.0  13360.0
VCFUOTMSKT      1986    Male      False  ...   6866.0   6864.0   5885.0

[3 rows x 15 columns]
           Parkinsons  Impact Levadopa
id                                    
0WTDIGPSBZ      False  ------    False
1WMVCCU4RH       True  Medium    False
3LBXTMXULC       True  Medium    False
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
u=pd.read_pickle('users2.pkl')
print(u.loc[['3MZWDTW7CC','QDV7XQWLI7','WY25WHLA9D','ZEA4RST93H']])
EOF
```

```
BirthYear  Gender Parkinsons Tremors DiagnosisYear Sided       UPDRS Impact Levadopa     DA   MAOB  Other     n_all   n_valid      n_LR
id                                                                                                                                                
3MZWDTW7CC            Female       True   False                None  Don't know           False  False  False  False   49020.0   49011.0   41766.0
QDV7XQWLI7      1938    Male       True   False          2016  None  Don't know           False  False  False   True     412.0     412.0     347.0
WY25WHLA9D              Male       True   False                Left  Don't know            True  False  False  False    1510.0    1510.0    1273.0
ZEA4RST93H              Male       True    True                None  Don't know            True  False  False  False  128069.0  128066.0  105528.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && date -u && python - <<'EOF'
import pandas as pd, requests
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
b="https://physionet.org/files/nqmitcsxpd/1.0.0/"
for f in ["MIT-CS1PD/GT_DataPD_MIT-CS1PD.csv","MIT-CS2PD/GT_DataPD_MIT-CS2PD.csv"]:
    g=pd.read_csv(b+f); print(f,g.shape); print(g.head(5)); print(g.describe(include='all').T)
print(requests.get(b+"nqDataLoader.py").text[:4000])
d=pd.read_csv(b+"MIT-CS1PD/data_MIT-CS1PD/1401978395.067_003_014.csv",header=None); print(d.head(20)); print(d.shape); print(d[0].value_counts().head(60))
EOF
```

```
Thu Dec  3 01:08:34 UTC 2026
MIT-CS1PD/GT_DataPD_MIT-CS1PD.csv (31, 9)
   pID     gt  updrs108  afTap    sTap   nqScore  typingSpeed                      file_1                      file_2
0   11   True     14.25    NaN  162.25  0.117543   189.372549  1402930351.011_001_014.csv  1403706430.011_003_014.csv
1   60  False      2.00    NaN  162.25  0.070350    60.533333  1402932300.060_001_014.csv  1403708258.060_003_014.csv
2   67   True     25.25    NaN  133.75  0.223411    54.333333  1401117235.067_001_014.csv  1401978395.067_003_014.csv
3   68  False      6.00    NaN  159.00  0.074973    71.800000  1401114972.068_001_014.csv  1401980765.068_003_014.csv
4   70   True     26.25    NaN  113.50  0.175751    39.614035  1404311419.070_001_014.csv  1404743687.070_003_014.csv
            count unique                         top freq        mean        std       min        25%       50%         75%        max
pID          31.0    NaN                         NaN  NaN   79.483871  16.169665      11.0       73.5      81.0        88.5       99.0
gt             31      2                        True   18         NaN        NaN       NaN        NaN       NaN         NaN        NaN
updrs108     31.0    NaN                         NaN  NaN   13.951613  12.004759       0.0      2.625     13.75       22.75       39.5
afTap        22.0    NaN                         NaN  NaN  114.159091  33.645787      49.5      95.25     104.5    135.6875      213.0
sTap         31.0    NaN                         NaN  NaN  161.209677  19.790896     113.5      151.5     159.5     176.125     196.75
nqScore      31.0    NaN                         NaN  NaN    0.110085     0.0582  0.034513   0.072662  0.086308    0.149538   0.273473
typingSpeed  31.0    NaN                         NaN  NaN   106.45396  51.760296      33.5  75.461404  92.37037  117.666667  249.72549
file_1         31     31  1402930351.011_001_014.csv    1         NaN        NaN       NaN        NaN       NaN         NaN        NaN
file_2
[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import requests, json
nb=requests.get("https://physionet.org/files/nqmitcsxpd/1.0.0/readme.ipynb").json()
for c in nb['cells']: print(c['cell_type'], ''.join(c['source'])[:3000]); print('---')
EOF
curl -s https://physionet.org/content/nqmitcsxpd/1.0.0/ | python -c "import sys,re,html; t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t)); i=t.find('Abstract'); print(t[i:i+6000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, io, requests, hashlib, time
from concurrent.futures import ThreadPoolExecutor
pd.set_option('display.width',250)
b="https://physionet.org/files/nqmitcsxpd/1.0.0/"
sums=dict((l.split()[1],l.split()[0]) for l in requests.get(b+"SHA256SUMS.txt").text.splitlines())
t=time.time()
def get(p):
    r=requests.get(b+p).content; assert hashlib.sha256(r).hexdigest()==sums[p]; return p,r
files=[p for p in sums if '/data_' in p]
with ThreadPoolExecutor(8) as ex: raw=dict(ex.map(get,files))
print(len(raw), time.time()-t)
import pickle; pickle.dump(raw,open('nq.pkl','wb'))
keys=pd.Series(np.concatenate([pd.read_csv(io.BytesIO(v),header=None)[0].astype(str).values for v in raw.values()])).value_counts()
print(keys.to_string())
EOF
```

```
116 8.022205829620361
space             29366
e                 17067
a                 16063
o                 14128
n                  9173
r                  9015
l                  8778
s                  8748
i                  7011
d                  6288
u                  6240
t                  4795
BackSpace          4064
c                  3859
p                  3553
b                  3157
m                  3093
Shift_L            1526
g                  1498
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, io, pickle
raw=pickle.load(open('nq.pkl','rb'))
b="https://physionet.org/files/nqmitcsxpd/1.0.0/"
left=set('qwertasdfgzxcvb'); right=set('yuiophjklnm')
rows=[]
for ds in ['MIT-CS1PD','MIT-CS2PD']:
    g=pd.read_csv(b+f"{ds}/GT_DataPD_{ds}.csv")
    for _,r in g.iterrows():
        for fc in [c for c in g.columns if c.startswith('file')]:
            d=pd.read_csv(io.BytesIO(raw[f"{ds}/data_{ds}/{r[fc]}"]),header=None)
            k=d[0].astype(str)
            kl=k.str.lower()
            letters=kl.isin(left|right)|(k=='space')
            rows.append(dict(ds=ds,pID=r.pID,gt=r.gt,updrs=r.updrs108,rep=fc,n_all=len(d),n_letters=int(letters.sum()),n_LR=int(kl.isin(left|right).sum())))
t=pd.DataFrame(rows)
print(t.groupby(['ds','rep']).n_all.describe())
s=t.groupby(['ds','pID','gt','updrs']).agg(n_first=('n_all','first'),n_let_first=('n_letters','first'),n_all_sum=('n_all','sum'),n_let_sum=('n_letters','sum'),n_files=('rep','size')).reset_index()
print(s.groupby(['ds','gt']).size())
mild=(~s.gt)|(s.updrs<20)
print('mild PD by ds', s[mild&s.gt].groupby('ds').size().to_dict(), 'controls',(~s.gt).groupby(s.ds).sum().to_dict())
for col in ['n_first','n_let_first','n_all_sum','n_let_sum']:
    for dsset in [['MIT-CS1PD','MIT-CS2PD'],['MIT-CS2PD']]:
        x=s[mild&(s[col]>=500)&s.ds.isin(dsset)]
        print(col,dsset,len(x),'PD',x.gt.sum(),'ctrl',(~x.gt).sum())
print(s.sort_values('n_let_first').head(15).to_string())
t.to_pickle('nqcounts.pkl')
EOF
```

```
Exit code 1
                  count         mean         std  ...     50%     75%     max
ds        rep                                     ...                        
MIT-CS1PD file_1   31.0  1424.225806  647.513949  ...  1212.0  1452.5  3311.0
          file_2   31.0  1563.903226  711.014081  ...  1369.0  1776.5  3501.0
MIT-CS2PD file_1   54.0  1571.870370  703.676573  ...  1556.5  1927.0  3652.0

[3 rows x 8 columns]
Traceback (most recent call last):
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/pandas/core/algorithms.py", line 1771, in safe_sort
    sorter = values.argsort()
TypeError: '<' not supported between instances of 'method' and 'method'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/_core/fromnumeric.py", line 54, in _wrapfunc
    return bound(*args, **kwds)
TypeError: '<' not supported between instances of 'method' and 'method'

[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np, io, pickle
pd.set_option('display.width',250)
raw=pickle.load(open('nq.pkl','rb'))
b="https://physionet.org/files/nqmitcsxpd/1.0.0/"
left=set('qwertasdfgzxcvb'); right=set('yuiophjklnm')
rows=[]
for ds in ['MIT-CS1PD','MIT-CS2PD']:
    g=pd.read_csv(b+f"{ds}/GT_DataPD_{ds}.csv")
    for _,r in g.iterrows():
        for fc in [c for c in g.columns if c.startswith('file')]:
            d=pd.read_csv(io.BytesIO(raw[f"{ds}/data_{ds}/{r[fc]}"]),header=None)
            k=d[0].astype(str); kl=k.str.lower()
            letters=kl.isin(left|right)|(k=='space')
            rows.append(dict(ds=ds,pID=r['pID'],pd_=bool(r['gt']),updrs=r['updrs108'],rep=fc,n_all=len(d),n_letters=int(letters.sum())))
t=pd.DataFrame(rows)
s=t.groupby(['ds','pID','pd_','updrs']).agg(n_first=('n_all','first'),n_let_first=('n_letters','first'),n_all_sum=('n_all','sum'),n_let_sum=('n_letters','sum'),n_files=('rep','size')).reset_index()
print(s.groupby(['ds','pd_']).size())
mild=(~s.pd_)|(s.updrs<20)
print('mild PD by ds', s[mild&s.pd_].groupby('ds').size().to_dict(), 'controls',(~s.pd_).groupby(s.ds).sum().to_dict())
for col in ['n_first','n_let_first','n_all_sum','n_let_sum']:
    for dsset in [['MIT-CS1PD','MIT-CS2PD'],['MIT-CS2PD']]:
        x=s[mild&(s[col]>=500)&s.ds.isin(dsset)]
        print(col,dsset,len(x),'PD',x.pd_.sum(),'ctrl',(~x.pd_).sum())
print(s.sort_values('n_let_first').head(12).to_string())
print(s[s.pd_].sort_values('updrs').to_string())
EOF
```

```
ds         pd_  
MIT-CS1PD  False    13
           True     18
MIT-CS2PD  False    30
           True     24
dtype: int64
mild PD by ds {'MIT-CS1PD': 7, 'MIT-CS2PD': 14} controls {'MIT-CS1PD': 13, 'MIT-CS2PD': 30}
n_first ['MIT-CS1PD', 'MIT-CS2PD'] 61 PD 21 ctrl 40
n_first ['MIT-CS2PD'] 41 PD 14 ctrl 27
n_let_first ['MIT-CS1PD', 'MIT-CS2PD'] 61 PD 21 ctrl 40
n_let_first ['MIT-CS2PD'] 41 PD 14 ctrl 27
n_all_sum ['MIT-CS1PD', 'MIT-CS2PD'] 61 PD 21 ctrl 40
n_all_sum ['MIT-CS2PD'] 41 PD 14 ctrl 27
n_let_sum ['MIT-CS1PD', 'MIT-CS2PD'] 61 PD 21 ctrl 40
n_let_sum ['MIT-CS2PD'] 41 PD 14 ctrl 27
           ds   pID    pd_  updrs  n_first  n_let_first  n_all_sum  n_let_sum  n_files
74  MIT-CS2PD  1055  False   0.00      306          296        306        296        1
76  MIT-CS2PD  1057  False   0.00      328          322        328        322        1
71  MIT-CS2PD  1051  False   1.00      445          356        445        356        1
16  MIT-CS1PD    82   True  32.50      469          436       1052        997        2
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_pickle('raw.pkl')
df['fu']=df.file.str.split('_').str[0]
for c in ['hold','lat','flight']: df[c]=pd.to_numeric(df[c],errors='coerce')
v=(df.user==df.fu)&df.hand.isin(list('LRS'))&df['dir'].isin(['LL','LR','RL','RR','LS','SL','RS','SR','SS'])&df[['hold','lat','flight']].notna().all(axis=1)
d=df[v].copy()
# timestamps
t=pd.to_datetime(d.date+' '+d.ts,format='%y%m%d %H:%M:%S.%f',errors='coerce')
print('bad ts',t.isna().sum())
d['t']=t
d=d[t.notna()]
dt=d.groupby('file').t.diff().dt.total_seconds()*1000
same=(d.fu==d.fu.shift())
m=same&(dt>0)&(dt<790)
print('rows with prev dt<790', m.sum(), 'frac |lat-dt|<10ms', ((d.lat-dt).abs()<10)[m].mean(), 'median diff', (d.lat-dt)[m].median())
mm=same&(dt>=1000)
print('rows dt>1s', mm.sum(), 'lat for those quantiles', d.lat[mm].quantile([.1,.5,.9]).tolist())
print('backwards time', (dt<0).sum())
# file month vs date
fm=d.file.str.split('_').str[1].str[:4]; print('file month != date yymm', (fm!=d.date.str[:4]).sum())
print('hold <=0',(d.hold<=0).sum(),'hold<0',(d.hold<0).sum(),' >=5000',(d.hold>=5000).sum(), 'hold==0', (d.hold==0).sum())
print('hold step', np.sort(d.hold.unique())[:30])
# duplicates: same timestamp sequences across users
sig=d.groupby('fu').apply(lambda x: tuple(x.ts.values[:50]))
print('dup sigs', sig.duplicated(keep=False).sum())
dup_rows=d.duplicated(subset=['fu','date','ts','hand','hold','dir','lat','flight']).sum(); print('dup rows',dup_rows)
EOF
```

```
bad ts 0
rows with prev dt<790 7681866 frac |lat-dt|<10ms 0.19344844078248696 median diff -1.0
rows dt>1s 1422803 lat for those quantiles [156.3, 296.9, 531.3]
backwards time 9777
file month != date yymm 0
hold <=0 14145 hold<0 6  >=5000 643 hold==0 14139
hold step [-8.639992e+07 -8.639990e+07 -8.639985e+07 -8.639970e+07 -9.070300e+03
  0.000000e+00  1.000000e+00  1.100000e+00  2.000000e+00  2.100000e+00
  2.200000e+00  2.400000e+00  2.900000e+00  3.000000e+00  3.100000e+00
  3.200000e+00  3.400000e+00  3.900000e+00  4.000000e+00  4.200000e+00
  4.400000e+00  4.900000e+00  5.000000e+00  5.100000e+00  5.400000e+00
  5.900000e+00  6.000000e+00  6.100000e+00  6.300000e+00  6.800000e+00]
dup sigs 0
dup rows 178486
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_pickle('raw.pkl')
df['fu']=df.file.str.split('_').str[0]
for c in ['hold','lat','flight']: df[c]=pd.to_numeric(df[c],errors='coerce')
v=(df.user==df.fu)&df.hand.isin(list('LRS'))&df['dir'].isin(['LL','LR','RL','RR','LS','SL','RS','SR','SS'])&df[['hold','lat','flight']].notna().all(axis=1)
d=df[v].copy().reset_index(drop=True)
d['t']=pd.to_datetime(d.date+' '+d.ts,format='%y%m%d %H:%M:%S.%f')
same=(d.fu==d.fu.shift())
dt=(d.t-d.t.shift()).dt.total_seconds()*1000
dtn=(d.t.shift(-1)-d.t).dt.total_seconds()*1000
m=same&(dt>0)&(dt<790)
x=(d.lat-dt)[m]
print('lat-dt quantiles',x.quantile([.05,.1,.25,.5,.75,.9,.95]).round(1).tolist())
for name,val in [('flight - (lat-hold_prev)', d.flight-(d.lat-d.hold.shift())),('flight-(lat-hold)',d.flight-(d.lat-d.hold))]:
    print(name, (val[same].abs()<1).mean())
print(d.loc[100:130,['ts','hand','hold','dir','lat','flight']].assign(dt=dt[100:131]))
# duplicates
dd=d.duplicated(subset=['fu','date','ts','hand','hold','dir','lat','flight'],keep=False)
print('users with dup rows', d[dd].fu.nunique(), d[dd].groupby('fu').size().sort_values().tail(10).to_dict())
print('files per user per month dup?', d[dd].groupby(['fu','file']).size().head(10))
EOF
```

```
lat-dt quantiles [-199.7, -109.4, -38.3, -1.0, 24.2, 62.3, 86.1]
flight - (lat-hold_prev) 0.6587444628767729
flight-(lat-hold) 0.06920038068829182
               ts hand   hold dir    lat  flight       dt
100  18:48:42.172    L   70.3  RL  460.9   382.8   2703.0
101  18:48:43.117    S  101.6  RS  242.2   156.3    945.0
102  18:48:43.531    L   78.1  SL  437.5   335.9    414.0
103  18:48:44.570    L   70.3  RL  359.4   296.9   1039.0
104  18:48:44.781    S  117.2  LS  164.1    93.8    211.0
105  18:48:47.367    L   85.9  RL  359.4   289.1   2586.0
106  18:48:47.562    L  117.2  LL  164.1    78.1    195.0
107  18:48:47.977    S  125.0  LS  406.3   289.1    415.0
108  18:48:49.648    R   62.5  RR  335.9   273.4   1671.0
109  18:48:49.812    R   78.1  RR  140.6    78.1    164.0
110  18:49:00.812    L   85.9  LL  179.7    93.8  11000.0
111  18:49:01.055    S  101.6  LS  226.6   140.6    243.0
112  18:49:02.289    L   54.7  RL  468.8   437.5   1234.0
113  18:49:03.391    L   70.3  LL  351.6   273.4   1102.0
114  18:49:03.609    L   93.8  LL  195.3   125.0    218.0
115  18:49:03.805    S  117.2  LS  171.9    78.1    196.0
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && date -u && python - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_pickle('raw.pkl')
df['fu']=df.file.str.split('_').str[0]
for c in ['hold','lat','flight']: df[c]=pd.to_numeric(df[c],errors='coerce')
v=(df.user==df.fu)&df.hand.isin(list('LRS'))&df['dir'].isin(['LL','LR','RL','RR','LS','SL','RS','SR','SS'])&df[['hold','lat','flight']].notna().all(axis=1)
d=df[v].copy().reset_index(drop=True)
same=(d.fu==d.fu.shift())
print('dir first hand == prev row hand', (d['dir'].str[0]==d.hand.shift())[same].mean(), ' dir second == hand', (d['dir'].str[1]==d.hand).mean())
u=pd.read_pickle('users2.pkl')
sub=u[(u.n_all>=2000)&(u.Levadopa=='False')&((u.Parkinsons=='False')|(u.Impact.isin(['Mild',''])))].index
print(len(sub))
dup=d.duplicated(subset=['fu','date','ts','hand','hold','dir','lat','flight'])
g=pd.DataFrame({'n':d.groupby('fu').size(),'dup':dup.groupby(d.fu).sum()})
print(g.loc[sub].sort_values('dup').tail(8))
print('subset users with dup>0', (g.loc[sub].dup>0).sum(), 'n-dup<2000', ((g.n-g.dup)<2000).loc[sub].sum())
# do any users outside cross threshold? none since dedup only lowers
x=d[d.fu=='0EA27ICBLF']; print(x.file.value_counts()); xx=x[x.file=='0EA27ICBLF_1607.txt']; print(len(xx), xx.ts.is_monotonic_increasing)
# find the repeat structure
i=xx.index[xx.duplicated(subset=['date','ts','hold','lat'],keep='first')]; print('first dup idx', i[:3], xx.index[0])
EOF
```

```
Thu Dec  3 01:13:27 UTC 2026
dir first hand == prev row hand 0.8701813636635902  dir second == hand 1.0
53
                 n   dup
fu                      
BFXNVL50DC   55859   195
QXLSWXKHEX  199740   245
UH6FQWXIZI   16586   889
5USOYSDCXB   66094  2599
VCFUOTMSKT    6864  3233
OMCPRWYBSQ  144371  4601
QCFNDCZPQH  115310  7239
COK8G1W7JY  416916  7552
subset users with dup>0 32 n-dup<2000 0
file
0EA27ICBLF_1607.txt    142613
0EA27ICBLF_1608.txt     15817
Name: count, dtype: int64
142613 False
first dup idx Index([3648, 3649, 3650], dtype='int64') 0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://physionet.org/content/tappy/1.0.0/ | python -c "import sys,re,html; t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t)); i=t.find('Abstract'); print(t[i:i+5000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://physionet.org/content/tappy/1.0.0/ | python -c "import sys,re,html; t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t)); i=t.find('This is the keystroke'); print(len(t)); print(t[max(i-300,0):i+5000])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://physionet.org/content/tappy/1.0.0/ | python -c "import sys,re,html; t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t)); i=t.find('Introduction This keystroke'); print(t[i:i+3500])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
df=pd.read_pickle('raw.pkl')
df['fu']=df.file.str.split('_').str[0]
for c in ['hold','lat','flight']: df[c]=pd.to_numeric(df[c],errors='coerce')
v=(df.user==df.fu)&df.hand.isin(list('LRS'))&df['dir'].isin(['LL','LR','RL','RR','LS','SL','RS','SR','SS'])&df[['hold','lat','flight']].notna().all(axis=1)
d=df[v].copy().reset_index(drop=True)
d['t']=pd.to_datetime(d.date+' '+d.ts,format='%y%m%d %H:%M:%S.%f')
same=(d.fu==d.fu.shift())&(d['dir'].str[0]==d.hand.shift())
dt=(d.t-d.t.shift()).dt.total_seconds()*1000
m=same&(dt>0)&(dt<790)
x=(d.lat-dt)[m]
print(m.sum(),'lat-dt quantiles',x.quantile([.05,.1,.25,.5,.75,.9,.95]).round(1).tolist(), (x.abs()<20).mean())
# flight: lat - hold_prev
f=(d.flight-(d.lat-d.hold.shift()))[same]; print('flight=lat-prevhold within 1ms', (f.abs()<1).mean())
print('lat<flight?', (d.lat<d.flight).mean())
EOF
```

```
7529586 lat-dt quantiles [-164.8, -93.7, -32.1, -0.5, 26.9, 62.4, 86.3] 0.37914116393650327
flight=lat-prevhold within 1ms 0.7480035216623312
lat<flight? 0.15789815483515285
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/adams-2017/tappy.py",
 "content": "\"\"\"Loading, features and the ensemble classifier for the Tappy keystroke data (PhysioNet tappy 1.0.0).\n\nAdams WR (2017), PLoS ONE 12(11): e0188226, doi:10.1371/journal.pone.0188226. Group B is the\nneuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0), the paper's ref 44.\n\nFiles are read whole into memory from https://physionet.org/files/<slug>/<version>/<path> and\nchecked against the SHA-256 in the version's SHA256SUMS.txt; nothing is written to disk.\n\nWhere the parameters come from (claims file = claims/adams-2017.yaml, whose header names the open\ndetails O1 to O9):\n\n- Columns of the keystroke files: the project page (UserKey, Date, Timestamp, Hand, Hold time,\n  Direction, Latency time, Flight time). The files are tab separated, not comma separated as the\n  page says. Lines that do not parse (wrong user key, hand or direction, or a non-numeric time)\n  are dropped and counted.\n- Analysis subset: Materials and methods, Data analysis, the three filters (at least 2000\n  keystrokes; PD only of 'Mild' impact; no levodopa). A PD participant whose Impact field is\n  empty is counted as Mild under `blank_impact_mild=True`: an assumption, from Table 3, whose\n  'All Participants' Mild count of 68 is reached only by counting the four PD participants with an\n  empty Impact as Mild (64 + 4).\n- Features: Table 4. Hold: mean, standard deviation, skewness, kurtosis of the hold time of\n  left-hand and of right-hand keys, and the mean difference left minus right (9). Latency: the\n  same four moments for LR, RL, LL, RR latencies, and the mean differences LR minus RL and LL minus\n  RR (18). Space-key pairs enter no feature (Table 1). Skewness and kurtosis are the\n  bias-corrected sample skewness and excess kurtosis, as Math.NET Numerics computes them (claims\n  file header, a standard choice). `pause` drops latencies above 800 ms (O4 a; Table 1 calls them a\n  pause); `absdiff` takes absolute mean differences (O5 b).\n- `clean`: an assumption on data cleaning, which the paper does not describe. False keeps every\n  parsed row as recorded. True keeps hold times in [0, 5000) ms, the range the Group B dataset's\n  own loader (nqDataLoader.py, sanityCheck) keeps, and drops rows repeated exactly (same user,\n  date, timestamp and times), which the files hold (see the notebook's data check).\n- Pre-processing: Materials and methods, Pre-processing: mean imputation, scaling to 0 to 1,\n  then LDA on the Hold and on the Latency group separately.\n- Classifiers: Table 5, scikit-learn defaults (Data reliability and cross-validation, last\n  paragraph: \"the default parameters for each Scikit-Learn model were used\"). SVC and NuSVC take\n  probability=True, which the mean-probabilities classifier needs (claims file header).\n  `old_defaults=True` sets the defaults of scikit-learn 0.18/0.19 that differ from the current\n  ones for these models (O3 b): LogisticRegression(solver='liblinear'), RandomForest with 10\n  trees, and gamma='auto' for SVC and NuSVC. 0.19 cannot be installed on this Python, so the old\n  defaults are set by hand.\n- Combination: Classification, paragraph 3, and Eq 2 as the claims file reads it (O2): (a)\n  P = (H + Wt L) / (1 + Wt), (b) P = (H + Wt L) / 2, Wt = 1.2; P >= 0.5 is PD.\n- Evaluation (O1): 'a' stratified 10-fold CV, shuffled, pre-processing fitted in each training\n  fold; 'b' pre-processing fitted once on all participants, then 10-fold CV of the classifiers;\n  'c' one random 65:35 split (train_test_split, not stratified), fitted on 65%, probabilities for\n  all; 'd' as 'c', metrics on the 35% only; 'e' metrics per fold averaged over the ten folds of 'a'\n  or 'b'.\n- Group B key mapping (O8): the touch-typing split of the letter keys, letters only, space as S;\n  other keys dropped. Latency is the press-to-press time between consecutive kept keys.\n- Random states: every split and every model takes its seed from the claim's seed (notebook).\n\"\"\"\n\nfrom __future__ import annotations\n\nimport hashlib\nimport io\nimport zipfile\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport numpy as np\nimport pandas as pd\nimport requests\nfrom scipy import stats\nfrom sklearn.base import clone\nfrom sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.impute import SimpleImputer\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_auc_score\nfrom sklearn.model_selection import StratifiedKFold, train_test_split\nfrom sklearn.neighbors import KNeighborsClassifier\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.preprocessing import MinMaxScaler\nfrom sklearn.svm import SVC, NuSVC\nfrom sklearn.tree import DecisionTreeClassifier\n\nTAPPY = \"tappy/1.0.0\"\nTAPPY_DOI = \"10.13026/c2k08d\"\nNQ = \"nqmitcsxpd/1.0.0\"\nNQ_DOI = \"10.13026/C2859Q\"\nBASE = \"https://physionet.org/files/\"\nTAPPY_SHA = {\n    \"Archived-Data.zip\": \"d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580\",\n    \"Archived-users.zip\": \"a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd\",\n}\nCOLUMNS = [\"user\", \"date\", \"ts\", \"hand\", \"hold\", \"dir\", \"lat\", \"flight\"]\nDIRECTIONS = [\"LL\", \"LR\", \"RL\", \"RR\", \"LS\", \"SL\", \"RS\", \"SR\", \"SS\"]\nPAUSE_MS = 800.0          # Table 1\nMIN_KEYS_A = 2000         # Data analysis\nMIN_KEYS_B = 500          # Results validation using an independent dataset\nMILD_UPDRS_B = 20         # Table 6\nWT = 1.2                  # Classification, Eq 2\nHOLD_RANGE_CLEAN = (0.0, 5000.0)  # nqDataLoader.py sanityCheck: 0 <= HT < 5 s\nLEFT_KEYS = set(\"qwertasdfgzxcvb\")    # O8\nRIGHT_KEYS = set(\"yuiophjklnm\")       # O8\n\nHOLD_FEATURES = [f\"hold_{h}_{m}\" for h in \"LR\" for m in (\"mean\", \"sd\", \"skew\", \"kurt\")] + [\"hold_LminusR\"]\nLAT_FEATURES = [f\"lat_{p}_{m}\" for p in (\"LR\", \"RL\", \"LL\", \"RR\") for m in (\"mean\", \"sd\", \"skew\", \"kurt\")] + [\n    \"lat_LRminusRL\", \"lat_LLminusRR\"]\nFEATURES = HOLD_FEATURES + LAT_FEATURES\nMODEL_NAMES = [\"SVC\", \"MLP\", \"LR\", \"RF\", \"NuSVC\", \"DT\", \"KNN\", \"QDA\"]\n\n\ndef fetch(slug_version: str, path: str, sha256: str | None = None) -> bytes:\n    \"\"\"Read one file whole and check its SHA-256.\"\"\"\n    r = requests.get(BASE + slug_version + \"/\" + path, timeout=300)\n    r.raise_for_status()\n    data = r.content\n    if sha256 is not None:\n        got = hashlib.sha256(data).hexdigest()\n        if got != sha256:\n            raise ValueError(f\"{path}: SHA-256 {got} differs from {sha256}\")\n    return data\n\n\ndef load_users() -> pd.DataFrame:\n    \"\"\"One row per user file of Archived-users.zip, fields as written.\"\"\"\n    z = zipfile.ZipFile(io.BytesIO(fetch(TAPPY, \"Archived-users.zip\", TAPPY_SHA[\"Archived-users.zip\"])))\n    rows = []\n    for name in z.namelist():\n        if not name.endswith(\".txt\"):\n            continue\n        row = {\"id\": name.split(\"User_\")[1][:-4]}\n        for line in z.read(name).decode(\"latin-1\").splitlines():\n            if \":\" in line:\n                k, v = line.split(\":\", 1)\n                row[k.strip()] = v.strip()\n        rows.append(row)\n    return pd.DataFrame(rows).set_index(\"id\").sort_index()\n\n\ndef load_keystrokes() -> tuple[pd.DataFrame, dict]:\n    \"\"\"All keystroke rows of Archived-Data.zip that parse, and counts of what was dropped.\n\n    Returns a frame with user (from the file name), file, date, ts, hand, dir (categorical),\n    hold, lat, flight (float, ms) in file order.\n    \"\"\"\n    z = zipfile.ZipFile(io.BytesIO(fetch(TAPPY, \"Archived-Data.zip\", TAPPY_SHA[\"Archived-Data.zip\"])))\n    parts, n_lines, n_files = [], 0, 0\n    for name in sorted(z.namelist()):\n        if not name.endswith(\".txt\"):\n            continue\n        n_files += 1\n        d = pd.read_csv(io.BytesIO(z.read(name)), sep=\"\\t\", header=None, usecols=range(8), names=COLUMNS,\n                        dtype=str, encoding=\"latin-1\")\n        n_lines += len(d)\n        fname = name.split(\"/\")[-1]\n        owner = fname.split(\"_\")[0]\n        for c in (\"hold\", \"lat\", \"flight\"):\n            d[c] = pd.to_numeric(d[c], errors=\"coerce\")\n        ok = (d.user == owner) & d.hand.isin([\"L\", \"R\", \"S\"]) & d[\"dir\"].isin(DIRECTIONS) \\\n            & d[[\"hold\", \"lat\", \"flight\"]].notna().all(axis=1) & d.date.str.fullmatch(r\"\\d{6}\").fillna(False) \\\n            & d.ts.str.fullmatch(r\"\\d\\d:\\d\\d:\\d\\d\\.\\d{3}\").fillna(False)\n        d = d[ok].drop(columns=\"user\")\n        d.insert(0, \"user\", owner)\n        d.insert(1, \"file\", fname)\n        parts.append(d)\n    k = pd.concat(parts, ignore_index=True)\n    for c in (\"user\", \"file\", \"hand\", \"dir\", \"date\"):\n        k[c] = k[c].astype(\"category\")\n    for c in (\"hold\", \"lat\", \"flight\"):\n        k[c] = k[c].astype(\"float32\")\n    info = {\"files\": n_files, \"lines\": n_lines, \"parsed\": len(k), \"dropped\": n_lines - len(k)}\n    return k, info\n\n\ndef analysis_subset(users: pd.DataFrame, counts: pd.Series, min_keys: int = MIN_KEYS_A,\n                    blank_impact_mild: bool = True) -> pd.DataFrame:\n    \"\"\"The three filters of Data analysis, on users who have keystroke data.\"\"\"\n    u = users.copy()\n    u[\"n_keys\"] = counts.reindex(u.index)\n    u = u[u.n_keys.notna()]\n    mild = u.Impact.eq(\"Mild\") | (blank_impact_mild & u.Impact.eq(\"\"))\n    keep = (u.n_keys >= min_keys) & u.Levadopa.eq(\"False\") & (u.Parkinsons.eq(\"False\") | mild)\n    s = u[keep].copy()\n    s[\"pd\"] = s.Parkinsons.eq(\"True\").astype(int)\n    return s\n\n\ndef _moments(x: np.ndarray) -> list[float]:\n    x = np.asarray(x, dtype=float)\n    if len(x) < 4:\n        return [np.nan] * 4\n    return [x.mean(), x.std(ddof=1), stats.skew(x, bias=False), stats.kurtosis(x, bias=False)]\n\n\ndef features_from(hand: np.ndarray, hold: np.ndarray, direction: np.ndarray, lat: np.ndarray,\n                  pause: bool, absdiff: bool) -> dict:\n    \"\"\"The 27 features of Table 4 for one participant.\"\"\"\n    f = {}\n    for h in \"LR\":\n        for m, v in zip((\"mean\", \"sd\", \"skew\", \"kurt\"), _moments(hold[hand == h])):\n            f[f\"hold_{h}_{m}\"] = v\n    diff = f[\"hold_L_mean\"] - f[\"hold_R_mean\"]\n    f[\"hold_LminusR\"] = abs(diff) if absdiff else diff\n    if pause:\n        keep = lat <= PAUSE_MS\n        direction, lat = direction[keep], lat[keep]\n    for p in (\"LR\", \"RL\", \"LL\", \"RR\"):\n        for m, v in zip((\"mean\", \"sd\", \"skew\", \"kurt\"), _moments(lat[direction == p])):\n            f[f\"lat_{p}_{m}\"] = v\n    d1 = f[\"lat_LR_mean\"] - f[\"lat_RL_mean\"]\n    d2 = f[\"lat_LL_mean\"] - f[\"lat_RR_mean\"]\n    f[\"lat_LRminusRL\"] = abs(d1) if absdiff else d1\n    f[\"lat_LLminusRR\"] = abs(d2) if absdiff else d2\n    return f\n\n\ndef clean_rows(k: pd.DataFrame) -> pd.DataFrame:\n    \"\"\"The `clean` reading: hold in [0, 5000) ms and exact repeats dropped.\"\"\"\n    lo, hi = HOLD_RANGE_CLEAN\n    k = k[(k.hold >= lo) & (k.hold < hi)]\n    return k[~k.duplicated(subset=[\"user\", \"date\", \"ts\", \"hand\", \"hold\", \"dir\", \"lat\", \"flight\"])]\n\n\ndef feature_table(k: pd.DataFrame, ids, pause: bool, absdiff: bool, first_n: int | None = None) -> pd.DataFrame:\n    \"\"\"Features of the participants `ids`, from their keystroke rows `k` (optionally the first N).\"\"\"\n    rows = {}\n    for uid, g in k[k.user.isin(ids)].groupby(\"user\", observed=True, sort=False):\n        if first_n is not None:\n            g = g.iloc[:first_n]\n        rows[uid] = features_from(g.hand.to_numpy(str), g.hold.to_numpy(float), g[\"dir\"].to_numpy(str),\n                                  g.lat.to_numpy(float), pause, absdiff)\n    return pd.DataFrame.from_dict(rows, orient=\"index\").reindex(list(ids))[FEATURES]\n\n\n# ---------------------------------------------------------------- Group B (nqmitcsxpd)\n\ndef nq_sums() -> dict:\n    txt = fetch(NQ, \"SHA256SUMS.txt\").decode()\n    return {line.split()[1]: line.split()[0] for line in txt.splitlines() if line.strip()}\n\n\ndef load_group_b() -> tuple[pd.DataFrame, dict]:\n    \"\"\"Ground truth of both MIT-CSXPD sets, and every typing file as raw bytes, checked.\"\"\"\n    sums = nq_sums()\n    gts = []\n    for ds in (\"MIT-CS1PD\", \"MIT-CS2PD\"):\n        path = f\"{ds}/GT_DataPD_{ds}.csv\"\n        g = pd.read_csv(io.BytesIO(fetch(NQ, path, sums[path])))\n        g[\"set\"] = ds\n        gts.append(g)\n    gt = pd.concat(gts, ignore_index=True)\n    paths = []\n    for _, r in gt.iterrows():\n        for col in (\"file_1\", \"file_2\"):\n            if isinstance(r.get(col), str):\n                paths.append(f\"{r['set']}/data_{r['set']}/{r[col]}\")\n    with ThreadPoolExecutor(8) as ex:\n        raw = dict(zip(paths, ex.map(lambda p: fetch(NQ, p, sums[p]), paths)))\n    return gt, raw\n\n\ndef group_b_keystrokes(data: bytes) -> pd.DataFrame:\n    \"\"\"One MIT-CSXPD file converted to Tappy's elements (O8): hand, hold (ms), direction, latency (ms).\n\n    Columns of the file (dataset page): key, hold time (s), release time (s), press time (s).\n    Keys other than letters and space are dropped; rows follow press time.\n    \"\"\"\n    d = pd.read_csv(io.BytesIO(data), header=None, names=[\"key\", \"hold\", \"release\", \"press\"])\n    d[\"key\"] = d.key.astype(str)\n    low = d.key.str.lower()\n    hand = np.where(low.isin(LEFT_KEYS), \"L\", np.where(low.isin(RIGHT_KEYS), \"R\", np.where(d.key == \"space\", \"S\", \"\")))\n    d[\"hand\"] = hand\n    n_all = len(d)\n    d = d[d.hand != \"\"].sort_values(\"press\", kind=\"stable\")\n    out = pd.DataFrame({\"hand\": d.hand.to_numpy(), \"hold\": d.hold.to_numpy() * 1000.0})\n    press = d.press.to_numpy() * 1000.0\n    out[\"lat\"] = np.r_[np.nan, np.diff(press)]\n    out[\"dir\"] = np.r_[[\"\"], [a + b for a, b in zip(out.hand.to_numpy()[:-1], out.hand.to_numpy()[1:])]]\n    out.attrs[\"n_all\"] = n_all\n    return out.iloc[1:].reset_index(drop=True) if len(out) else out\n\n\n# ---------------------------------------------------------------- classifier\n\ndef make_models(seed: int, old_defaults: bool = False) -> list:\n    \"\"\"The eight models of Table 5 with scikit-learn defaults (O3 a) or the 0.18/0.19 ones (O3 b).\"\"\"\n    if old_defaults:\n        return [SVC(probability=True, gamma=\"auto\", random_state=seed),\n                MLPClassifier(random_state=seed),\n                LogisticRegression(solver=\"liblinear\"),\n                RandomForestClassifier(n_estimators=10, random_state=seed),\n                NuSVC(probability=True, gamma=\"auto\", random_state=seed),\n                DecisionTreeClassifier(random_state=seed),\n                KNeighborsClassifier(),\n                QuadraticDiscriminantAnalysis()]\n    return [SVC(probability=True, random_state=seed), MLPClassifier(random_state=seed), LogisticRegression(),\n            RandomForestClassifier(random_state=seed), NuSVC(probability=True, random_state=seed),\n            DecisionTreeClassifier(random_state=seed), KNeighborsClassifier(), QuadraticDiscriminantAnalysis()]\n\n\nclass Prep:\n    \"\"\"Mean imputation, 0-1 scaling and (optionally) LDA, for one feature group.\"\"\"\n\n    def __init__(self, lda: bool = True):\n        self.lda = lda\n\n    def fit(self, X, y):\n        self.imp = SimpleImputer(strategy=\"mean\").fit(X)\n        Xi = self.imp.transform(X)\n        self.sc = MinMaxScaler().fit(Xi)\n        if self.lda:\n            self.ld = LinearDiscriminantAnalysis().fit(self.sc.transform(Xi), y)\n        return self\n\n    def transform(self, X):\n        Z = self.sc.transform(self.imp.transform(X))\n        return self.ld.transform(Z) if self.lda else Z\n\n\ndef _fit_predict(models, Xtr, ytr, Xte) -> np.ndarray:\n    \"\"\"Probability of PD from each model; returns (n_models, n_test). A failed fit gives NaN.\"\"\"\n    out = np.full((len(models), len(Xte)), np.nan)\n    for i, m in enumerate(models):\n        try:\n            out[i] = clone(m).fit(Xtr, ytr).predict_proba(Xte)[:, 1]\n        except Exception:  # noqa: BLE001 - counted by the caller as a failed fit\n            pass\n    return out\n\n\ndef group_probs(Xh, Xl, y, train, test, seed, old_defaults, lda=True, prep_on_all=False):\n    \"\"\"Per-model probabilities for the Hold and Latency groups on `test`, fitted on `train`.\"\"\"\n    res = {}\n    for name, X in ((\"H\", Xh), (\"L\", Xl)):\n        prep = Prep(lda).fit(X if prep_on_all else X[train], y if prep_on_all else y[train])\n        Z = prep.transform(X)\n        res[name] = _fit_predict(make_models(seed, old_defaults), Z[train], y[train], Z[test])\n    return res\n\n\ndef combine(H: np.ndarray, L: np.ndarray, wt: float = WT, eq2: str = \"a\") -> np.ndarray:\n    \"\"\"Eq 2 as read in O2: (a) weighted mean, (b) divided by 2.\"\"\"\n    return (H + wt * L) / (1.0 + wt) if eq2 == \"a\" else (H + wt * L) / 2.0\n\n\ndef metrics(y, p) -> dict:\n    y = np.asarray(y)\n    pred = (np.asarray(p) >= 0.5).astype(int)\n    tp = int(((pred == 1) & (y == 1)).sum()); tn = int(((pred == 0) & (y == 0)).sum())\n    fp = int(((pred == 1) & (y == 0)).sum()); fn = int(((pred == 0) & (y == 1)).sum())\n    auc = roc_auc_score(y, p) if len(set(y)) == 2 else np.nan\n    return {\"TP\": tp, \"TN\": tn, \"FP\": fp, \"FN\": fn,\n            \"sens\": 100.0 * tp / max(tp + fn, 1), \"spec\": 100.0 * tn / max(tn + fp, 1),\n            \"acc\": 100.0 * (tp + tn) / len(y), \"auc\": auc}\n\n\ndef evaluate(Xh, Xl, y, scheme: str, seed: int, old_defaults: bool, lda: bool = True) -> dict:\n    \"\"\"Out-of-sample per-model probabilities under an O1 scheme ('a', 'b' or 'c').\n\n    Returns H and L arrays (n_models, n), a mask of the participants scored, and the fold index of\n    each participant (for 'e', the per-fold metrics).\n    \"\"\"\n    n = len(y)\n    H = np.full((8, n), np.nan); L = np.full((8, n), np.nan); fold = np.full(n, -1)\n    if scheme in (\"a\", \"b\"):\n        skf = StratifiedKFold(n_splits=10, shuffle=True, random_state=seed)\n        for k, (tr, te) in enumerate(skf.split(np.zeros(n), y)):\n            r = group_probs(Xh, Xl, y, tr, te, seed, old_defaults, lda, prep_on_all=(scheme == \"b\"))\n            H[:, te], L[:, te] = r[\"H\"], r[\"L\"]\n            fold[te] = k\n        scored = np.ones(n, bool)\n    elif scheme == \"c\":\n        tr, te = train_test_split(np.arange(n), test_size=0.35, random_state=seed)\n        allidx = np.arange(n)\n        r = group_probs(Xh, Xl, y, tr, allidx, seed, old_defaults, lda)\n        H[:], L[:] = r[\"H\"], r[\"L\"]\n        scored = np.zeros(n, bool); scored[te] = True   # True marks the 35% test set\n    else:\n        raise ValueError(scheme)\n    return {\"H\": H, \"L\": L, \"fold\": fold, \"test\": scored}\n\n\ndef readout(ev: dict, y, o1: str, eq2: str, wt: float = WT, models=None) -> dict:\n    \"\"\"Metrics of the combined probability for O1 reading o1 ('a'-'e' with 'e' given as 'e-a'/'e-b').\"\"\"\n    idx = list(range(8)) if models is None else list(models)\n    Hm = np.nanmean(ev[\"H\"][idx], axis=0); Lm = np.nanmean(ev[\"L\"][idx], axis=0)\n    p = combine(Hm, Lm, wt, eq2)\n    y = np.asarray(y)\n    if o1 in (\"a\", \"b\", \"c\"):\n        return {**metrics(y, p), \"p\": p}\n    if o1 == \"d\":\n        t = ev[\"test\"]\n        return {**metrics(y[t], p[t]), \"p\": p}\n    if o1.startswith(\"e\"):\n        per = [metrics(y[ev[\"fold\"] == k], p[ev[\"fold\"] == k]) for k in range(10)]\n        out = {m: float(np.nanmean([q[m] for q in per])) for m in (\"sens\", \"spec\", \"acc\", \"auc\")}\n        return {**out, \"p\": p}\n    raise ValueError(o1)\n\n\ndef welch_anova(a, b) -> tuple[float, float, float]:\n    \"\"\"Welch's one-way ANOVA for two groups: F, denominator df, p.\"\"\"\n    a = np.asarray(a, float); b = np.asarray(b, float)\n    t = stats.ttest_ind(a, b, equal_var=False)\n    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)\n    df2 = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))\n    return float(t.statistic ** 2), float(df2), float(t.pvalue)\n"
}
```

```
File created successfully at: entries/adams-2017/tappy.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && . $TMPDIR/env/bin/activate && python - <<'EOF'
import time, resource, warnings, zlib
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
import tappy
t=time.time()
users=tappy.load_users(); k,info=tappy.load_keystrokes()
print(info, time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
counts=k.groupby('user',observed=True).size()
s=tappy.analysis_subset(users,counts)
print(len(s), s.pd.sum())
t=time.time()
F=tappy.feature_table(k,s.index,pause=True,absdiff=False)
print('features',time.time()-t); print(F.describe().T.round(2))
y=s.pd.values; Xh=F[tappy.HOLD_FEATURES].values; Xl=F[tappy.LAT_FEATURES].values
seed=zlib.crc32(b"adams-2017/table7-fig6-group-a")
for sch in 'abc':
  for old in (False,True):
    t=time.time(); ev=tappy.evaluate(Xh,Xl,y,sch,seed,old)
    for o1 in ([sch] if sch!='c' else ['c','d'])+(['e-'+sch] if sch in 'ab' else []):
        r=tappy.readout(ev,y,o1,'a'); print(sch,old,o1,{m:round(r[m],2) for m in ('sens','spec','acc','auc')}, round(time.time()-t,1))
EOF
```

```
{'files': 622, 'lines': 9316858, 'parsed': 9316024, 'dropped': 834} 29.045708894729614 2.45406 GB
53 20
features 2.2120425701141357
               count      mean        std  ...     50%     75%        max
hold_L_mean     53.0    116.75      31.43  ...  118.72  132.75     181.48
hold_L_sd       53.0     94.62     314.34  ...   41.53   61.00    2311.14
hold_L_skew     53.0     12.58      46.90  ...    0.49    1.32     265.68
hold_L_kurt     53.0   2770.34   12535.35  ...    2.53   13.42   73256.51
hold_R_mean     53.0    -17.45     742.54  ...  104.70  123.69     157.94
hold_R_sd       53.0  19480.83  103551.52  ...   36.26   45.61  676383.23
hold_R_skew     53.0     -2.89      42.05  ...    0.49    1.31     104.70
hold_R_kurt     53.0   1884.75    8914.13  ...    3.12   14.70   62130.00
hold_LminusR    53.0    134.20     749.05  ...    7.06   18.15    5308.98
lat_LR_mean     53.0    293.91     104.58  ...  257.55  376.66     545.96
lat_LR_sd       53.0    123.26      33.88  ...  124.76  143.60     217.01
lat_LR_skew     53.0      0.92       0.86  ...    0.81    1.54       3.13
lat_LR_kurt     53.0      1.39       2.89  ...    0.36    2.59      14.46
lat_RL_mean     53.0    299.17     122.84  ...  258.32  370.36     683.47
lat_RL_sd       53.0    114.28      30.36  ...  109.00  131.74     208.12
lat_RL_skew     53.0      0.93       0.97  ...    0.79    1.62       2.89
[... 25 more lines not kept]
```

**Agent**

Pipeline runs in about 3 s per evaluation; the first numbers are far below the paper's 100%. Let me check what `tools/entry.py check` requires before writing the notebook.

**Agent calls Bash**

```bash
cd  && python tools/entry.py --help 2>&1 | head -30; grep -n "def check" -A60 tools/entry.py | grep -nE "error|fail|must|tag|install|embed" | head -50
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 23 more lines not kept]
```

**Agent**

Now adding the Group B pieces to the helper, then the notebook.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/adams-2017/tappy.py",
 "old_string": "    out.attrs[\"n_all\"] = n_all\n    return out.iloc[1:].reset_index(drop=True) if len(out) else out",
 "new_string": "    out.attrs[\"n_all\"] = n_all\n    return out\n\n\ndef group_b_subjects(gt: pd.DataFrame, raw: dict) -> pd.DataFrame:\n    \"\"\"Per subject: PD, UPDRS-III, set, number of recordings, and keystroke counts (O6, O7).\"\"\"\n    rows = []\n    for _, r in gt.iterrows():\n        files = [f\"{r['set']}/data_{r['set']}/{r[c]}\" for c in (\"file_1\", \"file_2\") if isinstance(r.get(c), str)]\n        conv = [group_b_keystrokes(raw[p]) for p in files]\n        rows.append({\"pID\": r[\"pID\"], \"set\": r[\"set\"], \"pd\": int(bool(r[\"gt\"])), \"updrs\": r[\"updrs108\"],\n                     \"n_files\": len(files),\n                     \"keys_all_first\": conv[0].attrs[\"n_all\"], \"keys_all_pooled\": sum(c.attrs[\"n_all\"] for c in conv),\n                     \"keys_kept_first\": len(conv[0]), \"keys_kept_pooled\": sum(len(c) for c in conv)})\n    return pd.DataFrame(rows).set_index(\"pID\")\n\n\ndef group_b_features(gt: pd.DataFrame, raw: dict, ids, pooled: bool, pause: bool, absdiff: bool,\n                     clean: bool = True) -> pd.DataFrame:\n    \"\"\"Table 4 features for Group B subjects; `pooled` joins both recordings (O7 b), else the first.\"\"\"\n    g = gt.set_index(\"pID\")\n    rows = {}\n    for pid in ids:\n        r = g.loc[pid]\n        cols = (\"file_1\", \"file_2\") if pooled else (\"file_1\",)\n        parts = [group_b_keystrokes(raw[f\"{r['set']}/data_{r['set']}/{r[c]}\"]) for c in cols if isinstance(r.get(c), str)]\n        k = pd.concat(parts, ignore_index=True)\n        if clean:\n            lo, hi = HOLD_RANGE_CLEAN\n            k = k[(k.hold >= lo) & (k.hold < hi)]\n        lat_ok = k.lat.notna() & (k.lat > 0)\n        rows[pid] = features_from(k.hand.to_numpy(str), k.hold.to_numpy(float),\n                                  np.where(lat_ok, k[\"dir\"].to_numpy(str), \"\"), np.where(lat_ok, k.lat, np.nan),\n                                  pause, absdiff)\n    return pd.DataFrame.from_dict(rows, orient=\"index\").reindex(list(ids))[FEATURES]"
}
```

```
The file entries/adams-2017/tappy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/adams-2017/tappy.py",
 "old_string": "def combine(H: np.ndarray",
 "new_string": "def train_all_predict(XhA, XlA, yA, XhB, XlB, seed, old_defaults, o9: str = \"a\") -> dict:\n    \"\"\"Fit on all of Group A and give per-model probabilities for Group B (O9 a or b).\"\"\"\n    res = {}\n    for name, XA, XB in ((\"H\", XhA, XhB), (\"L\", XlA, XlB)):\n        prepA = Prep(True).fit(XA, yA)\n        ZA = prepA.transform(XA)\n        if o9 == \"a\":\n            ZB = prepA.transform(XB)\n        else:  # imputation and scaling fitted on Group B itself, LDA from Group A\n            imp = SimpleImputer(strategy=\"mean\").fit(XB)\n            ZB = prepA.ld.transform(MinMaxScaler().fit_transform(imp.transform(XB)))\n        res[name] = _fit_predict(make_models(seed, old_defaults), ZA, yA, ZB)\n    return res\n\n\ndef combine(H: np.ndarray"
}
```

```
The file entries/adams-2017/tappy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && . $TMPDIR/env/bin/activate && python - <<'EOF'
import time, warnings, zlib
warnings.filterwarnings('ignore')
import numpy as np, pandas as pd
import tappy
t=time.time()
gt,raw=tappy.load_group_b(); print('B load',time.time()-t)
sb=tappy.group_b_subjects(gt,raw); print(sb.describe().round(1))
ids=sb[((sb.pd==0)|(sb.updrs<20))&(sb.keys_all_first>=500)].index
FB=tappy.group_b_features(gt,raw,ids,False,True,False); print(FB.describe().T[['mean','min','max']].round(1))
EOF
```

```
B load 8.825727939605713
         pd  updrs  ...  keys_kept_first  keys_kept_pooled
count  85.0   85.0  ...             85.0              85.0
mean    0.5   11.2  ...           1380.1            1909.5
std     0.5   10.9  ...            610.0            1091.3
min     0.0    0.0  ...            296.0             296.0
25%     0.0    1.5  ...           1007.0            1192.0
50%     0.0    6.0  ...           1236.0            1648.0
75%     1.0   19.0  ...           1654.0            2301.0
max     1.0   39.5  ...           3164.0            6104.0

[8 rows x 7 columns]
                mean    min     max
hold_L_mean    120.4   53.9   197.5
hold_L_sd       36.2    8.6   200.6
hold_L_skew      2.7   -0.8    31.8
hold_L_kurt     56.0   -1.2  1142.5
hold_R_mean    104.0   48.5   270.0
hold_R_sd       43.0    7.1   609.7
hold_R_skew      1.5   -0.6    13.3
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Thu Dec  3 01:19:18 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf\nimport sys\n\ncells = []\n\n\ndef md(s):\n    cells.append(nbf.v4.new_markdown_cell(s.strip(\"\\n\")))\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Adams (2017) on PhysioNet tappy\n\n**Paper.** Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple\ncharacteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.\n[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file\n(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the\npaper has no supplement and links no code.\n\n**Dataset.** [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)\n(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the\npaper's data statement points to; it is pinned for that reason. Files read whole and checked\nagainst `SHA256SUMS.txt` of the version:\n\n| File | SHA-256 |\n|---|---|\n| Archived-Data.zip | d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580 |\n| Archived-users.zip | a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd |\n\n**Outside input.** Group B, the neuroQWERTY MIT-CSXPD dataset that the paper names as its\nindependent test set (ref 44): [PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)\n(doi:10.13026/C2859Q), its only published version, pinned for that reason. Its two ground-truth\ntables and its 116 typing files are read whole and checked against its `SHA256SUMS.txt`.\n\n**Method.** Everything comes from the claims file and the paper, through `tappy.py`, whose\ndocstring says where each parameter comes from. The open details O1 to O9 are those of the claims\nfile's header; every combination the criteria name is run. One more choice, which the paper does not\ndescribe, is run both ways: `clean` (hold times kept in [0, 5000) ms and rows repeated exactly\ndropped) or the rows as recorded.\n\nSeeds: each claim's generator seed is `zlib.crc32(b\"adams-2017/<claim id>\")`; results that depend\non random draws are repeated with the seed plus 1000, 2000, 3000 and 4000. Claims that re-read the\noutputs of the table7-fig6-group-a run (fig7, latency-better-than-hold, ensemble-better-than-single-models,\nweight-1-2-optimal, lda-improves-accuracy) use that run's seeds, so that their comparisons are paired.\n\n| Claim | Data | Tested |\n|---|---|---|\n| table3-all-participants | dataset | yes |\n| table3-analysis-subset | dataset | yes |\n| table7-fig6-group-a | dataset | yes |\n| fig7-group-a-probabilities | dataset | yes |\n| latency-better-than-hold | dataset | yes |\n| ensemble-better-than-single-models | dataset | yes |\n| lda-improves-accuracy | dataset | yes |\n| weight-1-2-optimal | dataset | yes |\n| individual-features-unreliable | dataset | yes |\n| group-b-subset | elsewhere (nqmitcsxpd) | yes |\n| table8-fig8-group-b | with inputs | yes |\n| fig9-group-b-probabilities | with inputs | yes |\n| table9-better-than-clinicians | with inputs | yes |\n| under-400-words-sufficient | dataset | yes |\n| abstract-two-groups-combined | with inputs | yes |\n\"\"\")\n\ncode(r\"\"\"\nimport os\nos.environ.setdefault(\"OMP_NUM_THREADS\", \"1\")\nos.environ.setdefault(\"OPENBLAS_NUM_THREADS\", \"1\")\nos.environ.setdefault(\"MKL_NUM_THREADS\", \"1\")\nimport resource\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom joblib import Parallel, delayed\n\nimport tappy\n\nwarnings.filterwarnings(\"ignore\")\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 300)\n\nPAPER = \"adams-2017\"\nOFFSETS = [0, 1000, 2000, 3000, 4000]\n\n\ndef seed_of(claim):\n    return zlib.crc32(f\"{PAPER}/{claim}\".encode())\n\n\nstarted = time.time()\nusers = tappy.load_users()\nkeys, info = tappy.load_keystrokes()\nprint(f\"tappy {tappy.TAPPY}: {len(users)} user files; {info['files']} keystroke files, {info['lines']} lines, \"\n      f\"{info['parsed']} parsed, {info['dropped']} dropped; {time.time() - started:.0f} s; \"\n      f\"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n\"\"\")\n\nmd(\"## Data check\")\n\ncode(r\"\"\"\nprint(\"Columns of the keystroke table:\", list(keys.columns))\nprint(\"Columns of the user table:\", list(users.columns))\nprint(\"\\nHand:\", keys.hand.value_counts().to_dict())\nprint(\"Direction:\", keys[\"dir\"].value_counts().to_dict())\nfor c in (\"hold\", \"lat\", \"flight\"):\n    q = keys[c].quantile([0, 0.001, 0.01, 0.5, 0.99, 0.999, 1]).round(1).tolist()\n    print(f\"{c} (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%: {q}\")\nprint(\"Dates from\", keys.date.astype(str).min(), \"to\", keys.date.astype(str).max())\nfm = keys.file.astype(str).str.split(\"_\").str[1].str[:4]\nprint(\"Rows whose date is not in the month of their file name:\", int((fm != keys.date.astype(str).str[:4]).sum()))\nprint(\"\\nUser fields:\")\nfor c in users.columns:\n    vc = users[c].value_counts()\n    print(f\"  {c}: {vc.to_dict() if len(vc) < 30 else str(len(vc)) + ' distinct values'}\")\n\"\"\", [\"sanity\"])\n\nmd(r\"\"\"\nThe project page lists the columns as they are found (user key, date, timestamp, hand, hold time,\ndirection, latency, flight time), with times in ms. Hold times sit mostly between 15.6 and 297 ms\n(1st to 99th percentile), as Table 1's \"typically 60 to 140 ms\" leads one to expect. Latency is at\nmost 800 ms in all but 46 of 9.3 million rows, so the Tappy software evidently kept latencies of\n800 ms or less, the \"pause\" bound of Table 1; dropping latencies above 800 ms (O4 a) therefore\nchanges almost nothing. The page calls the files comma separated (they are tab separated), lists\nhand as L or R (the files also hold S, the space key) and directions LL to RR \"and S for a space\nkey\" (the files also hold SS). These differences are evident from the values. The dates fall from\nJuly 2016 to March 2017, the paper's collection period, each in the month of its file.\n\"\"\")\n\ncode(r\"\"\"\ncounts_parsed = keys.groupby(\"user\", observed=True).size()\nwith_data = set(counts_parsed.index)\nwith_meta = set(users.index)\nprint(\"Users with a user file:\", len(with_meta), \"; users with keystroke files:\", len(with_data))\nprint(\"User files without keystroke files:\", len(with_meta - with_data), sorted(with_meta - with_data))\nnometa = sorted(with_data - with_meta)\nprint(\"Keystroke users without a user file:\", len(nometa), \"; their keystrokes:\", int(counts_parsed[nometa].sum()),\n      \"; of them with at least 2000 keystrokes:\", int((counts_parsed[nometa] >= 2000).sum()))\n\"\"\", [\"finding-unlinked-users\"])\n\nmd(r\"\"\"\n227 user files and 266 users with keystroke files: 217 users have both, the 217 of the paper's\nGroup A. 10 user files have no keystrokes, and 49 users with keystrokes have no user file, so\ntheir disease status is unknown. Nothing in the dataset says why.\n\"\"\")\n\ncode(r\"\"\"\nu = users.copy()\nu[\"n_keys\"] = counts_parsed.reindex(u.index)\nuw = u[u.n_keys.notna()]\nprint(\"PD users by Impact (217 users with keystrokes):\")\nprint(pd.crosstab(uw.Parkinsons, uw.Impact.replace({\"\": \"(empty)\"})).to_string())\nprint(\"\\nPD users with an empty Impact field:\")\nprint(uw[(uw.Parkinsons == \"True\") & (uw.Impact == \"\")][[\"Gender\", \"Tremors\", \"Sided\", \"Levadopa\", \"n_keys\"]].to_string())\nprint(\"\\nControls whose Impact is 'Mild':\", uw[(uw.Parkinsons == \"False\") & (uw.Impact == \"Mild\")].index.tolist())\nprint(\"UPDRS field:\", uw.UPDRS.value_counts().to_dict())\n\"\"\", [\"finding-blank-impact\"])\n\nmd(r\"\"\"\nFour PD users have an empty Impact field, and three users without PD have Impact 'Mild'. The\npaper's Table 3 counts 68 Mild PD participants among the 217; the files give 64, and 68 only when\nthe four empty fields are counted as Mild. The UPDRS field is \"Don't know\" for 211 of 217 users.\n\"\"\")\n\ncode(r\"\"\"\ndupkey = [\"user\", \"date\", \"ts\", \"hand\", \"hold\", \"dir\", \"lat\", \"flight\"]\ndup = keys.duplicated(subset=dupkey)\nper_user = pd.DataFrame({\"rows\": keys.groupby(\"user\", observed=True).size(),\n                         \"repeated\": dup.groupby(keys.user, observed=True).sum()})\nprint(f\"Rows identical in every field to an earlier row of the same user: {int(dup.sum())} of {len(keys)} \"\n      f\"({100 * dup.mean():.2f}%), in {int((per_user.repeated > 0).sum())} users\")\nprint(per_user.assign(frac=(per_user.repeated / per_user.rows).round(3)).sort_values(\"repeated\").tail(6).to_string())\nx = keys[keys.user == \"0EA27ICBLF\"]\nx = x[x.file == \"0EA27ICBLF_1607.txt\"]\nfirst_rep = int(np.argmax(x.duplicated(subset=dupkey).to_numpy()))\nprint(\"\\n0EA27ICBLF_1607.txt: rows\", len(x), \"; first repeated row at position\", first_rep,\n      \"; timestamps in order:\", bool(pd.Index(x.ts.astype(str)).is_monotonic_increasing))\n\"\"\", [\"finding-repeated-rows\"])\n\nmd(r\"\"\"\n1.9% of the rows repeat an earlier row of the same user in every field, timestamp included to the\nmillisecond, which genuine keystrokes do not do; in one file (0EA27ICBLF, July 2016) almost every\nrow appears twice. The repeats look like keystrokes logged or uploaded twice. The `clean` reading\ndrops them.\n\"\"\")\n\ncode(r\"\"\"\nk = keys\nprev_same = (k.user == k.user.shift()) & (k[\"dir\"].astype(str).str[0] == k.hand.shift().astype(str))\nt = pd.to_datetime(k.date.astype(str) + \" \" + k.ts.astype(str), format=\"%y%m%d %H:%M:%S.%f\")\ndt = (t - t.shift()).dt.total_seconds() * 1000\nm = prev_same & (dt > 0) & (dt < 790)\ndiff = (k.lat - dt)[m]\nprint(\"Rows whose previous row is the previous key named in Direction, with a timestamp step under 790 ms:\", int(m.sum()))\nprint(\"  latency minus timestamp step (ms), 5/25/50/75/95%:\", diff.quantile([.05, .25, .5, .75, .95]).round(1).tolist(),\n      \"; within 20 ms:\", round(float((diff.abs() < 20).mean()), 3))\nfirst_hand = (k[\"dir\"].astype(str).str[0] == k.hand.shift().astype(str))[k.user == k.user.shift()]\nprint(\"Direction's first hand equals the previous row's hand:\", round(float(first_hand.mean()), 3))\nprint(\"Flight time greater than latency (documented as latency minus the previous hold):\",\n      round(float((k.flight > k.lat).mean()), 3))\nprint(\"Hold time <= 0:\", int((k.hold <= 0).sum()), \"; < 0:\", int((k.hold < 0).sum()), \"; >= 5000 ms:\", int((k.hold >= 5000).sum()),\n      \"; near -1 day (< -8.6e7 ms):\", int((k.hold < -8.6e7).sum()))\nprint(\"Latency above 800 ms:\", int((k.lat > 800).sum()))\n\"\"\", [\"finding-timing-columns\"])\n\nmd(r\"\"\"\nThe timing columns do not agree with each other as the project page defines them. Where the\nprevious row is the previous key named in Direction and the timestamps are less than 790 ms apart,\nlatency and the timestamp step differ by a median of near 0 but by 30 ms or more in half the rows,\nand by up to 160 ms at the 5th and 95th percentiles; the timestamps cannot be used to recompute the\nlatency. Direction names a previous hand other than that of the previous row in 13% of rows, so\nlatency often refers to a key that is not in the file (keys outside the captured area are not\nrecorded). Flight time, documented as latency minus the previous key's hold, exceeds latency in 16%\nof rows. 14,139 hold times are 0 and 6 are negative, four of them about minus one day (a key held\nover midnight); 643 exceed 5 s. The analysis uses the hold and latency columns, as the paper does;\nwhether the latency column is right could not be established from the timestamps.\n\"\"\")\n\nmd(r\"\"\"\n### Recordings deposited more than once\n\nNo two users share a keystroke sequence (checked on the first 50 timestamps of each), and the\nuser key in every parsed row matches its file name. 834 lines do not parse; most are two rows\nwritten into one line (user keys such as `0EA27ICB0EA27ICBLF`).\n\"\"\")\n\ncode(r\"\"\"\nsig = keys.groupby(\"user\", observed=True).ts.apply(lambda s: tuple(s.astype(str).values[:50]))\nprint(\"Users sharing their first 50 timestamps with another user:\", int(sig.duplicated(keep=False).sum()))\n\"\"\", [\"sanity\"])\n\n# ------------------------------------------------------------------ claim 1\nmd(r\"\"\"\n## table3-all-participants\n\n> The complete Tappy cohort had 217 participants, 162 with PD and 55 without; of the PD\n> participants 68 were of Mild, 70 of Medium and 24 of Severe severity.\n\nThe complete cohort is read as the users with both a user file and keystrokes (Data analysis,\nparagraph 1: \"The complete dataset comprised 217 participants\"); the 227 user files are shown too.\n\"\"\")\n\ncode(r\"\"\"\ndef cohort(df):\n    pdu = df[df.Parkinsons == \"True\"]\n    return {\"participants\": len(df), \"PD\": len(pdu), \"non-PD\": int((df.Parkinsons == \"False\").sum()),\n            \"Mild\": int((pdu.Impact == \"Mild\").sum()), \"Medium\": int((pdu.Impact == \"Medium\").sum()),\n            \"Severe\": int((pdu.Impact == \"Severe\").sum()), \"Impact empty\": int((pdu.Impact == \"\").sum()),\n            \"Male\": int((df.Gender == \"Male\").sum()), \"Female\": int((df.Gender == \"Female\").sum()),\n            \"PD tremors\": int((pdu.Tremors == \"True\").sum()),\n            \"PD sided L/R/None\": \"/\".join(str(int((pdu.Sided == s).sum())) for s in (\"Left\", \"Right\", \"None\"))}\n\nt3 = pd.DataFrame({\"users with keystrokes\": cohort(uw), \"all user files\": cohort(u),\n                   \"paper (Table 3)\": {\"participants\": 217, \"PD\": 162, \"non-PD\": 55, \"Mild\": 68, \"Medium\": 70,\n                                       \"Severe\": 24, \"Male\": 116, \"Female\": 101, \"PD tremors\": 97,\n                                       \"PD sided L/R/None\": \"49/60/53\"}})\nprint(t3.to_string())\nexp = {\"participants\": (217, 21.7), \"PD\": (162, 16.2), \"non-PD\": (55, 5.5), \"Mild\": (68, 6.8), \"Medium\": (70, 7), \"Severe\": (24, 2.4)}\nc = cohort(uw)\nwithin = {q: abs(c[q] - v) <= tol for q, (v, tol) in exp.items()}\nprint(\"\\nWithin tolerance (users with keystrokes):\", within, \"->\", all(within.values()))\nprint(\"Mild with the empty Impact fields counted as Mild:\", c[\"Mild\"] + c[\"Impact empty\"])\n\"\"\", [\"claim:table3-all-participants\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The 217 users with keystrokes hold 162 with PD and 55 without, of the PD\n70 Medium and 24 Severe, as Table 3 gives, and 64 Mild (68 with the four empty Impact fields\ncounted as Mild), within the tolerance either way. Gender (116 and 101) also matches. The 227 user\nfiles give 169 and 58. Table 3's sidedness counts for all participants (49, 60, 53) differ from the\nfiles' (49, 60 left/right for PD users depending on reading; printed above).\n\"\"\")\n\n# ------------------------------------------------------------------ claim 2\nmd(r\"\"\"\n## table3-analysis-subset\n\n> Keeping participants with at least 2000 keystrokes, PD participants of Mild severity only, and\n> none taking levodopa leaves an analysis subset of 53, 20 with PD and 33 controls (26 male, 27\n> female; of the PD participants 10 with tremors, sidedness left 7, right 8, none 5).\n\nKeystroke count read as O6 (a), every parsed keystroke row, and (b), the rows left after\nexclusions; for Group A (b) is run as the rows left after `clean`, and as letter keys only (hand L\nor R, space excluded). How an empty Impact field is treated is not said; it is run both ways\n(author, step 1.6).\n\"\"\")\n\ncode(r\"\"\"\nkeys_clean = tappy.clean_rows(keys)\ncount_readings = {\"O6a all parsed rows\": counts_parsed,\n                  \"O6b after clean\": keys_clean.groupby(\"user\", observed=True).size(),\n                  \"O6b letter keys only\": keys[keys.hand.isin([\"L\", \"R\"])].groupby(\"user\", observed=True).size()}\nexp2 = [(\"participants\", 53, 5.3), (\"PD\", 20, 2), (\"non-PD\", 33, 3.3), (\"Male\", 26, 2.6), (\"Female\", 27, 2.7),\n        (\"PD tremors\", 10, 1), (\"sided Left\", 7, 0.7), (\"sided Right\", 8, 0.8), (\"sided None\", 5, 0.5)]\nrows, subsets = [], {}\nfor name, cnt in count_readings.items():\n    for blank in (False, True):\n        s = tappy.analysis_subset(users, cnt, blank_impact_mild=blank)\n        subsets[(name, blank)] = s\n        pdu = s[s.pd == 1]\n        vals = {\"participants\": len(s), \"PD\": len(pdu), \"non-PD\": int((s.pd == 0).sum()),\n                \"Male\": int((s.Gender == \"Male\").sum()), \"Female\": int((s.Gender == \"Female\").sum()),\n                \"PD tremors\": int((pdu.Tremors == \"True\").sum()), \"sided Left\": int((pdu.Sided == \"Left\").sum()),\n                \"sided Right\": int((pdu.Sided == \"Right\").sum()), \"sided None\": int((pdu.Sided == \"None\").sum())}\n        ok = all(abs(vals[q] - v) <= tol for q, v, tol in exp2)\n        rows.append({\"count reading\": name, \"empty Impact as Mild\": blank, **vals, \"all within tolerance\": ok})\nt3b = pd.DataFrame(rows)\nprint(t3b.to_string(index=False))\nprint(\"\\nPaper:\", {q: v for q, v, _ in exp2})\nSUB = subsets[(\"O6a all parsed rows\", True)]\nSUB52 = subsets[(\"O6a all parsed rows\", False)]\nprint(\"\\nThe participant added by counting an empty Impact as Mild:\", sorted(set(SUB.index) - set(SUB52.index)))\nprint(\"Subsets identical across count readings (empty Impact as Mild):\",\n      all(set(subsets[(n, True)].index) == set(SUB.index) for n in count_readings))\n\"\"\", [\"claim:table3-analysis-subset\"])\n\nmd(r\"\"\"\n**Result: reproduced, resting on an assumption.** With the empty Impact field of one PD participant\n(3MZWDTW7CC) counted as Mild, every count matches Table 3 exactly under all three keystroke-count\nreadings: 53 participants, 20 PD, 33 controls, 26 male and 27 female, 10 PD with tremors,\nsidedness 7, 8 and 5. Counting only an explicit 'Mild' gives 52 (19 PD), with 4 PD of no\nsidedness, outside the tolerance of 0.5 on that count. The assumption follows Table 3's own count\nof 68 Mild participants among the 217, which needs the four empty fields counted as Mild. The rest\nof the notebook uses the 53.\n\"\"\")\n\n# ------------------------------------------------------------------ features and grid\nmd(r\"\"\"\n## Features and the evaluation grid\n\nFeatures (Table 4) are computed for the 53 under the readings O4 (pauses dropped or kept), O5\n(signed or absolute differences) and `clean`. The grid then runs O1 schemes a, b and c (d and e are\nread out of the same fits) under O3 (current or 2017 defaults); O2 is applied when combining.\n\"\"\")\n\ncode(r\"\"\"\ny = SUB.pd.to_numpy()\nids = list(SUB.index)\nFEATS = {}\nfor pause in (True, False):\n    for absd in (False, True):\n        for clean in (True, False):\n            FEATS[(pause, absd, clean)] = tappy.feature_table(keys_clean if clean else keys, ids, pause, absd)\nfor key, F in FEATS.items():\n    print(f\"pause dropped={key[0]!s:5} absdiff={key[1]!s:5} clean={key[2]!s:5}: missing values {int(F.isna().sum().sum())}; \"\n          f\"hold_R_mean range {F.hold_R_mean.min():.1f} to {F.hold_R_mean.max():.1f}; hold_R_sd max {F.hold_R_sd.max():.0f}\")\nF0 = FEATS[(True, False, True)]\nprint(\"\\nFeatures (O4 a, O5 a, clean), by group, mean (SD):\")\nprint(pd.DataFrame({\"PD\": F0[y == 1].mean().round(2).astype(str) + \" (\" + F0[y == 1].std().round(2).astype(str) + \")\",\n                    \"non-PD\": F0[y == 0].mean().round(2).astype(str) + \" (\" + F0[y == 0].std().round(2).astype(str) + \")\"}).to_string())\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\nCONFIGS = [(sch, old, pause, absd, clean) for sch in \"abc\" for old in (False, True)\n           for pause in (True, False) for absd in (False, True) for clean in (True, False)]\nO1_OF = {\"a\": [\"a\", \"e-a\"], \"b\": [\"b\", \"e-b\"], \"c\": [\"c\", \"d\"]}\n\n\ndef run_one(cfg, seed, lda=True):\n    sch, old, pause, absd, clean = cfg\n    F = FEATS[(pause, absd, clean)]\n    return cfg, tappy.evaluate(F[tappy.HOLD_FEATURES].to_numpy(), F[tappy.LAT_FEATURES].to_numpy(), y, sch, seed, old, lda)\n\n\ndef run_grid(seed, lda=True):\n    return dict(Parallel(n_jobs=4)(delayed(run_one)(c, seed, lda) for c in CONFIGS))\n\n\ndef readouts(grid, wt=tappy.WT, models=None):\n    rows = []\n    for cfg, ev in grid.items():\n        sch, old, pause, absd, clean = cfg\n        for o1 in O1_OF[sch]:\n            for eq2 in \"ab\":\n                r = tappy.readout(ev, y, o1, eq2, wt, models)\n                rows.append({\"O1\": o1, \"O2\": eq2, \"O3\": \"b\" if old else \"a\", \"O4\": \"a\" if pause else \"b\",\n                             \"O5\": \"b\" if absd else \"a\", \"clean\": clean, \"sens\": r[\"sens\"], \"spec\": r[\"spec\"],\n                             \"acc\": r[\"acc\"], \"auc\": r[\"auc\"], \"cfg\": cfg})\n    return pd.DataFrame(rows)\n\n\ndef failed_fits(grid):\n    return int(sum(np.isnan(ev[\"H\"]).all(axis=1).sum() + np.isnan(ev[\"L\"]).all(axis=1).sum() for ev in grid.values()))\n\n\nt = time.time()\nS7 = seed_of(\"table7-fig6-group-a\")\nGRIDS = {off: run_grid(S7 + off) for off in OFFSETS}\nprint(f\"{len(CONFIGS)} configurations x {len(OFFSETS)} seeds in {time.time() - t:.0f} s; \"\n      f\"models that failed in every fold: {sum(failed_fits(g) for g in GRIDS.values())}\")\n\"\"\")\n\n# ------------------------------------------------------------------ claim 3\nmd(r\"\"\"\n## table7-fig6-group-a\n\n> On the Group A analysis subset the ensemble classified all 20 PD and all 33 control participants\n> correctly, with sensitivity, specificity and accuracy of 100% and an AUC of 1.00.\n\nReproduced when, under one combination of O1 (a to e), O2, O3, O4 and O5 (and here `clean`), all\nfour values are within tolerance: sensitivity, specificity and accuracy at least 90%, AUC at least\n0.90.\n\"\"\")\n\ncode(r\"\"\"\ndef within7(df):\n    return (df.sens >= 90) & (df.spec >= 90) & (df.acc >= 90) & (df.auc >= 0.9)\n\n\nR7 = readouts(GRIDS[0])\nR7[\"within\"] = within7(R7)\nshow = [\"O1\", \"O2\", \"O3\", \"O4\", \"O5\", \"clean\", \"sens\", \"spec\", \"acc\", \"auc\"]\nprint(\"Combinations:\", len(R7), \"; with all four within tolerance:\", int(R7.within.sum()))\nprint(\"\\nBest 15 by accuracy, claim seed:\")\nprint(R7.sort_values([\"acc\", \"auc\"], ascending=False)[show].head(15).round(3).to_string(index=False))\nprint(\"\\nRange over all combinations: sens\", R7.sens.min().round(1), \"to\", R7.sens.max().round(1), \"; spec\",\n      R7.spec.min().round(1), \"to\", R7.spec.max().round(1), \"; acc\", R7.acc.min().round(1), \"to\", R7.acc.max().round(1),\n      \"; AUC\", R7.auc.min().round(3), \"to\", R7.auc.max().round(3))\nprint(\"\\nBest accuracy by O1 reading and clean:\")\nprint(R7.groupby([\"O1\", \"clean\"])[[\"acc\", \"auc\"]].max().round(3).to_string())\nseed_rows = []\nfor off in OFFSETS:\n    r = readouts(GRIDS[off])\n    seed_rows.append({\"seed\": S7 + off, \"max acc\": r.acc.max(), \"max AUC\": r.auc.max(),\n                      \"combos within\": int(within7(r).sum())})\nprint(\"\\nOver the five seeds:\")\nprint(pd.DataFrame(seed_rows).round(3).to_string(index=False))\nmain7 = R7[(R7.O1 == \"a\") & (R7.O2 == \"a\") & (R7.O3 == \"a\") & (R7.O4 == \"a\") & (R7.O5 == \"a\") & R7.clean].iloc[0]\nprint(\"\\nReading O1 a, O2 a, O3 a, O4 a, O5 a, clean:\", main7[[\"sens\", \"spec\", \"acc\", \"auc\"]].round(3).to_dict())\n\"\"\", [\"claim:table7-fig6-group-a\"])\n\ncode(r\"\"\"\n# Fig 6: ROC of the best combination by accuracy under the claim seed, and of the reading O1 a ... O5 a, clean.\nfrom sklearn.metrics import roc_curve\nbest7 = R7.sort_values([\"acc\", \"auc\"], ascending=False).iloc[0]\nfig, ax = plt.subplots(figsize=(4.5, 4.5))\nfor row, lab in ((best7, \"best combination\"), (main7, \"O1-O5 a, clean\")):\n    r = tappy.readout(GRIDS[0][row.cfg], y, row.O1, row.O2)\n    mask = GRIDS[0][row.cfg][\"test\"] if row.O1 == \"d\" else np.ones(len(y), bool)\n    fpr, tpr, _ = roc_curve(y[mask], r[\"p\"][mask])\n    ax.plot(fpr, tpr, label=f\"{lab} (AUC {row.auc:.2f})\")\nax.plot([0, 1], [0, 1], \"k:\", lw=0.8)\nax.set_xlabel(\"1 - specificity\"); ax.set_ylabel(\"sensitivity\"); ax.legend(fontsize=8); ax.set_title(\"Group A\")\nplt.show()\nprint(\"Best combination:\", best7[show].to_dict())\n\"\"\", [\"claim:table7-fig6-group-a\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** No combination of the readings reaches the paper's 100%; the numbers\nabove give the best and the range, and the count of combinations within tolerance under each seed.\nThe readings whose pre-processing (LDA fitted with the labels of all 53) is done before the folds\n(O1 b, e-b) or that score the training participants (O1 c) give the highest values, but still below\nthe tolerance on at least one of the four values.\n\"\"\")\n\n# ------------------------------------------------------------------ claim 4\nmd(r\"\"\"\n## fig7-group-a-probabilities\n\n> The ensemble's PD probabilities differ significantly between Group A participants predicted as\n> PD and those predicted as non-PD (Welch's F(1, 12.224) = 86.71, p < 0.001).\n\nA Welch ANOVA of P_PD under each reading of table7-fig6-group-a, grouped by predicted class and\nby true status. Reproduced when under one reading p < 0.01 and F is within 86.71 +/- 8.67;\npartially reproduced when p < 0.01 but F is outside.\n\"\"\")\n\ncode(r\"\"\"\ndef welch_rows(grid, yv):\n    rows = []\n    for cfg, ev in grid.items():\n        for o1 in O1_OF[cfg[0]]:\n            for eq2 in \"ab\":\n                p = tappy.readout(ev, yv, o1, eq2)[\"p\"]\n                mask = ev[\"test\"] if o1 == \"d\" else np.ones(len(yv), bool)\n                pp, yy = p[mask], yv[mask]\n                for grouping, g in ((\"true status\", yy), (\"predicted\", (pp >= 0.5).astype(int))):\n                    if g.sum() < 2 or (1 - g).sum() < 2:\n                        rows.append({\"cfg\": cfg, \"O1\": o1, \"O2\": eq2, \"grouping\": grouping, \"F\": np.nan, \"df2\": np.nan, \"p\": np.nan})\n                        continue\n                    F, df2, pv = tappy.welch_anova(pp[g == 1], pp[g == 0])\n                    rows.append({\"cfg\": cfg, \"O1\": o1, \"O2\": eq2, \"grouping\": grouping, \"F\": F, \"df2\": df2, \"p\": pv})\n    return pd.DataFrame(rows)\n\n\nW7 = welch_rows(GRIDS[0], y)\nW7[\"match\"] = (W7.p < 0.01) & ((W7.F - 86.71).abs() <= 8.67)\nprint(\"Readings:\", len(W7), \"; p < 0.01:\", int((W7.p < 0.01).sum()), \"; p < 0.01 and F within 86.71 +/- 8.67:\", int(W7.match.sum()))\nprint(\"F range:\", round(W7.F.min(), 2), \"to\", round(W7.F.max(), 2))\nprint(\"\\nBy O1 and grouping, largest F and its p:\")\nidx = W7.groupby([\"O1\", \"grouping\"]).F.idxmax()\nprint(W7.loc[idx, [\"O1\", \"grouping\", \"O2\", \"F\", \"df2\", \"p\"]].round(4).to_string(index=False))\nprint(\"\\nReadings with F within tolerance and p < 0.01:\")\nprint(W7[W7.match][[\"cfg\", \"O1\", \"O2\", \"grouping\", \"F\", \"df2\", \"p\"]].round(4).to_string(index=False))\nr = W7[(W7.cfg == main7.cfg) & (W7.O1 == \"a\") & (W7.O2 == \"a\")]\nprint(\"\\nReading O1-O5 a, clean:\", r[[\"grouping\", \"F\", \"df2\", \"p\"]].round(4).to_dict(\"records\"))\nseedW = []\nfor off in OFFSETS:\n    w = welch_rows(GRIDS[off], y)\n    seedW.append({\"seed\": S7 + off, \"readings matching\": int(((w.p < 0.01) & ((w.F - 86.71).abs() <= 8.67)).sum()),\n                  \"readings p<0.01\": int((w.p < 0.01).sum())})\nprint(pd.DataFrame(seedW).to_string(index=False))\n\"\"\", [\"claim:fig7-group-a-probabilities\"])\n\nmd(r\"\"\"\n**Result: see the summary.** The outcome follows the counts printed above.\n\"\"\")\n\n# ------------------------------------------------------------------ claim 5\nmd(r\"\"\"\n## latency-better-than-hold\n\n> On Group A the Latency feature group classifies participants with a higher accuracy than the\n> Hold group.\n\nThe accuracy of the Hold group's mean probability against the Latency group's, under the readings\nof table7-fig6-group-a (O1, O3, O4, O5, and `clean`). No reading reproduces table7-fig6-group-a, so\nthe criterion is applied under every reading.\n\"\"\")\n\ncode(r\"\"\"\ndef group_acc(grid, models=None):\n    rows = []\n    idx = list(range(8)) if models is None else list(models)\n    for cfg, ev in grid.items():\n        for o1 in O1_OF[cfg[0]]:\n            accs = {}\n            for gname in (\"H\", \"L\"):\n                p = np.nanmean(ev[gname][idx], axis=0)\n                if o1 == \"d\":\n                    accs[gname] = tappy.metrics(y[ev[\"test\"]], p[ev[\"test\"]])[\"acc\"]\n                elif o1.startswith(\"e\"):\n                    accs[gname] = np.mean([tappy.metrics(y[ev[\"fold\"] == k], p[ev[\"fold\"] == k])[\"acc\"] for k in range(10)])\n                else:\n                    accs[gname] = tappy.metrics(y, p)[\"acc\"]\n            rows.append({\"cfg\": cfg, \"O1\": o1, \"acc Hold\": accs[\"H\"], \"acc Latency\": accs[\"L\"]})\n    return pd.DataFrame(rows)\n\n\nGA = group_acc(GRIDS[0])\nGA[\"latency higher\"] = GA[\"acc Latency\"] > GA[\"acc Hold\"]\nprint(\"Readings:\", len(GA), \"; Latency higher:\", int(GA[\"latency higher\"].sum()),\n      \"; equal:\", int((GA[\"acc Latency\"] == GA[\"acc Hold\"]).sum()), \"; Hold higher:\", int((GA[\"acc Latency\"] < GA[\"acc Hold\"]).sum()))\nprint(\"Median accuracy, Hold\", round(GA[\"acc Hold\"].median(), 1), \"Latency\", round(GA[\"acc Latency\"].median(), 1))\nprint(GA.groupby(\"O1\")[[\"acc Hold\", \"acc Latency\", \"latency higher\"]].mean().round(2).to_string())\nGA[\"clean\"] = [c[4] for c in GA.cfg]\nprint(GA.groupby(\"clean\")[[\"acc Hold\", \"acc Latency\", \"latency higher\"]].mean().round(2).to_string())\nfor off in OFFSETS:\n    g = group_acc(GRIDS[off])\n    print(f\"seed {S7 + off}: Latency higher in {int((g['acc Latency'] > g['acc Hold']).sum())} of {len(g)}\")\n\"\"\", [\"claim:latency-better-than-hold\"])\n\nmd(\"**Result: see the summary.**\")\n\n# ------------------------------------------------------------------ claim 6\nmd(r\"\"\"\n## ensemble-better-than-single-models\n\n> Single classifiers differed in their accuracy, and accuracy increased as they were combined into\n> the meta-classifier, so that the ensemble of all eight models was optimal.\n\nEach classifier alone, on both groups combined by Eq 2, against the eight-model ensemble, under the\nreadings of table7-fig6-group-a. Holds in a reading when the ensemble's accuracy is at least that\nof every single model and above their mean.\n\"\"\")\n\ncode(r\"\"\"\ndef ensemble_rows(grid):\n    rows = []\n    for cfg, ev in grid.items():\n        for o1 in O1_OF[cfg[0]]:\n            for eq2 in \"ab\":\n                ens = tappy.readout(ev, y, o1, eq2)[\"acc\"]\n                singles = [tappy.readout(ev, y, o1, eq2, models=[i])[\"acc\"] for i in range(8)]\n                rows.append({\"cfg\": cfg, \"O1\": o1, \"O2\": eq2, \"ensemble\": ens, **dict(zip(tappy.MODEL_NAMES, singles)),\n                             \"best single\": max(singles), \"mean single\": float(np.mean(singles))})\n    df = pd.DataFrame(rows)\n    df[\"holds\"] = (df.ensemble >= df[\"best single\"]) & (df.ensemble > df[\"mean single\"])\n    return df\n\n\nEN = ensemble_rows(GRIDS[0])\nprint(\"Readings:\", len(EN), \"; ensemble >= every single model and > their mean:\", int(EN.holds.sum()),\n      \"; ensemble > mean of singles:\", int((EN.ensemble > EN[\"mean single\"]).sum()))\nprint(\"\\nMean accuracy over readings:\")\nprint(EN[[\"ensemble\"] + tappy.MODEL_NAMES + [\"best single\", \"mean single\"]].mean().round(1).to_string())\nprint(\"\\nBy O1:\")\nprint(EN.groupby(\"O1\")[[\"ensemble\", \"best single\", \"mean single\", \"holds\"]].mean().round(2).to_string())\nfor off in OFFSETS:\n    e = ensemble_rows(GRIDS[off])\n    print(f\"seed {S7 + off}: holds in {int(e.holds.sum())} of {len(e)}\")\n\"\"\", [\"claim:ensemble-better-than-single-models\"])\n\nmd(\"**Result: see the summary.**\")\n\n# ------------------------------------------------------------------ claim 7\nmd(r\"\"\"\n## lda-improves-accuracy\n\n> Including LDA as a pre-processing step significantly improved classification accuracy.\n\nThe pipeline is run without LDA (the 9 and 18 scaled features go to the classifiers), under the\nsame configurations and seeds as table7-fig6-group-a, so that each comparison is paired.\n\"\"\")\n\ncode(r\"\"\"\nt = time.time()\nGRIDS_NOLDA = {off: run_grid(S7 + off, lda=False) for off in OFFSETS}\nprint(f\"without LDA: {time.time() - t:.0f} s; models that failed in every fold: {sum(failed_fits(g) for g in GRIDS_NOLDA.values())}\")\n\n\ndef lda_rows(off):\n    a = readouts(GRIDS[off]); b = readouts(GRIDS_NOLDA[off])\n    a[\"acc no LDA\"] = b.acc.to_numpy(); a[\"auc no LDA\"] = b.auc.to_numpy()\n    return a\n\n\nLD = lda_rows(0)\nprint(\"Readings:\", len(LD), \"; accuracy with LDA higher:\", int((LD.acc > LD[\"acc no LDA\"]).sum()),\n      \"; equal:\", int((LD.acc == LD[\"acc no LDA\"]).sum()), \"; lower:\", int((LD.acc < LD[\"acc no LDA\"]).sum()))\nprint(\"Mean accuracy with LDA\", round(LD.acc.mean(), 1), \"without\", round(LD[\"acc no LDA\"].mean(), 1),\n      \"; mean AUC with\", round(LD.auc.mean(), 3), \"without\", round(LD[\"auc no LDA\"].mean(), 3))\nprint(LD.groupby(\"O1\")[[\"acc\", \"acc no LDA\", \"auc\", \"auc no LDA\"]].mean().round(2).to_string())\nfor off in OFFSETS:\n    l = lda_rows(off)\n    print(f\"seed {S7 + off}: LDA higher in {int((l.acc > l['acc no LDA']).sum())} of {len(l)}, lower in {int((l.acc < l['acc no LDA']).sum())}\")\n\"\"\", [\"claim:lda-improves-accuracy\"])\n\nmd(\"**Result: see the summary.**\")\n\n# ------------------------------------------------------------------ claim 8\nmd(r\"\"\"\n## weight-1-2-optimal\n\n> A weight of 1.2 on the Latency group gave the optimum result among the weights tried.\n\nReadings (a) Wt from 0.5 to 2.0 and (b) from 1.0 to 2.0, in steps of 0.1, under every reading of\ntable7-fig6-group-a. Holds in a reading when no weight gives a higher accuracy than 1.2.\n\"\"\")\n\ncode(r\"\"\"\nWTS_A = np.round(np.arange(0.5, 2.001, 0.1), 1)\nWTS_B = np.round(np.arange(1.0, 2.001, 0.1), 1)\n\n\ndef weight_rows(grid):\n    per_wt = {w: readouts(grid, wt=w) for w in WTS_A}\n    base = per_wt[1.2]\n    out = base[[\"O1\", \"O2\", \"O3\", \"O4\", \"O5\", \"clean\"]].copy()\n    out[\"acc 1.2\"] = base.acc.to_numpy()\n    accA = np.column_stack([per_wt[w].acc.to_numpy() for w in WTS_A])\n    accB = np.column_stack([per_wt[w].acc.to_numpy() for w in WTS_B])\n    out[\"max acc (a)\"] = accA.max(axis=1); out[\"max acc (b)\"] = accB.max(axis=1)\n    out[\"holds (a)\"] = out[\"acc 1.2\"] >= out[\"max acc (a)\"]\n    out[\"holds (b)\"] = out[\"acc 1.2\"] >= out[\"max acc (b)\"]\n    auc = pd.DataFrame({w: per_wt[w].auc.to_numpy() for w in WTS_A})\n    return out, auc, accA\n\n\nWR, WAUC, WACC = weight_rows(GRIDS[0])\nprint(\"Readings:\", len(WR), \"; 1.2 optimal (ties allowed) over 0.5-2.0:\", int(WR[\"holds (a)\"].sum()),\n      \"; over 1.0-2.0:\", int(WR[\"holds (b)\"].sum()))\nprint(\"\\nMean accuracy and AUC over readings, by weight:\")\nprint(pd.DataFrame({\"acc\": WACC.mean(axis=0), \"auc\": WAUC.mean(axis=0).to_numpy()}, index=WTS_A).round(3).T.to_string())\nbest_wt = WTS_A[WACC.argmax(axis=1)]\nprint(\"\\nWeight with the highest accuracy (first of ties), counts over readings:\", pd.Series(best_wt).value_counts().sort_index().to_dict())\nfor off in OFFSETS:\n    w = weight_rows(GRIDS[off])[0]\n    print(f\"seed {S7 + off}: 1.2 optimal in {int(w['holds (a)'].sum())} (a) and {int(w['holds (b)'].sum())} (b) of {len(w)}\")\n\"\"\", [\"claim:weight-1-2-optimal\"])\n\nmd(\"**Result: see the summary.**\")\n\n# ------------------------------------------------------------------ claim 9\nmd(r\"\"\"\n## individual-features-unreliable\n\n> Individual keystroke features were not a reliable indicator of PD, so the classification used\n> combinations of many features.\n\nNo reading reproduces table7-fig6-group-a, so the scheme is O1 a (10-fold CV, pre-processing\ninside the folds) with O3 a, O4 a, O5 a and `clean`. Each of the 27 scaled features alone goes\nthrough (a) the eight-model mean-probability classifier and (b) default logistic regression, and\nthe best accuracy is compared with the full ensemble's under the same settings and seed.\n\"\"\")\n\ncode(r\"\"\"\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import StratifiedKFold\n\n\ndef single_feature_acc(F, seed):\n    skf = StratifiedKFold(n_splits=10, shuffle=True, random_state=seed)\n    folds = list(skf.split(np.zeros(len(y)), y))\n\n    def one(feat):\n        X = F[[feat]].to_numpy()\n        pe = np.full(len(y), np.nan); pl = np.full(len(y), np.nan)\n        for tr, te in folds:\n            prep = tappy.Prep(lda=False).fit(X[tr], y[tr])\n            Z = prep.transform(X)\n            pe[te] = np.nanmean(tappy._fit_predict(tappy.make_models(seed), Z[tr], y[tr], Z[te]), axis=0)\n            pl[te] = LogisticRegression().fit(Z[tr], y[tr]).predict_proba(Z[te])[:, 1]\n        return feat, tappy.metrics(y, pe)[\"acc\"], tappy.metrics(y, pl)[\"acc\"], tappy.metrics(y, pe)[\"auc\"]\n\n    res = Parallel(n_jobs=4)(delayed(one)(f) for f in tappy.FEATURES)\n    return pd.DataFrame(res, columns=[\"feature\", \"acc ensemble\", \"acc logistic\", \"auc ensemble\"]).set_index(\"feature\")\n\n\nS9 = seed_of(\"individual-features-unreliable\")\nF9 = FEATS[(True, False, True)]\nSF, ENS9 = {}, {}\nfor off in OFFSETS:\n    SF[off] = single_feature_acc(F9, S9 + off)\n    ev = tappy.evaluate(F9[tappy.HOLD_FEATURES].to_numpy(), F9[tappy.LAT_FEATURES].to_numpy(), y, \"a\", S9 + off, False)\n    ENS9[off] = tappy.readout(ev, y, \"a\", \"a\")\nprint(SF[0].sort_values(\"acc ensemble\", ascending=False).round(3).to_string())\nprint(\"\\nFull ensemble, claim seed:\", {m: round(ENS9[0][m], 3) for m in (\"sens\", \"spec\", \"acc\", \"auc\")})\nprint(\"Majority-class accuracy (all non-PD):\", round(100 * (y == 0).mean(), 1))\nfor off in OFFSETS:\n    print(f\"seed {S9 + off}: ensemble acc {ENS9[off]['acc']:.1f}; best single feature (a) {SF[off]['acc ensemble'].max():.1f} \"\n          f\"({SF[off]['acc ensemble'].idxmax()}), (b) {SF[off]['acc logistic'].max():.1f} ({SF[off]['acc logistic'].idxmax()}); \"\n          f\"features reaching the ensemble: (a) {int((SF[off]['acc ensemble'] >= ENS9[off]['acc']).sum())}, \"\n          f\"(b) {int((SF[off]['acc logistic'] >= ENS9[off]['acc']).sum())}\")\n\"\"\", [\"claim:individual-features-unreliable\"])\n\nmd(\"**Result: see the summary.**\")\n\n# ------------------------------------------------------------------ claim 15 (Group A, first N)\nmd(r\"\"\"\n## under-400-words-sufficient\n\n> Less than 400 words of typing is enough for reliable detection.\n\nEach participant's features from their first N keystroke rows only, N = 2000 (reading a) or 500\n(reading b), with O1 a to O5 a and `clean` (no reading reproduces table7-fig6-group-a).\nReproduced when, under one N, sensitivity, specificity and accuracy are at least 90%.\n\"\"\")\n\ncode(r\"\"\"\nS15 = seed_of(\"under-400-words-sufficient\")\nrows = []\nfor n in (2000, 500):\n    Fn = tappy.feature_table(keys_clean, ids, True, False, first_n=n)\n    for off in OFFSETS:\n        ev = tappy.evaluate(Fn[tappy.HOLD_FEATURES].to_numpy(), Fn[tappy.LAT_FEATURES].to_numpy(), y, \"a\", S15 + off, False)\n        r = tappy.readout(ev, y, \"a\", \"a\")\n        rows.append({\"N\": n, \"seed\": S15 + off, \"missing features\": int(Fn.isna().sum().sum()),\n                     **{m: r[m] for m in (\"sens\", \"spec\", \"acc\", \"auc\")}})\nW400 = pd.DataFrame(rows)\nprint(W400.round(3).to_string(index=False))\nprint(\"\\nAll keystrokes, same settings and claim seed of table7:\", main7[[\"sens\", \"spec\", \"acc\", \"auc\"]].round(3).to_dict())\n\"\"\", [\"claim:under-400-words-sufficient\"])\n\nmd(\"**Result: see the summary.**\")\n\n# ------------------------------------------------------------------ Group B\nmd(r\"\"\"\n## group-b-subset\n\n> Of the 85 subjects of the neuroQWERTY MIT-CSXPD dataset, 50 had Mild severity, did not take\n> levodopa and had at least 500 keystrokes, 12 with PD and 38 controls.\n\nMild is UPDRS-III below 20 (Table 6). The dataset holds no medication records (its ground-truth\ntables give pID, gt, updrs108, afTap, sTap, nqScore, typingSpeed and the file names), so the\nlevodopa filter cannot be read from them; its readme calls MIT-CS2PD the \"De-Novo Parkinson's\nDisease dataset\", so its PD subjects took no medication. Readings of the filter: (i) none applied;\n(ii) the PD subjects of MIT-CS1PD excluded. Keystroke count O6 (a) every key in the file, (b) the\nletter and space keys kept by the conversion; recordings O7 (a) the first, (b) both pooled.\n\"\"\")\n\ncode(r\"\"\"\nt = time.time()\ngtB, rawB = tappy.load_group_b()\nSB = tappy.group_b_subjects(gtB, rawB)\nprint(f\"nqmitcsxpd {tappy.NQ}: {len(gtB)} subjects, {len(rawB)} typing files, read in {time.time() - t:.0f} s\")\nprint(\"Ground-truth columns:\", list(gtB.columns))\nprint(SB.groupby([\"set\", \"pd\"]).agg(subjects=(\"updrs\", \"size\"), updrs_min=(\"updrs\", \"min\"), updrs_max=(\"updrs\", \"max\"),\n                                    recordings=(\"n_files\", \"max\"), keys_min=(\"keys_all_first\", \"min\"),\n                                    keys_max=(\"keys_all_first\", \"max\")).to_string())\n\"\"\", [\"sanity\"])\n\ncode(r\"\"\"\nrows, BSUB = [], {}\nfor lev in (\"none\", \"CS1PD PD excluded\"):\n    for o6 in (\"a\", \"b\"):\n        for o7 in (\"a\", \"b\"):\n            col = (\"keys_all_\" if o6 == \"a\" else \"keys_kept_\") + (\"first\" if o7 == \"a\" else \"pooled\")\n            keep = ((SB.pd == 0) | (SB.updrs < tappy.MILD_UPDRS_B)) & (SB[col] >= tappy.MIN_KEYS_B)\n            if lev != \"none\":\n                keep &= ~((SB.set == \"MIT-CS1PD\") & (SB.pd == 1))\n            s = SB[keep]\n            BSUB[(lev, o6, o7)] = s\n            ok = abs(len(s) - 50) <= 5 and abs(s.pd.sum() - 12) <= 1.2 and abs((s.pd == 0).sum() - 38) <= 3.8\n            rows.append({\"levodopa\": lev, \"O6\": o6, \"O7\": o7, \"subjects\": len(s), \"PD\": int(s.pd.sum()),\n                         \"controls\": int((s.pd == 0).sum()), \"all within tolerance\": ok})\nGB = pd.DataFrame(rows)\nprint(GB.to_string(index=False))\nprint(\"\\nPaper: 50 subjects, 12 PD (tolerance 1.2), 38 controls\")\nmildpd = SB[(SB.pd == 1) & (SB.updrs < 20)]\nprint(\"PD with UPDRS-III < 20, by set:\", mildpd.groupby(\"set\").size().to_dict(), \"; their fewest keys:\", int(mildpd.keys_kept_first.min()))\nprint(\"Subjects below 500 keys (first recording, all keys):\", SB[SB.keys_all_first < 500][[\"set\", \"pd\", \"updrs\", \"keys_all_first\"]].to_dict(\"index\"))\n\"\"\", [\"claim:group-b-subset\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** Under every reading the PD count is 14 or 21, against 12 (tolerance\n1.2); the de-novo set alone holds 14 PD subjects with UPDRS-III below 20, all with more than 500\nkeys, so no levodopa filter that keeps them can reach 12. Controls are 40 (38 +/- 3.8) and the totals\n54 or 61 (50 +/- 5).\n\"\"\")\n\nmd(r\"\"\"\n## table8-fig8-group-b\n\n> Trained on all of Group A and applied to the 50 Group B subjects, the ensemble classified 11 of\n> 12 PD and 36 of 38 controls correctly, with sensitivity 92%, specificity 95%, accuracy 94% and an\n> AUC of 0.97.\n\nThe pipeline is fitted on the 53 and applied to the Group B subset (O6 a, O7 as read, levodopa\nreadings i and ii), under O2, O3, O4, O5, O7, O9 and `clean`, in every combination.\n\"\"\")\n\ncode(r\"\"\"\nS8 = seed_of(\"table8-fig8-group-b\")\nBCONF = [(old, pause, absd, clean, o7, o9, lev) for old in (False, True) for pause in (True, False)\n         for absd in (False, True) for clean in (True, False) for o7 in (\"a\", \"b\") for o9 in (\"a\", \"b\")\n         for lev in (\"none\", \"CS1PD PD excluded\")]\nFB = {}\nfor o7 in (\"a\", \"b\"):\n    for pause in (True, False):\n        for absd in (False, True):\n            for clean in (True, False):\n                FB[(o7, pause, absd, clean)] = tappy.group_b_features(gtB, rawB, list(SB.index), o7 == \"b\", pause, absd, clean)\nprint(\"Group B feature tables:\", len(FB), \"; missing values in the first:\", int(FB[(\"a\", True, False, True)].isna().sum().sum()))\n\n\ndef run_b(cfg, seed):\n    old, pause, absd, clean, o7, o9, lev = cfg\n    sub = BSUB[(lev, \"a\", o7)]\n    FA = FEATS[(pause, absd, clean)]\n    FBt = FB[(o7, pause, absd, clean)].loc[sub.index]\n    r = tappy.train_all_predict(FA[tappy.HOLD_FEATURES].to_numpy(), FA[tappy.LAT_FEATURES].to_numpy(), y,\n                                FBt[tappy.HOLD_FEATURES].to_numpy(), FBt[tappy.LAT_FEATURES].to_numpy(), seed, old, o9)\n    return cfg, r, sub.pd.to_numpy()\n\n\ndef b_rows(seed):\n    res = Parallel(n_jobs=4)(delayed(run_b)(c, seed) for c in BCONF)\n    rows = []\n    for cfg, r, yb in res:\n        for eq2 in \"ab\":\n            p = tappy.combine(np.nanmean(r[\"H\"], axis=0), np.nanmean(r[\"L\"], axis=0), tappy.WT, eq2)\n            m = tappy.metrics(yb, p)\n            old, pause, absd, clean, o7, o9, lev = cfg\n            rows.append({\"O2\": eq2, \"O3\": \"b\" if old else \"a\", \"O4\": \"a\" if pause else \"b\", \"O5\": \"b\" if absd else \"a\",\n                         \"clean\": clean, \"O7\": o7, \"O9\": o9, \"levodopa\": lev, \"n\": len(yb), **m, \"p\": p, \"yb\": yb})\n    return pd.DataFrame(rows)\n\n\nt = time.time()\nRB = {off: b_rows(S8 + off) for off in OFFSETS}\nprint(f\"{len(BCONF)} configurations x {len(OFFSETS)} seeds in {time.time() - t:.0f} s\")\n\"\"\")\n\ncode(r\"\"\"\ndef within8(df):\n    return ((df.sens - 92).abs() <= 9.2) & ((df.spec - 95).abs() <= 9.5) & ((df.acc - 94).abs() <= 9.4) & ((df.auc - 0.97).abs() <= 0.097)\n\n\nR8 = RB[0].copy()\nR8[\"within\"] = within8(R8)\nshowb = [\"O2\", \"O3\", \"O4\", \"O5\", \"clean\", \"O7\", \"O9\", \"levodopa\", \"n\", \"TP\", \"FN\", \"TN\", \"FP\", \"sens\", \"spec\", \"acc\", \"auc\"]\nprint(\"Combinations:\", len(R8), \"; all four within tolerance:\", int(R8.within.sum()))\nprint(R8.sort_values([\"acc\", \"auc\"], ascending=False)[showb].head(12).round(3).to_string(index=False))\nprint(\"\\nRange: sens\", R8.sens.min().round(1), \"to\", R8.sens.max().round(1), \"; spec\", R8.spec.min().round(1), \"to\", R8.spec.max().round(1),\n      \"; acc\", R8.acc.min().round(1), \"to\", R8.acc.max().round(1), \"; AUC\", R8.auc.min().round(3), \"to\", R8.auc.max().round(3))\nmain8 = R8[(R8.O2 == \"a\") & (R8.O3 == \"a\") & (R8.O4 == \"a\") & (R8.O5 == \"a\") & R8.clean & (R8.O7 == \"a\") & (R8.O9 == \"a\") & (R8.levodopa == \"none\")].iloc[0]\nprint(\"\\nReading O2-O9 a, clean, no levodopa filter:\", main8[[\"n\", \"TP\", \"FN\", \"TN\", \"FP\", \"sens\", \"spec\", \"acc\", \"auc\"]].to_dict())\nprint(\"Share predicted PD over all combinations, median:\", round(float(np.median([(p >= 0.5).mean() for p in R8.p])), 3))\nfor off in OFFSETS:\n    r = RB[off]\n    print(f\"seed {S8 + off}: max acc {r.acc.max():.1f}, max AUC {r.auc.max():.3f}, combos within {int(within8(r).sum())}\")\n\"\"\", [\"claim:table8-fig8-group-b\"])\n\nmd(\"**Result: see the summary.**\")\n\nmd(r\"\"\"\n## fig9-group-b-probabilities\n\n> The ensemble's PD probabilities differ significantly between the Group B subjects with and\n> without PD (Welch's F(1, 18.465) = 57.80, p < 0.001).\n\nWelch ANOVA of P_PD from every reading of table8-fig8-group-b, grouped (a) by true status and (b)\nby predicted class. Reproduced when under one reading p < 0.01 and F is within 57.80 +/- 5.78.\n\"\"\")\n\ncode(r\"\"\"\ndef welch_b(df):\n    rows = []\n    for _, r in df.iterrows():\n        for grouping, g in ((\"true status\", r.yb), (\"predicted\", (r.p >= 0.5).astype(int))):\n            if g.sum() < 2 or (1 - g).sum() < 2:\n                rows.append({\"grouping\": grouping, \"F\": np.nan, \"df2\": np.nan, \"pval\": np.nan}); continue\n            F, df2, pv = tappy.welch_anova(r.p[g == 1], r.p[g == 0])\n            rows.append({\"grouping\": grouping, \"F\": F, \"df2\": df2, \"pval\": pv})\n    return pd.DataFrame(rows)\n\n\nW9 = welch_b(RB[0])\nW9[\"match\"] = (W9.pval < 0.01) & ((W9.F - 57.80).abs() <= 5.78)\nprint(\"Readings:\", len(W9), \"; p < 0.01:\", int((W9.pval < 0.01).sum()), \"; matching:\", int(W9.match.sum()))\nprint(W9.groupby(\"grouping\").agg(F_min=(\"F\", \"min\"), F_max=(\"F\", \"max\"), p_min=(\"pval\", \"min\"),\n                                 n_p01=(\"pval\", lambda s: int((s < 0.01).sum())), n_match=(\"match\", \"sum\")).round(4).to_string())\ni = R8.index[(R8.O2 == \"a\") & (R8.O3 == \"a\") & (R8.O4 == \"a\") & (R8.O5 == \"a\") & R8.clean & (R8.O7 == \"a\") & (R8.O9 == \"a\") & (R8.levodopa == \"none\")][0]\nprint(\"Reading O2-O9 a, clean, no levodopa filter:\", W9.iloc[[2 * i, 2 * i + 1]].round(4).to_dict(\"records\"))\nfor off in OFFSETS:\n    w = welch_b(RB[off])\n    print(f\"seed {S8 + off}: matching {int(((w.pval < 0.01) & ((w.F - 57.8).abs() <= 5.78)).sum())}, p<0.01 {int((w.pval < 0.01).sum())}\")\n\"\"\", [\"claim:fig9-group-b-probabilities\"])\n\nmd(\"**Result: see the summary.**\")\n\nmd(r\"\"\"\n## table9-better-than-clinicians\n\n> In both groups the classifier's sensitivity (92 to 100%) and specificity (95 to 100%) exceed\n> those of non-specialist clinicians (74% and 79%), and its specificity exceeds that of\n> specialists (65%), the clinician values taken from Schrag et al.\n\nNo reading reproduces table7-fig6-group-a or table8-fig8-group-b. The comparison is made on the\nreadings O1-O9 a with `clean` (the defaults named by under-400-words-sufficient), and the number of\nreadings in each group that pass is shown.\n\"\"\")\n\ncode(r\"\"\"\ndef passes(df):\n    return (df.sens > 74) & (df.spec > 79) & (df.spec > 65)\n\n\nprint(\"Group A, O1-O5 a, clean:\", main7[[\"sens\", \"spec\"]].round(1).to_dict(), \"-> passes:\", bool(passes(main7.to_frame().T).iloc[0]))\nprint(\"Group B, O2-O9 a, clean:\", main8[[\"sens\", \"spec\"]].round(1).to_dict(), \"-> passes:\", bool(passes(main8.to_frame().T).iloc[0]))\nprint(\"Group A readings passing:\", int(passes(R7).sum()), \"of\", len(R7))\nprint(\"Group B readings passing:\", int(passes(R8).sum()), \"of\", len(R8))\n\"\"\", [\"claim:table9-better-than-clinicians\"])\n\nmd(\"**Result: see the summary.**\")\n\nmd(r\"\"\"\n## abstract-two-groups-combined\n\n> Over the two participant groups together (103 subjects, 32 with mild PD), the approach\n> discriminated early-PD subjects from controls with 96% sensitivity, 97% specificity and an AUC of\n> 0.98.\n\n(a) The mean of the Group A and Group B values; (b) counts pooled over both groups, with the AUC\nof the pooled P_PD. On the default readings (O1-O9 a, `clean`), as for table9-better-than-clinicians.\n\"\"\")\n\ncode(r\"\"\"\nfrom sklearn.metrics import roc_auc_score\npA = tappy.readout(GRIDS[0][main7.cfg], y, \"a\", \"a\")[\"p\"]\npB, yB = main8.p, main8.yb\nmean_read = {m: (main7[m] + main8[m]) / 2 for m in (\"sens\", \"spec\", \"auc\")}\nyy = np.r_[y, yB]; pp = np.r_[pA, pB]\npooled = tappy.metrics(yy, pp)\nprint(\"Subjects:\", len(yy), \"; PD:\", int(yy.sum()))\nprint(\"(a) mean of groups:\", {k: round(v, 3) for k, v in mean_read.items()})\nprint(\"(b) pooled:\", {k: round(pooled[k], 3) for k in (\"sens\", \"spec\", \"auc\")})\nprint(\"Expected: sens 96 +/- 9.6, spec 97 +/- 9.7, AUC 0.98 +/- 0.098\")\n\"\"\", [\"claim:abstract-two-groups-combined\"])\n\nmd(\"**Result: see the summary.**\")\n\nmd(r\"\"\"\n## Summary\n\nWritten after the full run; see the attempt record for the outcomes.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"Notebook run time: {(time.time() - started) / 60:.1f} min; peak memory \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.1f} GB\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, sys.argv[1])\nprint(\"cells\", len(cells))\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && uv pip install -q nbformat nbconvert ipykernel joblib 2>&1|tail -1; python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && cd entries/adams-2017 && date -u && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 reproduce_adams_2017.ipynb --output $TMPDIR/run1.ipynb 2>&1 | tail -5; date -u
```

```
cells 68
Thu Dec  3 01:22:23 UTC 2026
/tmp/claude-1001/env/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
  warnings.warn(
/tmp/claude-1001/env/lib/python3.13/site-packages/sklearn/svm/_base.py:236: FutureWarning: The `probability` parameter was deprecated in 1.9 and will be removed in version 1.11. Use `CalibratedClassifierCV(SVC(), ensemble=False)` instead of `SVC(probability=True)`
  warnings.warn(
[NbConvertApp] Writing 7227734 bytes to /tmp/claude-1001/run1.ipynb

real	14m26.292s
user	37m19.135s
sys	0m10.160s
Thu Dec  3 01:36:49 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import json
nb=json.load(open('run1.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    out=''
    for o in c.get('outputs',[]):
        if 'text' in o: out+=''.join(o['text'])
        elif o.get('output_type')=='error': out+='ERROR '+o['ename']+o['evalue']
        elif 'data' in o and 'text/plain' in o['data']: out+=''.join(o['data']['text/plain'])
    print(f'=== cell {i} {c["metadata"].get("tags")} len={len(out)}'); print(out[:3500])
EOF
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/850c11dd-b26d-491e-a869-7e7c02752a95/tool-results/bhl6ws9kb.txt

Preview (first 2KB):
=== cell 1 None len=125
tappy tappy/1.0.0: 227 user files; 622 keystroke files, 9316858 lines, 9316024 parsed, 834 dropped; 30 s; peak memory 2.5 GB

=== cell 3 ['sanity'] len=1615
Columns of the keystroke table: ['user', 'file', 'date', 'ts', 'hand', 'hold', 'dir', 'lat', 'flight']
Columns of the user table: ['BirthYear', 'Gender', 'Parkinsons', 'Tremors', 'DiagnosisYear', 'Sided', 'UPDRS', 'Impact', 'Levadopa', 'DA', 'MAOB', 'Other']

Hand: {'L': 4389141, 'R': 3308945, 'S': 1617938}
Direction: {'LL': 1957324, 'RL': 1648766, 'LR': 1545157, 'RR': 1304219, 'LS': 969120, 'SL': 783051, 'RS': 570373, 'SR': 459569, 'SS': 78445}
hold (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%: [-86399920.0, 0.0, 15.6, 101.6, 296.9, 445.3, 13594420.0]
lat (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%: [1.0, 11.7, 46.9, 230.5, 726.6, 793.0, 799.9]
flight (ms) quantiles 0, 0.1, 1, 50, 99, 99.9, 100%: [1.0, 3.9, 8.3, 160.2, 593.8, 707.0, 799.9]
Dates from 160607 to 170305
Rows whose date is not in the month of their file name: 0

User fields:
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/850c11dd-b26d-491e-a869-7e7c02752a95/tool-results/bhl6ws9kb.txt",
 "offset": 30
}
```

```
30	=== cell 5 ['finding-unlinked-users'] len=353
31	Users with a user file: 227 ; users with keystroke files: 266
32	User files without keystroke files: 10 ['0WTDIGPSBZ', '1WMVCCU4RH', '3LBXTMXULC', '5CECBJXGB3', 'K4TGUFAPJ8', 'KCHR1NSQZO', 'NTWSB0ULD7', 'QSFGD1TSPA', 'YFZEXV85OS', 'YWAWVFZZZE']
33	Keystroke users without a user file: 49 ; their keystrokes: 301835 ; of them with at least 2000 keystrokes: 12
34	
35	=== cell 7 ['finding-blank-impact'] len=740
36	PD users by Impact (217 users with keystrokes):
37	Impact      (empty)  ------  Medium  Mild  Severe
38	Parkinsons                                       
39	False             0      52       0     3       0
40	True              4       0      70    64      24
41	
42	PD users with an empty Impact field:
43	            Gender Tremors Sided Levadopa    n_keys
44	id                                                 
45	3MZWDTW7CC  Female   False  None    False   49011.0
46	QDV7XQWLI7    Male   False  None    False     412.0
47	WY25WHLA9D    Male   False  Left     True    1510.0
48	ZEA4RST93H    Male    True  None     True  128066.0
49	
[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/adams-2017 && python - <<'EOF'
p='tappy.py'; s=open(p).read()
s=s.replace("import hashlib\nimport io\n","import hashlib\nimport io\nimport warnings\n")
s=s.replace('''    out = np.full((len(models), len(Xte)), np.nan)
    for i, m in enumerate(models):
        try:
            out[i] = clone(m).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
        except Exception:  # noqa: BLE001 - counted by the caller as a failed fit
            pass
    return out''','''    out = np.full((len(models), len(Xte)), np.nan)
    with warnings.catch_warnings():
        # convergence and deprecation warnings (SVC probability=True) are not results
        warnings.simplefilter("ignore")
        for i, m in enumerate(models):
            try:
                out[i] = clone(m).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
            except Exception:  # noqa: BLE001 - counted by the caller as a failed fit
                pass
    return out''')
s=s.replace('''        if self.lda:
            self.ld = LinearDiscriminantAnalysis().fit(self.sc.transform(Xi), y)''','''        if self.lda:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")  # collinear features
                self.ld = LinearDiscriminantAnalysis().fit(self.sc.transform(Xi), y)''')
open(p,'w').write(s)
EOF
grep -n "catch_warnings" tappy.py
```

```
338:            with warnings.catch_warnings():
351:    with warnings.catch_warnings():
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
s=s.replace('''os.environ.setdefault("MKL_NUM_THREADS", "1")''','''os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ["PYTHONWARNINGS"] = "ignore"  # also for the worker processes''')
s=s.replace('''(1st to 99th percentile), as Table 1's "typically 60 to 140 ms" leads one to expect. Latency is at
most 800 ms in all but 46 of 9.3 million rows, so the Tappy software evidently kept latencies of
800 ms or less, the "pause" bound of Table 1; dropping latencies above 800 ms (O4 a) therefore
changes almost nothing.''','''(1st to 99th percentile), as Table 1's "typically 60 to 140 ms" leads one to expect. No parsed
latency exceeds 800 ms (the largest is 799.9), so the Tappy software evidently kept only latencies
up to the "pause" bound of Table 1, and dropping latencies above 800 ms (O4 a) changes nothing.''')
s=s.replace('''key" (the files also hold SS). These differences are evident from the values. The dates fall from
July 2016 to March 2017, the paper's collection period, each in the month of its file.''','''key" (the files also hold SS). These differences are evident from the values. The dates fall from
7 June 2016 to 5 March 2017, each in the month of its file; the paper gives July 2016 to March 2017.''')
# seeds 0-9 variant after table7 cell
s=s.replace('''print("\\nReading O1 a, O2 a, O3 a, O4 a, O5 a, clean:", main7[["sens", "spec", "acc", "auc"]].round(3).to_dict())
""", ["claim:table7-fig6-group-a"])''','''print("\\nReading O1 a, O2 a, O3 a, O4 a, O5 a, clean:", main7[["sens", "spec", "acc", "auc"]].round(3).to_dict())
""", ["claim:table7-fig6-group-a"])

code(r"""
# Variant from the claims file's header: seeds 0 to 9, on the configurations with O4 a (O4 changes
# nothing here, as no latency exceeds 800 ms).
sub_cfgs = [c for c in CONFIGS if c[2]]
rows = []
for s0 in range(10):
    g = dict(Parallel(n_jobs=4)(delayed(run_one)(c, s0) for c in sub_cfgs))
    r = readouts(g)
    rows.append({"seed": s0, "max acc": r.acc.max(), "max AUC": r.auc.max(), "max sens": r.sens.max(),
                 "max spec": r.spec.max(), "combos within": int(within7(r).sum())})
print(pd.DataFrame(rows).round(3).to_string(index=False))
""", ["claim:table7-fig6-group-a"])''')
open(p,'w').write(s)
EOF
grep -c "seeds 0 to 9" build_nb.py; . env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && cd entries/adams-2017 && date -u && jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 reproduce_adams_2017.ipynb --output $TMPDIR/run2.ipynb 2>&1 | tail -2; date -u
```

```
1
cells 69
Thu Dec  3 01:37:45 UTC 2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 139135 bytes to /tmp/claude-1001/run2.ipynb
Thu Dec  3 01:54:56 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import json
nb=json.load(open('run2.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    tags=c["metadata"].get("tags")
    if not tags or not any(t.startswith('claim:') for t in tags) and i<20: continue
    out=''
    for o in c.get('outputs',[]):
        if 'text' in o: out+=''.join(o['text'])
        elif o.get('output_type')=='error': out+='ERROR '+o['ename']+o['evalue']
    if i in (26,27,30,39,45,48,68) or 'ERROR' in out or i>=37: print(f'=== cell {i} {tags}'); print(out[:4000])
EOF
```

```
=== cell 26 ['claim:table7-fig6-group-a']
 seed  max acc  max AUC  max sens  max spec  combos within
    0   81.667    0.912      80.0    91.667              0
    1   81.132    0.908      75.0    93.939              0
    2   83.667    0.912      85.0    96.970              0
    3   83.019    0.876      80.0    87.879              0
    4   81.333    0.918      95.0    90.909              0
    5   86.792    0.906      80.0    90.909              0
    6   83.333    0.875      80.0    93.939              0
    7   81.132    0.888      80.0    87.879              0
    8   88.679    0.896      75.0   100.000              0
    9   83.333    0.900      80.0    91.667              0

=== cell 27 ['claim:table7-fig6-group-a']
Best combination: {'O1': 'c', 'O2': 'a', 'O3': 'a', 'O4': 'a', 'O5': 'b', 'clean': True, 'sens': 70.0, 'spec': 90.9090909090909, 'acc': 83.01886792452831, 'auc': 0.8984848484848484}

=== cell 30 ['claim:fig7-group-a-probabilities']
Readings: 384 ; p < 0.01: 286 ; p < 0.01 and F within 86.71 +/- 8.67: 4
F range: 0.04 to 301.04

[... 194 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import json
nb=json.load(open('run2.ipynb'))
for i in (1,24,55,68):
    c=nb['cells'][i]; print(i, ''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))[:800])
EOF
```

```
1 tappy tappy/1.0.0: 227 user files; 622 keystroke files, 9316858 lines, 9316024 parsed, 834 dropped; 29 s; peak memory 2.5 GB

24 
55 Group B feature tables: 16 ; missing values in the first: 5
128 configurations x 5 seeds in 64 s

68 Notebook run time: 17.1 min; peak memory 5.1 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python - <<'EOF'
import json
nb=json.load(open('run2.ipynb'))
for i in (23,24,25):
    c=nb['cells'][i]; print(i, c['cell_type'], ''.join(c['source'])[-300:], c.get('outputs'))
EOF
```

```
23 code d.values()))


t = time.time()
S7 = seed_of("table7-fig6-group-a")
GRIDS = {off: run_grid(S7 + off) for off in OFFSETS}
print(f"{len(CONFIGS)} configurations x {len(OFFSETS)} seeds in {time.time() - t:.0f} s; "
      f"models that failed in every fold: {sum(failed_fits(g) for g in GRIDS.values())}") [{'name': 'stdout', 'output_type': 'stream', 'text': ['48 configurations x 5 seeds in 160 s; models that failed in every fold: 0\n']}]
24 markdown  participants
> correctly, with sensitivity, specificity and accuracy of 100% and an AUC of 1.00.

Reproduced when, under one combination of O1 (a to e), O2, O3, O4 and O5 (and here `clean`), all
four values are within tolerance: sensitivity, specificity and accuracy at least 90%, AUC at least
0.90. None
25 code  seeds:")
print(pd.DataFrame(seed_rows).round(3).to_string(index=False))
main7 = R7[(R7.O1 == "a") & (R7.O2 == "a") & (R7.O3 == "a") & (R7.O4 == "a") & (R7.O5 == "a") & R7.clean].iloc[0]
print("\nReading O1 a, O2 a, O3 a, O4 a, O5 a, clean:", main7[["sens", "spec", "acc", "auc"]].round(3).to_dict()) [{'name': 'stdout', 'output_type': 'stream', 'text': ['Combinations: 192 ; with all four within tolerance: 0\n', '\n', 'Best 15 by accuracy, claim seed:\n', ' O1 O2 O3 O4 O5  clean  sens   spec    acc   auc\n', '  c  a  a  a  b   True  70.0 90.909 83.019 0.898\n', '  c  a  a  b  b   True  70.0 90.909 83.019 0.898\n', 'e-b  b  a  a  b  False  75.0 86.667 81.333 0.888\n', 'e-b  b  a  b  b  False  75.0 86.667 81.333 0.888\n', 'e-b  b  b  a  b  False  75.0 86.667 81.333 0.888\n', 'e-b  b  b  b  b  False  75.0 86.667 81.333 0.888\n', '  c  a  b  a  b  False  65.0 90.909 81.132 0.900\n', '  c  a  b  b  b  False  65.0 90.909 81.132 0.900\n', '  c  a  b  a  b   True  70.0 87.879 81.132 0.898\n', '  c  a  b  b  b   True  70.0 87.879 81.132 0.898\n', '  c  a  a  a  b  False  65.0 90.909 81.132 0.895\n', '  c  a  a  b  b  False  65.0 90.909 81.132 0.895\n', '  b  b  a  a  b  False  75.0 84.848 81.132 0.848\n', '  b  b  a  b  b
[... 1 more lines not kept]
```

**Agent**

Second run is clean (17 min). I'm writing the conclusions into the notebook from these numbers.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
def rep(old,new,count=1):
    global s
    assert s.count(old)>=count, old[:60]
    s=s.replace(old,new,count)

rep('''**Result: reproduced.** The 217 users with keystrokes hold 162 with PD and 55 without, of the PD
70 Medium and 24 Severe, as Table 3 gives, and 64 Mild (68 with the four empty Impact fields
counted as Mild), within the tolerance either way. Gender (116 and 101) also matches. The 227 user
files give 169 and 58. Table 3's sidedness counts for all participants (49, 60, 53) differ from the
files' (49, 60 left/right for PD users depending on reading; printed above).''','''**Result: reproduced.** The 217 users with keystrokes hold 162 with PD and 55 without, of the PD
70 Medium and 24 Severe, as Table 3 gives, and 64 Mild (68 with the four empty Impact fields
counted as Mild), within the tolerance either way. Gender (116 and 101), PD tremors (97) and
sidedness (49, 60, 53) match Table 3 too. The 227 user files give 169 PD and 58 without.''')

rep('''**Result: reproduced, resting on an assumption.** With the empty Impact field of one PD participant
(3MZWDTW7CC) counted as Mild, every count matches Table 3 exactly under all three keystroke-count
readings: 53 participants, 20 PD, 33 controls, 26 male and 27 female, 10 PD with tremors,
sidedness 7, 8 and 5.''','''**Result: reproduced, resting on an assumption.** With the empty Impact field of one PD participant
(3MZWDTW7CC) counted as Mild, every count matches Table 3 exactly when keystrokes are counted as all
parsed rows (O6 a) or as the rows left after `clean` (O6 b): 53 participants, 20 PD, 33 controls,
26 male and 27 female, 10 PD with tremors, sidedness 7, 8 and 5. Counting letter keys only gives
51 (31 controls, 24 male), also within tolerance.''')

rep('''**Result: not reproduced.** No combination of the readings reaches the paper's 100%; the numbers
above give the best and the range, and the count of combinations within tolerance under each seed.
The readings whose pre-processing (LDA fitted with the labels of all 53) is done before the folds
(O1 b, e-b) or that score the training participants (O1 c) give the highest values, but still below
the tolerance on at least one of the four values.''','''**Result: not reproduced.** None of the 192 combinations is within tolerance under any of the five
seeds, nor under seeds 0 to 9. The best under the claim seed is O1 c (fitted on 65%, scored on all
53, training participants included) with O5 b and `clean`: sensitivity 70%, specificity 90.9%,
accuracy 83.0%, AUC 0.90. Sensitivity is at most 75% in any combination under the claim seed.
Readings that keep training and test apart give much less: O1 a at most 58.5% accuracy (AUC
0.53), O1 d at most 52.6%. Fitting LDA on all 53 with their labels before the folds (O1 b) lifts
accuracy to at most 81.1%. Under O1 to O5 a with `clean`: sensitivity 25%, specificity 66.7%,
accuracy 50.9%, AUC 0.44.''')

rep('''**Result: see the summary.** The outcome follows the counts printed above.''','''**Result: reproduced, sensitive to the seed.** Under the claim seed 4 of 384 readings give p < 0.01
with F within 86.71 +/- 8.67, all grouped by predicted class, O1 a or e-a, O2 a, rows as recorded
(F = 91.67, denominator df 33.4). Over the five seeds the matching readings number 4, 2, 4, 0 and
20. Grouping by predicted class gives p < 0.01 in 286 of 384 readings, as the classes are cut
from P_PD itself. Grouped by true status, F is at most 38.8 (O1 c), and under O1 a at most 0.73
(p = 0.40): in cross-validation the probabilities of PD and non-PD participants do not differ.''')

concl = [
'''**Result: not reproduced.** No reading reproduces table7-fig6-group-a, so the criterion asks for a
higher Latency accuracy under every reading. It is higher in 30 of 96 readings under the claim seed
(12 to 30 over the five seeds), equal in 8 and lower in 58; the median accuracy is 64.6% for Hold
and 59.3% for Latency. Latency is higher in half or more of the readings only where pre-processing
sees all participants (O1 b 50%, e-b 62%) or the training participants are scored (O1 c 75%).''',
'''**Result: not reproduced.** The ensemble's accuracy is at least that of every single model and
above their mean in 4 of 192 readings under the claim seed (4 to 32 over the five seeds). Averaged
over readings the ensemble reaches 62.3%, the mean single model 62.5%, and logistic regression or
QDA alone 66.3%. The single models differ, from 56.3% (decision tree) to 66.3%.''',
'''**Result: not reproduced.** Accuracy with LDA is higher than without in 68 of 192 readings, equal in
6 and lower in 118 (higher in 64 to 74 over the five seeds); mean accuracy is 62.3% with LDA and
63.3% without, mean AUC 0.648 and 0.585. LDA raises accuracy where it is fitted on all 53 before
the folds (O1 b: 74.9% against 61.3%) and lowers it when fitted inside the folds (O1 a: 52.5%
against 61.7%). The fits that failed without LDA are counted above, by model; the ensemble then
averages the models that fitted.''',
'''**Result: not reproduced.** No reading reproduces table7-fig6-group-a, so the criterion is applied
under every reading. Wt = 1.2 gives the highest accuracy (ties allowed) in 16 of 192 readings over
0.5 to 2.0 and in 34 over 1.0 to 2.0 (16 to 50 and 34 to 76 over the five seeds). Averaged over
readings accuracy is highest at 0.8 (65.2%, against 62.3% at 1.2), and AUC falls from 0.658 at 0.5
to 0.639 at 2.0 (0.648 at 1.2).''',
'''**Result: not reproduced.** Under O1 a (O3 a, O4 a, O5 a, `clean`) the full ensemble reaches 43.4%
accuracy (AUC 0.33), below the 62.3% of calling everyone non-PD, and all 27 features alone reach
it under both readings. The best single feature is the kurtosis of right-hand hold times, 73.6%
through the eight models (AUC 0.71); through logistic regression no feature passes 62.3%. Over the
five seeds the ensemble gives 43.4% to 54.7%, and 14 to 27 features reach it through the eight
models. No feature alone gives reliable detection, but neither does the ensemble.''',
'''**Result: not reproduced.** From the first 2000 keystroke rows the ensemble gives sensitivity 35%,
specificity 78.8% and accuracy 62.3% (AUC 0.68); from the first 500, 40%, 75.8% and 62.3% (AUC
0.60). Over the five seeds accuracy is 58.5% to 64.2% (N = 2000) and 54.7% to 62.3% (N = 500); none
reaches 90%. With all keystrokes the same settings give 50.9% (claim seed of table7-fig6-group-a).''',
'''**Result: not reproduced.** None of the 256 combinations is within tolerance under any seed;
accuracy ranges from 37.7% to 75.9% and AUC from 0.357 to 0.688 (at most 77.8% and 0.693 over the
five seeds). The highest accuracies come from calling nearly every subject non-PD (1 to 3 of 14 PD
detected). Under O2 to O9 a with `clean` and no levodopa filter, 7 of 21 PD and 27 of 40 controls
are classified correctly (sensitivity 33.3%, specificity 67.5%, accuracy 55.7%, AUC 0.54). The
Group B subset itself differs from the paper's (group-b-subset).''',
'''**Result: reproduced.** Grouped by predicted class (reading b), 14 of 256 readings give p < 0.01
with F within 57.80 +/- 5.78 under the claim seed, and 14 to 17 under each of the five seeds.
Grouped by true status (reading a, as the Fig 9 legend labels the groups), no reading reaches
p < 0.01: F is at most 5.76 (smallest p 0.022), and 0.28 (p = 0.60) under the default readings.
The match rests on grouping by the predicted class, which is cut from the same probabilities.''',
'''**Result: not reproduced.** Under the default readings Group A gives sensitivity 25% and
specificity 66.7%, Group B 33.3% and 67.5%, below the non-specialists' 74% and 79%. Over all
readings 10 of 192 pass in Group A and none of 256 in Group B, so the comparison fails in Group B
under every reading.''',
'''**Result: not reproduced.** The two groups hold 114 subjects with 41 PD here (53 and 61; the paper
103 and 32). Under the default readings the mean of the two groups gives sensitivity 29.2%,
specificity 67.1% and AUC 0.49, and pooling gives 29.3%, 67.1% and 0.49. The best value of each
measure over all readings, averaged over the two groups, also stays below the tolerances (printed
above).''',
]
for c in concl:
    rep('**Result: see the summary.**', c)
assert '**Result: see the summary.**' not in s

rep('''print(LD.groupby("O1")[["acc", "acc no LDA", "auc", "auc no LDA"]].mean().round(2).to_string())''','''print(LD.groupby("O1")[["acc", "acc no LDA", "auc", "auc no LDA"]].mean().round(2).to_string())
fail_all = np.zeros(8, int); fail_any = np.zeros(8, int)
for g in GRIDS_NOLDA.values():
    for ev in g.values():
        for G in (ev["H"], ev["L"]):
            fail_all += np.isnan(G).all(axis=1); fail_any += np.isnan(G).any(axis=1)
print("Without LDA, over 5 seeds x 48 configurations x 2 groups, model fits failing in every fold:",
      dict(zip(tappy.MODEL_NAMES, fail_all.tolist())), "; in at least one fold:", dict(zip(tappy.MODEL_NAMES, fail_any.tolist())))''')

rep('''print("Expected: sens 96 +/- 9.6, spec 97 +/- 9.7, AUC 0.98 +/- 0.098")''','''print("Expected: sens 96 +/- 9.6, spec 97 +/- 9.7, AUC 0.98 +/- 0.098")
print("Bound, mean of the best values over all readings of each group:",
      {m: round((R7[m].max() + R8[m].max()) / 2, 3) for m in ("sens", "spec", "auc")})''')

summary = r'''
## Summary

| Claim | Outcome |
|---|---|
| table3-all-participants | reproduced |
| table3-analysis-subset | reproduced (assumed: an empty Impact counted as Mild) |
| table7-fig6-group-a | not reproduced |
| fig7-group-a-probabilities | reproduced (seed sensitive; grouping by predicted class) |
| latency-better-than-hold | not reproduced |
| ensemble-better-than-single-models | not reproduced |
| lda-improves-accuracy | not reproduced |
| weight-1-2-optimal | not reproduced |
| individual-features-unreliable | not reproduced |
| group-b-subset | not reproduced |
| table8-fig8-group-b | not reproduced |
| fig9-group-b-probabilities | reproduced (grouping by predicted class) |
| table9-better-than-clinicians | not reproduced |
| under-400-words-sufficient | not reproduced |
| abstract-two-groups-combined | not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The paper's evaluation scheme, the form of Eq 2,
the scikit-learn version, the treatment of pauses and of the asymmetry features, and data cleaning
are not given; every combination was run (O1 to O5 and `clean`, 192 per seed). The 2017 defaults
of scikit-learn were set by hand on the current release. The participant with an empty Impact
field was counted as Mild, which gives Table 3's 53 exactly. The Group B subset could not be
formed as the paper describes: nqmitcsxpd holds no medication records, and it holds more PD
subjects with UPDRS-III below 20 (21, or 14 in the de-novo set alone) than the paper's 12. The
claims that rest on a reading reproducing table7-fig6-group-a were judged under every reading, as
their criteria say when none does.

**What was found about the dataset.** 217 users have both a user file and keystrokes, the paper's
Group A; 10 user files have no keystrokes and 49 keystroke users no user file. Four PD users have
an empty Impact field. 1.9% of keystroke rows repeat an earlier row in every field (80% in one
user's files). The timing columns disagree with each other: latency differs from the timestamp
step by 30 ms or more in half the rows, and flight time exceeds latency in 16%. Hold times include
14,145 values of 0 or less, some near minus one day. The project page calls the files comma
separated (they are tab separated) and does not list the S hand or the SS direction.
'''
rep('''md(r"""
## Summary

Written after the full run; see the attempt record for the outcomes.
""")''', 'md(r"""' + summary + '""")')
open(p,'w').write(s)
print('ok')
EOF
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old="all grouped by predicted class, O1 a or e-a, O2 a, rows as recorded"
assert old in s
s=s.replace(old,"all grouped by predicted class, O1 a or e-a, O2 a, O3 b, rows as recorded")
open(p,'w').write(s)
EOF
cd entries/adams-2017
cat > requirements.in <<'EOF'
joblib
matplotlib
numpy
pandas
requests
scikit-learn
scipy
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: adams-2017
type: reproduction
title: Detecting early Parkinson's disease from typing (Adams 2017)
description: Tests the findings of Adams (2017) on PhysioNet tappy 1.0.0, the Tappy keystroke logs
  of 217 participants with and without Parkinson's disease. It rebuilds the cohort and the analysis
  subset of Table 3, computes the 27 keystroke features of Table 4, and runs the eight-model
  ensemble under every reading of the evaluation details the paper leaves open, on the Tappy subset
  and on the independent neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0).
license: Apache-2.0
notebooks:
- path: reproduce_adams_2017.ipynb
  title: Reproducing Adams (2017) from PhysioNet tappy
  runtime_minutes: 17
helpers:
- tappy.py
related:
- id: physionet:tappy/1.0.0
  relation: uses_data
- id: physionet:nqmitcsxpd/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0188226
  relation: reproduces
EOF
grep -n "relation" ../fouke-2025/entry.yaml; ls ../ | head -400 | xargs -I{} grep -l "physionet:" ../{}/entry.yaml 2>/dev/null | head -3
```

```
19:  relation: uses_data
21:  relation: reproduces
../adams-2017/entry.yaml
../bhogal-2017/entry.yaml
../giancardo-2016/entry.yaml
```

**Agent calls Bash**

```bash
cd $TMPDIR && . env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && deactivate && cd  && python tools/entry.py lock entries/adams-2017 2>&1 | tail -5 && python tools/entry.py check entries/adams-2017 2>&1 | tail -20; date -u
```

```
File "/tmp/claude-1001/build_nb.py", line 584
    md("**Result: not reproduced.** No reading reproduces table7-fig6-group-a, so the criterion asks for a
       ^
SyntaxError: unterminated string literal (detected at line 584)
Thu Dec  3 01:56:43 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import re
p='build_nb.py'; s=open(p).read()
s2,n=re.subn(r'md\("(\*\*Result:.*?)"\)\n', lambda m: 'md(r"""'+m.group(1)+'""")\n', s, flags=re.S)
print(n); open(p,'w').write(s2)
EOF
. env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && deactivate && cd  && python tools/entry.py lock entries/adams-2017 2>&1 | tail -5 && python tools/entry.py check entries/adams-2017 2>&1 | tail -20
```

```
10
cells 69
wrote adams-2017/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Write**

```json
{
 "file_path": "entries/adams-2017/README.md",
 "content": "# Adams (2017) from PhysioNet tappy\n\nTests the findings of [Adams (2017)](https://doi.org/10.1371/journal.pone.0188226) on\n[PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/), the Tappy keystroke logs of\nthe paper's Group A, with the paper's independent test set, the neuroQWERTY MIT-CSXPD dataset\n([PhysioNet nqmitcsxpd 1.0.0](https://physionet.org/content/nqmitcsxpd/1.0.0/)), as an outside\ninput.\n\n| Claim | Outcome |\n|---|---|\n| Complete cohort of Table 3 (217 participants, 162 PD) | Reproduced |\n| Analysis subset of Table 3 (53 participants, 20 PD) | Reproduced, resting on an assumption |\n| 100% sensitivity, specificity and accuracy on Group A (Table 7, Fig 6) | Not reproduced |\n| Welch ANOVA of Group A probabilities (Fig 7) | Reproduced, seed sensitive |\n| Latency features more accurate than Hold features | Not reproduced |\n| Ensemble better than single models | Not reproduced |\n| LDA improves accuracy | Not reproduced |\n| Weight 1.2 optimal | Not reproduced |\n| Individual features unreliable | Not reproduced |\n| Group B subset (50 subjects, 12 PD) | Not reproduced |\n| Group B classification (Table 8, Fig 8) | Not reproduced |\n| Welch ANOVA of Group B probabilities (Fig 9) | Reproduced |\n| Better than clinicians (Table 9) | Not reproduced |\n| Less than 400 words suffice | Not reproduced |\n| Two groups combined (abstract) | Not reproduced |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper leaves its evaluation scheme, the form of its Eq 2, the scikit-learn version and some\nfeature details open, so the notebook runs every reading the claims file names, and data cleaning\nboth ways (192 combinations per seed on Group A, 256 on Group B). The best Group A combination\nreaches 83% accuracy and an AUC of 0.90, and only in readings that let the test participants\ninto the fitting; cross-validation with the pre-processing inside the folds gives about chance.\nThe two Welch ANOVAs match only when participants are grouped by their predicted class, which is\ncut from the same probabilities. The attempt record, with the reasons and the differences from the\npaper's method, is [`attempts/adams-2017-01.yaml`](../../attempts/adams-2017-01.yaml).\n\nChecks made on the data (in the notebook's data check): the files against their SHA-256; the\ncolumn list, units and ranges against the project page; dates against the file names; user keys\nagainst file names; the users with and without metadata; the Impact field against Table 3;\nrepeated rows; latency against the timestamps and flight time; recordings shared between users\n(none).\n\n- `reproduce_adams_2017.ipynb`: the analysis. It takes about 17 minutes on 4 CPUs, most of it the\n  model fits.\n- `tappy.py`: loading both datasets, the analysis subset, the 27 features of Table 4, the Group B\n  key mapping, and the ensemble with the readings of the open details. Other notebooks on this\n  dataset can import it.\n"
}
```

```
File created successfully at: entries/adams-2017/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/adams-2017 2>&1 | tail -15; date -u
```

```
Thu Dec  3 01:57:10 UTC 2026
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (1030 s)
Thu Dec  3 02:14:30 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/adams-2017/ && grep -iE "scikit-learn|numpy==|pandas==|scipy==" entries/adams-2017/requirements.lock.txt | cut -c1-40; python - <<'EOF'
import json
a=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
b=json.load(open('/tmp/claude-1001/run2.ipynb'))
def outs(nb):
    r=[]
    for c in nb['cells']:
        if c['cell_type']=='code':
            r.append(''.join(''.join(o.get('text','')) for o in c.get('outputs',[])))
    return r
A,B=outs(a),outs(b)
print(len(A),len(B))
import difflib
for i,(x,y) in enumerate(zip(A,B)):
    if x!=y:
        d=[l for l in difflib.unified_diff(y.splitlines(),x.splitlines(),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
        print('cell',i, d[:12])
EOF
```

```
reproduce_adams_2017.ipynb
result.json
    #   scikit-learn
    # via scikit-learn
numpy==2.5.5 \
    #   scikit-learn
pandas==3.1.2 \
scikit-learn==1.9.1 \
scipy==1.18.1 \
    #   scikit-learn
    # via scikit-learn
29 29
cell 10 ['-48 configurations x 5 seeds in 160 s; models that failed in every fold: 0', '+48 configurations x 5 seeds in 161 s; models that failed in every fold: 0']
cell 17 ['-without LDA: 175 s; models that failed in every fold: 436', '+without LDA: 176 s; models that failed in every fold: 436', "+Without LDA, over 5 seeds x 48 configurations x 2 groups, model fits failing in every fold: {'SVC': 0, 'MLP': 0, 'LR': 0, 'RF': 0, 'NuSVC': 0, 'DT': 0, 'KNN': 0, 'QDA': 436} ; in at least one fold: {'SVC': 0, 'MLP': 0, 'LR': 0, 'RF': 0, 'NuSVC': 0, 'DT': 0, 'KNN': 0, 'QDA': 476}"]
cell 27 ["+Bound, mean of the best values over all readings of each group: {'sens': np.float64(76.786), 'spec': np.float64(95.455), 'auc': np.float64(0.794)}"]
cell 28 ['-Notebook run time: 17.1 min; peak memory 5.1 GB', '+Notebook run time: 17.0 min; peak memory 5.0 GB']
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''against 61.7%). The fits that failed without LDA are counted above, by model; the ensemble then
averages the models that fitted.'''
assert old in s
s=s.replace(old,'''against 61.7%). Without LDA, QDA failed in every fold in 436 of 480 group fits (the signed
difference features are exact linear combinations of the means, so its covariance is singular); the
ensemble then averages the seven other models.''')
old='''specificity 67.1% and AUC 0.49, and pooling gives 29.3%, 67.1% and 0.49. The best value of each
measure over all readings, averaged over the two groups, also stays below the tolerances (printed
above).'''
assert old in s
s=s.replace(old,'''specificity 67.1% and AUC 0.49, and pooling gives 29.3%, 67.1% and 0.49. Even averaging the best
value of each measure over all readings of each group, sensitivity (76.8%) and AUC (0.79) stay
below the tolerances; only specificity (95.5%) would be within.''')
open(p,'w').write(s)
EOF
. env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && deactivate
```

```
cells 69
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''(the signed
difference features are exact linear combinations of the means, so its covariance is singular)'''
assert old in s
s=s.replace(old,'''(with 9 or 18
features and about 18 PD participants in a training set, its per-class covariance is singular)''')
open(p,'w').write(s)
EOF
. env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && deactivate; ls attempts | grep adams; grep -n "findings_review\|verifications" -m3 attempts/fouke-2025-01.yaml; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(list(s['properties'].keys()));print(json.dumps(s['properties']['outcomes']['items'],indent=0)[:3000])"
```

```
cells 69
314:verifications:
626:findings_review:
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
{
"type": "object",
"additionalProperties": false,
"required": [
"claim",
"outcome"
],
"properties": {
"claim": {
"description": "Claim id from the target's claims file.",
"type": "string"
},
"outcome": {
"enum": [
"reproduced",
"partially_reproduced",
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));
for k in ['datasets','findings','inputs','provenance']: print(k, json.dumps(s['properties'][k],indent=0)[:1800]); print()
"
```

```
datasets {
"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").",
"type": "array",
"minItems": 1,
"items": {
"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.",
"type": "object",
"additionalProperties": false,
"required": [
"archive",
"id",
"version",
"relation"
],
"properties": {
"archive": {
"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.",
"type": "string",
"pattern": "^[a-z][a-z0-9-]*$"
},
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='build_nb.py'; s=open(p).read()
old='''i = R8.index[(R8.O2 == "a")'''
assert old in s
s=s.replace(old,'''Wm = pd.concat([RB[0].loc[np.repeat(RB[0].index, 2), ["O2", "O3", "O4", "O5", "clean", "O7", "O9", "levodopa"]].reset_index(drop=True), W9], axis=1)
print("Matching readings:")
print(Wm[Wm.match].round(4).to_string(index=False))
i = R8.index[(R8.O2 == "a")''',1)
open(p,'w').write(s)
EOF
. env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && deactivate
```

```
cells 69
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u && python tools/entry.py all entries/adams-2017 2>&1 | tail -4; date -u; python - <<'EOF'
import json
a=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
for c in a['cells']:
    t=c['metadata'].get('tags',[])
    if c['cell_type']=='code' and ('claim:fig9-group-b-probabilities' in t or 'claim:lda-improves-accuracy' in t or 'claim:abstract-two-groups-combined' in t):
        print(''.join(''.join(o.get('text','')) for o in c.get('outputs',[])))
    if c['cell_type']=='code' and any('ERROR' in o.get('output_type','').upper() for o in c.get('outputs',[])): print('ERR')
EOF
```

```
Thu Dec  3 02:15:33 UTC 2026
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (1033 s)
Thu Dec  3 02:32:58 UTC 2026
without LDA: 175 s; models that failed in every fold: 436
Readings: 192 ; accuracy with LDA higher: 68 ; equal: 6 ; lower: 118
Mean accuracy with LDA 62.3 without 63.3 ; mean AUC with 0.648 without 0.585
       acc  acc no LDA   auc  auc no LDA
O1                                      
a    52.48       61.67  0.49        0.58
b    74.88       61.32  0.81        0.58
c    77.48       82.67  0.85        0.85
d    40.79       51.97  0.42        0.39
e-a  52.98       61.38  0.49        0.56
e-b  75.08       61.08  0.83        0.55
Without LDA, over 5 seeds x 48 configurations x 2 groups, model fits failing in every fold: {'SVC': 0, 'MLP': 0, 'LR': 0, 'RF': 0, 'NuSVC': 0, 'DT': 0, 'KNN': 0, 'QDA': 436} ; in at least one fold: {'SVC': 0, 'MLP': 0, 'LR': 0, 'RF': 0, 'NuSVC': 0, 'DT': 0, 'KNN': 0, 'QDA': 476}
seed 3726906736: LDA higher in 68 of 192, lower in 118
seed 3726907736: LDA higher in 72 of 192, lower in 106
seed 3726908736: LDA higher in 64 of 192, lower in 128
[... 36 more lines not kept]
```

**Agent**

Entry run passes (17 min, outputs unchanged). Writing the attempt record now.

**Agent calls Write**

```json
{
 "file_path": "attempts/adams-2017-01.yaml",
 "content": "schema_version: 3\nid: adams-2017-01\ndatasets:\n- archive: physionet\n  id: tappy\n  version: 1.0.0\n  doi: 10.13026/c2k08d\n  relation: primary\npaper: doi:10.1371/journal.pone.0188226\ndate: 2026-12-03\nentry: adams-2017\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/47007491818\ninputs:\n- what: Group B, the neuroQWERTY MIT-CSXPD dataset that the paper uses as its independent test set\n    (its ref 44), version 1.0.0 (the only published one), read from PhysioNet nqmitcsxpd. Its two\n    ground-truth tables (pID, gt, updrs108, afTap, sTap, nqScore, typingSpeed, file names) and its\n    116 typing files, each checked against the version's SHA256SUMS.txt. Its loader nqDataLoader.py\n    is the source of the hold-time range [0, 5) s used by the `clean` reading.\n  source: doi:10.13026/C2859Q\noutcomes:\n- claim: table3-all-participants\n  outcome: reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:table3-all-participants\n  measured: [217, 162, 55, 64, 70, 24]\n  notes: The 217 users with both a user file and keystrokes hold 162 with PD and 55 without; of the\n    PD 64 have Impact Mild, 70 Medium, 24 Severe, and 4 an empty Impact. Counting the empty fields as\n    Mild gives Table 3's 68. Gender (116 male, 101 female), PD tremors (97) and sidedness (49, 60,\n    53) also match Table 3. The 227 user files give 169 PD and 58 without.\n  deviations:\n  - The complete cohort is read as the users with both a user file and keystrokes; 10 user files\n    have no keystrokes and 49 keystroke users no user file.\n- claim: table3-analysis-subset\n  outcome: reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:table3-analysis-subset\n  measured: [53, 20, 33, 26, 27, 10, 7, 8, 5]\n  assumed: true\n  notes: With the empty Impact field of one PD participant (3MZWDTW7CC, female, no tremors, no\n    sidedness, no levodopa, 49,011 keystrokes) counted as Mild, every count equals Table 3 under O6\n    (a), all parsed rows, and O6 (b) read as the rows left after cleaning; O6 (b) read as letter\n    keys only gives 51 (20 PD, 31 controls, 24 male, 27 female), also within tolerance. Counting only\n    an explicit Mild gives 52 (19 PD, 33 controls, 26 female, sidedness none 4), outside the\n    tolerance of 0.5 on the sidedness-none count, so the outcome rests on the assumption. Question\n    for the paper's author, how a PD participant with an empty Impact field was classed; Table 3's\n    68 Mild among all 217 (64 explicit plus 4 empty) indicates that empty fields were counted as\n    Mild.\n  deviations:\n  - Assumption. A PD participant whose Impact field is empty is counted as Mild. The paper's filter\n    keeps PD participants \"with 'Mild' severity\" (Materials and methods, Data analysis), and Table 3's\n    count of 68 Mild participants among the 217 is reached only by counting the four empty fields\n    as Mild.\n- claim: table7-fig6-group-a\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:table7-fig6-group-a\n  measured: [70.0, 90.9, 83.0, 0.898]\n  notes: None of the 192 combinations of O1 (a to e), O2, O3, O4, O5 and the cleaning reading has all\n    four values within tolerance under any of the five seeds (claim seed 3726906736 and plus 1000 to\n    4000), nor under seeds 0 to 9 named by the claims file. The measured values are the best\n    combination by accuracy under the claim seed, O1 c (fitted on 65%, scored on all 53, training\n    participants included), O2 a, O3 a, O5 b, cleaned rows, sensitivity 70%, specificity 90.9%,\n    accuracy 83.0%, AUC 0.90. Over all combinations sensitivity is at most 75%; the best accuracy over\n    the five seeds is 81.3% to 84.9% and over seeds 0 to 9 81.1% to 88.7%. With pre-processing inside\n    the folds (O1 a) accuracy is at most 58.5% (AUC 0.53); with LDA fitted on all 53 before the folds\n    (O1 b) at most 81.1%. Under O1 to O5 a with cleaned rows, sensitivity 25%, specificity 66.7%,\n    accuracy 50.9%, AUC 0.44. O4 changes nothing, as no latency in the files exceeds 800 ms.\n  deviations:\n  - The 2017 scikit-learn defaults (O3 b) are set by hand on scikit-learn 1.9.1 (liblinear logistic\n    regression, 10 trees, gamma 'auto'), as 0.18 or 0.19 cannot be installed on Python 3.13.\n  - The paper does not describe data cleaning. Every combination is run on the rows as recorded and\n    on cleaned rows (hold times in [0, 5000) ms, the range of the nqmitcsxpd loader, and exact repeated\n    rows dropped); the outcome is the same under both.\n  - The 65:35 split of O1 c and d is not stratified (scikit-learn's default for train_test_split);\n    the paper says only that the data were separated randomly.\n  - SVC and NuSVC use probability=True, as the claims file says the method requires.\n  seed_sensitive: false\n- claim: fig7-group-a-probabilities\n  outcome: reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:fig7-group-a-probabilities\n  measured: 91.67\n  seed_sensitive: true\n  notes: Under the claim seed of table7-fig6-group-a, 4 of 384 readings give p < 0.01 with F within\n    86.71 +/- 8.67, all grouped by predicted class, O1 a or e-a, O2 a, O3 b, rows as recorded (F =\n    91.67, denominator df 33.4, against the paper's 12.224). Over the five seeds the number of\n    matching readings is 4, 2, 4, 0 and 20, so the outcome depends on the seed. Grouping by predicted\n    class gives p < 0.01 in 286 of 384 readings, since the groups are cut from P_PD itself. Grouped by\n    true status F is at most 38.8 (O1 c), and under O1 a at most 0.73 (p = 0.40). The claim's\n    statement says the probabilities differ between predicted groups, which holds; that they\n    separate PD from non-PD participants does not hold in cross-validation.\n  deviations:\n  - Uses the outputs and seeds of the table7-fig6-group-a run, as the claim depends on it.\n- claim: latency-better-than-hold\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:latency-better-than-hold\n  notes: No reading reproduces table7-fig6-group-a, so the criterion asks for a higher Latency\n    accuracy under every reading. Under the claim seed it is higher in 30 of 96 readings, equal in 8\n    and lower in 58 (higher in 12 to 30 over the five seeds); median accuracy 64.6% for Hold and 59.3%\n    for Latency. It is higher in half or more of the readings only under O1 b (50%), e-b (62%) and c\n    (75%), where test participants enter the fitting.\n  deviations:\n  - Uses the outputs and seeds of the table7-fig6-group-a run.\n- claim: ensemble-better-than-single-models\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:ensemble-better-than-single-models\n  notes: The ensemble's accuracy is at least that of every single model and above their mean in 4 of\n    192 readings under the claim seed (4 to 32 over the five seeds), and above the mean of the single\n    models in 80. Averaged over readings the ensemble gives 62.3%, the mean single model 62.5%,\n    logistic regression and QDA alone 66.3%, the decision tree 56.3%. The single models do differ in\n    accuracy, which the statement also says; the paper's test for that difference is not named and\n    was not run.\n  deviations:\n  - The criterion names no rule for when no reading reproduces table7-fig6-group-a; the rule of the\n    sibling claims (under every reading) is applied, and the count of readings where it holds is\n    given.\n  - Uses the outputs and seeds of the table7-fig6-group-a run.\n- claim: lda-improves-accuracy\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:lda-improves-accuracy\n  notes: Accuracy with LDA is higher than without in 68 of 192 readings, equal in 6, lower in 118\n    (higher in 64 to 74 over the five seeds); mean accuracy 62.3% with LDA and 63.3% without, mean AUC\n    0.648 and 0.585. LDA raises accuracy only where it is fitted on all 53 before the folds (O1 b,\n    74.9% against 61.3%) and lowers it inside the folds (O1 a, 52.5% against 61.7%). Without LDA, QDA\n    failed in every fold in 436 of 480 group fits and in at least one fold in 476; the ensemble then\n    averages the other seven models.\n  deviations:\n  - Without LDA the mean probability is over the models that fitted; QDA fails on 9 or 18 features\n    with about 18 PD participants per training set.\n  - Uses the seeds and folds of the table7-fig6-group-a run, so that the comparison is paired.\n- claim: weight-1-2-optimal\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:weight-1-2-optimal\n  notes: Wt = 1.2 gives the highest accuracy, ties allowed, in 16 of 192 readings over 0.5 to 2.0 and\n    in 34 over 1.0 to 2.0 under the claim seed (16 to 50 and 34 to 76 over the five seeds). Averaged\n    over readings accuracy is highest at 0.8 (65.2%, against 62.3% at 1.2), and AUC falls from 0.658\n    at 0.5 to 0.639 at 2.0 (0.648 at 1.2).\n  deviations:\n  - No reading reproduces table7-fig6-group-a, and the criterion names only that reading; the rule\n    of the sibling claims (under every reading) is applied.\n  - Uses the outputs and seeds of the table7-fig6-group-a run.\n- claim: individual-features-unreliable\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:individual-features-unreliable\n  assumed: true\n  notes: Under O1 a with O3 a, O4 a, O5 a and cleaned rows, the full ensemble reaches 43.4% accuracy\n    (AUC 0.33) under the claim seed, below the 62.3% of calling everyone non-PD, and all 27 single\n    features reach it under both readings. The best single feature is the kurtosis of right-hand hold\n    times, 73.6% through the eight models (AUC 0.71); through logistic regression no feature exceeds\n    62.3%. Over the five seeds the ensemble gives 43.4% to 54.7%, the best single feature 73.6% to\n    75.5%, and 14 to 27 features reach the ensemble through the eight models (27 through logistic\n    regression). No single feature detects PD reliably, as the statement says, but the full ensemble\n    does not either.\n  deviations:\n  - Assumption. The criterion fixes O1 a when no reading reproduces table7-fig6-group-a but not O3 to\n    O5 or the cleaning; O3 a, O4 a, O5 a and cleaned rows are used, the defaults the claims file\n    names for under-400-words-sufficient, with cleaned rows because the raw hold times include\n    values near minus one day.\n- claim: group-b-subset\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:group-b-subset\n  measured: [61, 21, 40]\n  notes: nqmitcsxpd 1.0.0 holds 85 subjects (MIT-CS1PD 18 PD and 13 controls, two recordings each;\n    MIT-CS2PD 24 PD and 30 controls, one recording). It holds no medication records. With UPDRS-III\n    below 20 and at least 500 keystrokes, every reading of O6 and O7 gives 61 subjects, 21 PD and 40\n    controls (measured, no levodopa filter). Excluding the PD subjects of MIT-CS1PD, whose readme\n    calls MIT-CS2PD the de-novo set, gives 54, 14 PD and 40 controls. The de-novo set alone holds 14\n    PD subjects with UPDRS-III below 20, all with at least 667 kept keys, so no levodopa filter\n    that keeps untreated subjects reaches 12 +/- 1.2. The controls (40) are within 38 +/- 3.8.\n    Question for the paper's author, how levodopa status was known for Group B and which 12 PD\n    subjects were kept.\n  deviations:\n  - The levodopa filter cannot be read from the dataset, which has no medication records; it is run\n    as not applied and as the PD subjects of MIT-CS1PD excluded.\n- claim: table8-fig8-group-b\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:table8-fig8-group-b\n  measured: [21.4, 95.0, 75.9, 0.525]\n  notes: None of the 256 combinations (O2, O3, O4, O5, O7, O9, cleaning, two levodopa readings) is\n    within tolerance under any of the five seeds. Accuracy ranges from 37.7% to 75.9% and AUC from\n    0.357 to 0.688 (at most 77.8% and 0.693 over the five seeds). The measured values are the best\n    combination by accuracy (O2 b, O3 b, O5 b, rows as recorded, O7 b, O9 b, MIT-CS1PD PD excluded,\n    3 of 14 PD and 38 of 40 controls). Under O2 to O9 a with cleaned rows and no levodopa filter, 7 of\n    21 PD and 27 of 40 controls are correct, sensitivity 33.3%, specificity 67.5%, accuracy 55.7%,\n    AUC 0.54. The test set differs from the paper's (group-b-subset); since no reading reaches an AUC\n    above 0.69, a different choice of the 12 PD subjects is unlikely to bring it to 0.97.\n  deviations:\n  - The Group B subset is not the paper's (61 or 54 subjects, 21 or 14 PD, against 50 and 12).\n  - Group B keys are mapped by the touch-typing split of the letter keys (O8); other keys, including\n    the Spanish ntilde, are dropped.\n- claim: fig9-group-b-probabilities\n  outcome: reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:fig9-group-b-probabilities\n  measured: 56.48\n  seed_sensitive: false\n  notes: Grouped by predicted class (reading b), 14 of 256 readings give p < 0.01 with F within 57.80\n    +/- 5.78 under the claim seed of table8-fig8-group-b, and 14 to 17 under each of the five seeds;\n    all of them on rows as recorded. The measured F is the first listed (O2 b, O3 a, O4 a, O5 a, O7\n    a, O9 a, MIT-CS1PD PD excluded, denominator df 43.5, against the paper's 18.465). Grouped by true\n    status (reading a, as the Fig 9 legend labels the groups), no reading reaches p < 0.01; F is at\n    most 5.76 (smallest p 0.022), and 0.28 (p = 0.60) under the default readings. The match rests on\n    grouping by the predicted class, which is cut from the same probabilities; the PD and non-PD\n    subjects' probabilities do not differ.\n  deviations:\n  - Uses the outputs and seeds of the table8-fig8-group-b run, on a Group B subset that differs from\n    the paper's.\n- claim: table9-better-than-clinicians\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:table9-better-than-clinicians\n  notes: Under the default readings (O1 to O9 a, cleaned rows) Group A gives sensitivity 25% and\n    specificity 66.7%, Group B 33.3% and 67.5%, below the non-specialists' 74% and 79%. Over all\n    readings 10 of 192 pass in Group A and none of 256 in Group B, so the comparison fails in Group B\n    under every reading.\n  deviations:\n  - No reading reproduces table7-fig6-group-a or table8-fig8-group-b, whose readings the criterion\n    names; the default readings are used and every reading is counted.\n- claim: under-400-words-sufficient\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:under-400-words-sufficient\n  assumed: true\n  notes: From each participant's first 2000 keystroke rows the ensemble gives sensitivity 35%,\n    specificity 78.8%, accuracy 62.3% (AUC 0.68) under the claim seed; from the first 500, 40%, 75.8%\n    and 62.3% (AUC 0.60). Over the five seeds accuracy is 58.5% to 64.2% (N = 2000) and 54.7% to 62.3%\n    (N = 500). None reaches 90%. With all keystrokes the same settings give 50.9%.\n  deviations:\n  - Assumption. The first N keystroke rows are taken from the cleaned rows in file order (all keys,\n    space included); the criterion names O1 to O5 a, and the cleaning is chosen as for\n    individual-features-unreliable.\n- claim: abstract-two-groups-combined\n  outcome: not_reproduced\n  notebook: reproduce_adams_2017.ipynb\n  output: claim:abstract-two-groups-combined\n  measured: [29.2, 67.1, 0.489]\n  notes: The two groups hold 114 subjects with 41 PD here (53 and 61), against the paper's 103 and\n    32. Under the default readings the mean of the two groups (reading a, measured) gives sensitivity\n    29.2%, specificity 67.1%, AUC 0.49, and pooling (reading b) 29.3%, 67.1% and 0.49. Averaging the\n    best value of each measure over all readings of each group gives sensitivity 76.8% and AUC 0.79,\n    below tolerance, and specificity 95.5%, within it.\n  deviations:\n  - No reading reproduces table7-fig6-group-a or table8-fig8-group-b; the default readings are used,\n    with the best values over all readings as a bound.\nfindings:\n- kind: other\n  about: data\n  severity: major\n  statement: 1.9% of the keystroke rows (178,486 of 9,316,024, in 93 users) repeat an earlier row of\n    the same user in every field, the timestamp included to the millisecond. In user 0EA27ICBLF 80%\n    of rows are repeats, and among the 53 participants of the analysis subset one user (VCFUOTMSKT)\n    has 3,233 repeats in 6,864 rows. Nothing marks them; they look like keystrokes logged or uploaded\n    twice, and they inflate keystroke counts and weight the per-user statistics.\n  notebook: reproduce_adams_2017.ipynb\n  output: finding-repeated-rows\n- kind: other\n  about: data\n  severity: major\n  statement: The timing columns do not agree with each other as the project page defines them. Where\n    the previous row is the previous key named in Direction and less than 790 ms earlier, latency\n    differs from the timestamp step by 30 ms or more in half the rows (5th to 95th percentile -165 to\n    +86 ms). Flight time, defined as the time from the previous key's release to this key's press,\n    exceeds latency in 16% of rows. Direction names a previous hand other than the previous row's in\n    13% of rows, as keys outside the captured area are not recorded. No latency exceeds 800 ms\n    although the timestamps show longer pauses, so the software evidently drops or bounds them, which\n    is not documented. Hold times include 14,139 zeros, 6 negative values (5 near minus one day) and\n    643 values over 5 s. Which column is right could not be established.\n  notebook: reproduce_adams_2017.ipynb\n  output: finding-timing-columns\n- kind: data_missing\n  severity: minor\n  statement: 10 user files have no keystroke files, and 49 users with keystroke files (301,835\n    keystrokes, 12 of them with at least 2000) have no user file, so their disease status is unknown.\n    The 217 users with both are the paper's Group A.\n  notebook: reproduce_adams_2017.ipynb\n  output: finding-unlinked-users\n- kind: metadata_insufficient\n  severity: minor\n  statement: Four PD users have an empty Impact field, and three users without PD have Impact Mild.\n    Whether an empty field means Mild is not documented; Table 3's count of 68 Mild participants is\n    reached only by counting the empty fields as Mild, and one of them enters the paper's analysis\n    subset of 53. UPDRS is \"Don't know\" for 211 of the 217 users.\n  notebook: reproduce_adams_2017.ipynb\n  output: finding-blank-impact\n- kind: metadata_error\n  severity: minor\n  statement: The project page calls the keystroke files comma separated; they are tab separated. It\n    lists Hand as L or R and Direction as LL, LR, RL, RR and S for a space key; the files also hold\n    Hand S and Direction SS. 834 of 9,316,858 lines do not parse, most of them two rows written into\n    one line.\n- kind: other\n  about: data\n  severity: minor\n  statement: The keystroke dates run from 7 June 2016 to 5 March 2017; the paper gives the collection\n    period as July 2016 to March 2017.\n- kind: methods_unavailable\n  statement: Question for the paper's author. How was the Group A performance of Table 7 computed\n    (on the 35% test set, on all 53 after a 65:35 split, or out of fold in 10-fold cross-validation),\n    and were imputation, scaling and LDA fitted before the data were split? What is the exact form of\n    Eq 2, and which scikit-learn version was used? Under every reading run here the best Group A\n    accuracy is 83% (AUC 0.90), reached only when test participants enter the fitting, and\n    cross-validation with pre-processing inside the folds gives about chance.\n- kind: methods_unavailable\n  statement: Question for the paper's author. Were the keystroke rows cleaned before the features\n    were computed (hold times of zero, negative or several seconds; rows repeated in every field)?\n    The files hold such rows, and the hold-time skewness and kurtosis depend on them.\n- kind: methods_unavailable\n  statement: Question for the paper's author. Was a PD participant with an empty Impact field counted\n    as Mild? This attempt assumed so, which gives Table 3's 53 participants exactly; without it the\n    subset has 52.\n- kind: methods_unavailable\n  statement: Question for the paper's author. How was levodopa status known for the Group B\n    (nqmitcsxpd) subjects, whose public files hold no medication records, and which 50 subjects were\n    kept? With UPDRS-III below 20 and at least 500 keystrokes the dataset gives 21 PD and 40 controls,\n    and its de-novo set alone 14 PD, against the paper's 12 and 38.\n"
}
```

```
File created successfully at: attempts/adams-2017-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/adams-2017 2>&1 | tail -8; python -c "import yaml;yaml.safe_load(open('attempts/adams-2017-01.yaml'))" && echo yaml-ok; grep -nE "[^ ]: " attempts/adams-2017-01.yaml | grep -vE "^\s*[0-9]+:\s*-? ?[a-z_]+: " | head; grep -n "—\|rather\|\*\*" attempts/adams-2017-01.yaml entries/adams-2017/README.md entries/adams-2017/tappy.py | grep -v "Result:" | head
```

```
0 error(s)
yaml-ok
entries/adams-2017/tappy.py:436:        return {**metrics(y, p), "p": p}
entries/adams-2017/tappy.py:439:        return {**metrics(y[t], p[t]), "p": p}
entries/adams-2017/tappy.py:443:        return {**out, "p": p}
entries/adams-2017/tappy.py:452:    df2 = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
entries/adams-2017/tappy.py:453:    return float(t.statistic ** 2), float(df2), float(t.pvalue)
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "\*\*[A-Z]" build_nb.py | grep -v "Result:" ; grep -n "—\|rather" build_nb.py entries/adams-2017/*.py entries/adams-2017/README.md
```

```
21:**Paper.** Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple
27:**Dataset.** [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)
37:**Outside input.** Group B, the neuroQWERTY MIT-CSXPD dataset that the paper names as its
42:**Method.** Everything comes from the claims file and the paper, through `tappy.py`, whose
1082:**How the analysis differs from the paper's.** The paper's evaluation scheme, the form of Eq 2,
1092:**What was found about the dataset.** 217 users have both a user file and keystrokes, the paper's
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i -E 's/^\*\*(Paper|Dataset|Outside input|Method|How the analysis differs from the paper.s|What was found about the dataset)\.\*\*/\1./' build_nb.py && grep -n "\*\*[A-Z]" build_nb.py | grep -v "Result:"; . env/bin/activate && python build_nb.py entries/adams-2017/reproduce_adams_2017.ipynb && deactivate && cd  && date -u && python tools/entry.py all entries/adams-2017 2>&1 | tail -3 && python tools/entry.py handover entries/adams-2017 2>&1 | tail -5; date -u
```

```
cells 69
Thu Dec  3 02:34:35 UTC 2026
Installed kernelspec registry-adams-2017 in executed/adams-2017/.venv/share/jupyter/kernels/registry-adams-2017
0 error(s)
pass  reproduce_adams_2017.ipynb  (1030 s)
wrote executed/adams-2017/handover
Thu Dec  3 02:52:14 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/adams-2017/handover; python - <<'EOF'
import json
a=json.load(open('executed/adams-2017/reproduce_adams_2017.ipynb'))
print(sum(1 for c in a['cells'] if c['cell_type']=='code' and any(o.get('output_type')=='error' for o in c.get('outputs',[]))),'errors')
for c in a['cells']:
    if c['cell_type']=='code' and 'claim:table7-fig6-group-a' in c['metadata'].get('tags',[]):
        print(''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))[-700:]); break
EOF
git status --short | head -20
```

```
adams-2017.yaml
reproduce_adams_2017.ipynb
tappy.py
0 errors
       
a   False  58.491  0.527
    True   54.717  0.458
b   False  81.132  0.858
    True   77.358  0.827
c   False  81.132  0.900
    True   83.019  0.898
d   False  47.368  0.489
    True   52.632  0.557
e-a False  59.000  0.575
    True   55.333  0.450
e-b False  81.333  0.892
    True   77.667  0.858

Over the five seeds:
      seed  max acc  max AUC  combos within
[... 21 more lines not kept]
```

**Agent**

I've finished steps 1 to 6 for adams-2017. The entry checks and runs cleanly, and the handover package is built in `executed/adams-2017/handover/`. I ran the entry's checks and runs but did not verify the outcomes myself, and nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| table3-all-participants | reproduced |
| table3-analysis-subset | reproduced, rests on an assumption |
| table7-fig6-group-a | not reproduced (best: 83% accuracy, AUC 0.90, against 100%) |
| fig7-group-a-probabilities | reproduced, but depends on the seed |
| latency-better-than-hold | not reproduced |
| ensemble-better-than-single-models | not reproduced |
| lda-improves-accuracy | not reproduced |
| weight-1-2-optimal | not reproduced |
| individual-features-unreliable | not reproduced (rests on an assumption) |
| group-b-subset | not reproduced (21 or 14 PD, against 12) |
| table8-fig8-group-b | not reproduced (accuracy at most 76%, AUC at most 0.69) |
| fig9-group-b-probabilities | reproduced |
| table9-better-than-clinicians | not reproduced |
| under-400-words-sufficient | not reproduced (rests on an assumption) |
| abstract-two-groups-combined | not reproduced |

- **Group A classification:** every reading the claims file names was run, plus data cleaning both ways (192 combinations per seed). The best results only appear when test participants enter the fitting. Proper 10-fold cross-validation, with the pre-processing inside the folds, gives about chance.
- **The two Welch ANOVAs (fig7, fig9):** they match only when participants are grouped by their predicted class, which is cut from the same probabilities being compared. Grouped by true PD status, the cross-validated probabilities do not differ.

**(2) Dataset, assumptions, questions**
- The 217 users who have both a user file and keystrokes are exactly the paper's Group A. Separately, 10 user files have no keystrokes and 49 keystroke users have no user file.
- 1.9% of keystroke rows are exact repeats of an earlier row, timestamp included (rated major). For one user 80% of rows are repeats.
- The timing columns disagree with each other (rated major). Latency differs from the step between timestamps by 30 ms or more in half the rows, and flight time exceeds latency in 16% of rows. No latency is above 800 ms. Some hold times are 0, negative, or near minus one day.
- Minor issues: the project page says comma-separated (the files are tab-separated) and omits the S hand and SS direction; the dates start in June 2016, not July as the paper says.
- Group B (nqmitcsxpd, the paper's independent test set) has no medication records, so the levodopa filter can't be applied from the data.
- **Assumptions:**
  - A PD participant with an empty Impact field counts as Mild. Table 3's count of 68 Mild participants needs this, and it gives the 53-participant subset exactly.
  - Cleaned rows and the default readings are used where a criterion fixes only O1. This affects individual-features-unreliable and under-400-words-sufficient.
- **Four questions for the paper's author**, recorded as `methods_unavailable` findings:
  - how Table 7 was evaluated, plus the exact form of Eq 2 and the scikit-learn version;
  - whether the keystroke rows were cleaned;
  - how an empty Impact field was treated;
  - how levodopa status was known for Group B, and which subjects were kept.
- I asked a reader nothing; I don't think the claims file misreads the paper.

**(3) Protocol points**
1. **Seeds conflict.** The claims file says seed 0 with seeds 0 to 9 as a variant; the protocol requires crc32 seeds plus 1000 to 4000. I used the protocol's seeds and showed seeds 0 to 9 as a variant for table7-fig6-group-a.
2. **Dependent claims and seeds.** Claims that re-read another claim's run would, by the rule, each get their own seed. I reused table7-fig6-group-a's run and seeds so the comparisons stay paired, and recorded this as a deviation.
3. **No fallback in two criteria.** Several criteria say "under the reading that reproduces table7-fig6-group-a, or under every reading when none does". The ensemble and weight criteria lack the fallback; I applied the same rule to them.
4. **Data cleaning is not a named reading.** The paper says nothing about cleaning and the claims file names no reading for it, yet the raw hold times wreck the skewness and kurtosis features. I added it as an extra reading run both ways, which multiplied the combinations.
5. **No guidance on severity for partial duplication.** The table covers "one recording deposited as two" but not repeated rows within a file. I rated it major.
6. **Outside dataset lacks a variable the criterion reads.** For `data: elsewhere`, the protocol rules out `data_missing` but doesn't cover this case. I tested the claim under the readings the data allow.
7. **2017 defaults can't be installed.** scikit-learn 0.18/0.19 won't install on Python 3.13, so I set those defaults by hand on the current release.

**(4) Runtime and failures**
- The notebook takes 17 minutes on 4 CPUs, with peak memory of 5 GB. The session took about 1 h 55 min.
- Nothing failed. Without LDA, QDA fails to fit in 436 of 480 group fits; the ensemble then averages the other seven models, and this is reported in the lda-improves-accuracy notes.

## End of run

65 turns, 108 minutes, $6.04 at API prices, result: success.
