# romero-2022 · author · run 52137424917

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls paper entries docs docs/archives; ls -laR /tmp/dryad/ns1rn8pvr/203399 | head -50
```

**Agent calls Bash**

```bash
cat claims/romero-2022.yaml; cat README.md docs/design.md docs/archives/dryad.md
```

```
<persisted-output>
Output too large (61.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/9bb546ff-574e-432c-9eff-e4ac60d8228a/tool-results/blzsu7aqu.txt

Preview (first 2KB):
Sun Dec 27 17:19:51 UTC 2026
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

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
head -c 29000 docs/protocol.md
```

```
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
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 docs/protocol.md | head -c 29000
```

```
** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
     outside the axes.
   - When cells or trials come from several animals, break the result down by
     animal, or by session when there is one subject.
   - When a threshold or criterion is a choice, show how the result changes
     with it. Give every number its null or reference where the conclusion
     compares it with chance.
   - Report how much was dropped: units, trials, features, and fits that
     failed, did not converge or had nothing to fit.
   - Quote a bound or an effect size for every variant you show, not only the
     main one.
   - End with a short conclusion beginning "**Result: ...**". Every sentence
     in it must be backed by a number printed above it. Analyses run outside
     the notebook, while preparing, may be mentioned as not run here, but
     never decide an outcome or supply a number in the record.
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 docs/protocol.md;  ls; ls paper entries docs docs/archives; ls -laR /tmp/dryad/ns1rn8pvr/203399 | head -50
```

**Agent calls Bash**

```bash
head -c 29000 claims/romero-2022.yaml
```

```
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
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 725 more lines not kept]
```

```
# Claims for Romero, Merken, Janssen & Davare (2022), "Neural effects of continuous theta-burst
# stimulation in macaque parietal neurons", eLife, doi:10.7554/elife.65536.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text (PubMed Central JATS XML, PMC9470151, flattened),
# with the Results, Methods, Tables 1 and 2, all legends and the legend of Figure 4 - figure
# supplement 1. That figure supplement is the only supplement the text cites. No PDF was
# supplied, so no figure image was seen. Whatever only a figure shows (which epochs carry
# asterisks, axis ranges) is not used here and is said to be unseen where it matters.
# The dataset's title and description on Dryad were read, and none of its files. The
# description says the files used to build the final graphs are there, and that the filtered
# continuous raw signal is not, for its size, and can be shared on demand.
#
# Code: the paper links to no repository. The Methods say only "code availability: DRYAD
# database", so the code, if any, is among the files of the dataset, which a reader may not
# open. It was NOT read. Details called open below are open in the text. Where the deposited
# code settles one of them, the code is the paper's own and comes next after the Methods, so
# the author follows it and cites it.
#
[... 484 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/romero-2022.yaml | head -c 29500
```

```
05 (best supported, as for the counts in the text) and Bonferroni (O6). Reproduced when the
    percentage is within tolerance under one reading, with O4.
- id: fig4-stms-reduction-first-10-min
  statement: In the first 10 min after cTBS the average sTMS response of the population was 24% lower
    than before cTBS.
  source: Results, Population analysis, paragraph 2; Figure 4
  quote: In the first 10 min interval post-cTBS, the average sTMS response was 24% lower than pre-cTBS
    (z=2.11, p=0.03, r=0.16)
  statistics:
  - test: two-sided Wilcoxon rank sum test
    statistic: z = 2.11, r = 0.16
    p: 0.03
    n: 86 neurons
  depends_on:
  - stms-responsive-neurons
  expected:
  - quantity: reduction of the average sTMS response, 10 min post-cTBS
    value: 24
    tolerance: 2.4
    unit: percent
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c claims/romero-2022.yaml README.md docs/design.md docs/archives/dryad.md paper/*; cat docs/archives/dryad.md; cat README.md | head -c 12000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29500 paper/10.7554-elife.65536.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29501 paper/10.7554-elife.65536.txt | grep -n -i -E "^" | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la /tmp/dryad/ns1rn8pvr/203399 | tail -n +50; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/romero-2022.yaml; which uv python; curl -s https://datadryad.org/api/v2/versions/203399 | head -c 3000
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 28000
```

Result: the fetched text is not kept.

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
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls /tmp/dryad/ns1rn8pvr/203399 | grep -v Abu; head -c 20000 /tmp/dryad/ns1rn8pvr/203399/README.md; ls paper docs/agents; ls questions | head -3; free -g | head -2
```

```
Sun Dec 27 17:20:08 UTC 2026
README.md
YettiStim_70C_01_03_17_15h29.mat
YettiStim_70C_01_03_17_15h56.mat
YettiStim_70C_01_03_17_16h40.mat
YettiStim_70C_01_03_17_17h41.mat
﻿This README.md file was generated on 2022-09-19 by Maria C Romero

GENERAL INFORMATION

1. Title of Dataset: Dataset for 'Neural effects of continuous theta-burst stimulation in macaque parietal neurons'

2. Author Information
      Principal Investigator (Research Facilitites) Information 
                Name: Peter Janssen 
                ORCID:0000-0002-8463-5577
                Institution: KU Leuven 
                Address: Laboratory for Neuro- and Psychophysiology
                Department of Neurosciences
                ON2 - Herestraat 49
[... 508 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://datadryad.org/api/v2/versions/203399/files?per_page=100" | python -c "
import json,sys
d=json.load(sys.stdin);print(d['count'],d['total']);print(json.dumps(d['_embedded']['stash:files'][0],indent=1))"; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.ns1rn8pvr/versions" | python -c "
import json,sys
d=json.load(sys.stdin)
for v in d['_embedded']['stash:versions']: print({k:x for k,x in v.items() if k in('versionNumber','versionStatus','curationStatus','lastModificationDate','versionChanges','sharingLink','_links','storageSize','relatedWorks','publicationDate')}); 
print(v.get('methods'));print(v.get('usageNotes'))"
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -c 25000; ls tools schemas; python -c "import numpy,scipy,pandas,matplotlib" ; date -u
```

Result: the fetched text is not kept.

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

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
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c 5300 /tmp/dryad/ns1rn8pvr/203399/README.md; mkdir -p $TMPDIR/w; for p in 1 2 3; do curl -s "https://datadryad.org/api/v2/versions/203399/files?per_page=100&page=$p" > $TMPDIR/w/f$p.json; done
python - <<'E'
import json,os,hashlib
T=os.environ['TMPDIR']+'/w/';fs=[]
for p in (1,2,3): fs+=json.load(open(T+f'f{p}.json'))['_embedded']['stash:files']
json.dump([{k:f[k] for k in('path','size','digest')} for f in fs],open(T+'files.json','w'))
D='/tmp/dryad/ns1rn8pvr/203399/'
have=set(os.listdir(D));names={f['path'] for f in fs}
print(len(fs),len(names),len(have),'missing',len(names-have),'extra',have-names)
print('sizebad',[f['path'] for f in fs if f['path'] in have and os.path.getsize(D+f['path'])!=f['size']])
print('hashbad',[f['path'] for f in fs if f['path'] in have and hashlib.sha256(open(D+f['path'],'rb').read()).hexdigest()!=f['digest']])
print(sorted(names-have))
E
date -u; ls -la --time-sort=yes /tmp/dryad/ns1rn8pvr/203399 2>/dev/null| head -5; grep -n -i -E "sleep|429|def stage|missing|raise|exit" tools/stage_files.py tools/archives/dryad.py; ps aux | grep -i stage | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q v --python 3.13 && uv pip install -q --python v/bin/python numpy scipy pandas matplotlib && cat > look.py <<'E'
import scipy.io as sio,sys,numpy as np
D='/tmp/dryad/ns1rn8pvr/203399/'
def show(x,ind=0,name=''):
    p=' '*ind
    if hasattr(x,'_fieldnames'):
        print(p+name,'struct',x._fieldnames)
        for f in x._fieldnames: show(getattr(x,f),ind+2,f)
    elif isinstance(x,np.ndarray):
        print(p+name,x.dtype,x.shape,(x.ravel()[:6] if x.dtype!=object else ''))
        if x.dtype==object and x.size: show(x.ravel()[0],ind+2,'[0]')
    else: print(p+name,type(x).__name__,repr(x)[:80])
for f in sys.argv[1:]:
    m=sio.loadmat(D+f,squeeze_me=True,struct_as_record=False)
    print('==',f,[k for k in m]); 
    for k in m:
        if not k.startswith('__'): show(m[k],0,k)
E
v/bin/python -I look.py AbuStim_70C_13_03_18_18h50.mat YettiStim_70C_01_03_17_15h56.mat | cut -c1-200; ls /tmp/dryad/ns1rn8pvr/203399 | wc -l
```

```
== AbuStim_70C_13_03_18_18h50.mat ['__header__', '__version__', '__globals__', 'd']
d struct ['trial']
  trial object (124,) 
    [0] struct ['dsp_data', 'stimul_data']
      dsp_data struct ['Condition', 'SubCondition', 'HistNumber', 'Start', 'Stop', 'Answer', 'SpikeEvents', 'PhotoEvents', 'Led', 'Light']
        Condition int 0
        SubCondition int -1
        HistNumber int 0
        Start int 33630
        Stop int 40430
        Answer int 1
        SpikeEvents float64 (36,) [34128.5  34426.85 34468.9  34675.35 35275.35 36195.8 ]
        PhotoEvents float 39073.85
        Led float64 (2,) [38462.8 40330. ]
        Light float64 (2,) [39073.85 40330.05]
      stimul_data struct ['fix_on_led', 'keep_hand_on_sensor', 'response', 'stimulator']
        fix_on_led struct ['duration']
          duration int 610
        keep_hand_on_sensor struct ['duration']
          duration int 800
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > survey.py <<'E'
import scipy.io as sio,os,numpy as np,pickle,collections
D='/tmp/dryad/ns1rn8pvr/203399/';R={}
at=np.atleast_1d
for f in sorted(os.listdir(D)):
    if not f.endswith('.mat'): continue
    m=sio.loadmat(D+f,squeeze_me=True,struct_as_record=False)
    ks=[k for k in m if k[0]!='_']; tr=at(m['d'].trial); T=[]
    for t in tr:
        a=t.dsp_data;s=t.stimul_data.stimulator
        T.append(dict(c=a.Condition,sc=a.SubCondition,h=a.HistNumber,st=float(a.Start) if np.size(a.Start) else np.nan,sp=float(a.Stop) if np.size(a.Stop) else np.nan,ans=a.Answer if np.size(a.Answer) else -9,spk=at(a.SpikeEvents).astype(float),ph=at(a.PhotoEvents).astype(float),led=at(a.Led).astype(float),li=at(a.Light).astype(float),off=s.offset,ty=str(s.type),du=s.duration))
    R[f]=T
    C=collections.Counter((t['c'],t['ty'],str(t['off'])) for t in T)
    st=np.array([t['st'] for t in T]);n=sum(len(t['spk']) for t in T)
    print(f[:-4],ks if ks!=['d'] else '',len(T),'t0 %.1f t1 %.1f'%(st[0]/6e4,st[-1]/6e4),'mono',bool((np.diff(st)>0).all()),dict(C),'ans',dict(collections.Counter(str(t['ans']) for t in T)),'nolight',sum(len(t['li'])<1 for t in T),'spk',n)
pickle.dump(R,open('R.pkl','wb'))
E
v/bin/python -I survey.py
```

```
AbuStim_70C_01_02_18_17h16  71 t0 225.9 t1 231.6 mono True {(0, 'none', '0'): 59, (2, 'lighton', '0'): 12} ans {'1': 71} nolight 0 spk 6840
AbuStim_70C_01_02_18_17h28  1139 t0 237.3 t1 330.3 mono True {(0, 'none', '0'): 949, (2, 'lighton', '0'): 190} ans {'1': 1138, '4': 1} nolight 1 spk 86587
AbuStim_70C_02_02_18_18h36  64 t0 200.6 t1 205.8 mono True {(0, 'none', '0'): 54, (2, 'lighton', '0'): 10} ans {'1': 64} nolight 0 spk 5065
AbuStim_70C_02_02_18_18h48  763 t0 211.9 t1 274.4 mono True {(0, 'none', '0'): 637, (2, 'lighton', '0'): 126} ans {'1': 763} nolight 0 spk 40543
AbuStim_70C_02_03_18_14h35  148 t0 41.8 t1 53.7 mono True {(0, 'none', '0'): 124, (2, 'lighton', '0'): 24} ans {'1': 148} nolight 0 spk 7020
AbuStim_70C_02_03_18_15h18  360 t0 85.6 t1 114.8 mono True {(0, 'none', '0'): 300, (2, 'lighton', '0'): 60} ans {'1': 360} nolight 0 spk 25918
AbuStim_70C_02_03_18_15h48  418 t0 115.0 t1 148.8 mono True {(0, 'none', '0'): 347, (2, 'lighton', '0'): 71} ans {'1': 418} nolight 0 spk 36168
AbuStim_70C_02_03_18_16h22  696 t0 148.9 t1 205.1 mono True {(0, 'none', '0'): 579, (2, 'lighton', '0'): 117} ans {'1': 696} nolight 0 spk 78411
AbuStim_70C_05_02_18_16h15  98 t0 59.5 t1 67.4 mono True {(0, 'none', '0'): 82, (2, 'lighton', '0'): 16} ans {'1': 98} nolight 0 spk 10777
AbuStim_70C_05_02_18_16h33  708 t0 78.3 t1 135.4 mono True {(0, 'none', '0'): 590, (2, 'lighton', '0'): 118} ans {'1': 696, '4': 12} nolight 11 spk 60331
AbuStim_70C_05_02_18_17h31  531 t0 135.7 t1 177.4 mono True {(0, 'none', '0'): 442, (2, 'lighton', '0'): 89} ans {'1': 467, '4': 64} nolight 48 spk 37719
AbuStim_70C_05_03_18_16h23  118 t0 95.0 t1 104.5 mono True {(0, 'none', '0'): 98, (2, 'lighton', '0'): 20} ans {'1': 118} nolight 0 spk 4328
AbuStim_70C_05_03_18_17h15  1035 t0 146.8 t1 230.2 mono True {(0, 'none', '0'): 863, (2, 'lighton', '0'): 172} ans {'1': 1035} nolight 0 spk 19192
AbuStim_70C_06_02_18_17h54  108 t0 240.5 t1 249.2 mono True {(0, 'none', '0'): 90, (2, 'lighton', '0'): 18} ans 
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > a.py <<'E'
import pickle,re,json,numpy as np
from scipy.stats import ranksums
D='/tmp/dryad/ns1rn8pvr/203399/'
R=pickle.load(open('R.pkl','rb'))
names={f['path'][:-4] for f in json.load(open('files.json')) if f['path'].endswith('.mat')}
txt=open(D+'README.md',encoding='utf-8-sig').read()
sec=None;L={}
for l in txt.splitlines():
    if l.startswith('Figure') : fig=l.strip()
    if 'cTBS files' in l or l.startswith(('Pre-cTBS:','Post-cTBS:')): sec=l.strip()
    if l.startswith('Figure 7'): sec='vis'
    m=re.match(r'((?:Abu|Yetti)Stim_70C_\S+)',l)
    if m: L.setdefault((fig[:12],sec),[]).append(m[1])
allr=set()
for k,v in L.items(): print(k,len(v),len(set(v)),'not in version',[x for x in v if x not in names]); allr|=set(v)
print('in version, not in readme',names-allr)
# psth
def pool(cond,files,lo=-60,hi=120):
    h=np.zeros(hi-lo);n=0
    for f in files:
        for t in R[f]:
            if t['c']==cond and t['ans']==1 and len(t['li']) and not np.isnan(t['li'][0]):
                s=t['spk']-t['li'][0];h+=np.histogram(s,np.arange(lo,hi+1))[0];n+=1
    return h/n*1000
pre=[x+'.mat' for x in L[('Figures 4,5,','Pre-cTBS files Monkey 1:')]]
for c in (0,2):
    h=pool(c,pre);print(c,[int(x) for x in h[40:120]])
d=[t['ph'][0]-t['li'][0] for f in R for t in R[f] if len(t['ph']) and len(t['li'])]
print('photo-light',np.percentile(d,[0,1,50,99,100]),len(d)); 
dd=[t['li'][1]-t['li'][0] for f in R for t in R[f] if len(t['li'])>1];print('light dur',np.percentile(dd,[0,1,50,99,100]))
dd=[t['li'][0]-t['led'][0] for f in R for t in R[f] if len(t['li'])>1 and len(t['led'])];print('fix->light',np.percentile(dd,[0,1,50,99,100]))
dd=[t['sp']-t['li'][0] for f in R for t in R[f] if len(t['li'])];print('light->stop',np.percentile(dd,[0,1,50,99,100]))
dd=[t['li'][0]-t['st'] for f in R for t in R[f] if len(t['li'])];print('start->light',np.percentile(dd,[0,1,50,99,100]))
E
v/bin/python -I a.py
```

```
('Figures 2 an', 'Pre-cTBS:') 3 3 not in version []
('Figures 2 an', 'Post-cTBS:') 4 4 not in version []
('Figures 4,5,', 'Pre-cTBS files Monkey 1:') 35 35 not in version []
('Figures 4,5,', 'Pre-cTBS files Monkey 2:') 52 52 not in version []
('Figures 4,5,', 'Post-cTBS files Monkey 1:') 46 46 not in version ['AbuStim_70C_11_06_18_16h56']
('Figures 4,5,', 'Post-cTBS files Monkey 2:') 74 73 not in version ['YettiStim_70C_01_03_17_18h26', 'YettiStim_70C_02_03_17_19h30']
('Figure 7 (vi', 'vis') 20 20 not in version ['YettiStim_70C_05_03_18_16h23']
('Figure 8 (90', 'Pre-cTBS files Monkey 1:') 18 18 not in version []
('Figure 8 (90', 'Pre-cTBS files Monkey 2:') 17 17 not in version []
('Figure 8 (90', 'Post-cTBS files Monkey 1:') 41 41 not in version []
('Figure 8 (90', 'Post-cTBS files Monkey 2:') 28 28 not in version []
in version, not in readme {'YettiStim_70C_28_07_18_17h48'}
0 [12, 14, 15, 17, 17, 14, 11, 13, 14, 13, 14, 15, 17, 12, 14, 15, 15, 15, 11, 17, 15, 15, 10, 14, 16, 14, 16, 15, 18, 17, 14, 11, 13, 16, 16, 16, 10, 13, 16, 11, 14, 13, 15, 13, 13, 16, 18, 15, 13, 13, 16, 13, 14, 14, 16, 12, 10, 17, 20, 14, 15, 19, 16, 11, 16, 14, 14, 15, 13, 14, 17, 15, 14, 13, 17, 16, 19, 12, 16, 16]
2 [13, 18, 18, 9, 13, 17, 12, 8, 12, 13, 20, 9, 9, 14, 10, 4, 1, 0, 0, 0, 0, 0, 0, 0, 13, 2, 0, 4, 12, 12, 13, 21, 27, 25, 36, 37, 41, 36, 35, 32, 38, 31, 26, 34, 29, 51, 42, 27, 37, 34, 25, 36, 31, 19, 21, 26, 25, 41, 26, 23, 35, 26, 32, 37, 24, 35, 30, 30, 14, 31, 32, 30, 37, 29, 32, 34, 30, 26, 27, 29]
photo-light [-0.05  0.    0.    0.    0.  ] 41586
light dur [   3.05    746.1925 1241.075  1780.2425 2099.1   ]
fix->light [ 302.    305.1   501.1   700.05 1627.75]
light->stop [ 102.7    845.405 1339.625 1878.965 2195.85 ]
start->light [3129.6   3135.45  3331.725 3531.45  5641.25 ]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > b.py <<'E'
import pickle,numpy as np
from scipy.stats import norm,rankdata
R=pickle.load(open('R.pkl','rb'))
def rs(x,y):  # matlab ranksum approx (tie corrected, continuity)
    n,m=len(x),len(y);r=rankdata(np.r_[x,y]);w=r[:n].sum();N=n+m
    _,c=np.unique(np.r_[x,y],return_counts=True);t=(c**3-c).sum()
    v=n*m/12*(N+1-t/(N*(N-1)));d=w-n*(N+1)/2
    if v==0:return 0,1,N
    z=(d-.5*np.sign(d))/v**.5;return z,2*norm.sf(abs(z)),N
def cell(files,first=True):
    out=[]
    for i,f in enumerate(files):
        for t in R[f+'.mat']:
            if t['ans']==1 and len(t['li']): out.append((i>0,t['c']==2,t['st']/6e4,t['spk']-t['li'][0]))
    t0=min(o[2] for o in out if o[0]);return [(o[0],o[1],o[2]-t0,o[3]) for o in out]
def rate(tr,a,b): return np.array([((s>=a)&(s<b)).sum() for s in tr])*1000/(b-a)
A='AbuStim_70C_'
for nm,fs in (('2A? 13_03',[A+'13_03_18_18h50',A+'13_03_18_19h12',A+'13_03_18_19h43']),('2B? 10_04',[A+'10_04_18_17h18',A+'10_04_18_17h42'])):
    C=cell(fs)
    for al in (0,12):
      for win in ((0,40),(12,40)) if al==0 else ((0,40),):
       for net in (1,0):
        w=(win[0]+al,win[1]+al)
        def g(ep,st):
            tr=[c[3] for c in C if c[1]==st and ((not c[0]) if ep==0 else c[0] and (ep-1)*10<=c[2]<ep*10)]
            r=rate(tr,*w);b=rate(tr,-800+0*al,0);return r-net*b,b
        print(nm,'align',al,'win',win,'net' if net else 'raw')
        print('  mean stim',[round(g(e,True)[0].mean(),1) for e in range(7)],'nostim',[round(g(e,False)[0].mean(),1) for e in range(7)],'base',[round(g(e,True)[1].mean(),1) for e in range(7)])
        print('  pre-post z',['%.2f'%rs(g(0,True)[0],g(e,True)[0])[0] for e in range(1,7)],[rs(g(0,True)[0],g(e,True)[0])[2] for e in range(1,7)])
        print('  st-nost z',['%.2f'%rs(g(e,True)[0],g(e,False)[0])[0] for e in range(7)],[rs(g(e,True)[0],g(e,False)[0])[2] for e in range(7)])
E
v/bin/python -I b.py
```

```
2A? 13_03 align 0 win (0, 40) net
  mean stim [np.float64(50.5), np.float64(35.1), np.float64(6.0), np.float64(8.3), np.float64(65.8), np.float64(71.4), np.float64(68.8)] nostim [np.float64(4.2), np.float64(8.0), np.float64(9.6), np.float64(7.0), np.float64(3.6), np.float64(3.1), np.float64(0.7)] base [np.float64(8.2), np.float64(9.9), np.float64(9.5), np.float64(6.7), np.float64(9.2), np.float64(7.4), np.float64(6.2)]
  pre-post z ['1.08', '3.88', '3.63', '-1.01', '-1.66', '-1.33'] [40, 41, 40, 43, 40, 40]
  st-nost z ['5.03', '1.75', '-0.08', '1.14', '6.34', '5.90', '6.61'] [124, 125, 124, 124, 123, 124, 121]
2A? 13_03 align 0 win (0, 40) raw
  mean stim [np.float64(58.8), np.float64(45.0), np.float64(15.5), np.float64(15.0), np.float64(75.0), np.float64(78.8), np.float64(75.0)] nostim [np.float64(11.1), np.float64(16.4), np.float64(18.9), np.float64(17.1), np.float64(12.5), np.float64(10.3), np.float64(7.9)] base [np.float64(8.2), np.float64(9.9), np.float64(9.5), np.float64(6.7), np.float64(9.2), np.float64(7.4), np.float64(6.2)]
  pre-post z ['1.06', '3.80', '3.78', '-1.24', '-1.64', '-1.13'] [40, 41, 40, 43, 40, 40]
  st-nost z ['5.76', '2.41', '-0.29', '0.30', '6.98', '6.95', '7.53'] [124, 125, 124, 124, 123, 124, 121]
2A? 13_03 align 0 win (12, 40) net
  mean stim [np.float64(72.1), np.float64(41.9), np.float64(5.8), np.float64(7.6), np.float64(88.6), np.float64(94.4), np.float64(93.8)] nostim [np.float64(5.5), np.float64(7.6), np.float64(11.1), np.float64(8.5), np.float64(3.6), np.float64(4.5), np.float64(0.9)] base [np.float64(8.2), np.float64(9.9), np.float64(9.5), np.float64(6.7), np.float64(9.2), np.float64(7.4), np.float64(6.2)]
  pre-post z ['1.82', '4.19', '3.95', '-0.72', '-1.45', '-1.30'] [40, 41, 40, 43, 40, 40]
  st-nost z ['5.20', '2.11', '-0.35', '0.94', '6.47', '5.91', '6.79'] [124, 125, 124, 124, 123, 124, 121]
2A? 13_03 align 0 win (12, 40) raw
  mean stim [np.float64(80.4), np.float64(51.8), np.float64(15.3), np.float64(14.3), np.float64(97
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > c.py <<'E'
import itertools,numpy as np
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('b.py').read())
CA=cell([A+'10_04_18_17h18',A+'10_04_18_17h42']);CB=cell([A+'13_03_18_18h50',A+'13_03_18_19h12',A+'13_03_18_19h43'])
def sel(C,ep,st,sh=0): return [c[3] for c in C if c[1]==st and ((not c[0]) if ep==0 else c[0] and (ep-1)*10<=c[2]+sh<ep*10)]
SA={(e,s):sel(CA,e,s) for e in range(7) for s in (0,1)};SB={(e,s):sel(CB,e,s) for e in range(7) for s in (0,1)}
tA=[3.88,1.81,4.99,6.58,5.27,4.74,1.63];tB=[.61,.84,.20,2.24,2.68,2.61]
def ev(a,b,mode,ns):
    f={}
    for nm,S in (('A',SA),('B',SB)):
        for (e,s),tr in S.items():
            sh=ns if s==0 else 0
            r=rate(tr,a-sh,b-sh)
            if mode==1: r=r-rate(tr,-800,0)
            if mode==2: r=r-rate(tr,-800+12,12)
            f[nm,e,s]=r
    z=lambda x,y:abs(rs(x,y)[0])
    a_=[z(f['A',0,1],f['A',1,1])]+[z(f['A',e,1],f['A',e,0]) for e in range(1,6)]+[z(f['A',0,1],f['A',6,1])]
    b_=[z(f['B',0,1],f['B',1,1]),z(f['B',2,1],f['B',2,0]),z(f['B',3,1],f['B',3,0])]+[z(f['B',0,1],f['B',e,1]) for e in (4,5,6)]
    return a_,b_
res=[]
for a in range(0,21,2):
  for w in (20,30,38,40,50,60,70,80,100):
    for mode in (0,1,2):
      for ns in (0,12):
        x,y=ev(a,a+w,mode,ns);res.append((np.abs(np.array(x)-tA).sum(),np.abs(np.array(y)-tB).sum(),a,a+w,mode,ns,np.round(x,2),np.round(y,2)))
for key in (lambda r:r[0],lambda r:r[1],lambda r:r[0]+r[1]):
    print()
    for r in sorted(res,key=key)[:8]: print(*[round(float(q),2) if i<2 else q for i,q in enumerate(r)])
E
time v/bin/python -I c.py; date -u; ls /tmp/dryad/ns1rn8pvr/203399 | wc -l
```

```
0.77 2.93 6 106 0 12 [3.76 1.86 4.97 6.82 5.13 4.77 1.46] [0.55 0.12 0.53 1.68 2.89 3.66]
0.85 3.1 8 108 0 12 [3.76 1.85 4.96 6.92 5.32 4.64 1.46] [0.48 0.12 0.57 1.45 2.76 3.62]
1.14 3.24 12 92 0 12 [4.   1.7  5.32 6.42 5.15 4.75 1.92] [0.15 0.2  0.03 1.39 2.62 3.69]
1.29 3.25 8 108 0 0 [3.76 1.64 5.12 6.82 5.29 4.29 1.46] [0.48 0.04 0.65 1.45 2.76 3.62]
1.32 3.12 6 106 0 0 [3.76 1.7  5.09 6.72 5.04 4.29 1.46] [0.55 0.05 0.65 1.68 2.89 3.66]
1.33 2.84 4 104 0 12 [3.61 1.94 4.99 6.8  4.98 4.55 1.41] [0.47 0.02 0.22 1.68 2.91 3.68]
1.52 3.67 14 94 0 0 [3.88 1.62 4.88 6.69 5.1  4.36 2.18] [0.03 0.   0.28 1.34 2.66 3.86]
1.56 3.2 10 90 0 12 [4.19 1.78 5.41 6.51 4.92 4.84 1.37] [0.01 0.29 0.18 1.28 2.68 3.68]

6.03 1.7 2 52 0 0 [4.09 2.29 4.52 5.06 2.89 4.52 0.87] [0.51 0.82 1.11 1.69 2.66 2.52]
3.9 1.79 12 62 0 0 [4.51 1.88 4.9  5.71 4.43 5.15 0.64] [0.14 0.72 0.83 2.02 2.68 2.95]
5.6 1.92 2 62 0 0 [4.48 2.38 4.64 5.41 4.05 4.78 0.  ] [0.26 0.82 0.97 2.03 3.06 2.81]
5.06 2.17 6 66 0 0 [4.63 2.23 4.78 5.39 4.39 5.03 0.32] [0.08 0.62 0.7  1.93 2.96 2.95]
3.07 2.23 12 62 1 0 [3.78 1.95 5.05 4.86 4.45 4.93 1.59] [0.38 0.68 1.11 1.8  2.76 3.02]
3.14 2.24 12 62 2 0 [3.79 1.95 5.08 4.87 4.5  4.96 1.51] [0.42 0.63 1.09 1.73 2.71 3.02]
5.15 2.31 12 52 0 0 [4.14 1.95 4.88 5.43 3.41 5.02 0.28] [0.03 0.87 1.   1.49 2.54 2.61]
5.88 2.31 0 60 0 0 [4.36 2.44 4.33 5.14 4.08 4.9  0.3 ] [0.26 0.64 1.16 2.01 3.06 2.81]

0.77 2.93 6 106 0 12 [3.76 1.86 4.97 6.82 5.13 4.77 1.46] [0.55 0.12 0.53 1.68 2.89 3.66]
0.85 3.1 8 108 0 12 [3.76 1.85 4.96 6.92 5.32 4.64 1.46] [0.48 0.12 0.57 1.45 2.76 3.62]
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 -A12 "LOCAL_PATH\b" tools/entry.py | sed -n 20,80p; grep -ln "dryad:" entries/*/entry.yaml | head; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['outcomes'],indent=0)[:5000]);print(json.dumps(s['properties']['findings'],indent=0)[:3500]);print(json.dumps(s['properties']['datasets'])[:900]); print(json.dumps(s['properties'].get('inputs'))[:500])
E
grep -rn "/tmp/dryad" entries/*/*.py | head -3; ls papers/author-notes 2>/dev/null | grep romero; date -u
```

```
494-        report.error(where, "reads an image file; figures must be computed from the data")
495:    if any(not _local_data(code, m.start() + 1) for m in LOCAL_PATH.finditer(code)):
496-        report.error(where, "names a local path; stream the data from the archive")
497-    if LONG_LITERAL.search(code):
498-        report.error(where, f"contains a literal of more than {MAX_LITERAL_NUMBERS} numbers; "
499-                            "results must be computed from the data")
500-
501-
502-# --- lock and run -------------------------------------------------------------
503-
504-LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
505-
506-
507-def python_of(entry_dir: Path) -> str:
entries/allen-2026/entry.yaml
entries/alonso-2020/entry.yaml
entries/azimi-2020/entry.yaml
entries/baden-2016/entry.yaml
entries/berg-2018/entry.yaml
entries/blackwell-2020/entry.yaml
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > dup.py <<'E'
import pickle,numpy as np,re,datetime as dt
R=pickle.load(open('R.pkl','rb'))
def nt(f): 
    p=re.match(r'(\w+?)Stim_70C_(\d\d)_(\d\d)_(\d\d)_(\d\d)h(\d\d)',f).groups();return p[0],dt.datetime(2000+int(p[3]),int(p[2]),int(p[1]),int(p[4]),int(p[5]))
# clock vs name: consecutive same-day files
F=sorted(R,key=nt)
for a,b in zip(F,F[1:]):
    A,B=nt(a),nt(b)
    if A[0]==B[0] and A[1].date()==B[1].date():
        dn=(B[1]-A[1]).total_seconds()/60;dc=(R[b][0]['st']-R[a][0]['st'])/6e4;gap=(R[b][0]['st']-R[a][-1]['sp'])/6e4
        flag='' if abs(dn-dc)<2 else '<<<'
        print(b[:-4],'name diff',dn,'clock diff %.1f'%dc,'gap %.1f'%gap,flag)
# duplicates
isi={f:set(np.round(np.diff(np.concatenate([t['spk'] for t in R[f]])),2)[:0].tolist()) for f in R}
def key(f):
    out=set()
    for t in R[f]:
        if len(t['spk'])>4: out.add(tuple(np.round(np.diff(t['spk'][:5]),1)))
    return out
K={f:key(f) for f in R};n=0
for i,a in enumerate(F):
    for b in F[i+1:]:
        o=len(K[a]&K[b])
        if o>2: print('dup',a,b,o)
print('dup check done'); print('unsorted',[f for f in R if any((np.diff(t['spk'])<0).any() for t in R[f])])
print('spk outside trial',sum(((t['spk']<t['st'])|(t['spk']>t['sp'])).sum() for f in R for t in R[f]))
E
v/bin/python -I dup.py
```

```
AbuStim_70C_31_01_18_17h22 name diff 9.0 clock diff 9.0 gap 1.9 
AbuStim_70C_31_01_18_18h28 name diff 66.0 clock diff 65.3 gap 0.1 
AbuStim_70C_01_02_18_17h28 name diff 12.0 clock diff 11.3 gap 5.6 
AbuStim_70C_02_02_18_18h48 name diff 12.0 clock diff 11.4 gap 6.1 
AbuStim_70C_05_02_18_16h33 name diff 18.0 clock diff 18.8 gap 10.8 
AbuStim_70C_05_02_18_17h31 name diff 58.0 clock diff 57.3 gap 0.2 
AbuStim_70C_06_02_18_18h19 name diff 25.0 clock diff 25.1 gap 16.3 
AbuStim_70C_08_02_18_17h55 name diff 20.0 clock diff 20.0 gap 10.8 
AbuStim_70C_08_02_18_18h25 name diff 30.0 clock diff 29.7 gap 0.1 
AbuStim_70C_08_02_18_18h55 name diff 30.0 clock diff 30.5 gap 0.1 
AbuStim_70C_12_02_18_19h25 name diff 37.0 clock diff 36.3 gap 15.7 
AbuStim_70C_13_02_18_19h04 name diff 16.0 clock diff 16.1 gap 7.0 
AbuStim_70C_22_02_18_17h58 name diff 63.0 clock diff 62.8 gap 52.3 
AbuStim_70C_22_02_18_19h00 name diff 62.0 clock diff 62.0 gap 0.1 
AbuStim_70C_23_02_18_17h30 name diff 20.0 clock diff 19.7 gap 8.4 
AbuStim_70C_23_02_18_18h03 name diff 33.0 clock diff 32.6 gap 0.1 
AbuStim_70C_26_02_18_18h27 name diff 47.0 clock diff 47.2 gap 37.7 
AbuStim_70C_26_02_18_18h57 name diff 30.0 clock diff 29.7 gap 0.1 
AbuStim_70C_27_02_18_19h07 name diff 23.0 clock diff 23.0 gap 10.6 
AbuStim_70C_27_02_18_19h41 name diff 34.0 clock diff 34.5 gap 0.1 
[... 51 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/0109c1ea93b09910a5250fe0f01b3292/dataviz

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
cd  sed -n 1,60p entries/chan-2024/chan.py; cat entries/chan-2024/entry.yaml; grep -n "_local_data" -A14 tools/entry.py | head -40
```

```
"""Loading and measures for Chan et al. (2024), Science 383, 607, on Dryad doi:10.5061/dryad.vt4b8gtzk.

The Dryad version read is 289757 (the only published version, 2024-04-22). Dryad downloads need a
token, so the files are staged before the run in /tmp/dryad/vt4b8gtzk/289757/ and read there, in
place (docs/archives.md, "Dryad"). Their SHA-256 digests are checked against Dryad's public file
list by `check_dryad_files`.

Data that the Dryad deposit lacks (the Fig. 2D raw Vocus traces, the Fig. 3B wind tunnel sheet, the
fruit-set counts in the Fig. 1E R script, and the GEOS-Chem output) are read from the paper's own
code release on Zenodo, record 8411927 (doi:10.5281/zenodo.8411927, the paper's ref. 41), streamed
from the record's zip. The recognition distances also need the model's bottom-level wind and the
Table S13 city coordinates, which neither deposit holds; they are read from GEOS-Chem's processed
MERRA-2 files and from the UN World Urbanization Prospects 2018 (`merra2_bottom_wind`,
`table_s13_cities`).

Where each parameter comes from is said beside it: the claim's criterion (claims/chan-2024.yaml),
a passage of the paper ("SM" is the Supplementary Materials, "MM" its Materials and Methods), the
paper's code (the Dryad notebook Fig_S4_Table_S9_VOCUS_analysis_and_plotting.ipynb, or the Zenodo
R script), an assumption, or a standard choice that cannot change a result.
"""
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A14 "categorical" /tmp/claude-1001/bundled-skills/2.1.354/0109c1ea93b09910a5250fe0f01b3292/dataviz/references/palette.md | head -40
cd  mkdir -p entries/romero-2022; cat > entries/romero-2022/ctbs.py <<'E'
"""Loading and measures for Romero, Merken, Janssen & Davare (2022), eLife, on Dryad doi:10.5061/dryad.ns1rn8pvr.

The version read is 203399, the only one Dryad's public API lists as published. Dryad downloads need a token,
so the workflow stages the files before a run and they are read in place (docs/archives/dryad.md).
`check_files` compares what was staged with Dryad's public list, name by name and by SHA-256.

Where each parameter comes from:
- Which file is pre-cTBS, post-cTBS, or used for which figure: the deposit's README.md, parsed at run time.
- Alignment (PULSE_MS): the MATLAB lines in README.md, "It can be used to realign the spikes on the sTMS
  artifact: if condition == 1 ... evt = light(1) + stimOffset + 12". This is the only code deposited. The Methods
  (Data analysis, paragraph 1) align stimulation trials on the pulse and no-stimulation trials "on the same time
  bin", so the same shift is given to both trial types. Alignment on light onset itself is run as the other
  reading.
- Baseline: 800 ms before the pulse (Methods, Data analysis, paragraph 1).
- Response window: the first 40 ms (Methods, Data analysis, paragraph 3; Results, Effect of cTBS on individual
  neurons, paragraph 3), and 12 to 40 ms from light onset as the claims file's reading O5b.
- Time zero: the first trial after cTBS. The files hold no cTBS time. Methods, Stimulation protocol: "Phase three
  started immediately after cTBS". A time zero at the end of the pre-cTBS file is a variant.
- Epochs: 10 min intervals from time zero (Figure 5 legend). The pre-cTBS epoch is the whole pre-cTBS file.
- Trials: completed trials (Answer = 1, "1 when the animal performs a correct trial", README.md) with a light
  onset.
- Rank sum test: normal approximation with tie and continuity corrections, as MATLAB's ranksum gives a z value
  (Methods: analyses were in MATLAB; the paper prints z).
"""
import datetime as dt
import hashlib
import io
import re
from pathlib import Path

import numpy as np
import requests
from scipy import io as sio
from scipy.stats import norm, rankdata, wilcoxon

DRYAD_ID, DRYAD_VERSION = "ns1rn8pvr", "203399"
STAGED = Path("/tmp")
DIR = STAGED / "dryad" / DRYAD_ID / DRYAD_VERSION
PULSE_MS = 12
STIM_CODE = 2          # Condition of trials whose stimulator type is 'lighton'; see the notebook's data check
EPOCHS = range(1, 7)

# name -> (shift of time zero from light onset, window start, window end, subtract the baseline)
READINGS = {
    "pulse, 0-40, net": (PULSE_MS, 0, 40, True),       # best supported; adopted
    "pulse, 0-40, raw": (PULSE_MS, 0, 40, False),
    "light, 0-40, net": (0, 0, 40, True),
    "light, 0-40, raw": (0, 0, 40, False),
    "light, 12-40, net": (0, 12, 40, True),
    "light, 12-40, raw": (0, 12, 40, False),
}
MAIN = "pulse, 0-40, net"


# ------------------------------------------------------------------ files

def dryad_list():
    """Dryad's public file list: name -> (size, SHA-256)."""
    out, url = {}, f"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files?per_page=100"
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out |= {f["path"]: (f["size"], f["digest"]) for f in j["_embedded"]["stash:files"]}
        nxt = j["_links"].get("next")
        url = "https://datadryad.org" + nxt["href"] if nxt else None
    return out


def check_files(listed):
    """(staged and matching: name -> SHA-256, staged but different, listed but not staged)."""
    good, bad = {}, []
    for p in sorted(DIR.iterdir()):
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        if p.name in listed and listed[p.name][1] == digest:
            good[p.name] = digest
        else:
            bad.append(p.name)
    return good, bad, sorted(set(listed) - set(good))


def readme_lists():
    """The README's file lists: (figure group, 'pre' | 'post' | 'visual') -> names without .mat, as listed."""
    out, group, part = {}, None, None
    for line in (DIR / "README.md").read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if m := re.match(r"Figures? (\d)", line):
            group = {"2": "examples", "4": "population", "7": "task", "8": "ninety"}[m[1]]
            part = "visual" if group == "task" else part
        elif re.match(r"Pre-cTBS", line):
            part = "pre"
        elif re.match(r"Post-cTBS", line):
            part = "post"
        elif m := re.match(r"(?:Abu|Yetti)Stim_70C_\S+", line):
            out.setdefault((group, part), []).append(m[0])
    return out


def monkey(name):
    return {"Abu": "A", "Yetti": "Y"}[name.split("Stim")[0]]


def named_time(name):
    """The recording's start in its file name: DD_MM_YY_HHhMM."""
    d, m, y, h, mi = map(int, re.search(r"(\d\d)_(\d\d)_(\d\d)_(\d\d)h(\d\d)", name).groups())
    return dt.datetime(2000 + y, m, d, h, mi)


def load(name):
    """One file as a dict of per-trial arrays; spike times stay in ms on the file's own clock."""
    d = sio.loadmat(io.BytesIO((DIR / f"{name}.mat").read_bytes()), squeeze_me=True, struct_as_record=False)["d"]
    first = lambda x: float(np.atleast_1d(x)[0]) if np.size(x) else np.nan
    T = np.atleast_1d(d.trial)
    a = [t.dsp_data for t in T]
    s = [t.stimul_data.stimulator for t in T]
    return dict(
        name=name,
        condition=np.array([int(x.Condition) for x in a]),
        kind=np.array([str(x.type) for x in s]),
        offset=np.array([first(x.offset) for x in s]),
        start=np.array([first(x.Start) for x in a]), stop=np.array([first(x.Stop) for x in a]),
        answer=np.array([first(x.Answer) for x in a]),
        led=np.array([first(x.Led) for x in a]),
        light=np.array([first(x.Light) for x in a]),
        photo=np.array([first(x.PhotoEvents) for x in a]),
        spikes=[np.atleast_1d(x.SpikeEvents).astype(float) for x in a],
        fields=list(a[0]._fieldnames), stim_fields=list(T[0].stimul_data._fieldnames))


# ---------------------------------------------------------------- neurons

def group_neurons(pre, post):
    """pre name -> its post-cTBS names: those of the same monkey and day after it and up to the next pre."""
    out = {}
    for p in sorted(set(pre), key=lambda n: (monkey(n), named_time(n))):
        same = [q for q in pre if monkey(q) == monkey(p) and named_time(q).date() == named_time(p).date()]
        later = [named_time(q) for q in same if named_time(q) > named_time(p)]
        end = min(later) if later else dt.datetime.max
        # A file listed both as post-cTBS and as the next pre-cTBS file (10_04_18_17h18) belongs to both.
        out[p] = sorted({q for q in post if monkey(q) == monkey(p) and named_time(q).date() == named_time(p).date()
                         and named_time(p) < named_time(q) <= end}, key=named_time)
    return out


class Neuron:
    """Completed trials of one pre-cTBS file and its post-cTBS files, spikes in ms from light onset."""

    def __init__(self, pre, posts, files, zero="first post trial"):
        self.name, self.posts, self.monkey = pre, posts, monkey(pre)
        A, B = files[pre], [files[p] for p in posts]
        self.pre_minutes = (A["stop"][-1] - A["start"][0]) / 6e4
        t, stim, spikes, dur = [np.full(len(A["start"]), np.nan)], [A["condition"] == STIM_CODE], list(A["spikes"]), []
        light, ok = [A["light"]], [(A["answer"] == 1) & np.isfinite(A["light"])]
        stop, start = [A["stop"]], [A["start"]]
        # Minutes since the first post trial. The clock runs on from file to file; where it restarts, the times
        # in the file names place the file (they agree with the clock to within about 4 min elsewhere).
        self.restarts, ref = [], None
        for f in B:
            m = f["start"] / 6e4
            if ref is None:
                shift = -m[0]
            elif m[0] < ref[0]:
                self.restarts.append(f["name"])
                shift = (named_time(f["name"]) - named_time(B[0]["name"])).total_seconds() / 60 - m[0]
            t.append(m + shift)
            ref = m[0], shift
            stim.append(f["condition"] == STIM_CODE)
            spikes += f["spikes"]
            light.append(f["light"])
            ok.append((f["answer"] == 1) & np.isfinite(f["light"]))
            stop.append(f["stop"])
            start.append(f["start"])
        self.gap = np.nan
        if B:
            self.gap = (B[0]["start"][0] - A["stop"][-1]) / 6e4
            if self.gap < 0:
                self.gap = (named_time(B[0]["name"]) - named_time(pre)).total_seconds() / 60 - self.pre_minutes
        light, ok = np.concatenate(light), np.concatenate(ok)
        self.t = np.concatenate(t)[ok]
        if zero == "end of pre":
            self.t = self.t + self.gap
        self.stim = np.concatenate(stim)[ok]
        self.end = (np.concatenate(stop) - light)[ok]
        self.begin = (np.concatenate(start) - light)[ok]
        keep = np.flatnonzero(ok)
        self.n_dropped = int((~ok).sum())
        n = np.array([len(spikes[i]) for i in keep])
        self.trial = np.repeat(np.arange(len(keep)), n)
        self.spk = np.concatenate([spikes[i] - light[i] for i in keep])
        self.n = len(keep)

    def rate(self, a, b):
        """Spikes/s per trial between a and b ms from light onset."""
        w = (self.spk >= a) & (self.spk < b)
        return np.bincount(self.trial[w], minlength=self.n) * 1000 / (b - a)

    def where(self, epoch, stim=True):
        """Trials of an epoch (0 = pre-cTBS, k = the kth 10 min after cTBS); stim None for both types."""
        e = np.isnan(self.t) if epoch == 0 else (self.t >= 10 * (epoch - 1)) & (self.t < 10 * epoch)
        return e if stim is None else e & (self.stim == stim)

    def baseline(self, reading=MAIN):
        s = READINGS[reading][0]
        return self.rate(s - 800, s)

    def response(self, reading=MAIN):
        s, a, b, net = READINGS[reading]
        return self.rate(s + a, s + b) - (self.baseline(reading) if net else 0)


# ------------------------------------------------------------------ tests

def ranksum(x, y):
    """Two-sided rank sum test of x against y: (z, p). z > 0 when x is larger. nan with fewer than 2 values."""
    n, m = len(x), len(y)
    if min(n, m) < 2:
        return np.nan, np.nan
    v = np.concatenate([x, y])
    N = n + m
    ties = np.unique(v, return_counts=True)[1].astype(float)
    var = n * m / 12 * (N + 1 - (ties**3 - ties).sum() / (N * (N - 1)))
    if var <= 0:
        return 0.0, 1.0
    d = rankdata(v)[:n].sum() - n * (N + 1) / 2
    z = (d - 0.5 * np.sign(d)) / np.sqrt(var)
    return float(z), float(2 * norm.sf(abs(z)))


def signedrank(x, y):
    """p of the two-sided signed rank test of paired x and y."""
    d = np.asarray(x) - np.asarray(y)
    return float(wilcoxon(d).pvalue) if (d != 0).sum() > 5 else np.nan


def per_neuron(neurons, measure, stim=True):
    """Pre-against-post test in each neuron and epoch: z (positive = higher after cTBS), p and the means.
    measure(neuron) gives one value per trial."""
    z, p, mean = (np.full((len(neurons), k), np.nan) for k in (7, 7, 7))
    for i, n in enumerate(neurons):
        v = measure(n)
        pre = v[n.where(0, stim)]
        mean[i, 0] = pre.mean()
        for e in EPOCHS:
            post = v[n.where(e, stim)]
            if len(post) >= 2:
                z[i, e], p[i, e] = ranksum(post, pre)
                mean[i, e] = post.mean()
    return z, p, mean


def reduction(mean, e):
    """Percent reduction from pre in epoch e over neurons with both: (ratio of averages, mean of percents)."""
    k = np.isfinite(mean[:, e])
    a, b = mean[k, 0], mean[k, e]
    with np.errstate(divide="ignore", invalid="ignore"):
        each = 100 * (1 - b / a)
    return 100 * (1 - b.mean() / a.mean()), float(np.mean(each[np.isfinite(each)]))


def low_frequency_power(neuron, where, a=-800, b=800, relative=False):
    """Mean power below 5 Hz of 1 ms spike trains, each trial's mean removed, averaged over trials. An assumption:
    the paper does not describe its estimator."""
    idx = np.flatnonzero(where)
    pos = np.full(neuron.n, -1)
    pos[idx] = np.arange(len(idx))
    X = np.zeros((len(idx), b - a))
    k = (neuron.spk >= a) & (neuron.spk < b) & (pos[neuron.trial] >= 0)
    np.add.at(X, (pos[neuron.trial[k]], np.floor(neuron.spk[k] - a).astype(int)), 1)
    P = (np.abs(np.fft.rfft(X - X.mean(1, keepdims=True), axis=1))**2 / (b - a) * 1000).mean(0)
    f = np.fft.rfftfreq(b - a, 0.001)
    low = P[(f > 0) & (f < 5)].mean()
    return low / P[f > 0].mean() if relative else low
E
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
22-  /* ...only the roles this chart uses */
23-}
24-@media (prefers-color-scheme: dark) {
25-  :root:where(:not([data-theme="light"])) .viz-root {
26-    color-scheme: dark;
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
31-  }
32-}
33-:root[data-theme="dark"] .viz-root {
34-  color-scheme: dark;
35-  --surface-1:      #191919;
--
47:## Categorical palette
48-
49-Both modes are selected. The dark column is the same eight hues stepped for the
50-dark surface, not a separate palette:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > entries/romero-2022/requirements.in <<'E'
matplotlib
numpy
pandas
requests
scipy
E
cat > entries/romero-2022/entry.yaml <<'E'
schema_version: 1
name: romero-2022
type: reproduction
title: Continuous theta-burst stimulation and macaque parietal neurons (Romero et al. 2022)
description: Tests findings of Romero, Merken, Janssen and Davare (2022) on Dryad
  doi:10.5061/dryad.ns1rn8pvr (version 203399), which holds spike and trial times of single units in
  parietal area PFG before and after continuous theta-burst stimulation. Only 100 of the version's
  226 files had been staged for this run, all of monkey A's and 4 of monkey Y's. The two example
  neurons of Figure 2 are tested. The claims on all 86 neurons are blocked, and what monkey A's
  neurons show for them is given as a partial result.
license: Apache-2.0
notebooks:
- path: reproduce_romero_2022.ipynb
  title: Reproducing Romero et al. (2022) from Dryad ns1rn8pvr
  runtime_minutes: 2
helpers:
- ctbs.py
related:
- id: dryad:ns1rn8pvr/203399
  relation: uses_data
- id: doi:10.7554/elife.65536
  relation: reproduces
E
cat > $TMPDIR/w/build.py <<'E'
import nbformat as nf,sys,os,json
C=[]
def md(s): C.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*tags): C.append(nf.v4.new_code_cell(s.strip(),metadata={'tags':list(tags)} if tags else {}))
T=json.load(open(os.environ['TMPDIR']+'/w/text.json')) if os.path.exists(os.environ['TMPDIR']+'/w/text.json') else {}
def concl(k):
    if k in T: md(T[k])
