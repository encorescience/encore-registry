# mittag-2022 · author · run 51931402832

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper entries attempts claims docs docs/archives tools
```

**Agent calls Bash**

```bash
cat claims/mittag-2022.yaml README.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (81.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/23b763cb-26db-47d7-b074-c99fee7a93b5/tool-results/bvphd4ld4.txt

Preview (first 2KB):
Sat Dec 26 10:10:20 UTC 2026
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
[... 44 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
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
 "file_path": "claims/mittag-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Mittag, Larson, Taulu, Clarke & Kuhl (2022), "Reduced Theta Sampling in Infants at
2	# Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning", Int. J. Environ. Res.
3	# Public Health 19(3), 1180, doi:10.3390/ijerph19031180.
4	#
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader saw only the title and
7	# description of the dataset on the archive, and none of its data.
8	#
9	# Text read: the version of record as served by Europe PMC (PMC8835181, open access JATS), full
10	# text with Methods, tables and figure legends (paper/10.3390-ijerph19031180.txt). The text cites
11	# no supplement and none is recorded for it. No PDF was supplied, so the figures were not seen, and
12	# nothing here is read off a figure.
13	#
14	# Code: the paper links to no analysis code, so none was read. The Methods name MNE-Python 0.19.2,
15	# MaxFilter, FreeSurfer and statsmodels.
16	#
17	# The data the paper used. Final sample of 53 infants from English-speaking homes: 24 at 6 months
18	# (12 at risk for dyslexia, 12 control) and 29 at 12 months (14 at risk, 15 control). Three of the
19	# infants recruited (31 and 48) took part at both ages; whether they are in the final sample is not
20	# said. Risk means a biological parent with diagnosed dyslexia and a further
[... 579 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/archives/openneuro.md; ls -R paper entries claims questions targets docs tools attempts| head -150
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
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries | head -5; ls paper; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -c 14000; cat papers/datasets/mittag-2022.yaml; ls papers/author-notes | grep mittag; ls questions | head -3; ls schemas
```

```
entries:
adams-2017
aimon-2019
alasfour-2024
allen-2026
10.3390-ijerph19031180.txt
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
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/'+[f for f in __import__('os').listdir('entries/fouke-2025') if f.endswith('.ipynb')][0]))
print(nb['metadata'])
for c in nb['cells'][:9]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:3000])
E
wc -c docs/design.md; head -c 9000 docs/design.md
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
--- markdown {} 55a2264c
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

[... 344 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004229", tag: "1.0.3") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))
s=d["data"]["snapshot"];print(s["description"]);f=s["files"];print(len(f))
import os
json.dump(f,open(os.environ["TMPDIR"]+"/files.json","w"))
for x in f: print(x["size"],x["filename"],x["annexed"],x["id"],x["urls"][0][:60])
E
python3 $TMPDIR/ls.py; nproc; free -g|head -2; which uv python; python --version
```

```
{'Name': 'amnoise', 'ReferencesAndLinks': ['Mittag, M., Larson, E., Clarke, M., Taulu, S., & Kuhl, P. K. (2021). Auditory deficits in infants at risk for dyslexia during a linguistic sensitive period predict future language. NeuroImage: Clinical, 30, 102578. https://doi.org/10.1016/j.nicl.2021.102578', 'Mittag, M., Larson, E., Taulu, S., Clarke, M., & Kuhl, P. K. (2022). Reduced Theta Sampling in Infants at Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning. International Journal of Environmental Research and Public Health, 19(3), 1180. https://doi.org/10.3390/ijerph19031180'], 'HowToAcknowledge': 'If you use this data, please cite the references provided in this dataset description.'}
21
272 CHANGES False 48af0f49da1d6c536288dd7f611416c65776fb1f https://s3.amazonaws.com/openneuro.org/ds004229/CHANGES?vers
1580 README False 726d044b263a3b20e471c5ce64f0c5f74e65e25b https://s3.amazonaws.com/openneuro.org/ds004229/README?versi
1131 dataset_description.json False 2277afaace51216844d508a3d9834c94d1ad45d1 https://s3.amazonaws.com/openneuro.org/ds004229/dataset_desc
385 .gitattributes False 89b38f1fc35f86ddd51e24c73748037e139324c9 https://s3.amazonaws.com/openneuro.org/ds004229/.gitattribut
553 participants.json False de061dfc242fc7ad149db1314a3e3b37ce8322cd https://s3.amazonaws.com/openneuro.org/ds004229/participants
76 participants.tsv False 3ee39dd58608b6447a6efb0f5fdd573ca2f615bf https://s3.amazonaws.com/openneuro.org/ds004229/participants
99 sub-emptyroom/ses-20000101/sub-emptyroom_ses-20000101_scans.tsv False 7510cb477a0ae4060e53816056df6c858cf217dd https://s3.amazonaws.com/openneuro.org/ds004229/sub-emptyroo
31280 sub-emptyroom/ses-20000101/meg/sub-emptyroom_ses-20000101_task-noise_channels.tsv False 2c72e2f75a867a97317199ddc65ba7ff464b0251 https://s3.amazonaws.com/openneuro.org/ds004229/sub-emptyroo
194523391 sub-emptyroom/ses-20000101/meg/sub-emptyroom_ses-20000101_task-noise_meg.fif True SHA256E-s194523391--3b7c425c6fe52e94961ddbe7c755c53a4c
[... 18 more lines not kept]
```

**Agent**

The snapshot holds one infant's recording, so most group claims cannot be tested. I'll read the small files and the rest of the paper next.

**Agent calls Bash**

```bash
cat > $TMPDIR/small.py <<'E'
import json,urllib.request,os
f=json.load(open(os.environ["TMPDIR"]+"/files.json"))
for x in f:
    if x["size"]<5000 : 
        print("=====",x["filename"]); print(urllib.request.urlopen(x["urls"][0]).read().decode()[:4200])
q='{ dataset(id:"ds004229"){ snapshots{tag created} } snapshot(datasetId: "ds004229", tag: "1.0.3") { created summary{subjects sessions tasks} } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
print(urllib.request.urlopen(r).read().decode())
E
python3 $TMPDIR/small.py
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3390-ijerph19031180.txt",
 "offset": 28,
 "limit": 90,
 "allow_large": true
}
```

```
===== CHANGES
1.0.3 2023-11-03
  - Fix calibration and cross-talk filenames (move from meg_derivatives to subject folder with a BIDS name)
1.0.2 2022-08-02
  - Add ct_sparse.fif and sss_cal.dat to meg_derivatives
1.0.1 2022-08-02
  - Make public
1.0.0 2022-08-02
  - Initialize dataset

===== README
ILABS amnoise MEG BIDS dataset
==============================

This dataset contains MEG data from a single infant subject. For more
information, see the following publications, which should be cited if you use
this data:

- Mittag, M., Larson, E., Clarke, M., Taulu, S., & Kuhl, P. K. (2021). Auditory deficits in infants at risk for dyslexia during a linguistic sensitive period predict future language. NeuroImage: Clinical, 30, 102578. https://doi.org/10.1016/j.nicl.2021.102578
- Mittag, M., Larson, E., Taulu, S., Clarke, M., & Kuhl, P. K. (2022). Reduced Theta Sampling in Infants at Risk for Dyslexia across the Sensitive Period of Native Phoneme Learning. International Journal of Environmental Research and Public Health, 19(3), 1180. https://doi.org/10.3390/ijerph19031180
[... 376 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

One infant, no risk group, no CDI, and the only age given is 15 years. I'll check the remaining paper text, the other snapshots' file trees and the FreeSurfer derivatives.

**Agent calls Bash**

```bash
grep -n "3.2. ASSR\|Figure\|steady-state\|evoked\|power\|Data Availability\|representative" paper/*.txt | cut -c1-1500; grep -n -A14 "## 3.2" paper/*.txt | cut -c1-3000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/v.py <<'E'
import json,urllib.request
def g(q):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
base=None
for t in ["1.0.0","1.0.1","1.0.2","1.0.3"]:
    d=g('{ snapshot(datasetId: "ds004229", tag: "%s") { files(recursive: true) { filename size id directory } } }'%t)
    if d.get("errors"): print(d["errors"])
    f=d["data"]["snapshot"]["files"]; s={(x["filename"],x["id"]) for x in f}
    print(t,len(f)); 
    if base is not None:
        print(" added",sorted(s-base)); print(" removed",sorted(base-s))
    else: print(*sorted((x["filename"],x["size"],x["directory"]) for x in f),sep="\n")
    base=s
d=g('{ snapshot(datasetId: "ds004229", tag: "1.0.3") { files { filename size id directory } } }');print(d)
E
python3 $TMPDIR/v.py
curl -s "https://api.github.com/repos/OpenNeuroDatasets/ds004229/git/trees/1.0.3?recursive=1" | python3 -c "
import json,sys
for x in json.load(sys.stdin).get('tree',[]): print(x['mode'],x.get('size'),x['path'])"
```

Result: the fetched text is not kept.

**Agent**

The FreeSurfer files its derivatives README describes are in no snapshot. Next I'll set up a development environment and look at the recording itself.

**Agent calls Bash**

```bash
sed -n 541,560p paper/*.txt; cd $TMPDIR && uv venv -q --python 3.12 venv 2>&1 | tail -1; uv pip install -q --python venv/bin/python mne scipy pandas matplotlib fsspec aiohttp requests nbformat ipykernel nbclient h5io pymatreader 2>&1 | tail -3
cat > $TMPDIR/look.py <<'E'
import json,os,time,fsspec,mne,numpy as np,resource
t0=time.time()
F={x["filename"]:x["urls"][0] for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
u=F["sub-102/meg/sub-102_task-amnoise_meg.fif"]
fs=fsspec.filesystem("https")
f=fs.open(u,block_size=2**24,cache_type="readahead")
raw=mne.io.read_raw_fif(f,preload=True,allow_maxshield="yes",verbose="error")
print(time.time()-t0, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(raw.info); print(raw.info["subject_info"],raw.info["bads"],raw.first_samp,raw.info["dig"][:3],len(raw.info["dig"]))
print(raw.get_channel_types(unique=True)); 
names=[c for c in raw.ch_names if not c.startswith("MEG")]; print(names)
for c in names:
    d=raw.get_data(c)[0]; print(c,d.min(),d.max(),len(np.unique(d)))
ev=mne.find_events(raw,stim_channel="STI101",shortest_event=1,verbose="error")
print(np.unique(ev[:,2],return_counts=True)); print(ev[:30]); 
print(mne.chpi.get_chpi_info(raw.info)[0])
np.save(os.environ["TMPDIR"]+"/ev.npy",ev)
E
time venv/bin/python -I look.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cal.py <<'E'
import json,os,urllib.request
def g(q):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r))
f=g('{ snapshot(datasetId: "ds004229", tag: "1.0.2") { files(recursive: true) { filename urls } } }')["data"]["snapshot"]["files"]
o=[x for x in f if x["filename"].endswith("sss_cal.dat")][0]["urls"][0]
n=[x for x in json.load(open(os.environ["TMPDIR"]+"/files.json")) if x["filename"].endswith("calibration_meg.dat")][0]["urls"][0]
a,b=[urllib.request.urlopen(u).read().decode() for u in (o,n)]
print(a[:300]);print(b[:300])
A=[[float(v) for v in l.split()] for l in a.splitlines() if l.strip()];B=[[float(v) for v in l.split()] for l in b.splitlines() if l.strip()]
print(len(A),len(B), {len(r) for r in A},{len(r) for r in B})
import itertools
print(max(abs(x-y) for r,s in zip(A,B) for x,y in zip(r,s)), sum(r!=s for r,s in zip(A,B)))
for q in ["amnoise","dyslexia"]:
    d=g('{ datasets(first: 25, filterBy:{public:true}, query:"%s"){ edges{node{id name}} } }'%q); print(q,str(d)[:600])
E
python3 $TMPDIR/cal.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
113	-0.106600 0.046400 -0.060400 -0.012700 0.005700 -0.999903 -0.186801 -0.982403 -0.003300 -0.981487 0.190546 0.016294 -0.000907
112	-0.106600 0.046400 -0.060400 -0.186801 -0.982403 -0.003300 0.012700 -0.005700 0.999903 -0.981487 0.190546 0.016294 -0.002896
111	-0.106600 0.046400 -0.060400 -0.01270
MEG0113 -0.106600 0.046400 -0.060400 -0.012700 0.005700 -0.999903 -0.186801 -0.982403 -0.003300 -0.981487 0.190546 0.016294 -0.000907
MEG0112 -0.106600 0.046400 -0.060400 -0.186801 -0.982403 -0.003300 0.012700 -0.005700 0.999903 -0.981487 0.190546 0.016294 -0.002896
MEG0111 -0.106600 0.046400 -0.060
Traceback (most recent call last):
  File "/tmp/claude-1001/cal.py", line 10, in <module>
    A=[[float(v) for v in l.split()] for l in a.splitlines() if l.strip()];B=[[float(v) for v in l.split()] for l in b.splitlines() if l.strip()]
                                                                               ~~~~~^^^
ValueError: could not convert string to float: 'MEG0113'
```

**Agent**

The calibration file only gained sensor-name prefixes between snapshots. Next I'll time the preprocessing steps on a two-minute crop, so the full run can be estimated before I launch it.

**Agent calls Bash**

```bash
cat > $TMPDIR/sub.py <<'E'
import json,os,time,fsspec,mne,numpy as np,resource,urllib.request,io
mne.set_log_level("error")
F={x["filename"]:x["urls"][0] for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
t0=time.time()
def T(m):
    global t0; print(f"{m}: {time.time()-t0:.1f}s peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f}GB",flush=True); t0=time.time()
f=fsspec.filesystem("https").open(F["sub-102/meg/sub-102_task-amnoise_meg.fif"],block_size=2**24,cache_type="readahead")
raw=mne.io.read_raw_fif(f,preload=True,allow_maxshield="yes"); T("load")
x=raw.get_data("STI101")[0]
ev=mne.find_events(raw,stim_channel="STI101",shortest_event=1)
on=ev[ev[:,2]==1,0]-raw.first_samp; d=np.diff(on)/1200; print(len(on),"SOA",d.min(),np.median(d),d.max())
# pulse width of code 1, and the ID bits
print("1-pulse samples",np.unique([np.argmax(x[o:o+2000]==0) for o in on]))
ids=[]; e=ev.copy(); e[:,0]-=raw.first_samp
for o in on: 
    w=e[(e[:,0]<o)&(e[:,0]>o-1200)&(e[:,2]!=1)]; ids.append("".join(str(v) for v in w[:,2]))
print(ids[:4],len(set(ids)))
print("ID to onset ms",np.unique(np.round([(o-e[(e[:,0]<o)&(e[:,2]!=1),0].max())/1.2 for o in on]))[:10])
raw.crop(0,120); amp=mne.chpi.compute_chpi_amplitudes(raw,t_step_min=0.05,t_window="auto"); T("chpi amp 120s")
loc=mne.chpi.compute_chpi_locs(raw.info,amp); T("locs")
pos=mne.chpi.compute_head_pos(raw.info,loc); T("pos"); print(pos.shape, pos[:3]); print("gof",np.percentile(pos[:,7],[0,5,50]),"err mm",np.percentile(pos[:,8],[50,95,100])*1000)
print("range mm",np.ptp(pos[:,4:7],0)*1000)
raw.fix_mag_coil_types()
raw=mne.chpi.filter_chpi(raw,include_line=True); T("filter_chpi")
cal=os.environ["TMPDIR"]+"/none"
b=urllib.request.urlopen(F["sub-102/meg/sub-102_acq-calibration_meg.dat"]).read()
import inspect; print(inspect.signature(mne.preprocessing.maxwell_filter))
print(b.count(b"\n"))
sss=mne.preprocessing.maxwell_filter(raw,st_duration=8,st_correlation=.95,head_pos=pos,destination=None); T("maxwell")
E
cd $TMPDIR && time timeout 900 venv/bin/python -I sub.py 2>&1 | tail -40
```

```
load: 21.6s peak 6.9GB
110 SOA 8.6325 9.685833333333333 10.6175
1-pulse samples [13 14]
['8848884', '', '', ''] 2
ID to onset ms [ 488. 1850. 1854. 1884. 1887. 1888. 1905. 1920. 1941. 1950.]
chpi amp 120s: 1.2s peak 7.2GB
locs: 18.2s peak 7.2GB
pos: 0.1s peak 7.2GB
(166, 10) [[ 3.20500000e+01 -1.88868494e-01 -1.04424805e-02 -1.52535756e-02
  -2.40260381e-03 -9.64256408e-03  5.38460132e-02  9.98652690e-01
   1.96630054e-03  4.05274428e-04]
 [ 3.21500000e+01 -1.93921060e-01 -1.75305738e-02 -2.96593045e-02
  -3.11488057e-03 -9.13530207e-03  5.37764346e-02  9.98562939e-01
   2.03703834e-03  8.77208139e-03]
 [ 3.23500000e+01 -1.96462570e-01 -2.87059436e-02 -4.89022718e-02
  -4.46914590e-03 -9.87315061e-03  5.44432460e-02  9.98521071e-01
   2.06468385e-03  8.40103058e-03]]
gof [0.99764464 0.99808531 0.99835823] err mm [2.23089633 2.43165448 2.53463009]
range mm [26.2260179  26.57448623 18.59335261]
filter_chpi: 5.4s peak 7.2GB
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/venv/lib/python3.12/site-packages/mne && grep -n "fine_cal\b\|isinstance(.*dict\|def _read_cross_talk\|_read_ctc\|def _update_sensor" preprocessing/maxwell.py | head -40; grep -n "def _read_cross_talk" -A45 preprocessing/maxwell.py | head -70; grep -n "def read_fine_calibration" -A40 preprocessing/_fine_cal.py | head -70; grep -n "def _read_ctc" -A25 -r preprocessing io _fiff | head -40
```

```
21:from .._fiff.proc_history import _read_ctc
2295:def _reformat_fine_cal_dict(fine_cal):
2298:    if "cal_chans" in fine_cal:
2305:        ch_names = [f"MEG{ch_num:04d}" for ch_num in fine_cal["cal_chans"][:, 0]]
2306:        locs = fine_cal["cal_corrs"][:, -12:].astype(float)
2307:        coil_types = fine_cal["cal_chans"][:, 1]
2310:        stops = np.where(is_grad, fine_cal["cal_corrs"].shape[1] - 12, 1)
2312:            fine_cal["cal_corrs"][ii, start:stop].astype(float)
2317:        return deepcopy(fine_cal)
2320:def _prep_fine_cal(info, fine_cal, *, ignore_ref):
2321:    from ._fine_cal import read_fine_calibration
2323:    _validate_type(fine_cal, (dict, "path-like"))
2324:    if not isinstance(fine_cal, dict):
2325:        extra = op.basename(str(fine_cal))
2326:        fine_cal = read_fine_calibration(fine_cal)
2329:        fine_cal = _reformat_fine_cal_dict(fine_cal)
2334:    names_clean = _clean_names(fine_cal["ch_names"], remove_whitespace=True)
2335:    for ci, (name, name_clean) in enumerate(zip(fine_cal["ch_names"], names_clean)):
2349:    return info_to_cal, fine_cal, ch_names
2352:def _update_sensor_geometry(info, fine_cal, ignore_ref):
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/par.py <<'E'
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
import json,time,fsspec,mne,numpy as np,resource,concurrent.futures as cf,multiprocessing as mp
mne.set_log_level("error")
G={}
def work(a):
    k,pos=a; t=time.time(); r=G["raws"][k]
    s=mne.preprocessing.maxwell_filter(r,st_duration=8,st_correlation=.95,head_pos=pos)
    return s.get_data("meg").std(), time.time()-t
def locs(a):
    t=time.time(); r=G["hpi"][a]; amp=mne.chpi.compute_chpi_amplitudes(r,t_step_min=.05,t_window="auto")
    l=mne.chpi.compute_chpi_locs(r.info,amp); p=mne.chpi.compute_head_pos(r.info,l); return p,time.time()-t
def main():
    F={x["filename"]:x["urls"][0] for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
    f=fsspec.filesystem("https").open(F["sub-102/meg/sub-102_task-amnoise_meg.fif"],block_size=2**24,cache_type="readahead")
    raw=mne.io.read_raw_fif(f,preload=True,allow_maxshield="yes"); f.close()
    d=raw.get_data("meg"); g=mne.pick_types(raw.info,meg="grad"); 
    ptp=np.ptp(d.reshape(306,-1)[:, :1285000].reshape(306,-1,10000),2); med=np.median(ptp,1)
    m=mne.pick_types(raw.info,meg="mag"); 
    print("min window ptp grad",ptp[g].min(),"mag",ptp[m].min())
    for nm,i in (("grad",g),("mag",m)):
        o=i[np.argsort(med[i])]; print(nm,"median ptp",np.median(med[i]),"lowest",[(raw.ch_names[j],med[j]) for j in o[:3]],"highest",[(raw.ch_names[j],med[j]) for j in o[-6:]])
    del d
    raw.fix_mag_coil_types()
    G["hpi"]=[raw.copy().crop(8+32*k,8+32*(k+1),include_tmax=False) for k in range(4)]
    G["raws"]=[]
    t=time.time()
    with cf.ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as ex: R=list(ex.map(locs,range(4)))
    print("locs wall",time.time()-t,[r[1] for r in R],[len(r[0]) for r in R])
    for r in G["hpi"]:
        q=mne.chpi.filter_chpi(r.copy(),include_line=True).resample(400); G["raws"].append(q)
    t=time.time()
    with cf.ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as ex: S=list(ex.map(work,[(k,R[k][0]) for k in range(4)]))
    print("sss wall for 128 s",time.time()-t,S, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
main()
E
cd $TMPDIR && time timeout 400 venv/bin/python -I par.py 2>&1 | tail -30
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/par.py", line 35, in <module>
    main()
  File "/tmp/claude-1001/par.py", line 18, in main
    ptp=np.ptp(d.reshape(306,-1)[:, :1285000].reshape(306,-1,10000),2); med=np.median(ptp,1)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 393210000 into shape (306,newaxis,10000)

real	0m25.576s
user	0m2.688s
sys	0m3.354s
Shell cwd was reset to
```

**Agent**

Both inputs can be dicts, so nothing needs to go to disk. I'll fix the reshape and rerun the timing.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/ptp=np.ptp.*/ptp=np.ptp(d[:, :1280000].reshape(306,-1,10000),2); med=np.median(ptp,1)/' par.py && time timeout 300 venv/bin/python -I par.py 2>&1 | tail -30
```

```
min window ptp grad 6.39724740669474e-11 mag 1.6784638052240715e-11
grad median ptp 3.8831353747468534e-10 lowest [('MEG0912', np.float64(9.850025319029014e-11)), ('MEG0922', np.float64(1.0482311399923262e-10)), ('MEG1422', np.float64(1.0745763933629198e-10))] highest [('MEG1733', np.float64(5.884227837529957e-09)), ('MEG2342', np.float64(6.868796447612637e-09)), ('MEG1723', np.float64(6.927995781657147e-09)), ('MEG2112', np.float64(7.49702226004624e-09)), ('MEG1722', np.float64(7.56734858933786e-09)), ('MEG1643', np.float64(7.800054662639527e-09))]
mag median ptp 5.226761242166406e-11 lowest [('MEG0721', np.float64(2.8114821487156782e-11)), ('MEG0741', np.float64(3.1766522591437323e-11)), ('MEG0731', np.float64(3.3928958200491764e-11))] highest [('MEG1641', np.float64(9.025454272182016e-11)), ('MEG1731', np.float64(9.674737704551932e-11)), ('MEG2221', np.float64(1.270151584333834e-10)), ('MEG2111', np.float64(1.4065780952618368e-10)), ('MEG2341', np.float64(1.74829582753071e-10)), ('MEG1721', np.float64(2.294988924195549e-10))]
locs wall 10.717509508132935 [6.834232568740845, 10.47345757484436, 6.854677438735962, 10.304921627044678] [35, 63, 34, 62]
sss wall for 128 s 6.312052249908447 [(np.float64(4.457027365838106e-12), 5.005833625793457), (np.float64(4.799540320239666e-12), 6.067246198654175), (np.float64(4.532677935076386e-12), 4.9551262855529785), (np.float64(5.118780222409667e-12), 6.024718761444092)] 8.927612

real	0m49.375s
user	1m4.641s
sys	0m6.394s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/mittag-2022 && cat > entries/mittag-2022/amnoise.py <<'E'
"""Load and analyse the amplitude-modulated noise MEG recording of OPENNEURO:ds004229 (1.0.3).

The dataset is the example recording of Mittag, Larson, Taulu, Clarke and Kuhl (2022),
doi:10.3390/ijerph19031180. Everything is streamed from the pinned snapshot into memory; nothing is
written to disk.

Where each parameter comes from ("Methods" are the paper's):
- tSSS window 8 s, correlation limit 0.95; median head position; two magnetometer and two
  gradiometer cardiac projectors: Methods 2.6, paragraph 1.
- Flat channel limits (1e-13 T/m, 1e-15 T): Methods 2.5.
- Wavelets 2 to 80 Hz in 0.5 Hz steps, each of fixed 1 s duration, 40 ms lag, z-score against the
  baseline, the six bands: Methods 2.6, paragraph 4.
- Baseline (-0.2, 0 s): Methods 2.6, paragraph 3, where it is given for the noise covariance
  (reading O2a of the claims file). The second window (-1, 0 s) is reading O2b.
- Stimulus: 0.3 s constant envelope, 6 s of modulation rising linearly from 2 to 80 Hz, 0.3 s
  constant envelope: Methods 2.4.
- Assumption: "fixed duration of 1 s" is n_cycles / frequency = 1 s, the time window of a Morlet
  wavelet in MNE-Python, so that its Gaussian has a standard deviation of 1 / (2 pi) s. The variant
  is a kernel 1 s long in all (standard deviation 0.1 s, cut at 5 standard deviations each side).
- Assumption: the modulation is a full-depth sinusoid and starts at its maximum; the dataset holds no
  copy of the stimulus and the paper gives neither depth nor phase.
- Assumption: temporal sensors beyond MEG2421 (Figure 2B) are MNE-Python's "Left-temporal" and
  "Right-temporal" Vectorview selections.
- Standard choices that cannot change a result: resampling to 400 Hz (then 200 Hz for the
  averages), as nothing above 80 Hz is analysed; removing the head position coil signals (83 to
  323 Hz) and the 60 Hz line by regression before tSSS; processing in padded pieces.
- The calibration and cross-talk files deposited with the recording are applied. The paper does not
  mention them; MaxFilter uses them by default.
"""
import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import io
import json
import multiprocessing as mp
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import fsspec
import mne
import numpy as np
import pandas as pd
from mne.transforms import Transform, quat_to_rot
from scipy.signal import fftconvolve

mne.set_log_level("ERROR")

DATASET = "ds004229"
VERSION = "1.0.3"
API = "https://openneuro.org/crn/graphql"
MEG = "sub-102/meg/sub-102_task-amnoise_meg.fif"
FREQS = np.arange(2, 80.01, 0.5)
BANDS = {"theta 4-7": (4, 7), "alpha 8-12": (8, 12), "low beta 13-25": (13, 25),
         "high beta 25-35": (25, 35), "low gamma 35-50": (35, 50), "high gamma 50-80": (50, 80)}
LAG = 0.04
BASELINES = {"-0.2 to 0 s": (-0.2, 0.0), "-1 to 0 s": (-1.0, 0.0)}
AM_START, AM_LENGTH, STIM_LENGTH = 0.3, 6.0, 6.6
FS_SSS, FS = 400, 200
TMIN, TMAX = -2.5, 8.5
PAD = 8.0
WORKERS = 4


def query(text):
    request = urllib.request.Request(API, data=json.dumps({"query": text}).encode(),
                                     headers={"Content-Type": "application/json"})
    answer = json.load(urllib.request.urlopen(request))
    if answer.get("errors"):
        raise RuntimeError(answer["errors"])
    return answer["data"]


def list_files(version=VERSION):
    """Every file of a snapshot, indexed by path, with its size, id and version-pinned URL."""
    data = query('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
                 '{ filename size annexed id urls } } }' % (DATASET, version))
    table = pd.DataFrame(data["snapshot"]["files"])
    table["url"] = table.urls.str[0]
    return table.drop(columns="urls").set_index("filename").sort_index()


def read_bytes(url):
    with urllib.request.urlopen(url) as response:
        return response.read()


def read_tsv(url):
    return pd.read_csv(io.BytesIO(read_bytes(url)), sep="\t", encoding="utf-8-sig")


def load_raw(url):
    """The whole recording (1.7 GB, 3.4 GB as float64), streamed into memory."""
    with fsspec.filesystem("https").open(url, block_size=2**24, cache_type="readahead") as f:
        raw = mne.io.read_raw_fif(f, preload=True, allow_maxshield="yes")
    raw.fix_mag_coil_types()
    return raw


def read_calibration(url):
    """The fine calibration file as the dict MNE-Python takes (one row per sensor)."""
    names, locs, imb = [], [], []
    for line in read_bytes(url).decode().splitlines():
        v = line.split()
        if not v or v[0].startswith("#"):
            continue
        names.append(v[0])
        locs.append([float(x) for x in v[1:13]])
        imb.append([float(x) for x in v[13:]])
    return dict(ch_names=names, locs=np.array(locs), imb_cals=imb)


def read_crosstalk(url):
    """The cross-talk matrix, parsed from memory with MNE-Python's own tag reader."""
    from mne._fiff.open import fiff_open
    from mne._fiff.proc_history import _read_mf_data
    f, tree, _ = fiff_open(io.BytesIO(read_bytes(url)), preload=True)
    with f as fid:
        ctc = _read_mf_data(fid, tree, kind="sss_ctc")
    ctc["ch_names"] = [n for n in ctc["proj_items_chs"]] if "proj_items_chs" in ctc else ctc["ch_names"]
    return ctc


_SHARED = {}


def _pieces(raw, n):
    """Cut the recording at multiples of 8 s, the tSSS window."""
    end = raw.n_times / raw.info["sfreq"]
    step = np.ceil(end / n / 8) * 8
    return [(a, min(a + step, end)) for a in np.arange(0, end, step)]


def _crop(raw, a, b, pad):
    last = raw.times[-1]
    return raw.copy().crop(max(a - pad, 0), min(b + pad, last)), max(a - pad, 0)


def _position_piece(span):
    raw = _SHARED["raw"].copy().crop(span[0], min(span[1], _SHARED["raw"].times[-1]))
    amplitudes = mne.chpi.compute_chpi_amplitudes(raw, t_step_min=0.05, t_window="auto")
    locs = mne.chpi.compute_chpi_locs(raw.info, amplitudes)
    return mne.chpi.compute_head_pos(raw.info, locs)


def _sss_piece(span):
    raw, start = _crop(_SHARED["raw"], *span, PAD)
    raw = mne.chpi.filter_chpi(raw, include_line=True)
    raw.resample(FS_SSS)
    raw = mne.preprocessing.maxwell_filter(
        raw, st_duration=8.0, st_correlation=0.95, head_pos=_SHARED["pos"],
        destination=_SHARED["destination"], calibration=_SHARED["cal"], cross_talk=_SHARED["ctc"])
    i0 = int(round((span[0] - start) * FS_SSS))
    n = int(round((span[1] - span[0]) * FS_SSS))
    return raw.get_data()[:, i0:i0 + n].astype(np.float32), raw.info


def _parallel(function, items):
    with ProcessPoolExecutor(WORKERS, mp_context=mp.get_context("fork")) as pool:
        return list(pool.map(function, items))


def head_positions(raw):
    _SHARED["raw"] = raw
    return np.concatenate(_parallel(_position_piece, _pieces(raw, 16)))


def median_transform(pos):
    """The median head position over the recording, as a device to head transform."""
    q = np.median(pos[:, 1:7], axis=0)
    t = np.eye(4)
    t[:3, :3] = quat_to_rot(q[:3])
    t[:3, 3] = q[3:]
    return Transform("meg", "head", t)


def maxwell(raw, pos, cal, ctc):
    """tSSS with movement compensation to the median head position, at 400 Hz."""
    _SHARED.update(raw=raw, pos=pos, destination=median_transform(pos), cal=cal, ctc=ctc)
    parts = _parallel(_sss_piece, _pieces(raw, 12))
    out = mne.io.RawArray(np.concatenate([p[0] for p in parts], axis=1), parts[0][1])
    _SHARED.clear()
    return out


def cardiac_projectors(raw, channel=None):
    """Two magnetometer and two gradiometer projectors on the average heartbeat (Methods 2.6)."""
    projs, events = mne.preprocessing.compute_proj_ecg(
        raw, n_grad=2, n_mag=2, n_eeg=0, ch_name=channel, average=True, no_proj=True, reject=None,
        flat=None)
    return projs, events


def epochs_array(raw, onsets):
    """Epochs (n, 306 sensors, time) from TMIN to TMAX around onsets in seconds, at 200 Hz."""
    low = raw.copy().pick("meg").resample(FS)
    data = low.get_data()
    n = int(round((TMAX - TMIN) * FS)) + 1
    starts = np.round((np.asarray(onsets) + TMIN) * FS).astype(int)
    keep = (starts >= 0) & (starts + n <= data.shape[1])
    return np.stack([data[:, s:s + n] for s in starts[keep]]).astype(np.float32), low.info, keep


TIMES = TMIN + np.arange(int(round((TMAX - TMIN) * FS)) + 1) / FS


def wavelets(sd=1 / (2 * np.pi), cut=5.0):
    """Morlet kernels of one fixed duration at every frequency."""
    t = np.arange(-int(cut * sd * FS), int(cut * sd * FS) + 1) / FS
    g = np.exp(-t**2 / (2 * sd**2))
    w = np.exp(2j * np.pi * FREQS[:, None] * t) * g
    return w / np.sqrt((g**2).sum())


def tfr(x, sd=1 / (2 * np.pi), step=4):
    """Wavelet power of x (..., time) as (..., frequency, time), kept every step samples."""
    w = wavelets(sd).astype(np.complex64)
    out = np.empty(x.shape[:-1] + (len(FREQS), len(TIMES[::step])), np.float32)
    flat = x.reshape(-1, x.shape[-1]).astype(np.float32)
    rows = out.reshape(-1, len(FREQS), out.shape[-1])
    for i, row in enumerate(flat):
        rows[i] = np.abs(fftconvolve(row[None], w, mode="same", axes=-1)[:, ::step]) ** 2
    return out


def modulation_rate(t):
    return 2 + 78 * (np.asarray(t) - AM_START) / AM_LENGTH


def envelope(t, flank=1.0):
    """The stimulus envelope of Methods 2.4: constant, 2 to 80 Hz sweep, constant, silence."""
    u = np.asarray(t) - AM_START
    out = np.zeros_like(u)
    out[(np.asarray(t) >= 0) & (np.asarray(t) < STIM_LENGTH)] = flank
    on = (u >= 0) & (u < AM_LENGTH)
    out[on] = 0.5 + 0.5 * np.cos(2 * np.pi * (2 * u[on] + 78 * u[on] ** 2 / (2 * AM_LENGTH)))
    return out


def zscore(power, times, window):
    """Each frequency against the mean and standard deviation of its baseline samples."""
    b = (times >= window[0] - 1e-9) & (times <= window[1] + 1e-9)
    m, s = power[..., b].mean(-1, keepdims=True), power[..., b].std(-1, keepdims=True)
    return (power - m) / s


def ridge(z, times, lag=LAG):
    """Values along the modulation rate, shifted by the lag: (..., sweep time)."""
    t = np.arange(AM_START, AM_START + AM_LENGTH + 1e-9, 0.02)
    fi = np.clip(np.round((modulation_rate(t) - FREQS[0]) / 0.5).astype(int), 0, len(FREQS) - 1)
    ti = np.clip(np.round((t + lag - times[0]) / (times[1] - times[0])).astype(int), 0, len(times) - 1)
    return z[..., fi, ti], modulation_rate(t)


def band_mask(times, low, high, crop_times=False, lag=LAG):
    """Samples of the TFR in a band; over the whole sweep, or only while the rate is in the band."""
    f = (FREQS >= low) & (FREQS <= high)
    u = times - lag
    on = (u >= AM_START) & (u <= AM_START + AM_LENGTH)
    if crop_times:
        on &= (modulation_rate(u) >= low) & (modulation_rate(u) <= high)
    return f, on


def correlation(z, stim, f, on):
    """Pearson r of each sensor's TFR with the stimulus TFR over the samples of a band."""
    a = z[..., f, :][..., on].reshape(z.shape[:-2] + (-1,)).astype(float)
    b = stim[f][:, on].ravel().astype(float)
    a = a - a.mean(-1, keepdims=True)
    b = b - b.mean()
    return (a @ b) / np.sqrt((a**2).sum(-1) * (b**2).sum())


def multiple_r2(z, stim, f, on):
    """Variance of the stimulus TFR explained by all sensors together (sensor, frequency, time)."""
    a = z[:, f][:, :, on].reshape(len(z), -1).astype(float)
    b = stim[f][:, on].ravel().astype(float)
    a = a - a.mean(1, keepdims=True)
    a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-300)
    b = b - b.mean()
    u, s, vt = np.linalg.svd(a, full_matrices=False)
    basis = vt[s > 1e-6 * s[0]]
    return float(((basis @ b) ** 2).sum() / (b @ b)), len(basis), a.shape[1]


def _single_power(k):
    return tfr(_SHARED["epochs"][k].sum(0) if False else _SHARED["epochs"][k], step=_SHARED["step"])


def _power_sum(ks):
    return sum(tfr(_SHARED["epochs"][k], step=_SHARED["step"]).astype(np.float64) for k in ks)


def single_trial_power(epochs, step=8):
    """Mean over epochs of each epoch's wavelet power (reading O1b)."""
    _SHARED.update(epochs=epochs, step=step)
    total = sum(_parallel(_power_sum, np.array_split(np.arange(len(epochs)), WORKERS)))
    _SHARED.clear()
    return (total / len(epochs)).astype(np.float32)


def sensor_sets(info):
    """Indices of MEG2421, the temporal selections, and the two hemispheres, by sensor type."""
    names = [n.replace(" ", "") for n in info["ch_names"]]
    kinds = np.array(["mag" if n.endswith("1") else "grad" for n in names])
    x = np.array([ch["loc"][0] for ch in info["chs"]])
    out = {"MEG2421": np.array([names.index("MEG2421")])}
    for side in ("Left", "Right"):
        chosen = {n.replace(" ", "") for n in mne.read_vectorview_selection(f"{side}-temporal")}
        out[f"{side} temporal"] = np.array([i for i, n in enumerate(names) if n in chosen])
        out[f"{side} hemisphere"] = np.where(x < 0 if side == "Left" else x > 0)[0]
    return out, kinds
E
sed -i '/^def _single_power/,/^$/d' entries/mittag-2022/amnoise.py; sed -i '/ctc\["ch_names"\] = \[n for/d' entries/mittag-2022/amnoise.py
grep -n "_power" entries/mittag-2022/amnoise.py
cat > $TMPDIR/dev.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne, resource
t0=time.time()
def T(m):
    global t0; print(f"{m}: {time.time()-t0:.1f}s peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.1f}",flush=True); t0=time.time()
fl=A.list_files(); 
cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"]); print({k:type(v) for k,v in ctc.items()})
ev=A.read_tsv(fl.url["sub-102/meg/sub-102_task-amnoise_events.tsv"]); T("small")
raw=A.load_raw(fl.url[A.MEG]); T("load")
pos=A.head_positions(raw); T("pos"); print(pos.shape,"trans pct mm",np.percentile(pos[:,4:7],[0,5,50,95,100],axis=0)*1000)
sss=A.maxwell(raw,pos,cal,ctc); del raw; T("sss"); print(sss)
for ch in (None,"ECG063"):
    try:
        P,e=A.cardiac_projectors(sss,ch); print(ch,len(e),"beats/min",len(e)/sss.times[-1]*60,"IBI cv",np.std(np.diff(e[:,0]))/np.mean(np.diff(e[:,0])),[p["desc"]+str(round(p["explained_var"],2)) for p in P if "ECG" in p["desc"]])
    except Exception as x: print(ch,"failed",x)
T("ecg")
P,e=A.cardiac_projectors(sss)
sss.del_proj(); sss.add_proj([p for p in P if "ECG" in p["desc"]]).apply_proj()
E,info,keep=A.epochs_array(sss,ev.onset.values); del sss; T("epochs"); print(E.shape,keep.sum())
rng=np.random.default_rng(0)
fl=np.array([rng.permutation(np.r_[np.ones(55),-np.ones(55)]) for _ in range(20)])[:,:len(E)]
np.savez(sys.argv[2],ev=E.mean(0),null=np.tensordot(fl,E,1).astype("f4")/len(E),ptp=np.ptp(E,axis=2),odd=E[::2].mean(0),even=E[1::2].mean(0))
info.save if False else mne.io.write_info(sys.argv[2].replace(".npz","-info.fif"),info,overwrite=True)
E=E; S=A.single_trial_power(E); T("single"); np.save(sys.argv[2].replace(".npz","_single.npy"),S)
E
cd $TMPDIR && time timeout 900 venv/bin/python dev.py $OLDPWD/entries/mittag-2022 $TMPDIR/dev.npz 2>&1 | tail -45; ls -la $TMPDIR
```

```
287:def _power_sum(ks):
291:def single_trial_power(epochs, step=8):
294:    total = sum(_parallel(_power_sum, np.array_split(np.arange(len(epochs)), WORKERS)))
{'decoupler': <class 'scipy.sparse._csc.csc_array'>, 'ch_names': <class 'list'>}
small: 0.8s peak 0.2
load: 24.3s peak 6.9
Traceback (most recent call last):
  File "/tmp/claude-1001/dev.py", line 10, in <module>
    pos=A.head_positions(raw); T("pos"); print(pos.shape,"trans pct mm",np.percentile(pos[:,4:7],[0,5,50,95,100],axis=0)*1000)
        ^^^^^^^^^^^^^^^^^^^^^
  File "entries/mittag-2022/amnoise.py", line 165, in head_positions
    return np.concatenate(_parallel(_position_piece, _pieces(raw, 16)))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/mittag-2022/amnoise.py", line 160, in _parallel
    return list(pool.map(function, items))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 636, in _chain_from_iterable_of_lists
    for element in iterable:
                   ^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
[... 34 more lines not kept]
```

**Agent**

Each worker was copying the whole 3.4 GB recording, and memory ran out. I'll make them copy only their own slice.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
a=s.index("def _crop("); b=s.index("def _position_piece")
s=s[:a]+'''def _crop(raw, a, b, pad=0.0):
    """A copy of one piece only: copying the whole recording in each worker exhausts the memory."""
    fs = raw.info["sfreq"]
    start, stop = int(round(max(a - pad, 0) * fs)), min(int(round((b + pad) * fs)), raw.n_times)
    piece = mne.io.RawArray(raw.get_data(start=start, stop=stop), raw.info.copy(),
                            first_samp=raw.first_samp + start)
    return piece, start / fs


'''+s[b:]
s=s.replace('''    raw = _SHARED["raw"].copy().crop(span[0], min(span[1], _SHARED["raw"].times[-1]))
''','''    raw, _ = _crop(_SHARED["raw"], *span)
''')
s=s.replace('''include_line=True)
    raw.resample''','''include_line=True).pick(["meg", "ecg"])
    raw.resample''')
s=s.replace("    return raw.get_data()[:, i0:i0 + n].astype(np.float32), raw.info","    return raw.get_data()[:, i0:i0 + n].astype(np.float32), raw.info")
open(p,'w').write(s)
E
cd $TMPDIR && time timeout 900 venv/bin/python dev.py $OLDPWD/entries/mittag-2022 $TMPDIR/dev.npz 2>&1 | tail -45; free -g | head -2
```

```
return [fn(*args) for args in chunk]
            ^^^^^^^^^
  File "entries/mittag-2022/amnoise.py", line 154, in _sss_piece
    raw = mne.preprocessing.maxwell_filter(
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-348>", line 12, in maxwell_filter
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/mne/preprocessing/maxwell.py", line 413, in maxwell_filter
    params = _prep_maxwell_filter(
             ^^^^^^^^^^^^^^^^^^^^^
  File "<decorator-gen-349>", line 12, in _prep_maxwell_filter
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/mne/preprocessing/maxwell.py", line 506, in _prep_maxwell_filter
    head_pos = _check_pos(head_pos, coord_frame, raw, st_fixed)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.12/site-packages/mne/preprocessing/maxwell.py", line 1315, in _check_pos
    raise ValueError(
ValueError: Head position time points must be greater than first sample offset, but found 32.0500 < 120.0000
"""

The above exception was the direct cause of the following exception:

[... 33 more lines not kept]
```

**Agent**

Each piece needs only the head positions inside its own window. I'll fix that and test it on a short crop before the full run.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s=s.replace('''def _sss_piece(span):
''','''def _piece_positions(pos, raw):
    """The head positions inside a piece, the last one before it moved to its first sample."""
    first = raw.first_samp / raw.info["sfreq"] + 1e-3
    last = first + raw.times[-1] - 2e-3
    inside = pos[(pos[:, 0] > first) & (pos[:, 0] < last)]
    before = pos[pos[:, 0] <= first][-1:].copy()
    before[:, 0] = first
    return np.concatenate([before, inside])


def _sss_piece(span):
''').replace('head_pos=_SHARED["pos"],','head_pos=_piece_positions(_SHARED["pos"], raw),')
open(p,'w').write(s)
E
cat > $TMPDIR/t1.py <<'E'
import sys,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
fl=A.list_files(); cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
raw=A.load_raw(fl.url[A.MEG]).crop(0,96)
t=time.time(); pos=A.head_positions(raw); print(pos.shape,time.time()-t)
s=A.maxwell(raw,pos,cal,ctc); print(s,time.time()-t, s.get_data("meg").std(1)[:4])
for ch in (None,"ECG063"):
    P,e=A.cardiac_projectors(s,ch); print(ch,len(e))
E=A.epochs_array(s,[10,20,30]); print(E[0].shape,E[2]); t=time.time(); print(A.single_trial_power(E[0]).shape,time.time()-t)
sets,k=A.sensor_sets(E[1]); print({a:len(b) for a,b in sets.items()},(k=="mag").sum())
E
cd $TMPDIR && time timeout 300 venv/bin/python t1.py $OLDPWD/entries/mittag-2022 2>&1 | tail -20
```

```
return np.concatenate(_parallel(_position_piece, _pieces(raw, 16)))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/mittag-2022/amnoise.py", line 174, in _parallel
    return list(pool.map(function, items))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/process.py", line 636, in _chain_from_iterable_of_lists
    for element in iterable:
                   ^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 449, in result
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
IndexError: index 0 is out of bounds for axis 0 with size 0
[... 5 more lines not kept]
```

**Agent**

The crop left a one-sample final piece. I'll make `_pieces` merge a short remainder into the piece before it.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s=s.replace('''    return [(a, min(a + step, end)) for a in np.arange(0, end, step)]
''','''    cuts = [a for a in np.arange(0, end, step) if a == 0 or end - a >= 8] + [end]
    return list(zip(cuts[:-1], cuts[1:]))
''')
open(p,'w').write(s)
E
cd $TMPDIR && time timeout 300 venv/bin/python t1.py $OLDPWD/entries/mittag-2022 2>&1 | tail -20
```

```
(144, 10) 11.671746969223022
<RawArray | 316 x 38400 (96.0 s), ~100.1 MiB, data loaded> 24.86281657218933 [3.94118240e-11 4.16840894e-11 8.98226475e-13 2.78139368e-11]
None 82
ECG063 82
(3, 306, 2201) [ True  True  True]
(306, 157, 276) 1.7853238582611084
{'MEG2421': 1, 'Left temporal': 39, 'Left hemisphere': 144, 'Right temporal': 39, 'Right hemisphere': 156} 102

real	0m53.233s
user	1m22.996s
sys	0m7.733s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('dev.py').read()
s=s.replace('for ch in (None,"ECG063"):','ecg=sss; print("ECG063 pct",np.percentile(sss.get_data("ECG063"),[0,1,50,99,100]))\nmagonly=sss.copy().pick("meg")\nfor ch in (None,"ECG063"):')
s=s.replace("A.cardiac_projectors(sss,ch)","A.cardiac_projectors(sss if ch else magonly,ch)").replace("P,e=A.cardiac_projectors(sss)\n","P,e=A.cardiac_projectors(magonly)\n").replace("sss.del_proj();","sss=magonly; sss.del_proj();")
s=s.replace("ecg=sss; ","np.save(sys.argv[2].replace('.npz','_pos.npy'),pos); ")
open('dev.py','w').write(s)
E
time timeout 900 venv/bin/python dev.py $OLDPWD/entries/mittag-2022 $TMPDIR/dev.npz 2>&1 | tail -40
```

```
{'decoupler': <class 'scipy.sparse._csc.csc_array'>, 'ch_names': <class 'list'>}
small: 0.8s peak 0.1
load: 21.3s peak 6.9
pos: 80.3s peak 6.9
(1616, 10) trans pct mm [[-16.18684951 -25.03799162  41.73468698]
 [ -7.26621764 -18.86329272  44.03601075]
 [ -3.30991597   8.06000805  46.70385954]
 [  3.1090583   10.20905129  62.4406983 ]
 [ 16.4479621   15.09540237  71.4543619 ]]
sss: 90.3s peak 7.5
<RawArray | 316 x 428400 (1071.0 s), ~1.02 GiB, data loaded>
ECG063 pct [0.00131316 0.00150488 0.00167913 0.00185515 0.00200998]
None 594 beats/min 33.27738860268114 IBI cv 3.3830784767301414 ['ECG-planar--0.200-0.400-PCA-010.29', 'ECG-planar--0.200-0.400-PCA-020.1', 'ECG-axial--0.200-0.400-PCA-010.33', 'ECG-axial--0.200-0.400-PCA-020.17']
ECG063 870 beats/min 48.7396095695835 IBI cv 0.632976337297171 ['ECG-planar--0.200-0.400-PCA-010.22', 'ECG-planar--0.200-0.400-PCA-020.11', 'ECG-axial--0.200-0.400-PCA-010.23', 'ECG-axial--0.200-0.400-PCA-020.16']
ecg: 7.4s peak 8.3
epochs: 6.7s peak 8.3
(110, 306, 2201) 110
single: 33.5s peak 8.3

real	4m1.351s
[... 3 more lines not kept]
```

**Agent**

The full pipeline runs in about 4 minutes, within the notebook limit. The rest of the exploration uses the saved averages, which is quick.

**Agent calls Bash**

```bash
cat > $TMPDIR/an.py <<'E'
import sys,os; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; d=np.load(D+"/dev.npz"); info=mne.io.read_info(D+"/dev-info.fif"); S=np.load(D+"/dev_single.npy")
sets,k=A.sensor_sets(info)
t4=A.TIMES[::4]; t8=A.TIMES[::8]
stim=A.tfr(A.envelope(A.TIMES)[None])[0]
ev=d["ev"]; sel={"2421":sets["MEG2421"]}
for s in ("Left","Right"):
    for kk in ("grad","mag"): sel[f"{s[0]} temp {kk}"]=np.array([i for i in sets[f"{s} temporal"] if k[i]==kk])
# evoked onset/offset: RMS of temporal grads 
g=np.r_[sel["L temp grad"],sel["R temp grad"]]; r=np.sqrt((mne.filter.filter_data(ev[g].astype(float),200,1,20)**2).mean(0))*1e13
for a in np.arange(-0.5,8,.1):
    m=(A.TIMES>=a)&(A.TIMES<a+.1); print(f"{a:.1f}:{r[m].mean():.1f}",end=" ")
print()
P=A.tfr(ev); N=[A.tfr(n) for n in d["null"][:8]]
for bn,b in A.BASELINES.items():
    z=A.zscore(P,t4,b); zS=A.zscore(S,t8,b); zN=[A.zscore(n,t4,b) for n in N]
    for nm,ix in sel.items():
        rr,rate=A.ridge(z[ix],t4); rs,_=A.ridge(zS[ix],t8); rn=[A.ridge(q[ix],t4)[0].mean() for q in zN]
        out=[f"{rr[:,(rate>=lo)&(rate<=hi)].mean():.1f}/{rs[:,(rate>=lo)&(rate<=hi)].mean():.1f}" for lo,hi in A.BANDS.values()]
        f,on=A.band_mask(t4,4,80); c=A.correlation(z[ix],stim,f,on); cn=[A.correlation(q[ix],stim,f,on).mean() for q in zN]
        f2,on2=A.band_mask(t8,4,80); cs=A.correlation(zS[ix],stim[:,::2],f2,on2)
        print(bn,nm,f"ridge ev {rr.mean():.2f} null {np.mean(rn):.2f} max {np.max(rn):.2f} single {rs.mean():.2f}","bands",out,f"corr {c.mean():.3f} ({(c>0).mean():.2f}) null {np.mean(cn):.3f} max {np.max(cn):.3f} single {cs.mean():.3f}")
z=A.zscore(P,t4,(-1,0))
for nm,ix in sel.items():
    print(nm,"lag scan",[(round(l,2),round(float(np.log(A.ridge(P[ix],t4,l)[0]).mean()),2)) for l in np.arange(-.6,.61,.1)])
E
cd $TMPDIR && time venv/bin/python an.py $OLDPWD/entries/mittag-2022
```

```
entries/mittag-2022/amnoise.py:259: RuntimeWarning: divide by zero encountered in divide
  return (power - m) / s
/tmp/claude-1001/venv/lib/python3.12/site-packages/numpy/_core/_methods.py:132: RuntimeWarning: invalid value encountered in reduce
  ret = umr_sum(arr, axis, dtype, out, keepdims, where=where)
entries/mittag-2022/amnoise.py:284: RuntimeWarning: invalid value encountered in subtract
  a = a - a.mean(-1, keepdims=True)
-0.5:7.1 -0.4:7.0 -0.3:6.7 -0.2:6.7 -0.1:6.4 -0.0:7.9 0.1:7.8 0.2:6.2 0.3:5.3 0.4:5.9 0.5:6.2 0.6:6.3 0.7:4.8 0.8:5.4 0.9:6.6 1.0:7.9 1.1:7.2 1.2:5.6 1.3:5.2 1.4:5.5 1.5:5.7 1.6:6.3 1.7:6.4 1.8:5.9 1.9:5.2 2.0:5.2 2.1:6.6 2.2:6.4 2.3:6.0 2.4:6.9 2.5:5.6 2.6:5.5 2.7:6.6 2.8:7.4 2.9:6.5 3.0:5.7 3.1:6.9 3.2:5.7 3.3:5.6 3.4:5.6 3.5:7.0 3.6:7.4 3.7:7.8 3.8:6.3 3.9:7.9 4.0:6.7 4.1:6.8 4.2:7.8 4.3:9.1 4.4:11.5 4.5:10.6 4.6:10.6 4.7:12.0 4.8:11.8 4.9:12.2 5.0:12.1 5.1:11.3 5.2:9.2 5.3:11.5 5.4:11.7 5.5:8.4 5.6:11.4 5.7:11.4 5.8:8.8 5.9:9.3 6.0:11.1 6.1:11.7 6.2:13.2 6.3:8.2 6.4:8.6 6.5:8.9 6.6:6.6 6.7:7.7 6.8:7.2 6.9:8.6 7.0:8.3 7.1:7.5 7.2:9.7 7.3:8.0 7.4:14.5 7.5:11.5 7.6:9.9 7.7:10.7 7.8:9.0 7.9:8.2 
-0.2 to 0 s 2421 ridge ev nan null nan max nan single nan bands ['nan/-inf', 'nan/-inf', 'nan/nan', 'nan/-inf', 'nan/nan', 'nan/inf'] corr nan (0.00) null nan max nan single nan
-0.2 to 0 s L temp grad ridge ev nan null nan max nan single nan bands ['nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan'] corr nan (0.00) null nan max nan single nan
-0.2 to 0 s L temp mag ridge ev nan null nan max nan single nan bands ['nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan'] corr nan (0.00) null nan max nan single nan
-0.2 to 0 s R temp grad ridge ev nan null nan max nan single nan bands ['nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan'] corr nan (0.00) null nan max nan single nan
-0.2 to 0 s R temp mag ridge ev nan null nan max nan single nan bands ['nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan', 'nan/nan'] c
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s=s.replace('''sensors, time) from TMIN to TMAX around onsets in seconds, at 200 Hz."""
    low = raw.copy().pick("meg").resample(FS)
    data = low.get_data()
''','''sensors, time) from TMIN to TMAX around onsets in seconds, at 200 Hz.

    In fT (magnetometers) and fT/cm (gradiometers), so that power does not underflow in float32."""
    low = raw.copy().pick("meg").resample(FS)
    data = low.get_data()
    data *= np.where([n.endswith("1") for n in low.ch_names], 1e15, 1e13)[:, None]
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev2.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; t0=time.time()
def T(m):
    global t0; print(f"{m}: {time.time()-t0:.0f}s",flush=True); t0=time.time()
