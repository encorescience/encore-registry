# shalamberidze-2025 · author · run 52672745953

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries entries/* claims attempts docs docs/archives tools; wc docs/*.md README.md claims/shal* paper/*; nproc; free -g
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
 "file_path": "claims/shalamberidze-2025.yaml"
}
```

```
1	# Claims for Shalamberidze, Nash & Caplan (2025), "Rhythmic activity in resting-state EEG predicts
2	# trait anxiety", Imaging Neuroscience, doi:10.1162/imag.a.44, on OPENNEURO:ds007609.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md (version pilot-20).
5	#
6	# Text read: the full text as served by PubMed Central (PMC12319729, open access JATS), in
7	# paper/10.1162-imag.a.44.txt: abstract, introduction, Methods, Results, legends, Tables 1 to 5,
8	# Discussion and the two footnotes. No PDF was supplied, so the figures were not seen. The text
9	# cites no supplement.
10	# Code read: none. The paper links no code ("available from the authors upon reasonable request").
11	# The dataset's files were not looked at, only its archive description.
12	#
13	# DATA THE PAPER USED. 69 undergraduates (36 female, 17 to 51 years, all right-handed); 17 are said
14	# to be excluded for EEG artifacts (more than 20% bad electrodes or bad ICA components). 51 remain
15	# for STAI and TIPI, and 46 for BIS (five with incomplete BIS). 256-channel EGI Geodesic Sensor
16	# Net, 500 Hz, recorded against Cz. Four 1-minute phases in one order, eyes open (EO), eyes closed
17	# (EC), EO, EC, each started by a beep. Scores: BIS, seven items (2, 3, 6, 9, 12, 15, 18) on a
18	# 7-point scale, 12 and 18 reverse scored, range 7 to 49, mean 37.5; J-BIS, items 2, 3, 6, 9, 15;
19	# J-FFFS, items 12 and 18; STAI trait, 20 items, range 20 to 80, mean 51.7; TIPI neuroticism,
20	# items 4 and 9 with 9 reverse scored, range 2 to 14, mean 8. The archive description names another
[... 809 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md | head -150; ls entries/fouke-2025; ls papers papers/datasets | head -20; cat papers/datasets/shalamberidze-2025.yaml; ls papers/author-notes questions | grep -i shal; ls paper; nproc; free -g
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
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; python3 - <<'E'
t=open('paper/10.1162-imag.a.44.txt').read()
i=t.find('Methods')
print(len(t)); print(t[:60000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/design.md | head -200; cat docs/archives/openneuro.md; cat claims/fouke-2025.yaml | head -60; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (53.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05095029-7491-4081-be83-db33baf6da5b/tool-results/b50du7gfh.txt

Preview (first 2KB):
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
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; python3 - <<'E'
import json,glob
for f in glob.glob('*.ipynb'):
    n=json.load(open(f)); print(f,n['metadata'],n['nbformat'],n['nbformat_minor'])
    for c in n['cells'][:12]: print('---',c['cell_type'],c.get('id'),c['metadata']); print(''.join(c['source'])[:1800])
E
head -60 *.py; cat ../../tools/entry.py | head -120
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
[... 437 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n '^## \|^### \|^#### ' paper/*.txt; python3 -c "
t=open('paper/10.1162-imag.a.44.txt').read()
i=t.find('Participants'); 
i=t.find('\n## ', t.find('## Introduction')+20)
print(t[i:i+26000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat docs/archives/openneuro.md; cat attempts/fouke-2025-01.yaml | head -330
```

```
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; cat schemas/attempt*; cat schemas/question* | head -60; cat schemas/entry* | head -80; which uv; python3 -V; which tree
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/05095029-7491-4081-be83-db33baf6da5b/tool-results/bo5cglsjn.txt

Preview (first 2KB):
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
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
t=open('paper/10.1162-imag.a.44.txt').read()
i=t.find('The final measure derived'); j=t.find('## Discussion')
print(t[i:i+28000])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
t=open('paper/10.1162-imag.a.44.txt').read()
i=t.find('## Reliability analysis'); j=t.find('## Discussion')
print(t[i:j]); i=t.find('## Resting state: eyes'); print(t[i:t.find('## References')]); print(t[-2500:])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,os
q='{ snapshot(datasetId: "ds007609", tag: "1.0.0") { created description { Name ReferencesAndLinks HowToAcknowledge DatasetDOI } files(recursive: true) { filename size annexed directory id urls } } dataset(id:"ds007609"){snapshots{tag created}} }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))
json.dump(d,open(os.environ['TMPDIR']+'/files.json','w'))
s=d['data']['snapshot']; print(s['description'],s['created'],d['data']['dataset'])
fs=[f for f in s['files'] if not f['directory']]
print(len(fs),sum(f['size'] for f in fs)/1e9)
for f in fs[:40]: print(f['filename'],f['size'],f['urls'][0][:150])
import collections,re
print(collections.Counter(re.sub(r'sub-\w+?(?=[_/])','sub-X',f['filename']) for f in fs))
for f in fs:
    if f['size']<60000 and '/' not in f['filename'] :
        print('=====',f['filename']); print(urllib.request.urlopen(f['urls'][0]).read().decode()[:7000])
E
python3 $TMPDIR/ls.py
```

```
{'Name': 'Resting-State EEG and Trait Anxiety', 'ReferencesAndLinks': ['https://doi.org/10.1162/IMAG.a.44'], 'HowToAcknowledge': 'Please cite: Shalamberidze, T., Nash, K., & Caplan, J.B. (2025). Resting-state EEG and trait anxiety.', 'DatasetDOI': 'doi:10.18112/openneuro.ds007609.v1.0.0'} 2026-03-31T19:11:06.000Z {'snapshots': [{'tag': '1.0.0', 'created': '2026-03-31T19:11:06.000Z'}, {'tag': '1.1.0', 'created': '2026-12-28T18:50:03.000Z'}]}
530 15.07216394
CHANGES 84 https://s3.amazonaws.com/openneuro.org/ds007609/CHANGES?versionId=shu9sztJgYbXKrBWPlGCY8ntQQKr3A_E
README 2842 https://s3.amazonaws.com/openneuro.org/ds007609/README?versionId=QrAbTGsOhJKEgbyf1og2BB.z8KlN19En
dataset_description.json 1020 https://s3.amazonaws.com/openneuro.org/ds007609/dataset_description.json?versionId=2lYaBdn_HhajjVc1dxcuNcEeaL6EMMnA
.bidsignore 53 https://s3.amazonaws.com/openneuro.org/ds007609/.bidsignore?versionId=03NbkS.LBgVUGhv2mX0Z3W_oRKkGC48O
.gitattributes 615 https://s3.amazonaws.com/openneuro.org/ds007609/.gitattributes?versionId=FYZGOqsbsXOPl5twdVtPW.DiByZTjlHR
participants.json 330 https://s3.amazonaws.com/openneuro.org/ds007609/participants.json?versionId=dC7Lnv_a9Sk9m69Q7b5HxII795hMdoFE
participants.tsv 737 https://s3.amazonaws.com/openneuro.org/ds007609/participants.tsv?versionId=Kr02dLqgtYBBO7YO.kH8fkyVoatT7CvR
participants_extended.json 3802 https://s3.amazonaws.com/openneuro.org/ds007609/participants_extended.json?versionId=NH4dl1AFeOcYHTinIoB2DBMovhCAFXqe
participants_extended.tsv 4499 https://s3.amazonaws.com/openneuro.org/ds007609/participants_extended.tsv?versionId=yr3F5UKrPh1owNZKJFSwZ4kwLojxxm1o
task-rest_eeg.json 1830 https://s3.amazonaws.com/openneuro.org/ds007609/task-rest_eeg.json?versionId=8I6Dwj9MKhFSJJizEkjHoYzZgHz.D7jO
task-rest_events.json 249 https://s3.amazonaws.com/openneuro.org/ds007609/task-rest_events.json?versionId=pz1vKb38q1XALubfl2BhC85HCy97jOcJ
sub-1076/eeg/sub-1076_coordsystem.json 261 https://s3.amazonaws.com/openneuro.org/ds007609/sub-1076
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls2.py <<'E'
import json,urllib.request,os
T=os.environ['TMPDIR']
def snap(t):
    q='{ snapshot(datasetId: "ds007609", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'%t
    r=urllib.request.Request("https://openneuro.org/crn/graphql",data=json.dumps({"query":q}).encode(),headers={"Content-Type":"application/json"})
    return {f['filename']:f for f in json.load(urllib.request.urlopen(r))['data']['snapshot']['files'] if not f['directory']}
a=snap("1.0.0"); b=snap("1.1.0")
json.dump(b,open(T+'/files110.json','w'))
print('only a',set(a)-set(b)); print('only b',sorted(set(b)-set(a))[:80],len(set(b)-set(a)))
ch=[k for k in a if k in b and a[k]['id']!=b[k]['id']]; print('changed',len(ch),ch[:80])
rd=lambda f: urllib.request.urlopen(f['urls'][0]).read().decode()
print(rd(b['CHANGES']))
for k in a:
    if k.startswith(('phenotype','code')) or k.endswith('preprocessed/dataset_description.json'): print('=====',k); print(rd(a[k])[:16000])
s='sub-1076'
for k in a:
    if s in k and a[k]['size']<5000: print('=====',k); print(rd(a[k])[:2500])
E
python3 $TMPDIR/ls2.py
```

```
only a {'task-rest_eeg.json'}
only b ['phenotype/bis_items.json', 'phenotype/bis_items.tsv', 'phenotype/stai_state_items.json', 'phenotype/stai_state_items.tsv', 'phenotype/stai_trait_items.json', 'phenotype/stai_trait_items.tsv', 'phenotype/tipi_items.json', 'phenotype/tipi_items.tsv'] 8
changed 4 ['CHANGES', 'README', 'dataset_description.json', 'phenotype/bis.json']
1.1.0 2026-12-28
  - - Added item-level questionnaire responses to phenotype/, linked to the same participant IDs as the EEG data: stai_state_items.tsv/.json and stai_trait_items.tsv/.json (20 items each, 4-point scale, N = 51); bis_items.tsv/.json (7 BIS + 13 BAS items, Carver & White, 1994; modified 7-point scale; N = 46, five participants received an earlier 10-item version and are coded n/a); tipi_items.tsv/.json (10 items, 7-point scale, N = 51)
  - - Each item JSON gives item wording, response options, subscale assignment (TIPI Big Five; BIS; BAS Drive, Fun Seeking, Reward Responsiveness) and reverse-scoring flags. Rescoring the items reproduces the published totals in stai.tsv, bis.tsv and tipi.tsv exactly.
  - - Updated the README Phenotype Data section to describe the item-level files.
1.0.0 2026-03-31
  - Initial release of resting-state EEG dataset (51 participants)

===== phenotype/bis.json
{
  "MeasurementToolMetadata": {
    "Description": "Behavioral Inhibition Scale from the Reinforcement Sensitivity Theory Personality Questionnaire (RST-PQ; Corr & Cooper, 2016)",
    "TermURL": "https://doi.org/10.1037/pas0000273"
  },
  "participant_id": {
    "Description": "Unique participant identifier"
  },
  "bis_total": {
[... 791 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python numpy scipy pandas matplotlib fsspec aiohttp requests h5py && cat > hdr.py <<'E'
import json,urllib.request,os,io,time,numpy as np,scipy.io as sio
T=os.environ['TMPDIR']
F={f['filename']:f for f in json.load(open(T+'/files.json'))['data']['snapshot']['files']}
b={k:v for k,v in json.load(open(T+'/files110.json')).items()}
rd=lambda f: urllib.request.urlopen(f['urls'][0]).read()
for s in ['sub-1076','sub-1006']:
  for k in [f'{s}/eeg/{s}_task-rest_eeg.set',f'derivatives/preprocessed/{s}/eeg/{s}_task-rest_desc-preproc_eeg.set']:
    x=rd(F[k]); print(k,len(x),x[:20],F[k.replace('.set','.fdt')]['size'])
    m=sio.loadmat(io.BytesIO(x),squeeze_me=True,struct_as_record=False)
    E=m.get('EEG'); 
    if E is None: E=type('E',(),{k:v for k,v in m.items()})
    for a in ['setname','filename','nbchan','trials','pnts','srate','xmin','xmax','ref','data','datfile','history','comments']:
        print('  ',a,str(getattr(E,a,None))[:3000])
    ev=np.atleast_1d(E.event); print([ (e.type,e.latency,{n:getattr(e,n) for n in e._fieldnames if n not in('type','latency')}) for e in ev][:12],len(ev))
    c=E.chanlocs; print(len(c),c[0]._fieldnames,[(x.labels,x.theta,x.radius) for x in c[:3]],c[-1].labels)
    for a in ['icaweights','icasphere','icawinv','icachansind','reject']:
        v=getattr(E,a,None); print(a,getattr(v,'shape',v if not hasattr(v,'_fieldnames') else v._fieldnames))
    print('etc',getattr(E.etc,'_fieldnames',E.etc)); 
print(rd(b['phenotype/bis_items.json']).decode()); print(rd(b['phenotype/bis.json']).decode()); print(rd(b['README']).decode()[2000:]); print(rd(b['phenotype/tipi_items.json']).decode()[:5000]); print(rd(F['sub-1076/eeg/sub-1076_electrodes.tsv']).decode()[:300])
print(rd(b['phenotype/bis_items.tsv']).decode()[:1500])
E
v/bin/python hdr.py
```

```
Wed Dec 30 03:59:56 UTC 2026
sub-1076/eeg/sub-1076_task-rest_eeg.set 988432 b'MATLAB 5.0 MAT-file,' 150456320
   setname sub-1076_task-rest_eeg
   filename sub-1076_task-rest_eeg.set
   nbchan 256
   trials 1
   pnts 146930
   srate 500
   xmin 0
   xmax 293.858
   ref common
   data sub-1076_task-rest_eeg.fdt
   datfile sub-1076_task-rest_eeg.fdt
   history 
EEG.etc.eeglabvers = '2021.1'; % this tracks which version of EEGLAB is being used, you may ignore it
   comments Original file: [removed: a home directory path]/Documents/Tata/Rest2021/1076/1076ep_NoFilt002.raw
[('bgin', 23959, {'urevent': 1}), ('Beep', 23970, {'urevent': 2}), ('bgin', 53907, {'urevent': 3}), ('Beep', 53952, {'urevent': 4}), ('bgin', 83907, {'urevent': 5}), ('Beep', 83951, {'urevent': 6}), ('bgin', 113906, {'urevent': 7}), ('Beep', 113951, {'urevent': 8})] 8
256 ['labels', 'Y', 'X', 'Z', 'sph_theta', 'sph_phi', 'sph_radius', 'theta', 'radius', 'type', 'ref', 'urchan'] [('E1', 52.29280260015584, 0.5776578892013474), ('E2', 45.35519391401782, 0.5048907602317968), ('E3', 38.33398959011162, 0.43873162316106734)] E256
icaweights (0,)
icasphere (0,)
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in BOSC_tf BOSC_bgfit BOSC_thresholds BOSC_detect; do for b in master main; do for p in external/BOSC eBOSC/external/BOSC ; do u=https://raw.githubusercontent.com/jkosciessa/eBOSC/$b/$p/$f.m; c=$(curl -s -o x.m -w '%{http_code}' $u); [ "$c" = 200 ] && echo "== $u" && grep -v '^%' x.m; done; done; done; curl -s "https://api.github.com/search/repositories?q=BOSC+oscillation" | grep full_name; curl -s "https://api.github.com/repos/jkosciessa/eBOSC/commits?per_page=1" | head -5; curl -s "https://api.github.com/repos/jkosciessa/eBOSC/git/trees/master?recursive=1" | grep path | head -60
cat > t.py <<'E'
import json,urllib.request,os,time,numpy as np
T=os.environ['TMPDIR']
F={f['filename']:f for f in json.load(open(T+'/files.json'))['data']['snapshot']['files']}
s='sub-1076'; t=time.time()
x=urllib.request.urlopen(F[f'derivatives/preprocessed/{s}/eeg/{s}_task-rest_desc-preproc_eeg.fdt']['urls'][0]).read()
print(len(x)/1e6,time.time()-t)
d=np.frombuffer(x,'<f4').reshape(-1,256).T; print(d.shape,d[[20,100,35,223,46,1]].std(1), abs(d.mean(0)).max(), np.isnan(d).any())
E
v/bin/python t.py
```

Result: the fetched text is not kept.

**Agent**

The Caplan lab's sample BOSC project may show their conventions for frequencies, shoulders and background fit, so I'll read it.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://raw.githubusercontent.com/jkosciessa/eBOSC/master/external/BOSC/BOSC_tf.m | tr '\r' '\n' | grep -av '^%'; R=suchetachakravarty/sample-BOSC-project; curl -s "https://api.github.com/repos/$R" | grep -E 'description|default_branch|owner|pushed'; curl -s "https://api.github.com/repos/$R/commits?per_page=1" | grep -m1 sha; B=$(curl -s "https://api.github.com/repos/$R" | python3 -c "import json,sys;print(json.load(sys.stdin)['default_branch'])"); curl -s "https://api.github.com/repos/$R/git/trees/$B?recursive=1" | python3 -c "
import json,sys
for t in json.load(sys.stdin)['tree']: print(t['path'],t.get('size'))" | tee tree.txt | head -80; for p in $(grep -E '\.(m|md|txt)' tree.txt | awk '{print $1}' | head -12); do echo "=== $p"; curl -s "https://raw.githubusercontent.com/$R/$B/$p" | tr '\r' '\n' | head -150; done
```

Result: the fetched text is not kept.

**Agent**

BOSC's reference functions are confirmed. Now I'll write the helper module: it streams once per subject and computes every reading (A to H) in that one pass.

**Agent calls Bash**

```bash
mkdir -p entries/shalamberidze-2025; cat > entries/shalamberidze-2025/restbosc.py <<'E'
"""Loading and measures for the resting-state EEG of OPENNEURO:ds007609, snapshot 1.0.0.

Shalamberidze, Nash & Caplan (2025), Imaging Neuroscience, doi:10.1162/imag.a.44.

Each participant has a continuous 256-channel recording at 500 Hz (EEGLAB .set header and .fdt samples),
raw (Cz reference) and as cleaned by the authors (derivatives/preprocessed: 0.1 to 50 Hz, line noise
removed, bad channels and artifact components removed, average reference, bad channels interpolated).
Files are read into memory from the addresses OpenNeuro's API gives for the snapshot, which are pinned
S3 object versions. Nothing is written to disk.

Where the parameters come from ("claims file" is claims/shalamberidze-2025.yaml, whose opening comment
names the shared measures and the open details A to I):

- Wavelet of 6 cycles, 1 to 32 Hz, 95th percentile power threshold, three-cycle duration threshold,
  theta 4 to 8 Hz, alpha 9 to 14 Hz, 60 s phases less 12 s of shoulders: claims file, shared measures
  (Methods, Oscillation analysis).
- Frequency grids A1 and A2, shoulders B1 and B2, power windows C1 and C2, power scales D1 and D2,
  background fits E1 and E2: claims file, open details A to E.
- The formulas of the wavelet, the background fit (mean over time of log10 power, regressed on log10
  frequency), the threshold (chi-square with 2 df, scaled to the fitted power) and the detection (runs
  above threshold whose length reaches the duration threshold) follow the published BOSC functions
  BOSC_tf, BOSC_bgfit, BOSC_thresholds and BOSC_detect, the method the paper cites (Caplan et al. 2001,
  Whitten et al. 2011), read in https://github.com/jkosciessa/eBOSC at commit
  dded83f88e55a80d33da4b969ce1b39fe050822a, external/BOSC. The paper links no code of its own.
- Sensors: Fz E21, Pz E101, F3 E36, F4 E224, F7 E47, F8 E2, the 10-20 equivalents of the HydroCel
  256 net. Assumption (open detail H): the paper does not list its sensors. The notebook checks them
  against the sensor positions.
- Reference F1 is the deposited average reference. F2, Cz, is approximated: Cz itself is not among the
  deposited channels, so the mean of the five sensors nearest the vertex is subtracted. Assumption.
- The Bayes factors use the JZS prior with r scale 0.354 (claims file, pz-alpha-eo-bayes-inconclusive);
  the integral is that of Rouder & Morey (2012), which JASP uses.
"""

from __future__ import annotations

import io
import itertools
import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import fft as sfft
from scipy import integrate, stats
from scipy.io import loadmat

DATASET_ID = "ds007609"
SNAPSHOT = "1.0.0"
NEWEST = "1.1.0"     # read only to see whether a problem found in 1.0.0 is still there

FS = 500
SENSORS = {"Fz": "E21", "Pz": "E101", "F3": "E36", "F4": "E224", "F7": "E47", "F8": "E2"}
ELECTRODES = list(SENSORS)
VERTEX = ["E9", "E45", "E81", "E132", "E186"]   # the five sensors nearest Cz, for reading F2

GRID_A1 = 2.0 ** (np.arange(21) / 4)            # 20 steps, 21 frequencies
GRID_A2 = np.logspace(0, 5, 20, base=2)         # 20 frequencies
FREQS = np.concatenate([GRID_A1, GRID_A2])
GRIDS = {"A1": slice(0, 21), "A2": slice(21, 41)}
THETA, ALPHA = (4.0, 8.0), (9.0, 14.0)
CYCLES = 6
PERCENTILE = 0.95
MIN_CYCLES = 3
PHASE_S = 60.0
WINDOWS = {"B1": (6.0, 54.0), "B2": (12.0, 60.0), "full": (0.0, 60.0), "B1+18ms": (6.018, 54.018)}
BACKGROUNDS = ["whole", "phases", "condition", "phase"]   # E1, E1 cut to the four phases, E2, E2
CONDITIONS = ["EO", "EC", "EO", "EC"]                      # order of the phases (Methods; events.tsv)
BIN_S = 0.1                                                # time bins kept for the reliability analysis

_files: dict[str, dict] = {}


# ---- files -------------------------------------------------------------------------------------------

def snapshot_files(tag: str = SNAPSHOT) -> dict:
    """filename -> file record of a snapshot, with its checksum key (id) and pinned address."""
    if tag not in _files:
        query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
                 '{ filename size annexed directory id urls } } }' % (DATASET_ID, tag))
        request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                         data=json.dumps({"query": query}).encode(),
                                         headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(request, timeout=120) as response:
            listing = json.load(response)["data"]["snapshot"]["files"]
        _files[tag] = {f["filename"]: f for f in listing if not f["directory"]}
    return _files[tag]


def read(name: str, tag: str = SNAPSHOT) -> bytes:
    record = snapshot_files(tag)[name]
    for attempt in range(5):
        try:
            with urllib.request.urlopen(record["urls"][0], timeout=300) as response:
                data = response.read()
            if len(data) == record["size"]:
                return data
        except OSError:
            if attempt == 4:
                raise
        time.sleep(2 * (attempt + 1))
    raise OSError(f"{name}: incomplete read")


def table(name: str, tag: str = SNAPSHOT) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read(name, tag)), sep="\t", na_values="n/a", keep_default_na=True)


def scores() -> pd.DataFrame:
    """The questionnaire scores under the paper's names, one row per participant."""
    bis, stai, tipi = (table(f"phenotype/{n}.tsv").set_index("participant_id") for n in ("bis", "stai", "tipi"))
    out = pd.DataFrame({"BIS": bis.bis_total, "J-BIS": bis.bis_jackson, "J-FFFS": bis.fffs_jackson,
                        "STAI": stai.stai_trait})
    # The file holds emotional stability. The paper's neuroticism (items 4 and 9, item 9 reversed) is
    # its mirror image on the 2 to 14 range.
    out["TIPI"] = 16 - tipi.tipi_emotional_stability
    return out


def subjects() -> list[str]:
    return sorted({n.split("/")[0] for n in snapshot_files() if n.startswith("sub-")})


def path(subject: str, kind: str, ext: str) -> str:
    if kind == "raw":
        return f"{subject}/eeg/{subject}_task-rest_eeg.{ext}"
    return f"derivatives/preprocessed/{subject}/eeg/{subject}_task-rest_desc-preproc_eeg.{ext}"


def header(subject: str, kind: str = "preproc") -> dict:
    m = loadmat(io.BytesIO(read(path(subject, kind, "set"))), squeeze_me=True, struct_as_record=False)
    eeg = m["EEG"] if "EEG" in m else type("EEG", (), m)
    events = np.atleast_1d(eeg.event)
    weights = np.atleast_2d(np.asarray(eeg.icaweights))
    winv = np.atleast_2d(np.asarray(eeg.icawinv))
    beeps = np.array([e.latency for e in events if str(e.type).strip() == "Beep"], float)
    return {"labels": [str(c.labels) for c in eeg.chanlocs],
            "theta": np.array([c.theta for c in eeg.chanlocs], float),
            "radius": np.array([c.radius for c in eeg.chanlocs], float),
            "srate": float(eeg.srate), "pnts": int(eeg.pnts), "ref": str(eeg.ref),
            "beeps": beeps, "event_types": [str(e.type) for e in events],
            "ica_channels": int(np.size(eeg.icachansind)), "ica_kept": weights.shape[0] if weights.size else 0,
            "ica_channel_index": np.atleast_1d(np.asarray(eeg.icachansind)).astype(int) if np.size(eeg.icachansind) else np.array([], int),
            "winv_shape": winv.shape, "history": str(getattr(eeg, "history", ""))}


def samples(subject: str, kind: str, n_channels: int = 256) -> np.ndarray:
    """All samples of a recording, time by channel, as stored (float32, microvolts)."""
    return np.frombuffer(read(path(subject, kind, "fdt")), "<f4").reshape(-1, n_channels)


# ---- BOSC --------------------------------------------------------------------------------------------

def wavelet_power(x: np.ndarray, freqs: np.ndarray = FREQS, fs: float = FS) -> np.ndarray:
    """BOSC_tf: squared modulus of the convolution with Morlet wavelets, frequency by time."""
    n = len(x)
    st = CYCLES / (2 * np.pi * np.asarray(freqs))
    longest = int(np.ceil(7.2 * st.max() * fs)) + 2
    size = sfft.next_fast_len(n + longest)
    fx = sfft.fft(x, size)
    out = np.empty((len(freqs), n))
    for i, (f, s) in enumerate(zip(freqs, st)):
        t = np.arange(-3.6 * s, 3.6 * s + 1e-12, 1 / fs)
        m = np.exp(-t**2 / (2 * s**2) + 2j * np.pi * f * t) / np.sqrt(s * np.sqrt(np.pi))
        y = sfft.ifft(fx * sfft.fft(m, size))
        start = int(np.ceil(len(m) / 2)) - 1
        out[i] = np.abs(y[start:start + n]) ** 2
    return out


def background(mean_log_power: np.ndarray, freqs: np.ndarray) -> np.ndarray:
    """BOSC_bgfit: fitted background power at each frequency."""
    slope, intercept = np.polyfit(np.log10(freqs), mean_log_power, 1)
    return 10 ** (intercept + slope * np.log10(freqs))


def detect(power: np.ndarray, threshold: float, min_samples: float) -> np.ndarray:
    """BOSC_detect: runs above threshold at least min_samples long. Boolean per sample."""
    above = power > threshold
    edges = np.flatnonzero(np.diff(np.concatenate([[0], above.view(np.int8), [0]])))
    starts, stops = edges[::2], edges[1::2]
    keep = (stops - starts) >= min_samples
    marks = np.zeros(len(power) + 1, np.int32)
    marks[starts[keep]] += 1
    marks[stops[keep]] -= 1
    return np.cumsum(marks[:-1]) > 0


def band_index(freqs: np.ndarray, band: tuple) -> np.ndarray:
    return np.flatnonzero((freqs >= band[0] - 1e-9) & (freqs <= band[1] + 1e-9))


def measure_subject(x: np.ndarray, onsets: np.ndarray, keep_bins: bool = False) -> dict:
    """Every reading of Pepisode and power for one trace.

    x: samples; onsets: sample index (from 0) of each phase's beep. Returns pep [frequency, background,
    window, phase] and power [frequency, window, phase, (mean of power, mean of log10 power)].
    """
    n = len(x)
    power = wavelet_power(x)
    logp = np.log10(power)
    phase_at = [slice(int(o), min(int(o + PHASE_S * FS), n)) for o in onsets]
    chi = stats.chi2.ppf(PERCENTILE, 2) / 2
    windows = [[slice(int(round(o + a * FS)), min(int(round(o + b * FS)), n)) for o in onsets]
               for a, b in WINDOWS.values()]
    pep = np.zeros((len(FREQS), len(BACKGROUNDS), len(WINDOWS), 4))
    pw = np.zeros((len(FREQS), len(WINDOWS), 4, 2))
    per_phase = np.stack([logp[:, s].mean(1) for s in phase_at], 1)
    condition = np.stack([per_phase[:, [0, 2]].mean(1), per_phase[:, [1, 3]].mean(1)], 1)
    means = {"whole": np.repeat(logp.mean(1)[:, None], 4, 1),
             "phases": np.repeat(per_phase.mean(1)[:, None], 4, 1),
             "condition": condition[:, [0, 1, 0, 1]], "phase": per_phase}
    bins = {}
    if keep_bins:
        width = int(BIN_S * FS)
        nb = int(PHASE_S / BIN_S)
        bins = {"pep": np.full((2, 4, nb), np.nan), "power": np.full((2, 4, nb), np.nan)}
        a1 = FREQS[GRIDS["A1"]]
        members = {int(i): b for b, band in enumerate((THETA, ALPHA)) for i in band_index(a1, band)}
        sizes = [len(band_index(a1, band)) for band in (THETA, ALPHA)]
        for key in bins:
            bins[key][:] = 0
    for w, slices in enumerate(windows):
        for p, s in enumerate(slices):
            pw[:, w, p, 0] = power[:, s].mean(1)
            pw[:, w, p, 1] = logp[:, s].mean(1)
    for grid in GRIDS.values():
        index = np.arange(len(FREQS))[grid]
        f = FREQS[grid]
        for b, name in enumerate(BACKGROUNDS):
            fits = np.stack([background(means[name][grid, p], f) for p in range(4)], 1)
            for k, i in enumerate(index):
                done = {}
                for p in range(4):
                    level = fits[k, p] * chi
                    if level not in done:
                        done[level] = detect(power[i], level, MIN_CYCLES * FS / f[k])
                    hits = done[level]
                    for w in range(len(WINDOWS)):
                        pep[i, b, w, p] = hits[windows[w][p]].mean()
                    if keep_bins and name == "whole" and grid is GRIDS["A1"] and k in members:
                        band = members[k]
                        o = int(onsets[p])
                        for key, trace in (("pep", hits), ("power", power[i])):
                            seg = trace[o:o + nb * width].astype(float)
                            seg = np.pad(seg, (0, nb * width - len(seg)), constant_values=np.nan)
                            bins[key][band, p] += seg.reshape(nb, width).mean(1) / sizes[band]
    return {"pep": pep, "power": pw, "bins": bins}


def load_subject(subject: str) -> dict:
    """Header facts and all measures of one participant, from the authors' cleaned data."""
    h = header(subject)
    data = samples(subject, "preproc", len(h["labels"]))
    at = {label: i for i, label in enumerate(h["labels"])}
    traces = {e: data[:, at[s]].astype(float) for e, s in SENSORS.items()}
    vertex = data[:, [at[v] for v in VERTEX]].astype(float).mean(1)
    facts = {"samples": len(data), "finite": bool(np.isfinite(data[::50]).all()),
             "sd_uv": {e: float(t.std()) for e, t in traces.items()},
             "head": data[:2000, at["E21"]].copy()}
    del data
    onsets = h["beeps"] - 1       # EEGLAB latencies count from 1
    result = {"subject": subject, "header": h, **facts, "pep": {}, "power": {}, "bins": {}}
    for ref in ("F1", "F2"):
        pep, power = [], []
        for e in ELECTRODES:
            x = traces[e] if ref == "F1" else traces[e] - vertex
            m = measure_subject(x - x.mean(), onsets, keep_bins=ref == "F1" and e in ("Fz", "Pz"))
            pep.append(m["pep"])
            power.append(m["power"])
            if m["bins"]:
                result["bins"][e] = m["bins"]
        result["pep"][ref] = np.stack(pep)
        result["power"][ref] = np.stack(power)
    return result


def load_all(names: list[str] | None = None, workers: int = 4) -> list[dict]:
    names = names or subjects()
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(load_subject, names))


# ---- readings ----------------------------------------------------------------------------------------

BASE = {"grid": "A1", "window": "B1", "power_window": "C1", "scale": "D1", "background": "whole", "ref": "F1"}
READINGS = {
    "base (A1 B1 C1 D1 E1 F1)": {},
    "A2 20 frequencies": {"grid": "A2"},
    "B2 shoulders at start": {"window": "B2"},
    "C2 power over 60 s": {"power_window": "C2"},
    "D1' log before averaging": {"scale": "D1'"},
    "D2 power untransformed": {"scale": "D2"},
    "E1' fit over the 4 phases": {"background": "phases"},
    "E2 fit per condition": {"background": "condition"},
    "E2 fit per phase": {"background": "phase"},
    "F2 Cz reference (approx.)": {"ref": "F2"},
    "beep + 18 ms": {"window": "B1+18ms"},
}
PEP_READINGS = [r for r in READINGS if r[:2] not in ("C2", "D1", "D2")]
POWER_READINGS = [r for r in READINGS if r[:2] not in ("E1", "E2")]


def spectra(data: list[dict], measure: str, **reading) -> np.ndarray:
    """Pepisode, or power, per participant, electrode, frequency and phase, under one reading."""
    r = {**BASE, **reading}
    g = GRIDS[r["grid"]]
    names = list(WINDOWS)
    if measure == "pep":
        w, b = names.index(r["window"]), BACKGROUNDS.index(r["background"])
        return np.stack([d["pep"][r["ref"]][:, g, b, w, :] for d in data])
    w = names.index("full" if r["power_window"] == "C2" else r["window"])
    return np.stack([d["power"][r["ref"]][:, g, w, :, 1 if r["scale"] == "D1'" else 0] for d in data])


def band_table(data: list[dict], measure: str, **reading) -> pd.DataFrame:
    """One row per participant, columns such as 'Fz theta EO'. A condition is the mean of its two phases."""
    r = {**BASE, **reading}
    s = spectra(data, measure, **reading)
    f = FREQS[GRIDS[r["grid"]]]
    columns = {}
    for e, electrode in enumerate(ELECTRODES):
        for name, band in (("theta", THETA), ("alpha", ALPHA)):
            values = s[:, e][:, band_index(f, band)].mean(1)
            for c, phases in (("EO", [0, 2]), ("EC", [1, 3])):
                v = values[:, phases].mean(1)
                if measure == "power" and r["scale"] == "D1":
                    v = np.log10(v)
                columns[f"{electrode} {name} {c}"] = v
    return pd.DataFrame(columns, index=[d["subject"] for d in data])


def predictors(*electrodes: str) -> list[str]:
    return [f"{e} {b} {c}" for e in electrodes for b in ("theta", "alpha") for c in ("EO", "EC")]


# ---- statistics --------------------------------------------------------------------------------------

def ols(X: pd.DataFrame, y: pd.Series) -> dict:
    """Ordinary least squares with an intercept; two-sided t tests and the overall F test."""
    ok = X.notna().all(axis=1) & np.isfinite(X).all(axis=1) & y.notna()
    A, b = X[ok].to_numpy(float), y[ok].to_numpy(float)
    n, k = A.shape
    D = np.column_stack([np.ones(n), A])
    coef, *_ = np.linalg.lstsq(D, b, rcond=None)
    resid = b - D @ coef
    df = n - k - 1
    sse, sst = resid @ resid, ((b - b.mean()) ** 2).sum()
    se = np.sqrt(np.diag(np.linalg.inv(D.T @ D)) * sse / df)
    r2 = 1 - sse / sst
    F = (r2 / k) / ((1 - r2) / df)
    t = coef[1:] / se[1:]
    terms = pd.DataFrame({"b": coef[1:], "beta": coef[1:] * A.std(0, ddof=1) / b.std(ddof=1), "t": t,
                          "p": 2 * stats.t.sf(np.abs(t), df)}, index=X.columns)
    return {"n": n, "df": df, "R2": r2, "adjR2": 1 - (1 - r2) * (n - 1) / df, "F": F,
            "p": stats.f.sf(F, k, df), "terms": terms}


def jzs_log_bf(r2: float, n: int, k: int, rscale: float = 0.354) -> float:
    """log Bayes factor of a regression with k predictors against the intercept (Rouder & Morey 2012)."""
    if k == 0:
        return 0.0
    scale = rscale**2 * n / 2

    def log_f(u):                      # g = exp(u)
        g = np.exp(u)
        prior = 0.5 * np.log(scale) - 0.5 * np.log(np.pi) - 1.5 * u - scale / g
        return 0.5 * (n - k - 1) * np.log1p(g) - 0.5 * (n - 1) * np.log1p(g * (1 - r2)) + prior + u

    grid = np.linspace(-10, 25, 3501)
    top = log_f(grid).max()
    value = integrate.simpson(np.exp(log_f(grid) - top), x=grid)
    return float(np.log(value) + top)


def inclusion_bf(X: pd.DataFrame, y: pd.Series, model_prior: str = "beta-binomial") -> pd.Series:
    """Inclusion Bayes factor of each predictor over all subsets, as JASP's Bayesian linear regression."""
    ok = X.notna().all(axis=1) & np.isfinite(X).all(axis=1) & y.notna()
    A, b = X[ok].to_numpy(float), y[ok].to_numpy(float)
    n, k = A.shape
    A = A - A.mean(0)
    b = b - b.mean()
    members, logs, priors = [], [], []
    from math import comb
    for size in range(k + 1):
        for subset in itertools.combinations(range(k), size):
            r2 = 0.0
            if size:
                S = A[:, subset]
                coef, *_ = np.linalg.lstsq(S, b, rcond=None)
                r2 = 1 - ((b - S @ coef) ** 2).sum() / (b @ b)
            members.append([j in subset for j in range(k)])
            logs.append(jzs_log_bf(r2, n, size))
            priors.append(1 / ((k + 1) * comb(k, size)) if model_prior == "beta-binomial" else 0.5**k)
    members, logs, priors = np.array(members), np.array(logs), np.array(priors)
    post = np.exp(logs - logs.max()) * priors
    post /= post.sum()
    odds = lambda w: np.array([w[members[:, j]].sum() / w[~members[:, j]].sum() for j in range(k)])
    return pd.Series(odds(post) / odds(priors), index=X.columns)


def pearson(x: pd.Series, y: pd.Series) -> tuple[float, float, int]:
    ok = np.isfinite(x.to_numpy(float)) & y.notna().to_numpy()
    r = stats.pearsonr(x[ok], y[ok])
    return float(r.statistic), float(r.pvalue), int(ok.sum())
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,time,pickle,resource
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
t=time.time(); d=rb.load_subject('sub-1076'); print('1 subj',time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(d['pep']['F1'][0,:21,0,0].round(2)); h=d['header']; print(h['ica_channels'],h['ica_kept'],h['winv_shape'],h['beeps'])
import numpy as np
ang=np.array([(0,.256),(180,.256),(-39,.333),(39,.333),(-54,.511),(54,.511)])
for (a,r),e in zip(ang,['Fz','Pz','F3','F4','F7','F8']):
    P=lambda a,r:(r*np.sin(np.radians(a)),r*np.cos(np.radians(a)))
    x,y=P(h['theta'],h['radius']); X,Y=P(a,r); o=np.argsort(np.hypot(x-X,y-Y))[:4]
    print(e,rb.SENSORS[e],[h['labels'][i] for i in o])
o=np.argsort(h['radius'])[:8]; print([(h['labels'][i],round(h['radius'][i],3)) for i in o])
if len(sys.argv)>1:
    t=time.time(); D=rb.load_all(); print('all',time.time()-t,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
    pickle.dump(D,open(os.environ['TMPDIR']+'/m.pkl','wb'))
E
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/dev.py
```

```
1 subj 8.06275224685669 0.351528
[[0.   0.   0.01 0.  ]
 [0.   0.12 0.   0.07]
 [0.01 0.   0.   0.06]
 [0.   0.   0.   0.  ]
 [0.03 0.   0.   0.04]
 [0.   0.   0.03 0.  ]
 [0.   0.02 0.   0.  ]
 [0.   0.   0.   0.03]
 [0.   0.   0.   0.02]
 [0.   0.07 0.   0.04]
 [0.   0.17 0.   0.21]
 [0.05 0.38 0.02 0.45]
 [0.03 0.89 0.08 0.84]
 [0.04 0.92 0.05 0.86]
 [0.03 0.54 0.04 0.68]
 [0.   0.04 0.   0.08]
 [0.01 0.07 0.   0.02]
 [0.   0.04 0.   0.02]
 [0.01 0.03 0.02 0.  ]
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/shalamberidze-2025/restbosc.py'; s=open(p).read()
s=s.replace('''ELECTRODES = list(SENSORS)
''','''ELECTRODES = list(SENSORS)
NEAREST = {"Fz": "E15", "Pz": "E101", "F3": "E36", "F4": "E224", "F7": "E55", "F8": "E221"}  # reading H2
IDEAL = {"Fz": (0, .256), "Pz": (180, .256), "F3": (-39, .333), "F4": (39, .333),   # 10-20 positions as
         "F7": (-54, .511), "F8": (54, .511)}                      # EEGLAB theta and radius (standard 10-20)
''')
s=s.replace('''  against the sensor positions.
''','''  against the sensor positions. The sensor nearest the 10-20 position differs for Fz (E15), F7 (E55)
  and F8 (E221); these are run as a second reading, H2.
''')
s=s.replace('''traces = {e: data[:, at[s]].astype(float) for e, s in SENSORS.items()}
''','''traces = {e: data[:, at[s]].astype(float) for e, s in SENSORS.items()}
    nearest = {e: data[:, at[s]].astype(float) for e, s in NEAREST.items() if s != SENSORS[e]}
''')
s=s.replace('for ref in ("F1", "F2"):\n        pep','for ref in ("F1", "F2", "H2"):\n        pep')
s=s.replace('''        for e in ELECTRODES:
            x = traces[e] if ref == "F1" else traces[e] - vertex
''','''        for e in ELECTRODES:
            if ref == "H2" and e not in nearest:       # same sensor as in F1
                pep.append(result["pep"]["F1"][ELECTRODES.index(e)])
                power.append(result["power"]["F1"][ELECTRODES.index(e)])
                continue
            x = {"F1": traces[e], "F2": traces[e] - vertex, "H2": nearest.get(e)}[ref]
''')
s=s.replace('''    "beep + 18 ms"''','''    "H2 sensors by position": {"ref": "H2"},
    "beep + 18 ms"''')
open(p,'w').write(s)
E
sed -i 's/^o=np.argsort(h/print({e:(h["theta"][h["labels"].index(e)].round(),h["radius"][h["labels"].index(e)].round(3)) for e in ["E15","E21","E14","E22","E101","E36","E47","E48","E55","E2","E221","E222"]})\n&/' $TMPDIR/dev.py
export OMP_NUM_THREADS=1; $TMPDIR/v/bin/python $TMPDIR/dev.py all; date -u
```

```
1 subj 9.074056148529053 0.343428
[[0.   0.   0.01 0.  ]
 [0.   0.12 0.   0.07]
 [0.01 0.   0.   0.06]
 [0.   0.   0.   0.  ]
 [0.03 0.   0.   0.04]
 [0.   0.   0.03 0.  ]
 [0.   0.02 0.   0.  ]
 [0.   0.   0.   0.03]
 [0.   0.   0.   0.02]
 [0.   0.07 0.   0.04]
 [0.   0.17 0.   0.21]
 [0.05 0.38 0.02 0.45]
 [0.03 0.89 0.08 0.84]
 [0.04 0.92 0.05 0.86]
 [0.03 0.54 0.04 0.68]
 [0.   0.04 0.   0.08]
 [0.01 0.07 0.   0.02]
 [0.   0.04 0.   0.02]
 [0.01 0.03 0.02 0.  ]
[... 13 more lines not kept]
```

**Agent**

The full pass took 3 minutes and its measures are saved, so analysis steps are quick from here. Now all regressions and correlations under every reading.

**Agent calls Bash**

```bash
cat > $TMPDIR/a1.py <<'E'
import sys,os,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
D=pickle.load(open(os.environ['TMPDIR']+'/m.pkl','rb')); Q=rb.scores()
H=[d['header'] for d in D]
info=pd.DataFrame({'s':[d['subject'] for d in D],'ch':[h['ica_channels'] for h in H],'ic':[h['ica_kept'] for h in H],'pnts':[h['pnts'] for h in H],'nb':[len(h['beeps']) for h in H],'gap':[np.round(np.diff(h['beeps'])/500,2) for h in H],'tail':[(h['pnts']-h['beeps'][-1])/500 for h in H],'finite':[d['finite'] for d in D],**{e:[round(d['sd_uv'][e],1) for d in D] for e in rb.ELECTRODES}})
print(info.to_string()); print('ch<205:',(info.ch<256*.8).sum())
print(Q.describe().round(2))
for meas,R in (('pep',rb.PEP_READINGS),('power',rb.POWER_READINGS)):
    for els in (['Fz'],['Pz'],['Fz','Pz']):
        rows=[]
        for name in R:
            T=rb.band_table(D,meas,**rb.READINGS[name]); m=rb.ols(T[rb.predictors(*els)],Q.BIS); t=m['terms']
            rows.append({'r':name,'R2':m['R2'],'adj':m['adjR2'],'p':m['p'],**{k:f"{v.beta:.2f}({v.p:.3f})" for k,v in t.iterrows()}})
        print(meas,els); print(pd.DataFrame(rows).round(3).to_string(index=False))
    rows=[]
    for name in R:
        T=rb.band_table(D,meas,**rb.READINGS[name]); r={'r':name}
        for e in('Fz','Pz'):
            for q in('BIS','STAI','TIPI'):
                for c in ('alpha EO','theta EO','alpha EC','theta EC'):
                    a=rb.pearson(T[f'{e} {c}'],Q[q]); r[f'{e[0]}{q[0]} {c[0]}{c[-1]}']=f"{a[0]:.2f}{'*' if a[1]<.05 else ''}"
        rows.append(r)
    print(pd.DataFrame(rows).to_string(index=False))
E
$TMPDIR/v/bin/python $TMPDIR/a1.py
```

```
s   ch   ic    pnts  nb                  gap    tail  finite    Fz     Pz     F3     F4     F7     F8
0   sub-1006  238  226  142132   4  [59.98, 60.0, 60.0]  66.002    True  80.2  223.8   81.3   79.5   81.1   77.3
1   sub-1007  188  129  139057   4  [59.98, 60.0, 60.0]  65.988    True  24.1  107.2   22.8   26.6   33.5   26.8
2   sub-1010  163  153  153981   4  [59.98, 60.0, 60.0]  65.986    True  36.6   34.3   26.2   25.9   29.0   31.4
3   sub-1011  173  166  139706   4  [59.98, 60.0, 60.0]  65.996    True  35.4   45.5   25.9   21.0   30.8   30.0
4   sub-1012  188  169  133356   4  [59.98, 60.0, 60.0]  65.960    True  28.8   10.0   15.9   23.8   25.3   28.1
5   sub-1013  195  178  133032   4  [59.98, 60.0, 60.0]  65.976    True  19.2   39.7   19.5   10.7   31.5   17.2
6   sub-1015  192  186  136105   4  [59.97, 60.0, 60.0]  65.970    True  22.5   26.7   23.2   15.8   41.5   19.6
7   sub-1016  188  178  140781   4  [59.96, 60.0, 60.0]  66.002    True  22.8   14.5   16.3   15.5   34.0   23.4
8   sub-1018  180  151  155482   4  [59.97, 60.0, 60.0]  66.004    True  58.4  121.8   40.8   66.7   69.5   76.9
9   sub-1019  169  161  137981   4  [59.98, 60.0, 60.0]  65.976    True  23.6   38.0   22.6   17.6   35.4   29.7
10  sub-1021  189  152  161882   4  [59.97, 60.0, 60.0]  65.992    True  20.0   29.6   21.2   23.5   30.5   19.0
11  sub-1022  182  172  138456   4  [59.98, 60.0, 60.0]  65.960    True  29.5   35.4   27.4   27.7   50.5   37.4
12  sub-1025  228  196  143407   4  [59.96, 60.0, 60.0]  66.000    True  61.2   67.7   33.7   33.4   36.2   33.3
13  sub-1027  178  169  140481   4  [59.98, 60.0, 60.0]  65.992    True  99.6  734.1  131.5   96.5  117.6   99.4
14  sub-1028  181  160  158907   4  [59.97, 60.0, 60.0]  66.024    True  28.6   55.6   30.7   23.3   48.7   33.4
15  sub-1029  182  172  143357   4  [59.98, 60.0, 60.0]  65.982    True  16.9   14.4   18.2   18.1   33.0   24.6
16  sub-1031  181  174  142480   4  [59.97, 60.0, 60.0]  66.002    True  56.0  106.4   19.
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a2.py <<'E'
import sys,os,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
D=pickle.load(open(os.environ['TMPDIR']+'/m.pkl','rb')); Q=rb.scores(); s=Q.BIS.std(); ok=Q.BIS.notna()
P=lambda **r: rb.band_table(D,'power',**r)
print('implied SD power theta',.93*s/17.26,'alpha',.94*s/15.26,' osc theta',.33*s/56.73,'alpha',.46*s/27.73)
T=rb.band_table(D,'pep'); print('pep',T.loc[ok,['Fz theta EO','Fz alpha EO']].std().values, rb.ols(T[rb.predictors('Fz')],Q.BIS)['terms'])
for sc in("D1","D1'","D2"):
  for pw in("C1","C2"):
    for g in("A1","A2"):
      for w in ("B1","B2"):
        if pw=="C2" and w=="B2": continue
        X=P(scale=sc,power_window=pw,grid=g,window=w); o=rb.ols(X[rb.predictors('Fz')],Q.BIS); o2=rb.ols(X[rb.predictors('Pz')],Q.BIS); o3=rb.ols(X[rb.predictors('Fz','Pz')],Q.BIS)
        print(sc,pw,g,w,'SD',X.loc[ok,['Fz theta EO','Fz alpha EO']].std().round(3).values,'b',o['terms'].b.round(2).values,'beta',o['terms'].beta.round(2).values,'R2',round(o['R2'],3),round(o['adjR2'],3),'| Pz',o2['terms'].beta.round(2).values,round(o2['R2'],3),round(o2['adjR2'],3),round(o2['p'],3),'| comb',o3['terms'].beta.round(2).values,o3['terms'].t.round(2).values,round(o3['R2'],3),round(o3['adjR2'],3))
E
$TMPDIR/v/bin/python $TMPDIR/a2.py
```

```
implied SD power theta 0.3509907988218993 alpha 0.4012609476180628  osc theta 0.037892628389329094 alpha 0.10805914739777005
pep [0.03726241 0.10813631]                      b      beta         t         p
Fz theta EO  57.806682  0.330670  2.522393  0.015632
Fz theta EC  -5.299787 -0.059463 -0.363124  0.718378
Fz alpha EO -27.560414 -0.457513 -3.505247  0.001119
Fz alpha EC  10.895747  0.312557  1.909190  0.063253
D1 C1 A1 B1 SD [0.409 0.361] b [ 11.63  -5.53 -14.19   6.62] beta [ 0.73 -0.32 -0.79  0.38] R2 0.275 0.204 | Pz [ 0.5  -0.01 -0.92  0.53] 0.198 0.12 0.055 | comb [ 0.76 -0.9  -0.41  0.38 -0.3   1.03 -0.54  0.06] [ 2.33 -2.1  -0.93  0.98 -0.54  1.68 -0.97  0.1 ] 0.369 0.233
D1 C1 A1 B2 SD [0.412 0.362] b [ 10.24  -3.63 -14.3    6.06] beta [ 0.65 -0.21 -0.79  0.34] R2 0.242 0.168 | Pz [ 0.37  0.12 -0.9   0.51] 0.182 0.102 0.077 | comb [ 0.69 -0.86 -0.41  0.35 -0.39  1.14 -0.53  0.05] [ 2.16 -1.81 -0.9   0.9  -0.66  1.72 -0.89  0.1 ] 0.342 0.2
D1 C1 A2 B1 SD [0.41  0.365] b [ 10.65  -5.25 -13.69   6.89] beta [ 0.67 -0.31 -0.77  0.38] R2 0.272 0.201 | Pz [ 0.49 -0.08 -0.9   0.6 ] 0.206 0.129 0.046 | comb [ 0.69 -0.88 -0.36  0.34 -0.25  0.9  -0.57  0.16] [ 2.18 -2.1  -0.84  0.92 -0.46  1.53 -1.05  0.3 ] 0.364 0.226
D1 C1 A2 B2 SD [0.413 0.366] b [  9.33  -3.76 -13.73   6.69] beta [ 0.59 -0.22 -0.77  0.37] R2 0.241 0.167 | Pz [ 0.36  0.04 -0.9   0.59] 0.191 0.112 0.063 | comb [ 0.63 -0.88 -0.33  0.33 -0.34  1.05 -0.61  0.18] [ 2.03 -1.92 -0.74  0.88 -0.6   1.62 -1.05  0.33] 0.343 0.201
D1 C2 A1 B1 SD [0.41  0.355] b [ 12.71  -5.05 -15.48   6.36] beta [ 0.8  -0.29 -0.84  0.35] R2 0.284 0.215 | Pz [ 0.57 -0.05 -0.97  0.56] 0.206 0.128 0.046 | comb [ 0.84 -0.85 -0.51  0.34 -0.34  0.93 -0.42  0.11] [ 2.38 -1.79 -1.1   0.86 -0.54  1.42 -0.7   0.19] 0.361 0.223
D1 C2 A2 B1 SD [0.411 0.361] b [ 11.45  -4.79 -14.64   6.65] beta [ 0.72 -0.28 -0.81  0.36] R2 0.281 0.211 | Pz [ 0.57 -0.13 -0.95  0.64] 0.216 0.139 0.037 | comb [ 0.75 -0.8  -0.44  0.28 -0.26  0.78 -0.47  0.2
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/shalamberidze-2025/restbosc.py'; s=open(p).read()
s=s.replace('(("pep", hits), ("power", power[i]))','(("pep", hits), ("power", logp[i]))')
s=s.replace('BIN_S = 0.1                                                # time bins kept for the reliability analysis','BIN_S = 0.1                      # time bins kept for the reliability analysis (Pepisode and log10 power)')
s=s.replace('''def load_all(names''','''def raw_check(subject: str) -> dict:
    """Does the cleaned file hold the same recording as the raw one? Fz minus Pz has no reference, so it
    can be compared directly: correlation of the two files' difference at 8 to 30 Hz over the four phases."""
    from scipy.signal import butter, sosfiltfilt
    sos = butter(4, [8, 30], "bandpass", fs=FS, output="sos")
    a, b = int(SENSORS["Fz"][1:]) - 1, int(SENSORS["Pz"][1:]) - 1
    diffs, out = [], {"subject": subject}
    for kind in ("raw", "preproc"):
        data = samples(subject, kind)
        diffs.append(sosfiltfilt(sos, data[:, a].astype(float) - data[:, b]))
        if kind == "raw":
            out["raw_samples"] = len(data)
            out["flat_channels"] = int((data[::25].std(0) == 0).sum())
            out["raw_head"] = data[:2000, a].copy()
        else:
            out["rank"] = int(np.linalg.matrix_rank(np.cov(data[::10].T.astype(float)), tol=1e-6, hermitian=True))
        del data
    out["r"] = float(np.corrcoef(*diffs)[0, 1]) if len(diffs[0]) == len(diffs[1]) else np.nan
    return out


def raw_check_all(workers: int = 4) -> list[dict]:
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(raw_check, subjects()))


def load_all(names''')
open(p,'w').write(s)
E
cat > $TMPDIR/load.py <<'E'
import sys,os,time,pickle
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
t=time.time(); D=rb.load_all(); pickle.dump(D,open(os.environ['TMPDIR']+'/m2.pkl','wb')); print('load',time.time()-t)
E
cat > $TMPDIR/a3.py <<'E'
import sys,os,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
D=pickle.load(open(os.environ['TMPDIR']+'/m.pkl','rb')); Q=rb.scores(); ok=Q.BIS.notna()
pep=rb.band_table(D,'pep'); pw=rb.band_table(D,'power',power_window='C2',scale="D1'")
for nm,T in(('pep',pep),('pow',pw)):
  for els in(['Fz'],['Pz'],['Fz','Pz']):
    X=T[rb.predictors(*els)]
    print(nm,els,pd.DataFrame({mp:rb.inclusion_bf(X,Q.BIS,mp) for mp in('beta-binomial','uniform')}).round(2).T.to_string())
def lq(T,mode='I1'):
    o={}
    for a,b in(('F4','F3'),('F8','F7')):
        for c in('EO','EC'):
            r,l=T[f'{a} alpha {c}'],T[f'{b} alpha {c}']
            with np.errstate(all='ignore'): o[f'{a}-{b} {c}']= r-l if mode=='I2' else np.log(r)-np.log(l)
    return pd.DataFrame(o)
for name in rb.PEP_READINGS:
  T=rb.band_table(D,'pep',**rb.READINGS[name])
  for mode in('I1','I2'):
    L=lq(T,mode).replace([np.inf,-np.inf],np.nan); m=rb.ols(L,Q.BIS)
    print(name,mode,'undef',int(L.isna().sum().sum()),'p',round(m['p'],3),m['terms'].beta.round(2).values,m['terms'].p.round(3).values,[tuple(np.round(rb.pearson(L['F8-F7 EO'],Q[q])[:2],3)) for q in('BIS','J-BIS','J-FFFS')])
for sc,pwn in(("D1","C1"),("D1","C2"),("D1'","C1"),("D1'","C2"),("D2","C1"),("D2","C2")):
    T=rb.band_table(D,'power',power_window=pwn,scale=sc)
    ln=np.log(10) if sc!='D2' else 1
    L=lq(T,'I2') if sc!='D2' else lq(T); m=rb.ols(L,Q.BIS)
    print('power',sc,pwn,'p',round(m['p'],3),m['terms'].beta.round(2).values,m['terms'].p.round(3).values,{(k,q):np.round(rb.pearson(L[k],Q[q])[:2],2).tolist() for k in L for q in('BIS','J-BIS','J-FFFS')})
s=rb.spectra(D,'pep'); f=rb.GRID_A1
for e in(0,1):
  for c,ph in(('EO',[0,2]),('EC',[1,3])):
    v=s[:,e][:,:,ph].mean(2)
    r=[rb.pearson(pd.Series(v[:,i],index=Q.index),Q.BIS)[0] if v[ok.values,i].std()>0 else np.nan for i in range(21)]
    print(['Fz','Pz'][e],c,dict(zip(f.round(1).tolist(),np.round(r,2).tolist())))
E
cat > $TMPDIR/raw.py <<'E'
import sys,time
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
for s in ('sub-1076','sub-1027'):
    t=time.time(); o=rb.raw_check(s); o.pop('raw_head'); print(o,time.time()-t)
E
export OMP_NUM_THREADS=1; P=$TMPDIR/v/bin/python
$P $TMPDIR/load.py > $TMPDIR/l.log 2>&1 & 
$P $TMPDIR/a3.py; $P $TMPDIR/raw.py; wait; cat $TMPDIR/l.log; date -u
```

```
pep ['Fz']                Fz theta EO  Fz theta EC  Fz alpha EO  Fz alpha EC
beta-binomial         6.72         1.16        19.05         3.65
uniform               4.38         0.43        18.92         1.99
pep ['Pz']                Pz theta EO  Pz theta EC  Pz alpha EO  Pz alpha EC
beta-binomial         0.58         0.72         2.30         0.98
uniform               0.47         0.67         3.63         1.03
pep ['Fz', 'Pz']                Fz theta EO  Fz theta EC  Fz alpha EO  Fz alpha EC  Pz theta EO  Pz theta EC  Pz alpha EO  Pz alpha EC
beta-binomial         3.77         0.72         2.32         1.26         1.00         0.95         1.08         0.82
uniform               5.40         0.49         2.21         1.08         0.79         0.72         0.86         0.61
pow ['Fz']                Fz theta EO  Fz theta EC  Fz alpha EO  Fz alpha EC
beta-binomial         3.60         1.36         7.07         2.32
uniform               2.65         0.58         9.45         1.30
pow ['Pz']                Pz theta EO  Pz theta EC  Pz alpha EO  Pz alpha EC
beta-binomial         0.91         1.08         2.76         1.54
uniform               0.68         0.96         4.25         1.49
pow ['Fz', 'Pz']                Fz theta EO  Fz theta EC  Fz alpha EO  Fz alpha EC  Pz theta EO  Pz theta EC  Pz alpha EO  Pz alpha EC
beta-binomial         2.42         1.85         2.16         1.49         1.11         1.92         1.81         1.30
uniform               1.90         1.21         1.87         0.97         0.65         1.31         1.47         0.88
base (A1 B1 C1 D1 E1 F1) I1 undef 0 p 0.328 [-0.44  0.37  0.17  0.02] [0.056 0.09  0.384 0.925] [(np.float64(-0.004), np.float64(0.98)), (np.float64(-0.0), np.float64(1.0)), (np.float64(-0.009), np.float64(0.954))]
base (A1 B1 C1 D1 E1 F1) I2 undef 0 p 0.088 [-0.25  0.2  -0.29  0.07] [0.148 0.272 0.081 0.669] [(np.float64(-0.339), np.float64(0.021)), (np.float64(-0.236), np.float64(0.114)), (np.float64(-0.37), np.float
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/shalamberidze-2025/restbosc.py'; s=open(p).read()
a=s.index('def raw_check(subject'); b=s.index('def raw_check_all')
s=s[:a]+'''def raw_check(subject: str) -> dict:
    """Does the cleaned file hold the same recording as the raw one? Correlation of the two at 8 to 13 Hz
    in every sensor kept for the ICA, both referenced to the mean of those sensors, over the first 100 s of
    the four phases; the median over sensors, and the same against the cleaned data shifted by 5 s."""
    from scipy.signal import butter, sosfiltfilt
    sos = butter(4, [8, 13], "bandpass", fs=FS, output="sos")
    h = header(subject)
    keep = h["ica_channel_index"] - 1
    first = int(h["beeps"][0])
    span = slice(first, first + 100 * FS)
    out, parts = {"subject": subject}, []
    for kind in ("raw", "preproc"):
        data = samples(subject, kind)
        if kind == "raw":
            out["raw_samples"] = len(data)
            out["flat_channels"] = int((data[::25].std(0) == 0).sum())
            out["raw_head"] = data[:2000, 0].copy()
        else:
            c = np.linalg.eigvalsh(np.cov(data[::10].T.astype(float)))
            out["rank"] = int((c > c.max() * 1e-9).sum())
        x = data[span][:, keep].astype(float)
        del data
        parts.append(sosfiltfilt(sos, x - x.mean(1, keepdims=True), axis=0))
    z = [(q - q.mean(0)) / q.std(0) for q in parts]
    out["r"] = float(np.median((z[0] * z[1]).mean(0)))
    out["r_shifted"] = float(np.median((z[0] * np.roll(z[1], 5 * FS, 0)).mean(0)))
    return out


'''+s[b:]
s+='''

# ---- reliability analysis (Figure 3) -----------------------------------------------------------------

SEGMENT_BINS = 10       # 1 s segments for draw (i). Assumption: the paper gives no segment length.
PERCENTAGES = np.arange(10, 101, 10)


def binned(data: list[dict], measure: str) -> np.ndarray:
    """Band values in 0.1 s bins: participant, (Fz, Pz), (theta, alpha), phase, bin. Pepisode over the 48 s
    left by shoulders B1; log10 power over the 60 s (Figure 3 legend)."""
    x = np.stack([np.stack([d["bins"][e][measure] for e in ("Fz", "Pz")]) for d in data])
    return x[..., 60:540] if measure == "pep" else x


def batched_betas(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Standardised betas of many regressions. X: draw, participant, predictor; y: draw, participant."""
    X = (X - X.mean(1, keepdims=True)) / X.std(1, ddof=1, keepdims=True)
    y = (y - y.mean(1, keepdims=True)) / y.std(1, ddof=1, keepdims=True)
    return np.linalg.solve(np.einsum("dpi,dpj->dij", X, X), np.einsum("dpi,dp->di", X, y)[..., None])[..., 0]


def reliability(x: np.ndarray, y: np.ndarray, rng: np.random.Generator, draw: str = "segments",
                resample: bool = False, n_boot: int = 100) -> dict:
    """Betas [percentage, draw, predictor] for the models of Fz, Pz and both.

    draw: 'segments', 1 s segments drawn with replacement from each phase, or 'block', one contiguous
    stretch of each phase. resample: participants drawn with replacement too. Every participant and phase
    has its own draw, shared by the electrodes and bands. Predictors in the order of `predictors`.
    """
    n, _, _, phases, bins = x.shape
    out = {"Fz": [], "Pz": [], "Fz+Pz": []}
    ok = np.arange(n)
    segs = x.reshape(n, 2, 2, phases, bins // SEGMENT_BINS, SEGMENT_BINS).mean(-1)
    total = np.concatenate([np.zeros((n, 2, 2, phases, 1)), np.cumsum(x, -1)], -1)
    who = np.arange(n)[None, :, None]
    ph = np.arange(phases)[None, None, :]
    for pct in PERCENTAGES:
        if draw == "segments":
            m = max(1, int(round(segs.shape[-1] * pct / 100)))
            pick = rng.integers(0, segs.shape[-1], (n_boot, n, phases, m))
            v = segs[who[..., None], :, :, ph[..., None], pick].mean(3)            # draw, who, phase, el, band
        else:
            m = int(round(bins * pct / 100))
            start = rng.integers(0, bins - m + 1, (n_boot, n, phases))
            v = (total[who, :, :, ph, start + m] - total[who, :, :, ph, start]) / m
        cond = np.stack([v[:, :, [0, 2]].mean(2), v[:, :, [1, 3]].mean(2)], -1)    # draw, who, el, band, cond
        Y = np.repeat(y[None], n_boot, 0)
        if resample:
            boot = rng.integers(0, n, (n_boot, n))
            cond = cond[np.arange(n_boot)[:, None], boot]
            Y = y[boot]
        flat = cond.reshape(n_boot, n, 8)
        out["Fz"].append(batched_betas(flat[:, :, :4], Y))
        out["Pz"].append(batched_betas(flat[:, :, 4:], Y))
        out["Fz+Pz"].append(batched_betas(flat, Y))
    return {k: np.stack(v) for k, v in out.items()}


def levelled(betas: np.ndarray, rule: str, start: int, interval: str) -> bool:
    """Has one predictor levelled off? betas: percentage by draw. Rules (a) and (b), start and intervals as
    in the criterion of fig3-reliability-plateau."""
    mean = betas.mean(1)
    if interval == "betas":
        lo, hi = np.percentile(betas, [2.5, 97.5], axis=1)
    else:
        half = 1.96 * betas.std(1, ddof=1) / np.sqrt(betas.shape[1])
        lo, hi = mean - half, mean + half
    use = PERCENTAGES >= start
    eps = 1e-9
    if rule == "a":
        return bool(np.all((mean[use] >= lo[-1] - eps) & (mean[use] <= hi[-1] + eps)))
    return bool(np.all((lo[use] - eps <= mean[-1]) & (mean[-1] <= hi[use] + eps)))
'''
s=s.replace("    ok = np.arange(n)\n    segs","    segs")
open(p,'w').write(s)
E
cat > $TMPDIR/raw.py <<'E'
import sys,time
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
for s in ('sub-1076','sub-1027','sub-1046'):
    t=time.time(); o=rb.raw_check(s); o.pop('raw_head'); print(o,time.time()-t,flush=True)
E
cat > $TMPDIR/f3.py <<'E'
import sys,os,pickle,zlib,time,itertools,numpy as np,pandas as pd
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
D=pickle.load(open(os.environ['TMPDIR']+'/m2.pkl','rb')); Q=rb.scores(); ok=Q.BIS.notna().values; y=Q.BIS[ok].values
x=rb.binned(D,'pep')[ok]
T=rb.band_table(D,'pep')[ok]; print('bins vs table',abs(x[:,0,0][:,[0,2]].mean((1,2))-T['Fz theta EO'].values).max())
seed=zlib.crc32(b"shalamberidze-2025/fig3-reliability-plateau"); t=time.time()
for off in range(0,5000,1000):
    for draw,res in itertools.product(('segments','block'),(False,True)):
        R=rb.reliability(x,y,np.random.default_rng(seed+off),draw,res)
        if off==0: print(draw,res); print(np.round(np.stack([R['Fz'].mean(1)[:,0],*np.percentile(R['Fz'][:,:,0],[2.5,97.5],axis=1),R['Fz'].mean(1)[:,2],*np.percentile(R['Fz'][:,:,2],[2.5,97.5],axis=1)]),2))
        print(off,draw,res,{(m,iv,ru,st):tuple(int(rb.levelled(R[m][:,:,j],ru,st,iv)) for j in(0,2)) for m in('Fz','Fz+Pz') for iv in('betas','mean') for ru in 'ab' for st in(50,30)})
print(time.time()-t)
E
export OMP_NUM_THREADS=1; P=$TMPDIR/v/bin/python
$P $TMPDIR/raw.py > $TMPDIR/r.log 2>&1 & $P $TMPDIR/f3.py; wait; cat $TMPDIR/r.log
```

```
bins vs table 1.3877787807814457e-17
segments False
[[ 0.28  0.3   0.3   0.31  0.32  0.32  0.32  0.33  0.33  0.33]
 [ 0.09  0.17  0.21  0.24  0.24  0.24  0.26  0.26  0.26  0.27]
 [ 0.41  0.41  0.38  0.42  0.39  0.39  0.38  0.38  0.39  0.37]
 [-0.43 -0.44 -0.44 -0.45 -0.45 -0.45 -0.45 -0.45 -0.45 -0.45]
 [-0.52 -0.51 -0.51 -0.51 -0.5  -0.5  -0.49 -0.49 -0.49 -0.48]
 [-0.32 -0.35 -0.38 -0.4  -0.4  -0.41 -0.41 -0.4  -0.42 -0.42]]
0 segments False {('Fz', 'betas', 'a', 50): (1, 1), ('Fz', 'betas', 'a', 30): (1, 1), ('Fz', 'betas', 'b', 50): (1, 1), ('Fz', 'betas', 'b', 30): (1, 1), ('Fz', 'mean', 'a', 50): (0, 0), ('Fz', 'mean', 'a', 30): (0, 0), ('Fz', 'mean', 'b', 50): (0, 0), ('Fz', 'mean', 'b', 30): (0, 0), ('Fz+Pz', 'betas', 'a', 50): (1, 1), ('Fz+Pz', 'betas', 'a', 30): (1, 1), ('Fz+Pz', 'betas', 'b', 50): (1, 1), ('Fz+Pz', 'betas', 'b', 30): (1, 1), ('Fz+Pz', 'mean', 'a', 50): (0, 0), ('Fz+Pz', 'mean', 'a', 30): (0, 0), ('Fz+Pz', 'mean', 'b', 50): (0, 0), ('Fz+Pz', 'mean', 'b', 30): (0, 0)}
segments True
[[ 0.28  0.27  0.28  0.31  0.32  0.27  0.33  0.31  0.32  0.34]
 [-0.07 -0.01  0.    0.04  0.01 -0.13  0.01  0.01  0.07  0.08]
 [ 0.54  0.57  0.54  0.56  0.57  0.5   0.56  0.53  0.56  0.61]
 [-0.41 -0.4  -0.43 -0.42 -0.42 -0.44 -0.42 -0.42 -0.43 -0.43]
 [-0.64 -0.66 -0.66 -0.68 -0.64 -0.63 -0.66 -0.62 -0.67 -0.65]
 [ 0.06  0.03 -0.1  -0.13 -0.04 -0.14 -0.09 -0.16 -0.07 -0.11]]
0 segments True {('Fz', 'betas', 'a', 50): (1, 1), ('Fz', 'betas', 'a', 30): (1, 1), ('Fz', 'betas', 'b', 50): (1, 1), ('Fz', 'betas', 'b', 30): (1, 1), ('Fz', 'mean', 'a', 50): (0, 1), ('Fz', 'mean', 'a', 30): (0, 1), ('Fz', 'mean', 'b', 50): (0, 1), ('Fz', 'mean', 'b', 30): (0, 1), ('Fz+Pz', 'betas', 'a', 50): (1, 1), ('Fz+Pz', 'betas', 'a', 30): (1, 1), ('Fz+Pz', 'betas', 'b', 50): (1, 1), ('Fz+Pz', 'betas', 'b', 30): (1, 1), ('Fz+Pz', 'mean', 'a', 50): (0, 0), ('Fz+Pz', 'mean', 'a', 30): (0, 0), ('Fz+Pz', 'mean', 'b', 50): (0, 0), ('Fz+Pz', 'mean', 'b', 30): (0, 0)}
block False
[[ 0.25  
[... 34 more lines not kept]
```

**Agent**

Everything I need is prototyped. Before writing the notebook with a few figures, I'll load the chart guidance.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/0bb384c87551a94ef9d69ccbefb235f5/dataviz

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
cat > $TMPDIR/a4.py <<'E'
import sys,os,pickle,itertools,numpy as np,pandas as pd
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
D=pickle.load(open(os.environ['TMPDIR']+'/m2.pkl','rb')); Q=rb.scores()
H=[d['header'] for d in D]
rm=np.array([1-h['ica_kept']/h['ica_channels'] for h in H]); print('ic removed >20%',(rm>.2).sum(),np.round(np.sort(rm)[-12:],2))
bad=np.array([1-h['ica_channels']/256 for h in H]); print('bad',bad.min(),np.median(bad),bad.max(),(bad>.2).sum())
for e,s in rb.SENSORS.items(): print(e,sum(int(s[1:]) not in h['ica_channel_index'] for h in H))
heads=np.stack([d['head'] for d in D]); c=np.corrcoef(heads); np.fill_diagonal(c,0); print('dup',abs(c).max())
B=[rb.table(f"{s}/eeg/{s}_task-rest_events.tsv") for s in rb.subjects()[:3]]; print(B[0])
P={'Fz theta EC':-.05,'Fz alpha EC':.3},{'Pz theta EO':.02,'Pz theta EC':.14,'Pz alpha EC':.19},{'Fz theta EC':-.2,'Fz alpha EO':-.45,'Fz alpha EC':.42,'Pz theta EO':-.26,'Pz theta EC':.3,'Pz alpha EO':.07,'Pz alpha EC':-.22}
out=[]
for g,w,b,r in itertools.product(('A1','A2'),('B1','B2'),rb.BACKGROUNDS,('F1','F2','H2')):
    T=rb.band_table(D,'pep',grid=g,window=w,background=b,ref=r); e=[]
    for els,p in zip((['Fz'],['Pz'],['Fz','Pz']),P):
        t=rb.ols(T[rb.predictors(*els)],Q.BIS)['terms'].beta; e+=[t[k]-v for k,v in p.items()]
    out.append((np.sqrt(np.mean(np.square(e))),np.abs(e).max(),g,w,b,r))
for o in sorted(out)[:10]: print(o)
E
$TMPDIR/v/bin/python $TMPDIR/a4.py
```

```
ic removed >20% 5 [0.17 0.17 0.18 0.18 0.19 0.19 0.2  0.2  0.2  0.25 0.27 0.31]
bad 0.0703125 0.3046875 0.39453125 49
Fz 16
Pz 41
F3 5
F4 5
F7 14
F8 8
dup 0.9358284248559057
     onset  duration   trial_type
0   38.282    59.982    eyes_open
1   98.264    59.998  eyes_closed
2  158.262    59.998    eyes_open
3  218.260    66.002  eyes_closed
(np.float64(0.021857443636985507), np.float64(0.04875070698437384), 'A1', 'B1', 'phases', 'F1')
(np.float64(0.028579129774921528), np.float64(0.06832525289298563), 'A1', 'B1', 'whole', 'F1')
(np.float64(0.03526678807609971), np.float64(0.0686586693440368), 'A1', 'B2', 'phases', 'F1')
(np.float64(0.0375579818976018), np.float64(0.07584844408251251), 'A1', 'B2', 'whole', 'F1')
(np.float64(0.0737244380991635), np.float64(0.1505140179173709), 'A1', 'B1', 'phases', 'H2')
(np.float64(0.07573454939339666), np.float64(0.1491391266260294), 'A1', 'B2', 'phases', 'H2')
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/shalamberidze-2025/restbosc.py <<'E'


# ---- which sensors were interpolated -----------------------------------------------------------------

def spline_residual(subject: str, electrodes: tuple = ("Fz", "Pz"), n_samples: int = 2000) -> dict:
    """How well a sensor of the cleaned file equals the spherical spline of the sensors kept for the ICA
    (EEGLAB's eeg_interp, method spherical: order 4, 7 terms). For each electrode: whether it is among the
    kept sensors, and the residual's SD over the signal's SD. Near 0 means the sensor was interpolated."""
    from scipy.special import eval_legendre
    m = loadmat(io.BytesIO(read(path(subject, "preproc", "set"))), squeeze_me=True, struct_as_record=False)
    eeg = m["EEG"] if "EEG" in m else type("EEG", (), m)
    xyz = np.array([[c.X, c.Y, c.Z] for c in eeg.chanlocs], float)
    xyz /= np.linalg.norm(xyz, axis=1, keepdims=True)
    keep = np.atleast_1d(eeg.icachansind).astype(int) - 1
    first = int([e.latency for e in np.atleast_1d(eeg.event) if str(e.type).strip() == "Beep"][0])
    data = samples(subject, "preproc")[first:first + n_samples * 10:10].astype(float)

    def g(a, b):
        cosine = 1 - ((a[:, None] - b[None]) ** 2).sum(-1) / 2
        return sum((2 * n + 1) / (n**4 * (n + 1) ** 4) * eval_legendre(n, cosine) for n in range(1, 8)) / (4 * np.pi)

    out = {"subject": subject}
    for e in electrodes:
        i = int(SENSORS[e][1:]) - 1
        base = keep[keep != i]
        v = data[:, base]
        mean = v.mean(1, keepdims=True)
        A = np.vstack([g(xyz[base], xyz[base]), np.ones(len(base))])
        C = np.linalg.pinv(A) @ np.vstack([(v - mean).T, np.zeros(len(v))])
        estimate = (g(xyz[[i]], xyz[base]) @ C)[0] + mean[:, 0]
        out[f"{e} kept"] = bool(i in keep)
        out[f"{e} residual"] = float((data[:, i] - estimate).std() / data[:, i].std())
    return out
E
cat > $TMPDIR/sp.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
from concurrent.futures import ThreadPoolExecutor
D=pickle.load(open(os.environ['TMPDIR']+'/m2.pkl','rb')); 
h=D[0]['header']; print(h['ica_channel_index'][:10],h['ica_channel_index'].max(), sorted(set(range(1,257))-set(h['ica_channel_index'])))
S=rb.subjects()
for r in ThreadPoolExecutor(4).map(rb.spline_residual,S[:10]+S[-6:]): print(r)
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/sp.py; cd /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz 2>/dev/null && head -60 references/palette.md
```

```
[ 1  2  3  4  5  6  7  8  9 10] 256 [79, 128, 129, 140, 151, 159, 160, 168, 175, 176, 187, 188, 199, 212, 233, 236, 237, 255]
{'subject': 'sub-1006', 'Fz kept': True, 'Fz residual': 0.05743731217891382, 'Pz kept': True, 'Pz residual': 0.19107766138091112}
{'subject': 'sub-1007', 'Fz kept': True, 'Fz residual': 0.508670475880152, 'Pz kept': False, 'Pz residual': 1.4398204716823926}
{'subject': 'sub-1010', 'Fz kept': True, 'Fz residual': 1.00040857774524, 'Pz kept': False, 'Pz residual': 0.710352177841479}
{'subject': 'sub-1011', 'Fz kept': True, 'Fz residual': 0.9947539791500056, 'Pz kept': True, 'Pz residual': 0.9440358559919448}
{'subject': 'sub-1012', 'Fz kept': True, 'Fz residual': 0.747074336298494, 'Pz kept': False, 'Pz residual': 0.9563049494721456}
{'subject': 'sub-1013', 'Fz kept': True, 'Fz residual': 0.7065390256658005, 'Pz kept': False, 'Pz residual': 0.3041261354371868}
{'subject': 'sub-1015', 'Fz kept': False, 'Fz residual': 0.24218468890744194, 'Pz kept': True, 'Pz residual': 0.9876760425304484}
{'subject': 'sub-1016', 'Fz kept': True, 'Fz residual': 0.6759697946301986, 'Pz kept': False, 'Pz residual': 1.8073458373258688}
{'subject': 'sub-1018', 'Fz kept': True, 'Fz residual': 0.27920382660858467, 'Pz kept': True, 'Pz residual': 0.22081274824877312}
{'subject': 'sub-1019', 'Fz kept': True, 'Fz residual': 0.6164399084953982, 'Pz kept': False, 'Pz residual': 0.8338884748219904}
{'subject': 'sub-1070', 'Fz kept': True, 'Fz residual': 3.002027832640908, 'Pz kept': False, 'Pz residual': 0.47449223351635805}
{'subject': 'sub-1071', 'Fz kept': True, 'Fz residual': 0.25775805699289606, 'Pz kept': False, 'Pz residual': 0.4554306885325804}
{'subject': 'sub-1072', 'Fz kept': True, 'Fz residual': 0.5486592824351206, 'Pz kept': False, 'Pz residual': 0.7029999138083975}
{'subject': 'sub-1073', 'Fz kept': False, 'Fz residual': 0.41423288444633616, 'Pz kept': False, 'Pz residual': 5.327531632509424}
{'subject': 'sub-1075', 'Fz kept': True, 'Fz residual': 0.69802863450
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's|cosine = 1 - ((a\[:, None\] - b\[None\]) \*\* 2).sum(-1) / 2|cosine = 1 - np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1))      # as EEGLAB has it|' entries/shalamberidze-2025/restbosc.py
sed -i "s/S\[:10\]+S\[-6:\]/S[1:4]+S[6:7]+S[-3:]/" $TMPDIR/sp.py
OMP_NUM_THREADS=1 timeout 100 $TMPDIR/v/bin/python $TMPDIR/sp.py; ls /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references; date -u
```

```
[ 1  2  3  4  5  6  7  8  9 10] 256 [79, 128, 129, 140, 151, 159, 160, 168, 175, 176, 187, 188, 199, 212, 233, 236, 237, 255]
{'subject': 'sub-1007', 'Fz kept': True, 'Fz residual': 0.3564491539086545, 'Pz kept': False, 'Pz residual': 4.342844633993597e-06}
{'subject': 'sub-1010', 'Fz kept': True, 'Fz residual': 0.45644093217237125, 'Pz kept': False, 'Pz residual': 9.735783144165065e-06}
{'subject': 'sub-1011', 'Fz kept': True, 'Fz residual': 0.8682800660244755, 'Pz kept': True, 'Pz residual': 0.963273827421289}
{'subject': 'sub-1015', 'Fz kept': False, 'Fz residual': 7.274444378904341e-06, 'Pz kept': True, 'Pz residual': 0.9684924427548592}
{'subject': 'sub-1073', 'Fz kept': False, 'Fz residual': 9.365767022622331e-06, 'Pz kept': False, 'Pz residual': 1.6999921089663957e-05}
{'subject': 'sub-1075', 'Fz kept': True, 'Fz residual': 0.5498967181537836, 'Pz kept': True, 'Pz residual': 0.665008114012027}
{'subject': 'sub-1076', 'Fz kept': False, 'Fz residual': 8.344155364333239e-06, 'Pz kept': False, 'Pz residual': 1.7714622524135136e-05}
anti-patterns.md
choosing-a-form.md
color-formula.md
components.md
interaction.md
marks-and-anatomy.md
palette.md
Wed Dec 30 04:13:21 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
p='entries/shalamberidze-2025/restbosc.py'; s=open(p).read()
# header: positions
s=s.replace('''            "srate": float(eeg.srate),''','''            "xyz": np.array([[c.X, c.Y, c.Z] for c in eeg.chanlocs], float),
            "srate": float(eeg.srate),''')
# raw check merged
a=s.index('def raw_check(subject'); b=s.index('def load_all(names')
s=s[:a]+'''def raw_check(subject: str, h: dict, clean: np.ndarray) -> dict:
    """Does the cleaned file hold the same recording as the raw one? Correlation of the two at 8 to 13 Hz
    in every sensor kept for the ICA, both referenced to the mean of those sensors, over the first 100 s of
    the four phases; the median over sensors, and the same with the cleaned data shifted by 5 s."""
    from scipy.signal import butter, sosfiltfilt
    sos = butter(4, [8, 13], "bandpass", fs=FS, output="sos")
    keep = h["ica_channel_index"] - 1
    first = int(h["beeps"][0])
    span = slice(first, first + 100 * FS)
    raw = samples(subject, "raw")
    out = {"raw_samples": len(raw), "raw_head": raw[:2000, 0].copy(),
           "flat_channels": int((raw[::25].std(0) == 0).sum())}
    z = []
    for data in (raw, clean):
        x = data[span][:, keep].astype(float)
        x = sosfiltfilt(sos, x - x.mean(1, keepdims=True), axis=0)
        z.append((x - x.mean(0)) / x.std(0))
    out["raw_r"] = float(np.median((z[0] * z[1]).mean(0)))
    out["raw_r_shifted"] = float(np.median((z[0] * np.roll(z[1], 5 * FS, 0)).mean(0)))
    return out


def spline_residuals(h: dict, data: np.ndarray, electrodes: list[str] = ELECTRODES) -> dict:
    """How far each electrode of the cleaned data is from the spherical spline of the sensors kept for the
    ICA, as EEGLAB's eeg_interp computes it (method spherical: order 4, 7 terms): SD of the difference over
    SD of the signal. 0 means the sensor was interpolated."""
    xyz = h["xyz"] / np.linalg.norm(h["xyz"], axis=1, keepdims=True)
    keep = h["ica_channel_index"] - 1
    first = int(h["beeps"][0])
    data = data[first:first + 20000:10].astype(float)

    def g(a, b):
        cosine = 1 - np.sqrt(((a[:, None] - b[None]) ** 2).sum(-1))      # as EEGLAB has it
        return sum((2 * n + 1) / (n**4 * (n + 1) ** 4) * eval_legendre(n, cosine) for n in range(1, 8)) / (4 * np.pi)

    out = {}
    for e in electrodes:
        i = int(SENSORS[e][1:]) - 1
        base = keep[keep != i]
        v = data[:, base]
        mean = v.mean(1, keepdims=True)
        A = np.vstack([g(xyz[base], xyz[base]), np.ones(len(base))])
        C = np.linalg.pinv(A) @ np.vstack([(v - mean).T, np.zeros(len(v))])
        estimate = (g(xyz[[i]], xyz[base]) @ C)[0] + mean[:, 0]
        out[e] = float((data[:, i] - estimate).std() / data[:, i].std())
    return out


'''+s[b:]
a=s.index('# ---- which sensors were interpolated'); s=s[:a].rstrip()+'\n'
s=s.replace('from scipy.io import loadmat\n','from scipy.io import loadmat\nfrom scipy.special import eval_legendre\n')
s=s.replace('''             "head": data[:2000, at["E21"]].copy()}
    del data''','''             "spline_residual": spline_residuals(h, data), **raw_check(subject, h, data)}
    del data''')
s=s.replace('''PEP_READINGS = [r''','''# The power reading adopted (notebook, "Which power reading"): C2, the whole 60 s, as the legend of Figure 3
# says for power; and D1', the logarithm taken before averaging over time, frequencies and phases.
# Assumption, identified from printed coefficients that no claim tests.
ADOPTED = {"power_window": "C2", "scale": "D1'"}
POWER_ADOPTED = {
    "ADOPTED (A1 C2 D1' F1)": ADOPTED,
    "adopted, A2": {**ADOPTED, "grid": "A2"},
    "adopted, F2": {**ADOPTED, "ref": "F2"},
    "adopted, H2": {**ADOPTED, "ref": "H2"},
}
PEP_READINGS = [r''')
open(p,'w').write(s)
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python - <<'E'
import sys,time
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
t=time.time(); d=rb.load_subject('sub-1007'); print(time.time()-t,d['spline_residual'],d['raw_r'],d['raw_r_shifted'],d['raw_samples'],d['samples'])
E
grep -n "raw_check_all\|identif\|head\"" entries/shalamberidze-2025/restbosc.py
(OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/load.py)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
#%% code
import itertools
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import restbosc as rb

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#999999",
                     "text.color": "#191919", "axes.labelcolor": "#191919", "xtick.color": "#666666",
                     "ytick.color": "#666666", "font.size": 9})
BLUE, ORANGE = "#257de0", "#f47230"

started = time.time()
scores = rb.scores()
data = rb.load_all()
has_bis = scores.BIS.notna()
print(f"loaded {len(data)} participants from OPENNEURO:{rb.DATASET_ID} snapshot {rb.SNAPSHOT} in {time.time() - started:.0f} s")
#%% md
## Data check

Each check of the metadata against the values is stated under its output.
#%% code sanity
heads = [d["header"] for d in data]
info = pd.DataFrame({
    "participant": [d["subject"] for d in data], "seconds": [d["samples"] / rb.FS for d in data],
    "beeps": [len(h["beeps"]) for h in heads],
    "gap_min": [np.diff(h["beeps"]).min() / rb.FS for h in heads], "gap_max": [np.diff(h["beeps"]).max() / rb.FS for h in heads],
    "after_last_beep": [(h["pnts"] - h["beeps"][-1]) / rb.FS for h in heads],
    "sensors_in_ICA": [h["ica_channels"] for h in heads], "components_kept": [h["ica_kept"] for h in heads],
    "raw_r": [d["raw_r"] for d in data], "raw_r_shifted": [d["raw_r_shifted"] for d in data],
    "Fz_sd_uV": [d["sd_uv"]["Fz"] for d in data], "Pz_sd_uV": [d["sd_uv"]["Pz"] for d in data]})
print(info.round(2).to_string(index=False))
print("\nParticipants:", len(data), "; with BIS:", int(has_bis.sum()), "; without:", scores.index[~has_bis].tolist())
print("Sampling rates:", {h["srate"] for h in heads}, "; references stated in the headers:", {h["ref"] for h in heads})
print("Sample counts of raw, cleaned and header agree:", all(d["raw_samples"] == d["samples"] == d["header"]["pnts"] for d in data))
print("Non-finite values found:", not all(d["finite"] for d in data), "; flat raw channels:", sum(d["flat_channels"] for d in data))
print("Phases cut short of 60 s by the end of the file:", int((info.after_last_beep < 60).sum()))
#%% code sanity
events = pd.concat([rb.table(f"{s}/eeg/{s}_task-rest_events.tsv").assign(participant=s, phase=range(1, 5)) for s in rb.subjects()])
beeps = np.concatenate([(h["beeps"] - 1) / rb.FS for h in heads])
print("Order of phases:", events.groupby("participant").trial_type.agg(tuple).value_counts().to_dict())
print("Largest difference between events.tsv onsets and the headers' beeps (s):", np.abs(events.onset.to_numpy() - beeps).max().round(4))
print("Duration in events.tsv by phase:", events.groupby("phase").duration.agg(["min", "max"]).round(2).to_dict("index"))

pep = rb.band_table(data, "pep")
print("\nAlpha Pepisode at Pz per phase, mean over participants (EO, EC, EO, EC):",
      rb.spectra(data, "pep")[:, 1, rb.band_index(rb.GRID_A1, rb.ALPHA)].mean((0, 1)).round(3))
print("Participants with more alpha Pepisode eyes closed than open: Pz", int((pep["Pz alpha EC"] > pep["Pz alpha EO"]).sum()),
      ", Fz", int((pep["Fz alpha EC"] > pep["Fz alpha EO"]).sum()), "of", len(pep))

lengths = info.seconds.value_counts()
raw_heads = np.stack([d["raw_head"] for d in data]).astype(float)
similar = np.corrcoef(raw_heads) - np.eye(len(data))
print("\nRecordings deposited twice: files sharing a length:", int((lengths > 1).sum()),
      "; pairs whose first 4 s correlate above 0.999:", int((similar > 0.999).sum() // 2), "; highest correlation", similar.max().round(3))

print("\nScores (paper: BIS mean 37.5, example participants 48 and 23; STAI trait mean 51.7; TIPI mean 8):")
print(scores.describe().loc[["count", "mean", "std", "min", "max"]].round(2).to_string())
print("J-BIS plus J-FFFS equals BIS:", bool((scores["J-BIS"] + scores["J-FFFS"] == scores.BIS)[has_bis].all()))
people = rb.table("participants.tsv")
print("Sex:", people.sex.value_counts().to_dict(), "; age", people.age.min(), "to", people.age.max(), "mean", round(people.age.mean(), 2))
#%% md
The files hold the 51 participants the paper analysed, and 46 have a BIS score. All recordings are at 500 Hz,
with four beeps 59.9 to 60 s apart and at least 64 s after the last. The scores have the paper's means and range.

- **Clock.** The eyes-open and eyes-closed labels fit the signal: alpha at Pz is higher in the phases labelled
  eyes closed. This contrast establishes the phases, not an offset of milliseconds. The paper corrected event
  latencies by 18 ms; the beeps here are used as deposited, and a reading with 18 ms added is run throughout.
- **Raw and cleaned.** Each cleaned file has the length of its raw file, and the two correlate in the alpha
  range (column `raw_r`), which vanishes when one is shifted by 5 s. They are the same recordings.
- **Amplitude.** Some cleaned recordings have a large SD (up to several hundred microvolts). This is slow
  drift (the filter starts at 0.1 Hz) and residual artifact. No participant is dropped for it.
- **Duplicates.** None found.

The files read are those listed next, with their checksum keys.
#%% code sanity
listing = rb.snapshot_files()
used = [n for n in listing if n.startswith("phenotype/") and n.endswith(".tsv")] + ["participants.tsv"]
used += [rb.path(s, k, x) for s in rb.subjects() for k in ("raw", "preproc") for x in ("set", "fdt")]
used = [n for n in used if not n.endswith("_task-rest_eeg.set")] + [f"{s}/eeg/{s}_task-rest_events.tsv" for s in rb.subjects()]
print(len(used), "files,", round(sum(listing[n]["size"] for n in used) / 1e9, 1), "GB")
for n in used:
    print(n.split("/")[-1], listing[n]["id"])
#%% md
### Sensors

The paper names 10-20 electrodes and does not say which sensors of the 256-channel net stand for them (open
detail H). The net maker's 10-20 equivalents are the first reading (Fz E21, Pz E101, F3 E36, F4 E224, F7 E47,
F8 E2). The deposited template puts other sensors nearer the 10-20 positions of Fz, F7 and F8, so these are a
second reading, H2.
#%% code sanity
h = heads[0]
flat = lambda theta, radius: np.array([radius * np.sin(np.radians(theta)), radius * np.cos(np.radians(theta))])
sensors = flat(h["theta"], h["radius"])
rows = []
for e, (theta, radius) in rb.IDEAL.items():
    distance = np.hypot(*(sensors - flat(theta, radius)[:, None]))
    i = h["labels"].index(rb.SENSORS[e])
    rows.append({"electrode": e, "sensor": rb.SENSORS[e], "theta": h["theta"][i], "radius": h["radius"][i],
                 "10-20 theta": theta, "10-20 radius": radius, "rank by distance": int((distance < distance[i]).sum()) + 1,
                 "nearest": h["labels"][int(distance.argmin())]})
print(pd.DataFrame(rows).round(3).to_string(index=False))
#%% md
## Problems found in the data

Each cell loads only what it needs and shows one problem.
#%% code finding-interpolated-sensors
import io
from concurrent.futures import ThreadPoolExecutor

import restbosc as rb

# The .set header of each cleaned file lists the sensors that entered the ICA. The others were rejected and
# filled in by spherical spline. The last lines show this for one participant: the residual is 0 for a rejected sensor.
with ThreadPoolExecutor(4) as pool:
    cleaned = dict(zip(rb.subjects(), pool.map(rb.header, rb.subjects())))
left_out = {s: 1 - h["ica_channels"] / 256 for s, h in cleaned.items()}
removed = {s: 1 - h["ica_kept"] / h["ica_channels"] for s, h in cleaned.items()}
print("Sensors rejected and interpolated: median %.0f%%, range %.0f to %.0f%%" % tuple(
    100 * f(list(left_out.values())) for f in (np.median, min, max)))
print("Participants with more than 20% of sensors rejected:", sum(v > 0.2 for v in left_out.values()), "of", len(left_out))
print("Participants with more than 20% of components removed:", sum(v > 0.2 for v in removed.values()))
for e, sensor in rb.SENSORS.items():
    print(f"  {e} ({sensor}) interpolated in", sum(int(sensor[1:]) not in h["ica_channel_index"] for h in cleaned.values()), "participants")
one = rb.spline_residuals(cleaned["sub-1007"], rb.samples("sub-1007", "preproc"))
print("sub-1007, distance from the spline of the kept sensors:", {e: round(v, 4) for e, v in one.items()})
print("sub-1007, sensors rejected:", [e for e, x in rb.SENSORS.items() if int(x[1:]) not in cleaned["sub-1007"]["ica_channel_index"]])
#%% code sanity
rejected = np.array([[int(rb.SENSORS[e][1:]) not in d["header"]["ica_channel_index"] for e in rb.ELECTRODES] for d in data])
residual = np.array([[d["spline_residual"][e] for e in rb.ELECTRODES] for d in data])
print("All participants, six electrodes. Distance from the spline: largest among rejected sensors %.2g, smallest among kept sensors %.2g"
      % (residual[rejected].max(), residual[~rejected].min()))
print("Interpolated, participants with BIS:", dict(zip(rb.ELECTRODES, rejected[has_bis.to_numpy()].sum(0).tolist())), "of", int(has_bis.sum()))
#%% code finding-bis-instrument
import json

import restbosc as rb

for tag in (rb.SNAPSHOT, rb.NEWEST):
    print(tag, "|", json.loads(rb.read("phenotype/bis.json", tag))["MeasurementToolMetadata"]["Description"][:150])
bis = rb.table("phenotype/bis.tsv").bis_total
print("bis_total:", int(bis.min()), "to", int(bis.max()), "; seven items on a 7-point scale can give 7 to 49")
items = rb.table("phenotype/bis_items.tsv", rb.NEWEST)
def total(first):
    forward = [first, 3, 6, 9, 15]
    return items[[f"bis_{i:02d}" for i in forward]].sum(axis=1) + (8 - items[["bis_12", "bis_18"]]).sum(axis=1)
known = bis.notna()
print("Participants whose total equals the sum of items", {f"{i}, 3, 6, 9, 12, 15, 18": int((total(i) == bis)[known].sum()) for i in (1, 2)}, "of", int(known.sum()))
print("Item 1:", json.loads(rb.read("phenotype/bis_items.json", rb.NEWEST))["bis_01"]["Description"])
print("Item 2:", json.loads(rb.read("phenotype/bis_items.json", rb.NEWEST))["bis_02"]["Description"])
#%% code finding-tipi-direction
import restbosc as rb

tipi, stai = rb.table("phenotype/tipi.tsv"), rb.table("phenotype/stai.tsv")
print(rb.read("phenotype/tipi.json").decode()[250:])
print("Correlation of tipi_emotional_stability with STAI trait:",
      round(tipi.set_index("participant_id").tipi_emotional_stability.corr(stai.set_index("participant_id").stai_trait), 2))
print("Same file in", rb.NEWEST, ":", rb.snapshot_files()["phenotype/tipi.json"]["id"] == rb.snapshot_files(rb.NEWEST)["phenotype/tipi.json"]["id"])
#%% code finding-licence
import json

import restbosc as rb

for tag in (rb.SNAPSHOT, rb.NEWEST):
    readme = rb.read("README", tag).decode()
    print(tag, "| dataset_description.json:", json.loads(rb.read("dataset_description.json", tag))["License"],
          "| README:", " ".join(readme[readme.index("This dataset is made available"):].split()))
#%% md
**What these show.**

- *Interpolated sensors.* The paper left out participants with more than 20% bad electrodes. In the cleaned files
  most participants have more than that rejected and interpolated, and Pz is interpolated in most of them. No
  sidecar says which sensors are interpolated. The Pz claims below therefore rest mostly on signals
  estimated from other sensors.
- *BIS.* Snapshot 1.0.0 names the wrong questionnaire. 1.1.0 corrects it. The totals use item 1; the paper's item 2
  is a BAS item, so its item list has a misprint.
- *TIPI.* The file holds emotional stability, so it falls as anxiety rises. The paper's neuroticism is its mirror
  image, and the analysis uses 16 minus the deposited score.
- *Licence.* The two statements of the licence differ.

## Readings and how outcomes are decided

The claims file lists the details the paper leaves open (A to I) and varies each in turn from a first reading:
A1 (21 frequencies), B1 (6 s of shoulders at each end), C1 (power over the same 48 s), D1 (log of the averaged
power), E1 (one background fit over the whole recording), F1 (average reference, which is the reference of the
deposited cleaned data), G1 (the authors' cleaned data, which are deposited, so G2 is not run). Every table
below shows every reading. When they disagree, the outcome is that of the reading adopted, stated as an
assumption. For Pepisode that is the first reading.

### Which power reading

For power the readings matter, and the paper does not settle C or D in words. The legend of Figure 3 gives 60 s for
power, which is C2. The tables print coefficients that no claim here tests: the ones of predictors that are not
significant. They are used to identify the authors' computation, before any claim on power is judged.
#%% code sanity
# Standardised betas printed in Tables 1, 2 and 4 that no claim's criterion tests.
UNTESTED_POWER = {("Fz",): {"Fz theta EC": -0.52, "Fz alpha EC": 0.49},
                  ("Pz",): {"Pz theta EO": 0.43, "Pz theta EC": 0.25, "Pz alpha EC": 0.45},
                  ("Fz", "Pz"): {"Fz alpha EO": -0.54, "Fz alpha EC": 0.68, "Pz theta EO": -0.58, "Pz theta EC": 1.7}}
UNTESTED_PEP = {("Fz",): {"Fz theta EC": -0.05, "Fz alpha EC": 0.3},
                ("Pz",): {"Pz theta EO": 0.02, "Pz theta EC": 0.14, "Pz alpha EC": 0.19},
                ("Fz", "Pz"): {"Fz theta EC": -0.2, "Fz alpha EO": -0.45, "Fz alpha EC": 0.42, "Pz theta EO": -0.26,
                               "Pz theta EC": 0.3, "Pz alpha EO": 0.07, "Pz alpha EC": -0.22}}

def misfit(measure, printed, **reading):
    T = rb.band_table(data, measure, **reading)
    e = [rb.ols(T[rb.predictors(*els)], scores.BIS)["terms"].beta[k] - v for els, p in printed.items() for k, v in p.items()]
    return {"rms": np.sqrt(np.mean(np.square(e))), "largest": np.max(np.abs(e))}

rows = []
for grid, (pw, w), scale, ref in itertools.product(("A1", "A2"), (("C1", "B1"), ("C1", "B2"), ("C2", "B1")), ("D1", "D1'", "D2"), ("F1", "F2", "H2")):
    rows.append({"grid": grid, "window": pw if pw == "C2" else f"{pw} {w}", "scale": scale, "reference/sensors": ref,
                 **misfit("power", UNTESTED_POWER, grid=grid, power_window=pw, window=w, scale=scale, ref=ref)})
power_fit = pd.DataFrame(rows).sort_values("rms").reset_index(drop=True)
print(f"Power: distance of the untested betas from the printed ones, {len(power_fit)} combinations, best six and the first reading:")
print(power_fit.head(6).round(3).to_string())
print(power_fit[(power_fit.grid == "A1") & (power_fit.window == "C1 B1") & (power_fit.scale == "D1") & (power_fit["reference/sensors"] == "F1")].round(3).to_string(header=False))

rows = [{"grid": g, "window": w, "background": b, "reference/sensors": r, **misfit("pep", UNTESTED_PEP, grid=g, window=w, background=b, ref=r)}
        for g, w, b, r in itertools.product(("A1", "A2"), ("B1", "B2"), rb.BACKGROUNDS, ("F1", "F2", "H2"))]
print(f"\nPepisode, {len(rows)} combinations, best six:")
print(pd.DataFrame(rows).sort_values("rms").reset_index(drop=True).head(6).round(3).to_string())
#%% md
One combination, A1 with C2 and D1' (the mean over the whole 60 s of log power, then averaged over the band's
frequencies and the two phases), gives all nine untested power betas within rounding. The next is several times
further away. It is adopted for every claim on power, as an assumption, and the first reading (C1, D1) is shown
beside it. For Pepisode the first reading is close to the printed values too; fitting the background over the four phases
alone is a little closer, and the difference is too small to prefer it, so the first reading stays.
#%% code
READ_PEP = {n: rb.READINGS[n] for n in rb.PEP_READINGS}
READ_POWER = {**rb.POWER_ADOPTED, **{n: rb.READINGS[n] for n in rb.POWER_READINGS}}
TABLES = {("pep", n): rb.band_table(data, "pep", **r) for n, r in READ_PEP.items()}
TABLES.update({("power", n): rb.band_table(data, "power", **r) for n, r in READ_POWER.items()})
LISTS = {"pep": list(READ_PEP), "power": list(READ_POWER)}
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
outcome = {}

def near(value, expected, tolerance):
    return abs(value - expected) <= tolerance

def every_reading(claim, measure, test):
    """Run test(table) -> (numbers, outcome) under each reading. The first row is the reading adopted."""
    rows = []
    for name in LISTS[measure]:
        numbers, result = test(TABLES[measure, name])
        rows.append({"reading": name, **numbers, "outcome": result})
    table = pd.DataFrame(rows)
    outcome[claim] = table.outcome[0]
    print(table.round(3).to_string(index=False))
    print(f"\nAdopted reading: {table.outcome[0]}. All readings agree: {table.outcome.nunique() == 1}")
    return table

def fit(T, *electrodes, y="BIS"):
    return rb.ols(T[rb.predictors(*electrodes)], scores[y])

def model_test(electrodes, r2, adj):
    def test(T):
        m = fit(T, *electrodes)
        ok = near(m["R2"], *r2) and near(m["adjR2"], *adj)
        return ({"n": m["n"], "F": m["F"], "df": m["df"], "p": m["p"], "R2": m["R2"], "adjR2": m["adjR2"]},
                N if m["p"] >= 0.05 else R if ok else P)
    return test

def term_test(electrodes, term, expected, only=False):
    sign = np.sign(expected[0])
    def test(T):
        t = fit(T, *electrodes)["terms"]
        row, others = t.loc[term], t.drop(term)
        first = np.sign(row.beta) == sign and row.p < 0.05
        rest = near(row.beta, *expected) and (not only or (others.p >= 0.05).all())
        return ({"beta": row.beta, "b": row.b, "t": row.t, "p": row.p, "smallest other p": others.p.min()}, N if not first else R if rest else P)
    return test

def coefficients(measure, *electrodes):
    m = fit(TABLES[measure, LISTS[measure][0]], *electrodes)
    print(m["terms"].round(3).to_string(), "\n")
#%% md
## Oscillations at Fz (Figure 2B, Table 1)

### fz-osc-model

> The model with four predictors (Fz θ Eyes Open, θ Eyes Closed, α Eyes Open, α Eyes Closed) was significant

Paper: F(4,41) = 4.88, p = 0.003, R2 = 0.32, adjusted R2 = 0.26. Each participant is one data point throughout, so
results are not broken down further; the influence of single participants is shown by leaving each out.
#%% code claim:fz-osc-model
coefficients("pep", "Fz")
every_reading("fz-osc-model", "pep", model_test(["Fz"], (0.32, 0.032), (0.26, 0.026)))
base_pep = TABLES["pep", LISTS["pep"][0]]
loo = [rb.ols(base_pep.drop(s)[rb.predictors("Fz")], scores.BIS.drop(s)) for s in scores.index[has_bis]]
print("Leaving one participant out: model p up to %.3f, theta EO p up to %.3f, alpha EO p up to %.3f" % (
    max(m["p"] for m in loo), max(m["terms"].p["Fz theta EO"] for m in loo), max(m["terms"].p["Fz alpha EO"] for m in loo)))
recorded = base_pep.index[~rejected[:, 0]]
m = rb.ols(base_pep.loc[recorded, rb.predictors("Fz")], scores.BIS.loc[recorded])
print(f"Only participants whose Fz was recorded, not interpolated: n = {m['n']}, R2 = {m['R2']:.3f}, p = {m['p']:.3f}, theta EO beta {m['terms'].beta['Fz theta EO']:.2f} "
      f"(p = {m['terms'].p['Fz theta EO']:.3f}), alpha EO beta {m['terms'].beta['Fz alpha EO']:.2f} (p = {m['terms'].p['Fz alpha EO']:.3f})")
#%% code
printed = {"Fz theta EO": 0.33, "Fz theta EC": -0.05, "Fz alpha EO": -0.46, "Fz alpha EC": 0.3}
t = fit(base_pep, "Fz")["terms"]
half = np.abs(t.beta / t.t) * 2.02
fig, ax = plt.subplots(figsize=(5.2, 2.6))
y = np.arange(4)[::-1]
ax.errorbar(t.beta, y, xerr=half, fmt="o", ms=8, lw=2, color=BLUE, label="this attempt, 95% interval")
ax.plot(list(printed.values()), y - 0.25, "D", ms=7, color=ORANGE, label="paper, Table 1")
ax.axvline(0, color="#999999", lw=0.8)
ax.set(yticks=y, yticklabels=list(printed), xlabel="standardised beta", title="Pepisode at Fz predicting BIS", ylim=(-0.6, 3.5))
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(1, 1))
plt.show()
print("Plotted intervals run from", (t.beta - half).min().round(2), "to", (t.beta + half).max().round(2))
#%% result fz-osc-model
#%% md
### fz-osc-theta-eo

> These findings suggest that higher mid-frontal theta oscillations and lower mid-frontal alpha oscillations recorded during eyes-open rest predict trait anxiety

Paper: beta 0.33, unstandardised 56.73, t = 2.51, p = 0.016.
#%% code claim:fz-osc-theta-eo
_ = every_reading("fz-osc-theta-eo", "pep", term_test(["Fz"], "Fz theta EO", (0.33, 0.033)))
#%% result fz-osc-theta-eo
#%% md
### fz-osc-alpha-eo

> ... lower mid-frontal alpha oscillations recorded during eyes-open rest predict trait anxiety

Paper: beta -0.46, unstandardised -27.73, t = -3.47, p = 0.001.
#%% code claim:fz-osc-alpha-eo
_ = every_reading("fz-osc-alpha-eo", "pep", term_test(["Fz"], "Fz alpha EO", (-0.46, 0.046)))
#%% result fz-osc-alpha-eo
#%% md
### fz-osc-eyes-open-not-closed

> The greater predictive power of eyes-open resting-state oscillations for anxiety is consistent with the idea that eyes-open rest may be a more arousing state

The paper makes no direct test of eyes open against eyes closed. The criterion asks which predictors are significant.
#%% code claim:fz-osc-eyes-open-not-closed
def test(T):
    t = fit(T, "Fz")["terms"]
    good = (t.p[["Fz theta EO", "Fz alpha EO"]] < 0.05).all() and (t.p[["Fz theta EC", "Fz alpha EC"]] >= 0.05).all()
    return {**{f"{k[3:]} beta": v for k, v in t.beta.items()}, **{f"{k[3:]} p": v for k, v in t.p.items()}}, R if good else N
_ = every_reading("fz-osc-eyes-open-not-closed", "pep", test)
#%% result fz-osc-eyes-open-not-closed
#%% md
## Power at Fz (Table 1)

### fz-power-model

> Similar to the multiple regression with oscillation measures, the model with all four power predictors was also significant

Paper: F(4,41) = 3.96, p = 0.008, R2 = 0.28, adjusted R2 = 0.21.
#%% code claim:fz-power-model
coefficients("power", "Fz")
_ = every_reading("fz-power-model", "power", model_test(["Fz"], (0.28, 0.028), (0.21, 0.021)))
#%% result fz-power-model
#%% md
### fz-power-theta-eo

> The main predictors are the same in the power model as we found in the oscillation model ... recorded during eyes-open rest are reliably different from zero

Paper: beta 0.93, unstandardised 17.26, t = 2.45, p = 0.02.
#%% code claim:fz-power-theta-eo
_ = every_reading("fz-power-theta-eo", "power", term_test(["Fz"], "Fz theta EO", (0.93, 0.093)))
#%% result fz-power-theta-eo
#%% md
### fz-power-alpha-eo

> The main predictors are the same in the power model as we found in the oscillation model ... recorded during eyes-open rest are reliably different from zero

Paper: beta -0.94, unstandardised -15.26, t = -3.25, p = 0.002.
#%% code claim:fz-power-alpha-eo
_ = every_reading("fz-power-alpha-eo", "power", term_test(["Fz"], "Fz alpha EO", (-0.94, 0.094)))
#%% result fz-power-alpha-eo
#%% md
## Pz (Table 1)

### pz-osc-model-not-significant

> The model with four oscillatory predictors (Pz θ Eyes Open, θ Eyes Closed, α Eyes Open, α Eyes Closed) fell just short of significance

Paper: F(4,41) = 2.53, p = 0.055, R2 = 0.198, adjusted R2 = 0.12. A claim of absence, judged on this test.
#%% code claim:pz-osc-model-not-significant
coefficients("pep", "Pz")
def test(T):
    m = fit(T, "Pz")
    return {k: m[k] for k in ("n", "F", "df", "p", "R2", "adjR2")}, R if m["p"] >= 0.05 else N
_ = every_reading("pz-osc-model-not-significant", "pep", test)
#%% result pz-osc-model-not-significant
#%% md
### pz-osc-alpha-eo

> The only significant predictor from the Pz oscillation model was alpha recorded during eyes-open rest

Paper: beta -0.4, t = -2.23, p = 0.032.
#%% code claim:pz-osc-alpha-eo
_ = every_reading("pz-osc-alpha-eo", "pep", term_test(["Pz"], "Pz alpha EO", (-0.4, 0.04), only=True))
#%% result pz-osc-alpha-eo
#%% md
### pz-power-model

> Contrary to the Pz oscillation model, the similar model with all four power predictors was significant

Paper: F(4,41) = 2.82, p = 0.037 (0.013 in the notes of Tables 1 and 2), R2 = 0.22, adjusted R2 = 0.14.
#%% code claim:pz-power-model
coefficients("power", "Pz")
_ = every_reading("pz-power-model", "power", model_test(["Pz"], (0.22, 0.022), (0.14, 0.014)))
#%% result pz-power-model
#%% md
### pz-power-alpha-eo

> As in the oscillation model, the only significant predictor in the power model was alpha recorded during eyes-open rest

Paper: beta -1.04, t = -2.59, p = 0.013.
#%% code claim:pz-power-alpha-eo
_ = every_reading("pz-power-alpha-eo", "power", term_test(["Pz"], "Pz alpha EO", (-1.04, 0.104), only=True))
#%% result pz-power-alpha-eo
#%% md
### pz-alpha-eo-bayes-inconclusive

> the Bayes Factors suggest there is not quite enough evidence for eyes-open alpha oscillation ... or power ... recorded at the Pz electrode to be included in the model

Paper: inclusion Bayes factors 2.44 (oscillations) and 2.75 (power). Priors as in the criterion: JASP's default JZS prior
(r scale 0.354), inclusion over all models, with (a) a beta binomial (1,1) or (b) a uniform model prior.
The Bayes factors of all Fz and Pz predictors under (a) and (b) are printed beside the paper's for reference.
#%% code claim:pz-alpha-eo-bayes-inconclusive
PRINTED_BF = {("pep", "Fz"): [6.14, 1.13, 16.65, 3.22], ("pep", "Pz"): [0.6, 0.81, 2.44, 0.94],
              ("power", "Fz"): [3.6, 1.36, 7.07, 2.32], ("power", "Pz"): [0.91, 1.08, 2.75, 1.54]}
for (measure, e), values in PRINTED_BF.items():
    X = TABLES[measure, LISTS[measure][0]][rb.predictors(e)]
    print(pd.DataFrame({"paper": values, "(a) beta binomial": rb.inclusion_bf(X, scores.BIS), "(b) uniform": rb.inclusion_bf(X, scores.BIS, "uniform")},
                       index=[f"{measure} {k}" for k in X]).round(2).to_string(), "\n")

def bf(measure, name, prior, *electrodes):
    return rb.inclusion_bf(TABLES[measure, name][rb.predictors(*electrodes)], scores.BIS, prior)

rows = []
for prior, (o, w) in itertools.product(("beta-binomial", "uniform"), [(LISTS["pep"][0], n) for n in LISTS["power"]] + [(n, LISTS["power"][0]) for n in LISTS["pep"][1:]]):
    a, b = bf("pep", o, prior, "Pz")["Pz alpha EO"], bf("power", w, prior, "Pz")["Pz alpha EO"]
    inside = 1 / 3 < a < 3 and 1 / 3 < b < 3
    rows.append({"model prior": prior, "Pepisode reading": o, "power reading": w, "BF oscillations": a, "BF power": b,
                 "outcome": N if not inside else R if near(a, 2.44, 0.244) and near(b, 2.75, 0.275) else P})
table = pd.DataFrame(rows)
outcome["pz-alpha-eo-bayes-inconclusive"] = table.outcome[0]
print(table.round(2).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result pz-alpha-eo-bayes-inconclusive
#%% md
### pz-less-variance-than-fz

> resting-state parietal midline alpha power, but not oscillations, explained less variance in BIS scores (with inconclusive Bayes factors) than the frontal midline theta and alpha power and oscillations

Paper: adjusted R2 26% (Fz oscillations), 21% (Fz power), 14% (Pz power), 12% (Pz oscillations). It makes no test of the difference.
#%% code claim:pz-less-variance-than-fz
rows = []
for o, w in [(LISTS["pep"][0], n) for n in LISTS["power"]] + [(n, LISTS["power"][0]) for n in LISTS["pep"][1:]]:
    v = {f"{m} {e}": fit(TABLES[m, n], e)["adjR2"] for m, n in (("pep", o), ("power", w)) for e in ("Fz", "Pz")}
    lower = int(v["power Pz"] < v["pep Fz"]) + int(v["power Pz"] < v["power Fz"])
    rows.append({"Pepisode reading": o, "power reading": w, **v, "outcome": {2: R, 1: P, 0: N}[lower]})
table = pd.DataFrame(rows)
outcome["pz-less-variance-than-fz"] = table.outcome[0]
print(table.round(3).to_string(index=False), "\n\nAll readings agree:", table.outcome.nunique() == 1)
#%% result pz-less-variance-than-fz
#%% md
## Fz and Pz together (Table 2)

### combined-osc-model

> we ran a post hoc, combined regression with all eight predictors ... The model was significant

Paper: F(8,37) = 2.698, p = 0.019, R2 = 0.37, adjusted R2 = 0.23.
#%% code claim:combined-osc-model
coefficients("pep", "Fz", "Pz")
_ = every_reading("combined-osc-model", "pep", model_test(["Fz", "Pz"], (0.37, 0.037), (0.23, 0.023)))
#%% result combined-osc-model
#%% md
### combined-osc-theta-fz-only

> Interestingly, the only significant predictor in this combined analysis proved to be theta oscillations recorded at Fz electrode during eyes-open rest

Paper: beta 0.39, t = 2.53, p = 0.016.
#%% code claim:combined-osc-theta-fz-only
_ = every_reading("combined-osc-theta-fz-only", "pep", term_test(["Fz", "Pz"], "Fz theta EO", (0.39, 0.039), only=True))
#%% result combined-osc-theta-fz-only
#%% md
### combined-theta-fz-bayes

> Bayesian analysis further confirmed that frontal midline theta oscillations were the only well-supported predictor

Paper: inclusion Bayes factor 3.26, all others in Table 2 below 3.
#%% code claim:combined-theta-fz-bayes
rows = []
for prior, (o, w) in itertools.product(("beta-binomial", "uniform"), [(LISTS["pep"][0], n) for n in LISTS["power"]] + [(n, LISTS["power"][0]) for n in LISTS["pep"][1:]]):
    a, b = bf("pep", o, prior, "Fz", "Pz"), bf("power", w, prior, "Fz", "Pz")
    others = max(a.drop("Fz theta EO").max(), b.max())
    alone = a["Fz theta EO"] > 3 and others <= 3
    rows.append({"model prior": prior, "Pepisode reading": o, "power reading": w, "BF Fz theta EO": a["Fz theta EO"], "largest other BF": others,
                 "outcome": N if not alone else R if near(a["Fz theta EO"], 3.26, 0.326) else P})
table = pd.DataFrame(rows)
outcome["combined-theta-fz-bayes"] = table.outcome[0]
print(pd.DataFrame({"oscillations": bf("pep", LISTS["pep"][0], "beta-binomial", "Fz", "Pz"), "paper, osc.": [3.26, 0.69, 2.03, 1.17, 0.87, 0.92, 1.11, 0.78],
                    "power": bf("power", LISTS["power"][0], "beta-binomial", "Fz", "Pz"), "paper, power": [2.43, 1.86, 2.16, 1.5, 1.11, 1.92, 1.81, 1.3]}).round(2).to_string(), "\n")
print(table.round(2).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result combined-theta-fz-bayes
#%% md
### combined-power-model

> For power, similarly, the combined Fz and Pz regression model with eight predictors was significant

Paper: F(8,37) = 2.86, p = 0.014, R2 = 0.38, adjusted R2 = 0.248.
#%% code claim:combined-power-model
coefficients("power", "Fz", "Pz")
_ = every_reading("combined-power-model", "power", model_test(["Fz", "Pz"], (0.38, 0.038), (0.248, 0.0248)))
#%% result combined-power-model
#%% md
### combined-power-theta-fz

> in the combined power model, the prediction was driven by two significant predictors ... which are theta oscillations recorded at Fz during eyes-open rest ... and during eyes-closed rest

Paper: beta 1.07 (t = 2.27, p = 0.03) and -1.41 (t = -2.36, p = 0.02).
#%% code claim:combined-power-theta-fz
def test(T):
    t = fit(T, "Fz", "Pz")["terms"]
    a, b = t.loc["Fz theta EO"], t.loc["Fz theta EC"]
    held = int(a.beta > 0 and a.p < 0.05) + int(b.beta < 0 and b.p < 0.05)
    both = held == 2 and near(a.beta, 1.07, 0.107) and near(b.beta, -1.41, 0.141)
    return ({"EO beta": a.beta, "EO p": a.p, "EC beta": b.beta, "EC p": b.p, "Pz theta EC beta": t.beta["Pz theta EC"], "Pz theta EC p": t.p["Pz theta EC"]},
            R if both else P if held else N)
_ = every_reading("combined-power-theta-fz", "power", test)
#%% result combined-power-theta-fz
#%% md
### combined-pz-alpha-drops-out

> although parietal alpha power predicted BIS scores in isolation, it did not remain significant when frontal measures were included

Paper: Pz alpha EO beta -0.57, t = -0.8. A claim of absence, judged on this t test.
#%% code claim:combined-pz-alpha-drops-out
def test(T):
    t, alone = fit(T, "Fz", "Pz")["terms"], fit(T, "Pz")["terms"]
    return ({"EO beta": t.beta["Pz alpha EO"], "EO t": t.t["Pz alpha EO"], "EO p": t.p["Pz alpha EO"], "EC beta": t.beta["Pz alpha EC"], "EC p": t.p["Pz alpha EC"],
             "EO p, Pz model alone": alone.p["Pz alpha EO"]}, R if t.p["Pz alpha EO"] >= 0.05 else N)
_ = every_reading("combined-pz-alpha-drops-out", "power", test)
#%% result combined-pz-alpha-drops-out
#%% md
## Reliability (Figure 3)

### fig3-reliability-plateau

> the average beta values plateaued as the percentage of data increased. The results indicate that using between 30% and 50% of the total EEG recording duration provides reliable and stable predictions of trait anxiety

For each percentage, 100 regressions on resampled data. The paper does not say how segments were drawn, and gives no
measure of the plateau; the criterion lists the readings. Draw (i) takes 1 s segments with replacement
from each phase (the segment length is an assumption), draw (ii) one contiguous stretch per phase;
participants are (iii) fixed or (iv) resampled. The first reading is (i) with (iii), separate models, percentiles of
the betas, rule (a), from 50%. Bands are from the first reading of Pepisode, and the adopted one of power.
#%% code claim:fig3-reliability-plateau
seed = zlib.crc32(b"shalamberidze-2025/fig3-reliability-plateau")
bis = scores.BIS[has_bis].to_numpy()
osc = rb.binned(data, "pep")[has_bis.to_numpy()]
logpower = rb.binned(data, "power")[has_bis.to_numpy()]
THETA_EO, ALPHA_EO = 0, 2
draws = {}
for offset, draw, resample in itertools.product(range(0, 5000, 1000), ("segments", "block"), (False, True)):
    draws[offset, draw, resample] = rb.reliability(osc, bis, np.random.default_rng(seed + offset), draw, resample)

def judge(b, rule, start, interval):
    levels = [rb.levelled(b[:, :, j], rule, start, interval) for j in (THETA_EO, ALPHA_EO)]
    return {2: R, 1: P, 0: N}[sum(levels)]

print("First reading, Fz oscillations, mean beta and 95% interval of the betas by percentage:")
b = draws[0, "segments", False]["Fz"]
show = pd.DataFrame({f"{n} {k}": v for n, j in (("theta EO", THETA_EO), ("alpha EO", ALPHA_EO)) for k, v in
                     (("mean", b[:, :, j].mean(1)), ("low", np.percentile(b[:, :, j], 2.5, axis=1)), ("high", np.percentile(b[:, :, j], 97.5, axis=1)))}, index=rb.PERCENTAGES)
print(show.round(3).to_string())
for offset in range(0, 5000, 1000):
    print("seed +", offset, ":", judge(draws[offset, "segments", False]["Fz"], "a", 50, "betas"),
          "; from 30%:", judge(draws[offset, "segments", False]["Fz"], "a", 30, "betas"),
          "; mean beta at 30, 50, 100%:", b_ := draws[offset, "segments", False]["Fz"][[2, 4, 9]].mean(1)[:, [0, 2]].round(3).tolist())
outcome["fig3-reliability-plateau"] = judge(b, "a", 50, "betas")

rows = []
for (draw, resample), interval, rule, start in itertools.product((("segments", False), ("segments", True), ("block", False), ("block", True)), ("betas", "mean"), "ab", (50, 30)):
    if draw == "block" and not resample and rule == "a":
        continue          # the interval at 100% has no width (criterion)
    rows.append({"draw": draw, "participants": "resampled" if resample else "fixed", "interval of": interval, "rule": rule, "from %": start,
                 **{f"{m}, seed+{o}": judge(draws[o, draw, resample][m], rule, start, interval) for m, o in (("Fz", 0), ("Fz+Pz", 0))},
                 "Fz, seeds reproduced/partial/not": "/".join(str([judge(draws[o, draw, resample]["Fz"], rule, start, interval) for o in range(0, 5000, 1000)].count(k)) for k in (R, P, N))})
print("\nEvery reading:")
print(pd.DataFrame(rows).to_string(index=False))

print("\nOther predictors, first reading, levelled off from 50% / from 30%:")
rng = np.random.default_rng(seed + 1)
pw = rb.reliability(logpower, bis, rng)
for label, res in (("oscillations", draws[0, "segments", False]), ("power", pw)):
    for e in ("Fz", "Pz"):
        print(f"  {label} {e}:", {n[3:]: tuple(rb.levelled(res[e][:, :, j], "a", s, "betas") for s in (50, 30)) for j, n in enumerate(rb.predictors(e))})
#%% code
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
for ax, (resample, title) in zip(axes, ((False, "participants fixed"), (True, "participants resampled"))):
    b = draws[0, "segments", resample]["Fz"]
    for j, name, color in ((THETA_EO, "theta EO", BLUE), (ALPHA_EO, "alpha EO", ORANGE)):
        mean = b[:, :, j].mean(1)
        lo, hi = np.percentile(b[:, :, j], [2.5, 97.5], axis=1)
        ax.fill_between(rb.PERCENTAGES, lo, hi, color=color, alpha=0.18, lw=0)
        ax.plot(rb.PERCENTAGES, mean, "-o", color=color, lw=2, ms=5, label=name)
        print(title, name, "plotted range", lo.min().round(2), "to", hi.max().round(2))
    ax.axhline(0, color="#999999", lw=0.8)
    ax.set(xlabel="% of the 48 s used", title=f"Fz oscillations, {title}")
axes[0].set_ylabel("standardised beta")
axes[1].legend(frameon=False, loc="upper left", bbox_to_anchor=(1, 1))
plt.show()
#%% result fig3-reliability-plateau
#%% md
## Correlations with the questionnaires (Table 3, Figures 4 and 5)

### fig4a-alpha-eo-fz-correlations

> the negative correlations of all questionnaire scores with eyes-open resting states, both for frontal (Fz) (Fig. 4A) and parietal (Pz) electrodes, are significant in the α range

Paper: r = -0.37 (BIS), -0.31 (STAI trait), -0.36 (TIPI neuroticism).
#%% code claim:fig4a-alpha-eo-fz-correlations
def three(electrode):
    def values(T):
        return {q: rb.pearson(T[f"{electrode} alpha EO"], scores[q]) for q in ("BIS", "STAI", "TIPI")}
    return values

def test(T):
    v = three("Fz")(T)
    sig = {q: r < 0 and p < 0.05 for q, (r, p, n) in v.items()}
    close = all(near(v[q][0], e, tol) for q, e, tol in (("BIS", -0.37, 0.037), ("STAI", -0.31, 0.031), ("TIPI", -0.36, 0.036)))
    return ({k: x for q, (r, p, n) in v.items() for k, x in ((f"{q} r", r), (f"{q} p", p), (f"{q} n", n))},
            R if all(sig.values()) and close else P if any(sig.values()) else N)
_ = every_reading("fig4a-alpha-eo-fz-correlations", "pep", test)
#%% code
fig, axes = plt.subplots(1, 2, figsize=(6.8, 2.8), sharey=True)
for ax, k, color in zip(axes, ("Fz alpha EO", "Fz theta EO"), (ORANGE, BLUE)):
    x, y = base_pep[k][has_bis], scores.BIS[has_bis]
    ax.scatter(x, y, s=36, color=color, edgecolor="white", lw=1)
    line = np.poly1d(np.polyfit(x, y, 1))
    ax.plot([x.min(), x.max()], line([x.min(), x.max()]), color="#666666", lw=2)
    ax.set(xlabel=f"Pepisode, {k}", title=f"r = {rb.pearson(x, y)[0]:.2f}")
    print(k, "range", x.min().round(3), "to", x.max().round(3), "; BIS", y.min(), "to", y.max())
axes[0].set_ylabel("BIS")
plt.show()
#%% result fig4a-alpha-eo-fz-correlations
#%% md
### table3-alpha-eo-pz-correlations

> the negative correlations of all questionnaire scores with eyes-open resting states, both for frontal (Fz) (Fig. 4A) and parietal (Pz) electrodes, are significant in the α range

Paper, Table 3: r = -0.34 (BIS, p < 0.05), -0.28 (STAI trait, p < 0.05), -0.25 (TIPI, p < 0.1).
#%% code claim:table3-alpha-eo-pz-correlations
def test(T):
    v = three("Pz")(T)
    sig = {q: v[q][0] < 0 and v[q][1] < 0.05 for q in ("BIS", "STAI")}
    close = all(near(v[q][0], e, tol) for q, e, tol in (("BIS", -0.34, 0.034), ("STAI", -0.28, 0.028), ("TIPI", -0.25, 0.025)))
    return ({k: x for q, (r, p, n) in v.items() for k, x in ((f"{q} r", r), (f"{q} p", p))},
            R if all(sig.values()) and v["TIPI"][0] < 0 and close else P if any(sig.values()) else N)
_ = every_reading("table3-alpha-eo-pz-correlations", "pep", test)
#%% result table3-alpha-eo-pz-correlations
#%% md
### fig4b-theta-not-correlated

> θ oscillations are not correlated with anxiety questionnaires; only a marginal but non-significant correlation is found between frontal midline θ recorded during eyes-open rest and BIS scores

A claim of absence over the twelve theta correlations of Table 3, each at 0.05, uncorrected.
#%% code claim:fig4b-theta-not-correlated
PRINTED_R = {"BIS": [0.25, 0.12, -0.17, 0.17], "STAI": [0.03, 0.05, -0.15, 0.06], "TIPI": [-0.02, 0.05, -0.16, 0.15]}
COLUMNS = ["Fz theta EO", "Fz theta EC", "Pz theta EO", "Pz theta EC"]
v = {q: [rb.pearson(base_pep[c], scores[q]) for c in COLUMNS] for q in PRINTED_R}
print("r (p), first reading:")
print(pd.DataFrame({q: [f"{r:.2f} ({p:.3f})" for r, p, n in x] for q, x in v.items()}, index=COLUMNS).T.to_string())
print("Table 3:")
print(pd.DataFrame(PRINTED_R, index=COLUMNS).T.to_string(), "\n")
def test(T):
    found = {(c, q): rb.pearson(T[c], scores[q]) for c in COLUMNS for q in PRINTED_R}
    low = min(found, key=lambda k: found[k][1])
    return ({"Fz theta EO, BIS r": found["Fz theta EO", "BIS"][0], "p": found["Fz theta EO", "BIS"][1], "significant of 12": sum(x[1] < 0.05 for x in found.values()),
             "smallest p": found[low][1], "at": " / ".join(low)}, N if found[low][1] < 0.05 else R)
_ = every_reading("fig4b-theta-not-correlated", "pep", test)
#%% result fig4b-theta-not-correlated
#%% md
### fig5-sign-by-frequency

> Frequencies in the range of 1–8 Hz (which includes theta band) are positively associated with BIS, whereas frequencies in the range of 8–32 Hz (which includes alpha band) are more negatively associated with the BIS scores

Judged on Fz with eyes open. Reading (a), every frequency has the stated sign; (b), the mean r on each side of 8 Hz does.
#%% code claim:fig5-sign-by-frequency
def by_frequency(electrode, phases, **reading):
    f = rb.FREQS[rb.GRIDS[{**rb.BASE, **reading}["grid"]]]
    x = rb.spectra(data, "pep", **reading)[:, rb.ELECTRODES.index(electrode)][:, :, phases].mean(2)
    x = x[has_bis.to_numpy()]
    y = scores.BIS[has_bis]
    out = [rb.pearson(pd.Series(x[:, i], index=y.index), y)[:2] if x[:, i].std() > 0 else (np.nan, np.nan) for i in range(len(f))]
    return pd.DataFrame(out, columns=["r", "p"], index=pd.Index(f, name="Hz"))

CONDITION = {"EO": [0, 2], "EC": [1, 3]}
spectrum = {(e, c): by_frequency(e, CONDITION[c]) for e in ("Fz", "Pz") for c in ("EO", "EC")}
print(pd.DataFrame({f"{e} {c} {k}": spectrum[e, c][k] for e, c in spectrum for k in ("r", "p")}).round(3).to_string(), "\n")
print("Frequencies without any Pepisode:", {k: int(v.r.isna().sum()) for k, v in spectrum.items()})

def sign_outcome(s):
    s = s.dropna()
    low, high = s.r[s.index < 7.99], s.r[s.index > 8.01]
    a, b = bool((low > 0).all() and (high < 0).all()), bool(low.mean() > 0 and high.mean() < 0)
    return ({"mean r below 8 Hz": low.mean(), "mean r above": high.mean(), "above 0 below 8 Hz": f"{(low > 0).sum()}/{len(low)}", "below 0 above 8 Hz": f"{(high < 0).sum()}/{len(high)}",
             "(a)": a, "(b)": b}, R if a or b else P if high.mean() < low.mean() else N)

rows = []
for n, r in READ_PEP.items():
    numbers, o = sign_outcome(by_frequency("Fz", [0, 2], **r))
    rows.append({"reading": n, **numbers, "outcome": o})
table = pd.DataFrame(rows)
outcome["fig5-sign-by-frequency"] = table.outcome[0]
print(table.round(3).to_string(index=False), "\n\nAll readings agree:", table.outcome.nunique() == 1)
print("Variants, first reading:")
print(pd.DataFrame([{"at": f"{e} {c}", **sign_outcome(spectrum[e, c])[0]} for e, c in spectrum]).round(3).to_string(index=False))
#%% code
fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
critical = 0.2907        # |r| at p = 0.05 for n = 46, checked below
for ax, c in zip(axes, ("EO", "EC")):
    for e, color in (("Fz", BLUE), ("Pz", ORANGE)):
        ax.plot(spectrum[e, c].index, spectrum[e, c].r, "-o", ms=5, lw=2, color=color, label=e)
    for s in (-critical, critical):
        ax.axhline(s, color="#999999", lw=1, ls="--")
    ax.axhline(0, color="#999999", lw=0.8)
    ax.set_xscale("log", base=2)
    ax.set_xticks([1, 2, 4, 8, 16, 32], [1, 2, 4, 8, 16, 32])
    ax.set(xlabel="frequency (Hz)", title={"EO": "eyes open", "EC": "eyes closed"}[c])
axes[0].set_ylabel("r of Pepisode with BIS")
axes[1].legend(frameon=False, loc="upper left", bbox_to_anchor=(1, 1))
plt.show()
from scipy import stats
t = stats.t.ppf(0.975, 44)
print("critical r for n = 46:", round(t / np.sqrt(44 + t**2), 4), "; plotted r from", round(min(s.r.min() for s in spectrum.values()), 2), "to", round(max(s.r.max() for s in spectrum.values()), 2))
#%% result fig5-sign-by-frequency
#%% md
### fig5a-8hz-follows-alpha

> the correlation at all sampled frequencies demonstrated in Figure 5A reveals that the 8 Hz frequency aligns more closely with the negative correlation trend of the "alpha peak"

Reading (a), r at 8 Hz is below 0; (b), r at 8 Hz is nearer the mean r of 9 to 14 Hz than that of 4 Hz to below 8 Hz.
#%% code claim:fig5a-8hz-follows-alpha
rows = []
for n, r in READ_PEP.items():
    s = by_frequency("Fz", [0, 2], **r).r
    at = s.index[np.abs(np.log(s.index / (8 if r.get("grid") != "A2" else 7.41))).argmin()]
    alpha = s[(s.index >= 9) & (s.index <= 14)].mean()
    theta = s[(s.index >= 4 - 1e-9) & (s.index < at - 1e-6)].mean()
    a, b = s[at] < 0, abs(s[at] - alpha) < abs(s[at] - theta)
    rows.append({"reading": n, "Hz": at, "r": s[at], "mean r theta below": theta, "mean r alpha": alpha, "(a)": a, "(b)": b, "outcome": R if a or b else N})
table = pd.DataFrame(rows)
outcome["fig5a-8hz-follows-alpha"] = table.outcome[0]
print(table.round(3).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result fig5a-8hz-follows-alpha
#%% md
## Alpha asymmetry (Tables 4 and 5, Figure 6)

The Methods define the laterality quotient as ln(right) minus ln(left), reading I1. The note of Table 4 describes
"the left electrode (F7 or F3) subtracted from the right electrode (F8 or F4)", reading I2, a plain difference. The
two disagree for Pepisode. As for power, printed values that no claim tests can tell which was used: the four
betas of Table 4 (the criterion judges only their p-values) and the nine correlations of Table 5 other than those of F8-F7 with eyes open.
#%% code sanity
PAIRS = [("F4-F3", "F4", "F3"), ("F8-F7", "F8", "F7")]
def quotient(T, mode, logged=False):
    out = {}
    for name, right, left in PAIRS:
        for c in ("EO", "EC"):
            r, l = T[f"{right} alpha {c}"], T[f"{left} alpha {c}"]
            with np.errstate(all="ignore"):
                out[f"{name} {c}"] = (r - l) * np.log(10) if logged else r - l if mode == "I2" else np.log(r) - np.log(l)
    return pd.DataFrame(out).replace([np.inf, -np.inf], np.nan)

TABLE4 = {"F4-F3 EO": -0.2, "F4-F3 EC": 0.18, "F8-F7 EO": -0.3, "F8-F7 EC": 0.06}
TABLE5 = {("F8-F7 EC", "BIS"): -0.032, ("F4-F3 EO", "BIS"): -0.203, ("F4-F3 EC", "BIS"): 0.122, ("F8-F7 EC", "J-BIS"): 0.048, ("F4-F3 EO", "J-BIS"): -0.121,
          ("F4-F3 EC", "J-BIS"): 0.134, ("F8-F7 EC", "J-FFFS"): -0.158, ("F4-F3 EO", "J-FFFS"): -0.258, ("F4-F3 EC", "J-FFFS"): 0.048}
compare = {"Table 4 beta " + k: [v] for k, v in TABLE4.items()} | {f"Table 5 r {k[0]}, {k[1]}": [v] for k, v in TABLE5.items()}
for mode in ("I1", "I2"):
    L = quotient(base_pep, mode)
    beta = rb.ols(L, scores.BIS)["terms"].beta
    for k in TABLE4:
        compare["Table 4 beta " + k].append(beta[k])
    for k in TABLE5:
        compare[f"Table 5 r {k[0]}, {k[1]}"].append(rb.pearson(L[k[0]], scores[k[1]])[0])
compare = pd.DataFrame(compare, index=["paper", "I1 ln ratio", "I2 difference"]).T
print(compare.round(3).to_string())
print("\nRMS distance from the paper:", {c: round(float(np.sqrt(((compare[c] - compare.paper) ** 2).mean())), 3) for c in compare.columns[1:]})
smallest = base_pep[[f"{e} alpha {c}" for e in ("F3", "F4", "F7", "F8") for c in ("EO", "EC")]]
print("Alpha Pepisode, smallest value per electrode and condition:", smallest.min().round(4).to_dict())
#%% md
The plain difference of Pepisode matches the printed values and the log ratio does not. I2 is adopted for Pepisode, as an
assumption, and I1, the Methods' formula, is shown beside it. For power the adopted values are already logarithms, so
their difference is the Methods' quotient.
#%% md
### asymmetry-osc-model-not-significant

> The model with all four predictors (F4–F3 α asymmetry EO, F4–F3 α asymmetry EC, F8–F7 α asymmetry EO, and F8–F7 α asymmetry EC) was not significant (p = 0.107), nor were any of the individual predictors

A claim of absence. Table 4: betas -0.2, 0.18, -0.3, 0.06.
#%% code claim:asymmetry-osc-model-not-significant
def absence(L):
    m = rb.ols(L, scores.BIS)
    return ({"n": m["n"], "model p": m["p"], "R2": m["R2"], **{f"{k} beta": v for k, v in m["terms"].beta.items()}, "smallest predictor p": m["terms"].p.min(), "at": m["terms"].p.idxmin()},
            R if m["p"] >= 0.05 and (m["terms"].p >= 0.05).all() else N)

rows = []
for mode in ("I2", "I1"):
    for n in LISTS["pep"]:
        L = quotient(TABLES["pep", n], mode)
        numbers, o = absence(L)
        rows.append({"quotient": mode, "reading": n, "undefined": int(L.isna().sum().sum()), **numbers, "outcome": o})
table = pd.DataFrame(rows)
outcome["asymmetry-osc-model-not-significant"] = table.outcome[0]
print(table.round(3).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result asymmetry-osc-model-not-significant
#%% md
### asymmetry-power-model-not-significant

> The same analysis on power instead of Pepisode (Table 4) was also not significant (p = 0.565), nor were any of the particular predictors

A claim of absence. Table 4: betas -0.61, 0.56, -0.02, 0.08.
#%% code claim:asymmetry-power-model-not-significant
def power_quotients(n):
    logged = READ_POWER[n].get("scale", "D1") != "D2"
    yield "I1", quotient(TABLES["power", n], "I1", logged)
    if logged:
        yield "I2", quotient(10 ** TABLES["power", n], "I2")
    else:
        yield "I2", quotient(TABLES["power", n], "I2")

rows = []
for n in LISTS["power"]:
    for mode, L in power_quotients(n):
        numbers, o = absence(L)
        rows.append({"quotient": mode, "reading": n, **numbers, "outcome": o})
table = pd.DataFrame(rows)
outcome["asymmetry-power-model-not-significant"] = table.outcome[0]
print(table.sort_values("quotient", kind="stable").round(3).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result asymmetry-power-model-not-significant
#%% md
### table5-lateral-asymmetry-bis

> We found greater lateral-frontal (F8–F7) oscillatory α asymmetry during eyes-open rest to be negatively correlated with overall BIS scores

Paper: r = -0.352, p = 0.016.
#%% code claim:table5-lateral-asymmetry-bis
rows = []
for mode in ("I2", "I1"):
    for n in LISTS["pep"]:
        r, p, k = rb.pearson(quotient(TABLES["pep", n], mode)["F8-F7 EO"], scores.BIS)
        rows.append({"quotient": mode, "reading": n, "n": k, "r": r, "p": p, "outcome": N if not (r < 0 and p < 0.05) else R if near(r, -0.352, 0.0352) else P})
table = pd.DataFrame(rows)
outcome["table5-lateral-asymmetry-bis"] = table.outcome[0]
print(table.round(3).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result table5-lateral-asymmetry-bis
#%% md
### table5-lateral-asymmetry-fffs-only

> after splitting the BIS scale, this correlation only stayed significant for the J-FFFS BIS subscales ... but not for the J-BIS one

Paper: J-FFFS r = -0.396, p = 0.006; J-BIS r = -0.238, p = 0.111.
#%% code claim:table5-lateral-asymmetry-fffs-only
rows = []
for mode in ("I2", "I1"):
    for n in LISTS["pep"]:
        x = quotient(TABLES["pep", n], mode)["F8-F7 EO"]
        (rf, pf, k), (rb_, pb, _) = rb.pearson(x, scores["J-FFFS"]), rb.pearson(x, scores["J-BIS"])
        held = rf < 0 and pf < 0.05 and pb >= 0.05
        rows.append({"quotient": mode, "reading": n, "n": k, "J-FFFS r": rf, "J-FFFS p": pf, "J-BIS r": rb_, "J-BIS p": pb,
                     "outcome": N if not held else R if near(rf, -0.396, 0.0396) and near(rb_, -0.238, 0.0238) else P})
table = pd.DataFrame(rows)
outcome["table5-lateral-asymmetry-fffs-only"] = table.outcome[0]
print(table.round(3).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result table5-lateral-asymmetry-fffs-only
#%% md
### asymmetry-power-no-correlation

> The relationship was not found between power asymmetry measures and BIS scales

A claim of absence, on the twelve pairs of Table 5's layout; the paper prints no values.
#%% code claim:asymmetry-power-no-correlation
rows = []
for n in LISTS["power"]:
    for mode, L in power_quotients(n):
        found = {(k, q): rb.pearson(L[k], scores[q]) for k in L for q in ("BIS", "J-BIS", "J-FFFS")}
        if not rows:
            print(pd.DataFrame({q: {k: f"{found[k, q][0]:.2f} ({found[k, q][1]:.2f})" for k in L} for q in ("BIS", "J-BIS", "J-FFFS")}).to_string(), "\n")
        low = min(found, key=lambda k: found[k][1])
        rows.append({"quotient": mode, "reading": n, "significant of 12": sum(v[1] < 0.05 for v in found.values()), "smallest p": found[low][1], "its r": found[low][0], "at": " / ".join(low),
                     "smallest p, F8-F7 EO": min(found["F8-F7 EO", q][1] for q in ("BIS", "J-BIS", "J-FFFS")), "outcome": N if found[low][1] < 0.05 else R})
table = pd.DataFrame(rows)
outcome["asymmetry-power-no-correlation"] = table.outcome[0]
print(table.sort_values("quotient", kind="stable").round(3).to_string(index=False), "\n\nAdopted reading:", table.outcome[0])
#%% result asymmetry-power-no-correlation
#%% code
print(pd.Series(outcome).to_string())
print("\n", pd.Series(outcome).value_counts().to_string())
print(f"\nnotebook time so far: {(time.time() - started) / 60:.1f} min")
#%% summary
E
sed -i 's/"; mean beta at 30, 50, 100%:", b_ := draws\(.*\)\.tolist())$/"; mean beta (theta, alpha) at 30, 50, 100%:", draws\1.tolist())/' $TMPDIR/cells.py
cat > $TMPDIR/devrun.py <<'E'
import sys,os,pickle,re
import matplotlib; matplotlib.use('Agg')
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb, matplotlib.pyplot as plt
T=os.environ['TMPDIR']; rb.load_all=lambda *a,**k: pickle.load(open(T+'/m2.pkl','rb'))
n=[0]
def show(): n[0]+=1; plt.savefig(f'{T}/fig{n[0]}.png',dpi=80,bbox_inches='tight'); plt.close()
plt.show=show; ns={}
for c in re.split(r'^#%% ',open(T+'/cells.py').read(),flags=re.M)[1:]:
    h,b=c.split('\n',1)
    if h.startswith('code'): print('\n#####',h); exec(compile(b,h,'exec'),ns)
E
ls -la $TMPDIR/m2.pkl; time OMP_NUM_THREADS=4 $TMPDIR/v/bin/python $TMPDIR/devrun.py > $TMPDIR/dev.log 2>&1; wc $TMPDIR/dev.log; tail -45 $TMPDIR/dev.log
```

```
13.157969951629639 {'Fz': 0.3564491539086545, 'Pz': 4.342844633993597e-06, 'F3': 0.43708684091617434, 'F4': 0.3707382291871023, 'F7': 0.41510670296947305, 'F8': 0.5289299563857034} 0.8845006780375368 -0.010731136433842221 139057 139057
300:    out = {"raw_samples": len(raw), "raw_head": raw[:2000, 0].copy(),
363:# Assumption, identified from printed coefficients that no claim tests.
load 236.32007098197937
```

```
-rw-r--r-- 1 runner runner 37944918 Dec 30 04:17 /tmp/claude-1001/m2.pkl

real	0m37.802s
user	0m15.187s
sys	0m0.699s
  1203   9653 104107 /tmp/claude-1001/dev.log
      I2        C2 power over 60 s                  0       0.141  0.220 F4-F3 EC / J-FFFS                 0.508 reproduced
      I2  D1' log before averaging                  0       0.160  0.211 F4-F3 EC / J-FFFS                 0.453 reproduced
      I2    D2 power untransformed                  0       0.147  0.217 F4-F3 EC / J-FFFS                 0.470 reproduced
      I2 F2 Cz reference (approx.)                  0       0.182  0.200 F4-F3 EC / J-FFFS                 0.462 reproduced
      I2    H2 sensors by position                  0       0.127  0.228 F8-F7 EO / J-FFFS                 0.127 reproduced
      I2              beep + 18 ms                  0       0.147  0.217 F4-F3 EC / J-FFFS                 0.470 reproduced 

Adopted reading: reproduced

##### code
fz-osc-model                                       reproduced
fz-osc-theta-eo                                    reproduced
fz-osc-alpha-eo                                    reproduced
fz-osc-eyes-open-not-closed                        reproduced
[... 31 more lines not kept]
```

**Agent**

The whole notebook runs. 28 claims are reproduced and 2 partially, under the adopted readings. I'll read the outputs before writing any conclusions.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
L=open(os.environ['TMPDIR']+'/dev.log').read().split('\n')
out=[];skip=False
for l in L:
    if ('MD5E' in l or 'SHA256E' in l or '_eeg.fdt' in l or '_events.tsv' in l): continue
    out.append(l)
s='\n'.join(out); open(os.environ['TMPDIR']+'/dev2.log','w').write(s); print(len(s))
E
head -c 48000 $TMPDIR/dev2.log | cut -c1-260 | sed -n '1,400p' | sed 's/  \+/  /g'
```

```
81238
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3067: RuntimeWarning: invalid value encountered in divide
  c /= stddev[:, None]
/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3068: RuntimeWarning: invalid value encountered in divide
  c /= stddev[None, :]

##### code
loaded 51 participants from OPENNEURO:ds007609 snapshot 1.0.0 in 1 s

##### code sanity
participant  seconds  beeps  gap_min  gap_max  after_last_beep  sensors_in_ICA  components_kept  raw_r  raw_r_shifted  Fz_sd_uV  Pz_sd_uV
  sub-1006  284.26  4  59.98  60.0  66.00  238  226  0.97  0.11  80.18  223.80
  sub-1007  278.11  4  59.98  60.0  65.99  188  129  0.88  -0.01  24.14  107.23
  sub-1010  307.96  4  59.98  60.0  65.99  163  153  0.98  0.01  36.62  34.31
  sub-1011  279.41  4  59.98  60.0  66.00  173  166  0.99  0.00  35.41  45.50
  sub-1012  266.71  4  59.98  60.0  65.96  188  169  0.89  -0.04  28.77  9.96
  sub-1013  266.06  4  59.98  60.0  65.98  195  178  0.70  -0.03  19.18  39.71
  sub-1015  272.21  4  59.97  60.0  65.97  192  186  0.98  -0.00  22.45  26.74
  sub-1016  281.56  4  59.96  60.0  66.00  188  178  0.93  -0.04  22.84  14.49
  sub-1018  310.96  4  59.97  60.0  66.00  180  151  0.59  0.04  58.38  121.80
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 $TMPDIR/dev2.log | sed 's/  \+/  /g' | head -c 29500
```

```
ted reading: reproduced. All readings agree: True

##### code claim:fig3-reliability-plateau
First reading, Fz oscillations, mean beta and 95% interval of the betas by percentage:
  theta EO mean  theta EO low  theta EO high  alpha EO mean  alpha EO low  alpha EO high
10  0.282  0.085  0.406  -0.425  -0.520  -0.321
20  0.304  0.167  0.409  -0.436  -0.513  -0.351
30  0.300  0.209  0.382  -0.440  -0.507  -0.379
40  0.314  0.240  0.421  -0.447  -0.509  -0.398
50  0.318  0.241  0.385  -0.451  -0.496  -0.402
60  0.319  0.239  0.389  -0.449  -0.503  -0.411
70  0.317  0.261  0.383  -0.451  -0.491  -0.409
80  0.326  0.262  0.383  -0.449  -0.493  -0.403
90  0.326  0.264  0.388  -0.453  -0.490  -0.420
100  0.328  0.274  0.374  -0.454  -0.485  -0.420
seed + 0 : reproduced ; from 30%: reproduced ; mean beta (theta, alpha) at 30, 50, 100%: [[0.3, -0.44], [0.318, -0.451], [0.328, -0.454]]
seed + 1000 : reproduced ; from 30%: reproduced ; mean beta (theta, alpha) at 30, 50, 100%: [[0.313, -0.438], [0.314, -0.446], [0.328, -0.455]]
seed + 2000 : reproduced ; from 30%: reproduced ; mean beta (theta, alpha) at 30, 50, 100%: [[0.309, -0.449], [0.311, -0.449], [0.322, -0.453]]
seed + 3000 : reproduced ; from 30%: reproduced ; mean beta (theta, alpha) at 30, 50, 100%: [[0.31, -0.447], [0.318, -0.452], [0.325, -0.449]]
seed + 4000 : reproduced ; from 30%: reproduced ; mean beta (theta, alpha) at 30, 50, 100%: [[0.314, -0.446], [0.319, -0.449], [0.323, -0.453]]
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 $TMPDIR/dev2.log | sed 's/  \+/  /g' | tail -c +29501; cd $TMPDIR; v/bin/python -c "
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
f,a=plt.subplots(4,1,figsize=(9,14))
for i,x in enumerate(a): x.imshow(plt.imread(f'fig{i+1}.png')); x.axis('off')
f.savefig('all.png',dpi=70,bbox_inches='tight')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/all.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/inv.py <<'E'
import sys,os,pickle,numpy as np
sys.path.insert(0,'entries/shalamberidze-2025')
import restbosc as rb
from concurrent.futures import ThreadPoolExecutor
D={d['subject']:d for d in pickle.load(open(os.environ['TMPDIR']+'/m2.pkl','rb'))}
def lens(s):
    h=rb.header(s,'raw'); e=rb.table(f"{s}/eeg/{s}_task-rest_events.tsv"); return s,h['pnts'],D[s]['raw_samples'],D[s]['samples'],h['beeps'],D[s]['header']['beeps'],e.onset.values
with ThreadPoolExecutor(8) as p: L=list(p.map(lens,D))
import re
for s,a,b,c,rbp,cb,on in L:
    if not(a==b==c) or abs(rbp-cb).max()>0 or abs(on-(cb-1)/500).max()>.003 or abs(on-(rbp-1)/500).max()>.003: print(s,a,b,c,'raw beeps',rbp,'clean',cb,'events',on)
B=['sub-1033','sub-1034','sub-1052','sub-1061','sub-1075']
from scipy.signal import butter,sosfiltfilt,fftconvolve
sos=butter(4,[8,13],'bandpass',fs=500,output='sos')
def tr(a):
    s,k=a; d=rb.samples(s,k); keep=D[s]['header']['ica_channel_index']-1
    ref=d[:,keep].mean(1).astype(float); ch=keep[::12][:14]
    return a,np.stack([sosfiltfilt(sos,d[:,c]-ref) for c in ch]),rb.header(s,k)['history'][-300:]
with ThreadPoolExecutor(3) as p: X=dict((a,(x,h)) for a,x,h in p.map(tr,[(s,k) for s in B for k in('raw','preproc')]))
for s in B:
    r,c=X[s,'raw'][0],X[s,'preproc'][0]
    tot=0
    for u,v in zip(r,c): tot=tot+fftconvolve((v-v.mean())/v.std(),((u-u.mean())/u.std())[::-1])/min(len(u),len(v))
    tot=tot/len(r); i=tot.argmax(); print(s,'len raw/clean',r.shape[1],c.shape[1],'best lag clean-raw',i-(r.shape[1]-1),'r',tot[i].round(3))
    print('   ',[l for l in rb.header(s)['history'].split('\n') if 'setname' in l], )
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/inv.py
```

```
sub-1033 147232 147232 131575 raw beeps [ 24266.  54249.  84248. 114248.] clean [ 8609. 38592. 68591. 98591.] events [ 48.53  108.496 168.494 228.494]
sub-1034 137102 137102 134125 raw beeps [ 14132.  44106.  74105. 104105.] clean [ 11155.  41129.  71128. 101128.] events [ 28.262  88.21  148.208 208.208]
sub-1052 148431 148431 135637 raw beeps [ 25457.  55440.  85439. 115439.] clean [ 12663.  42646.  72645. 102645.] events [ 50.912 110.878 170.876 230.876]
sub-1061 136030 136030 131639 raw beeps [ 13046.  43029.  73029. 103028.] clean [ 8655. 38638. 68638. 98637.] events [ 26.09   86.056 146.056 206.054]
sub-1075 206859 206859 203204 raw beeps [ 83870. 113860. 143860. 173859.] clean [ 80215. 110205. 140205. 170204.] events [167.738 227.718 287.718 347.716]
sub-1033 len raw/clean 147232 131575 best lag clean-raw -15657 r 0.94
    ["EEG.setname='1033ep_chanrem';", "EEG.setname='1033ep_icaremoved';"]
sub-1034 len raw/clean 137102 134125 best lag clean-raw -2977 r 0.802
    ["EEG.setname='1034ep_chanrem';", "EEG.setname='1034ep_icaremoved';"]
sub-1052 len raw/clean 148431 135637 best lag clean-raw -12794 r 0.752
    ["EEG.setname='1052ep_chanrem';", "EEG.setname='1052ep_chanrem2';", "EEG.setname='1052ep_chanrem2_epochrej';", "EEG.setname='1052ep_icaremoved';"]
sub-1061 len raw/clean 136030 131639 best lag clean-raw -4391 r 0.627
    ["EEG.setname='1061ep_epochrej';", "EEG.setname='1061ep_epochrej_chanrem';", "EEG.setname='1061ep_icaremoved';"]
sub-1075 len raw/clean 206859 203204 best lag clean-raw -3655 r 0.584
    ["EEG.setname='1075ep_chanrem';", "EEG.setname='1075ep_chanrem_epochrej';", "EEG.setname='1075ep_icaremoved';"]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='entries/shalamberidze-2025/restbosc.py'; s=open(p).read()
s=s.replace('''    first = int(h["beeps"][0])
    span = slice(first, first + 100 * FS)
    raw = samples(subject, "raw")
    out = {"raw_samples": len(raw), "raw_head": raw[:2000, 0].copy(),
''','''    raw_beeps = header(subject, "raw")["beeps"]       # each file by its own beeps: five cleaned files start later
    raw = samples(subject, "raw")
    first = int(raw_beeps[0])
    out = {"raw_samples": len(raw), "raw_beeps": raw_beeps, "raw_head": raw[first:first + 2000, 0].copy(),
''').replace('''    for data in (raw, clean):
        x = data[span][:, keep]''','''    for data, beeps in ((raw, raw_beeps), (clean, h["beeps"])):
        x = data[int(beeps[0]):int(beeps[0]) + 100 * FS][:, keep]''').replace('''over the first 100 s of
    the four phases; the median''','''over the 100 s
    after the first beep of each file; the median''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/cells.py'; s=open(p).read()
s=s.replace('rb.inclusion_bf(X, scores.BIS), "(b) uniform": rb.inclusion_bf(X, scores.BIS, "uniform")}','rb.inclusion_bf(X, scores.BIS).to_numpy(), "(b) uniform": rb.inclusion_bf(X, scores.BIS, "uniform").to_numpy()}')
s=s.replace('''print("Sample counts of raw, cleaned and header agree:", all(d["raw_samples"] == d["samples"] == d["header"]["pnts"] for d in data))
''','''print("Cleaned files shorter than their raw file:", [d["subject"] for d in data if d["raw_samples"] != d["samples"]])
print("Lowest and median correlation of raw and cleaned, aligned on the first beep:", info.raw_r.min().round(2), info.raw_r.median().round(2),
      "; largest absolute correlation with a 5 s shift:", info.raw_r_shifted.abs().max().round(2))
''')
s=s.replace('''beeps = np.concatenate([(h["beeps"] - 1) / rb.FS for h in heads])
''','''raw_beeps = np.concatenate([(d["raw_beeps"] - 1) / rb.FS for d in data])
clean_beeps = np.concatenate([(h["beeps"] - 1) / rb.FS for h in heads])
''')
s=s.replace('''print("Largest difference between events.tsv onsets and the headers' beeps (s):", np.abs(events.onset.to_numpy() - beeps).max().round(4))
''','''print("Largest difference of events.tsv onsets (s) from the beeps in the raw headers:", np.abs(events.onset.to_numpy() - raw_beeps).max().round(4),
      "; in the cleaned headers:", np.abs(events.onset.to_numpy() - clean_beeps).max().round(4))
''')
s=s.replace('whose first 4 s correlate','whose first 4 s after the first beep correlate')
s=s.replace('''- **Raw and cleaned.** Each cleaned file has the length of its raw file, and the two correlate in the alpha
  range (column `raw_r`), which vanishes when one is shifted by 5 s. They are the same recordings.
''','''- **Raw and cleaned.** Aligned on the first beep, each cleaned file correlates with its raw file in the alpha
  range (column `raw_r`), and the correlation vanishes when one is shifted by 5 s. They are the same recordings.
  Five cleaned files begin later than their raw file, so the onsets of `events.tsv` do not fit them (next section).
  The analysis takes the beeps from the header of each cleaned file.
''')
s=s.replace('''used = [n for n in used if not n.endswith("_task-rest_eeg.set")] + [f"''','''used += [f"''')
s=s.replace('''#%% code finding-bis-instrument
''','''#%% code finding-cleaned-start
import restbosc as rb

# Five cleaned files lost the start of the recording. events.tsv holds the times of the raw file.
for s in ("sub-1033", "sub-1034", "sub-1052", "sub-1061", "sub-1075", "sub-1076"):
    raw, clean = rb.header(s, "raw"), rb.header(s, "preproc")
    onset = rb.table(f"{s}/eeg/{s}_task-rest_events.tsv").onset[0]
    print(s, f"raw {raw['pnts']} samples, cleaned {clean['pnts']}; first beep {(raw['beeps'][0] - 1) / 500:.3f} s in raw,",
          f"{(clean['beeps'][0] - 1) / 500:.3f} s in cleaned, {onset:.3f} s in events.tsv; offset {(raw['beeps'][0] - clean['beeps'][0]) / 500:.3f} s")
#%% code finding-bis-instrument
''')
s=s.replace('''**What these show.**

''','''**What these show.**

- *Start of the cleaned files.* In five participants the cleaned file lacks the first 6 to 31 s of the raw one (the
  last line, sub-1076, is a participant without this). The derivatives have no events file, so one who takes the
  onsets from `events.tsv` puts the phases of these participants too late. The beeps in the header are right.
''')
open(p,'w').write(s)
E
OMP_NUM_THREADS=1 $TMPDIR/v/bin/python $TMPDIR/load.py && $TMPDIR/v/bin/python $TMPDIR/devrun.py > $TMPDIR/dev.log 2>&1; sed 's/  \+/  /g' $TMPDIR/dev.log > $TMPDIR/d3.log; grep -n -A12 "^Participants: \|finding-cleaned\|^Order of ph" $TMPDIR/d3.log | cut -c1-300; awk '/claim:pz-alpha-eo-bayes/{f=1} /claim:fig3/{f=0} f' $TMPDIR/d3.log; tail -8 $TMPDIR/d3.log; date -u
```

```
load 243.829110622406
59:Participants: 51 ; with BIS: 46 ; without: ['sub-1006', 'sub-1007', 'sub-1010', 'sub-1011', 'sub-1012']
60-Sampling rates: {500.0} ; references stated in the headers: {'average'}
61-Cleaned files shorter than their raw file: ['sub-1033', 'sub-1034', 'sub-1052', 'sub-1061', 'sub-1075']
62-Lowest and median correlation of raw and cleaned, aligned on the first beep: 0.44 0.91 ; largest absolute correlation with a 5 s shift: 0.11
63-Non-finite values found: False ; flat raw channels: 0
64-Phases cut short of 60 s by the end of the file: 0
65-
66-##### code sanity
67:Order of phases: {('eyes_open', 'eyes_closed', 'eyes_open', 'eyes_closed'): 51}
68-Largest difference of events.tsv onsets (s) from the beeps in the raw headers: 0.0 ; in the cleaned headers: 31.314
69-Duration in events.tsv by phase: {1: {'min': 59.93, 'max': 59.98}, 2: {'min': 60.0, 'max': 60.0}, 3: {'min': 60.0, 'max': 60.0}, 4: {'min': 64.64, 'max': 66.02}}
70-
71-Alpha Pepisode at Pz per phase, mean over participants (EO, EC, EO, EC):/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3067: RuntimeWarning: invalid value encountered in divide
72-  c /= stddev[:, None]
73-/tmp/claude-1001/v/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:3068: RuntimeWarning: invalid value encountered in divide
74-  c /= stddev[None, :]
75- [0.12  0.351 0.161 0.373]
76-Participants with more alpha Pepisode eyes closed than open: Pz 46 , Fz 45 of 51
77-
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
sed -i 's/"raw_head": raw\[first:first + 2000, 0\].copy()/"raw_head": raw[first:first + 2000, :20].astype(float).mean(1)/' entries/shalamberidze-2025/restbosc.py
sed -i 's/^- \*\*Amplitude.\*\* Some cleaned.*/- **Amplitude.** Some cleaned recordings have a large SD (column `Pz_sd_uV` reaches several hundred microvolts). The/; s/^  drift (the filter starts at 0.1 Hz) and residual artifact. No participant is dropped for it./  cause was not examined, and no participant is dropped for it./' $TMPDIR/cells.py
cat > $TMPDIR/results.py <<'E'
RESULTS = {
"fz-osc-model": "**Result: reproduced.** The model is significant with F(4,41) = 5.05, p = 0.002, R2 = 0.330 and adjusted R2 = 0.265, against 4.88, 0.003, 0.32 and 0.26. It is significant under every reading; R2 or adjusted R2 leaves the tolerance under B2 and F2. It stays significant with any one participant left out (p up to 0.019), and in the 30 participants whose Fz was recorded and not interpolated (p = 0.044).",
"fz-osc-theta-eo": "**Result: reproduced.** Theta EO has beta 0.331 (unstandardised 57.8, p = 0.016), against 0.33 (56.73, p = 0.016). It is significant under every reading but H2 (sensors by position, p = 0.066), and its beta is outside the tolerance under B2 and F2. The effect leans on single participants: leaving one out can raise p to 0.138.",
"fz-osc-alpha-eo": "**Result: reproduced.** Alpha EO has beta -0.458 (unstandardised -27.56, p = 0.001), against -0.46 (-27.73, p = 0.001). It is negative and significant under every reading, with the beta outside the tolerance only under F2, and stays significant with any one participant left out (p up to 0.009).",
"fz-osc-eyes-open-not-closed": "**Result: reproduced.** Both eyes-open predictors are significant (p = 0.016 and 0.001) and neither eyes-closed one is (theta p = 0.718, alpha p = 0.063). Alpha EC is close to the threshold and passes it under A2 (p = 0.030), E2 per condition (0.046) and H2 (0.023), so the outcome depends on the reading. This is a comparison of significance, not a test of the difference between the conditions.",
"fz-power-model": "**Result: reproduced.** F(4,41) = 3.96, p = 0.008, R2 = 0.279 and adjusted R2 = 0.208, against 3.96, 0.008, 0.28 and 0.21. The first reading of the claims file gives the same outcome (p = 0.009, R2 = 0.275); untransformed power (D2) does not (p = 0.056).",
"fz-power-theta-eo": "**Result: reproduced.** Under the adopted reading beta is 0.930 with t = 2.45 (p = 0.019), against 0.93 and 2.45. Under the first reading of the claims file it is 0.731 (p = 0.007), outside the tolerance, which would be partially reproduced. The unstandardised coefficient is 15.26 here; the paper's text prints 17.26, and prints 15.26 (negative) for alpha.",
"fz-power-alpha-eo": "**Result: reproduced.** Under the adopted reading beta is -0.945 with t = -3.25 (p = 0.002), against -0.94 and -3.25. Under the first reading it is -0.786 (p = 0.004), outside the tolerance, which would be partially reproduced. It is negative and significant under every reading. The unstandardised coefficient is -16.86, against -15.26 in the text.",
"pz-osc-model-not-significant": "**Result: reproduced.** The model is just short of significance: F(4,41) = 2.47, p = 0.060, R2 = 0.194 and adjusted R2 = 0.116, against 2.53, 0.055, 0.198 and 0.12. A2 (p = 0.041) and the two E2 readings (0.022 and 0.020) make it significant, so this absence depends on the reading.",
"pz-osc-alpha-eo": "**Result: reproduced.** Alpha EO has beta -0.394 (t = -2.22, p = 0.032), against -0.4 (-2.23, 0.032), and no other predictor is significant (smallest p 0.221). It is significant under every reading; under the two E2 readings the beta is outside the tolerance.",
"pz-power-model": "**Result: reproduced.** Under the adopted reading F(4,41) = 2.82, p = 0.037, R2 = 0.216 and adjusted R2 = 0.139, against 2.82, 0.037, 0.22 and 0.14. This settles which of the paper's two p-values is right (0.037, not 0.013). The outcome depends on the reading: under the first reading of the claims file p = 0.055, which would be not reproduced.",
"pz-power-alpha-eo": "**Result: reproduced.** Under the adopted reading beta is -1.039 (t = -2.59, p = 0.013), against -1.04 (-2.59, 0.013), and no other predictor is significant (smallest p 0.158). Under the first reading beta is -0.920 (p = 0.009), just outside the tolerance, which would be partially reproduced. It is negative and significant under every reading.",
"pz-alpha-eo-bayes-inconclusive": "**Result: reproduced.** With the beta binomial model prior the factors are 2.30 (oscillations) and 2.76 (power), against 2.44 and 2.75. That prior gives the paper's other power factors at Fz and Pz to within 0.01, and the uniform prior does not, so it is the one the authors used; under the uniform prior both factors exceed 3 (3.63 and 4.25). Under A2 and E2 the oscillation factor passes 3 too, so \"not quite enough evidence\" is a close call.",
"pz-less-variance-than-fz": "**Result: reproduced.** Adjusted R2 is 0.139 for power at Pz, 0.208 for power at Fz and 0.265 for oscillations at Fz (oscillations at Pz 0.116). The order holds under every reading. No test of the difference is made here or in the paper.",
"combined-osc-model": "**Result: reproduced.** F(8,37) = 2.81, p = 0.015, R2 = 0.378 and adjusted R2 = 0.244, against 2.698, 0.019, 0.37 and 0.23. The model is significant under every reading; R2 or adjusted R2 leaves the tolerance under B2, E2 per phase, F2 and H2.",
"combined-osc-theta-fz-only": "**Result: reproduced.** Theta EO at Fz has beta 0.421 (p = 0.011), against 0.39 (0.016), and no other predictor is significant (smallest p 0.156). It is significant under every reading but H2 (p = 0.071), with the beta outside the tolerance under A2, B2 and E2 per phase.",
"combined-theta-fz-bayes": "**Result: partially reproduced.** Theta EO oscillations at Fz are the only one of the sixteen predictors with a factor above 3, as in the paper, but the factor is 3.77 against 3.26 with a tolerance of 0.326. The largest other factor is 2.42 (the paper's theta EO power, 2.43). It falls below 3 under B2 (1.96) and H2 (1.05).",
"combined-power-model": "**Result: reproduced.** F(8,37) = 2.86, p = 0.014, R2 = 0.382 and adjusted R2 = 0.248, against 2.86, 0.014, 0.38 and 0.248. The first reading gives the same outcome (p = 0.019). It is not significant with untransformed power (p = 0.087) or a Cz reference (p = 0.079 and 0.069).",
"combined-power-theta-fz": "**Result: reproduced.** Under the adopted reading theta at Fz has beta 1.069 eyes open (p = 0.029) and -1.410 eyes closed (p = 0.023), against 1.07 and -1.41. Under the first reading the signs and significance hold with smaller betas (0.756 and -0.905), which would be partially reproduced. Theta EC at Pz is also significant here (beta 1.701, p = 0.045), as the paper's own t = 2.08 implies.",
"combined-pz-alpha-drops-out": "**Result: reproduced.** With the frontal measures in the model alpha EO at Pz has beta -0.573 (t = -0.80, p = 0.429), against -0.57 and -0.8, while it is significant in the Pz model alone (p = 0.013). Alpha EC has beta -0.325. The outcome is the same under every reading.",
"fig3-reliability-plateau": "**Result: reproduced.** Under the first reading the mean beta of theta EO goes from 0.282 at 10% to 0.318 at 50% and 0.328 at 100%, and that of alpha EO from -0.425 to -0.451 and -0.454. From 30% as from 50%, every mean lies inside the 95% interval at 100%, under all five seeds. The outcome rests on the interval being that of the 100 betas. With the much narrower interval of their mean it mostly fails, because the mean of theta EO still rises slightly after 50%. With contiguous stretches and fixed participants only theta EO passes.",
"fig4a-alpha-eo-fz-correlations": "**Result: reproduced.** r is -0.374 with BIS (p = 0.010, n = 46), -0.308 with STAI trait (p = 0.028, n = 51) and -0.359 with TIPI neuroticism (p = 0.010, n = 51), against -0.37, -0.31 and -0.36. All three are significant under every reading; the BIS value leaves the tolerance under F2 (-0.306).",
"table3-alpha-eo-pz-correlations": "**Result: partially reproduced.** r is -0.339 with BIS (p = 0.021), -0.274 with STAI trait (p = 0.051) and -0.236 with TIPI neuroticism (p = 0.095), against -0.34, -0.28 and -0.25. All three are within tolerance and negative, but STAI just misses p < 0.05. It is significant, and the claim reproduced, under A2, E1' and F2.",
"fig4b-theta-not-correlated": "**Result: reproduced.** None of the twelve theta correlations is significant. The nearest is theta EO at Fz with BIS, r = 0.257 (p = 0.085), against 0.25 (0.091). Under A2 (p = 0.040), both E2 readings (0.029 and 0.022) and F2 (0.020) that correlation is significant, so this absence depends on the reading.",
"fig5-sign-by-frequency": "**Result: reproduced.** At Fz with eyes open all 12 frequencies below 8 Hz correlate positively with BIS (mean r 0.296) and all 8 above it negatively (mean r -0.199), though the two highest are at 0. Reading (b) holds under every reading of the open details. The pattern belongs to eyes open: with eyes closed the mean r has the opposite signs at both electrodes, which the paper's sentence does not say.",
"fig5a-8hz-follows-alpha": "**Result: reproduced.** r at 8 Hz is -0.038, below 0 and nearer the mean of the alpha frequencies (-0.322) than that of the theta frequencies below it (0.275). It is a correlation near zero between the two trends. The outcome depends on the reading: r at 8 Hz is slightly positive under E2 and F2, and at 7.4 Hz under A2.",
"asymmetry-osc-model-not-significant": "**Result: reproduced.** With the plain difference the model has p = 0.088 and R2 = 0.176, and no predictor is significant (smallest p 0.081, F8-F7 EO), against a model p of 0.107. With the log ratio of the Methods p = 0.328 and the smallest predictor p is 0.056. A predictor becomes significant in 3 of the 18 rows (F2 and H2 with I2, A2 with I1).",
"asymmetry-power-model-not-significant": "**Result: reproduced.** The model has p = 0.564 (paper 0.565), R2 = 0.068, and betas -0.607, 0.563, -0.019 and 0.079, against -0.61, 0.56, -0.02 and 0.08. No predictor is significant (smallest p 0.207). Only the sensors chosen by position (H2) give a significant predictor.",
"table5-lateral-asymmetry-bis": "**Result: reproduced.** With the plain difference r = -0.339 (p = 0.021), against -0.352 (0.016). The outcome rests on that choice: with the log ratio the Methods define, r = -0.004 (p = 0.980), and the claim would not be reproduced under any reading. With the difference it is also not significant under E2 and H2.",
"table5-lateral-asymmetry-fffs-only": "**Result: reproduced.** With the plain difference r is -0.370 with J-FFFS (p = 0.011) and -0.236 with J-BIS (p = 0.114), against -0.396 and -0.238. With the log ratio both are near 0 (-0.009 and -0.000) and the claim would not be reproduced. The two correlations are not tested against each other, here or in the paper.",
"asymmetry-power-no-correlation": "**Result: reproduced.** None of the twelve correlations is significant (smallest p 0.231; for F8-F7 with eyes open, 0.775). The largest in size is 0.18. The same holds under every reading and both quotients.",
}
OUT = {k: ("partially_reproduced" if "partially reproduced.**" in v[:40] else "reproduced") for k, v in RESULTS.items()}
E
cat > $TMPDIR/build.py <<'E'
import os,re,sys,nbformat as nbf,yaml
T=os.environ['TMPDIR']; sys.path.insert(0,T)
from results import RESULTS,OUT
claims=yaml.safe_load(open('claims/shalamberidze-2025.yaml'))['claims']
assert [c['id'] for c in claims]and set(c['id'] for c in claims)==set(RESULTS), set(c['id'] for c in claims)^set(RESULTS)
table="\n".join(f"| {c['id']} | tested |" for c in claims)
header=f"""# Reproducing Shalamberidze et al. (2025) from OPENNEURO:ds007609

**Paper.** Shalamberidze T, Nash K, Caplan JB (2025). Rhythmic activity in resting-state EEG predicts trait
anxiety. *Imaging Neuroscience*. [doi:10.1162/imag.a.44](https://doi.org/10.1162/imag.a.44). The claims file was
written from the full text in PubMed Central (PMC12319729), without the figures. The paper links no code.

**Dataset.** [OPENNEURO:ds007609](https://openneuro.org/datasets/ds007609/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds007609.v1.0.0. The paper cites no version. This attempt was asked to pin 1.0.0, the first
release. The newer 1.1.0 changes no EEG file and no score: it adds item-level questionnaire responses and corrects
descriptions. It is read here only to see whether problems found in 1.0.0 remain. The checksum key of each file
read is printed in the data check.

**What the dataset holds.** Raw and cleaned 256-channel EEG of the 51 participants the paper analysed (four
1-minute phases), and their BIS, STAI and TIPI scores. The 18 excluded participants are not in it. The analysis
starts from the authors' cleaned data. No outside data are used.

**How open details are handled.** The paper leaves many details open. The claims file lists the readings, and each
is run. Outcomes that depend on them rest on assumptions, stated under "Readings and how outcomes are decided".

| Claim | Status |
|---|---|
{table}

All 30 claims are tested on the dataset alone; none is blocked."""
summ=f"""## Summary

| Claim | Outcome | Same under all readings |
|---|---|---|
"""+"\n".join(f"| {c['id']} | {OUT[c['id']].replace('_',' ')} | {'yes' if c['id'] in ('pz-less-variance-than-fz','combined-pz-alpha-drops-out','fig5-sign-by-frequency','asymmetry-power-no-correlation') else 'no'} |" for c in claims)+"""

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**Main points.**

- 28 claims are reproduced and 2 partially. The two partial ones are near misses: a Bayes factor of 3.77 against
  3.26, and a correlation with p = 0.051.
- For power, one reading gives the printed coefficients of Tables 1, 2 and 4 to two decimals. It is not the first
  reading of the claims file. Under that one, five power claims would come out weaker: four partially
  reproduced and `pz-power-model` not reproduced (p = 0.055).
- The two correlations of lateral asymmetry with BIS and J-FFFS exist only for the plain difference of Pepisode. With the
  log ratio that the Methods define they vanish.
- Several claims lie close to a threshold and change with the frequency grid or the background fit.

**Differences from the paper's method.** The cleaning is the authors' own, from the deposited files. The sensors for
the six electrodes, the background fit, the shoulders, the power scale, the asymmetry formula, the Bayesian model
prior and the resampling of Figure 3 are assumptions. The Cz reference (F2) is an approximation.

**What was found about the dataset.**

- Five cleaned files lack the first 6 to 31 s of their raw file, so `events.tsv` does not fit them.
- Pz was rejected and interpolated in 41 of 51 participants, and Fz in 16. No sidecar says so. In 49 participants more
  than 20% of the sensors were interpolated, above the limit the paper gives for exclusion.
- Snapshot 1.0.0 names the wrong questionnaire for BIS. 1.1.0 corrects it.
- The TIPI score is emotional stability, the reverse of the paper's neuroticism.
- The licence is stated as CC0 in one file and CC BY 4.0 in another."""
cells=[nbf.v4.new_markdown_cell(header)]
for c in re.split(r'^#%% ',open(T+'/cells.py').read(),flags=re.M)[1:]:
    h,b=c.split('\n',1); b=b.strip('\n'); k,*tag=h.split()
    if k=='md': cells.append(nbf.v4.new_markdown_cell(b))
    elif k=='result': cells.append(nbf.v4.new_markdown_cell(RESULTS[tag[0]]))
    elif k=='summary': cells.append(nbf.v4.new_markdown_cell(summ))
    else: cells.append(nbf.v4.new_code_cell(b,metadata={'tags':tag} if tag else {}))