md(T.get('header','# header'))
code('''
import warnings
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import pearsonr, spearmanr
import ctbs
from ctbs import READINGS, MAIN, EPOCHS, ranksum, signedrank, per_neuron, reduction
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 300)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c",
                     "legend.frameon": False, "font.size": 9})
BLUE, ORANGE = "#257de0", "#f47230"

listed = ctbs.dryad_list()
staged, bad, absent = ctbs.check_files(listed)
print(f"Dryad {ctbs.DRYAD_ID}, version {ctbs.DRYAD_VERSION}: {len(listed)} files listed, {len(staged)} staged with the listed SHA-256, "
      f"{len(bad)} staged with another, {len(absent)} not staged")
mats = [n[:-4] for n in staged if n.endswith(".mat")]
for m in "AY":
    inn = [n for n in listed if n.endswith(".mat") and ctbs.monkey(n) == m]
    print(f"  monkey {m}: {sum(n in staged for n in inn)} of {len(inn)} data files staged")
COMPLETE = [m for m in "AY" if not any(n.endswith(".mat") and ctbs.monkey(n) == m for n in absent)]
print("monkeys with every file of the version staged:", COMPLETE)
print("\\nSHA-256 of each file read:")
for n, h in staged.items(): print(h, n)
''')
md('''## Data check

What was loaded, and each description checked against the values. Times in the files are in ms.''')
code('''
files = {n: ctbs.load(n) for n in mats}
lists = ctbs.readme_lists()
pop = ctbs.group_neurons(lists["population", "pre"], [p for p in set(lists["population", "post"]) if p + ".mat" in listed])
have = lambda pre, posts: pre in files and all(p in files for p in posts)
neurons = [ctbs.Neuron(p, q, files) for p, q in pop.items() if have(p, q) and q]
no_post = [p for p, q in pop.items() if p in files and not q]
print("recordings listed as pre-cTBS for the population figures:", {m: sum(ctbs.monkey(p) == m for p in pop) for m in "AY"})
print("loaded with post-cTBS files:", {m: sum(n.monkey == m for n in neurons) for m in "AY"}, "| loaded, but with no post-cTBS file in the version:", no_post)

trials = pd.concat([pd.DataFrame({k: f[k] for k in ("condition", "kind", "offset", "start", "stop", "answer", "led", "light", "photo")}).assign(
    file=f["name"], n_spikes=[len(s) for s in f["spikes"]]) for f in files.values()])
print("\\ntrials:", len(trials), "in", len(files), "files; spikes:", trials.n_spikes.sum())
print(trials.groupby(["condition", "kind", "offset"]).size().rename("trials").reset_index().to_string(index=False))
print("Answer codes:", trials.answer.value_counts().to_dict(), "| no light onset:", int(trials.light.isna().sum()))
q = lambda x: np.nanpercentile(x, [0, 1, 50, 99, 100]).round(1).tolist()
print("\\nms, percentiles 0, 1, 50, 99, 100")
print("  trial start to light onset  ", q(trials.light - trials.start), " (the 800 ms baseline and the 12 ms shift fit)")
print("  fixation point to light     ", q(trials.light - trials.led), " (paper: 500)")
print("  light onset to trial stop   ", q(trials["stop"] - trials.light), " (paper: 1300)")
print("  photocell to light onset    ", q(trials.photo - trials.light))
inside = sum(((s < a) | (s > b)).sum() for f in files.values() for s, a, b in zip(f["spikes"], f["start"], f["stop"]))
print("spikes outside their trial:", int(inside), "| files with unsorted spikes:", sum(any((np.diff(s) < 0).any() for s in f["spikes"]) for f in files.values()))
overlap = sum((f["start"][1:] < f["stop"][:-1]).any() for f in files.values())
print("files with overlapping trials:", overlap)

# Recordings deposited twice: runs of four interspike intervals shared by two files
runs = {n: {tuple(np.round(np.diff(s[:5]), 1)) for s in f["spikes"] if len(s) > 4} for n, f in files.items()}
names = list(runs)
shared = [(a, b, len(runs[a] & runs[b])) for i, a in enumerate(names) for b in names[i+1:] if len(runs[a] & runs[b]) > 2]
print("pairs of files sharing more than two spike patterns (duplicates):", shared)

a = [n for n in neurons if n.monkey == "A"]
print("\\nmonkey A, completed trials per neuron, median (range)")
for e in range(7):
    c = np.array([[n.where(e, s).sum() for s in (True, False)] for n in a])
    print(f"  {'pre' if e == 0 else f'{10*e} min':>7}: stimulation {np.median(c[:,0]):.0f} ({c[:,0].min()}-{c[:,0].max()}), no stimulation {np.median(c[:,1]):.0f} ({c[:,1].min()}-{c[:,1].max()})")
print("trials dropped (not completed, or no light onset):", sum(n.n_dropped for n in a), "of", sum(n.n_dropped + n.n for n in a))
''','sanity')
md('''### Do the spikes share the clock of the trial events?

The spike rate around light onset, pooled over monkey A's pre-cTBS files. In stimulation trials spikes vanish for about
12 ms around light onset, where the pulse artifact was removed, and the rate then rises. No-stimulation trials show
neither, so the spikes, the light and the condition codes share one clock.''')
code('''
def psth(ns, stim, lo=-40, hi=100):
    h = np.zeros(hi - lo); k = 0
    for n in ns:
        w = n.where(0, stim); k += w.sum()
        h += np.histogram(n.spk[w[n.trial]], np.arange(lo, hi + 1))[0]
    return h, k
for stim in (True, False):
    h, k = psth(a, stim)
    print("stimulation   " if stim else "no stimulation", k, "trials; spikes per ms from -10 to 19 ms:", h[30:60].astype(int).tolist())
h, k = psth(a, True)
r = lambda lo, hi: h[lo+40:hi+40].mean() / k * 1000
print(f"stimulation trials, spikes/s: -40 to -4 ms {r(-40,-4):.1f}; -3 to 7 ms {r(-3,7):.1f}; 12 to 52 ms {r(12,52):.1f}; 52 to 100 ms {r(52,100):.1f}")
''','finding-pulse-time')
md('''## Problems found in the deposit

Each cell loads what it needs and prints the values that show the problem.''')
code('''
in_readme = {n for v in ctbs.readme_lists().values() for n in v}
in_version = {n[:-4] for n in ctbs.dryad_list() if n.endswith(".mat")}
print("named in README.md, not in the version:", sorted(in_readme - in_version))
print("in the version, not named in README.md:", sorted(in_version - in_readme))
print("population recordings left with no post-cTBS file:", [p for p, q in pop.items() if not q])
''','finding-files-absent')
code('''
print("fields of a trial:", files[mats[0]]["fields"], files[mats[0]]["stim_fields"])
g = pd.DataFrame([(n.name, n.pre_minutes, n.gap) for n in neurons if n.monkey == "A"], columns=["pre_file", "pre_minutes", "gap_minutes"])
print("minutes between the last pre-cTBS trial and the first post-cTBS trial, monkey A")
print(g.sort_values("gap_minutes")[["pre_file", "gap_minutes"]].round(1).to_string(index=False))
print("median %.1f, range %.1f to %.1f; over 15 min in %d of %d" % (g.gap_minutes.median(), g.gap_minutes.min(), g.gap_minutes.max(), (g.gap_minutes > 15).sum(), len(g)))
''','finding-ctbs-time')
code('''
print("length of the pre-cTBS file, minutes: median %.1f, range %.1f to %.1f; 15 min or more in %d of %d" % (
    g.pre_minutes.median(), g.pre_minutes.min(), g.pre_minutes.max(), (g.pre_minutes >= 15).sum(), len(g)))
''','finding-pre-length')
code('''
for n in neurons:
    if n.monkey == "A":
        c = [int(n.where(e, True).sum()) for e in EPOCHS]
        if min(c) < 10:
            print(n.name, "stimulation trials in the six 10 min epochs:", c, "| post-cTBS files:", n.posts)
''','finding-epochs-missing')
code('''
pre, post = lists["population", "pre"], lists["population", "post"]
both = sorted(set(pre) & set(post))
print("listed both as pre-cTBS and as post-cTBS:", both)
for b in both:
    print({p: q for p, q in pop.items() if p == b or b in q})
    before = [p for p, q in pop.items() if b in q][0]
    f = [files[x] for x in (before, pop[before][0], b, pop[b][0])]
    for x in f:
        k = (x["answer"] == 1) & np.isfinite(x["light"])
        base = np.mean([((s >= l - 800) & (s < l)).sum() / 0.8 for s, l, u in zip(x["spikes"], x["light"], k) if u])
        print(f"  {x['name']}: {k.sum()} trials, baseline {base:.1f} spikes/s, first trial at {x['start'][0]/6e4:.1f} min on its clock")
''','finding-file-used-twice')
code('''
v = lists["task", "visual"]
c = lambda k: {m: len({n for n in lists[k] if ctbs.monkey(n) == m}) for m in "AY"}
print("population, pre-cTBS recordings listed:", c(("population", "pre")), "(paper: A 35, Y 51)")
print("90 min, pre-cTBS recordings listed:    ", c(("ninety", "pre")), "(paper: 34 in all)")
days = {k: {(ctbs.monkey(n), ctbs.named_time(n).date()) for n in lists["ninety", k]} for k in ("pre", "post")}
print("90 min, days with a pre but no post file, and the reverse:", [(m, str(d)) for m, d in days["pre"] - days["post"]], [(m, str(d)) for m, d in days["post"] - days["pre"]])
owner = {q: p for p, qs in pop.items() for q in [p, *qs]}
print("task-related, files listed:", len(v), "| distinct recordings they belong to:", len({owner.get(x, x) for x in v}), "(paper: 18 neurons)")
print("listed more than once in the population lists:", sorted({x for x in pre + post if (pre + post).count(x) > 1} - set(both)))
''','finding-lists-differ')
code('''
import re
print([l.strip()[:190] for l in (ctbs.DIR / "README.md").read_text(encoding="utf-8-sig").splitlines() if re.match(r"\\s*var1:", l)])
print("codes in the files:", trials.groupby("condition").kind.unique().apply(list).to_dict())
''','finding-condition-code')
code('''
for n in neurons:
    for x in n.restarts:
        i = ([n.name] + n.posts).index(x); prev = ([n.name] + n.posts)[i-1]
        print(f"{prev} ends at {files[prev]['stop'][-1]/6e4:.1f} min; {x} starts at {files[x]['start'][0]/6e4:.1f} min")
f1 = {n.name: n for n in neurons}
for p, q in pop.items():
    if p in files and q and q[0] in files and files[q[0]]["start"][0] < files[p]["start"][0]:
        print(f"{p} ends at {files[p]['stop'][-1]/6e4:.1f} min; {q[0]} starts at {files[q[0]]['start'][0]/6e4:.1f} min")
''','finding-clock-restart')

