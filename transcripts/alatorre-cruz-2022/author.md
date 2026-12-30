# alatorre-cruz-2022 · author · run 52562685693

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives entries/fouke-2025; git diff | head -40; wc docs/*.md README.md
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
 "file_path": "claims/alatorre-cruz-2022.yaml"
}
```

```
1	# Claims for Alatorre-Cruz et al. (2022), "Effect of
2	# Obesity on Arithmetic Processing in Preteens With High and Low Math Skills: An Event-Related
3	# Potentials Study", Frontiers in Human Neuroscience, doi:10.3389/fnhum.2022.760234, on
4	# OPENNEURO:ds004019.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
6	# protocol as stated in docs/protocol.md (version pilot-20).
7	#
8	# Text read: the full text as served by PubMed Central (PMC8960456, open access JATS), in
9	# paper/10.3389-fnhum.2022.760234.txt: abstract, introduction, Materials and Methods, Results,
10	# legends, Tables 1 to 4 and Discussion. No PDF was supplied, so the figures were not seen; every
11	# number below is printed in the text or a table. The text cites no supplement.
12	# Code read: none. The paper links no analysis code. The dataset's files were not looked at.
13	#
14	# DATA THE PAPER USED. 62 right-handed preteens aged 9 to 10 years (38 female, 24 male). 29 obese
15	# (above the 95th BMI percentile) and 33 non-obese (5th to 90th). K-means clustering split them
16	# into obese low math skill 14, obese high 15, non-obese low 17, non-obese high 16. Per subject:
17	# age, sex, SES score, BMI, BMI percentile; CAS score (30 three-operand addition and subtraction
18	# problems, given before the EEG); psychometric tests (BRIEF, D-KEFS, CMS, WASI-II, WCST, WRAT-4);
19	# accuracy and response time (RT) in the task; 128-channel EGI HydroCel EEG at 500 Hz.
20	# Task (Experimental Design; Figure 1): blank 100 ms, two-operand problem 300 ms, blank 1200 ms,
[... 897 more lines not kept]
```

```
<persisted-output>
Output too large (41KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1b115b0a-0656-4b3d-a921-910c9e9f6268/tool-results/b1fgjkmq3.txt

Preview (first 2KB):
Tue Dec 29 16:47:09 UTC 2026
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
cat README.md docs/design.md | head -330; cat docs/archives/openneuro.md docs/archives.md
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
[... 461 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 papers/author-notes questions 2>/dev/null| head -60; cat papers/datasets/alatorre-cruz-2022.yaml; ls entries | grep -i alat; cat attempts/fouke-2025-01.yaml; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in
```

```
<persisted-output>
Output too large (42.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1b115b0a-0656-4b3d-a921-910c9e9f6268/tool-results/bk31nvbi2.txt

Preview (first 2KB):
entries/fouke-2025:
total 152
drwxr-xr-x   2 runner runner  4096 Dec 29 16:24 .
drwxr-xr-x 717 runner runner 28672 Dec 29 16:24 ..
-rw-r--r--   1 runner runner  2144 Dec 29 16:24 README.md
-rw-r--r--   1 runner runner   907 Dec 29 16:24 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 29 16:24 omr.py
-rw-r--r--   1 runner runner 79403 Dec 29 16:24 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 29 16:24 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 29 16:24 requirements.lock.txt

paper:
total 68
drwxr-xr-x  2 runner runner  4096 Dec 29 16:47 .
drwxr-xr-x 20 runner runner  4096 Dec 29 16:47 ..
-rw-r--r--  1 runner runner 60998 Dec 29 16:47 10.3389-fnhum.2022.760234.txt
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.3389-fnhum.2022.760234.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR; curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{ snapshot(datasetId: \"ds004019\", tag: \"1.0.0\") { files(recursive: true) { filename size annexed id urls } } dataset(id:\"ds004019\"){snapshots{tag created}} }"}' > $TMPDIR/files.json; python3 - <<'E'
import json,os,collections
d=json.load(open(os.environ['TMPDIR']+'/files.json'))
if d.get('errors'):print(d['errors'])
f=d['data']['snapshot']['files'];print(d['data']['dataset'],len(f),sum(x['size'] for x in f)/1e9)
import re
for x in f:
    if not x['filename'].startswith('sub-') or 'sub-001' in x['filename'] or 'sub-01/' in x['filename']: print(x['filename'],x['size'],x['urls'][:1])
c=collections.Counter(re.sub(r'\d+','N',x['filename']) for x in f);print(*c.items(),sep='\n')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 12,200p paper/10.3389-fnhum.2022.760234.txt | grep -n "" | cut -c1-6000 | sed -n 1,90p | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,urllib.request as u
f={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
g=lambda n:u.urlopen(f[n]['urls'][0]).read().decode()
for n in ['README','CHANGES','dataset_description.json','participants.json','participants.tsv']: print('=====',n);print(g(n))
p='sub-01/eeg/sub-01_task-math_'
for n in ['channels.tsv','coordsystem.json','eeg.json','electrodes.tsv','events.json','events.tsv']: print('=====',n);print(g(p+n)[:1800])
print([round(f[k]['size']/1e6) for k in f if k.endswith('.set')])
E
```

**Agent calls Bash**

```bash
cat papers/datasets/alatorre-cruz-2022.yaml; ls papers/author-notes 2>/dev/null | grep alat; cat entries/fouke-2025/{entry.yaml,README.md,requirements.in}; cat attempts/fouke-2025-01.yaml | head -230; which uv; nproc; free -g | head -2
```

```
===== README
 Introduction

This EEG dataset contains the electrophysiological signal from sixty-two obese and non-obese preteens 
during a delayed-verification math task. The stimuli were designed and administered using E-Prime 
software (Version 2) at Arkansas Children Nutrition Center (ACNC), Little Rock, Arkansas.
The University of Arkansas for Medical Sciences (UAMS) approved the study protocol. This research
was supported by USDA/Agricultural Research Service Project 6026-51000-012-06S.

 Raw data files

The data was acquired with a Geodesic Net Amps 300 system running Netstation 4.5.2 software using 
the 128-channel Geodesic Hydrocell Sensor Net™ (Magstim EGI., Eugene OR, USA).
No operations have been performed on the data.

Participant data

The *Participants.tsv* file contains age, gender, body mass index (BMI), and performance. 


[... 507 more lines not kept]
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnhum.2022.760234
title: 'Effect of Obesity on Arithmetic Processing in Preteens With High and Low Math Skills: An Event-Related
  Potentials Study'
datasets:
- archive: openneuro
  id: ds004019
  relation: primary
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
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 100,500p paper/10.3389-fnhum.2022.760234.txt | grep -v '^$' | grep -n "" > $TMPDIR/p.txt; grep -n "Amplitude and Latency\|Source Analyses\|Correlations Anal\|## Results\|Discussion\|Data Avail" $TMPDIR/p.txt; awk '/## Amplitude and Latency/{f=1} /## Results/{exit} f' $TMPDIR/p.txt; grep -n -A6 "Data Avail" $TMPDIR/p.txt; grep -v '^$' paper/*.txt | grep -n -A3 -i "supplement\|github\|openneuro\|repository" | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/## Results/,/## Discussion/p' $TMPDIR/p.txt | cut -c1-3000 | head -c 28000
```

```
54:## Results
55:## Clustering Analyses Results of Preteens’s Math Skill Level
56:Cluster analysis resulted in identification of four weight by math skill groups: (1) 14 participants with obesity and low math skills, (2) 15 preteens with obesity and high math skills, (3) 17 non-obese preteens with low math skills, and (4) 16 non-obese preteens with high math skills. Significant main effect of weight group [ F (1,58) = 4.37, p = 0.04, Cohen’s d = −0.50] and math skill level [ F (1,58) = 4.96, p = 0.03, Cohen’s d = −0.53] were observed. The non-obese preteens had higher CAS scores than participants with obesity (Obese, M = 18.91; non-obese, M = 21.30), and higher CAS scores were found for preteens with high math skill level than those with lower performance (Low, M = 18.83; high, 21.38). No significant weight group by math skill level interaction in CAS scores was observed (see Figure 3A ).
57:The bar graphs show behavioral performance during addition and subtraction conditions for each subgroup after clustering analyses. In (A) bar graphs show the differences between weight groups and math skill levels in CAS scores, while (B,C) illustrate accuracy and response times (RTs) in math task for addition and subtraction conditions for all subgroups. Both bar graphs show differences between preteens with high and low math skill level in RTs. The preteens with low math skills displayed longer RTs than the high performers in both experimental conditions. Significant p -values were represented as follows: * p < 0.05, ** p < 0.001.
58:The bar graphs show behavioral performance during addition and subtraction conditions for each subgroup after clustering analyses. In (A) bar graphs show the differences between weight groups and math skill levels in CAS scores, while (B,C) illustrate accuracy and response times (RTs) in math task for addition and subtraction conditions for all subgroups. Both bar graphs show differences between preteens with high and low math skill level in RTs. 
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > surv.py <<'E'
import json,os,urllib.request as u,io,pandas as pd,concurrent.futures as cf,hashlib
f={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
def g(s):
    n=[k for k in f if k.startswith(s+'/') and k.endswith('events.tsv')][0]
    b=u.urlopen(f[n]['urls'][0]).read(); return s,pd.read_csv(io.BytesIO(b),sep='\t'),hashlib.md5(b).hexdigest(),b[:80]
subs=sorted({k.split('/')[0] for k in f if k.startswith('sub-')})
print(len(subs))
with cf.ThreadPoolExecutor(8) as e: r=list(e.map(g,subs))
seen={}
for s,d,h,b in r:
    dup=seen.get(h); seen[h]=s
    try:
        print(s,len(d),list(d.columns),'on',d.iloc[0,0],d.iloc[-1,0],'dur',d.duration.unique()[:4],'ACC',d.ACC.value_counts(dropna=False).to_dict(),'RT',d.RT.min(),round(d.RT.mean(),1),d.RT.max(),'RT0',(d.RT==0).sum(),dup or '')
    except Exception as x: print(s,repr(x),b)
E
python3 -c "import pandas" 2>/dev/null || (uv venv -q v && uv pip install -q -p v/bin/python pandas numpy scipy h5py fsspec aiohttp mne statsmodels scikit-learn matplotlib joblib threadpoolctl)
ls v/bin/python && v/bin/python -I surv.py
```

```
v/bin/python
62
sub-01 240 ['onset', 'duration', 'ACC', 'RT'] on 170059 1357103 dur [400] ACC {1: 228, 0: 12} RT 0 708.2 1377 RT0 4 
sub-02 240 ['onset', 'duration', 'ACC', 'RT'] on 294975 1488140 dur [400] ACC {1: 228, 0: 12} RT 0 708.2 1377 RT0 4 
sub-03 240 ['onset', 'duration', 'ACC', 'RT'] on 213885 1398392 dur [400] ACC {1: 187, 0: 53} RT 0 812.4 1639 RT0 3 
sub-04 240 ['onset', 'duration', 'ACC', 'RT'] on 185908 1355867 dur [400] ACC {1: 161, 0: 79} RT 0 598.2 1415 RT0 1 
sub-05 240 ['onset', 'duration', 'ACC', 'RT'] on 176382 1480358 dur [400] ACC {1: 153, 0: 87} RT 0 968.4 1693 RT0 30 
sub-06 239 ['onset', 'duration', 'ACC', 'RT'] on 210204 1499047 dur [400] ACC {1: 133, 0: 106} RT 0 760.9 1661 RT0 1 
sub-07 240 ['onset', 'duration', 'ACC', 'RT'] on 178330 1332708 dur [400] ACC {1: 205, 0: 35} RT 273 732.2 1668 RT0 0 
sub-08 240 ['onset', 'duration', 'ACC', 'RT'] on 179028 1384272 dur [400] ACC {1: 130, 0: 110} RT 0 459.4 1654 RT0 2 
sub-09 240 ['onset', 'duration', 'ACC', 'RT'] on 202498 1400569 dur [400] ACC {1: 162, 0: 78} RT 0 698.3 1610 RT0 5 
sub-10 240 ['onset', 'duration', 'ACC', 'RT'] on 165981 1367805 dur [400] ACC {1: 212, 0: 28} RT 167 848.5 1678 RT0 0 
sub-11 240 ['onset', 'duration', 'ACC', 'RT'] on 234514 316474 dur [400] ACC {1: 148, 0: 92} RT 0 1022.0 1653 RT0 11 
sub-12 240 ['onset', 'duration', 'ACC', 'RT'] on 300197 1664749 dur [400] ACC {1: 211, 0: 29} RT 0 660.3 1672 RT0 5 
sub-13 240 ['onset', 'duration', 'ACC', 'RT'] on 233721 1472230 dur [400] ACC {1: 153, 0: 87} RT 0 830.5 1673 RT0 32 
sub-14 240 ['onset', 'duration', 'ACC', 'RT'] on 167670 1342900 dur [400] ACC {1: 131, 0: 109} RT 0 765.8 1687 RT0 27 
sub-15 240 ['onset', 'duration', 'ACC', 'RT'] on 170768 1511831 dur [400] ACC {1: 189, 0: 51} RT 0 836.8 1665 RT0 15 
sub-16 240 ['onset', 'duration', 'ACC', 'RT'] on 160393 1420976 dur [400] ACC {1: 214, 0: 26} RT 0 731.1 1683 RT0 6 
sub-17 240 ['onset', 'duration', 'ACC', 'RT'] on 297761 1468053 dur [400] ACC {1: 174, 0: 66} RT 0 7
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk -F: '$1>=200' p.txt | grep -n "" | cut -c1-2500 | sed -n '/Source Loc\|Results of ERP\|## Event\|## Amplitude/,$p' | head -60 | cut -c1-2500 > /dev/null
sed -n 200,345p p.txt | cut -c1-1800
cat > peek.py <<'E'
import json,os,fsspec
f={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
for s in ['01','42','46','17']:
    n=f'sub-{s}/eeg/sub-{s}_task-math_eeg.set'
    with fsspec.open(f[n]['urls'][0],block_size=2**16) as h: print(s,f[n]['size'],f[n]['id'],h.read(200))
E
v/bin/python -I peek.py
```

```
200:Number sequencing
01 300350104 MD5E-s300350104--6bbd53a551dc94d5fc6cbcf223d7270c.set b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Mon Dec 13 14:34:08 2021                                        \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00\x10\xfa\xe6\x11\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xca\x02\x00\x00setname\x00'
42 300341896 MD5E-s300341896--ef6922a4dbd7274d4a99e2cf0fdac92e.set b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Dec 14 11:30:53 2021                                        \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00\x00\xda\xe6\x11\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xca\x02\x00\x00setname\x00'
46 225423624 MD5E-s225423624--2c2de5998f837a23729617bd5c2a417c.set b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Dec 14 11:34:36 2021                                        \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00\x80\xb0o\r\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xca\x02\x00\x00setname\x00'
17 300379448 MD5E-s300379448--5433ed599fd4de2d7499be24cdeff6b5.set b'MATLAB 5.0 MAT-file, Platform: PCWIN64, Created on: Tue Dec 14 09:42:29 2021                                        \x00\x00\x00\x00\x00\x00\x00\x00\x00\x01IM\x0e\x00\x00\x00\xb0l\xe7\x11\x06\x00\x00\x00\x08\x00\x00\x00\x02\x00\x00\x00\x00\x00\x00\x00\x05\x00\x00\x00\x08\x00\x00\x00\x01\x00\x00\x00\x01\x00\x00\x00\x01\x00\x03\x00EEG\x00\x05\x00\x04\x00\x11\x00\x00\x00\x01\x00\x00\x00\xca\x02\x00\x00setname\x00'
Shell cwd was reset to
```

**Agent**

The events files carry no addition/subtraction label, and sub-01 and sub-02 have identical behaviour. Next I'm loading one recording whole to see what it holds.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 200,375p p.txt | cut -c1-2500 | grep -v "^2[0-9][0-9]:[0-9.() ]*$" | head -120
cat > one.py <<'E'
import json,os,io,sys,time,urllib.request as u,scipy.io as sio,numpy as np,resource
f={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
for s in sys.argv[1:]:
    t=time.time(); b=u.urlopen(f[f'sub-{s}/eeg/sub-{s}_task-math_eeg.set']['urls'][0]).read(); print(s,'dl',time.time()-t)
    E=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)['EEG']; print('parse',time.time()-t); del b
    for k in E._fieldnames:
        v=getattr(E,k)
        if isinstance(v,np.ndarray): print(k,v.shape,v.dtype, '' if v.size>8 else v)
        elif hasattr(v,'_fieldnames'): print(k,'struct',{q:str(getattr(v,q))[:80] for q in v._fieldnames})
        else: print(k,repr(v)[:300])
    d=E.data; print(d.min(),d.max(),d.std())
    for nm in ['event','urevent','epoch','chanlocs']:
        v=np.atleast_1d(getattr(E,nm)); print(nm,len(v))
        for e in list(v[:4])+list(v[-1:]): print({q:str(getattr(e,q))[:90] for q in e._fieldnames})
    import collections
    print(collections.Counter(str(e.type) for e in np.atleast_1d(E.event)))
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
v/bin/python -I one.py 01
```

```
200:Number sequencing
01 dl 5.778158187866211
parse 6.035760164260864
setname 'br106math'
filename '106.set'
filepath 'C:\\Users\\AlatorrecruzGraciela\\Desktop\\EEG data'
subject (0,) <U1 []
group (0,) <U1 []
condition (0,) <U1 []
session (0,) uint8 []
comments (0,) <U1 []
nbchan 132
trials 1
pnts 558405
srate 500
xmin 0
xmax 1116.808
times (558405,) int32 
data (132, 558405) float32 
icaact (0,) uint8 []
[... 43 more lines not kept]
```

**Agent**

The EEG files embed Net Station events with a cell code per trial (`Op+`, `Op-`, and so on), so the conditions are recoverable after all. Now I'll survey all 62 files.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > survey.py <<'E'
import json,os,io,sys,time,urllib.request as u,scipy.io as sio,numpy as np,pickle,hashlib,concurrent.futures as cf
f={x['filename']:x for x in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
def go(i):
    s=f'{i:02d}'
    k=[n for n in f if n.startswith(f'sub-{s}/') and n.endswith('.set')][0]
    for a in range(4):
        try: b=u.urlopen(f[k]['urls'][0],timeout=120).read(); break
        except Exception as e: print(s,e); time.sleep(3)
    E=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)['EEG']; del b
    d=E.data
    ev=[{q:(v if not hasattr(v,'_fieldnames') else None) for q in e._fieldnames for v in [getattr(e,q)]} for e in E.event]
    info=dict(sub=s,setname=E.setname,filename=E.filename,shape=d.shape,srate=E.srate,ref=E.ref,rt=str(getattr(E.etc,'recordingtime','')),hist=E.history,labels=[c.labels for c in E.chanlocs],
      sd=d.std(1),mn=d.mean(1),mx=np.abs(d).max(1),dsd=np.diff(d[:, ::1],axis=1).std(1),nan=int(np.isnan(d).sum()),md5=hashlib.md5(d.tobytes()).hexdigest(),snip=d[:129,100000:110000:10].copy(),ev=ev)
    return info
if __name__=='__main__':
    t=time.time()
    with cf.ProcessPoolExecutor(4,max_tasks_per_child=8) as e: r=list(e.map(go,range(1,63)))
    pickle.dump(r,open('survey.pkl','wb')); print(time.time()-t)
E
v/bin/python -I survey.py
cat > look.py <<'E'
import pickle,os,numpy as np,collections as C
r=pickle.load(open(os.environ['TMPDIR']+'/survey.pkl','rb'))
for x in r:
    ev=x['ev']; c=C.Counter(e['code'] for e in ev)
    sess=[e for e in ev if e['code']=='SESS']; 
    cells={e['mffkey_cel']:e['label'] for e in ev if e['code']=='CELL'}
    tr=C.Counter((e['mffkey_cel']) for e in ev if e['code']=='TRSP')
    print(x['sub'],x['setname'],x['filename'],x['shape'],x['srate'],x['rt'][:12],[ (s['mffkey_subj'],s['label'][:28]) for s in sess],cells,dict(tr),{k:v for k,v in c.items() if k not in('SESS','CELL','TRSP')},x['md5'][:6],x['labels'][128:])
E
v/bin/python -I look.py
```

```
Exit code 1
134.23980140686035
Traceback (most recent call last):
  File "/tmp/claude-1001/look.py", line 4, in <module>
    ev=x['ev']; c=C.Counter(e['code'] for e in ev)
                  ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/collections/__init__.py", line 614, in __init__
    self.update(iterable, **kwds)
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/collections/__init__.py", line 706, in update
    _count_elements(self, iterable)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
TypeError: unhashable type: 'numpy.ndarray'
```

**Agent**

The full pass over all 62 recordings took 134 s with four processes. From here I'll work from the saved event survey, and develop on a few subjects so each step stays near a minute.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i "s/^import pickle.*/&\nh=lambda v: '' if isinstance(v,np.ndarray) else v/; s/C.Counter(e\['code'\] for e in ev)/C.Counter(h(e['code']) or 'EMPTY' for e in ev)/; s/C.Counter((e\['mffkey_cel'\]) for/C.Counter(h(e['mffkey_cel']) for/; s/{e\['mffkey_cel'\]:e/{h(e['mffkey_cel']):h(e.get('label','')) for e in ev if 0} or {h(e['mffkey_cel']):e/" look.py
v/bin/python -I look.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/look.py", line 6, in <module>
    sess=[e for e in ev if e['code']=='SESS'];
                           ^^^^^^^^^^^^^^^^^
ValueError: The truth value of an empty array is ambiguous. Use `array.size > 0` to check that an array is not empty.
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > look2.py <<'E'
import pickle,os,numpy as np
r=pickle.load(open(os.environ['TMPDIR']+'/survey.pkl','rb'))
h=lambda v: '' if isinstance(v,np.ndarray) else v
for i in (0,1):
    x=r[i]; print(x['sub'])
    for e in x['ev'][5:32]: print(h(e['code']),h(e['type']),h(e['label']),e['begintime'][11:23] if isinstance(e['begintime'],str) else '',round(e['latency'],1),{k[7:]:h(e[k]) for k in e if k.startswith('mffkey_') and str(h(e[k]))!=''})
x=[(a['sub'],b['sub'],round(np.corrcoef(a['snip'][5],b['snip'][5])[0,1],3)) for i,a in enumerate(r) for b in r[:i] if a['snip'].shape==b['snip'].shape]
print(sorted(x,key=lambda t:-abs(t[2]))[:5]); m=[a['md5'] for a in r]; print(len(set(m)))
for x in r: print(x['sub'],'nan',x['nan'],'flat',[x['labels'][j] for j in np.where(x['sd'][:129]<.5)[0]],'medsd',np.median(x['sd'][:129]).round(1),'meddsd',np.median(x['dsd'][:129]).round(2),'n dsd>5med',int((x['dsd'][:129]>5*np.median(x['dsd'][:129])).sum()),'offset',np.median(np.abs(x['mn'][:129])).round(0))
E
v/bin/python -I look2.py
```

```
01
sync sync Amp time 09:15:41.814 499.0 {}
 boundary   575 {}
sync sync Amp time 09:18:15.774 1074.0 {}
bgin bgin  09:18:18.821 2597.5 {'cel': '2', 'obs': '1', 'pos': '1', 'argu': '0'}
prob prob  09:18:18.938 2656.0 {'cel': '2', 'obs': '1', 'pos': '2', 'argu': '0'}
ch++ ch++  09:18:20.440 3407.0 {'cel': '2', 'obs': '1', 'pos': '3', 'PTYP': '2'}
resp resp  09:18:20.758 3566.0 {'cel': '2', 'obs': '1', 'pos': '1', 'rsp': '1'}
face face  09:18:22.242 4308.0 {'cel': '2', 'obs': '1', 'pos': '4', 'argu': '0'}
TRSP 0  09:18:23.270 4822.0 {'cel': '2', 'obs': '1', 'rsp': '2', 'eval': '0', 'rtim': '318', 'trl': '1'}
bgin bgin  09:18:23.285 4829.5 {'cel': '2', 'obs': '2', 'pos': '1', 'argu': '0'}
prob prob  09:18:23.443 4908.5 {'cel': '2', 'obs': '2', 'pos': '2', 'argu': '0'}
ch++ ch++  09:18:24.944 5659.0 {'cel': '2', 'obs': '2', 'pos': '3', 'PTYP': '2'}
resp resp  09:18:25.598 5986.0 {'cel': '2', 'obs': '2', 'pos': '1', 'rsp': '1'}
face face  09:18:26.746 6560.0 {'cel': '2', 'obs': '2', 'pos': '4', 'argu': '0'}
TRSP 1  09:18:27.775 7074.5 {'cel': '2', 'obs': '2', 'rsp': '3', 'eval': '1', 'rtim': '654', 'trl': '2'}
bgin bgin  09:18:27.790 7082.0 {'cel': '1', 'obs': '1', 'pos': '1', 'argu': '0'}
prob prob  09:18:27.947 7160.5 {'cel': '1', 'obs': '1', 'pos': '2', 'argu': '0'}
ch++ ch++  09:18:29.449 7911.5 {'cel': '1', 'obs': '1', 'pos': '3', 'PTYP': '1'}
resp resp  09:18:30.174 8274.0 {'cel': '1', 'obs': '1', 'pos': '1', 'rsp': '1'}
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > trials.py <<'E'
import pickle,os,io,json,numpy as np,pandas as pd,urllib.request as u,collections as C,concurrent.futures as cf
r=pickle.load(open('survey.pkl','rb'))
h=lambda v: None if (isinstance(v,np.ndarray) or v is None) else v
f={x['filename']:x for x in json.load(open('files.json'))['data']['snapshot']['files']}
def tsv(s):
    n=[k for k in f if k.startswith(f'sub-{s}/') and k.endswith('events.tsv')][0]
    return pd.read_csv(io.BytesIO(u.urlopen(f[n]['urls'][0]).read()),sep='\t')
with cf.ThreadPoolExecutor(8) as e: T=dict(zip([x['sub'] for x in r],e.map(tsv,[x['sub'] for x in r])))
out={}
for x in r:
    ev=x['ev']; codes=[h(e['code']) or h(e['type']) for e in ev]
    ss=[e for e,c in zip(ev,codes) if c=='SESS']
    cells={int(h(e['mffkey_cel'])):h(e['label']) for e,c in zip(ev,codes) if c=='CELL'}
    rows=[];cur=None
    for e,c in zip(ev,codes):
        if c=='ch++': cur=dict(lat=e['latency'],bt=e['begintime'],cel=int(h(e['mffkey_cel'])),obs=int(h(e['mffkey_obs'])));rows.append(cur)
        elif c=='resp' and cur is not None: cur['resp_lat']=e['latency']
        elif c=='TRSP' and cur is not None:
            cur.update(acc=int(h(e['mffkey_eval'])) if h(e['mffkey_eval']) is not None else None,rt=int(h(e['mffkey_rtim'])) if h(e['mffkey_rtim']) is not None else None,rsp=h(e['mffkey_rsp']),trl=int(h(e['mffkey_trl'])),tcel=int(h(e['mffkey_cel'])))
    d=pd.DataFrame(rows); out[x['sub']]=(d,T[x['sub']])
    t=T[x['sub']]; q=''
    if len(d)==len(t):
        q=f"acc same {(d.acc.values==t.ACC.values).mean():.2f} rt same {(d.rt.values==t.RT.values).mean():.2f}"
    dd=t.onset.values
    bt=pd.to_datetime(d.bt).astype('int64').values/1e6 if d.bt.notna().all() else None
    if bt is not None: bt=bt/(1000 if bt.max()>1e14 else 1)
    bd=[round(e['latency']) for e,c in zip(ev,codes) if c=='boundary']
    print(x['sub'],[h(s['mffkey_subj']) for s in ss],x['setname'],[h(s['label']) for s in ss],cells,len(d),len(t),C.Counter(d.cel).most_common(),'tcel==cel',(d.cel==d.tcel).mean() if 'tcel' in d else None,q,
      '| lat[0],tsv0/2',round(d.lat[0]),t.onset[0]/2,'end',round(d.lat.iloc[-1]),t.onset.iloc[-1]/2,'npts',x['shape'][1],'bd',bd[:8],'extra',{k:v for k,v in C.Counter(codes).items() if k not in('bgin','prob','ch++','face','resp','TRSP','CELL','SESS','boundary','sync')},x['shape'][0])
pickle.dump(out,open('trials.pkl','wb'))
E
v/bin/python -I trials.py
```

```
01 ['106'] br106math ['Math_SingleOperator_v14_6June2016'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 240 [(2, 120), (1, 120)] tcel==cel 1.0 acc same 0.49 rt same 0.00 | lat[0],tsv0/2 3407 85029.5 end 554653 678551.5 npts 558405 bd [575, 140032, 279489, 418947] extra {} 132
02 ['108'] br108math ['MathParadigmNS_v14_Choose_8Sept15'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 240 [(2, 60), (4, 60), (1, 60), (3, 60)] tcel==cel 1.0 acc same 1.00 rt same 1.00 | lat[0],tsv0/2 3408 147487.5 end 554658 744070.0 npts 558398 bd [576, 140026, 279484, 418942] extra {} 132
03 ['111'] br111math ['MathParadigmNS_v14_Choose_8Sept15'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 240 [(3, 60), (4, 60), (2, 60), (1, 60)] tcel==cel 1.0 acc same 1.00 rt same 1.00 | lat[0],tsv0/2 3399 106942.5 end 554624 699196.0 npts 558353 bd [576, 140008, 279464, 418920] extra {} 132
04 ['114'] br114math ['MathParadigmNS_v14_Choose_8Sept15'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 240 [(2, 60), (4, 60), (3, 60), (1, 60)] tcel==cel 1.0 acc same 1.00 rt same 1.00 | lat[0],tsv0/2 3419 92954.0 end 554657 677933.5 npts 558390 bd [575, 140043, 279475, 418932] extra {} 132
05 ['115'] br115math ['MathParadigmNS_v14_Choose_8Sept15'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 240 [(2, 60), (4, 60), (1, 60), (3, 60)] tcel==cel 1.0 acc same 1.00 rt same 1.00 | lat[0],tsv0/2 3406 88191.0 end 554637 740179.0 npts 558375 bd [575, 140007, 279463, 418919] extra {} 132
06 ['117'] br117math ['MathParadigmNS_v14_Choose_8Sept15'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 239 [(4, 60), (2, 60), (3, 60), (1, 60)] tcel==cel 1.0  | lat[0],tsv0/2 3398 105102.0 end 554693 749523.5 npts 558429 bd [575, 140008, 279466, 418973] extra {} 132
07 ['124'] br124math ['MathParadigmNS_v14_Choose_8Sept15'] {1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'} 240 240 [(1, 60), (4, 60), (3, 60), (2, 60)] tcel==cel 1.0 acc same 1.00 rt same 1.00 | lat[0],tsv0/2 3418 89165.0 end 554657 666354.0 npts 558405 bd [574, 140032, 279
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > es2.py <<'E'
import json,os,re,urllib.request as u
f={x['filename']:x for x in json.load(open('files.json'))['data']['snapshot']['files']}
b=u.urlopen(f['stimuli/e-prime/task-math.es2']['urls'][0]).read()
print(b[:8]); 
a=[m.group().decode('latin1') for m in re.finditer(rb'[\x20-\x7e\t\r\n]{6,}',b)]
w=[m.group().decode('utf-16le') for m in re.finditer(rb'(?:[\x20-\x7e\t\r\n]\x00){6,}',b)]
open('es2.txt','w').write('\n@@\n'.join(a)+'\n#######\n'+'\n@@\n'.join(w)); print(len(a),len(w),sum(map(len,a)),sum(map(len,w)))
E
v/bin/python -I es2.py; grep -n -i "Op+\|Op-\|SingleOp\|Standard\|cellnum" es2.txt | cut -c1-300 | head -60
v/bin/python - <<'E'
import pickle,pandas as pd,io,json,urllib.request as u
f={x['filename']:x for x in json.load(open('files.json'))['data']['snapshot']['files']}
p=pd.read_csv(io.BytesIO(u.urlopen(f['participants.tsv']['urls'][0]).read()),sep='\t');p.participant_id=p.participant_id.str.strip()
T=pickle.load(open('trials.pkl','rb'))
p['single']=[ (T[s[4:]][0].cel<=2).all() for s in p.participant_id]
print(pd.crosstab([p.WS,p.Performance],p.single)); print(p.groupby(['WS','Performance']).agg({'BMI':['mean','std'],'Age':['mean','std']}),pd.crosstab([p.WS,p.Performance],p.Gender))
rows=[]
for s in p.participant_id:
    d=T[s[4:]][0]
    for c,g in d.groupby('cel'): rows.append((s,c,len(g),g.acc.mean(),g.rt[g.rt>0].mean(),g.rt[(g.acc==1)].mean()))
q=pd.DataFrame(rows,columns='s c n acc rt rtc'.split()).merge(p.rename(columns={'participant_id':'s'}),on='s')
print(q.groupby(['single','c'])[['n','acc','rt','rtc']].mean()); print(q.groupby(['c','WS','Performance'])[['acc','rt','rtc']].mean())
q.to_pickle('q.pkl')
E
```

```
b'<?xml ve'
1 0 491817 0
2278:BfwU1y0vVH4aoDtC+pSmhkhb34BWNbv/r9op+gk8Tg/9sAQG/BNV/AKn/yKGf2QbFrxybW1/9m0Ke2dK
2304:yYHSMomnrhCxqIKwij3wCGGKKq13IaoP+AQkeWGUlAAtJZUpXwgICH3O/Lba/U7Js11Kpzt6gpp9nAMP
2450:mzoQJkC6NVuyDSMXSv7RQXfdTisVCqOP+kEO3KIpZiFiaRCFsbnK7wXWLbFf+JyzIfyHxsx74I8JsD7p
2569:wcXVZqGD3av5vC5jFP9M5RpH3xV5uO+YrvSUcAtwbZxrFGeZsD7Oh+QcMCmeOrueoon9doxg57wuOP+A
2978:op+4+pWe2i6Vp0AQ8aah3w6AErF6yvbyyoLd1MGTWSr9xTNMDNpPl2TkIShul7c4TY++qBNsJ38BDbTj
3269:5iQpNCN0H7r+kKWAfIB7pvXkPaqTrBx10QhjiUQx/3bKEbtnLCsxf6BMaAyKF8REoP+LPhE+QAu/2U1K
3372:sekX5xHANOBkNJuJotuK2RHqBO0NUiJTCZ7c5b75qT4nE50sRmr+SIlgyXtW63nApOP+MTHPKrLZ7VnN
4811:GgKZm3bxLEhhH1aWbdsNngvKS94Xj6Q+YdMYzzwhjD3nDiUgxiR5xpThIapey/69kjD/X3op+XNngzfu
4949:fKYvUL2IcIsUrZVMdKPVK0bxpmzmOP+hbs3xpMLGZHv/xw6IsgmQeiHcwTZekRGG3X5jeKO2DxSrPq0l
5005:b6odmbq+k+Kd08aQuFSgF1S56xpzwoZF/vg6ZG4/VdMD0hDYNFjtoqldT2PCcFbBBiGoP+DXPgcOizsk
5082:D/QaLeZIUrmMoxPtCqftYDqwOp+MQxMkPfETqbaTYj0eBC7wH97wYMonzYaRNZbmGmwE+EAv0h5tXD0Z
single           False  True 
WS  Performance              
N-O H               13      3
    L               12      5
O   H               10      5
    L                5      9
                       BMI                 Age          
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > beh.py <<'E'
import pickle,pandas as pd,numpy as np
from sklearn.cluster import KMeans
q=pd.read_pickle('q.pkl'); T=pickle.load(open('trials.pkl','rb'))
rows=[]
for s in q.s.unique():
    d,t=T[s[4:]]
    r={'s':s}
    for c,n in((1,'add'),(2,'sub')):
        g=d[d.cel==c]; r|={f'acc_{n}':g.acc.mean(),f'accans_{n}':g.acc[g.rt>0].mean(),f'rt_{n}':g.rt[g.acc==1].mean(),f'n_{n}':len(g),f'nc_{n}':g.acc.sum(), f'wrong0_{n}':((g.rt==0)&(g.acc==1)).sum(), f'rtgt1400_{n}':(g.rt>1400).sum()}
    rows.append(r)
b=pd.DataFrame(rows).merge(q.drop_duplicates('s')[['s','WS','Performance','BMI','Age','Gender','single']],on='s')
for n in('add','sub'):
    b['as_'+n]=np.arcsin(np.sqrt(b['acc_'+n])); b['asa_'+n]=np.arcsin(np.sqrt(b['accans_'+n]))
print(b.groupby(['WS','Performance'])[['as_add','as_sub','asa_add','asa_sub','rt_add','rt_sub','nc_add','nc_sub']].agg(['mean','std']).round(3).T.to_string())
print(b[['wrong0_add','wrong0_sub','rtgt1400_add','rtgt1400_sub']].sum())
def km(V,name):
    out={};lab=pd.Series('',index=b.index)
    for w in('O','N-O'):
        i=b.WS==w; k=KMeans(2,n_init=100,random_state=0).fit(V[i]); hi=np.argmin([b.rt_add[i][k.labels_==j].mean() for j in(0,1)])
        L=np.where(k.labels_==hi,'H','L'); lab[i]=L; out[w]=((L=='L').sum(),(L=='H').sum())
    print(name,out,'agree',(lab==b.Performance).sum(), list(b.s[lab!=b.Performance]))
R=b[['rt_add','rt_sub']]
P=pd.concat([b[['acc_add','acc_sub']]*100,R],axis=1); A=pd.concat([b[['as_add','as_sub']],R],axis=1)
z=lambda X:(X-X.mean())/X.std()
km(P.values,'raw pct');km(A.values,'raw asin');km(z(P).values,'z pct');km(z(A).values,'z asin')
for w in('O','N-O'):
    i=b.WS==w; X=P[i]; km_=0; print(w, b[i].sort_values('rt_add')[['s','rt_add','rt_sub','Performance']].to_string() if 0 else '')
b.to_pickle('b.pkl')
E
v/bin/python -I beh.py; grep -n -a "5 + 4\| + [0-9]* =" es2.txt | head; grep -v '^[A-Za-z0-9+/=]*$' es2.txt | cut -c1-200 | sort | uniq -c | sort -rn | head -40
```

**Agent calls Bash**

```bash
wc -l tools/entry.py; sed -n 1,420p tools/entry.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python - <<'E'
import json,urllib.request as u
f={x['filename']:x for x in json.load(open('files.json'))['data']['snapshot']['files']}
open('task.jpg','wb').write(u.urlopen(f['stimuli/task-math_description.jpg']['urls'][0]).read())
E
ls -la task.jpg; echo $TMPDIR
```

```
Tue Dec 29 16:52:13 UTC 2026
WS                N-O                 O         
Performance         H        L        H        L
as_add  mean    1.112    1.028    1.132    1.000
        std     0.231    0.208    0.227    0.186
as_sub  mean    1.132    1.036    1.093    0.962
        std     0.266    0.203    0.241    0.203
asa_add mean    1.153    1.082    1.139    1.061
        std     0.235    0.196    0.222    0.216
asa_sub mean    1.156    1.086    1.106    1.038
        std     0.262    0.198    0.227    0.224
rt_add  mean  626.109  826.402  651.816  850.575
        std    79.020   86.168   72.166   77.335
rt_sub  mean  615.754  819.903  648.176  845.853
        std    73.023   89.912   71.008   65.185
nc_add  mean   52.188   51.588   58.600   65.643
        std     9.167    8.889   15.137   18.931
nc_sub  mean   51.625   52.412   55.600   60.929
        std     6.642   10.350   13.097   13.436
wrong0_add        0
[... 51 more lines not kept]
```

```
795 tools/entry.py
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
[... 401 more lines not kept]
```

```
-rw-r--r-- 1 runner runner 186538 Dec 29 16:52 task.jpg
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/task.jpg"
}
```

Result: no output.

## Prompt

[Image: original 2770x1420, displayed at 2000x1025. Multiply coordinates by 1.39 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR; cat > ol.py <<'E'
import pickle,pandas as pd,numpy as np,itertools
b=pd.read_pickle('b.pkl');T=pickle.load(open('trials.pkl','rb'))
g=b[(b.WS=='O')&(b.Performance=='L')]
v={}
for s in g.s:
    d=T[s[4:]][0]
    v[s]={c:(x.rt[x.acc==1].mean(),np.arcsin(np.sqrt(x.acc[x.rt>0].mean()))) for c,x in d.groupby('cel')}
base=[v[s][2][0] for s in g.s]; print(np.round(base,1),np.mean(base)*14, 'need',864.0*14-np.sum(base))
for s in g.s:
    print(s,{c:tuple(np.round(x,3)) for c,x in v[s].items()})
for c in(3,4):
  for s in g.s:
    if c in v[s]:
        x=[(v[t][c] if t==s else v[t][2]) for t in g.s]; a=np.array(x); 
        if abs(a[:,0].mean()-864)<3: print(c,s,a.mean(0),a.std(0,ddof=1))
E
v/bin/python -I ol.py
grep -c . es2.txt; head -c 1500 es2.txt; grep -o -a 'name="[^"]*"' es2.txt | head -20
```

```
[1001.9  793.9  877.6  813.4  883.3  867.6  811.2  804.1  820.   786.3
  864.3  781.4  944.5  792.5] 11841.935621868663 need 254.06437813133743
sub-05 {1: (np.float64(1025.289), np.float64(1.172)), 2: (np.float64(1001.935), np.float64(1.284)), 3: (np.float64(1097.324), np.float64(0.949)), 4: (np.float64(1169.36), np.float64(0.776))}
sub-13 {1: (np.float64(762.25), np.float64(1.191)), 2: (np.float64(793.894), np.float64(1.202)), 3: (np.float64(1014.788), np.float64(0.909)), 4: (np.float64(1061.207), np.float64(0.866))}
sub-18 {1: (np.float64(807.212), np.float64(0.85)), 2: (np.float64(877.55), np.float64(0.821))}
sub-19 {1: (np.float64(827.758), np.float64(0.839)), 2: (np.float64(813.44), np.float64(0.728))}
sub-28 {1: (np.float64(982.02), np.float64(0.719)), 2: (np.float64(883.339), np.float64(0.854))}
sub-31 {1: (np.float64(864.894), np.float64(1.007)), 2: (np.float64(867.568), np.float64(0.908))}
sub-32 {1: (np.float64(865.5), np.float64(1.19)), 2: (np.float64(811.156), np.float64(1.112)), 3: (np.float64(939.568), np.float64(0.937)), 4: (np.float64(1161.85), np.float64(0.661))}
sub-42 {1: (np.float64(882.649), np.float64(1.439)), 2: (np.float64(804.069), np.float64(1.44)), 3: (np.float64(1004.698), np.float64(1.068)), 4: (np.float64(1153.143), np.float64(1.032))}
sub-43 {1: (np.float64(775.419), np.float64(1.009)), 2: (np.float64(820.0), np.float64(0.971))}
sub-44 {1: (np.float64(810.637), np.float64(1.353)), 2: (np.float64(786.287), np.float64(1.244))}
sub-45 {1: (np.float64(860.8), np.float64(1.112)), 2: (np.float64(864.253), np.float64(0.965))}
sub-48 {1: (np.float64(746.241), np.float64(0.776)), 2: (np.float64(781.38), np.float64(0.812))}
sub-51 {1: (np.float64(843.883), np.float64(0.971)), 2: (np.float64(944.538), np.float64(0.877))}
sub-59 {1: (np.float64(853.5), np.float64(1.219)), 2: (np.float64(792.527), np.float64(1.307)), 3: (np.float64(826.417), np.float64(1.124)), 4: (np.float64(915.279), np.float64(1.023))}
3 sub-13 [861.63070597   1.01660058] [77.25
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q -p v/bin/python python-picard mne-icalabel onnxruntime nibabel 2>&1 | tail -3; v/bin/python - <<'E'
import mne,mne_icalabel,picard,onnxruntime;print(mne.__version__,mne_icalabel.__version__)
m=mne.channels.make_standard_montage('GSN-HydroCel-129');print(len(m.ch_names),m.ch_names[-3:])
E
```

```
1.13.2 0.10.0
129 ['E127', 'E128', 'Cz']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 25,6000p es2.txt | grep -o -i '[0-9]\+ [+-] [0-9]\+\( [+-] [0-9]\+\)\?' | awk '{print NF}' | sort | uniq -c
grep -o -i '.\{200\}Op++.\{200\}' es2.txt | head -2; grep -o -i '.\{120\}[0-9] + [0-9]\+ + [0-9].\{80\}' es2.txt | head -2
cat > proto.py <<'E'
import json,os,io,sys,time,urllib.request as u,scipy.io as sio,numpy as np,mne,resource,warnings
os.environ['OMP_NUM_THREADS']='1'
from threadpoolctl import threadpool_limits
from picard import picard
mne.set_log_level('ERROR'); warnings.filterwarnings('ignore')
from mne_icalabel.iclabel import iclabel_label_components
f={x['filename']:x for x in json.load(open('files.json'))['data']['snapshot']['files']}
def run(s):
    t0=time.time(); P=lambda *a: print(s,round(time.time()-t0,1),*a,flush=True)
    k=[n for n in f if n.startswith(f'sub-{s}/') and n.endswith('.set')][0]
    E=sio.loadmat(io.BytesIO(u.urlopen(f[k]['urls'][0]).read()),squeeze_me=True,struct_as_record=False)['EEG']
    X=E.data[:129]; g=lambda e,a: None if isinstance(getattr(e,a),np.ndarray) else getattr(e,a)
    ev=E.event; bd=[int(round(e.latency)) for e in ev if g(e,'type')=='boundary']
    tr=[];cur=None
    for e in ev:
        c=g(e,'code')
        if c=='ch++': cur=[e.latency-1,int(e.mffkey_cel),0,0];tr.append(cur)
        elif c=='TRSP': cur[2]=int(e.mffkey_eval);cur[3]=int(e.mffkey_rtim)
    tr=np.array(tr); P('loaded',X.shape,bd,'nboundary near')
    names=[f'E{i}' for i in range(1,129)]+['Cz']; info=mne.create_info(names,500.,'eeg'); info.set_montage('GSN-HydroCel-129')
    ed=[0]+[b for b in bd if b>600]+[X.shape[1]]; ed[0]=[b for b in bd if b<=1300][-1]
    Y=np.zeros((129,0),'f4'); segs=[]; off=0; lat=[]
    for a,b in zip(ed[:-1],ed[1:]):
        if b-a<9000: continue
        x=X[:,a:b].astype('f8'); x-=x.mean(1,keepdims=True)
        x=mne.filter.filter_data(x,500.,.1,57.,n_jobs=1,verbose=False)
        segs.append(x.astype('f4')); 
        for q in tr:
            if a<=q[0]<b: lat.append([q[0]-a+off,q[1],q[2],q[3]])
        off+=b-a
    del X,E; Y=np.concatenate(segs,1); lat=np.array(lat); P('filtered',Y.shape,len(lat))
    raw=mne.io.RawArray(Y*1e-6,info)
    # bad channels
    h=raw.copy().filter(1,None); Z=h.get_data()*1e6
    ampl=np.median(np.abs(Z[:, ::5]),1)*1.4826; la=np.log(ampl[:128]); zr=(la-np.median(la))/(1.4826*np.median(np.abs(la-np.median(la))))
    n=Z.shape[1]//500; W=Z[:128,:n*500].reshape(128,n,500)[:,::4]
    cc=np.array([np.sort(np.abs(np.corrcoef(W[:,i]+1e-9*np.random.rand(128,500))-np.eye(128)),axis=1)[:,-3] for i in range(W.shape[1])]); lowc=(cc<.4).mean(0)
    P('ampl',np.round(np.percentile(ampl,[5,50,95]),1),'zr>4',[names[i] for i in np.where(np.abs(zr)>4)[0]],'lowcorr',[(names[i],round(lowc[i],2)) for i in np.where(lowc>.05)[0]])
    return
if __name__=='__main__':
    with threadpool_limits(1): run(sys.argv[1])
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
for s in 03 28 39 45; do v/bin/python -I proto.py $s & done; wait
```

```
39 6.9 loaded (129, 558428) [600, 140058, 279516, 418972] nboundary near
03 7.7 loaded (129, 558353) [576, 140008, 279464, 418920] nboundary near
45 7.8 loaded (129, 558301) [549, 139982, 279438, 418895] nboundary near
03 10.4 filtered (129, 557777) 240
39 10.9 filtered (129, 557828) 240
03 12.3 ampl [ 5.9 13.9 22.4] zr>4 ['E55'] lowcorr [('E29', np.float64(0.06))]
2.858752
45 12.3 filtered (129, 557752) 240
39 13.4 ampl [ 1.3  5.8 18.6] zr>4 [] lowcorr [('E115', np.float64(0.21))]
2.855784
45 14.2 ampl [16.1 26.1 43.1] zr>4 ['E7', 'E31'] lowcorr []
2.8552
28 47.0 loaded (129, 558404) [600, 140056, 279488, 418922] nboundary near
28 49.6 filtered (129, 557804) 240
28 51.4 ampl [ 5.5 14.5 23.4] zr>4 ['E7', 'E31', 'E55', 'E80', 'E106'] lowcorr []
2.855856
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
s=open('proto.py').read()
a=s.index("    raw=mne.io.RawArray"); b=s.index("    return\n")
new='''
    M=Y[:128].mean(0)*128/129  # Cz row is 0 in the recording reference
    Y-=Y.mean(0)
    t=np.round(lat[:,0]).astype(int)
    H=mne.filter.filter_data(Y[:, ::2].astype('f8') if False else Y.astype('f8'),500.,1.,None,verbose=False)[:, ::2].astype('f4')
    amp=np.median(np.abs(H[:, ::3]),1)*1.4826; la=np.log(amp); zr=(la-np.median(la))/(1.4826*np.median(np.abs(la-np.median(la))))
    n=H.shape[1]//250; W=H[:,:n*250].reshape(129,n,250)[:,::3]
    cc=np.array([np.sort(np.abs(np.corrcoef(W[:,i])-np.eye(129)),axis=1)[:,-3] for i in range(W.shape[1])]); lowc=(cc<.4).mean(0)
    # deviation from interpolation neighbours
    score=np.maximum(np.maximum(zr,0)/4, lowc/.1); order=np.argsort(-score); bad=[i for i in order if score[i]>1][:9]
    P('bad',[(names[i],round(zr[i],1),round(lowc[i],2)) for i in bad],'n over',int((score>1).sum()))
    good=[i for i in range(129) if i not in bad]
    H=H[good]; H-=H.mean(0)
    # gross artefact samples out of ICA training
    gfp=H.std(0); ok=gfp<6*np.median(gfp); C=H[:,ok]; 
    C=C.astype('f8'); C-=C.mean(1,keepdims=True); w,V=np.linalg.eigh(C@C.T/C.shape[1]); r=min(len(good)-1,NC); V=V[:,::-1][:,:r]; w=w[::-1][:r]
    K=(V/np.sqrt(w)).T; Zz=K@C; P('white',Zz.shape,'var kept')
    _,Wm,_,n_it=picard(Zz,extended=True,ortho=False,whiten=False,centering=False,w_init=np.eye(r),max_iter=200,tol=1e-3,return_n_iter=True) 
    U=Wm@K; A=(V*np.sqrt(w))@np.linalg.inv(Wm); P('ica iters',n_it)
    info2=mne.pick_info(info,good); raw=mne.io.RawArray(H.astype('f8')*1e-6,mne.create_info([names[i] for i in good],250.,'eeg').set_montage('GSN-HydroCel-129')) ; raw.set_eeg_reference('average',projection=False)
    ica=mne.preprocessing.ICA(r,method='infomax',fit_params=dict(extended=True))
    ica.fit(raw.copy().crop(0,20).pick('all'),decim=5) if False else None
    from mne_icalabel.iclabel._features import _eeg_topoplot,_eeg_rpsd,_eeg_autocorr_welch
    np.savez(f'ica_{s}.npz',U=U,A=A,good=good)
    act=(U@H); P('act',act.shape)
'''
s=s[:a]+new+s[b:]; s=s.replace("import json,os","import json,os\nNC=int(__import__('sys').argv[2])",1).replace("json,os\nNC=int(__import__('sys').argv[2]),","json,os\nNC=int(__import__('sys').argv[2])\nimport ",1)
open('proto2.py','w').write(s)
E
(v/bin/python -I proto2.py 03 128 & v/bin/python -I proto2.py 39 64 & v/bin/python -I proto2.py 45 64 & wait)
D=$(v/bin/python -c "import mne_icalabel,os;print(os.path.dirname(mne_icalabel.__file__))"); ls $D/iclabel $D/iclabel/network; sed -n 1,140p $D/iclabel/_features.py; cat $D/iclabel/_label_components.py $D/iclabel/network/_utils.py 2>/dev/null| tail -60
```

```
03 6.1 loaded (129, 558353) [576, 140008, 279464, 418920] nboundary near
39 6.9 loaded (129, 558428) [600, 140058, 279516, 418972] nboundary near
45 7.1 loaded (129, 558301) [549, 139982, 279438, 418895] nboundary near
39 9.5 filtered (129, 557828) 240
03 9.9 filtered (129, 557777) 240
39 11.2 bad [('E115', np.float32(3.7), np.float64(0.47)), ('E22', np.float32(2.9), np.float64(0.19)), ('E9', np.float32(2.4), np.float64(0.17))] n over 3
39 11.6 white (64, 274477) var kept
45 11.6 filtered (129, 557752) 240
03 12.7 bad [('E29', np.float32(1.8), np.float64(0.19))] n over 1
03 13.5 white (127, 277258) var kept
45 14.6 bad [('E55', np.float32(4.6), np.float64(0.0)), ('E25', np.float32(4.3), np.float64(0.0)), ('E8', np.float32(4.1), np.float64(0.0))] n over 3
45 15.3 white (64, 271402) var kept
39 43.8 ica iters 49
Traceback (most recent call last):
  File "/tmp/claude-1001/proto2.py", line 61, in <module>
    with threadpool_limits(1): run(sys.argv[1])
                               ~~~^^^^^^^^^^^^^
  File "/tmp/claude-1001/proto2.py", line 56, in run
    from mne_icalabel.iclabel._features import _eeg_topoplot,_eeg_rpsd,_eeg_autocorr_welch
ModuleNotFoundError: No module named 'mne_icalabel.iclabel._features'
[... 34 more lines not kept]
```

**Agent**

Keeping 64 principal components and 125 Hz training samples brings the ICA to about 15 s per subject, so a full pass fits in about 10 minutes. Now the ICLabel interface.

**Agent calls Bash**

```bash
D=/tmp/claude-1001/v/lib/python3.13/site-packages/mne_icalabel/iclabel; sed -n 1,420p $D/features.py | grep -v '^ *#' ; cat $D/network/utils.py $D/label_components.py | head -120; ls -la $D/network/assets; sed -n 1,80p $D/network/onnx.py
```

```
from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
from mne import BaseEpochs
from mne.io import BaseRaw
from mne.utils import check_version, warn
from scipy.signal import resample_poly

if check_version("mne", "1.6"):
    from mne._fiff.proj import _has_eeg_average_ref_proj
else:
    from mne.io.proj import _has_eeg_average_ref_proj

from ..utils._checks import _validate_inst_and_ica
from ..utils.transform import pol2cart
from ._utils import _gdatav4, _mne_to_eeglab_locs, _next_power_of_2

if TYPE_CHECKING:
[... 473 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/alatorre-cruz-2022; cat > entries/alatorre-cruz-2022/mathtask.py <<'E'
"""Loading and measures for OPENNEURO:ds004019 (Alatorre-Cruz et al. 2022), snapshot 1.0.0.

Where each parameter comes from:

- Trials, condition, accuracy and response time: the Net Station events embedded in each
  `*_eeg.set` file (`ch++` marks the onset of the answer choices, `TRSP` the scored response).
  Cell 1 (`Op+`) is addition and cell 2 (`Op-`) subtraction with one operator. Cells 3 (`Op++`) and
  4 (`Op+-`) have two operators. The paper analyses problems of "two operands" (Experimental
  Design), so cells 3 and 4 are left out.
- Band-pass 0.1 to 57 Hz, common average reference, independent component analysis with removal of eye
  and heart components, spherical spline interpolation of "less than ten" channels: Data
  Acquisition/Pre-processing.
- Segments of -200 to 1000 ms, 100 microvolt threshold and zero variance, baseline -200 to 0 ms,
  averages of correctly answered trials: Event-Related Potential Data.
- Component windows and regions of interest: Amplitude and Latency Analyses.

Assumptions, because the paper did these steps by eye or does not describe them:

- Components are chosen by ICLabel (the classifier that comes with EEGLAB 2019) when their most
  probable class is "eye blink" or "heart beat"; the eye class covers movements as well.
- Bad channels: robust z of the log amplitude above 4, or a correlation with the third most similar
  channel below 0.4 in more than 10% of one-second windows; at most the nine worst.
- The visual inspection of segments has no substitute here.

Standard choices for details that the paper leaves open: a zero-phase FIR filter applied to each
continuous stretch of recording on its own; ICA (Picard, extended infomax) on 64 principal components
of data high-passed at 1 Hz and sampled at 125 Hz, started from the identity matrix as EEGLAB's runica
is, so that nothing in the pipeline is random.
"""
import io
import json
import os
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import scipy.io as sio

DATASET, VERSION = "ds004019", "1.0.0"
FS = 500.0
TIMES = np.arange(-100, 500) * 2.0          # ms, -200 to 998
CONDITIONS = {"addition": 1, "subtraction": 2}
CHANNELS = [f"E{i}" for i in range(1, 129)] + ["Cz"]

ROI = {
    "right frontal": [3, 4, 117, 118, 122, 123, 124],
    "left frontal": [19, 20, 23, 24, 27, 28, 33],
    "fronto-central": [5, 6, 10, 11, 12, 16, 18],
    "right central": [87, 93, 103, 104, 105, 110, 111],
    "left central": [29, 30, 35, 36, 37, 41, 42],
    "central": [6, 7, 31, 55, 80, 106, 129],
    "right parietal": [85, 86, 91, 92, 97, 98],
    "left parietal": [47, 51, 52, 53, 59, 60],
    "centro-parietal": [61, 62, 67, 72, 77, 78],
}
FRONTAL, POSTERIOR = list(ROI)[:3], list(ROI)[3:]
COMPONENTS = {"P150": (100, 200, 1, FRONTAL), "P300": (200, 400, 1, FRONTAL),
              "N400": (300, 500, -1, POSTERIOR)}


# --- reading -----------------------------------------------------------------

def list_files():
    """Every file of the pinned snapshot, with its size, checksum id and pinned address."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    r = urllib.request.Request("https://openneuro.org/crn/graphql",
                               json.dumps({"query": q % (DATASET, VERSION)}).encode(),
                               {"content-type": "application/json"})
    files = json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def read_bytes(files, name, tries=5):
    for i in range(tries):
        try:
            return urllib.request.urlopen(files[name]["urls"][0], timeout=60).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read_bytes(files, name)), sep="\t", skipinitialspace=True)


def participants(files):
    p = read_tsv(files, "participants.tsv")
    p.columns = [c.strip() for c in p.columns]
    for c in ("participant_id", "Gender", "WS", "Performance"):
        p[c] = p[c].str.strip()
    p["weight"] = p.WS.map({"O": "obese", "N-O": "non-obese"})
    p["skill"] = p.Performance.map({"L": "low", "H": "high"})
    return p


def read_recording(files, sub):
    """The EEGLAB structure of one subject, held in memory only."""
    b = read_bytes(files, f"{sub}/eeg/{sub}_task-math_eeg.set")
    return sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)["EEG"]


def _get(e, field):
    v = getattr(e, field, None)
    return None if isinstance(v, np.ndarray) else v


def trials(EEG):
    """One row per trial from the embedded events. `sample` is the 0-based sample of the choices."""
    rows = []
    for e in EEG.event:
        code = _get(e, "code")
        if code == "ch++":
            rows.append(dict(sample=e.latency - 1, clock=e.begintime, cell=int(e.mffkey_cel)))
        elif code == "resp" and rows and "resp_ms" not in rows[-1]:
            rows[-1]["resp_ms"] = (e.latency - 1 - rows[-1]["sample"]) * 2
        elif code == "TRSP" and rows:
            rows[-1].update(correct=int(e.mffkey_eval), rt=int(e.mffkey_rtim))
    return pd.DataFrame(rows)


def session_info(EEG):
    s = [e for e in EEG.event if _get(e, "code") == "SESS"][0]
    cells = {int(e.mffkey_cel): e.label for e in EEG.event if _get(e, "code") == "CELL"}
    return dict(net_station_subject=str(s.mffkey_subj), script=s.label, cells=cells,
                recorded=str(s.begintime)[:19], setname=EEG.setname,
                boundaries=[int(round(e.latency)) for e in EEG.event if _get(e, "type") == "boundary"])


# --- preprocessing -----------------------------------------------------------

def bad_channels(H, max_bad=9):
    """Indices of bad channels in average-referenced data high-passed at 1 Hz (250 Hz sampling)."""
    amp = np.log(np.median(np.abs(H[:, ::3]), 1))
    dev = amp - np.median(amp)
    z = dev / (1.4826 * np.median(np.abs(dev)))
    n = H.shape[1] // 250
    W = H[:, :n * 250].reshape(len(H), n, 250)[:, ::3]
    eye = np.eye(len(H))
    r = np.array([np.sort(np.abs(np.corrcoef(W[:, i]) - eye), axis=1)[:, -3] for i in range(W.shape[1])])
    score = np.maximum(z / 4, (r < 0.4).mean(0) / 0.1)
    order = np.argsort(-score)
    return [int(i) for i in order if score[i] > 1][:max_bad], int((score > 1).sum())


def artifact_components(H, good, n_comp=64):
    """ICA of the good channels: mixing and unmixing of the eye and heart components, and labels."""
    import mne
    from mne_icalabel.iclabel import iclabel_label_components
    from picard import picard
    gfp = H.std(0)
    C = H[:, gfp < 6 * np.median(gfp)][:, ::2].astype("f8")
    C -= C.mean(1, keepdims=True)
    w, V = np.linalg.eigh(C @ C.T / C.shape[1])
    V, w = V[:, ::-1][:, :n_comp], w[::-1][:n_comp]
    V = V * np.sign(V[np.abs(V).argmax(0), np.arange(n_comp)])   # fixes the arbitrary signs
    s = np.sqrt(w)
    _, W, _, n_iter = picard((V / s).T @ C, extended=True, ortho=False, whiten=False, centering=False,
                             w_init=np.eye(n_comp), max_iter=200, tol=1e-3, return_n_iter=True)
    U, A = (W / s) @ V.T, (V * s) @ np.linalg.inv(W)
    info = mne.create_info([CHANNELS[i] for i in good], FS / 2, "eeg")
    info.set_montage("GSN-HydroCel-129")
    raw = mne.io.RawArray(H.astype("f8") * 1e-6, info, verbose=False)
    raw.set_eeg_reference("average", projection=False, verbose=False)
    ica = mne.preprocessing.ICA(n_comp, method="infomax", fit_params=dict(extended=True))
    ica.n_components_, ica.ch_names, ica.current_fit = n_comp, raw.ch_names, "raw"
    ica.pca_components_, ica.pca_explained_variance_ = V.T, w
    ica.unmixing_matrix_, ica.mixing_matrix_ = W / s, np.linalg.inv(W / s)
    ica.info = raw.info
    p = iclabel_label_components(raw, ica, inplace=False, backend="onnx")
    top = p.argmax(1)
    drop = np.where((top == 2) | (top == 3))[0]
    return A[:, drop], U[drop], dict(n_eye=int((top == 2).sum()), n_heart=int((top == 3).sum()),
                                     n_iter=int(n_iter))


def _process(args):
    """Load one subject and reduce it to trials, quality measures and averages."""
    files, sub, eeg = args
    warnings.filterwarnings("ignore")
    EEG = read_recording(files, sub)
    tr, info = trials(EEG), session_info(EEG)
    out = dict(sub=sub, info=info, shape=EEG.data.shape, srate=float(EEG.srate))
    out["events_tsv"] = read_tsv(files, f"{sub}/eeg/{sub}_task-math_events.tsv")
    out["trials"] = tr
    if not eeg:
        return out
    import mne
    from threadpoolctl import threadpool_limits
    mne.set_log_level("ERROR")
    with threadpool_limits(1):
        X = EEG.data[:129]
        del EEG.data
        # stretches between breaks in the recording, from the first that holds trials
        edges = [b for b in info["boundaries"] if b < tr["sample"].iloc[-1]] + [X.shape[1]]
        parts, where, offset = [], np.full(len(tr), -1), 0
        for a, b in zip(edges[:-1], edges[1:]):
            inside = tr["sample"].between(a + 100, b - 501)
            if not inside.any():
                continue
            x = X[:, a:b].astype("f8")
            x -= x.mean(1, keepdims=True)
            parts.append(mne.filter.filter_data(x, FS, 0.1, 57.0, copy=False).astype("f4"))
            where[inside] = np.round(tr["sample"][inside]).astype(int) - a + offset
            offset += b - a
        del X
        Y = np.concatenate(parts, 1)
        del parts
        Y -= Y.mean(0)                                             # common average, Cz included
        H = np.concatenate([mne.filter.filter_data(Y[i:i + 43].astype("f8"), FS, 1.0, None)[:, ::2].astype("f4")
                            for i in range(0, 129, 43)])
        bad, n_over = bad_channels(H)
        good = [i for i in range(129) if i not in bad]
        H = H[good]
        H -= H.mean(0)
        A, U, ic = artifact_components(H, good)
        del H
        ep = np.stack([Y[:, w - 100:w + 500] if w >= 100 else np.full((129, 600), np.nan, "f4") for w in where])
        del Y
        ep = ep.astype("f8")
        minfo = mne.create_info(CHANNELS, FS, "eeg")
        minfo.set_montage("GSN-HydroCel-129")
        minfo["bads"] = [CHANNELS[i] for i in bad]

        def finish(e, clean):
            e = e.copy()
            g = e[:, good] - e[:, good].mean(1, keepdims=True)
            if clean and A.shape[1]:
                g = g - np.einsum("ck,nkt->nct", A, np.einsum("kc,nct->nkt", U, g))
            e[:, good] = g
            if bad:
                e = mne.EpochsArray(e, minfo, verbose=False).interpolate_bads(
                    reset_bads=False, origin="auto").get_data(copy=False)
            return e - e.mean(1, keepdims=True)

        inside = where >= 100
        for name, clean in (("ica", True), ("no ica", False)):
            e = finish(ep, clean)
            flat = (e.std(2) == 0).any(1)
            before = np.abs(e).max((1, 2))
            e -= e[:, :, :100].mean(2, keepdims=True)
            after = np.abs(e).max((1, 2))
            peaks = np.abs(e).max(2)
            if clean:
                tr["flat"], tr["max_before"], tr["max_after"] = flat, before, after
                out["over_by_channel"] = (peaks > 100).mean(0)
                keep = inside & ~flat & (before <= 100)
                rules = {"main": keep & (tr.correct == 1), "all accepted": keep,
                         "threshold after baseline": inside & ~flat & (after <= 100) & (tr.correct == 1),
                         "no rejection": inside & (tr.correct == 1)}
            else:
                rules = {"no ica": inside & ~flat & (before <= 100) & (tr.correct == 1)}
            for rule, k in rules.items():
                for cond, cell in CONDITIONS.items():
                    pick = (k & (tr.cell == cell)).to_numpy()
                    out[rule, cond] = (e[pick].mean(0).astype("f4") if pick.any()
                                       else np.full((129, 600), np.nan, "f4"))
                    out["n", rule, cond] = int(pick.sum())
        out["quality"] = dict(bad=[CHANNELS[i] for i in bad], n_over=n_over, **ic)
    return out


def process_all(files, subs, eeg=True, workers=3):
    """Every subject, in parallel; three at a time stay under 12 GB."""
    with ProcessPoolExecutor(workers, max_tasks_per_child=4) as pool:
        return {r["sub"]: r for r in pool.map(_process, [(files, s, eeg) for s in subs])}
E
cd $TMPDIR; cat > t.py <<'E'
import sys,os,time,resource;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m, numpy as np,pickle
t=time.time();r=m._process((m.list_files(),'sub-'+sys.argv[1],True))
tr=r['trials'];k=tr.cell<3
print(sys.argv[1],round(time.time()-t),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB',r['quality'],{k[1:]:v for k,v in r.items() if k[0]=='n'},'pre',np.percentile(tr.max_before[k],[10,50,90]).round(),'post',np.percentile(tr.max_after[k],[10,50,90]).round())
pickle.dump(r,open(f'r{sys.argv[1]}.pkl','wb'))
E
for s in 03 39 45; do v/bin/python -I t.py $s 2>&1 | tail -5 & done; wait
```

```
45 32 s 1.979708 GB {'bad': ['E55', 'E25', 'E8'], 'n_over': 3, 'n_eye': 7, 'n_heart': 0, 'n_iter': 40} {('main', 'addition'): 6, ('main', 'subtraction'): 4, ('all accepted', 'addition'): 7, ('all accepted', 'subtraction'): 6, ('threshold after baseline', 'addition'): 16, ('threshold after baseline', 'subtraction'): 9, ('no rejection', 'addition'): 90, ('no rejection', 'subtraction'): 75, ('no ica', 'addition'): 2, ('no ica', 'subtraction'): 5} pre [ 126.  430. 1801.] post [  89.  292. 1349.]
03 39 s 2.002036 GB {'bad': ['E29'], 'n_over': 1, 'n_eye': 4, 'n_heart': 0, 'n_iter': 35} {('main', 'addition'): 23, ('main', 'subtraction'): 15, ('all accepted', 'addition'): 27, ('all accepted', 'subtraction'): 18, ('threshold after baseline', 'addition'): 27, ('threshold after baseline', 'subtraction'): 15, ('no rejection', 'addition'): 54, ('no rejection', 'subtraction'): 52, ('no ica', 'addition'): 16, ('no ica', 'subtraction'): 8} pre [ 73. 126. 367.] post [ 65. 115. 253.]
39 45 s 1.982372 GB {'bad': ['E115', 'E22', 'E9'], 'n_over': 3, 'n_eye': 8, 'n_heart': 0, 'n_iter': 50} {('main', 'addition'): 47, ('main', 'subtraction'): 45, ('all accepted', 'addition'): 48, ('all accepted', 'subtraction'): 49, ('threshold after baseline', 'addition'): 53, ('threshold after baseline', 'subtraction'): 50, ('no rejection', 'addition'): 58, ('no rejection', 'subtraction'): 55, ('no ica', 'addition'): 41, ('no ica', 'subtraction'): 34} pre [ 51.  63. 160.] post [46. 62. 97.]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/alatorre-cruz-2022; python3 - <<'E'
s=open('mathtask.py').read()
s=s.replace('''    drop = np.where((top == 2) | (top == 3))[0]
    return A[:, drop], U[drop], dict(n_eye=int((top == 2).sum()), n_heart=int((top == 3).sum()),
                                     n_iter=int(n_iter))
''','''    drop = np.where((top >= 1) & (top <= 5))[0]      # muscle, eye, heart, line noise, channel noise
    return A[:, drop], U[drop], dict(n_eye=int((top == 2).sum()), n_heart=int((top == 3).sum()),
                                     n_other=int(np.isin(top, [1, 4, 5]).sum()), n_iter=int(n_iter)), \\
        np.isin(top[drop], [2, 3])


def interpolate_segments(e, over, always, most=9):
    """Spherical splines from the good channels of each segment, for up to `most` bad ones.

    `over` marks the channels above threshold per segment, `always` the channels bad throughout.
    Returns the segments, average-referenced, and which of them had too many bad channels."""
    from mne.channels.interpolation import _make_interpolation_matrix
    import mne
    pos = mne.channels.make_standard_montage("GSN-HydroCel-129").get_positions()["ch_pos"]
    pos = np.array([pos[c] for c in CHANNELS])
    centre = mne.bem.fit_sphere_to_headshape(mne.create_info(CHANNELS, FS, "eeg").set_montage(
        "GSN-HydroCel-129"), dig_kinds="auto", units="m", verbose=False)[1]
    pos = pos - centre
    e, too_many, cache = e.copy(), np.zeros(len(e), bool), {}
    for i in range(len(e)):
        b = over[i].copy()
        b[always] = True
        if b.sum() > most:
            too_many[i] = True
            b[:] = False
            b[always] = True
        if b.any():
            key = b.tobytes()
            if key not in cache:
                cache[key] = _make_interpolation_matrix(pos[~b], pos[b])
            e[i, b] = cache[key] @ e[i, ~b]
    return e - e.mean(1, keepdims=True), too_many
''')
a=s.index('        A, U, ic = artifact'); b=s.index('        out["quality"]')
s=s[:a]+'''        A, U, ic, eye_heart = artifact_components(H, good)
        del H
        ep = np.stack([Y[:, w - 100:w + 500] if w >= 100 else np.zeros((129, 600), "f4") for w in where])
        del Y
        ep = ep.astype("f8")
        ep[:, good] -= ep[:, good].mean(1, keepdims=True)
        inside, right = where >= 100, (tr.correct == 1).to_numpy()
        base = lambda e: e - e[:, :, :100].mean(2, keepdims=True)
        rest = np.ones(129, bool)
        rest[bad] = False

        def clean(which):
            g = ep.copy()
            if which.any():
                g[:, good] -= np.einsum("ck,nkt->nct", A[:, which], np.einsum("kc,nct->nkt", U[which], ep[:, good]))
            return g

        averages = {}
        for name, which in (("main", np.ones(len(U), bool)), ("eye and heart only", eye_heart),
                            ("no ica", np.zeros(len(U), bool))):
            g = clean(which)
            over = (np.abs(g).max(2) > 100) & rest
            e, many = interpolate_segments(g, over, bad)
            flat = (e.std(2) == 0).any(1)
            keep = inside & ~flat & ~many & (np.abs(e).max((1, 2)) <= 100)
            averages[name] = (base(e), keep & right)
            if name != "main":
                continue
            averages["all accepted"] = (base(e), keep)
            tr["accepted"], tr["n_interpolated"], tr["flat"] = keep, over.sum(1), flat
            # the threshold on every channel, with no interpolation inside a segment
            e, _ = interpolate_segments(g, np.zeros_like(over), bad)
            strict = inside & (np.abs(e).max((1, 2)) <= 100)
            tr["accepted_strict"] = strict
            averages["whole segment"] = (base(e), strict & right)
            averages["no rejection"] = (base(e), inside & right)
            # the threshold after the baseline correction
            g = base(g)
            e, many = interpolate_segments(g, (np.abs(g).max(2) > 100) & rest, bad)
            averages["after baseline"] = (base(e), inside & ~many & (np.abs(e).max((1, 2)) <= 100) & right)
        for name, (e, keep) in averages.items():
            for cond, cell in CONDITIONS.items():
                pick = keep & (tr.cell == cell).to_numpy()
                out[name, cond] = e[pick].mean(0).astype("f4") if pick.any() else np.full((129, 600), np.nan, "f4")
                out["n", name, cond] = int(pick.sum())
'''+s[b:]
open('mathtask.py','w').write(s)
E
cd $TMPDIR; cat > t.py <<'E'
import sys,os,time,resource;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m, numpy as np,pickle
t=time.time();r=m._process((m.list_files(),'sub-'+sys.argv[1],True))
tr=r['trials'];k=tr.cell<3
print(sys.argv[1],round(time.time()-t),'s',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2),'GB',r['quality'],k.sum(),{k[1]+k[2][:3]:v for k,v in r.items() if k[0]=='n'},'ninterp',np.percentile(tr.n_interpolated[k],[10,50,90]))
pickle.dump(r,open(f'r{sys.argv[1]}.pkl','wb'))
E
for s in 03 39 45 28; do timeout 150 v/bin/python -I t.py $s 2>&1 | tail -5 & done; wait
```

```
03 49 s 2.04 GB {'bad': ['E29'], 'n_over': 1, 'n_eye': 4, 'n_heart': 0, 'n_other': 19, 'n_iter': 35} 120 {'mainadd': 49, 'mainsub': 40, 'all acceptedadd': 54, 'all acceptedsub': 48, 'whole segmentadd': 28, 'whole segmentsub': 16, 'no rejectionadd': 54, 'no rejectionsub': 52, 'after baselineadd': 50, 'after baselinesub': 45, 'eye and heart onlyadd': 47, 'eye and heart onlysub': 39, 'no icaadd': 41, 'no icasub': 39} ninterp [ 0.  1. 10.]
45 51 s 2.06 GB {'bad': ['E55', 'E25', 'E8'], 'n_over': 3, 'n_eye': 7, 'n_heart': 0, 'n_other': 17, 'n_iter': 40} 240 {'mainadd': 45, 'mainsub': 31, 'all acceptedadd': 54, 'all acceptedsub': 46, 'whole segmentadd': 12, 'whole segmentsub': 7, 'no rejectionadd': 90, 'no rejectionsub': 75, 'after baselineadd': 62, 'after baselinesub': 42, 'eye and heart onlyadd': 40, 'eye and heart onlysub': 26, 'no icaadd': 34, 'no icasub': 20} ninterp [ 0.9  8.  68.7]
28 55 s 2.05 GB {'bad': ['E22', 'E9'], 'n_over': 2, 'n_eye': 5, 'n_heart': 0, 'n_other': 20, 'n_iter': 52} 240 {'mainadd': 35, 'mainsub': 48, 'all acceptedadd': 83, 'all acceptedsub': 86, 'whole segmentadd': 15, 'whole segmentsub': 10, 'no rejectionadd': 49, 'no rejectionsub': 62, 'after baselineadd': 44, 'after baselinesub': 58, 'eye and heart onlyadd': 31, 'eye and heart onlysub': 40, 'no icaadd': 20, 'no icasub': 18} ninterp [ 0.  2. 24.]
39 56 s 2.05 GB {'bad': ['E115', 'E22', 'E9'], 'n_over': 3, 'n_eye': 8, 'n_heart': 0, 'n_other': 20, 'n_iter': 50} 120 {'mainadd': 58, 'mainsub': 55, 'all acceptedadd': 60, 'all acceptedsub': 60, 'whole segmentadd': 54, 'whole segmentsub': 52, 'no rejectionadd': 58, 'no rejectionsub': 55, 'after baselineadd': 58, 'after baselinesub': 55, 'eye and heart onlyadd': 57, 'eye and heart onlysub': 54, 'no icaadd': 55, 'no icasub': 52} ninterp [0. 0. 0.]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > full.py <<'E'
import sys,os,time,pickle;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m
if __name__=='__main__':
    t=time.time();r=m.process_all(m.list_files(),[f'sub-{i:02d}' for i in range(1,63)],workers=4)
    pickle.dump(r,open('full.pkl','wb'));print((time.time()-t)/60,'min')
E
v/bin/python -I full.py 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; mkdir -p fs; timeout 200 v/bin/python - <<'E' 2>&1 | tail -30
import mne,os,time
t=time.time()
try:
    d=mne.datasets.fetch_fsaverage(subjects_dir=os.environ['TMPDIR']+'/fs',verbose=True); print(d,time.time()-t)
    for r,_,f in os.walk(d): print(r.split('fsaverage')[-1],f[:60])
except Exception as e: print(repr(e)[:500])
E
grep -rl "fetch_fsaverage\|sLORETA" entries/*/*.py entries/*/*.in 2>/dev/null | head
```

```
Tue Dec 29 16:59:03 UTC 2026
12.777088725566864 min
Tue Dec 29 17:11:50 UTC 2026
Shell cwd was reset to
```

```
Attempting to create new mne-python configuration file:
/home/runner/.mne/mne-python.json
Could not read the /home/runner/.mne/mne-python.json json file during the writing. Assuming it is empty. Got: Expecting value: line 1 column 1 (char 0)
179 files missing from root.txt in /tmp/claude-1001/fs
Downloading missing files remotely
Downloading data from 'https://osf.io/download/3bxqt?version=2' to file '/tmp/claude-1001/tmpht79iek6/temp.zip'.

  0%|                                               | 0.00/196M [00:00<?, ?B/s]
  0%|                                       | 80.9k/196M [00:00<05:48, 561kB/s]
  0%|                                       | 312k/196M [00:00<02:50, 1.15MB/s]
  1%|▏                                     | 1.20M/196M [00:00<00:58, 3.33MB/s]
  2%|▉                                     | 4.88M/196M [00:00<00:16, 11.7MB/s]
  6%|██▏                                   | 11.5M/196M [00:00<00:07, 26.3MB/s]
 10%|███▊                                  | 19.7M/196M [00:00<00:04, 41.3MB/s]
 15%|█████▋                                | 29.3M/196M [00:00<00:03, 53.6MB/s]
 19%|███████▍                              | 38.1M/196M [00:01<00:02, 63.2MB/s]
 24%|█████████▎                            | 47.7M/196M [00:01<00:02, 72.3MB/s]
 29%|██████████▉                           | 56.5M/196M [00:01<00:01, 76.9MB/s]
 34%|████████████▊                         | 65.7M/196M [00:01<00:01, 81.4MB/s]
 38%|██████████████▌                       | 75.2M/196M [00:01<00:01, 85.4MB/s]
[... 70 more lines not kept]
```

**Agent**

The full pass took 12.8 minutes. Checking quality and the grand average first, still without any group split.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > qc.py <<'E'
import sys,pickle,numpy as np;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m
r=pickle.load(open('full.pkl','rb'))
V=['main','all accepted','whole segment','after baseline','eye and heart only','no ica','no rejection']
for v in V:
    a=np.array([[x['n',v,c] for c in m.CONDITIONS] for x in r.values()]); print(v,a.mean(0).round(1),a.min(0),(a<10).sum(0))
low=[]
for s,x in r.items():
    t=x['trials']; f=[t.accepted[t.cell==c].mean() for c in(1,2)]
    if min(f)<.4: low.append((s,np.round(f,2)))
print('below 40%',low); print('bad ch',np.mean([len(x['quality']['bad']) for x in r.values()]),max(x['quality']['n_over'] for x in r.values()),'eye',[x['quality']['n_eye'] for x in r.values()],'heart',sum(x['quality']['n_heart'] for x in r.values()),'other',np.mean([x['quality']['n_other'] for x in r.values()]))
T=m.TIMES
for v in ('main','no rejection','no ica'):
  for c in m.CONDITIONS:
    G=np.nanmean([x[v,c] for x in r.values()],0); print(v,c)
    for roi,ch in m.ROI.items():
        w=G[np.array(ch)-1].mean(0); print(f'  {roi:16s}',' '.join(f'{w[(T>=a)&(T<a+50)].mean():6.2f}' for a in range(0,900,50)))
E
v/bin/python -I qc.py
```

```
main [42.7 40.2] [1 5] [1 1]
all accepted [59.2 57.8] [2 6] [1 1]
whole segment [22.  20.2] [0 0] [11 14]
after baseline [48.3 45.5] [2 3] [1 1]
eye and heart only [39.3 37. ] [1 4] [1 1]
no ica [25.6 24.8] [1 2] [9 8]
no rejection [56.6 54.9] [37 37] [0 0]
below 40% [('sub-40', array([0.03, 0.1 ])), ('sub-44', array([0.36, 0.33])), ('sub-45', array([0.45, 0.38])), ('sub-61', array([0.48, 0.31]))]
bad ch 1.1612903225806452 12 eye [5, 4, 4, 5, 6, 6, 5, 4, 5, 9, 6, 5, 7, 6, 4, 4, 3, 4, 4, 5, 5, 4, 5, 4, 5, 5, 6, 5, 7, 5, 11, 5, 4, 5, 4, 2, 4, 7, 8, 7, 6, 3, 6, 6, 7, 7, 4, 4, 6, 4, 4, 4, 6, 5, 4, 9, 6, 4, 5, 6, 8, 5] heart 11 other 18.629032258064516
main addition
  right frontal      0.24   0.23  -2.19  -0.17   3.29   0.14  -2.58  -2.01  -1.13  -1.50  -0.75   0.22   0.64  -0.06   0.21   1.17   1.70   1.85
  left frontal      -0.02  -0.04  -2.42  -0.46   3.17  -0.66  -3.64  -3.29  -2.60  -2.78  -2.78  -1.83  -1.31  -2.05  -2.16  -1.63  -1.37  -1.01
  fronto-central     0.22   0.28  -2.58  -0.31   4.48   0.01  -3.62  -2.95  -1.99  -2.65  -2.27  -1.18  -0.29  -1.41  -1.62  -0.62  -0.07   0.53
  right central     -0.16  -0.39  -1.42  -0.19   0.70   0.13  -0.45  -0.67  -0.23   0.32   1.06   1.62   1.62   1.58   1.71   1.95   1.94   1.83
  left central      -0.37  -0.50  -1.69   0.05   1.59   0.34  -1.06  -1.52  -0.96  -0.13  -0.13   0.33   0.47   0.18  -0.33  -0.57  -0.99  -1.02
  central           -0.54  -0.62  -1.90   0.13   1.80  -0.29  -1.35  -1.05  -0.28   1.21   1.09   1.82   2.47   2.09   1.20   1.23   1.27   1.49
  right parietal     0.01  -0.09   1.69   0.19  -2.35   1.50   4.04   2.99   2.49   3.04   3.38   2.66   1.88   2.29   2.65   2.08   1.57   1.07
  left parietal     -0.24  -0.15   1.10   0.40  -0.98   1.97   3.12   1.68   1.85   2.91   2.74   2.02   1.64   1.94   1.43   0.38  -0.59  -0.88
  centro-parietal   -0.31  -0.35   1.76   0.98  -2.52   1.18   3.68   3.19   3.32   5.23   4.66   3.79   3.72   3.97   3.11   2.05   1.23   1.11
main subtraction
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/alatorre-cruz-2022/mathtask.py <<'E'


# --- measures of the averages --------------------------------------------------

def erp_array(results, subs, rule, condition):
    """Subjects by channels by times, in microvolts."""
    return np.stack([results[s][rule, condition] for s in subs]).astype("f8")


def localizer_windows(results, subs, rule="main"):
    """Reading W2: a window half as wide as the printed range, centred on the peak that the average over
    conditions, subjects and the component's regions has inside the range, and kept inside it. The
    width is an assumption, as the paper gives no rule."""
    G = np.nanmean([erp_array(results, subs, rule, c) for c in CONDITIONS], (0, 1))
    out = {}
    for comp, (lo, hi, sign, rois) in COMPONENTS.items():
        w = np.mean([G[np.array(ROI[r]) - 1].mean(0) for r in rois], 0)
        inside = (TIMES >= lo) & (TIMES <= hi)
        peak = TIMES[inside][np.argmax(sign * w[inside])]
        half = (hi - lo) / 4
        centre = np.clip(peak, lo + half, hi - half)
        out[comp] = (centre - half, centre + half)
    return out


def measures(X, component, roi, window=None):
    """Mean amplitude, latency per sensor then averaged (L1), latency of the region's average (L2)."""
    lo, hi, sign, _ = COMPONENTS[component]
    lo, hi = window or (lo, hi)
    inside = (TIMES >= lo) & (TIMES <= hi)
    R = X[:, np.array(ROI[roi]) - 1][:, :, inside]
    t = TIMES[inside]
    return dict(amplitude=R.mean((1, 2)), L1=t[(sign * R).argmax(2)].mean(1), L2=t[(sign * R.mean(1)).argmax(1)])


# --- statistics ------------------------------------------------------------------

def anova(y, weight, skill):
    """Two-way between-subject ANOVA, F(1, n - 4), with type III and type II sums of squares.

    Equals the between-subject part of the paper's design (the claims file, SHARED TEST)."""
    from scipy.stats import f as F
    y, a = np.asarray(y, float), np.where(np.asarray(weight) == "obese", 1.0, -1.0)
    b = np.where(np.asarray(skill) == "low", 1.0, -1.0)
    ok = np.isfinite(y)
    y, a, b = y[ok], a[ok], b[ok]
    one = np.ones(len(y))
    sse = lambda *c: np.sum((y - np.stack(c, 1) @ np.linalg.lstsq(np.stack(c, 1), y, rcond=None)[0]) ** 2)
    full, df = sse(one, a, b, a * b), len(y) - 4
    main = sse(one, a, b)
    out = dict(df=df)
    for name, three, two in (("weight", sse(one, b, a * b) - full, sse(one, b) - main),
                             ("skill", sse(one, a, a * b) - full, sse(one, a) - main),
                             ("interaction", main - full, main - full)):
        f3, f2 = three / (full / df), two / (full / df)
        out[name] = dict(F=f3, p=F.sf(f3, 1, df), p_type2=F.sf(f2, 1, df))
    return out


def tukey_weight(y, weight, skill, level):
    """Obese minus non-obese within a skill level: difference, p with two groups (reading a), and Tukey's
    p with all four groups (reading b)."""
    from scipy.stats import f_oneway, studentized_range
    y, weight, skill = map(np.asarray, (y, weight, skill))
    g = {(w, s): y[(weight == w) & (skill == s)] for w in ("obese", "non-obese") for s in ("low", "high")}
    o, n = g["obese", level], g["non-obese", level]
    df = sum(map(len, g.values())) - 4
    mse = sum(((v - v.mean()) ** 2).sum() for v in g.values()) / df
    q = abs(o.mean() - n.mean()) / np.sqrt(mse / 2 * (1 / len(o) + 1 / len(n)))
    return o.mean() - n.mean(), f_oneway(o, n).pvalue, studentized_range.sf(q, 4, df)


def fdr(p):
    from scipy.stats import false_discovery_control
    return false_discovery_control(np.asarray(p, float))


def erp_tests(results, people, rule="main", windows=None):
    """Every ANOVA of the paper's ERP analysis: one row per condition, component, region, measure, effect."""
    rows = []
    subs = list(people.participant_id)
    for cond in CONDITIONS:
        X = erp_array(results, subs, rule, cond)
        for comp, (_, _, _, rois) in COMPONENTS.items():
            for roi in rois:
                for meas, y in measures(X, comp, roi, windows and windows[comp]).items():
                    a = anova(y, people.weight, people.skill)
                    m = {f"{w} {s}".strip(): np.nanmean(y[((people.weight == w) & ((people.skill == s) | (s == ""))).to_numpy()])
                         for w in ("obese", "non-obese") for s in ("", "low", "high")}
                    for effect in ("weight", "skill", "interaction"):
                        rows.append(dict(condition=cond, component=comp, roi=roi, measure=meas, effect=effect,
                                         F=a[effect]["F"], p=a[effect]["p"], p_type2=a[effect]["p_type2"], **m))
    d = pd.DataFrame(rows)
    d["p_fdr_rois"] = d.groupby(["condition", "component", "measure", "effect"]).p.transform(fdr)
    used = d.measure != "L2"
    d.loc[used, "p_fdr_all"] = d[used].groupby("condition").p.transform(fdr)
    d.loc[~used, "p_fdr_all"] = d[d.measure != "L1"].groupby("condition").p.transform(fdr)
    return d
E
cd $TMPDIR; cat > st.py <<'E'
import sys,pickle,numpy as np,pandas as pd;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m
pd.set_option('display.width',220,'display.max_columns',30,'display.max_rows',200)
r=pickle.load(open('full.pkl','rb')); P=m.participants(m.list_files()); 
low=[s for s,x in r.items() if min(x['trials'].accepted[x['trials'].cell==c].mean() for c in(1,2))<.4]
K=P[~P.participant_id.isin(low)].reset_index(drop=True); print(len(K),K.groupby(['weight','skill']).size().to_dict())
W2=m.localizer_windows(r,list(K.participant_id)); print(W2)
for c in m.CONDITIONS:
    G=m.erp_array(r,list(K.participant_id),'main',c).mean(0);T=m.TIMES
    print(c,{k:round(np.mean([G[np.array(m.ROI[q])-1][:,(T>=lo)&(T<=hi)].mean() for q in rr]),2) for k,(lo,hi,s,rr) in m.COMPONENTS.items()}, 'Cz-ref N400',round(np.mean([(G-G[128])[np.array(m.ROI[q])-1][:,(T>=300)&(T<=500)].mean() for q in m.POSTERIOR]),2))
key=[('P300','left frontal','L'),('N400','right central','L'),('N400','central','L'),('N400','left parietal','amplitude'),('N400','centro-parietal','amplitude')]
from scipy.stats import pearsonr
for ppl,nm in((K,'58'),(P,'62')):
  for rule in(['main','whole segment','after baseline','eye and heart only','no ica','no rejection'] if nm=='58' else ['main','no rejection']):
    for wn,w in(('W1',None),('W2',W2)):
        d=m.erp_tests(r,ppl,rule,w)
        print('##',nm,rule,wn,'unc<.05:',{c:int((g.p<.05).sum()) for c,g in d[d.measure!='L2'].groupby('condition')},'fdr rois<.05',{c:int((g.p_fdr_rois<.05).sum()) for c,g in d[d.measure!='L2'].groupby('condition')},'of',(d.measure!='L2').sum()//2)
        q=d[(d.condition=='subtraction')]
        for comp,roi,ms in key:
            z=q[(q.component==comp)&(q.roi==roi)&q.measure.str.startswith(ms)]
            for me,g in z.groupby('measure'):
                g=g.set_index('effect'); a=g.iloc[0]
                print(f"  {comp} {roi:15s} {me:9s} O {a['obese']:.2f} N {a['non-obese']:.2f} OL {a['obese low']:.2f} NL {a['non-obese low']:.2f} OH {a['obese high']:.2f} NH {a['non-obese high']:.2f} | pW {g.p.weight:.3f} pS {g.p.skill:.3f} pI {g.p.interaction:.3f}")
        X=m.erp_array(r,list(ppl.participant_id),rule,'subtraction');y=m.measures(X,'N400','left parietal',w and w['N400'])['amplitude'];L=((ppl.skill=='low')&np.isfinite(y)).to_numpy();print('   BMI r',pearsonr(ppl.BMI[L],y[L]))
        if rule=='main': print(d[(d.p_fdr_rois<.05)][['condition','component','roi','measure','effect','p','p_fdr_rois','p_fdr_all']].to_string())
E
v/bin/python -I st.py
```

```
58 {('non-obese', 'high'): 16, ('non-obese', 'low'): 15, ('obese', 'high'): 15, ('obese', 'low'): 12}
{'P150': (np.float64(150.0), np.float64(200.0)), 'P300': (np.float64(200.0), np.float64(300.0)), 'N400': (np.float64(340.0), np.float64(440.0))}
addition {'P150': np.float64(-1.39), 'P300': np.float64(-0.83), 'N400': np.float64(1.25)} Cz-ref N400 1.69
subtraction {'P150': np.float64(-1.39), 'P300': np.float64(-0.54), 'N400': np.float64(1.01)} Cz-ref N400 1.8
## 58 main W1 unc<.05: {'addition': 1, 'subtraction': 8} fdr rois<.05 {'addition': 0, 'subtraction': 3} of 72
  P300 left frontal    L1        O 225.41 N 225.27 OL 220.67 NL 222.91 OH 229.20 NH 227.48 | pW 0.953 pS 0.147 pI 0.658
  P300 left frontal    L2        O 222.07 N 229.74 OL 220.50 NL 226.27 OH 223.33 NH 233.00 | pW 0.250 pS 0.475 pI 0.770
  N400 right central   L1        O 383.03 N 379.74 OL 381.33 NL 377.96 OH 384.38 NH 381.41 | pW 0.759 pS 0.754 pI 0.985
  N400 right central   L2        O 387.70 N 380.26 OL 402.67 NL 378.67 OH 375.73 NH 381.75 | pW 0.538 pS 0.414 pI 0.305
  N400 central         L1        O 360.01 N 369.04 OL 363.33 NL 376.84 OH 357.35 NH 361.73 | pW 0.401 pS 0.322 pI 0.667
  N400 central         L2        O 354.15 N 368.97 OL 352.50 NL 374.67 OH 355.47 NH 363.62 | pW 0.235 pS 0.750 pI 0.581
  N400 left parietal   amplitude O 2.40 N 2.29 OL 2.86 NL 2.38 OH 2.04 NH 2.20 | pW 0.800 pS 0.428 pI 0.604
  N400 centro-parietal amplitude O 3.34 N 3.27 OL 4.03 NL 2.05 OH 2.79 NH 4.41 | pW 0.853 pS 0.561 pI 0.065
   BMI r PearsonRResult(statistic=np.float64(0.29456403302721446), pvalue=np.float64(0.13583177266366478))
       condition component             roi measure       effect         p  p_fdr_rois  p_fdr_all
122  subtraction      P150    left frontal      L1  interaction  0.030541    0.048542   0.438963
131  subtraction      P150  fronto-central      L1  interaction  0.032362    0.048542   0.438963
203  subtraction      N400   left parietal      L1  interaction  0.005845    0.035070   0.420
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/alatorre-cruz-2022/mathtask.py <<'E'


# --- sources ---------------------------------------------------------------------

def cortical_model(folder):
    """Lead field of the fsaverage template: 5 mm cortical voxels by 3 orientations, 129 sensors.

    Stands in for LORETA-KEY's head model (MNI template, 6239 cortical voxels of 5 mm; Source Analyses).
    The template, its boundary element model and its atlases come with MNE. A voxel's region is its
    label in the Desikan-Killiany atlas; its Brodmann area is that of the nearest vertex of the white
    surface in the PALS-B12 atlas."""
    import mne
    import nibabel as nib
    from scipy.spatial import cKDTree
    from pathlib import Path
    fs = Path(mne.datasets.fetch_fsaverage(subjects_dir=folder, verbose="ERROR"))
    src = mne.read_source_spaces(fs / "bem" / "fsaverage-vol-5-src.fif", verbose=False)
    seg = nib.load(fs / "mri" / "aparc+aseg.mgz")
    data = np.asarray(seg.dataobj)
    to_vox = np.linalg.inv(seg.header.get_vox2ras_tkr())
    rr = src[0]["rr"] * 1000                                       # surface coordinates, mm
    ijk = np.round(rr @ to_vox[:3, :3].T + to_vox[:3, 3]).astype(int)
    ijk = np.clip(ijk, 0, 255)
    label = data[tuple(ijk.T)]
    keep = (src[0]["inuse"] > 0) & (label > 1000) & (label < 2036) & (label != 1004) & (label != 2004)
    src[0]["inuse"] = keep.astype(int)
    src[0]["vertno"], src[0]["nuse"] = np.where(keep)[0], int(keep.sum())
    info = mne.create_info(CHANNELS, FS, "eeg")
    info.set_montage("GSN-HydroCel-129")
    with info._unlock():
        info["custom_ref_applied"] = 0
    raw = mne.io.RawArray(np.zeros((129, 10)), info, verbose=False).set_eeg_reference(projection=True, verbose=False)
    fwd = mne.make_forward_solution(raw.info, fs / "bem" / "fsaverage-trans.fif", src,
                                    fs / "bem" / "fsaverage-5120-5120-5120-bem-sol.fif", meg=False,
                                    mindist=0, verbose="ERROR")
    vert = fwd["src"][0]["vertno"]
    names = {}
    for hemi, base in (("lh", 1000), ("rh", 2000)):
        ctab = nib.freesurfer.read_annot(fs / "label" / f"{hemi}.aparc.annot")[2]
        names.update({base + i: f"{hemi} {n.decode() if isinstance(n, bytes) else n}" for i, n in enumerate(ctab)})
    region = np.array([names[v] for v in label[vert]])
    brodmann = np.empty(len(vert), object)
    for hemi in ("lh", "rh"):
        xyz = nib.freesurfer.read_geometry(fs / "surf" / f"{hemi}.white")[0]
        lab, _, nm = nib.freesurfer.read_annot(fs / "label" / f"{hemi}.PALS_B12_Brodmann.annot")
        mine = np.char.startswith(region.astype(str), hemi)
        near = cKDTree(xyz).query(rr[vert][mine])[1]
        brodmann[mine] = [nm[i].decode() for i in lab[near]]
    mni = mne.vertex_to_mni  # noqa: F841 (surface sources only; volume positions are converted below)
    tal = mne.read_talxfm("fsaverage", fs.parent, verbose=False)["trans"].copy()
    ras = nib.affines.apply_affine(seg.header.get_vox2ras() @ np.linalg.inv(seg.header.get_vox2ras_tkr()), rr[vert])
    xyz_mni = nib.affines.apply_affine(tal, ras / 1000 if abs(tal[:3, 3]).max() < 1 else ras)
    if abs(xyz_mni).max() < 1:
        xyz_mni = xyz_mni * 1000
    return fwd["sol"]["data"].astype("f8"), region, brodmann.astype(str), xyz_mni


def sloreta(L, snr=3.0):
    """sLORETA (Pascual-Marqui 2002): returns f(V), the standardized current density amplitude per voxel
    of average-referenced potentials V (..., 129). The regularization, not given in the paper, is
    trace(K K') / (n - 1) / snr**2, with an SNR of 3, MNE's default for averages."""
    n = len(L)
    C = np.eye(n) - 1 / n
    K = C @ L
    K = K / np.sqrt(np.mean(K ** 2))
    M = K @ K.T
    T = K.T @ np.linalg.pinv(M + np.trace(M) / (n - 1) / snr ** 2 * C, rcond=1e-10)
    nv = K.shape[1] // 3
    R = np.einsum("vin,nvj->vij", T.reshape(nv, 3, n), K.reshape(n, nv, 3))
    val, vec = np.linalg.eigh((R + R.transpose(0, 2, 1)) / 2)
    white = np.einsum("vij,vj,vkj->vik", vec, val ** -0.5, vec)
    B = np.einsum("vij,vjn->vin", white, T.reshape(nv, 3, n)).reshape(3 * nv, n)

    def f(V):
        J = V @ C @ B.T
        return np.sqrt((J.reshape(*V.shape[:-1], nv, 3) ** 2).sum(-1))
    return f


def max_t(Y, first, seed, n_perm=5000):
    """Independent-groups t (first minus second) for every column of Y, and the permutation
    distribution of its largest absolute value. Subjects are rows."""
    from threadpoolctl import threadpool_limits
    Y = (Y - Y.mean(0)).astype("f4")
    n, n1 = len(Y), int(first.sum())
    n2 = n - n1
    ss = (Y ** 2).sum(0)
    rng = np.random.default_rng(seed)
    G = np.zeros((n_perm + 1, n), "f4")
    G[0] = first
    for i in range(1, n_perm + 1):
        G[i, rng.permutation(n)[:n1]] = 1

    def t_of(S):                                   # S is the sum of the first group; column means are 0
        d = S * (1 / n1 + 1 / n2)
        within = ss - S ** 2 * (1 / n1 + 1 / n2)
        return d / np.sqrt(within / (n - 2) * (1 / n1 + 1 / n2))
    t = t_of(G[0] @ Y)
    top = np.empty(n_perm)
    with threadpool_limits(4):
        for i in range(0, n_perm, 100):
            top[i:i + 100] = np.abs(t_of(G[i + 1:i + 101] @ Y)).max(1)
    return t, top
E
cd $TMPDIR; cat > src.py <<'E'
import sys,pickle,time,os,zlib,numpy as np;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m
t0=time.time();L,reg,ba,xyz=m.cortical_model(os.environ['TMPDIR']+'/fs');print(L.shape,time.time()-t0,xyz.min(0),xyz.max(0))
i=(reg=='lh superiorparietal');print(i.sum(),xyz[i].mean(0),(np.char.find(ba,'5')>=0).sum(),np.unique(ba)[:60])
f=m.sloreta(L)
# localisation check: noiseless point sources
nv=L.shape[1]//3; pick=np.arange(0,nv,97); V=np.array([L[:,3*k]-L[:,3*k].mean() for k in pick]); g=m.sloreta(L,1e3); print('max at source, zero error',np.mean(g(V).argmax(1)==pick), 'median err mm at snr3',np.median(np.linalg.norm(xyz[f(V).argmax(1)]-xyz[pick],axis=1)))
r=pickle.load(open('full.pkl','rb'));P=m.participants(m.list_files());low=['sub-40','sub-44','sub-45','sub-61'];K=P[~P.participant_id.isin(low)]
T=m.TIMES
for sk in('high','low'):
  Q=K[K.skill==sk]; first=(Q.weight=='obese').to_numpy()
  for c in m.CONDITIONS:
    X=m.erp_array(r,list(Q.participant_id),'main',c)
    for comp,(lo,hi,_,_) in m.COMPONENTS.items():
        w=(T>=lo)&(T<=hi); Y=f(X[:,:,w].mean(2))
        for nm,y in(('raw',Y),('log',np.log(Y))):
            t,top=m.max_t(y,first,1); k=np.abs(t).argmax(); print(sk,c,comp,nm,round(float(t[k]),2),reg[k],ba[k],xyz[k].round(),'p',(1+(top>=abs(t[k])-1e-6).sum())/5001,'crit',np.quantile(top,.95).round(2))
Q=K[K.skill=='high'];first=(Q.weight=='obese').to_numpy();t1=time.time()
X=m.erp_array(r,list(Q.participant_id),'main','subtraction')[:,:,(T>=200)&(T<=400)]
Y=f(X.transpose(0,2,1)).astype('f4');print(Y.shape);t,top=m.max_t(Y.reshape(len(Y),-1),first,1);k=np.abs(t).argmax();fr,v=divmod(k,nv);print('b',t[k],reg[v],ba[v],200+2*fr,(1+(top>=abs(t[k])-1e-6).sum())/5001,time.time()-t1)
E
time timeout 600 v/bin/python -I src.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; date -u; cat > beh2.py <<'E'
import sys,pickle,numpy as np,pandas as pd;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m
from scipy.stats import ttest_ind,chi2_contingency
r=pickle.load(open('full.pkl','rb'));P=m.participants(m.list_files())
T={s:x['trials'] for s,x in r.items()}
def a(y): 
    q=m.anova(y,P.weight,P.skill); return {k:(round(q[k]['F'],2),round(q[k]['p'],4),round(q[k]['p_type2'],4)) for k in('weight','skill','interaction')}
for c,cell in m.CONDITIONS.items():
    g=[t[t.cell==cell] for t in T.values()]
    print(c,'RTcorrect',a([x.rt[x.correct==1].mean() for x in g]),'\n RTall',a([x.rt[x.rt>0].mean() for x in g]))
    print(' acc all',a([np.arcsin(np.sqrt(x.correct.mean())) for x in g]),'\n acc answered',a([np.arcsin(np.sqrt(x.correct[x.rt>0].mean())) for x in g]))
    ac=np.array([x.accepted.mean() for x in g]);ok=(P.weight=='obese').to_numpy();print(' seg',ttest_ind(ac[ok],ac[~ok]),ac[ok].mean(),ac[~ok].mean()); acc=np.array([(x.accepted&(x.correct==1)).sum()/len(x) for x in g]);print(' correct seg',ttest_ind(acc[ok],acc[~ok]))
print('age',a(P.Age),'bmi',a(P.BMI)); print(chi2_contingency(pd.crosstab(P.weight,P.Gender),correction=False)[:2],chi2_contingency(pd.crosstab(P.skill,P.Gender),correction=False)[:2])
lag=[]
for s,x in r.items():
    t=x['trials'];e=x['events_tsv']
    d=(t.resp_ms-t.rt)[t.rt>0]; 
    if len(e)==len(t):
        z=e.onset.values-t['sample'].values*2; lag.append((s,z.min(),z.max(),e.onset.max()/1000,x['shape'][1]/500,d.median()))
L=pd.DataFrame(lag,columns='s offmin offmax lastonset_s dur_s respdiff'.split()); print(L.describe().round(1)); print((L.lastonset_s>L.dur_s).sum(),L[L.lastonset_s<=L.dur_s])
x=r['sub-06'];t=x['trials'];e=x['events_tsv']; n=next(i for i in range(239) if e.RT[i]!=t.rt[i]);print('06 first diff',n,t.iloc[n].to_dict(),(e.RT.values==np.delete(t.rt.values,n)).all())
print({c:len(m.read_tsv(m.list_files(),f'sub-01/eeg/sub-01_task-math_{c}.tsv')) for c in('channels','electrodes')})
E
v/bin/python -I beh2.py
```

```
(129, 7944) 4.759909629821777 [ -64.99999762 -100.00000149  -45.00000179] [64.99999762 64.99999762 75.00000298]
55 [-21.81818167 -63.00000027  48.54545395] 87 ['???' '????' 'Brodmann.1' 'Brodmann.10' 'Brodmann.11' 'Brodmann.17'
 'Brodmann.18' 'Brodmann.19' 'Brodmann.2' 'Brodmann.20' 'Brodmann.21'
 'Brodmann.22' 'Brodmann.23' 'Brodmann.24' 'Brodmann.25' 'Brodmann.26'
 'Brodmann.27' 'Brodmann.28' 'Brodmann.29' 'Brodmann.3' 'Brodmann.30'
 'Brodmann.31' 'Brodmann.32' 'Brodmann.33' 'Brodmann.35' 'Brodmann.36'
 'Brodmann.37' 'Brodmann.38' 'Brodmann.39' 'Brodmann.4' 'Brodmann.40'
 'Brodmann.41' 'Brodmann.42' 'Brodmann.43' 'Brodmann.44' 'Brodmann.45'
 'Brodmann.46' 'Brodmann.47' 'Brodmann.5' 'Brodmann.6' 'Brodmann.7'
 'Brodmann.8' 'Brodmann.9' 'MEDIAL.WALL']
max at source, zero error 1.0 median err mm at snr3 0.0
high addition P150 raw -2.14 rh superiorfrontal Brodmann.10 [15. 65. 15.] p 0.9570085982803439 crit 4.12
high addition P150 log -2.32 rh superiorfrontal Brodmann.9 [10. 65. 20.] p 0.913617276544691 crit 4.2
high addition P300 raw -3.13 lh lateraloccipital Brodmann.19 [-35. -90.  10.] p 0.3743251349730054 crit 4.14
high addition P300 log -3.09 lh postcentral Brodmann.2 [-60. -20.  25.] p 0.4355128974205159 crit 4.23
high addition N400 raw -3.27 rh rostralmiddlefrontal Brodmann.11 [35. 55. -5.] p 0.277744451109778 crit 4.16
high addition N400 log -3.26 rh rostralmiddlefrontal Brodmann.10 [35. 50. 15.] p 0.3215356928614277 crit 4.26
high subtraction P150 raw -3.21 lh lingual Brodmann.18 [ -5. -90. -10.] p 0.33933213357328534 crit 4.13
high subtraction P150 log 2.82 rh superiorfrontal Brodmann.8 [ 5. 35. 45.] p 0.6744651069786043 crit 4.3
high subtraction P300 raw -2.93 lh lateralorbitofrontal Brodmann.11 [-25.  40. -15.] p 0.5380923815236952 crit 4.24
[... 22 more lines not kept]
```

```
Exit code 1
Tue Dec 29 17:14:23 UTC 2026
addition RTcorrect {'weight': (np.float64(1.53), np.float64(0.2208), np.float64(0.2207)), 'skill': (np.float64(98.05), np.float64(0.0), np.float64(0.0)), 'interaction': (np.float64(0.0), np.float64(0.9698), np.float64(0.9698))} 
 RTall {'weight': (np.float64(1.12), np.float64(0.2947), np.float64(0.2943)), 'skill': (np.float64(105.17), np.float64(0.0), np.float64(0.0)), 'interaction': (np.float64(0.04), np.float64(0.8372), np.float64(0.8372))}
 acc all {'weight': (np.float64(0.01), np.float64(0.939), np.float64(0.9404)), 'skill': (np.float64(3.92), np.float64(0.0525), np.float64(0.0554)), 'interaction': (np.float64(0.2), np.float64(0.6577), np.float64(0.6577))} 
 acc answered {'weight': (np.float64(0.1), np.float64(0.7542), np.float64(0.7544)), 'skill': (np.float64(1.84), np.float64(0.18), np.float64(0.1804)), 'interaction': (np.float64(0.0), np.float64(0.9475), np.float64(0.9475))}
 seg TtestResult(statistic=np.float64(-0.18388164548809857), pvalue=np.float64(0.854726345309137), df=np.float64(60.0)) 0.7486590038314177 0.7573232323232323
 correct seg TtestResult(statistic=np.float64(-0.010602251905081513), pvalue=np.float64(0.991575959780254), df=np.float64(60.0))
subtraction RTcorrect {'weight': (np.float64(2.27), np.float64(0.1371), np.float64(0.1369)), 'skill': (np.float64(107.71), np.float64(0.0), np.float64(0.0)), 'interaction': (np.float64(0.03), np.float64(0.8678), np.float64(0.8678))} 
 RTall {'weight': (np.float64(2.31), np.float64(0.1339), np.float64(0.1336)), 'skill': (np.float64(90.9), np.float64(0.0), np.float64(0.0)), 'interaction': (np.float64(0.08), np.float64(0.7738), np.float64(0.7738))}
 acc all {'weight': (np.float64(0.93), np.float64(0.3383), np.float64(0.3389)), 'skill': (np.float64(3.79), np.float64(0.0564), np.float64(0.0583)), 'interaction': (np.float64(0.09), np.float64(0.7666), np.float64(0.7666))} 
 acc answered {'weight': (np.float64(0.72), np.float64(0.3991), np.float64(0.399)), 'skill': (np.float
[... 21 more lines not kept]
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

**Message**

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/c1f1f1de1dfcd26f927b32a71a0a6ea2/dataviz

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
python3 - <<'E'
import json
d=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(d,indent=0)[:9000])
E
python3 - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:7]: print(c.cell_type,c.metadata.get('tags'),c.source[:1500],'\n---')
E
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
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -A14 "categorical" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | grep '#' | head -12
cd entries/alatorre-cruz-2022; python3 - <<'E'
s=open('mathtask.py').read()
a=s.index("    mni = mne.vertex_to_mni"); b=s.index("    return fwd[\"sol\"][\"data\"]")
s=s[:a]+s[b:].replace("brodmann.astype(str), xyz_mni","brodmann.astype(str), rr[vert]",1)
s=s.replace("surface in the PALS-B12 atlas.\"\"\"","surface in the PALS-B12 atlas. Positions are in fsaverage surface coordinates (close to MNI305), mm.\"\"\"")
s=s.replace("def process_all(files, subs, eeg=True, workers=3):\n    \"\"\"Every subject, in parallel; three at a time stay under 12 GB.\"\"\"","def process_all(files, subs, eeg=True, workers=4):\n    \"\"\"Every subject, in parallel; each process peaks near 2.1 GB.\"\"\"")
s=s.replace("""- Components are chosen by ICLabel (the classifier that comes with EEGLAB 2019) when their most
  probable class is "eye blink" or "heart beat"; the eye class covers movements as well.
""","""- Components are chosen by ICLabel (EEGLAB's component classifier, by its Python port) when their most
  probable class is an artifact: eye, heart, muscle, line noise or channel noise. The paper names eye
  movements, blinks and heart rhythm, and adds "components with wave morphology and topographical
  location commonly associated with EEG artifacts". Eye and heart alone is run as a variant.
""")
s=s.replace("- The visual inspection of segments has no substitute here.","""- Inside a segment, channels above 100 microvolts are interpolated while fewer than ten channels are bad,
  the paper's limit for a recording; the segment is dropped when ten or more are, or when a channel is
  still above 100 microvolts. The rule as printed (any channel drops the segment) is run as a variant; it
  keeps far fewer segments than the paper reports. The rule was set on the number of segments kept in
  four subjects, before any comparison of groups.
- The visual inspection of segments has no substitute here.""")
s+='''

# --- checks ------------------------------------------------------------------------

def best_lag(results, subs, rule="no rejection", reach=50):
    """For each subject, the shift (ms) that best aligns its average, over both conditions and all
    channels, with the mean of the other subjects. Near 0 when events and EEG share a clock."""
    X = np.mean([erp_array(results, subs, rule, c) for c in CONDITIONS], 0)[:, :, 100:350]
    total, out = X.sum(0), []
    for x in X:
        g = (total - x) / (len(X) - 1)
        r = [np.corrcoef(x[:, reach + k:200 - 0 + k].ravel() if k < reach else x[:, reach + k:].ravel(),
                         g[:, reach:200].ravel())[0, 1] for k in range(-reach, reach + 1)]
        out.append((2 * (int(np.argmax(r)) - reach), max(r), r[reach]))
    return pd.DataFrame(out, columns=["lag_ms", "r_best", "r_zero"], index=subs)


def kmeans_groups(V, people, rt, seed):
    """k = 2 within each weight group, 100 random starts, the cluster with the shorter RT being "high"."""
    from sklearn.cluster import KMeans
    out = pd.Series("", index=people.index)
    for w in ("obese", "non-obese"):
        i = (people.weight == w).to_numpy()
        lab = KMeans(2, n_init=100, random_state=seed % 2 ** 32).fit(np.asarray(V)[i]).labels_
        fast = int(np.argmin([rt[i][lab == k].mean() for k in (0, 1)]))
        out[i] = np.where(lab == fast, "high", "low")
    return out
'''
s=s.replace("x[:, reach + k:200 - 0 + k].ravel() if k < reach else x[:, reach + k:].ravel()","x[:, reach + k:200 + k].ravel()")
open('mathtask.py','w').write(s)
E
cat > requirements.in <<'E'
matplotlib
mne
mne-icalabel
nibabel
numpy
onnxruntime
pandas
python-picard
scikit-learn
scipy
threadpoolctl
E
cat > entry.yaml <<'E'
schema_version: 1
name: alatorre-cruz-2022
type: reproduction
title: Obesity, math skill and arithmetic ERPs in preteens (Alatorre-Cruz et al. 2022)
description: Tests the findings of Alatorre-Cruz et al. (2022) on OpenNeuro ds004019, the raw 128-channel
  EEG of 62 obese and non-obese preteens in an arithmetic task. It checks the math skill groups,
  accuracy and response times, the P150, P300 and arithmetic N400 of addition and subtraction, and
  their sources. The CAS and psychometric scores, socioeconomic status and BMI percentile are not in the
  dataset.
license: Apache-2.0
notebooks:
- path: reproduce_alatorre_cruz_2022.ipynb
  title: Reproducing Alatorre-Cruz et al. (2022) from ds004019
  runtime_minutes: 16
helpers:
- mathtask.py
related:
- id: openneuro:ds004019/1.0.0
  relation: uses_data
- id: doi:10.3389/fnhum.2022.760234
  relation: reproduces
E
cd ../..; python tools/entry.py lock entries/alatorre-cruz-2022 2>&1 | tail -3
cd $TMPDIR; cat > lag.py <<'E'
import sys,pickle,os;sys.path.insert(0,'entries/alatorre-cruz-2022')
import mathtask as m
r=pickle.load(open('full.pkl','rb'));d=m.best_lag(r,list(r));print(d.describe(),d[d.lag_ms.abs()>16]); print(m.cortical_model(os.environ['TMPDIR']+'/fs')[3].min(0))
E
v/bin/python -I lag.py
```

```
21:  --series-1:       #257de0;   /* categorical slot 1 */
27-    --surface-1:      #191919;
28-    --text-primary:   #efefef;
29-    --text-secondary: #9c9c9c;
30-    --series-1:       #338ced;
35-  --surface-1:      #191919;
47:## Categorical palette
54-| 1 | blue | `#257de0` | `#338ced` |
55-| 2 | orange | `#f47230` | `#e76624` |
56-| 3 | aqua | `#00b894` | `#00a888` |
57-| 4 | yellow | `#f2a600` | `#d28e05` |
58-| 5 | magenta | `#ee7fac` | `#e24d8b` |
wrote alatorre-cruz-2022/requirements.lock.txt (Python 3.13, with hashes)
          lag_ms     r_best     r_zero
count  62.000000  62.000000  62.000000
mean   -0.612903   0.498600   0.482898
std     9.502985   0.206346   0.207884
min   -30.000000  -0.122286  -0.123824
25%    -6.000000   0.398842   0.365240
50%     0.000000   0.557638   0.537058
[... 9 more lines not kept]
```

**Agent**

The clock check works: the median best lag is 0 ms. Writing the notebook's code cells now, and running them against the cached averages before writing conclusions.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cd $TMPDIR/nb; cat > cells.py <<'E'
C=[]  # (key, tag, code)
def c(key,tag,code): C.append((key,tag,code.strip('\n')))
c('setup',None,'''
import tempfile
import time
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import mathtask as mt

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
BLUE, ORANGE, INK = "#257de0", "#f47230", "#444444"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": INK,
                     "axes.grid": True, "grid.color": "#e6e6e6", "lines.linewidth": 2, "legend.frameon": False})

started = time.time()
files = mt.list_files()
people = mt.participants(files)
subjects = list(people.participant_id)
results = mt.process_all(files, subjects)
print(f"{len(results)} recordings of {mt.DATASET} {mt.VERSION} read and reduced in {(time.time() - started) / 60:.1f} min")


def seed_of(claim):
    return zlib.crc32(b"alatorre-cruz-2022/" + claim.encode())


def show_anova(name, y, who=None):
    who = people if who is None else who
    a = mt.anova(y, who.weight, who.skill)
    print(f"  {name}: " + "; ".join(f"{k} F(1,{a['df']}) = {a[k]['F']:.2f}, p = {a[k]['p']:.4g} (type II {a[k]['p_type2']:.4g})"
                                    for k in ("weight", "skill", "interaction")))
    return a


def four(y, who=None):
    who = people if who is None else who
    y = np.asarray(y, float)
    return {f"{w} {s}": round(float(np.nanmean(y[((who.weight == w) & (who.skill == s)).to_numpy()])), 2)
            for s in ("low", "high") for w in ("obese", "non-obese")}
''')
c('ids',None,'''
print("Checksum id of each file read:")
for name, f in files.items():
    if name in ("participants.tsv", "participants.json") or name.endswith(("_eeg.set", "_events.tsv")):
        print(name.split("/")[-1], f["id"])
''')
c('sanity1','sanity','''
print("Files in the snapshot:", len(files), "; bytes:", sum(f["size"] for f in files.values()))
print(people.groupby(["weight", "skill"]).agg(n=("BMI", "size"), BMI_mean=("BMI", "mean"), BMI_sd=("BMI", "std"),
      BMI_min=("BMI", "min"), BMI_max=("BMI", "max"), age_mean=("Age", "mean"),
      male=("Gender", lambda g: (g == "M").sum()), female=("Gender", lambda g: (g == "F").sum())).round(2).to_string())
print("Ages in the file:", sorted(people.Age.unique()), "(whole years; the paper has mean 9.70, SD 0.53)")
print("Columns of participants.tsv:", [c for c in people.columns if c not in ("weight", "skill")])
info = pd.DataFrame([dict(sub=s, script=r["info"]["script"], cells=str(r["info"]["cells"]), fs=r["srate"],
                          channels=r["shape"][0], minutes=r["shape"][1] / r["srate"] / 60, trials=len(r["trials"]),
                          net_station=r["info"]["net_station_subject"]) for s, r in results.items()])
print("\\nSampling rate:", info.fs.unique(), "; channels:", info.channels.unique(), "; minutes:", info.minutes.min().round(1), "to", info.minutes.max().round(1))
print("Cell names:", info.cells.unique())
print("Distinct Net Station subject numbers:", info.net_station.nunique())
print("Trials per recording:", info.trials.value_counts().to_dict())
T = pd.concat([r["trials"].assign(sub=s) for s, r in results.items()])
print("RT where a response was made: min, median, max ms:", T.rt[T.rt > 0].min(), T.rt[T.rt > 0].median(), T.rt.max(),
      "; no response:", int((T.rt == 0).sum()), "of", len(T), "; RT above 1400 ms:", int((T.rt > 1400).sum()))
print("Largest difference between the RT value and the time from the choices to the response event:",
      f"{(T.resp_ms - T.rt)[T.rt > 0].abs().max():.1f} ms")
''')
c('sanity2','sanity','''
q = pd.DataFrame([dict(sub=s, **r["quality"]) for s, r in results.items()])
q["n_bad"] = q.bad.map(len)
print("Per recording, mean (range):", {k: f"{q[k].mean():.1f} ({q[k].min()} to {q[k].max()})"
      for k in ("n_bad", "n_over", "n_eye", "n_heart", "n_other", "n_iter")})
RULES = ["main", "all accepted", "eye and heart only", "after baseline", "whole segment", "no ica", "no rejection"]
print("\\nSegments averaged per subject (all accepted: before keeping correct trials only):")
print(pd.DataFrame([{ "rule": k, **{f"{c} {f}": getattr(np, f)([r["n", k, c] for r in results.values()]).round(1)
      for c in mt.CONDITIONS for f in ("mean", "min", "max")}} for k in RULES]).to_string(index=False))
share = pd.DataFrame({c: [r["trials"].accepted[r["trials"].cell == v].mean() for r in results.values()]
                      for c, v in mt.CONDITIONS.items()}, index=subjects)
below = share[(share < 0.4).any(axis=1)]
print("\\nBelow the paper's forty percent of artifact-free segments in a condition:")
print(below.round(2).to_string())
kept = people[~people.participant_id.isin(below.index)].reset_index(drop=True)
print("Subjects in the main ERP analysis:", len(kept), kept.groupby(["weight", "skill"]).size().to_dict())

lag = mt.best_lag(results, subjects)
print("\\nShift that best aligns each subject's average with that of the others (ms):",
      f"median {lag.lag_ms.median():.0f}, middle half {lag.lag_ms.quantile(.25):.0f} to {lag.lag_ms.quantile(.75):.0f}")
print("Correlation below 0.15 or a shift above 16 ms:")
print(lag[(lag.r_best < 0.15) | (lag.lag_ms.abs() > 16)].round(2).to_string())
G = np.nanmean([mt.erp_array(results, kept.participant_id, "main", c) for c in mt.CONDITIONS], (0, 1))
occ = G[[69, 74, 82]].mean(0)
print("Occipital sensors 70, 75, 83, mean by 50 ms bins from 0 ms:",
      [round(float(occ[(mt.TIMES >= a) & (mt.TIMES < a + 50)].mean()), 1) for a in range(0, 500, 50)])
''')
c('f-sub01','finding-sub01-events','''
a, b = (mt.read_tsv(files, f"sub-{n}/eeg/sub-{n}_task-math_events.tsv") for n in ("01", "02"))
t = results["sub-01"]["trials"]
print("sub-01 and sub-02 events.tsv: same ACC in", (a.ACC == b.ACC).sum(), "and same RT in", (a.RT == b.RT).sum(), "of", len(a), "rows")
print("sub-01 events.tsv against the events inside sub-01's own EEG file: same ACC in", (a.ACC == t.correct).sum(), ", same RT in", (a.RT == t.rt).sum())
print("First six RT: sub-01 tsv", list(a.RT[:6]), "; sub-02 tsv", list(b.RT[:6]), "; sub-01 EEG file", list(t.rt[:6]))
same = [s for s, r in results.items() if len(r["trials"]) == len(r["events_tsv"]) and (r["trials"].rt.values == r["events_tsv"].RT.values).all()
        and (r["trials"].correct.values == r["events_tsv"].ACC.values).all()]
print("Recordings whose events.tsv matches the EEG file in every row:", len(same), "of 62; the others:", sorted(set(subjects) - set(same)))
''')
c('f-onset','finding-onset-clock','''
rows = []
for s, r in results.items():
    e, t = r["events_tsv"], r["trials"]
    n = min(len(e), len(t))
    offset = e.onset.values[:n] / 1000 - t["sample"].values[:n] / 500
    rows.append((s, r["shape"][1] / 500, e.onset.max() / 1000, offset.min(), offset.max()))
o = pd.DataFrame(rows, columns=["sub", "recording_s", "largest_onset_s", "offset_min_s", "offset_max_s"])
print("Recordings whose largest onset lies after the end of the recording:", int((o.largest_onset_s > o.recording_s).sum()), "of", len(o))
print("Onset minus the event's time in the EEG file differs within a recording by", (o.offset_max_s - o.offset_min_s).min().round(1),
      "to", (o.offset_max_s - o.offset_min_s).max().round(1), "s")
print(o.head(4).round(1).to_string(index=False))
print("Onsets that go backwards:", [s for s, r in results.items() if (np.diff(r["events_tsv"].onset) < 0).any()])
''')
c('f-cells','finding-task-versions','''
print("Columns of every events.tsv:", {tuple(r["events_tsv"].columns) for r in results.values()})
cells = pd.DataFrame({s: r["trials"].cell.value_counts() for s, r in results.items()}).T.fillna(0).astype(int).sort_index(axis=1)
cells.columns = ["Op+", "Op-", "Op++", "Op+-"]
print("\\nTrials per cell, and the number of recordings with them:")
print(cells.value_counts().to_string())
who = people.set_index("participant_id")
only = cells["Op++"] == 0
print("\\nRecordings with one-operator problems only, by group:")
print(pd.crosstab([who.weight, who.skill], only.rename("one operator only")).to_string())
acc = T.groupby(["sub", "cell"]).correct.mean().unstack()
print("\\nMean accuracy in Op+ and Op-, one-operator version:", acc.loc[only[only].index, [1, 2]].mean().round(3).tolist(),
      "; mixed version:", acc.loc[only[~only].index, [1, 2]].mean().round(3).tolist())
script = mt.read_bytes(files, "stimuli/e-prime/task-math.es2").decode("latin1")
i = script.find("1 and 2 operand")
print("\\nE-Prime script, abstract:", " ".join(script[i:i + 200].split()))
''')
c('f-missing','finding-missing-scores','''
print("Files that are not one recording's:", [n for n in files if not n.startswith("sub-")])
print("Kinds of file per recording:", sorted({n.split("task-math_")[1] for n in files if n.startswith("sub-")}))
print("Columns of participants.tsv:", list(people.columns[:6]))
print("Any file for CAS, SES, BMI percentile, BRIEF, D-KEFS, CMS, WASI, WCST or WRAT:",
      [n for n in files if any(k in n.lower() for k in ("cas", "ses", "brief", "dkefs", "cms", "wasi", "wcst", "wrat", "phenotype"))])
''')
c('f-small','finding-small-problems','''
r = results["sub-06"]
e, t = r["events_tsv"], r["trials"]
print("sub-06: events.tsv", len(e), "rows, EEG file", len(t), "trials; the first", len(e), "agree in RT:", bool((e.RT.values == t.rt.values[:len(e)]).all()))
print("sub-46: trials", len(results["sub-46"]["trials"]), "; minutes", round(results["sub-46"]["shape"][1] / 500 / 60, 1), "(others 240 trials)")
el = mt.read_tsv(files, "sub-01/eeg/sub-01_task-math_electrodes.tsv")
xyz = el[["x", "y", "z"]].apply(pd.to_numeric, errors="coerce")
print("electrodes.tsv: median distance from the origin", np.sqrt((xyz ** 2).sum(axis=1)).median().round(1),
      "; coordsystem.json:", mt.read_bytes(files, "sub-01/eeg/sub-01_task-math_coordsystem.json").decode().replace("\\n", " "))
''')
c('beh',None,'''
def per_subject(f):
    return {c: np.array([f(results[s]["trials"].query("cell == @v")) for s in subjects]) for c, v in mt.CONDITIONS.items()}


arcsine = lambda p: np.arcsin(np.sqrt(p))
rt_correct = per_subject(lambda t: t.rt[t.correct == 1].mean())
rt_answered = per_subject(lambda t: t.rt[t.rt > 0].mean())
acc_all = per_subject(lambda t: t.correct.mean())
acc_answered = per_subject(lambda t: t.correct[t.rt > 0].mean())
''')
c('cluster','claim:clustering-four-groups','''
R = np.column_stack([rt_correct["addition"], rt_correct["subtraction"]])
pct = 100 * np.column_stack([acc_all["addition"], acc_all["subtraction"]])
asn = arcsine(pct / 100)
z = lambda V: (V - V.mean(0)) / V.std(0, ddof=1)
label = people.skill.to_numpy()
order = [("obese", "low"), ("obese", "high"), ("non-obese", "low"), ("non-obese", "high")]
print("Paper:", dict(zip(order, (14, 15, 17, 16))))
seed = seed_of("clustering-four-groups")
for name, V in (("(a) raw, accuracy in percent", np.column_stack([pct, R])), ("(a) raw, arcsine accuracy", np.column_stack([asn, R])),
                ("(b) z-scores, accuracy in percent", z(np.column_stack([pct, R]))), ("(b) z-scores, arcsine accuracy", z(np.column_stack([asn, R])))):
    for add in (0, 1000, 2000, 3000, 4000):
        g = mt.kmeans_groups(V, people, rt_correct["addition"], seed + add).to_numpy()
        n = [int(((people.weight == w) & (g == s)).sum()) for w, s in order]
        print(f"{name}, seed + {add}: counts {n}; same as the dataset's label in {(g == label).sum()} of 62; differ: {list(people.participant_id[g != label])}")

# CAS is not in the dataset. How far could any CAS score from 0 to 30 move a subject between the raw clusters?
V = np.column_stack([pct, R])
g = mt.kmeans_groups(V, people, rt_correct["addition"], seed).to_numpy()
for w in ("obese", "non-obese"):
    i = (people.weight == w).to_numpy()
    lo, hi = V[i & (g == "low")].mean(0), V[i & (g == "high")].mean(0)
    margin = np.abs(((V[i] - lo) ** 2).sum(1) - ((V[i] - hi) ** 2).sum(1))
    print(f"{w}: smallest margins in squared distance {np.sort(margin)[:4].round(0)}; the most that CAS could add is 30^2 = 900;"
          f" subjects within it: {list(people.participant_id[i][margin < 900])}")
print("Group labels in participants.tsv:", people.groupby(["weight", "skill"]).size().to_dict())
''')
c('clusterfig',None,'''
fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
for ax, w in zip(axes, ("obese", "non-obese")):
    for s, col, mk in (("low", BLUE, "o"), ("high", ORANGE, "s")):
        i = ((people.weight == w) & (g == s)).to_numpy()
        ax.scatter(R[i, 0], R[i, 1], c=col, marker=mk, s=45, edgecolor="white", label=f"{s} skill (n = {i.sum()})")
    odd = ((people.weight == w) & (g != label)).to_numpy()
    for x, y, s in zip(R[odd, 0], R[odd, 1], people.participant_id[odd]):
        ax.annotate(f"{s}: labelled {people.set_index('participant_id').skill[s]}", (x, y), (8, -14), textcoords="offset points", fontsize=8, color=INK)
    ax.set(title=w, xlabel="RT, addition (ms)")
    ax.legend(loc="upper left")
axes[0].set_ylabel("RT, subtraction (ms)")
fig.suptitle("Raw-value clusters are a split by response time")
plt.tight_layout(); plt.show()
print("RT range, addition and subtraction:", R.min(0).round(0), R.max(0).round(0))
''')
c('sex','claim:table2-sex-no-difference','''
for name, by in (("weight group", people.weight), ("math skill level", people.skill)):
    t = pd.crosstab(by, people.Gender)
    for corr in (False, True):
        x = stats.chi2_contingency(t, correction=corr)
        print(f"{name}: chi2(1) = {x[0]:.3f}, p = {x[1]:.3f}" + (" (Yates)" if corr else ""), t.to_dict("index") if not corr else "")
print("Male/female by group (Table 2: 5/9, 6/9, 5/12, 8/8):",
      {k: f"{(d.Gender == 'M').sum()}/{(d.Gender == 'F').sum()}" for k, d in people.groupby(["weight", "skill"])})
''')
c('demo',None,'''
print("Parts of two blocked claims that the dataset allows. These decide no outcome.")
print("BMI by group (Table 2: 26.40, 17.45, 26.90, 17.13):", four(people.BMI))
_ = show_anova("BMI", people.BMI)
print("Age in whole years by group (Table 2: 9.79, 9.76, 9.60, 9.63):", four(people.Age))
_ = show_anova("Age", people.Age)
''')
c('acc','claim:accuracy-no-differences','''
print("Table 3, obese low, non-obese low, obese high, non-obese high: addition 1.06, 1.08, 1.13, 1.15; subtraction 0.97, 1.86, 1.11, 1.15")
for name, d in (("over all trials (primary)", acc_all), ("over answered trials (variant)", acc_answered)):
    for c in mt.CONDITIONS:
        print(f"{name}, {c}: arcsine means {four(arcsine(d[c]))}; percent correct {four(100 * d[c])}")
        _ = show_anova(c, arcsine(d[c]))
''')
c('rtw','claim:rt-no-weight-difference','''
for name, d in (("correct trials (primary)", rt_correct), ("answered trials (variant)", rt_answered)):
    for c in mt.CONDITIONS:
        i = (people.weight == "obese").to_numpy()
        print(f"{name}, {c}: obese {d[c][i].mean():.1f}, non-obese {d[c][~i].mean():.1f} ms, difference {d[c][i].mean() - d[c][~i].mean():.1f} ms")
        _ = show_anova(c, d[c])
''')
for cond,cid,exp in (("addition","rt-skill-addition","850.64, non-obese low 826.41, obese high 651.87, non-obese high 626.12; F(1,58) = 98.02"),("subtraction","rt-skill-subtraction","864.00, non-obese low 819.94, obese high 648.27, non-obese high 615.75; F(1,58) = 108.24")):
    c(cid,'claim:'+cid,f'''
print("Paper: obese low {exp}")
for name, d in (("(a) correct trials", rt_correct), ("(b) answered trials", rt_answered)):
    print(name, four(d["{cond}"]))
    _ = show_anova("{cond}", d["{cond}"])
''')
c('seg','claim:accepted-segments','''
print("Paper: 54 addition and 50 subtraction segments; t(60) = -0.30 and -0.90. Windows of tolerance: 48.6 to 59.4 and 45 to 55.")
for who_name, who in (("all 62", people), (f"{len(kept)} subjects above forty percent", kept)):
    for rule in ("all accepted", "main", "whole segment"):
        for c, v in mt.CONDITIONS.items():
            n = np.array([results[s]["n", rule, c] for s in who.participant_id])
            share_of = n / np.array([(results[s]["trials"].cell == v).sum() for s in who.participant_id])
            i = (who.weight == "obese").to_numpy()
            t = stats.ttest_ind(share_of[i], share_of[~i])
            print(f"{who_name}; {rule}{' (correct only)' if rule != 'all accepted' else ''}; {c}: mean {n.mean():.1f} segments;"
                  f" percent {100 * share_of[i].mean():.1f} obese, {100 * share_of[~i].mean():.1f} non-obese, t({len(n) - 2}) = {t.statistic:.2f}, p = {t.pvalue:.2f}")
''')
c('erp','claim:erp-components-present','''
def six(who, rule, sel=slice(None)):
    out = {}
    for c in mt.CONDITIONS:
        G = np.nanmean(mt.erp_array(results, who.participant_id, rule, c), 0)
        for comp, (lo, hi, sign, rois) in mt.COMPONENTS.items():
            inside = (mt.TIMES >= lo) & (mt.TIMES <= hi)
            out[c, comp] = {r: float(G[np.array(mt.ROI[r]) - 1][:, inside].mean()) for r in rois}
    return out


main = six(kept, "main")
print("Mean amplitude (microvolts) in each region, main analysis. The paper expects P150 and P300 positive, N400 negative.")
for (c, comp), d in main.items():
    print(f"  {c}, {comp}: average of regions {np.mean(list(d.values())):.2f};", {k: round(v, 2) for k, v in d.items()})
print("\\nAverage of regions under every variant:")
print(pd.DataFrame({(n, rule): {f"{c[:3]} {k}": np.mean(list(d.values())) for (c, k), d in six(w, rule).items()}
      for n, w in ((len(kept), kept), (62, people)) for rule in RULES if rule != "all accepted"}).T.round(2).to_string())
for name, w in (("obese", kept[kept.weight == "obese"]), ("non-obese", kept[kept.weight != "obese"])):
    print(name, {f"{c[:3]} {k}": round(np.mean(list(d.values())), 2) for (c, k), d in six(w, "main").items()})
F, B = (np.mean([G[np.array(mt.ROI[r]) - 1].mean(0) for r in rr], 0) for rr in (mt.FRONTAL, mt.POSTERIOR))
post = (mt.TIMES >= 0) & (mt.TIMES <= 600)
print("\\nPeaks from 0 to 600 ms, both conditions: frontal maximum", F[post].max().round(2), "at", mt.TIMES[post][F[post].argmax()],
      "ms, minimum", F[post].min().round(2), "at", mt.TIMES[post][F[post].argmin()], "ms; central and parietal maximum",
      B[post].max().round(2), "at", mt.TIMES[post][B[post].argmax()], "ms, minimum", B[post].min().round(2), "at", mt.TIMES[post][B[post].argmin()], "ms")
''')
c('erpfig',None,'''
fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for ax, (title, rois) in zip(axes, (("Frontal regions", mt.FRONTAL), ("Central and parietal regions", mt.POSTERIOR))):
    for c, col in (("addition", BLUE), ("subtraction", ORANGE)):
        A = np.nanmean(mt.erp_array(results, kept.participant_id, "main", c), 0)
        ax.plot(mt.TIMES, np.mean([A[np.array(mt.ROI[r]) - 1].mean(0) for r in rois], 0), color=col, label=c)
    ax.axhline(0, color=INK, lw=0.8); ax.axvline(0, color=INK, lw=0.8)
    ax.set(title=title, xlabel="Time from the answer choices (ms)")
    ax.legend()
axes[0].set_ylabel("Amplitude (microvolts)")
plt.tight_layout(); plt.show()
print("Plotted range:", [tuple(np.round(ax.get_ylim(), 2)) for ax in axes], "microvolts; no point is outside the axes.")
''')
c('tests',None,'''
W2 = mt.localizer_windows(results, kept.participant_id)
print("Windows (ms). W1:", {k: v[:2] for k, v in mt.COMPONENTS.items()}, "; W2:", {k: (float(a), float(b)) for k, (a, b) in W2.items()})
tests = {(n, rule, w): mt.erp_tests(results, who, rule, win)
         for n, who in ((len(kept), kept), (62, people)) for rule in RULES if rule not in ("all accepted",)
         and not (n == 62 and rule in ("whole segment",)) for w, win in (("W1", None), ("W2", W2))}
MAIN = len(kept), "main"
empty = [s for s in subjects for c in mt.CONDITIONS if results[s]["n", "whole segment", c] == 0]
print("Subjects with no segment left in a condition under the whole-segment rule:", sorted(set(empty)))


def absence(cond, comps, effects):
    rows = []
    for (n, rule, w), d in tests.items():
        q = d[(d.condition == cond) & d.component.isin(comps) & (d.measure != "L2") & d.effect.isin(effects)]
        rows.append(dict(subjects=n, rule=rule, window=w, tests=len(q), p_below_05=(q.p < .05).sum(), fdr_regions=(q.p_fdr_rois < .05).sum(),
                         fdr_all_of_condition=(q.p_fdr_all < .05).sum(), smallest_p=q.p.min().round(4), smallest_fdr=q.p_fdr_rois.min().round(3)))
    print(pd.DataFrame(rows).to_string(index=False))
    q = tests[(*MAIN, "W1")]
    q = q[(q.condition == cond) & q.component.isin(comps) & (q.measure != "L2") & q.effect.isin(effects)]
    print("\\nMain analysis, W1 and L1: the five smallest p")
    print(q.nsmallest(5, "p")[["component", "roi", "measure", "effect", "F", "p", "p_fdr_rois", "p_fdr_all"]].round(4).to_string(index=False))


def latency(comp, roi, others):
    rows = []
    for (n, rule, w), d in tests.items():
        for m in ("L1", "L2"):
            q = d[(d.condition == "subtraction") & (d.component == comp) & (d.roi == roi) & (d.measure == m)].set_index("effect")
            a = q.iloc[0]
            rows.append(dict(subjects=n, rule=rule, window=w, latency=m, obese=a["obese"], non_obese=a["non-obese"], F=q.F["weight"],
                             p_weight=q.p["weight"], p_type2=q.p_type2["weight"], p_interaction=q.p["interaction"], p_fdr=q.p_fdr_rois["weight"]))
    r = pd.DataFrame(rows).round(3)
    print(r.to_string(index=False))
    print("\\nMain analysis, W1 and L1, every region of", comp)
    q = tests[(*MAIN, "W1")]
    q = q[(q.condition == "subtraction") & (q.component == comp) & (q.measure == "L1") & (q.effect == "weight")]
    print(q[["roi", "obese", "non-obese", "F", "p", "p_fdr_rois"]].round(3).to_string(index=False))


def amplitude(roi, who_rules=None):
    rows = []
    for (n, rule, w), d in tests.items():
        who = kept if n == len(kept) else people
        win = None if w == "W1" else W2["N400"]
        y = mt.measures(mt.erp_array(results, who.participant_id, rule, "subtraction"), "N400", roi, win)["amplitude"]
        ok = np.isfinite(y)
        q = d[(d.condition == "subtraction") & (d.component == "N400") & (d.roi == roi) & (d.measure == "amplitude")].set_index("effect")
        lo, hi = (mt.tukey_weight(y[ok], who.weight[ok], who.skill[ok], s) for s in ("low", "high"))
        a = q.iloc[0]
        rows.append(dict(subjects=n, rule=rule, window=w, obese_low=a["obese low"], nonobese_low=a["non-obese low"], obese_high=a["obese high"],
                         nonobese_high=a["non-obese high"], p_inter=q.p["interaction"], p_fdr=q.p_fdr_rois["interaction"], diff_low=lo[0], p_low_a=lo[1],
                         p_low_b=lo[2], diff_high=hi[0], p_high_a=hi[1], p_high_b=hi[2]))
    print(pd.DataFrame(rows).round(3).to_string(index=False))
''')
c('add','claim:erp-addition-no-differences','absence("addition", ["P150", "P300", "N400"], ["weight", "skill", "interaction"])')
c('p150','claim:p150-subtraction-no-differences','''absence("subtraction", ["P150"], ["weight", "skill"])
print("\\nInteractions, which the claim does not cover:")
q = tests[(*MAIN, "W1")]
print(q[(q.condition == "subtraction") & (q.component == "P150") & (q.effect == "interaction") & (q.measure != "L2")][["roi", "measure", "F", "p", "p_fdr_rois"]].round(4).to_string(index=False))''')
c('p300','claim:fig4a-p300-latency','print("Paper: obese 315.14, non-obese 285.86 ms, F(1,58) = 5.32")\nlatency("P300", "left frontal", mt.FRONTAL)')
c('n4rc','claim:fig4b-n400-latency-right-central','print("Paper: obese 384.96, non-obese 416.67 ms, F(1,58) = 5.42")\nlatency("N400", "right central", mt.POSTERIOR)')
c('n4c','claim:fig4b-n400-latency-central','print("Paper: printed means obese 431.0, non-obese 404.81 ms; by the sentence and the sign of d, 404.81 and 431.0. F(1,58) = 4.10")\nlatency("N400", "central", mt.POSTERIOR)')
c('ampfig',None,'''
fig, axes = plt.subplots(2, 2, figsize=(11, 7), sharex=True, sharey=True)
for row, roi in zip(axes, ("left parietal", "centro-parietal")):
    for ax, s in zip(row, ("low", "high")):
        for w, col, ls in (("obese", ORANGE, "-"), ("non-obese", BLUE, "--")):
            who = kept[(kept.weight == w) & (kept.skill == s)]
            A = mt.erp_array(results, who.participant_id, "main", "subtraction")[:, np.array(mt.ROI[roi]) - 1].mean(1)
            m, se = A.mean(0), A.std(0, ddof=1) / np.sqrt(len(A))
            ax.fill_between(mt.TIMES, m - se, m + se, color=col, alpha=0.15, lw=0)
            ax.plot(mt.TIMES, m, color=col, ls=ls, label=f"{w} (n = {len(A)})")
        ax.axvspan(300, 500, color="#f0f0f0", zorder=0); ax.axhline(0, color=INK, lw=0.8)
        ax.set_title(f"{roi}, {s} skill"); ax.legend(loc="upper right")
for ax in axes[1]: ax.set_xlabel("Time from the answer choices (ms)")
for ax in axes[:, 0]: ax.set_ylabel("Amplitude (microvolts)")
fig.suptitle("Subtraction ERPs, mean and standard error; the N400 window is shaded")
plt.tight_layout(); plt.show()
print("Plotted range:", np.round(axes[0, 0].get_ylim(), 1), "microvolts; no point is outside the axes.")
''')
c('lp','claim:fig5a-n400-amplitude-left-parietal','print("Paper: obese low -1.97, non-obese low -3.95; interaction F(1,58) = 4.65; differences 1.98 (p = 0.03) and 0.75 (p = 0.40)")\namplitude("left parietal")')
c('cp','claim:fig5b-n400-amplitude-centroparietal','print("Paper: obese low -1.66, non-obese low -4.19; interaction F(1,58) = 4.71; differences 2.53 (p = 0.04) and 1.20 (p = 0.33)")\namplitude("centro-parietal")')
c('bmi','claim:fig7b-bmi-n400-correlation','''
print("Paper: R = 0.38, p = 0.03")
for (n, rule, w) in tests:
    who = kept if n == len(kept) else people
    y = mt.measures(mt.erp_array(results, who.participant_id, rule, "subtraction"), "N400", "left parietal", None if w == "W1" else W2["N400"])["amplitude"]
    i = (who.skill == "low").to_numpy() & np.isfinite(y)
    r = stats.pearsonr(who.BMI[i], y[i]); ci = r.confidence_interval()
    print(f"{n} subjects, {rule}, {w}: R = {r.statistic:.2f} (95% interval {ci.low:.2f} to {ci.high:.2f}), p = {r.pvalue:.3f}, n = {i.sum()}")
    if (n, rule, w) == (*MAIN, "W1"):
        for g_ in ("obese", "non-obese"):
            j = i & (who.weight == g_).to_numpy(); k = stats.pearsonr(who.BMI[j], y[j]); print(f"   {g_} alone: R = {k.statistic:.2f}, p = {k.pvalue:.2f}, n = {j.sum()}")
''')
c('src',None,'''
L, region, brodmann, position = mt.cortical_model(tempfile.mkdtemp())
print("Cortical voxels:", len(region), "; left superior parietal", (region == "lh superiorparietal").sum(), "; Brodmann area 5, left",
      sum(b == "Brodmann.5" and r.startswith("lh") for b, r in zip(brodmann, region)))
place = np.array([r == "lh superiorparietal" or (r.startswith("lh") and b == "Brodmann.5") for r, b in zip(region, brodmann)])
points = np.arange(0, len(region), 50)
V = np.array([L[:, 3 * k + 2] for k in points])
print("Check on noiseless point sources, no regularization: maximum at the true voxel in", np.mean(mt.sloreta(L, 1e3)(V).argmax(1) == points).round(3), "of them")


def source_test(who, cond, comp, claim, log=False, frames=False, snr=3.0, add=0, rule="main"):
    lo, hi = mt.COMPONENTS[comp][:2]
    X = mt.erp_array(results, who.participant_id, rule, cond)[:, :, (mt.TIMES >= lo) & (mt.TIMES <= hi)]
    f = mt.sloreta(L, snr)
    Y = f(X.transpose(0, 2, 1)).astype("f4") if frames else f(X.mean(2))
    Y = np.log(Y) if log else Y
    t, top = mt.max_t(Y.reshape(len(Y), -1), (who.weight == "obese").to_numpy(), seed_of(claim) + add)
    k = np.abs(t).argmax(); v = k % len(region)
    p = lambda x: (1 + (top >= abs(x) - 1e-6).sum()) / (len(top) + 1)
    tp = t.reshape(-1, len(region))[:, place]
    return dict(t_extreme=t[k], p=p(t[k]), region=region[v], area=brodmann[v], ms=lo + 2 * (k // len(region)) if frames else None,
                t_left_SPL=tp.min(), p_left_SPL=p(tp.min()), voxels_p05=int((np.abs(t) > np.quantile(top, .95)).sum()))
''')
c('srclow','claim:source-low-skill-no-differences','''
low_skill = kept[kept.skill == "low"]
rows = []
for add in (0, 1000, 2000, 3000, 4000):
    for c in mt.CONDITIONS:
        for comp in mt.COMPONENTS:
            for log in ((False, True) if add == 0 else (False,)):
                rows.append(dict(seed=f"+{add}", condition=c, component=comp, log=log, **source_test(low_skill, c, comp, "source-low-skill-no-differences", log=log, add=add)))
r = pd.DataFrame(rows)
print("Subjects:", low_skill.weight.value_counts().to_dict())
print(r[r.seed == "+0"].drop(columns=["ms", "t_left_SPL", "p_left_SPL"]).round(3).to_string(index=False))
print("\\nUntransformed, corrected p over the five seeds (range):")
print(r[~r.log].groupby(["condition", "component"]).p.agg(["min", "max"]).round(3).to_string())
print("\\nAll 62 (low skill 31), untransformed, corrected p:", {f"{c[:3]} {k}": round(source_test(people[people.skill == "low"], c, k, "source-low-skill-no-differences")["p"], 3) for c in mt.CONDITIONS for k in mt.COMPONENTS})
''')
c('srchigh','claim:source-p300-left-spl','''
print("Paper: tmax = -4.57, p = 0.05, left superior parietal lobule (BA 5)")
high = kept[kept.skill == "high"]
print("Subjects:", high.weight.value_counts().to_dict())
rows = []
for frames in (False, True):
    for log in (False, True):
        for add in (0, 1000, 2000, 3000, 4000):
            rows.append(dict(reading="(b) every frame" if frames else "(a) window mean", log=log, seed=f"+{add}",
                             **source_test(high, "subtraction", "P300", "source-p300-left-spl", log=log, frames=frames, add=add)))
r = pd.DataFrame(rows)
print(r[r.seed == "+0"].round(3).to_string(index=False))
print("\\nCorrected p over the five seeds (range):")
print(r.groupby(["reading", "log"]).p.agg(["min", "max"]).round(3).to_string())
print("\\nReading (a), untransformed, with other regularization and averages:")
print(pd.DataFrame([dict(snr=s, rule=k, **source_test(high, "subtraction", "P300", "source-p300-left-spl", snr=s, rule=k))
      for s, k in ((1, "main"), (10, "main"), (3, "no rejection"), (3, "no ica"))]).drop(columns="ms").round(3).to_string(index=False))
''')
c('time',None,'print(f"Whole notebook: {(time.time() - started) / 60:.1f} min")')
E
cat > dev.py <<'E'
import sys,pickle,os;sys.path.insert(0,'entries/alatorre-cruz-2022');sys.path.insert(0,os.environ['TMPDIR']+'/nb')
import matplotlib;matplotlib.use('Agg')
import mathtask as mt,tempfile
from cells import C
full=pickle.load(open(os.environ['TMPDIR']+'/full.pkl','rb'))
mt.process_all=lambda f,s,**k: full
import matplotlib.pyplot as plt
tempfile.mkdtemp=lambda *a,**k: os.environ['TMPDIR']+'/fs'
G={};n=0
def show():
    global n;n+=1;plt.savefig(f'fig{n}.png',dpi=70);plt.close('all')
plt.show=show
for k,t,s in C:
    if k in('ids',): continue
    print('\n=====',k);exec(s,G)
E
timeout 900 ../v/bin/python -E dev.py > dev.txt 2>&1; tail -3 dev.txt; sed -n '1,170p' dev.txt
```

```
===== time
Whole notebook: 2.0 min

===== setup
62 recordings of ds004019 1.0.0 read and reduced in 0.0 min

===== sanity1
Files in the snapshot: 442 ; bytes: 18550696454
                  n  BMI_mean  BMI_sd  BMI_min  BMI_max  age_mean  male  female
weight    skill                                                                
non-obese high   16     17.13    1.65    14.15    19.95      9.44     8       8
          low    17     17.44    1.54    14.38    19.39      9.53     5      12
obese     high   15     26.87    2.98    22.83    32.25      9.60     6       9
          low    14     26.37    5.08    21.35    37.36      9.64     5       9
Ages in the file: [np.int64(9), np.int64(10)] (whole years; the paper has mean 9.70, SD 0.53)
Columns of participants.tsv: ['participant_id', 'Age', 'Gender', 'BMI', 'WS', 'Performance']

Sampling rate: [500.] ; channels: [132] ; minutes: 14.0 to 18.8
Cell names: <StringArray>
['{1: 'Op+', 2: 'Op-', 3: 'Op++', 4: 'Op+-'}']
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n '172,420p' dev.txt
```

```
===== rt-skill-addition
Paper: obese low 850.64, non-obese low 826.41, obese high 651.87, non-obese high 626.12; F(1,58) = 98.02
(a) correct trials {'obese low': 850.58, 'non-obese low': 826.4, 'obese high': 651.82, 'non-obese high': 626.11}
  addition: weight F(1,58) = 1.53, p = 0.2208 (type II 0.2207); skill F(1,58) = 98.05, p = 4.468e-14 (type II 4.098e-14); interaction F(1,58) = 0.00, p = 0.9698 (type II 0.9698)
(b) answered trials {'obese low': 883.98, 'non-obese low': 865.24, 'obese high': 662.69, 'non-obese high': 634.86}
  addition: weight F(1,58) = 1.12, p = 0.2947 (type II 0.2943); skill F(1,58) = 105.17, p = 1.209e-14 (type II 1.064e-14); interaction F(1,58) = 0.04, p = 0.8372 (type II 0.8372)

===== rt-skill-subtraction
Paper: obese low 864.00, non-obese low 819.94, obese high 648.27, non-obese high 615.75; F(1,58) = 108.24
(a) correct trials {'obese low': 845.85, 'non-obese low': 819.9, 'obese high': 648.18, 'non-obese high': 615.75}
  subtraction: weight F(1,58) = 2.27, p = 0.1371 (type II 0.1369); skill F(1,58) = 107.71, p = 7.7e-15 (type II 6.833e-15); interaction F(1,58) = 0.03, p = 0.8678 (type II 0.8678)
(b) answered trials {'obese low': 865.17, 'non-obese low': 838.41, 'obese high': 664.31, 'non-obese high': 625.01}
  subtraction: weight F(1,58) = 2.31, p = 0.1339 (type II 0.1336); skill F(1,58) = 90.90, p = 1.762e-13 (type II 1.524e-13); interaction F(1,58) = 0.08, p = 0.7738 (type II 0.7738)

===== seg
Paper: 54 addition and 50 subtraction segments; t(60) = -0.30 and -0.90. Windows of tolerance: 48.6 to 59.4 and 45 to 55.
all 62; all accepted; addition: mean 59.2 segments; percent 74.9 obese, 75.7 non-obese, t(60) = -0.18, p = 0.85
all 62; all accepted; subtraction: mean 57.8 segments; percent 75.0 obese, 72.2 non-obese, t(60) = 0.58, p = 0.56
all 62; main (correct only); addition: mean 42.7 segments; percent 57.7 obese, 57.8 non-obese, t(60) = -0.01, p = 0.99
all 62; main (correct only); subtraction: mean 40.2 segments; percent 54.9 obese, 55.
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; ../v/bin/python -c "
from PIL import Image
ims=[Image.open(f'fig{i}.png') for i in (1,2,3)];w=max(i.width for i in ims);o=Image.new('RGB',(w,sum(i.height for i in ims)),'white');y=0
for i in ims:o.paste(i,(0,y));y+=i.height
o.save('all.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/all.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; sed -n '421,700p' dev.txt; date -u
```

```
centro-parietal 370.407    383.022 1.143 0.290       0.475

===== n4c
Paper: printed means obese 431.0, non-obese 404.81 ms; by the sentence and the sign of d, 404.81 and 431.0. F(1,58) = 4.10
 subjects               rule window latency   obese  non_obese     F  p_weight  p_type2  p_interaction  p_fdr
       58               main     W1      L1 360.011    369.041 0.718     0.401    0.417          0.667  0.481
       58               main     W1      L2 354.148    368.968 1.442     0.235    0.250          0.581  0.419
       58               main     W2      L1 372.169    380.995 1.656     0.204    0.188          0.569  0.465
       58               main     W2      L2 372.074    378.065 0.614     0.437    0.428          0.869  0.650
       58 eye and heart only     W1      L1 359.937    370.046 0.774     0.383    0.405          0.567  0.574
       58 eye and heart only     W1      L2 359.185    363.032 0.074     0.786    0.797          0.846  0.831
       58 eye and heart only     W2      L1 374.836    380.341 0.647     0.425    0.415          0.839  0.514
       58 eye and heart only     W2      L2 373.481    378.516 0.390     0.535    0.516          0.709  0.642
       58     after baseline     W1      L1 357.228    363.475 0.365     0.548    0.537          0.844  0.760
       58     after baseline     W1      L2 360.148    354.710 0.170     0.681    0.660          0.701  0.846
       58     after baseline     W2      L1 370.995    378.479 1.234     0.272    0.247          0.448  0.578
       58     after baseline     W2      L2 368.074    376.129 0.973     0.328    0.300          0.441  0.492
       58      whole segment     W1      L1 362.360    367.742 0.183     0.670    0.628          0.441  0.670
       58      whole segment     W1      L2 361.185    361.355 0.007     0.932    0.982          0.408  0.932
       58      whole segment     W2      L1 377.344    379.060 0.044     0.835    0.806          0.621  0.947
[... 181 more lines not kept]
```

**Agent**

All results are in and stable, so I'm writing the conclusions, README and attempt record.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > build.py <<'E'
import nbformat as nf,yaml,sys
sys.path.insert(0,'.')
from cells import C
R=''
claims={c['id']:c for c in yaml.safe_load(open(R+'claims/alatorre-cruz-2022.yaml'))['claims']}
att=yaml.safe_load(open('attempt.yaml')); out={o['claim']:o for o in att['outcomes']}
N={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked'}
code={k:(t,s) for k,t,s in C}
cells=[]
def md(s): cells.append(nf.v4.new_markdown_cell(s.strip('\n')))
def co(k):
    t,s=code[k]; x=nf.v4.new_code_cell(s)
    if t: x.metadata['tags']=[t]
    cells.append(x)
def claim(cid,title,*keys,pre='',res=''):
    q=claims[cid].get('quote') or claims[cid]['inferred']
    md(f"## {title}\n\n`{cid}`. {claims[cid]['statement']}\n\n> {q}\n\n{pre}")
    for k in keys: co(k)
    md(f"**Result: {N[out[cid]['outcome']].lower()}.** {res}")
rows='\n'.join(f"| `{k}` | {claims[k]['source'].split(';')[0].split(',')[0]} | {'Blocked' if out[k]['outcome']=='blocked' else 'Tested'} |" for k in claims)
md(f'''
# Reproducing Alatorre-Cruz et al. (2022) from OpenNeuro ds004019

**Paper.** Alatorre-Cruz GC, Downs H, Hagood D, Sorensen ST, Williams DK, Larson-Prior L (2022). Effect of
obesity on arithmetic processing in preteens with high and low math skills: an event-related potentials
study. *Frontiers in Human Neuroscience*. [doi:10.3389/fnhum.2022.760234](https://doi.org/10.3389/fnhum.2022.760234).
The claims file was written from the full text in PubMed Central (PMC8960456), without the figures.

**Dataset.** [OPENNEURO:ds004019](https://openneuro.org/datasets/ds004019/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds004019.v1.0.0. The paper cites the dataset without a version. 1.0.0 is the only
published snapshot. The checksum `id` of each file read is printed below.

**What the dataset holds.** Raw 128-channel EEG of the 62 preteens, with the task's events, and each
child's age, sex, BMI, weight group and math skill group. It has no CAS score, socioeconomic status, BMI
percentile or psychometric score.

**Conditions.** The events files have no column for addition or subtraction. The cell codes in the events
inside each EEG file give it. Forty of the 62 children also solved problems with two operators in half of
their trials. As the paper describes problems of "two operands" (Experimental Design), only the
one-operator cells `Op+` and `Op-` are used. The paper's Table 3 response times confirm it (below).

**Preprocessing.** The paper chose independent components and segments by eye. Here an automatic
substitute does this, which is an assumption behind every ERP result. `mathtask.py` gives each step and
where it comes from. Five variants are run beside the main analysis.

| Claim | Source | Status |
|---|---|---|
{rows}
''')
co('setup'); 
md('## Data check\n\nThe files read, by their checksum in the snapshot.'); co('ids')
co('sanity1')
md('''The groups have the paper's sizes, sexes and mean BMI. Ages are whole years, so they cannot give the paper's
mean of 9.70. The sampling rate is the 500 Hz of the paper. Each stored RT equals the time from the choices
to the response event, so RTs run from the onset of the answer choices, in ms. All 62 recordings carry a
different Net Station subject number.''')
co('sanity2')
md('''The automatic cleaning keeps 59 addition and 58 subtraction segments on average, 43 and 40 of them answered
correctly. The rule as printed, where any channel above 100 microvolts drops the segment, keeps 22 and 20
correct ones. Four children have less than forty percent of artifact-free segments in a condition. The paper's
rule rejects such children, so the main ERP analysis has 58. All 62 are run as a variant, as the paper's
F(1,58) means that none of the 62 is missing.

The average of each child lines up with that of the others at a median shift of 0 ms, and the occipital
sensors show a positive P1 at 100 to 150 ms, which supports the clock and the polarity. For sub-37, sub-39,
sub-41 and sub-49 the average does not resemble the others (correlation below 0.15), so the timing of
their events could not be confirmed this way.''')
md('## Problems found in the data\n\nThe behaviour in `sub-01_events.tsv` belongs to sub-02.'); co('f-sub01')
md('''sub-01's own responses are in its EEG file. Every analysis here uses the events inside the EEG files.

The onsets in the events files are on a clock that runs through the breaks, while the EEG files leave the
breaks out.'''); co('f-onset')
md('''The onsets are also in milliseconds, where BIDS asks for seconds; `events.json` says so. They cannot be used to cut
segments from the EEG files.

The events files do not say which trials are additions and which subtractions, nor that two versions of the task were used.'''); co('f-cells')
md('''The paper says every child had 120 additions and 120 subtractions of two operands. Here 21 children did, one stopped
at 90 of each, and 40 had 60 of each beside 120 problems with two operators. The versions are unevenly spread over
the groups: 9 of 14 obese low-skill children had the one-operator version, against 3 of 16 non-obese high-skill ones.
Accuracy on the same cells is much lower in the one-operator version.

Scores the paper uses are not in the dataset.'''); co('f-missing')
md('Smaller problems.'); co('f-small')
md('The electrode positions are in centimetres (a head radius of about 10), and `coordsystem.json` says millimetres.')
co('beh')
claim('clustering-four-groups','Math skill groups','cluster','clusterfig',pre='''The CAS score, one of the five variables, is not in the dataset, so four are used. With raw values the response times,
in hundreds of ms, decide the clusters, and a score out of 30 cannot matter: the second part of the cell bounds what it could
change. With z-scores the CAS score would matter, so reading (b) is shown for information only.''',res='''With raw values, reading (a), the counts are 14, 15, 18 and 15, all within
tolerance of 14, 15, 17 and 16, for both forms of accuracy and all five seeds. 61 of 62 children get the dataset's
label; sub-39 differs. No CAS score between 0 and 30 could move any child to the other of these clusters. With z-scores of four
variables only 43 or 45 labels agree, so the paper's groups are those of unscaled values: a split by response time.''')
claim('table2-sex-no-difference','Sex','sex',res='''Neither test finds a difference (p = 0.91 for weight group, 0.30 for skill level), and the counts are those
of Table 2. The paper's printed "statistics", 0.91 and 0.29, equal these p-values within rounding.''')
md('## Age and BMI\n\nThe claims on age and socioeconomic status and on BMI and BMI percentile are blocked, as the dataset lacks socioeconomic status and the percentile. The other half of each is shown here.')
co('demo'); md('BMI matches the paper (F = 144.93 against the printed 144.88). Age in whole years does not differ between groups.')
claim('accuracy-no-differences','Accuracy','acc',res='''No main effect or interaction is significant in either condition. With all trials scored the skill
effect comes close (p = 0.053 and 0.056). Accuracy over answered trials gives Table 3's means for three groups in both conditions within
0.02, apart from the printed 1.86, where it gives 1.09; that suggests the printed value is a misprint of 1.08 or 1.09 and that
the paper scored answered trials.''')
claim('rt-no-weight-difference','Response time and weight','rtw',res='''No weight effect (p = 0.22 in addition, 0.14 in subtraction) and no interaction (p = 0.97 and 0.87). Obese preteens are 18 and 23 ms slower on
average.''')
claim('rt-skill-addition','Response time and skill, addition','rt-skill-addition',res='''With correct trials, reading (a), the four means are within 0.1 ms of the paper's and F(1,58) = 98.05 against 98.02. Response time
is a clustering variable, so the effect is built into the groups.''')
claim('rt-skill-subtraction','Response time and skill, subtraction','rt-skill-subtraction',res='''With correct trials, reading (a), F(1,58) = 107.71 against 108.24, and all four means are within tolerance. Three are within
0.1 ms of the paper's; the obese low-skill mean is 845.85 against 864.00 ms. The effect is built into the groups, as in addition.''')
claim('accepted-segments','Accepted segments','seg',res='''The percentage kept does not differ between obese and non-obese preteens in either condition (p = 0.85 and 0.56). The counts do not both match
under either reading: 59.2 and 57.8 before keeping correct trials (addition within tolerance, subtraction not), 42.7 and 40.2
after. The counts come from the automatic rule.''')
claim('erp-components-present','The three components','erp','erpfig',res='''None of the six averages has the paper's sign. Frontal regions are negative on average over 100 to 200 ms (-1.39 microvolts in both conditions)
and over 200 to 400 ms (-0.83 and -0.54), and the central and parietal regions are positive over 300 to 500 ms (1.25 and 1.01). There is
a frontal positivity, but it peaks at 222 ms, between a trough at 138 ms and a negativity after 300 ms. The three central
regions are slightly negative from 300 to 500 ms (-0.32 to -0.99), the three parietal ones clearly positive (2.34 to 3.79). No variant changes the P150 or
N400 signs; without any rejection of segments, and with all 62, the P300 average is 0.02 and 0.03.''')
co('tests')
claim('erp-addition-no-differences','Addition, all components','add',res='''In the main analysis none of 72 tests is significant after FDR over the regions (smallest corrected p 0.12), nor over
the whole condition; one of 72 has an uncorrected p below 0.05. Some cleaning variants give one or two significant tests after FDR over regions, none over the
whole condition.''')
claim('p150-subtraction-no-differences','Subtraction, P150','p150',res='''No main effect is significant (smallest uncorrected p 0.16, corrected 0.26). Two interactions, in the
latency of the left frontal and fronto-central regions, have a corrected p of 0.049, which the claim does not cover. Without rejection of segments one main
effect passes the correction (p = 0.048 with 58 subjects, 0.033 with 62).''')
claim('fig4a-p300-latency','Subtraction, P300 latency','p300',res='''Obese and non-obese preteens have the same latency in the main analysis (225.4 and 225.3 ms, p = 0.95), and no reading or variant has a weight effect (smallest p
0.19). The latencies, 220 to 232 ms, are those of the positive peak at 222 ms and lie far from the printed 315 and 286 ms.''')
claim('fig4b-n400-latency-right-central','Subtraction, N400 latency, right central','n4rc',res='''The weight effect is absent under all four readings of the main analysis (p from 0.35 to 0.76). Some variants come nearer in the
paper's direction (369 against 394 ms, p = 0.056, without ICA and with 62 subjects), and none is significant.''')
claim('fig4b-n400-latency-central','Subtraction, N400 latency, central','n4c',res='''Obese preteens have shorter latencies under all four readings, as the paper's sentence says, but by 6 to 15 ms and without
significance (p from 0.20 to 0.44). When no segment is rejected, window W2 gives p = 0.027 (58 subjects, L2), and 0.047 and 0.031 (62 subjects), none
surviving FDR. The opposite effect, which would match the printed means, is not found.''')
co('ampfig')
claim('fig5a-n400-amplitude-left-parietal','Subtraction, N400 amplitude, left parietal','lp',res='''There is no interaction (p = 0.60 and 0.69 under W1 and W2) and no difference among low-skill preteens (0.49 and 0.12 microvolts, p = 0.61 and
0.91). The amplitudes are positive (2.86 and 2.38), where the paper prints -1.97 and -3.95.''')
claim('fig5b-n400-amplitude-centroparietal','Subtraction, N400 amplitude, centro-parietal','cp',res='''The pattern has the paper's direction: obese above non-obese by 1.98 microvolts among low-skill preteens (paper 2.53), and below by 1.62 among
high-skill ones (paper 1.20 in size). The interaction does not reach significance (p = 0.065 under W1, 0.069 under W2; 0.058 to 0.174 over the variants with all 62,
0.065 to 0.202 with 58), nor does the low-skill difference (p = 0.12 and 0.25). The amplitudes are positive (4.03 and 2.05) where the paper prints -1.66 and -4.19.''')
claim('fig7b-bmi-n400-correlation','BMI and N400 amplitude','bmi',res='''The correlation has the paper's sign and is weaker (R = 0.29, p = 0.14 under W1; 0.25, p = 0.21 under W2), so it does not reach significance. The
interval, -0.10 to 0.61, includes the paper's 0.38. One of 22 combinations of variant, window and sample, without rejection of segments, gives R = 0.40, p = 0.036.''')
md('## Sources\n\nsLORETA is computed here on the fsaverage template of MNE in place of the LORETA-KEY program, with 2648 cortical voxels of 5 mm. The regularization, which the paper does not give, uses a signal-to-noise ratio of 3.')
co('src')
claim('source-low-skill-no-differences','Sources, low math skill','srclow',res='''No voxel reaches the corrected threshold in any of the six comparisons with untransformed values, the primary reading (corrected p from 0.11 to
0.91), under all five seeds. With log-transformed values one voxel does, for P150 in addition (p = 0.024).''')
claim('source-p300-left-spl','Sources, high math skill, P300 in subtraction','srchigh',res='''Under no reading does a voxel reach the threshold (corrected p from 0.42 to 0.59 over readings and seeds). The extreme t is negative, as
in the paper, but it lies in the left lateral orbitofrontal cortex, not the superior parietal lobule, where the lowest t is -1.22 to -2.30. Without ICA
an occipital effect appears (t = -4.36, p = 0.028), also outside the paper's region.''')
co('time')
rows='\n'.join(f"| `{k}` | {N[o['outcome']]}{' ('+o['blocked_by'].replace('_',' ')+')' if o['outcome']=='blocked' else ''}{', on an assumption' if o.get('assumed') else ''} |" for k in claims for o in [out[k]])
md(f'''
## Summary

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**Behaviour and groups.** The dataset gives the paper's groups, BMI and response times nearly exactly, so it is the
paper's data.

**ERPs.** The group effects of the subtraction condition were not found. The voltages also differ in sign from the paper's:
the parietal amplitude at 300 to 500 ms is positive here and negative in the paper. The crossover of weight and skill over the
centro-parietal sensors is present in direction at p = 0.065. The paper's time-locking, reference or baseline may differ from what its text says, and that is a
question for its authors.

**Differences from the paper's method.** Components, bad channels and segments were chosen by automatic rules, not by eye. Four children
fell under the paper's own forty percent rule, which leaves 58. sLORETA ran on another head model.

**The dataset.** `sub-01_events.tsv` holds sub-02's responses. Event onsets do not match the EEG files' time. The events files leave out
the condition, and 40 children did a version of the task that the paper does not describe. The CAS, socioeconomic, BMI percentile and
psychometric scores are missing.
''')
nb=nf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'},'language_info':{'name':'python'}})
for i,x in enumerate(nb.cells): x['id']=f'cell-{i:03d}'
nf.write(nb,R+'entries/alatorre-cruz-2022/reproduce_alatorre_cruz_2022.ipynb')
import shutil; shutil.copy('attempt.yaml',R+'attempts/alatorre-cruz-2022-01.yaml')
T="\n".join(f"| {k} | {N[o['outcome']]}{': '+o['blocked_by'].replace('_',' ') if o['outcome']=='blocked' else ''} |" for k in claims for o in [out[k]])
open(R+'entries/alatorre-cruz-2022/README.md','w').write(f'''# Alatorre-Cruz et al. (2022) from OpenNeuro ds004019

Tests the findings of [Alatorre-Cruz et al. (2022)](https://doi.org/10.3389/fnhum.2022.760234) on
[OPENNEURO:ds004019](https://openneuro.org/datasets/ds004019/versions/1.0.0), the raw EEG of 62 obese and
non-obese preteens in an arithmetic task.

| Claim | Outcome |
|---|---|
{T}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The groups, BMI and response times match the paper nearly exactly. The group effects in the subtraction ERPs were not
found, and the parietal amplitude at 300 to 500 ms is positive here where the paper has a negative N400. The paper cleaned
the EEG by eye; an automatic substitute is used here, so every ERP outcome rests on that assumption.

Checks made that passed: group sizes, sexes and BMI against Table 2, the sampling rate, RT against the response events in the
EEG files, and the alignment of events and EEG across children (four children's averages were too unlike the others to
confirm it). The problems found are in the attempt record,
[`attempts/alatorre-cruz-2022-01.yaml`](../../attempts/alatorre-cruz-2022-01.yaml).

- `reproduce_alatorre_cruz_2022.ipynb`: the analysis. It takes about 16 minutes, most of it reading and cleaning 18.5 GB of EEG
  as a stream.
- `mathtask.py`: reading the recordings and their embedded events, cleaning, ERP measures, the ANOVA, and sLORETA. Other notebooks
  on this dataset can import it. It documents where every parameter comes from.
''')
E
cat > att.py <<'E'
import yaml
NB='reproduce_alatorre_cruz_2022.ipynb'
O=[]
def o(cid,outcome,notes,dev=(),measured=None,assumed=False,blocked=None):
    d={'claim':cid,'outcome':outcome}
    if blocked: d['blocked_by']=blocked
    else: d.update(notebook=NB,output='claim:'+cid)
    if measured is not None: d['measured']=measured
    if assumed: d['assumed']=True
    d['notes']=notes
    if dev: d['deviations']=list(dev)
    O.append(d)
LAB='The groups are the labels in participants.tsv, the paper\'s own assignment, as the claims file directs.'
CELL='Addition and subtraction are the one-operator cells Op+ and Op- of the events inside the EEG files. The paper describes problems of "two operands" (Methods, Experimental Design), and the RTs of these cells give Table 3. For 40 children this is 60 trials per condition, where the paper says 120.'
CLEAN='Assumed, as the paper removed components and segments by eye (Data Acquisition/Pre-processing; Event-Related Potential Data). Components that ICLabel calls artifact are removed; channels above 100 microvolts are interpolated within a segment while fewer than ten are bad, the paper\'s limit per recording, and other segments are dropped. The rule was set on the number of segments kept in four subjects, before any group comparison. Five other cleaning variants are shown.'
S58='The 58 children with at least forty percent of artifact-free segments in both conditions, by the paper\'s rule (Event-Related Potential Data); the paper\'s F(1,58) means it kept all 62. All 62 are shown as a variant.'
W='The rule that sets the measurement windows is not given. W1 is the printed range; W2 is a window half as wide centred on the peak of the collapsed average, a width assumed here.'
Q=' Question for the authors, in the findings.'
E=[LAB,CELL,CLEAN,S58,W]
o('clustering-four-groups','reproduced','Raw values, reading (a), give 14, 15, 18 and 15, with accuracy as a percentage or arcsine transformed and under all five seeds. 61 of 62 children get the label of participants.tsv; sub-39 differs. With z-scores of the four variables the counts are 13, 16, 15, 18 (percentage) and 17, 12, 15, 18 (arcsine), and 43 and 45 labels agree. The labels supplied with the dataset count 14, 15, 17 and 16.',
 ['The CAS score is not in the dataset, so four of the five variables are used. With raw values it cannot matter; the smallest margin between the two clusters is 3227 in squared distance, and a score from 0 to 30 can add at most 900.',CELL,'RT over correct trials and accuracy over all trials enter the clustering; the paper does not say which.','100 random starts, a standard choice.'],[14,15,18,15])
cas='CAS scores are not in the dataset, whose only per-subject variables are age, sex, BMI, weight group and skill group. The paper names no other deposit.'
o('fig3a-cas-weight','blocked',cas,blocked='data_missing'); o('fig3a-cas-skill','blocked',cas,blocked='data_missing')
o('table2-age-ses-no-difference','blocked','Socioeconomic status is not in the dataset, and the criterion needs both measures. Age, given in whole years, shows no effect of weight (F(1,58) = 1.14, p = 0.29), skill (0.27, p = 0.60) or their interaction (0.04, p = 0.85), which agrees with the claim.',blocked='data_missing')
o('table2-bmi','blocked','BMI percentile is not in the dataset, and the criterion needs both measures. The BMI half matches the paper, with F(1,58) = 144.93 against 144.88, p = 2e-17, interaction p = 0.60, and group means 26.37, 26.87, 17.44 and 17.13 against 26.40, 26.90, 17.45 and 17.13. The percentile was not derived, as the paper names no growth reference and ages are in whole years.',blocked='data_missing')
o('table2-sex-no-difference','reproduced','Weight group chi2(1) = 0.014, p = 0.91; skill level chi2(1) = 1.088, p = 0.30, without continuity correction. With it, p = 1.00 and 0.43. The counts are those of Table 2.',[LAB])
o('accuracy-no-differences','reproduced','Over all trials, addition weight p = 0.94, skill p = 0.053, interaction p = 0.66; subtraction 0.34, 0.056 and 0.77. Over answered trials every p is 0.18 or more. Answered trials give Table 3 more closely (addition 1.06, 1.08, 1.14, 1.15; subtraction 1.04, 1.09, 1.11, 1.16), so the paper probably scored those.',[LAB,CELL])
o('rt-no-weight-difference','reproduced','Correct trials, addition weight F(1,58) = 1.53, p = 0.22, interaction p = 0.97; subtraction 2.27, p = 0.14, interaction p = 0.87. Obese children are 18.5 and 22.7 ms slower. Answered trials give the same (weight p = 0.29 and 0.13).',[LAB,CELL])
o('rt-skill-addition','reproduced','Correct trials, reading (a), F(1,58) = 98.05 (paper 98.02), p = 4e-14. Reading (b) also matches (F = 105.17). RT is a clustering variable, so the effect is partly built into the groups.',[LAB,CELL],[850.58,826.40,651.82,626.11])
o('rt-skill-subtraction','reproduced','Correct trials, reading (a), F(1,58) = 107.71 (paper 108.24), p = 8e-15. The obese low-skill mean is 18 ms below the paper\'s, and the other three are within 0.1 ms. Reading (b) also matches (F = 90.90). RT is a clustering variable, so the effect is partly built into the groups.',[LAB,CELL],[845.85,819.90,648.18,615.75])
pt=' are not in the dataset. The paper names no other deposit.'
o('table4-tm-weight','blocked','D-KEFS trail making scores'+pt,blocked='data_missing')
for k in('table4-wrat-weight','table4-wrat-skill'): o(k,'blocked','WRAT-4 scores'+pt,blocked='data_missing')
o('table4-other-tests-no-difference','blocked','BRIEF, CMS, WASI-II, WCST and D-KEFS scores'+pt,blocked='data_missing')
o('accepted-segments','partially_reproduced','The percentage accepted does not differ between obese and non-obese (addition t(60) = -0.18, p = 0.85; subtraction t(60) = 0.58, p = 0.56). Before keeping correct trials the means are 59.2 (within tolerance) and 57.8 (outside); after, 42.7 and 40.2 (both outside). The printed rule, any channel above 100 microvolts, keeps 22.0 and 20.2 correct segments.',[CELL,CLEAN,'All 62 children, as the paper\'s t(60) has.'],[59.2,57.8],True)
o('erp-components-present','not_reproduced','None of the six averages has the expected sign. P150 is -1.39 and -1.39 microvolts, P300 -0.83 and -0.54, N400 1.25 and 1.01 (addition, subtraction). The frontal positivity peaks at 222 ms between a trough at 138 ms and a negativity after 300 ms. The parietal regions are positive over 300 to 500 ms (2.34 to 3.79) and the central ones slightly negative (-0.32 to -0.99). An occipital positivity at 100 to 150 ms supports the polarity and timing. In every variant P150 is negative and N400 positive; P300 is 0.02 and 0.03 with all 62 and no rejection.'+Q,[CELL,CLEAN,S58],None,True)
o('erp-addition-no-differences','reproduced','0 of 72 tests have an FDR-corrected p below 0.05 over the regions (smallest 0.12) or over the condition; 1 of 72 has an uncorrected p below 0.05 (weight on central N400 amplitude, p = 0.020). All 62 give 0 as well. Of 22 combinations of sample, cleaning and window, 7 have one or two tests below 0.05 after FDR over regions, and none over the condition.',E+['FDR over the regions of one component, measure and effect, the claims file\'s assumption.'],None,True)
o('p150-subtraction-no-differences','reproduced','0 of 12 main effects have p below 0.05 (smallest uncorrected 0.16, corrected 0.26). Two weight by skill interactions in latency, left frontal and fronto-central, have corrected p = 0.049; the claim does not cover them. Without rejection of segments one main effect has a corrected p of 0.048 (58 children) or 0.033 (62).',E,None,True)
o('fig4a-p300-latency','not_reproduced','W1 and L1 give 225.4 and 225.3 ms, F = 0.004, p = 0.95 (FDR 1.00). The other readings give p = 0.25 (W1, L2), 0.74 (W2, L1) and 0.54 (W2, L2). No cleaning variant has p below 0.18. The latencies are those of the frontal peak at 222 ms.'+Q,E,[225.4,225.3],True)
o('fig4b-n400-latency-right-central','not_reproduced','W1 and L1 give 383.0 and 379.7 ms, F = 0.10, p = 0.76 (FDR 0.76). The other readings give p = 0.54 (W1, L2), 0.73 (W2, L1) and 0.35 (W2, L2). Among the variants the nearest is 369.7 against 394.1 ms, p = 0.056 (no ICA, 62 children).'+Q,E,[383.0,379.7],True)
o('fig4b-n400-latency-central','not_reproduced','Obese are shorter, without significance. W1 and L1 give 360.0 against 369.0 ms, F = 0.72, p = 0.40 (FDR 0.48); the other readings p = 0.24, 0.20 and 0.44. With no rejection of segments and W2, p = 0.027 (58 children, L2), 0.047 and 0.031 (62, L1 and L2) in the paper\'s direction, with FDR p of 0.17 or more. The opposite effect, which would match the printed means, is not found.'+Q,E,None,True)
o('fig5a-n400-amplitude-left-parietal','not_reproduced','Interaction p = 0.60 (W1) and 0.69 (W2). Low skill, obese minus non-obese 0.49 microvolts, p = 0.61; high skill -0.17, p = 0.84; with Tukey over four groups 0.95 and 1.00. The amplitudes are positive, opposite in sign to the paper\'s. No variant has an interaction p below 0.27.'+Q,E,[2.86,2.38],True)
o('fig5b-n400-amplitude-centroparietal','not_reproduced','The direction is the paper\'s, but the interaction has p = 0.065 (W1) and 0.069 (W2), FDR 0.39 and 0.42. Low skill, obese minus non-obese 1.98 microvolts (paper 2.53), p = 0.12; high skill -1.62, p = 0.27; with Tukey over four groups 0.50 and 0.60. No variant has an interaction p below 0.058. The amplitudes are positive, opposite in sign to the paper\'s.'+Q,E,[4.03,2.05],True)
o('source-low-skill-no-differences','reproduced','Untransformed, window means, corrected p = 0.11, 0.91 and 0.18 in addition and 0.60, 0.56 and 0.54 in subtraction (P150, P300, N400). Over the five seeds the smallest is 0.105 to 0.113. With log-transformed values P150 in addition has one voxel beyond the threshold (p = 0.024, left postcentral).',[LAB,CELL,CLEAN,S58,'sLORETA computed here on the fsaverage template with 2648 cortical voxels of 5 mm, not in LORETA-KEY with 6239.','Assumed, as the settings are not given. The mean over the printed window, untransformed values (the claims file\'s primary reading), and regularization for a signal-to-noise ratio of 3, MNE\'s default for averages.'],None,True)
o('source-p300-left-spl','not_reproduced','Window means, untransformed, extreme t = -2.93, p = 0.55; log -3.08, p = 0.49; every frame -4.05, p = 0.58, and log -4.40, p = 0.43. Over five seeds the p ranges are 0.530 to 0.545, 0.479 to 0.490, 0.572 to 0.592 and 0.423 to 0.439. The extreme lies in the left lateral orbitofrontal cortex under all four; the lowest t in the left superior parietal lobule or BA 5 is -1.22 to -2.30. Without ICA the extreme is -4.36, p = 0.028, in the left lateral occipital cortex.',[LAB,CELL,CLEAN,'All 31 high-skill children (15 obese, 16 non-obese), as in the paper.','sLORETA computed here on the fsaverage template with 2648 cortical voxels of 5 mm, not in LORETA-KEY with 6239.','Assumed, regularization for a signal-to-noise ratio of 3, as the paper gives none; ratios of 1 and 10 are shown.'],-2.93,True)
o('fig7a-bmi-tm-correlation','blocked','Trail making scores'+pt,blocked='data_missing')
o('fig7b-bmi-n400-correlation','not_reproduced','27 low-skill children, W1, R = 0.29 (95% interval -0.10 to 0.61), p = 0.14; W2 R = 0.25, p = 0.21. All 31 give 0.22, p = 0.23. The sign is the paper\'s, and the interval includes 0.38. Of 22 combinations of sample, cleaning and window, one has p below 0.05 (no rejection, 58 children, W1, R = 0.40, p = 0.036).'+Q,E,0.29,True)
o('fig7c-tm-n400-correlation','blocked','Trail making scores'+pt,blocked='data_missing')
def d(kind,sev,s,out): return dict(kind=kind,about='data',severity=sev,statement=s,notebook=NB,output=out)
F=[
d('metadata_error','critical','sub-01_events.tsv holds the responses of sub-02. ACC and RT are the same in all 240 rows of the two files, and differ from the events inside sub-01\'s own EEG file (RT agrees in 1 row, ACC in 118). In the other recordings the events.tsv agrees with the EEG file.','finding-sub01-events'),
d('metadata_error','major','The onsets in all 62 events.tsv files do not match the time of the EEG files. They run through the breaks that the EEG files leave out, so the last onset lies after the end of every recording, and the difference changes by 39 to 1616 s within a recording. In sub-11 they go backwards. They are also in milliseconds, where BIDS asks for seconds.','finding-onset-clock'),
d('metadata_insufficient','major','The events.tsv files do not say which trials are additions and which subtractions, the paper\'s two conditions. The cell codes can be recovered from the events inside the EEG files.','finding-task-versions'),
d('metadata_insufficient','major','Two versions of the task are mixed without a label. 40 children had 60 additions and 60 subtractions beside 120 problems with two operators; 21 had 120 and 120, and one 90 and 90. The paper says all had 120 and 120 with two operands. The versions are spread unevenly over the groups (9 of 14 obese low-skill children had the one-operator version, 3 of 16 non-obese high-skill ones), and accuracy on the same cells differs between them (0.57 and 0.52 against 0.84 and 0.85).','finding-task-versions'),
d('data_missing','major','The CAS score, socioeconomic status, BMI percentile and all psychometric scores (BRIEF, D-KEFS, CMS, WASI-II, WCST, WRAT-4) of the paper are not in the dataset. Nine claims need them.','finding-missing-scores'),
d('data_missing','minor','sub-06_events.tsv lacks the last trial (239 rows, 240 trials in the EEG file), and sub-46 has 180 trials, not 240, with a shorter recording.','finding-small-problems'),
d('metadata_error','minor','The electrodes.tsv positions are in centimetres (a median of 10.1 from the origin), and coordsystem.json says mm.','finding-small-problems'),
dict(kind='methods_unavailable',about='paper',statement='The paper has a frontal positivity at 100 to 200 and 200 to 400 ms and a negative centro-parietal N400 of -1.7 to -4.2 microvolts at 300 to 500 ms. In the raw data, time-locked to the answer choices, average-referenced and baselined as the Methods say, the frontal regions are negative at 100 to 200 ms and the parietal ones positive at 300 to 500 ms under every cleaning variant. Question for the authors. Which event, reference and baseline were used for the averages, and were the onsets taken from the events.tsv files?'),
dict(kind='methods_unavailable',about='paper',statement='Questions for the authors on the ERP measures. Which components and segments were removed for each child, how were all 62 children kept under the forty percent rule, how did the collapsed localizer set the measurement windows, was peak latency taken per sensor, and which p-values were corrected together by FDR?'),
dict(kind='methods_unavailable',about='paper',statement='Questions for the authors on the sources. Which sLORETA regularization, normalization and transform were used, and did the P300 enter as a window mean or frame by frame?'),
dict(kind='paper_inconsistency',about='paper',statement='Table 3 gives a subtraction accuracy of 1.86 for non-obese low-skill children, above the maximum of the arcsine transform. The data give 1.09 over answered trials, so it is probably a misprint. For obese low-skill children in subtraction the data give 1.04 and 845.85 ms, where the table has 0.97 and 864.00 ms; the other response times match within 0.1 ms.'),
dict(kind='paper_inconsistency',about='paper',statement='The printed chi-squared statistics for sex, 0.91 and 0.29, are the p-values of the tests on these data (0.906 and 0.297), not the statistics (0.014 and 1.088).'),
]
import json
sch=json.load(open('schemas/attempt.schema.json'))
props=sch['properties']['findings']['items']['properties']; print(list(props))
key='statement' if 'statement' in props else [k for k in props if k in('what','description','finding','summary')][0]
for f in F:
    if key!='statement': f[key]=f.pop('statement')
A=dict(schema_version=3,id='alatorre-cruz-2022-01',datasets=[dict(archive='openneuro',id='ds004019',version='1.0.0',doi='10.18112/openneuro.ds004019.v1.0.0',relation='primary')],
 paper='doi:10.3389/fnhum.2022.760234',date='2026-12-29',entry='alatorre-cruz-2022',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52562685693')),
 inputs=[dict(what='The fsaverage template head, its boundary element model, 5 mm volume grid and the Desikan-Killiany and PALS-B12 atlases, fetched by MNE, for the source claims.',source='https://osf.io/3bxqt (version 2) and https://osf.io/7ve8g (version 4), the files that the locked mne package pins')],
 outcomes=O,findings=F)
yaml.safe_dump(A,open('attempt.yaml','w'),sort_keys=False,allow_unicode=True,width=110)
import collections; print(collections.Counter(x['outcome'] for x in O),len(O))
E
P=python3; $P att.py && $P build.py && cd  && python tools/entry.py check entries/alatorre-cruz-2022; grep -n "—\|rather\| – " entries/alatorre-cruz-2022/* attempts/alatorre-cruz-2022-01.yaml | cut -c1-120 | head; date -u
```

```
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
Counter({'blocked': 10, 'reproduced': 9, 'not_reproduced': 8, 'partially_reproduced': 1}) 28
0 error(s)
grep: entries/alatorre-cruz-2022/__pycache__: Is a directory
Tue Dec 29 17:21:24 UTC 2026
```

**Agent**

Checks pass. I'm fixing one count (ten claims need the missing scores, not nine), then doing the required clean-environment run. It streams all 18.5 GB again, so about 16 minutes.

**Agent calls Bash**

```bash
cd $TMPDIR/nb && sed -i 's/Nine claims need them\./Ten claims are blocked for want of them./' att.py && python3 att.py >/dev/null && python3 build.py && cd  && python tools/entry.py all entries/alatorre-cruz-2022 2>&1 | tail -15; date -u
```

```
Installed kernelspec registry-alatorre-cruz-2022 in executed/alatorre-cruz-2022/.venv/share/jupyter/kernels/registry-alatorre-cruz-2022
0 error(s)
pass  reproduce_alatorre_cruz_2022.ipynb  (917 s)
Tue Dec 29 17:37:02 UTC 2026
```

**Agent**

It passes in 15 minutes. Now checking that the clean run printed the same numbers the conclusions quote, then building the handover.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/cmp.py <<'E'
import nbformat,re,os,sys
nb=nbformat.read('executed/alatorre-cruz-2022/reproduce_alatorre_cruz_2022.ipynb',4)
txt='\n'.join(o.get('text','') for c in nb.cells if c.cell_type=='code' for o in c.outputs)
err=[o for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error' or o.get('name')=='stderr']
print('errors/stderr',[str(e.get('text',''))[:200] for e in err], [l for l in txt.splitlines() if 'min' in l and ('read and' in l or 'Whole' in l)])
dev=open(os.environ['TMPDIR']+'/nb/dev.txt').read()
norm=lambda s:[re.sub(r'\s+',' ',l).strip() for l in s.splitlines() if l.strip()]
a,b=set(norm(dev)),norm(txt)
d=[l for l in b if l not in a and not re.search(r'MD5E|[0-9a-f]{40}',l)]
print(len(b),'lines; not in the development run:',len(d));print('\n'.join(d[:40]))
E
python3 $TMPDIR/nb/cmp.py; python tools/entry.py handover entries/alatorre-cruz-2022 | tail -4; rm -rf entries/alatorre-cruz-2022/__pycache__; python tools/entry.py check entries/alatorre-cruz-2022; git status --short | head; date -u
```

```
errors/stderr ['executed/alatorre-cruz-2022/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets', "Downloading data from 'https://osf.io/download/7ve8g?version=4' to file '/tmp/claude-1001/tmpk15dbhpq/temp.zip'.\n"] ['62 recordings of ds004019 1.0.0 read and reduced in 12.8 min', 'Whole notebook: 15.2 min']
662 lines; not in the development run: 7
62 recordings of ds004019 1.0.0 read and reduced in 12.8 min
Checksum id of each file read:
executed/alatorre-cruz-2022/.venv/lib/python3.13/site-packages/tqdm/auto.py:21: TqdmWarning: IProgress not found. Please update jupyter and ipywidgets. See https://ipywidgets.readthedocs.io/en/stable/user_install.html
from .autonotebook import tqdm as notebook_tqdm
Downloading data from 'https://osf.io/download/3bxqt?version=2' to file '/tmp/claude-1001/tmpx7hfb381/temp.zip'.
Downloading data from 'https://osf.io/download/7ve8g?version=4' to file '/tmp/claude-1001/tmpk15dbhpq/temp.zip'.
Whole notebook: 15.2 min
wrote executed/alatorre-cruz-2022/handover
0 error(s)
 M tools/runner/chain.sh
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
[... 2 more lines not kept]
```

**Agent**

The attempt on alatorre-cruz-2022 is finished: 9 claims reproduced, 1 partially, 8 not reproduced and 10 blocked. The entry passes its checks and a clean run, and the handover is built. Nothing is committed.

The dataset is clearly the paper's: groups, BMI and response times match almost exactly. None of the paper's subtraction ERP group effects reached significance.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| `clustering-four-groups` | Reproduced | 14/15/18/15 against 14/15/17/16 |
| `table2-sex-no-difference` | Reproduced | p = 0.91 and 0.30 |
| `accuracy-no-differences` | Reproduced | smallest p 0.053 |
| `rt-no-weight-difference` | Reproduced | p = 0.22 and 0.14 |
| `rt-skill-addition` | Reproduced | F = 98.05 against 98.02 |
| `rt-skill-subtraction` | Reproduced | F = 107.71 against 108.24 |
| `erp-addition-no-differences` | Reproduced* | 0 of 72 tests after FDR |
| `p150-subtraction-no-differences` | Reproduced* | 0 of 12 main effects |
| `source-low-skill-no-differences` | Reproduced* | smallest corrected p 0.11 |
| `accepted-segments` | Partially reproduced* | no group difference; 59.2 and 57.8 segments against 54 and 50 |
| `erp-components-present` | Not reproduced* | none of six averages has the paper's sign |
| `fig4a-p300-latency` | Not reproduced* | p = 0.95 |
| `fig4b-n400-latency-right-central` | Not reproduced* | p = 0.76 |
| `fig4b-n400-latency-central` | Not reproduced* | p = 0.40, in the paper's direction |
| `fig5a-n400-amplitude-left-parietal` | Not reproduced* | interaction p = 0.60 |
| `fig5b-n400-amplitude-centroparietal` | Not reproduced* | the paper's crossover pattern, p = 0.065 |
| `source-p300-left-spl` | Not reproduced* | t = -2.93, p = 0.55, in another region |
| `fig7b-bmi-n400-correlation` | Not reproduced* | R = 0.29, p = 0.14 |
| `fig3a-cas-weight`, `fig3a-cas-skill`, `table2-age-ses-no-difference`, `table2-bmi`, `table4-tm-weight`, `table4-wrat-weight`, `table4-wrat-skill`, `table4-other-tests-no-difference`, `fig7a-bmi-tm-correlation`, `fig7c-tm-n400-correlation` | Blocked | `data_missing` |

\* Rests on a stated assumption.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** `sub-01_events.tsv` holds sub-02's responses. I used the events embedded in the EEG files instead.
- **Major:**
  - Event onsets do not match the EEG files' time in any recording.
  - The events files do not label addition and subtraction; the labels are recoverable from the EEG files.
  - 40 of 62 children did a mixed task version, half of it two-operator problems, which the paper does not describe. The versions are uneven across groups.
  - The CAS, socioeconomic, BMI percentile and psychometric scores are missing.
- **Minor:** one missing trial row, one short recording, and a wrong electrode unit.

**Assumptions**
- The paper cleaned the EEG by eye. I used automatic component, channel and segment rules, set on segment counts in four subjects before any group comparison. Five variants are shown.
- Four children fall under the paper's 40% rule, so the main ERP analysis has 58. All 62 are run as a variant.
- The width of the second window reading and the sLORETA regularization are my choices.

**Questions for the paper's authors**
- Which event, reference and baseline were used? The parietal voltage at 300 to 500 ms is positive here and negative in the paper, under every cleaning variant.
- What were the cleaning choices, the window rule, the FDR sets and the sLORETA settings?

I also recorded two likely misprints: Table 3's 1.86, and the chi-squared values for sex. I had no questions for a reader.

## 3. Protocol points

1. **Claims with half their data missing** (age/SES, BMI/percentile): no rule is given. I blocked them and showed the testable half, where BMI matches.
2. **Claims depending on a claim missing one input:** clustering lacks the CAS score. I tested it because, on raw values, no score from 0 to 30 could move a child between clusters.
3. **By-eye steps:** the protocol does not say how to tune an automatic substitute without bias. I used only quality measures.
4. **A rule that conflicts with the paper's reported sample** (40% rule against 62 kept): I followed the rule and showed both.
5. **Seeds:** five seeds would mean five full ICA runs. I started ICA from a fixed identity matrix, so only the clustering and permutation tests use seeds.
6. **"Do not download files to disk":** it is unclear for software templates. MNE fetches its head template to a temporary folder, listed under `inputs`.
7. **Variants that disagree with the main analysis:** no rule beyond the readings. The main analysis decides, and the notes list the exceptions.

## 4. Runtime and failures

- The clean notebook run took 15 minutes, and its numbers match those quoted in the conclusions. The whole attempt took about 75 minutes.
- Nothing failed in the final run. One download stalled briefly during development.
- For four children (sub-37, 39, 41 and 49) I could not confirm event timing from their averages.
- `git status` shows untracked dotfiles in the repository root, such as `.bashrc` and `.mcp.json`. They look like sandbox placeholders and should not be committed. The change to `tools/runner/chain.sh` was there before I started.

## End of run

51 turns, 51 minutes, $5.22 at API prices, result: success.