fl=A.list_files(); cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
ev=A.read_tsv(fl.url["sub-102/meg/sub-102_task-amnoise_events.tsv"]).onset.values
raw=A.load_raw(fl.url[A.MEG]); T("load"); pos=np.load(D+"/dev_pos.npy")
s=A.maxwell(raw,pos,cal,ctc); del raw; T("sss")
from scipy.signal import find_peaks
x=mne.filter.filter_data(s.get_data("ECG063")[0].astype(float),400,5,35); x/=np.median(abs(x))
for sg in (1,-1):
    p,h=find_peaks(sg*x,distance=100,height=6); print("ECG peaks",sg,len(p),"median IBI s",np.median(np.diff(p))/400,"height",np.median(h["peak_heights"]))
s.pick("meg"); P,e=A.cardiac_projectors(s); s2=s.copy(); s2.del_proj(); s2.add_proj([p for p in P if "ECG" in p["desc"]]).apply_proj()
out={}
rng=np.random.default_rng(0)
for nm,r in (("raw",s),("ssp",s2)):
    r.del_proj() if nm=="raw" else None
    E,info,_=A.epochs_array(r,ev)
    hp=np.stack([mne.filter.filter_data(e.astype(float),200,1,None,method="iir") for e in E]).astype("f4")
    pt=np.ptp(hp[:,:,400:],axis=2); kinds=np.array([n.endswith("1") for n in info["ch_names"]])
    g=np.sort(np.max(pt[:,~kinds],1)); m=np.sort(np.max(pt[:,kinds],1)); print(nm,"epoch max ptp grad fT/cm",np.percentile(g,[0,10,25,50,75,90,100]).round(),"mag fT",np.percentile(m,[0,10,25,50,75,90,100]).round())
    score=np.median(pt[:,~kinds],1); order=np.argsort(score); print(nm,"median ptp pct",np.percentile(score,[0,25,50,75,100]).round())
    for frac in (1.0,.75,.5):
        kp=np.sort(order[:int(len(order)*frac)])
        F=np.array([rng.permutation(np.r_[np.ones(len(kp)//2),-np.ones(len(kp)-len(kp)//2)]) for _ in range(10)]).astype("f4")
        out[f"{nm}_{frac}_ev"]=E[kp].mean(0); out[f"{nm}_{frac}_null"]=np.tensordot(F,E[kp],1)/len(kp)
        out[f"{nm}_{frac}_odd"]=E[kp][::2].mean(0); out[f"{nm}_{frac}_even"]=E[kp][1::2].mean(0)
    if nm=="ssp": np.save(D+"/dev_single.npy",A.single_trial_power(E))
    del E,hp
mne.io.write_info(D+"/dev-info.fif",info,overwrite=True); np.savez(D+"/dev2.npz",**out); T("rest")
E
cd $TMPDIR && time timeout 600 venv/bin/python dev2.py $OLDPWD/entries/mittag-2022 2>&1 | tail -25
```

```
load: 24s
sss: 89s
ECG peaks 1 7 median IBI s 43.255 height 6.917302165958235
ECG peaks -1 5 median IBI s 140.36 height 14.078103969026555
raw epoch max ptp grad fT/cm [   81.   276.   670.  1814.  3757. 10043. 42189.] mag fT [   253.    763.   2100.   3381.   8714.  32627. 145737.]
raw median ptp pct [  36.  173.  337. 1022. 4134.]
ssp epoch max ptp grad fT/cm [   82.   272.   654.  1791.  3642.  8488. 23172.] mag fT [  215.   725.  1756.  3379.  7423. 18900. 64245.]
ssp median ptp pct [  35.  171.  335. 1017. 3927.]
rest: 45s

real	2m39.998s
user	7m14.449s
sys	0m23.801s
Shell cwd was reset to
```

**Agent**

Half the epochs hold movement artefacts of 340 fT/cm or more, and the ECG channel shows no heartbeats. Now I'll see whether a response appears in the cleaner epochs.

**Agent calls Bash**

```bash
cat > $TMPDIR/an2.py <<'E'
import sys,os; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; d=np.load(D+"/dev2.npz"); info=mne.io.read_info(D+"/dev-info.fif"); S=np.load(D+"/dev_single.npy")
sets,k=A.sensor_sets(info); t4=A.TIMES[::4]; stim=A.tfr(A.envelope(A.TIMES)[None])[0]
sel={"2421":sets["MEG2421"]}
for s in ("Left","Right"):
    for kk in ("grad","mag"): sel[f"{s[0]}T {kk}"]=np.array([i for i in sets[f"{s} temporal"] if k[i]==kk])
g=np.r_[sel["LT grad"],sel["RT grad"]]
f,on=A.band_mask(t4,4,80)
for v in ("raw_1.0","ssp_1.0","raw_0.75","raw_0.5","ssp_0.5"):
    x=mne.filter.filter_data(d[v+"_ev"][g].astype(float),200,1,20); r=np.sqrt((x**2).mean(0))
    print("==",v,"rms/100ms",[round(float(r[(A.TIMES>=a)&(A.TIMES<a+.1)].mean()),1) for a in (-1,-.5,-.2,-.1,0,.1,.2,.3,.4,.5,1,2,4,6.5,6.6,6.7,6.8,6.9,7)])
    P=A.tfr(d[v+"_ev"]); N=A.tfr(d[v+"_null"][:5])
    o,e=d[v+"_odd"],d[v+"_even"]
    for bn,b in A.BASELINES.items():
        z=A.zscore(P,t4,b); zN=A.zscore(N,t4,b)
        for nm,ix in sel.items():
            rr,rate=A.ridge(z[ix],t4); rn=A.ridge(zN[:,ix],t4)[0].mean((1,2))
            c=A.correlation(z[ix],stim,f,on).mean(); cn=A.correlation(zN[:,ix],stim,f,on).mean(1)
            print(f" {bn:12s}{nm:8s} ridge {rr.mean():8.2f} null {rn.mean():7.2f} [{rn.min():.1f},{rn.max():.1f}] bands {[round(float(rr[:,(rate>=lo)&(rate<=hi)].mean()),1) for lo,hi in A.BANDS.values()]} corr {c:.3f} null {cn.mean():.3f} max {cn.max():.3f}")
    for nm,ix in sel.items():
        print("  lagscan power",nm,[round(float(np.log(A.ridge(P[ix],t4,l)[0]).mean()),2) for l in np.arange(-.6,.61,.1)])
E
cd $TMPDIR && time venv/bin/python an2.py $OLDPWD/entries/mittag-2022
```

```
== raw_1.0 rms/100ms [9.1, 7.1, 7.3, 8.9, 9.2, 9.5, 7.7, 5.7, 7.4, 6.2, 8.0, 5.6, 7.6, 11.7, 7.9, 9.9, 8.0, 10.5, 9.3]
 -0.2 to 0 s 2421     ridge     4.58 null   17.94 [-14.5,100.3] bands [-1.0, 1.2, 2.3, 2.4, 0.1, 9.7] corr -0.178 null -0.163 max -0.022
 -0.2 to 0 s LT grad  ridge     4.96 null    6.56 [0.6,11.5] bands [2.3, 2.6, 2.1, 2.0, 1.1, 10.2] corr -0.021 null -0.053 max 0.005
 -0.2 to 0 s LT mag   ridge     3.37 null    6.65 [0.5,20.1] bands [-0.6, -0.4, 0.1, 0.9, -0.5, 8.8] corr 0.031 null -0.047 max 0.232
 -0.2 to 0 s RT grad  ridge     4.65 null    9.20 [0.2,21.5] bands [3.7, 4.5, 3.2, 2.5, 1.2, 7.9] corr -0.066 null -0.050 max -0.001
 -0.2 to 0 s RT mag   ridge     8.45 null    5.72 [-3.3,15.2] bands [0.1, 0.2, 3.7, 0.1, 2.1, 19.1] corr -0.056 null -0.059 max 0.078
 -1 to 0 s   2421     ridge    -0.04 null    0.39 [-1.7,5.0] bands [-1.2, -0.7, -0.5, -0.5, -1.0, 1.0] corr -0.178 null -0.163 max -0.022
 -1 to 0 s   LT grad  ridge     1.70 null    1.43 [0.6,2.2] bands [0.6, 0.7, 0.4, 0.6, 0.1, 3.9] corr -0.021 null -0.053 max 0.005
 -1 to 0 s   LT mag   ridge     1.33 null    1.50 [1.0,2.1] bands [-0.4, -0.3, 0.1, 0.6, -0.2, 3.4] corr 0.031 null -0.047 max 0.232
 -1 to 0 s   RT grad  ridge     1.10 null    0.70 [0.2,1.3] bands [1.0, 1.3, 0.5, 0.5, -0.0, 2.1] corr -0.066 null -0.050 max -0.001
 -1 to 0 s   RT mag   ridge     0.39 null    0.64 [-0.1,1.9] bands [-0.8, -0.8, -0.4, -0.3, -0.4, 1.8] corr -0.056 null -0.059 max 0.078
  lagscan power 2421 [6.54, 6.52, 6.52, 6.55, 6.56, 6.56, 6.52, 6.42, 6.36, 6.35, 6.38, 6.41, 6.44]
  lagscan power LT grad [4.37, 4.38, 4.39, 4.4, 4.4, 4.41, 4.43, 4.45, 4.46, 4.46, 4.46, 4.46, 4.46]
  lagscan power LT mag [6.16, 6.17, 6.19, 6.2, 6.22, 6.25, 6.27, 6.29, 6.3, 6.31, 6.32, 6.33, 6.34]
  lagscan power RT grad [3.87, 3.87, 3.86, 3.86, 3.87, 3.89, 3.92, 3.94, 3.95, 3.96, 3.95, 3.95, 3.95]
  lagscan power RT mag [6.47, 6.48, 6.5, 6.52, 6.55, 6.58, 6.59, 6.6, 6.61, 6.62, 6.62, 6.63, 6.65]
== ssp_1.0 rms/100ms [7.8, 7.1, 6.
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
from concurrent.futures import ProcessPoolExecutor
D=os.environ["TMPDIR"]; fl=A.list_files(); ev=A.read_tsv(fl.url["sub-102/meg/sub-102_task-amnoise_events.tsv"])
raw=A.load_raw(fl.url[A.MEG]); fs=1200
s=ev["sample"].values; print("onset*fs==sample",np.allclose(ev.onset*fs,s))
aux=[c for c in raw.ch_names if c.startswith("MISC") or c in("STI301","STI201","EOG061","EOG062","ECG063")]
for c in aux:
    x=raw.get_data(c)[0]; w=np.stack([x[o-1200:o+9600] for o in s]); m=np.median(w,0); hf=np.diff(w,axis=1).std(0)
    print(c,"median env per .5s",np.round([m[i:i+600].mean() for i in range(0,10800,1200)],4),"hf",np.round([hf[i:i+600].mean() for i in range(0,10800,1200)],5))
x=raw.get_data("STI201")[0]; print("STI201",np.unique(x,return_counts=True))
picks=mne.pick_types(raw.info,meg=True); dat=raw._data; info=raw.info
b=mne.filter.create_filter(None,1200,1,30,l_trans_bandwidth=.5,h_trans_bandwidth=7.5,verbose=False)
from scipy.signal import fftconvolve
def one(p): return fftconvolve(dat[p]-dat[p].mean(),b,"same")[::6].astype("f4")
with ProcessPoolExecutor(3,mp_context=__import__("multiprocessing").get_context("fork")) as ex: Y=np.stack(list(ex.map(one,picks,chunksize=20)))
names=[raw.ch_names[p] for p in picks]; mag=np.array([n.endswith("1") for n in names]); Y*=np.where(mag,1e15,1e13)[:,None]
del raw,dat
i=np.round(s/6).astype(int); E=np.stack([Y[:,a-200:a+1700] for a in i]); print(E.shape)
np.save(D+"/rawstd.npy",np.median(np.abs(Y),1))
info=mne.pick_info(info,picks); sets,k=A.sensor_sets(info)
for tag,ix in (("LT",sets["Left temporal"]),("RT",sets["Right temporal"]),("all",np.arange(306))):
    ix=ix[k[ix]=="grad"]; pt=np.median(np.ptp(E[:,ix],axis=2),1)
    for fr in (1,.6,.3):
        kp=np.argsort(pt)[:int(110*fr)]
        e=E[kp][:,ix]; e=e-e[:,:,160:200].mean(2,keepdims=True); m=np.median(e,0); r=np.sqrt((m**2).mean(0))
        print(tag,fr,"thr",round(float(np.sort(pt)[int(110*fr)-1])),"rms by 50 ms from -0.3",np.round([r[j:j+10].mean() for j in range(140,360,10)],1),"offset 6.5..7.2",np.round([r[j:j+10].mean() for j in range(1500,1640,10)],1))
E
cd $TMPDIR && time timeout 400 venv/bin/python chk.py $OLDPWD/entries/mittag-2022
```

```
onset*fs==sample True
EOG061 median env per .5s [0.0011 0.0011 0.0012 0.0012 0.0012 0.0011 0.0012 0.0011 0.0011] hf [1.e-05 1.e-05 1.e-05 1.e-05 1.e-05 1.e-05 1.e-05 1.e-05 1.e-05]
EOG062 median env per .5s [0.0015 0.0015 0.0015 0.0015 0.0015 0.0015 0.0015 0.0015 0.0015] hf [2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05]
ECG063 median env per .5s [0.0017 0.0017 0.0017 0.0017 0.0017 0.0017 0.0017 0.0017 0.0017] hf [2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05 2.e-05]
STI201 median env per .5s [7936. 7936. 7936. 7936. 7936. 7936. 7936. 7936. 7936.] hf [0. 0. 0. 0. 0. 0. 0. 0. 0.]
STI301 median env per .5s [-0.2737  0.0103  0.3087 -0.0988 -0.2665  0.2153  0.2198 -0.2927 -0.0681] hf [0.04252 0.04256 0.04253 0.04256 0.04255 0.04255 0.04256 0.04254 0.04256]
MISC201 median env per .5s [0.2867 0.2869 0.2868 0.2871 0.2873 0.2875 0.288  0.2882 0.2885] hf [0.0019  0.0019  0.00189 0.0019  0.0019  0.0019  0.0019  0.0019  0.0019 ]
MISC202 median env per .5s [0.3222 0.3229 0.3225 0.3229 0.3217 0.3206 0.32   0.3223 0.3242] hf [0.00076 0.00075 0.00073 0.00075 0.00075 0.00074 0.00074 0.00075 0.00075]
MISC203 median env per .5s [-0.3086 -0.309  -0.311  -0.3107 -0.3101 -0.3116 -0.3119 -0.3136 -0.314 ] hf [0.00098 0.00098 0.00098 0.00098 0.00099 0.00099 0.00098 0.00099 0.00099]
MISC204 median env per .5s [0.5924 0.5941 0.598  0.597  0.5944 0.5924 0.5905 0.5917 0.5959] hf [0.00065 0.00065 0.00065 0.00065 0.00066 0.00066 0.00065 0.00066 0.00067]
MISC205 median env per .5s [0.323  0.3251 0.3239 0.3244 0.3238 0.3256 0.3263 0.3268 0.3269] hf [0.00067 0.00067 0.00067 0.00067 0.00068 0.00068 0.00067 0.00068 0.00068]
MISC206 median env per .5s [0. 0. 0. 0. 0. 0. 0. 0. 0.] hf [0. 0. 0. 0. 0. 0. 0. 0. 0.]
MISC301 median env per .5s [0.6272 0.6259 0.6316 0.6329 0.6314 0.6314 0.6305 0.6297 0.6313] hf [0.00194 0.00194 0.00194 0.00194 0.00195 0.00195 0.00195 0.00195 0.00195]
MISC302 median env per .5s [-0.0395 -0.0394 -0.0406 -0.0402 -0.0394 -0.0392 -0.0409 -0.0419 -0.0414
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s=s.replace('''    w = np.exp(2j * np.pi * FREQS[:, None] * t) * g
    return''','''    w = (np.exp(2j * np.pi * FREQS[:, None] * t) - np.exp(-2 * (np.pi * FREQS[:, None] * sd) ** 2)) * g
    return''')
s=s.replace('''    """Morlet kernels of one fixed duration at every frequency."""''','''    """Morlet kernels of one fixed duration at every frequency, with zero mean (admissible), so that
    slow drifts and offsets do not leak into the low frequencies."""''')
s=s.replace('''    return np.stack([data[:, s:s + n] for s in starts[keep]]).astype(np.float32), low.info, keep
''','''    epochs = np.stack([data[:, s:s + n] for s in starts[keep]])
    return detrend(epochs, axis=-1).astype(np.float32), low.info, keep


def epoch_noise(epochs):
    """Artefact size of each epoch: median over sensors of the peak-to-peak of the 2 to 80 Hz signal,
    gradiometers only (every sensor but the third of each triplet)."""
    sos = butter(4, [2, 80], "bandpass", fs=FS, output="sos")
    return np.array([np.median(np.ptp(sosfiltfilt(sos, e, axis=-1)[..., 100:-100], axis=-1))
                     for e in epochs])


def sign_flips(n, count, rng):
    """Random signs, half plus and half minus, that keep the noise of an average and cancel what is
    locked to the stimulus."""
    signs = np.where(np.arange(n) < n // 2, 1.0, -1.0)
    return np.stack([rng.permutation(signs) for _ in range(count)]).astype(np.float32)


def _phase_sum(ks):
    w = wavelets().astype(np.complex64)
    total = 0
    for k in ks:
        x = _SHARED["epochs"][k]
        c = np.empty((len(x), len(FREQS), len(TIMES[::_SHARED["step"]])), np.complex64)
        for i, row in enumerate(x):
            c[i] = fftconvolve(row[None], w, mode="same", axes=-1)[:, ::_SHARED["step"]]
        total = total + c / np.abs(c)
    return total


def phase_locking(epochs, step=8):
    """Inter-trial phase coherence: length of the mean unit phase vector over epochs."""
    _SHARED.update(epochs=epochs, step=step)
    total = sum(_parallel(_phase_sum, np.array_split(np.arange(len(epochs)), WORKERS)))
    _SHARED.clear()
    return np.abs(total / len(epochs)).astype(np.float32)
''')
s=s.replace("from scipy.signal import fftconvolve","from scipy.signal import butter, detrend, fftconvolve, sosfiltfilt")
open(p,'w').write(s)
E
cat > $TMPDIR/dev3.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; t0=time.time()
def T(m):
    global t0; print(f"{m}: {time.time()-t0:.0f}s",flush=True); t0=time.time()
fl=A.list_files(); cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
ev=A.read_tsv(fl.url["sub-102/meg/sub-102_task-amnoise_events.tsv"]).onset.values
raw=A.load_raw(fl.url[A.MEG]); T("load")
s=A.maxwell(raw,np.load(D+"/dev_pos.npy"),cal,ctc); del raw; T("sss")
s.pick("meg"); s.del_proj(); E,info,_=A.epochs_array(s,ev); del s
kinds=np.array([n.endswith("1") for n in info["ch_names"]]); n=A.epoch_noise(E[:,~kinds]); print("noise fT/cm pct",np.percentile(n,[0,10,25,50,75,90,100]).round()); T("epochs")
o=np.argsort(n); out={"noise":n}; rng=np.random.default_rng(1)
W=1/n**2; W/=W.sum(); print("eff n weighted",1/(W**2).sum())
for nm,w in (("all",np.ones(110)/110),("c60",np.isin(np.arange(110),o[:60])/60),("wt",W)):
    out[nm]=np.tensordot(w.astype("f4"),E,1); kp=np.where(w>0)[0]
    F=np.zeros((40,110),"f4"); F[:,kp]=A.sign_flips(len(kp),40,rng); out[nm+"_null"]=np.tensordot(F*w.astype("f4"),E,1)
np.savez(D+"/dev3.npz",**out); T("avg")
np.save(D+"/itc.npy",A.phase_locking(E)); T("itc"); np.save(D+"/single60.npy",A.single_trial_power(E[o[:60]])); T("single")
E
cat > $TMPDIR/an3.py <<'E'
import sys,os; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; d=np.load(D+"/dev3.npz"); info=mne.io.read_info(D+"/dev-info.fif"); I=np.load(D+"/itc.npy"); S=np.load(D+"/single60.npy")
sets,k=A.sensor_sets(info); t4=A.TIMES[::4]; t8=A.TIMES[::8]; stim=A.tfr(A.envelope(A.TIMES)[None])[0]
sel={"2421":sets["MEG2421"]}
for s in ("Left","Right"):
    for kk in ("grad","mag"): sel[f"{s[0]}T {kk}"]=np.array([i for i in sets[f"{s} temporal"] if k[i]==kk])
f,on=A.band_mask(t4,4,80); f8,on8=A.band_mask(t8,4,80); allix=np.unique(np.concatenate(list(sel.values())))
for v in ("all","c60","wt"):
    x=mne.filter.filter_data(d[v][np.r_[sel["LT grad"],sel["RT grad"]]].astype(float),200,1,20); r=np.sqrt((x**2).mean(0))
    print("==",v,"rms",[round(float(r[(A.TIMES>=a)&(A.TIMES<a+.1)].mean()),1) for a in (-1,-.5,-.2,-.1,0,.1,.2,.3,.4,.5,1,2,4,6.5,6.6,6.7,6.8,6.9,7)])
    P=np.zeros((306,157,len(t4)),"f4")+1; N=np.ones((12,306,157,len(t4)),"f4"); P[allix]=A.tfr(d[v][allix]); N[:,allix]=A.tfr(d[v+"_null"][:12][:,allix])
    for nm,ix in sel.items():
        lp=A.ridge(np.log(P[ix]),t4)[0]; ln=A.ridge(np.log(N[:,ix]),t4)[0]; rate=A.ridge(P[ix],t4)[1]
        print(" ",nm,"log ridge power minus null, by band",[round(float(lp[:,(rate>=a)&(rate<=b)].mean()-ln[:,:,(rate>=a)&(rate<=b)].mean()),2) for a,b in A.BANDS.values()],"null sd all",round(float(ln.mean((1,2)).std()),2),"all",round(float(lp.mean()-ln.mean()),2))
        for bn,b in A.BASELINES.items():
            z=A.zscore(P[ix],t4,b); zN=A.zscore(N[:,ix],t4,b)
            rr=A.ridge(z,t4)[0].mean(); rn=A.ridge(zN,t4)[0].mean((1,2)); c=A.correlation(z,stim,f,on).mean(); cn=A.correlation(zN,stim,f,on).mean(1)
            print(f"     {bn:12s} ridge {rr:6.2f} null {rn.mean():6.2f} [{rn.min():.1f},{rn.max():.1f}] corr {c:.3f} null {cn.mean():.3f} [{cn.min():.3f},{cn.max():.3f}]")
print("ITC along the ridge minus ITC off ridge, floor",round(0.886/110**.5,4))
for nm,ix in sel.items():
    m=I[ix]; rr,rate=A.ridge(m,t8); off=np.mean([A.ridge(m,t8,l)[0].mean(0) for l in (-1.5,-1.2,-.9,.9,1.2,1.5)],0)
    print(nm,[round(float((rr.mean(0)-off)[(rate>=a)&(rate<=b)].mean()),4) for a,b in A.BANDS.values()],"lags",[(round(l,2),round(float(A.ridge(m,t8,l)[0].mean()),4)) for l in np.arange(-.4,.61,.1)])
    zs=[A.zscore(S[ix],t8,b) for b in A.BASELINES.values()]; print("   single60 ridge z",[round(float(A.ridge(z,t8)[0].mean()),2) for z in zs],"corr",[round(float(A.correlation(z,stim[:,::2],f8,on8).mean()),3) for z in zs])
E
cd $TMPDIR && time timeout 600 venv/bin/python dev3.py $OLDPWD/entries/mittag-2022 && time venv/bin/python an3.py $OLDPWD/entries/mittag-2022
```

```
load: 25s
sss: 91s
noise fT/cm pct [  24.  103.  198.  346. 1036. 1711. 3216.]
epochs: 5s
eff n weighted 9.364378706743192
avg: 1s
itc: 35s
single: 19s

real	2m56.229s
user	8m29.879s
sys	0m26.556s
== all rms [9.1, 7.1, 7.3, 8.9, 9.2, 9.5, 7.7, 5.7, 7.4, 6.2, 8.0, 5.6, 7.6, 11.7, 7.9, 9.9, 8.0, 10.5, 9.3]
  2421 log ridge power minus null, by band [-0.89, 0.15, 0.27, 0.13, -0.12, 0.41] null sd all 0.28 all 0.15
     -0.2 to 0 s  ridge   4.58 null  10.44 [-4.7,97.0] corr -0.178 null -0.152 [-0.289,0.058]
     -1 to 0 s    ridge  -0.04 null   0.53 [-0.4,2.9] corr -0.178 null -0.152 [-0.289,0.058]
  LT grad log ridge power minus null, by band [0.03, 0.18, 0.23, 0.05, -0.06, -0.14] null sd all 0.06 all -0.02
     -0.2 to 0 s  ridge   4.96 null  10.92 [0.5,35.4] corr -0.021 null -0.045 [-0.105,0.045]
     -1 to 0 s    ridge   1.70 null   1.91 [0.9,3.8] corr -0.021 null -0.045 [-0.105,0.045]
  LT mag log ridge power minus null, by band [-0.49, -0.7, -0.16, 0.07, -0.72, -0.19] null sd all 0.16 all -0.3
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s=s.replace('''    raw = mne.preprocessing.maxwell_filter(
        raw,''','''    if _SHARED["sss"]:
        raw = mne.preprocessing.maxwell_filter(
            raw,''').replace('''raw), 
''','raw),\n')
s=s.replace('''_piece_positions(_SHARED["pos"], raw),
        destination=''','''_piece_positions(_SHARED["pos"], raw),
            destination=''')
s=s.replace('''def maxwell(raw, pos, cal, ctc):
    """tSSS with movement compensation to the median head position, at 400 Hz."""
    _SHARED.update(raw=raw,''','''def maxwell(raw, pos, cal, ctc, sss=True):
    """tSSS with movement compensation to the median head position, at 400 Hz (sss=False leaves
    that step out, and only removes the head position coil signals and the line)."""
    _SHARED.update(sss=sss, raw=raw,''')
open(p,'w').write(s)
E
sed -n '/^def _sss_piece/,/^def _parallel/p' entries/mittag-2022/amnoise.py
cat > $TMPDIR/dev4.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; t0=time.time()
def T(m):
    global t0; print(f"{m}: {time.time()-t0:.0f}s",flush=True); t0=time.time()
fl=A.list_files(); cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
ev=A.read_tsv(fl.url["sub-102/meg/sub-102_task-amnoise_events.tsv"]).onset.values
raw=A.load_raw(fl.url[A.MEG]); T("load"); R={}
R["nosss"]=A.maxwell(raw,np.load(D+"/dev_pos.npy"),cal,ctc,sss=False); T("nosss")
R["sss"]=A.maxwell(raw,np.load(D+"/dev_pos.npy"),cal,ctc); del raw; T("sss"); out={}
from scipy.signal import butter,sosfiltfilt
sos=butter(3,[1,30],"bandpass",fs=200,output="sos")
for nm in ("nosss","sss"):
    s=R.pop(nm).pick("meg"); s.del_proj(); E,info,_=A.epochs_array(s,ev); del s
    k=np.array([n.endswith("1") for n in info["ch_names"]]); n=A.epoch_noise(E[:,~k]); print(nm,"noise",np.percentile(n,[0,25,50,75,100]).round())
    M=np.median(sosfiltfilt(sos,E,axis=-1),0); out[nm+"_med"]=M.astype("f4")
    flip=np.where(np.random.default_rng(3).permutation(110)<55,1,-1); out[nm+"_mednull"]=np.median(sosfiltfilt(sos,E,axis=-1)*flip[:,None,None],0).astype("f4")
    out[nm+"_itc"]=A.phase_locking(E); T(nm+" itc")
    if nm=="sss":
        sets,kk=A.sensor_sets(info); 
        for a in (2,5,10,20):
            X=E.copy(); u=A.envelope(A.TIMES-A.LAG)*2-1; u[(A.TIMES-A.LAG<.3)|(A.TIMES-A.LAG>6.3)]=0
            ix=sets["Right temporal"]; ix=ix[kk[ix]=="grad"][:13]; X[:,ix]+=(a*u).astype("f4")
            o=np.argsort(n)[:60]; m=A.phase_locking(X[:,ix]); P=np.log(A.tfr(X[o][:,ix].mean(0))); P0=np.log(A.tfr(E[o][:,ix].mean(0))); t4=A.TIMES[::4]
            z=A.zscore(np.exp(P),t4,(-1,0)); st=A.tfr(A.envelope(A.TIMES)[None])[0]; f,on=A.band_mask(t4,4,80)
            print("inject",a,"fT/cm: itc ridge",A.ridge(m,A.TIMES[::8])[0].mean().round(3),"evoked60 z ridge",A.ridge(z,t4)[0].mean().round(2),"corr",A.correlation(z,st,f,on).mean().round(3))
np.savez(D+"/dev4.npz",**out); T("end")
E
cd $TMPDIR && time timeout 700 venv/bin/python dev4.py $OLDPWD/entries/mittag-2022 | tail -20
```

```
def _sss_piece(span):
    raw, start = _crop(_SHARED["raw"], *span, PAD)
    raw = mne.chpi.filter_chpi(raw, include_line=True).pick(["meg", "ecg"])
    raw.resample(FS_SSS)
    if _SHARED["sss"]:
        raw = mne.preprocessing.maxwell_filter(
            raw, st_duration=8.0, st_correlation=0.95, head_pos=_piece_positions(_SHARED["pos"], raw),
            destination=_SHARED["destination"], calibration=_SHARED["cal"], cross_talk=_SHARED["ctc"])
    i0 = int(round((span[0] - start) * FS_SSS))
    n = int(round((span[1] - span[0]) * FS_SSS))
    return raw.get_data()[:, i0:i0 + n].astype(np.float32), raw.info


def _parallel(function, items):
load: 21s
nosss: 29s
sss: 92s
nosss noise [407. 433. 451. 512. 898.]
nosss itc: 44s
sss noise [  24.  198.  346. 1036. 3216.]
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dbg.py <<'E'
import sys,os,time; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
D=os.environ["TMPDIR"]
fl=A.list_files(); cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); ctc=A.read_crosstalk(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
raw=A.load_raw(fl.url[A.MEG]); pos=np.load(D+"/dev_pos.npy"); dest=A.median_transform(pos)
starts=[40,200,400,600,800,960]
def prep(a):
    r,_=A._crop(raw,a,a+24); r=mne.chpi.filter_chpi(r,include_line=True).pick("meg"); r.resample(400); return r._data,r.info,r.first_samp
def noise(x): 
    from scipy.signal import butter,sosfiltfilt
    g=np.array([i for i in range(306) if not N[i].endswith("1")]); y=sosfiltfilt(butter(4,[2,80],"bandpass",fs=400,output="sos"),x[g]*1e13)
    return y.std(1)
V={"cal+ctc+pos+st":(1,1,1,1),"no cal":(0,1,1,1),"no ctc":(1,0,1,1),"no pos":(1,1,0,1),"no st":(1,1,1,0),"plain":(0,0,0,0),"pos only":(0,0,1,0),"bads":(1,1,1,1)}
def run(job):
    v,i=job; d,info,fs0=R[i]; r=mne.io.RawArray(d.copy(),info.copy(),first_samp=fs0); c,x,p,s=V[v]
    if v=="bads":
        n,f=mne.preprocessing.find_bad_channels_maxwell(r,calibration=cal,cross_talk=ctc,h_freq=None,min_count=2); r.info["bads"]=n+f
    b=list(r.info["bads"])
    o=mne.preprocessing.maxwell_filter(r,st_duration=8. if s else None,st_correlation=.95,head_pos=A._piece_positions(pos,r) if p else None,destination=dest,calibration=cal if c else None,cross_talk=ctc if x else None)
    n=noise(o._data); return v,i,np.median(n),n.max(),b
with ProcessPoolExecutor(3,mp_context=mp.get_context("fork")) as ex: R=list(ex.map(prep,starts))
N=raw.ch_names; N=[raw.ch_names[p] for p in mne.pick_types(raw.info,meg=True)]; del raw
print("input",[ (round(float(np.median(noise(r[0])))),round(float(noise(r[0]).max()))) for r in R])
for r in R:
    n=noise(r[0]); print("  noisiest",[(N[[i for i in range(306) if not N[i].endswith("1")][j]],round(float(n[j]))) for j in np.argsort(n)[-4:]])
with ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as ex: Q=list(ex.map(run,[(v,i) for v in V for i in range(6)]))
for v in V: print(f"{v:16s}",[(round(q[2],1),round(q[3])) for q in Q if q[0]==v],[q[4] for q in Q if q[0]==v] if v=="bads" else "")
i=[(pos[:,0]-32>=a)&(pos[:,0]-32<a+24) for a in starts]; print("pos",[(int(j.sum()),np.round(np.median(pos[j,4:7],0)*1000,1).tolist(),round(float(pos[j,8].max()*1000),1),round(float(pos[j,7].min()),3)) for j in i])
E
cd $TMPDIR && time timeout 300 venv/bin/python dbg.py $OLDPWD/entries/mittag-2022
```

```
input [(74, 755), (67, 773), (62, 778), (63, 747), (62, 762), (61, 765)]
  noisiest [('MEG0233', 428), ('MEG0212', 499), ('MEG0342', 738), ('MEG1443', 755)]
  noisiest [('MEG0223', 244), ('MEG0212', 275), ('MEG0342', 290), ('MEG1443', 773)]
  noisiest [('MEG1543', 174), ('MEG0113', 177), ('MEG0143', 208), ('MEG1443', 778)]
  noisiest [('MEG0113', 169), ('MEG1543', 170), ('MEG0143', 203), ('MEG1443', 747)]
  noisiest [('MEG1543', 158), ('MEG0113', 164), ('MEG0143', 187), ('MEG1443', 762)]
  noisiest [('MEG1543', 161), ('MEG0113', 165), ('MEG0143', 194), ('MEG1443', 765)]
cal+ctc+pos+st   [(np.float64(124.3), 1031), (np.float64(103.1), 348), (np.float64(29.6), 114), (np.float64(7.2), 89), (np.float64(15.7), 88), (np.float64(26.6), 110)] 
no cal           [(np.float64(127.6), 1078), (np.float64(105.8), 367), (np.float64(30.0), 98), (np.float64(4.6), 10), (np.float64(14.0), 30), (np.float64(24.3), 104)] 
no ctc           [(np.float64(41.9), 116), (np.float64(45.6), 125), (np.float64(37.4), 97), (np.float64(35.9), 163), (np.float64(37.2), 147), (np.float64(35.3), 98)] 
no pos           [(np.float64(3.7), 19), (np.float64(3.7), 19), (np.float64(3.6), 18), (np.float64(3.6), 18), (np.float64(3.6), 18), (np.float64(3.6), 19)] 
no st            [(np.float64(6104.2), 30202), (np.float64(4277.5), 13599), (np.float64(2292.5), 12760), (np.float64(2266.1), 9988), (np.float64(2111.5), 10858), (np.float64(2118.6), 12195)] 
plain            [(np.float64(87.2), 424), (np.float64(71.7), 318), (np.float64(55.8), 284), (np.float64(54.4), 281), (np.float64(58.3), 273), (np.float64(55.1), 270)] 
pos only         [(np.float64(81.8), 434), (np.float64(72.6), 182), (np.float64(43.3), 144), (np.float64(41.4), 160), (np.float64(41.5), 149), (np.float64(41.2), 133)] 
bads             [(np.float64(124.3), 1031), (np.float64(94.5), 318), (np.float64(29.6), 114), (np.float64(7.2), 89), (np.float64(15.7), 88), (np.float64(26.6), 110)] [[], ['MEG0211', 'MEG0221'], [], [], [], []]
pos [(53, [-2.7, -6.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('dbg.py').read()
a=s.index("V={"); b=s.index("with ProcessPoolExecutor(3")
s=s[:a]+'''V=["pos","demean","hp0.5","hp1","one pos","hp1 zero-interp","hp1 no st","nopos hp1","hp1 maxpos"]
def run(job):
    v,i=job; d,info,fs0=R[i]; d=d.copy(); 
    if "hp0.5" in v: d=mne.filter.filter_data(d,400,.5,None)
    if "hp1" in v: d=mne.filter.filter_data(d,400,1,None)
    if v=="demean": d-=d.mean(1,keepdims=True)
    r=mne.io.RawArray(d,info.copy(),first_samp=fs0); P=A._piece_positions(pos,r)
    if v=="one pos": P=P[:1]
    if v=="nopos hp1": P=None
    o=mne.preprocessing.maxwell_filter(r,st_duration=None if "no st" in v else 8.,st_correlation=.95,head_pos=P,destination=dest,calibration=cal,cross_talk=ctc,mc_interp="zero" if "zero" in v else "hann")
    n=noise(o._data); return v,i,np.median(n),n.max(),0
'''+s[b:]
s=s.replace('''print(f"{v:16s}",[(round(q[2],1),round(q[3])) for q in Q if q[0]==v],[q[4] for q in Q if q[0]==v] if v=="bads" else "")''','''print(f"{v:16s}",[(round(float(q[2]),1),round(float(q[3]))) for q in Q if q[0]==v])''')
s=s.replace('print("input"','print("channel offsets fT",np.percentile(np.abs(np.median(R[2][0],1))[[i for i in range(306) if N[i].endswith("1")]]*1e15,[50,100]).round())\nprint("input"')
open('dbg2.py','w').write(s)
E
time timeout 300 venv/bin/python dbg2.py $OLDPWD/entries/mittag-2022 | grep -v noisiest
```

```
channel offsets fT [ 878. 4538.]
input [(74, 755), (67, 773), (62, 778), (63, 747), (62, 762), (61, 765)]
pos              [(124.3, 1031), (103.1, 348), (29.6, 114), (7.2, 89), (15.7, 88), (26.6, 110)]
demean           [(125.2, 1035), (104.1, 349), (29.7, 114), (7.3, 91), (15.7, 85), (26.6, 110)]
hp0.5            [(121.0, 1010), (99.7, 338), (28.2, 114), (6.8, 85), (15.1, 80), (26.2, 108)]
hp1              [(119.1, 986), (97.6, 331), (27.6, 111), (6.6, 83), (14.8, 78), (25.6, 107)]
one pos          [(2.7, 6), (4.1, 10), (3.1, 7), (3.0, 16), (2.7, 8), (2.4, 5)]
hp1 zero-interp  [(124.6, 1031), (101.7, 346), (29.6, 120), (7.4, 74), (14.3, 57), (27.7, 116)]
hp1 no st        [(5381.6, 29576), (4222.0, 13519), (2287.9, 12756), (2265.9, 9988), (2111.2, 10859), (2118.5, 12195)]
nopos hp1        [(3.6, 18), (3.6, 19), (3.5, 18), (3.5, 18), (3.5, 18), (3.5, 18)]
hp1 maxpos       [(119.1, 986), (97.6, 331), (27.6, 111), (6.6, 83), (14.8, 78), (25.6, 107)]
pos [(53, [-2.7, -6.8, 52.9], 2.3, 0.998), (44, [-5.2, -8.4, 57.7], 2.3, 0.998), (24, [-4.3, 9.9, 46.7], 2.0, 0.999), (24, [-3.3, 9.2, 45.6], 2.3, 0.998), (24, [-3.7, 8.7, 45.3], 2.5, 0.998), (24, [-4.6, 9.4, 45.6], 2.4, 0.998)]

real	1m17.784s
user	3m9.401s
sys	0m6.859s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && venv/bin/python -c "import mne;print(mne.__version__)"; grep -n "mc_interp\|ctc\b\|_get_this_decomp_trans\|def _get_decomp\|def _trans_sss_basis\|coil_scale" venv/lib/python3.12/site-packages/mne/preprocessing/maxwell.py | sed -n 1,120p
for v in 1.6.1 1.8.0; do (uv venv -q --python 3.12 v$v && uv pip install -q --python v$v/bin/python "mne==$v" "numpy<2.2" "scipy<1.15" pandas fsspec aiohttp requests "setuptools<80") 2>&1 | tail -2 & done; wait
python3 - <<'E'
s=open('dbg2.py').read()
a=s.index("V=["); b=s.index("def run")
s=s[:a]+'V=["pos","one pos","nopos","no ctc"]\n'+s[b:]
s=s.replace('if v=="nopos hp1"','if v=="nopos"').replace('cross_talk=ctc,mc_interp="zero" if "zero" in v else "hann"','cross_talk=None if v=="no ctc" else ctc').replace('["pos","one pos"','["pos","one pos"')
s=s.replace("import multiprocessing as mp","import multiprocessing as mp; print('MNE',mne.__version__)").replace("starts=[40,200,400,600,800,960]","starts=[40,200,600]").replace("range(6)","range(3)")
open('dbg3.py','w').write(s)
E
for v in 1.6.1 1.8.0; do timeout 400 v$v/bin/python dbg3.py $OLDPWD/entries/mittag-2022 2>&1 | grep -v noisiest | tail -8; done
```

```
1.13.2
21:from .._fiff.proc_history import _read_ctc
242:    mc_interp="hann",
295:    %(maxwell_mc_interp)s
434:        mc_interp=mc_interp,
466:    mc_interp="hann",
503:    if head_pos is None and mc_interp:
504:        mc_interp = "zero"
507:    mc = _MoveComp(head_pos, coord_frame, raw, mc_interp, reconstruct)
537:        ctc=not st_only and cross_talk is not None,
547:    coil_scale, mag_scale = _get_coil_scale(
610:    ctc, sss_ctc = _read_cross_talk(cross_talk, meg_ch_names)
611:    update_kwargs["sss_ctc"] = sss_ctc
612:    del sss_ctc
620:    S_recon = _trans_sss_basis(exp, all_coils_recon, recon_trans, coil_scale)
675:    S_recon /= coil_scale
677:    _get_this_decomp_trans = partial(
684:        coil_scale=coil_scale,
702:        ctc=ctc,
703:        coil_scale=coil_scale,
[... 70 more lines not kept]
```

**Agent**

The older releases lack one internal I use for cross-talk. The fault also shows without cross-talk (42 against 3.6 fT/cm), so I'll compare versions that way and read the position-update code.

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 745,1040p venv/lib/python3.12/site-packages/mne/preprocessing/maxwell.py
```

```
add_channels,
    st_fixed,
    st_overlap,
    mc,
    raw_offset=0,  # time offset of ``raw`` relative to ``mc``
):
    # Eventually find_bad_channels_maxwell could be sped up by moving this
    # outside the loop (e.g., in the prep function) but regularization depends
    # on which channels are being used, so easier just to include it here.
    # The time it takes to recompute S and pS themselves is roughly on par
    # with the np.dot with the data, so not a huge gain to be made there.
    if ctc is not None:
        ctc = ctc[good_mask][:, good_mask]

    add_channels = add_channels and copy
    raw_sss, pos_picks = _copy_preload_add_channels(raw, add_channels, copy, info)
    sfreq = info["sfreq"]
    del raw
    if not st_only:
        # remove MEG projectors, they won't apply now
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 - <<'E'
s=open('dbg3.py').read()
s=s.replace('V=["pos","one pos","nopos","no ctc"]','V=["pos nc","one pos nc","nopos nc"]').replace("ctc=A.read_crosstalk(fl.url[\"sub-102/meg/sub-102_acq-crosstalk_meg.fif\"])","ctc=None").replace('v=="one pos"','"one pos" in v').replace('v=="nopos"','"nopos" in v').replace("cal=A.read_calibration","cal=None;A.read_calibration")
open('dbg4.py','w').write(s)
E
for v in v1.8.0 venv; do timeout 400 $v/bin/python dbg4.py $OLDPWD/entries/mittag-2022 2>&1 | grep -v noisiest | tail -8; done
```

```
MNE 1.8.0
channel offsets fT [1341. 7200.]
input [(74, 749), (67, 766), (62, 740)]
pos nc           [(44.8, 123), (47.2, 128), (35.9, 157)]
one pos nc       [(38.4, 129), (53.2, 185), (35.8, 160)]
nopos nc         [(51.7, 191), (49.8, 198), (47.4, 185)]
pos [(53, [-2.7, -6.8, 52.9], 2.3, 0.998), (44, [-5.2, -8.4, 57.7], 2.3, 0.998), (24, [-3.3, 9.2, 45.6], 2.3, 0.998)]
MNE 1.13.2
channel offsets fT [1348. 7181.]
input [(74, 755), (67, 773), (63, 747)]
pos nc           [(44.0, 129), (46.6, 126), (36.1, 157)]
one pos nc       [(36.9, 100), (51.8, 184), (36.1, 160)]
nopos nc         [(51.8, 257), (50.2, 236), (48.9, 251)]
pos [(53, [-2.7, -6.8, 52.9], 2.3, 0.998), (44, [-5.2, -8.4, 57.7], 2.3, 0.998), (24, [-3.3, 9.2, 45.6], 2.3, 0.998)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > dbg5.py <<'E'
import sys,os,io; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import mne._fiff.proc_history as ph
from mne._fiff.open import fiff_open
D=os.environ["TMPDIR"]; new=mne.__version__.startswith("1.13")
fl=A.list_files(); cal=A.read_calibration(fl.url["sub-102/meg/sub-102_acq-calibration_meg.dat"]); b=A.read_bytes(fl.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
ph._check_fname=lambda f,**k:f; ph.fiff_open=lambda f:fiff_open(io.BytesIO(f),preload=True)
disk=ph._read_ctc(b)
d=disk["decoupler"].toarray(); print("MNE",mne.__version__,"asym max",abs(d-d.T).max(),"offdiag",abs(d-np.diag(np.diag(d))).max())
import mne.preprocessing.maxwell as mx
T=dict(disk,decoupler=disk["decoupler"].T.tocsc())
def rct(orient):   # what _read_ctc returns: the on-disk form, or its transpose
    return (disk if orient=="disk" else T)
raw=A.load_raw(fl.url[A.MEG]); pos=np.load(D+"/dev_pos.npy"); dest=A.median_transform(pos)
def prep(a):
    r,_=A._crop(raw,a,a+24); r=mne.chpi.filter_chpi(r,include_line=True).pick("meg"); r.resample(400); return r._data,r.info,r.first_samp
G=None
def noise(x):
    from scipy.signal import butter,sosfiltfilt
    return sosfiltfilt(butter(4,[2,80],"bandpass",fs=400,output="sos"),x[G]*1e13).std(1)
V=[(o,p,s) for o in ("disk","transposed") for p in ("all","first","second","none") for s in (0,1)]
def run(job):
    (o,p,s),i=job; d,info,fs0=R[i]; r=mne.io.RawArray(d.copy(),info.copy(),first_samp=fs0); P=A._piece_positions(pos,r)
    if p=="first":P=P[:1]
    if p=="second":
        t=P[0,0]; P=P[5:6].copy(); P[0,0]=t
    mx._read_ctc=lambda f:__import__("copy").deepcopy(rct(o))
    mx._check_fname=getattr(mx,"_check_fname",None)
    o_=mne.preprocessing.maxwell_filter(r,st_duration=8. if s else None,st_correlation=.95,head_pos=None if p=="none" else P,destination=dest,calibration=cal if new else None,cross_talk="ctc_dummy")
    n=noise(o_._data); return (o,p,s),round(float(np.median(n)),1),round(float(n.max()))
with ProcessPoolExecutor(3,mp_context=mp.get_context("fork")) as ex: R=list(ex.map(prep,[40,600]))
N=[raw.ch_names[p] for p in mne.pick_types(raw.info,meg=True)]; G=np.array([i for i in range(306) if not N[i].endswith("1")]); del raw
with ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as ex: Q=list(ex.map(run,[(v,i) for v in V for i in range(2)]))
for v in V: print(v,[q[1:] for q in Q if q[0]==v])
E
for v in venv v1.8.0; do timeout 300 $v/bin/python dbg5.py $OLDPWD/entries/mittag-2022 2>&1 | tail -18; done
```

```
MNE 1.13.2 asym max 1.302702 offdiag 1.302629
('disk', 'all', 0) [(79.5, 409), (39.9, 171)]
('disk', 'all', 1) [(41.6, 117), (35.1, 155)]
('disk', 'first', 0) [(58.3, 208), (39.7, 196)]
('disk', 'first', 1) [(35.2, 86), (35.0, 182)]
('disk', 'second', 0) [(57.9, 206), (39.6, 170)]
('disk', 'second', 1) [(34.9, 84), (34.9, 156)]
('disk', 'none', 0) [(84.8, 409), (53.2, 277)]
('disk', 'none', 1) [(50.5, 262), (47.6, 249)]
('transposed', 'all', 0) [(6104.2, 30202), (2266.1, 9988)]
('transposed', 'all', 1) [(124.3, 1031), (7.2, 89)]
('transposed', 'first', 0) [(3187.0, 11946), (2303.4, 9505)]
('transposed', 'first', 1) [(2.7, 6), (3.0, 16)]
('transposed', 'second', 0) [(3140.2, 11959), (2274.3, 9931)]
('transposed', 'second', 1) [(2.7, 6), (2.8, 7)]
('transposed', 'none', 0) [(5549.2, 24165), (3565.6, 16232)]
('transposed', 'none', 1) [(3.7, 19), (3.6, 18)]
MNE 1.8.0 asym max 1.302702 offdiag 1.302629
('disk', 'all', 0) [(105.5, 590), (41.3, 165)]
('disk', 'all', 1) [(42.9, 107), (35.9, 163)]
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s=s.replace('''        ctc = _read_mf_data(fid, tree, kind="sss_ctc")
''','''        ctc = _read_mf_data(fid, tree, kind="sss_ctc")
    # The file holds the transpose of the matrix, and a dict must hold the matrix itself.
    ctc["decoupler"] = ctc["decoupler"].T.tocsc()
''')
open(p,'w').write(s)
s=open(__import__("os").environ["TMPDIR"]+'/dev4.py').read()
s=s.replace('R["nosss"]=A.maxwell(raw,np.load(D+"/dev_pos.npy"),cal,ctc,sss=False); T("nosss")\n','').replace('for nm in ("nosss","sss")','for nm in ("sss",)').replace('for a in (2,5,10,20)','for a in (0,2,5,10)')
s=s.replace('    if nm=="sss":\n','''    if nm=="sss":
        rng=np.random.default_rng(1); o=np.argsort(n); d={"noise":n}
        for q,kp in (("all",np.arange(110)),("c60",o[:60]),("c90",o[:90])):
            d[q]=E[kp].mean(0); F=A.sign_flips(len(kp),40,rng)/len(kp); d[q+"_null"]=np.tensordot(F.astype("f4"),E[kp],1)
        np.savez(D+"/dev3.npz",**d); np.save(D+"/itc.npy",out["sss_itc"]); np.save(D+"/single60.npy",A.single_trial_power(E)); mne.io.write_info(D+"/dev-info.fif",info,overwrite=True)
''')
open(__import__("os").environ["TMPDIR"]+'/dev5.py','w').write(s)
a=open(__import__("os").environ["TMPDIR"]+'/an3.py').read().replace('("all","c60","wt")','("all","c60","c90")')
open(__import__("os").environ["TMPDIR"]+'/an3.py','w').write(a)
E
cat > $TMPDIR/an4.py <<'E'
import sys,os; sys.path.insert(0,sys.argv[1])
import amnoise as A, numpy as np, mne
D=os.environ["TMPDIR"]; d=np.load(D+"/dev4.npz"); info=mne.io.read_info(D+"/dev-info.fif"); sets,k=A.sensor_sets(info); T=A.TIMES
for s in ("Left","Right"):
    ix=sets[s+" temporal"]; ix=ix[k[ix]=="grad"]
    for w in ("med","mednull"):
        r=np.sqrt((d["sss_"+w][ix]**2).mean(0)); print(s,w,"onset, 50 ms from -0.3",[round(float(r[(T>=a)&(T<a+.05)].mean()),1) for a in np.arange(-.3,.85,.05)],"6.4-7.4",[round(float(r[(T>=a)&(T<a+.1)].mean()),1) for a in np.arange(6.4,7.4,.1)])
I=d["sss_itc"]; g=np.where(k=="grad")[0]; t8=T[::8]
for nm,ix in (("LT",sets["Left temporal"]),("RT",sets["Right temporal"]),("all",np.arange(306))):
    m=I[ix].mean(0); j=np.argsort(m.ravel())[::-1][:3000:300]; print(nm,"ITC maxima (Hz, s, value)",[(float(A.FREQS[q//m.shape[1]]),round(float(t8[q%m.shape[1]]),2),round(float(m.ravel()[q]),3)) for q in j])
    print("   ridge by rate, 2 Hz steps",[round(float(A.ridge(m,t8)[0][(A.ridge(m,t8)[1]>=a)&(A.ridge(m,t8)[1]<a+4)].mean()),3) for a in range(2,80,4)],"map mean",round(float(m[:,(t8>.3)&(t8<6.3)].mean()),3))
E
cd $TMPDIR && time timeout 700 venv/bin/python dev5.py $OLDPWD/entries/mittag-2022 | tail && (venv/bin/python an3.py $OLDPWD/entries/mittag-2022 & venv/bin/python an4.py $OLDPWD/entries/mittag-2022; wait)
```

```
load: 26s
sss: 91s
sss noise [227. 263. 276. 350. 700.]
sss itc: 44s
inject 0 fT/cm: itc ridge 0.087 evoked60 z ridge 3.15 corr -0.106
inject 2 fT/cm: itc ridge 0.092 evoked60 z ridge 4.22 corr 0.339
inject 5 fT/cm: itc ridge 0.11 evoked60 z ridge 8.54 corr 0.908
inject 10 fT/cm: itc ridge 0.136 evoked60 z ridge 22.83 corr 0.976
end: 43s

real	3m24.305s
user	9m48.804s
sys	0m29.409s
Left med onset, 50 ms from -0.3 [7.7, 6.5, 7.5, 6.2, 8.3, 6.6, 7.7, 11.0, 8.8, 8.4, 9.2, 13.7, 13.8, 13.3, 10.8, 11.9, 16.3, 12.7, 10.3, 11.3, 10.5, 8.6, 8.5] 6.4-7.4 [7.5, 10.0, 12.2, 9.9, 8.8, 8.2, 8.5, 7.7, 7.2, 6.0]
Left mednull onset, 50 ms from -0.3 [5.5, 5.0, 6.1, 6.5, 6.0, 4.8, 5.8, 6.6, 5.8, 4.7, 6.0, 6.2, 5.4, 5.6, 6.0, 6.7, 6.5, 5.0, 6.0, 4.9, 5.7, 5.5, 5.1] 6.4-7.4 [6.4, 6.4, 6.1, 6.0, 7.2, 6.4, 7.3, 5.6, 6.2, 6.3]
Right med onset, 50 ms from -0.3 [4.3, 5.5, 4.0, 5.0, 4.7, 4.2, 4.7, 7.2, 6.2, 6.3, 6.8, 5.9, 5.9, 7.0, 4.7, 6.5, 9.6, 7.6, 6.7, 5.8, 7.4, 6.1, 6.5] 6.4-7.4 [4.2, 5.7, 5.5, 5.8, 6.8, 6.2, 5.2, 5.6, 6.0, 5.0]
Right mednull onset, 50 ms from -0.3 [3.7, 4.6, 3.8, 4.8, 4.5, 5.0, 4.3, 3.7, 5.6, 4.9, 4.3, 4.7, 4.5, 3.8, 4.2, 3.9, 3.4, 3.5, 3.8, 3.5, 3.4, 3.3, 3.9] 6.4-7.4 [4.0, 4.0, 3.6, 4.6, 4.0, 4.5, 4.7, 3.9, 4.5, 6.1]
LT ITC maxima (Hz, s, value) [(54.5, 3.38, 0.148), (31.5, 3.34, 0.148), (8.0, 3.3, 0.143), (75.5, 1.78, 0.141), (79.5, 3.46, 0.136), (68.5, 3.26, 0.134), (45.0, 1.66, 0.129), (69.5, 3.18, 0.124), (7.0, 3.5, 0.121), (68.5, -2.02, 0.112)]
   ridge by rate, 2 Hz steps [0.086, 0.079, 0.069, 0.092, 0.131, 0.091, 0.081, 0.082, 0.087, 0.133, 0.107, 0.066, 0.088, 0.104, 0.102, 0.087, 0.087, 0.068, 0.099, 0.096] map mean 0.092
RT ITC maxima (Hz, s, value) [(80.0, 5.98, 0.136), (21.0, 6.02, 0.136), (48.0, 5.94, 0.135), (45.0, 6.1, 0.13), (35.0, 6.14, 0.124), (50.5, 1.78, 0.124), (23.0, 5.82, 0.119), (53.5, -1.98, 0.118), (23.5, 5.78, 0.116), (44.0, 1.86, 0.116)]
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
s+='''

def summarise(power, stim, sets, times):
    """The two readings of the claim for each sensor set and baseline, from sensor TFRs.

    Reading (a): the z-scored TFR along the modulation rate, 4 to 80 Hz, at the 40 ms lag.
    Reading (b): Pearson r of each sensor's TFR with the stimulus TFR over 4 to 80 Hz and the whole
    sweep; the z-score is a linear change per frequency, so it depends on the baseline.
    Both are averaged over the sensors of the set."""
    f, on = band_mask(times, 4, 80)
    rows = {}
    for label, window in BASELINES.items():
        z = zscore(power, times, window)
        line, rate = ridge(z, times)
        line = line[:, rate >= 4].mean(1)
        r = correlation(z, stim, f, on)
        for name, index in sets.items():
            rows[label, name] = (line[index].mean(), r[index].mean())
    return rows


def _flip_stats(signs):
    x, stim, sets, sd, amplitude = (_SHARED[k] for k in ("epochs", "stim", "sets", "sd", "amplitude"))
    times = TIMES[::4]
    out = []
    for row in signs:
        power = tfr(np.tensordot(row, x, 1) / len(x), sd)
        out.append(summarise(np.sqrt(power) if amplitude else power, stim, sets, times))
    return out


def evoked_test(epochs, sets, seeds, count=200, sd=1 / (2 * np.pi), amplitude=False):
    """Statistics of the average over epochs, and the same for sign-flipped averages, per seed.

    epochs holds only the sensors that sets index."""
    stim = tfr(envelope(TIMES - 0.0)[None], sd)[0]
    if amplitude:
        stim = np.sqrt(stim)
    power = tfr(epochs.mean(0), sd)
    observed = summarise(np.sqrt(power) if amplitude else power, stim, sets, TIMES[::4])
    _SHARED.update(epochs=epochs, stim=stim, sets=sets, sd=sd, amplitude=amplitude)
    nulls = {}
    for seed in seeds:
        signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
        parts = _parallel(_flip_stats, np.array_split(signs, WORKERS))
        nulls[seed] = [row for part in parts for row in part]
    _SHARED.clear()
    rows = []
    for (label, name), value in observed.items():
        for k, reading in enumerate(("(a) z along the sweep", "(b) r with the stimulus")):
            for seed in seeds:
                null = np.array([n[label, name][k] for n in nulls[seed]])
                rows.append(dict(reading=reading, baseline=label, sensors=name, seed=seed,
                                 value=value[k], null_mean=null.mean(), null_95=np.quantile(null, .95),
                                 null_above_zero=(null > 0).mean(),
                                 p=(1 + (null >= value[k]).sum()) / (1 + len(null))))
    return pd.DataFrame(rows)


def _locking_piece(signs):
    x, stim, hemis = (_SHARED[k] for k in ("epochs", "stim", "hemis"))
    return [locking_table(np.tensordot(row, x, 1) / len(x), stim, hemis) for row in signs]


def locking_table(average, stim, hemis):
    """Variance of the stimulus TFR explained per hemisphere, band and cropping (O3), (-1, 0) s."""
    times = TIMES[::8]
    z = zscore(tfr(average, step=8), times, BASELINES["-1 to 0 s"])
    return np.array([[[multiple_r2(z[index], stim, *band_mask(times, lo, hi, crop))[0]
                       for crop in (False, True)] for lo, hi in BANDS.values()] for index in hemis])


def locking_null(epochs, hemis, count, seed):
    stim = tfr(envelope(TIMES)[None], step=8)[0]
    _SHARED.update(epochs=epochs, stim=stim, hemis=hemis)
    signs = sign_flips(len(epochs), count, np.random.default_rng(seed))
    null = np.array([v for part in _parallel(_locking_piece, np.array_split(signs, WORKERS)) for v in part])
    _SHARED.clear()
    return locking_table(epochs.mean(0), stim, hemis), null
'''
s=s.replace("envelope(TIMES - 0.0)","envelope(TIMES)")
s=s.replace('''def cardiac_projectors(raw, channel=None):
    """Two magnetometer and two gradiometer projectors on the average heartbeat (Methods 2.6)."""
    projs, events = mne.preprocessing.compute_proj_ecg(
        raw, n_grad=2, n_mag=2, n_eeg=0, ch_name=channel, average=True, no_proj=True, reject=None,
        flat=None)
    return projs, events
''','''def cardiac_projectors(raw):
    """Two magnetometer and two gradiometer projectors on the average heartbeat (Methods 2.6).

    The heartbeats are found in the magnetometers, as the ECG channel holds none."""
    meg = raw.copy().pick("meg")
    projs, events = mne.preprocessing.compute_proj_ecg(
        meg, n_grad=2, n_mag=2, n_eeg=0, average=True, no_proj=True, reject=None, flat=None)
    return [p for p in projs if "ECG" in p["desc"]], events
''')
# drop functions no longer used
a=s.index("def _phase_sum("); b=s.index("TIMES = TMIN"); s=s[:a]+s[b:]
open(p,'w').write(s)
E
sed -n '/^def head_positions/,/^def epochs_array/p' entries/mittag-2022/amnoise.py; grep -n "sss=False\|Calibration and\|calibration and" entries/mittag-2022/amnoise.py
```

```
Sat Dec 26 10:52:01 UTC 2026
def head_positions(raw):
    _SHARED["raw"] = raw
    return np.concatenate(_parallel(_position_piece, _pieces(raw, 16)))


def median_transform(pos):
    """The median head position over the recording, as a device to head transform."""
    q = np.median(pos[:, 1:7], axis=0)
    t = np.eye(4)
    t[:3, :3] = quat_to_rot(q[:3])
    t[:3, 3] = q[3:]
    return Transform("meg", "head", t)


def maxwell(raw, pos, cal, ctc, sss=True):
    """tSSS with movement compensation to the median head position, at 400 Hz (sss=False leaves
    that step out, and only removes the head position coil signals and the line)."""
    _SHARED.update(sss=sss, raw=raw, pos=pos, destination=median_transform(pos), cal=cal, ctc=ctc)
    parts = _parallel(_sss_piece, _pieces(raw, 12))
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
c=[l for l in open('schemas/entry.schema.json')]; print(''.join(c)[:3500])
E
grep -n "tag\|sentence\|forbid\|embed\|def check" tools/entry.py | head -60; cat entries/fouke-2025/README.md | head -60; python3 - <<'E'
import json
s=json.load(open('schemas/record.schema.json')); 
def f(o,p=""):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=="properties": print(p,list(v)); 
            f(v,p+"/"+k)
f(s)
E
ls attempts | wc -l; grep -n "additionalProperties\|required" schemas/record.schema.json | head -30; grep -n '"findings"' -A70 schemas/record.schema.json | head -120
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "name", "type", "title", "description", "license", "notebooks", "related"],
  "properties": {
    "schema_version": {"const": 1},
    "name": {
      "description": "Unique across the registry, and the name of the entry's directory.",
      "type": "string",
      "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
      "maxLength": 100
    },
    "type": {"enum": ["orientation", "reproduction", "analysis"]},
    "title": {"type": "string", "minLength": 1, "maxLength": 300},
    "description": {"type": "string", "minLength": 1},
    "license": {"description": "SPDX identifier.", "type": "string"},
    "python": {"description": "The Python version the entry runs on, major.minor; its lock is compiled for it (tools/entry.py lock). Entries from before the field run on the version their lock names.", "type": "string", "pattern": "^3\\.[0-9]+$"},
[... 242 more lines not kept]
```

**Agent**

The schemas are clear. The notebook needs one figure, so I'll load the chart guidance before writing it.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/d0cefc4afca20b5085d032f6b5f90eb3/dataviz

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
cat > $TMPDIR/build.py <<'E'
import nbformat as nbf, yaml, sys, zlib
nb=nbf.v4.new_notebook(); nb.metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}}
C=[]
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s,*tags): 
    c=nbf.v4.new_code_cell(s.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    C.append(c)
claims=[c["id"] for c in yaml.safe_load(open("claims/mittag-2022.yaml"))["claims"]]
T=open(sys.argv[1]).read() if len(sys.argv)>1 else ""
txt={}
for part in T.split("@@")[1:]:
    k,v=part.split("\n",1); txt[k.strip()]=v.strip("\n")
rows="\n".join(f"| {c} | {'tested, on one infant' if c=='sec32-reliable-assr' else 'blocked: data missing'} |" for c in claims)
md(f"""# Reproducing Mittag et al. (2022) from OPENNEURO:ds004229

**Paper.** Mittag M, Larson E, Taulu S, Clarke M, Kuhl PK (2022). Reduced Theta Sampling in Infants at Risk for
Dyslexia across the Sensitive Period of Native Phoneme Learning. *Int. J. Environ. Res. Public Health* 19(3), 1180.
[doi:10.3390/ijerph19031180](https://doi.org/10.3390/ijerph19031180). The claims file was written from the version of
record (PMC8835181).

**Dataset.** [OPENNEURO:ds004229](https://openneuro.org/datasets/ds004229/versions/1.0.3), snapshot 1.0.3,
doi:10.18112/openneuro.ds004229.v1.0.3. The paper cites no version, and does not cite the dataset (its data statement
says the data are available on request), so the most recent snapshot is used. The four snapshots hold the same recording; 1.0.2 and 1.0.3 add the
calibration and cross-talk files, which this analysis needs. The `id` (checksum) of every file is printed below.

**What the dataset holds.** One recording of one infant with the paper's stimulus, and an empty-room recording. It has no
second infant, no risk group, no language scores and no parent data, so one claim of {len(claims)} can be tested, on one infant.

| Claim | Status |
|---|---|
{rows}
""")
code("""
import io
import json
import time
import warnings
import zlib

import amnoise as A   # first: it limits the linear algebra threads

import matplotlib.pyplot as plt
import mne
import numpy as np
import pandas as pd
from scipy.signal import find_peaks

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_colwidth", 110)
started = time.time()
SEED = zlib.crc32(b"mittag-2022/sec32-reliable-assr")
SEEDS = [SEED, SEED + 1000, SEED + 2000, SEED + 3000, SEED + 4000]
print("MNE-Python", mne.__version__, "; seed", SEED)
""")
md("## Data check\n\nThe files of the snapshot, then what each check of the metadata against the data shows.")
code("""
files = A.list_files()
print(files[["size", "id"]].to_string())
""","sanity")
code("""
files = A.list_files()
print(A.read_tsv(files.url["participants.tsv"]).to_string(index=False))
print("\\nFiles named sub-*:", sorted({p.split("/")[0] for p in files.index if p.startswith("sub-")}))
print("Tables in the snapshot:", [p for p in files.index if p.endswith(".tsv")])
words = ("risk", "control", "group", "cdi", "vocabulary", "gesture", "hollingshead", "ses_", "iq")
small = [p for p in files.index if p.endswith((".tsv", ".json", "README")) and "channels" not in p]
for p in small:
    text = A.read_bytes(files.url[p]).decode("utf-8-sig").lower().split("references")[0]
    print(f"{p}: words on group or behaviour:", [w for w in words if f'"{w}' in text or f"\\t{w}" in text])
print("\\nPaper, Methods 2.1: 53 infants (26 at risk, 27 control), 24 at 6 and 29 at 12 months.")
""","finding-one-infant")
code("""
files = A.list_files()
print(A.read_bytes(files.url["derivatives/freesurfer/README"]).decode())
for version in ("1.0.0", "1.0.1", "1.0.2", "1.0.3"):
    print(version, "files under derivatives/:", [p for p in A.list_files(version).index if p.startswith("derivatives/")])
""","finding-freesurfer-missing")
code("""
files = A.list_files()
print(A.read_tsv(files.url["participants.tsv"]).to_string(index=False))
print("Units of age:", json.loads(A.read_bytes(files.url["participants.json"]))["age"]["Units"])
print([l for l in A.read_bytes(files.url["README"]).decode().splitlines() if "infant subject" in l])
""","finding-age")
code("""
files = A.list_files()
events = A.read_tsv(files.url["sub-102/meg/sub-102_task-amnoise_events.tsv"])
interval = np.diff(events.onset)
print(len(events), "stimuli; codes", events.value.unique(), events.trial_type.unique())
print("Onset to onset: min %.2f, median %.2f, max %.2f s" % (interval.min(), np.median(interval), interval.max()))
print("Less the 6.6 s stimulus, the silence is %.2f to %.2f s" % (interval.min() - 6.6, interval.max() - 6.6))
print("Intervals within 7.6 to 7.8 s, as the Methods' 1 to 1.2 s of silence would give:", int(((interval >= 7.6) & (interval <= 7.8)).sum()))
""","finding-onset-interval")
md("""
The recording is streamed whole into memory (1.7 GB), because the MNE-Python reader needs a file-like object to be
preloaded. The checks after it compare the sidecar files with the values.
""")
code("""
raw = A.load_raw(files.url[A.MEG])
sidecar = json.loads(A.read_bytes(files.url["sub-102/meg/sub-102_task-amnoise_meg.json"]))
print("Sampling rate", raw.info["sfreq"], "Hz (sidecar", sidecar["SamplingFrequency"], "); duration %.1f s (sidecar %.1f)" % (
    raw.n_times / raw.info["sfreq"], sidecar["RecordingDuration"]))
print("Channels:", {t: raw.get_channel_types().count(t) for t in raw.get_channel_types(unique=True)})
print("Acquisition low-pass", round(raw.info["lowpass"], 1), "Hz; internal active shielding data:", raw.info["maxshield"])
points = [d["r"] for d in raw.info["dig"] if d["kind"] == 4]
print("Digitized head points:", len(points))
trigger = mne.find_events(raw, stim_channel="STI101", shortest_event=1)
onsets = trigger[trigger[:, 2] == 1, 0] - raw.first_samp
print("Onsets of code 1 on STI101:", len(onsets), "; equal to events.tsv samples:", np.array_equal(onsets, events["sample"]))
grad, mag = mne.pick_types(raw.info, meg="grad"), mne.pick_types(raw.info, meg="mag")
usable = raw.n_times // 9600 * 9600
for name, picks, limit, unit in (("grad", grad, 1e-13, "T/m"), ("mag", mag, 1e-15, "T")):
    lowest = min(np.ptp(raw._data[p, :usable].reshape(-1, 9600), axis=1).min() for p in picks)
    print(f"{name}: lowest peak-to-peak of any channel in any 8 s is {lowest:.1e} {unit}; the paper's flat limit is {limit:.0e}, so none is flat")
""","sanity")
code("""
def heartbeats(raw, channel="ECG063"):
    ecg = mne.filter.filter_data(raw.get_data(channel)[0], raw.info["sfreq"], 5, 35)
    ecg /= np.median(np.abs(ecg))
    return {sign: len(find_peaks(sign * ecg, distance=0.25 * raw.info["sfreq"], height=6)[0]) for sign in (1, -1)}

minutes = raw.times[-1] / 60
peaks = heartbeats(raw)
print("Peaks above 6 times the median amplitude (5 to 35 Hz), upward and downward:", peaks)
print("Per minute:", {k: round(v / minutes, 2) for k, v in peaks.items()}, "; an infant's heart beats about 100 to 150 times a minute")
""","finding-ecg")
md("""
### Preprocessing (Methods 2.6, paragraph 1)

tSSS with an 8 s window and correlation limit 0.95, movement compensation to the median head position, and two
magnetometer and two gradiometer cardiac projectors. The paper used MNE-Python 0.19.2 and MaxFilter; here MNE-Python does
all of it. The parameters and where each comes from are in `amnoise.py`.
""")
code("""
t0 = time.time()
calibration = A.read_calibration(files.url["sub-102/meg/sub-102_acq-calibration_meg.dat"])
crosstalk = A.read_crosstalk(files.url["sub-102/meg/sub-102_acq-crosstalk_meg.fif"])
positions = A.head_positions(raw)
print(f"{len(positions)} head positions; goodness of fit from {positions[:, 7].min():.4f}; coil error up to {positions[:, 8].max() * 1000:.1f} mm")
print("Head origin, range over the recording (x, y, z, mm):", np.ptp(positions[:, 4:7], axis=0).round(1) * 1000)
clean = A.maxwell(raw, positions, calibration, crosstalk)
del raw
projectors, beats = A.cardiac_projectors(clean)
print(f"Heartbeats found in the magnetometers: {len(beats)}, {len(beats) / minutes:.0f} per minute; median interval {np.median(np.diff(beats[:, 0])) / A.FS_SSS:.2f} s")
print("Projectors:", [(p["desc"], round(float(p["explained_var"]), 2)) for p in projectors])
clean.pick("meg")
unprojected, info, kept = A.epochs_array(clean, events.onset)
clean.del_proj()
clean.add_proj(projectors).apply_proj()
epochs, info, kept = A.epochs_array(clean, events.onset)
del clean
sets, kinds = A.sensor_sets(info)
noise = A.epoch_noise(epochs[:, kinds == "grad"])
print(f"{len(epochs)} epochs of {len(events)} stimuli; at least 60 were needed in the paper (Methods 2.1)")
print("Peak-to-peak of each epoch, 2 to 80 Hz, median gradiometer (fT/cm): min %.0f, median %.0f, max %.0f" % (noise.min(), np.median(noise), noise.max()))
print("Sensors:", {k: len(v) for k, v in sets.items()}, "; at the midline, in neither hemisphere:", 306 - len(sets["Left hemisphere"]) - len(sets["Right hemisphere"]))
print(f"{time.time() - t0:.0f} s")
""","sanity")
md("""
### Do the triggers mark the sound?

The files do not hold the sound. If the triggers mark the start of a 6.6 s sound, the temporal sensors respond after 0 s
and again after 6.6 s. The median over epochs (1 to 30 Hz) is compared with the median after changing the sign of half the epochs at random.
""")
code("""
from scipy.signal import butter, sosfiltfilt
sos = butter(3, [1, 30], "bandpass", fs=A.FS, output="sos")
rng = np.random.default_rng(SEED)
windows = {"-0.5 to 0": (-0.5, 0), "0.05 to 0.25": (0.05, 0.25), "0.25 to 0.5": (0.25, 0.5), "3 to 6": (3, 6), "6.4 to 6.6": (6.4, 6.6), "6.65 to 6.85": (6.65, 6.85), "7 to 7.5": (7, 7.5)}
rows = []
for side in ("Left", "Right"):
    index = np.array([i for i in sets[f"{side} temporal"] if kinds[i] == "grad"])
    x = sosfiltfilt(sos, epochs[:, index], axis=-1)
    curve = lambda signs: np.sqrt((np.median(x * signs[:, None, None], axis=0) ** 2).mean(0))
    real, null = curve(np.ones(len(x))), [curve(s) for s in A.sign_flips(len(x), 50, rng)]
    for name, (a, b) in windows.items():
        on = (A.TIMES >= a) & (A.TIMES < b)
        rows.append(dict(side=side, window_s=name, rms_fT_cm=real[on].mean(), flipped_95=np.quantile([n[on].mean() for n in null], .95)))
print(pd.DataFrame(rows).round(1).to_string(index=False))
""","sanity")
md(txt.get("check","(check)"))
md("""
## sec32-reliable-assr

> AM white noise ranging from 2 to 80 Hz evoked reliable ASSRs with high signal-to-noise ratio in all infants
> participating in this study. (Results 3.2)

The criterion gives two readings: (a) the TFR, z-scored against its baseline, is above zero along the modulation rate of the
stimulus at the 40 ms lag, in the temporal sensors; (b) the TFR correlates positively with the TFR of the stimulus.

**Assumption on the level.** The paper gives no level for reliable. An average of noise can also be above zero, so a reading
is taken to hold when its value is above zero and above the 95th percentile of the same measure on averages in which the sign
of a random half of the epochs is changed, which keeps the noise and cancels what is locked to the sound. The main result takes
all temporal sensors together, the average over all epochs (the paper describes no rejection of epochs) and the two baselines of
the criterion. This rule was fixed before the numbers below were computed, though after looking at the separate sensor groups
during development. Every other reading is shown.
""")
code("""
t0 = time.time()
temporal = np.concatenate([sets["Left temporal"], sets["Right temporal"]])
place = {int(s): i for i, s in enumerate(temporal)}
local = {"all temporal": np.arange(len(temporal)),
         "left temporal": np.array([place[s] for s in sets["Left temporal"]]),
         "right temporal": np.array([place[s] for s in sets["Right temporal"]]),
         "MEG2421": np.array([place[s] for s in sets["MEG2421"]])}
main = A.evoked_test(epochs[:, temporal], local, SEEDS)
main["holds"] = (main.value > 0) & (main.value > main.null_95)
own = main[main.seed == SEED].drop(columns="seed")
print("O1a: the TFR of the average over all 110 epochs; 200 sign-flipped averages, the claim's seed")
print(own.round(3).to_string(index=False))
print("\\nAll temporal sensors, over the five seeds:")
print(main[main.sensors == "all temporal"].groupby(["reading", "baseline"]).agg(value=("value", "first"),
      null_95_min=("null_95", "min"), null_95_max=("null_95", "max"), p_min=("p", "min"), p_max=("p", "max"), seeds_that_hold=("holds", "sum")).round(3).to_string())
print(f"{time.time() - t0:.0f} s")
""","claim:sec32-reliable-assr")
md("### The same by band, and by lag\n\nThe z-score along the sweep in each band, and how the correlation changes when the stimulus is moved in time. A response locked to the sweep would peak near the 40 ms lag.")
code("""
times = A.TIMES[::4]
stimulus = A.tfr(A.envelope(A.TIMES)[None])[0]
z = {k: A.zscore(A.tfr(epochs[:, temporal].mean(0)), times, w) for k, w in A.BASELINES.items()}
rows = []
for label in z:
    line, rate = A.ridge(z[label], times)
    for name, index in local.items():
        rows.append({"baseline": label, "sensors": name, **{b: line[index][:, (rate >= lo) & (rate <= hi)].mean() for b, (lo, hi) in A.BANDS.items()}})
print(pd.DataFrame(rows).round(2).to_string(index=False))
rows = []
for lag in (-1, -.5, -.2, -.1, 0, .04, .1, .2, .5, 1):
    f, on = A.band_mask(times, 4, 80, lag=lag)
    moved = A.tfr(A.envelope(A.TIMES - lag)[None])[0]
    r = A.correlation(z["-1 to 0 s"], moved, f, on)
    rows.append({"lag_s": lag, **{name: r[index].mean() for name, index in local.items()}})
print("\\nMean r with the stimulus TFR moved by a lag, baseline -1 to 0 s:")
print(pd.DataFrame(rows).round(3).to_string(index=False))
""","claim:sec32-reliable-assr")
md("""
### Variants

The cleanest 60 epochs (the paper's minimum), no cardiac projectors, amplitude in place of power, and wavelets 1 s long in
all. The claim's seed, all temporal sensors.
""")
code("""
t0 = time.time()
cleanest = np.sort(np.argsort(noise)[:60])
short = {"all temporal": local["all temporal"], "left temporal": local["left temporal"], "right temporal": local["right temporal"]}
variants = {
    "main": own[own.sensors.isin(list(short))],
    "cleanest 60 epochs": A.evoked_test(epochs[cleanest][:, temporal], short, [SEED]),
    "no cardiac projectors": A.evoked_test(unprojected[:, temporal], short, [SEED]),
    "amplitude, not power": A.evoked_test(epochs[:, temporal], short, [SEED], amplitude=True),
    "wavelets 1 s long in all": A.evoked_test(epochs[:, temporal], short, [SEED], sd=0.1)}
table = pd.concat([v.assign(variant=k) for k, v in variants.items()])
table["holds"] = (table.value > 0) & (table.value > table.null_95)
print(table[["variant", "reading", "baseline", "sensors", "value", "null_mean", "null_95", "p", "holds"]].round(3).to_string(index=False))
print("\\nHolds, of the", len(table[table.sensors == "all temporal"]), "tests on all temporal sensors:", int(table[table.sensors == "all temporal"].holds.sum()))
print("Value above zero:", int((table[table.sensors == "all temporal"].value > 0).sum()))
print(f"{time.time() - t0:.0f} s")
""","claim:sec32-reliable-assr")
md("""
### Single epochs (reading O1b)

The TFR of each epoch, then averaged. Sign changes do nothing to single-epoch power, so the reference here is the same measure with
the stimulus TFR moved by 1 to 5 s within the sweep, wrapping round.
""")
code("""
t0 = time.time()
coarse = A.TIMES[::8]
stim8 = A.tfr(A.envelope(A.TIMES)[None], step=8)[0]
f, on = A.band_mask(coarse, 4, 80)
rows = []
for chosen, which in (("all 110", np.arange(len(epochs))), ("cleanest 60", cleanest)):
    single = A.single_trial_power(epochs[which][:, temporal])
    for label, window in A.BASELINES.items():
        zs = A.zscore(single, coarse, window)
        line, rate = A.ridge(zs, coarse)
        r = A.correlation(zs, stim8, f, on)
        part, full = stim8[f][:, on], np.where(on)[0]
        moved = []
        for shift in np.arange(1, 5.01, .25):
            other = stim8.copy()
            other[np.ix_(f, on)] = np.roll(part, int(shift * A.FS / 8), axis=1)
            moved.append(A.correlation(zs, other, f, on))
        moved = np.array(moved)
        for name, index in local.items():
            rows.append(dict(epochs=chosen, baseline=label, sensors=name, z_along_sweep=line[index][:, rate >= 4].mean(),
                             r=r[index].mean(), r_moved_mean=moved[:, index].mean(), r_moved_max=moved[:, index].mean(1).max()))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print(f"{time.time() - t0:.0f} s")
""","claim:sec32-reliable-assr")
md("""
### Locking per hemisphere and band

The variance of the stimulus TFR explained by all sensors of a hemisphere, as the paper's locking measure is defined, for both
croppings (O3). With about 150 predictors it is far above zero for noise too, so it is shown beside sign-flipped averages (40, the claim's second
generator).
""")
code("""
t0 = time.time()
hemispheres = [sets["Left hemisphere"], sets["Right hemisphere"]]
r2, null = A.locking_null(epochs, hemispheres, 40, SEED + 1)
rows = []
for h, side in enumerate(("left", "right")):
    for b, band in enumerate(A.BANDS):
        for c, crop in enumerate(("whole sweep", "rate in band")):
            n = null[:, h, b, c]
            rows.append(dict(cropping=crop, hemisphere=side, band=band, r2=r2[h, b, c], r=np.sqrt(r2[h, b, c]), flipped_mean=n.mean(), flipped_95=np.quantile(n, .95), above=r2[h, b, c] > np.quantile(n, .95)))
table = pd.DataFrame(rows).sort_values(["cropping", "hemisphere"], ascending=[False, True], kind="stable")
print(table.round(3).to_string(index=False))
print("Above the 95th percentile:", table.groupby("cropping").above.sum().to_dict(), "of 12 each")
print(f"{time.time() - t0:.0f} s")
""","claim:sec32-reliable-assr")
md("""
### Would this analysis find a response?

A positive control: the stimulus modulation, delayed by 40 ms, is added to 13 right temporal gradiometers of the real epochs,
and the same test is run on those sensors.
""")
code("""
t0 = time.time()
index = np.array([i for i in sets["Right temporal"] if kinds[i] == "grad"][:13])
u = A.TIMES - A.LAG
wave = np.where((u >= A.AM_START) & (u < A.AM_START + A.AM_LENGTH), 2 * A.envelope(u) - 1, 0)
rows = []
for size in (0, 1, 2, 3, 5):
    test = A.evoked_test(epochs[:, index] + (size * wave).astype(np.float32), {"13 gradiometers": np.arange(13)}, [SEED])
    for r in test.itertuples():
        rows.append(dict(added_fT_cm=size, reading=r.reading, baseline=r.baseline, value=r.value, null_95=r.null_95, p=r.p))
print(pd.DataFrame(rows).round(3).to_string(index=False))
print(f"{time.time() - t0:.0f} s")
""","claim:sec32-reliable-assr")
code("""
maps = [("Stimulus envelope (as in Figure 2A)", stimulus / stimulus.max(), "Blues", (0, 1), "power, of its maximum"),
        ("Left temporal sensors, mean z", z["-1 to 0 s"][local["left temporal"]].mean(0), "RdBu_r", (-5, 5), "z against -1 to 0 s"),
        ("Right temporal sensors, mean z", z["-1 to 0 s"][local["right temporal"]].mean(0), "RdBu_r", (-5, 5), "z against -1 to 0 s"),
        ("MEG2421 (the sensor of Figure 2B), z", z["-1 to 0 s"][local["MEG2421"]].mean(0), "RdBu_r", (-5, 5), "z against -1 to 0 s")]
seen = (times >= -1) & (times <= 7.5)
fig, axes = plt.subplots(2, 2, figsize=(11, 7), sharex=True, sharey=True, constrained_layout=True)
sweep = np.array([A.AM_START, A.AM_START + A.AM_LENGTH])
for ax, (title, m, cmap, (lo, hi), unit) in zip(axes.flat, maps):
    im = ax.pcolormesh(times[seen], A.FREQS, m[:, seen], cmap=cmap, vmin=lo, vmax=hi, rasterized=True)
    ax.plot(sweep + A.LAG, A.modulation_rate(sweep), color="0.15", lw=1, ls="--")
    ax.set_title(title, fontsize=10, loc="left")
    fig.colorbar(im, ax=ax, label=unit)
    v = m[:, seen]
    print(f"{title}: {v.min():.2f} to {v.max():.2f}; {((v < lo) | (v > hi)).mean():.1%} of points outside the colour scale")
for ax in axes[1]:
    ax.set_xlabel("time from trigger (s)")
for ax in axes[:, 0]:
    ax.set_ylabel("frequency (Hz)")
fig.suptitle("Average over 110 epochs; the dashed line is the modulation rate at the 40 ms lag", fontsize=11)
plt.show()
""","claim:sec32-reliable-assr")
md(txt.get("result","(result)"))
md("""
## fig2c-auditory-cortex-maximum: blocked

The claim is about the average map over the paper's infants, and the dataset has one. The FreeSurfer files that its README describes
for source imaging are in no snapshot either. For this infant alone, and without deciding the claim, the sensor with the largest 3 to 5 Hz
correlation with the stimulus is shown here.
""")
code("""
full = A.zscore(A.tfr(epochs.mean(0)), times, A.BASELINES["-1 to 0 s"])
f, on = A.band_mask(times, 3, 5)
r = A.correlation(full, stimulus, f, on)
order = np.argsort(r)[::-1][:8]
print("Largest r at 3 to 5 Hz:", [(info["ch_names"][i], round(float(r[i]), 2), "temporal" if i in temporal else "not temporal") for i in order])
print("Mean r: temporal %.3f, other sensors %.3f" % (r[temporal].mean(), np.delete(r, temporal).mean()))
""")
md(txt.get("blocked","(blocked)"))
code("""
print(f"Notebook run time: {(time.time() - started) / 60:.1f} min")
""")
md(txt.get("summary","(summary)"))
nb.cells=C
for i,c in enumerate(C): c["id"]=f"{zlib.crc32((str(i)+c.source[:40]).encode()):08x}"
nbf.write(nb,"entries/mittag-2022/reproduce_mittag_2022.ipynb")
E
$TMPDIR/venv/bin/python -m ensurepip -q 2>/dev/null; uv pip install -q --python $TMPDIR/venv/bin/python pyyaml
$TMPDIR/venv/bin/python $TMPDIR/build.py
cat > $TMPDIR/exec.py <<'E'
import nbformat,sys,os
from nbclient import NotebookClient
nb=nbformat.read("reproduce_mittag_2022.ipynb",4)
try: NotebookClient(nb,timeout=1500,kernel_name="python3").execute()
except Exception as e: print("FAILED",str(e)[-2500:])
import base64
for i,c in enumerate(nb.cells):
    if c.cell_type=="code":
        print("#####",i,c.metadata.get("tags"))
        for o in c.outputs:
            if "text" in o: print(o["text"][:9000])
            if o.output_type=="display_data" and "image/png" in o.data: open(os.environ["TMPDIR"]+"/fig.png","wb").write(base64.b64decode(o.data["image/png"]))
E
cd entries/mittag-2022 && time PATH=$TMPDIR/venv/bin:$PATH $TMPDIR/venv/bin/python $TMPDIR/exec.py > $TMPDIR/out.txt; wc -c $TMPDIR/out.txt; tail -n +30 $TMPDIR/out.txt | head -c 28000
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	7m41.204s
user	24m14.816s
sys	1m2.458s
28904 /tmp/claude-1001/out.txt
participant_id  age  sex  hand
       sub-102 15.0  NaN   NaN
 sub-emptyroom  NaN  NaN   NaN

Files named sub-*: ['sub-102', 'sub-emptyroom']
Tables in the snapshot: ['participants.tsv', 'sub-102/meg/sub-102_task-amnoise_channels.tsv', 'sub-102/meg/sub-102_task-amnoise_events.tsv', 'sub-102/sub-102_scans.tsv', 'sub-emptyroom/ses-20000101/meg/sub-emptyroom_ses-20000101_task-noise_channels.tsv', 'sub-emptyroom/ses-20000101/sub-emptyroom_ses-20000101_scans.tsv']
README: words on group or behaviour: []

dataset_description.json: words on group or behaviour: []
derivatives/freesurfer/README: words on group or behaviour: []

participants.json: words on group or behaviour: []
participants.tsv: words on group or behaviour: []

[... 317 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  date -u; grep -c "^- id:" claims/mittag-2022.yaml; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
p=s["properties"]; print(s["required"],list(p)); print(json.dumps(p["findings"]["items"],indent=0)[:3500]); print(json.dumps(p["outcomes"]["items"]["properties"],indent=0)[:2500]); print(json.dumps(p["provenance"])[:1500])
E
curl -s -G "https://zenodo.org/api/records" --data-urlencode 'q=infants dyslexia MEG amplitude modulated noise' --data-urlencode size=5 | python3 -c "import json,sys;[print(h['doi'],h['metadata']['title']) for h in json.load(sys.stdin)['hits']['hits']]"
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,urllib.request
def g(q):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
    try: return json.load(urllib.request.urlopen(r))
    except urllib.error.HTTPError as e: return e.read().decode()[:400]
for q in ("infant MEG","dyslexia","amnoise"):
    print(q,str(g('{ search(q:"%s", first:10){ edges{ node{ id latestSnapshot{ description{ Name } } } } } }'%q))[:700])
E
curl -s "https://api.figshare.com/v2/articles/search" -H 'Content-Type: application/json' -d '{"search_for":"dyslexia infants MEG theta sampling","page_size":5}' | head -c 700
curl -s "https://api.osf.io/v2/nodes/?filter%5Btitle%5D=dyslexia%20infants" | head -c 500
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import re,os
p='entries/mittag-2022/amnoise.py'
s=open(p).read()
a=s.index("def tfr("); b=s.index("def modulation_rate(")
s=s[:a]+'''def tfr(x, sd=1 / (2 * np.pi), step=4):
    """Wavelet power of x (..., time) as (..., frequency, time), kept every step samples."""
    w = wavelets(sd)
    n = x.shape[-1]
    size = next_fast_len(n + w.shape[1] - 1)
    kernel = fft(w, size, axis=-1).astype(np.complex64)
    first = (w.shape[1] - 1) // 2   # the centre of the kernel, so that the output keeps the time of x
    flat = x.reshape(-1, n).astype(np.float32)
    rows = np.empty((len(flat), len(FREQS), len(range(0, n, step))), np.float32)
    for i, row in enumerate(flat):
        rows[i] = np.abs(ifft(fft(row, size)[None] * kernel, axis=-1)[:, first:first + n:step]) ** 2
    return rows.reshape(x.shape[:-1] + rows.shape[1:])


'''+s[b:]
s=s.replace("from scipy.signal import butter, detrend, fftconvolve, sosfiltfilt","from scipy.fft import fft, ifft, next_fast_len\nfrom scipy.signal import butter, detrend, sosfiltfilt")
s=s.replace("import urllib.request\nfrom concurrent","import urllib.request\nimport warnings\nfrom concurrent").replace("import fsspec\nimport mne","warnings.filterwarnings(\"ignore\", message=\"IProgress not found\")\n\nimport fsspec\nimport mne")
open(p,'w').write(s)
q=os.environ["TMPDIR"]+"/build.py"; t=open(q).read()
t=t.replace('md(txt.get("check","(check)"))','''md(txt.get("check","(check)"))
code("""
times = A.TIMES[::4]
print("A check of the time-frequency code, on signals whose content is known.")
for tone in (5, 10, 40, 75):
    p = A.tfr(np.sin(2 * np.pi * tone * A.TIMES)[None])[0][:, 150:400].mean(1)
    half = A.FREQS[p >= p.max() / 2]
    print(f"  tone at {tone} Hz: peak at {A.FREQS[p.argmax()]} Hz, half power from {half.min()} to {half.max()} Hz")
click = np.zeros(len(A.TIMES)); click[np.argmin(np.abs(A.TIMES - 3))] = 1
print("  click at 3 s: peak at", round(float(times[A.tfr(click[None])[0][60].argmax()]), 2), "s")
stimulus = A.tfr(A.envelope(A.TIMES)[None])[0]
for t in (1, 2, 3, 4, 5, 6):
    j = np.argmin(np.abs(times - t))
    print(f"  stimulus at {t} s: strongest at {A.FREQS[4:][stimulus[4:, j].argmax()]} Hz above 4 Hz; modulation rate {A.modulation_rate(t):.1f} Hz")
""","sanity")''')
t=t.replace(".round(1) * 1000)",".__mul__(1000).round(1))")
t=t.replace('''    print(f"{p}: words on group or behaviour:", [w for w in words if f'"{w}' in text or f"\\\\t{w}" in text])''','''    print(f"{p}: columns or keys on group or behaviour:", [w for w in words if f'"{w}' in text or f"\\\\t{w}" in text] or "none")''')
t=t.replace('small = [p for p in files.index if p.endswith((".tsv", ".json", "README")) and "channels" not in p]','small = [p for p in files.index if p.endswith((".tsv", ".json")) and "channels" not in p]')
t=t.replace("events.value.unique(), events.trial_type.unique()","events.value.unique().tolist(), events.trial_type.unique().tolist()")
t=t.replace("rng = np.random.default_rng(SEED)","rng = np.random.default_rng(SEED + 2)")
t=t.replace("flipped_95=np.quantile(n, .95), above","flipped_95=np.quantile(n, .95), p=(1 + (n >= r2[h, b, c]).sum()) / 41, above")
open(q,'w').write(t)
E
cat > $TMPDIR/tt.py <<'E'
import sys,time; sys.path.insert(0,"entries/mittag-2022")
import amnoise as A,numpy as np
from scipy.signal import fftconvolve
t=A.TIMES[::4]
for f in (5,10,40,75):
    p=A.tfr(np.sin(2*np.pi*f*A.TIMES)[None])[0][:,150:400].mean(1); print(f,A.FREQS[p.argmax()])
x=np.random.default_rng(0).standard_normal((2,len(A.TIMES))); w=A.wavelets()
ref=np.stack([[np.abs(np.convolve(r,k,"same"))[::4]**2 for k in w] for r in x]); print("vs direct",np.abs(ref/A.tfr(x)-1).max())
s=A.tfr(A.envelope(A.TIMES)[None])[0]; print([(q,A.FREQS[4:][s[4:,np.argmin(abs(t-q))].argmax()],round(float(A.modulation_rate(q)),1)) for q in (1,2,3,4,5,6)])
t0=time.time(); A.tfr(np.zeros((78,len(A.TIMES)))); print("78 sensors",time.time()-t0)
E
$TMPDIR/venv/bin/python $TMPDIR/tt.py
```

```
5 5.0
10 10.0
40 40.0
75 75.0
vs direct 0.00012571787239057386
[(1, np.float64(11.0), 11.1), (2, np.float64(24.0), 24.1), (3, np.float64(37.0), 37.1), (4, np.float64(50.0), 50.1), (5, np.float64(63.0), 63.1), (6, np.float64(76.5), 76.1)]
78 sensors 0.08542609214782715
```

**Agent calls Bash**

```bash
$TMPDIR/venv/bin/python $TMPDIR/build.py && cd entries/mittag-2022 && time PATH=$TMPDIR/venv/bin:$PATH $TMPDIR/venv/bin/python $TMPDIR/exec.py > $TMPDIR/out.txt 2>$TMPDIR/err.txt; cd ../..; sed -n '/^##### 12/,$p' $TMPDIR/out.txt | head -c 29000
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig.png"
}
```

```
real	6m37.409s
user	20m29.792s
sys	1m6.696s
##### 12 ['sanity']
1616 head positions; goodness of fit from 0.9972; coil error up to 2.8 mm
Head origin, range over the recording (x, y, z, mm): [32.6 40.1 29.7]

Heartbeats found in the magnetometers: 1359, 76 per minute; median interval 0.81 s
Projectors: [('ECG-planar--0.200-0.400-PCA-01', 0.6), ('ECG-planar--0.200-0.400-PCA-02', 0.33), ('ECG-axial--0.200-0.400-PCA-01', 0.63), ('ECG-axial--0.200-0.400-PCA-02', 0.31)]

110 epochs of 110 stimuli; at least 60 were needed in the paper (Methods 2.1)
Peak-to-peak of each epoch, 2 to 80 Hz, median gradiometer (fT/cm): min 203, median 229, max 579
Sensors: {'MEG2421': 1, 'Left temporal': 39, 'Left hemisphere': 144, 'Right temporal': 39, 'Right hemisphere': 156} ; at the midline, in neither hemisphere: 6
181 s

##### 14 ['sanity']
 side     window_s  rms_fT_cm  flipped_95
 Left    -0.5 to 0        5.0         5.9
 Left 0.05 to 0.25        7.1         5.8
 Left  0.25 to 0.5       12.2         6.0
[... 232 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
sed -i 's/for size in (0, 1, 2, 3, 5):/for size in (0, 0.1, 0.2, 0.5, 1):/' $TMPDIR/build.py
sed -i 's/This rule was fixed before the numbers below were computed, though after looking at the separate sensor groups\r\?$/This rule was fixed before the numbers below were computed, during development on a faulty version of the/; s/^during development\. Every other reading is shown\./time-frequency code (now corrected and checked above), and was not changed after. Every other reading is shown./' $TMPDIR/build.py
grep -n "This rule was fixed" -A2 $TMPDIR/build.py
cat > $TMPDIR/text.md <<'E'
@@check
In the left temporal gradiometers the response is above the sign-flipped reference from 0.05 to 0.5 s after the trigger, near the reference from 3 to
6.6 s, and above it again from 6.65 to 6.85 s. In the right ones it is smaller, with the same rise after 0 and after 6.6 s. The
triggers are consistent with the start of a 6.6 s sound, as Methods 2.4 describes it. Where the 300 ms of unmodulated noise ends cannot be read from this.

Other checks: the sampling rate and duration agree with the sidecar, the event table agrees with the trigger channel, no
channel is flat by the paper's limits, and there are 159 head points where the paper says about 100. The heartbeat rate found in the
magnetometers (printed above) is below what is usual for an infant, so the cardiac projectors may rest partly on missed or
false beats; the variant without them is shown below.
@@result
**Result: reproduced in the one infant of the dataset, on an assumption about what counts as reliable.** Over all temporal sensors the
average response is above its baseline along the modulation rate (mean z of 10.9 or 1.87, by baseline) and correlates positively with the stimulus
TFR (r of 0.036 or 0.065). All four values are above the 95th percentile of sign-flipped averages, under all five seeds, and so
are all 20 tests of the main analysis and the variants on all temporal sensors. The correlation is largest at the 40 ms
lag the paper uses, and falls to near zero when the stimulus is moved by 0.5 s. At MEG2421, the paper's example sensor, three of the four values
hold and r with the -0.2 to 0 s baseline does not.

Being above zero is not enough by itself: z along the sweep is above zero in every sign-flipped average too (all temporal sensors).

Not every reading agrees. With the TFR taken of single epochs (O1b), both measures are positive over all 110 epochs, with r above the
largest value for a moved stimulus, but over the cleanest 60 epochs r is slightly negative with both baselines and z is about zero with the longer one. The average over
epochs is adopted because the claim is about an evoked, steady-state response, which that average isolates.

"High signal-to-noise ratio" is not settled, as the paper gives no level for it. The correlation is small.

The paper's locking measure, all sensors of a hemisphere together, separates this infant's response from noise only in some bands:
5 of 12 values are above the 95th percentile with the whole sweep and 3 of 12 with the times cropped. At theta it is 0.96 and 0.98 for the recording and 0.94
and 0.96 for sign-flipped averages (whole sweep), so nearly all of its value there comes from the number of sensors.

One infant cannot show that the response is reliable in all infants, and the dataset does not say whether this infant is in the paper's final sample.
@@blocked
This one map does not bear on the claim: the largest values are in temporal and in other sensors, with a higher mean over the temporal ones.

## The other claims: blocked, data missing

Every other claim compares groups of infants, correlates locking with later language scores, or describes the parents. The dataset
has one infant with no group and no scores (cell `finding-one-infant`). The paper says its data are available on request, and
searches of Zenodo, figshare and OSF, made while preparing and not run here, found no other deposit.
@@summary
## Summary

| Claims | Outcome |
|---|---|
| sec32-reliable-assr | Reproduced, in one infant, resting on an assumption |
| The other 20 | Blocked: data missing |

**How the analysis differs from the paper's.** One infant in place of 53. MNE-Python in its current version does the movement
compensation that the paper did in MaxFilter. The files' calibration and cross-talk corrections are applied. The stimulus TFR is made from the description
in Methods 2.4, as the sound is not in the files. The level for a reliable response, and the average over epochs, are assumptions.

**What was found about the dataset.** It holds one infant of the paper's 53, without age group, risk group or scores. The FreeSurfer files its README
describes are missing. The infant's age is given as 15 years. The silence between stimuli is 2.0 to 4.0 s, where the paper says 1 to 1.2 s. The ECG channel
holds no heartbeats.
E
sed -i 's/\*\*How the analysis differs from the paper.s\.\*\*/How the analysis differs from the paper'"'"'s:/; s/\*\*What was found about the dataset\.\*\*/What was found about the dataset:/' $TMPDIR/text.md
$TMPDIR/venv/bin/python $TMPDIR/build.py $TMPDIR/text.md
cd entries/mittag-2022
cat > requirements.in <<'E'
aiohttp
fsspec
ipykernel
matplotlib
mne
numpy
pandas
requests
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: mittag-2022
type: reproduction
title: Steady-state responses to amplitude-modulated noise in one infant (Mittag et al. 2022)
description: Tests what can be tested of Mittag, Larson, Taulu, Clarke and Kuhl (2022) on
  OPENNEURO:ds004229, which holds the MEG recording of one infant of the study. It measures the
  auditory steady-state response to white noise modulated at 2 to 80 Hz, against its baseline and
  against sign-flipped averages. The group comparison and the language correlations need data that
  are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_mittag_2022.ipynb
  title: Reproducing Mittag et al. (2022) from OPENNEURO:ds004229
  runtime_minutes: 8
helpers:
- amnoise.py
related:
- id: openneuro:ds004229/1.0.3
  relation: uses_data
- id: doi:10.3390/ijerph19031180
  relation: reproduces
E
cat > README.md <<'E'
# Mittag, Larson, Taulu, Clarke & Kuhl (2022) from OPENNEURO:ds004229

Tests the findings of [Mittag et al. (2022)](https://doi.org/10.3390/ijerph19031180) that can be tested on
[OPENNEURO:ds004229](https://openneuro.org/datasets/ds004229/versions/1.0.3), snapshot 1.0.3. The dataset holds the MEG
recording of one infant hearing the paper's stimulus, white noise modulated at a rate rising from 2 to 80 Hz.

| Claim | Outcome |
|---|---|
| The noise evokes a reliable steady-state response in every infant | Reproduced in the one infant there is, on an assumption about the level |
| The other 20 claims (group difference at theta, cortical maps, language correlations, parents' scores, matching) | Blocked: data missing |

The paper gives no measure of a reliable response. Here the response has to exceed the 95th percentile of averages in which the
sign of half the epochs is changed at random.

Checks made on the data: sampling rate and duration against the sidecar, events against the trigger channel, flat channels
against the paper's limits, the response to the start and end of the sound against the triggers, and the time-frequency code
against signals of known content.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/mittag-2022-01.yaml`](../../attempts/mittag-2022-01.yaml).

- `reproduce_mittag_2022.ipynb`: the analysis. It takes about eight minutes and streams the 1.7 GB recording into memory (about
  8 GB at its peak).
- `amnoise.py`: loading the recording, tSSS with movement compensation in parallel pieces, the wavelet transform and the
  locking measures.
E
cd ../..; sed -n '/^def cardiac/,/^def /p' entries/mittag-2022/amnoise.py | head -4
date -u; python tools/entry.py lock entries/mittag-2022 2>&1 | tail -5; time python tools/entry.py all entries/mittag-2022 2>&1 | tail -30
```

```
211:the criterion. This rule was fixed before the numbers below were computed, during development on a faulty version of the
212-time-frequency code (now corrected and checked above), and was not changed after. Every other reading is shown.
213-""")
def cardiac_projectors(raw):
    """Two magnetometer and two gradiometer projectors on the average heartbeat (Methods 2.6).

    The heartbeats are found in the magnetometers, as the ECG channel holds none."""
Sat Dec 26 11:09:13 UTC 2026
wrote mittag-2022/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-mittag-2022 in executed/mittag-2022/.venv/share/jupyter/kernels/registry-mittag-2022
0 error(s)
pass  reproduce_mittag_2022.ipynb  (411 s)

real	7m3.741s
user	21m13.244s
sys	1m5.947s
```

**Agent**

The clean run passes in 411 seconds. I'll check the executed numbers against the text.

**Agent calls Bash**

```bash
ls executed/mittag-2022; git status --short | head; python3 - <<'E'
import json
nb=json.load(open('executed/mittag-2022/reproduce_mittag_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs']); tags=c['metadata'].get('tags')
    if i==3: continue
    if i==22: t=t[-300:]+'\n'+'\n'.join(l for l in t.splitlines() if 'all temporal' in l and 'claim' not in l and 'main' not in l)[:0]
    if i in(4,5,6): t=t[:900]
    print('####',i,tags); print(t[:3800])
E
```

```
reproduce_mittag_2022.ipynb
result.json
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
#### 1 None
MNE-Python 1.13.2 ; seed 2056386603

#### 4 ['finding-one-infant']
participant_id  age  sex  hand
       sub-102 15.0  NaN   NaN
 sub-emptyroom  NaN  NaN   NaN

[... 235 more lines not kept]
```

**Agent**

The numbers match the text, so the notebook needs no edits. Next is the attempt record.

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
claims=[c["id"] for c in yaml.safe_load(open("claims/mittag-2022.yaml"))["claims"]]
where=" The paper says the data are available on request from a University of Washington server. Searches of Zenodo, figshare and OSF on 2026-12-26 found no public deposit."
grp="Needs locking values of at-risk and control infants. The dataset has one infant, and does not say which group."
cdi="Needs theta locking and later CDI scores of a group of infants. The dataset has one infant and no CDI score."
B={
"fig2c-auditory-cortex-maximum":"The claim is about the average map over infants, and the dataset has one infant. The FreeSurfer files that its README describes for source imaging are in no snapshot, and the paper's 14-month template MRI is not in the dataset. For this infant, without deciding the claim, the sensors with the largest 3 to 5 Hz correlation with the stimulus are both temporal and not (3 of the top 8 temporal), with a mean r of 0.290 over temporal and 0.176 over other sensors.",
"fig3-theta-reduced-at-risk":grp+" The notebook gives this infant's locking per hemisphere and band. At theta it is r2 of 0.956 (left) and 0.976 (right), against means of 0.944 and 0.956 for sign-flipped averages.",
"disc41-theta-reduced-at-both-ages":grp+" It does not give the infant's age group either.",
"table2-alpha-beta-no-group-difference":grp,"table2-gamma-no-group-difference":grp,
"disc41-no-hemisphere-effect":"The claim is judged on the hemisphere term of the model over all infants of both groups. One infant, of unknown group, gives one value per hemisphere and band.",
"disc43-gesture-means-similar":"Needs the CDI gesture scores of both groups. The dataset has no CDI score.",
"table1-parents-with-dyslexia-poorer":"The dataset has no data on the parents.",
"table1-parents-matched":"The dataset has no data on the parents.",
"methods-infant-groups-matched":"Needs the age, sex and socioeconomic index of all infants. The dataset has one infant, with no sex or index and an age of 15 years that cannot be right."}
O=[]
for c in claims:
    if c=="sec32-reliable-assr":
        O.append(dict(claim=c,outcome="reproduced",assumed=True,notebook="reproduce_mittag_2022.ipynb",output="claim:"+c,
        notes="Tested on the one infant in the dataset, so it says nothing about the other 52. A reading is taken to hold when its value is above zero and above the 95th percentile of 200 averages with the sign of half the epochs changed. In the average of 110 epochs over all 78 temporal sensors, z along the modulation rate (4 to 80 Hz, 40 ms lag) is 10.91 with the -0.2 to 0 s baseline (95th percentile 7.18) and 1.87 with -1 to 0 s (0.95), and r with the stimulus TFR is 0.036 (0.017) and 0.065 (0.024). All four hold under all five seeds, with p of 0.005; the values do not depend on the seed, and the 95th percentiles range over 7.18 to 7.67, 0.91 to 0.98, 0.016 to 0.018 and 0.023 to 0.026. They hold in 20 of 20 tests on all temporal sensors, which cover the main analysis, the cleanest 60 epochs, no cardiac projectors, amplitude in place of power, and wavelets 1 s long in all. The mean r is largest at the 40 ms lag (0.068) and 0.002 at 0.5 s. At MEG2421, the sensor of Figure 2B, three of four hold (r with the short baseline is 0.016, p of 0.41). z above zero alone does not separate a response from noise, as it is above zero in every sign-flipped average. The single-epoch reading (O1b) does not fully agree. Over all 110 epochs z and r are positive and r is above that of any moved stimulus, but over the cleanest 60 epochs r is -0.006 and -0.008 and z is -0.04 with the longer baseline. The locking of all sensors of a hemisphere is above the 95th percentile of 40 sign-flipped averages in 5 of 12 hemisphere and band pairs with the whole sweep and 3 of 12 with cropped times. High signal-to-noise ratio is not settled, as the paper gives no level. Question for the paper's authors. How was a reliable response judged in each infant, and was the TFR taken of the average or of single epochs?",
        deviations=[
        "One infant of 53. The dataset does not say whether this infant is in the final sample.",
        "Assumption. The level that counts as reliable is the 95th percentile of sign-flipped averages, over all temporal sensors. The paper gives no level (Results 3.2, paragraph 1), and an average of noise can also be above zero, so a reference for noise is the least that reliable can mean. The rule was fixed during development on a faulty version of the time-frequency code and not changed after that code was corrected.",
        "Assumption. The TFR is taken of the average over epochs (O1a), as the claim is about an evoked steady-state response (Results 3.2). The TFR of single epochs is shown, and gives a different answer on the cleanest 60 epochs.",
        "Assumption. The fixed duration of 1 s of the wavelets (Methods 2.6, paragraph 4) is read as cycles divided by frequency, a standard deviation of 0.159 s. Wavelets 1 s long in all give the same outcome.",
        "Assumption. The stimulus envelope is made from Methods 2.4 as a full-depth sinusoid that starts at its maximum, as the sound is not in the dataset and the paper gives neither depth nor phase.",
        "Assumption. Temporal sensors beyond MEG2421 are the left and right temporal Vectorview selections of MNE-Python.",
        "The baselines are -0.2 to 0 s (Methods 2.6, paragraph 3, given there for the noise covariance) and -1 to 0 s. The silence before a stimulus is at least 2.03 s here, and the second window is the shortest silence the paper states (Methods 2.4).",
        "z and r are taken from 4 Hz up, as the paper leaves out 2 to 3 Hz (Methods 2.6, paragraph 4).",
        "tSSS and movement compensation are both done in MNE-Python 1.13.2, where the paper used version 0.19.2 and MaxFilter. The calibration and cross-talk files of the dataset are applied, which the paper does not mention.",
        "The ECG channel holds no heartbeats, so the cardiac projectors are computed from beats found in the magnetometers, at 76 per minute, which is low for an infant. The outcome is the same without them.",
        "No epoch is rejected, as the paper describes no rejection. The cleanest 60 epochs, the paper's minimum (Methods 2.1), are a variant.",
        "Head position coil signals and the 60 Hz line are removed by regression, and data are resampled to 400 and then 200 Hz, before the wavelets (standard choices, as nothing above 80 Hz is analysed)."]))
    else:
        O.append(dict(claim=c,outcome="blocked",blocked_by="data_missing",notes=B.get(c,cdi)+where))
nb=dict(notebook="reproduce_mittag_2022.ipynb"); allv=["1.0.0","1.0.1","1.0.2","1.0.3"]
F=[
dict(kind="data_missing",severity="major",versions=allv,statement="The dataset holds the recording of one infant of the 53 in the paper's final sample, without the infant's risk group or age group. It has no other infant, no CDI score, no socioeconomic index and no parent data, so 20 of the paper's 21 claims cannot be tested. The README says that it holds a single infant.",output="finding-one-infant",**nb),
dict(kind="data_missing",severity="major",versions=allv,statement="The README in derivatives/freesurfer describes FreeSurfer files for source imaging, but no snapshot holds any. No head to MRI transformation is in the dataset either. The README names a 6-month template (ANTS6-0Months3T), where the paper used the MRI of a 14-month-old.",output="finding-freesurfer-missing",**nb),
dict(kind="metadata_error",severity="minor",versions=allv,statement="participants.tsv gives the infant's age as 15, in years by participants.json, where the README says the subject is an infant and the paper's infants were 6 or 12 months old. The real age group is not given anywhere in the dataset.",output="finding-age",**nb),
dict(kind="other",about="data",severity="minor",versions=allv,statement="Stimuli start 8.63 to 10.62 s apart, which leaves 2.03 to 4.02 s of silence after a 6.6 s stimulus. The paper gives 1 to 1.2 s (Methods 2.4). None of the 109 intervals fits the paper's value.",output="finding-onset-interval",**nb),
dict(kind="metadata_error",severity="minor",statement="The channel typed as ECG (ECG063) holds no heartbeats. In 17.8 minutes it has 8 upward and 5 downward peaks above 6 times its median amplitude. Heartbeats have to be found in the MEG sensors.",output="finding-ecg",**nb),
dict(kind="methods_unavailable",statement="The paper says that every infant had a reliable response with high signal-to-noise ratio (Results 3.2) and that three infants were excluded for lack of a reliable dipole signal (Methods 2.1), but gives no measure or level for either. Question for the authors. How was reliability judged, and was the TFR taken of the average over epochs or of single epochs?"),
dict(kind="methods_unavailable",statement="The locking measure is not fixed by the Methods, and no code is linked. Open are the sensor types used, the baseline of the z-score, whether times are cropped with the band, and whether the value is r or r2. In this infant, the variance of the stimulus TFR explained at theta by all sensors of a hemisphere is 0.96 (left) and 0.98 (right), while sign-flipped averages give 0.94 and 0.96, so nearly all of it comes from the number of sensors. Question for the authors. How was the number of sensors accounted for, and which of these choices were made?"),
dict(kind="paper_inconsistency",statement="Methods 2.1 gives 48 infants at 12 months less 17 excluded, which is 31, but a final 12-month sample of 29. The difference is not explained."),
]
R=dict(schema_version=3,id="mittag-2022-01",datasets=[dict(archive="openneuro",id="ds004229",version="1.0.3",doi="10.18112/openneuro.ds004229.v1.0.3",relation="primary")],paper="doi:10.3390/ijerph19031180",date="2026-12-26",entry="mittag-2022",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51931402832")),outcomes=O,findings=F)
class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
D.ignore_aliases=lambda *a:True
s=yaml.dump(R,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace("date: '2026-12-26'","date: 2026-12-26")
open("attempts/mittag-2022-01.yaml","w").write(s)
E
python $TMPDIR/rec.py; python tools/entry.py check entries/mittag-2022; time python tools/entry.py all entries/mittag-2022 2>&1 | tail -4; python tools/entry.py handover entries/mittag-2022; ls -R executed/mittag-2022 | head -20
grep -nE "—|\brather\b" entries/mittag-2022/* attempts/mittag-2022-01.yaml | grep -v lock; ls questions/mittag-2022.yaml 2>&1; git status --short entries attempts executed claims questions; date -u; rm -rf $TMPDIR/venv $TMPDIR/v1.6.1 $TMPDIR/v1.8.0 $TMPDIR/*.np[yz]
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected in `rm -rf $TMPDIR/venv $TMPDIR/v1.6.1 $TMPDIR/v1.8.0 $TMPDIR/*.np[yz]`. The target '$TMPDIR/*.np[yz]' is a shell variable expansion: when $TMPDIR is unset or empty it becomes `/`, `/*` or a top-level path. This requires explicit approval and cannot be auto-allowed by permission rules.

This check does not fire on a target that cannot expand to the filesystem root: use a literal absolute path: $TMPDIR is normally set, so a guard on it would not stop this rm. Dangerous rm operation on possibly-empty variable path: $TMPDIR/*.np[yz] in `rm -rf $TMPDIR/venv $TMPDIR/v1.6.1 $TMPDIR/v1.8.0 $TMPDIR/*.np[yz]` (use a literal path: $TMPDIR is normally set, so a guard would not stop this)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/rec.py",
 "content": "import yaml\nclaims=[c[\"id\"] for c in yaml.safe_load(open(\"claims/mittag-2022.yaml\"))[\"claims\"]]\nwhere=\" The paper says the data are available on request from a University of Washington server. Searches of Zenodo, figshare and OSF on 2026-12-26 found no public deposit.\"\ngrp=\"Needs locking values of at-risk and control infants. The dataset has one infant, and does not say which group.\"\ncdi=\"Needs theta locking and later CDI scores of a group of infants. The dataset has one infant and no CDI score.\"\nB={\n\"fig2c-auditory-cortex-maximum\":\"The claim is about the average map over infants, and the dataset has one infant. The FreeSurfer files that its README describes for source imaging are in no snapshot, and the paper's 14-month template MRI is not in the dataset. For this infant, without deciding the claim, the sensors with the largest 3 to 5 Hz correlation with the stimulus are both temporal and not (3 of the top 8 temporal), with a mean r of 0.290 over temporal and 0.176 over other sensors.\",\n\"fig3-theta-reduced-at-risk\":grp+\" The notebook gives this infant's locking per hemisphere and band. At theta it is r2 of 0.956 (left) and 0.976 (right), against means of 0.944 and 0.956 for sign-flipped averages.\",\n\"disc41-theta-reduced-at-both-ages\":grp+\" It does not give the infant's age group either.\",\n\"table2-alpha-beta-no-group-difference\":grp,\n\"table2-gamma-no-group-difference\":grp,\n\"disc41-no-hemisphere-effect\":\"The claim is judged on the hemisphere term of the model over all infants of both groups. One infant, of unknown group, gives one value per hemisphere and band.\",\n\"disc43-gesture-means-similar\":\"Needs the CDI gesture scores of both groups. The dataset has no CDI score.\",\n\"table1-parents-with-dyslexia-poorer\":\"The dataset has no data on the parents.\",\n\"table1-parents-matched\":\"The dataset has no data on the parents.\",\n\"methods-infant-groups-matched\":\"Needs the age, sex and socioeconomic index of all infants. The dataset has one infant, with no sex or index and an age of 15 years that cannot be right.\",\n}\nNOTES=(\"Tested on the one infant in the dataset, so it says nothing about the other 52. A reading is taken to hold when its value is above zero and above the 95th percentile of 200 averages with the sign of half the epochs changed. \"\n\"In the average of 110 epochs over all 78 temporal sensors, z along the modulation rate (4 to 80 Hz, 40 ms lag) is 10.91 with the -0.2 to 0 s baseline (95th percentile 7.18) and 1.87 with -1 to 0 s (0.95), and r with the stimulus TFR is 0.036 (0.017) and 0.065 (0.024). \"\n\"All four hold under all five seeds, with p of 0.005; the values do not depend on the seed, and the 95th percentiles range over 7.18 to 7.67, 0.91 to 0.98, 0.016 to 0.018 and 0.023 to 0.026. \"\n\"They hold in 20 of 20 tests on all temporal sensors, which cover the main analysis, the cleanest 60 epochs, no cardiac projectors, amplitude in place of power, and wavelets 1 s long in all. \"\n\"The mean r is largest at the 40 ms lag (0.068) and 0.002 at 0.5 s. At MEG2421, the sensor of Figure 2B, three of four hold (r with the short baseline is 0.016, p of 0.41). \"\n\"z above zero alone does not separate a response from noise, as it is above zero in every sign-flipped average. \"\n\"The single-epoch reading (O1b) does not fully agree. Over all 110 epochs z and r are positive and r is above that of any moved stimulus, but over the cleanest 60 epochs r is -0.006 and -0.008 and z is -0.04 with the longer baseline. \"\n\"The locking of all sensors of a hemisphere is above the 95th percentile of 40 sign-flipped averages in 5 of 12 hemisphere and band pairs with the whole sweep and 3 of 12 with cropped times. \"\n\"High signal-to-noise ratio is not settled, as the paper gives no level. \"\n\"Question for the paper's authors. How was a reliable response judged in each infant, and was the TFR taken of the average or of single epochs?\")\nDEV=[\n\"One infant of 53. The dataset does not say whether this infant is in the final sample.\",\n\"Assumption. The level that counts as reliable is the 95th percentile of sign-flipped averages, over all temporal sensors. The paper gives no level (Results 3.2, paragraph 1), and an average of noise can also be above zero, so a reference for noise is the least that reliable can mean. The rule was fixed during development on a faulty version of the time-frequency code and not changed after that code was corrected.\",\n\"Assumption. The TFR is taken of the average over epochs (O1a), as the claim is about an evoked steady-state response (Results 3.2). The TFR of single epochs is shown, and gives a different answer on the cleanest 60 epochs.\",\n\"Assumption. The fixed duration of 1 s of the wavelets (Methods 2.6, paragraph 4) is read as cycles divided by frequency, a standard deviation of 0.159 s. Wavelets 1 s long in all give the same outcome.\",\n\"Assumption. The stimulus envelope is made from Methods 2.4 as a full-depth sinusoid that starts at its maximum, as the sound is not in the dataset and the paper gives neither depth nor phase.\",\n\"Assumption. Temporal sensors beyond MEG2421 are the left and right temporal Vectorview selections of MNE-Python.\",\n\"The baselines are -0.2 to 0 s (Methods 2.6, paragraph 3, given there for the noise covariance) and -1 to 0 s. The silence before a stimulus is at least 2.03 s here, and the second window is the shortest silence the paper states (Methods 2.4).\",\n\"z and r are taken from 4 Hz up, as the paper leaves out 2 to 3 Hz (Methods 2.6, paragraph 4).\",\n\"tSSS and movement compensation are both done in MNE-Python 1.13.2, where the paper used version 0.19.2 and MaxFilter. The calibration and cross-talk files of the dataset are applied, which the paper does not mention.\",\n\"The ECG channel holds no heartbeats, so the cardiac projectors are computed from beats found in the magnetometers, at 76 per minute, which is low for an infant. The outcome is the same without them.\",\n\"No epoch is rejected, as the paper describes no rejection. The cleanest 60 epochs, the paper's minimum (Methods 2.1), are a variant.\",\n\"Head position coil signals and the 60 Hz line are removed by regression, and data are resampled to 400 and then 200 Hz, before the wavelets (standard choices, as nothing above 80 Hz is analysed).\",\n]\nNB=\"reproduce_mittag_2022.ipynb\"\nO=[]\nfor c in claims:\n    if c==\"sec32-reliable-assr\":\n        O.append(dict(claim=c,outcome=\"reproduced\",assumed=True,notebook=NB,output=\"claim:\"+c,notes=NOTES,deviations=DEV))\n    else:\n        O.append(dict(claim=c,outcome=\"blocked\",blocked_by=\"data_missing\",notes=B.get(c,cdi)+where))\nallv=[\"1.0.0\",\"1.0.1\",\"1.0.2\",\"1.0.3\"]\nF=[\ndict(kind=\"data_missing\",severity=\"major\",versions=allv,statement=\"The dataset holds the recording of one infant, where the paper's final sample has 53, without the infant's risk group or age group. It has no other infant, no CDI score, no socioeconomic index and no parent data, so 20 of the paper's 21 claims cannot be tested. The README says that it holds a single infant.\",notebook=NB,output=\"finding-one-infant\"),\ndict(kind=\"data_missing\",severity=\"major\",versions=allv,statement=\"The README in derivatives/freesurfer describes FreeSurfer files for source imaging, but no snapshot holds any. The README names a 6-month template (ANTS6-0Months3T), where the paper used the MRI of a 14-month-old.\",notebook=NB,output=\"finding-freesurfer-missing\"),\ndict(kind=\"metadata_error\",severity=\"minor\",versions=allv,statement=\"participants.tsv gives the infant's age as 15, in years by participants.json, where the README says the subject is an infant and the paper's infants were 6 or 12 months old. The real age group is not given anywhere in the dataset.\",notebook=NB,output=\"finding-age\"),\ndict(kind=\"other\",about=\"data\",severity=\"minor\",versions=allv,statement=\"Stimuli start 8.63 to 10.62 s apart, which leaves 2.03 to 4.02 s of silence after a 6.6 s stimulus. The paper gives 1 to 1.2 s (Methods 2.4). None of the 109 intervals fits the paper's value.\",notebook=NB,output=\"finding-onset-interval\"),\ndict(kind=\"metadata_error\",severity=\"minor\",versions=allv,statement=\"The channel typed as ECG (ECG063) holds no heartbeats. In 17.8 minutes it has 8 upward and 5 downward peaks above 6 times its median amplitude. Heartbeats have to be found in the MEG sensors.\",notebook=NB,output=\"finding-ecg\"),\ndict(kind=\"methods_unavailable\",statement=\"The paper says that every infant had a reliable response with high signal-to-noise ratio (Results 3.2) and that three infants were excluded for lack of a reliable dipole signal (Methods 2.1), but gives no measure or level for either. Question for the authors. How was reliability judged, and was the TFR taken of the average over epochs or of single epochs?\"),\ndict(kind=\"methods_unavailable\",statement=\"The locking measure is not fixed by the Methods, and no code is linked. Open are the sensor types used, the baseline of the z-score, whether times are cropped with the band, and whether the value is r or r2. In this infant, the variance of the stimulus TFR explained at theta by all sensors of a hemisphere is 0.96 (left) and 0.98 (right), while sign-flipped averages give 0.94 and 0.96, so nearly all of it comes from the number of sensors. Question for the authors. How was the number of sensors accounted for, and which of these choices were made?\"),\ndict(kind=\"paper_inconsistency\",statement=\"Methods 2.1 gives 48 infants at 12 months less 17 excluded, which is 31, but a final 12-month sample of 29. The difference is not explained.\"),\n]\nR=dict(schema_version=3,id=\"mittag-2022-01\",\n datasets=[dict(archive=\"openneuro\",id=\"ds004229\",version=\"1.0.3\",doi=\"10.18112/openneuro.ds004229.v1.0.3\",relation=\"primary\")],\n paper=\"doi:10.3390/ijerph19031180\",date=\"2026-12-26\",entry=\"mittag-2022\",\n provenance=dict(kind=\"agent\",accountable=dict(name=\"CatalystNeuro\"),\n  agent=dict(harness=\"Claude Code\",model=\"claude-opus-5-6\",protocol=\"pilot-20\"),\n  runner=dict(platform=\"GitHub Actions\",url=\"https://github.com/encorescience/encore-registry/actions/runs/51931402832\")),\n outcomes=O,findings=F)\nclass D(yaml.SafeDumper):\n    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)\nD.ignore_aliases=lambda *a:True\ns=yaml.dump(R,Dumper=D,sort_keys=False,width=100,allow_unicode=True).replace(\"date: '2026-12-26'\",\"date: 2026-12-26\")\nopen(\"attempts/mittag-2022-01.yaml\",\"w\").write(s)\n"
}
```

```
File created successfully at: /tmp/claude-1001/rec.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python /tmp/claude-1001/rec.py; python tools/entry.py check entries/mittag-2022; python tools/entry.py all entries/mittag-2022 2>&1 | tail -4; python tools/entry.py handover entries/mittag-2022; ls -R executed/mittag-2022 | head -20; grep -nE "—|\brather\b" entries/mittag-2022/* attempts/mittag-2022-01.yaml | grep -v lock; grep -c "outcome: blocked" attempts/mittag-2022-01.yaml; git status --short entries attempts claims questions; date -u
```

```
0 error(s)
0 error(s)
pass  reproduce_mittag_2022.ipynb  (411 s, reused)
reused the executed copies of 2026-12-26 11:16 UTC: nothing the run reads has changed since (hash 3072b329f016). Nothing was executed and no environment was built; --fresh runs it again.
wrote executed/mittag-2022/handover
executed/mittag-2022:
handover
reproduce_mittag_2022.ipynb
result.json

executed/mittag-2022/handover:
amnoise.py
mittag-2022.yaml
reproduce_mittag_2022.ipynb
grep: entries/mittag-2022/__pycache__: Is a directory
20
?? attempts/mittag-2022-01.yaml
?? entries/mittag-2022/
Sat Dec 26 11:18:04 UTC 2026
```

**Agent calls Bash**

```bash
git status --short -uall entries; python3 -c "
import json
t=[''.join(c['source']) for c in json.load(open('executed/mittag-2022/handover/reproduce_mittag_2022.ipynb'))['cells']]
print([s[:80] for s in t if 'Result:' in s or 'Summary' in s])"
```

```
?? entries/mittag-2022/README.md
?? entries/mittag-2022/amnoise.py
?? entries/mittag-2022/entry.yaml
?? entries/mittag-2022/reproduce_mittag_2022.ipynb
?? entries/mittag-2022/requirements.in
?? entries/mittag-2022/requirements.lock.txt
[]
```

**Agent**

The attempt on Mittag et al. (2022) is recorded, passes the entry checks and is ready for verification. One claim is reproduced, in a single infant and on an assumption. The other 20 are blocked because the dataset holds only that one infant.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `sec32-reliable-assr` | Reproduced, on an assumption, in the one infant available |
| `fig2c-auditory-cortex-maximum` | Blocked, `data_missing` (needs an average over infants) |
| `fig3-…`, both `table2-…`, and `disc41-…` (5 claims on group, age or hemisphere effects) | Blocked, `data_missing` |
| All `fig4-…` and `disc43-…` (11 claims on later language and gesture scores) | Blocked, `data_missing` |
| Both `table1-…` and `methods-infant-groups-matched` (3 claims) | Blocked, `data_missing` |

For the tested claim, the averaged response follows the stimulus sweep in the temporal sensors:
- **Strength:** it exceeds the 95th percentile of noise-only averages for both measures and both baselines, under all five seeds and in all 20 all-temporal tests. The correlation with the stimulus is small (0.036 or 0.065, depending on the baseline).
- **Timing:** the correlation peaks at the paper's 40 ms lag.
- **Disagreement:** one reading fails. Averaging single-epoch power over the cleanest 60 epochs shows no response.
- **Not settled:** the paper's "high signal-to-noise ratio", because it gives no level for it.

## 2. Findings, assumptions and questions

**Dataset**
- **Major:** it holds one infant where the paper has 53, with no age group, risk group or scores.
- **Major:** the FreeSurfer files its README describes are in no snapshot.
- **Minor:**
  - The infant's age is given as 15 years.
  - The silence between stimuli is 2.0 to 4.0 s, where the paper says 1 to 1.2 s.
  - The ECG channel holds no heartbeats.

**Paper**
- The 12-month sample does not add up: 48 less 17 is 31, but the paper reports 29.

**Main assumptions**
- "Reliable" means above the 95th percentile of sign-flipped averages.
- The time-frequency response is taken from the average over epochs.
- The wavelet width, stimulus envelope and temporal sensor set are also assumed, and are listed in the record.

**Questions for the paper's authors**
- How was a reliable response judged, and was the response taken from the average or from single epochs?
- How was the locking measure computed, and how was the number of sensors accounted for? At theta, noise alone gives 0.94 to 0.96 here, against 0.96 to 0.98 for the recording.

I had no questions for a reader.

## 3. Protocol points

1. It doesn't say when a claim about "all infants" or a "grand average" can be tested on one subject. I tested the per-infant claim and blocked the grand average.
2. "Do not download files to disk" conflicts with MNE, which needs the recording preloaded. I streamed all 1.7 GB into memory.
3. The instruction to read only parts of large recordings didn't fit either, because this claim needs every epoch.
4. It asks for variation over seeds but not for a noise reference when the claims file gives only "above zero". Every noise-only average passed that test, so I added the reference as an assumption.
5. It doesn't ask for analysis code to be tested on known signals. That check would have caught my worst bug (section 4), so I put one in the notebook.
6. It doesn't say how to record a decision rule that was fixed while the code was still faulty. I recorded it as a deviation.

## 4. Runtime and failures

The final clean run took 411 s, and the session took about 70 minutes.

- **Two bugs of mine, both fixed:** a transposed cross-talk matrix added large artefacts, and a wavelet error copied one frequency to every row. Until the second was fixed, the analysis wrongly showed no response. The verifier should look closely at `tfr` and `read_crosstalk` in `amnoise.py`.
- **Memory:** one early run ran out of memory, so the workers now copy only their own slice.
- **Scratch files:** the command to delete them was denied, so they remain in the runner's temp directory, outside the repository. They include epoch averages computed from the recording, but no dataset files.
- **Archive search:** Zenodo, figshare and OSF showed no other deposit of the paper's data. My OpenNeuro keyword search returned nothing usable.

Nothing was committed. The new files are `entries/mittag-2022/` and `attempts/mittag-2022-01.yaml`, and the handover package is in `executed/mittag-2022/handover/`.

## End of run

55 turns, 68 minutes, $5.44 at API prices, result: success.