md('''## The two example neurons of Figure 2

The README names three recordings for Figures 2 and 3. Two are monkey A's; the third, monkey Y's, was not staged. Which is
which is settled by the reported z values, as the claims file says: for every loaded neuron, the distance is the summed
absolute difference between its z values and the seven of Figure 2A, or the six of Figure 2B, by size.''')
code('''
def z_values(n, reading, visual=False):
    """z of pre against post (positive when higher after cTBS) and of stimulation against no stimulation, per epoch."""
    v = n.response(reading)
    pp = {e: ranksum(v[n.where(e, True)], v[n.where(0, True)]) for e in EPOCHS}
    sn = {e: ranksum(v[n.where(e, True)], v[n.where(e, False)]) for e in range(7)}
    return pp, sn
PRINTED = {"2A": [("pp", 1, 3.88), ("sn", 1, 1.81), ("sn", 2, 4.99), ("sn", 3, 6.58), ("sn", 4, 5.27), ("sn", 5, 4.74), ("pp", 6, 1.63)],
           "2B": [("pp", 1, 0.61), ("sn", 2, 0.84), ("sn", 3, 0.20), ("pp", 4, 2.24), ("pp", 5, 2.68), ("pp", 6, 2.61)]}
def distance(n, fig, reading):
    pp, sn = z_values(n, reading)
    return sum(abs(abs((pp if k == "pp" else sn)[e][0]) - z) for k, e, z in PRINTED[fig])
example_names = [p for p in lists["examples", "pre"]]
print("named for Figures 2 and 3:", example_names, "| staged:", [p for p in example_names if p in files])
D = pd.DataFrame([{"neuron": n.name, "2A": distance(n, "2A", MAIN), "2B": distance(n, "2B", MAIN)} for n in neurons])
for fig in ("2A", "2B"):
    print(f"\\nnearest to the values of Figure {fig} (reading '{MAIN}'):")
    print(D.dropna().sort_values(fig).head(4)[["neuron", fig]].round(2).to_string(index=False))
EX = {fig: next(n for n in neurons if n.name == D[D.neuron.isin(example_names)].sort_values(fig).neuron.iloc[0]) for fig in ("2A", "2B")}
print("\\nused:", {k: v.name for k, v in EX.items()})

def show(fig):
    n = EX[fig]; rows = []
    for r in READINGS:
        pp, sn = z_values(n, r); v = n.response(r)
        for e in range(7):
            rows.append({"reading": r, "epoch": "pre" if e == 0 else f"{10*e} min", "n stim": int(n.where(e, True).sum()), "n none": int(n.where(e, False).sum()),
                         "stim": v[n.where(e, True)].mean(), "none": v[n.where(e, False)].mean(), "z post-pre": pp[e][0] if e else np.nan,
                         "p post-pre": pp[e][1] if e else np.nan, "z stim-none": sn[e][0], "p stim-none": sn[e][1]})
    return pd.DataFrame(rows)
def draw(fig):
    n = EX[fig]; k = np.ones(20) / 20; x = np.arange(-190, 491)
    f, ax = plt.subplots(1, 7, figsize=(13, 2.3), sharey=True); top = 0
    for e, A in enumerate(ax):
        for stim, c, lab in ((True, ORANGE, "stimulation"), (False, BLUE, "no stimulation")):
            w = n.where(e, stim)
            y = np.convolve(np.histogram(n.spk[w[n.trial]], np.arange(-200, 501))[0] / w.sum() * 1000, k, "valid")[:len(x)]
            A.plot(x[:len(y)], y, color=c, lw=1.5, label=lab); top = max(top, y.max())
        A.axvline(0, color="#9c9c9c", lw=.8, ls="--"); A.set_title("pre-cTBS" if e == 0 else f"{10*(e-1)}-{10*e} min", fontsize=9)
    ax[0].set_ylabel("spikes/s"); ax[3].set_xlabel("ms from light onset (20 ms boxcar)"); ax[0].legend(fontsize=7, loc="upper left")
    ax[0].set_ylim(0, top * 1.35); f.suptitle(f"Figure {fig} neuron, {n.name}", x=.01, ha="left", fontsize=10); f.tight_layout(); plt.show()
    print(f"plotted rates run from 0 to {top:.0f} spikes/s; none is outside the axes")
''')
md('''### fig2a-immediate-reduction-recovery

> In a first example neuron cTBS reduced the sTMS-evoked response at once, so that stimulation and no-stimulation trials no longer
> differed in the first 10 min; the response then recovered gradually and returned to its pre-cTBS level at 60 min.

Reproduced when (i) the response is significantly below pre at 10 min, (ii) the trial types do not differ at 10 min, (iii) they differ
at 20 to 50 min, and (iv) the response does not differ from pre at 60 min. Partially reproduced when (i) and (iv) hold and one other fails.''')
code('''
draw("2A"); t2a = show("2A"); print(t2a.round(3).to_string(index=False))
def judge_a(pp, sn):
    return [pp[1][1] < .05 and pp[1][0] < 0, sn[1][1] >= .05, all(sn[e][1] < .05 for e in (2, 3, 4, 5)), pp[6][1] >= .05]
def verdict_a(c): return "reproduced" if all(c) else "partially" if c[0] and c[3] and sum(c) == 3 else "not reproduced"
print("\\nconditions (i) to (iv) under each reading")
for r in READINGS:
    c = judge_a(*z_values(EX["2A"], r)); print(f"  {r:18s}", c, verdict_a(c), "<- adopted" if r == MAIN else "")
alt = ctbs.Neuron(EX["2A"].name, EX["2A"].posts, files, zero="end of pre")
print("variant, time zero at the end of the pre-cTBS file (%.1f min earlier): trials in the first epoch %d;" % (alt.gap, alt.where(1, True).sum()), "the claim's first epoch cannot be tested" if alt.where(1, True).sum() < 2 else judge_a(*z_values(alt, MAIN)))
v = EX["2A"].response(); b = EX["2A"].baseline()
print("printed z against this attempt's, by size:", [(f"{k}{e}", z, round(abs((z_values(EX['2A'], MAIN)[0 if k == 'pp' else 1])[e][0]), 2)) for k, e, z in PRINTED["2A"]])
print("baseline in stimulation trials, spikes/s, pre and six epochs:", [round(b[EX["2A"].where(e, True)].mean(), 1) for e in range(7)])
''','claim:fig2a-immediate-reduction-recovery')
concl('2a')
md('''### fig2b-delayed-reduction-hyperexcitability

> A second example neuron was unaffected in the first 10 min after cTBS, lost its sTMS response at 20 and 30 min while it kept its visual
> response, was hyperexcitable at 40 and 50 min, and returned to its pre-cTBS level at 60 min.

Reproduced when there is no change from pre at 10 min, no difference between trial types at 20 and at 30 min, a response significantly
above pre at 40 and at 50 min, and no difference from pre at 60 min. Partially reproduced when all hold but the last.''')
code('''
draw("2B"); t2b = show("2B"); print(t2b.round(3).to_string(index=False))
def judge_b(pp, sn):
    up = lambda e: pp[e][1] < .05 and pp[e][0] > 0
    return [pp[1][1] >= .05, sn[2][1] >= .05, sn[3][1] >= .05, up(4), up(5), pp[6][1] >= .05]
def verdict_b(c): return "reproduced" if all(c) else "partially" if all(c[:5]) else "not reproduced"
print("\\nconditions at 10, 20, 30, 40, 50 and 60 min under each reading")
for r in READINGS:
    c = judge_b(*z_values(EX["2B"], r)); print(f"  {r:18s}", c, verdict_b(c), "<- adopted" if r == MAIN else "")
print("printed z against this attempt's, by size:")
for r in ("pulse, 0-40, net", "pulse, 0-40, raw"):
    Z = z_values(EX["2B"], r); print("  ", r, [(f"{k}{e}", z, round(abs(Z[0 if k == "pp" else 1][e][0]), 2)) for k, e, z in PRINTED["2B"]])
print("printed for 60 min: z = -2.61, p = 0.08; two-sided p of that z = %.4f" % (2 * ctbs.norm.sf(2.61)))
n = EX["2B"]
print("\\nvisual response, no-stimulation trials, rate after light minus 800 ms baseline (reported, not judged; signed rank over trials)")
for e in (0, 2, 3):
    w = n.where(e, False); b = n.rate(-800, 0)[w]
    for lo, hi in ((0, 80), (100, 500)):
        x = n.rate(lo, hi)[w]; print(f"  {'pre' if e == 0 else str(10*e) + ' min'}, {lo}-{hi} ms: {x.mean() - b.mean():+.1f} spikes/s, p = {signedrank(x, b):.2g}")
''','claim:fig2b-delayed-reduction-hyperexcitability')
concl('2b')

