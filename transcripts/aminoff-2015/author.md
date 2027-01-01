# aminoff-2015 · author · run 52824870360

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f/tool-results/bujwc8ljl.txt

Preview (first 2KB):
Wed Dec 30 19:52:54 UTC 2026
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

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; ls -R paper entries claims attempts | head -80
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f/tool-results/bksoyjhf0.txt

Preview (first 2KB):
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/aminoff-2015.yaml
```

```
<persisted-output>
Output too large (51.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f/tool-results/bqedwpwkr.txt

Preview (first 2KB):
# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
# reference list. The findings they show are stated in the Results, from which the claims are
# written; no value was read from those figures.
# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
# settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match
# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
[... 11 more lines not kept]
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
 "file_path": "claims/aminoff-2015.yaml",
 "allow_large": true
}
```

```
1	# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
2	# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
7	# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
8	# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
9	# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
10	# reference list. The findings they show are stated in the Results, from which the claims are
11	# written; no value was read from those figures.
12	# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
13	# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
14	# settled by code.
15	# Seen of the dataset: no data and no listing of its files. The registry's record of the match
16	# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
17	# list shows fifteen subjects with two experimental runs and one localizer run each, and that runs 3
18	# to 6 and the learning tests are not evident. No criterion was changed for that.
19	#
20	# Data the paper used (Methods; S1 Supporting Methods).
[... 848 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +2000 README.md | head -c 9000; echo ======; cat docs/archives/openneuro.md; ls -lR paper; ls entries claims attempts questions queue targets | head -120
```

```
ttps://github.com/encorescience/encore-registry/issues).

## Contents

- [`protocol.lock`](protocol.lock): the version of [encore-protocol](https://github.com/encorescience/encore-protocol) the registry runs. Its [`docs/protocol.md`](https://github.com/encorescience/encore-protocol/blob/main/docs/protocol.md) says what an author and a verifier do in an attempt, and its [`docs/design.md`](https://github.com/encorescience/encore-protocol/blob/main/docs/design.md) gives the design, phasing and open decisions.
- [`docs/pilot-notes.md`](docs/pilot-notes.md): what the pilot taught, by protocol version, and [`docs/pilot-notes/`](docs/pilot-notes): one file of notes per attempt.
- [`targets/dandisets.json`](targets/dandisets.json): the queue of targets,
  dandisets that name a paper, generated by
  [`tools/build_targets.py`](tools/build_targets.py) from the public DANDI API.
  [`targets/description_papers.yaml`](targets/description_papers.yaml) adds the
  papers that a dandiset's description, but not its metadata, names as the
  source of its data.
- [`targets/pilot.yaml`](targets/pilot.yaml): the eight targets for the pilot.
- [`claims/`](claims): for each target attempted, the findings of the paper
  that were tested.
- [`attempts/`](attempts): one record per attempt, with an outcome for each
  claim, whether or not it worked.
- [`entries/`](entries): the notebooks.
- The schemas for the files above are in encore-protocol's [`schemas/`](https://github.com/encorescience/encore-protocol/tree/main/schemas).

[... 309 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -c 28000
```

```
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
   hypothesis on a dandiset starts from notebooks that already load the data
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls entries/fouke-2025 ; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -c 14000; ls docs/; cat papers/datasets/aminoff-2015.yaml; ls papers questions | head -30; ls papers/author-notes/ | grep aminoff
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
[... 339 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,os
q='{ snapshot(datasetId: "ds000149", tag: "1.0.0") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json()
json.dump(r,open(os.environ["TMPDIR"]+"/files.json","w"))
print(r["data"]["snapshot"]["description"])
for f in r["data"]["snapshot"]["files"]: print(f["filename"],f["size"],f["annexed"],f["urls"][0][:140] if f["urls"] else None)
E
python3 -c "import requests" || pip list | head; python3 $TMPDIR/ls.py; nproc; free -g; which uv matlab octave docker spm12
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
Package                   Version
------------------------- ---------
attrs                     26.1.0
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
jupyter_core              5.9.1
nbformat                  5.11.1
pip                       26.3.1
platformdirs              4.16.0
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,os
ModuleNotFoundError: No module named 'requests'
4
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "" paper/*.txt | cut -c1-120 | sed -n '8,400p' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 venv && . venv/bin/activate && uv pip install -q requests pandas numpy scipy nibabel fsspec aiohttp matplotlib statsmodels nilearn scikit-image pypdf ipykernel nbformat pyyaml && python ls.py
```

```
{'Name': 'Scene Perception', 'ReferencesAndLinks': ['https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4467091/'], 'HowToAcknowledge': None}
CHANGES 44 False https://openneuro.org/crn/datasets/ds000149/objects/4cf877f97cf8e2ba65accf3ab587b245dc6e1883?filename=CHANGES
dataset_description.json 726 False https://openneuro.org/crn/datasets/ds000149/objects/4e3ac6b45223e7766565cadc8ae58ad69d719e38?filename=dataset_description.json
.gitattributes 284 False https://openneuro.org/crn/datasets/ds000149/objects/9033cfb3fffc6cd7fc6678ff17eddba7acb2fcd0?filename=.gitattributes
T1w.json 291 False https://openneuro.org/crn/datasets/ds000149/objects/95366bf54359ae1526522d5f39b64850838c7c8f?filename=T1w.json
participants.tsv 203 False https://openneuro.org/crn/datasets/ds000149/objects/69b7b9192ceb8b105f48c691c1669766b6f33820?filename=participants.tsv
task-picturemanualresponse_bold.json 444 False https://openneuro.org/crn/datasets/ds000149/objects/9f91d8f3c66f0785531b86063a57249375bf2807?filename=task-picturemanualresponse_bold.json
task-picturenback_bold.json 401 False https://openneuro.org/crn/datasets/ds000149/objects/1723edf577f4f505e727def9c102830ae72fc206?filename=task-picturenback_bold.json
sub-15/func/sub-15_task-picturemanualresponse_run-01_bold.nii.gz 80486236 True https://s3.amazonaws.com/openneuro.org/ds000149/sub-15/func/sub-15_task-picturemanualresponse_run-01_bold.nii.gz?versionId=OQWaPaIIAfJQp.b3X
sub-15/func/sub-15_task-picturemanualresponse_run-01_events.tsv 7106 False https://openneuro.org/crn/datasets/ds000149/objects/9629561a5c0571a59b91ecd8b5e6cb2014b86cdd?filename=sub-15_task-picturemanualresponse_run-
sub-15/func/sub-15_task-picturemanualresponse_run-02_bold.nii.gz 80365055 True https://s3.amazonaws.com/openneuro.org/ds000149/sub-15/func/sub-15_task-picturemanualresponse_run-02_bold.nii.gz?versionId=GXfCD0NiJ9g2zwZmW
sub-15/func/sub-15_task-picturemanualresponse_run-02_events.tsv 7100 False https://openneuro.org/crn/datasets/ds000149/objects/813621afa4a7ea039b36
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '37p;43,70p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '71,86p;95,107p;117,175p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python -I -c "
import pypdf,glob
for p in pypdf.PdfReader(glob.glob('paper/*.pdf')[0]).pages: print(p.extract_text())"
cat > meta.py <<'E'
import json,os,requests,io,pandas as pd
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
get=lambda n:requests.get(F[n]['urls'][0]).content.decode()
for n in F:
    if '/' not in n: print('##',n); print(get(n))
for n in ['sub-15/func/sub-15_task-picturemanualresponse_run-01_events.tsv','sub-15/func/sub-15_task-picturenback_run-01_events.tsv','sub-02/func/sub-02_task-picturenback_run-01_events.tsv']:
    t=get(n); print('##',n,len(t.splitlines())); print('\n'.join(t.splitlines()[:70]))
E
python meta.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > survey.py <<'E'
import json,os,requests,io,pandas as pd,gzip,zlib,nibabel as nib,numpy as np
F={f['filename']:f for f in json.load(open(os.environ['TMPDIR']+'/files.json'))['data']['snapshot']['files']}
q='{ dataset(id:"ds000149"){ snapshots { tag created } } }'
print(requests.post("https://openneuro.org/crn/graphql",json={"query":q}).json())
for n in sorted(F):
    if n.endswith('.nii.gz'):
        r=requests.get(F[n]['urls'][0],headers={'Range':'bytes=0-200000'}); d=zlib.decompressobj(31).decompress(r.content)
        h=nib.Nifti1Header.from_fileobj(io.BytesIO(d[:352]),check=False)
        print(n.split('/')[-1][:55],h.get_data_shape(),np.round(h.get_zooms(),3),h.get_data_dtype(),h['qform_code'],h['sform_code'],F[n]['id'][-40:],nib.aff2axcodes(h.get_best_affine()),h['descrip'],h.get_xyzt_units())
cols=set()
for n in sorted(F):
    if n.endswith('events.tsv'):
        t=pd.read_csv(F[n]['urls'][0],sep='\t'); t.columns=[c.strip() for c in t.columns]
        b=t.block_kind.astype(str).str.strip()
        if 'manual' in n:
            s=t[b!='fix']; ch=s[s.fixation_kind=='green']
            bl=s[(b!=b.shift())[s.index]]
            print(n[-52:],len(t),list(t.columns) if tuple(t.columns) not in cols else '',b[b!='fix'].value_counts().to_dict() if tuple(t.columns) not in cols else '', 'nblk',(b!='fix').groupby((b!=b.shift()).cumsum()).any().sum(),'end',round(t.onset.iloc[-1]+t.duration.iloc[-1],1),'fix',s.fixation_kind.value_counts().to_dict(),'resp',s.response.astype(float).sum(),'green noresp',(ch.response.astype(float)==0).sum(),'red resp',((s.fixation_kind=='red')&(s.response.astype(float)==1)).sum(),'gaps', round(t.onset.diff().max(),1), 'onset resid', round(np.abs(t.onset.diff()[1:]-t.duration.shift()[1:]).max(),2))
        else:
            c=t.condition.astype(str).str.strip(); r=pd.to_numeric(t.response,errors='coerce')
            print(n[-46:],len(t),b.value_counts().to_dict(),'end',round(t.onset.iloc[-1]+t.duration.iloc[-1],1),c.value_counts().to_dict(),'resp',r.sum(),'same resp',r[c=='same'].sum(),'first',b[b!='fix'].iloc[0])
        cols.add(tuple(t.columns))
E
python survey.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; uv pip install antspyx 2>&1 | tail -3; uv pip install dipy 2>&1 | tail -2
python - <<'E'
import requests
for u in ["https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02","https://templateflow.s3.amazonaws.com/?versions&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOCPA","https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz","https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/commits","https://neurovault.org/api/images/1699/"]:
    try:
        r=requests.get(u,timeout=30,stream=True); print(u,r.status_code,r.headers.get('content-length'),r.raw.read(1500)[:1500])
    except Exception as e: print(u,repr(e)[:200])
E
```

```
{'data': {'dataset': {'snapshots': [{'tag': '5b4f3968a2fbf1001d88ad0b', 'created': '2018-07-18T12:58:50.000Z'}, {'tag': '1.0.0', 'created': '2020-08-07T18:40:15.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
sub-01_T1w.nii.gz (256, 256, 176) [1. 1. 1.] float32 1 1 -14baeb3f5d90f891ad4984c928dc92df.nii.gz ('P', 'S', 'R') np.bytes_(b'FSL5.0') ('mm', 'sec')
sub-01_task-picturemanualresponse_run-01_bold.nii.gz (96, 96, 36, 224) [2. 2. 3. 2.] int16 1 1 -29d2a574ea7d93150a08039603285862.nii.gz ('L', 'A', 'S') np.bytes_(b'FSL5.0') ('mm', 'sec')
sub-01_task-picturemanualresponse_run-02_bold.nii.gz (96, 96, 36, 224) [2. 2. 3. 2.] int16 1 1 -5841456dca54989308b3d208aea5a883.nii.gz ('L', 'A', 'S') np.bytes_(b'FSL5.0') ('mm', 'sec')
sub-01_task-picturenback_run-01_bold.nii.gz (96, 96, 31, 152) [2. 2. 3. 2.] int16 1 1 -bd594d41db9bf64c43ac0ea5fa244960.nii.gz ('L', 'A', 'S') np.bytes_(b'') ('mm', 'sec')
sub-02_T1w.nii.gz (256, 256, 176) [1. 1. 1.] float32 1 1 -da539d775ca9fc2cb557cd93f03c35ee.nii.gz ('P', 'S', 'R') np.bytes_(b'FSL5.0') ('mm', 'sec')
sub-02_task-picturemanualresponse_run-01_bold.nii.gz (96, 96, 31, 224) [2. 2. 3. 2.] int16 1 1 -7d0b1d8fc783a076fb9f7803cc1e3126.nii.gz ('L', 'A', 'S') np.bytes_(b'') ('mm', 'sec')
sub-02_task-picturemanualresponse_run-02_bold.nii.gz (96, 96, 31, 224) [2. 2. 3. 2.] int16 1 1 -bc9c7ed80124ba845fa926310d610655.nii.gz ('L', 'A', 'S') np.bytes_(b'') ('mm', 'sec')
sub-02_task-picturenback_run-01_bold.nii.gz (96, 96, 31, 152) [2. 2. 3. 2.] int16 1 1 -0d2524768ed4dad1cd026405facb25e2.nii.gz ('L', 'A', 'S') np.bytes_(b'') ('mm', 'sec')
sub-03_T1w.nii.gz (256, 256, 176) [1. 1. 1.] float32 1 1 -684cab3a326dd83eb30ecb36f57af92b.nii.gz ('P', 'S', 'R') np.bytes_(b'FSL5.0') ('mm', 'sec')
sub-03_task-picturemanualresponse_run-01_bold.nii.gz (96, 96, 31, 224) [2. 2. 3. 2.] int16 1 1 -0cfb7c52714cf74c256d0435f73c3cbe.nii.gz ('L', 'A', 'S') np.bytes_(b'') ('mm', 'sec')
sub-03_task-picturemanualresponse_run-02_bold.nii.gz (96, 96, 31, 22
[... 95 more lines not kept]
```

```
- scipy==1.18.1
 + scipy==1.15.3
 + webcolors==26.12.1
 + typer==0.34.0
 + typing-inspection==0.4.5
https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02 200 None b'<?xml version="1.0" encoding="UTF-8"?>\n<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/"><Name>templateflow</Name><Prefix>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02</Prefix><KeyCount>41</KeyCount><MaxKeys>1000</MaxKeys><IsTruncated>false</IsTruncated><Contents><Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz</Key><LastModified>2025-11-12T19:28:12.000Z</LastModified><ETag>&quot;b28139dd120e83da003d717b5ef51f42&quot;</ETag><ChecksumAlgorithm>CRC64NVME</ChecksumAlgorithm><ChecksumType>FULL_OBJECT</ChecksumType><Size>1412252</Size><StorageClass>STANDARD</StorageClass></Contents><Contents><Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-DiFuMo_desc-1024dimensions_probseg.nii.gz</Key><LastModified>2025-11-12T19:28:20.000Z</LastModified><ETag>&quot;23abd02f93258f4516955464123a92b0-2&quot;</ETag><ChecksumAlgorithm>CRC64NVME</ChecksumAlgorithm><ChecksumType>FULL_OBJECT</ChecksumType><Size>1280082275</Size><StorageClass>STANDARD</StorageClass></Contents><Contents><Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-DiFuMo_desc-128dimensions_probseg.nii.gz</Key><LastModified>2025-11-12T19:28:07.000Z</LastModified><ETag>&quot;2667054bae3f4453f61ac7b1319057e3&quot;</ETag><ChecksumAlgorithm>CRC64NVME</ChecksumAlgorithm><ChecksumType>FULL_OBJECT</ChecksumType><Size>185269500</Size><StorageClass>STANDARD</StorageClass></Contents><Contents><Key>tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-DiFuMo_desc-256dimensions_probseg.nii.gz</Key><La'
https://templateflow.s3.amazonaws.com/?versions&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_atlas-HOCPA 200 None b'<?xml version="1.0" encoding="UTF-8"?>\n<ListVersionsResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/"><Name>templateflow</Name><Prefix>tpl-MNI152NLin6
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'E'
import requests,re
for t in ["MNI152NLin6Asym","MNI152NLin2009cAsym"]:
    r=requests.get(f"https://templateflow.s3.amazonaws.com/?versions&prefix=tpl-{t}/tpl-{t}_res-0",timeout=30).text
    for v in re.findall(r"<Version>.*?</Version>",r):
        k=re.search("<Key>(.*?)</Key>",v)[1]; 
        if 'true' in re.search("<IsLatest>(.*?)<",v)[1] and not re.search("DiFuMo|Schaefer",k): print(k,re.search("<VersionId>(.*?)<",v)[1],re.search("ETag>&quot;(.*?)&",v)[1],re.search("<Size>(.*?)<",v)[1])
for u in ["https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_dseg.tsv","https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOSPA_dseg.tsv"]:
    r=requests.get(u,timeout=20); print(r.status_code, r.headers.get('x-amz-version-id'), r.text[:4000])
for u in ["https://www.gin.cnrs.fr/wp-content/uploads/AAL3v2_for_SPM12.tar.gz","https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"]:
    try: r=requests.get(u,timeout=15,stream=True); print(u,r.status_code,r.headers.get('content-length'))
    except Exception as e: print(u,repr(e)[:100])
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "python\b\|PYTHON\|timeout\|3\.1[0-9]" tools/entry.py | head -40; python - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
for c in nb.cells[:8]+nb.cells[-3:]: print('---',c.cell_type,c.metadata); print(c.source[:1800])
E
sed -n '/^def check/,/^def run/p' tools/entry.py | head -330
```

```
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_T1w.nii.gz NzW5B7UVDfPGGb6xHTgg0YYfCMzuvusS a50c78510a328cbb12d37e7d566109fe 11027773
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-17n_dseg.nii.gz 17_oNwi7JiffaEy4z57DgkmhcF9xDCHz 1ad4677185f914bbad9b596e7dba10bb 49881
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-17n_dseg.tsv XFZHNPvfimLbcBB_VyR72odyzrKXoV5P 9056059a30ec000b2ac36ec13236c129 373
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-7n_dseg.nii.gz .G8UDYlS0_cno2Chbfe7vDyEiJ_BawUA a7d0cfb810d4a54310f17b4e8be3067f 42133
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Buckner2011_seg-7n_dseg.tsv VsQzq5Lfy6Ppmr.yWSFrKXtVUbn9wSS. 63a54c16e2512bbc1acc29b8657080e3 150
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Diedrichsen2009_dseg.json R9nUKT2PiUlqS0yz8in_QuG0PqWdGtCl 09618e47460755ad349d5d5d0fa06514 1836
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Diedrichsen2009_dseg.nii.gz frCz2ZPpIdPs_6R8Sxu7478lD74Pt1M8 4e98b62d28ade5c38d257d68e71ad130 40628
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-Diedrichsen2009_dseg.tsv CblkS7nsV19W.QkHClr5FzAUArs8q38u 78bc9fad43f9c02ecfac74a03de44144 767
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_desc-th0_dseg.nii.gz jd4O_IrTPRMvvYo7r6PKMvhzpA6.zF3l d63d77912c36e4de13de57663783db91 203544
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_desc-th25_dseg.nii.gz pTBecSMw1P8KBZd_Xwgw7HfFFp4FB2JF d3e113c9a24a3120751123e6b2176207 165281
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_desc-th50_dseg.nii.gz q5MY8V01.ALNUe2NhcEF1Ww.ebhfmixG 088af332e0432dc31bb6d5a413aea977 139400
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPAL_probseg.nii.gz 5ijOU9I1UEcA_djzu2ZoBWyBsdTSH4i1 baf2afaaf7d77abf8eec29cd46ab849d 11414054
tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-HOCPA_desc-th0_dseg.nii.gz oRHEgz_dcZG2deHa4iM8SKR4J8vlI.J6 bcfa54726755fbacec0e052a77f61455 192924
tpl-MNI152NLin6Asym/tpl-MNI152NLi
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; tail -c 7000 attempts/fouke-2025-01.yaml; ls schemas; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties'].get('findings'))[:5000]);print(json.dumps(s['properties']['outcomes'])[:4000]);print(json.dumps(s['properties']['inputs']))"; cat questions/README.md | head -40
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f/tool-results/bw24a2053.txt

Preview (first 2KB):
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
66:PYTHON_VERSION = "3.13"
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
509:    (entries from before the field), else the registry's default for new entries, PYTHON_VERSION."""
511:    if entry.get("python"):
512:        return str(entry["python"])
518:    return PYTHON_VERSION
521:def set_python(entry_dir: Path, version: str) -> None:
[... 11 more lines not kept]
```

```
ster-all-codes
    agrees: true
    outcome: reproduced
    reason: Agree. The per-fish Mann-Whitney test resolves the point on independence in the ANOVA
      (p = 0.02).
    response: No change needed.
  - claim: fig1d-median-velocity
    agrees: true
    outcome: reproduced
    reason: Agree.
    response: No change needed.
  - claim: fig1d-zf-forward-faster-than-static
    agrees: true
    outcome: reproduced
    reason: Agree. The notes say "the start of a 4-hour blank block"; four hours is the protocol's
      length, and the files hold code-20 blocks of 0.2 to 787.3 min.
    response: The notes and the notebook now give the protocol's 4 hours and the observed 0.2 to 787.3
      min.
  - claim: fig1d-dc-no-modulation
    agrees: true
[... 154 more lines not kept]
```

**Agent**

I'll write the helper module now, doing the SPM steps in numpy and registration in ANTs, and time each stage on one participant.

**Agent calls Bash**

```bash
mkdir -p ~/work/encore-registry/encore-registry/entries/aminoff-2015; cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; cat > scenes.py <<'E'
"""Loading, preprocessing, GLMs and regions for OpenNeuro ds000149 (Aminoff & Tarr 2015).

The paper used SPM8, MarsBaR and the rWLS toolbox under Matlab. None of them can be installed in a locked Python
environment, so their steps are written out here in numpy. M1 to M7 and O1 to O8 are the shared methods and open
details named in the header of claims/aminoff-2015.yaml, which cites the paper's Methods, "fMRI analysis".

Where each choice comes from
- Realignment to the mean image, six parameters (M1; Methods, Preprocessing). The least-squares scheme, with 5 mm
  smoothing and 4 mm sampling, is SPM's default (a standard choice).
- GLM (M2; Methods, General Linear Model): canonical response, 16 s blocks, 128 s high-pass filter, six motion
  regressors, robust weighted least squares. Scaling each run to a mean of 100 and the analysis mask at 0.8 of the
  global mean are SPM's defaults (standard choices).
- rWLS: "estimated the noise covariates and temporal auto-correlation" (same paragraph). The variance of every image is
  estimated from the residuals pooled over voxels, images are weighted by its inverse, and an AR(1) coefficient pooled
  over voxels is removed after it.
- Localizer smoothed at 6 mm, group maps at 4 mm, no smoothing for regions (M1).
- Threshold of the localizer: family-wise error by random field theory or Bonferroni, the lower one, as SPM does (M4).
- Region names: Harvard-Oxford and FreeSurfer (Desikan-Killiany) labels in MNI space. The paper names no atlas; these are
  assumptions, listed at `REGIONS`.
"""
import gzip
import io
import os

os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, optimize, special, stats

DATASET, TAG = "ds000149", "1.0.0"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 16)]
TR = 2.0
# Names of the paper for the block labels of the events files
CONDITIONS = {"SpId": "SPID", "Sp": "SP", "ID": "ID", "NC": "NA", "hallway": "hallways", "longroad": "roads",
              "intersection": "intersections", "wkobj": "objects", "scrambledobj": "scrambled"}
NAMES = list(CONDITIONS.values())
SCENES = ["hallways", "roads", "intersections"]


def weights(plus, minus=()):
    """Contrast over the nine conditions; each side's conditions weigh the same."""
    c = np.zeros(len(NAMES))
    for n in plus:
        c[NAMES.index(n)] += 1 / len(plus)
    for n in minus:
        c[NAMES.index(n)] -= 1 / len(minus)
    return c


CONTRASTS = {
    "SPID-NA": weights(["SPID"], ["NA"]), "SP-NA": weights(["SP"], ["NA"]), "ID-NA": weights(["ID"], ["NA"]),
    "assoc-NA": weights(["SPID", "SP", "ID"], ["NA"]), "scenes": weights(SCENES), "objects": weights(["objects"]),
    "scenes-objscr": weights(SCENES, ["objects", "scrambled"]),
}

# ---------------------------------------------------------------- reading


def _get(url, **kw):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 4:
                raise


def files(tag=TAG):
    """The snapshot's files: name -> dict with size, id (checksum) and urls (urls[0] is pinned to the snapshot)."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, tag)
    for attempt in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
    r.raise_for_status()
    raise RuntimeError(r.text[:300])


def name(sub, kind, run=1):
    task = {"exp": "picturemanualresponse", "loc": "picturenback"}.get(kind)
    return f"{sub}/anat/{sub}_T1w.nii.gz" if kind == "T1" else f"{sub}/func/{sub}_task-{task}_run-{run:02d}_bold.nii.gz"


def read_text(F, n):
    return _get(F[n]["urls"][0]).text


def read_events(F, sub, kind, run=1):
    t = pd.read_csv(io.StringIO(read_text(F, name(sub, kind, run).replace("_bold.nii.gz", "_events.tsv"))), sep="\t",
                    keep_default_na=False)
    t.columns = [c.strip() for c in t.columns]
    for c in t.columns:
        if not pd.api.types.is_numeric_dtype(t[c]):
            t[c] = t[c].astype(str).str.strip()
    return t


def blocks(events):
    """Onset, duration and label of each stimulus block, from the trials of the events file."""
    k = events.block_kind
    e = events[~k.isin(["fix", "EndFix"])]
    g = (k != k.shift()).cumsum()[e.index]
    return e.groupby(g).agg(onset=("onset", "first"), end=("onset", "last"), dur=("duration", "last"), kind=("block_kind", "first"),
                            n=("onset", "size")).assign(duration=lambda d: d.end + d.dur - d.onset).reset_index(drop=True)


def read_nifti(url):
    img = nib.Nifti1Image.from_bytes(gzip.decompress(_get(url).content))
    return np.asarray(img.dataobj, dtype=np.float32), img.affine, img.header


# ---------------------------------------------------------------- realignment (M1)


def _rigid(q):
    a, b, c = q[3:]
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c)
    T = np.eye(4)
    T[:3, 3] = q[:3]
    R = np.eye(4)
    R[:3, :3] = (np.array([[1, 0, 0], [0, ca, sa], [0, -sa, ca]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
                 @ np.array([[cc, sc, 0], [-sc, cc, 0], [0, 0, 1]]))
    return T @ R


def _params(M):
    b = np.arcsin(np.clip(M[0, 2], -1, 1))
    a = np.arctan2(M[1, 2], M[2, 2])
    c = np.arctan2(M[0, 1], M[0, 0])
    return np.r_[M[:3, 3], a, b, c]


class Aligner:
    """Rigid least-squares registration of volumes to a reference, in world coordinates (SPM's scheme)."""

    def __init__(self, ref, aff, fwhm=5.0, sep=4.0):
        self.fwhm, vox = fwhm, np.sqrt((aff[:3, :3] ** 2).sum(0))
        self.sig = fwhm / 2.3548 / vox
        r = ndimage.gaussian_filter(ref, self.sig)
        coef = ndimage.spline_filter(r, 3)
        g = np.meshgrid(*[np.arange(2, n - 2, max(sep / v, 1)) for n, v in zip(ref.shape, vox)], indexing="ij")
        vx = np.stack([x.ravel() for x in g] + [np.ones(g[0].size)])
        self.pts = aff @ vx
        inv = np.linalg.inv(aff)
        self.ref = ndimage.map_coordinates(coef, vx[:3], order=3, prefilter=False)
        J = []
        for i in range(6):
            d = 0.05 if i < 3 else 0.0005
            q = np.zeros(6)
            q[i] = d
            J.append((ndimage.map_coordinates(coef, (inv @ _rigid(q) @ self.pts)[:3], order=3, prefilter=False) - self.ref) / d)
        self.J = np.stack(J, 1)

    def fit(self, vol, aff, M=np.eye(4), n=16):
        """M maps a point of the reference to the same tissue in the volume, both in mm."""
        coef = ndimage.spline_filter(ndimage.gaussian_filter(vol, self.sig), 2)
        inv = np.linalg.inv(aff)
        lim = np.array(vol.shape)[:, None] - 1
        last = np.inf
        for _ in range(n):
            c = (inv @ M @ self.pts)[:3]
            ok = ((c >= 0) & (c <= lim)).all(0)
            v = ndimage.map_coordinates(coef, c[:, ok], order=2, prefilter=False)
            X = np.c_[self.J[ok], v]
            # v(M x) = ref(x + shift) / s, so ref = s v - J q
            sol = np.linalg.solve(X.T @ X, X.T @ self.ref[ok])
            q = sol[:6]
            M = M @ _rigid(q)
            step = np.abs(np.r_[q[:3], q[3:] * 60]).max()
            if step < 0.002 or step > last * 4:
                break
            last = step
        return M


def reslice(vol, aff, M, pts):
    c = (np.linalg.inv(aff) @ M @ pts)[:3]
    return ndimage.map_coordinates(vol, c, order=3, mode="nearest").astype(np.float32)


# ---------------------------------------------------------------- GLM (M2)


def hrf(dt):
    """SPM's canonical haemodynamic response."""
    t = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(t, 6) - stats.gamma.pdf(t, 16) / 6
    return h / h.sum()


def design(bl, labels, motion, n):
    """One run: convolved blocks in the order of `labels`, motion, and the 128 s cosine set; no constant."""
    dt = TR / 16
    X = []
    for lab in labels:
        u = np.zeros(n * 16 + 256)
        for o, d in bl[bl.kind == lab][["onset", "duration"]].values:
            u[int(round(o / dt)):int(round((o + d) / dt))] = 1
        X.append(np.convolve(u, hrf(dt))[: n * 16: 16])
    k = int(np.floor(2 * n * TR / 128 + 1))
    dct = np.sqrt(2 / n) * np.cos(np.pi * np.outer(np.arange(n) + 0.5, np.arange(1, k)) / n)
    return np.stack(X, 1), np.c_[motion - motion.mean(0), dct]


def stack(runs):
    """Runs side by side: condition columns of each run, then nuisance and constant of each run."""
    T = sum(len(r[0]) for r in runs)
    cols, at = [[], []], 0
    for C, N in runs:
        for k, B in enumerate((C, np.c_[N, np.ones(len(N))])):
            Z = np.zeros((T, B.shape[1]))
            Z[at:at + len(B)] = B
            cols[k].append(Z)
        at += len(C)
    return np.concatenate(cols[0] + cols[1], 1)


def fit_glm(Y, X, lengths, method="rwls"):
    """Least squares after whitening. Returns betas, residual variance, inv(X'X), df, residuals, and noise estimates."""
    T, p = X.shape
    w, rho = np.ones(T), 0.0

    def white(A, w, rho):
        A = A / np.sqrt(w)[:, None]
        if rho:
            B, at = A.copy(), 0
            for n in lengths:
                B[at + 1:at + n] = (A[at + 1:at + n] - rho * A[at:at + n - 1]) / np.sqrt(1 - rho ** 2)
                at += n
            return B
        return A

    def solve(w, rho, Y):
        Xw, Yw = white(X, w, rho), white(Y, w, rho)
        P = np.linalg.pinv(Xw)
        b = P @ Yw
        return Xw, P, b, Yw - Xw @ b

    if method == "rwls":
        S = Y[:, ::5].astype(float)
        for _ in range(3):
            Xw, P, _, R = solve(w, 0, S)
            lev = 1 - np.einsum("ij,ji->i", Xw, P)
            v = (R ** 2 / (R ** 2).mean(0)).mean(1) / lev * lev.mean()
            w = w * v
            w /= np.exp(np.log(w).mean())
        Xw, P, _, R = solve(w, 0, S)
        R = R / np.sqrt((R ** 2).mean(0))
        start = np.r_[0, np.cumsum(lengths)[:-1]]
        lag = np.ones(T - 1, bool)
        lag[start[1:] - 1] = False
        obs = (R[1:] * R[:-1])[lag].sum() / (R ** 2).sum()
        M = np.eye(T) - Xw @ P
        idx = np.arange(T)
        same = np.searchsorted(start, idx, "right")
        same = same[:, None] == same[None]

        def expected(r):  # lag-1 correlation the residuals of an AR(1) with coefficient r would have
            Q = M @ (np.where(same, r ** np.abs(idx[:, None] - idx[None]), 0) if r else np.eye(T)) @ M
            return np.diag(Q, 1)[lag].sum() / np.trace(Q)

        rho = optimize.brentq(lambda r: expected(r) - obs, -0.5, 0.95, xtol=1e-3)
    Xw, P, b, R = solve(w, rho, Y)
    df = T - np.linalg.matrix_rank(Xw)
    return dict(beta=b.astype(np.float32), s2=((R ** 2).sum(0) / df).astype(np.float32), cov=P @ P.T, df=df, resid=R, rho=rho, w=w)


def tstat(fit, c):
    return (c @ fit["beta"]) / np.sqrt(fit["s2"] * (c @ fit["cov"] @ c))


# ---------------------------------------------------------------- random field theory (M4, FWE)


def resels(mask, R, df):
    """Resel counts of the search volume, with the smoothness estimated from the standardized residuals."""
    Z = R / np.sqrt((R ** 2).sum(0))
    idx = np.full(mask.shape, -1)
    idx[mask] = np.arange(mask.sum())
    f = []
    for ax in range(3):
        a = np.moveaxis(idx, ax, 0)
        ok = (a[1:] >= 0) & (a[:-1] >= 0)
        lam = ((Z[:, a[1:][ok]] - Z[:, a[:-1][ok]]) ** 2).sum(0).mean()
        f.append(np.sqrt(4 * np.log(2) / lam))
    m = mask
    P = m.sum()
    E = [(m & np.roll(m, -1, a)).sum() for a in range(3)]
    Fa = {(a, b): (m & np.roll(m, -1, a) & np.roll(m, -1, b) & np.roll(m, (-1, -1), (a, b))).sum() for a, b in ((0, 1), (0, 2), (1, 2))}
    q = m & np.roll(m, -1, 0)
    q = q & np.roll(q, -1, 1)
    C = (q & np.roll(q, -1, 2)).sum()
    r = [1 / x for x in f]
    R0 = P - sum(E) + sum(Fa.values()) - C
    R1 = (E[0] - Fa[0, 1] - Fa[0, 2] + C) * r[0] + (E[1] - Fa[0, 1] - Fa[1, 2] + C) * r[1] + (E[2] - Fa[0, 2] - Fa[1, 2] + C) * r[2]
    R2 = (Fa[0, 1] - C) * r[0] * r[1] + (Fa[0, 2] - C) * r[0] * r[2] + (Fa[1, 2] - C) * r[1] * r[2]
    return np.array([R0, R1, R2, C * r[0] * r[1] * r[2]], float), f


def fwe_t(p, df, res, nvox):
    """t threshold at family-wise error p, one-sided: random field theory or Bonferroni, the lower."""
    def ec(t):
        a, g = 4 * np.log(2), special.gammaln
        b = np.exp(g((df + 1) / 2) - g(df / 2))
        k = (1 + t * t / df) ** ((1 - df) / 2)
        d = [stats.t.sf(t, df), np.sqrt(a) / (2 * np.pi) * k, a / (2 * np.pi) ** 1.5 * b / np.sqrt(df / 2) * t * k,
             a ** 1.5 / (2 * np.pi) ** 2 * k * ((df - 1) / df * t * t - 1)]
        return float(res @ d)
    return min(optimize.brentq(lambda t: ec(t) - p, 2.5, 60), stats.t.isf(p / nvox, df))


# ---------------------------------------------------------------- atlases and registration

TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_"
# TemplateFlow, S3 object versions, with the MD5 of each file
ATLAS = {
    "T1": ("res-02_T1w.nii.gz", "r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd", "fd572b03d10cc9ead895bcc0a183542a"),
    "brain": ("res-02_desc-brain_mask.nii.gz", "BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A", "8c65c6e5da2c361baa571cb39431f34c"),
    "HO": ("res-01_atlas-HOCPAL_desc-th25_dseg.nii.gz", "W.ZKY8GldsM2JbWe5GfBi61jFl_VeQJH", "ff7499843763e443c1bc92abf1b66cff"),
    "FS": ("res-01_seg-aparcaseg_dseg.nii.gz", "GiN4UR.E3ZDBXbPCkYyAoWs.s8.5WtEm", "b1bd84b8ca1c011eb46c69840701d79d"),
}


def read_atlas(k):
    import hashlib
    n, v, md5 = ATLAS[k]
    raw = _get(TF + n, params={"versionId": v}).content
    assert hashlib.md5(raw).hexdigest() == md5, k
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw))


def to_ants(a, aff):
    import ants
    lps = np.diag([-1.0, -1, 1, 1]) @ aff
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(a, dtype=np.float32), origin=list(lps[:3, 3]), spacing=list(sp), direction=lps[:3, :3] / sp)
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,os; sys.path.insert(0,sys.argv[1]); import scenes as S, numpy as np, resource
t=time.time(); F=S.files(); print('list',time.time()-t)
for sub in ['sub-01','sub-02']:
  for k,r in [('exp',1),('exp',2),('loc',1)]:
    t=time.time(); Y,a,h=S.read_nifti(F[S.name(sub,k,r)]['urls'][0]); print(sub,k,r,Y.shape,'read',round(time.time()-t,1),'mean',Y.mean(),Y.max(),h['scl_slope'],a[:3].round(2).tolist(), [round(float(Y[...,i].mean()),1) for i in (0,1,2,3,10,100)])
    if sub=='sub-02':
      t=time.time(); A=S.Aligner(Y[...,0],a); print('init',time.time()-t,A.pts.shape)
      t=time.time(); P=[S._params(A.fit(Y[...,i],a)) for i in range(0,60,6)]; print('fit/vol',(time.time()-t)/10); print(np.round(np.array(P)*[1,1,1,57.3,57.3,57.3],3)[-3:])
      # recovery test
      q=np.r_[.6,-.4,.8,.01,-.012,.008]; M=S._rigid(q); g=np.meshgrid(*[np.arange(n) for n in Y.shape[:3]],indexing='ij'); pts=a@np.stack([x.ravel() for x in g]+[np.ones(g[0].size)])
      t=time.time(); v=S.reslice(Y[...,0],a,M,pts).reshape(Y.shape[:3]); print('reslice',time.time()-t); print('recover',np.round(S._params(A.fit(v,a)),4),'expected inverse',np.round(S._params(np.linalg.inv(M)),4))
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
. $TMPDIR/venv/bin/activate; time python $TMPDIR/t1.py $PWD
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > at.py <<'E'
import sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S,numpy as np,requests
ho=S.read_atlas('HO'); fs=S.read_atlas('FS'); d=np.asarray(ho.dataobj).astype(int); e=np.asarray(fs.dataobj).astype(int)
print(d.shape,d.max(),e.shape, len(np.unique(d)))
for nm,A,img in [('HO',d,ho),('FS',e,fs)]:
    for l in np.unique(A)[1:]:
        ijk=np.argwhere(A==l); x=(img.affine[:3,:3]@ijk.T+img.affine[:3,3:]); print(nm,l,len(ijk),'com',x.mean(1).round().astype(int),'y',int(x[1].min()),int(x[1].max()),'z',int(x[2].min()),int(x[2].max()))
r=requests.get(S.TF[:-0 or None]+"atlas-HOCPAL_dseg.tsv"); print(r.status_code,r.text[:600])
E
python at.py
```

```
Exit code 1
list 0.24128246307373047
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 5, in <module>
    t=time.time(); Y,a,h=S.read_nifti(F[S.name(sub,k,r)]['urls'][0]); print(sub,k,r,Y.shape,'read',round(time.time()-t,1),'mean',Y.mean(),Y.max(),h['scl_slope'],a[:3].round(2).tolist(), [round(float(Y[...,i].mean()),1) for i in (0,1,2,3,10,100)])
                         ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/aminoff-2015/scenes.py", line 115, in read_nifti
    img = nib.Nifti1Image.from_bytes(gzip.decompress(_get(url).content))
                                     ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/gzip.py", line 633, in decompress
    raise EOFError("Compressed file ended before the end-of-stream "
                   "marker was reached")
EOFError: Compressed file ended before the end-of-stream marker was reached

real	0m3.256s
user	0m1.699s
sys	0m0.325s
```

```
(193, 229, 193) 96 (193, 229, 193) 97
HO 1 61176 com [-26  54   7] y 35 76 z -31 58
HO 2 71194 com [26 53  8] y 33 76 z -31 59
HO 3 11475 com [-38   2   0] y -28 28 z -20 21
HO 4 11437 com [37  3 -1] y -26 28 z -21 20
HO 5 26008 com [-15  19  58] y -14 58 z 17 80
HO 6 22460 com [14 19 59] y -14 58 z 17 81
HO 7 23673 com [-40  19  42] y -6 40 z 17 69
HO 8 24025 com [39 19 44] y -5 36 z 16 68
HO 9 5614 com [-52  29   8] y 19 38 z -10 25
HO 10 5265 com [52 28  7] y 19 36 z -10 25
HO 11 6262 com [-52  14  15] y 5 22 z -3 32
HO 12 5314 com [53 15 16] y 7 24 z -3 33
HO 13 37650 com [-35 -12  51] y -38 12 z -1 83
HO 14 34856 com [ 35 -11  51] y -35 15 z 2 83
HO 15 20378 com [-42  11 -31] y 1 27 z -51 -1
HO 16 20142 com [ 41  13 -31] y 3 27 z -51 0
HO 17 2346 com [-58  -4  -8] y -11 4 z -23 4
HO 18 2472 com [ 57   0 -11] y -7 7 z -24 2
HO 19 3406 com [-64 -29   4] y -42 -14 z -7 16
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > trunc.py <<'E'
import sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S,numpy as np,zlib,hashlib,nibabel as nib
n=S.name('sub-01','exp',1)
for tag in ['1.0.0','5b4f3968a2fbf1001d88ad0b']:
    F=S.files(tag); f=F[n]; raw=S._get(f['urls'][0]).content
    d=zlib.decompressobj(31); out=d.decompress(raw)
    print(tag,f['size'],f['id'],len(raw),hashlib.md5(raw).hexdigest(),'eof',d.eof,'bytes',len(out),'expected',352+96*96*36*224*2,'vols',(len(out)-352)/(96*96*36*2)); print(f['urls'])
    print({k:(v['size'],v['id'][:20]) for k,v in F.items() if '/' not in k or 'sub-01' in k})
h=nib.Nifti1Header.from_fileobj(__import__('io').BytesIO(out[:352]),check=False); print(h['scl_slope'],h['bitpix'],h['vox_offset'])
nv=(len(out)-352)//(96*96*36*2); a=np.frombuffer(out,'<i2',offset=352,count=nv*96*96*36).reshape(nv,36,96,96); print(a.mean((1,2,3))[[0,1,2,50,-2,-1]], [a[10,z].mean().round(1) for z in range(36)])
Y,_,_=S.read_nifti(F[S.name('sub-01','exp',2)]['urls'][0]); print(Y.mean((0,1,2))[[0,1,2,50,-1]],Y[...,10].mean((0,1)).round(1).tolist())
E
python trunc.py & sed -i "s/for sub in \['sub-01','sub-02'\]/for sub in ['sub-02']/" t1.py; python t1.py ~/work/encore-registry/encore-registry/entries/aminoff-2015; wait
```

```
list 0.29487061500549316
sub-02 exp 1 (96, 96, 31, 224) read 2.0 mean 313.0623 1463.0 nan [[-2.0, 0.0, 0.0, 99.0], [0.0, 2.0, -0.19, -99.44], [0.0, 0.13, 2.99, -34.12]] [312.2, 311.1, 311.4, 311.1, 312.3, 312.9]
init 0.06591629981994629 (4, 45402)
fit/vol 0.016736531257629396
[[-0.105 -0.194  0.032 -0.164 -0.224 -0.194]
 [-0.129 -0.125  0.056 -0.161 -0.274 -0.189]
 [-0.163 -0.241  0.076 -0.191 -0.293 -0.235]]
reslice 0.04852938652038574
recover [-0.6182  0.4082 -0.7932 -0.0101  0.0122 -0.008 ] expected inverse [-0.6128  0.4031 -0.7887 -0.0099  0.0121 -0.0079]
sub-02 exp 2 (96, 96, 31, 224) read 2.1 mean 311.82837 1571.0 nan [[-2.0, 0.0, 0.0, 99.0], [0.0, 2.0, -0.19, -99.44], [0.0, 0.13, 2.99, -34.12]] [310.5, 309.7, 310.2, 309.4, 309.7, 311.7]
init 0.05183529853820801 (4, 45402)
fit/vol 0.016494894027709962
[[ 0.002 -0.07   0.052 -0.027 -0.002  0.062]
 [ 0.02  -0.005  0.044 -0.027 -0.009  0.089]
 [ 0.017 -0.073  0.003  0.036  0.051  0.107]]
reslice 0.05294370651245117
recover [-0.6183  0.4083 -0.7924 -0.01    0.0121 -0.008 ] expected inverse [-0.6128  0.4031 -0.7887 -0.0099  0.0121 -0.0079]
sub-02 loc 1 (96, 96, 31, 152) read 1.5 mean 307.22888 1408.0 nan [[-2.0, 0.0, 0.0, 99.0], [0.0, 2.0, -0.19, -99.44], [0.0, 0.13, 2.99, -34.12]] [306.1, 305.0, 305.3, 305.3, 306.6, 308.1]
init 0.05031013488769531 (4, 45402)
fit/vol 0.017263412475585938
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; python3 - <<'E'
s=open('scenes.py').read()
old=s[s.index("def read_nifti(url):"):s.index("# ---------------------------------------------------------------- realignment")]
new='''def read_nifti(url):
    """Array, affine and header. A gzip stream that ends early gives the volumes that are complete in it."""
    import zlib
    d = zlib.decompressobj(31)
    raw = d.decompress(_get(url).content)
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:352]), check=False)
    shape, off = h.get_data_shape(), int(h["vox_offset"])
    size = int(np.prod(shape[:3])) * h["bitpix"] // 8
    if len(raw) < off + size * int(np.prod(shape[3:])):
        shape = shape[:3] + ((len(raw) - off) // size,)
    a = np.frombuffer(raw, h.get_data_dtype(), count=int(np.prod(shape)), offset=off).reshape(shape, order="F")
    assert h["scl_slope"] in (0, 1) or np.isnan(h["scl_slope"])
    return a.astype(np.float32), h.get_best_affine(), h


'''
s=s.replace(old,new)
s+='''

def from_ants_like(img):
    return img.numpy()


def register(t1, t1_aff, epi, epi_aff, tpl, tpl_aff):
    """Rigid T1 to mean EPI (M1, coregistration) and non-linear T1 to MNI (M1, normalization; ANTs SyN in place of SPM8's).

    Returns two functions: labels(atlas image) in the EPI grid, and to_mni(volume of the EPI grid) in the template grid."""
    import ants
    import tempfile
    T = ants.resample_image(to_ants(t1, t1_aff), (2, 2, 2), use_voxels=False, interp_type=0)
    T = ants.n4_bias_field_correction(T, shrink_factor=2)
    E = to_ants(epi, epi_aff)
    M = to_ants(tpl, tpl_aff)
    out = tempfile.mkdtemp() + "/"
    r = ants.registration(E, T, "Rigid", outprefix=out + "r", random_seed=1, aff_metric="mattes")
    s = ants.registration(M, T, "SyN", outprefix=out + "s", random_seed=1)
    warp, aff = s["fwdtransforms"]
    rig = r["fwdtransforms"][0]

    def labels(img):
        a = ants.apply_transforms(E, to_ants(np.asarray(img.dataobj), img.affine), [rig, aff, s["invtransforms"][1]],
                                  whichtoinvert=[False, True, False], interpolator="nearestNeighbor")
        return np.rint(a.numpy()).astype(np.int16)

    def to_mni(vol, interp="linear"):
        return ants.apply_transforms(M, to_ants(vol, epi_aff), [warp, aff, rig], whichtoinvert=[False, False, True],
                                     interpolator=interp).numpy()

    return labels, to_mni, dict(T1=ants.apply_transforms(M, T, [warp, aff]).numpy(),
                                T1_in_epi=ants.apply_transforms(E, T, [rig]).numpy())


def smooth(vol, fwhm, vox):
    return ndimage.gaussian_filter(vol, np.asarray(fwhm / 2.3548 / np.asarray(vox)), mode="constant")


def globalmean(v):
    """SPM's global value: the mean of the voxels above an eighth of the overall mean."""
    return v[v > v.mean() / 8].mean()


def process(sub, F, atlases, methods=("rwls", "ols")):
    """Everything the claims need from one participant. Raw data are dropped as soon as they are reduced."""
    out = dict(sub=sub, params={}, nvol={})
    runs = [("exp", 1), ("exp", 2), ("loc", 1)]
    raw = {r: read_nifti(F[name(sub, *r)]["urls"][0])[:2] for r in runs}
    for r in runs:  # sub-01's experimental runs carry five empty slices at the top
        full = np.flatnonzero(raw[r][0][..., 0].any((0, 1)))
        assert full[0] == 0 and len(full) == full[-1] + 1
        raw[r] = raw[r][0][:, :, : len(full)], raw[r][1]
    ref, aff = raw["exp", 1][0][..., 0], raw["exp", 1][1]
    vox = np.sqrt((aff[:3, :3] ** 2).sum(0))
    grid = np.stack([x.ravel() for x in np.meshgrid(*[np.arange(n) for n in ref.shape], indexing="ij")] + [np.ones(ref.size)])
    pts = aff @ grid
    # realignment: to the first image, then to the mean of the realigned images
    A, M = Aligner(ref, aff), {}
    for r in runs:
        m = np.eye(4)
        M[r] = []
        for i in range(raw[r][0].shape[3]):
            m = A.fit(raw[r][0][..., i], raw[r][1], m)
            M[r].append(m)
    mean = np.zeros(ref.shape)
    allr = [(r, i) for r in runs for i in range(0, len(M[r]), 6)]
    for r, i in allr:
        mean += reslice(raw[r][0][..., i], raw[r][1], M[r][i], pts).reshape(ref.shape) / len(allr)
    A = Aligner(mean, aff)
    for r in runs:
        M[r] = [A.fit(raw[r][0][..., i], raw[r][1], M[r][i]) for i in range(len(M[r]))]
        # motion as SPM reports it: relative to the first image of the first run, mm and radians
        out["params"][r] = np.array([_params(m @ np.linalg.inv(M["exp", 1][0])) for m in M[r]])
        out["nvol"][r] = len(M[r])
    inside = (ndimage.gaussian_filter(mean, 1) > 0.4 * globalmean(mean)).ravel()
    out.update(mean=mean.astype(np.float32), aff=aff, vox=vox)

    # experimental runs: no smoothing
    Y, D, ok, seen = [], [], np.ones(inside.sum(), bool), []
    for r in runs[:2]:
        y = np.stack([reslice(raw[r][0][..., i], raw[r][1], M[r][i], pts[:, inside]) for i in range(len(M[r]))])
        g = np.array([globalmean(raw[r][0][..., i]) for i in range(len(M[r]))])
        ok &= (y > 0.8 * g[:, None]).all(0)
        Y.append(y * (100 / g.mean()))
        bl = blocks(read_events(F, *([sub] + list(r))))
        end = len(y) * TR
        seen.append([(bl[bl.kind == k].onset + 16 <= end).any() for k in CONDITIONS])
        D.append(design(bl, list(CONDITIONS), out["params"][r], len(y)))
        del raw[r]
    seen = np.array(seen, float)
    # a condition's beta is the mean over the runs that hold a whole block of it
    avg = np.concatenate([np.diag(s / seen.sum(0)) for s in seen], 1)
    lengths = [len(y) for y in Y]
    Y, X = np.concatenate(Y), stack(D)
    drop = np.r_[seen.ravel() == 0, np.zeros(X.shape[1] - 18, bool)]
    X[:, drop & (np.abs(X).sum(0) == 0)] = 0
    mask = np.zeros(ref.size, bool)
    mask[np.flatnonzero(inside)[ok]] = True
    out.update(seen=seen, mask=mask.reshape(ref.shape), exp={})
    for meth in methods:
        f = fit_glm(Y, X, lengths, meth)
        C = np.zeros((9, X.shape[1]))
        C[:, :18] = avg
        full = lambda v: _fill(v, inside, ref.shape)
        out["exp"][meth] = dict(beta=np.stack([full(b) for b in C @ f["beta"]]), df=f["df"], rho=f["rho"], w=f["w"],
                                t={k: full(tstat(f, c @ C)) for k, c in CONTRASTS.items()},
                                runbeta=np.stack([full(b) for b in f["beta"][:18]]))
        del f
    out["base"] = _fill(Y.mean(0), inside, ref.shape)
    del Y

    # localizer: 6 mm smoothing
    r = runs[2]
    n = len(M[r])
    y = np.empty((n, inside.sum()), np.float32)
    for i in range(n):
        y[i] = smooth(reslice(raw[r][0][..., i], raw[r][1], M[r][i], pts).reshape(ref.shape), 6, vox).ravel()[inside]
    g = np.array([globalmean(raw[r][0][..., i]) for i in range(n)])
    lm = (y > 0.8 * g[:, None]).all(0)
    y *= 100 / g.mean()
    del raw
    X = stack([design(blocks(read_events(F, sub, "loc")), ["Scene", "Object"], out["params"][r], n)])
    f = fit_glm(y, X, [n])
    c = np.r_[1, -1, np.zeros(X.shape[1] - 2)]
    lmask = np.zeros(ref.size, bool)
    lmask[np.flatnonzero(inside)[lm]] = True
    lmask = lmask.reshape(ref.shape)
    res, fw = resels(lmask, f["resid"][:, lm], f["df"])
    out["loc"] = dict(t=_fill(tstat(f, c), inside, ref.shape) * lmask, df=f["df"], fwhm=np.array(fw) * vox, resels=res, mask=lmask,
                      fwe={p: fwe_t(p, f["df"], res, lm.sum()) for p in (0.01, 0.05)}, rho=f["rho"])
    del f, y

    # anatomy
    t1, t1_aff, _ = read_nifti(F[name(sub, "T1")]["urls"][0])
    tpl = atlases["T1"]
    labels, to_mni, qc = register(t1, t1_aff, mean, aff, np.asarray(tpl.dataobj), tpl.affine)
    out["HO"], out["FS"], out["brain"] = (labels(atlases[k]) for k in ("HO", "FS", "brain"))
    out["mni_mask"] = to_mni(out["mask"].astype(np.float32)) > 0.5
    cover = smooth(to_mni(inside.reshape(ref.shape).astype(np.float32)), 4, 2)
    out["mni"] = {k: (smooth(to_mni(np.tensordot(c, out["exp"][methods[0]]["beta"], 1)), 4, 2) / np.maximum(cover, 0.1)).astype(np.float32)
                  for k, c in CONTRASTS.items()}
    lc = smooth(to_mni(out["loc"]["t"]), 0.1, 2)
    out["mni_loc_t"] = lc.astype(np.float32)
    out["qc"] = qc
    return out


def _fill(v, inside, shape):
    a = np.zeros(inside.size, np.float32)
    a[inside] = v
    return a.reshape(shape)
'''
s=s.replace('''def from_ants_like(img):
    return img.numpy()


''','')
open('scenes.py','w').write(s)
E
cat > $TMPDIR/one.py <<'E'
import sys,time,resource,pickle,os; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S,numpy as np
import cProfile,pstats
F=S.files(); at={k:S.read_atlas(k) for k in S.ATLAS}
sub=sys.argv[1]; p=cProfile.Profile(); t=time.time(); p.enable(); o=S.process(sub,F,at); p.disable(); print(sub,'time',time.time()-t,'GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pstats.Stats(p).sort_stats('cumtime').print_stats(22)
pickle.dump(o,open(os.environ['TMPDIR']+f'/{sub}.pkl','wb'))
print(o['loc']['fwe'],o['loc']['fwhm'],o['loc']['df'],o['loc']['rho'],{m:(o['exp'][m]['df'],o['exp'][m]['rho']) for m in o['exp']},o['mask'].sum(),o['seen'])
E
. $TMPDIR/venv/bin/activate; cd $TMPDIR; (python one.py sub-01 > o1 2>&1 &); python one.py sub-02 2>&1 | grep -v "^$" | cut -c1-130; sleep 5; tail -30 o1 | cut -c1-130
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/one.py", line 4, in <module>
    sub=sys.argv[1]; p=cProfile.Profile(); t=time.time(); p.enable(); o=S.process(sub,F,at); p.disable(); print(sub,'time',time.ti
                                                                        ~~~~~~~~~^^^^^^^^^^
  File "entries/aminoff-2015/scenes.py", line 398, in process
    raw = {r: read_nifti(F[name(sub, *r)]["urls"][0])[:2] for r in runs}
              ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/aminoff-2015/scenes.py", line 121, in read_nifti
    size = int(np.prod(shape[:3])) * h["bitpix"] // 8
           ~~~~~~~~~~~~~~~~~~~~~~~~^~~~~~~~~~~~~
OverflowError: Python integer 285696 out of bounds for int16
Traceback (most recent call last):
  File "/tmp/claude-1001/one.py", line 4, in <module>
    sub=sys.argv[1]; p=cProfile.Profile(); t=time.time(); p.enable(); o=S.process(sub,F,at); p.disable(); print(sub,'time',time.ti
                                                                        ~~~~~~~~~^^^^^^^^^^
  File "entries/aminoff-2015/scenes.py", line 398, in process
    raw = {r: read_nifti(F[name(sub, *r)]["urls"][0])[:2] for r in runs}
              ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/aminoff-2015/scenes.py", line 121, in read_nifti
    size = int(np.prod(shape[:3])) * h["bitpix"] // 8
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; sed -i 's/\* h\["bitpix"\] \/\/ 8/* int(h["bitpix"]) \/\/ 8/' scenes.py
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python one.py sub-01 > o1 2>&1 & cd $TMPDIR;  python one.py sub-02 > o2 2>&1; wait; tail -34 o2 | cut -c1-130;  grep -v "^$" o1 | tail -5; grep time o1|head -1; date -u
```

```
sub-02 time 152.3370041847229 GB 2.696108
         3695788 function calls (3664591 primitive calls) in 152.335 seconds

   Ordered by: cumulative time
   List reduced from 6870 to 22 due to restriction <22>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.789    0.789  152.336  152.336 entries/aminoff-2015/scenes.py:394
        1    0.008    0.008   93.745   93.745 entries/aminoff-2015/scenes.py:356
        1   81.251   81.251   81.257   81.257 /tmp/claude-1001/venv/lib/python3.13/site-packages/ants/ops/bias_correction.py:163(n
     3138    0.021    0.000   32.730    0.010 /tmp/claude-1001/venv/lib/python3.13/site-packages/scipy/ndimage/_interpolation.py:3
      702    0.333    0.000   26.130    0.037 entries/aminoff-2015/scenes.py:193
     3138   24.288    0.008   24.288    0.008 {built-in method scipy.ndimage._nd_image.geometric_transform}
     1200    3.146    0.003   17.996    0.015 entries/aminoff-2015/scenes.py:171
     1904    0.013    0.000   12.883    0.007 /tmp/claude-1001/venv/lib/python3.13/site-packages/scipy/ndimage/_interpolation.py:1
     5712    0.018    0.000   12.698    0.002 /tmp/claude-1001/venv/lib/python3.13/site-packages/scipy/ndimage/_interpolation.py:4
     5712   12.662    0.002   12.662    0.002 {built-in method scipy.ndimage._nd_image.spline_filter1d}
        2   10.698    5.349   10.718    5.359 /tmp/claude-1001/venv/lib/python3.13/site-packages/ants/registration/registration.py
        7    0.000    0.000    6.785    0.969 entries/aminoff-2015/scenes.py:64(
        7    0.000    0.000    6.785    0.969 /tmp/claude-1001/venv/lib/python3.13/site-packages/requests/api.py:74(get)
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; sed -i 's/T = ants.n4_bias_field_correction(T, shrink_factor=2)/T = ants.n4_bias_field_correction(T, shrink_factor=4, convergence={"iters": [30, 30, 20], "tol": 1e-6})/' scenes.py
. $TMPDIR/venv/bin/activate; cd $TMPDIR; time (seq -f 'sub-%02g' 1 15 | xargs -P4 -I{} sh -c 'python one.py {} > o_{} 2>&1'); grep -h "time.*GB" o_*; grep -l Error o_*; date -u
```

```
real	7m17.421s
user	24m54.293s
sys	0m37.340s
sub-01 time 107.18956923484802 GB 2.140884
sub-02 time 112.68397831916809 GB 2.696012
sub-03 time 112.56838870048523 GB 2.411008
sub-04 time 110.1407744884491 GB 2.28308
sub-05 time 112.0044333934784 GB 2.40306
sub-06 time 111.68850755691528 GB 2.436796
sub-07 time 113.04238843917847 GB 2.48038
sub-08 time 112.48411536216736 GB 2.451192
sub-09 time 119.2236716747284 GB 2.492332
sub-10 time 103.62503242492676 GB 2.571132
sub-11 time 107.94738173484802 GB 2.291516
sub-12 time 109.75175714492798 GB 2.378592
sub-13 time 97.12210035324097 GB 2.421344
sub-14 time 88.95726895332336 GB 2.412828
sub-15 time 91.5099024772644 GB 2.531116
Wed Dec 30 20:07:53 UTC 2026
Shell cwd was reset to
```

**Agent**

All 15 ran with no errors: 7 min in total and 2.7 GB at most per process, so the notebook fits its limits. Now I'm checking registration, motion and the localizer maps from the cached results.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > qc.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
tpl=np.asarray(S.read_atlas('T1').dataobj).astype(float); br=np.asarray(S.read_atlas('brain').dataobj)>0
f1,a1=plt.subplots(3,15,figsize=(30,7)); f2,a2=plt.subplots(3,15,figsize=(30,7))
for i,s in enumerate(S.SUBJECTS):
    o=pickle.load(open(f'{s}.pkl','rb')); t=o['qc']['T1']
    e=o['qc']['T1_in_epi']; m=o['mean']; 
    par=np.concatenate([o['params'][r] for r in [('exp',1),('exp',2)]]); mv=np.abs(par)
    bb=o['brain']>0
    print(s,'r tpl %.2f'%np.corrcoef(t[br],tpl[br])[0,1],'nvol',list(o['nvol'].values()),'vox mask',o['mask'].sum(),'trans run1 %.2f run2 %.2f rot %.2f %.2f'%(mv[:o['nvol']['exp',1],:3].max(),mv[:,:3].max(),mv[:o['nvol']['exp',1],3:].max()*57.3,mv[:,3:].max()*57.3),
     'fwe %.2f'%o['loc']['fwe'][.01],'loc max %.1f n>fwe %d'%(o['loc']['t'].max(),(o['loc']['t']>o['loc']['fwe'][.01]).sum()),'rho %.2f'%o['exp']['rwls']['rho'],'w max %.1f'%o['exp']['rwls']['w'].max(),'dice mask %.2f'%(2*(bb&o['mask']).sum()/(bb.sum()+o['mask'].sum())), 'vox/ax',o['vox'].round(1))
    for j,(d,sl) in enumerate([(0,97 if t.shape[0]>150 else 48),(1,45),(2,30)]):
        a=a1[j,i]; a.imshow(np.take(t,sl,d).T,origin='lower',cmap='gray'); a.contour(np.take(br,sl,d).T,[.5],colors='r',linewidths=.7); a.axis('off')
    y=30
    for j,(d,sl) in enumerate([(2,8),(2,17),(1,38)]):
        a=a2[j,i]; a.imshow(np.take(m,sl,d).T,origin='lower',cmap='gray',aspect='auto' if d==2 else 1.5); a.contour(np.take(bb,sl,d).T,[.5],colors='r',linewidths=.7)
        for l,c in [((69,70),'c'),((71,72),'y'),((61,62),'m'),((43,44),'g')]: a.contour(np.isin(np.take(o['HO'],sl,d),l).T,[.5],colors=c,linewidths=.7)
        tt=np.take(o['loc']['t'],sl,d); a.imshow(np.ma.masked_less(tt,o['loc']['fwe'][.01]).T,origin='lower',cmap='hot',alpha=.6,aspect='auto' if d==2 else 1.5); a.axis('off')
f1.tight_layout(); f1.savefig('q1.png',dpi=55); f2.tight_layout(); f2.savefig('q2.png',dpi=65)
E
python qc.py
```

```
sub-01 r tpl 0.64 nvol [132, 224, 152] vox mask 95461 trans run1 0.78 run2 1.77 rot 0.51 0.94 fwe 5.45 loc max 9.6 n>fwe 337 rho 0.06 w max 3.5 dice mask 0.88 vox/ax [2. 2. 3.]
sub-02 r tpl 0.60 nvol [224, 224, 152] vox mask 109801 trans run1 0.51 run2 0.70 rot 0.41 0.78 fwe 5.50 loc max 7.0 n>fwe 18 rho 0.12 w max 1.6 dice mask 0.92 vox/ax [2. 2. 3.]
sub-03 r tpl 0.67 nvol [224, 224, 152] vox mask 92605 trans run1 0.54 run2 1.47 rot 0.58 1.15 fwe 5.46 loc max 8.4 n>fwe 274 rho 0.08 w max 1.5 dice mask 0.90 vox/ax [2. 2. 3.]
sub-04 r tpl 0.65 nvol [224, 224, 152] vox mask 88243 trans run1 0.73 run2 1.09 rot 0.48 0.73 fwe 5.45 loc max 10.4 n>fwe 325 rho 0.09 w max 2.7 dice mask 0.92 vox/ax [2. 2. 3.]
sub-05 r tpl 0.66 nvol [224, 224, 152] vox mask 96624 trans run1 0.40 run2 0.89 rot 0.28 0.38 fwe 5.45 loc max 8.2 n>fwe 157 rho 0.13 w max 1.6 dice mask 0.91 vox/ax [2. 2. 3.]
sub-06 r tpl 0.63 nvol [224, 224, 152] vox mask 91945 trans run1 0.56 run2 0.89 rot 0.62 1.26 fwe 5.45 loc max 3.8 n>fwe 0 rho 0.10 w max 7.6 dice mask 0.91 vox/ax [2. 2. 3.]
sub-07 r tpl 0.63 nvol [224, 224, 152] vox mask 99223 trans run1 0.48 run2 1.26 rot 0.39 0.69 fwe 5.43 loc max 13.5 n>fwe 1125 rho 0.12 w max 2.6 dice mask 0.91 vox/ax [2. 2. 3.]
sub-08 r tpl 0.60 nvol [224, 224, 152] vox mask 96904 trans run1 0.75 run2 0.91 rot 1.09 1.42 fwe 5.47 loc max 13.1 n>fwe 1103 rho 0.08 w max 2.5 dice mask 0.91 vox/ax [2. 2. 3.]
sub-09 r tpl 0.66 nvol [224, 224, 152] vox mask 99152 trans run1 0.39 run2 0.88 rot 0.22 0.35 fwe 5.45 loc max 12.8 n>fwe 1892 rho 0.06 w max 2.4 dice mask 0.90 vox/ax [2. 2. 3.]
sub-10 r tpl 0.61 nvol [224, 224, 152] vox mask 103985 trans run1 0.26 run2 0.70 rot 0.35 0.60 fwe 5.49 loc max 7.8 n>fwe 383 rho 0.11 w max 1.6 dice mask 0.92 vox/ax [2. 2. 3.]
sub-11 r tpl 0.62 nvol [224, 224, 152] vox mask 89369 trans run1 0.62 run2 0.74 rot 0.51 0.55 fwe 5.43 loc max 10.3 n>fwe 757 rho 0.08 w max 1.9 dice mask 0.92 vox/ax [2. 2. 3.]
sub-12 r tpl 0.65 nvol [224, 224, 152] vox mas
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > lab.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
F=S.files()
for s in S.SUBJECTS:
    o=pickle.load(open(f'{s}.pkl','rb')); L=o['loc']['t']; m=o['mask']&o['loc']['mask']
    post=np.isin(o['HO'],[69,70,71,72,77,78,79,80,61,62,43,44,45,46])&m
    b=o['exp']['rwls']['beta']; so=np.tensordot(S.weights(S.SCENES,['objects']),b,1)
    t=o['exp']['rwls']['t']['scenes-objscr']
    phg=np.isin(o['HO'],[69,70,71,72])&m; 
    seq=S.blocks(S.read_events(F,s,'loc')).kind.str[0].str.cat()
    print(s,seq,'loc t min %.1f max %.1f'%(L.min(),L.max()),'corr(loc t, exp scene-obj) %.2f'%np.corrcoef(L[post],so[post])[0,1],'exp t scenes-objscr max phg %.1f'%t[phg].max(),'loc t at exp top50 phg %.1f'%L[phg][np.argsort(t[phg])[-50:]].mean())
E
python lab.py
```

```
sub-01 SOSOSOSOSOSO loc t min -8.6 max 9.6 corr(loc t, exp scene-obj) 0.30 exp t scenes-objscr max phg 4.6 loc t at exp top50 phg 3.9
sub-02 OSOSOSOSOSOS loc t min -5.5 max 7.0 corr(loc t, exp scene-obj) 0.11 exp t scenes-objscr max phg 6.5 loc t at exp top50 phg 1.3
sub-03 SOSOSOSOSOSO loc t min -8.3 max 8.4 corr(loc t, exp scene-obj) 0.37 exp t scenes-objscr max phg 9.4 loc t at exp top50 phg 3.0
sub-04 OSOSOSOSOSOS loc t min -7.8 max 10.4 corr(loc t, exp scene-obj) 0.25 exp t scenes-objscr max phg 7.4 loc t at exp top50 phg 4.4
sub-05 SOSOSOSOSOSO loc t min -10.4 max 8.2 corr(loc t, exp scene-obj) 0.32 exp t scenes-objscr max phg 7.6 loc t at exp top50 phg 2.6
sub-06 SOSOSOSOSOSOSOSOS loc t min -4.8 max 3.8 corr(loc t, exp scene-obj) 0.13 exp t scenes-objscr max phg 7.8 loc t at exp top50 phg 1.1
sub-07 SOSOSOSOSOSO loc t min -10.0 max 13.5 corr(loc t, exp scene-obj) 0.30 exp t scenes-objscr max phg 6.0 loc t at exp top50 phg 6.7
sub-08 SOSOSOSOSOSO loc t min -10.9 max 13.1 corr(loc t, exp scene-obj) 0.39 exp t scenes-objscr max phg 12.0 loc t at exp top50 phg 6.9
sub-09 SOSOSOSOSOSO loc t min -5.3 max 12.8 corr(loc t, exp scene-obj) 0.38 exp t scenes-objscr max phg 8.2 loc t at exp top50 phg 8.2
sub-10 OSOSOSOSOSOS loc t min -7.2 max 7.8 corr(loc t, exp scene-obj) 0.30 exp t scenes-objscr max phg 5.7 loc t at exp top50 phg 4.1
sub-11 OSOSOSOSOSOS loc t min -4.2 max 10.3 corr(loc t, exp scene-obj) 0.32 exp t scenes-objscr max phg 9.9 loc t at exp top50 phg 4.3
sub-12 OSOSOSOSOSOS loc t min -9.8 max 11.5 corr(loc t, exp scene-obj) 0.20 exp t scenes-objscr max phg 7.2 loc t at exp top50 phg 5.8
sub-13 OSOSOSOSOSOS loc t min -5.3 max 7.7 corr(loc t, exp scene-obj) 0.37 exp t scenes-objscr max phg 5.9 loc t at exp top50 phg 4.5
sub-14 SOSOSOSOSOSO loc t min -8.6 max 11.1 corr(loc t, exp scene-obj) 0.34 exp t scenes-objscr max phg 6.7 loc t at exp top50 phg 5.6
sub-15 OSOSOSOSOSOS loc t min -7.0 max 11.7 corr(loc t, exp scene-obj) 0.33 exp t scenes-objscr max phg 6.7 
[... 1 more lines not kept]
```

**Agent**

Registration is good everywhere. `sub-06` does stand out: its localizer events parse into 17 blocks instead of 12, so I'm looking at that file.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > s6.py <<'E'
import numpy as np,sys,pandas as pd; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
F=S.files(); pd.set_option('display.width',200)
for s in ['sub-06','sub-05','sub-02','sub-04']:
    e=S.read_events(F,s,'loc'); print(s, list(e.columns)); print(S.blocks(e).round(2).to_string())
e=S.read_events(F,'sub-06','loc'); print(e.to_string())
E
python s6.py
```

```
sub-06 ['onset', 'duration', 'pic_onset', 'block', 'block_kind', 'condition', 'response']
     onset     end     dur    kind   n  duration
0    36.04   36.04   24.00   Scene   1     24.00
1    60.04   60.04   24.00  Object   1     24.00
2    84.04   84.04   24.00   Scene   1     24.00
3   108.04  108.04   24.00  Object   1     24.00
4   132.04  132.04   24.00   Scene   1     24.00
5   156.04  156.04   24.00  Object   1     24.00
6   180.04  180.04   24.00   Scene   1     24.00
7   204.04  204.04   24.00  Object   1     24.00
8   228.04  228.04   24.00   Scene   1     24.00
9   252.04  252.04   24.00  Object   1     24.00
10  276.04  276.04 -258.99   Scene   1   -258.99
11   17.05   17.05   24.00  Object   1     24.00
12   41.05   41.05   32.01   Scene   1     32.01
13   73.06   75.06   22.00  Object   2     24.00
14   97.06  233.05 -233.03   Scene   5    -97.03
15   12.05  267.05 -230.01  Object  88     25.00
16   37.04  291.05   12.00   Scene  84    266.01
sub-05 ['onset', 'duration', 'pic_onset', 'block', 'block_kind', 'condition', 'response']
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; python3 - <<'E'
s=open('scenes.py').read()
a=s.index("def blocks(events):"); b=s.index("def read_nifti(url):")
s=s[:a]+'''def blocks(events):
    """Onset, duration and label of each stimulus block, from the trials of the events file.

    Trials are put in order of onset and a block ends where the next row starts, because the rows of sub-06's localizer
    are not in order of time and its `duration` column was computed from that wrong order."""
    e = events.sort_values("onset", kind="stable").reset_index(drop=True)
    e["next"] = e.onset.shift(-1).fillna(e.onset + e.duration)
    k = e.block_kind
    s = e[~k.isin(["fix", "EndFix"])]
    g = (k != k.shift()).cumsum()[s.index]
    return s.groupby(g).agg(onset=("onset", "first"), end=("next", "last"), kind=("block_kind", "first"),
                            n=("onset", "size")).assign(duration=lambda d: d.end - d.onset).reset_index(drop=True)


'''+s[b:]
s+='''

# ---------------------------------------------------------------- regions (M4, M7; O1, O2, O7, O8)

# Labels of each region, left then right. HO: Harvard-Oxford lateralized (maximum probability, 25%), the main atlas. FS:
# FreeSurfer's Desikan-Killiany labels, the second one. M4 describes the regions as the Introduction does: PPA,
# parahippocampal cortex and lingual region; RSC, posterior cingulate and precuneus; OPA, lateral occipital cortex at the
# transverse occipital sulcus. Which atlas labels stand for them is an assumption.
REGIONS = {
    "HO": {"PPA": ((67, 69, 71), (68, 70, 72)), "RSC": ((59, 61), (60, 62)), "OPA": ((43,), (44,))},
    "FS": {"PPA": ((1016, 1013), (2016, 2013)), "RSC": ((1010, 1025), (2010, 2025)), "OPA": ((1011, 1008), (2011, 2008))},
}
PHC = {"HO": ((69,), (70,)), "FS": ((1016,), (2016,))}   # posterior parahippocampal gyrus; parahippocampal label
ROIS = ["LH PPA", "RH PPA", "LH RSC", "RH RSC", "LH OPA", "RH OPA"]
CONN = ndimage.generate_binary_structure(3, 2)           # SPM's 18-neighbour contiguity


def ladder(o):
    """Thresholds from the paper's FWE p < .01 to looser ones, for participants whose region is empty (O1 b)."""
    df = o["loc"]["df"]
    return [("FWE .01", o["loc"]["fwe"][0.01]), ("FWE .05", o["loc"]["fwe"][0.05])] + \\
           [(f"p {p}", stats.t.isf(p, df)) for p in (0.001, 0.01, 0.05)]


def rois(o, atlas="HO", o1="b", o2="a", strict=None, least=1):
    """The six regions of one participant: name -> (mask or None, threshold used).

    o1 "a": FWE p < .01 only. "b": the first threshold of the ladder that leaves at least `least` voxels.
    o2 "a": significant voxels inside the anatomical mask. "b": the contiguous cluster that holds the region's peak, without
    voxels of the other regions' masks. No voxel is in two regions in either."""
    t, lab = o["loc"]["t"], o[atlas]
    ok = o["mask"] & o["loc"]["mask"]
    steps = ladder(o) if strict is None else [(f"p {strict}", stats.t.isf(strict, o["loc"]["df"]))]
    if o1 == "a":
        steps = steps[:1]
    masks = {f"{h} {r}": np.isin(lab, REGIONS[atlas][r][k]) & ok for r in ("PPA", "RSC", "OPA") for k, h in enumerate(("LH", "RH"))}
    taken, out = np.zeros(t.shape, bool), {}
    for n in ROIS:
        out[n] = (None, None)
        for step, u in steps:
            m = masks[n] & (t > u) & ~taken
            if o2 == "b" and m.any():
                other = np.any([v for k, v in masks.items() if k != n], 0)
                cl, _ = ndimage.label((t > u) & ok & ~other & ~taken, CONN)
                m = cl == cl[np.unravel_index(np.argmax(np.where(m, t, -np.inf)), t.shape)]
            if m.sum() >= least:
                out[n] = (m, step)
                taken |= m
                break
    return out


def subregions(o, atlas="HO", o1="b", o8="a", o6="a", least=3, strict=None):
    """The five sections of the PPA per hemisphere, anterior to posterior (M7): list of masks, or None, and the threshold.

    Four sections of equal length along y of the labelled parahippocampal cortex, and the significant voxels behind it: o8
    "a", those contiguous with the ones in the parahippocampal cortex or with its border; "b", those inside the PPA region of
    M4 (the lingual label). o6 "b" also asks for scenes above baseline (p < .001) in the experimental runs."""
    t, lab, ok = o["loc"]["t"], o[atlas], o["mask"] & o["loc"]["mask"]
    if o6 == "b":
        ok = ok & (o["exp"]["rwls"]["t"]["scenes"] > stats.t.isf(0.001, o["exp"]["rwls"]["df"]))
    g = np.indices(t.shape).reshape(3, -1)
    x, y = (o["aff"][:3, :3] @ g + o["aff"][:3, 3:])[:2].reshape((2,) + t.shape)
    steps = ladder(o) if strict is None else [(f"p {strict}", stats.t.isf(strict, o["loc"]["df"]))]
    if o1 == "a":
        steps = steps[:1]
    out = {}
    for k, h in enumerate(("LH", "RH")):
        phc = np.isin(lab, PHC[atlas][k])
        lo, hi = y[phc].min() - 1, y[phc].max() + 1
        cut = np.linspace(hi, lo, 5)
        mid = np.median(x[phc])
        side = (x < 0) == (mid < 0)
        out[h] = (None, None)
        for step, u in steps:
            sig = (t > u) & ok
            secs = [phc & sig & (y <= cut[i]) & (y > cut[i + 1]) for i in range(4)]
            if o8 == "a":
                cl, _ = ndimage.label((sig & side & (y <= lo)) | (phc & (y < cut[3])), CONN)
                hit = np.unique(cl[phc & (cl > 0)])
                last = np.isin(cl, hit[hit > 0]) & sig & (y <= lo) & side
            else:
                last = np.isin(lab, REGIONS[atlas]["PPA"][k]) & sig & (y <= lo)
            secs.append(last & ~phc)
            if min(s.sum() for s in secs) >= least:
                out[h] = (secs, step)
                break
    return out


# ---------------------------------------------------------------- statistics (M5, M6)


def rm_anova(d):
    """One-way repeated measures ANOVA, rows participants: F, df1, df2, p (no sphericity correction, M5).

    On differences between two conditions this is the interaction of the 2 x k design."""
    d = np.asarray(d, float)
    n, k = d.shape
    ss = n * ((d.mean(0) - d.mean()) ** 2).sum()
    e = d - d.mean(0) - d.mean(1, keepdims=True) + d.mean()
    F = ss / (k - 1) / ((e ** 2).sum() / ((n - 1) * (k - 1)))
    return F, k - 1, (n - 1) * (k - 1), stats.f.sf(F, k - 1, (n - 1) * (k - 1))


def linear(d):
    """Linear contrast over the columns, tested over participants: mean slope per step, F(1, n-1), p, slopes."""
    d = np.asarray(d, float)
    w = np.arange(d.shape[1]) - (d.shape[1] - 1) / 2
    s = d @ w / (w @ w)
    t = stats.ttest_1samp(s, 0)
    return s.mean(), t.statistic ** 2, t.pvalue, s


def pattern(o, m, a, b, method="rwls"):
    """Fisher-transformed correlation over the voxels of m of the t-maps of two contrasts (M6)."""
    t = o["exp"][method]["t"]
    return np.arctanh(np.corrcoef(t[a][m], t[b][m])[0, 1])


# ---------------------------------------------------------------- group maps (M3)


def group(maps, mask):
    """One-sample t over participants, df, and the resels of the search volume."""
    d = np.stack([m[mask] for m in maps]).astype(float)
    n = len(d)
    sd = d.std(0, ddof=1)
    t = np.zeros(mask.shape)
    t[mask] = d.mean(0) / sd * np.sqrt(n)
    return t, n - 1, resels(mask, d - d.mean(0), n - 1)[0]


def bh(p, q=0.05):
    s = np.sort(p)
    k = np.flatnonzero(s <= q * np.arange(1, len(s) + 1) / len(s))
    return s[k[-1]] if len(k) else -1.0


def group_threshold(t, df, res, mask, kind="voxel", q=0.05, k=10):
    """Significant voxels at FDR q with clusters of at least k voxels. kind "voxel" or "peak" (O3): peaks above p < .001,
    whose p-values come from random field theory (SPM8's topological FDR). Returns the mask and the t threshold."""
    if kind == "voxel":
        pc = bh(stats.t.sf(t[mask], df), q)
        u = stats.t.isf(pc, df) if pc > 0 else np.inf
    else:
        u0 = stats.t.isf(0.001, df)
        pk = t[(t == ndimage.maximum_filter(t, footprint=CONN)) & mask & (t > u0)]
        a, g = 4 * np.log(2), special.gammaln
        b = np.exp(g((df + 1) / 2) - g(df / 2))

        def ec(x):
            c = (1 + x * x / df) ** ((1 - df) / 2)
            return (res[0] * stats.t.sf(x, df) + res[1] * np.sqrt(a) / (2 * np.pi) * c
                    + res[2] * a / (2 * np.pi) ** 1.5 * b / np.sqrt(df / 2) * x * c
                    + res[3] * a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) / df * x * x - 1))
        p = np.clip(ec(pk) / ec(u0), 0, 1)
        pc = bh(p, q)
        u = pk[p <= pc].min() if pc > 0 else np.inf
    s = (t >= u) & mask
    cl, n = ndimage.label(s, CONN)
    size = np.bincount(cl.ravel())
    size[0] = 0
    return s & (size[cl] >= k), u


def lr(*left):
    return tuple(left) + tuple(x + 1 for x in left)


NAMED = {  # labels for the group maps' region claims (Harvard-Oxford; the cerebellum is FreeSurfer's)
    "fusiform gyrus": ("HO", lr(73, 75, 77, 79)), "inferior temporal gyrus": ("HO", lr(27, 29, 31)),
    "calcarine sulcus": ("HO", lr(47)), "cerebellum": ("FS", (7, 8, 46, 47)),
    "lateral prefrontal": ("HO", lr(7, 9, 11)), "lateral occipital": ("HO", lr(43, 45)), "insula": ("HO", lr(3)),
    "dorsal anterior cingulate": ("HO", lr(57)), "right superior parietal": ("HO", (36,)),
}


def to_template(atlas_img, tpl):
    """Atlas labels at the template's voxels, nearest neighbour."""
    a = np.asarray(atlas_img.dataobj).astype(int)
    g = np.indices(tpl.shape).reshape(3, -1)
    c = np.linalg.inv(atlas_img.affine) @ tpl.affine @ np.r_[g, np.ones((1, g.shape[1]))]
    c = np.rint(c[:3]).astype(int)
    ok = ((c >= 0) & (c < np.array(a.shape)[:, None])).all(0)
    v = np.zeros(g.shape[1], int)
    v[ok] = a[tuple(c[:, ok])]
    return v.reshape(tpl.shape)
'''
open('scenes.py','w').write(s)
E
cat > $TMPDIR/roi.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]
for o2 in 'ab':
    R=[S.rois(o,o2=o2) for o in O]; print('O2',o2)
    for n in S.ROIS: print(n,[(int(r[n][0].sum()),r[n][1].replace('FWE .01','')) if r[n][0] is not None else None for r in R])
for at in ('HO','FS'):
  for o8 in 'ab':
    for st in (None,.001,.05):
      Q=[S.subregions(o,at,o8=o8,strict=st,least=3) for o in O]
      for h in ('LH','RH'):
        print(at,o8,st,h,[(q[h][1],[int(m.sum()) for m in q[h][0]]) if q[h][0] else None for q in Q][:15] if st is None and at=='HO' else '', 'mean', np.round(np.mean([[m.sum() for m in q[h][0]] for q in Q if q[h][0]],0),1), 'n',sum(q[h][0] is not None for q in Q))
E
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python one.py sub-06 > o_sub-06 2>&1; grep "time.*GB\|Error" o_sub-06; tail -2 o_sub-06; python roi.py; date -u
```

```
sub-06 time 75.29079627990723 GB 2.436868
{0.01: 5.453910800893943, 0.05: 5.048923891279734} [8.54498177 8.60921179 7.96634217] 139 0.28853921217121836 {'rwls': (np.int64(402), 0.09761582638593076), 'ols': (np.int64(402), 0.0)} 91945 [[1. 1. 1. 1. 1. 1. 1. 1. 1.]
 [1. 1. 1. 1. 1. 1. 1. 1. 1.]]
/tmp/claude-1001/venv/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3860: RuntimeWarning: Mean of empty slice.
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/venv/lib/python3.13/site-packages/numpy/_core/_methods.py:144: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
O2 a
LH PPA [(23, ''), (22, 'p 0.001'), (7, ''), (37, ''), (16, ''), (3, ''), (114, ''), (128, ''), (109, ''), (29, ''), (39, ''), (72, ''), (9, ''), (81, ''), (69, '')]
RH PPA [(25, ''), (48, 'p 0.001'), (18, ''), (22, ''), (4, ''), (3, 'FWE .05'), (175, ''), (50, ''), (160, ''), (18, ''), (81, ''), (157, ''), (44, ''), (95, ''), (61, '')]
LH RSC [(20, 'p 0.001'), (2, 'p 0.05'), (3, ''), (41, 'p 0.001'), (10, ''), (5, 'p 0.001'), (25, 'p 0.001'), (40, ''), (98, ''), (3, ''), (12, ''), (2, ''), (38, 'p 0.001'), (46, ''), (67, 'p 0.001')]
RH RSC [(13, 'p 0.001'), (4, 'p 0.01'), (17, ''), (12, ''), (21, ''), (17, 'p 0.001'), (44, 'p 0.001'), (40, ''), (97, ''), (20, ''), (29, ''), (43, ''), (14, ''), (54, ''), (44, '')]
LH OPA [(16, ''), (4, 'p 0.01'), (29, ''), (79, ''), (6, 'FWE .05'), (2, ''), (30, ''), (43, ''), (249, ''), (25, ''), (56, ''), (56, ''), (1, ''), (84, ''), (182, '')]
RH OPA [(61, ''), (2, 'p 0.001'), (30, ''), (74, ''), (3, ''), (134, 'p 0.001'), (53, ''), (130, ''), (267, ''), (130, ''), (66, ''), (208, ''), (14, ''), (124, ''), (286, '')]
O2 b
LH PPA [(67, ''), (24, 'p 0.001'), (12, ''), (74, ''), (21, ''), (9, ''), (673, ''), (149, ''), (174, ''), (33, ''), (354, ''), (119, ''), (41, ''), (163, ''), (72, '')]
RH PPA [(52, ''), (47, 'p 0.001'), (21, ''), (35, ''), (35, ''), (3, 'FWE .05'), (151, ''), (464, ''), (572,
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > where.py <<'E'
import pickle,numpy as np,sys,collections,csv,io; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
from scipy import ndimage
lab={int(r.split('\t')[0]):r.split('\t')[1] for r in S._get(S.TF+"atlas-HOCPAL_dseg.tsv").text.splitlines()[1:]}
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]; C=collections.Counter(); P=collections.Counter()
for o in O:
    m=(o['loc']['t']>o['ladder'] if 'ladder' in o else o['loc']['t']>S.stats.t.isf(.001,139))&o['mask']; C.update(o['HO'][m].tolist())
    # peak within ventral medial temporal box in MNI
    print(o['sub'],o['loc']['t'].max().round(1),end=' ')
    L=o['mni_loc_t']; tpl=S.read_atlas('T1') if o is O[0] else tpl; HO=S.to_template(S.read_atlas('HO'),tpl) if o is O[0] else HO
    for sgn in (-1,1):
        g=np.indices(L.shape).reshape(3,-1); w=(tpl.affine[:3,:3]@g+tpl.affine[:3,3:]).reshape((3,)+L.shape)
        b=(sgn*w[0]>14)&(sgn*w[0]<38)&(w[1]>-60)&(w[1]<-26)&(w[2]>-22)&(w[2]<0)
        i=np.argmax(np.where(b,L,-99)); p=np.unravel_index(i,L.shape); print([int(w[k][p]) for k in range(3)],round(float(L[p]),1),lab.get(int(HO[p]),HO[p]),end=' | ')
    print()
for k,v in C.most_common(24): print(lab.get(k,k),v)
Lm=np.mean([o['mni_loc_t'] for o in O],0)
for sgn in (-1,1):
  for (n,b) in [('PPA',(sgn*w[0]>10)&(sgn*w[0]<42)&(w[1]>-62)&(w[1]<-26)&(w[2]>-24)&(w[2]<0)),('RSC',(sgn*w[0]>2)&(sgn*w[0]<28)&(w[1]>-72)&(w[1]<-40)&(w[2]>0)&(w[2]<30)),('OPA',(sgn*w[0]>22)&(sgn*w[0]<48)&(w[1]>-96)&(w[1]<-68)&(w[2]>4)&(w[2]<40))]:
    p=np.unravel_index(np.argmax(np.where(b,Lm,-99)),Lm.shape); print(n,[int(w[k][p]) for k in range(3)],Lm[p].round(1),lab.get(int(HO[p])))
E
python where.py
```

```
sub-01 9.6 [-28, -54, -2] 7.7 Left Lingual Gyrus | [33, -44, -4] 9.0 0 | 
sub-02 7.0 [-24, -58, -8] 4.2 Left Lingual Gyrus | [21, -46, -8] 4.1 Right Lingual Gyrus | 
sub-03 8.4 [-32, -46, -6] 7.0 Left Lingual Gyrus | [25, -40, -8] 7.0 Right Lingual Gyrus | 
sub-04 10.4 [-26, -46, -4] 10.2 Left Lingual Gyrus | [29, -44, -4] 6.6 Right Lingual Gyrus | 
sub-05 8.2 [-24, -44, -10] 7.7 Left Lingual Gyrus | [29, -44, -12] 6.7 Right Temporal Occipital Fusiform Cortex | 
sub-06 6.2 [-30, -48, -8] 6.0 Left Temporal Occipital Fusiform Cortex | [25, -40, -10] 5.0 Right Lingual Gyrus | 
sub-07 13.5 [-26, -46, -8] 7.3 Left Lingual Gyrus | [23, -56, -10] 6.6 Right Lingual Gyrus | 
sub-08 13.1 [-32, -48, -2] 13.1 0 | [35, -40, -8] 10.9 0 | 
sub-09 12.8 [-28, -52, -4] 12.5 Left Lingual Gyrus | [29, -58, -4] 7.7 0 | 
sub-10 7.8 [-28, -58, 0] 6.5 0 | [23, -34, -12] 6.0 Right Parahippocampal Gyrus, posterior division | 
sub-11 10.3 [-28, -44, -14] 9.1 Left Temporal Fusiform Cortex, posterior division | [33, -46, -8] 7.2 Right Temporal Occipital Fusiform Cortex | 
sub-12 11.5 [-30, -48, -6] 11.0 Left Lingual Gyrus | [29, -44, -6] 7.9 Right Lingual Gyrus | 
sub-13 7.7 [-30, -46, -6] 7.6 Left Lingual Gyrus | [31, -44, -4] 7.0 Right Lingual Gyrus | 
sub-14 11.1 [-34, -42, -10] 8.8 Left Temporal Fusiform Cortex, posterior division | [35, -44, -8] 9.6 0 | 
sub-15 11.7 [-24, -48, -2] 9.2 Left Lingual Gyrus | [21, -38, -10] 7.6 Right Lingual Gyrus | 
0 8148
Right Lateral Occipital Cortex, superior division 4699
Left Lateral Occipital Cortex, superior division 3981
Right Occipital Pole 3944
Left Occipital Pole 3825
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; python3 - <<'E'
s=open('scenes.py').read()
s=s.replace('''def ladder(o):''','''LEAST = 10  # a region with fewer voxels counts as empty; the size is the paper's minimum cluster (M3, k = 10)


def near(lab, vox, mm=4.0):
    """Atlas labels, with each unlabelled voxel given the label nearest to it within `mm`.

    Scene-selective voxels lie in the depths of the collateral and parieto-occipital sulci, which the atlases leave without a
    label. An assumption, made from the localizer alone."""
    d, i = ndimage.distance_transform_edt(lab == 0, sampling=vox, return_indices=True)
    return np.where(d <= mm, lab[tuple(i)], 0)


def ladder(o):''')
s=s.replace('for p in (0.001, 0.01, 0.05)]\n\n\ndef rois(o, atlas="HO", o1="b", o2="a", strict=None, least=1):','for p in (0.001, 0.01, 0.05)] + [("none", -np.inf)]\n\n\ndef rois(o, atlas="HO", o1="b", o2="a", strict=None, least=LEAST):')
s=s.replace('''    t, lab = o["loc"]["t"], o[atlas]
    ok = o["mask"] & o["loc"]["mask"]
''','''    t, lab = o["loc"]["t"], near(o[atlas], o["vox"])
    ok = o["mask"] & o["loc"]["mask"]
''')
a=s.index("def subregions("); b=s.index("# ---------------------------------------------------------------- statistics (M5, M6)")
s=s[:a]+'''def subregions(o, atlas="HO", o1="b", o8="b", o6="a", least=LEAST, strict=None):
    """The five sections of the PPA per hemisphere, anterior to posterior (M7): list of masks, or None, and the threshold.

    Four sections of equal length along y of the labelled parahippocampal cortex, and the significant voxels behind it: o8
    "a", those contiguous with the significant voxels of the parahippocampal cortex; "b", those inside the PPA region of M4
    (the lingual label). o1 "a": FWE p < .01 only. "b": one threshold per participant and hemisphere, the first of the ladder
    that leaves `least` voxels in every section. "section": the same rule applied to each section by itself. o6 "b" also
    asks for scenes above baseline (p < .001) in the experimental runs."""
    t, raw, ok = o["loc"]["t"], o[atlas], o["mask"] & o["loc"]["mask"]
    lab = near(raw, o["vox"])
    if o6 == "b":
        ok = ok & (o["exp"]["rwls"]["t"]["scenes"] > stats.t.isf(0.001, o["exp"]["rwls"]["df"]))
    g = np.indices(t.shape).reshape(3, -1)
    x, y = (o["aff"][:3, :3] @ g + o["aff"][:3, 3:])[:2].reshape((2,) + t.shape)
    steps = ladder(o) if strict is None else [(f"p {strict}", stats.t.isf(strict, o["loc"]["df"]))]
    if o1 == "a":
        steps = steps[:1]
    out = {}
    for k, h in enumerate(("LH", "RH")):
        lo, hi = y[np.isin(raw, PHC[atlas][k])].min() - 1, y[np.isin(raw, PHC[atlas][k])].max() + 1
        phc = np.isin(lab, PHC[atlas][k]) & (y >= lo)
        cut = np.linspace(hi + 4, lo, 5) if False else np.linspace(hi, lo, 5)
        side = (x < 0) == (np.median(x[phc]) < 0)
        lingual = np.isin(lab, REGIONS[atlas]["PPA"][k]) & ~phc & (y <= cut[3])

        def sections(u):
            sig = (t > u) & ok
            secs = [phc & sig & (y <= (cut[i] if i else np.inf)) & (y > cut[i + 1]) for i in range(4)]
            if o8 == "a":
                cl, _ = ndimage.label(sig & side & ((y <= lo) | phc), CONN)
                hit = np.unique(cl[phc & (cl > 0)])
                return secs + [np.isin(cl, hit) & (y <= lo) & ~phc]
            return secs + [lingual & sig & (y <= lo)]

        allsec = [(step, sections(u)) for step, u in steps]
        out[h] = (None, None)
        if o1 == "section":
            pick = [next(((s[i], step) for step, s in allsec if s[i].sum() >= least), None) for i in range(5)]
            if all(pick):
                out[h] = ([p[0] for p in pick], "/".join(p[1] for p in pick))
        else:
            for step, secs in allsec:
                if min(s.sum() for s in secs) >= least:
                    out[h] = (secs, step)
                    break
    return out


'''+s[b:]
s=s.replace("        cut = np.linspace(hi + 4, lo, 5) if False else np.linspace(hi, lo, 5)\n","        cut = np.linspace(hi, lo, 5)\n").replace(" & ~phc & (y <= cut[3])\n"," & ~phc\n")
open('scenes.py','w').write(s)
E
cat > $TMPDIR/roi2.py <<'E'
import pickle,numpy as np,sys,collections; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]
for at,o2 in (('HO','a'),('HO','b'),('FS','a')):
    R=[S.rois(o,at,o2=o2) for o in O]; A=[S.rois(o,at,o1='a',o2=o2) for o in O]
    for n in S.ROIS: print(at,o2,n,[int(r[n][0].sum()) for r in R],collections.Counter(r[n][1] for r in R),'FWE n>=10:',sum(a[n][0] is not None for a in A))
for kw in [dict(),dict(o1='a'),dict(o1='section'),dict(least=5),dict(o8='a'),dict(o6='b'),dict(strict=.05),dict(atlas='FS')]:
    Q=[S.subregions(o,**kw) for o in O]
    for h in ('LH','RH'):
        g=[q for q in Q if q[h][0]]
        print(kw,h,'n',len(g),'mean',np.round(np.mean([[m.sum() for m in q[h][0]] for q in g],0),1) if g else '',collections.Counter(q[h][1] for q in g) if kw.get('o1')!='section' else '')
E
. $TMPDIR/venv/bin/activate; cd $TMPDIR; python roi2.py
```

```
HO a LH PPA [46, 33, 14, 47, 20, 58, 128, 158, 138, 43, 66, 79, 16, 92, 86] Counter({'FWE .01': 12, 'p 0.001': 2, 'FWE .05': 1}) FWE n>=10: 12
HO a RH PPA [40, 48, 20, 33, 14, 34, 200, 91, 198, 29, 91, 169, 50, 113, 70] Counter({'FWE .01': 13, 'p 0.001': 2}) FWE n>=10: 13
HO a LH RSC [28, 13, 91, 47, 11, 27, 28, 49, 137, 19, 12, 148, 41, 71, 86] Counter({'p 0.001': 8, 'FWE .01': 6, 'p 0.05': 1}) FWE n>=10: 6
HO a RH RSC [23, 27, 32, 22, 21, 29, 68, 58, 147, 38, 52, 80, 19, 83, 50] Counter({'FWE .01': 11, 'p 0.001': 3, 'p 0.05': 1}) FWE n>=10: 11
HO a LH OPA [16, 34, 29, 79, 125, 12, 30, 56, 306, 26, 56, 59, 121, 88, 223] Counter({'FWE .01': 11, 'p 0.001': 2, 'p 0.05': 1, 'FWE .05': 1}) FWE n>=10: 11
HO a RH OPA [62, 30, 31, 74, 14, 134, 53, 154, 283, 131, 71, 235, 14, 124, 299] Counter({'FWE .01': 12, 'p 0.01': 1, 'FWE .05': 1, 'p 0.001': 1}) FWE n>=10: 12
HO b LH PPA [67, 24, 12, 74, 21, 18, 654, 149, 172, 33, 349, 119, 41, 157, 72] Counter({'FWE .01': 13, 'p 0.001': 1, 'FWE .05': 1}) FWE n>=10: 13
HO b RH PPA [52, 47, 21, 35, 35, 45, 170, 442, 571, 22, 61, 62, 20, 86, 65] Counter({'FWE .01': 13, 'p 0.001': 2}) FWE n>=10: 13
HO b LH RSC [28, 12, 14, 51, 11, 48, 21, 49, 156, 31, 12, 29, 42, 82, 81] Counter({'p 0.001': 7, 'FWE .01': 7, 'p 0.01': 1}) FWE n>=10: 7
HO b RH RSC [26, 31, 32, 28, 21, 29, 83, 58, 148, 43, 52, 84, 19, 88, 53] Counter({'FWE .01': 11, 'p 0.001': 3, 'p 0.05': 1}) FWE n>=10: 11
HO b LH OPA [14, 34, 17, 87, 39, 10, 51, 21, 335, 42, 22, 92, 45, 87, 390] Counter({'FWE .01': 11, 'p 0.001': 2, 'p 0.05': 1, 'FWE .05': 1}) FWE n>=10: 11
HO b RH OPA [62, 29, 35, 70, 68, 116, 97, 52, 258, 140, 69, 183, 14, 172, 594] Counter({'FWE .01': 12, 'p 0.001': 2, 'p 0.01': 1}) FWE n>=10: 12
FS a LH PPA [32, 19, 43, 32, 12, 39, 47, 98, 89, 15, 64, 74, 13, 47, 70] Counter({'FWE .01': 11, 'p 0.001': 3, 'FWE .05': 1}) FWE n>=10: 11
FS a RH PPA [13, 44, 14, 28, 11, 28, 138, 46, 115, 12, 53, 81, 19, 74, 61] Counter({'FWE .01': 13, 'p 0.001': 2}) FWE n>=10: 13
FS a LH RS
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; sed -i 's/def subregions(o, atlas="HO", o1="b"/def subregions(o, atlas="HO", o1="section"/; s/    "a", those contiguous with the significant/    "a", those contiguous with the significant/' scenes.py
python3 - <<'E'
s=open('scenes.py').read()
s=s.replace('''"section": the same rule applied to each section by itself. o6''','''"section" (the main choice): the same rule applied to
    each section by itself, so that a section keeps FWE p < .01 where it has voxels at that level. o6''')
s+='''

# ---------------------------------------------------------------- tables for the claims

FOUR = ["SPID", "SP", "ID", "NA"]


def average(o, m, method="rwls", scale="raw", conds=FOUR):
    """Mean beta over the voxels of m per condition (M5); scale "psc": percent of the region's mean signal (O4 b)."""
    b = np.array([o["exp"][method]["beta"][NAMES.index(c)][m].mean() for c in conds])
    return b if scale == "raw" else 100 * b / o["base"][m].mean()


ROI_VARIANTS = {  # name -> arguments of rois(), GLM, beta scale, left-out participants
    "main": ({}, "rwls", "raw", ()), "FWE .01 only (O1 a)": (dict(o1="a"), "rwls", "raw", ()),
    "peak cluster (O2 b)": (dict(o2="b"), "rwls", "raw", ()), "FWE .01, cluster": (dict(o1="a", o2="b"), "rwls", "raw", ()),
    "percent signal (O4 b)": ({}, "rwls", "psc", ()), "p < .001 for all": (dict(strict=0.001), "rwls", "raw", ()),
    "FreeSurfer labels": (dict(atlas="FS"), "rwls", "raw", ()), "ordinary LS": ({}, "ols", "raw", ()),
    "without sub-01": ({}, "rwls", "raw", ("sub-01",)),
}
SUB_VARIANTS = {
    "main": ({}, "rwls", "raw", ()), "FWE .01 only (O1 a)": (dict(o1="a"), "rwls", "raw", ()),
    "one threshold per side": (dict(o1="b"), "rwls", "raw", ()), "p < .05 for all": (dict(strict=0.05), "rwls", "raw", ()),
    "5 voxels enough": (dict(least=5), "rwls", "raw", ()), "contiguous 5th (O8 a)": (dict(o8="a"), "rwls", "raw", ()),
    "scenes > baseline (O6 b)": (dict(o6="b"), "rwls", "raw", ()), "percent signal (O4 b)": ({}, "rwls", "psc", ()),
    "FreeSurfer labels (O7)": (dict(atlas="FS"), "rwls", "raw", ()), "ordinary LS": ({}, "ols", "raw", ()),
    "without sub-01": ({}, "rwls", "raw", ("sub-01",)),
}


def roi_table(P, kw, method, scale, out):
    """Per region: betas (participants x SPID, SP, ID, NA) and the pattern correlations, for participants with the region."""
    T = {n: dict(beta=[], assoc=[], z=[], sub=[], n=[]) for n in ROIS}
    for o in P:
        if o["sub"] in out:
            continue
        for n, (m, _) in rois(o, **kw).items():
            if m is None:
                continue
            T[n]["beta"].append(average(o, m, method, scale))
            T[n]["assoc"].append(pattern(o, m, "scenes", "assoc-NA", method))
            T[n]["z"].append([[pattern(o, m, s, a, method) for a in ("SPID-NA", "SP-NA", "ID-NA")] for s in ("scenes", "objects")])
            T[n]["sub"].append(o["sub"])
            T[n]["n"].append(int(m.sum()))
    return {n: {k: np.array(v) for k, v in d.items()} for n, d in T.items()}


def sub_table(P, kw, method, scale, out):
    """Per hemisphere, anterior to posterior: SP-NA and ID-NA betas, their pattern correlations with scenes against objects
    and scrambled, voxel counts, and the correlations over sections added up from either end."""
    T = {h: dict(avg=[], z=[], n=[], cum=[], sub=[]) for h in ("LH", "RH")}
    for o in P:
        if o["sub"] in out:
            continue
        for h, (secs, _) in subregions(o, **kw).items():
            if secs is None:
                continue
            f = lambda m: [pattern(o, m, "scenes-objscr", a, method) for a in ("SP-NA", "ID-NA")]
            b = np.array([average(o, m, method, scale) for m in secs])
            T[h]["avg"].append(np.c_[b[:, 1] - b[:, 3], b[:, 2] - b[:, 3]])
            T[h]["z"].append([f(m) for m in secs])
            T[h]["n"].append([int(m.sum()) for m in secs])
            T[h]["cum"].append([[f(np.any(secs[: k + 1], 0)) for k in range(5)], [f(np.any(secs[4 - k:], 0)) for k in range(5)]])
            T[h]["sub"].append(o["sub"])
    return {h: {k: np.array(v) for k, v in d.items()} for h, d in T.items()}
'''
open('scenes.py','w').write(s)
E
cat > $TMPDIR/an.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
from scipy import stats
from concurrent.futures import ProcessPoolExecutor
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]
st=lambda p:'*' if p<.05 else ' '
def rr(k):
    T=S.roi_table(O,*S.ROI_VARIANTS[k]); L=['== '+k]
    for n in S.ROIS:
        d=T[n]; b=d['beta']; 
        if len(b)<3: L.append(f'{n} n={len(b)}'); continue
        F=S.rm_anova(b); s=f"{n} n={len(b)} F={F[0]:.2f} p={F[3]:.3f}{st(F[3])}"
        for j,c in enumerate(('SPID','SP','ID')):
            x=b[:,j]-b[:,3]; p=stats.ttest_1samp(x,0).pvalue; s+=f" | {c} {x.mean():+.3f} p={p:.3f}{st(p)}"
        a=d['assoc']; t=stats.ttest_1samp(a,0); s+=f" || r={np.tanh(a).mean():.2f} t={t.statistic:.2f} p={t.pvalue:.4f}{st(t.pvalue)}"
        z=d['z']; q=stats.ttest_1samp(z[:,0].mean(1)-z[:,1].mean(1),0); s+=f" || sc {z[:,0].mean():.2f} ob {z[:,1].mean():.2f} F={q.statistic**2:.2f} p={q.pvalue:.3f}{st(q.pvalue)}"
        L.append(s)
    return '\n'.join(L)
def ss(k):
    T=S.sub_table(O,*S.SUB_VARIANTS[k]); L=['== '+k]
    for h in ('LH','RH'):
        d=T[h]
        if len(d['avg'])<4: L.append(f"{h} n={len(d['avg'])}"); continue
        for w in ('avg','z'):
            x=d[w][:,:,0]-d[w][:,:,1]; F=S.rm_anova(x); l=S.linear(x)
            L.append(f"{h} {w} n={len(x)} SP {d[w][:,:,0].mean(0).round(2)} ID {d[w][:,:,1].mean(0).round(2)} int F={F[0]:.2f} p={F[3]:.3f}{st(F[3])} lin slope {l[0]:+.3f} F={l[1]:.2f} p={l[2]:.3f}{st(l[2])} npos {(l[3]>0).sum()} ends {((x[:,4]-x[:,0])>0).sum()}")
        c=d['cum'].mean(0); L.append(f"   cum bias ant {(c[0,:,0]-c[0,:,1]).round(3)} post {(c[1,:,0]-c[1,:,1]).round(3)}; vox {d['n'].mean(0).round(0)} mean {d['n'].mean():.0f} F={S.rm_anova(d['n'])[0]:.2f} p={S.rm_anova(d['n'])[3]:.4f}")
    return '\n'.join(L)
with ProcessPoolExecutor(3) as ex:
    a=ex.map(rr,S.ROI_VARIANTS); b=ex.map(ss,S.SUB_VARIANTS)
    print('\n'.join(a)); print('\n'.join(b))
E
. $TMPDIR/venv/bin/activate; cd $TMPDIR; time python an.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/grp.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]; tpl=S.read_atlas('T1'); at={k:S.near(S.to_template(S.read_atlas(k),tpl),(2,2,2)) for k in ('HO','FS')}; br=np.asarray(S.read_atlas('brain').dataobj)>0
for nm,P in (('all',O),('no01',O[1:])):
    mask=np.all([o['mni_mask'] for o in P],0)&br; print(nm,mask.sum())
    G={c:S.group([o['mni'][c] for o in P],mask) for c in ('SPID-NA','scenes-objscr')}
    for kind in ('voxel','peak'):
        s,u=S.group_threshold(*G['SPID-NA'],mask,kind); c,v=S.group_threshold(*G['scenes-objscr'],mask,kind); 
        print(kind,'SPID u %.2f n %d max t %.1f'%(u,s.sum(),G['SPID-NA'][0].max()),'scenes u %.2f n %d'%(v,c.sum()),'overlap',(s&c).sum(), 'resels',G['SPID-NA'][2].round(0))
        for h in (0,1):
            for r in ('PPA','RSC','OPA'): m=np.isin(at['HO'],S.REGIONS['HO'][r][h]); print('LR'[h],r,'spid',(m&s).sum(),'sc',(m&c).sum(),'both',(m&s&c).sum(),end=' | ')
        print()
        for k,(a,l) in S.NAMED.items(): m=np.isin(at[a],l); print(k,'spid',(m&s).sum(),'sc',(m&c).sum(),'both',(m&s&c).sum(),end=' | ')
        print()
E
. $TMPDIR/venv/bin/activate; cd $TMPDIR; time python grp.py
```

```
== main
LH PPA n=15 F=3.03 p=0.040* | SPID +0.431 p=0.014* | SP +0.300 p=0.085  | ID +0.350 p=0.028* || r=0.24 t=3.34 p=0.0048* || sc 0.22 ob 0.01 F=7.99 p=0.013*
RH PPA n=15 F=6.78 p=0.001* | SPID +0.358 p=0.003* | SP +0.338 p=0.005* | ID +0.286 p=0.010* || r=0.16 t=2.36 p=0.0336* || sc 0.14 ob 0.07 F=1.26 p=0.281 
LH RSC n=15 F=5.77 p=0.002* | SPID +0.213 p=0.117  | SP +0.434 p=0.010* | ID +0.149 p=0.161  || r=0.07 t=1.46 p=0.1676  || sc 0.06 ob -0.08 F=3.18 p=0.096 
RH RSC n=15 F=5.23 p=0.004* | SPID +0.305 p=0.022* | SP +0.336 p=0.006* | ID +0.191 p=0.104  || r=0.15 t=3.18 p=0.0067* || sc 0.13 ob -0.08 F=13.09 p=0.003*
LH OPA n=15 F=5.65 p=0.002* | SPID +0.439 p=0.007* | SP +0.342 p=0.018* | ID +0.347 p=0.038* || r=0.22 t=4.74 p=0.0003* || sc 0.19 ob 0.03 F=18.15 p=0.001*
RH OPA n=15 F=7.18 p=0.001* | SPID +0.384 p=0.000* | SP +0.276 p=0.002* | ID +0.244 p=0.017* || r=0.21 t=4.86 p=0.0003* || sc 0.18 ob 0.04 F=7.28 p=0.017*
== FWE .01 only (O1 a)
LH PPA n=12 F=3.37 p=0.030* | SPID +0.386 p=0.046* | SP +0.324 p=0.092  | ID +0.201 p=0.107  || r=0.20 t=2.68 p=0.0213* || sc 0.18 ob 0.04 F=3.83 p=0.076 
RH PPA n=13 F=6.07 p=0.002* | SPID +0.347 p=0.009* | SP +0.321 p=0.013* | ID +0.337 p=0.006* || r=0.18 t=2.37 p=0.0355* || sc 0.15 ob 0.10 F=0.79 p=0.392 
LH RSC n=6 F=2.74 p=0.080  | SPID +0.163 p=0.343  | SP +0.360 p=0.050* | ID +0.095 p=0.566  || r=-0.00 t=0.00 p=0.9990  || sc -0.00 ob -0.07 F=0.18 p=0.687 
RH RSC n=11 F=3.14 p=0.040* | SPID +0.287 p=0.047* | SP +0.275 p=0.022* | ID +0.162 p=0.209  || r=0.13 t=3.60 p=0.0049* || sc 0.11 ob -0.06 F=10.55 p=0.009*
LH OPA n=11 F=4.23 p=0.013* | SPID +0.470 p=0.030* | SP +0.416 p=0.033* | ID +0.386 p=0.087  || r=0.20 t=3.45 p=0.0062* || sc 0.17 ob -0.01 F=16.55 p=0.002*
RH OPA n=12 F=5.33 p=0.004* | SPID +0.354 p=0.001* | SP +0.260 p=0.012* | ID +0.288 p=0.020* || r=0.23 t=4.45 p=0.0010* || sc 0.19 ob 0.05 F=5.69 p=0.036*
== peak cluster (O2 b)
LH PPA n=15 F=4.73 p=0.006* | SPID +0.433 p=0.016* | SP +0.431 p=0.034* | ID
[... 121 more lines not kept]
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/grp.py", line 1, in <module>
    import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
                                                                                                                                ^^^^^^^^^^^^^^^^^^
  File "entries/aminoff-2015/scenes.py", line 29, in <module>
    import nibabel as nib
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nibabel/__init__.py", line 41, in <module>
    from . import analyze as ana
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nibabel/analyze.py", line 93, in <module>
    from .spatialimages import HeaderDataError, HeaderTypeError, SpatialHeader, SpatialImage
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nibabel/spatialimages.py", line 143, in <module>
    from .dataobj_images import DataobjImage
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nibabel/dataobj_images.py", line 19, in <module>
    from .filebasedimages import FileBasedHeader, FileBasedImage
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nibabel/filebasedimages.py", line 20, in <module>
    from .filename_parser import TypesFilenamesError, _stringify_path, splitext_addext, types_filenames
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nibabel/filename_parser.py", line 14, in <module>
    import pathlib
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/__init__.py", line 9, in <module>
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; sed -i 's/        ok = ok \& (o\["exp"\]\["rwls"\]\["t"\]\["scenes"\] > stats.t.isf(0.001/        ok = ok \& (o["exp"]["rwls"]["t"]["scenes"] > stats.t.isf(0.05/; s/asks for scenes above baseline (p < .001)/asks for scenes above baseline (p < .05)/' scenes.py; grep -n "scenes above\|isf(0.05" scenes.py
. $TMPDIR/venv/bin/activate; cd $TMPDIR; mv grp.py gmap.py; time python gmap.py
```

```
579:    asks for scenes above baseline (p < .05) in the experimental runs."""
583:        ok = ok & (o["exp"]["rwls"]["t"]["scenes"] > stats.t.isf(0.05, o["exp"]["rwls"]["df"]))
all 174781
voxel SPID u 9.06 n 0 max t 9.1 scenes u 3.37 n 7863 overlap 0 resels [  54. -537. 2513. 4107.]
L PPA spid 0 sc 649 both 0 | L RSC spid 0 sc 291 both 0 | L OPA spid 0 sc 502 both 0 | R PPA spid 0 sc 645 both 0 | R RSC spid 0 sc 417 both 0 | R OPA spid 0 sc 747 both 0 | 
fusiform gyrus spid 0 sc 1645 both 0 | inferior temporal gyrus spid 0 sc 0 both 0 | calcarine sulcus spid 0 sc 3 both 0 | cerebellum spid 0 sc 223 both 0 | lateral prefrontal spid 0 sc 0 both 0 | lateral occipital spid 0 sc 1812 both 0 | insula spid 0 sc 0 both 0 | dorsal anterior cingulate spid 0 sc 1 both 0 | right superior parietal spid 0 sc 0 both 0 | 
peak SPID u inf n 0 max t 9.1 scenes u 7.88 n 122 overlap 0 resels [  54. -537. 2513. 4107.]
L PPA spid 0 sc 0 both 0 | L RSC spid 0 sc 0 both 0 | L OPA spid 0 sc 0 both 0 | R PPA spid 0 sc 14 both 0 | R RSC spid 0 sc 0 both 0 | R OPA spid 0 sc 76 both 0 | 
fusiform gyrus spid 0 sc 0 both 0 | inferior temporal gyrus spid 0 sc 0 both 0 | calcarine sulcus spid 0 sc 0 both 0 | cerebellum spid 0 sc 0 both 0 | lateral prefrontal spid 0 sc 0 both 0 | lateral occipital spid 0 sc 76 both 0 | insula spid 0 sc 0 both 0 | dorsal anterior cingulate spid 0 sc 0 both 0 | right superior parietal spid 0 sc 0 both 0 | 
no01 178417
voxel SPID u inf n 0 max t 8.7 scenes u 3.32 n 9472 overlap 0 resels [  50. -537. 2552. 4282.]
L PPA spid 0 sc 697 both 0 | L RSC spid 0 sc 421 both 0 | L OPA spid 0 sc 713 both 0 | R PPA spid 0 sc 717 both 0 | R RSC spid 0 sc 531 both 0 | R OPA spid 0 sc 827 both 0 | 
fusiform gyrus spid 0 sc 1802 both 0 | inferior temporal gyrus spid 0 sc 0 both 0 | calcarine sulcus spid 0 sc 20 both 0 | cerebellum spid 0 sc 491 both 0 | lateral prefrontal spid 0 sc 0 both 0 | lateral occipital spid 0 sc 2387 both 0 | insula spid 0 sc 0 both 0 | dorsal anterior cingul
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/g2.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
from scipy import stats
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]; tpl=S.read_atlas('T1'); at={k:S.near(S.to_template(S.read_atlas(k),tpl),(2,2,2)) for k in ('HO','FS')}; br=np.asarray(S.read_atlas('brain').dataobj)>0
mask=np.all([o['mni_mask'] for o in O],0)&br; gm=mask&((at['HO']>0)|np.isin(at['FS'],(7,8,46,47)))
for c in ('SPID-NA','SP-NA','ID-NA','assoc-NA','scenes-objscr'):
  for extra in (0,4.5,6.9):
    M=[S.smooth(o['mni'][c],extra,2) if extra else o['mni'][c] for o in O]
    for mn,m in (('brain',mask),('grey',gm)):
        t,df,res=S.group(M,m); p=stats.t.sf(t[m],df)
        print(c,'fwhm %.1f'%np.hypot(4,extra),mn,'t mean %.2f sd %.2f max %.1f'%(t[m].mean(),t[m].std(),t.max()),'frac p<.05 %.3f p<.001 %.4f'%((p<.05).mean(),(p<.001).mean()),'FDR n',S.group_threshold(t,df,res,m)[0].sum(),'peak n',S.group_threshold(t,df,res,m,'peak')[0].sum())
t,df,res=S.group([o['mni']['SPID-NA'] for o in O],mask); c,_,_=S.group([o['mni']['scenes-objscr'] for o in O],mask)
for pv in (.001,.005,.01):
    a=(t>stats.t.isf(pv,14)); b,_=S.group_threshold(c,df,res,mask)
    print(pv,a.sum(),(a&b).sum(),{h+r:(int((np.isin(at['HO'],S.REGIONS['HO'][r][i])&a).sum()),int((np.isin(at['HO'],S.REGIONS['HO'][r][i])&a&b).sum())) for i,h in enumerate('LR') for r in ('PPA','RSC','OPA')},{k:(int((np.isin(at[q],l)&a).sum()),int((np.isin(at[q],l)&a&b).sum())) for k,(q,l) in S.NAMED.items()})
# leave-one-out and per-subject global offset of contrast
print([(o['sub'],round(float(o['mni']['SPID-NA'][mask].mean()),2),round(float(o['mni']['SPID-NA'][mask].std()),2)) for o in O])
for i in range(15):
    t,df,res=S.group([o['mni']['SPID-NA'] for j,o in enumerate(O) if j!=i],mask); print(O[i]['sub'],'left out: FDR n',S.group_threshold(t,df,res,mask)[0].sum(),'p<.001',(t[mask]>stats.t.isf(.001,13)).sum(),end='; ')
E
. $TMPDIR/venv/bin/activate; cd $TMPDIR; time python g2.py
```

```
SPID-NA fwhm 4.0 brain t mean 0.49 sd 1.31 max 9.1 frac p<.05 0.165 p<.001 0.0094 FDR n 0 peak n 0
SPID-NA fwhm 4.0 grey t mean 0.60 sd 1.33 max 9.1 frac p<.05 0.192 p<.001 0.0114 FDR n 0 peak n 0
SPID-NA fwhm 6.0 brain t mean 0.62 sd 1.37 max 7.6 frac p<.05 0.199 p<.001 0.0167 FDR n 832 peak n 0
SPID-NA fwhm 6.0 grey t mean 0.75 sd 1.39 max 7.6 frac p<.05 0.233 p<.001 0.0207 FDR n 3369 peak n 0
SPID-NA fwhm 8.0 brain t mean 0.73 sd 1.41 max 7.5 frac p<.05 0.226 p<.001 0.0238 FDR n 6043 peak n 0
SPID-NA fwhm 8.0 grey t mean 0.88 sd 1.44 max 7.5 frac p<.05 0.266 p<.001 0.0299 FDR n 8593 peak n 0
SP-NA fwhm 4.0 brain t mean 0.85 sd 1.20 max 7.3 frac p<.05 0.225 p<.001 0.0072 FDR n 0 peak n 0
SP-NA fwhm 4.0 grey t mean 0.99 sd 1.15 max 7.3 frac p<.05 0.249 p<.001 0.0076 FDR n 0 peak n 0
SP-NA fwhm 6.0 brain t mean 1.06 sd 1.22 max 7.7 frac p<.05 0.288 p<.001 0.0116 FDR n 0 peak n 0
SP-NA fwhm 6.0 grey t mean 1.22 sd 1.14 max 7.7 frac p<.05 0.322 p<.001 0.0122 FDR n 0 peak n 0
SP-NA fwhm 8.0 brain t mean 1.24 sd 1.21 max 7.3 frac p<.05 0.337 p<.001 0.0159 FDR n 0 peak n 0
SP-NA fwhm 8.0 grey t mean 1.40 sd 1.12 max 7.3 frac p<.05 0.378 p<.001 0.0156 FDR n 0 peak n 0
ID-NA fwhm 4.0 brain t mean 0.56 sd 1.09 max 7.0 frac p<.05 0.130 p<.001 0.0019 FDR n 0 peak n 0
ID-NA fwhm 4.0 grey t mean 0.62 sd 1.09 max 6.9 frac p<.05 0.143 p<.001 0.0022 FDR n 0 peak n 0
ID-NA fwhm 6.0 brain t mean 0.70 sd 1.07 max 6.5 frac p<.05 0.158 p<.001 0.0026 FDR n 0 peak n 0
ID-NA fwhm 6.0 grey t mean 0.77 sd 1.07 max 6.5 frac p<.05 0.177 p<.001 0.0030 FDR n 0 peak n 0
ID-NA fwhm 8.0 brain t mean 0.81 sd 1.04 max 6.3 frac p<.05 0.182 p<.001 0.0029 FDR n 0 peak n 0
ID-NA fwhm 8.0 grey t mean 0.89 sd 1.05 max 6.3 frac p<.05 0.206 p<.001 0.0034 FDR n 0 peak n 0
assoc-NA fwhm 4.0 brain t mean 0.76 sd 1.24 max 8.8 frac p<.05 0.212 p<.001 0.0086 FDR n 0 peak n 0
assoc-NA fwhm 4.0 grey t mean 0.88 sd 1.23 max 6.8 frac p<.05 0.239 p<.001 0.0098 FDR n 0 peak n 0
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > seed.py <<'E'
import sys,pickle,numpy as np; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S, ants
F=S.files(); s=sys.argv[1]; o=pickle.load(open(f'{s}.pkl','rb')); t,a,_=S.read_nifti(F[S.name(s,'T1')]['urls'][0])
T=ants.resample_image(S.to_ants(t,a),(2,2,2),use_voxels=False,interp_type=0); T=ants.n4_bias_field_correction(T,shrink_factor=4,convergence={"iters":[30,30,20],"tol":1e-6})
tp=S.read_atlas('T1'); M=S.to_ants(np.asarray(tp.dataobj),tp.affine); E=S.to_ants(o['mean'],o['aff'])
import tempfile
R=[]
for kw in (dict(random_seed=1),dict(random_seed=1),dict(random_seed=2),dict(random_seed=1001)):
    r=ants.registration(E,T,'Rigid',outprefix=tempfile.mkdtemp()+'/r',aff_metric='mattes',**kw)
    p=ants.read_transform(r['fwdtransforms'][0]).parameters; w=ants.registration(M,T,'SyN',outprefix=tempfile.mkdtemp()+'/s',**kw)
    R.append((p,w['warpedmovout'].numpy()))
for p,w in R: print(s,np.abs(p-R[0][0]).max(),np.abs(w-R[0][1]).max(), np.corrcoef(w.ravel(),R[0][1].ravel())[0,1])
E
(python seed.py sub-02 &  python seed.py sub-08 & wait) 
cat > tab.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
F=S.files(); O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]
for r in (1,2):
    A=[];B=[]
    for s in S.SUBJECTS:
        e=S.read_events(F,s,'exp',r).sort_values('onset').reset_index(drop=True); e=e[~e.block_kind.isin(['EndFix'])]
        k=(e.block_kind!=e.block_kind.shift()).cumsum(); g=e[e.fixation_kind=='green']; resp=(e.response.astype(str)=='1')|(e.response.astype(str)=='1.0')
        b=sum(~resp[g.index]); a=0
        for i in g.index:
            later=[j for j in e.index[(k==k[i])&(e.index>=i)]]; nx=[j for j in g.index if j>i and k[j]==k[i]]; end=nx[0] if nx else later[-1]+1
            a+=not resp[i:end-1].any()
        A.append(a);B.append(b)
    print('run',r,'(a)',A,np.mean(A),'(b)',B,np.mean(B),np.std(B,ddof=1), 'n change',len(g))
def mv(o,r,kind,rot):
    P=o['params'][('exp',r)][:,3:]*180/np.pi if rot else o['params'][('exp',r)][:,:3]
    al=np.concatenate([o['params'][('exp',q)] for q in range(1,r+1)]); al=al[:,3:]*180/np.pi if rot else al[:,:3]
    return np.abs(P).max() if kind=='a' else np.ptp(al,axis=0).max()
for kind in 'ab':
    for nm,P in (('all',O),('no01',O[1:])):
        print(kind,nm,[(r,'rot' if q else 'tr',round(np.mean([mv(o,r,kind,q) for o in P]),3),round(np.std([mv(o,r,kind,q) for o in P],ddof=1),2),np.round([min(mv(o,r,kind,q) for o in P),max(mv(o,r,kind,q) for o in P)],1)) for r in (1,2) for q in (0,1)])
print('paper .58 .51 .92 .89, sd .27 .28 .25 .41')
E
python tab.py
```

```
sub-02 0.0 0.0 1.0
sub-02 0.06637954711914062 717.12354 0.9941795110245301
sub-02 0.07487636804580688 717.5376 0.9914617397223364
sub-02 0.07991600036621094 692.00714 0.9958542860253514
sub-08 0.0 0.0 1.0
sub-08 0.11836433410644531 224.51962 0.9977289639821503
sub-08 0.09076881408691406 214.93167 0.9978934542334017
sub-08 0.11362951993942261 296.7542 0.9916386019928111
run 1 (a) [14, 7, 10, 11, 11, 7, 6, 7, 7, 7, 8, 13, 5, 12, 10] 9.0 (b) [3, 0, 0, 2, 3, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0] 0.6666666666666666 1.1126972805283735 n change 36
run 2 (a) [9, 11, 8, 11, 9, 10, 15, 11, 10, 11, 11, 11, 10, 10, 7] 10.266666666666667 (b) [0, 1, 0, 2, 0, 1, 0, 3, 2, 3, 0, 0, 0, 1, 0] 0.8666666666666667 1.1254628677422756 n change 36
a all [(1, 'tr', np.float64(0.613), np.float64(0.24), array([0.3, 1.2])), (1, 'rot', np.float64(0.569), np.float64(0.3), array([0.2, 1.3])), (2, 'tr', np.float64(0.984), np.float64(0.3), array([0.7, 1.8])), (2, 'rot', np.float64(0.888), np.float64(0.38), array([0.4, 1.8]))]
a no01 [(1, 'tr', np.float64(0.6), np.float64(0.25), array([0.3, 1.2])), (1, 'rot', np.float64(0.573), np.float64(0.31), array([0.2, 1.3])), (2, 'tr', np.float64(0.928), np.float64(0.22), array([0.7, 1.5])), (2, 'rot', np.float64(0.885), np.float64(0.4), array([0.4, 1.8]))]
b all [(1, 'tr', np.float64(0.629), np.float64(0.25), array([0.3, 1.3])), (1, 'rot', np.float64(0.613), np.float64(0.3), array([0.3, 1.4])), (2, 'tr', np.float64(1.081), np.float64(0.35), array([0.7, 2. ])), (2, 'rot', np.float64(1.04), np.float64(0.45), array([0.5, 2. ]))]
b no01 [(1, 'tr', np.float64(0.618), np.float64(0.25), array([0.3, 1.3])), (1, 'rot', np.float64(0.621), np.float64(0.31), array([0.3, 1.4])), (2, 'tr', np.float64(1.016), np.float64(0.25), array([0.7, 1.5])), (2, 'rot', np.float64(1.038), np.float64(0.47), array([0.5, 2. ]))]
paper .58 .51 .92 .89, sd .27 .28 .25 .41
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015; python3 - <<'E'
s=open('scenes.py').read()
def rep(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
rep("    return a.astype(np.float32), h.get_best_affine(), h\n","    return a, h.get_best_affine(), h\n")
# per-volume casts
rep("allr = [(r, i) for r","one = lambda r, i: raw[r][0][..., i].astype(np.float32)\n    allr = [(r, i) for r")
rep("    ref, aff = raw[\"exp\", 1][0][..., 0], raw[\"exp\", 1][1]","    ref, aff = raw[\"exp\", 1][0][..., 0].astype(np.float32), raw[\"exp\", 1][1]")
rep("            m = A.fit(raw[r][0][..., i], raw[r][1], m)","            m = A.fit(raw[r][0][..., i].astype(np.float32), raw[r][1], m)")
rep("reslice(raw[r][0][..., i], raw[r][1]","reslice(one(r, i), raw[r][1]")
rep("A.fit(raw[r][0][..., i], raw[r][1], M[r][i])","A.fit(one(r, i), raw[r][1], M[r][i])")
rep("globalmean(raw[r][0][..., i])","globalmean(one(r, i))")
# registration with seeds
a=s.index("def register("); b=s.index("def smooth(vol")
s=s[:a]+'''def seeds():
    """Seeds of the registration's random sampling: the paper's key with "preprocessing", as it serves every claim, and the
    four more that the protocol asks for. ANTs takes a 31-bit integer."""
    import zlib
    s = zlib.crc32(b"aminoff-2015/preprocessing") % 2 ** 31
    return [s] + [s + 1000 * k for k in (1, 2, 3, 4)]


class Registration:
    """Rigid T1 to mean EPI (M1, coregistration) and non-linear T1 to MNI (M1, normalization; ANTs SyN in place of SPM8's)."""

    def __init__(self, t1, t1_aff, epi, epi_aff, tpl):
        import ants
        T = ants.resample_image(to_ants(t1, t1_aff), (2, 2, 2), use_voxels=False, interp_type=0)
        # the bias field only helps the registration; the images analysed are not corrected
        self.T = ants.n4_bias_field_correction(T, shrink_factor=4, convergence={"iters": [30, 30, 20], "tol": 1e-6})
        self.E, self.epi_aff = to_ants(epi, epi_aff), epi_aff
        self.M = to_ants(np.asarray(tpl.dataobj), tpl.affine)

    def fit(self, seed):
        import ants
        import tempfile
        out = tempfile.mkdtemp() + "/"   # ANTs writes its transforms here
        self.rig = ants.registration(self.E, self.T, "Rigid", outprefix=out + "r", random_seed=seed, aff_metric="mattes")["fwdtransforms"][0]
        s = ants.registration(self.M, self.T, "SyN", outprefix=out + "s", random_seed=seed)
        (self.warp, self.aff), self.inv = s["fwdtransforms"], s["invtransforms"][1]
        return self

    def labels(self, img):
        """An atlas image in the grid of the mean EPI."""
        import ants
        a = ants.apply_transforms(self.E, to_ants(np.asarray(img.dataobj), img.affine), [self.rig, self.aff, self.inv],
                                  whichtoinvert=[False, True, False], interpolator="nearestNeighbor")
        return np.rint(a.numpy()).astype(np.int16)

    def to_mni(self, vol):
        """A volume of the EPI grid in the template's grid."""
        import ants
        return ants.apply_transforms(self.M, to_ants(vol, self.epi_aff), [self.warp, self.aff, self.rig],
                                     whichtoinvert=[False, False, True], interpolator="linear").numpy()

    def t1(self):
        import ants
        return ants.apply_transforms(self.M, self.T, [self.warp, self.aff]).numpy()


'''+s[b:]
rep('''    out["base"] = _fill(Y.mean(0), inside, ref.shape)
    del Y
''','''    out["base"] = _fill(Y.mean(0), inside, ref.shape)
    del Y

    # anatomy: the regions' labels for the first seed are used for the clock check too
    t1, t1_aff, _ = read_nifti(F[name(sub, "T1")]["urls"][0])
    reg = Registration(t1, t1_aff, mean, aff, atlases["T1"])
''')
a=s.index("    # anatomy\n    t1, t1_aff"); b=s.index("def _fill(v")
s=s[:a]+'''    for k, seed in enumerate(seed_list):
        reg.fit(seed)
        d = {x: reg.labels(atlases[x]) for x in ("HO", "FS")}
        d["mni_mask"] = reg.to_mni(out["mask"].astype(np.float32)) > 0.5
        cover = np.maximum(smooth(reg.to_mni(inside.reshape(ref.shape).astype(np.float32)), 4, 2), 0.1)
        mni = lambda meth, c: (smooth(reg.to_mni(np.tensordot(CONTRASTS[c], out["exp"][meth]["beta"], 1)), 4, 2) / cover).astype(np.float32)
        # least squares is linear in the data, so warping and smoothing the contrast image gives the contrast of warped and
        # smoothed data, as in the paper's order of steps
        d["mni"] = {c: mni("rwls", c) for c in ("SPID-NA", "scenes-objscr")}
        if k == 0:
            out.update(d)
            out["mni_ols"] = {c: mni("ols", c) for c in d["mni"]}
            out["mni_t1"], out["brain"] = reg.t1().astype(np.float32), reg.labels(atlases["brain"])
        else:
            out.setdefault("other", []).append(d)
    # mean series of two anatomical regions, for the check of the clock
    lab = near(out["HO"], vox).ravel()[inside]
    for r in runs[:2]:
        for k, l in CLOCK.items():
            out["series"][r, k] = series[r][:, np.isin(lab, l) & ok].mean(1)
    return out


'''+s[b:]
rep('def process(sub, F, atlases, methods=("rwls", "ols")):','CLOCK = {"visual": (79, 80, 95, 96, 45, 46), "PPA": (69, 70, 71, 72)}\n\n\ndef process(sub, F, atlases, seed_list=None, methods=("rwls", "ols")):')
rep('    out = dict(sub=sub, params={}, nvol={})\n','    out = dict(sub=sub, params={}, nvol={}, series={})\n    seed_list = seeds() if seed_list is None else seed_list\n    series = {}\n')
rep('        Y.append(y * (100 / g.mean()))\n','        Y.append(y * (100 / g.mean()))\n        series[r] = Y[-1]\n')
rep('''                                t={k: full(tstat(f, c @ C)) for k, c in CONTRASTS.items()},
                                runbeta=np.stack([full(b) for b in f["beta"][:18]]))''','''                                t={k: full(tstat(f, c @ C)) for k, c in CONTRASTS.items()})''')
open('scenes.py','w').write(s)
E
cat > $TMPDIR/one.py <<'E'
import sys,time,resource,pickle,os; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S,numpy as np
F=S.files(); at={k:S.read_atlas(k) for k in S.ATLAS}
sub=sys.argv[1]; t=time.time(); o=S.process(sub,F,at); print(sub,'time',time.time()-t,'GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(o,open(os.environ['TMPDIR']+f'/{sub}.pkl','wb'))
print({k:v.shape for k,v in o['series'].items()},len(o['other']))
E
grep -n "allr\|one = " scenes.py; . $TMPDIR/venv/bin/activate; cd $TMPDIR; time python one.py sub-01
```

```
443:    one = lambda r, i: raw[r][0][..., i].astype(np.float32)
444:    allr = [(r, i) for r in runs for i in range(0, len(M[r]), 6)]
445:    for r, i in allr:
446:        mean += reslice(one(r, i), raw[r][1], M[r][i], pts).reshape(ref.shape) / len(allr)
sub-01 time 120.63352704048157 GB 2.059908
{(('exp', 1), 'visual'): (132,), (('exp', 1), 'PPA'): (132,), (('exp', 2), 'visual'): (224,), (('exp', 2), 'PPA'): (224,)} 4

real	2m3.293s
user	1m54.036s
sys	0m2.926s
Shell cwd was reset to
```

**Agent**

One participant takes 2 min including all five registration seeds, so all 15 take about 8 min. I'll run the rest now and, in the same step, read the notebook conventions the checker enforces.

**Agent calls Bash**

```bash
. $TMPDIR/venv/bin/activate; cd $TMPDIR; time (seq -f 'sub-%02g' 2 15 | xargs -P4 -I{} sh -c 'python one.py {} > o_{} 2>&1'); grep -h "time.*GB" o_sub* | sort | tail -3; grep -l Error o_sub-*; date -u; free -g | head -2
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import nbformat
nb=nbformat.read('entries/fouke-2025/reproduce_fouke_2025.ipynb',4)
print(nb.metadata)
for c in nb.cells[:6]+nb.cells[-4:]: print('---',c.cell_type,dict(c.metadata)); print(c.source[:1500])
print([c.metadata.get('tags') for c in nb.cells])
E
sed -n '60,330p' tools/entry.py
```

```
real	11m5.495s
user	37m23.220s
sys	0m52.874s
sub-13 time 175.2089033126831 GB 2.292352
sub-14 time 121.36685395240784 GB 2.282512
sub-15 time 120.35831141471863 GB 2.414672
Wed Dec 30 20:28:57 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           5           0           9          14
Shell cwd was reset to
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
--- markdown {}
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

[... 410 more lines not kept]
```

**Agent**

All the cached results are ready. Before writing the notebook's two figures I'll load the charting guidance.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/43e02b0649f761135c690f7d67ffc673/dataviz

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
. $TMPDIR/venv/bin/activate; cd $TMPDIR; cat > sd.py <<'E'
import pickle,numpy as np,sys; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S
from scipy import stats
O=[pickle.load(open(f'{s}.pkl','rb')) for s in S.SUBJECTS]
F=S.files()
for k in range(5):
    P=O if k==0 else [dict(o,**o['other'][k-1]) for o in O]
    T=S.roi_table(P,*S.ROI_VARIANTS['main']); print('seed',k)
    for j,c in enumerate(('SPID','SP','ID')): print(c,[round(float(stats.ttest_1samp(T[n]['beta'][:,j]-T[n]['beta'][:,3],0).pvalue),3) for n in S.ROIS],end=' ')
    print('F p',[round(float(S.rm_anova(T[n]['beta'])[3]),3) for n in S.ROIS]); print('assoc p',[round(float(stats.ttest_1samp(T[n]['assoc'],0).pvalue),4) for n in S.ROIS],'stim p',[round(float(stats.ttest_1samp(T[n]['z'][:,0].mean(1)-T[n]['z'][:,1].mean(1),0).pvalue),3) for n in S.ROIS])
    Q=S.sub_table(P,*S.SUB_VARIANTS['main'])
    for h in ('LH','RH'):
        for w in ('avg','z'):
            x=Q[h][w][:,:,0]-Q[h][w][:,:,1]; l=S.linear(x); print(h,w,len(x),'int p %.3f lin p %.3f slope %.3f npos %d ends %d'%(S.rm_anova(x)[3],l[2],l[0],(l[3]>0).sum(),(x[:,4]>x[:,0]).sum()),x.mean(0).round(3),Q[h][w][:,:,0].mean(0).round(3), Q[h]['n'].mean().round(1))
# clock
import pandas as pd
def reg(bl,plus,minus,n,sh):
    b=bl.copy(); b['onset']+=sh; b=b[(b.onset>=0)]; C,N=S.design(b,list(S.CONDITIONS),np.zeros((n,6)),n); return C@S.weights(plus,minus),N[:,6:]
sh=range(-24,25,2)
for key,pl,mi in (('visual',S.NAMES,[]),('PPA',S.SCENES,['objects','scrambled'])):
    R=[]
    for o in O:
        for r in (1,2):
            y=o['series'][('exp',r),key]; bl=S.blocks(S.read_events(F,o['sub'],'exp',r)); row=[]
            for s in sh:
                x,N=reg(bl,pl,mi,len(y),s); N=np.c_[N,np.ones(len(y))]; f=lambda v:v-N@np.linalg.lstsq(N,v,rcond=None)[0]; row.append(np.corrcoef(f(x),f(y))[0,1])
            R.append(row)
    R=np.array(R); print(key,dict(zip(sh,R.mean(0).round(2))),'best',[list(sh)[i] for i in R.argmax(1)],'r0',R[:,12].round(2))
E
time python sd.py
```

```
seed 0
SPID [0.01, 0.003, 0.095, 0.021, 0.008, 0.0] SP [0.076, 0.006, 0.007, 0.004, 0.022, 0.002] ID [0.027, 0.018, 0.095, 0.112, 0.042, 0.018] F p [0.032, 0.001, 0.001, 0.003, 0.003, 0.001]
assoc p [0.0079, 0.0204, 0.141, 0.0047, 0.0003, 0.0003] stim p [0.028, 0.311, 0.055, 0.003, 0.001, 0.019]
LH avg 15 int p 0.707 lin p 0.790 slope 0.012 npos 7 ends 8 [ 0.046 -0.095 -0.19  -0.211  0.165] [ 0.126 -0.079 -0.207 -0.057  0.415] 39.1
LH z 15 int p 0.156 lin p 0.012 slope 0.060 npos 13 ends 11 [-0.105 -0.072 -0.022  0.08   0.119] [-0.035  0.043  0.141  0.163  0.278] 39.1
RH avg 15 int p 0.146 lin p 0.308 slope -0.048 npos 6 ends 5 [ 0.355  0.076 -0.037  0.219  0.043] [ 0.18  -0.025 -0.067  0.269  0.35 ] 34.1
RH z 15 int p 0.309 lin p 0.168 slope 0.054 npos 11 ends 11 [-0.109 -0.067  0.041  0.052  0.099] [0.009 0.001 0.016 0.163 0.131] 34.1
seed 1
SPID [0.014, 0.003, 0.117, 0.021, 0.007, 0.0] SP [0.081, 0.004, 0.021, 0.005, 0.018, 0.002] ID [0.03, 0.013, 0.079, 0.097, 0.038, 0.018] F p [0.033, 0.001, 0.028, 0.003, 0.002, 0.001]
assoc p [0.005, 0.038, 0.2039, 0.0029, 0.0003, 0.0003] stim p [0.011, 0.305, 0.091, 0.003, 0.001, 0.018]
LH avg 15 int p 0.619 lin p 0.709 slope 0.017 npos 9 ends 8 [ 0.054 -0.155 -0.284 -0.168  0.145] [ 0.171 -0.168 -0.191 -0.094  0.382] 40.7
LH z 15 int p 0.157 lin p 0.026 slope 0.056 npos 12 ends 12 [-0.076 -0.076 -0.015  0.124  0.104] [-0.003  0.023  0.13   0.182  0.263] 40.7
RH avg 15 int p 0.099 lin p 0.187 slope -0.063 npos 5 ends 5 [ 0.398  0.099 -0.013  0.201  0.034] [ 0.204 -0.019 -0.065  0.195  0.34 ] 34.6
RH z 15 int p 0.232 lin p 0.143 slope 0.056 npos 10 ends 10 [-0.103 -0.074  0.019  0.021  0.13 ] [ 0.013 -0.002  0.006  0.119  0.138] 34.6
seed 2
SPID [0.014, 0.006, 0.16, 0.023, 0.006, 0.0] SP [0.084, 0.005, 0.026, 0.006, 0.017, 0.002] ID [0.035, 0.013, 0.118, 0.103, 0.041, 0.018] F p [0.036, 0.001, 0.038, 0.004, 0.003, 0.001]
assoc p [0.0113, 0.041, 0.2316, 0.0043, 0.0004, 0.0003] stim p [0.027, 0.232, 0.134, 0.003, 0.001, 0.016]
L
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/43e02b0649f761135c690f7d67ffc673/dataviz/references; grep -n -i "slot\|surface\|ink\|grid" $B/palette.md | head -40; sed -n 1,60p $B/marks-and-anatomy.md | cut -c1-220
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
35:  --surface-1:      #191919;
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
130:deliberately distinct from the categorical slots so a status color never
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'EOF'
"""Builds the notebook. python build.py [dev]"""
import nbformat as nbf, re, sys, yaml, os
R=''
claims={c['id']:c for c in yaml.safe_load(open(R+'claims/aminoff-2015.yaml'))['claims']}
exec(open(os.environ['TMPDIR']+'/texts.py').read())   # HEADER, RESULT, SUMMARY, BLOCKED
cells=[]
md=lambda s:cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n'))
    if tags: c.metadata['tags']=list(tags)
    cells.append(c)
def claim(i,note,src,*more):
    md(f"## {i}\n\n> {claims[i]['statement']}\n\n{note}")
    code(src,f'claim:{i}')
    for m in more: code(m,f'claim:{i}')
    md(RESULT[i])
md(HEADER)
code('''
import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS="1")
import multiprocessing as mp
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import scenes as S

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
F = S.files()
print(f"OpenNeuro {S.DATASET}, snapshot {S.TAG}: {len(F)} files")
print("Seeds of the registration:", S.seeds())
''')
LOAD='''
# Reads, realigns and models each participant; about 2 minutes each, four at a time. Nothing is written to disk but ANTs' transforms.
started = time.time()
atlases = {k: S.read_atlas(k) for k in S.ATLAS}
with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn"), max_tasks_per_child=1) as ex:
    P = list(ex.map(S.process, S.SUBJECTS, [F] * 15, [atlases] * 15))
print(f"{len(P)} participants in {(time.time() - started) / 60:.1f} min")
'''
DEV='''
import pickle
atlases = {k: S.read_atlas(k) for k in S.ATLAS}
P = [pickle.load(open(os.environ["TMPDIR"] + f"/{s}.pkl", "rb")) for s in S.SUBJECTS]
'''
code(DEV if len(sys.argv)>1 else LOAD)
code('''
# Checksums (git-annex key or git blob) of every file read
print(pd.Series({n: f["id"] for n, f in sorted(F.items()) if n.startswith("sub-") or n == "participants.tsv"}).to_string())
''')
md('## Data check\n\nCounts, units and timing against the description in the claims file and the paper.')
code('''
import io
people = pd.read_csv(io.StringIO(S.read_text(F, "participants.tsv")), sep="\\t")
print(f"participants.tsv: {len(people)} people, columns {list(people.columns)}, {(people.sex == 'F').sum()} female, "
      f"age {people.age.min()} to {people.age.max()}, mean {people.age.mean():.1f} (paper: 15, 12 female, 18 to 33, mean 24)")
rows = []
for o in P:
    ev = {r: S.read_events(F, o["sub"], *r) for r in o["nvol"]}
    b = {r: S.blocks(e) for r, e in ev.items()}
    x = pd.concat([b["exp", 1], b["exp", 2]])
    rows.append(dict(sub=o["sub"], vol_run1=o["nvol"]["exp", 1], vol_run2=o["nvol"]["exp", 2], vol_loc=o["nvol"]["loc", 1],
        blocks=f"{len(b['exp', 1])}+{len(b['exp', 2])}", conditions=x.kind.nunique(), block_s=f"{x.duration.min():.2f}-{x.duration.max():.2f}",
        gap_s=f"{(b['exp', 2].onset.values[1:] - b['exp', 2].onset.values[:-1] - 16).mean():.2f}", loc_blocks=b["loc", 1].kind.str[0].str.cat(),
        in_mask=int(o["mask"].sum()), signal=round(float(o["mean"][o["mask"]].mean())), loc_FWE_t=round(o["loc"]["fwe"][0.01], 2),
        loc_t_max=round(float(o["loc"]["t"].max()), 1), loc_FWHM_mm=o["loc"]["fwhm"].round(1).tolist(),
        r_T1_MNI=round(float(np.corrcoef(o["mni_t1"].ravel(), np.asarray(atlases["T1"].dataobj).ravel())[0, 1]), 2)))
print(pd.DataFrame(rows).to_string(index=False))
print("voxel size (mm):", {tuple(o["vox"].round(2).tolist()) for o in P}, " TR 2 s")
same = [n for n in F if n.endswith("bold.nii.gz")]
print("distinct checksums among", len(same), "functional files:", len({F[n]["id"] for n in same}))
print("whole blocks of each condition within the images of sub-01 run 1:", dict(zip(S.NAMES, P[0]["seen"][0].astype(int).tolist())))
''','sanity')
code('''
# Do the images share the clock of the events? Correlation of regional series with the events' predicted response, onsets shifted.
def predicted(bl, plus, minus, n, shift):
    b = bl.assign(onset=bl.onset + shift)
    C, N = S.design(b[b.onset >= 0], list(S.CONDITIONS), np.zeros((n, 6)), n)
    return C @ S.weights(plus, minus), np.c_[N[:, 6:], np.ones(n)]

shifts = list(range(-24, 25, 4))
for key, plus, minus in (("visual", S.NAMES, []), ("PPA", S.SCENES, ["objects", "scrambled"])):
    R = []
    for o in P:
        for r in (("exp", 1), ("exp", 2)):
            y, bl, row = o["series"][r, key], S.blocks(S.read_events(F, o["sub"], *r)), []
            for s in shifts:
                x, N = predicted(bl, plus, minus, len(y), s)
                clean = lambda v: v - N @ np.linalg.lstsq(N, v, rcond=None)[0]
                row.append(np.corrcoef(clean(x), clean(y))[0, 1])
            R.append(row)
    R = np.array(R)
    what = "all blocks against fixation" if key == "visual" else "scenes against objects and scrambled"
    print(f"{key} labels, {what}: mean r by shift of the onsets (s)")
    print("  ", {s: round(float(v), 2) for s, v in zip(shifts, R.mean(0))}, f"; r > 0 at no shift in {(R[:, shifts.index(0)] > 0).sum()} of {len(R)} runs")
''','sanity')
md(CHECKTEXT)
md('## Problems found in the data\n\nEach cell loads only what it needs.')
code('''
import gzip, hashlib, io, zlib, requests, nibabel as nib
import scenes as S
n = "sub-01/func/sub-01_task-picturemanualresponse_run-01_bold.nii.gz"
for tag in ("1.0.0", "5b4f3968a2fbf1001d88ad0b"):      # the two snapshots of the dataset
    f = S.files(tag)[n]
    raw = requests.get(f["urls"][0]).content
    d = zlib.decompressobj(31)
    data = d.decompress(raw)
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(data[:352]), check=False)
    x, y, z, t = h.get_data_shape()
    print(f"{tag}: {len(raw)} bytes (listed {f['size']}), md5 matches the archive's: {hashlib.md5(raw).hexdigest() in f['id']}; gzip stream complete: {d.eof}")
    print(f"   the header says {t} volumes; the file holds {(len(data) - 352) / (x * y * z * 2):.1f}")
''','finding-truncated-run')
code('''
import scenes as S
F = S.files()
e = S.read_events(F, "sub-06", "loc")
print("sub-06 localizer: rows in order of time:", e.onset.is_monotonic_increasing, "; negative durations:", int((e.duration < 0).sum()),
      "; durations over 2.1 s among picture rows:", int((e[e.block_kind != "fix"].duration > 2.1).sum()), "of", int((e.block_kind != "fix").sum()))
print(e.iloc[8:14][["onset", "duration", "block", "block_kind"]].to_string())
print("sorted by onset:", S.blocks(e)[["onset", "duration", "kind"]].round(1).values.tolist()[:4], "...", len(S.blocks(e)), "blocks")
bad = [(s, k, r) for s in S.SUBJECTS for k, r in (("exp", 1), ("exp", 2), ("loc", 1)) if not S.read_events(F, s, k, r).onset.is_monotonic_increasing]
print("events files not in order of time:", bad, "of 45")
print("same file in the earlier snapshot:", F[S.name("sub-06", "loc").replace("bold.nii.gz", "events.tsv")]["id"] ==
      S.files("5b4f3968a2fbf1001d88ad0b")[S.name("sub-06", "loc").replace("bold.nii.gz", "events.tsv")]["id"])
''','finding-events-order')
code('''
import re, collections
import scenes as S
F = S.files()
print(collections.Counter(re.sub(r"sub-\\d+", "sub-XX", n) for n in F if n.startswith("sub-")))
print("other files:", [n for n in F if "/" not in n])
print("columns of participants.tsv:", S.read_text(F, "participants.tsv").splitlines()[0].split("\\t"))
''','finding-missing-data')
code('''
import pandas as pd
import scenes as S
F = S.files()
e = pd.concat([S.read_events(F, s, "exp", r) for s in S.SUBJECTS for r in (1, 2)])
e = e[~e.block_kind.isin(["fix", "EndFix"])]
print("trials by colour of the fixation cross and response (1 = button press):")
print(pd.crosstab(e.fixation_kind, e.response).to_string())
print("codes of block_kind:", sorted(e.block_kind.unique()), "; columns:", list(e.columns))
print("files that describe the columns (*_events.json):", [n for n in F if n.endswith("events.json")], "; README:", "README" in F)
''','finding-event-codes')
code('''
import scenes as S
F = S.files()
for s, r in (("sub-01", ("exp", 1)), ("sub-01", ("exp", 2)), ("sub-01", ("loc", 1)), ("sub-02", ("exp", 1))):
    a, _, _ = S.read_nifti(F[S.name(s, *r)]["urls"][0])
    print(s, r, "slices", a.shape[2], "of which empty", int((~a[..., 0].any((0, 1))).sum()), "(paper: 31 slices)")
''','finding-empty-slices')
md('## Regions\n\n'+REGIONTEXT)
code('''
from concurrent.futures import ThreadPoolExecutor
seeded = [P] + [[dict(o, **o["other"][k]) for o in P] for k in range(4)]     # labels and MNI maps from the other four seeds
T = {v: S.roi_table(P, *a) for v, a in S.ROI_VARIANTS.items()}
U = {v: S.sub_table(P, *a) for v, a in S.SUB_VARIANTS.items()}
for k in range(1, 5):
    T[f"seed +{k}000"] = S.roi_table(seeded[k], *S.ROI_VARIANTS["main"])
    U[f"seed +{k}000"] = S.sub_table(seeded[k], *S.SUB_VARIANTS["main"])
print("Main rule: voxels per region and participant, and the threshold where it is looser than FWE p < .01")
main_rois = [S.rois(o) for o in P]
print(pd.DataFrame([{n: f"{r[n][0].sum()} {'' if r[n][1] == 'FWE .01' else r[n][1]}" for n in S.ROIS} for r in main_rois], index=S.SUBJECTS).to_string())
print("\\nParticipants with the region, by rule:")
print(pd.DataFrame({v: {n: len(t[n]["beta"]) for n in S.ROIS} for v, t in T.items()}).T.to_string())
print("\\nParticipants with all five PPA subregions, and mean voxels per subregion, anterior to posterior:")
for v, t in U.items():
    print(f"  {v:28s}", {h: (len(d["n"]), d["n"].mean(0).round(0).tolist() if len(d["n"]) else None) for h, d in t.items()})
''')
code('''
C3 = ["SPID", "SP", "ID"]
def p1(x):
    return stats.ttest_1samp(x, 0).pvalue if len(x) > 2 else np.nan

def diffs(t):        # participants x (SPID, SP, ID) minus NA, per region
    return {n: t[n]["beta"][:, :3] - t[n]["beta"][:, 3:] for n in S.ROIS}

def verdicts(judge, tables):
    """The criterion applied under every rule and seed."""
    rows = {v: judge(t) for v, t in tables.items()}
    print(pd.DataFrame({v: dict(outcome=r[0], **r[1]) for v, r in rows.items()}).T.to_string())
    print("\\nOutcome of the main rule:", rows["main"][0], "; under the five seeds:", [rows["main"][0]] + [rows[f"seed +{k}000"][0] for k in range(1, 5)])

def show(t):
    out = {}
    for n in S.ROIS:
        b, d = t[n]["beta"], diffs(t)[n]
        a = S.rm_anova(b)
        out[n] = dict(n=len(b), **{c: f"{m:.2f}" for c, m in zip(S.FOUR, b.mean(0))}, F=f"{a[0]:.2f} ({a[1]},{a[2]})", p=f"{a[3]:.4f}",
                      **{f"{c}-NA": f"{d[:, i].mean():+.2f} [{d[:, i].mean() - q:+.2f}, {d[:, i].mean() + q:+.2f}] p={p1(d[:, i]):.4f}"
                         for i, c in enumerate(C3) for q in [stats.t.ppf(.975, len(d) - 1) * stats.sem(d[:, i])]})
    print(pd.DataFrame(out).T.to_string())

print("Mean beta per condition (run mean = 100), ANOVA over the four conditions, and differences from NA with 95% intervals; main rule")
show(T["main"])
print("\\nThe same with FWE p < .01 for everyone, participants without the region left out")
show(T["FWE .01 only (O1 a)"])
print("\\nPer participant, SPID / SP / ID minus NA, main rule")
print(pd.DataFrame({n: [" ".join(f"{x:+.1f}" for x in r) for r in d] for n, d in diffs(T["main"]).items()}, index=S.SUBJECTS).to_string())

fig, ax = plt.subplots(figsize=(8, 3.2), facecolor=SURFACE)
ax.set_facecolor(SURFACE)
for i, (c, col) in enumerate(zip(C3, COLORS)):
    m = [diffs(T["main"])[n][:, i].mean() for n in S.ROIS]
    e = [stats.sem(diffs(T["main"])[n][:, i]) for n in S.ROIS]
    x = np.arange(6) + (i - 1) * 0.26
    ax.bar(x, m, 0.23, color=col, label=f"{c} - NA")
    ax.errorbar(x, m, e, fmt="none", ecolor=INK, lw=1)
ax.axhline(0, color=INK, lw=0.8)
ax.set_xticks(range(6), S.ROIS)
ax.set_ylabel("beta difference (SEM)")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.18))
plt.show()
'''.replace("fig, ax = plt",'SURFACE, INK, COLORS = "#fcfcfb", "#0b0b0b", ["#2a78d6", "#eb6834", "#1baf7a"]\nfig, ax = plt',1))
DEC=["LH PPA","RH RSC","LH OPA","RH OPA"]
claim('fig2b-association-main-effect','One-way repeated measures ANOVA per region (M5). '+READ,'''
def judge(t):
    p = {n: S.rm_anova(t[n]["beta"])[3] for n in S.ROIS}
    k = sum(p[n] < .05 for n in ("LH PPA", "RH RSC", "LH OPA", "RH OPA"))
    return "reproduced" if k == 4 else "partially reproduced" if k >= 2 else "not reproduced", {n: round(v, 4) for n, v in p.items()}

print("p of the main effect of Association")
verdicts(judge, T)
''')
claim('fig2b-sp-above-na','Paired t-test, two-sided (O5). '+READ,'''
def judge(t):
    d = {n: x[:, 1] for n, x in diffs(t).items()}
    k = sum(p1(x) < .05 and x.mean() > 0 for x in d.values())
    return "reproduced" if k == 6 else "partially reproduced" if k >= 3 else "not reproduced", {n: f"{x.mean():+.2f} p={p1(x):.4f}" for n, x in d.items()}

print("SP minus NA")
verdicts(judge, T)
''')
claim('fig2b-spid-above-na','Paired t-test, two-sided (O5). '+READ,'''
def judge(t):
    d = {n: x[:, 0] for n, x in diffs(t).items()}
    sig = {n: p1(x) < .05 and x.mean() > 0 for n, x in d.items()}
    k = sum(v for n, v in sig.items() if n != "LH RSC")
    return "reproduced" if k == 5 and not p1(d["LH RSC"]) < .05 else "partially reproduced" if k >= 3 else "not reproduced", {n: f"{x.mean():+.2f} p={p1(x):.4f}" for n, x in d.items()}

print("SPID minus NA")
verdicts(judge, T)
''')
claim('fig2b-id-not-above-na','Judged on the paired t-test with FWE p < .01 and raw betas; the other rules are variants.','''
def judge(t):
    d = {n: x[:, 2] for n, x in diffs(t).items()}
    sig, neg = any(p1(x) < .05 for x in d.values()), any(x.mean() <= 0 for x in d.values())
    return "not reproduced" if sig else "partially reproduced" if neg else "reproduced", {n: f"{x.mean():+.2f} p={p1(x):.4f}" for n, x in d.items()}

print("ID minus NA")
verdicts(judge, T)
print("\\nCriterion's own rule, FWE p < .01 for everyone:", judge(T["FWE .01 only (O1 a)"]))
''')
claim('fig2b-no-roi-prefers-na','Eighteen group means. '+READ,'''
def judge(t):
    d = {(n, c): x[:, i] for n, x in diffs(t).items() for i, c in enumerate(C3)}
    neg = [k for k, x in d.items() if x.mean() < 0]
    low = min(d, key=lambda k: d[k].mean())
    return "reproduced" if not neg else "partially reproduced" if all(p1(d[k]) >= .05 for k in neg) else "not reproduced", dict(differences=len(d), negative=len(neg), smallest=f"{low[0]} {low[1]} {d[low].mean():+.3f}")

verdicts(judge, T)
''')
claim('pattern-association-scene-correlation','Correlation over voxels of unthresholded t-values (M6). '+READ,'''
paper = {"LH PPA": (.17, .12), "RH PPA": (.15, .105), "LH RSC": (.08, .091), "RH RSC": (.15, .075), "LH OPA": (.23, .067), "RH OPA": (.16, .153)}
def judge(t):
    z = {n: t[n]["assoc"] for n in S.ROIS}
    r = [{n: np.tanh(x).mean() for n, x in z.items()}, {n: np.tanh(x.mean()) for n, x in z.items()}]      # readings (a) and (b) of the mean
    within = max(sum(abs(m[n] - paper[n][0]) <= paper[n][1] for n in S.ROIS) for m in r)
    k = sum(p1(x) < .05 and x.mean() > 0 for n, x in z.items() if n != "LH RSC")
    return "reproduced" if k == 5 and within == 6 else "partially reproduced" if k >= 3 else "not reproduced", dict({n: f"{r[0][n]:.3f} p={p1(x):.4f}" for n, x in z.items()}, within=within)

print("mean r of the association pattern with the scene pattern; p of the t-test on Fisher z; regions within the tolerance")
verdicts(judge, T)
t = T["main"]
print("\\nmain rule:", {n: dict(r_a=round(float(np.tanh(t[n]["assoc"]).mean()), 3), r_b=round(float(np.tanh(t[n]["assoc"].mean())), 3),
      t=round(float(stats.ttest_1samp(t[n]["assoc"], 0).statistic), 2), paper=paper[n][0], positive=f"{(t[n]['assoc'] > 0).sum()}/{len(t[n]['assoc'])}") for n in S.ROIS})
''')
claim('pattern-scenes-over-objects','The effect of stimulus type in the 2 x 3 ANOVA equals a paired test of the means over the three associations. '+READ,'''
def judge(t):
    d = {n: t[n]["z"][:, 0].mean(1) - t[n]["z"][:, 1].mean(1) for n in S.ROIS}
    lim = {n: .0555 if n == "LH PPA" else .05 for n in S.ROIS}
    sig = {n: p1(x) < lim[n] and x.mean() > 0 for n, x in d.items()}
    k = sum(sig[n] for n in ("LH PPA", "RH PPA", "RH RSC", "RH OPA"))
    return "reproduced" if k == 4 and not p1(d["LH RSC"]) < .05 else "partially reproduced" if k >= 2 else "not reproduced", {n: f"{x.mean():+.2f} p={p1(x):.4f}" for n, x in d.items()}

print("mean Fisher z with scenes minus with objects")
verdicts(judge, T)
t = T["main"]
print("\\nmain rule, mean z over associations:", {n: dict(scenes=round(float(t[n]["z"][:, 0].mean()), 2), objects=round(float(t[n]["z"][:, 1].mean()), 2),
      p_objects=round(float(p1(t[n]["z"][:, 1].mean(1))), 3), F=round(float(stats.ttest_1samp(t[n]["z"][:, 0].mean(1) - t[n]["z"][:, 1].mean(1), 0).statistic ** 2), 2)) for n in S.ROIS})
''')
md('## Subregions of the PPA\n\n'+SUBTEXT)
code('''
def d5(t, h, k):     # participants x sections (anterior to posterior), SP minus ID; k "avg" betas, "z" correlations with scenes
    x = t[h][k]
    return x[:, :, 0] - x[:, :, 1] if len(x) > 2 else None

def tests(t, h, k):
    d = d5(t, h, k)
    if d is None:
        return None
    a, l = S.rm_anova(d), S.linear(d)
    return dict(n=len(d), F=a[0], df=a[2], p=a[3], slope=l[0], F_linear=l[1], p_linear=l[2], up=int((l[3] > 0).sum()), ends=int((d[:, 4] > d[:, 0]).sum()))

fmt = lambda r: {k: round(float(v), 4) for k, v in r.items()}
SEC = ["1 anterior", "2", "3", "4", "5 posterior"]
for h in ("LH", "RH"):
    for k, what in (("avg", "beta difference from NA"), ("z", "Fisher z with scenes against objects and scrambled")):
        x = U["main"][h][k]
        print(h, what)
        print(pd.DataFrame({"SP": x[:, :, 0].mean(0), "SEM SP": stats.sem(x[:, :, 0]), "ID": x[:, :, 1].mean(0), "SEM ID": stats.sem(x[:, :, 1]), "SP - ID": d5(U["main"], h, k).mean(0)}, index=SEC).T.round(3).to_string())
fig, axes = plt.subplots(1, 2, figsize=(8, 3), sharey=True, facecolor=SURFACE)
for ax, h in zip(axes, ("LH", "RH")):
    x = U["main"][h]["z"]
    for i, (lab, col) in enumerate((("SP", COLORS[1]), ("ID", COLORS[2]))):
        ax.errorbar(range(5), x[:, :, i].mean(0), stats.sem(x[:, :, i]), color=col, lw=2, marker="o", ms=7, label=f"{lab} - NA")
    ax.set(title=f"{h} PPA", xticks=range(5), xticklabels=["1 ant.", "2", "3", "4", "5 post."], facecolor=SURFACE)
    ax.axhline(0, color=INK, lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Fisher z with scenes (SEM)")
axes[0].legend(frameon=False)
plt.show()
''')
claim('lh-ppa-average-gradient','Interaction and linear contrast of SP minus NA against ID minus NA over the five sections. '+READ2,'''
def judge_gradient(h, k):
    def judge(t):
        r = tests(t, h, k)
        if r is None:
            return "no participants", {}
        a, b = r["p"] < .05 and r["slope"] > 0, r["p_linear"] < .05 and r["slope"] > 0
        return "reproduced" if a and b else "partially reproduced" if a or b else "not reproduced", fmt(r)
    return judge

verdicts(judge_gradient("LH", "avg"), U)
''')
ABS='''
def judge(t):
    r = tests(t, "RH", "%s")
    return ("no participants", {}) if r is None else ("reproduced" if r["%s"] >= .05 else "not reproduced", fmt(r))

verdicts(judge, U)
'''
claim('rh-ppa-average-no-gradient','A claim of absence, on the same test in the right PPA. '+READ2,ABS%('avg','p'))
claim('fig3a-lh-pattern-gradient','The same ANOVA on the correlations with scenes against objects and scrambled. '+READ2,'''
verdicts(judge_gradient("LH", "z"), U)
''')
claim('s1fig-rh-pattern-no-interaction','A claim of absence; the linear trend decides, as the paper reports F(1,14). '+READ2,ABS%('z','p_linear'))
claim('s1fig-rh-spatial-gradient','Group means of the SP correlation; no test in the paper. '+READ2,'''
def judge(t):
    x = t["RH"]["z"]
    if len(x) < 3:
        return "no participants", {}
    m, l = x[:, :, 0].mean(0), S.linear(x[:, :, 0])
    full = m.argmax() == 4 and (np.diff(m) > 0).all()
    return "reproduced" if full else "partially reproduced" if m[4] > m[0] and l[0] > 0 else "not reproduced", dict(zip(SEC, m.round(3)), slope=round(l[0], 4), p_linear=round(l[2], 4))

verdicts(judge, U)
''')
claim('fig3b-cumulative-extent','Correlations over sections added from either end. '+READ2,'''
def judge(t):
    c = t["LH"]["cum"]
    if len(c) < 3:
        return "no participants", {}
    b = (c[..., 0] - c[..., 1]).mean(0)       # [from anterior, from posterior] x number of sections
    ant, post, whole = b[0], b[1], b[0, 4]
    signs = post[0] > 0 and ant[0] < 0
    ext = [post[0] == post.max(), ant[0] == ant.min()]
    small = abs(whole) < min(abs(post[0]), abs(ant[0]))
    out = "reproduced" if signs and all(ext) and small else "partially reproduced" if signs and any(ext) else "not reproduced"
    return out, dict(from_posterior=post.round(3).tolist(), from_anterior=ant.round(3).tolist())

print("SP minus ID, group mean, for 1 to 5 sections")
verdicts(judge, U)
''')
claim('fig3a-gradient-within-halves','Readings (a) two and two sections, (b) three and three. '+READ2,'''
def judge(t):
    d = d5(t, "LH", "z")
    if d is None:
        return "no participants", {}
    m = d.mean(0)
    got = {k: (bool(m[5 - k:].argmax() == k - 1 and m[4] > 0), bool(m[:k].argmin() == 0 and m[0] < 0)) for k in (2, 3)}
    best = max(sum(v) for v in got.values())
    return ["not reproduced", "partially reproduced", "reproduced"][best], dict(SP_minus_ID=m.round(3).tolist(), a_post_ant=got[2], b_post_ant=got[3])

verdicts(judge, U)
''')
claim('gradient-individual-participants','Readings (a) sign of the linear trend, (b) most posterior against most anterior section. '+READ2,'''
def judge(t):
    r = tests(t, "LH", "z")
    if r is None:
        return "no participants", {}
    p = [stats.binomtest(k, r["n"], .5, alternative="greater").pvalue for k in (r["up"], r["ends"])]
    return "reproduced" if min(p) < .05 else "not reproduced", dict(n=r["n"], a_trend=r["up"], p_a=round(p[0], 4), b_ends=r["ends"], p_b=round(p[1], 4))

verdicts(judge, U)
print("\\nper participant, trend per section (z):", dict(zip(U["main"]["LH"]["sub"].tolist(), S.linear(d5(U["main"], "LH", "z"))[3].round(3).tolist())))
''')
claim('ppa-subregion-voxel-counts','Readings (a) functional voxels of 2 x 2 x 3 mm, (b) a 2 mm grid, 1.5 times as many. '+READ2,'''
def judge(t):
    if min(len(t[h]["n"]) for h in ("LH", "RH")) < 3:
        return "no participants", {}
    mean = [t[h]["n"].mean() for h in ("LH", "RH")]
    near = any(abs(mean[0] * g - 127) <= 12.7 and abs(mean[1] * g - 141) <= 14.1 for g in (1, 1.5))
    p = [S.rm_anova(t[h]["n"])[3] for h in ("LH", "RH")]
    mid = [t[h]["n"].mean(0)[1:4].min() > t[h]["n"].mean(0)[[0, 4]].max() for h in ("LH", "RH")]
    test = max(p) < .05 and all(mid)
    ends = [stats.ttest_rel(t[h]["n"][:, 0], t[h]["n"][:, 4]).pvalue for h in ("LH", "RH")]
    return "reproduced" if near and test else "partially reproduced" if near or test else "not reproduced", dict(
        LH=round(mean[0], 1), RH=round(mean[1], 1), LH_2mm=round(1.5 * mean[0], 1), RH_2mm=round(1.5 * mean[1], 1), p_LH=round(p[0], 5), p_RH=round(p[1], 5), middle_larger=mid, p_ends=np.round(ends, 3).tolist())

verdicts(judge, U)
''')
md('## Group maps\n\n'+MAPTEXT)
code('''
tpl = atlases["T1"]
brain = np.asarray(atlases["brain"].dataobj) > 0
atl = {k: S.near(S.to_template(atlases[k], tpl), (2, 2, 2)) for k in ("HO", "FS")}
SIX = {f"{h} {r}": ("HO", S.REGIONS["HO"][r][i]) for r in ("PPA", "RSC", "OPA") for i, h in enumerate(("LH", "RH"))}

def maps(Q, key="mni", extra=0):
    mask = np.all([o["mni_mask"] for o in Q], 0) & brain
    return mask, {c: S.group([S.smooth(o[key][c], extra, 2) if extra else o[key][c] for o in Q], mask) for c in ("SPID-NA", "scenes-objscr")}

def significant(g, mask, kind, unc=None):
    """Masks of the SPID and scene maps; unc: an uncorrected p for the SPID map in place of FDR."""
    s = S.group_threshold(*g["SPID-NA"], mask, kind) if unc is None else ((g["SPID-NA"][0] > stats.t.isf(unc, g["SPID-NA"][1])) & mask, stats.t.isf(unc, g["SPID-NA"][1]))
    return s, S.group_threshold(*g["scenes-objscr"], mask, kind)

M = {}
base = maps(P)
for kind in ("voxel", "peak"):
    M[f"{kind} FDR"] = significant(base[1], base[0], kind)
for k in range(1, 5):
    m, g = maps(seeded[k])
    M[f"voxel FDR, seed +{k}000"] = significant(g, m, "voxel")
    M[f"peak FDR, seed +{k}000"] = significant(g, m, "peak")
for lab, (m, g) in {"ordinary LS": maps(P, "mni_ols"), "without sub-01": maps(P[1:]), "6 mm smoothing": maps(P, extra=np.sqrt(20)), "8 mm smoothing": maps(P, extra=np.sqrt(48))}.items():
    M[f"voxel FDR, {lab}"] = significant(g, m, "voxel")
M["SPID p < .001 uncorrected"] = significant(base[1], base[0], "voxel", .001)

def count(names):
    """SPID / scenes / both, in voxels of 2 mm."""
    out = {}
    for lab, ((s, _), (c, _)) in M.items():
        out[lab] = {n: "{}/{}/{}".format(*(int((np.isin(atl[a], l) & x).sum()) for x in (s, c, s & c))) for n, (a, l) in names.items()}
    return pd.DataFrame(out).T

p = stats.t.sf(base[1]["SPID-NA"][0][base[0]], 14)
print(f"search volume {base[0].sum()} voxels; SPID against NA: largest t {base[1]['SPID-NA'][0].max():.1f}; {100 * (p < .001).mean():.2f}% of voxels at p < .001 (0.10% by chance), {100 * (p < .05).mean():.1f}% at p < .05")
print("\\nThresholds (t) and significant voxels of 2 mm")
print(pd.DataFrame({lab: dict(t_SPID=round(float(s[1]), 2), n_SPID=int(s[0].sum()), t_scenes=round(float(c[1]), 2), n_scenes=int(c[0].sum()), both=int((s[0] & c[0]).sum())) for lab, (s, c) in M.items()}).T.to_string())
''')
OV='''
names = %s
print("voxels significant for SPID / for scenes / for both")
print(count(names).to_string())
need = %s
hits = {lab: sum(bool((np.isin(atl[a], l) & s[0] & c[0]).any()) for n, (a, l) in names.items() if n in need) for lab, (s, c) in M.items()}
print("\\nregions of", len(need), "with overlap:", hits)
'''
claim('fig2a-overlap-scene-regions','Overlap of the two maps in the regions of M4. '+READ3,OV%('SIX','[n for n in SIX if n != "LH RSC"]'))
claim('fig2a-overlap-other-regions','Harvard-Oxford labels; the cerebellum is FreeSurfer\'s. '+READ3,OV%('{k: S.NAMED[k] for k in ("fusiform gyrus", "inferior temporal gyrus", "calcarine sulcus", "cerebellum")}','list(names)'))
claim('scenes-more-extensive','Significant voxels in each map, under both readings of the FDR (O3).','''
for lab, (s, c) in M.items():
    print(f"{lab:32s} scenes {int(c[0].sum()):6d}  SPID {int(s[0].sum()):6d}  scenes larger: {bool(c[0].sum() > s[0].sum())}")
''')
claim('spid-unique-regions','Readings (a) voxels for SPID and not scenes lie in the region, (b) the region has none for scenes. '+READ3,'''
names = {k: S.NAMED[k] for k in ("lateral prefrontal", "lateral occipital", "insula", "dorsal anterior cingulate", "right superior parietal")}
print("voxels significant for SPID / for scenes / for both")
print(count(names).to_string())
for lab, (s, c) in M.items():
    inside = {n: np.isin(atl[a], l) for n, (a, l) in names.items()}
    a = sum(bool((m & s[0] & ~c[0]).any()) for m in inside.values())
    b = sum(bool((m & s[0]).any() and not (m & c[0]).any()) for m in inside.values())
    print(f"{lab:32s} regions of 5 that meet reading (a): {a}, (b): {b}")
''')
claim('tables2-missed-trials-runs-1-2','A change of colour is a trial whose cross is `green` in the events files (see `finding-event-codes`). Readings (a) a press before the next change or the end of the block, (b) a press within the 2 s trial.','''
rows = []
for s in S.SUBJECTS:
    for r in (1, 2):
        e = S.read_events(F, s, "exp", r).sort_values("onset").reset_index(drop=True)
        block = (e.block_kind != e.block_kind.shift()).cumsum()
        press = pd.to_numeric(e.response, errors="coerce") == 1
        change = e.index[(e.fixation_kind == "green") & ~e.block_kind.isin(["fix", "EndFix"])]
        a = 0
        for i in change:
            last = block.index[block == block[i]].max()
            nxt = [j for j in change if i < j <= last]
            a += not press.loc[i:(nxt[0] - 1 if nxt else last)].any()
        rows.append(dict(sub=s, run=r, changes=len(change), missed_a=int(a), missed_b=int((~press[change]).sum())))
m = pd.DataFrame(rows)
print(m.pivot(index="sub", columns="run", values=["changes", "missed_a", "missed_b"]).to_string())
print(m.groupby("run")[["missed_a", "missed_b"]].agg(["mean", "std", "min", "max"]).round(3).to_string())
print("Table S2: run 1 mean 0.66, SD 1.11, range 0 to 3; run 2 mean 0.866, SD 1.12, range 0 to 3")
''')
claim('tables3-movement-runs','Realignment parameters against the first image of run 1. Readings (a) largest absolute displacement in the run, (b) range from the start of run 1 to the end of the run. `sub-01` run 1 is measured over its 132 readable images.','''
def movement(o, r, reading, rotation):
    f = lambda q: o["params"]["exp", q][:, 3:] * 180 / np.pi if rotation else o["params"]["exp", q][:, :3]
    return np.abs(f(r)).max() if reading == "a" else np.ptp(np.concatenate([f(q) for q in range(1, r + 1)]), 0).max()

target = {(1, 0): (.58, .07), (1, 1): (.51, .072), (2, 0): (.92, .065), (2, 1): (.89, .106)}
for reading in "ab":
    for lab, Q in (("all 15", P), ("without sub-01", P[1:])):
        out = {}
        for (r, rot), (v, tol) in target.items():
            x = [movement(o, r, reading, rot) for o in Q]
            out[f"run {r} {'rotation (deg)' if rot else 'translation (mm)'}"] = dict(mean=round(np.mean(x), 3), sd=round(np.std(x, ddof=1), 2), min=round(min(x), 2), max=round(max(x), 2), paper=v, tolerance=tol, within=bool(abs(np.mean(x) - v) <= tol))
        print(f"reading ({reading}), {lab}")
        print(pd.DataFrame(out).T.to_string())
''')
md(BLOCKED)
md(SUMMARY)
nb=nbf.v4.new_notebook(cells=cells); nb.metadata['kernelspec']={'display_name':'Python 3','language':'python','name':'python3'}
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.write(nb,R+'entries/aminoff-2015/reproduce_aminoff_2015.ipynb' if len(sys.argv)==1 else os.environ['TMPDIR']+'/dev/dev.ipynb')
EOF
cat > $TMPDIR/texts.py <<'EOF'
import collections
HEADER=CHECKTEXT=REGIONTEXT=READ=SUBTEXT=READ2=MAPTEXT=READ3=BLOCKED=SUMMARY='x'
RESULT=collections.defaultdict(lambda:'x')
EOF
cd $TMPDIR; . venv/bin/activate; uv pip install -q nbconvert; mkdir -p dev; ln -sf ~/work/encore-registry/encore-registry/entries/aminoff-2015/scenes.py dev/; python build.py dev && cd dev && time jupyter nbconvert --to notebook --execute --allow-errors dev.ipynb --output out.ipynb 2>&1 | tail -2
python - <<'E'
import nbformat
nb=nbformat.read('out.ipynb',4)
for c in nb.cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags'))
        for o in c.outputs:
            print(o.get('text') or ('ERR '+o.ename+o.evalue+'\n'.join(o.traceback)[-1200:] if o.output_type=='error' else '[fig]'))
E
```

```
<persisted-output>
Output too large (72.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f/tool-results/bi33sxg2p.txt

Preview (first 2KB):
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 215731 bytes to out.ipynb

real	1m17.413s
user	0m30.727s
sys	0m2.698s
##### None
OpenNeuro ds000149, snapshot 1.0.0: 114 files
Seeds of the registration: [1726667864, 1726668864, 1726669864, 1726670864, 1726671864]

##### None
##### None
participants.tsv                                                             69b7b9192ceb8b105f48c691c1669766b6f33820
sub-01/anat/sub-01_T1w.nii.gz                                       MD5E-s10289170--14baeb3f5d90f891ad4984c928dc92...
sub-01/func/sub-01_task-picturemanualresponse_run-01_bold.nii.gz    MD5E-s56819712--29d2a574ea7d93150a080396032858...
sub-01/func/sub-01_task-picturemanualresponse_run-01_events.tsv              b344f555d2a69f3ab6b9e4bfb13be7c35aa4ae07
[... 11 more lines not kept]
```

**Agent**

Checksums are truncated in that printout, which I'll fix. Reading the results in parts:

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4); a,b=int(sys.argv[2]),int(sys.argv[3]); n=0
for c in nb.cells:
    if c.cell_type=='code':
        n+=1
        if a<=n<=b:
            print('#####',n,c.metadata.get('tags'))
            for o in c.outputs: print((o.get('text') or ('ERR '+o.ename+' '+o.evalue+'\n'.join(o.traceback)[-1500:] if o.output_type=='error' else '[fig]')).replace('reproduced','repr'))
E
cd $TMPDIR/dev; . ../venv/bin/activate; python ../dump.py out.ipynb 4 16
```

```
##### 4 ['sanity']
participants.tsv: 15 people, columns ['participant_id', 'sex', 'age'], 12 female, age 18 to 33, mean 24.3 (paper: 15, 12 female, 18 to 33, mean 24)

   sub  vol_run1  vol_run2  vol_loc blocks  conditions     block_s gap_s   loc_blocks  in_mask  signal  loc_FWE_t  loc_t_max     loc_FWHM_mm  r_T1_MNI
sub-01       132       224      152  18+18           9 15.57-16.00  8.00 SOSOSOSOSOSO    95461    1836       5.45        9.6 [8.5, 8.4, 8.5]      0.88
sub-02       224       224      152  18+18           9 15.63-15.99  8.00 OSOSOSOSOSOS   109801     690       5.50        7.0 [8.4, 8.4, 7.7]      0.84
sub-03       224       224      152  18+18           9 15.62-15.99  8.00 SOSOSOSOSOSO    92605     583       5.46        8.4 [8.3, 8.4, 7.6]      0.90
sub-04       224       224      152  18+18           9 15.94-16.00  8.00 OSOSOSOSOSOS    88243     581       5.45       10.4 [8.2, 8.3, 8.0]      0.86
sub-05       224       224      152  18+18           9 15.96-15.99  8.00 SOSOSOSOSOSO    96624     578       5.45        8.2 [8.8, 8.8, 8.1]      0.85
sub-06       224       224      152  18+18           9 15.74-15.99  8.00 OSOSOSOSOSOS    91945     566       5.45        6.2 [8.5, 8.6, 8.0]      0.90
sub-07       224       224      152  18+18           9 15.95-16.00  8.00 SOSOSOSOSOSO    99223     743       5.43       13.5 [9.0, 9.0, 8.4]      0.81
sub-08       224       224      152  18+18           9 15.95-16.00  8.00 SOSOSOSOSOSO    96904     598       5.47       13.1 [8.5, 8.5, 7.1]      0.87
sub-09       224       224      152  18+18           9 15.95-16.01  8.00 SOSOSOSOSOSO    99152     599       5.45       12.8 [8.8, 8.9, 8.2]      0.85
sub-10       224       224      152  18+18           9 15.95-16.00  8.00 OSOSOSOSOSOS   103985     641       5.49        7.8 [8.1, 8.1, 8.1]      0.82
sub-11       224       224      152  18+18           9 15.95-16.00  8.00 OSOSOSOSOSOS    89369     620       5.43       10.3 [8.7, 8.7, 8.2]      0.89
sub-12       224    
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; . ../venv/bin/activate; python ../dump.py out.ipynb 17 23 | cut -c1-420
```

```
##### 17 ['claim:fig2b-no-roi-prefers-na']
                          outcome differences negative            smallest
main                   repr          18        0    LH RSC ID +0.179
FWE .01 only (O1 a)    repr          18        0    LH RSC ID +0.083
peak cluster (O2 b)    repr          18        0    RH RSC ID +0.189
FWE .01, cluster       repr          18        0    RH RSC ID +0.168
percent signal (O4 b)  repr          18        0    LH RSC ID +0.098
p < .001 for all       repr          18        0    LH RSC ID +0.081
FreeSurfer labels      repr          18        0  LH RSC SPID +0.069
ordinary LS            repr          18        0    LH RSC ID +0.163
without sub-01         repr          18        0    RH RSC ID +0.127
seed +1000             repr          18        0    RH RSC ID +0.189
seed +2000             repr          18        0    RH RSC ID +0.193
seed +3000             repr          18        0    RH RSC ID +0.187
seed +4000             repr          18        0    RH RSC ID +0.185

Outcome of the main rule: repr ; under the five seeds: ['repr', 'repr', 'repr', 'repr', 'repr']

##### 18 ['claim:pattern-association-scene-correlation']
mean r of the association pattern with the scene pattern; p of the t-test on Fisher z; regions within the tolerance
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; . ../venv/bin/activate; python ../dump.py out.ipynb 24 40 | cut -c1-330
```

```
##### 24 ['claim:s1fig-rh-pattern-no-interaction']
                                  outcome     n       F    df       p   slope F_linear p_linear    up  ends
main                           repr  15.0  1.2293  56.0  0.3089  0.0536    2.119   0.1675  11.0  11.0
FWE .01 only (O1 a)       no participants   NaN     NaN   NaN     NaN     NaN      NaN      NaN   NaN   NaN
one threshold per side         repr  15.0  0.8352  56.0  0.5086  0.0293    0.919    0.354  10.0   9.0
p < .05 for all                repr  10.0  0.8407  36.0  0.5085  0.0466   1.2666   0.2895   7.0   7.0
5 voxels enough                repr  15.0   0.896  56.0  0.4726  0.0549   2.0177   0.1774  12.0  11.0
contiguous 5th (O8 a)          repr  15.0  0.8971  56.0  0.4719  0.0381   1.5069   0.2398  10.0   9.0
scenes > baseline (O6 b)   not repr   6.0  2.7124  20.0  0.0592  0.1363  10.5227   0.0229   6.0   6.0
percent signal (O4 b)          repr  15.0  1.2293  56.0  0.3089  0.0536    2.119   0.1675  11.0  11.0
FreeSurfer labels (O7)         repr   9.0  0.6262  32.0  0.6473 -0.0015   0.0012   0.9732   4.0   5.0
ordinary LS                    repr  15.0  1.1182  56.0  0.3572  0.0504   2.0029   0.1789  11.0  12.0
without sub-01                 repr  14.0  1.3922  52.0  0.2495  0.0547   1.9108   0.1902  10.0  11.0
seed +1000                     repr  15.0  1.4423  56.0  0.2322  0.0561   2.4029   0.1434  10.0  10.0
seed +2000                     repr  15.0    1.42  56.0  0.2393  0.0569   2.8367   0.1143  11.0   9.0
seed +3000                     repr  15.0  1.9798  56.0  0.1101  0.0619   3.0162   0.1044  12.0  11.0
seed +4000                     repr  15.0  2.1312  56.0  0.0889   0.065   3.2833   0.0915  11.0  11.0

Outcome of the main rule: repr ; under the five seeds: ['repr', 'repr', 'repr', 'repr', 'repr']

[... 273 more lines not kept]
```

**Agent**

The draft notebook ran without errors, and the outcomes under each rule and seed are clear. I'm checking the figures and palette values, then writing the text from these numbers.

**Agent calls Bash**

```bash
sed -n '14,32p;50,66p' /tmp/claude-1001/bundled-skills/2.1.354/43e02b0649f761135c690f7d67ffc673/dataviz/references/palette.md; cd $TMPDIR/dev; . ../venv/bin/activate; python - <<'E'
import nbformat,base64
i=0
for c in nbformat.read('out.ipynb',4).cells:
    for o in c.get('outputs',[]):
        d=o.get('data',{}).get('image/png')
        if d: open(f'f{i}.png','wb').write(base64.b64decode(d)); i+=1
from PIL import Image
a=[Image.open(f'f{k}.png') for k in range(i)]; W=max(x.width for x in a); im=Image.new('RGB',(W,sum(x.height for x in a)),'white'); y=0
for x in a: im.paste(x,(0,y)); y+=x.height
im.save('f.png')
E
python ../dump.py out.ipynb 18 18 | tail -3 | cut -c300-700; python ../dump.py out.ipynb 19 19 | tail -3 | cut -c300-600; python ../dump.py out.ipynb 31 32 | grep "regions of"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/f.png"
}
```

````
```css
.viz-root {
  color-scheme: light;
  --surface-1:      #ffffff;   /* chart surface */
  --text-primary:   #191919;
  --text-secondary: #666666;
  --series-1:       #257de0;   /* categorical slot 1 */
  /* ...only the roles this chart uses */
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-1:      #191919;
    --text-primary:   #efefef;
    --text-secondary: #9c9c9c;
    --series-1:       #338ced;
  }
}
dark surface, not a separate palette:

[... 25 more lines not kept]
````

Result: no output.

**Agent**

The figures are clear. I'll switch them to the validated palette, then write the text, entry files and attempt record.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/"#fcfcfb", "#0b0b0b", \["#2a78d6", "#eb6834", "#1baf7a"\]/"#ffffff", "#191919", ["#257de0", "#f47230", "#00b894"]/; s/if n.startswith("sub-") or n == "participants.tsv"}).to_string())/if n.startswith("sub-") or n == "participants.tsv"}).to_string())/' build.py
sed -i 's/"display.max_rows", 200)/"display.max_rows", 200, "display.max_colwidth", None)/' build.py
cat > out.py <<'EOF'
# claim -> (outcome, assumed, seed_sensitive)
R,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
OUT={
'behav-association-learning':(B,),'fig2a-overlap-scene-regions':(N,),'fig2a-overlap-other-regions':(N,),'scenes-more-extensive':(R,),'spid-unique-regions':(N,),
'fig2b-association-main-effect':(R,1),'fig2b-sp-above-na':(P,1),'fig2b-spid-above-na':(R,1),'fig2b-id-not-above-na':(N,),'fig2b-no-roi-prefers-na':(R,),
'rsc-learning-correlation':(B,),'opa-learning-negative-correlation':(B,),'rh-ppa-learning-one-participant':(B,),'group-effect-rsc-opa':(B,),'fig2b-above-chance-group':(B,),
'pattern-association-scene-correlation':(R,1),'pattern-scenes-over-objects':(P,),'lh-ppa-average-gradient':(N,1),'rh-ppa-average-no-gradient':(R,1),'fig3a-lh-pattern-gradient':(P,1),
's1fig-rh-pattern-no-interaction':(R,1),'s1fig-rh-spatial-gradient':(P,1),'fig3b-cumulative-extent':(R,1,1),'fig3a-gradient-within-halves':(R,1,1),'gradient-individual-participants':(R,1),
'ppa-subregion-voxel-counts':(N,1),'tables2-missed-trials-runs-1-2':(P,),'tables3-movement-runs':(P,),'figs2-adaptation-decrease':(B,),'figs2-adaptation-lh-opa':(B,)}
word=lambda i:OUT[i][0].replace('_',' ')+(': data missing' if OUT[i][0]==B else '')+(', on an assumption' if len(OUT[i])>1 else '')+(', seed sensitive' if len(OUT[i])>2 else '')
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
EOF
cat > texts.py <<'EOF'
exec(open(os.environ['TMPDIR']+'/out.py').read())
TABLE='| Claim | Outcome |\n|---|---|\n'+'\n'.join(f'| {i} | {word(i)} |' for i in claims)
HEADER='''# Reproducing Aminoff & Tarr (2015) from OpenNeuro ds000149

Paper: Aminoff EM, Tarr MJ (2015). Associative Processing Is Inherent in Scene Perception. *PLOS ONE*.
[doi:10.1371/journal.pone.0128840](https://doi.org/10.1371/journal.pone.0128840). The claims file was written from the
version of record in PubMed Central (PMC4467091) and its S1 Supporting Methods.

Dataset: [OPENNEURO:ds000149](https://openneuro.org/datasets/ds000149/versions/1.0.0), snapshot 1.0.0,
[doi:10.18112/openneuro.ds000149.v1.0.0](https://doi.org/10.18112/openneuro.ds000149.v1.0.0). The paper cites no version. This is
the most recent snapshot, and the only one with a version number; the one before it (5b4f3968a2fbf1001d88ad0b, 2018) has the same
files for the two problems checked in both below. The checksum of every file read is printed below.

It holds, for the 15 participants analysed in the paper, a T1 image, experimental runs 1 and 2, the scene localizer, and events. It
does not hold runs 3 to 6 or the tests of learning.

Outside input: a brain template and two sets of anatomical labels in MNI space (TemplateFlow, MNI152NLin2009cAsym: Harvard-Oxford
and FreeSurfer labels), read at pinned object versions. They only name regions. The paper names no atlas.

| Claim | Status |
|---|---|
'''+'\n'.join(f"| {i} | {'blocked: data missing' if OUT[i][0]==B else 'tested in part: runs 1 and 2 only' if i.startswith('table') else 'tested'} |" for i in claims)+'''

M1 to M7 (methods) and O1 to O8 (details the paper leaves open) are defined in the header of `claims/aminoff-2015.yaml`. SPM8,
MarsBaR and the rWLS toolbox need Matlab, so `scenes.py` writes out their steps in Python and says where each parameter comes from.'''
CHECKTEXT='''The 15 participants, 12 female and 18 to 33 years old, match the paper. Every experimental run has 18 blocks of about 16 s in nine
conditions, and every localizer 12 blocks. The fixation between blocks lasts 8.00 s, where the paper prints 10 s; with 8 s a run fills
its 224 volumes exactly. All functional files are different files. The images follow the events: the visual cortex follows the blocks
in 30 of 30 runs, and the response to scenes against objects and scrambled images in the PPA labels is largest with the onsets as
given or 4 s earlier (mean r 0.13) and gone one block away (-0.04 and -0.06), which supports the condition labels. In 27 of 30 single
runs that correlation is above zero. The T1 images match the template after registration (r 0.81 to 0.91).

`sub-01` run 1 has 132 volumes. They hold at least one whole block of every condition, so the participant is kept, and the main tables
also give every result without `sub-01`.'''
REGIONTEXT='''Regions are the localizer's significant voxels (scenes against objects, 6 mm smoothing) inside anatomical labels (M4). Three things
are assumptions, all made from the localizer and the voxel counts, before any contrast of the experimental runs was looked at.

- Threshold (O1). At FWE p < .01 only 6 to 13 participants have a given region, while the paper's degrees of freedom need all 15. The
  main rule keeps FWE p < .01 and loosens it (FWE .05, then p < .001, .01, .05) only for a region with fewer than 10 voxels, the
  paper's minimum cluster size.
- Labels (M4). PPA: parahippocampal and lingual gyri. RSC: posterior cingulate and precuneus. OPA: lateral occipital cortex, superior
  division. Harvard-Oxford labels, moved to each participant's anatomy. FreeSurfer labels are a variant.
- Voxels in the depth of a sulcus have no label in the atlas. They take the nearest label within 4 mm.

The registration samples voxels at random. Its seed is made from the paper's key and "preprocessing", as one registration serves every
claim, and each result is repeated under the four further seeds.'''
READ='The table gives the outcome under each reading of O1, O2 and O4, under other choices, and under the five seeds.'
SUBTEXT='''The parahippocampal cortex, labelled in each participant (O7 b: the atlas's posterior parahippocampal gyrus), is cut in four
sections of equal length along y. The scene-selective voxels behind it in the lingual gyrus are the fifth (M7, O8 b).

At FWE p < .01, as the Methods are written, no participant has voxels in all five sections, while the paper analyses 15. The main rule
is therefore an assumption: each section keeps FWE p < .01 where it has 10 voxels at that level and is loosened by itself where it
has not, down to the whole labelled section. "One threshold per side" applies one looser threshold to all five sections instead. It
fills the fifth section with most of the lingual gyrus (733 voxels on average on the left), so it was not chosen.'''
READ2='The table gives the outcome under each reading of O1, O4, O6, O7 and O8, under other choices, and under the five seeds.'
MAPTEXT='''Contrast images of the unsmoothed models are moved to MNI space and smoothed at 4 mm, then tested over participants (M3). Least
squares is linear in the data, so this equals smoothing first, but for the weights of the images. The two readings of the FDR (O3) are
voxel-wise and peak. Both maps are thresholded at q < .05 with clusters of 10 voxels or more. The variants with more smoothing and
the map at p < .001 without correction are not the paper's method. They show what lies under the threshold.'''
READ3='The table gives both readings of the FDR, the five seeds, and variants.'
RESULT={
'fig2b-association-main-effect':'''**Result: reproduced.** The effect of Association is significant in left PPA (F(3,42) = 3.23, p = .032), right RSC (5.37, p = .003), left
OPA (5.40, p = .003) and right OPA (7.01, p < .001), as the criterion asks. It is also significant in right PPA (6.76) and left RSC (6.18), which the
paper calls marginal. All claims-file readings and all five seeds agree. At p < .001 for everyone, or without `sub-01`, left PPA falls to
p = .09 and the outcome would be partially reproduced, so it is marked as resting on the threshold rule.''',
'fig2b-sp-above-na':'''**Result: partially reproduced.** SP is above NA in all six regions and significantly so in five. In left PPA the difference is
+0.32 with p = .076. With regions taken as the cluster around the peak (O2 b) all six are significant (p = .0004 to .038). Every other rule
and all five seeds give three to five regions. The adopted reading, all significant voxels in the region, is an assumption.''',
'fig2b-spid-above-na':'''**Result: reproduced.** SPID is above NA in left PPA (+0.45, p = .010), right PPA (+0.35, p = .003), right RSC (+0.30, p = .021), left OPA (+0.44,
p = .008) and right OPA (+0.38, p < .001), and not significantly in left RSC (+0.23, p = .095), as the paper has it. All five seeds agree. With peak
clusters left RSC is significant too (p = .045), and at p < .001 for everyone right RSC is not (p = .075); either would be partially reproduced.''',
'fig2b-id-not-above-na':'''**Result: not reproduced.** ID is numerically above NA in all six regions, as in the paper, but the difference is also significant in some. With
the criterion's own rule, FWE p < .01, these are right PPA (+0.30, p = .010, 13 participants) and right OPA (+0.29, p = .021, 12
participants). With the main rule they are both PPAs and both OPAs (p = .018 to .042). Every rule and seed finds at least one region. The differences
are about as large as those for SP in the PPA and OPA.''',
'fig2b-no-roi-prefers-na':'''**Result: reproduced.** None of the 18 mean differences from NA is negative under any rule or seed. The smallest under the main rule is ID in left
RSC, +0.18.''',
'pattern-association-scene-correlation':'''**Result: reproduced.** The association pattern correlates with the scene pattern in left PPA (mean r .24, paper .17), right PPA (.16,
.15), right RSC (.15, .15), left OPA (.23, .23) and right OPA (.22, .16), with p from .0003 to .020. In left RSC it is .08, as in the paper, with p = .14. All six
means are within tolerance. All five seeds agree. Peak clusters give higher correlations, two of them outside the tolerance (partially
reproduced), and with FreeSurfer labels only two of the five regions are significant, so the outcome rests on how regions are drawn.''',
'pattern-scenes-over-objects':'''**Result: partially reproduced.** The association patterns resemble the scene pattern more than the object pattern in left PPA (p = .028),
right RSC (p = .003) and right OPA (p = .019), but not in right PPA (+0.06, p = .31). Left RSC is not significant (p = .055) and left OPA is
(p = .001). Every rule and seed gives two or three of the four regions, and none gives right PPA.''',
'lh-ppa-average-gradient':'''**Result: not reproduced.** In left PPA average activity shows no interaction of Association and Subregion (F(4,56) = 0.54, p = .71) and no linear
change of SP minus ID (F(1,14) = 0.07, p = .79). No rule or seed gives either test. SP minus ID is largest in the most posterior section
(+0.17), but does not rise steadily.''',
'rh-ppa-average-no-gradient':'''**Result: reproduced.** The interaction is not found in right PPA (F(4,56) = 1.78, p = .15; linear contrast p = .31), nor under any rule that leaves enough
participants, nor under any seed (smallest p .099). As the left PPA shows no interaction here either, this absence does not
separate the hemispheres.''',
'fig3a-lh-pattern-gradient':'''**Result: partially reproduced.** SP minus ID in similarity to scenes rises from -0.11 in the most anterior section to +0.12 in the most
posterior. The linear trend is significant (F(1,14) = 8.44, p = .012; paper 7.57), and the omnibus interaction is not (F(4,56) = 1.73,
p = .16; paper 2.69, p < .04). The five seeds give the same (trend p .008 to .026, interaction p .055 to .17). One threshold per side gives both tests
(p = .030 and .030); the contiguous fifth section and the FreeSurfer labels give neither. The outcome rests on the rule for the sections.''',
's1fig-rh-pattern-no-interaction':'''**Result: reproduced.** The linear trend is not significant in right PPA (F(1,14) = 2.12, p = .17; paper 1.22), nor is the interaction (p = .31). The five
seeds agree (trend p .09 to .17). The slope has the same sign as on the left and nearly its size (0.054 against 0.060), so this is weak
evidence for a difference between hemispheres. The rule that also asks for scenes above baseline finds a trend (p = .023) in the 6
participants it leaves.''',
's1fig-rh-spatial-gradient':'''**Result: partially reproduced.** The correlation of the SP and scene patterns in right PPA is .01, .00, .02, .16 and .13 (Fisher z) from anterior to
posterior. It is higher at the posterior than at the anterior end, but does not fall at every step, and the trend is not
significant (p = .14). The five seeds agree. One threshold per side, and the analysis without `sub-01`, give a rise at every step.''',
'fig3b-cumulative-extent':'''**Result: reproduced.** From the posterior end SP minus ID is +0.119, 0.116, 0.070, 0.053 and 0.027 as sections are added, and from the anterior end
-0.105, -0.041, -0.045, -0.032 and 0.027. Both ends are the extremes and the whole PPA is near zero. The posterior extreme leads by 0.003 only: under
each of the four other seeds two posterior sections together are slightly higher (by 0.001 to 0.005) and the outcome would be partially
reproduced. The outcome is seed sensitive. The signs of the two ends and the masking hold in all five.''',
'fig3a-gradient-within-halves':'''**Result: reproduced.** SP minus ID is -0.105, -0.072, -0.022, 0.080 and 0.119 from anterior to posterior, so the preference for SP is
largest in the last section and that for ID in the first. This is seed sensitive: each of the four other seeds puts one of the two
extremes in the neighbouring section, which would be partially reproduced. Neighbouring sections differ by less than their standard errors.''',
'gradient-individual-participants':'''**Result: reproduced.** The trend has the group's sign in 13 of 15 participants (one-sided sign test p = .004), and 12 or 13 under the other
seeds. The comparison of the two end sections holds in 11 of 15 (p = .059). With one threshold per side, the contiguous fifth section or FreeSurfer labels
neither reading reaches 12 of 15 or its equivalent, so the outcome rests on the rule for the sections.''',
'ppa-subregion-voxel-counts':'''**Result: not reproduced.** The sections hold 39 voxels on average on the left and 34 on the right, where the paper has 127 and 141. On a 2 mm grid
they are 59 and 51. The counts differ over sections (p = .008 and .001), but the middle sections are not the larger ones. No rule gives both means and
none gives larger middle sections. The way the paper drew its sections was therefore different from any tried here.''',
'fig2a-overlap-scene-regions':'''**Result: not reproduced.** No voxel is significant for SPID against NA under either reading of the FDR or any seed, so no overlap can be found. The
scene map has 7761 voxels, in all six regions. The SPID effect is there below the threshold: 0.96% of voxels pass p < .001 where chance gives
0.10%, and at that uncorrected level they overlap the scene map in all five regions, with 3 voxels in left RSC against 20 in right RSC, the
paper's pattern. With 6 mm smoothing in place of 4 mm the FDR is passed and all five regions overlap. The failure is one of the corrected
threshold and is sensitive to details of the processing.''',
'fig2a-overlap-other-regions':'''**Result: not reproduced.** The SPID map has no significant voxel under either reading of the FDR, so there is no overlap in any of the four
regions. At p < .001 without correction, and with 6 mm smoothing, there is overlap in the fusiform gyrus (60 and 53 voxels) and the cerebellum (12 and 15), and none in the
inferior temporal gyrus or the calcarine sulcus.''',
'scenes-more-extensive':'''**Result: reproduced.** The scene map has more significant voxels than the SPID map under both readings of the FDR, 7761 against 0 (voxel-wise)
and 63 against 0 (peak), and under all five seeds. No ratio can be given, as the SPID map is empty. Against the SPID map at p < .001 without
correction (1684 voxels) the scene map is 4.6 times as large.''',
'spid-unique-regions':'''**Result: not reproduced.** The SPID map has no significant voxel under either reading of the FDR or any seed. At p < .001 without correction all five regions
hold SPID voxels that are not in the scene map, but only 4 in the insula and 2 in the dorsal anterior cingulate, about what chance would give there.''',
'tables2-missed-trials-runs-1-2':'''**Result: partially reproduced.** Participants missed 0.667 changes in run 1 (SD 1.11, 0 to 3) and 0.867 in run 2 (SD 1.13, 0 to 3) with a press counted
within the trial (b), and 0.667 and 0.800 with reading (a). Table S2 has 0.66 (1.11) and 0.866 (1.12). Runs 3 to 6 are not in the dataset, so whether these were the only such runs cannot be
tested.''',
'tables3-movement-runs':'''**Result: partially reproduced.** With reading (a) all four values are within tolerance: translation 0.61 and 0.98 mm (paper 0.58 and 0.92) and rotation 0.57 and
0.89 degrees (0.51 and 0.89). With reading (b) one of the four is. The growth to run 6 cannot be tested, as runs 3 to 6 are not in the
dataset.'''}
BLOCKED='''## Blocked claims

All for missing data (`data_missing`). The listing under `finding-missing-data` shows what the dataset holds; the paper names no other
deposit.

- behav-association-learning, rsc-learning-correlation, opa-learning-negative-correlation, rh-ppa-learning-one-participant,
  group-effect-rsc-opa and fig2b-above-chance-group need each participant's score in the tests of learning.
- figs2-adaptation-decrease and figs2-adaptation-lh-opa need runs 3 to 6.'''
SUMMARY='''## Summary

'''+SENT+'\n\n'+TABLE+'''

How the analysis differs from the paper's:

- SPM8, MarsBaR and rWLS are replaced by the same steps in Python, and SPM's normalization by ANTs SyN.
- The rules for regions and subregions are assumptions where the paper gives none. Each table shows the other readings.
- `sub-01` run 1 has 132 of 224 volumes.

What was found about the dataset:

- `sub-01` run 1 is cut off after 132 volumes, in both snapshots.
- The localizer events of `sub-06` are out of order, with wrong durations. Taken as they are, that participant shows no scene-selective voxel.
- Runs 3 to 6 and the tests of learning are missing, which blocks eight claims and part of two.
- The fixation colours are coded opposite to the paper's description, and the events columns are not described.
- `sub-01`'s experimental runs have five empty slices.

What holds up is the main result: learned associations raise activity in scene-selective regions and their patterns resemble those of
scenes. What does not is the absence of an effect of identity associations, the corrected whole-brain map of SPID against NA, and the
gradient in average activity in left PPA.'''
EOF
python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/texts.py').read()
print([m for m in re.findall(r'.{20}(?:—|–|\brather\b).{10}',t)])
E
. venv/bin/activate; python build.py && echo built
cd ~/work/encore-registry/encore-registry/entries/aminoff-2015
printf 'antspyx\nmatplotlib\nnibabel\nnumpy\npandas\nrequests\nscipy\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: aminoff-2015
type: reproduction
title: Associative processing in scene-selective cortex (Aminoff & Tarr 2015)
description: Tests the fMRI findings of Aminoff and Tarr (2015) on OpenNeuro ds000149, which holds two
  experimental runs, a scene localizer and a T1 image of the 15 participants analysed. It rebuilds the
  paper's SPM8 steps in Python, defines the scene-selective regions in each participant, and tests
  average activity, pattern similarity to scenes, the gradient along the PPA and the group maps. The
  tests of learning and runs 3 to 6 are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_aminoff_2015.ipynb
  title: Reproducing Aminoff & Tarr (2015) from ds000149
  runtime_minutes: 15
helpers:
- scenes.py
related:
- id: openneuro:ds000149/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0128840
  relation: reproduces
E
cd ../..; (python -m ensurepip >/dev/null 2>&1; true); python tools/entry.py lock entries/aminoff-2015; grep -E "^(antspyx|scipy|numpy|pandas|nibabel|matplotlib)==" entries/aminoff-2015/requirements.lock.txt; $TMPDIR/venv/bin/python -c "
import scipy,numpy,pandas,nibabel,ants;print(scipy.__version__,numpy.__version__,pandas.__version__,nibabel.__version__,ants.__version__)"; git status --short; date -u
```

```
[]
Traceback (most recent call last):
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nbformat/__init__.py", line 204, in write
    fp.write(s)
    ^^^^^^^^
AttributeError: 'str' object has no attribute 'write'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/claude-1001/build.py", line 522, in <module>
    nbf.write(nb,R+'entries/aminoff-2015/reproduce_aminoff_2015.ipynb' if len(sys.argv)==1 else os.environ['TMPDIR']+'/dev/dev.ipynb')
    ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/nbformat/__init__.py", line 208, in write
    with Path(fp).open("w", encoding="utf8") as f:
         ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/_local.py", line 537, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'reproducedentries/aminoff-2015/reproduce_aminoff_2015.ipynb'
[... 21 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** (protocol role) of a reproduction attempt in the reproduction registry at ` (branch `attempt/aminoff-2015`). User's request (condensed, constraints kept verbatim where they matter):

- Follow `docs/protocol.md` exactly (version **`pilot-20`**); do author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). "Do not verify your own work." Lock, check, run with `python tools/entry.py lock|all entries/<name>`; `uv` installed. "**Do not commit or push**: the workflow commits your changes."
- "do not read docs/pilot-notes.md or other attempts" (only the fouke-2025 entry/claims/attempt were allowed as format examples).
- Target: doi:10.1371/journal.pone.0128840 on OPENNEURO:ds000149, snapshot 1.0.0 (DOI 10.18112/openneuro.ds000149.v1.0.0). `claims/aminoff-2015.yaml` binds: "do not change a claim's statement, expected values or criterion." Method detail lacking: take from the paper citing the passage (step 1.6).
- Read files anonymously through GraphQL listing and `urls[0]`, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys". Use a pinned published version and record in the notebook header why it was chosen.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: `pilot-20`; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52824870360". Date 2026-12-30.
- Prose: "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Record protocol ambiguities; never choose a method silently; where the paper is open run every reading, adopt best-supported as stated assumption or block, and record the question for the paper's authors. "Ask a reader only when you believe the claims file misreads the paper."
- Final message = concise report: (1) outcome per claim table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions to a reader if any; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish". Time a subset before long commands.
- Time: run started 19:38 UTC, stopped 00:38 UTC. At 23:53 UTC stop analysing and finish. Check `date -u` between steps. (Last clock seen: 20:28:57 UTC, then roughly 5 more minutes of work.)
- System-level constraints: treat user/project info as private (none in outside requests); sandbox: use `$TMPDIR` (=/tmp/claude-1001) for temp files; never stage/delete sandbox placeholder files; do not sidestep the sandbox to reach things not provided. Use they/them for people whose pronouns are not stated.
- System-turn instructions received mid-run: make slow commands finish sooner, split independent slow commands and run them in parallel in one tool call, make measuring scripts take about a minute unless longer is needed for a reliable answer; still run every check, including slow ones; do not overload the machine or reduce reliability; ask before deleting things not created by me that hold unmentioned content. Keep the user updated when there is something to tell.

## 2. Key Technical Concepts
- SPM8/MarsBaR/rWLS toolbox cannot be installed in a locked Python env, so steps are re-implemented in numpy: SPM-style least-squares realignment, canonical HRF GLM, 128 s DCT, 6 motion regressors, rWLS (per-scan variance weights plus pooled AR(1)), RFT/Bonferroni FWE threshold, voxel FDR and peak (topological) FDR, k>=10.
- ANTs (antspyx) for N4 (T1 only, registration aid), rigid T1 to mean EPI, SyN T1 to MNI152NLin2009cAsym. Registration has random sampling, hence five seeds: `zlib.crc32(b"aminoff-2015/preprocessing") % 2**31` = 1726667864, plus 1000/2000/3000/4000.
- Atlases from TemplateFlow S3 pinned by versionId + MD5: Harvard-Oxford lateralized th25 (HO, main), FreeSurfer aparc+aseg (FS, second; also supplies the cerebellum).
- Main rule choices, fixed before viewing claim results: HO labels, unlabelled voxels given nearest label within 4 mm (`near`), region "empty" if <10 voxels (LEAST=10, precedent k=10), O1(b) threshold ladder FWE .01, FWE .05, p .001, .01, .05, none; O2(a) all significant voxels in the anatomical mask; raw betas; rWLS; all 15 participants. PPA subregions: O1 "section" (ladder applied to each section on its own), O8(b) lingual label for the 5th section, because FWE .01 leaves 0 participants with five sections, while a single looser threshold per side inflates the posterior section to about 800 voxels (these two facts came from the localizer/voxel counts only).

## 3. Files and Code Sections
**Created in repo** (all untracked, mine): `entries/aminoff-2015/scenes.py` (helper; complete and working; may also have `__pycache__`). Contains: `files, name, read_text, read_events, blocks, read_nifti, Aligner, reslice, hrf, design, stack, fit_glm, tstat, resels, fwe_t, ATLAS, read_atlas, to_ants, seeds, Registration, smooth, globalmean, CLOCK, process, REGIONS, PHC, ROIS, LEAST, near, ladder, rois, subregions, rm_anova, linear, pattern, group, bh, group_threshold, NAMED, to_template, FOUR, average, ROI_VARIANTS, SUB_VARIANTS, roi_table, sub_table`. Module docstring states where parameters come from (docstring for regions says assumption at `REGIONS`). Minor tidy possible: check docstring says seeds/near/LEAST are assumptions.

**Still to create**: `entries/aminoff-2015/{reproduce_aminoff_2015.ipynb, entry.yaml, requirements.in, requirements.lock.txt (by lock), README.md}`, `attempts/aminoff-2015-01.yaml`. No changes to `claims/`, no `questions/` file needed (no suspected misreading). I changed nothing I did not create.

**Dev files in $TMPDIR**: `venv/` (activate `. $TMPDIR/venv/bin/activate`), `one.py` (runs `process` for a participant and pickles), `sub-XX.pkl` (cached results of all 15 from the current scenes.py; dev only), `build.py` (notebook generator: `python build.py` writes the real notebook to `entries/aminoff-2015/reproduce_aminoff_2015.ipynb`; `python build.py dev` writes `$TMPDIR/dev/dev.ipynb` with cached pickles), `texts.py` (currently placeholder 'x' strings; must define HEADER, CHECKTEXT, REGIONTEXT, READ, SUBTEXT, READ2, MAPTEXT, READ3, BLOCKED, SUMMARY, and dict RESULT keyed by claim id, each starting "**Result: ...**"), `dump.py` (`python ../dump.py out.ipynb a b` prints outputs of code cells a..b), `dev/out.ipynb` (executed dev copy), `dev/scenes.py` symlink.

**build.py fixes still to make**: checksum cell truncates ids (use `pd.set_option("display.max_colwidth", None)` or print lines); update palette to skill defaults: SURFACE `#ffffff`, INK `#191919`, COLORS `["#257de0", "#f47230", "#00b894"]`; the overlapping error bars in the gradient figure could be offset slightly (cosmetic); HEADER needs a claims table with tested/blocked. The real load cell uses `ProcessPoolExecutor(4, spawn, max_tasks_per_child=1)` over `S.process`; it has not yet been run in this form.

**entry.yaml format** (from fouke-2025): schema_version: 1, name, type: reproduction, title, description, license: Apache-2.0, notebooks (path, title, runtime_minutes), helpers [scenes.py], related: `openneuro:ds000149/1.0.0` relation uses_data, `doi:10.1371/journal.pone.0128840` relation reproduces. (`python` is added by lock, 3.13.) requirements.in likely: antspyx, matplotlib, nibabel, numpy, pandas, requests, scipy (antspyx constrains scipy to 1.15.x).

**Attempt record format** (fouke-2025-01): schema_version: 3, id, datasets [{archive: openneuro, id: ds000149, version: 1.0.0, doi: 10.18112/openneuro.ds000149.v1.0.0, relation: primary}], paper, date, entry, provenance {kind, accountable{name}, agent{harness, model, protocol}, runner{platform,url}}, inputs [{what, source}], outcomes [{claim, outcome, blocked_by, assumed, seed_sensitive, notebook, output: "claim:<id>", measured, notes, deviations}], findings [{kind, about, severity, statement, notebook, output, versions}]. `blocked` cannot have `assumed: true`; `assumed` needs a deviation. Dump with a YAML library so colon-space gets quoted. README and Summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Inputs source: TemplateFlow S3 object versions (tpl-MNI152NLin2009cAsym; versionIds T1 `r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd`, brain mask `BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A`, HOCPAL th25 res-01 `W.ZKY8GldsM2JbWe5GfBi61jFl_VeQJH`, aparcaseg `GiN4UR.E3ZDBXbPCkYyAoWs.s8.5WtEm`).

Notebook cell tags: `sanity` (x2), `finding-truncated-run`, `finding-events-order`, `finding-missing-data`, `finding-event-codes`, `finding-empty-slices`, `claim:<id>`.

## 4. Errors and fixes
- `gzip` EOFError on sub-01 run 1: file is truncated in the archive; `read_nifti` now decompresses with zlib and keeps complete volumes (132).
- int16 overflow from `h["bitpix"]`: cast to int.
- N4 took 81 s: shrink_factor=4, fewer iterations.
- sub-06 localizer events not in time order, giving 17 bogus blocks and no FWE voxels: `blocks()` now sorts by onset and derives ends from the next row; sub-06 then normal (max t 6.2).
- `grp.py` shadowed stdlib `grp`: renamed `gmap.py`.
- Missed-trials reading (a) gave wrong counts in a scratch script (positional slicing); fixed with `.loc` in the notebook cell.
- O6(b) mask at p<.001 left nobody; changed to p<.05 (leaves 1 LH, 6 RH participants).

## 5. Checks run and results
- Realignment recovery test on a synthetic motion: within about 0.006 mm. Peak memory 2.0 to 2.7 GB per process; about 2 min per participant; all 15 at four in parallel 11 min 05 s; no errors.
- Registration checked visually for all 15: good (r T1 to MNI 0.81 to 0.91).
- Data check: 15 people, 12 F, ages 18 to 33, mean 24.3 (matches). 18+18 blocks, nine conditions, 8.00 s gaps (paper prints 10 s), localizer 12 alternating blocks. 45 distinct functional checksums. sub-01 run 1 contains one whole block of every condition within its 132 images.
- Clock: visual series vs all blocks r=0.48 at 0 s, positive in 30/30 runs; PPA scene contrast r=0.13 at 0/-4 s, about -0.05 at ±24 s, positive in 27/30 runs.
- Same seed gives identical registration; different seeds give slightly different ones.
- Dev notebook executed end to end with cached results, 77 s, no cell errors. Figures viewed, fine.
- **Not yet done**: `entry.py lock`, `check`, clean `run`/`all`, `handover`.

### Outcomes (main rule, claim seed) with key numbers
Blocked `data_missing` (no learning scores; participants.tsv has only sex and age): behav-association-learning, rsc-learning-correlation, opa-learning-negative-correlation, rh-ppa-learning-one-participant, group-effect-rsc-opa, fig2b-above-chance-group. Blocked `data_missing` (runs 3 to 6 absent): figs2-adaptation-decrease, figs2-adaptation-lh-opa.

- **fig2b-association-main-effect: reproduced, assumed.** p LH PPA .0318 (F 3.23), RH PPA .0008 (6.76), LH RSC .0014 (6.18), RH RSC .0032 (5.37), LH OPA .0031 (5.40), RH OPA .0006 (7.01). Reproduced under all claims-file readings and five seeds; partial with p<.001 for all (LH PPA .0895) and without sub-01 (.0903). RH PPA and LH RSC, marginal in paper, are significant here.
- **fig2b-sp-above-na: partially_reproduced, assumed.** 5 of 6; LH PPA +0.32 p=.0762; others .0056, .0067, .0044, .0223, .0020. Peak-cluster reading (O2 b) reproduced (all six); partial in the rest and all seeds (LH PPA .055 to .084).
- **fig2b-spid-above-na: reproduced, assumed.** LH PPA +0.45 p=.0103, RH PPA +0.35 .0027, LH RSC +0.23 .0953, RH RSC +0.30 .0210, LH OPA +0.44 .0075, RH OPA +0.38 .0002. Partial under O2 b (LH RSC .0447, all six) and p<.001 for all (RH RSC .0750). All seeds reproduced.
- **fig2b-id-not-above-na: not_reproduced.** Criterion's rule FWE p<.01: RH PPA +0.30 p=.0099 (n 13), RH OPA +0.29 p=.0205 (n 12) significant; others .0534, .6137, .2033, .0922. Main rule: LH PPA .0274, RH PPA .0176, LH OPA .0421, RH OPA .0177, RSC .0949/.1119. Same under every rule and seed; ID>NA in all six (numerically higher part holds).
- **fig2b-no-roi-prefers-na: reproduced.** 0 of 18 negative under every rule; smallest LH RSC ID +0.179.
- **pattern-association-scene-correlation: reproduced, assumed.** measured r (reading a): .236, .164, .084, .148, .225, .216; p .0079, .0204, .1410, .0047, .0003, .0003; all 6 within tolerance; t 3.10, 2.61, 1.56, 3.36, 4.71, 4.71. Partial under O2 b (4 within tolerance), not reproduced with FreeSurfer labels (RH PPA .0856, LH PPA .0562, RH OPA .1069). All seeds reproduced.
- **pattern-scenes-over-objects: partially_reproduced.** LH PPA p=.0283 (F 5.98), RH PPA .3114 (F 1.10), RH RSC .0026 (13.4), RH OPA .0186 (7.08), LH OPA .0013 (15.92), LH RSC .0551 (4.38). Partial under every rule and seed. Object patterns: mean z .01, .08, -.11 (p .041), -.08, .04, .05.
- **lh-ppa-average-gradient: not_reproduced, assumed.** F(4,56)=0.54 p=.707; linear F=0.07 p=.790. All rules/seeds the same (FWE .01 and O6 b untestable).
- **rh-ppa-average-no-gradient: reproduced, assumed.** F=1.78 p=.146; linear 1.12 p=.308 (slope -0.048). All testable rules the same.
- **fig3a-lh-pattern-gradient: partially_reproduced, assumed.** Interaction F=1.73 p=.156; linear F=8.44 p=.0115, slope +.060. Seeds: linear p .026, .018, .008, .013; interaction .055 to .168. One threshold per side: reproduced (.0299/.0297). O8 a (.0524) and FreeSurfer (.19): not reproduced. (An exploratory registration seed of 1, not run in the notebook, gave linear p=.051.)
- **s1fig-rh-pattern-no-interaction: reproduced, assumed.** Trend F=2.12 p=.168; omnibus 1.23 p=.309. Only O6 b (6 participants) differs (p=.0229).
- **s1fig-rh-spatial-gradient: partially_reproduced, assumed.** SP z ant to post .009, .001, .016, .163, .131; slope .0405, p=.136. Reproduced for one threshold per side and without sub-01; not with FreeSurfer; partial for all seeds.
- **fig3b-cumulative-extent: reproduced under the seed, assumed, seed_sensitive: true** (other four seeds partial). From posterior .119,.116,.070,.053,.027; from anterior -.105,-.041,-.045,-.032,.027. Other seeds: two posterior sections marginally exceed one (e.g. .104 vs .107).
- **fig3a-gradient-within-halves: reproduced under the seed, assumed, seed_sensitive: true** (other four partial). SP-ID: -.105,-.072,-.022,.080,.119.
- **gradient-individual-participants: reproduced, assumed.** Trend 13/15 p=.0037, ends 11/15 p=.0592; seeds trend 12,12,13,12. Not reproduced with one threshold per side (11/15), O8 a (10/15), FreeSurfer (8/12).
- **ppa-subregion-voxel-counts: not_reproduced, assumed.** Mean 39.1 LH, 34.1 RH (2 mm grid 58.7, 51.1) vs 127, 141; counts differ (p .0084, .0011) but middle sections are not larger; ends p .528, .066. No rule matches.
- **fig2a-overlap-scene-regions, fig2a-overlap-other-regions, spid-unique-regions: not_reproduced.** SPID>NA has 0 voxels after FDR (voxel and peak) and k>=10, all seeds, OLS, without sub-01; scenes 7761 voxels (voxel FDR), 63 (peak). Largest SPID t 9.8; 0.96% of voxels at p<.001 vs 0.10% by chance, 16.7% at p<.05. Variant SPID p<.001 uncorrected (no cluster minimum), overlap voxels LH/RH PPA 11/6, LH RSC 3, RH RSC 20, LH/RH OPA 35/93 (5 of 5, minimal LH RSC as in paper); other regions fusiform 60, cerebellum 12, ITG 0, calcarine 0 (2 of 4); unique regions reading (a) 5 of 5, (b) 4. With 6 mm smoothing voxel FDR gives 1403 SPID voxels, 5 of 5 overlap, 2 of 4, unique (a) 3; 8 mm 6867, 5, 2, (a) 4.
- **scenes-more-extensive: reproduced.** 7761 vs 0 (voxel), 63 vs 0 (peak); all variants.
- **tables2-missed-trials-runs-1-2: partially_reproduced.** Reading (b) .667 (SD 1.113) and .867 (1.125), range 0 to 3 (paper .66/1.11, .866/1.12); reading (a) .667, .800. Runs 3 to 6 part untestable.
- **tables3-movement-runs: partially_reproduced.** Reading (a): .613 mm, .569 deg, .984 mm, .888 deg, all within tolerance; (b) only run 1 translation. Run 6 missing, so `measured` can give only four values (describe in notes; check schema/`measured` length, or omit). sub-01 run 1 measured over 132 images.

### Findings to record
Data: (1) `format_error`, major: sub-01 run-01 bold gzip truncated, 132 of 224 volumes, in both snapshots (`versions: ["5b4f3968a2fbf1001d88ad0b", "1.0.0"]`), tag finding-truncated-run. (2) sub-06 localizer events rows out of time order, durations computed from the wrong order (4 negative, 27 of 192 picture rows over 2.1 s), onsets intact, both snapshots; major, finding-events-order. (3) `data_missing`, major: runs 3 to 6, learning test/re-test scores absent; finding-missing-data. (4) minor `metadata_insufficient`/`metadata_error`: no events.json, no README, codes undocumented (NC = NA, longroad etc.), garbled column names (`stim_n/ame`, leading spaces), and `fixation_kind` marks the two changes per block as `green` (1057 of 1080 answered) while the paper says green turns to red; finding-event-codes. (5) minor: sub-01 experimental runs have 36 slices, 5 empty; finding-empty-slices.
Paper: `paper_inconsistency`: 10 s fixation blocks vs run length (data show 8 s); localizer called "scenes versus objects/scrambled" though without scrambled images. `methods_unavailable` questions for the authors: ROI threshold for participants without FWE p<.01 voxels and ROI borders; PHC labelling procedure, section masks, posterior section extent and how sections averaged 127/141 voxels; FDR variant and normalization/search volume; measure behind "highly reliable" individual gradient; (learning/above-chance rule moot, data missing).
Version reasoning: 1.0.0 is the most recent of two snapshots; paper cites none; the earlier (5b4f3968a2fbf1001d88ad0b, 2018) serves the same checked files, differing in top-level description/CHANGES.

### Protocol points to report
Seed rule is per claim but registration serves all claims (used key "preprocessing"); seed-sensitive outcome determined by one seed even when 4 of 5 disagree; criterion asking for FWE p<.01 "as written" where no participant qualifies; partially available multi-run claims (partial vs blocked); protocol's `measured` for partly missing expected values; atlas as outside input though the claims file only says "a standard atlas" (labels, claims not marked `with_labels`); severity of mislabelled colour; docs mention `docs/agents`/author-notes paths not present; openneuro.md says avoid whole-file downloads but gz NIfTI must be read whole into memory; clock text (run handed over about 14 min after stated start).

## 6. All user messages
- The single task request (summarised with constraints in section 1).
- System-reminder/system turns accompanied it (git status, attribution lines for commits, which are moot since no commits are to be made; reminders about slow commands, about task tools, and to keep the user updated).
- The dataviz skill text arrived in a user-role turn as a result of my Skill call (chart guidance; not a request).
- The latest message asks for this text-only summary.

## 7. Pending Tasks
1. Write `texts.py` (header, notes, results, summary) using the numbers above; apply the build.py fixes; build the notebook with `python build.py`.
2. Write `entry.yaml`, `requirements.in`, `README.md`, `attempts/aminoff-2015-01.yaml`.
3. `python tools/entry.py lock entries/aminoff-2015`, then `all` (clean run, expect about 13 to 15 min; needs a python with uv, pyyaml, jsonschema, nbformat, which the system python has), confirm executed numbers in `executed/aminoff-2015/` match the text, update runtime_minutes, re-run `check`.
4. `python tools/entry.py handover entries/aminoff-2015`.
5. Remove `entries/aminoff-2015/__pycache__` if present; check `git status`; no commit or push.
6. Final report in the format the user asked for.

## 8. Current Work
The dev notebook had just been executed and its outputs and both figures reviewed. I had said: "The draft notebook ran without errors, and the outcomes under each rule and seed are clear. I'm checking the figures and palette values, then writing the text from these numbers." The palette defaults were read and the figures look fine.

## 9. Optional Next Step
Check `date -u`, then write `$TMPDIR/texts.py` and patch `build.py` (checksum width, palette), build the real notebook, write the entry and attempt files, and run lock, all and handover, as the user asked: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The build failed because my outcome constants overwrote a path variable, `R`, in `build.py`. I'll rename the constants and rebuild, then look at the cells before starting the clean run.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate
sed -i "s/^R,P,N,B=/_R,_P,_N,_B=/; s/:(\([RPNB]\),/:(_\1,/g; s/==B else/==_B else/" out.py
sed -i "s/\[0\]==B else/[0]==_B else/" texts.py
grep -n "OUT\b\|TABLE\|SENT\|\bword\b" build.py | head
python build.py && echo built
cd ~/work/encore-registry/encore-registry; ls -la scripts entries/aminoff-2015
python - <<'E'
import nbformat
nb=nbformat.read('entries/aminoff-2015/reproduce_aminoff_2015.ipynb',4)
for i,c in enumerate(nb.cells): print(i,c.cell_type,c.metadata.get('tags'),repr(c.source[:90]))
print(nb.cells[0].source[1200:3600])
E
grep -n "colwidth\|#257de0\|ProcessPool" $TMPDIR/build.py
python tools/entry.py check entries/aminoff-2015 | tail -20; date -u; nproc; free -g | head -2
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat attempts/fouke-2025-01.yaml | head -150; ls schemas* 2>/dev/null; grep -n "measured\|seed_sensitive\|severity\|kind" docs/protocol.md | head -60
```

```
built
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 19:36 scripts

entries/aminoff-2015:
total 256
drwxr-xr-x   3 runner runner  4096 Dec 30 20:35 .
drwxr-xr-x 749 runner runner 28672 Dec 30 19:56 ..
drwxr-xr-x   2 runner runner  4096 Dec 30 20:15 __pycache__
-rw-r--r--   1 runner runner   907 Dec 30 20:34 entry.yaml
-rw-r--r--   1 runner runner 72484 Dec 30 20:35 reproduce_aminoff_2015.ipynb
-rw-r--r--   1 runner runner    55 Dec 30 20:34 requirements.in
-rw-r--r--   1 runner runner 94366 Dec 30 20:34 requirements.lock.txt
-rw-r--r--   1 runner runner 37826 Dec 30 20:15 scenes.py
0 markdown None '# Reproducing Aminoff & Tarr (2015) from OpenNeuro ds000149\n\nPaper: Aminoff EM, Tarr MJ (2'
1 code None 'import os\nos.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", ITK_GLOBAL_DEFA'
2 code None '# Reads, realigns and models each participant; about 2 minutes each, four at a time. Nothi'
3 code None '# Checksums (git-annex key or git blob) of every file read\nprint(pd.Series({n: f["id"] for'
4 markdown None '## Data check\n\nCounts, units and timing against the description in the claims file and the'
5 code ['sanity'] 'import io\npeople = pd.read_csv(io.StringIO(S.read_text(F, "participants.tsv")), sep="\\t")\n'
6 code ['sanity'] '# Do the images share the clock of the events? Correlation of regional series with the eve'
[... 128 more lines not kept]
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
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; time python tools/entry.py all entries/aminoff-2015 2>&1 | tail -30; date -u; git status --short entries executed attempts
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 380,625p docs/protocol.md; python - <<'E'
import json;print(json.dumps(json.load(open('schemas/attempt.schema.json')))[:9000])
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -nE "^ *- id:|expected|value:|values:|tolerance|criterion:" claims/aminoff-2015.yaml | head -120; ls entries/fouke-2025; cat entries/fouke-2025/README.md; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60
```

```
Installed kernelspec registry-aminoff-2015 in executed/aminoff-2015/.venv/share/jupyter/kernels/registry-aminoff-2015
0 error(s)
pass  reproduce_aminoff_2015.ipynb  (814 s)

real	13m46.989s
user	42m33.488s
sys	1m8.877s
Wed Dec 30 20:49:35 UTC 2026
?? entries/aminoff-2015/
```

```
tables, using a contrast between conditions where an overall check cannot
tell a response from an offset (with spikes and a trial table only, decoding
a task variable in windows around the trial start does this; for continuous
sessions, decoding the annotations with the labels shifted in time), and name any
session where this could not be established. A description that a check
supports but does not prove is reported as consistent with the data, not as
shown. Where they disagree, trust the data, say so in the notebook,
and record it as a finding. A check that passed is not a finding: the
notebook shows it, and the entry's README says which checks were made.

Show each problem in the data with code. Give it a cell of its own, tagged
`finding-<short-name>`, that loads only what it needs and prints the values
that show the problem (the two recordings' correlation, the timestamps that
are not seconds, the counts that differ), in a few lines that a reader could
copy and run. The finding in the attempt record names that cell, and the
dataset's page links to it, as a claim's outcome links to the cell that
tests it.

### 3. Write the entry

[... 228 more lines not kept]
```

```
113:- id: behav-association-learning
125:  expected:
127:    value: 58
128:    tolerance: 5.8
130:  criterion: Per participant, the percentage correct in the test given after training and before
134:    Reproduced when the mean is within tolerance and above chance at p < .05, two-sided, under
136:- id: fig2a-overlap-scene-regions
143:  criterion: Group maps of SPID > NA and of scenes > objects and scrambled, from runs 1 and 2, by M1,
152:- id: fig2a-overlap-other-regions
158:  criterion: The same maps and overlap as fig2a-overlap-scene-regions (M1, M2, M3), with the same
163:- id: scenes-more-extensive
168:  criterion: The number of significant voxels in each of the two group maps (M1, M2, M3), runs 1 and
173:- id: spid-unique-regions
181:  criterion: The two group maps of fig2a-overlap-scene-regions (M1, M2, M3; O3 open). "Uniquely" can be
187:- id: fig2b-association-main-effect
230:  criterion: Mean beta per condition and ROI, runs 1 and 2 (M1, M2, M4, M5), in a one-way repeated
235:- id: fig2b-sp-above-na
246:  criterion: Paired t-test, two-sided, of mean beta for SP against NA in each ROI (M1, M2, M4, M5; the
249:- id: fig2b-spid-above-na
260:  criterion: As fig2b-sp-above-na, for SPID against NA. Reproduced when SPID > NA with p < .05 in left
[... 200 more lines not kept]
```

**Agent**

The clean run passed: 814 s, no cell errors. Next I'm comparing its printed numbers with every result in the text.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; . $TMPDIR/venv/bin/activate; E=executed/aminoff-2015/reproduce_aminoff_2015.ipynb; ls executed/aminoff-2015; cat $TMPDIR/dump.py | head -20
python $TMPDIR/dump.py $E 0 200 > $TMPDIR/final.txt; python $TMPDIR/dump.py $TMPDIR/dev/out.ipynb 0 200 > $TMPDIR/devout.txt; wc $TMPDIR/final.txt $TMPDIR/devout.txt; diff $TMPDIR/devout.txt $TMPDIR/final.txt | cut -c1-220 | head -150; date -u
```

```
reproduce_aminoff_2015.ipynb
result.json
import nbformat,sys
nb=nbformat.read(sys.argv[1],4); a,b=int(sys.argv[2]),int(sys.argv[3]); n=0
for c in nb.cells:
    if c.cell_type=='code':
        n+=1
        if a<=n<=b:
            print('#####',n,c.metadata.get('tags'))
            for o in c.outputs: print((o.get('text') or ('ERR '+o.ename+' '+o.evalue+'\n'.join(o.traceback)[-1500:] if o.output_type=='error' else '[fig]')).replace('reproduced','repr'))
   802   7833  73064 /tmp/claude-1001/final.txt
   800   7830  72438 /tmp/claude-1001/devout.txt
  1602  15663 145502 total
5a6,7
> 15 participants in 12.0 min
> 
7,112c9,114
< participants.tsv                                                             69b7b9192ceb8b105f48c691c1669766b6f33820
< sub-01/anat/sub-01_T1w.nii.gz                                       MD5E-s10289170--14baeb3f5d90f891ad4984c928dc92...
< sub-01/func/sub-01_task-picturemanualresponse_run-01_bold.nii.gz    MD5E-s56819712--29d2a574ea7d93150a080396032858...
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json
nb=json.load(open('executed/aminoff-2015/reproduce_aminoff_2015.ipynb'))
for c in nb['cells']:
    t=c['metadata'].get('tags') or []
    if c['cell_type']=='code' and (any(x.startswith(('finding','sanity')) for x in t)):
        print('=====',t)
        for o in c['outputs']: print((''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])))[:2500])
E
```

```
===== ['sanity']
participants.tsv: 15 people, columns ['participant_id', 'sex', 'age'], 12 female, age 18 to 33, mean 24.3 (paper: 15, 12 female, 18 to 33, mean 24)

   sub  vol_run1  vol_run2  vol_loc blocks  conditions     block_s gap_s   loc_blocks  in_mask  signal  loc_FWE_t  loc_t_max     loc_FWHM_mm  r_T1_MNI
sub-01       132       224      152  18+18           9 15.57-16.00  8.00 SOSOSOSOSOSO    95461    1836       5.45        9.6 [8.5, 8.4, 8.5]      0.88
sub-02       224       224      152  18+18           9 15.63-15.99  8.00 OSOSOSOSOSOS   109801     690       5.50        7.0 [8.4, 8.4, 7.7]      0.84
sub-03       224       224      152  18+18           9 15.62-15.99  8.00 SOSOSOSOSOSO    92605     583       5.46        8.4 [8.3, 8.4, 7.6]      0.90
sub-04       224       224      152  18+18           9 15.94-16.00  8.00 OSOSOSOSOSOS    88243     581       5.45       10.4 [8.2, 8.3, 8.0]      0.86
sub-05       224       224      152  18+18           9 15.96-15.99  8.00 SOSOSOSOSOSO    96624     578       5.45        8.2 [8.8, 8.8, 8.1]      0.85
sub-06       224       224      152  18+18           9 15.74-15.99  8.00 OSOSOSOSOSOS    91945     566       5.45        6.2 [8.5, 8.6, 8.0]      0.90
sub-07       224       224      152  18+18           9 15.95-16.00  8.00 SOSOSOSOSOSO    99223     743       5.43       13.5 [9.0, 9.0, 8.4]      0.82
sub-08       224       224      152  18+18           9 15.95-16.00  8.00 SOSOSOSOSOSO    96904     598       5.47       13.1 [8.5, 8.5, 7.1]      0.87
sub-09       224       224      152  18+18           9 15.95-16.01  8.00 SOSOSOSOSOSO    99152     599       5.45       12.8 [8.8, 8.9, 8.2]      0.85
sub-10       224       224      152  18+18           9 15.95-16.00  8.00 OSOSOSOSOSOS   103985     641       5.49        7.8 [8.1, 8.1, 8.1]      0.82
sub-11       224       224      152  18+18           9 15.95-16.00  8.00 OSOSOSOSOSOS    89369     620       5.43       10.3 [8.7, 8.7, 8.2]      0.89
sub-12       224      
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json
nb=json.load(open('executed/aminoff-2015/reproduce_aminoff_2015.ipynb'))
for c in nb['cells']:
    t=c['metadata'].get('tags') or []
    if c['cell_type']=='code' and any(x.startswith('claim') for x in t):
        print('=====',t)
        for o in c['outputs']: print((''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))))
E
```

```
<persisted-output>
Output too large (43.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6f8a3c0a-c0ca-4aca-963e-cec6bc126f3f/tool-results/b4fgdofhl.txt

Preview (first 2KB):
===== ['claim:fig2b-association-main-effect']
p of the main effect of Association
                                    outcome  LH PPA  RH PPA  LH RSC  RH RSC  LH OPA  RH OPA
main                             reproduced  0.0418  0.0007  0.0305   0.005  0.0031  0.0006
FWE .01 only (O1 a)              reproduced  0.0314  0.0016  0.0778  0.0426  0.0163  0.0037
peak cluster (O2 b)              reproduced  0.0058  0.0138  0.0017  0.0028  0.0013  0.0002
FWE .01, cluster                 reproduced  0.0091  0.0129  0.1973  0.0258  0.0059  0.0005
percent signal (O4 b)            reproduced  0.0452  0.0007  0.0542  0.0056  0.0007  0.0007
p < .001 for all       partially reproduced  0.0633  0.0052  0.0486  0.0289  0.0122  0.0056
FreeSurfer labels                reproduced  0.0087  0.0003  0.1812  0.0034   0.005  0.0056
ordinary LS                      reproduced  0.0395  0.0007  0.0374  0.0027  0.0061  0.0007
without sub-01         partially reproduced  0.1169  0.0032  0.1322  0.0223  0.0036  0.0015
seed +1000                       reproduced  0.0421  0.0007  0.0014  0.0031  0.0027  0.0006
seed +2000                       reproduced  0.0395  0.0006  0.0249  0.0032  0.0026  0.0006
seed +3000                       reproduced  0.0281  0.0015  0.0015  0.0038  0.0022  0.0005
seed +4000                       reproduced  0.0334  0.0004  0.0387  0.0037  0.0025  0.0007
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat one.py; sed -n 14,60p build.py; grep -n "seed\|random\|THREAD\|registration(" ~/work/encore-registry/encore-registry/entries/aminoff-2015/scenes.py | head -60; ls -la --time-sort=yes sub-*.pkl 2>/dev/null | head -4; ls -la --time-style=full-iso ~/work/encore-registry/encore-registry/entries/aminoff-2015/scenes.py
```

```
import sys,time,resource,pickle,os; sys.path.insert(0,'entries/aminoff-2015'); import scenes as S,numpy as np
F=S.files(); at={k:S.read_atlas(k) for k in S.ATLAS}
sub=sys.argv[1]; t=time.time(); o=S.process(sub,F,at); print(sub,'time',time.time()-t,'GB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(o,open(os.environ['TMPDIR']+f'/{sub}.pkl','wb'))
print({k:v.shape for k,v in o['series'].items()},len(o['other']))
    code(src,f'claim:{i}')
    for m in more: code(m,f'claim:{i}')
    md(RESULT[i])
md(HEADER)
code('''
import os
os.environ.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS="1")
import multiprocessing as mp
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > rep.py <<'E'
import os,sys
os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS="1")
sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/aminoff-2015'))
import pickle, scenes as S
s,tag=sys.argv[1:]
import inspect
print(inspect.signature(S.process))
E
python rep.py sub-02 a; sed -n 1,120p tool 2>/dev/null; diff <(sed -n '/claim:fig2b-a/,$p' devout.txt) <(sed -n '/claim:fig2b-a/,$p' final.txt) | grep -c '^>'
```

**Agent calls Bash**

```bash
sed -n '/claim:fig2b-a/,/claim:lh-ppa-average/p' $TMPDIR/final.txt
```

```
(sub, F, atlases, seed_list=None, methods=('rwls', 'ols'))
315
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -n '/claim:lh-ppa-average/,$p' $TMPDIR/final.txt | head -c 28000
```

```
##### 13 ['claim:fig2b-association-main-effect']
p of the main effect of Association
                                    outcome  LH PPA  RH PPA  LH RSC  RH RSC  LH OPA  RH OPA
main                             repr  0.0418  0.0007  0.0305   0.005  0.0031  0.0006
FWE .01 only (O1 a)              repr  0.0314  0.0016  0.0778  0.0426  0.0163  0.0037
peak cluster (O2 b)              repr  0.0058  0.0138  0.0017  0.0028  0.0013  0.0002
FWE .01, cluster                 repr  0.0091  0.0129  0.1973  0.0258  0.0059  0.0005
percent signal (O4 b)            repr  0.0452  0.0007  0.0542  0.0056  0.0007  0.0007
p < .001 for all       partially repr  0.0633  0.0052  0.0486  0.0289  0.0122  0.0056
FreeSurfer labels                repr  0.0087  0.0003  0.1812  0.0034   0.005  0.0056
ordinary LS                      repr  0.0395  0.0007  0.0374  0.0027  0.0061  0.0007
without sub-01         partially repr  0.1169  0.0032  0.1322  0.0223  0.0036  0.0015
seed +1000                       repr  0.0421  0.0007  0.0014  0.0031  0.0027  0.0006
seed +2000                       repr  0.0395  0.0006  0.0249  0.0032  0.0026  0.0006
seed +3000                       repr  0.0281  0.0015  0.0015  0.0038  0.0022  0.0005
seed +4000                       repr  0.0334  0.0004  0.0387  0.0037  0.0025  0.0007

Outcome of the main rule: repr ; under the five seeds: ['repr', 'repr', 'repr', 'repr', 'repr']

##### 14 ['claim:fig2b-sp-above-na']
[... 150 more lines not kept]
```

```
##### 21 ['claim:lh-ppa-average-gradient']
                                  outcome     n       F    df       p   slope F_linear p_linear   up ends
main                       not repr  15.0  0.9066  56.0  0.4665   0.017   0.1658     0.69  7.0  7.0
FWE .01 only (O1 a)       no participants   NaN     NaN   NaN     NaN     NaN      NaN      NaN  NaN  NaN
one threshold per side     not repr  15.0   1.209  56.0  0.3172  0.0013   0.0013   0.9716  7.0  7.0
p < .05 for all            not repr   6.0  1.0061  20.0  0.4277  0.0369   0.3809   0.5641  3.0  3.0
5 voxels enough            not repr  15.0  0.9451  56.0  0.4448  0.0274   0.4374   0.5191  8.0  7.0
contiguous 5th (O8 a)      not repr  15.0  0.9194  56.0  0.4592  0.0118   0.1032   0.7528  7.0  8.0
scenes > baseline (O6 b)  no participants   NaN     NaN   NaN     NaN     NaN      NaN      NaN  NaN  NaN
percent signal (O4 b)      not repr  15.0  0.9221  56.0  0.4577  0.0036   0.0152   0.9035  7.0  7.0
FreeSurfer labels (O7)     not repr  10.0  0.5401  36.0  0.7072 -0.0141   0.0591   0.8134  5.0  5.0
ordinary LS                not repr  15.0  0.7128  56.0  0.5867  0.0166     0.15   0.7044  7.0  7.0
without sub-01             not repr  14.0  0.5432  52.0  0.7047  0.0238   0.2894   0.5997  7.0  7.0
seed +1000                 not repr  15.0  0.5491  56.0  0.7004  0.0327    0.699   0.4172  8.0  8.0
seed +2000                 not repr  15.0  0.5929  56.0  0.6692  0.0065   0.0218   0.8848  8.0  7.0
seed +3000                 not repr  15.0  0.8167  56.0    0.52 -0.0141   0.1173   0.7371  6.0  8.0
seed +4000                 not repr  15.0  0.6425  56.0  0.6345  0.0163   0.1976   0.6635  7.0  7.0

Outcome of the main rule: not repr ; under the five seeds: ['not repr', 'not repr', 'not repr', 'not repr', 'not repr']

[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; ls -la --time-style=full-iso sub-*.pkl | awk '{print $7,$9,$5}'; R=~/work/encore-registry/encore-registry; sed -n 355,535p $R/entries/aminoff-2015/scenes.py
diff <(venv/bin/python -m pip list 2>/dev/null || uv pip list -p venv/bin/python 2>/dev/null) <(uv pip list -p $R/executed/aminoff-2015/.venv/bin/python 2>/dev/null) | head -40; ls $R/executed/aminoff-2015/.venv/bin 2>&1 | head -3
```

```
20:17:43.907733266 sub-01.pkl 108567177
20:20:48.976749319 sub-02.pkl 108573811
20:20:52.710807902 sub-03.pkl 108573811
20:20:51.919795492 sub-04.pkl 108573811
20:20:55.342849196 sub-05.pkl 108573801
20:23:51.499610150 sub-06.pkl 108573801
20:23:56.111682090 sub-07.pkl 108573801
20:23:56.405686670 sub-08.pkl 108573811
20:23:58.508719428 sub-09.pkl 108573801
20:26:50.924451624 sub-10.pkl 108573811
20:26:53.123483643 sub-11.pkl 108573801
20:26:53.659491448 sub-12.pkl 108573811
20:26:56.697539779 sub-13.pkl 108573801
20:28:55.728439265 sub-14.pkl 108573811
20:28:56.693454732 sub-15.pkl 108573801
    import ants
    lps = np.diag([-1.0, -1, 1, 1]) @ aff
    sp = np.sqrt((lps[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(a, dtype=np.float32), origin=list(lps[:3, 3]), spacing=list(sp), direction=lps[:3, :3] / sp)

[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > rep.py <<'E'
import sys,os,pickle,time
sys.path.insert(0,'entries/aminoff-2015')
import scenes as S
s,tag=sys.argv[1:]; t=time.time()
F=S.files(); at={k:S.read_atlas(k) for k in S.ATLAS}
o=S.process(s,F,at,seed_list=S.seeds()[:1])
pickle.dump(o,open(f'{os.environ["TMPDIR"]}/rep-{s}-{tag}.pkl','wb')); print(s,tag,time.time()-t)
E
. venv/bin/activate
for a in "sub-02 a" "sub-02 b" "sub-12 a" "sub-12 b"; do python rep.py $a & done; wait
cat > cmp.py <<'E'
import pickle,sys,numpy as np
A,B=[pickle.load(open(f,'rb')) for f in sys.argv[1:3]]
def walk(a,b,p=''):
    if isinstance(a,dict):
        for k in a:
            if k in b: walk(a[k],b[k],f'{p}/{k}')
    elif isinstance(a,(list,tuple)) and not np.isscalar(a):
        for i,(x,y) in enumerate(zip(a,b)): walk(x,y,f'{p}/{i}')
    else:
        try:
            x,y=np.asarray(a),np.asarray(b)
            if x.dtype==object or x.dtype.kind in 'US': return
            if x.shape!=y.shape: print(p,'shape',x.shape,y.shape); return
            d=np.abs(x.astype(float)-y.astype(float)); n=(d>0).sum()
            if n: print(p,x.shape,'differ',n,'max',np.nanmax(d),'scale',np.nanstd(x.astype(float)))
        except Exception as e: print(p,type(a),e)
print('==',*sys.argv[1:3]); walk(A,B)
E
for s in sub-02 sub-12; do python cmp.py rep-$s-a.pkl rep-$s-b.pkl; python cmp.py rep-$s-a.pkl $s.pkl | cut -c1-170 | head -30; done; date -u
```

```
sub-12 a 108.83278679847717
sub-12 b 109.34896516799927
sub-02 b 112.35528516769409
sub-02 a 112.60606336593628
== rep-sub-02-a.pkl rep-sub-02-b.pkl
/series/(('exp', 1), 'visual') (224,) differ 224 max 0.05364990234375 scale 0.5841126253041983
/series/(('exp', 1), 'PPA') (224,) differ 224 max 0.0911407470703125 scale 0.4101915277856507
/series/(('exp', 2), 'visual') (224,) differ 224 max 0.0554962158203125 scale 0.7249445866243031
/series/(('exp', 2), 'PPA') (224,) differ 224 max 0.1164093017578125 scale 0.5121833129122411
/HO (96, 96, 31) differ 4032 max 96.0 scale 21.418108658667027
/FS (96, 96, 31) differ 7948 max 2035.0 scale 530.0237908373563
/mni_mask (97, 115, 97) differ 4438 max 1.0 scale 0.3997085873909138
/mni/SPID-NA (97, 115, 97) differ 410040 max 4.240648984909058 scale 0.285027846819689
/mni/scenes-objscr (97, 115, 97) differ 410039 max 11.723577976226807 scale 0.3430826662994795
/mni_ols/SPID-NA (97, 115, 97) differ 410040 max 4.197935342788696 scale 0.28686189920626315
/mni_ols/scenes-objscr (97, 115, 97) differ 410040 max 11.188264846801758 scale 0.33698877621152207
/mni_t1 (97, 115, 97) differ 961996 max 740.50048828125 scale 133.23184597671062
/brain (96, 96, 31) differ 1735 max 1.0 scale 0.4859589666663913
== rep-sub-02-a.pkl sub-02.pkl
/series/(('exp', 1), 'visual') (224,) differ 224 max 0.0233154296875 scale 0.5841126253041983
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; cat > det.py <<'E'
import sys,os,pickle,time,hashlib
sys.path.insert(0,'entries/aminoff-2015')
mode=sys.argv[1]
if mode=='envseed': os.environ['ANTS_RANDOM_SEED']='12345'
import scenes as S, numpy as np, ants
h=lambda a: hashlib.md5(np.ascontiguousarray(a).tobytes()).hexdigest()[:8]
tf=lambda f: h(ants.read_transform(f).parameters) if f.endswith('.mat') else h(ants.image_read(f).numpy())
F=S.files(); at=S.read_atlas('T1'); t1,ta,_=S.read_nifti(F[S.name('sub-12','T1')]['urls'][0])
o=pickle.load(open('rep-sub-12-a.pkl','rb'))
seed=S.seeds()[0] if mode!='small' else 7
print(mode,'seed',seed,'threads',os.environ['ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS'],flush=True)
r=S.Registration(t1,ta,o['mean'].astype(float),o['aff'],at)
print(mode,'N4',h(r.T.numpy()),'E',h(r.E.numpy()),'M',h(r.M.numpy()),flush=True)
for k in range(2):
    t=time.time(); r.fit(seed); print(mode,k,'rigid',tf(r.rig),'affine',tf(r.aff),'warp',tf(r.warp),round(time.time()-t,1),flush=True)
E
for m in plain plain2 envseed small; do python det.py $m & done; wait
python - <<'E'
import ants,inspect,re
s=inspect.getsource(ants.registration)
for i,l in enumerate(s.split('\n')):
    if re.search('seed|THREAD|thread',l): print(i,l)
E
date -u
```

```
plain seed 1726667864 threads 1
plain2 seed 1726667864 threads 1
envseed seed 1726667864 threads 1
small seed 7 threads 1
plain N4 91d3e92b E daf502ff M b21dfe7a
plain2 N4 91d3e92b E daf502ff M b21dfe7a
small N4 91d3e92b E daf502ff M b21dfe7a
envseed N4 91d3e92b E daf502ff M b21dfe7a
plain 0 rigid d3932fa7 affine e2f3cb0d warp 02c7d435 16.1
small 0 rigid 291488ac affine 53a0076a warp 1b699ce7 16.3
envseed 0 rigid d1bd75c2 affine b1c27350 warp da9f7b42 16.7
plain2 0 rigid 104c9876 affine 62fcd24c warp 3cf9205d 17.2
plain 1 rigid 071678b5 affine cbe6b4c7 warp 70552bd3 16.0
small 1 rigid 20e4ac9b affine 433c2864 warp 19f4e5e0 16.6
envseed 1 rigid d1bd75c2 affine b1c27350 warp da9f7b42 16.5
plain2 1 rigid a08ae11c affine 35657503 warp 9843afd0 16.6
1008     if ants.config._random_seed is not None:
1009         args.append("--random-seed")
1010         args.append(str(ants.config._random_seed))
Wed Dec 30 20:52:59 UTC 2026
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'E'
import ants,inspect,subprocess,os
d=os.path.dirname(ants.__file__)
print(open(d+'/config.py').read()[:2500])
print(subprocess.run(['grep','-rn','_random_seed\|set_ants_deterministic\|random_seed',d,'--include=*.py'],capture_output=True,text=True).stdout[:3000])
E
```

```
<stdin>:4: SyntaxWarning: invalid escape sequence '\|'

_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

[... 29 more lines not kept]
```

**Agent**

The supported call is `ants.set_ants_deterministic(True, seed)`. I'll fix the helper, then test it in separate processes: the same seed has to match, and different seeds have to differ.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; python - <<'E'
p='entries/aminoff-2015/scenes.py'
s=open(p).read()
s=s.replace('''        out = tempfile.mkdtemp() + "/"   # ANTs writes its transforms here
''','''        out = tempfile.mkdtemp() + "/"   # ANTs writes its transforms here
        ants.config.set_ants_deterministic(True, seed)   # registration() ignores a random_seed argument in antspyx 0.6
''')
assert s.count(', random_seed=seed')==2
s=s.replace(', random_seed=seed','')
open(p,'w').write(s)
d=open('det.py').read()
d=d.replace("if mode=='envseed': os.environ['ANTS_RANDOM_SEED']='12345'\n","").replace("seed=S.seeds()[0] if mode!='small' else 7","seed=S.seeds()[1 if mode=='other' else 0]")
d=d.replace("for k in range(2):\n    t=time.time(); r.fit(seed)","for k,sd in enumerate([seed,S.seeds()[2],seed]):\n    t=time.time(); r.fit(sd)").replace("print(mode,k,'rigid'","print(mode,sd,'rigid'")
open('det.py','w').write(d)
E
(python det.py p1 & python det.py p2 & python det.py other & executed= ; executed/aminoff-2015/.venv/bin/python det.py lockedenv & wait) | sort -k2,2 -k1,1 | grep rigid; date -u
```

```
lockedenv 1726667864 rigid 40850bae affine 2007a5c1 warp 2af4ee94 15.8
lockedenv 1726667864 rigid 40850bae affine 2007a5c1 warp 2af4ee94 16.1
p1 1726667864 rigid 40850bae affine 2007a5c1 warp 2af4ee94 15.9
p1 1726667864 rigid 40850bae affine 2007a5c1 warp 2af4ee94 16.2
p2 1726667864 rigid 40850bae affine 2007a5c1 warp 2af4ee94 15.8
p2 1726667864 rigid 40850bae affine 2007a5c1 warp 2af4ee94 16.6
other 1726668864 rigid a9c4a8e0 affine 02bed1e5 warp 55bd9adb 16.2
other 1726668864 rigid a9c4a8e0 affine 02bed1e5 warp 55bd9adb 17.7
lockedenv 1726669864 rigid 3c5cb413 affine 983edb13 warp ec865418 16.3
other 1726669864 rigid 3c5cb413 affine 983edb13 warp ec865418 16.9
p1 1726669864 rigid 3c5cb413 affine 983edb13 warp ec865418 16.7
p2 1726669864 rigid 3c5cb413 affine 983edb13 warp ec865418 17.2
Wed Dec 30 20:54:11 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cp executed/aminoff-2015/reproduce_aminoff_2015.ipynb $TMPDIR/unseeded1.ipynb; python tools/entry.py all entries/aminoff-2015 2>&1 | tail -4; cp executed/aminoff-2015/reproduce_aminoff_2015.ipynb $TMPDIR/seeded1.ipynb; . $TMPDIR/venv/bin/activate; python $TMPDIR/dump.py $TMPDIR/seeded1.ipynb 0 200 > $TMPDIR/s1.txt; date -u; sed -n '/15 participants in/p;/shift of the onsets/,/runs$/p' $TMPDIR/s1.txt; sed -n 13,19p /dev/null; sed -n '/^##### 5 /,/^##### 7 /p' $TMPDIR/s1.txt | cut -c1-190; sed -n '/^##### 11 /,/^##### 13 /p' $TMPDIR/s1.txt | head -c 9000
```

**Agent calls Bash**

```bash
sed -n '/claim:fig2b-a/,/claim:lh-ppa-average/p' $TMPDIR/s1.txt | head -c 28000
```

**Agent calls Bash**

```bash
sed -n '/claim:lh-ppa-average/,/claim:ppa-sub/p' $TMPDIR/s1.txt | head -c 28000
```

**Agent calls Bash**

```bash
sed -n '/claim:ppa-sub/,$p' $TMPDIR/s1.txt | head -c 28000
```

```
Installed kernelspec registry-aminoff-2015 in executed/aminoff-2015/.venv/share/jupyter/kernels/registry-aminoff-2015
0 error(s)
pass  reproduce_aminoff_2015.ipynb  (777 s)
Wed Dec 30 21:07:32 UTC 2026
15 participants in 11.6 min
visual labels, all blocks against fixation: mean r by shift of the onsets (s)
   {-24: 0.45, -20: 0.01, -16: -0.3, -12: -0.34, -8: -0.03, -4: 0.45, 0: 0.47, 4: 0.01, 8: -0.32, 12: -0.36, 16: -0.09, 20: 0.38, 24: 0.42} ; r > 0 at no shift in 30 of 30 runs
PPA labels, scenes against objects and scrambled: mean r by shift of the onsets (s)
   {-24: -0.04, -20: -0.03, -16: -0.01, -12: 0.03, -8: 0.09, -4: 0.13, 0: 0.13, 4: 0.08, 8: 0.03, 12: -0.03, 16: -0.06, 20: -0.06, 24: -0.06} ; r > 0 at no shift in 28 of 30 runs
##### 5 ['sanity']
visual labels, all blocks against fixation: mean r by shift of the onsets (s)
   {-24: 0.45, -20: 0.01, -16: -0.3, -12: -0.34, -8: -0.03, -4: 0.45, 0: 0.47, 4: 0.01, 8: -0.32, 12: -0.36, 16: -0.09, 20: 0.38, 24: 0.42} ; r > 0 at no shift in 30 of 30 runs

PPA labels, scenes against objects and scrambled: mean r by shift of the onsets (s)
   {-24: -0.04, -20: -0.03, -16: -0.01, -12: 0.03, -8: 0.09, -4: 0.13, 0: 0.13, 4: 0.08, 8: 0.03, 12: -0.03, 16: -0.06, 20: -0.06, 24: -0.06} ; r > 0 at no shift in 28 of 30 runs

##### 6 ['finding-truncated-run']
1.0.0: 56819712 bytes (listed 56819712), md5 matches the archive's: True; gzip stream complete: False
   the header says 224 volumes; the file holds 132.0

[... 97 more lines not kept]
```

```
##### 13 ['claim:fig2b-association-main-effect']
p of the main effect of Association
                                    outcome  LH PPA  RH PPA  LH RSC  RH RSC  LH OPA  RH OPA
main                             repr  0.0303  0.0009  0.0023  0.0035  0.0036  0.0007
FWE .01 only (O1 a)              repr  0.0229  0.0018  0.0903  0.0396   0.017   0.004
peak cluster (O2 b)              repr  0.0062  0.0114  0.0019  0.0019  0.0012  0.0003
FWE .01, cluster                 repr  0.0098  0.0109  0.2051  0.0257  0.0055  0.0007
percent signal (O4 b)            repr  0.0326  0.0008  0.0021  0.0038  0.0009  0.0008
p < .001 for all       partially repr  0.0778  0.0088  0.0468  0.0214  0.0099  0.0051
FreeSurfer labels                repr  0.0177   0.001  0.2201  0.0015  0.0028  0.0035
ordinary LS                      repr  0.0292   0.001  0.0032   0.002  0.0069  0.0007
without sub-01         partially repr  0.0858  0.0037  0.0093  0.0155  0.0045  0.0017
seed +1000                       repr  0.0356  0.0004  0.0024   0.004  0.0021  0.0006
seed +2000                       repr  0.0314  0.0013  0.0348   0.004  0.0022  0.0005
seed +3000                       repr  0.0329  0.0009  0.0015  0.0032  0.0032  0.0006
seed +4000                       repr  0.0292  0.0004  0.0242  0.0034  0.0028  0.0008

Outcome of the main rule: repr ; under the five seeds: ['repr', 'repr', 'repr', 'repr', 'repr']

##### 14 ['claim:fig2b-sp-above-na']
[... 151 more lines not kept]
```

```
##### 21 ['claim:lh-ppa-average-gradient']
                                  outcome     n       F    df       p   slope F_linear p_linear   up ends
main                       not repr  15.0  0.8086  56.0  0.5249  0.0082   0.0397    0.845  8.0  7.0
FWE .01 only (O1 a)       no participants   NaN     NaN   NaN     NaN     NaN      NaN      NaN  NaN  NaN
one threshold per side     not repr  15.0  0.5075  56.0  0.7304  0.0021   0.0035   0.9537  7.0  7.0
p < .05 for all            not repr   6.0  0.9374  20.0  0.4625  0.0363   0.4101   0.5501  3.0  3.0
5 voxels enough            not repr  15.0  1.0081  56.0  0.4111  0.0167   0.1467   0.7075  7.0  7.0
contiguous 5th (O8 a)      not repr  15.0  0.7736  56.0   0.547  0.0013    0.001   0.9752  8.0  8.0
scenes > baseline (O6 b)  no participants   NaN     NaN   NaN     NaN     NaN      NaN      NaN  NaN  NaN
percent signal (O4 b)      not repr  15.0  0.7955  56.0  0.5331 -0.0016    0.003   0.9572  8.0  7.0
FreeSurfer labels (O7)     not repr  10.0  0.5541  36.0  0.6973 -0.0267   0.1612   0.6974  5.0  5.0
ordinary LS                not repr  15.0  0.6455  56.0  0.6323  0.0075   0.0312   0.8624  9.0  7.0
without sub-01             not repr  14.0  0.5405  52.0  0.7066    0.01   0.0505   0.8257  8.0  7.0
seed +1000                 not repr  15.0  0.7465  56.0  0.5645  0.0214   0.3121   0.5852  8.0  7.0
seed +2000                 not repr  15.0  0.9772  56.0  0.4274 -0.0293   0.2902   0.5986  7.0  7.0
seed +3000                 not repr  15.0  0.8765  56.0  0.4839  -0.012   0.1048   0.7509  7.0  7.0
seed +4000                 not repr  15.0  0.6354  56.0  0.6394  0.0489   1.1487   0.3019  9.0  8.0

Outcome of the main rule: not repr ; under the five seeds: ['not repr', 'not repr', 'not repr', 'not repr', 'not repr']

[... 145 more lines not kept]
```

```
##### 29 ['claim:ppa-subregion-voxel-counts']
                                  outcome     LH     RH  LH_2mm RH_2mm     p_LH     p_RH   middle_larger          p_ends
main                       not repr   39.5   34.5    59.2   51.7  0.00548  0.00171  [False, False]  [0.741, 0.052]
FWE .01 only (O1 a)       no participants    NaN    NaN     NaN    NaN      NaN      NaN             NaN             NaN
one threshold per side     not repr  205.1  154.4   307.6  231.6      0.0      0.0  [False, False]      [0.0, 0.0]
p < .05 for all            not repr   93.6  107.3   140.4  160.9      0.0      0.0  [False, False]    [0.006, 0.0]
5 voxels enough            not repr   32.6   28.1    48.9   42.2  0.00023  0.00005  [False, False]    [0.8, 0.015]
contiguous 5th (O8 a)      not repr  926.1  446.8  1389.2  670.2  0.00075  0.01812  [False, False]  [0.034, 0.093]
scenes > baseline (O6 b)  no participants    NaN    NaN     NaN    NaN      NaN      NaN             NaN             NaN
percent signal (O4 b)      not repr   39.5   34.5    59.2   51.7  0.00548  0.00171  [False, False]  [0.741, 0.052]
FreeSurfer labels (O7)     not repr   25.3   24.1    37.9   36.1  0.00032  0.09997  [False, False]  [0.006, 0.086]
ordinary LS                not repr   39.5   34.5    59.2   51.7  0.00548  0.00171  [False, False]  [0.741, 0.052]
without sub-01             not repr   38.9   34.2    58.3   51.4  0.00875  0.00136  [False, False]  [0.692, 0.046]
seed +1000                 not repr   39.7   34.5    59.5   51.8  0.01026  0.00204  [False, False]  [0.692, 0.059]
seed +2000                 not repr   38.7   34.7    58.0   52.0  0.00568  0.00209  [False, False]  [0.702, 0.059]
seed +3000                 not repr   41.4   34.8    62.1   52.2  0.00847  0.00151  [False, False]  [0.946, 0.067]
seed +4000                 not repr   42.3   33.3    63.5   49.9   0.0046  0.00073  [False, False]   [0.996, 0.04]

Outcome of the main rule: not repr ; under the five seeds: ['not repr', 'not repr', 'not repr',
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n '/O1/,/O8/p' claims/aminoff-2015.yaml | head -75; sed -n 656,716p claims/aminoff-2015.yaml; sed -n 756,763p claims/aminoff-2015.yaml; sed -n 779,790p claims/aminoff-2015.yaml; sed -n 818,850p claims/aminoff-2015.yaml
```

```
# O1 ROI threshold. "Typically" FWE p < .01 implies exceptions that are not listed. Readings: (a) FWE
#    p < .01 for everyone, a participant without an ROI left out of it; (b) FWE p < .01, and a looser
#    threshold only for a participant whose ROI is empty at that level. The reported degrees of
#    freedom (14 in every ROI) show that all 15 participants had all six ROIs, which favours (b). The
#    looser level is not given.
# O2 ROI borders. How significant voxels were assigned to PPA, RSC and OPA is not stated. Readings: (a)
#    all significant voxels inside an anatomical mask of the region; (b) the contiguous cluster
#    that holds the region's peak, cut where it would run into another ROI.
# O3 FDR in the group maps. Readings: (a) voxel-wise FDR; (b) the topological (peak) FDR that SPM8 also
#    offers. "FDR correction of q < .05, minimum cluster size k = 10" reads most directly as (a).
# O4 Beta scale. Readings: (a) raw beta values, as the Methods say; (b) betas as percent signal
#    change, which MarsBaR can give.
# O5 Sidedness of the paired comparisons and correlations is not stated. The p-values printed for the
#    pattern t-tests are the two-sided ones for their t(14), and those for the learning correlations
#    are close to the two-sided ones for 15 participants, so two-sided is used throughout. SPM group
#    maps are one-sided t contrasts by construction.
# O6 Mask of the PPA subregions. The Methods mask with scenes versus objects in the localizer. The
#    Results say that scenes versus baseline captured the scene-related activity before the PHC was
#    mapped, and call the localizer contrast "scenes versus objects/scrambled", although the localizer
#    had no scrambled condition. Main reading (a) the Methods; variant (b) voxels that must also be
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^##### 4 /,/^##### 5 /p' $TMPDIR/s1.txt | cut -c1-175; sed -n 275,289p ~/work/encore-registry/encore-registry/claims/aminoff-2015.yaml; grep -n "random\|seed\|assum" ~/work/encore-registry/encore-registry/entries/aminoff-2015/scenes.py | head -40; cat ~/work/encore-registry/encore-registry/papers/datasets/aminoff-2015.yaml
```

```
##### 4 ['sanity']
participants.tsv: 15 people, columns ['participant_id', 'sex', 'age'], 12 female, age 18 to 33, mean 24.3 (paper: 15, 12 female, 18 to 33, mean 24)

   sub  vol_run1  vol_run2  vol_loc blocks  conditions     block_s gap_s   loc_blocks  in_mask  signal  loc_FWE_t  loc_t_max     loc_FWHM_mm  r_T1_MNI
sub-01       132       224      152  18+18           9 15.57-16.00  8.00 SOSOSOSOSOSO    95461    1836       5.45        9.6 [8.5, 8.4, 8.5]      0.88
sub-02       224       224      152  18+18           9 15.63-15.99  8.00 OSOSOSOSOSOS   109801     690       5.50        7.0 [8.4, 8.4, 7.7]      0.84
sub-03       224       224      152  18+18           9 15.62-15.99  8.00 SOSOSOSOSOSO    92605     583       5.46        8.4 [8.3, 8.4, 7.6]      0.90
sub-04       224       224      152  18+18           9 15.94-16.00  8.00 OSOSOSOSOSOS    88243     581       5.45       10.4 [8.2, 8.3, 8.0]      0.86
sub-05       224       224      152  18+18           9 15.96-15.99  8.00 SOSOSOSOSOSO    96624     578       5.45        8.2 [8.8, 8.8, 8.1]      0.85
sub-06       224       224      152  18+18           9 15.74-15.99  8.00 OSOSOSOSOSOS    91945     566       5.45        6.2 [8.5, 8.6, 8.0]      0.90
sub-07       224       224      152  18+18           9 15.95-16.00  8.00 SOSOSOSOSOSO    99223     743       5.43       13.5 [9.0, 9.0, 8.4]      0.82
sub-08       224       224      152  18+18           9 15.95-16.00  8.00 SOSOSOSOSOSO    96904     598       5.47       13.1 [8.5, 8.5, 7.1]      0.87
sub-09       224       224      152  18+18           9 15.95-16.01  8.00 SOSOSOSOSOSO    99152     599       5.45       12.8 [8.8, 8.9, 8.2]      0.85
sub-10       224       224      152  18+18           9 15.95-16.00  8.00 OSOSOSOSOSOS   103985     641       5.49        7.8 [8.1, 8.1, 8.1]      0.82
sub-11       224       224      152  18+18           9 15.95-16.00  8.00 OSOSOSOSOSOS    89369     620       5.43       10.3 [8.7, 8.7, 8.2]      0.89
sub-12       224    
[... 47 more lines not kept]
```

**Agent**

Now I'll rewrite the results from the seeded run and create the README and the attempt record. Then I'll start the final clean run.

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate
python - <<'E'
s=open('texts.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("In 27 of 30 single\nruns","In 28 of 30 single\nruns")
r("(733 voxels on average on the left)","(734 voxels on average on the left)")
r("and each result is repeated under the four further seeds.","and each result is repeated under the four further seeds. The seed is set in ANTs' own configuration, as\n`ants.registration` ignores a `random_seed` argument in this version.")
r(". Taken as they are, that participant shows no scene-selective voxel.",".")
i=s.index("RESULT={"); j=s.index("BLOCKED='''")
new = r"""RESULT={
'fig2b-association-main-effect':'''**Result: reproduced.** The effect of Association is significant in left PPA (F(3,42) = 3.27, p = .030), right RSC (5.28, p = .004), left
OPA (5.26, p = .004) and right OPA (6.89, p < .001), as the criterion asks. It is also significant in right PPA (6.67) and left RSC (5.71), which the
paper calls marginal. All claims-file readings and all five seeds agree. At p < .001 for everyone, or without `sub-01`, left PPA falls to
p = .08 or .09 and the outcome would be partially reproduced, so it is marked as resting on the threshold rule.''',
'fig2b-sp-above-na':'''**Result: partially reproduced.** SP is above NA in all six regions and significantly so in five. In left PPA the difference is
+0.30 with p = .080. With regions taken as the cluster around the peak (O2 b) all six are significant (p = .0005 to .035). Every other rule
and all five seeds give three to five regions (left PPA p .079 to .090 over the seeds). The adopted reading, all significant voxels in the
region, is an assumption.''',
'fig2b-spid-above-na':'''**Result: reproduced.** SPID is above NA in left PPA (+0.46, p = .011), right PPA (+0.34, p = .003), right RSC (+0.30, p = .022), left OPA (+0.43,
p = .008) and right OPA (+0.38, p < .001), and not significantly in left RSC (+0.21, p = .12), as the paper has it. All five seeds agree. With peak
clusters left RSC is significant too (p = .049), and at p < .001 for everyone right RSC is not (p = .075); either would be partially reproduced.''',
'fig2b-id-not-above-na':'''**Result: not reproduced.** ID is numerically above NA in all six regions, as in the paper, but the difference is also significant in some. With
the criterion's own rule, FWE p < .01, these are right PPA (+0.32, p = .007, 13 participants) and right OPA (+0.29, p = .021, 12
participants). With the main rule they are both PPAs and both OPAs (p = .014 to .044), under all five seeds. The one rule that finds no significant region
is p < .001 for everyone, where left PPA has p = .054 and right OPA p = .051. The differences are about as large as those for SP in
the PPA and OPA.''',
'fig2b-no-roi-prefers-na':'''**Result: reproduced.** None of the 18 mean differences from NA is negative under any rule or seed. The smallest under the main rule is ID in left
RSC, +0.15.''',
'pattern-association-scene-correlation':'''**Result: reproduced.** The association pattern correlates with the scene pattern in left PPA (mean r .23, paper .17), right PPA (.15,
.15), right RSC (.15, .15), left OPA (.22, .23) and right OPA (.22, .16), with p from .0003 to .043. In left RSC it is .06 (paper .08), with p = .25. All six
means are within tolerance. All five seeds agree. Right PPA is the weak point (p = .043; .018 to .043 over the seeds). With FWE p < .01 for everyone
(13 participants, p = .052), ordinary least squares (.062) or without `sub-01` (.051) it is not significant, and with FreeSurfer labels neither it nor right OPA is, each
of which would be partially reproduced. The outcome rests on how regions are drawn.''',
'pattern-scenes-over-objects':'''**Result: partially reproduced.** The association patterns resemble the scene pattern more than the object pattern in left PPA (p = .023),
right RSC (p = .002) and right OPA (p = .016), but not in right PPA (+0.05, p = .39). Left RSC is not significant (p = .11) and left OPA is
(p < .001). No rule and no seed gives all of the four regions the paper names, and none gives right PPA.''',
'lh-ppa-average-gradient':'''**Result: not reproduced.** In left PPA average activity shows no interaction of Association and Subregion (F(4,56) = 0.81, p = .52) and no linear
change of SP minus ID (F(1,14) = 0.04, p = .85). No rule or seed gives either test. SP minus ID is largest in the most posterior section
(+0.15), but does not rise steadily.''',
'rh-ppa-average-no-gradient':'''**Result: reproduced.** The interaction is not found in right PPA (F(4,56) = 1.48, p = .22; linear contrast p = .35), nor under any rule that leaves enough
participants, nor under any seed (smallest p .15). As the left PPA shows no interaction here either, this absence does not
separate the hemispheres.''',
'fig3a-lh-pattern-gradient':'''**Result: partially reproduced.** SP minus ID in similarity to scenes rises from -0.11 in the most anterior section to +0.13 in the most
posterior. The linear trend is significant (F(1,14) = 7.42, p = .016; paper 7.57), and the omnibus interaction is not (F(4,56) = 1.67,
p = .17; paper 2.69, p < .04). The five seeds give the same (trend p .006 to .044, interaction p .076 to .35). One threshold per side gives both tests
(p = .024 and .026); the contiguous fifth section and the FreeSurfer labels give neither. The outcome rests on the rule for the sections.''',
's1fig-rh-pattern-no-interaction':'''**Result: reproduced.** The linear trend is not significant in right PPA (F(1,14) = 2.20, p = .16; paper 1.22), nor is the interaction (p = .19). The five
seeds agree (trend p .14 to .27). The slope has the same sign as on the left and most of its size (0.049 against 0.060), so this is weak
evidence for a difference between hemispheres.''',
's1fig-rh-spatial-gradient':'''**Result: partially reproduced.** The correlation of the SP and scene patterns in right PPA is .02, -.04, .05, .05 and .13 (Fisher z) from anterior to
posterior. It is higher at the posterior than at the anterior end, but does not fall at every step, and the trend is not
significant (p = .22). The five seeds agree, and no rule gives a rise at every step.''',
'fig3b-cumulative-extent':'''**Result: reproduced.** From the posterior end SP minus ID is +0.126, 0.100, 0.064, 0.044 and 0.016 as sections are added, and from the anterior end
-0.108, -0.052, -0.053, -0.034 and 0.016. Both ends are the extremes and the whole PPA is near zero. All five seeds agree, in one of them by 0.001 only
(0.101 against 0.100 for two sections). With one threshold per side, sections of 5 voxels or the contiguous fifth section, two posterior
sections or more exceed one, which would be partially reproduced, so the outcome rests on the rule for the sections.''',
'fig3a-gradient-within-halves':'''**Result: reproduced.** SP minus ID is -0.108, -0.055, 0.002, 0.079 and 0.126 from anterior to posterior, so the preference for SP is
largest in the last section and that for ID in the first. This is seed sensitive. Seeds +1000 and +3000 agree. Seed +2000 (-0.096, -0.104, -0.005, 0.057,
0.108) keeps only the posterior half, and seed +4000 (-0.064, -0.078, -0.043, 0.121, 0.101) neither, which would be partially and not
reproduced. Neighbouring sections differ by less than the standard errors of their means.''',
'gradient-individual-participants':'''**Result: reproduced.** The trend has the group's sign in 13 of 15 participants (one-sided sign test p = .004), and the two end sections
compare the same way in 12 of 15 (p = .018). This is seed sensitive. The trend holds in 13, 13, 13 and 11 participants under the four other seeds, and the ends in 11, 12, 12 and 10, so
the last seed would give not reproduced (11 of 15, p = .059). With one threshold per side, the contiguous fifth section or FreeSurfer
labels neither reading is significant, so the outcome also rests on the rule for the sections.''',
'ppa-subregion-voxel-counts':'''**Result: not reproduced.** The sections hold 39.5 voxels on average on the left and 34.5 on the right, where the paper has 127 and 141. On a 2 mm grid
they are 59 and 52. The counts differ over sections (p = .005 and .002), but the middle sections are not the larger ones. No rule gives both means and
none gives larger middle sections, so the paper drew its sections in a way not tried here.''',
'fig2a-overlap-scene-regions':'''**Result: not reproduced.** No voxel is significant for SPID against NA under either reading of the FDR or any seed, so no overlap can be found. The
scene map has 7747 voxels, in all six regions. The SPID effect is there below the threshold: 0.96% of voxels pass p < .001 where chance gives
0.10%, and at that uncorrected level they overlap the scene map in all five regions, with 1 voxel in left RSC against 21 in right RSC, the
paper's pattern. With 6 mm smoothing in place of 4 mm the FDR is passed and all five regions overlap. The failure is one of the corrected
threshold and is sensitive to details of the processing.''',
'fig2a-overlap-other-regions':'''**Result: not reproduced.** The SPID map has no significant voxel under either reading of the FDR, so there is no overlap in any of the four
regions. At p < .001 without correction, and with 6 mm smoothing, there is overlap in the fusiform gyrus (53 and 47 voxels) and the cerebellum (10 and 19), and none in the
inferior temporal gyrus or the calcarine sulcus.''',
'scenes-more-extensive':'''**Result: reproduced.** The scene map has more significant voxels than the SPID map under both readings of the FDR, 7747 against 0 (voxel-wise)
and 91 against 0 (peak), and under all five seeds. No ratio can be given, as the SPID map is empty. Against the SPID map at p < .001 without
correction (1677 voxels) the scene map is 4.6 times as large.''',
'spid-unique-regions':'''**Result: not reproduced.** The SPID map has no significant voxel under either reading of the FDR or any seed. At p < .001 without correction four of the
five regions hold SPID voxels that are not in the scene map, but only 5 in the insula and none in the dorsal anterior cingulate.''',
"""
old=s[i:j]; k=old.index("'tables2-missed")
s=s[:i]+new+old[k:]+s[j:]
open('texts.py','w').write(s)
E
python build.py && echo built
cat > mk.py <<'E'
import os,sys,re,yaml
R=''
claims=[c['id'] for c in yaml.safe_load(open(R+'claims/aminoff-2015.yaml'))['claims']]
exec(open('texts.py').read())
NB='reproduce_aminoff_2015.ipynb'
flat=lambda t: re.sub(r'\s+',' ',re.sub(r'^\*\*Result:.*?\*\*\s*','',t)).strip()
pre="SPM8's realignment, GLM and the rWLS toolbox are re-implemented in Python, and coregistration and normalization are done with ANTs."
short="sub-01 run 1 holds 132 of 224 volumes in the archive; the notebook also gives the result without sub-01."
roi="Assumed, as the paper does not say which looser threshold was used where a participant had no region at FWE p < .01 (O1 b) or how regions were bordered (O2 a). A region with fewer than 10 voxels takes the first of FWE .05, p < .001, .01 and .05 that gives 10, inside Harvard-Oxford labels. The reported 14 degrees of freedom support a looser threshold. Fixed before the contrasts were looked at."
lab="The paper names no atlas for the borders of PPA, RSC and OPA; Harvard-Oxford labels are used, and FreeSurfer labels as a variant."
sec="Assumed, as the paper does not give the threshold, the labelling procedure or the extent of the lingual section (O1, O7 b, O8 b), and no participant has all five sections at FWE p < .01. Each section is loosened by itself where it has fewer than 10 voxels, and the fifth is limited to the lingual gyrus label. Fixed from the localizer and voxel counts, before the contrasts were looked at."
maps="Contrast images are warped and smoothed after the model in place of the images before it, which is the same for least squares but for the image weights."
tab="Only runs 1 and 2 are in the dataset; the part on runs 3 to 6 is not tested."
SEC={'lh-ppa-average-gradient','rh-ppa-average-no-gradient','fig3a-lh-pattern-gradient','s1fig-rh-pattern-no-interaction','s1fig-rh-spatial-gradient','fig3b-cumulative-extent','fig3a-gradient-within-halves','gradient-individual-participants','ppa-subregion-voxel-counts'}
MAPS={'fig2a-overlap-scene-regions','fig2a-overlap-other-regions','scenes-more-extensive','spid-unique-regions'}
MEAS={'pattern-association-scene-correlation':[.232,.150,.063,.149,.215,.217],'ppa-subregion-voxel-counts':[39.5,34.5],'tables2-missed-trials-runs-1-2':[.667,.8]}
outs=[]
for i in claims:
    o=OUT[i]; d=dict(claim=i,outcome=o[0])
    if o[0]=='blocked':
        runs=i.startswith('figs2')
        d.update(blocked_by='data_missing',notebook=NB,output='finding-missing-data',notes="Needs experimental runs 3 to 6, which are not in the dataset. It holds runs 1 and 2 only." if runs else "Needs each participant's score in the tests of learning. The dataset has no such score; participants.tsv holds sex and age only, and the paper names no other deposit.")
    else:
        d.update(notebook=NB,output='claim:'+i)
        if i in MEAS: d['measured']=MEAS[i]
        if len(o)>1: d['assumed']=True
        if len(o)>2: d['seed_sensitive']=True
        d['notes']=flat(RESULT[i])
        if i=='tables2-missed-trials-runs-1-2': d['notes']+=' The values under measured are those of reading (a).'
        if i=='tables3-movement-runs': d['notes']+=' No list of measured values is given, as two of the six expected values are for run 6.'
        if i.startswith('table'): d['deviations']=[tab]+([pre,short] if '3' in i[:7] else [])
        elif i in MAPS: d['deviations']=[pre,maps,short]
        elif i in SEC: d['deviations']=[sec,pre,short]
        else: d['deviations']=[roi if d.get('assumed') else lab+" The notebook gives the result under each rule for the threshold.",pre,short]
    outs.append(d)
f=lambda kind,about,statement,severity=None,output=None,versions=None: {k:v for k,v in dict(kind=kind,about=about,severity=severity,statement=statement,notebook=NB if output else None,output=output,versions=versions).items() if v}
V=['5b4f3968a2fbf1001d88ad0b','1.0.0']
finds=[
f('format_error','data',"sub-01's image file of experimental run 1 (task-picturemanualresponse_run-01_bold.nii.gz) is cut off. Its gzip stream ends early, and it holds 132 of the 224 volumes its header states. Its size and MD5 match the archive's own, so the file was cut before the upload.",'major','finding-truncated-run',V),
f('metadata_error','data',"The localizer events of sub-06 are not in order of time, and their durations were computed from the wrong order. Four are negative, one of them -259 s, and 27 of 192 picture rows are longer than 2.1 s. The onsets are intact, so sorting by onset and taking each duration from the next onset restores the 12 blocks. It is the only one of 45 events files out of order.",'major','finding-events-order',V),
f('data_missing','data',"The dataset holds runs 1 and 2 of the six experimental runs, and no result of the tests of learning. Eight of the 30 claims cannot be tested, and two only in part.",'major','finding-missing-data'),
f('metadata_insufficient','data',"The events columns are not described (no events.json and no README). The codes of block_kind are not explained (NC is the paper's NA, wkobj its objects), and one column is named stim_n/ame. fixation_kind has two green trials per block, which participants answered in 1057 of 1080 cases, while the paper says the cross turned from green to red; the responses show that green marks the change to detect.",'minor','finding-event-codes'),
f('other','data',"The two experimental runs of sub-01 have 36 slices, of which 5 are empty. The other runs checked have 31, as the paper states.",'minor','finding-empty-slices'),
f('paper_inconsistency','paper',"The Methods give 10 s of fixation between the experimental blocks. The events have 8.00 s in every run, and only 8 s fits 18 blocks of 16 s in the 224 volumes."),
f('paper_inconsistency','paper',"The Results call the localizer contrast scenes versus objects/scrambled, while the Methods describe a localizer with scenes and objects only. The localizer events hold no scrambled images."),
f('methods_unavailable','paper',"Questions for the authors on the regions. Which threshold was used for a participant without a region at FWE p < .01, and for whom? In this data 2 to 9 of 15 participants lack a given region at that level. How were the borders of PPA, RSC and OPA drawn?"),
f('methods_unavailable','paper',"Questions for the authors on the PPA subregions. At what threshold were the localizer voxels taken, how far did the fifth, lingual section reach, and in which voxel size were the subregions counted? In this data no participant has all five at FWE p < .01, and no rule tried gives the 127 and 141 voxels of the paper."),
f('methods_unavailable','paper',"Questions for the authors on the group maps. Was the FDR voxel-wise or topological, and over which search volume? In this data no voxel of SPID against NA passes either at 4 mm smoothing."),
f('methods_unavailable','paper',"Question for the authors. By what measure was the gradient highly reliable in individual participants?"),
]
rec=dict(schema_version=3,id='aminoff-2015-01',datasets=[dict(archive='openneuro',id='ds000149',version='1.0.0',doi='10.18112/openneuro.ds000149.v1.0.0',relation='primary')],
 paper='doi:10.1371/journal.pone.0128840',date='2026-12-30',entry='aminoff-2015',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52824870360')),
 inputs=[dict(what="Template T1 image and brain mask in MNI space (MNI152NLin2009cAsym, 2 mm for the group maps), used to register each participant.",source="TemplateFlow S3 bucket, tpl-MNI152NLin2009cAsym, object versions r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd (T1) and BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A (mask)"),
 dict(what="Harvard-Oxford (lateralized, 25%) and FreeSurfer (aparc+aseg) labels in the same space, used to name regions. The paper names no atlas.",source="TemplateFlow S3 bucket, tpl-MNI152NLin2009cAsym, object versions W.ZKY8GldsM2JbWe5GfBi61jFl_VeQJH (Harvard-Oxford) and GiN4UR.E3ZDBXbPCkYyAoWs.s8.5WtEm (FreeSurfer)")],
 outcomes=outs,findings=finds)
os.makedirs(R+'attempts',exist_ok=True)
yaml.safe_dump(rec,open(R+'attempts/aminoff-2015-01.yaml','w'),sort_keys=False,width=100,allow_unicode=True)
readme=f'''# Aminoff & Tarr (2015) from OpenNeuro ds000149

Tests the fMRI findings of [Aminoff & Tarr (2015)](https://doi.org/10.1371/journal.pone.0128840) on
[OpenNeuro ds000149](https://openneuro.org/datasets/ds000149/versions/1.0.0), snapshot 1.0.0. It holds two of the six
experimental runs, a scene localizer and a T1 image of the 15 participants. Runs 3 to 6 and the tests of learning are not in it.

{TABLE}

{SENT}

"On an assumption" means that the outcome rests on a rule for the regions or subregions that the paper does not give. "Seed
sensitive" means that another seed of the image registration gives another outcome.

Checks of the data: participants, blocks and conditions match the paper; no functional file is deposited twice; the images follow the
events in visual cortex in all 30 experimental runs; the T1 images match the template after registration.

- `reproduce_aminoff_2015.ipynb`: the analysis, about 13 minutes with four processes, most of it reading and modelling the images.
- `scenes.py`: reading the files, realignment, the models, registration, regions and tests. Other notebooks on this dataset can
  import it.

The attempt record is [`attempts/aminoff-2015-01.yaml`](../../attempts/aminoff-2015-01.yaml).
'''
open(R+'entries/aminoff-2015/README.md','w').write(readme)
for p in ('attempts/aminoff-2015-01.yaml','entries/aminoff-2015/README.md','entries/aminoff-2015/scenes.py','entries/aminoff-2015/reproduce_aminoff_2015.ipynb','entries/aminoff-2015/entry.yaml'):
    t=open(R+p).read(); print(p,len(t),re.findall(r'.{25}(?:—|–|\\u2014|\\u2013|\brather\b).{10}',t)[:5])
E
python mk.py; grep -n "ATLAS\|versionId\|res-0" ~/work/encore-registry/encore-registry/entries/aminoff-2015/scenes.py | head; python - <<'E'
import re;s=open('/tmp/claude-1001/s1.txt').read()
i=s.index("finding-empty-slices");print(s[i:i+500])
E
cd ~/work/encore-registry/encore-registry; sed -i 's/runtime_minutes: 15/runtime_minutes: 13/' entries/aminoff-2015/entry.yaml; python3 tools/entry.py check entries/aminoff-2015 | tail; date -u
```

```
built
attempts/aminoff-2015-01.yaml 32652 []
entries/aminoff-2015/README.md 3130 []
entries/aminoff-2015/scenes.py 37910 []
entries/aminoff-2015/reproduce_aminoff_2015.ipynb 72935 []
entries/aminoff-2015/entry.yaml 907 []
338:ATLAS = {
339:    "T1": ("res-02_T1w.nii.gz", "r_5ZfMndtNo.0OgO7HHFtCQnEQcH7Hpd", "fd572b03d10cc9ead895bcc0a183542a"),
340:    "brain": ("res-02_desc-brain_mask.nii.gz", "BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A", "8c65c6e5da2c361baa571cb39431f34c"),
341:    "HO": ("res-01_atlas-HOCPAL_desc-th25_dseg.nii.gz", "W.ZKY8GldsM2JbWe5GfBi61jFl_VeQJH", "ff7499843763e443c1bc92abf1b66cff"),
342:    "FS": ("res-01_seg-aparcaseg_dseg.nii.gz", "GiN4UR.E3ZDBXbPCkYyAoWs.s8.5WtEm", "b1bd84b8ca1c011eb46c69840701d79d"),
348:    n, v, md5 = ATLAS[k]
349:    raw = _get(TF + n, params={"versionId": v}).content
finding-empty-slices']
sub-01 ('exp', 1) slices 36 of which empty 5 (paper: 31 slices)

sub-01 ('exp', 2) slices 36 of which empty 5 (paper: 31 slices)

sub-01 ('loc', 1) slices 31 of which empty 0 (paper: 31 slices)

[... 10 more lines not kept]
```

**Agent**

The text and records are in place, with 0 check errors. I'm starting the final clean run, then comparing its numbers with the previous run's to check that the notebook repeats.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -i 's/so the file was cut before the upload\./so the archive holds the file as it was deposited./' $TMPDIR/mk.py; (cd $TMPDIR; . venv/bin/activate; python mk.py >/dev/null)
python3 tools/entry.py all entries/aminoff-2015 2>&1 | tail -3
. $TMPDIR/venv/bin/activate; python $TMPDIR/dump.py executed/aminoff-2015/reproduce_aminoff_2015.ipynb 0 200 > $TMPDIR/s2.txt; echo "diff between the two seeded runs:"; diff $TMPDIR/s1.txt $TMPDIR/s2.txt; date -u
python - <<'E'
import json
nb=json.load(open('executed/aminoff-2015/reproduce_aminoff_2015.ipynb'));import base64,os;n=0
for c in nb['cells']:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}):
            n+=1; open(f"{os.environ['TMPDIR']}/fig{n}.png",'wb').write(base64.b64decode(o['data']['image/png']))
print(n,'figures')
E
```

```
Installed kernelspec registry-aminoff-2015 in executed/aminoff-2015/.venv/share/jupyter/kernels/registry-aminoff-2015
0 error(s)
pass  reproduce_aminoff_2015.ipynb  (783 s)
diff between the two seeded runs:
6c6
< 15 participants in 11.6 min
---
> 15 participants in 11.4 min
417d416
< 
Wed Dec 30 21:22:30 UTC 2026
2 figures
```

**Agent**

The notebook now repeats exactly: every number in two independent clean runs is the same. I'll look at the figures, then do the handover.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 tools/entry.py check entries/aminoff-2015 | tail -3; python3 tools/entry.py handover entries/aminoff-2015; echo "exit $?"; rm -rf entries/aminoff-2015/__pycache__; git status --short entries attempts claims questions docs papers; ls entries/aminoff-2015; date -u
```

```
0 error(s)
wrote executed/aminoff-2015/handover
exit 0
?? attempts/aminoff-2015-01.yaml
?? entries/aminoff-2015/
README.md
entry.yaml
reproduce_aminoff_2015.ipynb
requirements.in
requirements.lock.txt
scenes.py
Wed Dec 30 21:23:06 UTC 2026
```

**Agent**

Handover succeeded. One last check: that the attempt record is valid against the registry's schema and agrees with the outcomes the notebook printed.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls tools | head -40; python3 - <<'E'
import json,yaml,jsonschema,re,collections,os
a=yaml.safe_load(open('attempts/aminoff-2015-01.yaml'));jsonschema.validate(json.loads(json.dumps(a,default=str)),json.load(open('schemas/attempt.schema.json')));print('schema ok')
c=[x['id'] for x in yaml.safe_load(open('claims/aminoff-2015.yaml'))['claims']];print('claims match',[o['claim'] for o in a['outcomes']]==c)
print(collections.Counter(o['outcome'] for o in a['outcomes']))
t=open(os.environ['TMPDIR']+'/s2.txt').read()
for o in a['outcomes']:
    m=re.search(r"claim:"+o['claim']+r"'\].*?Outcome of the main rule: ([\w ]+?) ; under the five seeds: (\[.*?\])",t.split("['claim:"+o['claim']+"']")[1].split('#####')[0] and "claim:"+o['claim']+"']"+t.split("['claim:"+o['claim']+"']")[1].split('#####')[0],re.S) if "['claim:"+o['claim']+"']" in t else None
    if m: print(o['claim'], m[1].replace('repr','reproduced').replace(' ','_')==o['outcome'], (len(set(eval(m[2])))>1)==bool(o.get('seed_sensitive')))
E
ls tools/*valid* 2>/dev/null; git status --short claims docs | wc -l
```

```
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; sed -i "s/'fig3b-cumulative-extent':(_R,1,1)/'fig3b-cumulative-extent':(_R,1)/; s/'gradient-individual-participants':(_R,1)/'gradient-individual-participants':(_R,1,1)/" out.py; grep -o "'fig3b[^)]*)\|'gradient-ind[^)]*)\|'fig3a-grad[^)]*)" out.py; grep -n "legend" build.py
```

```
'fig3b-cumulative-extent':(_R,1)
'fig3a-gradient-within-halves':(_R,1,1)
'gradient-individual-participants':(_R,1,1)
219:ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.18))
328:axes[0].legend(frameon=False)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . venv/bin/activate; sed -i '328s/legend(frameon=False)/legend(frameon=False, loc="upper left")/' build.py; python build.py && python mk.py | cut -c1-90
cd ~/work/encore-registry/encore-registry; python3 tools/entry.py all entries/aminoff-2015 2>&1 | tail -2
python $TMPDIR/dump.py executed/aminoff-2015/reproduce_aminoff_2015.ipynb 0 200 > $TMPDIR/s3.txt; diff $TMPDIR/s2.txt $TMPDIR/s3.txt
python3 tools/entry.py handover entries/aminoff-2015; echo "handover exit $?"; rm -rf entries/aminoff-2015/__pycache__
python3 - <<'E'
import json,yaml,jsonschema,re,os,base64
a=yaml.safe_load(open('attempts/aminoff-2015-01.yaml'));jsonschema.validate(json.loads(json.dumps(a,default=str)),json.load(open('schemas/attempt.schema.json')))
t=open(os.environ['TMPDIR']+'/s3.txt').read(); bad=[]
for o in a['outcomes']:
    k="['claim:"+o['claim']+"']"
    if k in t:
        m=re.search(r"Outcome of the main rule: ([\w ]+?) ; under the five seeds: (\[.*?\])",t.split(k)[1].split('#####')[0])
        if m and (m[1].replace('repr','reproduced').replace(' ','_')!=o['outcome'] or (len(set(eval(m[2])))>1)!=bool(o.get('seed_sensitive'))): bad.append(o['claim'])
print('schema ok; mismatches:',bad)
nb=json.load(open('executed/aminoff-2015/reproduce_aminoff_2015.ipynb'));n=0
for c in nb['cells']:
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}): n+=1; open(f"{os.environ['TMPDIR']}/fig{n}.png",'wb').write(base64.b64decode(o['data']['image/png']))
print([l for l in ''.join(nb['cells'][-1]['source']).split('\n') if 'seed' in l])
E
git status --short entries attempts claims docs; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

```
attempts/aminoff-2015-01.yaml 32664 []
entries/aminoff-2015/README.md 3130 []
entries/aminoff-2015/scenes.py 37910 []
entries/aminoff-2015/reproduce_aminoff_2015.ipynb 72955 []
entries/aminoff-2015/entry.yaml 907 []
0 error(s)
pass  reproduce_aminoff_2015.ipynb  (756 s)
6c6
< 15 participants in 11.4 min
---
> 15 participants in 11.2 min
170a171
> 
wrote executed/aminoff-2015/handover
handover exit 0
schema ok; mismatches: []
['| fig3a-gradient-within-halves | reproduced, on an assumption, seed sensitive |', '| gradient-individual-participants | reproduced, on an assumption, seed sensitive |']
?? attempts/aminoff-2015-01.yaml
?? entries/aminoff-2015/
Wed Dec 30 21:36:41 UTC 2026
```

Result: no output.

**Agent**

The aminoff-2015 attempt is finished and handed over, with nothing committed or pushed. Of the 30 claims, 10 are reproduced, 6 partially reproduced, 6 not reproduced and 8 blocked. The final clean run passed with 0 check errors, and I did not verify my own work.

The main result holds: learned associations raise activity in the scene regions, and their patterns resemble those of scenes. Three things don't hold:
- Identity associations (ID) also raise activity, which the paper says they don't.
- The corrected whole-brain map of SPID (spatial plus identity) against NA (no association) is empty.
- Average activity in left PPA shows no gradient.

## 1. Outcomes

"Assumed" means the outcome rests on a rule the paper leaves open.

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig2b-association-main-effect` | reproduced, assumed | p = .030 or lower in all six regions |
| `fig2b-sp-above-na` | partially, assumed | 5 of 6 regions; left PPA p = .080 |
| `fig2b-spid-above-na` | reproduced, assumed | left RSC not significant, as in the paper |
| `fig2b-id-not-above-na` | **not reproduced** | right PPA p = .007, right OPA p = .021 |
| `fig2b-no-roi-prefers-na` | reproduced | 0 of 18 differences negative |
| `pattern-association-scene-correlation` | reproduced, assumed | all six means within tolerance; right PPA weak (p = .043) |
| `pattern-scenes-over-objects` | partially | right PPA fails (p = .39) |
| `lh-ppa-average-gradient` | **not reproduced**, assumed | interaction p = .52, trend p = .85 |
| `rh-ppa-average-no-gradient` | reproduced, assumed | p = .22 |
| `fig3a-lh-pattern-gradient` | partially, assumed | trend p = .016, interaction p = .17 |
| `s1fig-rh-pattern-no-interaction` | reproduced, assumed | trend p = .16 |
| `s1fig-rh-spatial-gradient` | partially, assumed | higher at the posterior end, but not at every step |
| `fig3b-cumulative-extent` | reproduced, assumed | the two ends are the extremes |
| `fig3a-gradient-within-halves` | reproduced, assumed, **seed sensitive** | 3 of 5 seeds |
| `gradient-individual-participants` | reproduced, assumed, **seed sensitive** | 13 of 15 participants; 4 of 5 seeds |
| `ppa-subregion-voxel-counts` | **not reproduced**, assumed | 39.5 and 34.5 voxels, against 127 and 141 |
| `fig2a-overlap-scene-regions`, `fig2a-overlap-other-regions`, `spid-unique-regions` | **not reproduced** | no SPID voxel passes the FDR |
| `scenes-more-extensive` | reproduced | 7747 voxels against 0 |
| `tables2-missed-trials-runs-1-2`, `tables3-movement-runs` | partially | runs 1 and 2 match; later runs are absent |
| `behav-association-learning`, `rsc-learning-correlation`, `opa-learning-negative-correlation`, `rh-ppa-learning-one-participant`, `group-effect-rsc-opa`, `fig2b-above-chance-group` | blocked: data missing | no learning scores |
| `figs2-adaptation-decrease`, `figs2-adaptation-lh-opa` | blocked: data missing | runs 3 to 6 absent |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Truncated file (major):** `sub-01` run 1 is cut off at 132 of 224 volumes, in both snapshots.
- **Events out of order (major):** the localizer events of `sub-06` are out of time order and have wrong durations, in both snapshots. Sorting by onset repairs them.
- **Missing data (major):** runs 3 to 6 and the learning tests are not there.
- **Undocumented events (minor):** the columns are not described, and the fixation colours are coded opposite to the paper.
- **Empty slices (minor):** `sub-01`'s two experimental runs have five empty slices.

**Assumptions**, fixed before I looked at any claim result:
- **Regions:** a region with fewer than 10 voxels at FWE p < .01 gets the next looser threshold that gives 10. Regions are bounded by Harvard-Oxford labels.
- **PPA sections:** each is loosened separately, because no participant has all five at FWE p < .01.
- **Software:** SPM8, MarsBaR and rWLS steps are rewritten in Python, with ANTs for registration.

**Questions for the paper's authors**
- What threshold was used for participants without a region, and how were region borders drawn?
- How were the PPA sections defined, and on what voxel grid were they counted?
- Which FDR variant and search volume were used?
- What measure showed the gradient to be "highly reliable" in individuals?

The paper also gives 10 s of fixation between blocks where the data have 8 s. It calls the localizer contrast "objects/scrambled", though the localizer had no scrambled images. I have no questions for a reader.

## 3. Protocol points

1. **Seeds are per claim, but one registration serves every claim.** I used one seed made from the paper key and "preprocessing".
2. **The outcome follows the claim's own seed even when others disagree.** I followed this and set `seed_sensitive`.
3. **Nothing asks for proof that a seed takes effect.** Mine didn't at first (see section 4). I suggest requiring two runs to match.
4. **No rule covers a criterion's threshold that leaves no participants.** I used a looser threshold and marked the outcome assumed.
5. **Partial or blocked is unclear when only some runs exist.** I followed the criteria, which allow partial.
6. **`measured` has no form for missing expected values.** I left it out for `tables3-movement-runs` and gave the values in the notes.
7. **`measured` takes the first matching reading listed.** For `tables2-missed-trials-runs-1-2` that is (a), though (b) is closer to the paper.
8. **An atlas is outside input, but the claims file names none.** I recorded it under `inputs`.
9. **There is no clear severity for a colour code opposite to the paper's.** I chose minor, because the responses show which colour is the target.
10. **The advice to stream large files doesn't fit gzipped images.** I read each one whole into memory.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 13 minutes with four processes, over the protocol's ten-minute aim but under its limit. I finished at 21:36 UTC.
- **Seed ignored:** the first clean run didn't match my draft, because `antspyx` silently ignores the seed argument I was passing. I fixed it and recomputed everything. Three clean runs since then gave identical numbers.
- **Wrong flags:** a last check found two seed flags left over from the draft. I corrected them, then repeated the run and the handover.

## End of run

87 turns, 104 minutes, $8.40 at API prices, result: success.
