# braunwarth-2026 · author · run 50711870543

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (74.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff82737a-51c6-4bf4-82cc-99caa11af748/tool-results/bk1nt9gq7.txt

Preview (first 2KB):
Mon Dec 21 02:11:36 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff82737a-51c6-4bf4-82cc-99caa11af748/tool-results/bk1nt9gq7.txt"
}
```

```
1	Mon Dec 21 02:11:36 UTC 2026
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
[... 1045 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; cat claims/braunwarth-2026.yaml; ls targets | grep -i braun; cat papers/datasets/braunwarth-2026.yaml; cat docs/archives/osf.md
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff82737a-51c6-4bf4-82cc-99caa11af748/tool-results/brtsxjatg.txt

Preview (first 2KB):
10.3389-fnagi.2026.1756618.txt
# Claims for Braunwarth & Ferdinand (2026), "Age differences in socio-emotional feedback processing
# during learning: an ERP study", Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2026.1756618,
# tested on OSF:qm37x.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC13082964, open access JATS,
# flattened): main text with Methods, Results, Discussion, Table 1 and the figure legends. The
# paper has no supplement and cites none. A PsyArXiv preprint (10.31234/osf.io/yxsd5_v2) exists
# and was not read. No PDF was supplied; no figure values are needed beyond those the text states.
#
# Code. The paper links no analysis code; its Data availability statement names only the OSF
# project (doi:10.17605/OSF.IO/QM37X, the target). Analyses were run in Matlab R2023 with EEGLAB
# v2021.1 and ERPLAB v8.30 (preprocessing) and in R 4.3.2 (statistics) (Methods, EEG recording and
# analysis; Data analysis). Any scripts inside the dataset were not read here, as dataset files.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/fouke-2025/; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150
```

```
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 165 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ff82737a-51c6-4bf4-82cc-99caa11af748/tool-results/brtsxjatg.txt"
}
```

```
1	10.3389-fnagi.2026.1756618.txt
2	# Claims for Braunwarth & Ferdinand (2026), "Age differences in socio-emotional feedback processing
3	# during learning: an ERP study", Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2026.1756618,
4	# tested on OSF:qm37x.
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
6	# protocol pilot-20 (docs/protocol.md, Reader).
7	#
8	# Text read: the version of record as served by Europe PMC (PMC13082964, open access JATS,
9	# flattened): main text with Methods, Results, Discussion, Table 1 and the figure legends. The
10	# paper has no supplement and cites none. A PsyArXiv preprint (10.31234/osf.io/yxsd5_v2) exists
11	# and was not read. No PDF was supplied; no figure values are needed beyond those the text states.
12	#
13	# Code. The paper links no analysis code; its Data availability statement names only the OSF
14	# project (doi:10.17605/OSF.IO/QM37X, the target). Analyses were run in Matlab R2023 with EEGLAB
15	# v2021.1 and ERPLAB v8.30 (preprocessing) and in R 4.3.2 (statistics) (Methods, EEG recording and
16	# analysis; Data analysis). Any scripts inside the dataset were not read here, as dataset files.
17	#
18	# Data the paper used. 26 younger adults (13 male, 13 female; mean age 22.6, SD 2.7) and 23 older
19	# adults (9 male, 14 female; mean age 71.6, SD 3.6 in Table 1; the abstract gives 71.9, SD 3.60),
20	# after excluding 2 younger and 4 older participants. Per participant: MWT-B and DSST scores, and
[... 1010 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; python3 -c "
import json
d=json.load(open('targets/osf.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else len(d))
"
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
```

**Agent calls Bash**

```bash
python3 -c "
import json
d=json.load(open('targets/osf.json'))
print(list(d))
for t in d['targets']:
    if t.get('id','').lower()=='qm37x':
        files=t.pop('files',[])
        print(json.dumps(t,indent=1)[:5000])
        print(len(files))
        for f in files: print({k:v for k,v in f.items() if k not in ('md5',)})
"
```

```
['schema_version', 'archive', 'generated', 'source', 'note', 'counts', 'targets']
{
 "id": "qm37x",
 "name": "Learning through socio-emotional feedback and age differences: An ERP study",
 "url": "https://osf.io/qm37x/",
 "doi": "10.17605/osf.io/qm37x",
 "api_type": "nodes",
 "kind": "project",
 "category": "project",
 "published_version": "2026-11-06T15:26:42.128973",
 "published": "2025-09-26",
 "withdrawn": false,
 "license": {
  "name": "CC-By Attribution 4.0 International",
  "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
 },
 "contributors": [
  "Jana Isabelle Braunwarth",
  "Nicola Ferdinand"
 ],
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.osf.io/v2/nodes/qm37x/files/" | python3 -c "
import json,sys; d=json.load(sys.stdin)
for x in d['data']: print(x['attributes']['name'], x['relationships']['files']['links']['related']['href'])"; curl -s "https://api.osf.io/v2/nodes/qm37x/wikis/" | head -c 600; echo; curl -s "https://api.osf.io/v2/nodes/qm37x/" | python3 -c "
import json,sys; d=json.load(sys.stdin)['data']['attributes']; print(d['date_modified'], d['description'])"
```

Result: the fetched text is not kept.

**Agent**

Let me write a small script that walks the current file tree recursively.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > walk.py <<'EOF'
import json, requests, time
def get(u):
    for i in range(5):
        r=requests.get(u)
        if r.ok: return r.json()
        time.sleep(2)
    raise RuntimeError(u)
out=[]
def walk(u):
    while u:
        d=get(u+('&' if '?' in u else '?')+'page[size]=100') if 'page' not in u else get(u)
        for x in d['data']:
            a=x['attributes']
            if a['kind']=='folder': walk(x['relationships']['files']['links']['related']['href'])
            else: out.append((a['materialized_path'],a['size'],a['current_version'],a['extra']['hashes']['sha256'],a['date_modified']))
        u=d['links'].get('next')
walk('https://api.osf.io/v2/nodes/qm37x/files/osfstorage/')
for o in sorted(out): print(o)
print(len(out))
EOF
python3 walk.py; curl -s "https://api.osf.io/v2/nodes/qm37x/wikis/" | head -c 300; echo; curl -s "https://api.osf.io/v2/nodes/qm37x/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/import json, requests, time/import json, time, urllib.request\nclass R:\n  pass\n/' walk.py; python3 - <<'EOF'
src=open('walk.py').read()
src=src.replace("""        r=requests.get(u)
        if r.ok: return r.json()""","""        try: return json.load(urllib.request.urlopen(u))
        except Exception as e: print(e)""")
open('walk.py','w').write(src)
EOF
python3 walk.py; curl -sL "https://api.osf.io/v2/nodes/qm37x/wikis/c84h9/content/"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/wikis/c84h9/" | python3 -c "import json,sys; d=json.load(sys.stdin)['data']; print(d['links'])"; curl -sL "https://api.osf.io/v2/wikis/c84h9/content/"; echo; curl -sL "https://osf.io/qm37x/wiki[removed: a home directory path]/" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q fsspec aiohttp requests pandas openpyxl numpy scipy statsmodels pingouin jupyter nbformat 2>&1 | tail -2; python -c "import pandas, fsspec; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > peek.py <<'EOF'
import fsspec, hashlib, io, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',60)
F={'old':('https://osf.io/download/2yjtv/',3904812,'486b1dfa02162455310992b0df51ea804ae8e04481f2f692df484cf22e5295e1'),
'young':('https://osf.io/download/j85hv/',4044003,'f962bb71e107b52ff5be85f0566d65d7c6d44f0151a8c1c72f1150ec77a999f1'),
'cov_old':('https://osf.io/download/prsd6/',8662,'ede6e4fd2adeb2f81cfa242bbfeb4545ea6a5a47adbcc33d0028463636c6812f'),
'cov_young':('https://osf.io/download/g6n5m/',8559,'f20811ef8eaadc021901bb96ccecde7a01c1a30d54ee9866e62371fe7d7e691e'),
'demo':('https://osf.io/download/7p4nq/',36070,'597e2707243d41394869556ce635b9de16d4e2e0ac79543475c477577d5ea83e')}
fs=fsspec.filesystem('http')
B={}
for k,(u,s,h) in F.items():
    with fs.open(u+'?version=1',block_size=2**20,size=s) as f: b=f.read()
    print(k,len(b),hashlib.sha256(b).hexdigest()==h)
    B[k]=b
import pickle; pickle.dump(B,open('small.pkl','wb'))
EOF
python peek.py
```

```
old 3904812 True
young 4044003 True
cov_old 8662 True
cov_young 8559 True
demo 36070 True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle,io,pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',80)
B=pickle.load(open('small.pkl','rb'))
print(B['old'][:1500])
for k in ['cov_old','cov_young','demo']:
    x=pd.read_excel(io.BytesIO(B[k]),sheet_name=None)
    for s,df in x.items():
        print('==',k,s,df.shape); print(df.to_string()[:6000])
EOF
```

```
b'\xef\xbb\xbfSubject;AbfrageEsume[Session];AETrialcounte[Session];Age;Beginningexp.ACC;blockviertel[Session];DauerE[Session];Easydurchgang;Group;richtigcount_easy;Sex;Timeout[Session];Timeout2[Session];trialcount_easy[Session];Vergleich[Session];Wiederholung.RESP;Block;AbfrageEsume[Block];AETrialcounte[Block];blockviertel[Block];condition;corr_res;DauerE[Block];Easyproc;Easyproc.Cycle;Easyproc.Sample;fbvalence;fbvalidity;feedback;GoProz;List1;List1.Cycle;List1.Sample;Pause.DEVICE;Procedure;Reiz.ACC;Reiz.CRESP;Reiz.DEVICE;Reiz.DurationError;Reiz.OnsetDelay;Reiz.OnsetTime;Reiz.OnsetToOnsetTime;Reiz.RESP;Reiz.RT;Reiz.RTTime;Rete.DEVICE;Retstime.DEVICE;Rueckmeldung.DEVICE;Running;stimulus;stimuluseasy.ACC;stimuluseasy.CRESP;stimuluseasy.DEVICE;stimuluseasy.DurationError;stimuluseasy.OnsetDelay;stimuluseasy.OnsetTime;stimuluseasy.OnsetToOnsetTime;stimuluseasy.RESP;stimuluseasy.RT;stimuluseasy.RTTime;Timeout[Block];Timeout2[Block];trialcount_easy[Block];Uebung1;Uebung1.Cycle;Uebung1.Sample;Vergleich[Block]\r\n350;0;0;76;0;1;900;5;O;0;male;0;0;0;0;n;1;0;0;1;neutral_scr;c;900;;;;;valid;om;;;;;;ExpTrial;0;c;Keyboard;0;34;148945;1533;;0;0;;;;Uebung1;ue1.bmp;;;;;;;;;;;0;0;0;1;2;1;0\r\n350;0;0;76;0;1;900;5;O;0;male;0;0;0;0;n;2;0;0;1;neutral_scr;c;900;;;;;valid;om;;;;;;ExpTrial;0;c;Keyboard;0;50;152745;1550;;0;0;;;;Uebung1;ue1.bmp;;;;;;;;;;;0;0;0;2;2;2;0\r\n350;0;0;76;0;1;900;5;O;0;male;0;0;0;0;n;3;0;0;1;emotional;m;900;;;;;valid;om;;;;;;ExpTrial;0;m;Keyboard;0;50;156595;1550;;0;0;;;;Uebung1;ue2.bmp;;;;;'
== cov_old Tabelle1 (27, 4)
    Subject   LQ MWT  Digit_symbol
0       376  100  29            46
1       375   90  25            53
2       374  100  27            41
3       373  100   -            47
4       372  100  29            44
5       371   90  30            38
6       370  100  30            39
7       369  100  32            48
8       368   80  24            35
9       367  100  24            22
10      366   90  24            39
11      365   90  28            3
[... 53 more lines not kept]
```

**Agent**

The dataset holds behavioural E-Prime exports, covariate sheets, a demographics questionnaire, and raw BrainVision `.eeg` binaries with no `.vhdr`/`.vmrk` headers or markers. Now the paper.

**Agent calls Bash**

```bash
wc -c paper/*; grep -n -i -E "exclu|participants|trial|block|timeout|reaction time|E-prime|marker|channel" paper/*.txt | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -E "^(Methods|Participants|Procedure|Stimuli|Task|EEG|Data analysis|Results)|Participants|excluded|Data availability" paper/*.txt | cut -c1-200 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnagi.2026.1756618.txt",
 "offset": 30,
 "limit": 140
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle,io,pandas as pd, numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_columns',80); pd.set_option('display.max_rows',200)
B=pickle.load(open('small.pkl','rb'))
for k in ['old','young']:
    df=pd.read_csv(io.BytesIO(B[k]),sep=';',encoding='utf-8-sig',low_memory=False)
    print(k,df.shape)
    print(df.Subject.value_counts().sort_index().to_dict())
    if k=='old':
        for c in df.columns:
            v=df[c]; print(c, v.dtype, v.nunique(), v.dropna().unique()[:8].tolist())
    print(df.groupby('Subject')[['Age','Sex','Group']].first().to_string())
EOF
```

```
Mon Dec 21 02:15:27 UTC 2026
old (19008, 67)
{350: 760, 351: 760, 352: 760, 353: 752, 354: 760, 355: 752, 356: 760, 357: 760, 358: 760, 360: 760, 361: 776, 362: 752, 363: 768, 364: 760, 365: 768, 366: 776, 368: 760, 369: 760, 370: 760, 371: 752, 372: 752, 373: 760, 374: 768, 375: 760, 376: 752}
Subject int64 25 [350, 351, 352, 353, 354, 355, 356, 357]
AbfrageEsume[Session] int64 1 [0]
AETrialcounte[Session] int64 1 [0]
Age int64 13 [76, 71, 73, 68, 65, 66, 69, 72]
Beginningexp.ACC int64 1 [0]
blockviertel[Session] int64 1 [1]
DauerE[Session] int64 5 [900, 700, 600, 1100, 800]
Easydurchgang int64 1 [5]
Group str 2 ['O', 'o']
richtigcount_easy int64 1 [0]
Sex str 2 ['male', 'female']
Timeout[Session] int64 1 [0]
Timeout2[Session] int64 1 [0]
trialcount_easy[Session] int64 1 [0]
Vergleich[Session] int64 1 [0]
Wiederholung.RESP str 1 ['n']
Block int64 776 [1, 2, 3, 4, 5, 6, 7, 8]
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle,io,pandas as pd, numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_columns',80); pd.set_option('display.max_rows',200)
B=pickle.load(open('small.pkl','rb'))
d=pd.read_excel(io.BytesIO(B['demo']))
print(d[['CASE','CO01_01','Gender','Age','SD13','SD24','SD24_07','SD27','SD28_01','SD29']].sort_values('CO01_01').to_string())
x=pd.read_excel(io.BytesIO(B['demo']),sheet_name=None,header=None); print(list(x))
EOF
```

```
CASE  CO01_01  Gender  Age  SD13  SD24                                    SD24_07  SD27                 SD28_01  SD29
46    61      123       1   26     2     6                                        NaN     2                   farsi     4
36    51      168       2   67     2     4                                        NaN     6                 deutsch     4
0      6      300       1   33     1     6                                        NaN     4                 Deutsch     5
1      7      300       1   22     2     6                                        NaN     2                 Deutsch     4
2      8      301       1   27     2     6                                        NaN     2                 Deutsch     5
4     11      302       2   26     1     6                                        NaN     2                 Deutsch     4
3      9      303       1   23     2     7  Abitur und ageschlossene Berufsausbildung     2                 Deutsch     3
5     12      304       2   23     1     6                                        NaN     2                 Deutsch     5
6     13      305       3   22     1     6                                        NaN     2                 Deutsch     4
7     14      306       1   20     2     6                                        NaN     2                 Deutsch     4
8     16      307       1   25     2     6                                        NaN     2                 deutsch     5
9     18      308       1   21     1     6                                        NaN     2                 Deutsch     4
10    20      309       1   21     1     6                                        NaN     2                 Deutsch     5
11    21      310       1   19     1     6                                        NaN     2                 Deutsch     4
12    22      311       1   19     1     6                                        NaN     2                 Deutsch     4
20    33      312       1   22     2     6          
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle,io,pandas as pd, numpy as np, itertools
from scipy import stats
B=pickle.load(open('small.pkl','rb'))
beh={k:pd.read_csv(io.BytesIO(B[k]),sep=';',encoding='utf-8-sig',low_memory=False) for k in ['old','young']}
co=pd.read_excel(io.BytesIO(B['cov_old'])); cy=pd.read_excel(io.BytesIO(B['cov_young']))
cov=pd.concat([co,cy]).set_index('Subject'); cov['MWT']=pd.to_numeric(cov['MWT'],errors='coerce')
info=pd.concat([b.groupby('Subject')[['Age','Sex']].first() for b in beh.values()])
info=info.join(cov)
O=[s for s in info.index if s>=350]; Y=[s for s in info.index if 300<s<350]
def summ(ids):
    x=info.loc[list(ids)]
    return (x.Age.mean(),x.Age.std(),(x.Sex=='male').sum(),(x.Sex=='female').sum(),x.MWT.mean(),x.MWT.std(),x.Digit_symbol.mean(),x.Digit_symbol.std())
tgtO=(71.6,3.6,None,None,27.6,3.1,41.5,8.8); tgtY=(22.6,2.7,13,13,20,3.1,60.7,10.9)
def score(s,t):
    return max(abs(round(a,1)-b) for a,b,i in zip(s,t,range(8)) if b is not None and i not in (2,3))
print('all older',np.round(summ(O),2)); print('all young',np.round(summ(Y),2))
res=[]
for ex in itertools.combinations(O,2):
    ids=[s for s in O if s not in ex]; s=summ(ids); res.append((score(s,tgtO),ex,np.round(s,2)))
res.sort(key=lambda r:r[0])
for r in res[:12]: print(r)
res=[]
for ex in itertools.combinations(Y,1):
    ids=[s for s in Y if s not in ex]; s=summ(ids); res.append((score(s,tgtY),ex,np.round(s,2)))
res.sort(key=lambda r:r[0])
for r in res[:8]: print(r)
EOF
```

```
all older [71.24  3.65 15.   10.   27.79  3.06 41.52  8.43]
all young [22.56  2.62 14.   13.   20.11  3.06 60.7  10.64]
(np.float64(0.0), (357, 370), array([71.57,  3.6 , 14.  ,  9.  , 27.59,  3.13, 41.48,  8.76]))
(np.float64(0.10000000000000142), (354, 370), array([71.48,  3.72, 13.  , 10.  , 27.73,  3.17, 41.39,  8.71]))
(np.float64(0.10000000000000142), (354, 371), array([71.48,  3.72, 13.  , 10.  , 27.73,  3.17, 41.43,  8.7 ]))
(np.float64(0.10000000000000142), (357, 360), array([71.57,  3.6 , 14.  ,  9.  , 27.68,  3.17, 41.57,  8.72]))
(np.float64(0.10000000000000142), (357, 371), array([71.57,  3.6 , 14.  ,  9.  , 27.59,  3.13, 41.52,  8.74]))
(np.float64(0.1999999999999993), (354, 360), array([71.48,  3.72, 13.  , 10.  , 27.82,  3.2 , 41.48,  8.68]))
(np.float64(0.19999999999999973), (369, 371), array([71.39,  3.77, 13.  , 10.  , 27.5 ,  3.02, 41.39,  8.66]))
(np.float64(0.20000000000000107), (360, 369), array([71.39,  3.77, 13.  , 10.  , 27.59,  3.07, 41.43,  8.64]))
(np.float64(0.20000000000000107), (368, 369), array([71.48,  3.69, 13.  , 10.  , 27.77,  2.96, 41.52,  8.59]))
(np.float64(0.20000000000000284), (353, 357), array([71.39,  3.63, 15.  ,  8.  , 27.55,  3.08, 41.3 ,  8.77]))
(np.float64(0.20000000000000284), (356, 370), array([71.48,  3.72, 13.  , 10.  , 27.77,  3.15, 41.3 ,  8.64]))
(np.float64(0.20000000000000284), (356, 371), array([71.48,  3.72, 13.  , 10.  , 27.77,  3.15, 41.35,  8.63]))
(np.float64(0.0), (305,), array([22.58,  2.67, 13.  , 13.  , 20.04,  3.09, 60.69, 10.85]))
(np.float64(0.10000000000000142), (307,), array([22.46,  2.63, 14.  , 12.  , 20.08,  3.11, 60.65, 10.85]))
(np.float64(0.10000000000000142), (316,), array([22.62,  2.65, 13.  , 13.  , 20.  ,  3.06, 60.62, 10.84]))
(np.float64(0.19999999999999574), (315,), array([22.54,  2.67, 13.  , 13.  , 20.08,  3.11, 60.92, 10.79]))
(np.float64(0.1999999999999993), (306,), array([22.65,  2.62, 14.  , 12.  , 20.19,  3.09, 60.88, 10.81]))
(np.float64(0.1999999999999993), (313,), array(
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import fsspec, numpy as np
fs=fsspec.filesystem('http')
u='https://osf.io/download/68d680201b3fe172c1604420/?version=1'; size=160168960
with fs.open(u,block_size=2**20,size=size) as f: b=f.read(4*2**20)
print(b[:64])
i16=np.frombuffer(b,'<i2'); f32=np.frombuffer(b,'<f4')
print('int16 range',i16.min(),i16.max(), 'f32 finite frac',np.isfinite(f32).mean(), np.nanpercentile(np.abs(f32[np.isfinite(f32)]),[50,99]))
for dt,x in [('i2',i16.astype(float)),('f4',f32.astype(float))]:
    x=np.nan_to_num(x,posinf=0,neginf=0)
    best=[]
    for n in range(32,80):
        m=len(x)//n*n; X=x[:m].reshape(-1,n)
        # smoothness: mean abs diff along time vs overall std
        r=np.median(np.abs(np.diff(X,axis=0)).mean(0)/(X.std(0)+1e-9))
        best.append((r,n))
    best.sort(); print(dt,best[:5])
for n in [32,58,62,63,64]:
    print(n, size%(2*n), size%(4*n))
EOF
```

```
<stdin>:8: RuntimeWarning: invalid value encountered in cast
b"\x94\xfdz\x04\xcf\x04\xe1\x02\x07\xff\x92\x073\x00\xcb\x057\xf9\xe8\x06\xb7\x01\x16\xff\xa7\xfd[\x01}\xfb\xf8\x07\xd9\xfdX\x00b\t\x15\nH\x02\xc2\x00\x14\xf9\xd9\xfeA\xf8\x0b\xf6\xd8\xff'\x10W\x05\xa3\xff\x90\x01\xfa\x01"
int16 range -5654 8158 f32 finite frac 0.9784040451049805 [2.05835177e-33 2.88368799e+38]
i2 [(np.float64(0.15015151549086414), 64), (np.float64(1.0192032617168236), 63), (np.float64(1.0192112215258102), 65), (np.float64(1.0271766528570105), 38), (np.float64(1.027929569278292), 35)]
f4 [(np.float64(4.655356328689567e-22), 32), (np.float64(6.439184981451774e-22), 64), (np.float64(0.4695935250129436), 71), (np.float64(0.4697575896672503), 57), (np.float64(0.4699948486969002), 39)]
32 0 0
58 104 104
62 20 144
63 28 28
64 0 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import pickle,io,pandas as pd, numpy as np
pd.set_option('display.width',250); pd.set_option('display.max_columns',80)
B=pickle.load(open('small.pkl','rb'))
df=pd.read_csv(io.BytesIO(B['young']),sep=';',encoding='utf-8-sig',low_memory=False)
print(df.Running.value_counts(), df.Procedure.value_counts())
m=df[df.Running=='Easyproc']
print(m.groupby('Subject').size().value_counts())
print(m.groupby(['blockviertel[Block]','condition']).size())
print(pd.crosstab(m['stimuluseasy.RESP'].isna(), m['stimuluseasy.RT']==0))
print(m['stimuluseasy.RT'].describe(), (m['stimuluseasy.RT'].between(1,99)).sum())
print(pd.crosstab([m.fbvalidity,m['stimuluseasy.ACC']],m.fbvalence))
print((m['stimuluseasy.CRESP']==m.corr_res).mean(), m['DauerE[Block]'].agg(['min','max']))
print(m.groupby(['Subject','blockviertel[Block]']).stimulus.nunique().value_counts())
print(m.groupby(['Subject','blockviertel[Block]','condition']).stimulus.nunique().value_counts())
print(pd.crosstab(m.fbvalidity,m.Subject).iloc[:,:5])
print(m[['Subject','Block','Easyproc.Sample','blockviertel[Block]','stimulus','condition','stimuluseasy.ACC','stimuluseasy.RT','stimuluseasy.RESP','fbvalence','fbvalidity','feedback','DauerE[Block]']].head(12))
# timeout with response? RT>DauerE?
print((m['stimuluseasy.RT']>m['DauerE[Block]']).sum())
print(m.groupby('Subject')['Easyproc.Sample'].apply(lambda s:(np.diff(s.values)!=1).sum()).value_counts())
EOF
```

```
Mon Dec 21 02:17:16 UTC 2026
Running
Easyproc    20160
List1         672
Uebung1       272
Name: count, dtype: int64 Procedure
EasyProcedure    15120
Easyprocedure     5040
Retliste           672
ExpTrial           272
Name: count, dtype: int64
720    28
Name: count, dtype: int64
blockviertel[Block]  condition  
1                    emotional      2555
                     neutral_scr    2485
2                    emotional      2514
                     neutral_scr    2526
3                    emotional      2481
                     neutral_scr    2559
[... 53 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/braunwarth-2026/braunwarth.py",
 "content": "\"\"\"Loading and measures for Braunwarth & Ferdinand (2026) on OSF:qm37x.\n\nEvery file is streamed from OSF Storage at the version pinned in FILES (the version and\nSHA-256 given by the registry's target list, targets/osf.json), read into memory with fsspec\nand checked against its SHA-256. Nothing is written to disk.\n\nWhere parameters come from:\n- RT_MIN_MS = 100: \"For all behavioral analyses, trials with reaction times < 100 ms were\n  excluded\" (paper, Methods, Data analysis, paragraph 1).\n- Reaction times use correct trials only (same paragraph; Figure 2 legend).\n- Learning blocks are the column `blockviertel[Block]` (1 to 4), 180 trials each (Methods, Task\n  and stimuli: \"720 trials, which were divided into four learning blocks\").\n- Feedback condition: `condition` \"emotional\" is strong emotional feedback and \"neutral_scr\" is\n  weak (morphed) emotional feedback. This mapping is an assumption from the names (the weak faces\n  are morphs with neutral faces, Methods, Task and stimuli); the dataset does not document it.\n  The accuracy difference (strong above weak, in the paper and here) is consistent with it.\n- TABLE1 holds the paper's Table 1 values, used only to reconstruct which participants form the\n  final sample (the dataset does not list the exclusions). See reconstruct_sample.\n- mixed_anova: split-plot ANOVA computed per within-subject effect from orthonormal contrasts\n  (the univariate approach, as in R's afex and ez). Type III (sum-to-zero, unweighted group\n  means) is reading O3 (a) of the claims file and type II (weighted, the within effects tested\n  on the grand mean) reading O3 (b). Greenhouse-Geisser epsilon and Mauchly's test come from the\n  error SSP matrix of the effect; both O4 readings are returned (p_GG and p_mauchly).\n- Follow-up t-tests: readings O1 (a) (rows per participant and pooled level) and O1 (b)\n  (per-participant means), O2 (a) uncorrected and (b) Bonferroni, as the claims file names them.\n\"\"\"\nimport hashlib\nimport io\nimport itertools\n\nimport fsspec\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nOSF = \"qm37x\"\nPUBLISHED_VERSION = \"2026-11-06T15:26:42.128973\"\n\nFILES = {\n    \"behav_old\": dict(path=\"Behavioral_data/Old_behavioral.csv\", url=\"https://osf.io/download/2yjtv/\",\n                      version=1, size=3904812,\n                      sha256=\"486b1dfa02162455310992b0df51ea804ae8e04481f2f692df484cf22e5295e1\"),\n    \"behav_young\": dict(path=\"Behavioral_data/Young_behavioral.csv\", url=\"https://osf.io/download/j85hv/\",\n                        version=1, size=4044003,\n                        sha256=\"f962bb71e107b52ff5be85f0566d65d7c6d44f0151a8c1c72f1150ec77a999f1\"),\n    \"cov_old\": dict(path=\"Covariates/Covariates_old.xlsx\", url=\"https://osf.io/download/prsd6/\",\n                    version=1, size=8662,\n                    sha256=\"ede6e4fd2adeb2f81cfa242bbfeb4545ea6a5a47adbcc33d0028463636c6812f\"),\n    \"cov_young\": dict(path=\"Covariates/Covariates_young.xlsx\", url=\"https://osf.io/download/g6n5m/\",\n                      version=1, size=8559,\n                      sha256=\"f20811ef8eaadc021901bb96ccecde7a01c1a30d54ee9866e62371fe7d7e691e\"),\n    \"demographics\": dict(path=\"Demographic_Data/Demographics.xlsx\", url=\"https://osf.io/download/7p4nq/\",\n                         version=1, size=36070,\n                         sha256=\"597e2707243d41394869556ce635b9de16d4e2e0ac79543475c477577d5ea83e\"),\n    # One EEG file, read in part only, to show what the EEG files hold.\n    \"eeg_301\": dict(path=\"EEG_data/Younger_adults/301.eeg\",\n                    url=\"https://osf.io/download/68d680201b3fe172c1604420/\", version=1, size=160168960,\n                    sha256=\"69329a47739c8cfb66adc1a30641fef60a06b5de20fe3616ce66be616b15e53f\"),\n}\n\nRT_MIN_MS = 100\n\n# Paper, Table 1: mean (SD) of age, MWT and DSST, and the sex counts as printed (male, female).\nTABLE1 = {\n    \"old\": dict(age=(71.6, 3.6), mwt=(27.6, 3.1), dsst=(41.5, 8.8), sex=(9, 14), n=23),\n    \"young\": dict(age=(22.6, 2.7), mwt=(20.0, 3.1), dsst=(60.7, 10.9), sex=(13, 13), n=26),\n}\n\n\ndef read_bytes(key, nbytes=None):\n    \"\"\"Read a file (or its first nbytes) at its pinned version and check its SHA-256.\"\"\"\n    f = FILES[key]\n    fs = fsspec.filesystem(\"http\")\n    with fs.open(f\"{f['url']}?version={f['version']}\", block_size=2**20, size=f[\"size\"]) as fh:\n        b = fh.read() if nbytes is None else fh.read(nbytes)\n    if nbytes is None:\n        got = hashlib.sha256(b).hexdigest()\n        if got != f[\"sha256\"] or len(b) != f[\"size\"]:\n            raise ValueError(f\"{key}: sha256 {got} or size {len(b)} differs from the target list\")\n    return b\n\n\ndef load_raw_behaviour():\n    \"\"\"Both E-Prime exports, all rows and columns, with a `group` column.\"\"\"\n    out = []\n    for key, grp in ((\"behav_young\", \"young\"), (\"behav_old\", \"old\")):\n        df = pd.read_csv(io.BytesIO(read_bytes(key)), sep=\";\", encoding=\"utf-8-sig\", low_memory=False)\n        df[\"group\"] = grp\n        out.append(df)\n    return pd.concat(out, ignore_index=True)\n\n\ndef main_trials(raw):\n    \"\"\"The 720 learning trials per participant (rows with Running == 'Easyproc').\"\"\"\n    m = raw[raw[\"Running\"] == \"Easyproc\"].copy()\n    t = pd.DataFrame({\n        \"subject\": m[\"Subject\"].astype(int),\n        \"group\": m[\"group\"],\n        \"trial\": m[\"Easyproc.Sample\"].astype(int),\n        \"block\": m[\"blockviertel[Block]\"].astype(int),\n        \"condition\": m[\"condition\"].map({\"emotional\": \"strong\", \"neutral_scr\": \"weak\"}),\n        \"stimulus\": m[\"stimulus\"],\n        \"acc\": m[\"stimuluseasy.ACC\"].astype(float),\n        \"rt\": m[\"stimuluseasy.RT\"].astype(float),\n        \"resp\": m[\"stimuluseasy.RESP\"],\n        \"cresp\": m[\"stimuluseasy.CRESP\"],\n        \"window\": m[\"DauerE[Block]\"].astype(float),\n        \"fbvalence\": m[\"fbvalence\"],\n        \"fbvalidity\": m[\"fbvalidity\"],\n    })\n    t[\"timeout\"] = t[\"resp\"].isna()\n    return t.reset_index(drop=True)\n\n\ndef load_participants(raw):\n    \"\"\"Age and sex from the E-Prime exports, with MWT and DSST from the covariate sheets.\"\"\"\n    info = raw.groupby(\"Subject\").agg(group=(\"group\", \"first\"), age=(\"Age\", \"first\"),\n                                      sex=(\"Sex\", \"first\"))\n    cov = pd.concat([pd.read_excel(io.BytesIO(read_bytes(k))) for k in (\"cov_old\", \"cov_young\")])\n    cov = cov.set_index(\"Subject\")\n    cov[\"mwt\"] = pd.to_numeric(cov[\"MWT\"], errors=\"coerce\")  # \"-\" is a missing score\n    cov[\"dsst\"] = pd.to_numeric(cov[\"Digit_symbol\"], errors=\"coerce\")\n    info = info.join(cov[[\"mwt\", \"dsst\"]], how=\"left\")\n    info.index.name = \"subject\"\n    return info\n\n\ndef sample_summary(info, ids):\n    x = info.loc[list(ids)]\n    return dict(n=len(x), age_mean=x.age.mean(), age_sd=x.age.std(), male=int((x.sex == \"male\").sum()),\n                female=int((x.sex == \"female\").sum()), mwt_mean=x.mwt.mean(), mwt_sd=x.mwt.std(),\n                mwt_n=int(x.mwt.notna().sum()), dsst_mean=x.dsst.mean(), dsst_sd=x.dsst.std())\n\n\ndef _table1_distance(s, t):\n    \"\"\"Largest absolute difference between the values rounded to one decimal, as printed.\"\"\"\n    pairs = [(s[\"age_mean\"], t[\"age\"][0]), (s[\"age_sd\"], t[\"age\"][1]), (s[\"mwt_mean\"], t[\"mwt\"][0]),\n             (s[\"mwt_sd\"], t[\"mwt\"][1]), (s[\"dsst_mean\"], t[\"dsst\"][0]), (s[\"dsst_sd\"], t[\"dsst\"][1])]\n    return max(abs(round(a, 1) - b) for a, b in pairs)\n\n\ndef reconstruct_sample(info, group, candidates):\n    \"\"\"Rank every way of excluding participants from `candidates` down to the paper's n by how\n    closely the remaining sample matches Table 1 (age, MWT and DSST, mean and SD, at the printed\n    precision). Sex counts are reported, not used, as the older group's are reversed in the\n    data (see the notebook). Returns a DataFrame sorted by distance.\"\"\"\n    t = TABLE1[group]\n    k = len(candidates) - t[\"n\"]\n    rows = []\n    for ex in itertools.combinations(sorted(candidates), k):\n        ids = [s for s in candidates if s not in ex]\n        s = sample_summary(info, ids)\n        rows.append(dict(excluded=ex, distance=_table1_distance(s, t), **s))\n    return pd.DataFrame(rows).sort_values([\"distance\", \"excluded\"]).reset_index(drop=True)\n\n\ndef cell_means(trials, timeouts=\"exclude\"):\n    \"\"\"Per participant, feedback condition and block: accuracy and mean correct RT.\n\n    Trials with RT < 100 ms are excluded (paper). Timeouts have RT 0 in the files, so the rule\n    removes them (reading O5 (a)); timeouts=\"incorrect\" keeps them as errors in the accuracy\n    denominator (reading O5 (b)). Reaction times never include timeouts or errors.\"\"\"\n    t = trials\n    keep_rt = t.rt >= RT_MIN_MS\n    if timeouts == \"exclude\":\n        acc_rows = t[keep_rt]\n    elif timeouts == \"incorrect\":\n        acc_rows = t[keep_rt | t.timeout]\n    else:\n        raise ValueError(timeouts)\n    keys = [\"subject\", \"group\", \"condition\", \"block\"]\n    acc = acc_rows.groupby(keys).acc.mean().rename(\"acc\")\n    rt = t[keep_rt & (t.acc == 1)].groupby(keys).rt.mean().rename(\"rt\")\n    return pd.concat([acc, rt], axis=1).reset_index()\n\n\ndef _orth_contrasts(k):\n    \"\"\"Orthonormal contrasts for a k-level factor (columns orthogonal to the constant).\"\"\"\n    c = np.eye(k) - 1.0 / k\n    u, s, _ = np.linalg.svd(c)\n    return u[:, : k - 1]\n\n\ndef mixed_anova(df, dv, subject, between, within, ss_type=3):\n    \"\"\"Split-plot ANOVA with one two-level between factor and any crossed within factors.\n\n    Returns one row per effect with F, df, uncorrected p, Greenhouse-Geisser epsilon and\n    corrected p, Mauchly's p, partial eta squared and the sign of the between difference.\n    ss_type=3: within main effects test the unweighted mean of the group means; ss_type=2:\n    the grand mean over participants (weighted). Between and between x within terms are the\n    same under both.\"\"\"\n    levels = {w: sorted(df[w].unique()) for w in within}\n    wide = df.pivot_table(index=[subject, between], columns=within, values=dv)\n    if wide.isna().any().any():\n        raise ValueError(\"missing cells\")\n    cols = list(itertools.product(*[levels[w] for w in within]))\n    wide = wide[cols] if len(within) > 1 else wide[[c[0] for c in cols]]\n    Y = wide.to_numpy()\n    g = wide.index.get_level_values(between).to_numpy()\n    glev = sorted(np.unique(g))\n    if len(glev) != 2:\n        raise ValueError(\"one two-level between factor is supported\")\n    n1, n2 = (g == glev[0]).sum(), (g == glev[1]).sum()\n    N = n1 + n2\n    out = []\n    # Between effect on participant means over all within cells\n    K = Y.shape[1]\n    z = Y.mean(1) * np.sqrt(K)\n    m1, m2 = z[g == glev[0]].mean(), z[g == glev[1]].mean()\n    sse = ((z[g == glev[0]] - m1) ** 2).sum() + ((z[g == glev[1]] - m2) ** 2).sum()\n    ssh = (m1 - m2) ** 2 / (1 / n1 + 1 / n2)\n    F = ssh / (sse / (N - 2))\n    out.append(dict(effect=between, df1=1, df2=N - 2, F=F, p=stats.f.sf(F, 1, N - 2), eps=1.0,\n                    p_GG=stats.f.sf(F, 1, N - 2), p_mauchly=np.nan, pes=ssh / (ssh + sse),\n                    diff=(m1 - m2) / np.sqrt(K), diff_of=f\"{glev[0]} - {glev[1]}\"))\n    # Within effects and their interaction with the between factor\n    for r in range(1, len(within) + 1):\n        for combo in itertools.combinations(range(len(within)), r):\n            mats = []\n            for i, w in enumerate(within):\n                k = len(levels[w])\n                mats.append(_orth_contrasts(k) if i in combo else np.ones((k, 1)) / np.sqrt(k))\n            C = mats[0]\n            for M in mats[1:]:\n                C = np.kron(C, M)\n            Z = Y @ C\n            q = Z.shape[1]\n            mu1, mu2 = Z[g == glev[0]].mean(0), Z[g == glev[1]].mean(0)\n            E = np.vstack([Z[g == glev[0]] - mu1, Z[g == glev[1]] - mu2])\n            S = E.T @ E\n            sse = np.trace(S)\n            df2 = (N - 2) * q\n            eps = np.trace(S) ** 2 / (q * np.trace(S @ S)) if q > 1 else 1.0\n            if q > 1:\n                Wm = np.linalg.det(S) / (np.trace(S) / q) ** q\n                dfe = N - 2\n                chi = -(dfe - (2 * q * q + q + 2) / (6 * q)) * np.log(Wm)\n                p_m = stats.chi2.sf(chi, q * (q + 1) / 2 - 1)\n            else:\n                p_m = np.nan\n            name = \" x \".join(within[i] for i in combo)\n            if ss_type == 3:\n                m = (mu1 + mu2) / 2\n                ssh = (m @ m) / (0.25 * (1 / n1 + 1 / n2))\n            else:\n                m = Z.mean(0)\n                ssh = N * (m @ m)\n            F = (ssh / q) / (sse / df2)\n            out.append(dict(effect=name, df1=q, df2=df2, F=F, p=stats.f.sf(F, q, df2), eps=eps,\n                            p_GG=stats.f.sf(F, q * eps, df2 * eps), p_mauchly=p_m,\n                            pes=ssh / (ssh + sse), diff=np.nan, diff_of=\"\"))\n            d = mu1 - mu2\n            ssh = (d @ d) / (1 / n1 + 1 / n2)\n            F = (ssh / q) / (sse / df2)\n            out.append(dict(effect=f\"{between} x {name}\", df1=q, df2=df2, F=F, p=stats.f.sf(F, q, df2),\n                            eps=eps, p_GG=stats.f.sf(F, q * eps, df2 * eps), p_mauchly=p_m,\n                            pes=ssh / (ssh + sse), diff=np.nan, diff_of=\"\"))\n    res = pd.DataFrame(out)\n    # Reading O4 (b): correct whenever the factor has more than two levels (eps < 1 only then);\n    # reading O4 (a): correct only when Mauchly's p < 0.05.\n    res[\"p_O4a\"] = np.where(res.p_mauchly < 0.05, res.p_GG, res.p)\n    res[\"p_O4b\"] = res.p_GG\n    return res\n\n\ndef paired(a, b):\n    \"\"\"Paired t-test a - b: t, df, p, d = mean difference / SD of differences.\"\"\"\n    a, b = np.asarray(a, float), np.asarray(b, float)\n    t, p = stats.ttest_rel(a, b)\n    d = (a - b).mean() / (a - b).std(ddof=1)\n    return dict(t=t, df=len(a) - 1, p=p, d=d, n=len(a))\n\n\ndef welch(a, b):\n    \"\"\"Welch t-test a - b with Welch-Satterthwaite df; d with the pooled SD.\"\"\"\n    a, b = np.asarray(a, float), np.asarray(b, float)\n    r = stats.ttest_ind(a, b, equal_var=False)\n    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)\n    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))\n    sp = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))\n    return dict(t=r.statistic, df=df, p=r.pvalue, d=(a.mean() - b.mean()) / sp, n=(len(a), len(b)))\n\n\ndef student(a, b):\n    a, b = np.asarray(a, float), np.asarray(b, float)\n    r = stats.ttest_ind(a, b, equal_var=True)\n    return dict(t=r.statistic, df=len(a) + len(b) - 2, p=r.pvalue, n=(len(a), len(b)))\n"
}
```

```
File created successfully at: entries/braunwarth-2026/braunwarth.py (file state is current in your context — no need to Read it back)
```

**Agent**

Now a quick check of the ANOVA against pingouin and a first pass at the claims.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cp ~/work/encore-registry/encore-registry/entries/braunwarth-2026/braunwarth.py . 2>/dev/null || cp entries/braunwarth-2026/braunwarth.py .; python - <<'EOF'
import numpy as np, pandas as pd, pingouin as pg, braunwarth as bw
rng=np.random.default_rng(0)
rows=[]
for s in range(30):
    g='a' if s<13 else 'b'
    for w in range(4):
        rows.append(dict(s=s,g=g,w=w,y=rng.normal()+0.3*w*(g=='a')+rng.normal()*0.2*s%3))
df=pd.DataFrame(rows)
print(pg.mixed_anova(df,dv='y',within='w',subject='s',between='g',correction=True).round(4))
print(bw.mixed_anova(df,'y','s','g',['w'],3).round(4))
print(bw.mixed_anova(df,'y','s','g',['w'],2).round(4))
EOF
```

```
Source       SS  DF1  DF2  ...     eps sphericity  W_spher  p_spher
0            g  12.1494    1   28  ...     NaN        NaN      NaN      NaN
1            w   9.3304    3   84  ...  0.8575       True   0.7445    0.163
2  Interaction  12.8549    3   84  ...  0.8575       True   0.7445    0.163

[3 rows x 13 columns]
  effect  df1  df2       F       p  ...     pes    diff diff_of   p_O4a   p_O4b
0      g    1   28  8.9500  0.0057  ...  0.2422  0.6421   a - b  0.0057  0.0057
1      w    3   84  1.5635  0.2043  ...  0.0529     NaN          0.2043  0.2107
2  g x w    3   84  2.3778  0.0756  ...  0.0783     NaN          0.0756  0.0860

[3 rows x 13 columns]
  effect  df1  df2       F       p  ...     pes    diff diff_of   p_O4a   p_O4b
0      g    1   28  8.9500  0.0057  ...  0.2422  0.6421   a - b  0.0057  0.0057
1      w    3   84  1.7258  0.1679  ...  0.0581     NaN          0.1679  0.1763
2  g x w    3   84  2.3778  0.0756  ...  0.0783     NaN          0.0756  0.0860

[3 rows x 13 columns]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import numpy as np, pandas as pd, pingouin as pg, braunwarth as bw
pd.set_option('display.width',250)
rng=np.random.default_rng(0)
rows=[]
for s in range(30):
    g='a' if s<13 else 'b'
    for w in range(4):
        rows.append(dict(s=s,g=g,w=w,y=rng.normal()+0.3*w*(g=='a')+rng.normal()*0.2*s%3))
df=pd.DataFrame(rows)
print(pg.mixed_anova(df,dv='y',within='w',subject='s',between='g',correction=True)[['Source','F','p_unc','p_GG_corr','eps','p_spher']])
r=bw.mixed_anova(df,'y','s','g',['w'],3); print(r[['effect','F','p','p_GG','eps','p_mauchly']])
EOF
```

```
Source         F     p_unc  p_GG_corr       eps   p_spher
0            g  8.949970  0.005735        NaN       NaN       NaN
1            w  1.725841  0.167897   0.176286  0.857483  0.163044
2  Interaction  2.377762  0.075594   0.085974  0.857483  0.163044
  effect         F         p      p_GG       eps  p_mauchly
0      g  8.949970  0.005735  0.005735  1.000000        NaN
1      w  1.563487  0.204307  0.210717  0.857483   0.162792
2  g x w  2.377762  0.075594  0.085974  0.857483   0.162792
Shell cwd was reset to
```

**Agent**

The ANOVA matches pingouin (type II weighted, epsilon and GG p exact). Now a dev run of the behavioural claims.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > dev1.py <<'EOF'
import numpy as np, pandas as pd, braunwarth as bw, time
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
t0=time.time()
raw=bw.load_raw_behaviour(); tr=bw.main_trials(raw); info=bw.load_participants(raw)
print('load',time.time()-t0)
O=[s for s in info.index if info.loc[s,'group']=='old']; Y=[s for s in info.index if info.loc[s,'group']=='young' and s!=300]
ro=bw.reconstruct_sample(info,'old',O); ry=bw.reconstruct_sample(info,'young',Y)
print(ro.head(3)); print(ry.head(3))
samples={'recon':[s for s in O+Y if s not in (357,370,305)], 'all':O+Y}
for sname,ids in samples.items():
  for tmode in ['exclude','incorrect']:
    cm=bw.cell_means(tr[tr.subject.isin(ids)],tmode)
    for st in [3,2]:
        for dv in ['acc','rt']:
            if dv=='rt' and tmode=='incorrect': continue
            a=bw.mixed_anova(cm,dv,'subject','group',['condition','block'],st)
            print(sname,tmode,st,dv); print(a[['effect','df1','df2','F','p','eps','p_GG','p_mauchly','pes','diff']].round(4).to_string())
EOF
python dev1.py
```

```
load 7.612880706787109
     excluded  distance   n   age_mean    age_sd  male  female   mwt_mean    mwt_sd  mwt_n  dsst_mean   dsst_sd
0  (357, 370)       0.0  23  71.565217  3.603358    14       9  27.590909  3.126828     22  41.478261  8.758734
1  (354, 370)       0.1  23  71.478261  3.715686    13      10  27.727273  3.165014     22  41.391304  8.711221
2  (354, 371)       0.1  23  71.478261  3.715686    13      10  27.727273  3.165014     22  41.434783  8.696008
  excluded  distance   n   age_mean    age_sd  male  female   mwt_mean    mwt_sd  mwt_n  dsst_mean    dsst_sd
0   (305,)       0.0  26  22.576923  2.670926    13      13  20.038462  3.091676     26  60.692308  10.850877
1   (307,)       0.1  26  22.461538  2.626492    14      12  20.076923  3.110281     26  60.653846  10.847829
2   (316,)       0.1  26  22.615385  2.654459    13      13  20.000000  3.059412     26  60.615385  10.840948
recon exclude 3 acc
                      effect  df1  df2         F       p     eps    p_GG  p_mauchly     pes    diff
0                      group    1   47   18.3604  0.0001  1.0000  0.0001        NaN  0.2809 -0.1184
1                  condition    1   47   78.3360  0.0000  1.0000  0.0000        NaN  0.6250     NaN
2          group x condition    1   47   20.9957  0.0000  1.0000  0.0000        NaN  0.3088     NaN
3                      block    3  141  180.5119  0.0000  0.7311  0.0000     0.0000  0.7934     NaN
4              group x block    3  141    2.0404  0.1110  0.7311  0.1306     0.0000  0.0416     NaN
5          condition x block    3  141    1.7591  0.1578  0.9582  0.1603     0.7107  0.0361     NaN
6  group x condition x block    3  141    4.1998  0.0070  0.9582  0.0079     0.7107  0.0820     NaN
recon exclude 3 rt
                      effect  df1  df2        F       p     eps    p_GG  p_mauchly     pes     diff
[... 98 more lines not kept]
```

**Agent**

Behavioural results land close to the paper. Before writing the notebook, a look at the example entry's cell format and the checker's requirements.

**Agent calls Bash**

```bash
python3 -c "
import json; nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:6]: print(c['cell_type'], c.get('metadata'), ''.join(c['source'])[:700]); print('---')
print([c.get('metadata',{}).get('tags') for c in nb['cells']])
"; head -50 entries/fouke-2025/README.md; python tools/entry.py --help 2>&1 | head -30
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. 
---
code {} import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "osf:" entries/*/entry.yaml | head -3; f=$(grep -l "osf:" entries/*/entry.yaml | head -1); cat $f; d=$(dirname $f); grep -rn "published_version\|PUBLISHED\|2026-\|2025-" $d/*.py | head -5; grep -n "def _names_dataset\|version" tools/entry.py | head -40
```

```
entries/haley-2018/entry.yaml
schema_version: 1
name: haley-2018
type: reproduction
title: Two crab central pattern generators across extreme pH (Haley, Hampton & Marder 2018)
description: Tests the findings of Haley, Hampton and Marder (2018) on OSF project r7aes, the raw
  Axon recordings of the stomatogastric and cardiac ganglia of Cancer borealis across saline pH 5.5
  to 10.4, and of the picrotoxin experiments. It measures PD and Large Cell burst frequency, spikes
  per burst and duty cycle from the extracellular nerves, intracellular PD and LP measures, and
  rhythmic activity read from the spikes, and runs the paper's repeated-measures and mixed ANOVAs.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_haley_2018.ipynb
  title: Reproducing Haley, Hampton & Marder (2018) from OSF r7aes
  runtime_minutes: 56
helpers:
- crabph.py
- r7aes_files.py
related:
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,40p attempts/haley-2018-01.yaml; grep -n "findings:" -A 30 attempts/haley-2018-01.yaml | head -50; ls questions | head -3
```

```
schema_version: 3
id: haley-2018-01
datasets:
- archive: osf
  id: r7aes
  version: '2019-01-08T14:49:50'
  doi: 10.17605/osf.io/r7aes
  relation: primary
paper: doi:10.7554/elife.41877
date: '2026-11-26'
entry: haley-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-19
  runner:
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 21 02:19:13 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/braunwarth-2026/braunwarth.py",
 "old_string": "def load_raw_behaviour():",
 "new_string": "def list_osf_files(node=OSF):\n    \"\"\"The project's current file list from the OSF API (every provider, folders followed, every\n    page), with size, current version and SHA-256, to compare with FILES and the target list.\"\"\"\n    import json\n    import time\n    import urllib.request\n\n    def get(url):\n        for attempt in range(6):\n            try:\n                with urllib.request.urlopen(url, timeout=60) as r:\n                    return json.load(r)\n            except Exception:\n                time.sleep(2 + 3 * attempt)\n        raise RuntimeError(f\"OSF API did not answer: {url}\")\n\n    rows = []\n\n    def walk(url):\n        while url:\n            d = get(url)\n            for x in d[\"data\"]:\n                a = x[\"attributes\"]\n                if a[\"kind\"] == \"folder\":\n                    walk(x[\"relationships\"][\"files\"][\"links\"][\"related\"][\"href\"] + \"?page[size]=100\")\n                else:\n                    rows.append(dict(provider=a[\"provider\"], path=a[\"materialized_path\"].lstrip(\"/\"),\n                                     size=a[\"size\"], current_version=a.get(\"current_version\"),\n                                     sha256=(a.get(\"extra\") or {}).get(\"hashes\", {}).get(\"sha256\")))\n            url = d[\"links\"].get(\"next\")\n\n    for p in get(f\"https://api.osf.io/v2/nodes/{node}/files/\")[\"data\"]:\n        walk(p[\"relationships\"][\"files\"][\"links\"][\"related\"][\"href\"] + \"?page[size]=100\")\n    return pd.DataFrame(rows).sort_values(\"path\").reset_index(drop=True)\n\n\ndef eeg_layout_scores(b, channel_counts=range(32, 81)):\n    \"\"\"How smooth the samples of a headerless binary EEG file are when read as int16 or float32\n    multiplexed over n channels: the median over channels of mean |first difference| / SD. A\n    continuous EEG gives a low value only at the true layout. A standard check, used only to\n    describe the file.\"\"\"\n    out = []\n    for dtype in (\"<i2\", \"<f4\"):\n        x = np.frombuffer(b, dtype).astype(float)\n        x = np.nan_to_num(x, nan=0.0, posinf=0.0, neginf=0.0)\n        for n in channel_counts:\n            m = len(x) // n * n\n            X = x[:m].reshape(-1, n)\n            r = np.median(np.abs(np.diff(X, axis=0)).mean(0) / (X.std(0) + 1e-9))\n            out.append(dict(dtype=dtype, channels=n, roughness=r))\n    return pd.DataFrame(out).sort_values(\"roughness\").reset_index(drop=True)\n\n\ndef load_raw_behaviour():"
}
```

```
The file entries/braunwarth-2026/braunwarth.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cp entries/braunwarth-2026/braunwarth.py $TMPDIR/ && cd $TMPDIR && . dev/bin/activate && cat > dev2.py <<'EOF'
import numpy as np, pandas as pd, braunwarth as bw
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
raw=bw.load_raw_behaviour(); tr=bw.main_trials(raw); info=bw.load_participants(raw)
ex=(357,370,305)
ids=[s for s in info.index if s!=300 and s not in ex]
cm=bw.cell_means(tr[tr.subject.isin(ids)],'exclude')
# objects per condition per block
print(tr.groupby(['subject','block','condition']).stimulus.nunique().value_counts())
# acc blocks within
for g in ['young','old']:
  for c in ['strong','weak']:
    w=cm[(cm.group==g)&(cm.condition==c)].pivot(index='subject',columns='block',values='acc')
    print(g,c,[ (round(r['t'],2),round(r['p'],4)) for r in [bw.paired(w[i],w[i+1]) for i in (1,2,3)]])
for c in ['strong','weak']:
  for b in [1,2,3,4]:
    x=cm[(cm.condition==c)&(cm.block==b)]
    r=bw.welch(x[x.group=='old'].acc,x[x.group=='young'].acc); print(c,b,{k:np.round(v,3) for k,v in r.items() if k!='n'})
# rt blocks pooled rows
w=cm.pivot_table(index=['subject','condition'],columns='block',values='rt')
print('rt rows',[ {k:np.round(v,3) for k,v in bw.paired(w[i],w[i+1]).items()} for i in (1,2,3)])
w=cm.pivot_table(index=['subject'],columns='block',values='rt')
print('rt subj',[ {k:np.round(v,3) for k,v in bw.paired(w[i],w[i+1]).items()} for i in (1,2,3)])
for g in ['old','young']:
    w=cm[cm.group==g].pivot_table(index=['subject','block'],columns='condition',values='rt')
    print(g,{k:np.round(v,3) for k,v in bw.paired(w.strong,w.weak).items()})
i=info.loc[ids]
for v in ['dsst','mwt']:
    a=i[i.group=='old'][v].dropna(); b=i[i.group=='young'][v].dropna()
    print(v,bw.student(a,b),a.mean(),b.mean())
EOF
python dev2.py
```

```
stimulus
12    424
Name: count, dtype: int64
young strong [(np.float64(-9.72), np.float64(0.0)), (np.float64(-3.31), np.float64(0.0028)), (np.float64(-0.2), np.float64(0.844))]
young weak [(np.float64(-9.08), np.float64(0.0)), (np.float64(-3.75), np.float64(0.001)), (np.float64(-1.33), np.float64(0.1954))]
old strong [(np.float64(-8.87), np.float64(0.0)), (np.float64(-3.27), np.float64(0.0035)), (np.float64(-0.82), np.float64(0.4193))]
old weak [(np.float64(-2.4), np.float64(0.0251)), (np.float64(-2.32), np.float64(0.0298)), (np.float64(-0.9), np.float64(0.3769))]
strong 1 {'t': np.float64(-2.524), 'df': np.float64(44.368), 'p': np.float64(0.015), 'd': np.float64(-0.728)}
strong 2 {'t': np.float64(-2.081), 'df': np.float64(41.31), 'p': np.float64(0.044), 'd': np.float64(-0.605)}
strong 3 {'t': np.float64(-1.971), 'df': np.float64(40.62), 'p': np.float64(0.056), 'd': np.float64(-0.574)}
strong 4 {'t': np.float64(-1.76), 'df': np.float64(40.412), 'p': np.float64(0.086), 'd': np.float64(-0.513)}
weak 1 {'t': np.float64(-3.77), 'df': np.float64(41.397), 'p': np.float64(0.001), 'd': np.float64(-1.096)}
weak 2 {'t': np.float64(-4.994), 'df': np.float64(45.568), 'p': np.float64(0.0), 'd': np.float64(-1.434)}
weak 3 {'t': np.float64(-4.58), 'df': np.float64(32.133), 'p': np.float64(0.0), 'd': np.float64(-1.359)}
weak 4 {'t': np.float64(-4.646), 'df': np.float64(31.624), 'p': np.float64(0.0), 'd': np.float64(-1.38)}
rt rows [{'t': np.float64(8.211), 'df': np.int64(97), 'p': np.float64(0.0), 'd': np.float64(0.829), 'n': np.int64(98)}, {'t': np.float64(5.417), 'df': np.int64(97), 'p': np.float64(0.0), 'd': np.float64(0.547), 'n': np.int64(98)}, {'t': np.float64(1.854), 'df': np.int64(97), 'p': np.float64(0.067), 'd': np.float64(0.187), 'n': np.int64(98)}]
rt subj [{'t': np.float64(6.708), 'df': np.int64(48), 'p': np.float64(0.0), 'd': np.float64(0.958), 'n': np.int64(49)}, {'t': np.float64(4.511), 'df': np.int64(48), 'p': np.float64(0.0), 'd': np.float64(0.644), 'n': np.int64(
[... 5 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/make_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Braunwarth & Ferdinand (2026) from OSF qm37x\n\n**Paper.** Braunwarth JI, Ferdinand NK (2026). Age differences in socio-emotional feedback\nprocessing during learning: an ERP study. *Frontiers in Aging Neuroscience*.\n[doi:10.3389/fnagi.2026.1756618](https://doi.org/10.3389/fnagi.2026.1756618). The claims file\n(`claims/braunwarth-2026.yaml`) was written from the version of record (Europe PMC, PMC13082964);\nthe paper has no supplement and links no analysis code.\n\n**Dataset.** [OSF:qm37x](https://osf.io/qm37x/), \"Learning through socio-emotional feedback and age\ndifferences: An ERP study\", DOI 10.17605/OSF.IO/QM37X, the project named in the paper's Data\navailability statement. OSF does not version a project as a whole; each file is pinned at its own\nversion. The project's `published_version` in the registry's target list is\n2026-11-06T15:26:42.128973 (its last modification). Every file of the project is at version 1, the\nonly version each has, and the live listing (below) gives the same 58 files, versions and SHA-256 as\nthe target list, so the version read is the only one published. The paper cites no file version.\nFiles read here, each streamed at version 1 and checked against its SHA-256:\n\n| File | Version | SHA-256 |\n|---|---|---|\n| Behavioral_data/Old_behavioral.csv | 1 | 486b1dfa02162455310992b0df51ea804ae8e04481f2f692df484cf22e5295e1 |\n| Behavioral_data/Young_behavioral.csv | 1 | f962bb71e107b52ff5be85f0566d65d7c6d44f0151a8c1c72f1150ec77a999f1 |\n| Covariates/Covariates_old.xlsx | 1 | ede6e4fd2adeb2f81cfa242bbfeb4545ea6a5a47adbcc33d0028463636c6812f |\n| Covariates/Covariates_young.xlsx | 1 | f20811ef8eaadc021901bb96ccecde7a01c1a30d54ee9866e62371fe7d7e691e |\n| Demographic_Data/Demographics.xlsx | 1 | 597e2707243d41394869556ce635b9de16d4e2e0ac79543475c477577d5ea83e |\n| EEG_data/Younger_adults/301.eeg (first 4 MiB only, to describe the EEG files) | 1 | 69329a47739c8cfb66adc1a30641fef60a06b5de20fe3616ce66be616b15e53f |\n\n**Claims.**\n\n| Claim | Tested | Why not |\n|---|---|---|\n| sample | yes (on the reconstructed sample) | |\n| cognitive-tests | yes | |\n| acc-learning-block | yes | |\n| acc-feedback-condition | yes | |\n| acc-age-interactions | yes | |\n| acc-blocks-within-groups | yes | |\n| acc-age-by-block | yes | |\n| rt-age | yes | |\n| rt-learning-block | yes | |\n| rt-feedback-condition | yes | |\n| frn-age, frn-no-condition-effects, frn-halves-anova, frn-halves-age-differences, frn-halves-older, frn-halves-younger | blocked | The EEG files have no header and no marker file: channels, scaling and feedback onsets are not in the dataset |\n| p3b-age, p3b-omnibus-effects, p3b-age-by-valence-and-condition, p3b-younger, p3b-older | blocked | as above |\n\"\"\")\n\ncode(r\"\"\"\nimport resource\nimport time\nimport warnings\n\nimport numpy as np\nimport pandas as pd\n\nimport braunwarth as bw\n\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n\nstarted = time.time()\nraw = bw.load_raw_behaviour()\ntrials = bw.main_trials(raw)\ninfo = bw.load_participants(raw)\ndemo = pd.read_excel(__import__(\"io\").BytesIO(bw.read_bytes(\"demographics\")))\nprint(f\"OSF:{bw.OSF} at {bw.PUBLISHED_VERSION}; read {len(raw)} behavioural rows, \"\n      f\"{len(trials)} learning trials, {len(info)} participants in {time.time() - started:.0f} s\")\n\"\"\")\n\nmd(\"\"\"\n## Data check\n\n### What the project holds\n\"\"\")\n\ncode(r\"\"\"\nlisting = bw.list_osf_files()\nlisting[\"folder\"] = listing.path.str.rsplit(\"/\", n=1).str[0]\nlisting[\"ext\"] = listing.path.str.rsplit(\".\", n=1).str[-1]\nprint(\"Files by folder and extension (live OSF listing):\")\nprint(listing.groupby([\"provider\", \"folder\", \"ext\"]).agg(files=(\"path\", \"size\"), GB=(\"size\", lambda s: round(s.sum() / 1e9, 2))).to_string())\nprint(\"\\nVersions present:\", listing.current_version.value_counts().to_dict())\npinned = pd.DataFrame([dict(path=f[\"path\"], sha256=f[\"sha256\"], version=f[\"version\"]) for f in bw.FILES.values()])\nchk = pinned.merge(listing, on=\"path\", suffixes=(\"_pinned\", \"_live\"))\nprint(\"Files read here whose live current version and SHA-256 equal the pinned ones:\",\n      int(((chk.sha256_pinned == chk.sha256_live) & (chk.version == chk.current_version)).sum()), \"of\", len(pinned))\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nThe project holds 58 files in OSF Storage, all at version 1: two E-Prime exports of the learning\ntask, two covariate sheets, a demographic questionnaire, and 53 BrainVision `.eeg` files. The\nproject has no README; its wiki says only that EEG was recorded with BrainVision Recorder and the\ntask run in E-Prime. The pinned files are the live ones.\n\"\"\")\n\nmd(\"### Participants in each file\")\n\ncode(r\"\"\"\neeg = listing[listing.ext == \"eeg\"].copy()\neeg[\"subject\"] = eeg.path.str.extract(r\"(\\d+)\\.eeg$\")[0].astype(int)\neeg[\"group\"] = np.where(eeg.path.str.contains(\"Younger\"), \"young\", \"old\")\ncov = pd.concat([pd.read_excel(__import__(\"io\").BytesIO(bw.read_bytes(k))).assign(group=g)\n                 for k, g in ((\"cov_young\", \"young\"), (\"cov_old\", \"old\"))])\nsets = {\n    \"behaviour\": {g: set(info[info.group == g].index) for g in (\"young\", \"old\")},\n    \"covariates\": {g: set(cov[cov.group == g].Subject) for g in (\"young\", \"old\")},\n    \"EEG\": {g: set(eeg[eeg.group == g].subject) for g in (\"young\", \"old\")},\n}\nfor g in (\"young\", \"old\"):\n    allids = sorted(set().union(*[s[g] for s in sets.values()]))\n    tab = pd.DataFrame({k: [i in v[g] for i in allids] for k, v in sets.items()}, index=allids)\n    print(f\"{g}: behaviour {tab.behaviour.sum()}, covariates {tab.covariates.sum()}, EEG {tab.EEG.sum()}; \"\n          f\"participants missing from some file:\")\n    print(tab[~tab.all(axis=1)].to_string())\nprint(\"\\nYounger participant 300 in the E-Prime export:\", info.loc[300, [\"age\", \"sex\"]].to_dict())\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nThe paper recruited 28 younger and 27 older adults and excluded 2 and 4 (Methods, Participants:\n\"Four older and two younger participants were excluded from the final sample due to EEG data with\nmore than 25% artifactual trials, visual impairments, or insufficient understanding of the task\nrequirements\"). The files are consistent with this: 28 younger participants (300 to 327) and 27\nolder ones (350 to 376) appear across them. Younger 300 has behaviour (age recorded as 0) but no EEG;\nolder 359 has only a row of zeros in the covariates; older 367 has EEG and covariates but no\nbehaviour. Those three are among the excluded. Which other participants (one younger, two older)\nwere excluded is not recorded anywhere in the project.\n\"\"\")\n\nmd(\"### Trial structure\")\n\ncode(r\"\"\"\nt = trials\nprint(\"Learning trials per participant:\", t.groupby(\"subject\").size().value_counts().to_dict())\nprint(\"Trials per participant and block:\", t.groupby([\"subject\", \"block\"]).size().value_counts().to_dict())\nprint(\"Objects per participant and block:\", t.groupby([\"subject\", \"block\"]).stimulus.nunique().value_counts().to_dict(),\n      \"; per block and condition:\", t.groupby([\"subject\", \"block\", \"condition\"]).stimulus.nunique().value_counts().to_dict())\nprint(\"Each object keeps one condition within a block:\",\n      bool((t.groupby([\"subject\", \"block\", \"stimulus\"]).condition.nunique() == 1).all()))\nprint(\"Trials per participant by condition:\", t.groupby([\"subject\", \"condition\"]).size().describe()[[\"min\", \"max\"]].to_dict())\nprint(\"Invalid-feedback trials per participant:\", t[t.fbvalidity == \"invalid\"].groupby(\"subject\").size().value_counts().to_dict(),\n      \"(10% of 720 is 72)\")\nprint(\"Response window (DauerE) range, ms:\", t.window.min(), \"to\", t.window.max(), \"(paper: 600 to 1,500)\")\nprint(\"Accuracy equals response == correct key on responded trials:\",\n      bool(((t.resp == t.cresp).astype(float) == t.acc)[~t.timeout].all()))\nprint(\"Timeouts (no response):\", int(t.timeout.sum()), \"; their RT values:\", t[t.timeout].rt.unique().tolist(),\n      \"; their ACC values:\", t[t.timeout].acc.unique().tolist())\nprint(\"Responded trials with RT 1 to 99 ms:\", int(((t.rt > 0) & (t.rt < 100)).sum()),\n      \"; RT range of responded trials:\", t[~t.timeout].rt.min(), \"to\", t[~t.timeout].rt.max(), \"ms\")\nprint(\"Responses later than the window:\", int((t.rt > t.window).sum()))\nprint(\"\\nRows by group:\")\nprint(t.groupby(\"group\").agg(participants=(\"subject\", \"nunique\"), trials=(\"acc\", \"size\"),\n                             accuracy=(\"acc\", \"mean\"), timeouts=(\"timeout\", \"mean\")).round(3).to_string())\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nEach participant has 720 learning trials, 180 per block, with six objects per block, three of each\nfeedback condition, and 72 invalid-feedback trials (10%), as the Methods describe. The response\nwindow ranges from 600 to 1,500 ms. Accuracy (`stimuluseasy.ACC`) is the response scored against\nthe object's correct key, so invalid-feedback trials are scored against the true assignment.\nTimeouts have no response, RT 0 and accuracy 0; the paper's exclusion of trials with RT < 100 ms\ntherefore removes them. The column `condition` takes the values \"emotional\" and \"neutral_scr\",\nwhich are read as strong and weak (morphed) emotional feedback; the dataset does not say so\n(helper docstring).\n\"\"\")\n\nmd(\"### Duplicate recordings\")\n\ncode(r\"\"\"\nseq = t.pivot_table(index=\"subject\", columns=\"trial\", values=\"rt\")\nacc_seq = t.pivot_table(index=\"subject\", columns=\"trial\", values=\"acc\")\npairs = []\nids = list(seq.index)\nfor i, a in enumerate(ids):\n    for b in ids[i + 1:]:\n        same_rt = float((seq.loc[a] == seq.loc[b]).mean())\n        pairs.append((a, b, same_rt, float(np.corrcoef(seq.loc[a], seq.loc[b])[0, 1])))\npairs = pd.DataFrame(pairs, columns=[\"a\", \"b\", \"fraction_same_rt\", \"rt_correlation\"])\nprint(\"Behavioural participant pairs:\", len(pairs), \"; largest fraction of identical RTs:\",\n      round(pairs.fraction_same_rt.max(), 3), \"; largest RT correlation:\", round(pairs.rt_correlation.max(), 3))\nprint(\"EEG files: distinct SHA-256\", eeg.sha256.nunique(), \"of\", len(eeg), \"; distinct sizes\", eeg[\"size\"].nunique())\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nNo two participants share their trial sequence of reaction times, and every EEG file is distinct,\nso no recording was deposited twice.\n\"\"\")\n\nmd(\"### The EEG files\")\n\ncode(r\"\"\"\nhead = bw.read_bytes(\"eeg_301\", nbytes=4 * 2**20)\nprint(\"First bytes of 301.eeg:\", head[:16].hex())\nscores = bw.eeg_layout_scores(head)\nprint(\"Layouts ranked by smoothness (lower is smoother):\")\nprint(scores.head(6).round(4).to_string(index=False))\nsize = bw.FILES[\"eeg_301\"][\"size\"]\nx = np.frombuffer(head, \"<i2\").reshape(-1, 64)\nprint(\"\\nAs int16 x 64 channels: file length\", size / (2 * 64) / 500 / 60, \"min at the paper's 500 Hz;\",\n      \"per-channel SD of the first 32768 samples (raw units), min/median/max:\",\n      np.round(np.percentile(x.std(0), [0, 50, 100]), 1))\nr301 = raw[(raw.Subject == 301) & (raw.Running == \"Easyproc\")]\nspan = (r301[\"stimuluseasy.OnsetTime\"].max() - r301[\"stimuluseasy.OnsetTime\"].min()) / 60000\nprint(\"E-Prime: 301's learning trials span\", round(span, 1), \"min from first to last object onset\")\nheads = listing[listing.ext.isin([\"vhdr\", \"vmrk\"])]\nprint(\"Header (.vhdr) or marker (.vmrk) files in the project:\", len(heads))\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nThe `.eeg` files are BrainVision binary data with nothing beside them: BrainVision stores the\nchannel count, channel names, data format and the scale in microvolts in a `.vhdr` header, and the\nevent markers in a `.vmrk` file, and the project has neither. The values are consistent with int16\nsamples multiplexed over 64 channels (only that layout is smooth), which at 500 Hz makes the\nrecording of participant 301 about 41.7 minutes long, longer than the 37 minutes the E-Prime log\nspans for the learning task, as expected for a recording that also covers practice and breaks. This\nis consistent with the paper's 58 EEG and EOG channels plus references, but the order of the\nchannels, so which one is FCz, Fz, Cz or Pz, and the scale cannot be read from the files. Without\nmarkers the feedback onsets cannot be located in the recording: E-Prime's times are on the\nstimulus computer's clock, and nothing in the project ties that clock to the EEG samples. Every\nEEG claim is therefore blocked. The clock of the EEG could not be established for any participant.\n\"\"\")\n\ncode(r\"\"\"\nprint(\"Files in EEG_data:\", len(eeg), \"; .vhdr:\", int((listing.ext == \"vhdr\").sum()), \"; .vmrk:\",\n      int((listing.ext == \"vmrk\").sum()))\nprint(\"Extensions in the whole project:\", listing.ext.value_counts().to_dict())\n\"\"\", tags=[\"finding-eeg-no-header-markers\"])\n\nmd(\"\"\"\n### The final sample\n\nThe paper does not list its excluded participants and the project does not record them. The\nsample is reconstructed here from Table 1: every way of dropping one younger participant (of 301 to\n327) and two older ones (of the 25 with behaviour) is ranked by how closely the remaining sample's\nage, MWT and DSST means and SDs match Table 1 at its printed precision.\n\"\"\")\n\ncode(r\"\"\"\nyoung_c = sorted(i for i in info[info.group == \"young\"].index if i != 300)\nold_c = sorted(info[info.group == \"old\"].index)\nry = bw.reconstruct_sample(info, \"young\", young_c)\nro = bw.reconstruct_sample(info, \"old\", old_c)\ncols = [\"excluded\", \"distance\", \"n\", \"age_mean\", \"age_sd\", \"male\", \"female\", \"mwt_mean\", \"mwt_sd\", \"mwt_n\", \"dsst_mean\", \"dsst_sd\"]\nprint(\"Younger, best five of\", len(ry)); print(ry[cols].head(5).round(2).to_string(index=False))\nprint(\"\\nOlder, best five of\", len(ro)); print(ro[cols].head(5).round(2).to_string(index=False))\nprint(\"\\nExact matches (distance 0): younger\", ry[ry.distance == 0].excluded.tolist(), \"; older\", ro[ro.distance == 0].excluded.tolist())\nexcluded = tuple(ry.excluded[0]) + tuple(ro.excluded[0])\nrecon = [i for i in young_c + old_c if i not in excluded]\navailable = young_c + old_c\nprint(\"Reconstructed sample:\", len([i for i in recon if i < 350]), \"younger and\", len([i for i in recon if i >= 350]),\n      \"older; excluded\", excluded)\n\"\"\", tags=[\"finding-exclusions-undocumented\"])\n\nmd(\"\"\"\nOne combination matches all six printed statistics in both groups: dropping younger 305 and older\n357 and 370. It is the only exact match among 27 and 300 combinations. With them dropped, the\nyounger group has 13 men and 13 women, as Table 1 says, but the older group has 14 men and 9 women\nwhere Table 1 prints 9 and 14 (below). The analyses below use this sample, as an assumption (the\npaper does not name its exclusions); every analysis is also shown on all participants with\nbehaviour (27 younger without 300, 25 older) as the second reading. Because the reconstruction uses\nTable 1's means, the claims `sample` and the means of `cognitive-tests` hold for it by\nconstruction; the t values of `cognitive-tests` were not used to choose it.\n\"\"\")\n\ncode(r\"\"\"\ns = info.loc[recon]\nprint(\"Older adults in the reconstructed sample by sex (E-Prime `Sex`):\", s[s.group == \"old\"].sex.value_counts().to_dict(),\n      \"; Table 1 prints male/female 9/14\")\nprint(\"All 25 older adults with behaviour:\", info[info.group == \"old\"].sex.value_counts().to_dict())\n# the demographic questionnaire's Gender codes agree with E-Prime's Sex\nd = demo.rename(columns={\"CO01_01\": \"subject\"}).drop_duplicates(\"subject\", keep=False).set_index(\"subject\")\nboth = info.join(d[[\"Gender\"]], how=\"inner\")\nprint(\"E-Prime Sex against questionnaire Gender code (participants with one questionnaire row):\")\nprint(pd.crosstab(both.sex, both.Gender).to_string())\n\"\"\", tags=[\"finding-older-sex-reversed\"])\n\nmd(\"\"\"\nThe older group's sex counts are reversed with respect to Table 1: no choice of two older\nexclusions can give 14 women, as only 10 of the 25 are recorded as female. The questionnaire's\n`Gender` code agrees with E-Prime's `Sex` (code 1 with female, 2 with male), so the two files agree\nwith each other and disagree with the paper.\n\"\"\")\n\nmd(\"### The demographic questionnaire\")\n\ncode(r\"\"\"\ncodes = demo[\"CO01_01\"]\nprint(\"Rows:\", len(demo), \"; participant codes appearing twice:\", codes[codes.duplicated()].tolist())\nprint(\"Codes not used by any other file:\", sorted(set(codes) - set(info.index) - set(cov.Subject) - set(eeg.subject)))\nprint(\"Participants of the other files with no row:\", sorted((set(info.index) | set(eeg.subject)) - set(codes)))\nprint(\"Gender codes:\", demo.Gender.value_counts().to_dict(), \"; participant with code 3:\",\n      demo[demo.Gender == 3].CO01_01.tolist(), \"(E-Prime Sex:\", info.loc[305, \"sex\"], \")\")\nprint(demo[demo.CO01_01.isin([357, 300])][[\"CASE\", \"CO01_01\", \"Gender\", \"Age\"]].to_string(index=False))\n\"\"\", tags=[\"finding-demographics-ids\"])\n\nmd(\"\"\"\nThe questionnaire names participants by a typed code (`CO01_01`) with errors: 300 and 357 appear\ntwice (357 with ages 66 and 69), 123, 168 and 999 belong to no participant, and 368 and 375 have no\nrow (168, a 67-year-old man, is probably 368, and the second 357, aged 69, probably 375). Its 126\ncolumns (questionnaire items, `SD13` to `SD29`, `Gender` coded 1 to 3) have no codebook. It is not\nused for any claim.\n\"\"\")\n\nmd(\"### Feedback valence in the trial table\")\n\ncode(r\"\"\"\nprint(pd.crosstab([t.fbvalidity, t.acc.rename(\"correct\")], t.fbvalence).to_string())\n\"\"\", tags=[\"finding-fbvalence-not-shown\"])\n\nmd(\"\"\"\n`fbvalence` is \"positive\" on every valid trial and \"negative\" on every invalid one, whether the\nresponse was correct or not, so it does not hold the valence of the feedback shown. The shown\nvalence can be derived (correct and valid, or incorrect and invalid, give positive feedback), but\nno column records it, nor the feedback's onset. This bears only on the EEG claims, which are\nblocked.\n\"\"\")\n\nmd(\"\"\"\n### Variables used\n\nAccuracy is the fraction of correct responses per participant, feedback condition and block, on\ntrials with RT >= 100 ms (reading O5 (a), timeouts excluded) or with timeouts counted as errors (O5\n(b)); reaction time is the mean RT of correct trials with RT >= 100 ms (Methods, Data analysis,\nparagraph 1).\n\"\"\")\n\ncode(r\"\"\"\ncm = {(name, mode): bw.cell_means(trials[trials.subject.isin(ids)], mode)\n      for name, ids in ((\"reconstructed\", recon), (\"available\", available)) for mode in (\"exclude\", \"incorrect\")}\nx = cm[(\"reconstructed\", \"exclude\")]\nprint(\"Cells per participant (condition x block):\", x.groupby(\"subject\").size().value_counts().to_dict(),\n      \"; missing values:\", int(x.isna().sum().sum()))\nprint(\"Accuracy range:\", round(x.acc.min(), 3), \"to\", round(x.acc.max(), 3), \"; RT range (ms):\",\n      round(x.rt.min(), 1), \"to\", round(x.rt.max(), 1))\nkept = trials[trials.subject.isin(recon)]\nprint(\"Trials dropped by RT < 100 ms in the reconstructed sample:\", int((kept.rt < 100).sum()), \"of\", len(kept),\n      f\"({(kept.rt < 100).mean():.1%}), of which timeouts\", int(kept.timeout.sum()))\nprint(\"\\nMeans by group, condition and block (reconstructed sample, O5 (a)):\")\nprint(x.groupby([\"group\", \"condition\", \"block\"])[[\"acc\", \"rt\"]].mean().unstack(\"block\").round(3).to_string())\n\"\"\", tags=[\"sanity\"])\n\n\ndef anova_cell(claim, dv, effects, extra=\"\"):\n    code(rf\"\"\"\nrows = []\nfor (name, mode), d in cm.items():\n    if \"{dv}\" == \"rt\" and mode == \"incorrect\":\n        continue  # timeouts never enter reaction times\n    for ss in (3, 2):\n        a = bw.mixed_anova(d, \"{dv}\", \"subject\", \"group\", [\"condition\", \"block\"], ss_type=ss).set_index(\"effect\")\n        for e in {effects!r}:\n            r = a.loc[e]\n            rows.append(dict(sample=name, O5=mode if \"{dv}\" == \"acc\" else \"-\", O3=\"III\" if ss == 3 else \"II\", effect=e,\n                             df=f\"{{r.df1}}, {{r.df2}}\", F=r.F, p=r.p, eps=r.eps, p_mauchly=r.p_mauchly,\n                             p_O4a=r.p_O4a, p_O4b=r.p_O4b, pes=r.pes))\nres_{claim.replace('-', '_')} = pd.DataFrame(rows)\nprint(res_{claim.replace('-', '_')}.round(4).to_string(index=False))\n{extra}\n\"\"\", tags=[f\"claim:{claim}\"])\n\n\nmd(\"\"\"\n## sample\n\n> The final sample is 26 younger adults (mean age 22.6, SD 2.7; 13 male, 13 female) and 23 older\n> adults (mean age 71.6, SD 3.6; 9 male, 14 female).\n\"\"\")\n\ncode(r\"\"\"\nfor label, ids in ((\"reconstructed\", recon), (\"available\", available)):\n    for g in (\"young\", \"old\"):\n        s = bw.sample_summary(info, [i for i in ids if info.loc[i, \"group\"] == g])\n        print(f\"{label:13s} {g:5s} n={s['n']}, age {s['age_mean']:.2f} (SD {s['age_sd']:.2f}), male {s['male']}, female {s['female']}\")\nprint(\"Expected: younger 26, 22.6 +/- 2.26; older 23, 71.6 +/- 7.16 (or 71.9)\")\n\"\"\", tags=[\"claim:sample\"])\n\nmd(\"\"\"\n**Result: reproduced on the reconstructed sample, which was chosen to match Table 1.** It has 26\nyounger adults aged 22.58 (SD 2.67) and 23 older adults aged 71.57 (SD 3.60), so the counts match\nand the ages are within tolerance, by construction. All participants with behaviour give 27 and 25,\nwhich fail the counts. The younger sex counts (13 and 13) match, the older ones are reversed (14\nmale and 9 female against 9 and 14).\n\"\"\")\n\nmd(\"\"\"\n## cognitive-tests\n\n> Younger adults score higher than older adults on the DSST (60.7 against 41.5), and older adults\n> higher on the MWT-B (27.6 against 20).\n\"\"\")\n\ncode(r\"\"\"\nfor label, ids in ((\"reconstructed\", recon), (\"available\", available)):\n    s = info.loc[ids]\n    for v, name in ((\"dsst\", \"DSST\"), (\"mwt\", \"MWT-B\")):\n        a, b = s[s.group == \"old\"][v].dropna(), s[s.group == \"young\"][v].dropna()\n        r = bw.student(a, b)\n        print(f\"{label:13s} {name:5s} older {a.mean():.2f} (n {len(a)}), younger {b.mean():.2f} (n {len(b)}); \"\n              f\"Student t({r['df']}) = {r['t']:.2f}, p = {r['p']:.2g}\")\nprint(\"Expected: DSST t -6.76 +/- 0.676, older 41.5, younger 60.7; MWT-B t 8.39 +/- 0.839, older 27.6, younger 20\")\n\"\"\", tags=[\"claim:cognitive-tests\"])\n\nmd(\"\"\"\n**Result: reproduced.** On the reconstructed sample the DSST gives older 41.48 against younger\n60.69, t(47) = -6.76, and the MWT-B older 27.59 against 20.04, t(46) = 8.39 (one older score is\n\"-\" in the covariates), both p < 1e-7 and equal to the printed values. The means match by\nconstruction; the t values and df were not used to choose the sample, and confirm it. On all\navailable participants the tests are also significant in the same direction.\n\"\"\")\n\nmd(\"\"\"\n## acc-learning-block\n\n> Accuracy increases over the four learning blocks (main effect of Learning Block).\n\"\"\")\nanova_cell(\"acc-learning-block\", \"acc\", [\"block\"], extra=r\"\"\"\nprint(\"\\nAccuracy by block (reconstructed, O5 (a)):\", cm[(\"reconstructed\", \"exclude\")].groupby(\"block\").acc.mean().round(3).to_dict())\nprint(\"Expected F 169.36 +/- 16.94 (152.42 to 186.30)\")\n\"\"\")\nmd(\"\"\"\n**Result: reproduced.** On the reconstructed sample with timeouts excluded, F(3, 141) = 180.5 (type\nIII) or 183.3 (type II), p < 0.001 under either O4 reading (Mauchly p < 0.001, epsilon 0.73), with\naccuracy rising from 0.70 in LB1 to 0.91 in LB4; within tolerance. Counting timeouts as errors gives\nF = 210.4 and 212.8, outside it, and all available participants give 192.2 to 225.7.\n\"\"\")\n\nmd(\"\"\"\n## acc-feedback-condition\n\n> Accuracy is higher after strong than after weak emotional feedback.\n\"\"\")\nanova_cell(\"acc-feedback-condition\", \"acc\", [\"condition\"], extra=r\"\"\"\nprint(\"\\nAccuracy by condition (reconstructed, O5 (a)):\", cm[(\"reconstructed\", \"exclude\")].groupby(\"condition\").acc.mean().round(3).to_dict())\nprint(\"Expected F 75.32 +/- 7.53 (67.79 to 82.85)\")\n\"\"\")\nmd(\"\"\"\n**Result: reproduced.** F(1, 47) = 78.3 (type III) or 73.7 (type II), p < 0.001, strong 0.873\nagainst weak 0.793, within tolerance under O5 (a); counting timeouts as errors gives 97.2 and 91.8.\nOn all available participants, 79.2 and 82.4 under O5 (a).\n\"\"\")\n\nmd(\"\"\"\n## acc-age-interactions\n\n> Younger adults are more accurate than older adults, and the age difference depends on feedback\n> condition and, jointly, on feedback condition and learning block.\n\"\"\")\nanova_cell(\"acc-age-interactions\", \"acc\", [\"group\", \"group x condition\", \"group x condition x block\"], extra=r\"\"\"\nx = cm[(\"reconstructed\", \"exclude\")]\nprint(\"\\nAccuracy by group (reconstructed, O5 (a)):\", x.groupby(\"group\").acc.mean().round(3).to_dict())\nprint(\"Expected: Age 19.88 +/- 1.99; Age x Condition 21.32 +/- 2.13; Age x Block x Condition 5.14 +/- 0.51 (4.63 to 5.65)\")\n\"\"\")\nmd(\"\"\"\n**Result: partially reproduced.** All three effects are significant with younger adults more\naccurate (0.893 against 0.765). On the reconstructed sample with timeouts excluded, Age F(1, 47) =\n18.36 and Age x Feedback Condition F = 21.00 are within tolerance, but Age x Learning Block x\nFeedback Condition is F(3, 141) = 4.20 (p = 0.007, 0.008 corrected), below the tolerance of 4.63 to\n5.65. No reading brings it in: 3.85 with timeouts as errors, 3.47 and 3.07 on all available\nparticipants.\n\"\"\")\n\nmd(\"\"\"\n## acc-blocks-within-groups\n\n> In each age group and feedback condition, accuracy rises significantly from LB1 to LB2 and from\n> LB2 to LB3, and does not change from LB3 to LB4.\n\"\"\")\ncode(r\"\"\"\nexpected = {(\"young\", \"strong\", 1): -8.94, (\"young\", \"strong\", 2): -2.97, (\"young\", \"weak\", 1): -10.20,\n            (\"young\", \"weak\", 2): -3.82, (\"old\", \"strong\", 1): -10.02, (\"old\", \"strong\", 2): -2.30,\n            (\"old\", \"weak\", 1): -2.20, (\"old\", \"weak\", 2): -2.28}\nrows = []\nfor (name, mode), d in cm.items():\n    for g in (\"young\", \"old\"):\n        for c in (\"strong\", \"weak\"):\n            w = d[(d.group == g) & (d.condition == c)].pivot(index=\"subject\", columns=\"block\", values=\"acc\")\n            for b in (1, 2, 3):\n                r = bw.paired(w[b], w[b + 1])\n                e = expected.get((g, c, b))\n                rows.append(dict(sample=name, O5=mode, group=g, condition=c, step=f\"LB{b}-LB{b+1}\", t=r[\"t\"], df=r[\"df\"],\n                                 p=r[\"p\"], p_bonf3=min(1, 3 * r[\"p\"]), d=r[\"d\"], expected=e,\n                                 within_tol=(abs(r[\"t\"] - e) <= round(abs(e) * 0.1, 2)) if e is not None else None))\nacc_blocks = pd.DataFrame(rows)\nprint(acc_blocks.round(4).to_string(index=False))\nfor (name, mode), g in acc_blocks.groupby([\"sample\", \"O5\"]):\n    inc = g[g.step != \"LB3-LB4\"]; flat = g[g.step == \"LB3-LB4\"]\n    print(f\"{name} {mode}: increases significant (uncorrected) {int(((inc.p < 0.05) & (inc.t < 0)).sum())}/8, \"\n          f\"(Bonferroni x3) {int(((inc.p_bonf3 < 0.05) & (inc.t < 0)).sum())}/8; LB3-LB4 not significant \"\n          f\"{int((flat.p >= 0.05).sum())}/4; t within tolerance {int(inc.within_tol.sum())}/8\")\n\"\"\", tags=[\"claim:acc-blocks-within-groups\"])\nmd(\"\"\"\n**Result: reproduced.** On the reconstructed sample with timeouts excluded, all eight LB1-LB2 and\nLB2-LB3 increases are significant (uncorrected, as printed) and none of the four LB3-LB4 steps is\n(p 0.20 to 0.84). Five of the eight t values are within tolerance: younger strong LB2-LB3 is -3.31\n(paper -2.97), older strong LB1-LB2 -8.87 (paper -10.02) and older weak LB1-LB2 -2.40 (paper\n-2.20) are outside. With Bonferroni over three steps (O2 (b)) the older weak increases (p 0.025 and\n0.030) fail, as the claims file anticipated.\n\"\"\")\n\nmd(\"\"\"\n## acc-age-by-block\n\n> After strong emotional feedback younger adults are more accurate than older adults only in LB1;\n> after weak emotional feedback younger adults are more accurate in all four blocks.\n\"\"\")\ncode(r\"\"\"\nexpected = {(\"strong\", 1): -2.88, (\"weak\", 1): -3.84, (\"weak\", 2): -5.17, (\"weak\", 3): -4.74, (\"weak\", 4): -4.81}\nrows = []\nfor (name, mode), d in cm.items():\n    for c in (\"strong\", \"weak\"):\n        for b in (1, 2, 3, 4):\n            x = d[(d.condition == c) & (d.block == b)]\n            r = bw.welch(x[x.group == \"old\"].acc, x[x.group == \"young\"].acc)\n            e = expected.get((c, b))\n            rows.append(dict(sample=name, O5=mode, condition=c, block=b, t=r[\"t\"], df=r[\"df\"], p=r[\"p\"],\n                             p_bonf4=min(1, 4 * r[\"p\"]), p_bonf8=min(1, 8 * r[\"p\"]), d=r[\"d\"], expected=e,\n                             within_tol=(abs(r[\"t\"] - e) <= round(abs(e) * 0.1, 2)) if e is not None else None))\nacc_age = pd.DataFrame(rows)\nprint(acc_age.round(4).to_string(index=False))\nfor (name, mode), g in acc_age.groupby([\"sample\", \"O5\"]):\n    for pc in (\"p\", \"p_bonf4\", \"p_bonf8\"):\n        stated = g[g.expected.notna()]; nulls = g[g.expected.isna()]\n        ok = int(((stated[pc] < 0.05) & (stated.t < 0)).sum()) + int((nulls[pc] >= 0.05).sum())\n        print(f\"{name} {mode} {pc}: stated differences significant {int(((stated[pc] < 0.05) & (stated.t < 0)).sum())}/5, \"\n              f\"strong LB2-LB4 not significant {int((nulls[pc] >= 0.05).sum())}/3, total {ok}/8; t within tolerance {int(stated.within_tol.sum())}/5\")\n\"\"\", tags=[\"claim:acc-age-by-block\"])\nmd(\"\"\"\n**Result: partially reproduced.** On the reconstructed sample with timeouts excluded and uncorrected\np (as printed), younger adults are more accurate after weak feedback in all four blocks (t -3.77 to\n-4.99, all within tolerance) and after strong feedback in LB1 (t(44.4) = -2.52, p = 0.015, outside\nthe tolerance of -2.88 +/- 0.29). Of the strong LB2 to LB4 differences, LB3 (p = 0.056) and LB4\n(p = 0.086) are not significant but LB2 is (t(41.3) = -2.08, p = 0.044): 7 of the 8 parts hold. With\nBonferroni over four blocks LB2 is no longer significant, but the strong LB1 difference (p = 0.06)\nthen fails as well.\n\"\"\")\n\nmd(\"\"\"\n## rt-age\n\n> Younger adults respond faster than older adults.\n\"\"\")\nanova_cell(\"rt-age\", \"rt\", [\"group\"], extra=r\"\"\"\nprint(\"\\nMean correct RT by group (ms):\", cm[(\"reconstructed\", \"exclude\")].groupby(\"group\").rt.mean().round(1).to_dict())\nprint(\"Expected F 46.68 +/- 4.67\")\n\"\"\")\nmd(\"\"\"\n**Result: reproduced.** F(1, 47) = 46.47, p < 0.001, with younger adults at 399.5 ms and older at\n498.1 ms; within tolerance. All available participants give 50.89, also within tolerance.\n\"\"\")\n\nmd(\"\"\"\n## rt-learning-block\n\n> Reaction times decrease from LB1 to LB4, with each adjacent step significant.\n\"\"\")\nanova_cell(\"rt-learning-block\", \"rt\", [\"block\"], extra=r\"\"\"\nexpected = {1: 7.79, 2: 5.11, 3: 2.23}\nrows = []\nfor name in (\"reconstructed\", \"available\"):\n    d = cm[(name, \"exclude\")]\n    for reading, idx in ((\"O1 (a) rows per participant and condition\", [\"subject\", \"condition\"]), (\"O1 (b) participant means\", [\"subject\"])):\n        w = d.pivot_table(index=idx, columns=\"block\", values=\"rt\")\n        for b in (1, 2, 3):\n            r = bw.paired(w[b], w[b + 1])\n            rows.append(dict(sample=name, O1=reading, step=f\"LB{b}-LB{b+1}\", t=r[\"t\"], df=r[\"df\"], p=r[\"p\"],\n                             p_bonf3=min(1, 3 * r[\"p\"]), d=r[\"d\"], expected=expected[b],\n                             within_tol=abs(r[\"t\"] - expected[b]) <= round(expected[b] * 0.1, 2)))\nrt_steps = pd.DataFrame(rows)\nprint(rt_steps.round(4).to_string(index=False))\nprint(\"\\nMean correct RT by block (reconstructed):\", cm[(\"reconstructed\", \"exclude\")].groupby(\"block\").rt.mean().round(1).to_dict())\nprint(\"Expected F 42.07 +/- 4.21 (37.86 to 46.28)\")\n\"\"\")\nmd(\"\"\"\n**Result: partially reproduced.** The Learning Block effect is F(3, 141) = 45.49 (type III) or 45.42\n(type II), p < 0.001, within tolerance, with mean correct RT falling from 482.8 to 424.5 ms. Under\nO1 (a) (df 97) LB1-LB2 (t = 8.21) and LB2-LB3 (t = 5.42) are significant and within tolerance, but\nLB3-LB4 is not significant (t = 1.85, p = 0.067; paper 2.23, p = 0.028). It fails under every\nreading and both samples (p 0.067 to 0.111), which the criterion calls partially reproduced.\n\"\"\")\n\nmd(\"\"\"\n## rt-feedback-condition\n\n> Reaction times are faster after strong than weak emotional feedback in both age groups, with a\n> larger effect in older adults (Age x Feedback Condition interaction).\n\"\"\")\nanova_cell(\"rt-feedback-condition\", \"rt\", [\"condition\", \"group x condition\"], extra=r\"\"\"\nexpected = {\"old\": -8.58, \"young\": -6.63}\nrows = []\nfor name in (\"reconstructed\", \"available\"):\n    d = cm[(name, \"exclude\")]\n    for g in (\"old\", \"young\"):\n        for reading, idx in ((\"O1 (a) rows per participant and block\", [\"subject\", \"block\"]), (\"O1 (b) participant means\", [\"subject\"])):\n            w = d[d.group == g].pivot_table(index=idx, columns=\"condition\", values=\"rt\")\n            r = bw.paired(w.strong, w.weak)\n            rows.append(dict(sample=name, O1=reading, group=g, t=r[\"t\"], df=r[\"df\"], p=r[\"p\"], p_bonf2=min(1, 2 * r[\"p\"]),\n                             d=r[\"d\"], expected=expected[g], within_tol=abs(r[\"t\"] - expected[g]) <= round(abs(expected[g]) * 0.1, 2)))\nrt_cond = pd.DataFrame(rows)\nprint(rt_cond.round(4).to_string(index=False))\nprint(\"\\nMean correct RT by group and condition (reconstructed):\")\nprint(cm[(\"reconstructed\", \"exclude\")].groupby([\"group\", \"condition\"]).rt.mean().round(1).unstack().to_string())\nprint(\"Expected: Condition F 64.95 +/- 6.50; Age x Condition F 10.88 +/- 1.09 (9.79 to 11.97); t older -8.58 +/- 0.86; t younger -6.63 +/- 0.66\")\n\"\"\")\nmd(\"\"\"\n**Result: partially reproduced.** Both ANOVA effects are significant: Feedback Condition F(1, 47) =\n70.38 (type III, within tolerance; 66.90 type II) and Age x Feedback Condition F = 13.57 (p < 0.001),\nabove the tolerance of 9.79 to 11.97. Both groups respond faster after strong feedback (older t(91)\n= -9.49, d = -0.99; younger t(103) = -6.76, d = -0.66), with the larger effect in older adults; the\nyounger t is within tolerance and the older one just outside (-9.49 against -8.58 +/- 0.86). The\npattern holds, but two of the four values are outside tolerance.\n\"\"\")\n\nmd(\"\"\"\n## EEG claims (blocked)\n\nfrn-age, frn-no-condition-effects, frn-halves-anova, frn-halves-age-differences, frn-halves-older,\nfrn-halves-younger, p3b-age, p3b-omnibus-effects, p3b-age-by-valence-and-condition, p3b-younger and\np3b-older all need feedback-locked epochs at FCz, Fz, Cz and Pz. The project's `.eeg` files have no\n`.vhdr` header (channel names, order, format and scale) and no `.vmrk` marker file (the feedback\nonsets), and no other file of the project ties E-Prime's trial times to the EEG samples (cell\n`finding-eeg-no-header-markers`). No epoch can be cut, so none of these claims is tested.\n\"\"\")\n\nmd(\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| sample | reproduced, on the reconstructed sample (assumption) |\n| cognitive-tests | reproduced (assumption: reconstructed sample) |\n| acc-learning-block | reproduced (assumption: reconstructed sample) |\n| acc-feedback-condition | reproduced (assumption: reconstructed sample) |\n| acc-age-interactions | partially reproduced: the three-way F is 4.20 against 5.14 |\n| acc-blocks-within-groups | reproduced (assumption: reconstructed sample) |\n| acc-age-by-block | partially reproduced: strong LB2 also differs (p = 0.044) |\n| rt-age | reproduced |\n| rt-learning-block | partially reproduced: LB3-LB4 not significant (p = 0.067) |\n| rt-feedback-condition | partially reproduced: Age x Condition F 13.57 against 10.88 |\n| 11 FRN and P3b claims | blocked: no EEG header or markers |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The paper's exclusions are not in the dataset; the\nsample used is the unique one whose Table 1 statistics match (younger 305, older 357 and 370\ndropped, beside 300, 359 and 367, which lack data), and all available participants are shown as\nthe second reading. The ANOVAs are computed in Python with the univariate split-plot approach of\nR's afex (type III) and ez (type II), not with the paper's R code, which is not published.\n\"strong\" and \"weak\" are read from the condition names \"emotional\" and \"neutral_scr\".\n\n**What was found about the dataset.** The EEG files lack their BrainVision header and marker files,\nso the EEG cannot be read as recorded or epoched (the paper's ERP results cannot be tested). The\nexcluded participants are not recorded. The older group's sex counts in the files are reversed\nagainst Table 1. The demographic questionnaire has duplicated, mistyped and missing participant\ncodes and no codebook. `fbvalence` holds the valence for a correct response, not the feedback\nshown.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"Total run time {time.time() - started:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}\nnbf.write(nb, \"entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/make_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && uv pip install -q nbconvert ipykernel 2>&1|tail -1; python make_nb.py && cd entries/braunwarth-2026 && time jupyter nbconvert --to notebook --execute reproduce_braunwarth_2026.ipynb --output $TMPDIR/out.ipynb --ExecutePreprocessor.timeout=1200 2>&1 | tail -5
```

```
[NbConvertApp] Converting notebook reproduce_braunwarth_2026.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 91862 bytes to /tmp/claude-1001/out.ipynb

real	0m24.273s
user	0m8.122s
sys	0m0.741s
```

**Agent**

The notebook runs in about 25 s. Next I'm checking every printed output against the conclusions I drafted.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read('out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code': continue
    print(f'#### cell {i} tags={c.metadata.get("tags")}')
    for o in c.outputs:
        if 'text' in o: print(o['text'][:6000])
        elif o.get('output_type')=='error': print('ERROR',o['ename'],o['evalue'])
        elif 'data' in o: print(str(o['data'].get('text/plain'))[:3000])
EOF
```

```
#### cell 1 tags=None
OSF:qm37x at 2026-11-06T15:26:42.128973; read 40112 behavioural rows, 38160 learning trials, 53 participants in 9 s

#### cell 3 tags=['sanity']
Files by folder and extension (live OSF listing):
                                         files    GB
provider   folder                  ext              
osfstorage Behavioral_data         csv       2  0.01
           Covariates              xlsx      2  0.00
           Demographic_Data        xlsx      1  0.00
           EEG_data/Older_Adults   eeg      26  4.47
           EEG_data/Younger_adults eeg      27  4.53

Versions present: {1: 58}
Files read here whose live current version and SHA-256 equal the pinned ones: 6 of 6

#### cell 6 tags=['sanity']
young: behaviour 28, covariates 28, EEG 27; participants missing from some file:
     behaviour  covariates    EEG
300       True        True  False
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
rep=[
("t within tolerance {int(inc.within_tol.sum())}/8", "t within tolerance {int(inc.within_tol.astype(bool).sum())}/8"),
("t within tolerance {int(stated.within_tol.sum())}/5", "t within tolerance {int(stated.within_tol.astype(bool).sum())}/5"),
("recording of participant 301 about 41.7 minutes long, longer than the 37 minutes the E-Prime log\nspans",
 "recording of participant 301 about 41.7 minutes long, longer than the 36.3 minutes the E-Prime log\nspans"),
("accuracy rising from 0.70 in LB1 to 0.91 in LB4; within tolerance.", "accuracy rising from 0.691 in LB1 to 0.846 in LB4; within tolerance."),
("strong 0.873\nagainst weak 0.793", "strong 0.849\nagainst weak 0.735"),
("accurate (0.893 against 0.765)", "accurate (0.847 against 0.729)"),
("with younger adults at 399.5 ms and older at\n498.1 ms", "with younger adults at 448.6 ms and older at\n547.2 ms"),
("with mean correct RT falling from 482.8 to 424.5 ms", "with mean correct RT falling from 523.6 to 477.5 ms"),
("""(p 0.20 to 0.84). Five of the eight t values are within tolerance: younger strong LB2-LB3 is -3.31
(paper -2.97), older strong LB1-LB2 -8.87 (paper -10.02) and older weak LB1-LB2 -2.40 (paper
-2.20) are outside.""", """(p 0.20 to 0.84). Four of the eight t values are within tolerance; younger strong LB2-LB3 (-3.31,
paper -2.97), younger weak LB1-LB2 (-9.08, paper -10.20), older strong LB1-LB2 (-8.87, paper -10.02)
and older strong LB2-LB3 (-3.27, paper -2.30) are outside. The criterion judges the pattern of
significance, which holds; the same pattern holds on all available participants and with timeouts
counted as errors."""),
("""Bonferroni over four blocks LB2 is no longer significant, but the strong LB1 difference (p = 0.06)
then fails as well.""", """Bonferroni over four blocks LB2 is no longer significant, but the strong LB1 difference (p = 0.06)
then fails as well; the criterion judges the absence part at the uncorrected p, as printed. Under
the other readings more parts fail: 5 of 8 hold with timeouts counted as errors, and 5 of 8 on all
available participants, where strong LB2 to LB4 all differ (p 0.022 to 0.049). The outcome
therefore rests on the reconstructed sample and on O5 (a). Four of the five stated t values are
within tolerance (all but strong LB1)."""),
("""It fails under every
reading and both samples (p 0.067 to 0.111), which the criterion calls partially reproduced.""",
"""On the
reconstructed sample it fails under both O1 readings (p 0.067 and 0.111), which the criterion calls
partially reproduced. On all available participants (df 103, not the paper's 97) LB3-LB4 gives
t = 2.24, p = 0.028, as printed, but there the Learning Block F (49.99) and LB1-LB2 t (8.74) are
outside tolerance, so no reading reproduces the claim in full."""),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "acc-learning-block\*\*\|Result: reproduced.\*\* On the reconstructed sample with timeouts excluded, F" make_nb.py | head
```

```
439:**Result: reproduced.** On the reconstructed sample with timeouts excluded, F(3, 141) = 180.5 (type
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
rep=[
("F = 210.4 and 212.8, outside it, and all available participants give 192.2 to 225.7.",
 "F = 210.4 and 212.8, outside it, and all available participants give 192.2 to 225.7, also outside.\nThe F is within tolerance only on the reconstructed sample with timeouts excluded, so the outcome\nrests on that sample and on O5 (a); the effect itself is significant under every reading."),
("""| sample | reproduced, on the reconstructed sample (assumption) |
| cognitive-tests | reproduced (assumption: reconstructed sample) |
| acc-learning-block | reproduced (assumption: reconstructed sample) |
| acc-feedback-condition | reproduced (assumption: reconstructed sample) |
| acc-age-interactions | partially reproduced: the three-way F is 4.20 against 5.14 |
| acc-blocks-within-groups | reproduced (assumption: reconstructed sample) |
| acc-age-by-block | partially reproduced: strong LB2 also differs (p = 0.044) |""",
"""| sample | reproduced, resting on the reconstructed sample |
| cognitive-tests | reproduced on both samples |
| acc-learning-block | reproduced, resting on the reconstructed sample and O5 (a) |
| acc-feedback-condition | reproduced on both samples |
| acc-age-interactions | partially reproduced: the three-way F is 4.20 against 5.14 |
| acc-blocks-within-groups | reproduced on both samples |
| acc-age-by-block | partially reproduced, resting on the reconstructed sample and O5 (a): strong LB2 also differs (p = 0.044) |"""),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open(p,'w').write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python make_nb.py && cd entries/braunwarth-2026 && jupyter nbconvert --to notebook --execute reproduce_braunwarth_2026.ipynb --output $TMPDIR/out.ipynb 2>&1 | tail -1; cd $TMPDIR; python - <<'EOF'
import nbformat
nb=nbformat.read('out.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code':
        for o in c.outputs:
            t=o.get('text','')
            for l in t.splitlines():
                if 'within tolerance' in l or 'span' in l: print(l)
EOF
date -u
```

```
[NbConvertApp] Writing 93226 bytes to /tmp/claude-1001/out.ipynb
E-Prime: 301's learning trials span 36.3 min from first to last object onset
available exclude: increases significant (uncorrected) 8/8, (Bonferroni x3) 7/8; LB3-LB4 not significant 4/4; t within tolerance 3/8
available incorrect: increases significant (uncorrected) 8/8, (Bonferroni x3) 8/8; LB3-LB4 not significant 4/4; t within tolerance 1/8
reconstructed exclude: increases significant (uncorrected) 8/8, (Bonferroni x3) 6/8; LB3-LB4 not significant 4/4; t within tolerance 4/8
reconstructed incorrect: increases significant (uncorrected) 8/8, (Bonferroni x3) 6/8; LB3-LB4 not significant 4/4; t within tolerance 4/8
available exclude p: stated differences significant 5/5, strong LB2-LB4 not significant 0/3, total 5/8; t within tolerance 4/5
available exclude p_bonf4: stated differences significant 4/5, strong LB2-LB4 not significant 3/3, total 7/8; t within tolerance 4/5
available exclude p_bonf8: stated differences significant 4/5, strong LB2-LB4 not significant 3/3, total 7/8; t within tolerance 4/5
available incorrect p: stated differences significant 5/5, strong LB2-LB4 not significant 0/3, total 5/8; t within tolerance 0/5
available incorrect p_bonf4: stated differences significant 5/5, strong LB2-LB4 not significant 1/3, total 6/8; t within tolerance 0/5
available incorrect p_bonf8: stated differences significant 5/5, strong LB2-LB4 not significant 1/3, total 6/8; t within tolerance 0/5
reconstructed exclude p: stated differences significant 5/5, strong LB2-LB4 not significant 2/3, total 7/8; t within tolerance 4/5
reconstructed exclude p_bonf4: stated differences significant 4/5, strong LB2-LB4 not significant 3/3, total 7/8; t within tolerance 4/5
reconstructed exclude p_bonf8: stated differences significant 4/5, strong LB2-LB4 not significant 3/3, total 7/8; t within tolerance 4/5
reconstructed incorrect p: stated differences significant 5/5, strong LB2-LB4 not significant 0/3, total 5/8; t withi
[... 4 more lines not kept]
```

**Agent**

Tallies are now right. Writing `entry.yaml`, `requirements.in` and the README, then lock and run.

**Agent calls Bash**

```bash
cd entries/braunwarth-2026 && printf 'aiohttp\nfsspec\nnumpy\nopenpyxl\npandas\nscipy\n' > requirements.in && cat > entry.yaml <<'EOF'
schema_version: 1
name: braunwarth-2026
type: reproduction
title: Age differences in learning from socio-emotional feedback (Braunwarth & Ferdinand 2026)
description: Tests the findings of Braunwarth and Ferdinand (2026) on OSF project qm37x, which holds
  the E-Prime logs of a probabilistic learning task with strong and weak emotional face feedback in
  younger and older adults, their cognitive test scores, and raw EEG. It reconstructs the paper's
  sample, and runs the paper's mixed ANOVAs and follow-up t-tests on accuracy and reaction times.
  The ERP claims (FRN and P3b) cannot be tested, as the EEG files have no header or marker files.
license: Apache-2.0
notebooks:
- path: reproduce_braunwarth_2026.ipynb
  title: Reproducing Braunwarth & Ferdinand (2026) from OSF qm37x
  runtime_minutes: 1
helpers:
- braunwarth.py
related:
- id: osf:qm37x/2026-11-06T15:26:42.128973
  relation: uses_data
- id: doi:10.3389/fnagi.2026.1756618
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/braunwarth-2026 2>&1 | tail -3
```

```
wrote braunwarth-2026/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
ls schemas; python3 -c "
import json,yaml
" 2>/dev/null; grep -n "blocked_by\|\"assumed\"\|seed_sensitive\|missing_datasets\|\"measured\"" -A3 schemas/attempt*.json | head -60
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
88:    "missing_datasets": {
89-      "description": "Datasets the paper's claims rest on that this attempt could not use; claims that need one are blocked with dataset_missing.",
90-      "type": "array",
91-      "items": {
--
261:          "blocked_by": {
262-            "description": "Required when outcome is blocked.",
263-            "enum": [
264-              "data_missing",
--
286:          "measured": {
287-            "description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.",
288-            "oneOf": [
289-              {
--
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 240,420p schemas/attempt.schema.json
```

```
"items": {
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
              "not_reproduced",
              "blocked"
            ],
            "description": "Describes the result, not the method: whether the effect the claim states was found. Differences in method from the paper go in `deviations`."
[... 161 more lines not kept]
```

**Agent**

Now the attempt record.

**Agent calls Write**

```json
{
 "file_path": "attempts/braunwarth-2026-01.yaml",
 "content": "schema_version: 3\nid: braunwarth-2026-01\ndatasets:\n- archive: osf\n  id: qm37x\n  version: '2026-11-06T15:26:42.128973'\n  doi: 10.17605/osf.io/qm37x\n  relation: primary\npaper: doi:10.3389/fnagi.2026.1756618\ndate: '2026-12-21'\nentry: braunwarth-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50711870543\noutcomes:\n- claim: sample\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:sample\n  measured:\n  - 26\n  - 23\n  - 22.58\n  - 71.57\n  notes: The reconstructed sample has 26 younger adults aged 22.58 (SD 2.67) and 23 older adults\n    aged 71.57 (SD 3.60). It was chosen to match Table 1, so the counts and ages hold by\n    construction; what the data show is that one such subset exists, and only one (1 of 27 younger\n    and 1 of 300 older exclusion sets match all six printed statistics). All participants with\n    behaviour give 27 younger (22.56 years) and 25 older (71.24 years), which fail the counts. The\n    statement's sex counts hold for the younger group (13 and 13) and are reversed for the older\n    group (14 male and 9 female in the files against 9 and 14 in Table 1).\n  deviations:\n  - The excluded participants are not named in the paper or the dataset. Assumed that the final\n    sample is the one whose age, MWT and DSST means and SDs match Table 1 at its printed precision\n    (younger 305, older 357 and 370 dropped, besides 300, 359 and 367, which lack behaviour or\n    EEG). The match is unique, and the DSST and MWT-B t values of the paper, not used in choosing\n    it, come out equal on it. The paper's rule (more than 25% artifactual EEG trials, visual\n    impairment, task understanding) cannot be applied from the files.\n- claim: cognitive-tests\n  outcome: reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:cognitive-tests\n  measured:\n  - -6.76\n  - 8.39\n  - 41.48\n  - 60.69\n  - 27.59\n  - 20.04\n  notes: On the reconstructed sample DSST older 41.48 against younger 60.69, Student t(47) =\n    -6.76, p = 1.9e-08; MWT-B older 27.59 against 20.04, t(46) = 8.39, p = 7.9e-11 (participant\n    373's MWT is \"-\" in the covariates, which gives df 46). The means match by construction of the\n    sample; the t values and df were not used to choose it. On all available participants DSST\n    t(50) = -7.17 and MWT-B t(49) = 8.95, with every value within tolerance, so the outcome does not\n    rest on the reconstruction.\n  deviations:\n  - Run on the reconstructed sample (see sample) and on all available participants.\n- claim: acc-learning-block\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:acc-learning-block\n  measured: 180.51\n  notes: On the reconstructed sample with timeouts excluded, F(3, 141) = 180.51 (type III) or\n    183.28 (type II), p < 0.001 with or without the Greenhouse-Geisser correction (epsilon 0.73,\n    Mauchly p < 0.001); accuracy rises from 0.691 in LB1 to 0.846 in LB4. With timeouts counted\n    as errors F = 210.38 and 212.76, and on all available participants 192.24 to 225.73, all\n    outside the tolerance of 152.42 to 186.30. The effect is significant under every reading; F is\n    within tolerance only on the reconstructed sample with O5 (a).\n  deviations:\n  - Run on the reconstructed sample (see sample), an assumption on which the outcome rests.\n  - Timeouts have RT 0 in the files, so the paper's exclusion of trials with RT < 100 ms (Methods,\n    Data analysis, paragraph 1) removes them, which is reading O5 (a); reading (b) is shown.\n  - The ANOVA is the univariate split-plot ANOVA computed in Python (helper `mixed_anova`), checked\n    against pingouin's for one within factor; the paper's R code is not published.\n  - The condition values \"emotional\" and \"neutral_scr\" are read as strong and weak emotional\n    feedback; the dataset does not document them.\n- claim: acc-feedback-condition\n  outcome: reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:acc-feedback-condition\n  measured: 78.34\n  notes: F(1, 47) = 78.34 (type III) or 73.73 (type II), p < 0.001, strong 0.849 against weak\n    0.735, within tolerance. All available participants give 82.41 and 79.23, also within it.\n    Counting timeouts as errors gives 91.8 to 101.1, outside it.\n  deviations:\n  - The condition values \"emotional\" and \"neutral_scr\" are read as strong and weak emotional\n    feedback; the dataset does not document them.\n  - Run on the reconstructed sample and on all available participants; O5 (a) and (b) shown.\n- claim: acc-age-interactions\n  outcome: partially_reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:acc-age-interactions\n  measured:\n  - 18.36\n  - 21.0\n  - 4.2\n  notes: All three effects are significant, younger above older (0.847 against 0.729). Age\n    F(1, 47) = 18.36 and Age x Feedback Condition F = 21.00 are within tolerance; Age x Learning\n    Block x Feedback Condition is F(3, 141) = 4.20, p = 0.007 (0.008 corrected), below the\n    tolerance of 4.63 to 5.65. No reading brings it in, 3.85 with timeouts as errors and 3.47 and\n    3.07 on all available participants. Between-subject and between x within effects are the same\n    under type II and type III.\n  deviations:\n  - Run on the reconstructed sample and on all available participants; O5 (a) and (b) shown.\n- claim: acc-blocks-within-groups\n  outcome: reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:acc-blocks-within-groups\n  measured:\n  - -9.72\n  - -3.31\n  - -9.08\n  - -3.75\n  - -8.87\n  - -3.27\n  - -2.4\n  - -2.32\n  notes: On the reconstructed sample with timeouts excluded all eight LB1-LB2 and LB2-LB3\n    increases are significant uncorrected (older weak p = 0.025 and 0.030) and none of the four\n    LB3-LB4 steps is (p 0.195 to 0.844). With Bonferroni over three steps (O2 (b)) the two older\n    weak increases fail (p 0.075 and 0.089). The same pattern holds with timeouts as errors and on\n    all available participants. Four of the eight t values are within tolerance; younger strong\n    LB2-LB3 (-3.31 against -2.97), younger weak LB1-LB2 (-9.08 against -10.20), older strong\n    LB1-LB2 (-8.87 against -10.02) and older strong LB2-LB3 (-3.27 against -2.30) are outside. The\n    criterion judges the pattern of significance.\n  deviations:\n  - Printed p values are uncorrected, though the Methods name Bonferroni (claims file O2); both\n    are shown.\n- claim: acc-age-by-block\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:acc-age-by-block\n  measured:\n  - -2.52\n  - -3.77\n  - -4.99\n  - -4.58\n  - -4.65\n  notes: On the reconstructed sample with timeouts excluded, younger adults are more accurate\n    after weak feedback in all four blocks (t -3.77 to -4.99, all within tolerance) and after\n    strong feedback in LB1 (t(44.4) = -2.52, p = 0.015, outside -2.88 +/- 0.29). Strong LB3\n    (p = 0.056) and LB4 (p = 0.086) do not differ, but strong LB2 does (t(41.3) = -2.08,\n    p = 0.044), so 7 of 8 parts hold. With timeouts as errors, and on all available participants,\n    strong LB2 to LB4 all differ (5 of 8 hold), which would not reproduce the claim. With\n    Bonferroni over four blocks strong LB2 is no longer significant, but strong LB1 (p = 0.061)\n    fails instead; the criterion judges the absence part at the printed, uncorrected p.\n  deviations:\n  - Rests on the reconstructed sample (see sample) and on reading O5 (a), timeouts excluded by the\n    paper's RT < 100 ms rule; the other readings give 5 of 8 parts.\n- claim: rt-age\n  outcome: reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:rt-age\n  measured: 46.47\n  notes: F(1, 47) = 46.47, p < 0.001, younger 448.6 ms against older 547.2 ms (mean correct RT,\n    trials with RT >= 100 ms), within tolerance. All available participants give F(1, 50) = 50.89,\n    also within it.\n  deviations:\n  - Run on the reconstructed sample and on all available participants.\n- claim: rt-learning-block\n  outcome: partially_reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:rt-learning-block\n  measured:\n  - 45.49\n  - 8.21\n  - 5.42\n  - 1.85\n  notes: The Learning Block effect is F(3, 141) = 45.49 (type III) or 45.42 (type II), p < 0.001,\n    within tolerance; mean correct RT falls from 523.6 ms in LB1 to 477.5 ms in LB4. Under O1 (a)\n    (rows per participant and condition, df 97) LB1-LB2 t = 8.21 and LB2-LB3 t = 5.42 are\n    significant and within tolerance; LB3-LB4 is not significant, t = 1.85, p = 0.067 (paper 2.23,\n    p = 0.028), and under O1 (b) p = 0.111. On all available participants (df 103) LB3-LB4 gives\n    t = 2.24, p = 0.028, but there F = 49.99 and LB1-LB2 t = 8.74 are outside tolerance.\n  deviations:\n  - Run on the reconstructed sample and on all available participants; O1 (a) and (b) shown.\n- claim: rt-feedback-condition\n  outcome: partially_reproduced\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: claim:rt-feedback-condition\n  measured:\n  - 70.38\n  - 13.57\n  - -9.49\n  - -6.76\n  notes: Feedback Condition F(1, 47) = 70.38 (type III; 66.90 type II) is within tolerance and Age\n    x Feedback Condition F = 13.57, p < 0.001, is above the tolerance of 9.79 to 11.97. Both groups\n    respond faster after strong feedback (older 530.7 against 563.7 ms, t(91) = -9.49, d = -0.99;\n    younger 442.2 against 455.0 ms, t(103) = -6.76, d = -0.66), with the larger effect in older\n    adults as stated. The younger t is within tolerance, the older just outside (-9.49 against\n    -8.58 +/- 0.86). On all available participants the same holds (F 68.05 and 13.39, t -9.68 and\n    -6.51).\n  deviations:\n  - Run on the reconstructed sample and on all available participants; O1 (a) and (b) shown.\n  - The condition values \"emotional\" and \"neutral_scr\" are read as strong and weak emotional\n    feedback; the dataset does not document them.\n- claim: frn-age\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The 53 BrainVision .eeg files have no .vhdr header and no .vmrk marker file, and nothing\n    else in the project ties the E-Prime trial times to the EEG samples. The samples are\n    consistent with int16 over 64 channels, but the channel names and order (which is FCz), the\n    scale and the feedback onsets cannot be read, so no feedback-locked epoch can be cut. The\n    missing markers are also missing data (data_missing).\n- claim: frn-no-condition-effects\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As frn-age; the EEG cannot be epoched without its header and marker files.\n- claim: frn-halves-anova\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As frn-age. The trial counts per condition and half cannot be checked either, as they\n    depend on the EEG artefact rejection.\n- claim: frn-halves-age-differences\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As frn-age.\n- claim: frn-halves-older\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As frn-age.\n- claim: frn-halves-younger\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As frn-age.\n- claim: p3b-age\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As frn-age; Fz, Cz and Pz cannot be identified and the feedback onsets cannot be located.\n- claim: p3b-omnibus-effects\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As p3b-age, on which it depends.\n- claim: p3b-age-by-valence-and-condition\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As p3b-age, on which it depends.\n- claim: p3b-younger\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As p3b-age, on which it depends.\n- claim: p3b-older\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: As p3b-age, on which it depends.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  statement: The EEG folder holds only the 53 BrainVision .eeg binary files, with no .vhdr header\n    and no .vmrk marker file for any of them. The header gives the channel count, names and order,\n    the data format and the scale in microvolts; the marker file gives the stimulus and feedback\n    events. Without them the channels cannot be named (FCz, Fz, Cz, Pz) and no feedback-locked\n    epoch can be cut, so none of the paper's ERP results can be computed from the project. The\n    values are consistent with int16 over 64 channels at 500 Hz.\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: finding-eeg-no-header-markers\n- kind: selection_undocumented\n  about: data\n  severity: major\n  statement: The project does not record which participants form the paper's final sample of 26\n    younger and 23 older adults. The files hold 28 younger and 27 older participants; 300 (no\n    EEG, age 0), 359 (zeros in the covariates only) and 367 (no behaviour) are evidently excluded,\n    but nothing names the other three. Matching Table 1 identifies them as younger 305 and older\n    357 and 370, the only exact match; a user who takes every participant with data gets 27 and\n    25.\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: finding-exclusions-undocumented\n- kind: other\n  about: data\n  severity: minor\n  statement: The older adults' sex counts in the files are reversed with respect to the paper's\n    Table 1. The final older sample has 14 men and 9 women in the E-Prime `Sex` column, and the\n    demographic questionnaire's codes agree, where Table 1 prints 9 male and 14 female. Of all 25\n    older participants with behaviour only 10 are recorded as female, so no choice of exclusions\n    gives 14.\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: finding-older-sex-reversed\n- kind: metadata_error\n  about: data\n  severity: minor\n  statement: The demographic questionnaire identifies participants by a typed code with errors.\n    300 and 357 have two rows each (357 with ages 66 and 69), codes 123, 168 and 999 belong to no\n    participant, and 368 and 375 have no row (168 is probably 368, and the second 357 probably\n    375). Its 126 columns, including `Gender` coded 1 to 3, have no codebook.\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: finding-demographics-ids\n- kind: metadata_insufficient\n  about: data\n  severity: minor\n  statement: The E-Prime exports have no description of their 66 and 67 columns. `fbvalence` is\n    \"positive\" on every valid-feedback trial and \"negative\" on every invalid one, whatever the\n    response, so it is not the valence of the feedback shown, which no column records; the\n    condition values \"emotional\" and \"neutral_scr\" are not mapped to the paper's strong and weak\n    emotional feedback; and timeouts are coded as RT 0 with accuracy 0.\n  notebook: reproduce_braunwarth_2026.ipynb\n  output: finding-fbvalence-not-shown\n- kind: methods_unavailable\n  about: paper\n  statement: Questions for the paper's authors. (1) Which participants were excluded, and for which\n    reason? This attempt assumed younger 305 and older 357 and 370 (besides 300, 359 and 367),\n    the only set that matches Table 1; sample, acc-learning-block and acc-age-by-block rest on it.\n    (2) Are the older sex counts in Table 1 (9 male, 14 female) reversed? The files give 14 and 9.\n    (3) Were timeouts excluded from the accuracy denominator (as the RT < 100 ms rule does, since\n    they have RT 0) or counted as errors? acc-learning-block and acc-age-by-block depend on it.\n    (4) The Methods name Bonferroni corrections, but the printed p values are the uncorrected ones\n    for their t and df; which applies? (5) Which R function and sum-of-squares type gave the\n    ANOVAs, and when was the Greenhouse-Geisser correction applied?\n"
}
```

```
File created successfully at: attempts/braunwarth-2026-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "entries/braunwarth-2026/README.md",
 "content": "# Braunwarth & Ferdinand (2026) from OSF qm37x\n\nTests the findings of [Braunwarth and Ferdinand (2026)](https://doi.org/10.3389/fnagi.2026.1756618)\non [OSF:qm37x](https://osf.io/qm37x/), which holds the E-Prime logs of the probabilistic learning\ntask (younger and older adults, strong and weak emotional face feedback), the MWT-B and DSST\nscores, a demographic questionnaire, and raw EEG without its header and marker files.\n\n| Claim | Outcome |\n|---|---|\n| Final sample of 26 younger and 23 older adults | Reproduced (on the reconstructed sample) |\n| Younger higher on the DSST, older higher on the MWT-B | Reproduced |\n| Accuracy rises over learning blocks | Reproduced (on the reconstructed sample) |\n| Accuracy higher after strong than weak emotional feedback | Reproduced |\n| Age effect on accuracy and its interactions | Partially reproduced |\n| Accuracy rises LB1 to LB3 in each group and condition | Reproduced |\n| Age differences in accuracy by block and condition | Partially reproduced (on the reconstructed sample) |\n| Younger adults respond faster | Reproduced |\n| Reaction times fall over blocks, each step significant | Partially reproduced |\n| Faster responses after strong feedback, more so in older adults | Partially reproduced |\n| FRN and P3b (11 claims) | Blocked: metadata insufficient |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe paper does not name its excluded participants; the sample is reconstructed as the unique set\nwhose Table 1 statistics match (younger 305, older 357 and 370 dropped), and every analysis is also\nshown on all participants. The EEG files have no `.vhdr` or `.vmrk`, so no ERP can be computed.\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/braunwarth-2026-01.yaml`](../../attempts/braunwarth-2026-01.yaml).\n\nChecks made in the notebook: the project's live file list against the pinned versions and hashes;\nparticipants in each file; trials per participant, block and condition, objects per block,\ninvalid-feedback rate and response window against the Methods; accuracy against response and\ncorrect key; how timeouts are coded; duplicate recordings (behaviour and EEG); the layout of the EEG\nbinary files.\n\n- `reproduce_braunwarth_2026.ipynb`: the analysis. It takes under a minute, streaming about 8 MB.\n- `braunwarth.py`: loading the files at their pinned versions, the trial table, the sample\n  reconstruction, cell means, the split-plot ANOVA (type II and III, Greenhouse-Geisser, Mauchly)\n  and the t-tests.\n"
}
```

```
File created successfully at: entries/braunwarth-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/braunwarth-2026 2>&1 | tail -25
```

```
Mon Dec 21 02:25:00 UTC 2026
Installed kernelspec registry-braunwarth-2026 in executed/braunwarth-2026/.venv/share/jupyter/kernels/registry-braunwarth-2026
0 error(s)
pass  reproduce_braunwarth_2026.ipynb  (24 s)
```

**Agent**

Check passes and the notebook runs in 24 s from a clean environment. Now a style check and a comparison of the executed copy with the record.

**Agent calls Bash**

```bash
grep -n "—\|rather\|\*\*" attempts/braunwarth-2026-01.yaml entries/braunwarth-2026/README.md entries/braunwarth-2026/braunwarth.py | head; python3 - <<'EOF'
import yaml,re
txt=open('attempts/braunwarth-2026-01.yaml').read()
for i,l in enumerate(txt.splitlines()):
    s=l.strip()
    if s.startswith('- ') : s=s[2:]
    m=re.match(r'^[\w_]+: (.*)$',s)
    body = m.group(1) if m else s
    if ': ' in body and not body.startswith(("'",'"')): print(i+1,l)
yaml.safe_load(txt); print('yaml ok')
EOF
grep -c "—\|rather" entries/braunwarth-2026/reproduce_braunwarth_2026.ipynb; ls executed/braunwarth-2026/
```

```
entries/braunwarth-2026/braunwarth.py:74:    with fs.open(f"{f['url']}?version={f['version']}", block_size=2**20, size=f["size"]) as fh:
entries/braunwarth-2026/braunwarth.py:206:        rows.append(dict(excluded=ex, distance=_table1_distance(s, t), **s))
entries/braunwarth-2026/braunwarth.py:263:    sse = ((z[g == glev[0]] - m1) ** 2).sum() + ((z[g == glev[1]] - m2) ** 2).sum()
entries/braunwarth-2026/braunwarth.py:264:    ssh = (m1 - m2) ** 2 / (1 / n1 + 1 / n2)
entries/braunwarth-2026/braunwarth.py:286:            eps = np.trace(S) ** 2 / (q * np.trace(S @ S)) if q > 1 else 1.0
entries/braunwarth-2026/braunwarth.py:288:                Wm = np.linalg.det(S) / (np.trace(S) / q) ** q
entries/braunwarth-2026/braunwarth.py:332:    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
yaml ok
0
reproduce_braunwarth_2026.ipynb
result.json
```

**Agent**

The notebook has bold labels besides the Result openers, which the brief rules out. Removing them and re-running.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'EOF'
p='make_nb.py'; s=open(p).read()
for a in ["**Paper.** ","**Dataset.** ","**Claims.**","**How the analysis differs from the paper's.** ","**What was found about the dataset.** "]:
    assert a in s, a
    s=s.replace(a, a.replace('**','').strip()+(' ' if a.endswith(' ') else ''))
open(p,'w').write(s)
import re
print([m for m in re.findall(r'\*\*[^*]+\*\*', s) if not m.startswith('**Result')])
EOF
. dev/bin/activate && python make_nb.py && cd  && python tools/entry.py all entries/braunwarth-2026 2>&1 | tail -3
```

```
[]
Installed kernelspec registry-braunwarth-2026 in executed/braunwarth-2026/.venv/share/jupyter/kernels/registry-braunwarth-2026
0 error(s)
pass  reproduce_braunwarth_2026.ipynb  (27 s)
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import nbformat
nb=nbformat.read('executed/braunwarth-2026/reproduce_braunwarth_2026.ipynb',4)
keys=['reconstructed   exclude III','Exact matches','Student t','Mean correct','Accuracy by','O1 (a)','Total run']
for c in nb.cells:
    if c.cell_type=='code':
        for o in c.outputs:
            for l in o.get('text','').splitlines():
                if any(k in l for k in keys) and 'available' not in l: print(l[:170])
EOF
python tools/entry.py handover entries/braunwarth-2026 2>&1 | tail -3; git status --short
```

```
Exact matches (distance 0): younger [(305,)] ; older [(357, 370)]
reconstructed DSST  older 41.48 (n 23), younger 60.69 (n 26); Student t(47) = -6.76, p = 1.9e-08
reconstructed MWT-B older 27.59 (n 22), younger 20.04 (n 26); Student t(46) = 8.39, p = 7.9e-11
reconstructed   exclude III  block 3, 141 180.5119 0.0 0.7311     0.0000    0.0    0.0 0.7934
Accuracy by block (reconstructed, O5 (a)): {1: 0.691, 2: 0.795, 3: 0.836, 4: 0.846}
reconstructed   exclude III condition 1, 47  78.3360 0.0  1.0        NaN    0.0    0.0 0.6250
Accuracy by condition (reconstructed, O5 (a)): {'strong': 0.849, 'weak': 0.735}
reconstructed   exclude III                     group  1, 47 18.3604 0.0001 1.0000        NaN 0.0001 0.0001 0.2809
reconstructed   exclude III         group x condition  1, 47 20.9957 0.0000 1.0000        NaN 0.0000 0.0000 0.3088
reconstructed   exclude III group x condition x block 3, 141  4.1998 0.0070 0.9582     0.7107 0.0070 0.0079 0.0820
Accuracy by group (reconstructed, O5 (a)): {'old': 0.729, 'young': 0.847}
Mean correct RT by group (ms): {'old': 547.2, 'young': 448.6}
reconstructed O1 (a) rows per participant and condition LB1-LB2 8.2112  97 0.0000   0.0000 0.8295      7.79        True
reconstructed O1 (a) rows per participant and condition LB2-LB3 5.4172  97 0.0000   0.0000 0.5472      5.11        True
reconstructed O1 (a) rows per participant and condition LB3-LB4 1.8538  97 0.0668   0.2004 0.1873      2.23       False
Mean correct RT by block (reconstructed): {1: 523.6, 2: 496.5, 3: 481.9, 4: 477.5}
reconstructed O1 (a) rows per participant and block   old -9.4935  91 0.0000   0.0000 -0.9898     -8.58       False
reconstructed O1 (a) rows per participant and block young -6.7585 103 0.0000   0.0000 -0.6627     -6.63        True
Mean correct RT by group and condition (reconstructed):
Total run time 19 s; peak memory 0.31 GB
[... 14 more lines not kept]
```

**Agent**

The executed copy matches the record and the handover is built. `git status` also lists untracked dotfiles and folders I didn't create; checking what they are before I report.

**Agent calls Bash**

```bash
ls -la scripts .idea .vscode 2>&1 | head; wc -c .bashrc .mcp.json .gitconfig 2>&1; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 02:05 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 02:05 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 21 02:05 scripts
wc: .bashrc: Permission denied
wc: .mcp.json: Permission denied
wc: .gitconfig: Permission denied
      0 total
Mon Dec 21 02:27:07 UTC 2026
```

**Agent**

I tested 10 of the 21 claims; the other 11 are blocked because the EEG files can't be read or epoched. The entry check and a clean run both pass (`entry.py all`: 0 errors), and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample | reproduced, rests on an assumption (the reconstructed sample) |
| cognitive-tests | reproduced (t(47) = −6.76 and t(46) = 8.39, the same as the paper) |
| acc-learning-block | reproduced, rests on an assumption (F 180.5; within tolerance only on the reconstructed sample with timeouts excluded) |
| acc-feedback-condition | reproduced (F 78.3) |
| acc-age-interactions | partially reproduced (the three-way F is 4.20 against 5.14 under every reading) |
| acc-blocks-within-groups | reproduced (8 of 8 increases significant, 4 of 4 flat steps not significant; 4 of 8 t values within tolerance) |
| acc-age-by-block | partially reproduced, rests on an assumption (strong feedback LB2 also differs, p = 0.044) |
| rt-age | reproduced (F 46.5) |
| rt-learning-block | partially reproduced (LB3 vs LB4 p = 0.067, paper 0.028) |
| rt-feedback-condition | partially reproduced (Age × Condition F 13.6 against 10.9; older t just outside tolerance) |
| 6 FRN and 5 P3b claims | blocked, `metadata_insufficient` |

## 2. The dataset

The project has 58 files, all at version 1 (the only version of each). The live listing matches the target list, so that is the version pinned.

- **EEG files cannot be used.** The 53 BrainVision `.eeg` files come with no `.vhdr` header and no `.vmrk` marker file. The values fit int16 samples over 64 channels, but the channel names, scale and feedback onsets are missing, so no ERP can be computed. Recorded as a major `data_missing` finding.
- **Exclusions are not recorded.** Participants 300, 359 and 367 are clearly excluded, as they lack data. Matching Table 1 identifies the other three as younger 305 and older 357 and 370, the only exact match. On that sample the paper's DSST and MWT t values come out exactly, though they were not used to choose it. Recorded as a major `selection_undocumented` finding.
- **Older adults' sex counts are reversed** against Table 1: the files give 14 male and 9 female, the paper 9 and 14 (minor).
- **The demographics sheet has typed ID errors**: 300 and 357 appear twice, 123, 168 and 999 match no participant, 368 and 375 have no row, and there is no codebook (minor).
- **`fbvalence` is not the feedback shown.** It is "positive" on every valid trial whatever the response. The condition codes `emotional` and `neutral_scr` are undocumented; I read them as strong and weak feedback (minor).

**Assumptions:** the reconstructed sample, and timeouts excluded from accuracy (the paper's RT < 100 ms rule removes them, since timeouts have RT 0). Every analysis is also shown on all participants, with timeouts counted as errors, and under both ANOVA sum-of-squares types and both readings of the Greenhouse-Geisser correction.

**Questions for the paper's authors** (one `methods_unavailable` finding):
1. Which participants were excluded?
2. Are Table 1's older sex counts reversed?
3. Were timeouts excluded from accuracy or counted as errors?
4. The Methods say Bonferroni, but the printed p values are uncorrected. Which applies?
5. Which R function and sum-of-squares type were used, and when was the Greenhouse-Geisser correction applied?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Which block reason for EEG without header or markers.** The signals are there but can't be interpreted (`metadata_insufficient`), while the markers themselves are missing (`data_missing`). I used `metadata_insufficient` as the reason and `data_missing` for the finding.
2. **A reconstructed sample makes the sample claim circular.** The protocol doesn't say what to do when the data hold no exclusion list and the sample is rebuilt from the paper's own statistics. I adopted it as an assumption, marked the sample outcome as holding by construction, and used the untouched t values as an independent check.
3. **Data and paper disagree on sex counts.** The protocol says such a mismatch is about the data, but here the files agree with each other and the paper is more likely wrong. I filed it as `other`, about the data, minor.
4. **No criterion for tolerance misses.** For `rt-feedback-condition` the criterion defines only "reproduced", and some values fell outside tolerance. I used the protocol's general meaning of `partially_reproduced` (effect present but differing).
5. **Bonferroni on the absence part.** In `acc-age-by-block`, a Bonferroni reading could make the null comparisons pass. I followed the criterion's explicit instruction to judge absence at the printed, uncorrected p.

## 4. Runtime and failures

- The notebook runs in about 25 s with 0.3 GB peak memory; the whole run took about 21 minutes (02:06 to 02:27 UTC).
- The OSF API returned HTTP 500 intermittently; retries handled it.
- Nothing failed.
- `git status` shows untracked dotfiles and the folders `.idea`, `.vscode` and `scripts`. They are sandbox device mounts dated 02:05, before this run; I left them alone, so they should not be committed.

Files are in `entries/braunwarth-2026/` and `attempts/braunwarth-2026-01.yaml`.

## End of run

48 turns, 16 minutes, $4.04 at API prices, result: success.