md('''## Partial results on the blocked claims

The claims below are about all 86 neurons, or about monkey Y as well. Monkey Y's files were not staged, so these claims are blocked and **none of the
numbers here decides an outcome**. They show what the neurons that could be read give. The groups are built from the
monkeys whose files are all staged, so with the whole version staged the same cells test the claims on both animals.
Printed beside them are the counts the paper's Table 1 gives for monkey A.'''.replace('**',''))
code('''
groups = {m: [n for n in neurons if n.monkey == m] for m in COMPLETE}
if len(COMPLETE) == 2: groups["both"] = neurons
print({k: len(v) for k, v in groups.items()})
resp = {(g, r): per_neuron(ns, lambda n: n.response(r)) for g, ns in groups.items() for r in READINGS}
base = {(g, s): per_neuron(ns, lambda n: n.baseline(), st) for g, ns in groups.items() for s, st in (("stimulation trials", True), ("all trials", None))}
B0 = "stimulation trials"
# stms-responsive-neurons: selection in the pre-cTBS epoch
for g, ns in groups.items():
    every = ns + [ctbs.Neuron(p, [], files) for p in no_post if g in (ctbs.monkey(p), "both")]
    for r in READINGS:
        s = [ranksum(v[n.where(0, True)], v[n.where(0, False)]) for n in every for v in [n.response(r)]]
        print(f"group {g}, {r:18s}: response above no stimulation, p < 0.05, in {sum(p < .05 and z > 0 for z, p in s)} of {len(every)} recordings")
''','partial-selection')
code('''
def count(zp, e, alpha=.05, sign=0):
    z, p, _ = zp; ok = np.isfinite(p[:, e])
    return int(((p[:, e] < alpha) & (z[:, e] * sign >= 0) & ok).sum()), int(ok.sum())
PAPER_A = {"sTMS effect": ((17, 12), (23, 14), (31, 23), (35, 24)), "baseline effect": ((12, 7), (19, 10), (26, 14), (32, 13)),
           "sTMS increased": ((3, 1), (3, 2), (6, 5), (9, 8)), "baseline increased": ((4, 2), (5, 4), (5, 4), (8, 7))}
def table(g):
    rows = []
    for what, src in (("sTMS effect", resp), ("sTMS increased", resp), ("baseline effect", base), ("baseline increased", base)):
        for k in (list(READINGS) if src is resp else ["stimulation trials", "all trials"]):
            for lab, al in (("0.05", .05), ("0.05/6", .05/6), ("0.05/4", .05/4), ("0.05/86", .05/86)):
                if lab not in ("0.05", "0.05/6") and k not in (MAIN, B0): continue
                rows.append({"measure": what, "reading": k, "p <": lab, **{f"{10*e} min": "%d/%d" % count(src[g, k], e, al, 1 if "incr" in what else 0) for e in (1, 2, 4, 6)}})
        if g == "A":
            for i, lab in enumerate(("0.05", "Bonferroni")):
                rows.append({"measure": what, "reading": "PAPER, Table 1", "p <": lab, **{f"{10*e} min": f"{PAPER_A[what][j][i]}/35" for j, e in enumerate((1, 2, 4, 6))}})
    return pd.DataFrame(rows)
for g in groups: print("group", g); print(table(g).to_string(index=False))
for g in groups:
    for r in READINGS:
        both = [((resp[g, r][1][:, e] < .05) & (base[g, B0][1][:, e] < .05)).sum() for e in EPOCHS]
        print(f"group {g}, {r:18s}: both effects, per epoch 10 to 60 min: {[int(x) for x in both]}")
''','partial-table1')
code('''
for g, ns in groups.items():
    N = len(ns)
    for lab, al in (("p < 0.05", .05), ("p < 0.05/6", .05/6)):
        z, p, m = resp[g, MAIN]; up = (p < al) & (z > 0); dn = (p < al) & (z < 0)
        hy = up.any(1); first_up = np.where(hy, up.argmax(1), 99)
        first_dn = np.where(dn.any(1), dn.argmax(1), 99)
        a1 = (hy & (first_dn < first_up)).sum(); b1 = (hy & ~dn.any(1)).sum(); c1 = (hy & (first_up < first_dn) & dn.any(1)).sum()
        zb, pb, _ = base[g, B0]
        print(f"group {g}, {lab}: hyperexcitable at least once {hy.sum()}/{N}, never {N-hy.sum()}/{N}; of these, first less excitable {a1}, only hyperexcitable {b1}, hyper then hypo {c1}; baseline increased at least once {((pb < al) & (zb > 0)).any(1).sum()}/{N}")
    m = resp[g, MAIN][2]; lower = np.where(np.isfinite(m[:, 1:]), m[:, 1:] < m[:, :1], True)
    print(f"group {g}: mean response above pre in at least one epoch {(~lower).any(1).sum()}/{N}; below pre in every epoch recorded {lower.all(1).sum()}/{N}")
''','partial-hyperexcitability')
code('''
def across(mean, e):
    k = np.isfinite(mean[:, e]); z, p = ranksum(mean[k, e], mean[k, 0])
    return z, p, signedrank(mean[k, e], mean[k, 0]), int(k.sum())
def pop_rows(g):
    rows = []
    for what, src in (("sTMS response", resp), ("baseline", base)):
        for (gg, k), (_, _, m) in src.items():
            if gg != g: continue
            for e in EPOCHS:
                z, p, ps, nn = across(m, e); r1, r2 = reduction(m, e)
                rows.append((what, k, 10*e, nn, m[np.isfinite(m[:, e]), 0].mean(), np.nanmean(m[:, e]), r1, r2, z, p, ps))
    return pd.DataFrame(rows, columns=["measure", "reading", "min", "n", "pre", "post", "reduction % (a)", "reduction % (b)", "z", "rank sum p", "signed rank p"])
for g in groups: print("group", g); print(pop_rows(g).round(3).to_string(index=False))
print("paper, monkey A: largest reduction of the sTMS response 29% at 40 min; baseline at 40 min z = 1.86, p = 0.06")
g = COMPLETE[0]; ns = groups[g]; x = np.arange(-190, 291); f, ax = plt.subplots(1, 6, figsize=(13, 2.4), sharey=True); top = 0
def curve(n, e):
    w = n.where(e, True); return np.convolve(np.histogram(n.spk[w[n.trial]], np.arange(-200, 301))[0] / w.sum() * 1000, np.ones(20)/20, "valid")[:len(x)] if w.sum() > 1 else np.full(len(x), np.nan)
pre_c = np.array([curve(n, 0) for n in ns])
for e, A in zip(EPOCHS, ax):
    c = np.array([curve(n, e) for n in ns]); k = np.isfinite(c[:, 0])
    A.plot(x, pre_c[k].mean(0), color=BLUE, lw=1.5, label="pre-cTBS"); A.plot(x, c[k].mean(0), color=ORANGE, lw=1.5, label="post-cTBS")
    top = max(top, pre_c[k].mean(0).max(), c[k].mean(0).max()); A.axvline(0, color="#9c9c9c", lw=.8, ls="--"); A.set_title(f"{10*(e-1)}-{10*e} min, n = {k.sum()}", fontsize=9)
ax[0].set_ylabel("spikes/s"); ax[2].set_xlabel("ms from light onset (20 ms boxcar), stimulation trials"); ax[0].legend(fontsize=7, loc="upper left"); ax[0].set_ylim(0, top*1.35)
f.suptitle(f"Mean over monkey {g}'s neurons", x=.01, ha="left", fontsize=10); f.tight_layout(); plt.show(); print(f"plotted means run up to {top:.0f} spikes/s; none is outside the axes")
''','partial-population')
code('''
print("variant: time zero at the end of the pre-cTBS file, not at the first post-cTBS trial (monkey A)")
alt = [ctbs.Neuron(n.name, n.posts, files, zero="end of pre") for n in neurons if n.monkey == "A"]
za, pa, ma = per_neuron(alt, lambda n: n.response())
for e in EPOCHS:
    k = np.isfinite(pa[:, e]); print(f"  {10*e} min: {k.sum()} neurons with trials, {(pa[k, e] < .05).sum()} changed, reduction of the average {reduction(ma, e)[0]:.1f}%")
''','partial-time-zero')
code('''
for g in groups:
    for r in ("pulse, 0-40, net", "pulse, 0-40, raw"):
        m, b = resp[g, r][2], base[g, B0][2]; out = []
        for e in EPOCHS:
            k = np.isfinite(m[:, e]); x, y = m[k, 0] - m[k, e], b[k, 0] - b[k, e]
            c = pearsonr(x, y); ci = c.confidence_interval(); out.append(f"{c.statistic:.2f} [{ci.low:.2f}, {ci.high:.2f}] rho {spearmanr(x, y)[0]:.2f}")
        print(f"group {g}, {r}: Pearson r of the two changes, 10 to 60 min:", " | ".join(out))
print("paper, 86 neurons: 0.66 | 0.79 | 0.80 | 0.79 | 0.77 | 0.54")
''','partial-correlation')
code('''
def fano(n, w, a, b):
    c = n.rate(a, b)[w] * (b - a) / 1000; return c.var(ddof=1) / c.mean() if len(c) > 1 and c.mean() > 0 else np.nan
def isi(n, w, how):
    k = w[n.trial]; t, s = n.trial[k], n.spk[k]; d = np.diff(s)[np.diff(t) == 0]
    return np.nan if len(d) < 10 else d.mean() if how == "mean" else d.std() / d.mean()
MEASURES = {"Fano, 800 ms baseline": lambda n, w: fano(n, w, -788, 12), "Fano, 40 ms after the pulse": lambda n, w: fano(n, w, 12, 52),
            "mean interval": lambda n, w: isi(n, w, "mean"), "interval CV": lambda n, w: isi(n, w, "cv"),
            "power < 5 Hz, whole trial": lambda n, w: ctbs.low_frequency_power(n, w), "power < 5 Hz, after light": lambda n, w: ctbs.low_frequency_power(n, w, 0, 800),
            "relative power < 5 Hz, whole trial": lambda n, w: ctbs.low_frequency_power(n, w, relative=True)}
rows = []
for g, ns in groups.items():
    for name, fn in MEASURES.items():
        for stim in (True, False):
            v = np.array([[fn(n, n.where(e, stim)) if n.where(e, stim).sum() > 1 else np.nan for e in range(7)] for n in ns])
            for e in EPOCHS:
                k = np.isfinite(v[:, e]) & np.isfinite(v[:, 0])
                rows.append((g, name, "stim" if stim else "none", 10*e, k.sum(), np.median(v[k, 0]), np.median(v[k, e]), ranksum(v[k, e], v[k, 0])[1], signedrank(v[k, e], v[k, 0])))
print(pd.DataFrame(rows, columns=["group", "measure", "trials", "min", "n", "median pre", "median post", "rank sum p", "signed rank p"]).round(3).to_string(index=False))
''','partial-timing')
code('''
def task(n, lo, hi):
    w = n.where(0, False); b, x = n.rate(-800, 0)[w], n.rate(lo, hi)[w]; return x.mean() - b.mean(), signedrank(x, b)
sel = {}
for g, ns in groups.items():
    for lab, E, L in (("Methods 0-80 and 100-500 ms", (0, 80), (100, 500)), ("Figure 7 legend 20-100 and 120-500 ms", (20, 100), (120, 500))):
        t = [(task(n, *E), task(n, *L)) for n in ns]; S = lambda f: sum(f(*x) for x in t)
        sig = lambda x: x[1] < .05; up = lambda x: x[1] < .05 and x[0] > 0
        print(f"group {g}, {lab}: of {len(ns)}, either interval any change {S(lambda a, b: sig(a) or sig(b))}, either increase {S(lambda a, b: up(a) or up(b))}, both any change {S(lambda a, b: sig(a) and sig(b))}, both increase {S(lambda a, b: up(a) and up(b))}")
        sel.setdefault(g, [n for n, (a, b) in zip(ns, t) if up(a) or up(b)])
    named = [n for n in ns if {n.name, *n.posts} & set(lists["task", "visual"])]
    print(f"group {g}: {len(named)} of the neurons are named for Figure 7 in the README; {len(set(named) & set(sel[g]))} of them are selected by 'either increase' (Methods intervals)")
    def peak(n, lo, hi):
        w = n.where(0, False); c = np.convolve(np.histogram(n.spk[w[n.trial]], np.arange(lo, hi + 1))[0], np.ones(40), "valid"); return lo + int(c.argmax())
    for who, sub in (("either increase", sel[g]), ("named in the README", named)):
        for part, lo, hi in (("early 0-80", 0, 80), ("late 100-500", 100, 500)):
            v = np.array([[(n.rate(s, s + 40) - n.baseline())[n.where(e, False)].mean() if n.where(e, False).sum() > 1 else np.nan for e in range(7)] for n in sub for s in [peak(n, lo, hi)]])
            print(f"  {who} ({len(sub)}), {part} ms, 40 ms at the pre-cTBS peak, net; pre {v[:,0].mean():.1f}; post", [f"{np.nanmean(v[:,e]):.1f} (p {signedrank(v[np.isfinite(v[:,e]),e], v[np.isfinite(v[:,e]),0]):.3f})" for e in EPOCHS])
        m = np.array([[n.response()[n.where(e, True)].mean() if n.where(e, True).sum() > 1 else np.nan for e in (0, 3)] for n in sub]); k = np.isfinite(m[:, 1])
        print(f"  {who}: sTMS response pre {m[k,0].mean():.1f}, 30 min {m[k,1].mean():.1f} spikes/s; rank sum p {ranksum(m[k,1], m[k,0])[1]:.3f}, signed rank p {signedrank(m[k,1], m[k,0]):.3f}")
''','partial-task')
code('''
long = ctbs.group_neurons(lists["ninety", "pre"], [p for p in set(lists["ninety", "post"]) if p + ".mat" in listed])
for g in groups:
    L = [ctbs.Neuron(p, q, files) for p, q in long.items() if q and have(p, q) and g in (ctbs.monkey(p), "both")]
    for ep, name in ((9, "80 to 90 min"), (12, "110 to 120 min")):
        ns = [n for n in L if n.where(ep, True).sum() >= 5]
        print(f"group {g}, {name}: {len(ns)} of the {len(L)} recordings named for Figure 8 have at least 5 stimulation trials")
        for r in READINGS:
            v = [n.response(r) for n in ns]; t = [ranksum(x[n.where(ep, True)], x[n.where(0, True)]) for n, x in zip(ns, v)]
            m = np.array([[x[n.where(e, True)].mean() for e in (0, ep)] for n, x in zip(ns, v)])
            print(f"  {r:18s}: significantly reduced {sum(z < 0 and p < .05 for z, p in t)}, increased {sum(z > 0 and p < .05 for z, p in t)}; mean {m[:,0].mean():.1f} to {m[:,1].mean():.1f} spikes/s; rank sum p {ranksum(m[:,1], m[:,0])[1]:.3f}, signed rank p {signedrank(m[:,1], m[:,0]):.3f}")
        q = np.array([[n.rate(212, 512)[n.where(e, True)].mean() for e in (0, ep)] for n in ns])
        print(f"  200 to 500 ms after the pulse: {q[:,0].mean():.1f} to {q[:,1].mean():.1f} spikes/s; rank sum p {ranksum(q[:,1], q[:,0])[1]:.3f}, signed rank p {signedrank(q[:,1], q[:,0]):.3f}")
''','partial-beyond-1h')
concl('partial')
concl('summary')
nb=nf.v4.new_notebook(cells=C,metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:02d}'
nf.write(nb,'entries/romero-2022/reproduce_romero_2022.ipynb')
E
python $TMPDIR/w/build.py && cat > $TMPDIR/w/dump.py <<'E'
import nbformat,sys
nb=nbformat.read('executed/romero-2022/reproduce_romero_2022.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags'))
        for o in c.outputs: print((o.get('text') or o.get('data',{}).get('text/plain') or '\n'.join(o.get('traceback',[]))))