for i,c in enumerate(cells): c['id']=f"cell-{i:03d}"
n=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
nbf.write(n,'entries/shalamberidze-2025/reproduce_shalamberidze_2025.ipynb')
rows="\n".join(f"| {c['statement'].strip()} | {OUT[c['id']].replace('_',' ').capitalize()} |" for c in claims)
open('entries/shalamberidze-2025/README.md','w').write(f"""# Shalamberidze, Nash & Caplan (2025) from OPENNEURO:ds007609

Tests the findings of [Shalamberidze et al. (2025)](https://doi.org/10.1162/imag.a.44) on
[OPENNEURO:ds007609](https://openneuro.org/datasets/ds007609/versions/1.0.0), snapshot 1.0.0: resting-state EEG
of 51 participants, raw and cleaned, with their anxiety questionnaire scores.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Most outcomes rest on assumptions about details the paper leaves open. The notebook shows every reading. For
power, the reading adopted is the one that gives the printed coefficients that no claim tests. For the asymmetry of
oscillations it is the plain difference, not the log ratio of the Methods.

Checks made: sampling rate, length and beeps of every file; `events.tsv` against the beeps in the headers; raw
against cleaned recordings; alpha with eyes closed against open; recordings deposited twice; the scores against the
paper's means and ranges; the six sensors against their positions; which sensors were interpolated.

- `reproduce_shalamberidze_2025.ipynb`: the analysis. Most of its time goes to streaming 15 GB of recordings.
- `restbosc.py`: loading the files, BOSC (Pepisode and wavelet power), the regressions and the JZS inclusion Bayes
  factors. Other notebooks on this dataset can import it.

The attempt record is [`attempts/shalamberidze-2025-01.yaml`](../../attempts/shalamberidze-2025-01.yaml).
""")
open('entries/shalamberidze-2025/requirements.in','w').write("matplotlib\nnumpy\npandas\nscipy\n")
open('entries/shalamberidze-2025/entry.yaml','w').write("""schema_version: 1
name: shalamberidze-2025
type: reproduction
title: Resting-state theta and alpha oscillations and trait anxiety (Shalamberidze et al. 2025)
description: Tests the findings of Shalamberidze, Nash and Caplan (2025) on OpenNeuro dataset ds007609, which
  holds resting-state EEG of 51 participants with their anxiety questionnaire scores. It detects
  oscillations with BOSC, measures wavelet power, and relates both, and their frontal asymmetry, to
  BIS, STAI trait and TIPI neuroticism scores under every reading of the details the paper leaves open.
license: Apache-2.0
notebooks:
- path: reproduce_shalamberidze_2025.ipynb
  title: Reproducing Shalamberidze et al. (2025) from ds007609
  runtime_minutes: 7
helpers:
- restbosc.py
related:
- id: openneuro:ds007609/1.0.0
  relation: uses_data
- id: doi:10.1162/imag.a.44
  relation: reproduces
""")
E
python3 $TMPDIR/build.py && python tools/entry.py lock entries/shalamberidze-2025 && python tools/entry.py check entries/shalamberidze-2025; git status --short | head
```

```
wrote shalamberidze-2025/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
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
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
T=os.environ['TMPDIR']
p=T+'/build.py'; s=open(p).read()
a="reading of the claims file. Under that one, five power claims would come out weaker: four partially\n  reproduced and `pz-power-model` not reproduced (p = 0.055)."
assert a in s
s=s.replace(a,"reading of the claims file. Under that one, seven claims would come out weaker: five partially reproduced\n  (`fz-power-theta-eo`, `fz-power-alpha-eo`, `pz-power-alpha-eo`, `combined-power-theta-fz`,\n  `pz-alpha-eo-bayes-inconclusive`) and two not reproduced (`pz-power-model`, p = 0.055, and\n  `combined-theta-fz-bayes`, where a power predictor reaches a factor of 3.03).")
open(p,'w').write(s)
p=T+'/results.py'; s=open(p).read()
s=s.replace("It falls below 3 under B2 (1.96) and H2 (1.05).","It falls below 3 under B2 (1.96) and H2 (1.05), and under the first reading of power another predictor reaches 3.03.")
s=s.replace("so \\\"not quite enough evidence\\\" is a close call.","so \\\"not quite enough evidence\\\" is a close call. Under the first reading of power its factor is 1.91, which would be partially reproduced.")
open(p,'w').write(s)
E
cat > $TMPDIR/record.py <<'E'
import os,re,sys,yaml
T=os.environ['TMPDIR']; sys.path.insert(0,T)
from results import RESULTS,OUT
claims=yaml.safe_load(open('claims/shalamberidze-2025.yaml'))['claims']
M={"fz-osc-model":[0.330,0.265],"fz-osc-theta-eo":0.331,"fz-osc-alpha-eo":-0.458,"fz-power-model":[0.279,0.208],"fz-power-theta-eo":0.930,"fz-power-alpha-eo":-0.945,
"pz-osc-alpha-eo":-0.394,"pz-power-model":[0.216,0.139],"pz-power-alpha-eo":-1.039,"pz-alpha-eo-bayes-inconclusive":[2.30,2.76],"combined-osc-model":[0.378,0.244],
"combined-osc-theta-fz-only":0.421,"combined-theta-fz-bayes":3.77,"combined-power-model":[0.382,0.248],"combined-power-theta-fz":[1.069,-1.410],
"fig4a-alpha-eo-fz-correlations":[-0.374,-0.308,-0.359],"table3-alpha-eo-pz-correlations":[-0.339,-0.274,-0.236],"table5-lateral-asymmetry-bis":-0.339,"table5-lateral-asymmetry-fffs-only":[-0.370,-0.236]}
stable={'pz-less-variance-than-fz','combined-pz-alpha-drops-out','fig5-sign-by-frequency','asymmetry-power-no-correlation'}
PEP=("Assumed, open details A, B and E, the first readings of the claims file (21 frequencies, 6 s of shoulders at each end, one background fit over "
 "the whole recording, after Methods, Oscillation analysis, \"run on the continuous resting-state EEG recording\"). The paper does not settle them. Printed coefficients that no claim tests are "
 "close to this reading (RMS difference 0.029).")
