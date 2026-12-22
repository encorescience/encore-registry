# kepecs-2008 · author · run 51044288910

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives tools; wc docs/*.md paper/* claims/kepecs-2008.yaml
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/kepecs-2008.yaml"
}
```

```
1	# Claims for Kepecs, Uchida, Zariwala & Mainen (2008), "Neural correlates, computation and
2	# behavioural impact of decision confidence", Nature 455:227-231, on CRCNS ofc-2.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
4	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
5	# only its description on CRCNS (paper/ofc-2.data-description.txt) was read.
6	#
7	# Text read: the version of record (main text, Methods Summary, full online Methods) and its
8	# Supplementary Information (text and Supplementary Figures 1 to 8), as a PyMuPDF extraction, with
9	# both PDFs. The extraction prints "<" as "," and "=" as "5" and garbles Greek letters; these were
10	# read from the PDF pages, and quotes are cut around them. Figures 1 to 5, Supplementary Figures 2,
11	# 3, 4, 5, 7 and 8 and the race model's equations were seen as images; Supplementary Figures 1 and 6
12	# were read from their legends.
13	#
14	# Paragraphs of the Results are those of the main text, counted with the bold opening paragraph as 1.
15	# In the Methods on multiple linear regression the text after the equation counts as paragraph 2.
16	#
17	# Code read: none. The paper links no analysis code; it says the analysis was done in Matlab.
18	#
19	# Data the paper used.
20	# - Recording task. Male Long-Evans rats; behaviour across three rats (Figure 1d). Six tetrodes in
[... 742 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper docs docs/archives tools entries/fouke-2025; cat docs/archives/crcns.md; cat paper/ofc-2.data-description.txt; cat papers/datasets/kepecs-2008.yaml; ls papers/author-notes questions | grep -i -E "kepecs|notes"; nproc; free -g | head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md | head -150; cat docs/design.md | head -200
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
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -220; python3 - <<'E'
import json,glob
for f in glob.glob('entries/fouke-2025/*.ipynb'):
    nb=json.load(open(f));print(f,len(nb['cells']),nb['metadata'])
    for c in nb['cells'][:9]:print('---',c['cell_type'],c['metadata'],''.join(c['source'])[:1800])
E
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
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.1038-nature07200.txt | head -c 74000 | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls schemas; cat schemas/attempt*.json | head -400; grep -n "def \|error(\|problems.append\|errors.append" tools/entry.py | head -150; pip list 2>/dev/null | grep -i -E "numpy|scipy|fsspec|pandas|nbformat|matplotlib|aiohttp"; which uv
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=ofc-2/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/ofc-2/live/checksums.md5; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/ofc-2/checksums.md5 | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 1,420p paper/10.1038-nature07200.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 56000 paper/10.1038-nature07200.txt | tail -c 27000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +56000 paper/10.1038-nature07200.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 400,1000p schemas/attempt.schema.json; sed -n 470,535p tools/entry.py; sed -n 690,732p tools/entry.py; uv venv -q $TMPDIR/v --python 3.13 && uv pip install -q --python $TMPDIR/v/bin/python numpy scipy pandas matplotlib fsspec aiohttp && echo ok; cat entries/fouke-2025/requirements.lock.txt | head -5; grep -n "python" tools/entry.py | head -20
```

```
"verifications": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "by",
          "results"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person",
[... 564 more lines not kept]
```

**Agent**

Now survey the data.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cd $TMPDIR/w && cat > survey.py <<'E'
import fsspec,tarfile,io,time,collections,pickle
import scipy.io as sio, numpy as np
t0=time.time()
U="https://crcnsarchive.s3-us-west-2.amazonaws.com/ofc-2/live/data.tar.gz"
print(fsspec.open(U.replace('data.tar.gz','filelist.txt')).open().read().decode())
f=fsspec.open(U,block_size=2**22,cache_type='readahead').open()
names=[];keys=collections.Counter();ex={};D={}
with tarfile.open(fileobj=f,mode='r|gz') as t:
    for m in t:
        names.append((m.name,m.size))
        if not m.isfile(): continue
        b=t.extractfile(m).read()
        if not m.name.endswith('.mat'): print(m.name,m.size,b[:100]); continue
        try: d=sio.loadmat(io.BytesIO(b),squeeze_me=True)
        except Exception as e: print('ERR',m.name,m.size,e,b[:60]); continue
        d={k:v for k,v in d.items() if not k.startswith('__')}
        D[m.name]=d
        kk=(m.name.split('/')[-1][:5],tuple(sorted(d)))
        keys[kk]+=1; ex.setdefault(kk,m.name)
print(time.time()-t0)
pickle.dump(D,open('D.pkl','wb'));pickle.dump(names,open('n.pkl','wb'))
for k,v in keys.items(): print(v,ex[k],k)
E
time $TMPDIR/v/bin/python -I survey.py | cut -c1-900 | head -80
```

```
# CRCNS.org 'ofc-2' dataset files
# To use this for fetching files, comment out files that are
# not needed by putting a '#' as the first character on the line (default mode)
# or put a '+' as the first character to specifiy files to be fetched (+ mode).
# mode='default' (change to '+' for + mode).
 data.tar.gz	82244765 (78.4 MB)
 docs/crcns_ofc-2_data_description.doc	34304 (33.5 KB)
 docs/crcns_ofc-2_data_description.pdf	45637 (44.5 KB)
 checksums.md5	237

6.130690336227417
52 data/N1/040715/TrialEvents.mat ('Trial', ('BaseEnd', 'BaseStart', 'BaseValid', 'OdorPokeIn', 'OdorPokeOut', 'OdorPokeValid', 'OdorValveID', 'OdorValveOff', 'OdorValveOn', 'TrialStart', 'WaterPokeID', 'WaterPokeIn', 'WaterPokeOut', 'WaterPokeValid', 'WaterValveID', 'WaterValveOff', 'WaterValveOn'))
40 data/N1/040715/Sc5_1.mat ('Sc5_1', ('TS',))
52 data/N1/040715/TrialEvents2.mat ('Trial', ('BaseEnd', 'BaseStart', 'BaseValid', 'ChoiceDir', 'ChoiceLeft', 'ChoiceMissed', 'ChoiceRewarded', 'ChoiceRight', 'Correct', 'Error', 'LeftCorrect', 'LeftError', 'MovementDur', 'OdorCategory', 'OdorConc', 'OdorLeft', 'OdorLeftCorrect', 'OdorLeftError', 'OdorPairID', 'OdorPokeIn', 'OdorPokeOut', 'OdorPokeValid', 'OdorRatio', 'OdorRight', 'OdorRightCorrect', 'OdorRightError', 'OdorSampDur', 'OdorValveID', 'OdorValveOff', 'OdorValveOn', 'RewardMissed', 'RewardProb', 'RightCorrect', 'RightError', 'Stimulus', 'TrialStart', 'WaterPokeIn', 'WaterPokeOut', 'WaterPokeValid', 'WaterValveID', 'WaterValveOff', 'WaterValveOn', 'WaterWaitDur'))
47 data/N1/040715/Sc1_1.mat ('Sc1_1', ('TS',))
38 data/N1/040715/Sc4_2.mat ('Sc4_2', ('TS',))
39 data/N1/040715/Sc1_2.mat ('Sc1_2', ('TS',))
49 data/N1/040715/Sc4_1.mat ('Sc4_1', ('TS',))
15 data/N1/040710/Sc1_4.mat ('Sc1_4', ('TS',))
24 data/N1/040710/Sc6_1.mat ('Sc6_1', ('TS',))
[... 43 more lines not kept]
```

**Agent**

Small and quick to load. Now the per-session structure.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > s2.py <<'E'
import pickle,numpy as np,collections
D=pickle.load(open('D.pkl','rb'))
S=sorted({k.rsplit('/',1)[0] for k in D})
a='data/N1/040709'
for f in ('TrialEvents.mat','TrialEvents2.mat'):
    print(f)
    for k,v in D[a+'/'+f].items():
        v=np.asarray(v); print(' ',k,v.shape,v.dtype,v.ravel()[:7], 'nan',np.isnan(v.astype(float)).mean().round(2), 'uniq',np.unique(v[~np.isnan(v.astype(float))])[:8] if v.dtype.kind in 'fiu' else '')
print({k:(v['TS'].shape,v['TS'].dtype,v['TS'][:3]) for k,v in D.items() if k.startswith(a) and 'Sc' in k})
tot=0
for s in S:
    e=D[s+'/TrialEvents2.mat']; n=sum(1 for k in D if k.startswith(s+'/Sc')); tot+=n
    r=np.asarray(e['OdorRatio'],float); c=np.asarray(e['Correct'],float); er=np.asarray(e['Error'],float)
    wv=np.asarray(e['WaterValveOn'],float); wi=np.asarray(e['WaterPokeIn'],float); wo=np.asarray(e['WaterPokeOut'],float)
    dl=wv; dl2=wv-wi
    def q(x): 
        x=x[~np.isnan(x)]; return np.round(np.percentile(x,[0,1,50,100]),3) if len(x) else x
    rr={}
    for u in np.unique(r[~np.isnan(r)]):
        m=r==u; rr[int(u)]=(int(np.nansum(c[m])),int(np.nansum(er[m])))
    print(s[5:],'cells',n,'tr',len(r),rr,'WVraw',q(dl),'stay',q(wo-wi),'concs',np.unique(np.asarray(e['OdorConc'],float)[~np.isnan(np.asarray(e['OdorConc'],float))]),'pair',np.unique(e['OdorPairID']),'miss',int(np.nansum(e['ChoiceMissed'])),int(np.nansum(e['RewardMissed'])))
print(tot)
E
$TMPDIR/v/bin/python -I s2.py
```

```
TrialEvents.mat
  TrialStart (503,) float64 [       nan 238.613333 268.315394 278.349815 288.06754  294.785581
 301.51007 ] nan 0.0 uniq [238.613333 268.315394 278.349815 288.06754  294.785581 301.51007
 307.926822 314.415711]
  WaterValveID (503,) uint8 [0 0 0 1 2 1 0] nan 0.0 uniq [0 1 2]
  WaterValveOff (503,) float64 [     nan      nan      nan 6.23844  2.943047 3.220962      nan] nan 0.33 uniq [1.615131 2.314057 2.616989 2.670154 2.751498 2.791891 2.850605 2.853643]
  WaterValveOn (503,) float64 [     nan      nan      nan 5.51676  2.36096  2.498352      nan] nan 0.33 uniq [1.140769 1.925379 1.938523 2.017356 2.080007 2.120338 2.14024  2.199512]
  OdorValveID (503,) uint8 [5 4 5 3 4 2 5] nan 0.0 uniq [1 2 3 4 5 6]
  OdorValveOff (503,) float64 [     nan      nan 6.21457  4.502781 1.716346 1.484714 2.327263] nan 0.22 uniq [0.627316 1.167429 1.181627 1.318771 1.438648 1.451575 1.452071 1.484714]
  OdorValveOn (503,) float64 [     nan      nan 6.074202 4.115405 1.328908 1.097431 2.130506] nan 0.22 uniq [0.612777 0.65162  0.729864 0.808759 0.866109 0.998882 1.032145 1.038779]
  BaseEnd (503,) float64 [     nan      nan 5.612773 3.484592 0.899347 0.629306 1.414257] nan 0.22 uniq [0.049358 0.163717 0.167623 0.310626 0.328203 0.344788 0.351856 0.419901]
  BaseStart (503,) float64 [     nan      nan 5.112773 2.984592 0.399347 0.129306 0.914257] nan 0.22 uniq [-0.450642 -0.336283 -0.332377 -0.189374 -0.171797 -0.155212 -0.148144
 -0.080099]
  BaseValid (503,) uint8 [0 0 1 1 1 1 1] nan 0.0 uniq [0 1]
  WaterPokeID (503,) float64 [nan nan  2.  1.  2.  1.  2.] nan 0.23 uniq [1. 2.]
  WaterPokeValid (503,) uint8 [0 0 1 1 1 1 1] nan 0.0 uniq [0 1]
  WaterPokeOut (503,) float64 [     nan      nan 7.151173 7.969232 3.667827 4.816346 3.448657] nan 0.23 uniq [2.340903 2.460749 2.638255 2.686398 2.747778 2.764611 2.820101 2.825898]
  WaterPokeIn (503,) float64 [     nan      nan 6.734533 4.953552 1.961587 1.860186 3.270097] nan 0.23 uniq [1.428263 1.464037 1.621021 1.650626 1.684
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > s3.py <<'E'
import pickle,numpy as np,collections
D=pickle.load(open('D.pkl','rb'))
S=sorted({k.rsplit('/',1)[0] for k in D})
q=lambda x,p=(0,1,5,50,95,100): np.round(np.percentile(x[~np.isnan(x)],p),2) if (~np.isnan(x)).any() else None
for s in S:
    e={k:np.asarray(v,float) for k,v in D[s+'/TrialEvents2.mat'].items()}; e1={k:np.asarray(v,float) for k,v in D[s+'/TrialEvents.mat'].items()}
    d=e['WaterValveOn']-e['WaterPokeIn']; stay=e['WaterPokeOut']-e['WaterPokeIn']
    c=e['Correct']==1; er=e['Error']==1; ch=~np.isnan(e['ChoiceDir'])
    dd=np.sort(d[~np.isnan(d)])[:6].round(3)
    left=stay-d
    wwd=e['WaterWaitDur']
    print(s[5:],'delay',q(d),'low',dd,'nvalveErr',int((~np.isnan(d)&er).sum()),'corr no valve',int((np.isnan(d)&c).sum()),'neither',int((ch&~c&~er).sum()),'maxdiffWWD',np.nanmax(abs(wwd-d)),'stay<.4 c/e',round((stay[c]<.4).mean(),2),round((stay[er]<.4).mean(),2),'cat',[ (int(p),int(r),int(((e['OdorPairID']==p)&(e['OdorRatio']==r)).sum()),np.unique(e['OdorCategory'][(e['OdorPairID']==p)&(e['OdorRatio']==r)]).astype(int).tolist()) for p in (1,2) for r in np.unique(e['OdorRatio']) if ((e['OdorPairID']==p)&(e['OdorRatio']==r)).any()] if s[5:7]!='N1' or s==S[0] else '','RP',np.unique(e['RewardProb']), 'corr==choice=cat', np.mean((e['ChoiceDir']==e['OdorCategory'])[c]).round(3), np.mean((e['ChoiceDir']!=e['OdorCategory'])[er]).round(3),'ev1==ev2',all(np.array_equal(e[k],e1[k],equal_nan=True) for k in e if k in e1))
E
$TMPDIR/v/bin/python -I s3.py
```

```
N1/040624 delay [0.23 0.28 0.32 0.46 0.6  0.72] low [0.228 0.266 0.277 0.278 0.294 0.296] nvalveErr 6 corr no valve 2 neither 0 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.09 cat [(1, 0, 86, [2]), (1, 32, 92, [2]), (1, 68, 86, [1]), (1, 100, 89, [1])] RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040625 delay [-17.42   0.3    0.34   0.47   0.61   8.6 ] low [-17.417   0.295   0.298   0.299   0.31    0.312] nvalveErr 14 corr no valve 3 neither 1 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.15 cat  RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040626 delay [0.28 0.31 0.34 0.47 0.61 0.97] low [0.279 0.29  0.298 0.311 0.312 0.313] nvalveErr 4 corr no valve 7 neither 0 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.1 cat  RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040627 delay [0.27 0.31 0.33 0.47 0.61 0.81] low [0.271 0.307 0.308 0.309 0.309 0.309] nvalveErr 6 corr no valve 2 neither 2 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.1 cat  RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040628 delay [0.29 0.31 0.33 0.48 0.6  0.85] low [0.285 0.296 0.305 0.305 0.308 0.309] nvalveErr 0 corr no valve 6 neither 1 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.18 cat  RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040629 delay [0.29 0.31 0.33 0.47 0.61 0.88] low [0.293 0.296 0.304 0.307 0.313 0.315] nvalveErr 1 corr no valve 20 neither 6 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.23 cat  RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040630b delay [0.21 0.29 0.33 0.47 0.6  0.87] low [0.212 0.272 0.283 0.292 0.297 0.306] nvalveErr 29 corr no valve 2 neither 0 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.06 cat  RP [1.] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040701c delay [0.32 0.33 0.35 0.48 0.61 1.39] low [0.318 0.331 0.333 0.338 0.348 0.35 ] nvalveErr 25 corr no valve 3 neither 1 maxdiffWWD 0.0 stay<.4 c/e 0.01 0.05 cat  RP [0.5 1. ] corr==choice=cat 1.0 1.0 ev1==ev2 True
N1/040702 delay [0.3  0.31 0.33 0.47 0.63 0.79] low [0.298 0.301 0.305 0.312 0.315 0.315] nvalveErr 8 corr no valve 6 neither 3 maxdiffWWD 0.0 stay<.4 c/e 0.0 0.0 cat
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > s4.py <<'E'
import pickle,numpy as np,collections
D=pickle.load(open('D.pkl','rb'))
S=sorted({k.rsplit('/',1)[0] for k in D})
nc=collections.Counter(k.rsplit('/',1)[0] for k in D if '/Sc' in k)
tot=collections.Counter()
T=collections.Counter()
for s in S:
    e={k:np.asarray(v,float) for k,v in D[s+'/TrialEvents2.mat'].items()}
    c=e['Correct']==1; er=e['Error']==1;R=e['OdorRatio'];P=e['OdorPairID']
    has=np.isin(R,[44,56]).any(); T['5644cells']+=nc[s]*has; T['n']+=nc[s]
    for nm,m in (('all',P>0),('p1',P==1)):
        for n in (5,): T['>5 '+nm]+=nc[s]*all((er&m&(R==x)).sum()>n for x in (32,68))
    ch=~np.isnan(e['ChoiceDir'])
    f=lambda rs,m=P>0: (100*(c&np.isin(R,rs)&m).sum()/max(1,((c|er)&np.isin(R,rs)&m).sum())).round(1)
    d=e['WaterValveOn']-e['WaterPokeIn'];d=d[d>0]
    TT=e['TrialStart']; TT=TT[~np.isnan(TT)]
    print(s[5:],nc[s],'acc',f([0,100]),f([32,68]),f([44,56]),'| p1',f([0,100],P==1),f([32,68],P==1),f([44,56],P==1),'min',d.min().round(3),np.percentile(d,1).round(3),
      'valve err port==choice',np.mean((e['WaterValveID']==e['ChoiceDir'])[er&~np.isnan(e['WaterValveOn'])]) if (er&~np.isnan(e['WaterValveOn'])).any() else '',
      'TS mono',(np.diff(TT)>0).all(),'nan',int(np.isnan(e['TrialStart']).sum()),'neg delay n',int(((e['WaterValveOn']-e['WaterPokeIn'])<=0).sum()), 'valve abs0',int((abs(e['WaterValveOn']+e['TrialStart'])<1).sum()),
      'RP<1 stim',sorted({(int(a),int(b),round(x,2)) for a,b,x in zip(P,R,e['RewardProb']) if x<1})[:12])
print(T)
s='data/N48/050331'; e={k:np.asarray(v,float) for k,v in D[s+'/TrialEvents2.mat'].items()}
for p,r in sorted(set(zip(e['OdorPairID'],e['OdorRatio']))):
    m=(e['OdorPairID']==p)&(e['OdorRatio']==r)
    print(p,r,'stim',np.unique(e['Stimulus'][m]),'valve',np.unique(e['OdorValveID'][m]),'RP',np.unique(e['RewardProb'][m]),'corr',int((m&(e['Correct']==1)).sum()),'err',int((m&(e['Error']==1)).sum()),'rew',int((m&(e['ChoiceRewarded']==1)).sum()),int((m&(e['Correct']==1)&~np.isnan(e['WaterValveOn'])).sum()))
# weird session
for s in ('data/N48/050325','data/N1/040701c'):
    e={k:np.asarray(v,float) for k,v in D[s+'/TrialEvents2.mat'].items()}
    d=e['WaterValveOn']-e['WaterPokeIn'];
    print(s,np.sort(d[~np.isnan(d)])[:80].round(2)); i=np.where(d<0)[0]; print(i)
    m=e['OdorRatio']==50; print(int(m.sum()), np.unique(e['OdorCategory'][m]),np.unique(e['RewardProb'][m]),np.nanmean(e['ChoiceDir'][m]), (~np.isnan(e['WaterValveOn'][m])).sum())
# clock and duplicates
for s in S:
    e={k:np.asarray(v,float) for k,v in D[s+'/TrialEvents2.mat'].items()}; ts=e['TrialStart']
    lo=min(D[k]['TS'][0] for k in D if k.startswith(s+'/Sc'))/1e4; hi=max(D[k]['TS'][-1] for k in D if k.startswith(s+'/Sc'))/1e4
    uns=[k for k in D if k.startswith(s+'/Sc') and (np.diff(D[k]['TS'])<0).any()]
    if lo>np.nanmin(ts)+60 or hi<np.nanmax(ts)-60 or uns: print(s,lo,hi,np.nanmin(ts),np.nanmax(ts),uns)
E
$TMPDIR/v/bin/python -I s4.py
```

```
N1/040624 14 acc 96.9 75.8 0.0 | p1 96.9 75.8 0.0 min 0.228 0.277 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040625 11 acc 94.0 75.5 0.0 | p1 94.0 75.5 0.0 min 0.295 0.308 valve err port==choice 0.0 TS mono False nan 3 neg delay n 1 valve abs0 0 RP<1 stim []
N1/040626 8 acc 98.7 81.7 0.0 | p1 98.7 81.7 0.0 min 0.279 0.307 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040627 6 acc 97.6 78.7 0.0 | p1 97.6 78.7 0.0 min 0.271 0.309 valve err port==choice 0.0 TS mono True nan 2 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040628 7 acc 99.4 81.7 0.0 | p1 99.4 81.7 0.0 min 0.285 0.306 valve err port==choice  TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040629 5 acc 99.5 87.8 0.0 | p1 99.5 87.8 0.0 min 0.293 0.311 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040630b 9 acc 89.0 78.1 0.0 | p1 89.0 78.1 0.0 min 0.212 0.29 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040701c 12 acc 96.2 97.4 0.0 | p1 96.2 97.4 0.0 min 0.318 0.332 valve err port==choice 0.64 TS mono False nan 2 neg delay n 0 valve abs0 0 RP<1 stim [(1, 50, np.float64(0.5))]
N1/040702 12 acc 95.2 94.5 78.4 | p1 95.2 94.5 78.4 min 0.298 0.307 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040704 11 acc 100.0 96.2 75.4 | p1 100.0 96.2 75.4 min 0.275 0.318 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040705 11 acc 96.8 94.9 70.5 | p1 96.8 94.9 70.5 min 0.294 0.317 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040706 15 acc 98.0 96.9 74.8 | p1 98.0 96.9 74.8 min 0.302 0.322 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 stim []
N1/040707 15 acc 95.3 94.0 73.0 | p1 95.3 94.0 73.0 min 0.301 0.316 valve err port==choice 0.0 TS mono True nan 1 neg delay n 0 valve abs0 0 RP<1 
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > dup.py <<'E'
import pickle,numpy as np,collections
D=pickle.load(open('D.pkl','rb'))
C=sorted(k for k in D if '/Sc' in k)
ts={k:np.round(np.sort(np.atleast_1d(D[k]['TS']).astype(float))).astype(np.int64) for k in C}
print('min spikes',sorted((len(v),k) for k,v in ts.items())[:8])
sz=collections.defaultdict(list)
for k,v in ts.items(): sz[(len(v),v[0],v[-1])].append(k)
print('identical',[v for v in sz.values() if len(v)>1])
S=sorted({k.rsplit('/',1)[0] for k in C})
# within session coincidence at +-0.1ms; report fraction of smaller train
from collections import defaultdict
h=[]
for s in S:
    ks=[k for k in C if k.startswith(s+'/Sc')]
    for i,a in enumerate(ks):
        for b in ks[i+1:]:
            x,y=ts[a],ts[b]
            if len(x)>len(y): x,y=y,x
            j=np.searchsorted(y,x); 
            dd=np.minimum(abs(y[np.clip(j,0,len(y)-1)]-x),abs(y[np.clip(j-1,0,len(y)-1)]-x))
            f=(dd<=1).mean(); h.append((f,a,b,len(x),len(y)))
h.sort(reverse=True)
for r in h[:25]: print(r)
# trial tables duplicated between sessions
T={s:np.asarray(D[s+'/TrialEvents2.mat']['TrialStart'],float) for s in S}
for i,a in enumerate(S):
    for b in S[i+1:]:
        x=T[a][~np.isnan(T[a])];y=T[b][~np.isnan(T[b])]
        n=len(np.intersect1d(x,y))
        o=np.asarray(D[a+'/TrialEvents2.mat']['OdorRatio']),np.asarray(D[b+'/TrialEvents2.mat']['OdorRatio'])
        m=min(map(len,o)); 
        if n>3 or (o[0][:m]==o[1][:m]).mean()>.6: print('dup',a,b,n)
E
$TMPDIR/v/bin/python -I dup.py
```

```
min spikes [(224, 'data/N48/050325/Sc3_2.mat'), (261, 'data/N1/040708/Sc2_8.mat'), (273, 'data/N48/050330/Sc2_1.mat'), (274, 'data/N1/040626/Sc4_2.mat'), (305, 'data/N49/050703/Sc2_3.mat'), (342, 'data/N1/040624/Sc5_3.mat'), (395, 'data/N1/040701c/Sc4_2.mat'), (403, 'data/N48/050330/Sc3_2.mat')]
identical []
(np.float64(1.0), 'data/N48/050331/Sc1_2.mat', 'data/N48/050331/Sc1_3.mat', 8734, 16109)
(np.float64(1.0), 'data/N48/050331/Sc1_1.mat', 'data/N48/050331/Sc1_3.mat', 7375, 16109)
(np.float64(1.0), 'data/N1/040704/Sc6_1.mat', 'data/N1/040704/Sc6_4.mat', 53492, 66688)
(np.float64(1.0), 'data/N1/040704/Sc6_1.mat', 'data/N1/040704/Sc6_3.mat', 11397, 66688)
(np.float64(1.0), 'data/N1/040702/Sc6_2.mat', 'data/N1/040702/Sc6_5.mat', 9348, 48680)
(np.float64(1.0), 'data/N1/040702/Sc6_1.mat', 'data/N1/040702/Sc6_3.mat', 105124, 199105)
(np.float64(0.7805293681114807), 'data/N1/040706/Sc4_1.mat', 'data/N1/040706/Sc5_1.mat', 36383, 37651)
(np.float64(0.7018629908103592), 'data/N1/040702/Sc6_1.mat', 'data/N1/040702/Sc6_4.mat', 119700, 199105)
(np.float64(0.24960644627658155), 'data/N1/040627/Sc2_1.mat', 'data/N1/040627/Sc2_2.mat', 37479, 45834)
(np.float64(0.1653892170791894), 'data/N1/040704/Sc6_2.mat', 'data/N1/040704/Sc6_4.mat', 53492, 211910)
(np.float64(0.13285748560460653), 'data/N1/040704/Sc6_1.mat', 'data/N1/040704/Sc6_2.mat', 66688, 211910)
(np.float64(0.12269810267857142), 'data/N48/050322/Sc5_1.mat', 'data/N48/050322/Sc5_2.mat', 14336, 23068)
(np.float64(0.09659940209267563), 'data/N49/050720/Sc4_1.mat', 'data/N49/050720/Sc4_4.mat', 5352, 14611)
(np.float64(0.08167347633639768), 'data/N48/050320/Sc4_2.mat', 'data/N48/050320/Sc4_3.mat', 23496, 39310)
(np.float64(0.05878740019303325), 'data/N1/040704/Sc6_3.mat', 'data/N1/040704/Sc6_4.mat', 11397, 53492)
(np.float64(0.04428923582580115), 'data/N1/040702/Sc6_2.mat', 'data/N1/040702/Sc6_4.mat', 48680, 119700)
(np.float64(0.04315027157513579), 'data/N48/050322/Sc3_2.mat', 'data/N48/050322/Sc5_4.mat', 3314, 289135)
(np.fl
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/kepecs-2008 && cat > entries/kepecs-2008/ofc2.py <<'E'
"""Loading and measures for CRCNS ofc-2 (unversioned), the recordings of Kepecs et al. (2008).

The data set is one gzipped tar file. It is streamed once, member by member, and nothing is written to
disk. Where a parameter comes from is said beside it: "criterion" is the claims file
(claims/kepecs-2008.yaml), which cites the paper; "paper" is a passage taken from the paper by this
attempt (docs/protocol.md, Author, step 1.6); "assumption" and "standard choice" are what they say.

Units of the files, checked in the notebook: `TrialStart` is in seconds on the recording's clock, the
other event times are in seconds from `TrialStart`, and spike times (`TS`) are in units of 0.1 ms.
"""

import hashlib
import io
import tarfile
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

DATASET = "crcns:ofc-2/unversioned"
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/ofc-2/live/"
PAPER = "kepecs-2008"
MIXTURES = np.array([0, 32, 44, 56, 68, 100])  # % A, criterion (Figure 1b); a 50/50 stimulus of one session is left out
MIXED = np.array([32, 44, 56, 68])
WINDOW = 0.4       # s after choice port entry, criterion RATE (Methods, Behavioural task; Figure 2a legend)
N_SHUFFLES = 200   # criterion PERM (Methods Summary)
ALPHA = 0.05       # criterion PERM
SEED_STEPS = (0, 1000, 2000, 3000, 4000)  # docs/protocol.md, "Say how much the seed matters"


def seed(claim, step=0):
    """The protocol's seed for a claim."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + step


# --- loading -------------------------------------------------------------------------------------

class _Hashed:
    """A file read from start to end, whose MD5 is computed on the way."""

    def __init__(self, f):
        self.f, self.md5 = f, hashlib.md5()

    def read(self, n=-1):
        block = self.f.read(n)
        self.md5.update(block)
        return block


def published_md5():
    with fsspec.open(URL + "checksums.md5").open() as f:
        return dict(line.split()[::-1] for line in f.read().decode().splitlines() if line.strip())


def load():
    """Every session: {name: {rat, trials (DataFrame of TrialEvents2), events (of TrialEvents),
    units {label: spike times in s}}}, and the MD5 of the archive as read.

    A unit's label follows the paper's names: Sc6_2.mat of N1/040709 is N1-040709-6.2."""
    sessions = {}
    f = _Hashed(fsspec.open(URL + "data.tar.gz", block_size=2**22, cache_type="readahead").open())
    with tarfile.open(fileobj=f, mode="r|gz") as tar:
        for member in tar:
            if not member.name.endswith(".mat"):
                continue
            _, rat, date, name = member.name.split("/")
            d = loadmat(io.BytesIO(tar.extractfile(member).read()), squeeze_me=True)
            s = sessions.setdefault(f"{rat}-{date}", {"rat": rat, "units": {}})
            if name.startswith("TrialEvents"):
                table = pd.DataFrame({k: np.asarray(v, float) for k, v in d.items() if not k.startswith("__")})
                s["trials" if name == "TrialEvents2.mat" else "events"] = table
            else:
                tetrode, cluster = name[2:-4].split("_")
                s["units"][f"{rat}-{date}-{tetrode}.{cluster}"] = np.atleast_1d(d["TS"]).astype(float) / 1e4
    while f.read(2**20):
        pass
    sessions = dict(sorted(sessions.items()))
    for s in sessions.values():
        s["units"] = dict(sorted(s["units"].items()))
    return sessions, f.md5.hexdigest()


# --- trials and rates ----------------------------------------------------------------------------

def delays(trials):
    """Time from choice port entry to the opening of the water valve on correct trials that have one."""
    d = (trials.WaterValveOn - trials.WaterPokeIn)[trials.Correct == 1]
    return d[d.notna()]


def first_reward(trials, how="shortest"):
    """The first possible time of reward of a session.

    shortest: the shortest delay over rewarded trials (criterion RATE), over delays above 0, as a valve
        that opens before the entry it follows is a wrong record.
    programmed: the 5th percentile of the delays above 0, less 0.05 s, rounded to 0.1 s: the start of the
        uniform distribution the delays were drawn from, which single early trials do not move. A variant.
    """
    d = delays(trials)
    d = d[d > 0]
    return d.min() if how == "shortest" else round(np.percentile(d, 5) - 0.05, 1)


def rates(session, pairs="one", leave="stay", window="shortest", length=WINDOW):
    """RATE of every unit on every usable trial of a session: (trials table, units x trials rates, spike counts).

    Usable: marked Correct or Error, one of the six mixtures, a valve time (if any) after the entry.
    pairs: "one" keeps the first odour pair (OdorPairID 1), "all" both.
    leave: what is done when the rat leaves before the window ends (criterion RATE, OPEN):
        "stay" (a) spikes up to the exit over the time in the port; "full" (b) the full window; "drop" (c).
    window: "shortest" or "programmed" (first_reward), at most `length`; or "censored": `length` s in every
        session, cut on each trial at its own valve opening; or a number of seconds.
    Spikes during or after the valve opening never count (criterion; Methods Summary).
    """
    t = session["trials"]
    valve = t.WaterValveOn - t.WaterPokeIn
    stay = t.WaterPokeOut - t.WaterPokeIn
    if isinstance(window, str):
        w = length if window == "censored" else min(length, first_reward(t, window))
    else:
        w = window
    duration = np.minimum(w, valve.fillna(np.inf))
    if leave == "stay":
        duration = np.minimum(duration, stay)
    ok = ((t.Correct == 1) | (t.Error == 1)) & t.OdorRatio.isin(MIXTURES) & ~(valve <= 0) & (duration > 0)
    if pairs == "one":
        ok &= t.OdorPairID == 1
    if leave == "drop":
        ok &= stay >= w
    index = np.flatnonzero(ok)
    start = (t.TrialStart + t.WaterPokeIn).to_numpy()[index]
    keep = np.isfinite(start)
    index, start = index[keep], start[keep]
    duration = duration.to_numpy()[index]
    counts = np.array([np.searchsorted(ts, start + duration) - np.searchsorted(ts, start)
                       for ts in session["units"].values()])
    table = pd.DataFrame({"trial": index, "mix": t.OdorRatio.to_numpy()[index].astype(int),
                          "correct": t.Correct.to_numpy()[index] == 1, "side": t.ChoiceDir.to_numpy()[index],
                          "duration": duration})
    return table, counts / duration, counts


def rate_tables(sessions, **options):
    """`rates` for every session."""
    return {name: rates(s, **options) for name, s in sessions.items()}


# --- outcome preference --------------------------------------------------------------------------

def index_and_p(rate, group, rng=None, n_shuffles=N_SHUFFLES):
    """2 x (ROC area - 0.5) of `rate` (units x trials), positive when it is higher where `group` is True,
    equal rates counting one half (criterion OP), with its two-sided and one-sided permutation P
    (criterion PERM). Every unit has its own shuffles. NaN when a group is empty."""
    n1, n0 = int(group.sum()), int((~group).sum())
    k = len(rate)
    if n1 == 0 or n0 == 0:
        return np.full(k, np.nan), np.full(k, np.nan), np.full(k, np.nan)
    ranks = stats.rankdata(rate, axis=1)

    def area(rank_sum):
        return 2 * (rank_sum - n1 * (n1 + 1) / 2) / (n1 * n0) - 1

    observed = area(ranks[:, group].sum(1))
    if rng is None:
        return observed, None, None
    two, one = np.empty(k), np.empty(k)
    labels = np.tile(group, (n_shuffles, 1))
    for i in range(k):
        shuffled = area(rng.permuted(labels, axis=1) @ ranks[i])
        two[i] = (np.abs(shuffled) >= abs(observed[i]) - 1e-12).mean()
        one[i] = (np.sign(observed[i]) * shuffled >= abs(observed[i]) - 1e-12).mean()
    return observed, two, one


def preference(tables, mixtures, rng, tail="two"):
    """OP and its P for every unit, over the trials of `mixtures`; NaN where a unit has no such trials or no
    correct or no error trials. Columns: unit, rat, session, op, p, errors (error trials used)."""
    rows = []
    for name, (t, rate, _) in tables.items():
        m = t.mix.isin(mixtures).to_numpy()
        correct = t.correct.to_numpy()[m]
        op, two, one = index_and_p(rate[:, m], correct, rng)
        p = two if tail == "two" else one
        rows += [(u, name.split("-")[0], name, a, b, int((~correct).sum()), int(m.sum()))
                 for u, a, b in zip(UNITS[name], op, p)]
    return pd.DataFrame(rows, columns=["unit", "rat", "session", "op", "p", "errors", "trials"]).set_index("unit")


def difficulty(tables, rng, tail="two"):
    """DI: the same index between correct trials of the pure odours (positive) and of the mixtures."""
    rows = []
    for name, (t, rate, _) in tables.items():
        m = t.correct.to_numpy()
        di, two, one = index_and_p(rate[:, m], ~t.mix.isin(MIXED).to_numpy()[m], rng)
        rows += list(zip(UNITS[name], di, two if tail == "two" else one))
    return pd.DataFrame(rows, columns=["unit", "di", "p"]).set_index("unit")


UNITS = {}  # session name -> unit labels, in the order of the rows of `rates`; filled by `name_units`


def name_units(sessions):
    UNITS.clear()
    UNITS.update({name: list(s["units"]) for name, s in sessions.items()})


def signs(op):
    """Units significantly negative, and significantly positive."""
    return op.index[(op.p < ALPHA) & (op.op < 0)], op.index[(op.p < ALPHA) & (op.op > 0)]


def one_unit(tables, unit):
    """Trials table, rates and spike counts of one unit."""
    name = unit.rsplit("-", 1)[0]
    t, rate, counts = tables[name]
    i = UNITS[name].index(unit)
    return t, rate[i], counts[i]


# --- population curves ---------------------------------------------------------------------------

def curves(tables, units, norm="max"):
    """Mean RATE by mixture and outcome of each unit, divided by its maximum over the conditions plotted
    (criterion NORM (a)) or by its mean over them (b). Correct at the six mixtures and error at the four
    mixed ones (criterion fig4g-population-pattern). Columns c0..c100, e32..e68; NaN without trials."""
    rows = {}
    for u in units:
        t, r, _ = one_unit(tables, u)
        mix, ok = t.mix.to_numpy(), t.correct.to_numpy()
        row = {f"c{m}": r[(mix == m) & ok].mean() if ((mix == m) & ok).any() else np.nan for m in MIXTURES}
        row |= {f"e{m}": r[(mix == m) & ~ok].mean() if ((mix == m) & ~ok).any() else np.nan for m in MIXED}
        rows[u] = row
    c = pd.DataFrame(rows).T
    scale = c.max(axis=1) if norm == "max" else c.mean(axis=1)
    return c.div(scale.where(scale > 0), axis=0)


def pattern(c, sign=1):
    """The three parts of the model's pattern on the mean curves (criterion fig4g-population-pattern; sign -1
    for the opposite pattern of positive units): sizes, each of which must be above 0."""
    m = sign * c.mean()
    near, easy = [44, 56], [32, 68]
    gap = {k: m[f"e{k}"] - m[f"c{k}"] for k in MIXED}
    return {"near minus pure, correct": m[["c44", "c56"]].mean() - m[["c0", "c100"]].mean(),
            "smallest error minus correct": min(gap.values()),
            "gap 32,68 minus gap 44,56": np.mean([gap[k] for k in easy]) - np.mean([gap[k] for k in near])}


def accuracy_by_rate(tables, units, bins=14):
    """Accuracy (%) in equal-width bins of each unit's RATE divided by its maximum (criterion
    fig4h-accuracy-by-rate): units x bins, NaN for empty bins."""
    out = []
    for u in units:
        t, r, _ = one_unit(tables, u)
        b = np.minimum((r / r.max() * bins).astype(int), bins - 1)
        ok = t.correct.to_numpy()
        out.append([100 * ok[b == k].mean() if (b == k).any() else np.nan for k in range(bins)])
    return np.array(out)


def split_accuracy(t, counts, median_over="all", ties="drop"):
    """Accuracy (%) by mixture on trials with low and with high spike counts (criterion
    suppfig2a-example-beyond-stimulus): trials with at least one spike, against the median count over all
    trials or within the mixture; trials at the median dropped, or counted low or high."""
    m = counts > 0
    mix, ok, n = t.mix.to_numpy()[m], t.correct.to_numpy()[m], counts[m]
    low, high = {}, {}
    for k in MIXTURES:
        here = mix == k
        reference = np.median(n) if median_over == "all" and len(n) else (np.median(n[here]) if here.any() else np.nan)
        below = here & ((n <= reference) if ties == "low" else (n < reference))
        above = here & ((n >= reference) if ties == "high" else (n > reference))
        low[k] = 100 * ok[below].mean() if below.any() else np.nan
        high[k] = 100 * ok[above].mean() if above.any() else np.nan
    return pd.DataFrame({"low": low, "high": high})


# --- regression on outcome history (Methods, Multiple linear regression analysis) ----------------

LAGS = 4
TERMS = ["S", "C"] + [f"{side}{k}" for k in range(LAGS) for side in "LR"]


def design(session, table, outcome="rewarded", stimulus="distance", past="choice", received="correct"):
    """Design matrix (trials x terms, without the constant) for the trials of `table`, and which rows have
    three past trials. Outcome terms carry a minus sign (criterion suppfig5a-example-history).

    outcome: (a) "rewarded" 1 for a rewarded trial on that side, else 0; (b) "signed" 1 or -1 on the chosen side.
    stimulus: (i) "distance" of the mixture from 50% A; (ii) "accuracy" for the stimulus.
    past: lags count trials with a "choice", or "all" trials (without a choice the outcome is 0).
    received: "correct", a correct choice counts as rewarded; or "water", only when the valve opened, which
        differs where the data set withholds water on correct trials. A variant for the lagged terms.
    """
    t = session["trials"]
    chosen = t.ChoiceDir.notna().to_numpy() & ((t.Correct == 1) | (t.Error == 1)).to_numpy()
    good = (t.Correct == 1).to_numpy()
    water = good & t.WaterValveOn.notna().to_numpy()
    order = np.flatnonzero(chosen) if past == "choice" else np.arange(len(t))
    position = {trial: i for i, trial in enumerate(order)}
    side = t.ChoiceDir.to_numpy()

    def terms(trial, lag):
        win = good[trial] if lag == 0 or received == "correct" else water[trial]
        value = (1.0 if win else (0.0 if outcome == "rewarded" else -1.0)) if chosen[trial] else 0.0
        return (-value, 0.0) if side[trial] == 1 else (0.0, -value)

    if stimulus == "distance":
        s = np.abs(table.mix.to_numpy() - 50.0) / 50
    else:
        s = table.mix.map(table.groupby("mix").correct.mean()).to_numpy()
    rows, ok = [], []
    for trial in table.trial:
        i = position[trial]
        ok.append(i >= LAGS - 1)
        rows.append(sum((terms(order[i - k], k) for k in range(LAGS)), ()) if i >= LAGS - 1 else (0.0,) * (2 * LAGS))
    x = np.column_stack([s, table.side.to_numpy() - 1.5, np.array(rows)])
    return x, np.array(ok)


def _outside(z, *others):
    """What is left of each matrix after projection on the columns of z (by SVD, as the Methods fit)."""
    u, d, _ = np.linalg.svd(z, full_matrices=False)
    q = u[:, d > d[0] * 1e-10]
    return [o - q @ (q.T @ o) for o in others]


def coefficients(x, y, rng, n_shuffles=1000):
    """Least-squares coefficients of the terms and two-sided permutation P, each from shuffling the trial order
    of its own column 1,000 times and refitting (criterion). A column with no variation of its own gets 0 and 1."""
    n = len(y)
    b, p = np.zeros(x.shape[1]), np.ones(x.shape[1])
    for j in range(x.shape[1]):
        z = np.column_stack([np.delete(x, j, axis=1), np.ones(n)])
        shuffled = rng.permuted(np.tile(x[:, j], (n_shuffles, 1)), axis=1).T
        xr, yr, sr = _outside(z, x[:, j], y, shuffled)
        if (xr @ xr) < 1e-9 * n:
            continue
        b[j] = xr @ yr / (xr @ xr)
        null = (yr @ sr) / np.maximum((sr**2).sum(0), 1e-12)
        p[j] = (np.abs(null) >= abs(b[j]) - 1e-12).mean()
    return b, p


def history_gain(x, y, rng, error="squared", how="shuffle", n_shuffles=1000):
    """The full model against the one without the outcomes at lags 1 to 3 (criterion
    history-model-comparison): (reduction of the mean prediction error, % of the reduced model's, P).

    how: (1) "shuffle": the past outcomes' rows are shuffled together, 1,000 times, and the full model
        refitted; P is the share of shuffles with an error as low. (2) "swap": the two models' errors are
        swapped at random within trials; P is the share with a mean difference as large."""
    past = [TERMS.index(f"{side}{k}") for k in (1, 2, 3) for side in "LR"]
    z = np.column_stack([np.delete(x, past, axis=1), np.ones(len(y))])
    measure = np.square if error == "squared" else np.abs
    yr, block = _outside(z, y, x[:, past])
    reduced = measure(yr)
    full = measure(yr - block @ np.linalg.lstsq(block, yr, rcond=1e-10)[0])
    gain = 100 * (reduced.mean() - full.mean()) / reduced.mean() if reduced.mean() > 0 else 0.0
    if how == "swap":
        d = reduced - full
        flips = rng.integers(0, 2, (n_shuffles, len(d))) * 2 - 1
        return gain, ((flips @ d) >= d.sum() - 1e-12).mean()
    u, s, _ = np.linalg.svd(z, full_matrices=False)
    q = u[:, s > s[0] * 1e-10]
    order = rng.permuted(np.tile(np.arange(len(y)), (n_shuffles, 1)), axis=1)
    b = x[:, past][order]                                       # shuffles x trials x 6
    b = b - np.einsum("tk,skj->stj", q, np.einsum("tk,stj->skj", q, b))
    gram = np.einsum("sti,stj->sij", b, b) + 1e-9 * np.eye(len(past))
    w = np.linalg.solve(gram, np.einsum("sti,t->si", b, yr)[..., None])
    null = measure(yr - (b @ w)[..., 0]).mean(1)
    return gain, (null <= full.mean() + 1e-12).mean()


# --- the decision models -------------------------------------------------------------------------

def confidence_model(mixtures, sd_stimulus, sd_boundary, rng, n=200_000):
    """The model of the Methods (Confidence model): s = ln(A/B) + noise, b = noise, d = |s - b|. Returns the
    mixture, whether A was chosen, whether that was correct (either choice at 50% A at random) and d."""
    mix = np.repeat(np.asarray(mixtures, float), n)
    s = np.log(mix / (100 - mix)) + sd_stimulus * rng.standard_normal(len(mix))
    b = sd_boundary * rng.standard_normal(len(mix))
    a = s >= b
    correct = np.where(mix == 50, rng.random(len(mix)) < 0.5, a == (mix > 50))
    return mix, a, correct, np.abs(s - b)


def race_model(rng, n=100_000, threshold=100.0, limit=0.2, batch=5_000):
    """The race of the Supplementary Information: mean ~ U(-0.2, 0.2), s.d. 1, steps of 1; positive samples
    add to the evidence for, the size of negative ones to the evidence against, until one sum reaches the
    threshold, where it is set to the threshold ("at decision time ... = theta"). Returns the mean, whether "+"
    won, and the distance between the sums over the threshold."""
    out = []
    for _ in range(n // batch):
        mean = rng.uniform(-limit, limit, batch)
        up, down = np.zeros(batch), np.zeros(batch)
        live = np.ones(batch, bool)
        while live.any():
            x = mean[live] + rng.standard_normal(live.sum())
            up[live] += np.maximum(x, 0)
            down[live] += np.maximum(-x, 0)
            live = (up < threshold) & (down < threshold)
        plus = up >= threshold
        out.append((mean, plus, np.abs(np.minimum(up, threshold) - np.minimum(down, threshold)) / threshold))
    return tuple(np.concatenate(v) for v in zip(*out))
E
cat > $TMPDIR/w/p1.py <<'E'
import sys,time; sys.path.insert(0,'entries/kepecs-2008')
import ofc2,numpy as np,pandas as pd
S,md=ofc2.load(); ofc2.name_units(S); print(md, ofc2.published_md5())
print({n:(round(ofc2.first_reward(s['trials']),3),ofc2.first_reward(s['trials'],'programmed')) for n,s in S.items()})
cfg={'primary':{}, 'full':dict(leave='full'),'drop':dict(leave='drop'),'allpairs':dict(pairs='all'),'programmed':dict(window='programmed'),'censored':dict(window='censored')}
A=list(ofc2.MIXTURES)
for c,o in cfg.items():
    t0=time.time(); T=ofc2.rate_tables(S,**o); 
    for tail in ('two','one'):
        rng=np.random.default_rng(1); r=[]
        ops={}
        for k,m in (('all',A),('5644',[44,56]),('6832',[32,68]),('mix',[32,44,56,68]),('32',[32]),('68',[68])):
            op=ofc2.preference(T,m,rng,tail); ops[k]=op; n,p=ofc2.signs(op); den=317 if k=='5644' else 561
            r.append((k,len(n),len(p),round(len(n)/den,3),round(len(p)/den,3)))
        di=ofc2.difficulty(T,rng,tail); so=ops['mix'].p<.05; sd=di.p<.05
        both=pd.concat([ops['mix'].op,di.di],axis=1).dropna()
        e5=(ops['32'].errors>5)&(ops['68'].errors>5); sg=ops['all'].p<.05; g3=e5&sg&(ops['32'].p<.05)&(ops['68'].p<.05)
        has=ops['5644'].trials>0; g4=has&sg&(ops['5644'].p<.05)&(ops['6832'].p<.05)
        x=ops['32'].op[g3];y=ops['68'].op[g3]
        print(c,tail,r,'S8',int((so&sd).sum()),int((so&~sd).sum()),int((sd&~so).sum()),int((~so&~sd).sum()),'r',both.corr().iloc[0,1].round(2),both[(so&sd)].corr().iloc[0,1].round(2),
         '3c',int(e5.sum()),int((e5&sg).sum()),int(g3.sum()),int((x*y>0).sum()),round(np.corrcoef(x,y)[0,1]**2,2),'3d',int(has.sum()),int((has&sg).sum()),int(g4.sum()),int((ops['6832'].op.abs()>ops['5644'].op.abs())[g4].sum()),round(time.time()-t0,1))
E
$TMPDIR/v/bin/python -I $TMPDIR/w/p1.py
```

```
Tue Dec 22 11:29:19 UTC 2026
4f22e7604cda563a609669f6a00e4150 {'data.tar.gz': '4f22e7604cda563a609669f6a00e4150', 'docs/crcns_ofc-2_data_description.doc': 'c3e3e35d46421274a7ed0006862e5aef', 'docs/crcns_ofc-2_data_description.pdf': 'a2c334f7ef971e82d767f3cab4732066', 'filelist.txt': 'ffddf78755dc39e3d5687c897025a195'}
{'N1-040624': (np.float64(0.228), np.float64(0.3)), 'N1-040625': (np.float64(0.295), np.float64(0.3)), 'N1-040626': (np.float64(0.279), np.float64(0.3)), 'N1-040627': (np.float64(0.271), np.float64(0.3)), 'N1-040628': (np.float64(0.285), np.float64(0.3)), 'N1-040629': (np.float64(0.293), np.float64(0.3)), 'N1-040630b': (np.float64(0.212), np.float64(0.3)), 'N1-040701c': (np.float64(0.318), np.float64(0.3)), 'N1-040702': (np.float64(0.298), np.float64(0.3)), 'N1-040704': (np.float64(0.275), np.float64(0.3)), 'N1-040705': (np.float64(0.294), np.float64(0.3)), 'N1-040706': (np.float64(0.302), np.float64(0.3)), 'N1-040707': (np.float64(0.301), np.float64(0.3)), 'N1-040708': (np.float64(0.178), np.float64(0.3)), 'N1-040709': (np.float64(0.3), np.float64(0.3)), 'N1-040710': (np.float64(0.292), np.float64(0.3)), 'N1-040711': (np.float64(0.235), np.float64(0.3)), 'N1-040712': (np.float64(0.302), np.float64(0.3)), 'N1-040713': (np.float64(0.293), np.float64(0.3)), 'N1-040714': (np.float64(0.292), np.float64(0.3)), 'N1-040715': (np.float64(0.272), np.float64(0.3)), 'N1-040716': (np.float64(0.293), np.float64(0.3)), 'N48-050319': (np.float64(0.687), np.float64(0.7)), 'N48-050320': (np.float64(1.003), np.float64(1.0)), 'N48-050321': (np.float64(0.98), np.float64(1.0)), 'N48-050322': (np.float64(0.998), np.float64(1.0)), 'N48-050323': (np.float64(0.994), np.float64(1.0)), 'N48-050324': (np.float64(0.985), np.float64(1.0)), 'N48-050325': (np.float64(0.408), np.float64(1.0)), 'N48-050326': (np.float64(0.991), np.float64(1.0)), 'N48-050327': (np.float64(0.992), np.float64(1.0)), 'N48-050328': (np.float64(0.992), np.float64(1.0)), 'N48-050329': (np.float64(1.013), np.f
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > base.py <<'E'
import sys,time,os,pickle; sys.path.insert(0,'entries/kepecs-2008')
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
import ofc2,numpy as np,pandas as pd
from scipy import stats
pd.set_option('display.width',220,'display.max_columns',40,'display.max_rows',100)
if os.path.exists('S.pkl'): S=pickle.load(open('S.pkl','rb'))
else: S=ofc2.load()[0]; pickle.dump(S,open('S.pkl','wb'))
ofc2.name_units(S); A=list(ofc2.MIXTURES)
E
cat > a.py <<'E'
exec(open('base.py').read())
# examples + fig2 search
for u in ('N1-040709-6.2','N49-050719-2.3'):
    s=u.rsplit('-',1)[0]
    for o in ({},dict(window='censored'),dict(window=first) if (first:=ofc2.first_reward(S[s]['trials'])) else {},dict(leave='full'),dict(leave='drop')):
        T={s:ofc2.rates(S[s],**o)}; t,r,n=ofc2.one_unit(T,u); op=ofc2.preference(T,A,np.random.default_rng(1)).loc[u]
        g=pd.DataFrame({'m':t.mix,'c':t.correct,'r':r}).groupby(['c','m']).r.agg(['mean','size'])
        ok=t.correct.to_numpy(); f=lambda M,c: round(r[t.mix.isin(M).to_numpy()&(ok==c)].mean(),2)
        print(u,o,'OP',round(op.op,3),op.p,'56 e/c',f([44,56],False),f([44,56],True),'68',f([32,68],False),f([32,68],True),'spearman',np.round(stats.spearmanr(r,ok),4)); print(g.unstack(0).round(2).to_string())
s='N1-040709';T={s:ofc2.rates(S[s])}
t,r,n=ofc2.one_unit(T,'N1-040709-6.2')
for med in('all','within'):
    for ti in('drop','low','high'): print(med,ti,ofc2.split_accuracy(t,n,med,ti).round(1).T.to_string())
b=np.arange(0.6,31,6)[:6]; k=np.digitize(r,b)-1
for i in range(-1,6):
    m=k==i; print(i,m.sum(),t.correct.to_numpy()[m].mean() if m.any() else '')
print(np.unique(n,return_counts=True), r.max())
# accuracy definitions
for s in S:
    if not s.startswith('N1'): continue
    t=S[s]['trials']; R=t.OdorRatio
    if not (R==44).any(): continue
    v=lambda c,d,M: round(100*c[R.isin(M)].sum()/d[R.isin(M)].sum(),1)
    ce=(t.Correct==1)|(t.Error==1); w=t.WaterValveOn.notna()
    out=[]
    for c,d in (((t.Correct==1),ce),((t.ChoiceRewarded==1),ce),((t.Correct==1),t.ChoiceDir.notna()),((t.Correct==1)&(t.OdorPokeValid==1),ce&(t.OdorPokeValid==1))):
        out.append(tuple(v(c,d,M) for M in ([0,100],[32,68],[44,56])))
    print(s,out)
s='N1-040708';T={s:ofc2.rates(S[s],window=.3)}; t,r,n=T[s]
for i,u in enumerate(ofc2.UNITS[s]):
    m=[r[i][(t.mix==x).to_numpy()].mean() for x in A]
    if min(m[2:4])>max(m[0],m[1],m[4],m[5]) or 8<np.mean(m)<22: print(u,np.round(m,1))
for s in S:
    if s[:2]!='N1' or not (S[s]['trials'].OdorRatio==44).any(): continue
    t,r,n=ofc2.rates(S[s],window=.3)
    for i,u in enumerate(ofc2.UNITS[s]):
        m=np.array([r[i][(t.mix==x).to_numpy()].mean() for x in A])
        if min(m[2:4])>max(m[0],m[1],m[4],m[5]) and abs(m-[13,14,17,17,14,12]).max()<2.5: print('match',u,m.round(1))
E
cat > b.py <<'E'
exec(open('base.py').read())
name,o,tail=[('primary',{},'two'),('one',{},'one'),('full',dict(leave='full'),'two'),('drop',dict(leave='drop'),'two'),('allpairs',dict(pairs='all'),'two'),('censored',dict(window='censored'),'two'),('cens-one',dict(window='censored'),'one')][int(sys.argv[1])]
T=ofc2.rate_tables(S,**o); rg=lambda c,k=0: np.random.default_rng(ofc2.seed(c,k))
out=[name]
for k in (0,1000,2000,3000,4000): 
    neg,_=ofc2.signs(ofc2.preference(T,A,rg('fig4g-negative-count',k),tail)); _,pos=ofc2.signs(ofc2.preference(T,A,rg('positive-count',k),tail))
    P=lambda c:{a:round(float(b),3) for a,b in zip('123',ofc2.pattern(c,1).values())}
    c=ofc2.curves(T,neg);cp=ofc2.curves(T,pos)
    out.append((k,len(neg),len(pos),'neg',P(c),'pos',{a:round(float(b),3) for a,b in zip('123',ofc2.pattern(cp,-1).values())}))
    if k: continue
    out.append(c.mean().round(3).to_dict()); out.append(cp.mean().round(3).to_dict())
    out.append(('mean norm',P(ofc2.curves(T,neg,'mean')),ofc2.pattern(ofc2.curves(T,pos,'mean'),-1)))
    for nm,G in (('neg',neg),('pos',pos)):
        for b in (14,10):
            a=ofc2.accuracy_by_rate(T,G,b); mm=np.nanmean(a,0); out.append((nm,b,mm.round(1).tolist(),'sem last',round(np.nanstd(a[:,-1],ddof=1)/np.sqrt((~np.isnan(a[:,-1])).sum()),2),np.round(stats.spearmanr(range(b),mm),4)))
    for med in('all','within'):
        for ti in('drop','low','high'):
            L=[ofc2.split_accuracy(*[ofc2.one_unit(T,u)[i] for i in (0,2)],med,ti) for u in neg]
            lo=pd.DataFrame([l.low for l in L]);hi=pd.DataFrame([l.high for l in L])
            out.append((med,ti,(lo.mean()-hi.mean()).round(1).tolist(),'sem',np.maximum(lo.sem(),hi.sem()).round(1).tolist()))
    # top5
    from scipy.stats import binom
    res=[]
    for u in neg:
        t,r,n=ofc2.one_unit(T,u); ok=t.correct.to_numpy(); cut=int(np.ceil(.05*len(r))); th=np.sort(r)[-cut]; m=r>=th
        k1,n1=ok[m].sum(),m.sum(); ci=stats.binomtest(int(k1),int(n1)).proportion_ci()
        lo,hi=binom.interval(.95,n1,.5); res.append((ci.low<=.5<=ci.high, lo<=k1<=hi, binom.cdf(k1,n1,.5)>.025,n1,k1/n1))
    r=np.array(res,float); out.append(('top5',r[:,:3].mean(0).round(3),'n',np.percentile(r[:,3],[0,50,100]),'acc',r[:,4].mean().round(3)))
print('\n'.join(map(str,out)),'\n')
E
cat > c.py <<'E'
exec(open('base.py').read())
part,np_=int(sys.argv[1]),3
T=ofc2.rate_tables(S); neg,_=ofc2.signs(ofc2.preference(T,A,np.random.default_rng(ofc2.seed('fig4g-negative-count'))))
t0=time.time(); rows=[]
var={'prim':{},'signed':dict(outcome='signed'),'acc':dict(stimulus='accuracy'),'pastall':dict(past='all'),'water':dict(received='water')}
rng=np.random.default_rng(5)
U=(['N1-040709-6.2'] if part==0 else [])+list(neg)[part::np_]
for i,u in enumerate(U):
    s=u.rsplit('-',1)[0]; t,r,n=ofc2.one_unit(T,u)
    for v,o in var.items():
        x,ok=ofc2.design(S[s],t,**o); b,p=ofc2.coefficients(x[ok],r[ok],rng); 
        g=ofc2.history_gain(x[ok],r[ok],rng); g2=ofc2.history_gain(x[ok],r[ok],rng,how='swap'); g3=ofc2.history_gain(x[ok],r[ok],rng,error='abs')
        rows.append((u,i==0 and part==0,v,b,p,g,g2,g3))
        if i==0 and part==0: print(v,ok.sum(),dict(zip(ofc2.TERMS,zip(b.round(2),p.round(3)))),g,g2,g3)
pickle.dump(rows,open(f'c{part}.pkl','wb')); print(time.time()-t0,len(U))
E
P="$TMPDIR/v/bin/python -I"; $P a.py > a.txt 2>&1; (for i in 0 1 2 3; do $P b.py $i > b$i.txt 2>&1 & done; wait; $P b.py 4 > b4.txt 2>&1 & $P b.py 5 > b5.txt 2>&1 & $P b.py 6 > b6.txt 2>&1 & wait); cat a.txt; cat b?.txt; date -u
```

```
N1-040709-6.2 {} OP -0.491 0.0 56 e/c 14.91 12.19 68 26.19 8.64 spearman [-0.277  0.   ]
      mean         size      
c    False  True  False True 
m                            
0      NaN   7.08   NaN  32.0
32   29.34   8.70   5.0  69.0
44   15.10  11.16  17.0  69.0
56   14.76  13.26  21.0  66.0
68   18.34   8.59   2.0  73.0
100    NaN   7.50   NaN  32.0
N1-040709-6.2 {'window': 'censored'} OP -0.559 0.0 56 e/c 15.0 10.97 68 24.68 7.91 spearman [-0.312  0.   ]
      mean         size      
c    False  True  False True 
m                            
0      NaN   6.05   NaN  32.0
32   25.06   8.10   5.0  69.0
44   14.85  10.73  17.0  69.0
56   15.12  11.23  21.0  66.0
68   23.75   7.72   2.0  73.0
100    NaN   6.32   NaN  32.0
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && P="$TMPDIR/v/bin/python -I"; sed -i 's/part,np_=int(sys.argv\[1\]),3/part,np_=int(sys.argv[1]),int(sys.argv[2])/' c.py
cat > d.py <<'E'
exec(open('base.py').read())
t0=time.time()
x,a,c,d=ofc2.confidence_model([20,32,44,50,56,68,80],.5,.5,np.random.default_rng(1))
df=pd.DataFrame(dict(x=x,a=a,c=c,u=1-np.tanh(d),d=d)); print(df.groupby('x').a.mean().round(3).to_dict()); print(df.groupby(['x','c']).u.mean().unstack().round(3)); 
b=pd.cut(df.u,10); print(df.groupby(b,observed=True).c.mean().round(3).tolist())
hi=df.u>df.u.median(); print(df.groupby(['x',hi]).c.mean().unstack().round(3))
print(time.time()-t0)
for lim_reset in (1,):
    m,pl,dist=ofc2.race_model(np.random.default_rng(2),n=20000); ok=pl==(m>0); q=pd.DataFrame(dict(b=np.floor(abs(m)/.02).astype(int),ok=ok,dist=dist)); g=q.groupby(['b','ok']).dist.agg(['mean','size']).unstack(); print(g.round(3)); print(q.groupby(np.floor(q.dist*10)).ok.mean().round(3).to_dict())
print(time.time()-t0)
# fig2ef
for nm,o in {'prim':{},'full':dict(leave='full'),'drop':dict(leave='drop'),'all':dict(pairs='all'),'cens':dict(window='censored')}.items():
    T=ofc2.rate_tables(S,**o)
    for rd in ('a','b-all','b-correct'):
        hi=lo=0; 
        for s,(t,r,n) in T.items():
            ok=t.correct.to_numpy(); mixd=t.mix.isin(ofc2.MIXED).to_numpy()
            if rd=='a': A_,B_=~ok,ok
            elif rd=='b-all': A_,B_=mixd,~mixd
            else: A_,B_=mixd&ok,~mixd&ok
            z,p=stats.ranksums(r[:,A_],r[:,B_],axis=1); dm=r[:,A_].mean(1)-r[:,B_].mean(1)
            p2=stats.mannwhitneyu(r[:,A_],r[:,B_],axis=1).pvalue
            hi+=((p2<.05)&(dm>0)).sum(); lo+=((p2<.05)&(dm<0)).sum()
        print(nm,rd,hi,lo,round(hi/561,3),round(lo/561,3))
E
$P d.py & time $P c.py 0 30; wait
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/c.py", line 11, in <module>
    x,ok=ofc2.design(S[s],t,**o); b,p=ofc2.coefficients(x[ok],r[ok],rng);
         ~~~~~~~~~~~^^^^^^^^^^^^
  File "entries/kepecs-2008/ofc2.py", line 316, in design
    i = position[trial]
        ~~~~~~~~^^^^^^^
KeyError: 93

real	0m2.076s
user	0m1.930s
sys	0m0.146s
{20.0: 0.024, 32.0: 0.142, 44.0: 0.366, 50.0: 0.5, 56.0: 0.634, 68.0: 0.857, 80.0: 0.975}
c     False  True 
x                 
20.0  0.755  0.190
32.0  0.681  0.357
44.0  0.599  0.494
50.0  0.549  0.550
56.0  0.600  0.495
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && P="$TMPDIR/v/bin/python -I"; cat > e.py <<'E'
exec(open('base.py').read())
for s,v in S.items():
    t=v['trials']; ce=(t.Correct==1)|(t.Error==1); m=ce&t.ChoiceDir.isna(); 
    mm=ce&t.OdorRatio.isin(A)&(t.ChoiceDir.notna())&(((t.ChoiceDir==t.OdorCategory))!=(t.Correct==1))
    if m.sum() or mm.sum() or ((t.Correct==1)&(t.Error==1)).sum(): print(s,int(m.sum()),t[m].WaterPokeIn.notna().sum(),int(mm.sum()),t.loc[m,['Correct','Error','WaterPokeIn','WaterPokeOut','ChoiceLeft','ChoiceRight','OdorCategory','OdorPokeValid']].head(3).values.tolist())
E
$P e.py
```

```
N1-040624 6 6 0 [[0.0, 1.0, 4.367931000183432, 7.671291000186159, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 4.0628600003318525, 5.927820000333384, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 3.4055670007713843, 4.784447000772502, 0.0, 0.0, 2.0, 1.0]]
N1-040625 16 16 0 [[0.0, 1.0, 46.11572400008582, 48.32788400008765, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 8.058574001140641, 9.318414001141718, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 15.342427001229908, 15.44, 0.0, 0.0, 2.0, 1.0]]
N1-040626 4 4 0 [[0.0, 1.0, 20.075444999921217, 22.93240499991947, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 5.537808999554159, 7.422608999553063, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 11.534665998790842, 14.232905998789192, 0.0, 0.0, 1.0, 1.0]]
N1-040627 6 6 0 [[0.0, 1.0, 3.6125850000663604, 5.9537050000682825, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 4.664849000100986, 6.817489000102768, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 6.799664001154952, 8.406704001156413, 0.0, 0.0, 2.0, 1.0]]
N1-040629 2 2 0 [[0.0, 1.0, 25.6343340000127, 27.112414000012876, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 5.384762000028218, 7.507642000028454, 0.0, 0.0, 1.0, 1.0]]
N1-040630b 32 32 0 [[0.0, 1.0, 7.822850000031849, 9.390210000032027, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 7.848673000060444, 9.098593000060646, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 7.973107000068012, 10.423347000068361, 0.0, 0.0, 1.0, 1.0]]
N1-040701c 6 6 0 [[0.0, 1.0, 18.836684999943373, 20.354444999942416, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 3.9454939998609575, 5.532693999859987, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 11.691618999846469, 13.10025899984555, 0.0, 0.0, 2.0, 1.0]]
N1-040702 10 10 0 [[0.0, 1.0, 27.17571600138399, 28.69347600138508, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 27.88989400214996, 29.943334002151914, 0.0, 0.0, 1.0, 1.0], [0.0, 1.0, 3.646592002154648, 5.531392002156281, 0.0, 0.0, 2.0, 1.0]]
N1-040704 1 1 0 [[0.0, 1.0, 18.214484000262928, 19.45448400026271, 0.0, 0.0, 1.0, 1.0]]
N1-040705 7 7 0 [[0.0, 1.0, 23.041897000054746, 25.085417000056424, 0.0, 0.0, 2.0, 1.0], [0.0, 1.0, 4.107903000708234, 6.518463000710199, 0.0, 0.0, 1.0, 1.0
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && P="$TMPDIR/v/bin/python -I"; cat > f.py <<'E'
exec(open('base.py').read())
R=[]
for s,v in S.items():
    t=v['trials'].copy(); e=v['events']; t['pid']=e.WaterPokeID; t['pv']=e.WaterPokeValid;t['s']=s
    R.append(t)
t=pd.concat(R); ce=(t.Correct==1)|(t.Error==1); m=(t.Error==1)&t.ChoiceDir.isna()&(t.OdorRatio!=50)
print('n',m.sum(),'errors total',(t.Error==1).sum())
q=t[m]
print('pid==category',(q.pid==q.OdorCategory).mean(),'pid nan',q.pid.isna().sum(),'valve',q.WaterValveOn.notna().sum(),'valve id==cat',(q.WaterValveID==q.OdorCategory).sum(), 'valve id==pid',(q.WaterValveID==q.pid).sum())
print(q[['OdorLeft','OdorRight','ChoiceLeft','ChoiceRight','LeftError','RightError','OdorLeftError','OdorRightError','ChoiceMissed','RewardMissed','ChoiceRewarded','OdorPokeValid','WaterPokeValid','BaseValid']].mean().round(2).to_dict())
print('mix',q.OdorRatio.value_counts().to_dict())
d=q.WaterValveOn-q.WaterPokeIn; print('valve delay',d.describe().round(2).to_dict()); print('MovementDur',q.MovementDur.describe().round(2).to_dict(), t[(t.Error==1)&t.ChoiceDir.notna()].MovementDur.describe().round(2).to_dict())
o=t[(t.Error==1)&t.ChoiceDir.notna()]; print('ordinary errors: pid==cat',(o.pid==o.OdorCategory).mean(),'valve',o.WaterValveOn.notna().sum(),'pid==choice',(o.pid==o.ChoiceDir).mean())
c=t[(t.Correct==1)]; print('correct: pid==cat',(c.pid==c.OdorCategory).mean(),'valve',c.WaterValveOn.notna().mean())
print(q[['s','OdorRatio','pid','OdorCategory','WaterPokeIn','WaterValveOn','WaterPokeOut','MovementDur','WaterValveID']].head(12))
n=t[~ce&t.ChoiceDir.notna()&(t.OdorRatio!=50)]; print('choice neither',len(n),n[['OdorPokeValid','WaterPokeValid','ChoiceMissed','RewardMissed','OdorValveOn']].notna().mean().to_dict(),n.OdorPokeValid.mean())
for r in ('N1','N48','N49'): print(r,m[t.s.str.startswith(r+'-')].sum(),(t.Error[t.s.str.startswith(r+'-')]==1).sum())
n=t[t.ChoiceMissed==1]; print('ChoiceMissed',len(n),((n.Error==1).mean()))
# sessions by odor sampling
E
$P f.py
```

```
n 244 errors total 3451
pid==category 0.0 pid nan 244 valve 153 valve id==cat 150 valve id==pid 0
{'OdorLeft': 0.62, 'OdorRight': 0.38, 'ChoiceLeft': 0.0, 'ChoiceRight': 0.0, 'LeftError': 0.0, 'RightError': 0.0, 'OdorLeftError': 0.62, 'OdorRightError': 0.38, 'ChoiceMissed': 0.0, 'RewardMissed': 0.0, 'ChoiceRewarded': 0.62, 'OdorPokeValid': 1.0, 'WaterPokeValid': 1.0, 'BaseValid': 0.93}
mix {68.0: 60, 56.0: 51, 100.0: 41, 0.0: 37, 32.0: 36, 44.0: 19}
valve delay {'count': 153.0, 'mean': 0.16, 'std': 3.05, 'min': -22.96, '25%': 0.39, '50%': 0.47, '75%': 0.57, 'max': 8.6}
MovementDur {'count': 244.0, 'mean': 0.48, 'std': 0.45, 'min': 0.18, '25%': 0.33, '50%': 0.39, '75%': 0.49, 'max': 4.78} {'count': 3206.0, 'mean': 0.45, 'std': 0.22, 'min': 0.2, '25%': 0.32, '50%': 0.39, '75%': 0.51, 'max': 3.84}
ordinary errors: pid==cat 0.0 valve 37 pid==choice 1.0
correct: pid==cat 1.0 valve 0.9246027143022851
             s  OdorRatio  pid  OdorCategory  WaterPokeIn  WaterValveOn  WaterPokeOut  MovementDur  WaterValveID
7    N1-040624      100.0  NaN           1.0     4.367931      4.933774      7.671291      0.57536           1.0
25   N1-040624        0.0  NaN           2.0     4.062860      4.366257      5.927820      0.33728           2.0
83   N1-040624        0.0  NaN           2.0     3.405567      3.738972      4.784447      0.36704           2.0
271  N1-040624       32.0  NaN           2.0    17.265295     17.700938     20.112335      0.30752           2.0
322  N1-040624       32.0  NaN           2.0     3.711165      4.113824      5.338045      0.29760           2.0
329  N1-040624        0.0  NaN           2.0     3.074208      3.522096      4.631648      0.46624           2.0
7    N1-040625      100.0  NaN           1.0    46.115724     54.711807     48.327884      0.43648           1.0
147  N1-040625       68.0  NaN           1.0     8.058574      8.621596      9.318414      0.31744           1.0
157  N1-040625       32.0  NaN           2.0    15.342427           NaN    
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && P="$TMPDIR/v/bin/python -I"; cat > g.py <<'E'
exec(open('base.py').read())
import copy
def variant(how):
    Q={}
    for s,v in S.items():
        t=v['trials'].copy(); m=(t.Error==1)&t.ChoiceDir.isna(); w=m&(t.WaterValveID==t.OdorCategory)
        if how!='labels': t.loc[m,'Error']=0
        if how=='fix': t.loc[w,'Correct']=1; t.loc[w,'ChoiceDir']=t.OdorCategory[w]
        Q[s]={**v,'trials':t}
    return Q
how=sys.argv[1]; Q=variant(how)
for pr in('one','all'):
    n5=0
    for s,v in Q.items():
        t=v['trials']; b=(t.OdorPairID==1)|(pr=='all'); n5+=len(v['units'])*all(((t.Error==1)&b&(t.OdorRatio==x)).sum()>5 for x in(32,68))
    print(how,pr,'>5 errors (before RATE)',n5)
for s,v in Q.items():
    if s in('N1-040706','N1-040708','N1-040702','N1-040705','N1-040707','N1-040710'):
        t=v['trials']; print(s,[round(100*(t.Correct[t.OdorRatio.isin(M)]==1).sum()/((t.Correct==1)|(t.Error==1))[t.OdorRatio.isin(M)].sum(),2) for M in([0,100],[32,68],[44,56])])
for nm,o in {'prim':{},'cens':dict(window='censored'),'allpairs':dict(pairs='all'),'cens-full':dict(window='censored',leave='full')}.items():
    T=ofc2.rate_tables(Q,**o); hi=lo=0
    for s,(t,r,n) in T.items():
        ok=t.correct.to_numpy(); dm=r[:,~ok].mean(1)-r[:,ok].mean(1); p2=stats.mannwhitneyu(r[:,~ok],r[:,ok],axis=1).pvalue
        hi+=((p2<.05)&(dm>0)).sum(); lo+=((p2<.05)&(dm<0)).sum()
    print(how,nm,'wilcoxon',hi,lo)
    for tail in('two','one'):
        rng=np.random.default_rng(1); o_={k:ofc2.preference(T,M,rng,tail) for k,M in dict(all=A,d=[44,56],e=[32,68],mix=[32,44,56,68],a=[32],b=[68]).items()}
        di=ofc2.difficulty(T,rng,tail); sg={k:v.p<.05 for k,v in o_.items()}; sd=di.p<.05; so=sg['mix']
        both=pd.concat([o_['mix'].op,di.di],axis=1).dropna(); e5=(o_['a'].errors>5)&(o_['b'].errors>5); has=o_['d'].trials>0
        g3=e5&sg['all']&sg['a']&sg['b']; g4=has&sg['all']&sg['d']&sg['e']; x,y=o_['a'].op[g3],o_['b'].op[g3]
        print(' ',tail,{k:tuple(map(len,ofc2.signs(v))) for k,v in o_.items()},'S8',[int(q.sum()) for q in(so&sd,so&~sd,~so&sd,~so&~sd)],both.corr().iloc[0,1].round(2),both[so&sd].corr().iloc[0,1].round(2),'3c',int(e5.sum()),int((e5&sg['all']).sum()),int(g3.sum()),int((x*y>0).sum()),round(np.corrcoef(x,y)[0,1]**2,2),'3d',int((has&sg['all']).sum()),int(g4.sum()),int((o_['e'].op.abs()>o_['d'].op.abs())[g4].sum()))
E
for h in labels drop fix; do $P g.py $h > g_$h.txt 2>&1 & done; time wait; cat g_*.txt
```

```
real	0m34.061s
user	1m34.728s
sys	0m0.590s
/tmp/claude-1001/w/g.py:23: RuntimeWarning: Mean of empty slice
  ok=t.correct.to_numpy(); dm=r[:,~ok].mean(1)-r[:,ok].mean(1); p2=stats.mannwhitneyu(r[:,~ok],r[:,ok],axis=1).pvalue
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:134: RuntimeWarning: invalid value encountered in divide
  ret = um.true_divide(
/tmp/claude-1001/w/g.py:23: SmallSampleWarning: All axis-slices of one or more sample arguments are too small; all elements of returned arrays will be NaN. See documentation for sample size requirements.
  ok=t.correct.to_numpy(); dm=r[:,~ok].mean(1)-r[:,ok].mean(1); p2=stats.mannwhitneyu(r[:,~ok],r[:,ok],axis=1).pvalue
/tmp/claude-1001/w/g.py:31: UserWarning: Boolean Series key will be reindexed to match DataFrame index.
  print(' ',tail,{k:tuple(map(len,ofc2.signs(v))) for k,v in o_.items()},'S8',[int(q.sum()) for q in(so&sd,so&~sd,~so&sd,~so&~sd)],both.corr().iloc[0,1].round(2),both[so&sd].corr().iloc[0,1].round(2),'3c',int(e5.sum()),int((e5&sg['all']).sum()),int(g3.sum()),int((x*y>0).sum()),round(np.corrcoef(x,y)[0,1]**2,2),'3d',int((has&sg['all']).sum()),int(g4.sum()),int((o_['e'].op.abs()>o_['d'].op.abs())[g4].sum()))
/tmp/claude-1001/w/g.py:31: UserWarning: Boolean Series key will be reindexed to match DataFrame index.
  print(' ',tail,{k:tuple(map(len,ofc2.signs(v))) for k,v in o_.items()},'S8',[int(q.sum()) for q in(so&sd,so&~sd,~so&sd,~so&~sd)],both.corr().iloc[0,1].round(2),both[so&sd].corr().iloc[0,1].round(2),'3c',int(e5.sum()),int((e5&sg['all']).sum()),int(g3.sum()),int((x*y>0).sum()),round(np.corrcoef(x,y)[0,1]**2,2),'3d',int((has&sg['all']).sum()),int(g4.sum()),int((o_['e'].op.abs()>o_['d'].op.abs())[g4].sum()))
/tmp/claude-1001/w/g.py:23: RuntimeWarning: Mean of empty slice
  ok=t.correct.to_numpy(); dm=r[:,~ok].mean(1)-r[:,ok].mean(1); p2=stats.mannwhitneyu(r[:,~ok],r[:,ok],axis=1).pvalue
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/_core/_methods.py:134: RuntimeWarnin
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/kepecs-2008 && python3 - <<'E'
p='ofc2.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''def rates(session, pairs="one", leave="stay", window="shortest", length=WINDOW):''','''def unsided(trials):
    """Trials marked Error for which the files give no choice side (ChoiceDir). In most of them the water valve
    of the rewarded side opened, so the label looks wrong (the notebook's finding on error labels)."""
    return (trials.Error == 1) & trials.ChoiceDir.isna()


def rates(session, pairs="one", leave="stay", window="shortest", length=WINDOW, errors="filed"):''')
r('''    pairs: "one" keeps the first odour pair (OdorPairID 1), "all" both.
''','''    pairs: "one" keeps the first odour pair (OdorPairID 1), "all" both. Paper: one pair is described
        ("a binary mixture of two pure odorants", Methods, Behavioural task), and only with "one" does the number
        of units with more than 5 error trials for each of 32/68 and 68/32 come near the paper's 310.
    errors: "filed" takes the Error label as it is in the files (the same count of 310 needs it); "sided"
        leaves out the error trials without a choice side (`unsided`), a variant run for every claim.
''')
r('''    if leave == "drop":
''','''    if errors == "sided":
        ok &= ~unsided(t)
    if leave == "drop":
''')
r('''"side": t.ChoiceDir.to_numpy()[index],''','''"side": sides(t)[index],''')
r('''def unsided(trials):''','''def sides(trials):
    """The port chosen, 1 or 2 (ChoiceDir). For an error trial without one, the side its Error label implies."""
    implied = (3 - trials.OdorCategory).where(trials.Error == 1)
    return trials.ChoiceDir.fillna(implied).to_numpy()


def unsided(trials):''')
r('''    chosen = t.ChoiceDir.notna().to_numpy() & ((t.Correct == 1) | (t.Error == 1)).to_numpy()
    good = (t.Correct == 1).to_numpy()
    water = good''','''    side = sides(t)
    chosen = np.isfinite(side) & ((t.Correct == 1) | (t.Error == 1)).to_numpy()
    good = ((t.Correct == 1) | ((t.OdorRatio == 50) & (t.ChoiceRewarded == 1))).to_numpy()  # 50/50: rewarded or not
    water = good''')
r('''    side = t.ChoiceDir.to_numpy()

    def terms''','''
    def terms''')
open(p,'w').write(s)
E
cd $TMPDIR/w; P="$TMPDIR/v/bin/python -I"
cat > h.py <<'E'
exec(open('base.py').read())
R=[]
for s,v in S.items():
    t=v['trials'].copy(); t['s']=s; d=ofc2.delays(t); d=d[d>0]; t['lo'],t['hi']=np.percentile(d,[.5,99.5]); R.append(t)
t=pd.concat(R); d=t.WaterValveOn-t.WaterPokeIn; inn=d.between(t.lo,t.hi); un=ofc2.unsided(t)&(t.OdorRatio!=50)
print('unsided valve',(un&d.notna()).sum(),'in range',(un&inn).sum()); o=(t.Error==1)&~un&(t.OdorRatio!=50)&d.notna(); print('ordinary err valve',o.sum(),'in range',(o&inn).sum(),'valve==cat',(t.WaterValveID==t.OdorCategory)[o].mean(),'delay',d[o].describe().round(2).to_dict())
# clock: |index| for correct vs error by offset
t0=time.time()
for s in S:
    v=S[s]; tr=v['trials']; ok=((tr.Correct==1)|(tr.Error==1)).to_numpy()&~ofc2.unsided(tr).to_numpy()
    st=(tr.TrialStart+tr.WaterPokeIn).to_numpy(); good=ok&np.isfinite(st); st=st[good]; lab=(tr.ChoiceDir[good]==1).to_numpy()
    res=[]
    for off in (-20,-10,-5,-2,-1,-.5,0,.5,1,2,5,10,20):
        c=np.array([np.searchsorted(x,st+off+.5)-np.searchsorted(x,st+off) for x in v['units'].values()],float)
        p=ofc2.index_and_p(c,lab)[0]; res.append(np.nanmean(abs(p)))
    # peri-event: rate modulation around valve
    print(s,np.round(res,3))
print(time.time()-t0)
E
sed -i 's/t0=time.time(); rows/t0=time.time(); print(len(neg)); rows/' c.py
$P h.py > h.txt 2>&1 & $P c.py 0 12 > c.txt 2>&1 & wait; cat h.txt c.txt
```

```
unsided valve 153 in range 144
ordinary err valve 18 in range 16 valve==cat 1.0 delay {'count': 18.0, 'mean': 0.91, 'std': 0.94, 'min': -1.97, '25%': 0.48, '50%': 1.12, '75%': 1.35, 'max': 2.9}
N1-040624 [0.049 0.037 0.074 0.043 0.063 0.214 0.193 0.166 0.135 0.083 0.075 0.034
 0.048]
N1-040625 [0.051 0.064 0.056 0.066 0.033 0.303 0.352 0.188 0.186 0.133 0.089 0.047
 0.05 ]
N1-040626 [0.033 0.033 0.039 0.016 0.057 0.278 0.205 0.124 0.086 0.188 0.071 0.048
 0.049]
N1-040627 [0.064 0.05  0.074 0.044 0.068 0.386 0.32  0.21  0.199 0.144 0.072 0.061
 0.028]
N1-040628 [0.036 0.04  0.038 0.031 0.042 0.307 0.198 0.091 0.068 0.092 0.062 0.066
 0.048]
N1-040629 [0.04  0.027 0.026 0.018 0.046 0.161 0.148 0.084 0.067 0.072 0.031 0.075
 0.02 ]
N1-040630b [0.072 0.102 0.077 0.039 0.092 0.268 0.15  0.138 0.092 0.177 0.091 0.059
 0.041]
N1-040701c [0.045 0.072 0.058 0.057 0.032 0.276 0.206 0.15  0.114 0.235 0.151 0.075
 0.069]
N1-040702 [0.053 0.04  0.06  0.091 0.129 0.2   0.211 0.219 0.116 0.065 0.08  0.06
 0.056]
[... 95 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz",
 "args": "static matplotlib figures in a scientific notebook: tuning curves, histograms, scatter"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/734da1d2f394e71606466c625ba9b0c0/dataviz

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


## User Request

static matplotlib figures in a scientific notebook: tuning curves, histograms, scatter

**Agent calls Bash**

```bash
cd $TMPDIR/w; P="$TMPDIR/v/bin/python -I"
cat > k.py <<'E'
exec(open('base.py').read())
C=ofc2.LAGS
labels=[(n,u,t) for n,s in S.items() for u,t in s['units'].items()]
pairs=[]
for n,s in S.items():
    us=list(s['units']);
    for i,a in enumerate(us):
        for b in us[i+1:]:
            x,y=s['units'][a],s['units'][b]; A1,B1=(a,b) if len(x)<=len(y) else (b,a); x,y=s['units'][A1],s['units'][B1]
            j=np.clip(np.searchsorted(y,x),1,len(y)-1); f=(np.minimum(abs(y[j]-x),abs(y[j-1]-x))<1.5e-4).mean(); r=len(y)/(y[-1]-y[0]); pairs.append((f,A1,B1,len(x),len(y),1-np.exp(-r*3e-4)))
pairs.sort(reverse=True)
for q in pairs[:10]: print(q)
# units spanning session, delays bad, trial start order
print([ (n,int((np.diff(s['trials'].TrialStart.dropna())<0).sum())) for n,s in S.items() if (np.diff(s['trials'].TrialStart.dropna())<0).any()])
v=S['N1-040625']['trials'];i=np.flatnonzero(np.diff(v.TrialStart.fillna(0))<0);print(i,v.loc[max(0,i[-1]-2):i[-1]+3,['TrialStart','OdorPokeIn','WaterPokeIn','Correct','Error']] if len(i) else '')
for n in('N1-040711','N1-040715','N48-050321','N49-050721','N49-050804','N48-050319','N1-040701c'):
    v=S[n]['trials'].TrialStart; w=v.dropna().to_numpy(); j=np.flatnonzero(np.diff(w)<0); print(n,[(int(k),w[k].round(1),w[k+1].round(1)) for k in j][:5],len(w))
for n,s in S.items():
    t=s['trials'].TrialStart.dropna(); lo=min(x[0] for x in s['units'].values()); hi=max(x[-1] for x in s['units'].values()); out=((t<lo-1)|(t>hi+1)).sum()
    if out: print('trials outside spikes',n,out,lo,hi,t.min(),t.max())
E
$P k.py
```

```
(np.float64(1.0), 'N48-050331-1.2', 'N48-050331-1.3', 8734, 16109, np.float64(0.0006779527789382289))
(np.float64(1.0), 'N48-050331-1.1', 'N48-050331-1.3', 7375, 16109, np.float64(0.0006779527789382289))
(np.float64(1.0), 'N1-040704-6.4', 'N1-040704-6.1', 53492, 66688, np.float64(0.004037747178227691))
(np.float64(1.0), 'N1-040704-6.3', 'N1-040704-6.1', 11397, 66688, np.float64(0.004037747178227691))
(np.float64(1.0), 'N1-040702-6.5', 'N1-040702-6.2', 9348, 48680, np.float64(0.0021323935971451213))
(np.float64(1.0), 'N1-040702-6.3', 'N1-040702-6.1', 105124, 199105, np.float64(0.008690678961209897))
(np.float64(0.7780556853475524), 'N1-040706-4.1', 'N1-040706-5.1', 36383, 37651, np.float64(0.0016577160319111162))
(np.float64(0.7018629908103592), 'N1-040702-6.4', 'N1-040702-6.1', 119700, 199105, np.float64(0.008690678961209897))
(np.float64(0.24960644627658155), 'N1-040627-2.2', 'N1-040627-2.1', 37479, 45834, np.float64(0.0019796956425273127))
(np.float64(0.1653892170791894), 'N1-040704-6.4', 'N1-040704-6.2', 53492, 211910, np.float64(0.012774021338308073))
[('N1-040625', 1), ('N1-040701c', 1), ('N1-040711', 1), ('N48-050319', 1), ('N49-050804', 1)]
[  6 286]       TrialStart  OdorPokeIn  WaterPokeIn  Correct  Error
284  3869.957774         NaN          NaN      0.0    0.0
285  3899.647001         NaN          NaN      0.0    0.0
286  3929.401793         NaN          NaN      0.0    0.0
287          NaN         NaN          NaN      0.0    0.0
288          NaN         NaN          NaN      0.0    0.0
289  4018.488198         NaN          NaN      0.0    0.0
N1-040711 [(424, np.float64(4807.2), np.float64(4748.6))] 498
N1-040715 [] 502
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/734da1d2f394e71606466c625ba9b0c0/dataviz; grep -n -i -E "slot|surface|ink|grid|gray|#" $B/references/palette.md | head -60; date -u
```

```
1:# Reference palette
8:## How to use these values
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
47:## Categorical palette
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/kepecs-2008 && cat >> ofc2.py <<'E'


# --- one unit's regressions, for a process pool ----------------------------------------------------

def fit_unit(job):
    """(session, table, rate, design options, generator, tests) -> dict with the results of the tests asked:
    "coef" (coefficients, P) and any of ("squared"|"absolute", "shuffle"|"swap") pairs (gain %, P)."""
    session, table, rate, options, rng, tests = job
    x, ok = design(session, table, **options)
    x, y = x[ok], rate[ok]
    out = {"n": len(y)}
    for test in tests:
        out[test] = coefficients(x, y, rng) if test == "coef" else history_gain(x, y, rng, *test)
    return out


# --- repeated units --------------------------------------------------------------------------------

def shared_spikes(session, within=1.5e-4):
    """For each pair of units of a session, the fraction of the smaller train's spikes that lie within 0.15 ms
    (one step of the files' 0.1 ms clock) of a spike of the larger: (smaller, larger, fraction, sizes)."""
    units, rows = session["units"], []
    names = list(units)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            small, large = sorted((a, b), key=lambda u: len(units[u]))
            x, y = units[small], units[large]
            j = np.clip(np.searchsorted(y, x), 1, len(y) - 1)
            near = np.minimum(np.abs(y[j] - x), np.abs(y[j - 1] - x)) < within
            rows.append((small, large, near.mean(), len(x), len(y)))
    return pd.DataFrame(rows, columns=["smaller", "larger", "shared", "spikes smaller", "spikes larger"])
E
cat > $TMPDIR/w/cells.py <<'PYEOF'
# (kind, tags, text)
CELLS=[]
def md(t): CELLS.append(('markdown',[],t.strip('\n')))
def code(t,*tags): CELLS.append(('code',list(tags),t.strip('\n')))
RES={}
def result(k): CELLS.append(('result',[],k))

CELLS.append(('result',[],'HEADER'))
code('''
import os
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")  # many small fits: one thread each
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import ofc2
from ofc2 import MIXED, MIXTURES, SEED_STEPS, seed

pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 120)
warnings.filterwarnings("ignore", category=RuntimeWarning)
warnings.filterwarnings("ignore", category=stats.SmallSampleWarning)
CORRECT, ERROR, THIRD, GREY = "#257de0", "#f47230", "#00b894", "#b8b8b8"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "lines.linewidth": 2,
                     "text.color": "#191919", "axes.labelcolor": "#191919", "axes.edgecolor": "#666666"})

started = time.time()
sessions, md5 = ofc2.load()
ofc2.name_units(sessions)
print(f"{ofc2.DATASET}: {len(sessions)} sessions, {sum(len(s['units']) for s in sessions.values())} units, "
      f"read in {time.time() - started:.0f} s")
published = ofc2.published_md5()["data.tar.gz"]
print("MD5 of data.tar.gz as read:", md5, "| in checksums.md5:", published, "| equal:", md5 == published)
''')
md('''
## Data check

Each check of the description against the values is stated under its output. Cells tagged `finding-...` each
show one problem and need only `sessions, _ = ofc2.load()`.
''')
code('''
rows = []
for name, s in sessions.items():
    t = s["trials"]
    judged = (t.Correct == 1) | (t.Error == 1)
    d = ofc2.delays(t)
    acc = {f"acc {label}": 100 * (t.Correct[judged & t.OdorRatio.isin(m)] == 1).mean()
           for label, m in (("pure", [0, 100]), ("68/32", [32, 68]), ("56/44", [44, 56]))}
    rows.append({"session": name, "units": len(s["units"]), "trials": len(t), "correct": int((t.Correct == 1).sum()),
                 "error": int((t.Error == 1).sum()), **acc, "odour pairs": int(t.OdorPairID.max()),
                 "first water": ofc2.first_reward(t), "programmed": ofc2.first_reward(t, "programmed"),
                 "95% of water by": np.percentile(d[d > 0], 95)})
overview = pd.DataFrame(rows).set_index("session")
print(overview.round(2).to_string())
rat = overview.index.str.split("-").str[0]
print("\\nBy rat:")
print(overview.groupby(rat).agg(sessions=("units", "size"), units=("units", "sum"), trials=("trials", "sum")).to_string())
has_56 = np.array([(s["trials"].OdorRatio.isin([44, 56])).any() for s in sessions.values()])
print(f"\\nUnits: {overview.units.sum()} (paper 563); in sessions with 56/44 and 44/56: {overview.units[has_56].sum()} (paper 317)")
for pairs in ("one", "all"):
    for errors in ("filed", "sided"):
        n = 0
        for s in sessions.values():
            t = s["trials"]
            e = (t.Error == 1) & ((t.OdorPairID == 1) | (pairs == "all"))
            e &= ~ofc2.unsided(t) | (errors == "filed")
            n += len(s["units"]) * all((e & (t.OdorRatio == m)).sum() > 5 for m in (32, 68))
        print(f"Units with more than 5 error trials for each of 32/68 and 68/32, odour pairs {pairs}, "
              f"error labels {errors}: {n} (paper 310)")
''', 'sanity')
md('''
The sessions per rat (22, 17, 13) are those of the description. There are 561 units, two fewer than the
paper's 563, and exactly the paper's 317 in sessions with 56/44 mixtures. Mixtures at 95/5, 80/20, 53/47 or
51/49 do not occur, and no session has the 2 to 8 s delays of the reinitiation task (the longest-delay
sessions have 95% of their water within 1.7 s), so Figure 5 cannot be tested.

The number of units with more than 5 error trials for each 68/32 mixture is a count the paper gives (310). It
is 308 with the first odour pair alone and the error labels as filed, and 346 or 278 otherwise. Two units are
missing from the dataset, so the paper's analysis very likely used these two choices. Both are the primary
ones here, and the alternatives are run for every claim they could change.
''')
code('''
print("Units and ranges over all sessions (event times in s from TrialStart, except TrialStart itself):")
every = pd.concat([s["trials"].assign(session=n) for n, s in sessions.items()], ignore_index=True)
derived = pd.DataFrame({"odour poke duration": every.OdorPokeOut - every.OdorPokeIn,
                        "odour onset after entry": every.OdorValveOn - every.OdorPokeIn,
                        "movement time": every.WaterPokeIn - every.OdorPokeOut,
                        "stay in choice port": every.WaterPokeOut - every.WaterPokeIn,
                        "water delay, correct": (every.WaterValveOn - every.WaterPokeIn).where(every.Correct == 1)})
print(derived.describe(percentiles=[.01, .5, .99]).T.round(3).to_string())
for col in ("OdorRatio", "OdorCategory", "ChoiceDir", "OdorPairID", "RewardProb"):
    print(col, every[col].value_counts(dropna=False).sort_index().round(2).to_dict())
judged = every[(every.Correct == 1) | (every.Error == 1)]
print("Correct = the side of OdorCategory chosen:", bool((judged.ChoiceDir == judged.OdorCategory)[judged.Correct == 1].all()))
print("Category 1 is rewarded at port 1 (ChoiceLeft) for OdorRatio above 50:",
      bool((every.OdorCategory[every.OdorRatio > 50] == 1).all() and (every.OdorCategory[every.OdorRatio < 50] == 2).all()))
rate = [len(ts) / (ts[-1] - ts[0]) for s in sessions.values() for ts in s["units"].values()]
span = [(min(ts[0] for ts in s["units"].values()), np.nanmin(s["trials"].TrialStart),
         np.nanmax(s["trials"].TrialStart), max(ts[-1] for ts in s["units"].values())) for s in sessions.values()]
print(f"Mean firing rates {min(rate):.3f} to {max(rate):.1f} spikes/s (TS taken as 0.1 ms); sessions whose spikes span "
      f"all trial starts: {sum(a <= b and c <= d for a, b, c, d in span)} of {len(span)}")
''', 'sanity')
code('''
# Clock: selectivity for the side chosen (mean |ROC index| over units) in 0.5 s windows around choice port entry,
# against the same windows moved by 10 and 20 s. An offset between spikes and events would flatten the first.
near, far, rows = (-0.5, 0, 0.5, 1, 2), (-20, -10, 10, 20), []
for name, s in sessions.items():
    t = s["trials"]
    use = (((t.Correct == 1) | (t.Error == 1)) & t.ChoiceDir.notna() & (t.TrialStart + t.WaterPokeIn).notna()).to_numpy()
    entry, left = (t.TrialStart + t.WaterPokeIn).to_numpy()[use], (t.ChoiceDir == 1).to_numpy()[use]
    value = {o: np.nanmean(np.abs(ofc2.index_and_p(np.array([np.searchsorted(ts, entry + o + .5) - np.searchsorted(ts, entry + o)
             for ts in s["units"].values()], float), left)[0])) for o in near + far}
    rows.append({"session": name, "best near": max(value[o] for o in near), "at": max(near, key=value.get),
                 "largest far": max(value[o] for o in far)})
clock = pd.DataFrame(rows).set_index("session")
clock["ratio"] = clock["best near"] / clock["largest far"]
print(clock.describe().loc[["min", "50%", "max"]].round(3).to_string())
print("Sessions where the largest value is not near the entry:", clock.index[clock.ratio <= 1].tolist())
print("Five weakest:"); print(clock.nsmallest(5, "ratio").round(3).to_string())
''', 'sanity')
md('''
`TrialStart` is in seconds and spike times are in 0.1 ms, neither of which is stated. In every session the units
tell the side chosen best near the entry to the choice port, so spikes and events share a clock to about half a
second or better. `OdorRatio` above 50 is rewarded at the left port, as the main text has it, so `OdorRatio` is
taken as % A; the files do not say which odour it counts.
''')
code('''
# Trials marked Error for which no choice side is recorded: in most, the rewarded side's valve opened, at the usual delay.
# sessions, _ = ofc2.load()
rows = []
for name, s in sessions.items():
    t = s["trials"]
    m = ofc2.unsided(t) & (t.OdorRatio != 50)
    d = t.WaterValveOn - t.WaterPokeIn
    low, high = np.percentile(ofc2.delays(t)[ofc2.delays(t) > 0], [0.5, 99.5])
    rows.append((name[:3].strip("-"), int((t.Error == 1).sum()), int(m.sum()), int((m & (t.WaterValveID == t.OdorCategory)).sum()),
                 int((m & (t.WaterValveID == t.OdorCategory) & d.between(low, high)).sum()), int((m & (t.ChoiceRewarded == 1)).sum())))
labels = pd.DataFrame(rows, columns=["rat", "Error = 1", "without ChoiceDir", "rewarded side's valve opened",
                                     "... at a delay usual for correct trials", "ChoiceRewarded = 1"]).groupby("rat").sum()
print(labels.to_string()); print("All:", labels.sum().to_dict())
t = sessions["N1-040630b"]["trials"]
print(t[ofc2.unsided(t)][["OdorRatio", "OdorCategory", "ChoiceDir", "Correct", "Error", "WaterPokeIn", "WaterValveOn",
                          "WaterValveID", "ChoiceRewarded"]].head(6).to_string())
''', 'finding-error-labels', 'sanity')
code('''
# Units whose spikes are contained in another unit of the same session.
# sessions, _ = ofc2.load()
shared = pd.concat([ofc2.shared_spikes(s) for s in sessions.values()], ignore_index=True).sort_values("shared", ascending=False)
print(shared.head(10).to_string(index=False))
merged = sorted(set(shared.larger[shared.shared > 0.5]))
print("Units that hold more than half of another unit's spikes, left out in the variant 'no merged units':", merged)
u = sessions["N48-050331"]["units"]
print("N48-050331: 1.1 and 1.2 together have", len(u["N48-050331-1.1"]) + len(u["N48-050331-1.2"]),
      "spikes, 1.3 has", len(u["N48-050331-1.3"]))
''', 'finding-merged-units', 'sanity')
code('''
# A second odour pair, which neither the description nor the paper mentions.
# sessions, _ = ofc2.load()
pair2 = pd.DataFrame({n: s["trials"][s["trials"].OdorPairID == 2].OdorRatio.value_counts() for n, s in sessions.items()}).T
print("Sessions with OdorPairID 2:", int((pair2.fillna(0).sum(axis=1) > 0).sum()), "of", len(sessions))
print("Their trials by OdorRatio:", pair2.sum().astype(int).to_dict())
t = sessions["N48-050331"]["trials"]
print("N48-050331, trials, % correct and olfactometer valves by pair and ratio:")
print(t[(t.Correct == 1) | (t.Error == 1)].groupby(["OdorPairID", "OdorRatio"]).agg(trials=("Correct", "size"),
      correct=("Correct", lambda x: round(100 * x.mean())), valves=("OdorValveID", lambda x: sorted(set(x.astype(int))))).to_string())
''', 'finding-odour-pairs', 'sanity')
code('''
# Correct choices that were programmed to go unrewarded, by RewardProb.
# sessions, _ = ofc2.load()
rows = [{"session": n, "p": p, "ratio": int(r), "correct": len(g), "water": g.WaterValveOn.notna().sum()}
        for n, s in sessions.items() for (p, r), g in s["trials"][s["trials"].Correct == 1].groupby(["RewardProb", "OdorRatio"])]
r = pd.DataFrame(rows)
r["p"] = r.p.round(2)
print(r.groupby("p").agg(sessions=("session", "nunique"), correct=("correct", "sum"), water=("water", "sum"),
                         ratios=("ratio", lambda x: sorted(set(x)))).assign(share=lambda x: (x.water / x.correct).round(2)).to_string())
print("Sessions with RewardProb below 1:", r.session[r.p < 1].nunique(), "of", len(sessions))
''', 'finding-reward-withheld', 'sanity')
code('''
# Valve openings before the choice port entry they should follow, and trial starts out of order.
# sessions, _ = ofc2.load()
for n, s in sessions.items():
    t = s["trials"]
    d = (t.WaterValveOn - t.WaterPokeIn)
    bad = d[d <= 0]
    start = t.TrialStart.dropna()
    back = np.flatnonzero(np.diff(start) < 0)
    if len(bad) or len(back):
        print(f"{n}: {len(bad)} valve times before entry (s: {bad.min():.1f} to {bad.max():.1f}); " if len(bad) else f"{n}: ",
              f"TrialStart falls by {start.iloc[back[0]] - start.iloc[back[0] + 1]:.0f} s at row {start.index[back[0] + 1]}, "
              f"next rows {start.iloc[back[0]:back[0] + 4].round(0).tolist()}" if len(back) else "")
t = sessions["N48-050325"]["trials"]
early = np.flatnonzero((t.WaterValveOn - t.WaterPokeIn) <= 0)
print(f"N48-050325: the early valve times are in rows {early.min()} to {early.max()} of {len(t)}")
''', 'finding-valve-times', 'sanity')
code('''
# A 50/50 stimulus in one session: every completed choice is marked Error, although about half were rewarded.
# sessions, _ = ofc2.load()
for n, s in sessions.items():
    t = s["trials"][s["trials"].OdorRatio == 50]
    if len(t):
        print(n, "trials", len(t), "| OdorCategory", t.OdorCategory.unique(), "| RewardProb", t.RewardProb.unique(),
              "| Correct", int((t.Correct == 1).sum()), "| Error", int((t.Error == 1).sum()),
              "| Error with water", int(((t.Error == 1) & t.WaterValveOn.notna()).sum()),
              "| all Error in session", int((s["trials"].Error == 1).sum()))
''', 'finding-fifty-fifty', 'sanity')
code('''
# The anticipation period the paper gives for two named sessions against the first water in the files.
# sessions, _ = ofc2.load()
for n, paper in (("N1-040709", 0.5), ("N49-050719", 1.3)):
    d = ofc2.delays(sessions[n]["trials"])
    d = d[d > 0]
    print(f"{n}: paper {paper} s; files: shortest delay {d.min():.3f} s, 5th percentile {np.percentile(d, 5):.2f}, "
          f"median {d.median():.2f}, 95th {np.percentile(d, 95):.2f}; share of rewards before the paper's time {(d < paper).mean():.2f}")
first = overview.programmed.value_counts().sort_index()
print("Start of the reward delays by session (s: sessions):", first.to_dict(), "; Methods: 0.3 s in 'a few sessions'")
''', 'finding-anticipation-period', 'sanity')
CELLS.append(('result',[],'DATACHECK'))
md('''
## Readings and shared measures

The criteria name readings for what they leave open, varied one at a time from a primary set. The rate (RATE)
is taken from choice port entry over the first 0.4 s, or up to the session's first possible reward when that is
earlier; the first reward is the shortest delay of a rewarded trial, over delays above zero. The columns below
are:

- **criterion** readings, any of which can make a claim reproduced: spikes up to the exit from the port
  (primary), the full window, or only trials on which the rat stayed; two-sided P (primary) or one-sided.
- **paper**: both odour pairs in place of the first. The claims file does not know of the second pair. The
  paper describes one binary mixture (Methods, Behavioural task) and its count of 310 is met only with one.
- **variants**, which never decide an outcome: the start of the programmed delays in place of the single
  shortest one; 0.4 s in every session, cut on each trial at its own water ("0.4 s, cut at water"), which is
  what the 0.5 s and 1.3 s periods of the legends of Figure 3 and Supplementary Figure 4 would give; the same
  with one-sided P; error trials without a recorded side left out; units that hold another unit's spikes left out.
''')
code('''
READINGS = {  # name: (kind, options of ofc2.rates, tail of the permutation test)
    "primary": ("criterion", {}, "two"),
    "one-sided P": ("criterion", {}, "one"),
    "full window": ("criterion", {"leave": "full"}, "two"),
    "stayed only": ("criterion", {"leave": "drop"}, "two"),
    "both odour pairs": ("paper", {"pairs": "all"}, "two"),
    "programmed start": ("variant", {"window": "programmed"}, "two"),
    "0.4 s, cut at water": ("variant", {"window": "censored"}, "two"),
    "0.4 s, cut, one-sided": ("variant", {"window": "censored"}, "one"),
    "errors with a side": ("variant", {"errors": "sided"}, "two"),
    "no merged units": ("variant", {}, "two"),
}
ALL, NEAR, EASY = tuple(MIXTURES), (44, 56), (32, 68)
_tables, _ops = {}, {}


def tables(reading="primary"):
    options = tuple(sorted(READINGS[reading][1].items()))
    if options not in _tables:
        _tables[options] = ofc2.rate_tables(sessions, **dict(options))
    return _tables[options]


def op_of(claim, mixtures, reading="primary", step=0, part=0):
    """OP and P of every unit under the claim's seed (+ step; + part for a claim's second, third... test)."""
    key = (claim, mixtures, reading, step, part)
    if key not in _ops:
        rng = np.random.default_rng(seed(claim, step + part))
        table = ofc2.preference(tables(reading), mixtures, rng, READINGS[reading][2])
        _ops[key] = table.drop(merged) if reading == "no merged units" else table
    return _ops[key]


def negative(reading="primary", step=0):
    return ofc2.signs(op_of("fig4g-negative-count", ALL, reading, step))[0]


def positive(reading="primary", step=0):
    return ofc2.signs(op_of("positive-count", ALL, reading, step))[1]


def within(value, expected, tolerance):
    return abs(value - expected) <= tolerance + 1e-9


def show(rows, digits=3):
    print(pd.DataFrame(rows).round(digits).to_string(index=False))


dropped = []
for name, (t, r, c) in tables().items():
    s = sessions[name]["trials"]
    judged = ((s.Correct == 1) | (s.Error == 1)) & s.OdorRatio.isin(MIXTURES) & (s.OdorPairID == 1)
    short = t.duration < min(ofc2.WINDOW, ofc2.first_reward(s)) - 1e-9
    dropped.append((judged.sum(), len(t), short.sum(), (short & ~t.correct).sum(), (~t.correct).sum(), (r.max(axis=1) == 0).sum()))
d = np.array(dropped).sum(0)
print(f"Primary: {d[0]} judged trials of the six mixtures and first odour pair, {d[1]} used ({d[0] - d[1]} have no valid window); "
      f"the rat left early on {d[2]} ({d[3]} of {d[4]} error trials); {d[5]} units never fire in the window")
op = op_of("fig4g-negative-count", ALL)
print("Units whose OP over all stimuli cannot be computed (no correct or no error trial):", int(op.op.isna().sum()))
print("Error trials per unit's session, all stimuli:", op.errors.describe()[["min", "50%", "max"]].to_dict())
''', 'sanity')
md('## Behaviour\n\n### `fig1c-psychometric`: choices follow the mixture ratio')
code('''
def left_choices(pairs="one", errors="filed"):
    """% of trials with a choice of the port rewarded above 50% A (port 1, left), sessions x mixtures."""
    out = {}
    for name, s in sessions.items():
        t = s["trials"].assign(side=ofc2.sides(s["trials"]))
        m = ((t.Correct == 1) | (t.Error == 1)) & t.OdorRatio.isin(MIXTURES)
        m &= (t.OdorPairID == 1) | (pairs == "all")
        m &= ~ofc2.unsided(t) | (errors == "filed")
        out[name] = 100 * (t.side[m] == 1).groupby(t.OdorRatio[m].astype(int)).mean()
    return pd.DataFrame(out).T.reindex(columns=MIXTURES)


for pairs, errors in (("one", "filed"), ("all", "filed"), ("one", "sided")):
    p = left_choices(pairs, errors).dropna()
    rises = (p.diff(axis=1).iloc[:, 1:] > 0).all(axis=1)
    print(f"Odour pairs {pairs}, error labels {errors}: {len(p)} sessions with six mixtures, {rises.sum()} rise at every step "
          f"({rises.groupby(p.index.str.split('-').str[0]).sum().to_dict()})")
    if (pairs, errors) == ("one", "filed"):
        shown = p
print("Panel, read by eye: 4, 13, 36, 61, 90, 95"); print(shown.round(1).to_string())
mean = shown.groupby(shown.index.str.split("-").str[0]).mean()
print("\\nMean of each rat's sessions:"); print(mean.round(1).to_string())
print("Smallest step of the means:", mean.diff(axis=1).iloc[:, 1:].min(axis=1).round(1).to_dict())
print("Port rewarded for more than 50% A: 1, the left (ChoiceLeft), in every session")
fig, ax = plt.subplots(figsize=(4.2, 3))
for r, colour in zip(mean.index, (CORRECT, ERROR, THIRD)):
    ax.plot(MIXTURES, mean.loc[r], "o-", color=colour, label=f"{r} (mean of sessions)")
ax.set(xlabel="Odour mixture (% A)", ylabel="Left choice (%)", ylim=(0, 100), xticks=MIXTURES); ax.legend(frameon=False); plt.show()
''', 'claim:fig1c-psychometric')
result('fig1c-psychometric')
md('### `fig1d-accuracy-by-difficulty`: accuracy falls toward the boundary')
code('''
def accuracy(pairs="one", errors="filed", how="pooled"):
    rows = []
    for name, s in sessions.items():
        t = s["trials"]
        m = ((t.Correct == 1) | (t.Error == 1)) & t.OdorRatio.isin(MIXTURES) & ((t.OdorPairID == 1) | (pairs == "all"))
        m &= ~ofc2.unsided(t) | (errors == "filed")
        rows.append(pd.DataFrame({"rat": s["rat"], "session": name, "mix": t.OdorRatio[m].astype(int), "ok": 100.0 * (t.Correct[m] == 1)}))
    d = pd.concat(rows)
    if how == "sessions":
        d = d.groupby(["rat", "session", "mix"], as_index=False).ok.mean()
    return d.groupby(["rat", "mix"]).ok.mean().unstack()


rows = []
for pairs, errors in (("one", "filed"), ("all", "filed"), ("one", "sided")):
    for how in ("pooled", "sessions"):
        a = accuracy(pairs, errors, how)
        m = a.mean()
        rows.append({"pairs": pairs, "errors": errors, "rat's value": how, **m.to_dict(),
                     "falls at each step": m[0] > m[32] > m[44] and m[100] > m[68] > m[56]})
show(rows, 1)
print("Panel, read by eye: 98, 80, 64, 72, 88, 97")
a = accuracy()
print("\\nEach rat, trials pooled:"); print(a.round(1).to_string()); print("s.e.m. across rats:", a.sem().round(1).to_dict())
''', 'claim:fig1d-accuracy-by-difficulty')
result('fig1d-accuracy-by-difficulty')
md('## Tuning to difficulty (Figure 2)\n\n### `fig2bcd-example-neuron`: the example neuron')
code('''
EXPECT = np.array([98, 92, 68])
rows = []
for name in overview.index[np.isclose(overview.programmed, 0.3) & has_56]:
    t = sessions[name]["trials"]
    row = {"session": name}
    for errors in ("filed", "sided"):
        m = ((t.Correct == 1) | (t.Error == 1)) & (~ofc2.unsided(t) | (errors == "filed"))
        v = [100 * (t.Correct[m & t.OdorRatio.isin(x)] == 1).mean() for x in ((0, 100), EASY, NEAR)]
        row |= {f"{errors} {k}": x for k, x in zip(("pure", "68/32", "56/44"), v)}
        row[f"{errors}: largest miss"] = np.abs(np.array(v) - EXPECT).max()
    rows.append(row)
found = pd.DataFrame(rows).set_index("session")
print("Sessions with a first reward near 0.3 s and 56/44 mixtures; paper 98, 92, 68 (each within 0.5):")
print(found.round(1).to_string())
print("Sessions that match all three:", found.index[(found.filter(like="largest") <= 0.5).any(axis=1)].tolist())
close = found.index[(np.abs(found[["filed 68/32", "filed 56/44"]] - EXPECT[1:]) <= 0.5).all(axis=1)]
print("Sessions that match the two mixed accuracies:", close.tolist())
for name in close:
    t, r, _ = ofc2.rates(sessions[name], window=0.3)
    m = np.array([[x[(t.mix == k).to_numpy()].mean() for k in MIXTURES] for x in r])
    peak = m[:, 2:4].min(1) > m[:, [0, 1, 4, 5]].max(1)
    acc = [t.correct[t.mix == k].mean() for k in MIXTURES]
    print(f"{name}: units with their highest rates at 44 and 56% A (paper's rates by eye 13, 14, 17, 17, 14, 12):")
    for u, x in zip(np.array(ofc2.UNITS[name])[peak], m[peak]):
        print("  ", u, x.round(1), "rank correlation of rate with accuracy", round(stats.spearmanr(x, acc)[0], 2))
''', 'claim:fig2bcd-example-neuron')
result('fig2bcd-example-neuron')
md('### `fig2ef-difficulty-counts`: units firing more for difficult or for easy stimuli')
code('''
def wilcoxon_groups(reading="primary", test="outcome"):
    """Units with a rank-sum P < 0.05, split by the higher mean rate: (more on error or difficult, more on correct or easy)."""
    first, second = [], []
    for name, (t, r, _) in tables(reading).items():
        ok, mixed = t.correct.to_numpy(), t.mix.isin(MIXED).to_numpy()
        a, b = {"outcome": (~ok, ok), "difficulty": (mixed, ~mixed), "difficulty, correct": (mixed & ok, ~mixed & ok)}[test]
        p = stats.mannwhitneyu(r[:, a], r[:, b], axis=1).pvalue
        d = r[:, a].mean(1) - r[:, b].mean(1)
        units = np.array(ofc2.UNITS[name])
        first += list(units[(p < 0.05) & (d > 0)]); second += list(units[(p < 0.05) & (d < 0)])
    if reading == "no merged units":
        first, second = ([u for u in g if u not in merged] for g in (first, second))
    return first, second


rows = []
for reading, (kind, _, tail) in READINGS.items():
    if tail == "one":
        continue
    for test in ("outcome", "difficulty", "difficulty, correct"):
        a, b = wilcoxon_groups(reading, test)
        n = 561 - (len(merged) if reading == "no merged units" else 0)
        rows.append({"reading": reading, "kind": kind, "test": test, "difficult": len(a), "easy": len(b), "f difficult": len(a) / n,
                     "f easy": len(b) / n, "120/563": within(len(a) / n, .213, .0213), "66/563": within(len(b) / n, .117, .0117)})
show(rows)
a, b = wilcoxon_groups()
print("Primary, by rat:", {r: (sum(u.startswith(r + "-") for u in a), sum(u.startswith(r + "-") for u in b), int(overview.units[rat == r].sum()))
                           for r in ("N1", "N48", "N49")}, "(difficult, easy, units)")
''', 'claim:fig2ef-difficulty-counts')
result('fig2ef-difficulty-counts')
md('### `fig2ef-tuning-curves`: the tuning curves of the two groups')
code('''
def tuning(units, reading="primary", trials="all", norm="max"):
    rows = {}
    for u in units:
        t, r, _ = ofc2.one_unit(tables(reading), u)
        m = np.ones(len(t), bool) if trials == "all" else t.correct.to_numpy()
        rows[u] = [r[m & (t.mix == k).to_numpy()].mean() if (m & (t.mix == k).to_numpy()).any() else np.nan for k in MIXTURES]
    c = pd.DataFrame(rows, index=MIXTURES).T
    s = c.max(axis=1) if norm == "max" else c.mean(axis=1)
    return c.div(s.where(s > 0), axis=0)


rows, curves = [], {}
for reading, (kind, _, tail) in READINGS.items():
    if tail == "one":
        continue
    groups = wilcoxon_groups(reading)
    for trials, norm in ((("all", "max"), ("correct", "max"), ("all", "mean")) if reading == "primary" else (("all", "max"),)):
        for label, g, sign in (("more on error", groups[0], 1), ("more on correct", groups[1], -1)):
            c = tuning(g, reading, trials, norm)
            m = c.mean()
            gap = (sign * m[[44, 56]]).min() - (sign * m[[0, 32, 68, 100]]).max()
            rows.append({"reading": reading, "kind": kind, "trials": trials, "norm": norm, "group": label, "n": len(g), **m.to_dict(),
                         "smallest gap": gap, "pattern": gap > 0})
            if reading == "primary":
                curves[label, trials, norm] = c
show(rows)
c = curves["more on error", "all", "max"], curves["more on correct", "all", "max"]
print("s.e.m., primary:", [x.sem().round(3).tolist() for x in c])
fig, axes = plt.subplots(1, 2, figsize=(7, 2.8), sharey=True)
for ax, x, title in zip(axes, c, ("Higher rates on error trials", "Higher rates on correct trials")):
    ax.errorbar(MIXTURES, x.mean(), x.sem(), fmt="o-", color=CORRECT); ax.set(title=f"{title} (n = {len(x)})", xlabel="Odour mixture (% A)", xticks=MIXTURES)
axes[0].set_ylabel("Normalized rate, all trials"); plt.show()
''', 'claim:fig2ef-tuning-curves')
result('fig2ef-tuning-curves')
md('## Selectivity for the outcome before it is known (Figure 3)\n\n### `fig3ab-example-neuron`: unit N1-040709-6.2')
code('''
EXAMPLE = "N1-040709-6.2"
UNIT_READINGS = {k: v for k, v in READINGS.items() if k not in ("no merged units",)}


def pair_means(unit, reading, options=None):
    t, r, _ = ofc2.one_unit(tables(reading) if options is None else {unit.rsplit("-", 1)[0]: ofc2.rates(sessions[unit.rsplit("-", 1)[0]], **options)}, unit)
    ok = t.correct.to_numpy()
    return {f"{label} {o}": r[t.mix.isin(m).to_numpy() & (ok == (o == "correct"))].mean()
            for label, m in (("56/44", NEAR), ("68/32", EASY)) for o in ("error", "correct")} | {"errors": int((~ok).sum())}


rows = []
for reading, (kind, _, tail) in UNIT_READINGS.items():
    o = op_of("fig3ab-example-neuron", ALL, reading).loc[EXAMPLE]
    rows.append({"reading": reading, "kind": kind, **pair_means(EXAMPLE, reading), "OP all": o.op, "P": o.p})
show(rows)
print("P under the five seeds:", [float(op_of("fig3ab-example-neuron", ALL, step=k).p[EXAMPLE]) for k in SEED_STEPS])
t, r, _ = ofc2.one_unit(tables(), EXAMPLE)
print("Trials (error, correct): 56/44", [(int((t.mix.isin(NEAR) & (t.correct == c)).sum())) for c in (False, True)],
      "68/32", [int((t.mix.isin(EASY) & (t.correct == c)).sum()) for c in (False, True)])
s = sessions["N1-040709"]
tt = s["trials"].iloc[t.trial]
for lo, hi in ((-0.4, -0.2), (-0.2, 0.0), (0.0, 0.3)):  # reported, not judged: before the entry
    at = (tt.TrialStart + tt.WaterPokeIn).to_numpy()
    n = (np.searchsorted(s["units"][EXAMPLE], at + hi) - np.searchsorted(s["units"][EXAMPLE], at + lo)) / (hi - lo)
    print(f"  {lo:+.1f} to {hi:+.1f} s from entry: error {n[~t.correct].mean():.1f}, correct {n[t.correct].mean():.1f} spikes/s")
print(f"First reward of the session: {ofc2.first_reward(s['trials']):.2f} s; the legend says 0.5 s")
''', 'claim:fig3ab-example-neuron')
result('fig3ab-example-neuron')
md('### `fig3e-selectivity-5644` and `fig3f-selectivity-6832`: units selective within a pair of mixtures')
code('''
def selectivity_counts(claim, mixtures, expect_neg, expect_pos, readings=READINGS):
    rows = []
    for reading in readings:
        o = op_of(claim, mixtures, reading)
        o = o[o.trials > 0]
        neg, pos = ofc2.signs(o)
        rows.append({"reading": reading, "kind": READINGS[reading][0], "units": len(o), "no index": int(o.op.isna().sum()),
                     "negative": len(neg), "positive": len(pos), "f neg": len(neg) / len(o), "f pos": len(pos) / len(o),
                     "neg ok": any(within(len(neg) / len(o), *e) for e in expect_neg) if expect_neg else None,
                     "pos ok": any(within(len(pos) / len(o), *e) for e in expect_pos) if expect_pos else None})
    show(rows)
    for reading in ("primary", "one-sided P"):
        print(f"{reading}, (negative, positive) under the five seeds:",
              [tuple(map(len, ofc2.signs(op_of(claim, mixtures, reading, k)))) for k in SEED_STEPS])
    o = op_of(claim, mixtures)
    print("Primary by rat (negative, positive, units):", {r: (*map(len, ofc2.signs(g)), int((g.trials > 0).sum())) for r, g in o.groupby("rat")})


selectivity_counts("fig3e-selectivity-5644", NEAR, [(.145, .0145)], [(.066, .0066), (.069, .0069)])
print("Paper: 46 and 21 (or 22) of 317, 0.145 and 0.066 (0.069)")
''', 'claim:fig3e-selectivity-5644')
result('fig3e-selectivity-5644')
code('''
selectivity_counts("fig3f-selectivity-6832", EASY, [(.153, .0153)], [(.089, .0089)])
print("Paper: 86 and 50 of 563, 0.153 and 0.089")
fig, axes = plt.subplots(1, 2, figsize=(7, 2.6))
for ax, claim, m, title in ((axes[0], "fig3e-selectivity-5644", NEAR, "56/44 and 44/56"), (axes[1], "fig3f-selectivity-6832", EASY, "68/32 and 32/68")):
    o = op_of(claim, m).dropna(); neg, pos = ofc2.signs(o); bins = np.linspace(-1, 1, 41)
    ax.hist([o.op[neg], o.op[pos], o.op.drop(neg).drop(pos)], bins, stacked=True, color=[ERROR, CORRECT, GREY], edgecolor="white", linewidth=0.5,
            label=["more on error, P < 0.05", "more on correct, P < 0.05", "not significant"])
    ax.set(title=title, xlabel="Outcome preference", ylabel="Units")
axes[0].legend(frameon=False, fontsize=7); plt.tight_layout(); plt.show()
''', 'claim:fig3f-selectivity-6832')
result('fig3f-selectivity-6832')
md('### `fig3cd-larger-difference-easier`: the difference is larger for 68/32')
code('''
def error_minus_correct(units, mixtures, reading, norm):
    out = []
    for u in units:
        t, r, _ = ofc2.one_unit(tables(reading), u)
        m, ok = t.mix.isin(mixtures).to_numpy(), t.correct.to_numpy()
        e, c = r[m & ~ok].mean(), r[m & ok].mean()
        out.append((e - c) / (max(e, c) if norm == "max" else (e + c) / 2))
    return np.array(out)


rows = []
for reading, (kind, _, _) in READINGS.items():
    for step in (SEED_STEPS if reading == "primary" else (0,)):
        near = ofc2.signs(op_of("fig3e-selectivity-5644", NEAR, reading, step))[0]
        easy = ofc2.signs(op_of("fig3f-selectivity-6832", EASY, reading, step))[0]
        for norm in ("max", "mean"):
            a, b = error_minus_correct(near, NEAR, reading, norm), error_minus_correct(easy, EASY, reading, norm)
            rows.append({"reading": reading, "kind": kind, "seed +": step, "norm": norm, "n 56/44": len(a), "n 68/32": len(b), "56/44": a.mean(),
                         "68/32": b.mean(), "difference": b.mean() - a.mean(), "s.e.": np.hypot(stats.sem(a), stats.sem(b)), "larger": b.mean() > a.mean()})
show(rows)
''', 'claim:fig3cd-larger-difference-easier')
result('fig3cd-larger-difference-easier')
md('## The decision models (no data)\n\n### `fig4bcd-confidence-model`: the pattern of uncertainty in the model')
code('''
def model_table(x, a, ok, value):
    d = pd.DataFrame({"mix": x, "A": 100.0 * a, "ok": ok, "v": value})
    g = d.groupby(["mix", "ok"]).v.agg(["mean", "sem", "size"]).unstack()
    return pd.DataFrame({"% A chosen": d.groupby("mix").A.mean(), "correct": g["mean"][True], "error": g["mean"][False],
                         "se correct": g["sem"][True], "se error": g["sem"][False], "errors": g["size"][False]})


def v_pattern(m, sign=1):
    """On each side of 50: falls (sign 1) with distance on correct trials; error above correct; the gap grows."""
    sides = [m[m.index < 50].iloc[::-1], m[m.index > 50]]
    gap = [sign * (s.error - s.correct) for s in sides]
    return {"correct moves with distance": all((np.diff(sign * s.correct) < 0).all() for s in sides),
            "error beyond correct": all((g > 0).all() for g in gap), "gap grows": all((np.diff(g) > 0).all() for g in gap)}


MODEL_MIX = [20, 26, 32, 38, 44, 50, 56, 62, 68, 74, 80]
for k in SEED_STEPS:
    x, a, ok, d = ofc2.confidence_model(MODEL_MIX, 0.5, 0.5, np.random.default_rng(seed("fig4bcd-confidence-model", k)))
    u = 1 - np.tanh(d)
    m = model_table(x, a, ok, u)
    acc = pd.Series(100.0 * ok).groupby(np.minimum((u * 10).astype(int), 9)).mean()
    print(k, {**v_pattern(m), "choice rises": bool((np.diff(m["% A chosen"]) > 0).all()), "accuracy falls": bool((np.diff(acc) < 0).all())},
          "choice", m["% A chosen"].iloc[[0, -1]].round(1).tolist(), "accuracy", acc.iloc[[0, -1]].round(1).tolist())
    if k == 0:
        print(m.round(3).to_string()); print("Accuracy (%) in ten bins of uncertainty:", acc.round(1).tolist())
''', 'claim:fig4bcd-confidence-model')
result('fig4bcd-confidence-model')
md('### `suppfig7-model-robust`: noise level, split and transform')
code('''
SPLITS = {"equal": (np.sqrt(.5), np.sqrt(.5)), "all stimulus": (1, 0), "all boundary": (0, 1)}
MIX = {0.1: [44, 46, 48, 49, 51, 52, 54, 56], 0.5: [32, 38, 44, 48, 52, 56, 62, 68], 1.0: [20, 32, 44, 48, 52, 56, 68, 80]}
for k in SEED_STEPS:
    for noise, mixes in MIX.items():
        res = {}
        for j, (split, (fs, fb)) in enumerate(SPLITS.items()):
            x, a, ok, d = ofc2.confidence_model(mixes, noise * fs, noise * fb, np.random.default_rng(seed("suppfig7-model-robust", k + j)))
            m = model_table(x, a, ok, d)
            m = m[m.errors >= 20]  # an error mean needs errors; a standard floor
            res[split] = m
        z = [np.abs(res[s][c] - res["equal"][c]) / np.hypot(res[s]["se " + c], res["equal"]["se " + c]) for s in list(SPLITS)[1:] for c in ("correct", "error")]
        z = pd.concat(z).dropna()
        ok_all = {s: all(v_pattern(m, -1).values()) for s, m in res.items()}
        print(f"seed +{k}, noise {noise}: pattern {ok_all}, mixtures with errors {res['equal'].index.astype(int).tolist()}; "
              f"splits differ by at most {z.max():.1f} s.e. over {len(z)} means (rms {np.sqrt((z**2).mean()):.2f})")
        if k == 0:
            print(res["equal"][["correct", "error", "errors"]].round(3).T.to_string())
''', 'claim:suppfig7-model-robust')
result('suppfig7-model-robust')
md('### `suppfig2c-model-beyond-stimulus`: uncertainty predicts accuracy beyond the stimulus')
code('''
for k in SEED_STEPS:
    x, a, ok, d = ofc2.confidence_model([20, 32, 44, 56, 68, 80], 0.5, 0.5, np.random.default_rng(seed("suppfig2c-model-beyond-stimulus", k)))
    f = pd.DataFrame({"mix": x, "ok": 100.0 * ok, "u": 1 - np.tanh(d)})
    for over, ref in (("all trials", f.u.median()), ("within stimulus", f.groupby("mix").u.transform("median"))):
        g = f.groupby(["mix", np.where(f.u > ref, "high", "low")]).ok.mean().unstack()
        print(f"seed +{k}, median over {over}: high below low at every mixture: {bool((g.high < g.low).all())}, smallest difference {(g.low - g.high).min():.1f}%")
        if k == 0:
            print(g.round(1).T.to_string())
''', 'claim:suppfig2c-model-beyond-stimulus')
result('suppfig2c-model-beyond-stimulus')
md('### `suppfig6-race-model`: the race model')
code('''
for k in SEED_STEPS:
    mean, plus, balance = ofc2.race_model(np.random.default_rng(seed("suppfig6-race-model", k)), n=600_000)
    f = pd.DataFrame({"bin": np.minimum((np.abs(mean) / 0.02).astype(int), 9), "ok": plus == (mean > 0), "v": balance})
    f["printed"] = 2 / (1 + np.exp(f.v / 3))
    g = f.groupby(["bin", "ok"]).v.agg(["mean", "size"]).unstack()
    c, e = g["mean"][True], g["mean"][False]
    acc = 100 * f.ok.groupby((f.v * 10).astype(int)).mean()
    print(f"seed +{k}: correct rises {bool((np.diff(c) > 0).all())}, error below correct {bool((e < c).all())}, "
          f"gap grows {bool((np.diff(c - e) > 0).all())}, accuracy never falls with confidence {bool((np.diff(acc) >= 0).all())}")
    if k == 0:
        print(pd.DataFrame({"|mean| from": g.index * 0.02, "correct": c, "error": e, "gap": c - e, "errors": g["size"][False],
                            "printed form, correct": f[f.ok].groupby("bin").printed.mean(), "printed form, error": f[~f.ok].groupby("bin").printed.mean()}).round(4).to_string(index=False))
        print("Accuracy (%) by tenths of the balance of evidence:", acc.round(1).tolist())
''', 'claim:suppfig6-race-model')
result('suppfig6-race-model')
md('## The example neuron and the model (Figure 4e,f)\n\n### `fig4e-example-pattern`')
code('''
rows = []
for reading in UNIT_READINGS:
    if READINGS[reading][2] == "one":
        continue
    t, r, _ = ofc2.one_unit(tables(reading), EXAMPLE)
    m = pd.Series(r).groupby([t.correct.to_numpy(), t.mix.to_numpy()]).mean()
    c, e = m[True], m[False].reindex(MIXED)
    gap = e - c[MIXED]
    rows.append({"reading": reading, "kind": READINGS[reading][0], **{f"c{k}": c[k] for k in MIXTURES}, **{f"e{k}": e[k] for k in MIXED},
                 "(1)": c[[44, 56]].mean() > c[[32, 68]].mean() > c[[0, 100]].mean(), "(2)": bool((gap > 0).all()), "(3)": gap[[32, 68]].mean() > gap[[44, 56]].mean()})
show(rows, 1)
t, r, _ = ofc2.one_unit(tables(), EXAMPLE)
g = pd.DataFrame({"m": t.mix, "ok": t.correct, "r": r}).groupby(["ok", "m"]).r.agg(["mean", "sem", "size"])
print(g.unstack(0).round(2).to_string())
fig, ax = plt.subplots(figsize=(4, 2.8))
for ok, colour, label in ((True, CORRECT, "correct"), (False, ERROR, "error")):
    ax.errorbar(g.loc[ok].index, g.loc[ok]["mean"], g.loc[ok]["sem"], fmt="o-", color=colour, label=label)
ax.set(xlabel="Odour mixture (% A)", ylabel="Rate (spikes/s)", xticks=MIXTURES, title=EXAMPLE); ax.legend(frameon=False); plt.show()
''', 'claim:fig4e-example-pattern')
result('fig4e-example-pattern')
md('### `fig4f-example-accuracy`')
code('''
def rate_bins(r, ok, edges):
    b = np.digitize(r, edges) - 1
    return [(int((b == i).sum()), 100 * ok[b == i].mean(), 100 * np.sqrt(ok[b == i].mean() * (1 - ok[b == i].mean()) / (b == i).sum()))
            if (b == i).any() else (0, np.nan, np.nan) for i in range(len(edges) - 1)]


for reading in UNIT_READINGS:
    if READINGS[reading][2] == "one":
        continue
    t, r, _ = ofc2.one_unit(tables(reading), EXAMPLE)
    ok = t.correct.to_numpy()
    rho, p = stats.spearmanr(r, ok)
    print(f"{reading}: rank correlation of rate with outcome {rho:.2f}, P = {p:.1g}")
    centres = np.array([3.6, 9.5, 15.5, 21.5, 27.4])  # criterion
    edges = np.r_[centres[0] - 3, (centres[1:] + centres[:-1]) / 2, centres[-1] + 3]
    sets = {"five bins of the panel": edges, "the same, outer bins open": np.r_[-1, edges[1:-1], np.inf]}
    if reading == "primary":
        sets |= {f"{n} bins over the range": np.r_[np.linspace(0, r.max(), n + 1)[:-1], np.inf] for n in (4, 8)}
    for label, e in sets.items():
        b = rate_bins(r, ok, e)
        filled = [x for x in b if x[0]]
        print(f"   {label}: n {[x[0] for x in b]}, accuracy {[round(x[1]) if x[0] else None for x in b]}, last {filled[-1][1]:.0f} +/- {filled[-1][2]:.0f}, "
              f"50% within 2 s.e. {abs(filled[-1][1] - 50) <= 2 * filled[-1][2]}, falls {filled[-1][1] < filled[0][1]}, outside the bins {len(r) - sum(x[0] for x in b)}")
''', 'claim:fig4f-example-accuracy')
result('fig4f-example-accuracy')
md('### `suppfig2a-example-beyond-stimulus`')
code('''
SPLIT = [(m, t) for m in ("all", "within") for t in ("drop", "low", "high")]
rows = []
for reading in UNIT_READINGS:
    if READINGS[reading][2] == "one":
        continue
    t, _, n = ofc2.one_unit(tables(reading), EXAMPLE)
    for over, ties in SPLIT:
        a = ofc2.split_accuracy(t, n, over, ties)
        d = (a.low - a.high)[MIXED]
        rows.append({"reading": reading, "kind": READINGS[reading][0], "median over": over, "at the median": ties, **{f"low-high {k}": d[k] for k in MIXED}, "all four": bool((d > 0).all())})
show(rows, 1)
''', 'claim:suppfig2a-example-beyond-stimulus')
result('suppfig2a-example-beyond-stimulus')
md('## The negative outcome selective population (Figure 4g,h)\n\n### `fig4g-negative-count`')
code('''
selectivity_counts("fig4g-negative-count", ALL, [(.236, .0236)], None)
print("Paper: 133 of 563, 0.236; within tolerance from", round(.236 - .0236, 4), "to", round(.236 + .0236, 4))
n = 561
print("Expected by chance, two-sided at P < 0.05: about 2.5% each way; probability of the primary count or more at 5%:",
      f"{stats.binom.sf(len(negative()) - 1, n, 0.05):.1g}")
''', 'claim:fig4g-negative-count')
result('fig4g-negative-count')
md('### `fig4g-population-pattern`')
code('''
def pattern_table(units_of, sign):
    rows = []
    for reading in READINGS:
        for step in (SEED_STEPS if reading == "primary" else (0,)):
            for norm in (("max", "mean") if reading == "primary" and step == 0 else ("max",)):
                units = units_of(reading, step)
                p = ofc2.pattern(ofc2.curves(tables(reading), units, norm), sign)
                rows.append({"reading": reading, "kind": READINGS[reading][0], "seed +": step, "norm": norm, "n": len(units), **p,
                             "all three": all(v > 0 for v in p.values())})
    show(rows)


def pattern_plot(units, title):
    c = ofc2.curves(tables(), units)
    print("Primary means:", c.mean().round(3).to_dict()); print("s.e.m.:", c.sem().round(3).to_dict())
    print("Units in each point:", c.notna().sum().to_dict())
    fig, ax = plt.subplots(figsize=(4, 2.8))
    ax.errorbar(MIXTURES, c.mean()[[f"c{k}" for k in MIXTURES]], c.sem()[[f"c{k}" for k in MIXTURES]], fmt="o-", color=CORRECT, label="correct")
    ax.errorbar(MIXED, c.mean()[[f"e{k}" for k in MIXED]], c.sem()[[f"e{k}" for k in MIXED]], fmt="o-", color=ERROR, label="error")
    ax.set(xlabel="Odour mixture (% A)", ylabel="Normalized rate", xticks=MIXTURES, title=f"{title} (n = {len(units)})"); ax.legend(frameon=False); plt.show()
    for r in ("N1", "N48", "N49"):
        g = c[c.index.str.startswith(r + "-")]
        print(r, len(g), {k: round(float(v), 3) for k, v in ofc2.pattern(g, 1 if "negative" in title else -1).items()})


pattern_table(negative, 1)
pattern_plot(negative(), "Outcome negative units")
''', 'claim:fig4g-population-pattern')
result('fig4g-population-pattern')
md('### `fig4h-accuracy-by-rate`')
code('''
def rate_accuracy(units_of, plot):
    rows = []
    for reading in READINGS:
        for step in (SEED_STEPS if reading == "primary" else (0,)):
            for bins in ((14, 10) if reading == "primary" else (14,)):
                a = ofc2.accuracy_by_rate(tables(reading), units_of(reading, step), bins)
                m, se = np.nanmean(a, 0), stats.sem(a, axis=0, nan_policy="omit")
                rho, p = stats.spearmanr(np.arange(bins), m)
                rows.append({"reading": reading, "kind": READINGS[reading][0], "seed +": step, "bins": bins, "first": m[0], "last": m[-1], "s.e.m. last": se[-1], "rho": rho, "P": p,
                             "nearer 50 than 100, not below": m[-1] < 75 and m[-1] >= 50 - se[-1]})
                if reading == "primary" and step == 0 and bins == 14:
                    print("Primary, 14 bins:", m.round(1).tolist()); print("Units in each bin:", (~np.isnan(a)).sum(0).tolist())
                    fig, ax = plt.subplots(figsize=(4, 2.6)); ax.errorbar((np.arange(14) + .5) / 14, m, se, fmt="o-", color=CORRECT)
                    ax.set(xlabel="Rate / unit's maximum", ylabel="Accuracy (%)", title=plot); plt.show()
    print(pd.DataFrame(rows).round({"first": 1, "last": 1, "s.e.m. last": 1, "rho": 2, "P": 6}).to_string(index=False))


rate_accuracy(negative, "Outcome negative units")
''', 'claim:fig4h-accuracy-by-rate')
result('fig4h-accuracy-by-rate')
md('### `suppfig2b-population-beyond-stimulus`')
code('''
rows = []
for reading in READINGS:
    for step in (SEED_STEPS if reading == "primary" else (0,)):
        for over, ties in (SPLIT if reading == "primary" and step == 0 else SPLIT[:1]):
            a = [ofc2.split_accuracy(t, n, over, ties) for t, _, n in (ofc2.one_unit(tables(reading), u) for u in negative(reading, step))]
            low, high = pd.DataFrame([x.low for x in a]), pd.DataFrame([x.high for x in a])
            d, se = low.mean() - high.mean(), np.maximum(low.sem(), high.sem())
            rows.append({"reading": reading, "kind": READINGS[reading][0], "seed +": step, "median over": over, "at the median": ties, "n": len(a),
                         **{f"d{k}": d[k] for k in MIXED}, **{f"se{k}": se[k] for k in MIXED}, "all four": bool((d > se)[MIXED].all())})
show(rows, 1)
''', 'claim:suppfig2b-population-beyond-stimulus')
result('suppfig2b-population-beyond-stimulus')
md('### `methods-top-rates-chance`')
code('''
def top_rates(units, reading, rng, ties):
    out = []
    for u in units:
        t, r, _ = ofc2.one_unit(tables(reading), u)
        ok, n = t.correct.to_numpy(), int(np.ceil(0.05 * len(r)))
        if ties == "all":
            m = r >= np.sort(r)[-n]
        else:
            m = np.lexsort((rng.random(len(r)), r))[-n:]
        k, size = int(ok[m].sum()), len(ok[m])
        ci = stats.binomtest(k, size).proportion_ci()
        lo, hi = stats.binom.interval(0.95, size, 0.5)
        out.append((ci.low <= 0.5 <= ci.high, lo <= k <= hi, stats.binom.cdf(k, size, 0.5) > 0.025, size, 100 * k / size))
    return np.array(out, float)


rows = []
for reading in READINGS:
    for step in (SEED_STEPS if reading in ("primary",) else (0,)):
        rng = np.random.default_rng(seed("methods-top-rates-chance", step))
        for ties in ("all", "random"):
            x = top_rates(negative(reading, step), reading, rng, ties)
            rows.append({"reading": reading, "kind": READINGS[reading][0], "seed +": step, "ties": ties, "n": len(x), "(a) 50% in interval": x[:, 0].mean(), "(b) in chance range": x[:, 1].mean(),
                         "(c) not below 50%": x[:, 2].mean(), "median trials": np.median(x[:, 3]), "min": x[:, 3].min(), "max": x[:, 3].max(), "mean accuracy": x[:, 4].mean()})
show(rows)
print("Paper: 132 of 133, 0.992; within tolerance from", .992 - .015)
''', 'claim:methods-top-rates-chance')
result('methods-top-rates-chance')
md('## The positive outcome selective population (Supplementary Figure 4)\n\n### `positive-count`')
code('''
selectivity_counts("positive-count", ALL, None, [(.187, .0187)])
print("Paper: 105 of 563, 0.187; within tolerance from", round(.187 - .0187, 4), "to", round(.187 + .0187, 4))
print("Probability of the primary count or more if 5% were positive by chance:", f"{stats.binom.sf(len(positive()) - 1, 561, 0.05):.1g}")
''', 'claim:positive-count')
result('positive-count')
md('### `suppfig4a-example-positive-neuron`: unit N49-050719-2.3')
code('''
POSITIVE = "N49-050719-2.3"
session = "N49-050719"
first = ofc2.first_reward(sessions[session]["trials"])
options = {**{k: v[1] for k, v in UNIT_READINGS.items() if v[2] == "two"}, "whole period": {"window": first}, "1.3 s, cut at water": {"window": "censored", "length": 1.3}}
rows = []
for reading, o in options.items():
    table = {session: ofc2.rates(sessions[session], **o)}
    p = [ofc2.preference(table, ALL, np.random.default_rng(seed("suppfig4a-example-positive-neuron", k))).loc[POSITIVE] for k in SEED_STEPS]
    rows.append({"reading": reading, **pair_means(POSITIVE, None, o), "OP all": p[0].op, "P": p[0].p, "largest P of five seeds": max(x.p for x in p)})
show(rows)
print(f"First reward of the session: {first:.2f} s; the legend says 1.3 s")
''', 'claim:suppfig4a-example-positive-neuron')
result('suppfig4a-example-positive-neuron')
md('### `suppfig4c-positive-pattern`')
code('''
pattern_table(positive, -1)
pattern_plot(positive(), "Outcome positive units")
''', 'claim:suppfig4c-positive-pattern')
result('suppfig4c-positive-pattern')
md('### `suppfig4d-positive-accuracy`')
code('rate_accuracy(positive, "Outcome positive units")', 'claim:suppfig4d-positive-accuracy')
result('suppfig4d-positive-accuracy')
md('## Side, difficulty and outcome (Supplementary Figures 3 and 8)\n\n### `suppfig3c-concordant-sides`')
code('''
def concordance(reading, step):
    c = "suppfig3c-concordant-sides"
    pooled, a, b = op_of(c, ALL, reading, step), op_of(c, (32,), reading, step, 1), op_of(c, (68,), reading, step, 2)
    enough = (a.errors > 5) & (b.errors > 5)
    chosen = enough & (pooled.p < 0.05)
    both = chosen & (a.p < 0.05) & (b.p < 0.05)
    same = int((a.op * b.op > 0)[both].sum())
    row = {"reading": reading, "kind": READINGS[reading][0], "seed +": step, ">5 errors": int(enough.sum()), "and selective": int(chosen.sum()), "and both": int(both.sum()),
           "same sign": same, "fraction": same / max(both.sum(), 1)}
    for label, m in (("(a)", both), ("(b)", chosen)):
        r = stats.pearsonr(a.op[m], b.op[m])
        row |= {f"r {label}": r.statistic, f"r2 {label}": r.statistic**2, f"P {label}": r.pvalue}
    return row, a.op, b.op, chosen, both


show([concordance(r, k)[0] for r in READINGS for k in (SEED_STEPS if r in ("primary", "one-sided P") else (0,))])
print("Paper: 310, 116, 19, 16 (0.85), r2 0.66")
_, a, b, chosen, both = concordance("primary", 0)
fig, ax = plt.subplots(figsize=(3.4, 3.2)); rest = chosen & ~both
ax.plot(a[rest], b[rest], "o", ms=4, color=GREY, label="selective, stimuli pooled"); ax.plot(a[both], b[both], "o", ms=6, color=CORRECT, mec="white", label="and for both mixtures")
ax.axhline(0, color="#666666", lw=.6); ax.axvline(0, color="#666666", lw=.6)
ax.set(xlabel="OP, 32/68", ylabel="OP, 68/32", xlim=(-1, 1), ylim=(-1, 1)); ax.legend(frameon=False, fontsize=7); plt.show()
''', 'claim:suppfig3c-concordant-sides')
result('suppfig3c-concordant-sides')
md('### `suppfig3d-easier-stronger`')
code('''
def easier(reading, step):
    c = "suppfig3d-easier-stronger"
    pooled, e, n = op_of(c, ALL, reading, step), op_of(c, EASY, reading, step, 1), op_of(c, NEAR, reading, step, 2)
    has = n.trials > 0
    chosen = has & (pooled.p < 0.05)
    both = chosen & (e.p < 0.05) & (n.p < 0.05)
    k = int((e.op.abs() > n.op.abs())[both].sum())
    return {"reading": reading, "kind": READINGS[reading][0], "seed +": step, "with 56/44": int(has.sum()), "and selective": int(chosen.sum()), "and both": int(both.sum()), "easier stronger": k,
            "fraction": k / max(both.sum(), 1), "P against 1/2": stats.binomtest(k, int(both.sum()), 0.5, "greater").pvalue, "ok": within(k / max(both.sum(), 1), .91, .091)}


show([easier(r, k) for r in READINGS for k in (SEED_STEPS if r in ("primary", "one-sided P") else (0,))])
print("Paper: 317, 131, 23, 21 (0.91)")
''', 'claim:suppfig3d-easier-stronger')
result('suppfig3d-easier-stronger')
md('### `suppfig8-difficulty-outcome-correlation`')
code('''
MIX4 = tuple(MIXED)


def di_of(claim, reading, step):
    key = (claim, "di", reading, step)
    if key not in _ops:
        table = ofc2.difficulty(tables(reading), np.random.default_rng(seed(claim, step + 1)), READINGS[reading][2])
        _ops[key] = table.drop(merged) if reading == "no merged units" else table
    return _ops[key]


rows, claim = [], "suppfig8-difficulty-outcome-correlation"
for reading in READINGS:
    for step in (SEED_STEPS if reading in ("primary", "one-sided P") else (0,)):
        o, d = op_of(claim, MIX4, reading, step), di_of(claim, reading, step)
        use = o.op.notna() & d.di.notna()
        both = use & (o.p < 0.05) & (d.p < 0.05)
        row = {"reading": reading, "kind": READINGS[reading][0], "seed +": step, "n (a)": int(use.sum()), "n (b)": int(both.sum())}
        for label, m in (("(a)", use), ("(b)", both)):
            row |= {f"Pearson {label}": stats.pearsonr(o.op[m], d.di[m]).statistic, f"Spearman {label}": stats.spearmanr(o.op[m], d.di[m]).statistic}
        row["P (a)"] = stats.pearsonr(o.op[use], d.di[use]).pvalue
        row["0.75 met"] = any(within(row[k], .75, .075) for k in row if "rman" in k or "rson" in k)
        rows.append(row)
print(pd.DataFrame(rows).round({k: 3 for k in rows[0] if "a" in k and k != "P (a)"}).to_string(index=False))
rng, null = np.random.default_rng(seed(claim, 2)), []
for _ in range(20):  # outcome labels shuffled within the mixed trials: what the shared correct trials alone give
    x, y = [], []
    for t, r, _c in tables().values():
        mixed = t.mix.isin(MIXED).to_numpy(); ok = t.correct.to_numpy().copy(); ok[mixed] = rng.permutation(ok[mixed])
        x.append(ofc2.index_and_p(r[:, mixed], ok[mixed])[0]); y.append(ofc2.index_and_p(r[:, ok], ~mixed[ok])[0])
    x, y = np.concatenate(x), np.concatenate(y); m = np.isfinite(x) & np.isfinite(y); null.append(np.corrcoef(x[m], y[m])[0, 1])
print(f"Pearson over all units with outcome labels shuffled: mean {np.mean(null):.3f}, range {min(null):.3f} to {max(null):.3f} (20 shuffles)")
o, d = op_of(claim, MIX4), di_of(claim, "primary", 0); m = o.op.notna() & d.di.notna()
print("Primary, Pearson over all units by rat:", {r: round(np.corrcoef(o.op[m & (o.rat == r)], d.di[m & (o.rat == r)])[0, 1], 2) for r in ("N1", "N48", "N49")})
both = m & (o.p < .05) & (d.p < .05)
fig, ax = plt.subplots(figsize=(3.6, 3.4))
ax.plot(o.op[m & ~both], d.di[m & ~both], "o", ms=3, color=GREY, label="other units"); ax.plot(o.op[both], d.di[both], "o", ms=5, color=CORRECT, mec="white", label="both significant")
ax.set(xlabel="Outcome preference index", ylabel="Difficulty index", xlim=(-1, 1), ylim=(-1, 1)); ax.legend(frameon=False, fontsize=7); plt.show()
print("Points outside the axes: 0 (both indices lie within -1 and 1)")
''', 'claim:suppfig8-difficulty-outcome-correlation')
result('suppfig8-difficulty-outcome-correlation')
md('### `suppfig8-selectivity-counts`')
code('''
rows, claim = [], "suppfig8-selectivity-counts"
expected = {"both": (.147, .0147), "OP alone": (.151, .0151), "DI alone": (.187, .0187), "neither": (.515, .0515)}
for reading in READINGS:
    for step in (SEED_STEPS if reading in ("primary", "one-sided P") else (0,)):
        o, d = op_of(claim, MIX4, reading, step), di_of(claim, reading, step)
        so, sd = o.p < 0.05, d.p < 0.05
        n = {"both": (so & sd).sum(), "OP alone": (so & ~sd).sum(), "DI alone": (sd & ~so).sum(), "neither": (~so & ~sd).sum()}
        rows.append({"reading": reading, "kind": READINGS[reading][0], "seed +": step, **n, **{f"f {k}": v / len(o) for k, v in n.items()},
                     "within": sum(within(v / len(o), *expected[k]) for k, v in n.items()), "no index": int((o.op.isna() | d.di.isna()).sum())})
show(rows)
print("Paper: 83, 85, 105, 290 of 563; fractions 0.147, 0.151, 0.187, 0.515")
''', 'claim:suppfig8-selectivity-counts')
result('suppfig8-selectivity-counts')
md('''
## Outcome history (Supplementary Figure 5)

The regression has stimulus difficulty (S), choice side (C), and the outcomes at lags 0 to 3 for the left and
right port (L0 to R3), which enter with a minus sign. Readings of the coding: outcomes 1 or 0 (primary) or 1 and -1;
S the distance from 50% A (primary) or the mean accuracy of the stimulus; lags over trials with a choice
(primary) or all trials. A further variant counts past correct trials as rewarded only when water came, as the
files withhold it on some.

### `suppfig5a-example-history`
''')
code('''
CODING = {"primary": {}, "outcome 1/-1": {"outcome": "signed"}, "S as accuracy": {"stimulus": "accuracy"}, "lags over all trials": {"past": "all"}}
CODING_VARIANTS = {"past outcome is water": {"received": "water"}}
TERMS = ofc2.TERMS


def jobs(claim, units, reading="primary", options=None, step=0, tests=("coef",)):
    out = []
    for u, rng in zip(units, np.random.default_rng(seed(claim, step)).spawn(len(units))):
        t, r, _ = ofc2.one_unit(tables(reading), u)
        out.append((sessions[u.rsplit("-", 1)[0]], t, r, options or {}, rng, tests))
    return out


pool = ProcessPoolExecutor(4)
claim, rows = "suppfig5a-example-history", []
runs = [(c, "primary", o, k) for c, o in {**CODING, **CODING_VARIANTS}.items() for k in (SEED_STEPS if c == "primary" else (0,))]
runs += [(r, r, {}, 0) for r in READINGS if READINGS[r][2] == "two" and r not in ("primary", "no merged units")]
for label, reading, o, k in runs:
    f = ofc2.fit_unit(jobs(claim, [EXAMPLE], reading, o, k)[0])
    b, p = (dict(zip(TERMS, v)) for v in f["coef"])
    lag = {j: [f"L{j}", f"R{j}"] for j in range(4)}
    full = all(p[x] < .05 for x in lag[0] + lag[1]) and all(p[x] >= .05 for x in lag[2] + lag[3]) and all(abs(b[y]) < abs(b[x]) / 2 for x, y in zip(lag[0], lag[1]))
    part = all(p[x] < .05 for x in lag[0]) and min(abs(b[x]) for x in lag[0]) > max(abs(b[x]) for j in (1, 2, 3) for x in lag[j])
    rows.append({"run": label, "seed +": k, "trials": f["n"], **{x: f"{b[x]:.2f}{'*' if p[x] < .05 else ''}" for x in TERMS}, "as the paper": full, "lag 0 largest": part})
print("Coefficients (spikes/s), * for P < 0.05:"); print(pd.DataFrame(rows).to_string(index=False))
print("Panel, read by eye: 5.4 (L0), 7.0 (R0), 1.5 (L1), 1.1 (R1)")
''', 'claim:suppfig5a-example-history')
result('suppfig5a-example-history')
md('### `example-history-model-comparison`')
code('''
TESTS = [("squared", "shuffle"), ("absolute", "shuffle"), ("squared", "swap"), ("absolute", "swap")]
rows = []
for label, reading, o, k in runs:
    f = ofc2.fit_unit(jobs("example-history-model-comparison", [EXAMPLE], reading, o, k, TESTS)[0])
    rows.append({"run": label, "seed +": k, **{f"{e}, {h}: {w}": f[e, h][i] for e, h in TESTS for i, w in enumerate(("gain %", "P"))}})
show(rows)
''', 'claim:example-history-model-comparison')
result('example-history-model-comparison')
md('### `suppfig5b-history-counts`')
code('''
population = {}
claim = "suppfig5b-history-counts"
for label, o in {**CODING, **CODING_VARIANTS}.items():
    for k in (SEED_STEPS if label == "primary" else (0,)):
        population[label, k] = list(pool.map(ofc2.fit_unit, jobs(claim, negative("primary", k), "primary", o, k), chunksize=4))
for r in READINGS:
    if r != "primary":
        population[r, 0] = list(pool.map(ofc2.fit_unit, jobs(claim, negative(r), r), chunksize=4))
rows = []
for (label, k), fits in population.items():
    p = np.array([f["coef"][1] for f in fits])
    side = lambda j: (p[:, [TERMS.index(f"L{j}"), TERMS.index(f"R{j}")]] < 0.05).any(1)
    now, last, three = side(0).mean(), side(1).mean(), (side(1) & side(2) & side(3)).mean()
    rows.append({"run": label, "seed +": k, "n": len(p), "current": now, "previous": last, "all three past": three, "S": (p[:, 0] < .05).mean(), "C": (p[:, 1] < .05).mean(),
                 "ok": f"{within(now, .910, .091)} {within(last, .526, .0526)} {within(three, .030, .015)}", "partial": now > last and three < 0.1})
show(rows)
print("Paper: 121, 70 and 4 of 133; 0.910, 0.526, 0.030")
''', 'claim:suppfig5b-history-counts')
result('suppfig5b-history-counts')
md('### `suppfig5b-history-weights`')
code('''
rows = []
for (label, k), fits in population.items():
    b, p = np.array([f["coef"][0] for f in fits]), np.array([f["coef"][1] for f in fits])
    row = {"run": label, "seed +": k, "n": len(b)}
    for how, v in (("signed", b), ("absolute", np.abs(b))):
        m = {f"{s}{j}": v[:, TERMS.index(f"{s}{j}")][p[:, TERMS.index(f"{s}{j}")] < 0.05].mean() for j in range(4) for s in "LR"}
        now = np.mean([m["L0"], m["R0"]])
        row |= {f"{how}: lag 0": now, f"{how}: lag 1/lag 0": np.mean([m["L1"], m["R1"]]) / now, f"{how}: lags 1-3/lag 0": np.mean([m[f"{s}{j}"] for j in (1, 2, 3) for s in "LR"]) / now}
    row["ok"] = any(within(v, .5, .1) for q, v in row.items() if "/lag 0" in q)
    rows.append(row)
show(rows)
''', 'claim:suppfig5b-history-weights')
result('suppfig5b-history-weights')
md('### `history-model-comparison`')
code('''
claim, rows = "history-model-comparison", []
def group_b(reading="primary", step=0):
    a, b = op_of("suppfig3c-concordant-sides", (32,), reading, step, 1), op_of("suppfig3c-concordant-sides", (68,), reading, step, 2)
    o = op_of("suppfig3c-concordant-sides", ALL, reading, step)
    return o.index[(a.errors > 5) & (b.errors > 5) & (o.p < 0.05)]


runs = [("primary", negative("primary", k), "primary", {}, k) for k in SEED_STEPS]
runs += [("neurons (b)", group_b(), "primary", {}, 0)]
runs += [(c, negative(), "primary", o, 0) for c, o in {**CODING, **CODING_VARIANTS}.items() if c != "primary"]
runs += [(r, negative(r), r, {}, 0) for r in READINGS if r != "primary"]
for label, units, reading, o, k in runs:
    f = list(pool.map(ofc2.fit_unit, jobs(claim, units, reading, o, k, TESTS), chunksize=4))
    for test in TESTS if (label, k) in (("primary", 0), ("neurons (b)", 0)) else TESTS[:1]:
        gain, p = np.array([x[test] for x in f]).T
        share = (p < 0.05).mean()
        rows.append({"run": label, "seed +": k, "error": test[0], "test": test[1], "n": len(p), "significant": int((p < .05).sum()), "fraction": share, "mean gain %": gain.mean(), "median gain %": np.median(gain),
                     "both met": within(share, .103, .017) and gain.mean() < 3, "gain below 3 or fraction below 0.2": gain.mean() < 3 or share < 0.2})
show(rows)
print("Paper: 12 of 116, 0.103; mean gain below 3%")
pool.shutdown()
print(f"Notebook time so far: {(time.time() - started) / 60:.1f} min")
''', 'claim:history-model-comparison')
result('history-model-comparison')
CELLS.append(('result',[],'SUMMARY'))
PYEOF
cat > $TMPDIR/w/dev.py <<'E'
import sys
sys.path.insert(0,'entries/kepecs-2008')
import matplotlib; matplotlib.use('Agg')
exec(open('cells.py').read())
import time
src=[(t,g) for k,g,t in CELLS if k=='code']
if __name__=='__main__':
    for t,g in src:
        t0=time.time(); print('\n#####',g,flush=True)
        try: exec(compile(t,str(g),'exec'),globals())
        except Exception:
            import traceback; traceback.print_exc()
        print(f'[{time.time()-t0:.1f}s]',flush=True)
E
cd $TMPDIR/w; (time timeout 1500 $TMPDIR/v/bin/python -I dev.py > dev.txt 2>&1); grep -n -E "Error|Traceback|^\[[0-9.]+s\]" dev.txt | head -80; wc -c dev.txt
```

```
real	0m28.424s
user	0m27.609s
sys	0m0.826s
3:Traceback (most recent call last):
8:AttributeError: module 'scipy.stats' has no attribute 'SmallSampleWarning'
9:[1.8s]
12:Traceback (most recent call last):
19:NameError: name 'sessions' is not defined
20:[0.0s]
23:Traceback (most recent call last):
30:NameError: name 'sessions' is not defined
32:[0.0s]
35:Traceback (most recent call last):
42:NameError: name 'sessions' is not defined
43:[0.0s]
46:Traceback (most recent call last):
53:NameError: name 'sessions' is not defined
54:[0.0s]
57:Traceback (most recent call last):
64:NameError: name 'sessions' is not defined
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('cells.py').read()
a='warnings.filterwarnings("ignore", category=stats.SmallSampleWarning)\n'
assert a in s
s=s.replace(a,'warnings.filterwarnings("ignore", message=".*too small.*")\n'); open('cells.py','w').write(s)
d=open('dev.py').read()
d=d.replace("if __name__=='__main__':","""G={'1':['fig1','fig2','fig4bcd','suppfig7','suppfig2c','suppfig6'],'2':['fig3','fig4e','fig4f','suppfig2a','fig4g','fig4h','suppfig2b','methods','positive','suppfig4'],'3':['suppfig3','suppfig8'],'4':['fig3ab','suppfig5','example-history','history']}[sys.argv[1]]
def want(g):
    c=[x[6:] for x in g if x.startswith('claim:')]
    return not c or any(c[0].startswith(p) for p in G)
src=[x for x in src if want(x[1])]
if __name__=='__main__':""").replace("traceback.print_exc()","traceback.print_exc(); sys.exit(1) if not any('claim' in q for q in g) else None")
open('dev.py','w').write(d)
E
time (for i in 1 2 3 4; do timeout 1500 $TMPDIR/v/bin/python -I dev.py $i > dev$i.txt 2>&1 & done; wait); grep -n -E "Error:|Traceback|^\[[0-9]{2,}" dev?.txt; date -u; sed -n '1,330p' dev1.txt
```

```
real	9m34.985s
user	36m24.956s
sys	0m33.921s
dev1.txt:446:[87.9s]
dev2.txt:228:[16.2s]
dev2.txt:264:[35.5s]
dev2.txt:407:[72.6s]
dev2.txt:513:[89.9s]
dev2.txt:532:[73.3s]
dev3.txt:232:[59.1s]
dev3.txt:255:[143.9s]
dev3.txt:280:[122.1s]
dev3.txt:303:[99.1s]
dev4.txt:228:[16.2s]
dev4.txt:291:[394.8s]
dev4.txt:344:[140.9s]
Tue Dec 22 11:48:18 UTC 2026

##### []
crcns:ofc-2/unversioned: 52 sessions, 561 units, read in 6 s
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat dev2.txt | sed -n '195,900p' | cut -c1-260; date -u
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/95d08edb-581d-4f71-bda6-30462120a63e/tool-results/b7j60tybg.txt

Preview (first 2KB):
##### ['finding-fifty-fifty', 'sanity']
N1-040701c trials 65 | OdorCategory [nan] | RewardProb [0.5] | Correct 0 | Error 39 | Error with water 20 | all Error in session 44
[0.0s]

##### ['finding-anticipation-period', 'sanity']
N1-040709: paper 0.5 s; files: shortest delay 0.300 s, 5th percentile 0.33, median 0.48, 95th 0.61; share of rewards before the paper's time 0.60
N49-050719: paper 1.3 s; files: shortest delay 0.997 s, 5th percentile 1.05, median 1.31, 95th 1.58; share of rewards before the paper's time 0.49
Start of the reward delays by session (s: sessions): {0.3: 22, 0.7: 1, 1.0: 29} ; Methods: 0.3 s in 'a few sessions'
[0.0s]

##### ['sanity']
Primary: 17697 judged trials of the six mixtures and first odour pair, 17690 used (7 have no valid window); the rat left early on 211 (103 of 2600 error trials); 15 units never fire in the window
Units whose OP over all stimuli cannot be computed (no correct or no error trial): 0
Error trials per unit's session, all stimuli: {'min': 5.0, '50%': 48.0, 'max': 146.0}
[1.4s]

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '195,700p' dev3.txt | cut -c1-330; sed -n '225,700p' dev4.txt | cut -c1-330
```

```
##### ['finding-fifty-fifty', 'sanity']
N1-040701c trials 65 | OdorCategory [nan] | RewardProb [0.5] | Correct 0 | Error 39 | Error with water 20 | all Error in session 44
[0.0s]

##### ['finding-anticipation-period', 'sanity']
N1-040709: paper 0.5 s; files: shortest delay 0.300 s, 5th percentile 0.33, median 0.48, 95th 0.61; share of rewards before the paper's time 0.60
N49-050719: paper 1.3 s; files: shortest delay 0.997 s, 5th percentile 1.05, median 1.31, 95th 1.58; share of rewards before the paper's time 0.49
Start of the reward delays by session (s: sessions): {0.3: 22, 0.7: 1, 1.0: 29} ; Methods: 0.3 s in 'a few sessions'
[0.0s]

##### ['sanity']
Primary: 17697 judged trials of the six mixtures and first odour pair, 17690 used (7 have no valid window); the rat left early on 211 (103 of 2600 error trials); 15 units never fire in the window
Units whose OP over all stimuli cannot be computed (no correct or no error trial): 0
Error trials per unit's session, all stimuli: {'min': 5.0, '50%': 48.0, 'max': 146.0}
[1.4s]

##### ['claim:suppfig3c-concordant-sides']
              reading      kind  seed +  >5 errors  and selective  and both  same sign  fraction  r (a)  r2 (a)  P (a)  r (b)  r2 (b)  P (b)
              primary criterion       0        308            102        18         11     0.611  0.312   0.097  0.208  0.178   0.032  0.074
              primary criterion    1000        308            101        16         11     0.688  0.468   0.219  0.067  0.199   0.040  0.046
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '330,700p' dev1.txt | cut -c1-300; cat > prof.py <<'E'
exec(open('base.py').read())
import cProfile,pstats
T=ofc2.rate_tables(S)
t0=time.time(); o=ofc2.preference(T,A,np.random.default_rng(1)); print('pref',time.time()-t0)
s='N48-050331'; t,r,n=T[s]; g=t.correct.to_numpy(); rng=np.random.default_rng(1); rk=stats.rankdata(r,axis=1)
L=np.tile(g,(200,1)); 
for d in (bool,float,np.float32):
    X=L.astype(d); t0=time.time()
    for i in range(50): rng.permuted(X,axis=1)
    t1=time.time()
    for i in range(50): X@rk[0]
    print(d,t1-t0,time.time()-t1)
x,ok=ofc2.design(S[s],t); y=r[0][ok];x=x[ok]
for f in (lambda:ofc2.design(S[s],t),lambda:ofc2.coefficients(x,y,rng),lambda:ofc2.history_gain(x,y,rng),lambda:ofc2.history_gain(x,y,rng,how='swap')):
    t0=time.time(); f(); print(time.time()-t0)
E
$TMPDIR/v/bin/python -I prof.py
```

```
[3.2s]

##### ['claim:fig2ef-tuning-curves']
            reading      kind  trials norm           group   n     0    32    44    56    68   100  smallest gap  pattern
            primary criterion     all  max   more on error 105 0.531 0.782 0.908 0.779 0.767 0.591        -0.003    False
            primary criterion     all  max more on correct  61 0.811 0.614 0.560 0.541 0.678 0.766         0.054     True
            primary criterion correct  max   more on error 105 0.561 0.699 0.780 0.760 0.762 0.629        -0.002    False
            primary criterion correct  max more on correct  61 0.785 0.649 0.587 0.566 0.697 0.747         0.062     True
            primary criterion     all mean   more on error 105 0.708 1.104 1.400 1.104 1.079 0.830         0.000     True
            primary criterion     all mean more on correct  61 1.229 0.876 0.870 0.787 0.961 1.103         0.006     True
        full window criterion     all  max   more on error 105 0.528 0.777 0.903 0.790 0.770 0.593         0.013     True
        full window criterion     all  max more on correct  59 0.799 0.602 0.571 0.556 0.697 0.779         0.031     True
        stayed only criterion     all  max   more on error 103 0.537 0.782 0.900 0.796 0.760 0.591         0.014     True
        stayed only criterion     all  max more on correct  55 0.798 0.595 0.578 0.557 0.696 0.766         0.018     True
   both odour pairs     paper     all  max   more on error 103 0.565 0.790 0.892 0.817 0.794 0.643         0.024     True
   both odour pairs     paper     all  max more on correct  60 0.797 0.647 0.624 0.580 0.688 0.767         0.023     True
   programmed start   variant     all  max   more on error 110 0.530 0.772 0.905 0.788 0.765 0.598         0.017     True
   programmed start   variant     all  max more on correct  60 0.808 0.609 0.563 0.541 0.682 0.768         0.046     True
0.4 s, cut at water   variant     all  max   more on error 113 0.546 0.766 0.931 0.804 0.778 0.590         0.026     True
0.4
[... 106 more lines not kept]
```

**Agent**

The regressions and models work, and most outcomes are clear. I'm reading the rest of the population results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '232,330p' dev2.txt | cut -c1-230
```

```
primary criterion    317         0        19        10  0.060  0.032   False   False
          one-sided P criterion    317         0        30        16  0.095  0.050   False   False
          full window criterion    317         0        19         9  0.060  0.028   False   False
          stayed only criterion    317         0        24         9  0.076  0.028   False   False
     both odour pairs     paper    317         0        17        11  0.054  0.035   False   False
     programmed start   variant    317         0        24        10  0.076  0.032   False   False
  0.4 s, cut at water   variant    317         0        28        11  0.088  0.035   False   False
0.4 s, cut, one-sided   variant    317         0        45        19  0.142  0.060    True    True
   errors with a side   variant    317         0        20         7  0.063  0.022   False   False
      no merged units   variant    312         0        18        10  0.058  0.032   False   False
primary, (negative, positive) under the five seeds: [(19, 10), (21, 11), (21, 12), (24, 12), (22, 11)]
one-sided P, (negative, positive) under the five seeds: [(30, 16), (31, 17), (31, 19), (34, 18), (31, 17)]
Primary by rat (negative, positive, units): {'N1': (10, 3, 170), 'N48': (4, 2, 38), 'N49': (5, 5, 109)}
Paper: 46 and 21 (or 22) of 317, 0.145 and 0.066 (0.069)
[6.8s]

##### ['claim:fig3f-selectivity-6832']
              reading      kind  units  no index  negative  positive  f neg  f pos  neg ok  pos ok
              primary criterion    561         0        60        34  0.107  0.061   False   False
          one-sided P criterion    561         0        72        46  0.128  0.082   False    True
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '331,480p' dev2.txt | cut -c1-260
```

```
five bins of the panel: n [62, 168, 82, 39, 8], accuracy [98, 93, 79, 82, 50], last 50 +/- 18, 50% within 2 s.e. True, falls True, outside the bins 27
   the same, outer bins open: n [84, 168, 82, 39, 13], accuracy [98, 93, 79, 82, 46], last 46 +/- 14, 50% within 2 s.e. True, falls True, outside the bins 0
programmed start: rank correlation of rate with outcome -0.28, P = 3e-08
   five bins of the panel: n [62, 168, 82, 39, 8], accuracy [98, 93, 79, 82, 50], last 50 +/- 18, 50% within 2 s.e. True, falls True, outside the bins 27
   the same, outer bins open: n [84, 168, 82, 39, 13], accuracy [98, 93, 79, 82, 46], last 46 +/- 14, 50% within 2 s.e. True, falls True, outside the bins 0
0.4 s, cut at water: rank correlation of rate with outcome -0.31, P = 4e-10
   five bins of the panel: n [118, 134, 84, 20, 11], accuracy [98, 93, 81, 65, 45], last 45 +/- 15, 50% within 2 s.e. True, falls True, outside the bins 19
   the same, outer bins open: n [132, 134, 84, 20, 16], accuracy [98, 93, 81, 65, 44], last 44 +/- 12, 50% within 2 s.e. True, falls True, outside the bins 0
errors with a side: rank correlation of rate with outcome -0.28, P = 2e-08
   five bins of the panel: n [61, 168, 82, 38, 8], accuracy [100, 93, 79, 84, 50], last 50 +/- 18, 50% within 2 s.e. True, falls True, outside the bins 27
   the same, outer bins open: n [83, 168, 82, 38, 13], accuracy [99, 93, 79, 84, 46], last 46 +/- 14, 50% within 2 s.e. True, falls True, outside the bins 0
[0.0s]

##### ['claim:suppfig2a-example-beyond-stimulus']
            reading      kind median over at the median  low-high 32  low-high 44  low-high 56  low-high 68  all four
            primary criterion         all          drop         13.6         21.3         23.9         10.0      True
            primary criterion         all           low         14.4         15.9         18.3         10.0      True
            primary criterion         all          high          8.1         18.2         20.3          5.6      True
 
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '481,640p' dev2.txt | cut -c1-260
```

```
##### ['claim:methods-top-rates-chance']
              reading      kind  seed +   ties   n  (a) 50% in interval  (b) in chance range  (c) not below 50%  median trials  min   max  mean accuracy
              primary criterion       0    all 100                0.520                0.520              0.990           23.0  5.0 500.0         69.332
              primary criterion       0 random 100                0.620                0.620              0.990           18.5  5.0  27.0         66.596
              primary criterion    1000    all 103                0.515                0.515              0.990           23.0  5.0 500.0         70.128
              primary criterion    1000 random 103                0.612                0.612              0.990           18.0  5.0  27.0         68.337
              primary criterion    2000    all  99                0.525                0.525              0.990           23.0  5.0 500.0         69.187
              primary criterion    2000 random  99                0.667                0.667              0.990           18.0  5.0  27.0         66.601
              primary criterion    3000    all 100                0.510                0.510              0.990           23.0  5.0 500.0         69.648
              primary criterion    3000 random 100                0.650                0.650              0.990           18.5  5.0  27.0         66.417
              primary criterion    4000    all 104                0.510                0.510              0.990           23.0  5.0 500.0         69.897
              primary criterion    4000 random 104                0.644                0.644              0.990           18.0  5.0  27.0         66.995
          one-sided P criterion       0    all 116                0.483                0.483              0.991           23.0  5.0 500.0         70.722
          one-sided P criterion       0 random 116                0.647                0.647              0.991           1
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/kepecs-2008 && python3 - <<'E'
import os
p='ofc2.py'; s=open(p).read()
a="    labels = np.tile(group, (n_shuffles, 1))\n"; assert a in s
s=s.replace(a,"    labels = np.tile(group.astype(float), (n_shuffles, 1))\n"); open(p,'w').write(s)
p=os.environ['TMPDIR']+'/w/cells.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('acc = 100 * f.ok.groupby((f.v * 10).astype(int)).mean()','acc = 100 * f.ok.groupby(np.minimum((f.v * 10).astype(int), 5)).mean()  # few trials lie above 0.6')
r('accuracy never falls with confidence {bool((np.diff(acc) >= 0).all())}','accuracy rises with confidence {bool((np.diff(acc) > 0).all())}')
r('by tenths of the balance of evidence:','by tenths of the balance of evidence, the last from 0.5 up:')
r('show([concordance(r, k)[0] for r in READINGS for k in (SEED_STEPS if r in ("primary", "one-sided P") else (0,))])','show([concordance(r, k)[0] for r in READINGS for k in (SEED_STEPS if READINGS[r][0] == "criterion" else (0,))])')
r("""error labels {errors}: {n} (paper 310)")
''', 'sanity')""","""error labels {errors}: {n} (paper 310)")
''', 'sanity', 'finding-unit-count')""")
r("""of {len(span)}")
''', 'sanity')""","""of {len(span)}")
''', 'sanity', 'finding-missing-task')""")
open(p,'w').write(s)
E
cd $TMPDIR/w; date -u; (time timeout 900 $TMPDIR/v/bin/python -I dev.py 3 > dev3b.txt 2>&1); grep -n "^\[" dev3b.txt | tail -5; sed -n '/suppfig3c/,/^\[/p' dev3b.txt | cut -c1-190
sed -n '/primary by/p' dev3b.txt
```

```
Tue Dec 22 11:49:17 UTC 2026

real	1m11.278s
user	1m6.447s
sys	0m0.352s
209:[0.6s]
240:[18.9s]
263:[14.4s]
288:[13.7s]
311:[12.9s]
##### ['claim:suppfig3c-concordant-sides']
              reading      kind  seed +  >5 errors  and selective  and both  same sign  fraction  r (a)  r2 (a)  P (a)  r (b)  r2 (b)  P (b)
              primary criterion       0        308            102        18         11     0.611  0.312   0.097  0.208  0.178   0.032  0.074
              primary criterion    1000        308            101        16         11     0.688  0.468   0.219  0.067  0.199   0.040  0.046
              primary criterion    2000        308            106        18         13     0.722  0.479   0.230  0.044  0.195   0.038  0.045
              primary criterion    3000        308            101        15         10     0.667  0.389   0.152  0.151  0.186   0.035  0.062
              primary criterion    4000        308            101        16         12     0.750  0.556   0.309  0.025  0.195   0.038  0.050
          one-sided P criterion       0        308            119        25         14     0.560  0.253   0.064  0.223  0.130   0.017  0.159
          one-sided P criterion    1000        308            122        26         14     0.538  0.231   0.053  0.257  0.131   0.017  0.149
          one-sided P criterion    2000        308            122        26         15     0.577  0.237   0.056  0.244  0.121   0.015  0.184
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/outcomes.py <<'PYEOF'
D_PAIR = ("Only the first odour pair (OdorPairID 1) is used. The paper describes one binary mixture (Methods, Behavioural task, \"a binary mixture of two pure odorants, caproic acid and 1-hexanol\"); "
          "the files hold a second pair in 30 sessions, and only with one pair does the count of units with more than 5 error trials for each 68/32 mixture (308) come near the paper's 310. Both pairs together are run as a reading.")
D_ERR = ("The Error label is used as filed, although 244 error trials have no choice side and 150 of them were rewarded on the correct side; the paper's count of 310 is met only with them. Leaving them out is run as a variant.")
D_WIN = ("The first possible reward is the shortest delay above zero of a rewarded trial, as the criterion says. Single early trials set it in some sessions (0.18 s in N1-040708, 0.41 s in N48-050325). The start of the programmed delays, and 0.4 s cut on each trial at its own water, are run as variants.")
D_WINA = ("Assumed that the anticipation period ends at the session's shortest reward delay, as the criterion takes it. The paper does not say how the period was obtained, and its legends give 0.5 s and 1.3 s for two sessions whose shortest delays are 0.3 s and 1.0 s, so its windows may have been longer.")
NEURAL = [D_PAIR, D_ERR, D_WIN]
Q_WIN = " The open question for the authors is how the anticipation period of a session was set, and whether the permutation test was one-sided."
SEEDS5 = " under the five seeds"
# claim: dict(o outcome, b blocked_by, n notes, m measured, d deviations, a assumed, s seed_sensitive)
O = {}
def out(c, o, n, m=None, d=(), a=False, s=False, b=None):
    O[c] = dict(o=o, n=" ".join(n.split()), m=m, d=list(d), a=a, s=s, b=b)

out("fig1c-psychometric", "reproduced", """In 21 of the 29 sessions with all six mixtures the share of choices of the left port rises at
every step from 0 to 100% A (7 of rat N1, 5 of N48, 9 of N49). The mean of each rat's sessions rises at every step too (smallest step 1.1% in N1).
The port rewarded above 50% A is the left one in every session, as in the main text and against the Methods. With both odour pairs 20 sessions rise at every step, and 23 without the error trials that lack a choice side.""",
    d=[D_PAIR, D_ERR + " Their side is taken as the one the label implies.", "OdorRatio is taken as % A; the files do not say which odour it counts."])
out("fig1d-accuracy-by-difficulty", "reproduced", """The mean over the three rats is 97.2, 77.9, 62.0, 70.4, 86.5 and 97.6% at 0, 32, 44, 56, 68 and 100% A
(trials pooled in each rat), and it falls at each step toward the boundary on both sides. Averaging sessions, using both odour pairs, or leaving out the error trials without a side gives the same pattern. By eye the panel has 98, 80, 64, 72, 88 and 97%.
In rat N49 alone, accuracy at 44% A is below one half (48.0%).""",
    d=[D_PAIR, D_ERR])
out("fig2bcd-example-neuron", "blocked", """The paper does not name the unit, and no session matches the three printed accuracies (98, 92 and 68%), so the example cannot be identified. The search covered the 14 sessions
with a first reward near 0.3 s and 56/44 mixtures, with the error labels as filed and without the error trials that lack a side. The closest is N1-040708, with 100.0, 92.1 and 68.1%, where two values match and the third is off by 2.
Five of its 21 units have their highest rates at 44 and 56% A and a negative rank correlation with accuracy, and none has the rates of the panel. A unit name from the authors would settle it.""",
    b="metadata_insufficient", d=["Which odour pair is used does not matter here, as sessions of rat N1 have one pair."])
out("fig2ef-difficulty-counts", "partially_reproduced", """Comparing error with correct trials (the Methods' test), 105 of 561 units (0.187) fire more on error trials and 61 (0.109) more on correct trials. The second fraction is within tolerance of 66/563 and the first is
below that of 120/563 (0.192 to 0.234). The first group is the larger under every reading. Difficult against easy trials gives 88 and 54, and on correct trials alone 68 and 49. Two variants of the window put both fractions within tolerance: 110 and 60 with the start of the programmed delays,
and 113 and 64 with 0.4 s cut at each trial's water. The shortfall may therefore come from how the anticipation period is set.""" + Q_WIN,
    m=[0.187, 0.109], a=True, d=[D_WINA, "Assumed, as the criterion does, that the test is the unpaired rank-sum test; the paper names a signed-rank test, which needs pairs."] + NEURAL)
out("fig2ef-tuning-curves", "reproduced", """The group with higher rates on correct trials is lowest at 44 and 56% A under every reading. The group with higher rates on error trials is highest there when spikes are counted over the full window (gap 0.013 of the normalized rate) or only on trials the rat stayed (0.014), and
by a hair with curves divided by their mean. In the primary reading it falls short by 0.003, as the mean at 56% A (0.779) is just below that at 32% A (0.782), with s.e.m. near 0.03. The pattern is the paper's, and the margin at 56% A is small.""",
    a=True, d=["Assumed, as the criterion does, that the groups are selected with the unpaired rank-sum test in place of the signed-rank test the paper names."] + NEURAL)
out("fig3ab-example-neuron", "reproduced", """Unit N1-040709-6.2 fires more on error than on correct trials of both pairs of mixtures: 14.9 against 12.2 spikes/s for 56/44 (38 and 135 trials) and 26.2 against 8.6 for 68/32 (7 and 142). OP over all stimuli is -0.49 with P = 0 of 200 shuffles in every seed.
All readings agree. The first reward in the files is at 0.30 s, where the legend says 0.5 s. Error trials also have the higher rate in the 0.2 s before entry (18.4 against 14.7 spikes/s).""", d=NEURAL)
out("fig3e-selectivity-5644", "partially_reproduced", """Of the 317 units with these mixtures, 19 (0.060) are significantly negative and 10 (0.032) positive, against 46 and 21 or 22 in the paper. With a one-sided P they are 30 (0.095) and 16 (0.050). Neither fraction is within tolerance under a reading of the criterion, and negative units
outnumber positive ones under all. The five seeds give 19 to 24 negative and 10 to 12 positive. One combination of variants meets both values, 45 and 19 units (0.142 and 0.060), with 0.4 s cut at each trial's water and a one-sided P.""" + Q_WIN,
    m=[0.060, 0.032], a=True, d=[D_WINA] + NEURAL)
out("fig3f-selectivity-6832", "partially_reproduced", """Of 561 units, 60 (0.107) are significantly negative and 34 (0.061) positive with a two-sided P, both below the paper's 86 and 50 of 563. With a one-sided P they are 72 (0.128) and 46 (0.082), and the positive fraction is within tolerance. Under the one-sided reading the five seeds give
72 to 80 negative and 46 to 50 positive; one seed (+3000, 80 and 47) would put both within tolerance. With 0.4 s cut at each trial's water and a one-sided P the counts are 85 and 48, close to the paper's.""" + Q_WIN,
    m=[0.128, 0.082], a=True, s=True, d=[D_WINA] + NEURAL)
out("fig3cd-larger-difference-easier", "reproduced", """The mean of error minus correct is larger for 68/32 (0.50 of the unit's maximum, 60 units) than for 56/44 (0.43, 19 units), and also with rates divided by their mean (0.73 against 0.63). The direction holds in every reading, variant and seed. The difference is about its standard error in the primary reading
(0.071, s.e. 0.066), so this comparison alone is weak evidence; suppfig3d-easier-stronger is the within-unit test.""", d=NEURAL)
out("fig4bcd-confidence-model", "reproduced", """In the simulation the share of A choices rises from 2.5% at 20% A to 97.5% at 80% A. Uncertainty on correct trials falls with distance from 50% (0.494 at 44% A to 0.191 at 20%), is higher on error trials at every mixture, and the gap grows with distance (0.106 to 0.563). Accuracy falls over bins of uncertainty
from 98.0 to 52.5%. All five seeds agree.""", d=["200,000 trials per mixture and eleven mixtures from 20 to 80% A, standard choices."])
out("suppfig7-model-robust", "reproduced", """For total noise 0.1, 0.5 and 1, and with the noise split equally, all on the stimulus or all on the boundary, the mean distance on correct trials rises with distance from 50% A, is higher than on error trials, and the gap grows. The three splits give the same means within simulation error
(largest difference 3.0 standard errors over the 480 comparisons of five seeds, root mean square 0.8 to 1.3). The transform is tested by using the unscaled distance here and tanh in fig4bcd-confidence-model.""", d=["An error mean is used where a mixture has at least 20 errors, a standard floor that left no mixture out."])
out("suppfig2c-model-beyond-stimulus", "reproduced", """Accuracy is lower on trials with high than with low uncertainty at each of the six mixtures, by at least 10.6% with the median over all trials and 4.9% with the median within a stimulus. All five seeds agree.""")
out("suppfig6-race-model", "reproduced", """Over ten bins of the absolute mean stimulus, confidence (the distance between the sums over the threshold) rises on correct trials from 0.128 to 0.376, falls on error trials from 0.112 to 0.046, and the gap grows at every step. Accuracy rises with confidence from 63.8% to near 100%. All five seeds agree.
The calibration as printed falls with the distance, from 1, and gives the pattern upside down.""", d=["At the end of a race the winning sum is set to the threshold, as the Supplementary Information states for the decision time (\"e+ = theta or e- = theta\").", "600,000 trials and ten stimulus bins, standard choices."])
out("fig4e-example-pattern", "reproduced", """All three parts hold for unit N1-040709-6.2. Correct trials: 12.2 spikes/s over 44 and 56% A, 8.6 over 32 and 68% A, 7.3 for pure odours. Error trials are higher at each mixture (29.3, 15.1, 14.8 and 18.3 against 8.7, 11.2, 13.3 and 8.6 spikes/s). The gap is larger at 32 and 68% A. The easy errors are few (5 and 2 trials).
Every reading agrees.""", d=NEURAL)
out("fig4f-example-accuracy", "reproduced", """In the panel's five bins accuracy goes 98, 93, 79, 82 and 50% from the lowest to the highest rates, and rate and outcome are negatively correlated (rank correlation -0.28, P = 3e-8). The highest bin has 8 trials (50 +/- 18%). 27 trials lie outside the panel's bins; with the outer bins open the
highest has 13 trials at 46 +/- 14%. Four and eight bins, and the other readings, agree.""", d=NEURAL)
out("suppfig2a-example-beyond-stimulus", "reproduced", """Accuracy is lower on trials with high than with low spike counts at each of 32, 44, 56 and 68% A under all six ways of splitting at the median. In the first (median over all trials, trials at the median dropped) the differences are 13.6, 21.3, 23.9 and 10.0%. The other readings of the rate agree.""", d=NEURAL)
out("suppfig2b-population-beyond-stimulus", "reproduced", """Over the 100 negative units, accuracy is lower on trials with high counts by 23.1, 15.2, 12.1 and 10.5% at 32, 44, 56 and 68% A, against s.e.m. of 2.8, 3.6, 3.6 and 2.6%. The difference exceeds the s.e.m. at each mixture under all six splits, all readings and all five seeds. The smallest is 4.2 +/- 3.6% at 44% A
when trials at the median count as low. The units were selected for lower rates on correct trials, so part of the difference is expected.""", d=NEURAL)
out("fig4g-negative-count", "partially_reproduced", """100 of 561 units (0.178) are significantly negative with a two-sided P and 116 (0.207) with a one-sided P, against 133 of 563 (0.236, tolerance 0.212 to 0.260). The population is there (P = 4e-28 against a rate of 5%) and smaller than reported. The five seeds give 99 to 104 two-sided and 116 to 121 one-sided;
one seed (+4000, 121) would be within tolerance. With 0.4 s cut at each trial's water and a one-sided P, 127 units (0.226) are negative, within tolerance. The criterion defines only when the claim is reproduced; the outcome follows the protocol's meaning of partly reproduced, an effect that is present but weaker.""" + Q_WIN,
    m=0.178, a=True, s=True, d=[D_WINA] + NEURAL)
out("fig4g-population-pattern", "reproduced", """For the 100 negative units the mean normalized rate on correct trials is higher near the boundary than for pure odours (by 0.107), is lower than on error trials at each mixture (smallest gap 0.157), and the gap is larger for 68/32 than for 56/44 (by 0.093). The three parts hold in every reading and seed, with curves divided by their mean,
and in each rat. The second part is favoured by the selection.""", d=NEURAL)
out("fig4h-accuracy-by-rate", "reproduced", """Over 14 bins of rate, the mean accuracy of the negative units falls from 88.6 to 52.9 +/- 4.6% (rank correlation -0.90, P = 1e-5). The highest bin is near 50% and not below it. The five seeds give 52.4 to 56.1% there. With ten bins, and in every other reading, the result is the same. The panel ends near 60% by eye.""", d=NEURAL)
out("methods-top-rates-chance", "reproduced", """In 99 of 100 negative units the accuracy on the 5% of trials with the highest rates is not significantly below 50% (reading (c)), which is what the paper's argument against an error signal needs. The claim holds under that reading only. The stricter ones, that 50% lies in the interval of the accuracy (a) or the accuracy in the range of chance (b),
hold in 0.52 of units with ties included and 0.62 with ties drawn at random, because in the other units accuracy in these trials is above chance; the mean is 69%. The top 5% has a median of 23 trials (5 to 500, as ties at the cut are many in units with low rates). The five seeds give 0.990 for (c).""", m=0.990,
    d=["The interval is the exact binomial (Clopper-Pearson) one, a standard choice."] + NEURAL)
out("positive-count", "partially_reproduced", """57 of 561 units (0.102) are significantly positive with a two-sided P and 76 (0.135) with a one-sided P, against 105 of 563 (0.187, tolerance 0.168 to 0.206). The population is there (P = 5e-7 against a rate of 5%) and clearly smaller than reported. The five seeds give 57 to 59 two-sided and 69 to 76 one-sided. No variant reaches the tolerance;
the most is 78 (0.139). The criterion defines only when the claim is reproduced; the outcome follows the protocol's meaning of partly reproduced, an effect that is present but weaker.""", m=0.102, d=NEURAL)
out("suppfig4a-example-positive-neuron", "reproduced", """Unit N49-050719-2.3 fires more on correct than on error trials for 56/44 (4.8 against 4.0 spikes/s) and 68/32 (5.5 against 2.6), and OP over all stimuli is 0.22 (P at most 0.005 in the five seeds). Over the whole period up to the first reward OP is 0.35. The first reward in the files is at 1.00 s, where the legend says 1.3 s.""", d=NEURAL)
out("suppfig4c-positive-pattern", "reproduced", """For the 57 positive units the mean normalized rate on correct trials is lower near the boundary than for pure odours (by 0.187), is higher than on error trials at each mixture (smallest gap 0.145), and the gap is larger for 68/32 (by 0.132). The three parts hold in every reading and seed. By rat, one mixture misses the second part in N48 (by 0.021, 17 units).""", d=NEURAL)
out("suppfig4d-positive-accuracy", "reproduced", """Over 14 bins of rate, the mean accuracy of the positive units rises from 70.3 to 95.4% (rank correlation 0.96). The correlation is 0.85 to 0.96 over the five seeds, with P below 0.001, and all readings agree. The panel rises from about 77 to 95% by eye.""", d=NEURAL)
out("suppfig3c-concordant-sides", "partially_reproduced", """308 units have more than 5 error trials for each mixture (paper 310), 102 of them are selective over all stimuli (116) and 18 for both mixtures (19). 11 of the 18 (0.61) have the same sign, and r2 is 0.10 (r = 0.31, P = 0.21), against 0.85 and 0.66. Over the 102 units r is 0.18 (P = 0.07). With only trials on which the rat stayed, 13 of 18 (0.72) have the same sign
and r is 0.52 (r2 0.27, P = 0.027), which meets the criterion's rule for partly reproduced, as it does under each of the five seeds. Under the five seeds the primary reading gives 0.61 to 0.75 and r2 0.10 to 0.31. Most units agree in sign, and the agreement is weaker than reported. The group is small and changes with the permutation test. The question for the authors is which units the printed r2 of 0.66 is over.""",
    m=[0.61, 0.10], d=NEURAL)
out("suppfig3d-easier-stronger", "reproduced", """317 units have 56/44 trials (paper 317), 85 of them are selective over all stimuli (131) and 12 for both pairs of mixtures (23). In 11 of the 12 (0.917) selectivity is stronger for the easier pair (P = 0.003 against one half). The five seeds give 0.90 to 0.92, from 10 to 12 units, and the one-sided test 18 of 19. The fraction matches; the group is half the paper's size.""", m=0.917, d=NEURAL)
out("suppfig8-difficulty-outcome-correlation", "reproduced", """Over all 561 units the correlation of the two indices is positive, r = 0.39 (Spearman 0.33, P = 4e-22), and not 0.75. Over the 42 units significant for both it is 0.80 (Spearman 0.82), within tolerance, and 0.74 over the 59 significant with a one-sided P. The claim is met by reading (b), for which the selection by significance raises the value. As a statement about the
entire population without preselection, 0.75 is not recovered; the paper's own panel gives about 0.44 by the claims file. With outcome labels shuffled the correlation is -0.10 on average (-0.20 to 0.03), so the shared trials do not produce it. The five seeds give 0.80 to 0.85 (two-sided) and 0.73 to 0.82 (one-sided) for (b), and each has a reading within tolerance.""", m=0.801, d=NEURAL)
out("suppfig8-selectivity-counts", "not_reproduced", """42 units (0.075) are significant for both indices, 75 (0.134) for outcome alone, 73 (0.130) for difficulty alone and 371 (0.661) for neither, against 0.147, 0.151, 0.187 and 0.515. None is within tolerance. With a one-sided P they are 59, 92, 84 and 326, and one is. No reading or seed puts two within tolerance. Fewer units are selective here than in the paper, as for the other counts;
with 0.4 s cut at each trial's water and a one-sided P they are 67, 98, 88 and 308, nearer the paper's 83, 85, 105 and 290.""" + Q_WIN, m=[0.075, 0.134, 0.130, 0.661], a=True, d=[D_WINA] + NEURAL)
REG = ["The constant, side (coded -0.5 and 0.5) and difficulty scale are standard choices that do not change a test.", "A 50/50 trial (one session) counts as an outcome of 1 when it was rewarded."]
out("suppfig5a-example-history", "partially_reproduced", """For unit N1-040709-6.2 the current outcome has the largest outcome coefficients on both sides, 7.2 and 5.0 spikes/s, both significant (5.4 and 7.0 in the panel by eye). The previous outcome has much smaller ones, 0.97 and 1.51, of which only the right is significant (1.5 and 1.1 in the panel). Outcomes two trials back are significant (2.4 and 2.2), which the paper does not find;
those three back are not. The result is the same in all five seeds, and no coding of the variables gives the paper's full pattern.""", d=REG + NEURAL)
out("example-history-model-comparison", "reproduced", """Leaving out the outcomes of the past three trials raises the mean squared error by 2.0%, which the permutation test does not find significant (P = 0.25 to 0.29 over the five seeds). No reading of the coding, the error measure or the permutation finds it significant (smallest P 0.10).""", d=REG + NEURAL)
out("suppfig5b-history-counts", "partially_reproduced", """Of the 100 negative units, 98% have a significant coefficient for the current outcome (paper 91%), 40% for the previous one (paper 53%), on at least one side, and 3% at all three past lags (paper 3%). The first and last are within tolerance and the second is below it (0.473 to 0.579) under every reading. The five seeds give 0.96 to 0.98, 0.37 to 0.40 and 0.03 to 0.04.""", m=[0.980, 0.400, 0.030], d=REG + NEURAL)
out("suppfig5b-history-weights", "reproduced", """In absolute value, significant coefficients for past outcomes average 0.64 of those for the current outcome at lag 1 and 0.61 over lags 1 to 3, just above the tolerance (0.4 to 0.6). They are within it with difficulty coded as the accuracy of the stimulus (0.598), with a one-sided selection (0.599) and with the other two ways of treating early exits (0.58 to 0.60). The match is close to the
edge of the tolerance. The five seeds give 0.585 to 0.612 over lags 1 to 3 in the primary coding. Signed coefficients give 0.12 at lag 1 and 0.23 over lags 1 to 3, as some significant past coefficients are negative, so past outcomes do not push the rates of all units the same way.""", m=0.598, d=REG + NEURAL)
out("history-model-comparison", "partially_reproduced", """Past outcomes lower the mean squared error by 2.6% on average, below 3% as in the paper, and significantly in 17 of 100 units (0.17, against 12 of 116, 0.103). The fraction is above the tolerance (0.086 to 0.120) in every reading but one, and there it is below (0.080, outcomes coded 1 and -1). The 102 units of group (b) give 0.19. Swapping errors between models gives 0.21,
and absolute errors 0.15 with a mean reduction of 0.9%. The five seeds give 0.16 to 0.19. The questions for the authors are which 116 neurons were compared, how the test was permuted and how the outcomes were coded.""", m=0.170, d=REG + NEURAL)
MISSING = """The dataset holds only the recording task. It has no 95/5, 80/20, 53/47 or 51/49 mixtures, and its reward delays end near 0.6 s in rat N1 and 1.1 to 1.7 s in the others, where the reinitiation task has 2 to 8 s. The behaviour of the four rats is not described on the dataset's page or in its documentation, and the paper names no other archive."""
out("fig5c-reinitiation-pattern", "blocked", MISSING, b="data_missing")
out("reinitiation-task-accuracy", "blocked", MISSING, b="data_missing")

F = [
 dict(kind="metadata_error", severity="critical", output="finding-error-labels", statement="244 of the 3451 trials marked Error have no choice side (ChoiceDir is empty, and so are LeftError and RightError). In 150 of them the water valve of the correct side opened, 143 at a delay usual for correct trials, so these are rewarded correct choices labelled as errors. 141 of the 150 are in rat N1, 15% of its error trials. Nothing in the files or the description marks them. The other 94 cannot be classed. The paper's own count of 310 neurons with enough error trials is met only with these trials counted as errors (308, against 278 without), so its analysis probably included them."),
 dict(kind="other", about="data", severity="critical", output="finding-merged-units", statement="Some units hold the spikes of other units of the same session, so the units are not all distinct neurons. N48/050331 Sc1_3 is exactly Sc1_1 and Sc1_2 together (16109 spikes). All spikes of N1/040704 Sc6_3 and Sc6_4 are in Sc6_1, all of N1/040702 Sc6_3 and 70% of Sc6_4 are in Sc6_1, and all of N1/040702 Sc6_5 are in Sc6_2. N1/040706 Sc4_1 and Sc5_1, on two tetrodes, share 78% of their spikes. Nothing in the files says so. Leaving out the five larger units changes no outcome here."),
 dict(kind="metadata_insufficient", severity="major", output="finding-odour-pairs", statement="30 of the 52 sessions, all of rats N48 and N49, contain trials with a second odour pair (OdorPairID 2, 3677 trials). Neither the description nor the paper mentions it, and OdorRatio uses the same values for both. In N48/050331 the second pair is 19% correct at 56% where the first is 80%. An analysis by OdorRatio alone mixes the two. The odours of neither pair are named."),
 dict(kind="metadata_insufficient", severity="major", output="finding-reward-withheld", statement="In 27 sessions RewardProb is below 1 for some stimuli (0.5 to 0.91), and correct choices of those stimuli went without water at that rate, mostly for pure odours. The description does not explain the variable, and the paper calls the reward contingencies deterministic."),
 dict(kind="format_error", severity="minor", output="finding-valve-times", statement="Single wrong times. In 13 sessions WaterValveOn lies before the WaterPokeIn it should follow, in six of them by more than 3000 s; N48/050325 has 31 such trials, all after row 271, so its choice port entries are unreliable from there. In 5 sessions one TrialStart is out of order, by 36 to 461 s."),
 dict(kind="metadata_error", severity="major", output="finding-fifty-fifty", statement="Session N1/040701c has 65 trials of a 50/50 stimulus with no correct side (OdorCategory is empty). All 39 completed ones are marked Error, though 20 were rewarded, and they are 39 of the session's 44 error trials."),
 dict(kind="other", about="data", severity="minor", output="finding-anticipation-period", statement="The reward delays in the files start earlier than the paper says for two named sessions. N1/040709 starts at 0.3 s (0.5 s in the Figure 3 legend) and N49/050719 at 1.0 s (1.3 s in Supplementary Figure 4). All 22 sessions of rat N1 start at 0.3 s, where the Methods say a few sessions did. The paper's values are near the median delays."),
 dict(kind="data_missing", severity="minor", output="finding-unit-count", statement="The dataset has 561 units, two fewer than the paper's 563. The count of units recorded with 56/44 mixtures (317) is the paper's."),
 dict(kind="data_missing", severity="major", output="finding-missing-task", statement="The behaviour of the reinitiation task (Figure 5, four rats) is not in the dataset, so the paper's evidence that rats act on confidence cannot be tested."),
 dict(kind="metadata_insufficient", severity="minor", output="finding-missing-task", statement="The description gives no units or conventions. The values show that TrialStart is in seconds, the other event times are in seconds from TrialStart, spike times are in 0.1 ms on the same clock, port 1 is the left, and OdorRatio above 50 is rewarded there. Which odour OdorRatio counts is not stated."),
 dict(kind="methods_unavailable", statement="Question for the authors. How was the end of the anticipation period set for each session, and did a session with water from 0.3 s use a 0.3 s or a 0.4 s window? The Methods say the period ends at the first possible reward (Figure 2a legend), and the legends of Figure 3 and Supplementary Figure 4 give 0.5 s and 1.3 s for sessions whose first rewards are at 0.3 s and 1.0 s. With the shortest delay, as assumed here, the counts of selective neurons fall short of the paper's; with 0.4 s cut at each trial's water and a one-sided test most are met."),
 dict(kind="methods_unavailable", statement="Question for the authors. Was the 200-fold permutation test one-sided or two-sided? The Methods Summary does not say. A one-sided test gives counts nearer the paper's."),
 dict(kind="methods_unavailable", statement="Question for the authors. In the regression on outcome history, how were difficulty and outcome coded, which 116 neurons were used to compare the full and reduced models, and what was permuted in that comparison? The Methods (Multiple linear regression analysis, paragraphs 2 and 6) do not say."),
 dict(kind="paper_inconsistency", statement="Question for the authors. Which neurons are the r2 of 0.66 (Supplementary Figure 3c) and the CC of 0.75 (Supplementary Figure 8) over? The text gives the second for the entire population, but here all units give 0.39 and the units significant for both indices 0.80, and by the claims file the paper's own panels give about 0.44 and 0.76."),
 dict(kind="paper_inconsistency", statement="The main text rewards the left port for mixtures above 50% A and the Methods for mixtures below. In the files the left port is rewarded for OdorRatio above 50, as the main text has it."),
]
PYEOF
cat > $TMPDIR/w/build.py <<'PYEOF'
import json,yaml,re,textwrap,os,sys
R=''; E=R+'entries/kepecs-2008/'
exec(open('cells.py').read()); exec(open('outcomes.py').read())
claims=yaml.safe_load(open(R+'claims/kepecs-2008.yaml'))['claims']; ids=[c['id'] for c in claims]
assert set(ids)==set(O),(set(ids)^set(O))
lab={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced','blocked':'blocked'}
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
w=lambda t:'\n'.join(textwrap.wrap(t,110,break_long_words=False,break_on_hyphens=False))
def L(o): return lab[o['o']]+(f" ({o['b'].replace('_',' ')})" if o['b'] else '')
NB='reproduce_kepecs_2008.ipynb'
short=lambda c:c['id']
HEADER=f"""# Reproducing Kepecs et al. (2008) from CRCNS ofc-2

Paper. Kepecs A, Uchida N, Zariwala HA, Mainen ZF (2008). Neural correlates, computation and behavioural impact of
decision confidence. Nature 455:227-231. [doi:10.1038/nature07200](https://doi.org/10.1038/nature07200). The claims
file was written from the version of record with its Methods and Supplementary Information. The paper links no code.

Dataset. [CRCNS ofc-2](http://dx.doi.org/10.6080/K0FT8HZ2), single units and trial events of three rats in an odour
categorization task. CRCNS data sets are not versioned, so the version is recorded as `unversioned`; it is the only one
published, and the paper, which is older, cites none. The file read is `ofc-2/live/data.tar.gz`, MD5
`4f22e7604cda563a609669f6a00e4150` (from `checksums.md5`; the first cell computes it again from the stream).

What it holds. The recordings of Figures 1 to 4. The reinitiation task of Figure 5 is not in it.

Random numbers. Each claim's generator is seeded from its name, as the protocol asks, and results that depend on draws
are shown under four more seeds (+1000 to +4000). No outside data are used.

| Claim | Status |
|---|---|
"""+'\n'.join(f"| `{i}` | {'blocked, '+O[i]['b'].replace('_',' ') if O[i]['b'] else 'tested'+(' (simulation)' if c.get('data')=='elsewhere' else '')} |" for i,c in zip(ids,claims))
DATA=w("""The labels, units and times above have problems that a user of the files would not see from the description. The main ones are rewarded choices labelled as errors, units that hold other units' spikes, a second odour pair, and correct choices left unrewarded on purpose. The analysis uses the error labels as filed and the first odour pair, for the reason given under the first check, and shows for the claims on neurons what changes without the doubtful trials and units.""")
from collections import Counter
cnt=Counter(o['o'] for o in O.values())
SUMMARY="## Summary\n\n| Claim | Outcome |\n|---|---|\n"+'\n'.join(f"| `{i}` | {L(O[i])} |" for i in ids)+f"""

{w("The patterns the paper rests on are in the data: negative and positive outcome selective populations, V-shaped curves that differ between correct and error trials, accuracy that falls with the rate of negative units to near 50%, and stronger selectivity for easier mixtures. The counts of selective neurons are mostly lower than reported. Two choices the paper leaves open, the length of the anticipation period and the tails of the permutation test, move the counts toward the paper's, and neither was used to decide an outcome beyond what the criteria allow.")}

{w(FAIL)}

Differences from the paper's method:

- 561 units in place of 563.
- The first odour pair only; the paper does not mention the second.
- The anticipation period ends at the shortest reward delay, as the criteria have it; the paper's legends suggest longer periods.
- A rank-sum test in place of the signed-rank test the paper names, which needs pairs.
- Regressor coding, the neurons and the permutation of the history comparison are open in the paper; the readings are shown.

Found about the dataset:

"""+'\n'.join('- '+f['statement'].split('. ')[0].rstrip('.')+f". (`{f['output']}`)" for f in F if 'output' in f)
cells=[]
def add(k,t,tags=()):
    c={'cell_type':k,'metadata':({'tags':list(tags)} if tags else {}),'id':f'c{len(cells):03d}','source':t.splitlines(True)}
    if k=='code': c|={'outputs':[],'execution_count':None}
    cells.append(c)
byid={c['id']:c for c in claims}
pending=None
for k,tags,t in CELLS:
    if k=='result':
        if t in('HEADER','DATACHECK','SUMMARY'): add('markdown',{'HEADER':HEADER,'DATACHECK':DATA,'SUMMARY':SUMMARY}[t])
        else: add('markdown',w(f"**Result: {L(O[t])}.** "+O[t]['n']))
        continue
    ct=[x[6:] for x in tags if x.startswith('claim:')]
    if ct: add('markdown','\n'.join('> '+l for l in w(f"Claim `{ct[0]}`: {byid[ct[0]]['statement']} ({byid[ct[0]]['source']})").splitlines()))
    add(k,t,tags)
json.dump({'cells':cells,'metadata':{'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}},'nbformat':4,'nbformat_minor':5},open(E+NB,'w'),indent=1,ensure_ascii=False)
if not os.path.exists(E+'entry.yaml') or True:
    old=open(E+'entry.yaml').read() if os.path.exists(E+'entry.yaml') else ''
    py=re.search(r'^python:.*$',old,re.M)
    mins=os.environ.get('MINS','8')
    d=dict(schema_version=1,name='kepecs-2008',type='reproduction',title='Decision confidence in rat orbitofrontal cortex (Kepecs et al. 2008)',
     description="Tests the findings of Kepecs, Uchida, Zariwala and Mainen (2008) on CRCNS ofc-2, which holds 561 single units of the orbitofrontal cortex of three rats in an odour mixture categorization task. It measures how firing before the outcome depends on stimulus difficulty and on whether the choice was correct, compares the pattern with the paper's models of decision confidence, and tests the influence of past outcomes. The behaviour of the reinitiation task (Figure 5) is not in the dataset.",
     license='Apache-2.0',notebooks=[dict(path=NB,title='Reproducing Kepecs et al. (2008) from CRCNS ofc-2',runtime_minutes=int(mins))],helpers=['ofc2.py'],
     related=[dict(id='crcns:ofc-2/unversioned',relation='uses_data'),dict(id='doi:10.1038/nature07200',relation='reproduces')])
    if py: d={k:v for a in d.items() for k,v in ([a]+([('python',yaml.safe_load(py[0])['python'])] if a[0]=='license' else []))}
    yaml.safe_dump(d,open(E+'entry.yaml','w'),sort_keys=False,width=100,allow_unicode=True)
open(E+'requirements.in','w').write('aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\nscipy\n')
open(E+'README.md','w').write(f"""# Kepecs, Uchida, Zariwala & Mainen (2008) from CRCNS ofc-2

Tests the findings of [Kepecs et al. (2008)](https://doi.org/10.1038/nature07200) on
[CRCNS ofc-2](http://dx.doi.org/10.6080/K0FT8HZ2), 561 single units of the orbitofrontal cortex of three rats that
categorized odour mixtures. {cnt['reproduced']} claims are reproduced, {cnt['partially_reproduced']} partially, {cnt['not_reproduced']} not, and {cnt['blocked']} are blocked. Four of the reproduced
claims are simulations of the paper's models and use no data.

| Claim | Outcome |
|---|---|
"""+'\n'.join(f"| `{i}` | {L(O[i])} |" for i in ids)+f"""

{w(FAIL)}

Checks that were made: the archive's MD5; counts of sessions, units and trials against the description and the paper;
units and ranges of every time used; the clock shared by spikes and events in each session (selectivity for the side
chosen is largest near the choice); the rewarded side of each mixture; and spike trains shared between units. The
problems found, with the reasons for each outcome and the differences from the paper's method, are in
[`attempts/kepecs-2008-01.yaml`](../../attempts/kepecs-2008-01.yaml).

- `{NB}`: the analysis, about {os.environ.get('MINS','8')} minutes.
- `ofc2.py`: loading the archive as a stream, firing rates before the outcome, the ROC indices with their permutation
  tests, the regression on past outcomes, and the two decision models. Other notebooks on this dataset can import it.
""")
at=dict(schema_version=3,id='kepecs-2008-01',datasets=[dict(archive='crcns',id='ofc-2',version='unversioned',doi='10.6080/K0FT8HZ2',relation='primary')],
 paper='doi:10.1038/nature07200',date='@DATE@',entry='kepecs-2008',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/51044288910')),
 outcomes=[],findings=[])
for i in ids:
    o=O[i]; d=dict(claim=i,outcome=o['o'])
    if o['b']: d['blocked_by']=o['b']
    if i in {t[6:] for _,g,_ in CELLS for t in g if t.startswith('claim:')}: d|=dict(notebook=NB,output='claim:'+i)
    if o['m'] is not None: d['measured']=o['m']
    if o['a']: d['assumed']=True
    if o['s']: d['seed_sensitive']=True
    d['notes']=o['n']
    if o['d']: d['deviations']=o['d']
    at['outcomes'].append(d)
for f in F:
    d=dict(kind=f['kind'],about=f.get('about') or ('paper' if f['kind'] in('methods_unavailable','paper_inconsistency') else 'data'),statement=f['statement'])
    if 'severity' in f: d['severity']=f['severity']
    if 'output' in f: d|=dict(notebook=NB,output=f['output'])
    at['findings'].append(d)
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
open(R+'attempts/kepecs-2008-01.yaml','w').write(yaml.dump(at,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True).replace("'@DATE@'",'2026-12-22'))
txt=json.dumps(cells,ensure_ascii=False)+open(E+'README.md').read()+open(R+'attempts/kepecs-2008-01.yaml').read()+open(E+'ofc2.py').read()
print(cnt, 'emdash','\u2014' in txt,'\u2013' in txt,'rather' in txt.lower())
PYEOF
cd $TMPDIR/w && python3 build.py && cd  && python tools/entry.py lock entries/kepecs-2008 && python tools/entry.py check entries/kepecs-2008; ls attempts | grep kepecs; date -u
```

```
Counter({'reproduced': 23, 'partially_reproduced': 9, 'blocked': 3, 'not_reproduced': 1}) emdash False False False
wrote kepecs-2008/requirements.lock.txt (Python 3.13, with hashes)
error: attempts/kepecs-2008-01.yaml: claim 'fig4bcd-confidence-model' was tested on data in another archive; list them under `inputs`
error: attempts/kepecs-2008-01.yaml: claim 'suppfig7-model-robust' was tested on data in another archive; list them under `inputs`
error: attempts/kepecs-2008-01.yaml: claim 'suppfig2c-model-beyond-stimulus' was tested on data in another archive; list them under `inputs`
error: attempts/kepecs-2008-01.yaml: claim 'suppfig6-race-model' was tested on data in another archive; list them under `inputs`
4 error(s)
kepecs-2008-01.yaml
Tue Dec 22 11:52:33 UTC 2026
```

**Agent**

The checker treats the four simulation claims (`data: elsewhere`) as using outside data. I'll list the paper's model parameters as their input, then do the full run.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('build.py').read()
s=s.replace(" outcomes=[],findings=[])",""" inputs=[dict(what="No data. The equations and parameters of the two decision models that four claims simulate (Methods, Confidence model; Supplementary Information, race model).",source="doi:10.1038/nature07200")],
 outcomes=[],findings=[])""")
open('build.py','w').write(s)
E
python3 build.py && cd  && time python tools/entry.py all entries/kepecs-2008 2>&1 | tail -15; date -u
```

```
Counter({'reproduced': 23, 'partially_reproduced': 9, 'blocked': 3, 'not_reproduced': 1}) emdash False False False
Installed kernelspec registry-kepecs-2008 in executed/kepecs-2008/.venv/share/jupyter/kernels/registry-kepecs-2008
0 error(s)
pass  reproduce_kepecs_2008.ipynb  (337 s)

real	5m49.685s
user	13m37.738s
sys	0m20.216s
Tue Dec 22 11:58:27 UTC 2026
```

**Agent**

It ran cleanly in 5.6 minutes. Next I compare the executed outputs with every number in the conclusions, and look at the figures.

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > ext.py <<'E'
import json,base64
nb=json.load(open('executed/kepecs-2008/reproduce_kepecs_2008.ipynb'))
f=open('ex.txt','w');i=0
for c in nb['cells']:
    if c['cell_type']!='code': 
        s=''.join(c['source'])
        if s.startswith('**Result'): f.write('\n>>> '+s+'\n')
        continue
    f.write('\n#####'+str(c['metadata'].get('tags'))+'\n')
    for o in c['outputs']:
        f.write(''.join(o.get('text',[])))
        d=o.get('data',{})
        if 'image/png' in d: open(f'fig{i}.png','wb').write(base64.b64decode(d['image/png'])); i+=1
        if o['output_type']=='error' or o.get('name')=='stderr': f.write('STDERR/ERROR\n')
print(i)
E
python3 ext.py; grep -c STDERR ex.txt; pip list 2>/dev/null | grep -i pillow; $TMPDIR/v/bin/python - <<'E'
from PIL import Image
ims=[Image.open(f'fig{i}.png').convert('RGB') for i in range(9)]
W=1300;y=0;x=0;h=0;c=Image.new('RGB',(W,1700),'white')
for m in ims:
    if x+m.width>W: x=0;y+=h;h=0
    c.paste(m,(x,y));x+=m.width;h=max(h,m.height)
c.crop((0,0,W,y+h)).save('all.png')
E
norm(){ sed -n "/'claim:/,\$p" $1 | grep -v -E "^\[|^#####|^$|Notebook time"; }
cat dev1.txt dev2.txt dev3b.txt dev4.txt | sort -u > old.txt; grep -v -E "^>>>|^#####|^$" ex.txt | sort -u > new.txt; comm -13 old.txt new.txt | cut -c1-250 | head -120
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/all.png"
}
```

```
10
0
(0.050). Neither fraction is within tolerance under a reading of the criterion, and negative units outnumber
(0.082), and the positive fraction is within tolerance. Under the one-sided reading the five seeds give 72 to
(0.135) with a one-sided P, against 105 of 563 (0.187, tolerance 0.168 to 0.206). The population is there (P =
(0.187) fire more on error trials and 61 (0.109) more on correct trials. The second fraction is within
(131) and 12 for both pairs of mixtures (23). In 11 of the 12 (0.917) selectivity is stronger for the easier
(5 and 2 trials). Every reading agrees.
(P = 4e-28 against a rate of 5%) and smaller than reported. The five seeds give 99 to 104 two-sided and 116 to
(rank correlation 0.96). The correlation is 0.85 to 0.96 over the five seeds, with P below 0.001, and all
+/- 4.6% (rank correlation -0.90, P = 1e-5). The highest bin is near 50% and not below it. The five seeds give
0.027), which meets the criterion's rule for partly reproduced, as it does under each of the five seeds. Under
0.12 at lag 1 and 0.23 over lags 1 to 3, as some significant past coefficients are negative, so past outcomes
0.157), and the gap is larger for 68/32 than for 56/44 (by 0.093). The three parts hold in every reading and
0.33, P = 4e-22), and not 0.75. Over the 42 units significant for both it is 0.80 (Spearman 0.82), within
0.75 is not recovered; the paper's own panel gives about 0.44 by the claims file. With outcome labels shuffled
0.990 for (c).
116 (0.207) with a one-sided P, against 133 of 563 (0.236, tolerance 0.212 to 0.260). The population is there
121 one-sided; one seed (+4000, 121) would be within tolerance. With 0.4 s cut at each trial's water and a
15.2, 12.1 and 10.5% at 32, 44, 56 and 68% A, against s.e.m. of 2.8, 3.6, 3.6 and 2.6%. The difference exceeds
[... 103 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w && python3 - <<'E'
s=open('cells.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('xticks=MIXTURES); ax.legend(frameon=False); plt.show()\n\'\'\', \'claim:fig1c','xticks=MIXTURES); ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1, 1)); plt.show()\n\'\'\', \'claim:fig1c')
r('axes[0].legend(frameon=False, fontsize=7); plt.tight_layout()','axes[1].legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1, 1)); plt.tight_layout()')
r('xlim=(-1, 1), ylim=(-1, 1)); ax.legend(frameon=False, fontsize=7); plt.show()\n\'\'\', \'claim:suppfig3c','xlim=(-1, 1), ylim=(-1, 1)); ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1, 1)); plt.show()\n\'\'\', \'claim:suppfig3c')
r('ylim=(-1, 1)); ax.legend(frameon=False, fontsize=7); plt.show()\nprint("Points','ylim=(-1, 1)); ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(1, 1)); plt.show()\nprint("Points')
r('t = sessions["N1-040630b"]["trials"]\n','''odd = pd.concat([s["trials"][ofc2.unsided(s["trials"]) & (s["trials"].OdorRatio != 50)] for s in sessions.values()])
print("In these trials LeftError or RightError is set in", int(((odd.LeftError == 1) | (odd.RightError == 1)).sum()), "of", len(odd))
t = sessions["N1-040630b"]["trials"]
''')
open('cells.py','w').write(s)
E
MINS=6 python3 build.py && cd  && python tools/entry.py lock entries/kepecs-2008 && python tools/entry.py all entries/kepecs-2008 2>&1 | tail -4 && python tools/entry.py handover entries/kepecs-2008; cp $TMPDIR/w/ex.txt $TMPDIR/w/ex1.txt; cd $TMPDIR/w && python3 ext.py; diff ex1.txt ex.txt; cd  git status --short; python -m pytest -q tests -k "attempt or claims or schema" 2>&1 | tail -3; date -u
```

```
Counter({'reproduced': 23, 'partially_reproduced': 9, 'blocked': 3, 'not_reproduced': 1}) emdash False False False
wrote kepecs-2008/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-kepecs-2008 in executed/kepecs-2008/.venv/share/jupyter/kernels/registry-kepecs-2008
0 error(s)
pass  reproduce_kepecs_2008.ipynb  (342 s)
wrote executed/kepecs-2008/handover
10
113a114
> In these trials LeftError or RightError is set in 0 of 244
1210c1211
< Notebook time so far: 5.5 min
---
> Notebook time so far: 5.6 min
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
[... 8 more lines not kept]
```

**Agent**

The kepecs-2008 attempt is recorded, and the entry's checks pass with 0 errors. The notebook runs from a clean environment in 342 s, and the handover package is built. Of 36 claims, 23 are reproduced, 9 partially reproduced, 1 not reproduced and 3 blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper in brackets) |
|---|---|---|
| fig1c-psychometric | reproduced | 21 of 29 sessions rise at every step |
| fig1d-accuracy-by-difficulty | reproduced | falls at each step toward 50/50 |
| fig2bcd-example-neuron | blocked, metadata_insufficient | no session matches 98/92/68%; closest is 100/92.1/68.1 |
| fig2ef-difficulty-counts | partial, assumed | 0.187 and 0.109 (0.213, 0.117) |
| fig2ef-tuning-curves | reproduced, assumed | small margin at 56% A |
| fig3ab-example-neuron | reproduced | OP -0.49 |
| fig3e-selectivity-5644 | partial, assumed | 0.060 and 0.032 (0.145, 0.066) |
| fig3f-selectivity-6832 | partial, assumed, seed-sensitive | one-sided 0.128 and 0.082 (0.153, 0.089) |
| fig3cd-larger-difference-easier | reproduced | difference is about one standard error |
| fig4bcd, suppfig7, suppfig2c, suppfig6 (models) | reproduced | simulations, no data |
| fig4e, fig4f, suppfig2a (example neuron) | reproduced | |
| suppfig2b-population-beyond-stimulus | reproduced | |
| fig4g-negative-count | partial, assumed, seed-sensitive | 0.178, one-sided 0.207 (0.236) |
| fig4g-population-pattern, fig4h-accuracy-by-rate | reproduced | accuracy falls from 89 to 53% |
| methods-top-rates-chance | reproduced | 0.990, under reading (c) only |
| positive-count | partial | 0.102, one-sided 0.135 (0.187) |
| suppfig4a, suppfig4c, suppfig4d | reproduced | |
| suppfig3c-concordant-sides | partial | 11 of 18, r² 0.10 (16 of 19, 0.66) |
| suppfig3d-easier-stronger | reproduced | 11 of 12 (21 of 23) |
| suppfig8-difficulty-outcome-correlation | reproduced | 0.80 over units significant for both; 0.39 over all units (0.75) |
| suppfig8-selectivity-counts | not reproduced, assumed | none of the four fractions within tolerance |
| suppfig5a-example-history | partial | outcome two trials back is also significant |
| example-history-model-comparison | reproduced | error rises 2.0%, not significant |
| suppfig5b-history-counts | partial | 0.98, 0.40, 0.03 (0.91, 0.53, 0.03) |
| suppfig5b-history-weights | reproduced | 0.598, at the edge of tolerance |
| history-model-comparison | partial | 0.17 (0.103); mean gain 2.6% |
| fig5c, reinitiation-task-accuracy | blocked, data_missing | |

## 2. The dataset, assumptions and questions

**Match to the paper:** there are 561 units (paper 563), and exactly the paper's 317 with 56/44 mixtures.

**Problems found in the data:**
- **Critical:** 244 trials marked `Error` have no choice side, and in 150 of them the correct side's water valve opened. These look like rewarded correct choices with the wrong label.
- **Critical:** some units contain other units' spikes. For example, N48/050331 `Sc1_3` is exactly `Sc1_1` plus `Sc1_2`.
- **Major:**
  - 30 sessions contain an undocumented second odour pair.
  - 27 sessions withhold reward on some correct choices.
  - One session marks every completed 50/50 trial as an error.
  - The reinitiation task is missing.
- **Minor:**
  - Some valve and trial-start times are wrong.
  - Units and conventions are not described.
  - Two units are missing.
  - Reward delays start earlier than the legends say for two sessions.

**Choices and assumptions:**
- I used the first odour pair and the error labels as filed. Only that combination gives a count (308) near the paper's 310 neurons with enough error trials. The alternatives are shown and change no outcome where they were run.
- I assumed the anticipation period ends at the session's shortest reward delay, as the criterion says. A 0.4 s window cut at each trial's water, with a one-sided test, would bring fig3e, fig3f and fig4g within tolerance. It is shown as a variant and decides nothing.
- I assumed an unpaired rank-sum test for Figure 2, as the claims file does.

**Questions for the authors:**
- How was the anticipation period set for each session?
- Was the permutation test one-sided?
- How were the regressors coded, which 116 neurons were compared, and what was permuted?
- Which neurons are the r² of 0.66 and the correlation of 0.75 over?

I asked no reader questions.

## 3. Points where the protocol was unclear

1. Some criteria (fig4g-negative-count, positive-count) define only "reproduced". I used the protocol's general meaning of "partially reproduced" for effects that are present but weaker.
2. It does not say whether variants outside the criterion's readings can decide an outcome. I let them decide nothing.
3. "Trust the data" conflicts with repeating the paper's method when labels look wrong but the paper seems to have used them. I kept the filed labels and ran the other version.
4. The checker requires `inputs` for `data: elsewhere` claims, even for simulations with no data. I listed the paper's model parameters.
5. "Shortest delay" does not say what to do with impossible or stray values. I dropped delays of zero or less and showed a robust version.
6. A finding cell should load only what it needs, but this dataset is a single tar.gz that must be streamed whole (6 s). The finding cells share one load.
7. `seed_sensitive` is not defined for claims judged over several readings. I applied it when the best outcome over the readings changes with the seed.
8. The CRCNS notes assume zip files. I streamed the tar.gz with `tarfile`.

## 4. Runtime and failures

- The work took about 40 minutes, and no claim was blocked for time or size.
- Early development runs failed on a missing SciPy warning class and on trials without a choice side. Both are fixed.
- `pytest` is not installed here, so I did not run the repository's own tests.
- `git status` also lists untracked files such as `.bashrc`, `.mcp.json` and `scripts`, which are not part of this work. The commit should include only `entries/kepecs-2008/` and `attempts/kepecs-2008-01.yaml`.

## End of run

44 turns, 40 minutes, $6.08 at API prices, result: success.