E
python tools/entry.py lock entries/romero-2022 && time python tools/entry.py run entries/romero-2022 2>&1 | tail -40; ls executed/romero-2022
```

```
wrote romero-2022/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-romero-2022 in executed/romero-2022/.venv/share/jupyter/kernels/registry-romero-2022
pass  reproduce_romero_2022.ipynb  (22 s)

real	0m25.725s
user	0m19.116s
sys	0m3.844s
reproduce_romero_2022.ipynb
result.json
```

**Agent**

The notebook ran cleanly in 22 s. Next I'm reading what it printed.

**Agent calls Bash**

```bash
cd  python $TMPDIR/w/dump.py > $TMPDIR/w/out.txt; wc -c $TMPDIR/w/out.txt; grep -v "^[0-9a-f]\{64\} " $TMPDIR/w/out.txt | head -c 28000
```

```
54111 /tmp/claude-1001/w/out.txt
##### None
Dryad ns1rn8pvr, version 203399: 226 files listed, 100 staged with the listed SHA-256, 0 staged with another, 126 not staged
  monkey A: 95 of 95 data files staged
  monkey Y: 4 of 130 data files staged
monkeys with every file of the version staged: ['A']

SHA-256 of each file read:

##### ['sanity']
recordings listed as pre-cTBS for the population figures: {'A': 35, 'Y': 52}
loaded with post-cTBS files: {'A': 34, 'Y': 1} | loaded, but with no post-cTBS file in the version: ['AbuStim_70C_11_06_18_16h35']