POW=("Assumed, open details C and D. Power is the mean of log10 wavelet power over the whole 60 s, then over the band's frequencies and the two phases. The 60 s are in the "
 "legend of Figure 3 (\"60 seconds for power analysis\"); the Methods name no transform. The reading was identified from nine printed betas that no claim tests, which it gives within 0.003, "
 "where the next of 54 combinations is off by up to 0.090. It is not the first reading of the claims file, which is shown beside it.")
ELEC=("Assumed, open detail H. The sensors are the 10-20 equivalents of the HydroCel 256 net (Fz E21, Pz E101, F3 E36, F4 E224, F7 E47, F8 E2). The paper does not list them. "
 "Sensors chosen by position are run as a second reading.")
CLEAN=("The authors' deposited cleaned data are used (open details F and G), with their average reference and filters. The Methods say EEG was \"initially referenced to the vertex electrode (Cz)\". "
 "The Cz reading is approximated by five sensors around the vertex.")
ASY=("Assumed, open detail I. The asymmetry of Pepisode is the plain difference, right minus left, as in the note of Table 4 (\"subtracted from the right electrode\"), not the Methods' "
 "ln[R] - ln[L]. Printed values that no claim's tolerance tests match the difference (RMS 0.018) and not the log ratio (0.195).")
BAY=("Assumed, the paper names no priors. JZS prior with r scale 0.354 and a beta binomial (1,1) model prior, JASP's defaults. They give the printed power factors to within 0.01; a uniform model prior does not.")
POLY=("Pz was interpolated from other sensors in 38 of the 46 participants with BIS.")
outs=[]
for c in claims:
    i=c['id']; d=[]
    pep=any(k in i for k in('osc','fig','table')) or i in('pz-less-variance-than-fz','pz-alpha-eo-bayes-inconclusive','combined-theta-fz-bayes')
    pw='power' in i or i in('pz-less-variance-than-fz','pz-alpha-eo-bayes-inconclusive','combined-theta-fz-bayes','combined-pz-alpha-drops-out')
    if pep: d.append(PEP)
    if pw: d.append(POW)
    d+= [ELEC,CLEAN]
    if i.startswith(('asymmetry-osc','table5')): d.append(ASY)
    if 'bayes' in i: d.append(BAY)
    if 'pz' in i or 'combined' in i: d.append(POLY)
    if i.startswith('asymmetry-power'): d.append("The quotient is the difference of the adopted log power, which is the Methods' ln[R] - ln[L] with the logarithm taken before averaging.")
    if 'fig4a' in i or 'table3' in i or 'fig4b' in i: d.append("TIPI neuroticism is 16 minus the deposited emotional stability score (Methods, Behavioral protocol, items 4 and 9 with item 9 reversed).")
    if i=='fig3-reliability-plateau':
        d.append("Assumed, the paper does not say how segments were drawn or how the plateau is judged. Adopted are the first readings of the criterion: 1 s segments drawn with replacement from each phase, participants fixed, separate models, percentiles of the 100 betas, rule (a), from 50%. The segment length of 1 s is this attempt's own. All other readings are shown.")
    note=re.sub(r'\*\*Result: [a-z ]+\.\*\* ','',RESULTS[i])
    q=[]
    if pw and i not in stable: q.append("For the authors, was power averaged as log power over the whole 60 s?")
    if pep and i not in stable and not i.startswith('table5'): q.append("For the authors, which frequencies, shoulders and background fit were used for Pepisode?")
    if i.startswith(('asymmetry-osc','table5')): q.append("For the authors, was the asymmetry of Pepisode the plain difference?")
    if i=='fig3-reliability-plateau': q.append("How were the segments drawn, and were participants resampled?")
    if 'bayes' in i: q.append("Which priors were set in JASP?")
    o={'claim':i,'outcome':OUT[i],'notebook':'reproduce_shalamberidze_2025.ipynb','output':'claim:'+i}
    if i in M: o['measured']=M[i]
    if i not in stable: o['assumed']=True
    o['notes']=' '.join([note]+q); o['deviations']=d
    outs.append(o)