trials: 43258 in 99 files; spikes: 2539550
 condition    kind  offset  trials
         0    none     0.0   36038
         2 lighton     0.0    7220
Answer codes: {1.0: 42300, 4.0: 958} | no light onset: 672

ms, percentiles 0, 1, 50, 99, 100
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -v "^[0-9a-f]\{64\} " $TMPDIR/w/out.txt | tail -c +28001; date -u; ls /tmp/dryad/ns1rn8pvr/203399 | wc -l
```

```
0.121          0.012
sTMS response  light, 12-40, net   40 32 20.054 11.950           40.409           32.755 -1.390       0.165          0.068
sTMS response  light, 12-40, net   50 32 20.054 11.908           40.621           28.880 -1.417       0.157          0.025
sTMS response  light, 12-40, net   60 33 21.244 13.805           35.015           16.349 -1.276       0.202          0.044
sTMS response  light, 12-40, raw   10 34 34.816 22.125           36.451            4.139 -1.914       0.056          0.000
sTMS response  light, 12-40, raw   20 34 34.816 21.557           38.083          -24.848 -2.122       0.034          0.001
sTMS response  light, 12-40, raw   30 34 34.816 21.567           38.055          -20.602 -2.085       0.037          0.005
sTMS response  light, 12-40, raw   40 32 34.087 22.791           33.140            2.687 -1.941       0.052          0.007
sTMS response  light, 12-40, raw   50 32 34.087 23.873           29.964           -2.833 -1.659       0.097          0.014
sTMS response  light, 12-40, raw   60 33 35.415 25.675           27.503            3.904 -1.648       0.099          0.012
     baseline stimulation trials   10 34 13.994 12.405           11.353           -0.107 -1.006       0.315          0.168
     baseline stimulation trials   20 34 13.994 12.102           13.517            1.509 -0.994       0.320          0.098
     baseline stimulation trials   30 34 13.994 11.268           19.478            3.164 -1.552       0.121          0.024
     baseline stimulation trials   40 32 13.945 10.800           22.553            8.100 -1.631       0.103          0.009
     baseline stimulation trials   50 32 13.945 11.876           14.839            0.006 -1.242       0.214          0.134
     baseline stimulation trials   60 33 14.077 11.785           16.278            0.629 -1.064       0.287          0.063
     baseline         all trials   10 34 14.182 12.541           11.567            2.764 -1.073       0.283          0.228
     baseli
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import nbformat,base64,os
nb=nbformat.read('executed/romero-2022/reproduce_romero_2022.ipynb',4);i=0
for c in nb.cells:
    for o in c.get('outputs',[]):
        p=o.get('data',{}).get('image/png')
        if p: open(os.environ['TMPDIR']+f'/w/i{i}.png','wb').write(base64.b64decode(p));i+=1
print(i)
E
```

```
3
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py';s=open(p).read()
s=s.replace('''have = lambda pre''','''# A recording whose post-cTBS file the README names for Figure 8 only takes it from there (monkey Y's 21_03_17_18h49)
only8 = ctbs.group_neurons(lists["population", "pre"], [p for p in set(lists["ninety", "post"]) if p + ".mat" in listed])
listed_nowhere = [p for p, q in pop.items() if not q]
pop = {p: q or only8[p] for p, q in pop.items()}
have = lambda pre''')
s=s.replace('''print("population recordings left with no post-cTBS file:", [p for p, q in pop.items() if not q])''','''print("population recordings with no post-cTBS file of the population list in the version:", listed_nowhere)
print("  of these, with one named for Figure 8:", {p: pop[p] for p in listed_nowhere if pop[p]})''')
s=s.replace('''[round(b[EX["2A"].where(e, True)].mean(), 1) for''','''[round(float(b[EX["2A"].where(e, True)].mean()), 1) for''')
s=s.replace('''n = EX["2B"]
print("\\nvisual''','''other = D[~D.neuron.isin(example_names)].sort_values("2B").neuron.iloc[0]
o = next(n for n in neurons if n.name == other)
print("\\nvariant: the neuron nearest the printed values that the README does not name,", other)
for r in READINGS:
    c = judge_b(*z_values(o, r)); print(f"  {r:18s}", c, verdict_b(c))
n = EX["2B"]
print("\\nvisual''')
# move population-level claims decided by A
sel_old=s[s.index("# stms-responsive-neurons: selection"):s.index("''','partial-selection')")]
s=s.replace(sel_old,'')
s=s.replace("''','partial-selection')","''')\nSELMARK()")
sel='''
every = {g: ns + [ctbs.Neuron(p, [], files) for p in no_post if g in (ctbs.monkey(p), "both")] for g, ns in groups.items()}
def selected(ns, a, b, net=True):
    out = []
    for n in ns:
        v = n.rate(a, b) - (n.baseline() if net else 0)
        z, p = ranksum(v[n.where(0, True)], v[n.where(0, False)]); out.append(p < .05 and z > 0)
    return sum(out)
target = {"A": (35, 3.5), "Y": (51, 5.1), "both": (86, 8.6)}
for g, ns in every.items():
    for r, (s, a, b, net) in READINGS.items():
        v = [n.response(r) for n in ns]; t = [ranksum(x[n.where(0, True)], x[n.where(0, False)]) for n, x in zip(ns, v)]
        k = sum(p < .05 and z > 0 for z, p in t); T, tol = target[g]
        print(f"group {g}, {r:18s}: {k} of {len(ns)} pass, {sum(p < .05 and z < 0 for z, p in t)} have a significantly lower rate; target {T} +/- {tol}: {'within' if abs(k - T) <= tol else 'outside'}")
    print("  other windows from light onset, not the claim's, net:", {f"{a}-{b} ms": selected(ns, a, b) for a, b in ((12, 32), (12, 72), (12, 112), (12, 212))})
    print("  threshold, adopted reading:", {al: sum(p < al and z > 0 for n in ns for x in [n.response()] for z, p in [ranksum(x[n.where(0, True)], x[n.where(0, False)])]) for al in (.01, .05, .1, .2)})
'''
figs4='''
peak = {}
for g in [m for m in COMPLETE]:
    for r in READINGS:
        m = resp[g, r][2]; R = np.array([reduction(m, e) for e in EPOCHS])
        for j, lab in enumerate(("(a) ratio of averages", "(b) mean of each neuron's percent")):
            i = int(R[:, j].argmax()); peak[g, r, lab] = R[i, j], 10 * (i + 1)
            T, tol, at = {"A": (29, 2.9, 40), "Y": (32, 3.2, 30)}[g]
            print(f"monkey {g}, {r:18s} {lab:36s}: largest reduction {R[i, j]:6.1f}% at {10*(i+1)} min; target {T} +/- {tol} at {at} min: {'within' if abs(R[i, j] - T) <= tol else 'outside'}")
    m = resp[g, MAIN][2]; print("adopted reading, reductions at 10 to 60 min:", [round(float(reduction(m, e)[0]), 1) for e in EPOCHS], "%")
    k = np.isfinite(m).all(1); print(f"variant, the {k.sum()} neurons with every epoch:", {r: (lambda R: (round(float(max(R)), 1), 10 * (int(np.argmax(R)) + 1)))([reduction(resp[g, r][2][k], e)[0] for e in EPOCHS]) for r in READINGS})
'''
bounds='''
# The most the pooled share at 60 min could be, if every neuron of monkey Y (51) and every monkey A neuron
# without a test in that epoch counted as changed; 86 neurons, as in the paper.
if "A" in groups:
    lost = 35 - int(np.isfinite(resp["A", MAIN][1][:, 6]).sum())
    print("monkey A neurons without a test at 60 min:", lost)
    for r in READINGS:
        s = resp["A", r][1][:, 6] < .05
        for b in ("stimulation trials", "all trials"):
            both = int((s & (base["A", b][1][:, 6] < .05)).sum())
            print(f"  {r:18s}, baseline from {b:18s}: sTMS effect {int(s.sum())}, at most {100*(s.sum()+lost+51)/86:.1f}% pooled (needs 89.1); both effects {both}, at most {100*(both+lost+51)/86:.1f}% pooled (needs 74.7)")
'''
s=s.replace("SELMARK()",f"""md(HEAD_SEL)
code('''{sel}''','claim:stms-responsive-neurons')
concl('sel')
md(HEAD_S4)
code('''{figs4}''','claim:figs4-effect-similar-in-both-monkeys')
concl('s4')
md(HEAD_PART)
code('''{bounds}''','partial-bounds')""")
i=s.index("md('''## Partial results");j=s.index("code('''",i)
s=s[:i]+"md(HEAD_GROUPS)\n"+s[j:]
s=s.replace("C=[]\n","""C=[]
HEAD_GROUPS='''## Two claims that monkey A alone settles

Each of these two criteria needs the value of each monkey to match. Every file of monkey A in the version was read, so where monkey A's value is
outside its tolerance under every reading, monkey Y's files cannot change the outcome.'''
HEAD_SEL='''### stms-responsive-neurons

> Of the neurons recorded in PFG, 86 (51 in monkey Y, 35 in monkey A) increased their firing rate significantly in response to single-pulse TMS and
> were recorded before and after cTBS.

Reproduced when the three counts (86, 51 and 35 neurons) are within tolerance. The test is a rank sum test of the first 40 ms, stimulation against
no-stimulation trials, before cTBS, at p < 0.05.'''
HEAD_S4='''### figs4-effect-similar-in-both-monkeys

> The effect was similar in the two animals, with a maximum reduction of the sTMS response of 32% at 30 min in monkey Y and 29% at 40 min in monkey A.

Reproduced when both maxima are within tolerance under one combination of readings and fall in those epochs; partially reproduced when both maxima
are within tolerance at other epochs.'''
HEAD_PART='''## Partial results on the blocked claims

The claims below are about all 86 neurons. Monkey Y's files were not staged, so they are blocked, and none of the numbers here decides an outcome.
They show what monkey A's neurons give, beside the counts the paper's Table 1 prints for monkey A. The groups are built from the monkeys whose files
are all staged, so with the whole version staged the same cells cover both animals.'''
""",1)
open(p,'w').write(s)
E
python $TMPDIR/w/build.py && python tools/entry.py run entries/romero-2022 2>&1 | tail -4; python $TMPDIR/w/dump.py > $TMPDIR/w/out.txt; python - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/w/out.txt').read()
for k in ("claim:stms","claim:figs4","partial-bounds","finding-files-absent"):
    i=t.index("##### ['"+k);print(t[i:t.index('#####',i+5)])
i=t.index('variant: the neuron nearest');print(t[i:i+700])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/i0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/i1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/i2.png"
}
```

```
Exit code 1
Installed kernelspec registry-romero-2022 in executed/romero-2022/.venv/share/jupyter/kernels/registry-romero-2022
pass  reproduce_romero_2022.ipynb  (21 s)
##### ['claim:stms-responsive-neurons']
group A, pulse, 0-40, net  : 22 of 35 pass, 3 have a significantly lower rate; target 35 +/- 3.5: outside
group A, pulse, 0-40, raw  : 22 of 35 pass, 3 have a significantly lower rate; target 35 +/- 3.5: outside
group A, light, 0-40, net  : 16 of 35 pass, 4 have a significantly lower rate; target 35 +/- 3.5: outside
group A, light, 0-40, raw  : 16 of 35 pass, 4 have a significantly lower rate; target 35 +/- 3.5: outside
group A, light, 12-40, net : 17 of 35 pass, 3 have a significantly lower rate; target 35 +/- 3.5: outside
group A, light, 12-40, raw : 17 of 35 pass, 4 have a significantly lower rate; target 35 +/- 3.5: outside
  other windows from light onset, not the claim's, net: {'12-32 ms': 16, '12-72 ms': 23, '12-112 ms': 24, '12-212 ms': 20}

  threshold, adopted reading: {0.01: 19, 0.05: 22, 0.1: 23, 0.2: 23}


##### ['claim:figs4-effect-similar-in-both-monkeys']
monkey A, pulse, 0-40, net   (a) ratio of averages               : largest reduction   51.2% at 20 min; target 29 +/- 2.9 at 40 min: outside
monkey A, pulse, 0-40, net   (b) mean of each neuron's percent   : largest reduction  173.6% at 10 min; target 29 +/- 2.9 at 40 min: outside
monkey A, pulse, 0-40, raw   (a) ratio of averages               : largest reduction   36.9% at 40 min; target 29 +/- 2.9 at 40 min: outside
monkey A, pulse, 0-40, raw   (b) mean of each neuron's percent   : largest reduction   17.4% at 40 min; target 29 +/- 2.9 at 40 min: outside
[... 38 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py';s=open(p).read()
old='n = EX["2B"]\nprint("\\\\nvisual';assert old in s
s=s.replace(old,'''other = D[~D.neuron.isin(example_names)].sort_values("2B").neuron.iloc[0]
o = next(n for n in neurons if n.name == other)
print("\\\\nvariant, the neuron nearest the printed values, which the README does not name:", other)
for r in READINGS:
    c = judge_b(*z_values(o, r)); print(f"  {r:18s}", c, verdict_b(c))
'''+old)
s=s.replace('ax[0].legend(fontsize=7, loc="upper left")\n    ax[0].set_ylim(0, top * 1.35); f.suptitle(','f.legend(*ax[0].get_legend_handles_labels(), fontsize=8, loc="upper right", ncol=2)\n    ax[0].set_ylim(0, top * 1.08); f.suptitle(')
s=s.replace('ax[0].legend(fontsize=7, loc="upper left"); ax[0].set_ylim(0, top*1.35)','f.legend(*ax[0].get_legend_handles_labels(), fontsize=8, loc="upper right", ncol=2); ax[0].set_ylim(0, top*1.08)')
open(p,'w').write(s)
E
python $TMPDIR/w/build.py && python tools/entry.py run entries/romero-2022 2>&1 | tail -1; python $TMPDIR/w/dump.py > $TMPDIR/w/out.txt; grep -A7 "variant, the neuron nearest" $TMPDIR/w/out.txt; date -u; ls /tmp/dryad/ns1rn8pvr/203399 | wc -l
sed -n '/"check_text"/,$p' tools/entry.py | head -5; ls questions/README.md && head -30 questions/README.md
```

```
pass  reproduce_romero_2022.ipynb  (21 s)
variant, the neuron nearest the printed values, which the README does not name: AbuStim_70C_05_03_18_16h23
  pulse, 0-40, net   [True, True, True, False, False, False] not reproduced
  pulse, 0-40, raw   [False, True, True, False, False, False] not reproduced
  light, 0-40, net   [True, True, True, False, False, True] not reproduced
  light, 0-40, raw   [False, True, True, False, False, False] not reproduced
  light, 12-40, net  [True, True, True, False, False, True] not reproduced
  light, 12-40, raw  [False, True, True, False, False, False] not reproduced

Sun Dec 27 17:28:32 UTC 2026
100
questions/README.md
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
[... 3 more lines not kept]
```

**Agent**

Results are stable. Four claims can be decided and the rest are blocked. Next I'm writing the conclusions, the README and the attempt record.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/rec.py <<'E'
import json,os,yaml,textwrap
NB='reproduce_romero_2022.ipynb'
claims=[c for c in yaml.safe_load(open('claims/romero-2022.yaml'))['claims']]
STAG="Not tested. 126 of the version's 226 files, all monkey Y's, had not been staged for this run, although Dryad lists them, so this is a limit of the run and not of the dataset. "
P={}  # partial notes, cell
P['fig3a-growing-reduction-no-recovery']=("The README names three recordings for Figures 2 and 3. The one left after Figure 2 is monkey Y's YettiStim_70C_24_04_17_19h10 with YettiStim_70C_24_04_17_19h38, and neither was staged.",None)
P['table1-stms-effect-grows']=("Monkey A gives 11, 14, 10 and 13 of 32 to 34 neurons changed at 10, 20, 40 and 60 min (adopted reading), where Table 1 prints 17, 23, 31 and 35 of 35. The 99% at 60 min is out of reach whatever monkey Y's files hold; if all 51 of its neurons changed, the pooled share would be at most 69.8 to 79.1% over the six readings, against the 89.1% needed. So the claim cannot be reproduced in full, and whether it is partially reproduced needs monkey Y.",'partial-table1')
P['table1-stms-effect-bonferroni']=("Monkey A gives 7, 8, 7 and 5 of 32 to 34 neurons at 10, 20, 40 and 60 min with p < 0.05/6, where Table 1 prints 12, 14, 23 and 24 of 35.",'partial-table1')
P['table1-baseline-effect-grows']=("Monkey A gives 16, 20, 17 and 14 of 32 to 34 neurons with a changed baseline at 10, 20, 40 and 60 min from stimulation trials, and 22, 26, 24 and 24 from all trials, where Table 1 prints 12, 19, 26 and 32 of 35.",'partial-table1')
P['combined-stms-baseline-effect']=("In monkey A 5 of 34 neurons show both effects at 10 min and 7 of 33 at 60 min (adopted reading). If all of monkey Y's neurons showed both at 60 min, the pooled share would reach the 74.7% needed under only one of the twelve combinations of readings (76.7%, response without subtraction and baseline from all trials), so the claim is not settled by monkey A.",'partial-bounds')
P['table1-hyperexcitability-stms']=("Monkey A gives 1, 1, 0 and 2 of 32 to 34 neurons with an increased response at 10, 20, 40 and 60 min, where Table 1 prints 3, 3, 6 and 9 of 35.",'partial-table1')
P['table1-hyperexcitability-baseline']=("Monkey A gives 5, 7, 4 and 5 of 32 to 34 neurons with an increased baseline at 10, 20, 40 and 60 min from stimulation trials, where Table 1 prints 4, 5, 5 and 8 of 35.",'partial-table1')
P['hyperexcitable-at-least-once']=("In monkey A 5 of 34 neurons are significantly hyperexcitable in at least one epoch, and 21 of 34 have a mean response above pre in at least one (adopted reading).",'partial-hyperexcitability')
P['hyperexcitability-follows-hypoexcitability']=("Of monkey A's 5 hyperexcitable neurons, 2 were first less excitable, 2 were only hyperexcitable and 1 was hyperexcitable first.",'partial-hyperexcitability')
P['baseline-hyperexcitable-at-least-once']=("In monkey A 8 of 34 neurons have a significantly increased baseline in at least one epoch.",'partial-hyperexcitability')
P['fig4-stms-reduction-first-10-min']=("In monkey A the average response is 47.4% lower at 10 min (rank sum p = 0.069, signed rank p < 0.001, adopted reading), and 32.6% lower without subtracting the baseline (rank sum p = 0.037).",'partial-population')
P['fig4-stms-reduction-peak']=("In monkey A the reduction of the average is 47.4, 51.2, 47.6, 47.2, 43.1 and 41.7% at 10 to 60 min (adopted reading), largest at 20 min.",'partial-population')
P['fig4-baseline-reduction']=("In monkey A the average baseline is 13.5, 22.6 and 16.3% lower at 20, 40 and 60 min; at 40 min rank sum z = -1.63, p = 0.10, where the paper gives z = 1.86, p = 0.06 for this monkey.",'partial-population')
P['fig5-stms-baseline-correlation']=("In monkey A Pearson's r is 0.38, -0.04, 0.28, 0.19, 0.32 and 0.36 at 10 to 60 min with the net response, and 0.60, 0.33, 0.58, 0.51, 0.59 and 0.60 with the response not net of baseline.",'partial-correlation')
P['fig5-correlation-rises-then-falls']=("In monkey A the coefficient is not higher at 20 to 50 min than at 10 min under either form of the response.",'partial-correlation')
P['no-effect-on-spike-timing']=("In monkey A the Fano factor of the 40 ms response differs from pre at 20 and 30 min (rank sum p = 0.022 and 0.029) and the other measures give no rank sum p below 0.05; several signed rank tests do. The criterion's readings differ, and no analysis code was deposited to decide between them.",'partial-timing')
P['fig6-low-frequency-power-reduced']=("In monkey A the median power below 5 Hz is lower than pre in every epoch and both trial types; over the whole trial the rank sum p is below 0.05 at 40 min in stimulation trials and at 60 min in no-stimulation trials only. Relative to the total power no epoch differs.",'partial-timing')
P['task-related-neurons']=("In monkey A alone 18 of 34 neurons respond with an increase in either interval, 5 in both, 25 with any change in either and 9 in both. The README names 12 of monkey A's neurons for Figure 7, and the paper's 18 are from both monkeys.",'partial-task')
P['fig7a-late-task-activity-reduced']=("In monkey A's 12 neurons named for Figure 7, late activity falls from 11.7 to 2.6, 3.2, 2.3 and 2.5 spikes/s at 30 to 60 min (signed rank p from 0.002 to 0.012). The window is placed at the pre-cTBS peak, so part of the fall is expected from selecting the peak.",'partial-task')
P['fig7a-early-task-activity-unchanged']=("In monkey A's 12 neurons named for Figure 7, early activity falls from 6.2 to between 2.4 and 3.2 spikes/s, with signed rank p below 0.05 in five of six epochs. The window is placed at the pre-cTBS peak, so part of the fall is expected from selecting the peak.",'partial-task')
P['fig7b-task-neurons-stms-reduced']=("In monkey A's 12 neurons named for Figure 7 the sTMS response is 22.7 before and 7.6 spikes/s at 30 min (rank sum p = 0.100, signed rank p < 0.001).",'partial-task')
P['fig8-most-neurons-reduced-at-90-min']=("In monkey A 3 of 18 neurons are significantly reduced at 80 to 90 min (adopted reading), and 3 to 5 over the six readings.",'partial-beyond-1h')
P['fig8-average-response-reduced-at-90-min']=("In monkey A's 18 neurons the mean response is 18.9 before and 13.0 spikes/s at 80 to 90 min, not normalized (rank sum p = 0.319).",'partial-beyond-1h')
P['fig8-late-activity-reduced-at-90-min']=("In monkey A's 18 neurons the rate 200 to 500 ms after the pulse is 20.6 before and 13.9 spikes/s at 80 to 90 min, not normalized (rank sum p = 0.304).",'partial-beyond-1h')
P['no-recovery-at-2-hr']=("Monkey A has 9 neurons with trials at 110 to 120 min; their mean response is 23.1 before and 10.2 spikes/s then (rank sum p = 0.427, signed rank p = 0.055).",'partial-beyond-1h')

ALIGN="Trials are aligned 12 ms after light onset, as the MATLAB lines in the deposit's README.md do to realign spikes on the pulse (\"evt = light( 1 ) + stimOffset+12\"), and no-stimulation trials get the same shift (Methods, Data analysis, paragraph 1, \"the no-stimulation trials were aligned on the same time bin\"). Alignment on light onset is run as another reading."
ZERO="The files do not record when cTBS was given. Time zero is the first post-cTBS trial, from the Methods, Stimulation protocol, \"Phase three started immediately after cTBS\"."
TRIALS="Only completed trials (Answer = 1 in README.md) with a light onset are used; the paper does not say how others were treated."
O={}
O['stms-responsive-neurons']=dict(outcome='not_reproduced',output='claim:stms-responsive-neurons',deviations=[
 "Only monkey A's 35 recordings are tested, as monkey Y's files were not staged. The criterion needs all three counts within tolerance, so monkey A's count settles it. No value is recorded under measured, as the pooled count and monkey Y's were not obtained.",ALIGN,TRIALS,
 "The threshold of p < 0.05 is the claims file's, as the paper states none."],
 notes="Of monkey A's 35 recordings listed as pre-cTBS, 22 have a significantly higher rate in stimulation than in no-stimulation trials in the first 40 ms, against 35 +/- 3.5. Over the six readings of alignment, window and baseline the count is 16 to 22, so no reading reaches 31.5. It is 23 at p < 0.2, and 16 to 24 in other windows between 12 and 212 ms after light onset. The deposit holds only the selected recordings, so the selection itself could not be tested. The selection may have used other trials, such as those of the search for units, which are not in the deposit.")
O['fig2a-immediate-reduction-recovery']=dict(outcome='not_reproduced',assumed=True,output='claim:fig2a-immediate-reduction-recovery',deviations=[
 "Assumption. The response is net of baseline, aligned 12 ms after light onset. The readings give different outcomes, and this one is adopted because the Methods define the response as net (the claims file's O2) and the only deposited code aligns this way. Without subtracting the baseline the claim is reproduced.",
 ALIGN,ZERO,TRIALS,
 "The README names three recordings for Figures 2 and 3 and not which is which. AbuStim_70C_10_04_18_17h18 is taken as Figure 2A's because its z values are nearest those printed, so it was identified by the values under test."],
 notes="In AbuStim_70C_10_04_18_17h18 the response is lower than pre at 10 min (12.7 against 40.3 spikes/s, z = -3.33, p = 0.001), the trial types do not differ at 10 min (z = 1.80, p = 0.072; printed 1.81, 0.07) and differ at 20 to 50 min (z = 4.94, 4.45, 3.59 and 4.68; printed 4.99, 6.58, 5.27 and 4.74). At 60 min the response is above pre (53.9 spikes/s, z = 2.04, p = 0.042; printed z = 1.63, p = 0.103), which fails the condition of no difference and with it the claim. So the drop and the recovery are there, and the failure is an overshoot just past the threshold. By reading, 1 of 6 is reproduced (12 ms alignment, not net; 60 min p = 0.78), 3 are partially reproduced and 2 are not reproduced. The baseline itself falls from 22.2 to 7.3 to 12.3 spikes/s after cTBS, which is why net and raw responses differ. Question for the authors. Which window, alignment and baseline subtraction gave the z values printed for the example neurons?")
O['fig2b-delayed-reduction-hyperexcitability']=dict(outcome='not_reproduced',output='claim:fig2b-delayed-reduction-hyperexcitability',deviations=[
 ALIGN,ZERO,TRIALS,
 "AbuStim_70C_13_03_18_18h50 is taken as Figure 2B's neuron, as the README names it for Figures 2 and 3 and its z values are the nearer of the two named recordings staged. One recording the README does not name, AbuStim_70C_05_03_18_16h23, is nearer to the printed values (summed difference 1.39 against 2.71); it does not meet the criterion under any reading either.",
 "The visual response is reported and not judged, as the claims file says, against the 800 ms baseline."],
 notes="In AbuStim_70C_13_03_18_18h50 the response is unchanged at 10 min (p = 0.91), the trial types do not differ at 20 and 30 min (p = 0.46 and 0.21), and the response is above pre at 50 min (z = 2.68, p = 0.007; printed 2.68, 0.007). At 40 min it is higher than pre but not significantly (75.4 against 56.9 spikes/s, z = 1.22, p = 0.22; printed 2.24, 0.025), and this fails under all six readings (p from 0.14 to 0.47), so every reading gives the same outcome. At 60 min the response is above pre with the 12 ms alignment (z = 2.64, p = 0.008 net; z = 2.61, p = 0.009 not net), the size of z the paper prints with p = 0.08, and does not differ with alignment on light onset. The time course the paper describes is otherwise there. The visual response is significant before cTBS and at 20 and 30 min (0 to 80 ms, +12.6, +13.6 and +16.3 spikes/s). Question for the authors. Is the p of 0.08 at 60 min a misprint of 0.009, and with which window was the 40 min value obtained?")
O['figs4-effect-similar-in-both-monkeys']=dict(outcome='not_reproduced',output='claim:figs4-effect-similar-in-both-monkeys',deviations=[
 "Only monkey A is tested, as monkey Y's files were not staged. Both forms of the criterion, full and partial, need both monkeys' maxima within tolerance, so monkey A's value settles it. No value is recorded under measured, as monkey Y's was not obtained.",ALIGN,ZERO,TRIALS,
 "34 of monkey A's 35 neurons; the post-cTBS file of the other is not in the version. Two neurons have no trials at 40 and 50 min, and one of them none at 60 min."],
 notes="Monkey A's largest reduction of the average sTMS response is 51.2% at 20 min (adopted reading), against 29 +/- 2.9% at 40 min. Over the readings of response and percent the largest reduction runs from 4.1 to 173.6%, and none is within tolerance; the nearest is 34.3% (light onset, 0 to 40 ms, not net). So the sTMS response of monkey A is reduced, by more than the paper reports under the ratio of averages. In the 32 neurons with every epoch the ratio of averages gives 32.8 to 54.3%. This says nothing about whether the two animals are alike.")
out=[]
for c in claims:
    i=c['id']
    if i in O: out.append({'claim':i,'outcome':O[i]['outcome'],**({'assumed':True} if O[i].get('assumed') else {}),'notebook':NB,'output':O[i]['output'],'notes':O[i]['notes'],'deviations':O[i]['deviations']})
    elif i=='fig3b-waveform-stable':
        out.append({'claim':i,'outcome':'blocked','blocked_by':'data_missing','notebook':NB,'output':'finding-no-waveforms','notes':"The comparison of spike waveforms needs the continuous raw signal. The files hold spike and event times only, and the archive's description says the raw signal was left out for its size and can be shared on demand; no public copy is named by the paper or the archive. The firing rate at 60 min could be read from the neuron's spike times, but its files (monkey Y, 24_04_17) had not been staged for this run."})
    else:
        n,cell=P[i]; d={'claim':i,'outcome':'blocked','blocked_by':'other'}
        if cell: d|={'notebook':NB,'output':cell}
        out.append(d|{'notes':STAG+(n if not cell else 'Partial result, which decides nothing. '+n)})
def F(kind,st,sev=None,cell=None,about=None):
    d={'kind':kind,'statement':st}
    if about: d['about']=about
    if sev: d['severity']=sev
    if cell: d|={'notebook':NB,'output':cell}
    return d
findings=[
F('metadata_insufficient',"No file records when cTBS was given, although every result is by minutes from it. The gap between the last pre-cTBS trial and the first post-cTBS trial is 1.2 to 52.3 min in monkey A (median 10.9, over 15 min in 11 of 34 neurons). If cTBS was not given just before the first post-cTBS trial, the 10 min epochs are misplaced.",'major','finding-ctbs-time'),
F('data_missing',"README.md names four files that the version does not hold. AbuStim_70C_11_06_18_16h56 is the only post-cTBS file of a monkey A neuron, which therefore has no data after cTBS. YettiStim_70C_01_03_17_18h26 and YettiStim_70C_02_03_17_19h30 are post-cTBS files of monkey Y, and YettiStim_70C_05_03_18_16h23 is named for Figure 7. The version also holds YettiStim_70C_28_07_18_17h48, which README.md does not name.",'major','finding-files-absent'),
F('other',"AbuStim_70C_10_04_18_17h18 is listed both as a post-cTBS file of the neuron of 16h11 and as the pre-cTBS file of another neuron. A file holds one spike train, so either the recording is assigned to the wrong neuron in one list, or one neuron is counted twice, the second time with a baseline recorded after cTBS.",'major','finding-file-used-twice','data'),
F('data_missing',"Some monkey A neurons lack part of the hour after cTBS, where the paper reports 86 neurons in every epoch. The neuron of 08_06_18_13h16 has 23 min of recording after cTBS, and that of 10_04_18_16h11 has no trials from about 27 to 50 min.",'minor','finding-epochs-missing'),
F('data_missing',"The spike waveforms of Figures 3B and 8B cannot be checked. The files hold spike times only, and the raw signal is offered on demand.",'major','finding-no-waveforms'),
F('data_missing',"The paper says its analysis code is in the Dryad dataset. The version holds data files and README.md, whose only code is a few lines on realigning spikes.",'minor','finding-no-waveforms'),
F('other',"The pre-cTBS files of monkey A last a median of 10.3 min (5.3 to 32.3), and 3 of 34 last 15 min or more, where the paper describes 20 min of recording before cTBS.",'minor','finding-pre-length','data'),
F('metadata_error',"README.md describes Condition as binary, with 1 for sTMS at light onset. In the files read, stimulation trials have code 2 and the others 0, so the README's own test, condition == 1, selects no trial. The stimulator type field ('lighton' or 'none') agrees with the codes.",'minor','finding-condition-code'),
F('selection_undocumented',"README.md's lists do not give the paper's counts of neurons. They name 52 pre-cTBS recordings of monkey Y (paper 51), 35 for the 90 min analysis (paper 34) and files of 16 recordings for Figure 7 (paper 18 neurons). For 90 min, a pre-cTBS file of 20_04_17 is listed with no post-cTBS file of that day, and post-cTBS files of 20_04_18 with no pre-cTBS file.",'minor','finding-lists-differ','data'),
F('metadata_insufficient',"The clock restarts within two of monkey A's recordings in the hour after cTBS (10_04_18 before 17h18, 21_03_18 before 18h24), and nothing in the files says so. The times in the file names place the files.",'minor','finding-clock-restart'),
F('metadata_error',"README.md says the effective stimulation comes 12 ms after light onset. In stimulation trials spikes are absent from about 4 ms before to 7 ms after light onset, apart from a few near 4 ms, and the rate is raised by 12 ms, so 12 ms is about the end of the removed pulse artifact and not the time of the pulse.",'minor','finding-pulse-time'),
F('methods_unavailable',"The paper does not say which alignment, window and baseline subtraction gave the z values of the example neurons, and those of the Methods do not return all of them. For Figure 2A the outcome depends on the choice (net or not net of baseline, aligned at light onset or 12 ms later). Which were used?"),
F('paper_inconsistency',"For Figure 2B at 60 min the paper prints z = -2.61 with p = 0.08 and says the neuron returned to its pre-cTBS level. That z has a two-sided p of 0.009. This attempt gets z of 2.61 to 2.64 (p = 0.008 to 0.009) with the 12 ms alignment, a response still above pre."),
F('paper_inconsistency',"In monkey A's files the share of neurons with a changed sTMS response does not grow to nearly all by 60 min. Table 1 prints 35 of 35 for this monkey; this attempt finds 7 to 15 of 33 over six readings, with about 20 stimulation trials in an epoch. The method or the trials behind the table may differ from those described."),
]
rec={'schema_version':3,'id':'romero-2022-01','datasets':[{'archive':'dryad','id':'ns1rn8pvr','version':'203399','doi':'10.5061/dryad.ns1rn8pvr','relation':'primary'}],
'paper':'doi:10.7554/elife.65536','date':'2026-12-27','entry':'romero-2022',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52137424917'}},
'outcomes':out,'findings':findings}
class D(yaml.SafeDumper): pass
D.add_representer(str,lambda d,v:d.represent_scalar('tag:yaml.org,2002:str',v))
D.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.increase_indent(self,flow,False)
open('attempts/romero-2022-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
lab={'not_reproduced':'Not reproduced','blocked':'Blocked'}
def row(o): return f"| {o['claim']} | {lab[o['outcome']]}{', on an assumption' if o.get('assumed') else ''}{' (' + {'other':'files not staged','data_missing':'data missing'}[o['blocked_by']] + ')' if o['outcome']=='blocked' else ''} |"
table="| Claim | Outcome |\n|---|---|\n"+"\n".join(map(row,out))
plan="| Claim | Here |\n|---|---|\n"+"\n".join(f"| {o['claim']} | {'tested' if o['outcome']!='blocked' else 'blocked, '+('raw signal not deposited' if o['blocked_by']=='data_missing' else 'monkey Y not staged')} |" for o in out)
T={}
T['header']=f'''# Romero, Merken, Janssen & Davare (2022) from Dryad ns1rn8pvr

Paper: "Neural effects of continuous theta-burst stimulation in macaque parietal neurons", eLife, doi:10.7554/elife.65536. The claims file was written
from the version of record's full text.

Data: Dryad doi:10.5061/dryad.ns1rn8pvr, version 203399. The paper cites no version, and this is the only one Dryad's public API lists as published.
The files were read in place from the workflow's staging directory. Their SHA-256 digests are compared with Dryad's list, and printed, in the next cell.

Only 100 of the version's 226 files had been staged for this run: all 95 of monkey A's data files, 4 of monkey Y's 130, and the README. The claims
about all 86 neurons are therefore blocked, by the run and not by the dataset. Two claims on single neurons and two that monkey A alone settles are tested.

{plan}

"sTMS" is a single TMS pulse, the probe of excitability; "cTBS" is the 20 s of theta-burst stimulation whose effect is studied.'''
T['2a']='''**Result: not reproduced, resting on an assumption.** With the response net of baseline and aligned 12 ms after light onset, the neuron shows the immediate drop (z = -3.33 at 10 min), no
difference between trial types at 10 min (p = 0.072) and a difference at 20 to 50 min. At 60 min its response is above the pre-cTBS level (p = 0.042), where the claim
needs no difference. The readings disagree: one of six gives reproduced (the same alignment without subtracting the baseline, p = 0.78 at 60 min), three
partially reproduced and two not reproduced. The net reading is adopted because the Methods define the response that way.'''
T['2b']='''**Result: not reproduced.** The neuron is unchanged at 10 min (p = 0.914), its trial types do not differ at 20 and 30 min (p = 0.461 and 0.211), and its response is above pre at 50 min
(p = 0.007). At 40 min the response is higher than pre but not significantly, under any of the six readings (p = 0.136 to 0.472), so the criterion fails under all. At 60 min the response is above
pre with the 12 ms alignment (z = 2.64 net, 2.61 not net), and does not differ with alignment on light onset. The paper prints z = -2.61 with p = 0.08 there, and that z has p = 0.009.'''
T['sel']='''**Result: not reproduced.** In monkey A 22 of 35 recordings pass the test, and 16 to 22 over the six readings, where 31.5 to 38.5 are needed. The criterion needs all three counts, so monkey Y's files cannot
change this. A looser threshold (23 at p < 0.2) or a longer window (up to 24) does not reach it either.'''
T['s4']='''**Result: not reproduced.** Monkey A's largest reduction is 51.2% at 20 min in the adopted reading, and no reading puts it within 26.1 to 31.9%; the nearest is 34.3%. Both the full and the partial form of the
criterion need both maxima within tolerance, so monkey Y's files cannot change this. The response is reduced after cTBS under the ratio of averages in every reading. Whether the two monkeys are alike was not tested.'''
T['summary']=f'''## Summary

{table}

{SENT}

How this differs from the paper: 126 of 226 files were not staged, so monkey Y is absent; time zero is the first post-cTBS trial, as the time of cTBS is not recorded; trials are aligned 12 ms after light
onset, from the README's code, with alignment on light onset as the other reading; only completed trials are used.

About the dataset: the time of cTBS is not in the files, and the gap around it runs from 1.2 to 52.3 min in monkey A. Four files the README names are not in the version, one of them the only post-cTBS file of a monkey A neuron. One file
is listed for two neurons. Pre-cTBS files last a median of 10.3 min, not 20. The README's condition code for stimulation is 1 and the files' is 2. Neither the raw signal nor the analysis code is deposited.

About the paper: in monkey A's files 7 to 15 of 33 neurons have a changed response at 60 min, where Table 1 prints 35 of 35.'''
T['partial']='''The partial results above decide no outcome. They need monkey Y's files, which Dryad holds.'''
json.dump(T,open(os.environ['TMPDIR']+'/w/text.json','w'))
open('entries/romero-2022/README.md','w').write(f'''# Romero, Merken, Janssen & Davare (2022) from Dryad ns1rn8pvr

Tests findings of [Romero et al. (2022)](https://doi.org/10.7554/elife.65536) on
[Dryad ns1rn8pvr](https://doi.org/10.5061/dryad.ns1rn8pvr), version 203399: spike and trial times of
single units in parietal area PFG of two monkeys, before and after continuous theta-burst stimulation.

This run could read only 100 of the version's 226 files: all of monkey A's and 4 of monkey Y's. The
others are on Dryad but had not been staged. Most claims are about both monkeys and are blocked for
that reason. A run with every file staged can test them, with the same notebook.

{table}

{SENT}

Checks made: the staged files' SHA-256 against Dryad's list; units and ranges of trial, light and
spike times; that spikes, light and condition codes share a clock (the gap left by the removed pulse
artifact); spikes inside their trials and sorted; no recording deposited twice among the files read;
file clocks against the times in the file names.

- `reproduce_romero_2022.ipynb`: the analysis, under a minute.
- `ctbs.py`: loading, grouping files into neurons, epochs, rates and tests, with the source of each
  parameter.

The record, with the reasons and the differences from the paper's method, is
[`attempts/romero-2022-01.yaml`](../../attempts/romero-2022-01.yaml).
''')
E
python $TMPDIR/w/rec.py
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/build.py';s=open(p).read()
s=s.replace("''','finding-pre-length')","""''','finding-pre-length')
code('''
kinds = pd.Series([n.rsplit(".", 1)[-1] for n in listed]).value_counts().to_dict()
print("file types in the version:", kinds, "| not data files:", [n for n in listed if not n.endswith(".mat")])
every_field = {(tuple(f["fields"]), tuple(f["stim_fields"])) for f in files.values()}
print("sets of fields over the", len(files), "files read:", len(every_field)); print(*every_field)
print("SpikeEvents holds one time per spike, for example (ms):", files[mats[0]]["spikes"][0][:5].tolist())
''','finding-no-waveforms')""")
open(p,'w').write(s)
E
python $TMPDIR/w/build.py; sed -i 's/runtime_minutes: 2/runtime_minutes: 1/' entries/romero-2022/entry.yaml
python tools/entry.py all entries/romero-2022 2>&1 | tail -15; python $TMPDIR/w/dump.py > $TMPDIR/w/out.txt; grep -A8 "no-waveforms" $TMPDIR/w/out.txt; grep -n -i -E "rather|—" entries/romero-2022/* attempts/romero-2022-01.yaml | cut -c1-200; python $TMPDIR/w/dump.py | grep -E "sets of fields|not reproduced|reproduced|partially" | head -20; git status --short
```

```
Installed kernelspec registry-romero-2022 in executed/romero-2022/.venv/share/jupyter/kernels/registry-romero-2022
0 error(s)
pass  reproduce_romero_2022.ipynb  (21 s)
##### ['finding-no-waveforms']
file types in the version: {'mat': 225, 'md': 1} | not data files: ['README.md']
sets of fields over the 99 files read: 1
(('Condition', 'SubCondition', 'HistNumber', 'Start', 'Stop', 'Answer', 'SpikeEvents', 'PhotoEvents', 'Led', 'Light'), ('fix_on_led', 'keep_hand_on_sensor', 'response', 'stimulator'))
SpikeEvents holds one time per spike, for example (ms): [13557136.95, 13557248.95, 13557253.35, 13557255.95, 13557317.35]

##### ['finding-epochs-missing']
AbuStim_70C_10_04_18_16h11 stimulation trials in the six 10 min epochs: [21, 20, 14, 0, 0, 20] | post-cTBS files: ['AbuStim_70C_10_04_18_16h28', 'AbuStim_70C_10_04_18_17h18']
AbuStim_70C_08_06_18_13h16 stimulation trials in the six 10 min epochs: [21, 21, 7, 0, 0, 0] | post-cTBS files: ['AbuStim_70C_08_06_18_13h36']
grep: entries/romero-2022/__pycache__: Is a directory
sets of fields over the 99 files read: 1
  pulse, 0-40, net   [True, True, True, False] not reproduced <- adopted
  pulse, 0-40, raw   [True, True, True, True] reproduced 
  light, 0-40, net   [True, False, False, True] not reproduced 
  light, 0-40, raw   [True, False, True, True] partially 
  light, 12-40, net  [True, False, True, True] partially 
  light, 12-40, raw  [True, False, True, True] partially 
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/rec.py';s=open(p).read()
a='falls from 22.2 to 7.3 to 12.3 spikes/s';assert a in s
s=s.replace(a,'falls from 22.2 to between 7.3 and 12.3 spikes/s')
a='''F('paper_inconsistency',"In monkey A's files the share''';assert a in s
s=s.replace(a,'''F('other',"In monkey A's files the share''')
a='''may differ from those described."),''';assert a in s
s=s.replace(a,'''may differ from those described, or this attempt's reading of them may.",'major','partial-table1','data'),''')
s=s.replace("About the paper: in monkey A's files","Against the paper's Table 1: in monkey A's files")
open(p,'w').write(s)
E
python $TMPDIR/w/rec.py && python $TMPDIR/w/build.py && python tools/entry.py all entries/romero-2022 2>&1 | tail -3 && python tools/entry.py handover entries/romero-2022; python tools/claims_check.py claims/romero-2022.yaml 2>&1 | tail -3
rm -rf entries/romero-2022/__pycache__; git status --short --ignored entries attempts claims | head; git diff --stat; python - <<'E'
import yaml,collections
r=yaml.safe_load(open('attempts/romero-2022-01.yaml'));print(collections.Counter(o['outcome'] for o in r['outcomes']),len(r['findings']))
E
ls executed/romero-2022/handover; ls /tmp/dryad/ns1rn8pvr/203399 | wc -l; date -u
```

```
Installed kernelspec registry-romero-2022 in executed/romero-2022/.venv/share/jupyter/kernels/registry-romero-2022
0 error(s)
pass  reproduce_romero_2022.ipynb  (21 s)
wrote executed/romero-2022/handover
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

?? attempts/romero-2022-01.yaml
?? entries/romero-2022/
Counter({'blocked': 26, 'not_reproduced': 4}) 14
ctbs.py
reproduce_romero_2022.ipynb
romero-2022.yaml
100
Sun Dec 27 17:32:14 UTC 2026
```

**Agent**

The attempt is recorded and handed over, but it is mostly blocked: 26 of 30 claims are blocked and 4 are not reproduced. **Only 100 of the version's 226 files had been staged, although the task said all were there.** The 126 missing files are all monkey Y's; Dryad lists them, so this is a fault of the run, not of the dataset. The cause is probably Dryad's limit of 100 downloads an hour. I did not try to fetch them.

**Stage the remaining files and re-run the author step before verification.** The notebook groups neurons by what is staged, so it will then cover both monkeys. The conclusions and the record would still need rewriting.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `stms-responsive-neurons` | Not reproduced | 22 of monkey A's 35 recordings pass (16 to 22 over the readings); at least 31.5 needed |
| `fig2a-immediate-reduction-recovery` | Not reproduced, on an assumption | Drop and recovery are there, but the 60 min response is above pre (p = 0.042). Without baseline subtraction it is reproduced |
| `fig2b-delayed-reduction-hyperexcitability` | Not reproduced | The 40 min increase is not significant under any of six readings (p = 0.14 to 0.47) |
| `figs4-effect-similar-in-both-monkeys` | Not reproduced | Monkey A's largest reduction is 51.2% at 20 min; the paper gives 29% at 40 min. No reading is within tolerance |
| `fig3b-waveform-stable` | Blocked, `data_missing` | The raw signal was not deposited |
| The other 25 claims | Blocked, `other` | Monkey Y not staged; monkey A's partial results are given for all but `fig3a-growing-reduction-no-recovery` |

I decided `stms-responsive-neurons` and `figs4-effect-similar-in-both-monkeys` on monkey A alone. Their criteria need each monkey's value to match, so monkey Y's files cannot change them.

## 2. The dataset, assumptions and questions

**Main problems in the data (14 findings recorded):**
- **cTBS time:** no file records when cTBS was given. The gap around it is 1.2 to 52.3 min in monkey A.
- **Missing files:** the README names four files that are not in the version. One is the only post-cTBS file of a monkey A neuron.
- **File used twice:** `AbuStim_70C_10_04_18_17h18` is listed for two different neurons.
- **Not deposited:** the raw signal, and the analysis code the paper says is on Dryad.
- **Table 1 mismatch:** 7 to 15 of 33 monkey A neurons have a changed response at 60 min, where the paper prints 35 of 35. My reading of the method may be part of the cause.
- **Smaller issues:** pre-cTBS files last a median of 10.3 min, not 20. The README also gives the wrong condition code for stimulation.

**Assumption:** for Figure 2A, the response is net of baseline and aligned 12 ms after light onset. The Methods define the net response, and the README's code gives the 12 ms.

**Questions for the paper's authors:**
- Which window, alignment and baseline subtraction gave the z values printed for the example neurons?
- Is p = 0.08 at 60 min in Figure 2B a misprint? The printed z of -2.61 gives p = 0.009.

I had no questions for a reader.

## 3. Protocol points

1. **Incomplete staging has no block reason.** I used `other`, because `data_missing` would wrongly blame the dataset.
2. **Nothing says what to do when part of the data settles a claim.** I decided a claim only when no value of the missing data could change its outcome.
3. **`measured` needs one value per expected value.** I left it out where monkey Y's values were not obtained.
4. **An unstated threshold can decide a claim that is mostly there.** Figure 2A fails on a small overshoot at 60 min. I applied the criterion as written and said so in the notes.
5. **The claims file did not foresee the README's 12 ms realignment.** I adopted it as the paper's own code and ran light onset as the other reading.
6. **"Nearest z values" picked a neuron the README does not name for Figure 2B.** I used the README's neuron and showed the other as a variant; it fails too.
7. **A mismatch between the files and the paper has no finding kind of its own.** I used `other`, about the data.

## 4. Runtime

The notebook runs in about 21 s, and the final lock, check, run and handover all passed with 0 errors. Nothing failed apart from the staging. The work finished at 17:32 UTC, and the staging folder still held 100 files then.

## End of run

39 turns, 13 minutes, $3.87 at API prices, result: success.