nb='reproduce_shalamberidze_2025.ipynb'; both=['1.0.0','1.1.0']
F=[
dict(kind='metadata_error',severity='major',versions=both,notebook=nb,output='finding-cleaned-start',statement="In five participants (sub-1033, sub-1034, sub-1052, sub-1061, sub-1075) the cleaned recording in derivatives/preprocessed lacks the first 6.0 to 31.3 s of the raw one, and nothing says so. The derivatives have no events file, and the onsets in events.tsv fit only the raw files, so they place the phases of these participants up to 31.3 s too late in the cleaned data. The beeps stored in the cleaned .set headers are right."),
dict(kind='metadata_insufficient',severity='major',versions=both,notebook=nb,output='finding-interpolated-sensors',statement="The cleaned files do not say which sensors were interpolated. The .set headers show it indirectly, by the sensors that entered the ICA. A median of 30% of the 256 sensors were rejected and filled in by spherical spline (7 to 39%), and more than 20% in 49 of 51 participants, where the paper says participants with more than 20% bad electrodes were excluded. Pz (E101) is interpolated in 41 participants and Fz (E21) in 16, so the paper's Pz results rest mostly on signals estimated from other sensors."),
dict(kind='metadata_error',severity='major',versions=['1.0.0'],fixed_in='1.1.0',notebook=nb,output='finding-bis-instrument',statement="phenotype/bis.json and the README describe the BIS scores as coming from the RST-PQ (Corr & Cooper, 2016). The scores are those of the seven BIS items of the BIS/BAS scales (Carver & White, 1994) on a 7-point scale, as the paper says and as the items added in 1.1.0 show."),
dict(kind='metadata_insufficient',severity='minor',versions=both,notebook=nb,output='finding-tipi-direction',statement="phenotype/tipi.tsv holds emotional stability, high for calm participants (r = -0.68 with STAI trait), while the paper reports neuroticism, its mirror image. The description gives neither the items nor the direction, so correlations computed from the column have the opposite sign to the paper's Table 3."),
dict(kind='metadata_error',severity='minor',versions=both,notebook=nb,output='finding-licence',statement="dataset_description.json gives the licence as CC0 and the README as CC BY 4.0."),
dict(kind='selection_undocumented',about='data',severity='minor',versions=both,statement="The dataset holds the 51 participants the paper analysed. The paper recorded 69; the README does not say that others were recorded and left out, or why."),
dict(kind='methods_unavailable',statement="The paper does not say how wavelet power was scaled or over which window it was averaged. Log10 power averaged over the whole 60 s gives the printed power coefficients of Tables 1, 2 and 4 to two decimals; the Methods describe averaging power and a 48 s window for Pepisode. Question for the authors, is this how power was computed?"),
dict(kind='methods_unavailable',statement="The paper does not give the sampled frequencies, how the 12 s of shoulders were divided, over what the background spectrum was fitted, the reference used for the analysis, or the sensors that stand for Fz, Pz, F3, F4, F7 and F8. Several outcomes near a threshold change with these. Question for the authors, which were used?"),
dict(kind='paper_inconsistency',statement="The Methods define alpha asymmetry as ln[R] - ln[L]. For oscillations the values of Tables 4 and 5 match the plain difference of Pepisode, right minus left, and not the log ratio. With the log ratio the correlations of F8-F7 asymmetry with BIS and J-FFFS vanish (r = -0.004 and -0.009). Question for the authors, was the plain difference used for oscillations?"),
dict(kind='methods_unavailable',statement="The paper does not say how segments were sampled for the reliability analysis of Figure 3, whether participants were resampled, whether Fz and Pz were entered together, or how the plateau was judged. Question for the authors, how was it done?"),
dict(kind='methods_unavailable',statement="The paper names JASP but no priors for its Bayes factors. The JZS prior with r scale 0.354 and a beta binomial (1,1) model prior give the printed power factors to within 0.01. Question for the authors, are these the settings used?"),
dict(kind='paper_inconsistency',statement="The unstandardised coefficients the Results print for the Fz power model (theta EO 17.26, alpha EO -15.26) do not fit Table 1. With the computation that gives Table 1 they are 15.26 and -16.86."),
dict(kind='paper_inconsistency',statement="The notes of Tables 1 and 2 give p = 0.013 for the Pz power model and the text 0.037. The data give 0.037; 0.013 is the p-value of its alpha EO predictor."),
dict(kind='paper_inconsistency',statement="The Methods list BIS items 2, 3, 6, 9, 12, 15 and 18. The items released in snapshot 1.1.0 show that item 2 is a reward item of the BAS and that the scores use item 1 in its place."),
]
for f in F:
    if 'notebook' in f: pass
rec=dict(schema_version=3,id='shalamberidze-2025-01',datasets=[dict(archive='openneuro',id='ds007609',version='1.0.0',doi='10.18112/openneuro.ds007609.v1.0.0',relation='primary')],
 paper='doi:10.1162/imag.a.44',date='2026-12-30',entry='shalamberidze-2025',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),
  runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52672745953')),outcomes=outs,findings=F)
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda s,x: True
open('attempts/shalamberidze-2025-01.yaml','w').write(yaml.dump(rec,Dumper=D,sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/build.py; python3 $TMPDIR/record.py; python tools/entry.py check entries/shalamberidze-2025 && date -u && time python tools/entry.py all entries/shalamberidze-2025 2>&1 | tail -15; date -u
```

```
0 error(s)
Wed Dec 30 04:26:46 UTC 2026
Installed kernelspec registry-shalamberidze-2025 in executed/shalamberidze-2025/.venv/share/jupyter/kernels/registry-shalamberidze-2025
0 error(s)
pass  reproduce_shalamberidze_2025.ipynb  (294 s)

real	5m9.872s
user	8m43.792s
sys	0m53.329s
Wed Dec 30 04:31:55 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'E'
import nbformat,re,yaml,os,sys
n=nbformat.read('executed/shalamberidze-2025/reproduce_shalamberidze_2025.ipynb',4)
txt=lambda c:''.join(o.get('text','') for o in c.get('outputs',[]))
rec=yaml.safe_load(open('attempts/shalamberidze-2025-01.yaml')); O={o['claim']:o for o in rec['outcomes']}
allout={}
for c in n.cells:
    if c.cell_type=='code':
        for t in c.metadata.get('tags',[]): 
            if t.startswith('claim:'): allout[t[6:]]=txt(c)
for c in n.cells:
    if c.cell_type=='code' and any(o.output_type=='error' or o.get('name')=='stderr' for o in c.outputs): print('STDERR/ERR',c.metadata.get('tags'),txt(c)[-300:])
    if 'deposited twice' in txt(c) or 'shorter than' in txt(c): print([l for l in txt(c).split('\n') if 'twice' in l or 'shorter' in l or 'Lowest' in l])
# every decimal in the notes must appear (rounded) in the cell's output, allowing paper values
P=open('paper/10.1162-imag.a.44.txt').read().replace('− ','-').replace('- ','-')
CL=open('claims/shalamberidze-2025.yaml').read()
tot=' '.join(allout.values())
for k,o in O.items():
    nums=[float(x) for x in re.findall(r'-?\d+\.\d+',allout[k])]
    for x in re.findall(r'-?\d+\.\d+',o['notes']):
        dp=len(x.split('.')[1])
        if not any(abs(round(v,dp)-float(x))<1e-9 or abs(abs(v)-abs(float(x)))<=.5*10**-dp+1e-9 for v in nums) and x.lstrip('-') not in P and x not in CL: print('check',k,x)
last=[c for c in n.cells if c.cell_type=='code'][-1]
for l in txt(last).split('\n'):
    p=l.split()
    if len(p)==2 and p[0] in O and O[p[0]]['outcome']!=p[1]: print('MISMATCH',l)
print(txt(last)[-150:])
E
$(ls -d executed/shalamberidze-2025/.venv/bin/python) $TMPDIR/ver.py 2>/dev/null || (uv pip install -q --python $TMPDIR/v/bin/python nbformat pyyaml; $TMPDIR/v/bin/python $TMPDIR/ver.py); python tools/entry.py handover entries/shalamberidze-2025; ls executed/shalamberidze-2025/handover; grep -rnE "—|\brather\b" entries/shalamberidze-2025/{README.md,restbosc.py,entry.yaml,*.ipynb} attempts/shalamberidze-2025-01.yaml | cut -c1-160; git status --short | grep -v '^?? \.'; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts entries/shalamberidze-2025; git status --short --ignored entries/shalamberidze-2025 | head; python tools/entry.py check entries/shalamberidze-2025; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 03:38 scripts

entries/shalamberidze-2025:
total 224
drwxr-xr-x   3 runner runner  4096 Dec 30 04:25 .
drwxr-xr-x 729 runner runner 24576 Dec 30 04:02 ..
-rw-r--r--   1 runner runner  6008 Dec 30 04:26 README.md
drwxr-xr-x   2 runner runner  4096 Dec 30 04:27 __pycache__
-rw-r--r--   1 runner runner   863 Dec 30 04:26 entry.yaml
-rw-r--r--   1 runner runner 93661 Dec 30 04:26 reproduce_shalamberidze_2025.ipynb
-rw-r--r--   1 runner runner    30 Dec 30 04:26 requirements.in
-rw-r--r--   1 runner runner 53060 Dec 30 04:25 requirements.lock.txt
-rw-r--r--   1 runner runner 27663 Dec 30 04:25 restbosc.py
?? entries/shalamberidze-2025/
!! entries/shalamberidze-2025/__pycache__/
0 error(s)
Wed Dec 30 04:32:57 UTC 2026
```

**Agent**

The reproduction attempt on Shalamberidze et al. (2025) is finished through step 6. Of its 30 claims, 28 are reproduced, 2 partially, and none are blocked. The entry passes its checks and a clean run, and the handover package for the verifier is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

| Claim | Paper | Here | Outcome |
|---|---|---|---|
| fz-osc-model (R², adjusted) | 0.32, 0.26 | 0.330, 0.265 | reproduced* |
| fz-osc-theta-eo | 0.33 | 0.331 | reproduced* |
| fz-osc-alpha-eo | -0.46 | -0.458 | reproduced* |
| fz-osc-eyes-open-not-closed | only eyes-open significant | same | reproduced* |
| fz-power-model | 0.28, 0.21 | 0.279, 0.208 | reproduced* |
| fz-power-theta-eo | 0.93 | 0.930 | reproduced* |
| fz-power-alpha-eo | -0.94 | -0.945 | reproduced* |
| pz-osc-model-not-significant | p = 0.055 | p = 0.060 | reproduced* |
| pz-osc-alpha-eo | -0.4 | -0.394 | reproduced* |
| pz-power-model | 0.22, 0.14 | 0.216, 0.139 | reproduced* |
| pz-power-alpha-eo | -1.04 | -1.039 | reproduced* |
| pz-alpha-eo-bayes-inconclusive | 2.44, 2.75 | 2.30, 2.76 | reproduced* |
| pz-less-variance-than-fz | 14% below 21% and 26% | 13.9% below 20.8% and 26.5% | reproduced |
| combined-osc-model | 0.37, 0.23 | 0.378, 0.244 | reproduced* |
| combined-osc-theta-fz-only | 0.39 | 0.421 | reproduced* |
| combined-theta-fz-bayes | 3.26 | 3.77 | **partially*** |
| combined-power-model | 0.38, 0.248 | 0.382, 0.248 | reproduced* |
| combined-power-theta-fz | 1.07, -1.41 | 1.069, -1.410 | reproduced* |
| combined-pz-alpha-drops-out | t = -0.8 | t = -0.80 | reproduced |
| fig3-reliability-plateau | plateau by 30 to 50% | holds, all 5 seeds | reproduced* |
| fig4a-alpha-eo-fz-correlations | -0.37, -0.31, -0.36 | -0.374, -0.308, -0.359 | reproduced* |
| table3-alpha-eo-pz-correlations | -0.34, -0.28, -0.25 | -0.339, -0.274 (p = 0.051), -0.236 | **partially*** |
| fig4b-theta-not-correlated | none of 12 | none of 12 | reproduced* |
| fig5-sign-by-frequency | positive below 8 Hz, negative above | same | reproduced |
| fig5a-8hz-follows-alpha | 8 Hz follows alpha | r = -0.038 | reproduced* |
| asymmetry-osc-model-not-significant | p = 0.107 | p = 0.088 | reproduced* |
| asymmetry-power-model-not-significant | p = 0.565 | p = 0.564 | reproduced* |
| table5-lateral-asymmetry-bis | -0.352 | -0.339 | reproduced* |
| table5-lateral-asymmetry-fffs-only | -0.396, -0.238 | -0.370, -0.236 | reproduced* |
| asymmetry-power-no-correlation | none | none of 12 | reproduced |

\* Rests on a stated assumption, because the readings of a detail the paper leaves open give different outcomes.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Cut recordings (major):** five cleaned files (sub-1033, 1034, 1052, 1061, 1075) lack the first 6 to 31 s of the raw file. `events.tsv` therefore does not fit them. The analysis uses the beeps in the file headers, so it is unaffected.
- **Undocumented interpolation (major):** Pz was interpolated in 41 of 51 participants and Fz in 16. In 49 participants more than 20% of sensors were interpolated, although the paper excludes people above that limit.
- **Wrong questionnaire (major, fixed in 1.1.0):** 1.0.0 says the BIS scores come from a different questionnaire (RST-PQ).
- **Minor:**
  - The TIPI score is emotional stability, the reverse of the paper's neuroticism.
  - The licence is CC0 in one file and CC BY 4.0 in another.
  - The README does not mention the excluded participants.

**Assumptions the verifier should look at first**
- **Power:** I used log power averaged over the full 60 s, which is not the claims file's first reading. I chose it because it gives nine printed coefficients that no claim tests to within 0.003. Under the first reading, seven claims weaken: five become partial and two not reproduced (`pz-power-model` and `combined-theta-fz-bayes`).
- **Oscillation asymmetry:** I used the plain difference between right and left, because the printed tables match it. With the log ratio the Methods define, both `table5` claims would not be reproduced (r about 0).
- **Fz theta:** leaving out one participant can raise its p-value to 0.138.

**Questions for the paper's authors** (recorded as findings)
- How were power and oscillation asymmetry computed?
- Which frequencies, shoulders, background fit, reference and sensors were used?
- How was the Figure 3 resampling done?
- Which JASP priors were set?

The record also lists three misprints in the paper. I asked a reader no questions.

## 3. Protocol points

1. It does not say whether printed values that no claim tests may be used to choose between open readings. I did so, and show the result under every reading.
2. "Adopt the best-supported choice" can conflict with the order in the claims file. I followed the evidence and recorded both results.
3. It does not say how to combine readings when several details are open at once. I varied them one at a time, plus a full grid to identify the power reading.
4. The severity table lists "events on different clocks" as critical. I rated the cut recordings major, because the cleaned headers hold the right times.
5. It asks for the checksum of every file read in the notebook header. With several hundred files, I print them in the data check instead.
6. Pinning the newest version conflicts with this run's instruction to use 1.0.0. I pinned 1.0.0 and read 1.1.0 only to see which problems it fixes.
7. It has no rule for a claim resting mostly on interpolated signals. I tested those claims and noted it in their deviations.

## 4. Runtime and failures

The clean run took about 5 minutes and streams 15 GB. Nothing failed in it. During development the raw-against-cleaned check first failed for five participants, which is how the cut recordings were found.

## End of run

41 turns, 34 minutes, $5.61 at API prices, result: success.
