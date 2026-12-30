# isbell-2024 · author · run 52692239074

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e07541f5-9e44-4371-a14d-c2735817217f/tool-results/bhlrwonem.txt

Preview (first 2KB):
Wed Dec 30 06:39:27 UTC 2026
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

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/openneuro.md; ls . paper entries entries/fouke-2025 claims attempts tools
```

```
<persisted-output>
Output too large (69.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e07541f5-9e44-4371-a14d-c2735817217f/tool-results/b8lxsz421.txt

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
cat claims/isbell-2024.yaml
```

```
<persisted-output>
Output too large (43.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e07541f5-9e44-4371-a14d-c2735817217f/tool-results/bjr6vf6lc.txt

Preview (first 2KB):
# Claims for Isbell, Rodas De Leon & Richardson (2024), "Childhood family socioeconomic status is
# linked to adult brain electrophysiology", PLOS ONE, doi:10.1371/journal.pone.0307406.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11335154, JATS flattened), main
# text with Methods and Tables 1 to 3, and the supplement S1 Text (docx: Tables A to C, legends of
# Figs A to I, Appendix A with the education coding). No PDF was supplied, so the images of Figs 1
# to 4 were not seen; no claim rests on something visible only there.
#
# Code read: OSF project https://osf.io/43h75/ (OSF storage has no commits; script files dated
# 2024-02-16, read 2026-12-30). It holds the MATLAB scripts of the MMN pipeline (IDEA_MMN_01 to 10)
# and the P3b pipeline (IDEA_P3b_01 to 10), a README for each, a data dictionary
# (ChildhoodSESAdultERPs_DataDictionary.csv, dated 2024-07-23), averaged .erp files and the derived
# analysis table (ChildhoodSESAdultERPs_FinalDataset.csv). The scripts, READMEs and dictionary were
# read. The .erp files and the derived table were NOT opened, since they are data. The project does
[... 10 more lines not kept]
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
 "file_path": "claims/isbell-2024.yaml"
}
```

```
1	# Claims for Isbell, Rodas De Leon & Richardson (2024), "Childhood family socioeconomic status is
2	# linked to adult brain electrophysiology", PLOS ONE, doi:10.1371/journal.pone.0307406.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by PubMed Central (PMC11335154, JATS flattened), main
7	# text with Methods and Tables 1 to 3, and the supplement S1 Text (docx: Tables A to C, legends of
8	# Figs A to I, Appendix A with the education coding). No PDF was supplied, so the images of Figs 1
9	# to 4 were not seen; no claim rests on something visible only there.
10	#
11	# Code read: OSF project https://osf.io/43h75/ (OSF storage has no commits; script files dated
12	# 2024-02-16, read 2026-12-30). It holds the MATLAB scripts of the MMN pipeline (IDEA_MMN_01 to 10)
13	# and the P3b pipeline (IDEA_P3b_01 to 10), a README for each, a data dictionary
14	# (ChildhoodSESAdultERPs_DataDictionary.csv, dated 2024-07-23), averaged .erp files and the derived
15	# analysis table (ChildhoodSESAdultERPs_FinalDataset.csv). The scripts, READMEs and dictionary were
16	# read. The .erp files and the derived table were NOT opened, since they are data. The project does
17	# not hold the bin descriptor files (SAS_Tone_Binlist.txt, VisualOddball_Bins_AllTrialTypes.txt),
18	# the channel list for artifact rejection (sheet "ARchans" of IDEA_BV_channellocations.xlsx), or a
19	# script for the regressions, which were run in Jamovi 2.3.28.
20	#
[... 767 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
7	here: the notebooks when it works, and the reason when it does not.
8	
9	- **For the archive:** evidence of whether each dandiset is complete and
10	  accurate enough to support the findings of its paper.
11	- **For analysts:** working notebooks to build new analyses on.
12	
13	Status: pilot. All eight pilot targets have been attempted and checked by an
14	independent agent.
15	
16	**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
17	
18	## Reading the outcomes
19	
20	An outcome says what one attempt could recover from the data in a dandiset,
[... 139 more lines not kept]
```

```
1	# OpenNeuro
2	
3	- **Datasets.** An OpenNeuro dataset, named by its accession number:
4	  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
5	  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
6	  and iEEG. The registry's list, `targets/openneuro.json`, is built from
7	  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
8	  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
9	  records its layout (how many files of each BIDS kind, with their sizes),
10	  the BIDS validator's errors, whether it has events files and derivatives,
11	  and its top-level files with their checksums; for now it holds three
12	  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
13	  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
14	  several places, none required: the paper DOI fields of OpenNeuro's metadata
15	  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
16	  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
17	  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
18	  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19	  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
20	- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
ls . paper entries entries/fouke-2025 claims attempts tools docs; wc docs/design.md paper/* paper/*/* 2>/dev/null | tail -40; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls -R paper entries/fouke-2025 | head -60; ls entries | wc -l; ls executed 2>/dev/null; ls papers | head; ls papers/datasets/isbell* papers/author-notes/isbell* questions/isbell*; cat papers/datasets/isbell-2024.yaml; nproc; free -g; cat attempts/fouke-2025-01.yaml entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md | cut -c1-600 | head -330
```

```
Wed Dec 30 06:39:36 UTC 2026
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1371-journal.pone.0307406.supp-pone.0307406.s001.docx
10.1371-journal.pone.0307406.txt
729
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
[... 347 more lines not kept]
```

**Agent calls Bash**

```bash
wc docs/design.md paper/* 2>/dev/null; sed -n 1,80p docs/design.md | cut -c1-400; ls docs schemas tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; python3 -I - <<'E'
import json,urllib.request,collections,os
q='{snapshot(datasetId:"ds005863",tag:"2.0.0"){hexsha created description{Name ReferencesAndLinks HowToAcknowledge DatasetDOI Authors} files(recursive:true){filename size annexed directory id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
print({k:v for k,v in d.items() if k!="files"})
fs=[f for f in d["files"] if not f["directory"]]
json.dump(fs,open(os.environ["TMPDIR"]+"/files.json","w"))
print(len(fs),sum(f["size"] for f in fs)/1e9)
c=collections.Counter(); s=collections.Counter()
import re
for f in fs:
  k=re.sub(r"sub-[^_/]+","sub-X",f["filename"]); c[k]+=1; s[k]+=f["size"]
for k in c: print(k,c[k],round(s[k]/1e6,1))
F={f["filename"]:f for f in fs}
for n in ["dataset_description.json","README","participants.json","participants.tsv","CHANGES"]:
  if n in F:
    print("=====",n); print(urllib.request.urlopen(F[n]["urls"][0]).read().decode()[:9000])
E
```

```
{'hexsha': 'bff5aee0c0007f7e51e3e8c862febc7d4106dcb3', 'created': '2025-03-14T03:20:15.000Z', 'description': {'Name': 'Cognitive Electrophysiology in Socioeconomic Context in Adulthood', 'ReferencesAndLinks': ['Isbell, E., De León, N. E. R., & Richardson, D. M. (2024). Childhood family socioeconomic status is linked to adult brain electrophysiology. PloS One, 19(8), e0307406.', 'Kappenman, E. S., Farrens, J. L., Zhang, W., Stewart, A. X., & Luck, S. J. (2021). ERP CORE: An open resource for human event-related potential research. NeuroImage, 225, 117465.'], 'HowToAcknowledge': None, 'DatasetDOI': 'doi:10.18112/openneuro.ds005863.v2.0.0', 'Authors': ['Elif Isbell', 'Amanda N. Peters', 'Dylan M. Richardson', 'Nancy E. R. De León']}}
2149 11.371790189
CHANGES 1 0.0
README 1 0.0
dataset_description.json 1 0.0
.gitattributes 1 0.0
participants.json 1 0.0
participants.tsv 1 0.1
sub-X/eeg/sub-X_task-auditoryoddball_eeg.eeg 114 1786.7
sub-X/eeg/sub-X_task-auditoryoddball_eeg.json 114 0.1
sub-X/eeg/sub-X_task-auditoryoddball_eeg.vhdr 114 0.7
sub-X/eeg/sub-X_task-auditoryoddball_eeg.vmrk 114 1.3
sub-X/eeg/sub-X_task-auditoryoddball_events.json 114 0.1
sub-X/eeg/sub-X_task-auditoryoddball_events.tsv 114 0.8
sub-X/eeg/sub-X_task-visualoddball_eeg.eeg 98 2701.0
sub-X/eeg/sub-X_task-visualoddball_eeg.json 98 0.1
sub-X/eeg/sub-X_task-visualoddball_eeg.vhdr 98 0.6
sub-X/eeg/sub-X_task-visualoddball_eeg.vmrk 98 1.4
sub-X/eeg/sub-X_task-visualoddball_events.json 98 0.2
sub-X/eeg/sub-X_task-visualoddball_events.tsv 98 0.9
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^## \|^### " paper/*.txt; sed -n '/^## .*[Mm]ethods/,/^## Discussion/p' paper/*.txt > $TMPDIR/m.txt; wc $TMPDIR/m.txt; head -c 29000 $TMPDIR/m.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - paper/*.docx <<'E'
import sys,zipfile,re
z=zipfile.ZipFile(sys.argv[1]); x=z.read("word/document.xml").decode()
x=re.sub(r"</w:p>","\n",x); x=re.sub(r"</w:tc>","|",x); print(re.sub(r"<[^>]+>","",x)[:15000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(u))
def walk(u,p):
  while u:
    d=g(u)
    for x in d["data"]:
      a=x["attributes"]
      if a["kind"]=="folder": walk(x["relationships"]["files"]["links"]["related"]["href"],p+"/"+a["name"])
      else: print(p+"/"+a["name"],a["size"],a["extra"]["hashes"].get("sha256","")[:12],a["current_version"],x["links"]["download"])
    u=d["links"].get("next")
def node(i,p):
  walk(f"https://api.osf.io/v2/nodes/{i}/files/osfstorage/",p)
  for c in g(f"https://api.osf.io/v2/nodes/{i}/children/")["data"]: node(c["id"],p+"/"+c["attributes"]["title"])
node("43h75","")
E
```

```
/MMN/MMN Processed Data/COCOA_024_TONE.erp 617868 9794af42b016 1 https://osf.io/download/zgcpq/
/MMN/MMN Processed Data/COCOA_026_TONE.erp 620534 8d5def26e094 1 https://osf.io/download/dv7bm/
/MMN/MMN Processed Data/COCOA_027_TONE.erp 611891 5cedbf39e89e 1 https://osf.io/download/65ced6f2b74cac02bf8371bf/
/MMN/MMN Processed Data/COCOA_028_TONE.erp 614875 e360fcd76d6b 1 https://osf.io/download/65ced6f26d0cb802d11a96ef/
/MMN/MMN Processed Data/COCOA_025_TONE.erp 621967 2700c8b44501 1 https://osf.io/download/65ced6f26c2a400277187dff/
/MMN/MMN Processed Data/COCOA_029_TONE.erp 616582 9cc551fe5965 1 https://osf.io/download/65ced6f3b74cac02c783700a/
/MMN/MMN Processed Data/COCOA_032_TONE.erp 610736 3f21853e30ce 1 https://osf.io/download/d864t/
/MMN/MMN Processed Data/COCOA_035_TONE.erp 612767 088ed1c624a8 1 https://osf.io/download/gf56h/
/MMN/MMN Processed Data/COCOA_030_TONE.erp 607974 c3eab6ad6c63 1 https://osf.io/download/3zja7/
/MMN/MMN Processed Data/COCOA_033_TONE.erp 615355 3ef0402e6446 1 https://osf.io/download/65ced6f9b018b6028e2131e3/
/MMN/MMN Processed Data/COCOA_034_TONE.erp 610689 080b102545b8 1 https://osf.io/download/65ced6f96c2a400277187e01/
/MMN/MMN Processed Data/COCOA_036_TONE.erp 579542 cc169ff45e64 1 https://osf.io/download/65ced6f96d0cb802c81a99ba/
/MMN/MMN Processed Data/COCOA_037_TONE.erp 611264 805be9211406 1 https://osf.io/download/65ced6fcc3ab4902ba46b058/
/MMN/MMN Processed Data/COCOA_041_TONE.erp 617636 bc290db6ccad 1 https://osf.io/download/65ced6feb018b6029e212cc2/
/MMN/MMN Processed Data/COCOA_040_TONE.erp 607878 b299e50363c0 1 https://osf.io/download/65ced6ff6d0cb802c81a99c1/
/MMN/MMN Processed Data/COCOA_042_TONE.erp 586456 ca52896ab6d6 1 https://osf.io/download/65ced7006c2a4002701883ae/
/MMN/MMN Processed Data/COCOA_039_TONE.erp 622076 92dce3f8ae55 1 https://osf.io/download/8kzv6/
/MMN/MMN Processed Data/COCOA_038_TONE.erp 618947 f77567407aa2 1 https://osf.io/download/65ced700b74cac02c7837032/
/MMN/MMN Processed Data/COCOA_043_TONE.erp 6
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 47,130p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf && cd $TMPDIR/osf && for p in 8pfwe xkmzt; do curl -sL https://osf.io/download/$p/ -o $p.csv; done; cat 8pfwe.csv; head -3 xkmzt.csv | cut -c1-3000
i=0; for p in xjgbm qegry xgseb dnza8 p9hz7 gkw75 vm6u4 mty3p n6f4q m2t4s; do curl -sL https://osf.io/download/$p/ -o $p.m; done
for p in xjgbm qegry xgseb dnza8 p9hz7 ; do echo "######## $p"; grep -v '^\s*%\?\s*$' $p.m; done
```

Result: the fetched text is not kept.

**Agent**

Downloading the remaining scripts in parallel, and checking package availability and the clock at the same time.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for p in 65ced4e76c2a400278187d98 65ced4e8b74cac02c383738b 65ced4e8c3ab4902ba46af9e 65ced4e8b74cac02c383738d zkxta hujq6 zxcv2 f56yq c6fym 65ced8fec3ab4902be46b068 4nwzd c4prq dxwnf zdch8 v3e4t; do curl -sL https://osf.io/download/$p/ -o $p.m & done; wait
strip(){ grep -v '^\s*%\?\s*$' $1.m | grep -vi 'cloud\|folderinfo\|author\|email\|Reference:'; }
for p in gkw75 vm6u4 mty3p n6f4q m2t4s; do echo "######## $p"; strip $p; done; wc -c *.m | tail -1
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; sleep 4; strip(){ grep -v '^\s*%\?\s*$' $1.m | grep -vi 'cloud\|folderinfo\|author\|email\|Reference:'; }
for p in 65ced4e8b74cac02c383738d 65ced4e76c2a400278187d98 zxcv2 f56yq c6fym hujq6 65ced8fec3ab4902be46b068; do echo "######## $p"; strip $p; done | cut -c1-260 | head -c 29000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; for u in y6rgf czg36; do curl -sL https://osf.io/download/$u/ -o osf/$u.docx & done; wait; python3 -I - osf/y6rgf.docx osf/czg36.docx <<'E'
import sys,zipfile,re
for f in sys.argv[1:]:
  x=zipfile.ZipFile(f).read("word/document.xml").decode()
  print("=====",f); print(re.sub(r"<[^>]+>","",re.sub(r"</w:p>","\n",x))[:9000])
E
python3 --version; uv --version; python3 -c "import mne" ; cat entries/fouke-2025/entry.yaml
```

```
######## 65ced4e8b74cac02c383738d
%% Create Individual Channel Clusters for SME Outliers
% This script:
% 1. Loads auto AR file
% 2. Creates channel cluster for SME outliers 
        % Change file names and channels accordingly for SME outliers in different samples 
        % SME outliers have the outlier channel removed from the cluster
% 3. Saves auto AR file
% Created by Dylan Richardson on 08/04/2023 
% Contact: [removed: an e-mail address]
% (Last modified 08/04/2023 for SASA)
close all; clearvars;
eeglab 
AR = [project, '08_AR/'];
% Go to AR folder
cd (AR) 
%% COCOA_033 C3 Outlier
    subject = 'COCOA_033_TONE_autoAR.set';
    ID = extractBefore(subject,'_autoAR.set'); 
    % load the raw data
[... 496 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; R= grep -n "python" $R/tools/entry.py | grep -n "3\.\|PYTHON" | head; uv venv -q -p 3.12 v && uv pip install -q -p v/bin/python mne mne-icalabel onnxruntime pandas scipy fsspec aiohttp requests matplotlib statsmodels nbformat pyyaml numba 2>&1 | tail -3; v/bin/python -c "
import mne,mne_icalabel,onnxruntime,numpy;print(mne.__version__,mne_icalabel.__version__,onnxruntime.__version__,numpy.__version__)"
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -I - <<'E'
import json,os,urllib.request
F={f["filename"]:f for f in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
g=lambda n:urllib.request.urlopen(F[n]["urls"][0]).read().decode()
a=[n for n in F if "auditory" in n]; v=[n for n in F if "visualoddball" in n]
for e in ("_eeg.vhdr","_eeg.json","_events.json"):
  n=[x for x in a if x.endswith(e)][0]; print("==",n); print(g(n)[:5000])
for l in (a,v):
  for e in ("_events.tsv","_eeg.vmrk"):
    n=[x for x in l if x.endswith(e)][3]; print("==",n); print(g(n)[:2300])
print(g([x for x in v if x.endswith("_events.json")][0])[:2500])
E
```

```
1.13.2 0.10.0 1.32.0 2.5.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > survey.py <<'E'
import json,os,io,collections
import pandas as pd, numpy as np, requests
from concurrent.futures import ThreadPoolExecutor
T=os.environ["TMPDIR"]
F={f["filename"]:f for f in json.load(open(T+"/files.json"))}
def g(n):
    for i in range(5):
        r=requests.get(F[n]["urls"][0]); 
        if r.ok: return r.text
    raise RuntimeError(n)
P=pd.read_csv(io.StringIO(g("participants.tsv")),sep="\t"); P.to_pickle(T+"/P.pkl")
O=pd.read_csv(T+"/osf/xkmzt.csv",encoding="utf-8-sig")
print(P.shape,O.shape,P.IDEAID.is_unique,O.ID.is_unique,O.ID.isin(P.IDEAID).sum(),O[~O.ID.isin(P.IDEAID)].ID.tolist())
flag=[c for c in O if c.startswith("Excl") or c in("Data_collected","UsableERPtasks")]
print(O.Exclude_finalsample.value_counts(dropna=False),O.Exclude_MMN.value_counts(dropna=False),O.Exclude_P3b.value_counts(dropna=False))
print(O[(O.Exclude_MMN==1)|(O.Exclude_P3b==1)|(O.Exclude_finalsample==1)][["ID"]+flag].to_string())
L=O.merge(P,left_on="ID",right_on="IDEAID",how="left",suffixes=("_o",""))
for t in ("auditoryoddball","visualoddball"):
    s=set(n.split("/")[0] for n in F if t in n and n.endswith(".eeg"))
    L["has_"+t]=L.participant_id.isin(s)
print(pd.crosstab(L.Exclude_MMN,L.has_auditoryoddball),pd.crosstab(L.Exclude_P3b,L.has_visualoddball))
def ev(n):
    d=pd.read_csv(io.StringIO(g(n)),sep="\t"); return n,d
E=[n for n in F if n.endswith("events.tsv") and "oddball" in n]
with ThreadPoolExecutor(16) as ex: D=dict(ex.map(ev,E))
pd.to_pickle(D,T+"/ev.pkl")
c=collections.Counter()
for n,d in D.items():
    k="A" if "auditory" in n else "V"; vc=d.iloc[:,-1] if False else None
    c[(k,tuple(d.columns),)]+=1
print(c)
with ThreadPoolExecutor(16) as ex: H=dict(zip([n for n in F if n.endswith(".vhdr") and "oddball" in n],ex.map(g,[n for n in F if n.endswith(".vhdr") and "oddball" in n])))
pd.to_pickle(H,T+"/vhdr.pkl")
hc=collections.Counter()
import re
for n,h in H.items():
    ch=tuple(x.split("=")[1].split(",")[0] for x in h.split("[Channel Infos]")[1].split("[")[0].splitlines() if x.startswith("Ch"))
    hc[(ch,re.search("SamplingInterval=(.*)",h).group(1).strip(),re.search("BinaryFormat=(.*)",h).group(1).strip())]+=1
for k,v in hc.items(): print(v,k)
E
v/bin/python survey.py
```

```
== sub-127/eeg/sub-127_task-auditoryoddball_eeg.vhdr
BrainVision Data Exchange Header File Version 1.0
; Data created by the BrainVision Recorder

[Common Infos]
Codepage=UTF-8
DataFile=SASA_031_TONE.eeg
MarkerFile=SASA_031_TONE.vmrk
DataFormat=BINARY
; Data orientation: MULTIPLEXED=ch1,pt1, ch2,pt1 ...
DataOrientation=MULTIPLEXED
NumberOfChannels=31
; Sampling interval in microseconds
SamplingInterval=2000

[Binary Infos]
BinaryFormat=IEEE_FLOAT_32

[Channel Infos]
; Each entry: Ch<Channel number>=<Name>,<Reference channel name>,
[... 586 more lines not kept]
```

```
(127, 78) (92, 53) True True 91 ['COCOA_069']
Exclude_finalsample
0    86
1     6
Name: count, dtype: int64 Exclude_MMN
0    73
1    19
Name: count, dtype: int64 Exclude_P3b
0    75
1    17
Name: count, dtype: int64
           ID  Exclude_P3b           Exclude_reason_P3b  Exclude_MMN   Exclude_reason_MMN                                         Data_collected  UsableERPtasks  Exclude_finalsample
0   COCOA_026            1  Accuracy at or below chance            0                  NaN                 Has AO; VO accuracy at or below chance             1.0                    0
1   COCOA_032            1  Accuracy at or below chance            0                  NaN                 Has AO; VO accuracy at or below chance             1.0                    0
2   COCOA_038            1  Accuracy at or below chance            0                  NaN                 Has AO; VO accuracy at or below chance             1.0                    0
3   COCOA_048            1  Accuracy at or below chance            0                  NaN                 Has AO; VO accuracy at or below chance             1.0                    0
4   COCOA_082            1    Poor data quality; no VEP            0                  NaN  Has AO; VO excluded due to poor data quality (no VEP)             1.0                    0
5   COCOA_084            1    Poor data quality; no VEP            0                  NaN  Has AO; VO excluded due to poor data quality (no VEP)             1.0                    0
6    SASA_018            1    Poor data quality; no VEP            0                  NaN  Has AO; VO excluded due to poor data quality (no VEP)             1.0                    0
7    SASA_022            1    Poor data quality; no VEP            0                  NaN  Has AO; VO excluded due to poor data quality (no VEP)             1.0                    0
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s2.py <<'E'
import pandas as pd,numpy as np,os,json,collections,re
T=os.environ["TMPDIR"]; P=pd.read_pickle(T+"/P.pkl"); D=pd.read_pickle(T+"/ev.pkl")
F={f["filename"]:f for f in json.load(open(T+"/files.json"))}
O=pd.read_csv(T+"/osf/xkmzt.csv",encoding="utf-8-sig")
print(P.columns.tolist())
ec=[f"Adult{i}_Edu" for i in range(1,5)]
print(pd.unique(P[ec+["Highest_Edu"]].values.ravel()))
print(P.Gender.value_counts(dropna=False).to_dict(),P.Age.describe().to_dict(),P.Subjective_SES.value_counts(dropna=False).to_dict())
M={"less than 1st grade":0,"1st, 2nd, 3rd, or 4th grade":4,"5th or 6th grade":6,"7th or 8th grade":8,"9th grade":9,"10th grade":10,"11th grade":11,"12th grade, no diploma":11,"high school graduate":12,"some college credit":13,"1 or more years of college":13,"associate degree":14,"bachelor":16,"master":18,"professional school":19,"doctorate":20}
def yr(x):
    if not isinstance(x,str): return np.nan
    r=[v for k,v in M.items() if x.strip().lower().startswith(k)]
    return r[0] if r else (print("??",x) or np.nan)
E=P[ec].map(yr); P["pedu"]=E.max(axis=1); P["edu"]=P.Highest_Edu.map(yr)
L=O.merge(P,left_on="ID",right_on="IDEAID",suffixes=("_o","")); L=L[L.Exclude_finalsample==0]; print(len(L))
g=L.Gender.str.strip().str.lower().map({"female":0,"male":1})
for a,b in ((L.Age_o,L.Age),(L.Gender_recoded,g),(L.Self_edu_years,L.edu),(L.Parent_highest_edu_years,L.pedu),(L.SubjectiveFamilySES,L.Subjective_SES)):
    a=pd.to_numeric(a,errors="coerce");b=pd.to_numeric(b,errors="coerce"); bad=~np.isclose(a,b); print(a.mean(),a.std(),b.mean(),b.std(),b.isna().sum(),"mismatch",list(zip(L.ID[bad],a[bad],b[bad])))
no=P[~P.IDEAID.isin(O.ID)]; print(no[["participant_id","IDEAID","Date","EEG_Tasks","pedu","Subjective_SES","Issues"]].to_string()[:7000])
t=lambda s,k:f"{s}/eeg/{s}_task-{k}oddball_events.tsv"
print("P3b sample without visual file",[(r.ID,r.participant_id,r.EEG_Tasks,r.AdditionalNotes) for r in L[L.Exclude_P3b==0].itertuples() if t(r.participant_id,"visual") not in D])
idx=P.set_index("participant_id"); ca=collections.Counter(); 
for n,d in D.items():
    v=d.value.str.replace(" ",""); s=n[:7]; c=v.value_counts()
    if "auditory" in n:
        k=(c.get("S180",0),c.get("S80",0),c.get("S70",0),tuple(sorted(set(c.index)-{"S180","S80","S70"}))); ca[k]+=1
        if k[:3]!=(15,280,70): print(idx.IDEAID[s],idx.IDEAID[s] in set(L.ID),k)
    else:
        num=v[v.str.fullmatch(r"S[1-5][1-5]")]; tg=num.str[1]==num.str[2]
        o={x:int(c[x]) for x in c.index if not re.fullmatch(r"S[1-5][1-5]|S20[12]|boundary",x)}
        if len(num)!=210 or o: print("V",idx.IDEAID[s],idx.IDEAID[s] in set(L.ID),len(num),tg.sum(),c.get("S201",0),c.get("S202",0),o)
print(ca)
c=collections.defaultdict(list)
for n,f in F.items():
    if n.endswith((".eeg",)): c[f["id"]].append(n)
print("dups",[v for v in c.values() if len(v)>1])
H=pd.read_pickle(T+"/vhdr.pkl")
for n,h in H.items():
    df=re.search("DataFile=(.*)",h).group(1).strip(); 
    if not df.startswith(idx.IDEAID[n[:7]]): print("hdr name",n,idx.IDEAID[n[:7]],df)
P.to_pickle(T+"/P.pkl")
E
v/bin/python s2.py
```

```
['participant_id', 'IDEAID', 'Age', 'Gender', 'Handedness', 'Highest_Edu', 'Occupation', 'Employed', 'Employed_Yes', 'Income', 'Income_Household', 'Household_Members', 'Adult1', 'Adult1_Other', 'Adult1_Edu', 'Adult1_Occupation', 'Adult1_In_Household', 'Adult2', 'Adult2_Other', 'Adult2_Edu', 'Adult2_Occupation', 'Adult2_In_Household', 'Adult3', 'Adult3_Edu', 'Adult3_Occupation', 'Adult3_In_Household', 'Adult4', 'Adult4_Edu', 'Adult4_Occupation', 'Adult4_In_Household', 'Highest_Adult_Edu', 'Project', 'EEG_Tasks', 'Date', 'Time', 'CapSize', 'Issues', 'Replaced_electrode', 'AdditionalNotes', 'Subjective_SES', 'fs1', 'fs2', 'fs3', 'fs4', 'fs5', 'fs6', 'hnc1a', 'hnc1b', 'hnc1c', 'hnc1d', 'hnc2a', 'hnc2b', 'hnc3', 'hnc4', 'L1_recoded', 'L1_AoA', 'LEARN_L1', 'L2_recoded', 'L2_AoA', 'LEARN_L2', 'asrs1', 'asrs2', 'asrs3', 'asrs4', 'asrs5', 'asrs6', 'asrs7', 'asrs8', 'asrs9', 'asrs10', 'asrs11', 'asrs12', 'asrs13', 'asrs14', 'asrs15', 'asrs16', 'asrs17', 'asrs18']
['7th or 8th grade' "bachelor's degree (for example: ba, bs)" nan
 'high school graduate (diploma or ged equivalent)'
 '1 or more years of college, no degree'
 "master's degree (for example: ma, ms, mba, mfa, msw)" '11th grade'
 '5th or 6th grade' '1st, 2nd, 3rd, or 4th grade'
 'some college credit, but less than 1 year' 'less than 1st grade'
 'associate degree (2-year college)' '12th grade, no diploma' '10th grade'
 '9th grade' 'doctorate degree (for example: phd, ed.d.)'
 'professional school degree (for example: md, dds, jd)']
{'female': 73, 'male': 53, 'non-binary (amab)': 1} {'count': 127.0, 'mean': 21.371653543307087, 'std': 2.601409191914457, 'min': 18.26, '25%': 19.625, '50%': 20.51, '75%': 22.365, 'max': 30.07} {4.0: 27, 6.0: 22, 5.0: 20, 3.0: 17, 7.0: 15, 2.0: 8, 8.0: 6, 1.0: 6, 9.0: 2, nan: 2, 10.0: 2}
86
21.848372093023258 2.739877137848731 21.670581395348837 2.7270908242823686 0 mismatch [('COCOA_026', 21.23, 20.96), ('COCOA_032', 21.88, 21.62), ('COCOA_038', 20.08, 19.84), ('COCOA_048', 25.5, 25.27), ('
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > s3.py <<'E'
import pandas as pd,os,numpy as np
T=os.environ["TMPDIR"];P=pd.read_pickle(T+"/P.pkl");O=pd.read_csv(T+"/osf/xkmzt.csv",encoding="utf-8-sig")
pd.set_option("display.width",250)
for i in ["COCOA_032","COCOA_028","COCOA_074","SASA_023","SASA_028","COCOA_022","SASA_019","COCOA_020","SASA_025"]:
    r=P[P.IDEAID==i].iloc[0]; o=O[O.ID==i].iloc[0]
    print(i,"|",r.Highest_Edu,"/",o.Self_edu,"| SES",r.Subjective_SES,o.SubjectiveFamilySES,"|",[(r[f"Adult{k}"],str(r[f"Adult{k}_Edu"])[:22],r[f"Adult{k}_In_Household"]) for k in range(1,5) if isinstance(r[f"Adult{k}"],str)],"HAE",r.Highest_Adult_Edu,"OSF",o.Parent_with_highest_edu,o.Parent_highest_edu_years)
from collections import Counter
print(Counter(str(x).lower().strip() for k in (1,2,3,4) for x in P[f"Adult{k}"]))
for i in O.ID[O.Exclude_finalsample==1]: 
    r=P[P.IDEAID==i]
    if len(r): r=r.iloc[0]; print(i,r.pedu,r.Subjective_SES,[(r[f"Adult{k}"],str(r[f"Adult{k}_Edu"])[:12]) for k in range(1,5)])
S=O[O.Exclude_P3b==0]; print(S[["P3b_rare_accuracy","P3b_frequent_accuracy","Freq_error","dprime"]].describe().to_string())
print(O[O.Exclude_reason_P3b.astype(str).str.contains("chance|VEP")][["ID","Rare_pracc","Freq_error","dprime","P3b_differencewave_amplitude_cluster"]])
z=(S.dprime-S.dprime.mean())/S.dprime.std(); print("OSF dprime z min",z.min())
L=O.merge(P,left_on="ID",right_on="IDEAID"); L=L[L.Exclude_finalsample==0]; print("before 23 Feb",(L.Date<"2023-02-23").sum(),L.Date.min(),L.Date.max())
E
v/bin/python s3.py; cd - >/dev/null; python3 - <<'E'
import json;s=json.load(open("schemas/claims.schema.json"));print(json.dumps(s)[:6000])
E
grep -n "with_labels\|kind.*link\|\"link\"" tools/*.py | head -30; grep -ln "kind: link" claims/*.yaml | head -3; grep -n -A14 "kind: link" claims/fouke-2025.yaml | head -40
```

```
COCOA_032 | high school graduate (diploma or ged equivalent) / High School Graduate (diploma or GED equivalent) | SES 5.0 5.0 | [('mother', '1st, 2nd, 3rd, or 4th ', 'yes'), ('sister', '12th grade, no diploma', 'no')] HAE Less than a high school diploma OSF Mother 4.0
COCOA_028 | high school graduate (diploma or ged equivalent) / High School Graduate (diploma or GED equivalent) | SES 4.0 4.0 | [('mother', '5th or 6th grade', 'yes'), ('sister', 'high school graduate (', 'yes'), ('cousin', '11th grade', 'no')] HAE High school diploma OSF Mother 6.0
COCOA_074 | bachelor's degree (for example: ba, bs) / Bachelor's degree (for example: BA, BS) | SES 1.0 1.0 | [('mother', '7th or 8th grade', 'no'), ('father', '7th or 8th grade', 'yes'), ('step mother', 'associate degree (2-ye', 'yes'), ('step father', '5th or 6th grade', 'no')] HAE Associate degree OSF Mother and father 8.0
SASA_023 | high school graduate (diploma or ged equivalent) / High School Graduate (diploma or GED equivalent) | SES 6.0 6.0 | [('mother', "master's degree (for e", 'yes'), ('father', '1 or more years of col', 'yes'), ('sister', 'doctorate degree (for ', 'yes'), ('sister', "bachelor's degree (for", 'yes')] HAE Professional or graduate degree OSF Mother 18.0
SASA_028 | 1 or more years of college, no degree / 1 or more years of college, no degree | SES 6.0 6.0 | [('mother', 'high school graduate (', 'yes'), ('father', 'high school graduate (', 'yes'), ('stepmother', "bachelor's degree (for", 'no')] HAE Bachelor's degree OSF Mother and father 12.0
COCOA_022 | 1 or more years of college, no degree / High School Graduate (diploma or GED equivalent) | SES 5.0 5.0 | [('mother', 'high school graduate (', 'yes'), ('father', 'high school graduate (', 'yes'), ('sister #1', "bachelor's degree (for", 'yes'), ('sister #2', "bachelor's degree (for", 'yes')] HAE Bachelor's degree OSF Mother and father 12.0
SASA_019 | some college credit, but less than 1 year / Some college credit, but less than 1 year | SES 6.0 6.0 | 
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; uv pip install -q -p v/bin/python python-picard; S=v/lib/python3.12/site-packages/mne_icalabel; ls $S/iclabel; cat $S/iclabel/features.py | head -330; sed -n 1,80p $S/iclabel/label_components.py; ls $S/iclabel/network; grep -n "def " -A12 $S/iclabel/network/onnx.py | head -60
```

```
__init__.py
__pycache__
_config.py
_utils.py
features.py
label_components.py
network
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
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p entries/isbell-2024; cat > entries/isbell-2024/oddball.py <<'E'
"""Loading and measures for OpenNeuro ds005863 (Isbell et al. 2024), auditory and visual oddball.

Everything is read from the pinned snapshot 2.0.0 into memory. Where a parameter comes from:

- "criterion": the claim's criterion in claims/isbell-2024.yaml, which cites the Methods and the OSF scripts.
- "code": the paper's scripts on OSF (https://osf.io/43h75/), read for a detail the criterion names but
  does not spell out. The script is named beside the parameter.
- "assumption" / "standard choice": said where it is made.

One recording is processed by `process`, which returns per-trial numbers (window means, artifact measures,
responses), so that every reading of trial selection and artifact channels is applied afterwards, cheaply.
"""
import io
import json
import os
import time
import warnings
import zlib
from types import SimpleNamespace

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import mne
import numpy as np
import pandas as pd
import requests
from scipy.signal import firwin, oaconvolve

mne.set_log_level("ERROR")

DATASET, VERSION = "ds005863", "2.0.0"
PAPER = "isbell-2024"
OSF_TABLE = "https://osf.io/download/xkmzt/?version=1"  # ChildhoodSESAdultERPs_FinalDataset.csv
OSF_SHA256_START = "474912a73348"
FS = 500

CHANNELS = ("Fp1 Fz F3 F7 HEL FC5 FC1 C3 T7 LM CP5 CP1 Pz P3 P7 O1 Oz O2 P4 P8 RM CP6 CP2 C4 HER VER "
            "FC6 FC2 F4 F8 Fp2").split()
EYE, MASTOID = ["HEL", "HER", "VER"], ["LM", "RM"]
SCALP = [c for c in CHANNELS if c not in EYE + MASTOID]          # 26 recorded scalp channels
PRE_ICA = [c for c in SCALP if c not in ("Fp1", "Fp2")]          # criterion, step 3
CLUSTER = {"auditory": ["Fz", "F3", "F4", "FC1", "FC2", "C3", "C4"], "visual": ["Pz", "P3", "P4"]}
WINDOW = {"auditory": (125, 225), "visual": (300, 600)}          # ms, criterion
CODE_BAD = {"COCOA_033": "C3", "COCOA_052": "C4", "COCOA_076": "Fz", "COCOA_079": "FC1"}  # IDEA_MMN_08_6
TIMES = np.arange(-100, 400) * 1000 / FS                         # 500 samples, -200 to 798 ms
IX = {c: i for i, c in enumerate(CHANNELS)}


def seed(claim, extra=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# ---------------------------------------------------------------- archive
def _get(url, tries=6):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** i)
    raise RuntimeError(f"could not read {url}")


def list_files():
    """The snapshot's files: name -> size, id (checksum) and pinned url."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size directory id urls}}}'
         % (DATASET, VERSION))
    for i in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(2 ** i)
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t")


def read_osf_table():
    """The paper's analysis table on OSF, for its participant ids and exclusion flags."""
    import hashlib
    b = _get(OSF_TABLE)
    digest = hashlib.sha256(b).hexdigest()
    assert digest.startswith(OSF_SHA256_START), digest
    return pd.read_csv(io.BytesIO(b), encoding="utf-8-sig"), digest


# ---------------------------------------------------------------- questionnaire
YEARS = {  # Appendix A of S1 Text; keys are the starts of the dataset's lower-case labels
    "less than 1st grade": 0, "1st, 2nd, 3rd, or 4th grade": 4, "5th or 6th grade": 6, "7th or 8th grade": 8,
    "9th grade": 9, "10th grade": 10, "11th grade": 11, "12th grade, no diploma": 11,
    "high school graduate": 12, "some college credit": 13, "1 or more years of college": 13,
    "associate degree": 14, "bachelor's degree": 16, "master's degree": 18, "professional school degree": 19,
    "doctorate degree": 20}


def years(label):
    if not isinstance(label, str):
        return np.nan
    hit = [v for k, v in YEARS.items() if label.strip().lower().startswith(k)]
    if len(hit) != 1:
        raise ValueError(label)
    return float(hit[0])


def questionnaire(P):
    """Age, gender, education and childhood SES per participant.

    parent_edu: the highest level of any reported parent or legal guardian (Methods, Objective childhood
    family SES). Siblings and cousins are not parents or guardians and are left out. parent_edu_all counts
    every adult listed.
    """
    out = P[["participant_id", "IDEAID", "Date"]].copy()
    out["age"] = P.Age
    out["gender"] = P.Gender.str.strip().str.lower().map({"female": 0.0, "male": 1.0})  # Table 2 note
    out["own_edu"] = P.Highest_Edu.map(years)
    edu = np.array([[years(v) for v in P[f"Adult{k}_Edu"]] for k in range(1, 5)]).T
    who = np.array([[str(v).lower() for v in P[f"Adult{k}"]] for k in range(1, 5)]).T
    peer = np.char.find(who.astype(str), "sister") >= 0
    peer |= np.char.find(who.astype(str), "brother") >= 0
    peer |= np.char.find(who.astype(str), "cousin") >= 0
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        out["parent_edu"] = np.nanmax(np.where(peer, np.nan, edu), axis=1)
        out["parent_edu_all"] = np.nanmax(edu, axis=1)
    out["ses"] = P.Subjective_SES.astype(float)
    out["wrong_adults"] = [any("not usable" in w for w in row) for row in who]
    return out


# ---------------------------------------------------------------- events
def trials(ev, task):
    """One row per analysed stimulus: sample, rare, and for the visual task the response."""
    v = ev["value"].astype(str).str.replace(" ", "", regex=False).to_numpy()
    s = ev["sample"].to_numpy().astype(int)
    if task == "auditory":
        keep = np.isin(v, ["S70", "S80"])                       # the 15 opening tones are S180
        tone = np.isin(v, ["S70", "S80", "S180"])
        prev, last = np.array([""] * len(v), dtype=object), ""
        for i in range(len(v)):
            prev[i] = last
            if tone[i]:
                last = v[i]
        return pd.DataFrame(dict(sample=s[keep], rare=v[keep] == "S70", after_rare=prev[keep] == "S70"))
    stim = np.array([len(x) == 3 and x[1] in "12345" and x[2] in "12345" for x in v])
    rows = []
    for i in np.flatnonzero(stim):
        code, rt = "", np.nan
        for j in range(i + 1, len(v)):
            if stim[j]:
                break
            if v[j] in ("S201", "S202"):
                # response times count from the stimulus code after its 20 ms shift (criterion)
                code, rt = v[j], (s[j] - s[i]) * 1000 / FS - 20
                break
        rows.append((s[i], v[i][1] == v[i][2], v[i][1], code, rt))
    d = pd.DataFrame(rows, columns=["sample", "rare", "block", "response", "rt"])
    return d.iloc[practice(d):].reset_index(drop=True)


def practice(d):
    """Number of practice trials at the start: the first run of trials before the first long break, when that
    run has 10 trials (criterion: 10 practice trials come first). Some files start after the practice."""
    gap = np.flatnonzero(np.diff(d["sample"].to_numpy()) > 3 * FS)
    return 10 if len(gap) and gap[0] == 9 else 0


# ---------------------------------------------------------------- continuous data
def read_eeg(files, stem):
    """31 channels x samples in uV, referenced to Cz as recorded."""
    hdr = _get(files[stem + "_eeg.vhdr"]["url"]).decode("utf-8", "replace")
    info = [l.split("=", 1)[1].split(",") for l in hdr.split("[Channel Infos]")[1].split("[")[0].splitlines()
            if l.startswith("Ch")]
    assert [i[0] for i in info] == CHANNELS and "IEEE_FLOAT_32" in hdr and "SamplingInterval=2000" in hdr
    assert all(i[3].strip() in ("µV", "uV") for i in info)
    x = np.frombuffer(_get(files[stem + "_eeg.eeg"]["url"]), "<f4").reshape(-1, len(CHANNELS)).T
    return x.astype(np.float64) * np.array([float(i[2]) for i in info])[:, None]


def bandpass(x, kind):
    """0.1 to 40 Hz Hamming FIR of pop_eegfiltnew: transition band 0.1 Hz, order 16500 at 500 Hz.
    'methods': 0.1 and 40 Hz are the -6 dB points. 'code': they are passband edges, -6 dB at 0.05 and 40.05."""
    cut = {"methods": (0.1, 40.0), "code": (0.05, 40.05)}[kind]
    h = firwin(16501, cut, fs=FS, window="hamming", pass_zero=False)
    n = len(h) // 2
    pad = np.concatenate([np.repeat(x[:, :1], n, 1), x, np.repeat(x[:, -1:], n, 1)], axis=1)
    return oaconvolve(pad, h[None], mode="valid", axes=1)


def _sliding_p2p(x, win, step):
    starts = np.arange(0, x.shape[-1] - win + 1, step)
    return starts, np.stack([np.ptp(x[..., s:s + win], axis=-1) for s in starts], -1)


def clean_for_ica(x, samples):
    """Samples kept for ICA (criterion, step 3): no-event stretches and 300 uV windows removed."""
    n = x.shape[1]
    keep = np.ones(n, bool)
    s = np.unique(samples)
    buf, gap = 3 * FS, 6 * FS
    edges = np.concatenate([[-buf], s, [n + buf]])
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a >= gap:
            keep[max(a + buf, 0):max(b - buf, 0)] = False
    y = x[[IX[c] for c in PRE_ICA]][:, keep]
    starts, p2p = _sliding_p2p(y, 250, 25)
    over = p2p > 300
    lost = np.zeros((len(PRE_ICA), y.shape[1]), bool)
    for c, k in zip(*np.nonzero(over)):
        lost[c, starts[k]:starts[k] + 250] = True
    pct = lost.mean(1) * 100
    z = (pct - pct.mean()) / pct.std(ddof=1) if pct.std() > 0 else np.zeros_like(pct)
    bad = (pct > 10) & (z >= 3.29)
    idx = np.flatnonzero(keep)
    keep[idx[lost[~bad].any(0)]] = False
    return keep, [c for c, b in zip(PRE_ICA, bad) if b]


# ---------------------------------------------------------------- ICA and ICLabel
def fit_ica(y, rank, rng_seed):
    """Extended infomax ICA. Returns unmixing (components x channels) and mixing.

    The model and its likelihood are those of runica(extended); the maximum is found with Picard
    (Ablin et al. 2018, ortho=False, extended=True), a quasi-Newton solver of the same problem, in place of
    runica's stochastic gradient (a stated deviation; `fit_infomax` is used to check it)."""
    from picard import picard
    y = y - y.mean(1, keepdims=True)
    w, v = np.linalg.eigh(np.cov(y))
    w, v = w[::-1][:rank], v[:, ::-1][:, :rank]
    white = (v / np.sqrt(w)).T
    rng = np.random.default_rng(rng_seed)
    w0 = np.linalg.qr(rng.standard_normal((rank, rank)))[0]
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        _, W, _ = picard(white @ y, ortho=False, extended=True, whiten=False, centering=False, w_init=w0,
                         max_iter=500, tol=1e-6, random_state=int(rng_seed) % 2**32)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), not any("converge" in str(c.message) for c in caught)


def fit_infomax(y, rank, rng_seed):
    """The stochastic-gradient extended infomax (mne's port of runica), with runica's block size."""
    from mne.preprocessing import infomax
    y = y - y.mean(1, keepdims=True)
    w, v = np.linalg.eigh(np.cov(y))
    w, v = w[::-1][:rank], v[:, ::-1][:, :rank]
    white = (v / np.sqrt(w)).T
    n = y.shape[1]
    W = infomax((white @ y).T, extended=True, block=int(np.ceil(min(5 * np.log(n), 0.3 * n))),
                random_state=int(rng_seed) % 2**32, max_iter=512, w_change=1e-7)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), True


def _locations(names):
    """EEGLAB polar positions. Scalp: the 10-05 positions. The paper's position file is not deposited, so
    mastoids are put at TP9 and TP10, the lateral eye electrodes at AF9 and AF10 and the one below the right
    eye 5 cm under Fp2's level (standard choices; a variant uses the scalp channels alone)."""
    from mne_icalabel.iclabel._utils import _mne_to_eeglab_locs
    pos = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
    alias = {"LM": "TP9", "RM": "TP10", "HEL": "AF9", "HER": "AF10"}
    ch = {c: np.array([0.030, 0.080, -0.050]) if c == "VER" else pos[alias.get(c, c)] for c in names}
    raw = mne.io.RawArray(np.zeros((len(names), 10)), mne.create_info(list(names), FS, "eeg"))
    raw.set_montage(mne.channels.make_dig_montage(ch, coord_frame="head"))
    return _mne_to_eeglab_locs(raw, list(names))


_LOC, _NET = {}, {}


def iclabel(act, mixing, names, topo_names=None):
    """ICLabel probabilities (components x 7: brain, muscle, eye, heart, line, channel, other).

    As ICLabel's own feature extractor does, the maps are re-referenced to the average of the ICA channels."""
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    topo_names = tuple(topo_names or names)
    if topo_names not in _LOC:
        _LOC[topo_names] = _locations(topo_names)
    rd, th = _LOC[topo_names]
    maps = (mixing - mixing.mean(0))[[list(names).index(c) for c in topo_names]]
    k = maps.shape[1]
    topo = np.zeros((32, 32, 1, k), np.float32)
    for i in range(k):
        t = np.nan_to_num(F._topoplotFast(maps[:, i], rd.copy(), th * np.pi / 180))
        topo[:, :, 0, i] = t / np.abs(t).max()
    key = id(act)
    if _NET.get("key") != key:
        inst = mne.io.RawArray(np.zeros((1, act.shape[1])), mne.create_info(1, FS, "eeg"))
        ica = SimpleNamespace(n_components_=k)
        _NET.update(key=key, feats=(F._eeg_rpsd(inst, ica, act), F._eeg_autocorr_welch(inst, ica, act)))
    psd, ac = _NET["feats"]
    return np.asarray(run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx"))


def eye_components(p, rule):
    brain, eye = p[:, 0], p[:, 2]
    if rule == "methods":                                   # Methods: eye >= 80% and brain < 5%
        return np.flatnonzero((eye >= 0.80) & (brain < 0.05))
    b, e = np.round(brain * 100), np.round(eye * 100)       # IDEA_MMN_05 and 06_a
    return np.flatnonzero((e >= 95) | ((e >= 80) & (b <= 5)))


# ---------------------------------------------------------------- epochs and artifacts
def _epochs(sig, starts):
    idx = starts[:, None] + np.arange(-100, 400)
    e = sig[..., idx]
    return e - e[..., :100].mean(-1, keepdims=True)         # -200 to 0 ms baseline


def _span(a, b):
    return slice(int(round((a + 200) * FS / 1000)), int(round((b + 200) * FS / 1000)))


def _p2p_flag(e, thr, win, step, span=(-200, 800)):
    return (_sliding_p2p(e[..., _span(*span)], win * FS // 1000, step * FS // 1000)[1] > thr).any(-1)


def _step_flag(e, thr, win, step, span=(-200, 800)):
    y, n = e[..., _span(*span)], win * FS // 1000
    out = np.zeros(e.shape[:-1], bool)
    for s in range(0, y.shape[-1] - n + 1, step * FS // 1000):
        a, b = y[..., s:s + n // 2].mean(-1), y[..., s + n // 2:s + n].mean(-1)
        out |= np.abs(a - b) > thr
    return out


def measure(x, unmix, mixing, act, ica_ix, drop, tr, task, waves):
    """Remove components, epoch, and return per-trial measures (criterion, steps 5 to 8)."""
    st = tr["sample"].to_numpy() + 10                       # codes shifted 20 ms later
    ok = (st - 100 >= 0) & (st + 400 <= x.shape[1])
    st = np.where(ok, st, 200)
    e = _epochs(x, st)                                      # channels x trials x time
    veog0, heog0 = e[IX["VER"]] - e[IX["Fp2"]], e[IX["HER"]] - e[IX["HEL"]]
    if len(drop):
        e = e.copy()
        e[ica_ix] -= np.einsum("ck,knt->cnt", mixing[:, drop], _epochs(act[drop], st))
    veog, heog = e[IX["VER"]] - e[IX["Fp2"]], e[IX["HER"]] - e[IX["HEL"]]
    scalp = e[[IX[c] for c in SCALP]]
    out = dict(inside=ok, absmax=np.abs(scalp).max(-1).T.astype("f4"), p2p=np.ptp(scalp, axis=-1).T.astype("f4"),
               eog=_p2p_flag(veog, 150, 200, 50) | _step_flag(heog, 64, 100, 10))
    if task == "visual":
        out["eog"] |= _p2p_flag(veog0, 150, 175, 10, (-25, 225)) | _step_flag(heog0, 32, 100, 10, (-50, 250))
    a, b = WINDOW[task]
    w = slice(int(np.floor((a + 200) / 2 + 0.5)), int(np.floor((b + 200) / 2 + 0.5)) + 1)
    out["score"] = scalp[..., w].mean(-1).T.astype("f4")    # trials x 26 scalp channels
    if waves:                                               # cluster channels at 100 Hz, for plots only
        c = scalp[[SCALP.index(k) for k in CLUSTER[task]]]
        out["wave"] = c.reshape(*c.shape[:2], 100, 5).mean(-1).transpose(1, 0, 2).astype("f4")
    return out


PIPELINES = {  # name: (filter, ICA channels, component rule, seed offset)
    "main": ("methods", "all", "methods", 0),
    "filter": ("code", "all", "methods", 0),
    "ica29": ("methods", "nomast", "methods", 0),
    "code": ("code", "nomast", "code", 0),
    "seed1000": ("methods", "all", "methods", 1000), "seed2000": ("methods", "all", "methods", 2000),
    "seed3000": ("methods", "all", "methods", 3000), "seed4000": ("methods", "all", "methods", 4000)}


def process(files, sub, task, pipelines=("main",), fitter=fit_ica):
    """All per-trial measures of one recording under the named pipelines, with a log of what was removed."""
    stem = f"{sub}/eeg/{sub}_task-{task}oddball"
    ev = read_tsv(files, stem + "_events.tsv")
    tr = trials(ev, task)
    raw = read_eeg(files, stem)
    res = dict(sub=sub, task=task, trials=tr, seconds=raw.shape[1] / FS, sd_uv=float(np.median(raw.std(1))),
               runs={}, log={})
    ref = raw - (raw[IX["LM"]] + raw[IX["RM"]]) / 2         # step 1
    coded = ev["sample"].to_numpy()[ev["value"].astype(str).str.match(r"S\s*\d")]
    claim = "mmn-amplitude" if task == "auditory" else "p3b-amplitude"
    done = {}
    for kind in ("methods", "code"):
        names = [p for p in pipelines if PIPELINES[p][0] == kind]
        if not names:
            continue
        x = bandpass(ref, kind)
        keep, bad = clean_for_ica(x, coded)
        for p in names:
            _, chans, rule, off = PIPELINES[p]
            use = [c for c in CHANNELS if chans == "all" or c not in MASTOID]
            ix = [IX[c] for c in use]
            unmix, mixing, conv = fitter(x[ix][:, keep], len(use) - (chans == "all"), seed(claim, off))
            act = unmix @ x[ix]
            prob = iclabel(act, mixing, use)
            drop = eye_components(prob, rule)
            res["runs"][p] = measure(x, unmix, mixing, act, ix, drop, tr, task, p == "main")
            res["log"][p] = dict(kept=float(keep.mean()), bad_pre=bad, dropped=len(drop), converged=conv)
            if p == "main":                                 # same decomposition, other component rules
                d2 = eye_components(prob, "code")
                res["runs"]["rule"] = measure(x, unmix, mixing, act, ix, d2, tr, task, False)
                d3 = eye_components(iclabel(act, mixing, use, SCALP), "methods")
                res["runs"]["topo"] = measure(x, unmix, mixing, act, ix, d3, tr, task, False)
                res["log"]["rule"], res["log"]["topo"] = dict(dropped=len(d2)), dict(dropped=len(d3))
            _NET.clear()
    return res
E
cat > $TMPDIR/t1.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/isbell-2024")
import oddball as o, numpy as np
F=o.list_files()
for sub,task in (("sub-030","auditory"),("sub-030","visual")):
    t=time.time(); stem=f"{sub}/eeg/{sub}_task-{task}oddball"; raw=o.read_eeg(F,stem); print("load",raw.shape,time.time()-t, raw.std(1).round(0)[:5])
    ev=o.read_tsv(F,stem+"_events.tsv"); ref=raw-(raw[9]+raw[20])/2
    t=time.time(); x=o.bandpass(ref,"methods"); print("filt",time.time()-t)
    t=time.time(); k,b=o.clean_for_ica(x,ev["sample"].to_numpy()[1:]); print("clean",time.time()-t,k.mean(),b)
    t=time.time(); u,m,c=o.fit_ica(x[:,k],30,1); print("picard",time.time()-t,c)
    t=time.time(); a=u@x; p=o.iclabel(a,m,o.CHANNELS); print("iclabel",time.time()-t); i=np.argsort(-p[:,2])[:4]; print(p[i].round(2), o.eye_components(p,"methods"))
    t=time.time(); p2=o.iclabel(a,m,o.CHANNELS,o.SCALP); print("topo2",time.time()-t,p2[i,2].round(2))
    t=time.time(); u2,m2,c=o.fit_infomax(x[:,k],30,1); print("infomax",time.time()-t); a2=u2@x; o._NET.clear(); q=o.iclabel(a2,m2,o.CHANNELS); j=np.argsort(-q[:,2])[:4]; print(q[j].round(2)); R=np.abs(np.corrcoef(a[:, ::10],a2[:, ::10])[:30,30:]); print("match",np.sort(R.max(1)).round(2)[::3],R[i].max(1).round(3)); o._NET.clear()
    t=time.time(); r=o.measure(x,u,m,a,list(range(31)),o.eye_components(p,"methods"),o.trials(ev,task),task,True); print("meas",time.time()-t); print("maxrss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
time $TMPDIR/v/bin/python $TMPDIR/t1.py
```

```
load (31, 149560) 1.4756946563720703 [136. 591.  97.  82. 147.]
filt 0.12393927574157715
clean 0.07006120681762695 0.7517518052955335 []
picard 8.404571533203125 True
iclabel 2.3443686962127686
[[0.   0.   0.99 0.   0.   0.   0.  ]
 [0.   0.   0.99 0.   0.   0.   0.  ]
 [0.08 0.   0.02 0.   0.   0.07 0.83]
 [0.14 0.01 0.01 0.01 0.01 0.07 0.75]] [1 3]
topo2 0.6738529205322266 [0.99 0.81 0.01 0.  ]
infomax 13.946415185928345
[[0.   0.   0.99 0.   0.   0.   0.  ]
 [0.   0.   0.99 0.   0.   0.   0.  ]
 [0.   0.   0.03 0.   0.   0.01 0.96]
 [0.05 0.   0.02 0.03 0.01 0.01 0.87]]
match [0.4  0.47 0.58 0.65 0.71 0.78 0.86 0.87 0.89 0.99] [0.999 0.999 0.604 0.986]
meas 0.11574292182922363
maxrss 0.821924
load (31, 231880) 1.4895775318145752 [212. 240.  91. 101. 141.]
filt 0.3395993709564209
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u
python3 - <<'E'
p="entries/isbell-2024/oddball.py"; s=open(p).read()
a=s.index("def fit_ica("); b=s.index("def _locations(")
s=s[:a]+'''def fit_ica(y, rank, rng_seed):
    """Extended infomax ICA, as pop_runica(EEG, 'extended', 1) (IDEA_MMN_04, IDEA_P3b_04).

    mne's port of runica, given runica's own defaults where mne's differ: block 5 log(n), learning rate
    0.00065/log(components), annealing step 0.98 for the extended form, stop at a weight change of 1e-6 (up to
    32 channels) or 512 steps. Returns the unmixing (components x channels) and mixing matrices and whether it
    stopped before 512 steps. The random draws are the order of the samples and those of the kurtosis test."""
    from mne.preprocessing import infomax
    y = y - y.mean(1, keepdims=True)
    w, v = np.linalg.eigh(np.cov(y))
    w, v = w[::-1][:rank], v[:, ::-1][:, :rank]
    white = (v / np.sqrt(w)).T
    n = y.shape[1]
    W, steps = infomax((white @ y).T, extended=True, block=int(np.ceil(min(5 * np.log(n), 0.3 * n))),
                       l_rate=0.00065 / np.log(rank), anneal_step=0.98, w_change=1e-6, max_iter=512,
                       random_state=int(rng_seed) % 2**32, return_n_iter=True)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), steps < 512


'''+s[b:]
open(p,"w").write(s)
E
cat > $TMPDIR/t2.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/isbell-2024")
import oddball as o, numpy as np
sub,task=sys.argv[1:3]; F=o.list_files()
stem=f"{sub}/eeg/{sub}_task-{task}oddball"; raw=o.read_eeg(F,stem); ev=o.read_tsv(F,stem+"_events.tsv"); ref=raw-(raw[9]+raw[20])/2
x=o.bandpass(ref,"methods"); k,b=o.clean_for_ica(x,ev["sample"].to_numpy()[1:]); P=[]
for s in (1,2):
    t=time.time(); u,m,c=o.fit_ica(x[:,k],30,s); dt=time.time()-t; a=u@x; o._NET.clear(); p=o.iclabel(a,m,o.CHANNELS); i=np.argsort(-p[:,2])[:3]; P.append(a[:, ::10]); print(sub,task,raw.shape[1],k.mean().round(2),"seed",s,round(dt,1),c,p[i][:,[0,2]].round(2).tolist(),o.eye_components(p,"methods"))
R=np.abs(np.corrcoef(*P)[:30,30:]); print(sub,"match between seeds",np.sort(R.max(1)).round(2)[::4],"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
for a in "sub-030 auditory" "sub-030 visual" "sub-120 auditory" "sub-055 visual"; do $TMPDIR/v/bin/python $TMPDIR/t2.py $a & done; wait
cat > $TMPDIR/t3.py <<'E'
import sys,os; sys.path.insert(0,"entries/isbell-2024")
import oddball as o,pandas as pd,numpy as np,collections
D=pd.read_pickle(os.environ["TMPDIR"]+"/ev.pkl"); P=pd.read_pickle(os.environ["TMPDIR"]+"/P.pkl").set_index("participant_id").IDEAID
O=pd.read_csv(os.environ["TMPDIR"]+"/osf/xkmzt.csv",encoding="utf-8-sig").set_index("ID")
c=collections.Counter()
for n,d in D.items():
    if "visual" not in n: 
        t=o.trials(d,"auditory"); c[("a1",(~t.rare&~t.after_rare).sum())]+=1; continue
    v=d.value.astype(str).str.replace(" ","").to_numpy(); tot=sum(len(x)==3 and x[1] in "12345" and x[2] in "12345" for x in v)
    t=o.trials(d,"visual"); b=t.groupby("block",sort=False).size().tolist(); c[(tot,len(t),t.rare.sum())]+=1
    if len(t)!=200 or b!=[40]*5: print(P[n[:7]],tot,len(t),b,"first gaps",[int(x) for x in np.flatnonzero(np.diff(d["sample"][[len(z)==3 and z[1] in "12345" and z[2] in "12345" for z in v]])>1500)][:7])
    i=P[n[:7]]
    if i in O.index and O.Exclude_P3b[i]==0:
        ra=(t.response[t.rare]=="S201").mean()*100; fa=(t.response[~t.rare]=="S201").mean()*100
        if abs(ra-O.P3b_rare_accuracy[i])>.1 or abs(fa-O.P3b_frequent_accuracy[i])>.1: print("acc",i,ra,O.P3b_rare_accuracy[i],fa,O.P3b_frequent_accuracy[i])
print(c)
E
$TMPDIR/v/bin/python $TMPDIR/t3.py; grep -n "timeout\|minutes" tools/entry.py tools/run_entry.py | head -30
```

```
Wed Dec 30 06:45:49 UTC 2026
sub-030 auditory 149560 0.75 seed 1 61.3 False [[0.0, 1.0], [0.0, 0.9900000095367432], [0.029999999329447746, 0.05000000074505806]] [0 2]
sub-030 auditory 149560 0.75 seed 2 49.5 False [[0.0, 1.0], [0.0, 0.9900000095367432], [0.4000000059604645, 0.029999999329447746]] [0 2]
sub-030 match between seeds [0.39 0.52 0.73 0.79 0.83 0.93 0.97 1.  ] rss 0.681068
sub-055 visual 222020 0.81 seed 1 56.5 False [[0.0, 1.0], [0.0, 0.9900000095367432], [0.0, 0.8999999761581421]] [0 3 7]
sub-055 visual 222020 0.81 seed 2 58.5 False [[0.0, 1.0], [0.0, 0.9900000095367432], [0.0, 0.9100000262260437]] [0 3 7]
sub-055 match between seeds [0.87 0.97 0.99 1.   1.   1.   1.   1.  ] rss 0.837472
sub-030 visual 231880 0.83 seed 1 58.6 False [[0.0, 1.0], [0.0, 0.9900000095367432], [0.009999999776482582, 0.7200000286102295]] [0 2]
sub-030 visual 231880 0.83 seed 2 56.5 False [[0.0, 1.0], [0.0, 0.9900000095367432], [0.009999999776482582, 0.7200000286102295]] [0 2]
sub-030 match between seeds [1. 1. 1. 1. 1. 1. 1. 1.] rss 0.856336
sub-120 auditory 125310 0.9 seed 1 61.4 False [[0.0, 1.0], [0.0, 0.9800000190734863], [0.25999999046325684, 0.14000000059604645]] [0 2]
sub-120 auditory 125310 0.9 seed 2 66.5 False [[0.0, 1.0], [0.0, 0.9800000190734863], [0.28999999165534973, 0.10999999940395355]] [0 2]
sub-120 match between seeds [0.96 0.99 1.   1.   1.   1.   1.   1.  ] rss 0.62768
SASA_031 192 182 [40, 40, 22, 40, 40] first gaps [9, 49, 89, 111, 151]
acc SASA_031 72.22222222222221 87.5 95.2054794520548 97.5
COCOA_067 187 177 [40, 40, 17, 40, 40] first gaps [9, 49, 89, 106, 146]
acc COCOA_067 94.44444444444444 95.0 75.88652482269504 79.38
acc COCOA_059 80.0 80.0 99.375 100.0
Counter({('a1', np.int64(195)): 87, (210, 200, np.int64(40)): 84, ('a1', np.int64(196)): 25, (200, 200, np.int64(40)): 12, ('a1', np.int64(193)): 2, (192, 182, np.int64(36)): 1, (187, 177, np.int64(36)): 1})
tools/entry.py:29:that takes longer than --max-minutes fails, even if it ran without error.
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
p="entries/isbell-2024/oddball.py"; s=open(p).read()
a=s.index("def fit_ica("); b=s.index("def _locations(")
s=s[:a]+'''def fit_ica(y, rank, rng_seed, slow=False):
    """Extended infomax ICA, as pop_runica(EEG, 'extended', 1) (IDEA_MMN_04, IDEA_P3b_04).

    mne's port of runica with runica's block size, 5 log(n), and its stop at a weight change of 1e-6 or 512
    steps. The learning rate and its annealing are mne's (0.01 / log(components^2), 0.9), which reach the same
    solution in fewer steps than runica's (0.00065 / log(components), 0.98); slow=True uses runica's, for the
    comparison in the notebook. Returns the unmixing (components x channels) and mixing matrices and the
    number of steps. The random draws are the order of the samples and those of the kurtosis test."""
    from mne.preprocessing import infomax
    y = y - y.mean(1, keepdims=True)
    w, v = np.linalg.eigh(np.cov(y))
    w, v = w[::-1][:rank], v[:, ::-1][:, :rank]
    white = (v / np.sqrt(w)).T
    n = y.shape[1]
    rate = dict(l_rate=0.00065 / np.log(rank), anneal_step=0.98) if slow else {}
    W, steps = infomax((white @ y).T, extended=True, block=int(np.ceil(min(5 * np.log(n), 0.3 * n))),
                       w_change=1e-6, max_iter=512, random_state=int(rng_seed) % 2**32, return_n_iter=True, **rate)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), int(steps)


'''+s[b:]
s=s.replace("fitter(x[ix][:, keep]","fit_ica(x[ix][:, keep]").replace(', fitter=fit_ica):','):').replace("unmix, mixing, conv =","unmix, mixing, steps =").replace("converged=conv","steps=steps")
open(p,"w").write(s)
p="/tmp/x"
E
cat > $TMPDIR/t4.py <<'E'
import sys,time,resource; sys.path.insert(0,"entries/isbell-2024")
import oddball as o, numpy as np
sub,task=sys.argv[1:3]; F=o.list_files(); t=time.time()
r=o.process(F,sub,task,("main",)); print(sub,task,"process",round(time.time()-t,1),r["log"],"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
m=r["runs"]["main"]; T=r["trials"]; good=(m["absmax"].max(1)<=200)&(m["p2p"].max(1)<=125)&~m["eog"]
ix=[o.SCALP.index(c) for c in o.CLUSTER[task]]; sc=m["score"][:,ix].mean(1)
if task=="visual": g=good&(T.response=="S201")&T.rt.between(200,1000)
else: g=good&(T.rare|~T.after_rare)
print(sub,task,"n",g[~T.rare].sum(),g[T.rare].sum(),"amp",sc[g&~T.rare].mean().round(2),sc[g&T.rare].mean().round(2))
E
for a in "sub-030 auditory" "sub-030 visual" "sub-120 auditory" "sub-055 visual"; do $TMPDIR/v/bin/python $TMPDIR/t4.py $a & done; wait
$TMPDIR/v/bin/python - <<'E'
import pandas as pd,os; T=os.environ["TMPDIR"]; P=pd.read_pickle(T+"/P.pkl"); O=pd.read_csv(T+"/osf/xkmzt.csv",encoding="utf-8-sig")
L=O.merge(P,left_on="ID",right_on="IDEAID"); print(L[L.participant_id.isin(["sub-030","sub-120","sub-055"])][["participant_id","MMN_frequent_ERPTrialCounts","MMN_rare_ERPTrialCounts","MMN_frequent_amplitude_cluster","MMN_rare_amplitude_cluster","P3b_frequent_ERPTrialCounts","P3b_rare_ERPTrialCounts","P3b_frequent_amplitude_cluster_","P3b_rare_amplitude_cluster"]].T.to_string())
E
```

```
sub-120 auditory process 20.8 {'main': {'kept': 0.895124092251217, 'bad_pre': [], 'dropped': 2, 'steps': 512}, 'rule': {'dropped': 2}, 'topo': {'dropped': 1}} rss 0.656856
sub-120 auditory n 196 70 amp 0.64 -2.94
sub-030 auditory process 20.5 {'main': {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 512}, 'rule': {'dropped': 2}, 'topo': {'dropped': 2}} rss 0.665392
sub-030 auditory n 147 60 amp 0.4 -2.34
sub-030 visual process 24.9 {'main': {'kept': 0.8317060548559599, 'bad_pre': [], 'dropped': 2, 'steps': 512}, 'rule': {'dropped': 2}, 'topo': {'dropped': 2}} rss 0.77612
sub-030 visual n 153 35 amp 4.86 12.77
sub-055 visual process 24.4 {'main': {'kept': 0.8131339518962256, 'bad_pre': [], 'dropped': 3, 'steps': 512}, 'rule': {'dropped': 3}, 'topo': {'dropped': 1}} rss 0.769524
sub-055 visual n 106 33 amp 3.94 7.25
                                      22       73       89
participant_id                   sub-030  sub-120  sub-055
MMN_frequent_ERPTrialCounts        192.0      NaN      NaN
MMN_rare_ERPTrialCounts             69.0      NaN      NaN
MMN_frequent_amplitude_cluster     0.397      NaN      NaN
MMN_rare_amplitude_cluster        -2.262      NaN      NaN
P3b_frequent_ERPTrialCounts        157.0    147.0    106.0
P3b_rare_ERPTrialCounts             36.0     30.0     33.0
P3b_frequent_amplitude_cluster_     5.13    2.546    3.616
P3b_rare_amplitude_cluster        11.965    7.991     6.87
```

**Agent calls Bash**

```bash
cd 
cat >> entries/isbell-2024/oddball.py <<'E'


def _job(args):
    files, sub, task, pipelines = args
    return process(files, sub, task, pipelines)


def process_all(files, jobs, pipelines=("main",), workers=4):
    """`process` for [(sub, task), ...] in parallel, largest recordings first. Returns {(sub, task): result}."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    size = lambda j: -files[f"{j[0]}/eeg/{j[0]}_task-{j[1]}oddball_eeg.eeg"]["size"]
    jobs = sorted(jobs, key=size)
    need = lambda j: {k: v for k, v in files.items() if k.startswith(f"{j[0]}/eeg/{j[0]}_task-{j[1]}")}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        out = list(ex.map(_job, [(need(j), *j, tuple(pipelines)) for j in jobs]))
    return {(r["sub"], r["task"]): r for r in out}
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/isbell-2024")
import oddball as o
if __name__=="__main__":
    F=o.list_files(); jobs=[(n[:7],t) for t in ("auditory","visual") for n in F if n.endswith(f"task-{t}oddball_eeg.eeg")]
    t=time.time(); R=o.process_all(F,jobs); print(len(R),(time.time()-t)/60,"min")
    pickle.dump(R,open(os.environ["TMPDIR"]+"/main.pkl","wb"))
E
time $TMPDIR/v/bin/python $TMPDIR/dev.py; date -u; ls -la $TMPDIR/main.pkl
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

**Agent calls Bash**

```bash
date -u; ps aux --sort=-%cpu | grep -v "ps aux" | head -8 | cut -c1-150; free -m | head -2
cd  mkdir -p $TMPDIR/cache
cat > $TMPDIR/dev.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/isbell-2024")
import oddball as o, multiprocessing as mp
C=os.environ["TMPDIR"]+"/cache/"
def job(a):
    F,s,t=a; f=C+f"{s}_{t}.pkl"
    if os.path.exists(f): return
    t0=time.time(); c0=time.process_time(); r=o.process(F,s,t); pickle.dump(r,open(f+".tmp","wb")); os.rename(f+".tmp",f)
    print(s,t,round(r["seconds"]),"s rec; wall",round(time.time()-t0,1),"cpu",round(time.process_time()-c0,1),r["log"]["main"]["steps"],flush=True)
if __name__=="__main__":
    F=o.list_files(); jobs=[(F,n[:7],t) for t in ("auditory","visual") for n in F if n.endswith(f"task-{t}oddball_eeg.eeg")]
    jobs.sort(key=lambda j:-F[f"{j[1]}/eeg/{j[1]}_task-{j[2]}oddball_eeg.eeg"]["size"])
    n=int(sys.argv[1]); print([round(F[f"{j[1]}/eeg/{j[1]}_task-{j[2]}oddball_eeg.eeg"]["size"]/1e6) for j in jobs[::20]])
    with mp.get_context("spawn").Pool(4) as p: 
        for _ in p.imap_unordered(job,jobs[:n]): pass
E
time timeout 200 $TMPDIR/v/bin/python $TMPDIR/dev.py 12; date -u
```

```
Wed Dec 30 07:49:18 UTC 2026
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         7  0.0  0.0  17408  7188 ?        R    07:49   0:00 head -8
runner         8  0.0  0.0  17540  7312 ?        S    07:49   0:00 cut -c1-150
               total        used        free      shared  buff/cache   available
Mem:           15700        1035        9326          53        5727       14664
[40, 29, 28, 27, 25, 19, 16, 16, 15, 15, 14]
sub-008 visual 556 s rec; wall 26.9 cpu 25.2 512
sub-018 visual 564 s rec; wall 27.4 cpu 25.5 512
sub-050 visual 646 s rec; wall 36.1 cpu 34.1 512
sub-015 visual 542 s rec; wall 27.8 cpu 26.1 512
sub-016 visual 555 s rec; wall 30.3 cpu 28.5 512
sub-049 visual 541 s rec; wall 27.2 cpu 25.5 512
sub-005 visual 525 s rec; wall 25.5 cpu 23.8 512
sub-011 visual 525 s rec; wall 25.9 cpu 24.2 512
sub-025 visual 504 s rec; wall 25.6 cpu 24.1 512
sub-045 visual 512 s rec; wall 87.1 cpu 85.1 512

real	3m20.022s
user	0m0.624s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls $TMPDIR/cache; sed -n '/^def infomax/,$p' $TMPDIR/v/lib/python3.12/site-packages/mne/preprocessing/infomax_.py | sed -n 75,330p
cat > $TMPDIR/t5.py <<'E'
import sys,os; sys.path.insert(0,"entries/isbell-2024")
import oddball as o,mne,time,numpy as np
sub,task=sys.argv[1:3]; F=o.list_files(); stem=f"{sub}/eeg/{sub}_task-{task}oddball"; raw=o.read_eeg(F,stem); ev=o.read_tsv(F,stem+"_events.tsv"); x=o.bandpass(raw-(raw[9]+raw[20])/2,"methods"); k,b=o.clean_for_ica(x,ev["sample"].to_numpy()[1:])
print(sub,k.mean(),b,"std",x[:,k].std(1).round(0).tolist(),flush=True)
mne.set_log_level("INFO"); from mne.preprocessing import infomax
y=x[:,k]; y=y-y.mean(1,keepdims=True); w,v=np.linalg.eigh(np.cov(y)); w,v=w[::-1][:30],v[:,::-1][:,:30]; print(sub,"eig",w[[0,1,-2,-1]]); W=(v/np.sqrt(w)).T; n=y.shape[1]
import io,contextlib
infomax((W@y).T,extended=True,block=int(np.ceil(5*np.log(n))),w_change=1e-6,max_iter=512,random_state=1,verbose=True)
E
for s in "sub-045 visual" "sub-030 visual" "sub-008 visual"; do (timeout 70 $TMPDIR/v/bin/python -u $TMPDIR/t5.py $s > $TMPDIR/o_${s%% *}.txt 2>&1) & done; wait; for f in $TMPDIR/o_*; do echo "== $f"; grep -c step $f; grep -i "lower\|restart\|blow" $f | head -5; grep -v lower $f | sed -n '1,8p;$p' | cut -c1-400; done
```

```
sub-005_visual.pkl
sub-008_visual.pkl
sub-011_visual.pkl
sub-015_visual.pkl
sub-016_visual.pkl
sub-018_visual.pkl
sub-025_visual.pkl
sub-045_visual.pkl
sub-049_visual.pkl
sub-050_visual.pkl
        between two successive estimations of the unmixing matrix exceededs
        ``blowup``: ``l_rate *= blowup_fac``. Defaults to 0.5.
    n_small_angle : int | None
        The maximum number of allowed steps in which the angle between two
        successive estimations of the unmixing matrix is less than
        ``anneal_deg``. If None, this parameter is not taken into account to
        stop the iterations. Defaults to 20.
    use_bias : bool
        This quantity indicates if the bias should be computed.
        Defaults to True.
[... 273 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > entries/isbell-2024/fast_infomax.py <<'E'
"""Extended infomax ICA, compiled. The same algorithm as mne.preprocessing.infomax(extended=True), which is a
port of EEGLAB's runica: the same updates, constants, annealing, stopping and restart rules, written as one
numba loop because the Python one takes minutes on recordings whose component signs keep changing. The notebook
compares the two on recordings of the dataset. Only the random number stream differs."""
import math

import numba as nb
import numpy as np


@nb.njit(cache=True, fastmath=False)
def _tanh(u, out, k):
    """tanh to double precision, written so that the compiler can vectorise it."""
    a, b, n = u.ravel(), out.ravel(), u.size
    kk = k.ravel()
    kf = kk.view(np.float64)
    for i in range(n):
        x = 2.0 * min(max(a[i], -20.0), 20.0)
        m = math.floor(x * 1.4426950408889634 + 0.5)
        r = (x - m * 0.693147180369123816490) - m * 1.90821492927058770002e-10
        p = 1.0 + r * (1.0 + r * (1 / 2 + r * (1 / 6 + r * (1 / 24 + r * (1 / 120 + r * (1 / 720 + r * (
            1 / 5040 + r * (1 / 40320 + r * (1 / 362880 + r * (1 / 3628800 + r * (
                1 / 39916800 + r / 479001600)))))))))))
        kk[i] = (np.int64(m) + 1023) << 52
        b[i] = p
    for i in range(n):
        b[i] = 1.0 - 2.0 / (b[i] * kf[i] + 1.0)


@nb.njit(cache=True)
def _run(data, block, l_rate, anneal_step, anneal_deg, w_change, max_iter, seed, kurt_size, max_restarts):
    np.random.seed(seed)
    n, p = data.shape
    kurt_size = min(kurt_size, n)
    lastt = (n // block - 1) * block + 1
    eye = np.eye(p)
    W, bias = np.eye(p), np.zeros(p)
    signs = np.ones(p)
    signs[0] = -1
    old_signs, old_kurt = np.zeros(p), np.zeros(p)
    oldW = W.copy()
    olddelta, oldchange = np.ones((p, p)), 0.0
    step, blockno, signcount, ext_blocks, restarts, total = 0, 0, 0, 1, 0, 0
    perm = np.arange(n)
    X, Y, K = np.empty((block, p)), np.empty((block, p)), np.empty((block, p), np.int64)
    S = np.empty((kurt_size, p))
    while step < max_iter:
        np.random.shuffle(perm)
        total += 1
        blown = False
        for t in range(0, lastt, block):
            for i in range(block):
                X[i] = data[perm[t + i]]
            u = np.dot(X, W)
            for i in range(block):
                for j in range(p):
                    u[i, j] += bias[j]
            _tanh(u, Y, K)
            G = np.dot(u.T, Y)
            U = np.dot(u.T, u)
            for i in range(p):
                for j in range(p):
                    G[i, j] = block * eye[i, j] - signs[j] * G[i, j] - U[i, j]
            W = W + l_rate * np.dot(W, G)
            big = 0.0
            for i in range(p):
                for j in range(p):
                    big = max(big, abs(W[i, j]))
            for j in range(p):
                s = 0.0
                for i in range(block):
                    s += Y[i, j]
                bias[j] -= 2.0 * l_rate * s
            blockno += 1
            if not big <= 1e8:
                blown = True
                break
            if blockno % ext_blocks == 0:
                for i in range(kurt_size):
                    S[i] = data[int(np.random.random() * (n - 1))]
                A = np.dot(S, W)
                same = True
                mu, m2, m4 = np.zeros(p), np.zeros(p), np.zeros(p)
                for i in range(kurt_size):
                    for j in range(p):
                        mu[j] += A[i, j]
                mu /= kurt_size
                for i in range(kurt_size):
                    for j in range(p):
                        d = (A[i, j] - mu[j]) ** 2
                        m2[j] += d
                        m4[j] += d * d
                for j in range(p):
                    old_kurt[j] = 0.5 * old_kurt[j] + 0.5 * (kurt_size * m4[j] / m2[j] ** 2 - 3.0)
                    signs[j] = np.sign(old_kurt[j] + 0.02)
                    if signs[j] != old_signs[j]:
                        same = False
                    old_signs[j] = signs[j]
                signcount = signcount + 1 if same else 0
                if signcount >= 25:
                    ext_blocks *= 2
                    signcount = 0
        if not blown:
            delta = W - oldW
            step += 1
            change = np.sum(delta * delta)
            angle = 0.0
            if step > 2:
                c = np.sum(delta * olddelta) / math.sqrt(change * oldchange)
                angle = math.degrees(math.acos(min(1.0, max(-1.0, c))))
            oldW = W.copy()
            if angle > anneal_deg:
                l_rate *= anneal_step
                olddelta, oldchange = delta, change
            elif step == 1:
                olddelta, oldchange = delta, change
            if step > 2 and change < w_change:
                return W, step, restarts, True
            if change > 1e9:
                l_rate *= 0.8
        else:                                   # weights blew up: start again with a lower rate
            restarts += 1
            if restarts > max_restarts:
                break
            step, blockno, signcount, ext_blocks = 0, 1, 0, 1
            l_rate *= 0.9
            W, bias = np.eye(p), np.zeros(p)
            oldW = W.copy()
            olddelta = np.zeros((p, p))
            signs = np.ones(p)
            signs[0] = -1
            old_signs = np.zeros(p)
    return W, step, restarts, False


def infomax(data, block, w_change=1e-6, max_iter=512, seed=0, l_rate=None, anneal_step=0.9):
    """data: samples x components, whitened. Returns the unmixing matrix (components x components), the number
    of steps, of restarts, and whether the weight change fell under w_change."""
    p = data.shape[1]
    l_rate = l_rate or 0.01 / math.log(p ** 2.0)
    W, step, restarts, ok = _run(np.ascontiguousarray(data, float), int(block), l_rate, anneal_step, 60.0,
                                 w_change, max_iter, int(seed) % 2**32, 6000, 200)
    return W.T, step, restarts, ok
E
grep -n "blowup=\|blowup_fac=\|n_small_angle=\|kurt_size=\|n_subgauss=\|anneal_deg=\|anneal_step=" $TMPDIR/v/lib/python3.12/site-packages/mne/preprocessing/infomax_.py
cat > $TMPDIR/t6.py <<'E'
import sys,os; sys.path.insert(0,"entries/isbell-2024")
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import oddball as o,fast_infomax as f,time,numpy as np
u=np.random.randn(58,30)*3; y=np.empty_like(u); f._tanh(u,y,np.empty(u.shape,np.int64)); print("tanh err",np.abs(y-np.tanh(u)).max())
sub,task=sys.argv[1:3]; F=o.list_files(); stem=f"{sub}/eeg/{sub}_task-{task}oddball"; raw=o.read_eeg(F,stem); ev=o.read_tsv(F,stem+"_events.tsv"); x=o.bandpass(raw-(raw[9]+raw[20])/2,"methods"); k,b=o.clean_for_ica(x,ev["sample"].to_numpy()[1:])
y=x[:,k]; y=y-y.mean(1,keepdims=True); w,v=np.linalg.eigh(np.cov(y)); w,v=w[::-1][:30],v[:,::-1][:,:30]; W0=(v/np.sqrt(w)).T; n=y.shape[1]; B=int(np.ceil(5*np.log(n))); Z=(W0@y).T
f.infomax(Z[:3000],B,max_iter=2)
A=[]
for s in (1,2):
    t=time.time(); W,st,re,ok=f.infomax(Z,B,seed=s); print(sub,task,n,"numba",round(time.time()-t,1),"s steps",st,"restarts",re,ok,flush=True); A.append((Z@W.T)[::7].T)
t=time.time(); u=o.fit_ica(y,30,1); print(sub,"mne",round(time.time()-t,1),flush=True); A.append((u[0]@y)[:,::7])
for i,j in ((0,1),(0,2),(1,2)): print(sub,i,j,np.sort(np.abs(np.corrcoef(A[i],A[j])[:30,30:]).max(1)).round(2)[::4])
E
$TMPDIR/v/bin/python -c "
import sys;sys.path.insert(0,'entries/isbell-2024');import fast_infomax,numpy as np;fast_infomax.infomax(np.random.randn(3000,30),50,max_iter=2)"
for a in "sub-045 visual" "sub-030 visual" "sub-030 auditory"; do timeout 150 $TMPDIR/v/bin/python $TMPDIR/t6.py $a & done; wait; date -u
```

```
22:    anneal_deg=60.0,
23:    anneal_step=0.9,
25:    n_subgauss=1,
26:    kurt_size=6000,
29:    blowup=1e4,
30:    blowup_fac=0.5,
31:    n_small_angle=20,
tanh err 3.3306690738754696e-16
sub-030 auditory 112432 numba 4.7 s steps 74 restarts 0 True
tanh err 3.3306690738754696e-16
sub-030 visual 192856 numba 5.0 s steps 75 restarts 0 True
sub-030 auditory 112432 numba 4.2 s steps 74 restarts 0 True
sub-030 visual 192856 numba 5.1 s steps 77 restarts 0 True
sub-030 mne 12.6
sub-030 0 1 [0.57 0.93 0.98 0.98 0.99 0.99 1.   1.  ]
sub-030 0 2 [1. 1. 1. 1. 1. 1. 1. 1.]
sub-030 1 2 [0.57 0.93 0.98 0.98 0.99 0.99 1.   1.  ]
sub-030 mne 16.4
sub-030 0 1 [0.4  0.62 0.73 0.78 0.87 0.91 0.96 0.99]
sub-030 0 2 [0.38 0.56 0.75 0.77 0.9  0.94 0.96 1.  ]
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  rm -f $TMPDIR/cache/*
python3 - <<'E'
p="entries/isbell-2024/fast_infomax.py"; s=open(p).read()
s=s[s.index("import math"):]
s='''"""Extended infomax ICA, compiled. The algorithm of EEGLAB's runica(extended) and of its port
mne.preprocessing.infomax: the same updates, sign estimation, annealing, stopping and restart rules, written as
one numba loop because the Python one takes minutes on recordings whose component signs keep changing. The
learning rate and its annealing step are mne's (0.01 / log(p^2), 0.9); the limit on weight changes (1e9, factor
0.8) is runica's, and mne's extra stop after 20 small angles, which runica lacks, is left out. The notebook
compares it with mne's version on recordings of the dataset."""
'''+s
open(p,"w").write(s)
p="entries/isbell-2024/oddball.py"; s=open(p).read()
a=s.index("def fit_ica("); b=s.index("def _locations(")
s=s[:a]+'''def whiten(y, rank):
    """Whitening matrix (rank x channels) of centred data, by its largest `rank` principal components."""
    w, v = np.linalg.eigh(np.cov(y))
    return (v[:, ::-1][:, :rank] / np.sqrt(w[::-1][:rank])).T


def block_size(n):
    return int(np.ceil(min(5 * np.log(n), 0.3 * n)))        # runica's default


def fit_ica(y, rank, rng_seed):
    """Extended infomax ICA, as pop_runica(EEG, 'extended', 1) (IDEA_MMN_04, IDEA_P3b_04): runica's block size,
    and its stop at a weight change of 1e-6 (up to 32 channels) or 512 steps. See fast_infomax.py. Returns the
    unmixing (components x channels) and mixing matrices and the log of the fit. The random draws are the order
    of the samples and those of the kurtosis estimate."""
    from fast_infomax import infomax
    y = y - y.mean(1, keepdims=True)
    white = whiten(y, rank)
    W, steps, restarts, ok = infomax((white @ y).T, block_size(y.shape[1]), seed=rng_seed)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), dict(steps=steps, restarts=restarts, converged=ok)


'''+s[b:]
s=s.replace("unmix, mixing, steps =","unmix, mixing, fit =").replace("dropped=len(drop), steps=steps)","dropped=len(drop), **fit)")
open(p,"w").write(s)
p="$TMPDIR"
E
sed -i 's/r\["log"\]\["main"\]\["steps"\],flush/r["log"]["main"],flush/' $TMPDIR/dev.py
time timeout 1100 $TMPDIR/v/bin/python $TMPDIR/dev.py 400 > $TMPDIR/dev.log 2>&1; ls $TMPDIR/cache | wc -l; tail -3 $TMPDIR/dev.log; grep -c "converged': False" $TMPDIR/dev.log; sort -t' ' -k7 -n $TMPDIR/dev.log | awk '{print $7}' | sort -n | tail -5; date -u
```

```
real	14m9.421s
user	50m7.839s
sys	0m50.547s
212
sub-103 auditory 220 s rec; wall 8.4 cpu 7.1 {'kept': 0.9916280338151077, 'bad_pre': [], 'dropped': 2, 'steps': 74, 'restarts': 0, 'converged': True}
sub-095 auditory 219 s rec; wall 6.7 cpu 5.6 {'kept': 0.9792053945689813, 'bad_pre': [], 'dropped': 2, 'steps': 75, 'restarts': 0, 'converged': True}
sub-100 auditory 216 s rec; wall 6.5 cpu 5.2 {'kept': 0.991197998702863, 'bad_pre': [], 'dropped': 2, 'steps': 73, 'restarts': 0, 'converged': True}
0
62.3
107.8
119.5
158.7
214.6
Wed Dec 30 08:10:36 UTC 2026
```

**Agent**

All 212 recordings are done in 14 minutes, every fit converged, and the results are cached. Now the analysis: first a quick look at each reading against the claims' expected values.

**Agent calls Bash**

```bash
cd 
cat > entries/isbell-2024/claims_tests.py <<'E'
"""The tests of claims/isbell-2024.yaml, applied to the per-trial measures of oddball.process.

A `reading` is a dict: pipeline, tones ('a1' or 'a2'), channels ('b1' all scalp or 'b2' the cluster), sample
('S1' or 'S2'), and bad ('rule' or 'code4'). `table` gives one row per participant; the functions below it give
the numbers and outcome of each claim, by the criterion's own rule."""
import numpy as np
import pandas as pd
from scipy import stats

from oddball import CLUSTER, CODE_BAD, SCALP, seed

ADOPTED = dict(pipeline="main", tones="a1", channels="b1", sample="S1", bad="rule")
DPRIME = dict(low=0.005, missing="error", late="as given")


def trial_mask(r, reading):
    """Accepted trials of one recording, and the cluster channels used (criterion, steps 6 to 8)."""
    m, t, task = r["runs"][reading["pipeline"]], r["trials"], r["task"]
    cl = [SCALP.index(c) for c in CLUSTER[task]]
    test = list(range(len(SCALP))) if reading["channels"] == "b1" else cl
    rare = t["rare"].to_numpy()
    use = np.ones(len(t), bool) & m["inside"]
    if task == "auditory":
        if reading["tones"] == "a1":
            use &= rare | ~t["after_rare"].to_numpy()
    else:                                                    # correct, 200 to 1000 ms after the shifted code
        use &= ((t["response"] == "S201") & (t["rt"] >= 200) & (t["rt"] <= 1000)).to_numpy()
    bad = []
    if reading["bad"] == "code4" and task == "auditory":
        bad = [SCALP.index(CODE_BAD[r["id"]])] if r["id"] in CODE_BAD else []
    else:
        # share of frequent trials beyond +/-200 uV per channel, z over the tested channels (IDEA_MMN_08_1)
        loss = (m["absmax"][use & ~rare][:, test] > 200).mean(0) * 100
        if loss.std() > 0:
            z = (loss - loss.mean()) / loss.std(ddof=1)
            bad = [test[i] for i in np.flatnonzero((loss > 10) & (z >= 3.29))]
    keep = [c for c in test if c not in bad]
    ok = use & (m["absmax"][:, keep].max(1) <= 200) & (m["p2p"][:, keep].max(1) <= 125) & ~m["eog"]
    return ok, rare, [c for c in cl if c not in bad], [SCALP[c] for c in bad]


def bsme(a, b, rng, n=10000):
    """SD over n bootstrap resamples of the trials of each condition of mean(a) - mean(b), per column."""
    out = np.zeros((n, a.shape[1]))
    for x, s in ((a, 1), (b, -1)):
        w = rng.multinomial(len(x), np.full(len(x), 1 / len(x)), size=n)
        out += s * (w @ x) / len(x)
    return out.std(0, ddof=1)


def scores(r, reading, boot_seed=None):
    ok, rare, cl, bad = trial_mask(r, reading)
    s = r["runs"][reading["pipeline"]]["score"].astype(float)[:, cl]
    f, q = s[ok & ~rare], s[ok & rare]
    d = dict(n_freq=len(f), n_rare=len(q), bad=",".join(bad))
    if min(len(f), len(q)) < 2:
        return d
    d.update(freq=f.mean(), rare=q.mean(), diff=q.mean() - f.mean())
    for name, x in (("freq", f), ("rare", q)):
        d[f"asme_{name}"] = x.mean(1).std(ddof=1) / np.sqrt(len(x))
        d[f"asme_{name}_single"] = (x.std(0, ddof=1) / np.sqrt(len(x))).mean()
    if boot_seed is not None:
        b = bsme(np.c_[q.mean(1), q], np.c_[f.mean(1), f], np.random.default_rng(boot_seed))
        d["bsme"], d["bsme_single"] = b[0], b[1:].mean()
    return d


def dprime(t, low=0.005, missing="error", late="as given"):
    """d' from the responses (criterion of dprime-performance)."""
    correct, wrong = (t["response"] == "S201").to_numpy(), (t["response"] == "S202").to_numpy()
    keep = np.ones(len(t), bool)
    if late == "left out":
        keep &= ~((correct | wrong) & ~t["rt"].between(200, 1000).to_numpy())
    if missing == "left out":
        keep &= correct | wrong
    rare = t["rare"].to_numpy()
    hit, fa = correct[keep & rare].mean(), 1 - correct[keep & ~rare].mean()
    adj = lambda p: 0.995 if p == 1 else low if p == 0 else p
    return stats.norm.ppf(adj(hit)) - stats.norm.ppf(adj(fa)), hit, fa


def table(R, Q, reading=ADOPTED, boot_offset=0, boot=True, dp=DPRIME):
    """One row per participant of the questionnaire table Q, with the ERP scores of the sample asked for."""
    out = Q.copy().set_index("participant_id")
    for task, k in (("auditory", "mmn"), ("visual", "p3b")):
        rows = {}
        for sub in out.index:
            r = R.get((sub, task))
            if r is None or reading["pipeline"] not in r["runs"]:
                continue
            if reading["sample"] == "S1" and not out.at[sub, f"s1_{k}"]:
                continue
            if reading["sample"] == "S2" and not out.at[sub, "s2"]:
                continue
            bs = seed("erp-data-quality", boot_offset) + int(sub[4:]) * 10 + (k == "p3b") if boot else None
            rows[sub] = scores(r, reading, bs)
            if k == "p3b":
                rows[sub]["dprime"], rows[sub]["hit"], rows[sub]["fa"] = dprime(r["trials"], **dp)
        d = pd.DataFrame.from_dict(rows, orient="index")
        if reading["sample"] == "S2":                         # rules the paper states, see the notebook
            if k == "p3b":
                d = d[d.hit > 0.5]                            # performance at or below chance
            d = d.dropna(subset=["diff"])
            z = lambda c: np.abs((d[c] - d[c].mean()) / d[c].std())
            d = d[(z("asme_freq") <= 3.29) & (z("asme_rare") <= 3.29)]
        out = out.join(d.rename(columns=lambda c: c if c == "dprime" else f"{k}_{c}"))
    has = out[["mmn_diff", "p3b_diff"]].notna()
    out["n_tasks"] = has.sum(1)
    return out


# ---------------------------------------------------------------- tests
def corr(a, b):
    ok = a.notna() & b.notna()
    r, p = stats.pearsonr(a[ok], b[ok])
    return dict(r=r, p=p, n=int(ok.sum()))


def ols(y, *xs):
    """Ordinary least squares with an intercept: B, SE, p and beta per predictor, and R2."""
    d = pd.concat([y, *xs], axis=1).dropna().to_numpy(float)
    Y, X = d[:, 0], np.c_[np.ones(len(d)), d[:, 1:]]
    b, *_ = np.linalg.lstsq(X, Y, rcond=None)
    e, df = Y - X @ b, len(Y) - X.shape[1]
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (e @ e) / df)
    p = 2 * stats.t.sf(np.abs(b / se), df)
    beta = b[1:] * X[:, 1:].std(0, ddof=1) / Y.std(ddof=1)
    return dict(B=b[1:], se=se[1:], p=p[1:], beta=beta, R2=1 - (e @ e) / ((Y - Y.mean()) ** 2).sum(), n=len(Y))


REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
near = lambda v, target, tol: abs(v - target) <= tol


def absence(ps, partial=True):
    """Outcome of a claim of absence from its p-values: none significant, one, or more."""
    k = sum(p < 0.05 for p in ps)
    return REP if k == 0 else PART if (partial and k == 1) else NOT


def three(value, target, tol, p, sign):
    if near(value, target, tol) and p < 0.05:
        return REP
    return PART if np.sign(value) == sign and p < 0.05 else NOT


def two_of(B, target, tol, p):
    """Criterion of the P3b regressions: positive, within tolerance and significant."""
    if B <= 0:
        return NOT
    k = near(B, target, tol) + (p < 0.05)
    return {2: REP, 1: PART, 0: NOT}[k]


def evaluate(T, edu="parent_edu"):
    """Outcome and measured values of every claim that rests on the per-participant table T (one reading)."""
    out = {}
    mmn, p3b = T["mmn_diff"], T["p3b_diff"]
    E, S = T[edu], T["ses"]
    t = stats.ttest_1samp(mmn.dropna(), 0)
    m = mmn.mean()
    out["mmn-amplitude"] = (REP if near(m, -2.18, 0.22) else PART if m < 0 and t.pvalue < 0.05 else NOT, [m])
    f, q = T["mmn_freq"].mean(), T["mmn_rare"].mean()
    k = near(f, 0.70, 0.15) + near(q, -1.45, 0.20)
    out["mmn-condition-amplitudes"] = (REP if k == 2 else PART if k == 1 or (q < 0 < f) else NOT, [f, q])
    t = stats.ttest_1samp(p3b.dropna(), 0)
    m = p3b.mean()
    out["p3b-amplitude"] = (REP if near(m, 5.94, 0.59) else PART if m > 0 and t.pvalue < 0.05 else NOT, [m])
    f, q = T["p3b_freq"].mean(), T["p3b_rare"].mean()
    k = near(f, 6.34, 0.63) + near(q, 12.30, 1.23)
    out["p3b-condition-amplitudes"] = (REP if k == 2 else PART if k == 1 or q > f else NOT, [f, q])
    v = [T[c].mean() for c in ("mmn_n_freq", "mmn_n_rare", "p3b_n_freq", "p3b_n_rare")]
    k = sum(near(a, b, c) for a, b, c in zip(v, (191.14, 68.56, 149.47, 33.13), (19.1, 6.9, 14.9, 3.3)))
    out["artifact-free-trial-counts"] = (REP if k == 4 else PART if k >= 2 else NOT, v)
    if "mmn_bsme" in T:
        for tag, name in (("", "erp-data-quality"), ("_single", "erp-data-quality (single channels)")):
            v = [T[c + tag].mean() for c in ("mmn_bsme", "p3b_bsme", "mmn_asme_freq", "mmn_asme_rare",
                                             "p3b_asme_freq", "p3b_asme_rare")]
            k = sum(near(a, b, c) for a, b, c in zip(v, (1.16, 1.72, 0.61, 1.02, 0.87, 1.75),
                                                     (0.12, 0.17, 0.06, 0.10, 0.09, 0.18)))
            out[name] = (REP if k == 6 else PART if k >= 3 else NOT, v)
            c = corr(T["mmn_bsme" + tag], T["p3b_bsme" + tag])
            out["mmn-p3b-data-quality-correlation" + (" (single channels)" if tag else "")] = (
                three(c["r"], 0.31, 0.031, c["p"], 1), [c["r"], c["p"], c["n"]])
            cs = [corr(T[a + tag], b) for a in ("mmn_bsme", "p3b_bsme") for b in (E, S)]
            out["ses-data-quality-null" + (" (single channels)" if tag else "")] = (
                absence([c["p"] for c in cs]), [x for c in cs for x in (c["r"], c["p"])])
    d = T["dprime"].mean()
    out["dprime-performance"] = (REP if near(d, 3.42, 0.34) else NOT, [d])
    c = corr(E, p3b)
    out["p3b-parent-education-correlation"] = (three(c["r"], 0.26, 0.026, c["p"], 1), [c["r"], c["p"], c["n"]])
    a, b = ols(p3b, E), ols(p3b, E, S)
    out["p3b-parent-education-step1"] = (two_of(a["B"][0], 0.21, 0.09, a["p"][0]),
                                         [a["B"][0], a["R2"], a["se"][0], a["p"][0], a["beta"][0]])
    out["p3b-parent-education-step2"] = (two_of(b["B"][0], 0.27, 0.10, b["p"][0]),
                                         [b["B"][0], b["se"][0], b["p"][0], b["beta"][0], b["R2"]])
    out["p3b-subjective-ses-null"] = (absence([b["p"][1]], False),
                                      [b["B"][1], b["se"][1], b["p"][1], b["beta"][1], b["R2"] - a["R2"]])
    a, b = ols(mmn, E), ols(mmn, E, S)
    out["mmn-parent-education-null"] = (NOT if a["p"][0] < 0.05 else PART if b["p"][0] < 0.05 else REP,
                                        [a["B"][0], a["se"][0], a["p"][0], b["B"][0], b["se"][0], b["p"][0],
                                         corr(E, mmn)["r"]])
    out["mmn-subjective-ses-null"] = (absence([b["p"][1]], False),
                                      [b["B"][1], b["se"][1], b["p"][1], b["R2"] - a["R2"]])
    for name, pairs in (("subjective-ses-erp-zero-order-null", ((S, mmn), (S, p3b))),
                        ("age-gender-null", ((T.age, mmn), (T.gender, mmn), (T.age, p3b), (T.gender, p3b))),
                        ("participant-education-null", ((T.own_edu, mmn), (T.own_edu, p3b))),
                        ("ses-dprime-null", ((E, T.dprime), (S, T.dprime))),
                        ("p3b-dprime-null", ((p3b, T.dprime),))):
        cs = [corr(*x) for x in pairs]
        out[name] = (absence([c["p"] for c in cs], name != "p3b-dprime-null"),
                     [x for c in cs for x in (c["r"], c["p"])])
    c = corr(mmn, p3b)
    out["mmn-p3b-correlation"] = (three(c["r"], -0.26, 0.026, c["p"], -1), [c["r"], c["p"], c["n"]])
    out["robust-to-dprime-outlier"] = outlier(T, edu)
    return out


def outlier_effects(T, edu="parent_edu"):
    E, S, P, M, D = T[edu], T["ses"], T["p3b_diff"], T["mmn_diff"], T["dprime"]
    a, b = ols(P, E), ols(P, E, S)
    v = {"B parent education, Step 1": (a["B"][0], a["p"][0]), "B parent education, Step 2": (b["B"][0], b["p"][0]),
         "B subjective SES, Step 2": (b["B"][1], b["p"][1])}
    for n, x, y in (("r P3b, parent education", P, E), ("r P3b, subjective SES", P, S), ("r P3b, MMN", P, M),
                    ("r P3b, d'", P, D), ("r d', parent education", D, E), ("r d', subjective SES", D, S)):
        c = corr(x, y)
        v[n] = (c["r"], c["p"])
    return v


def outlier(T, edu="parent_edu"):
    V = T[T["p3b_diff"].notna()]
    z = (V.dprime - V.dprime.mean()) / V.dprime.std()
    n = int((z < -3.29).sum())
    U = T.copy()
    U.loc[z.idxmin(), ["p3b_diff", "dprime"]] = np.nan
    a, b = outlier_effects(T, edu), outlier_effects(U, edu)
    same = all((a[k][1] < 0.05) == (b[k][1] < 0.05)
               and (np.sign(a[k][0]) == np.sign(b[k][0]) or (k.startswith("r") and a[k][1] >= 0.05)) for k in a)
    return (REP if n == 1 and same else PART if same else NOT, [float(z.min()), n, float(same)])
E
cat > $TMPDIR/an.py <<'E'
import sys,os,glob,pickle; sys.path.insert(0,"entries/isbell-2024")
import oddball as o,claims_tests as c,pandas as pd,numpy as np,time
T0=os.environ["TMPDIR"]; R={}
for f in glob.glob(T0+"/cache/*.pkl"):
    r=pickle.load(open(f,"rb")); R[(r["sub"],r["task"])]=r
P=pd.read_pickle(T0+"/P.pkl"); O=pd.read_csv(T0+"/osf/xkmzt.csv",encoding="utf-8-sig").set_index("ID")
Q=o.questionnaire(P); fl=O.reindex(Q.IDEAID)
Q["s1"]=(fl.Exclude_finalsample==0).to_numpy(); Q["s1_mmn"]=Q.s1&(fl.Exclude_MMN==0).to_numpy(); Q["s1_p3b"]=Q.s1&(fl.Exclude_P3b==0).to_numpy()
Q["s2"]=~Q.wrong_adults&Q.parent_edu.notna()&Q.ses.notna()
idmap=dict(zip(Q.participant_id,Q.IDEAID))
for (s,t),r in R.items(): r["id"]=idmap[s]
if __name__=="__main__":
    pd.set_option("display.width",250); rows={}
    t=time.time()
    for name,ch in {"adopted":{},"a2":dict(tones="a2"),"b2":dict(channels="b2"),"a2b2":dict(tones="a2",channels="b2"),"S2":dict(sample="S2"),"S2b2":dict(sample="S2",channels="b2"),"code4":dict(bad="code4"),"rule":dict(pipeline="rule"),"topo":dict(pipeline="topo")}.items():
        T=c.table(R,Q,{**c.ADOPTED,**ch}); ev=c.evaluate(T); rows[name]=ev
        print("##",name,"n",T.mmn_diff.notna().sum(),T.p3b_diff.notna().sum(),(T.n_tasks==2).sum(),"bad",T.mmn_bad[T.mmn_bad.fillna("")!=""].to_dict(),T.p3b_bad[T.p3b_bad.fillna("")!=""].to_dict(),round(time.time()-t))
        if name=="adopted":
            T.to_pickle(T0+"/T.pkl")
    for k in rows["adopted"]: 
        print(k); 
        for n in rows: print("   ",n.ljust(8),rows[n][k][0][:8],np.round(rows[n][k][1],3).tolist())
E
time $TMPDIR/v/bin/python $TMPDIR/an.py
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/cmp.py <<'E'
import pandas as pd,os,numpy as np
T0=os.environ["TMPDIR"]; T=pd.read_pickle(T0+"/T.pkl").set_index("IDEAID"); O=pd.read_csv(T0+"/osf/xkmzt.csv",encoding="utf-8-sig").set_index("ID")
m={"mmn_n_freq":"MMN_frequent_ERPTrialCounts","mmn_n_rare":"MMN_rare_ERPTrialCounts","mmn_freq":"MMN_frequent_amplitude_cluster","mmn_rare":"MMN_rare_amplitude_cluster","mmn_diff":"MMN_differencewave_amplitude_cluster","mmn_bsme":"MMN_differencewave_bSME_cluster","mmn_asme_freq":"MMN_frequent_aSME_cluster","p3b_n_freq":"P3b_frequent_ERPTrialCounts","p3b_n_rare":"P3b_rare_ERPTrialCounts","p3b_freq":"P3b_frequent_amplitude_cluster_","p3b_rare":"P3b_rare_amplitude_cluster","p3b_diff":"P3b_differencewave_amplitude_cluster","p3b_bsme":"P3b_differencewave_bSME_cluster","dprime":"dprime"}
for a,b in m.items():
    x=T[a]; y=pd.to_numeric(O[b],errors="coerce").reindex(x.index); y=y.where(x.notna()); d=(x-y).dropna(); 
    print(a.ljust(14),len(d),"r",round(x.corr(y),3),"mean",round(x[y.notna()].mean(),2),round(y.mean(),2),"med|d|",round(d.abs().median(),3),"worst",d[d.abs().sort_values().index[-4:]].round(2).to_dict())
E
sleep 45; $TMPDIR/v/bin/python $TMPDIR/cmp.py
```

```
## adopted n 73 74 61 bad {'sub-040': 'C4', 'sub-059': 'O1', 'sub-066': 'FC1'} {'sub-059': 'O1'} 12
## a2 n 73 74 61 bad {'sub-040': 'C4', 'sub-059': 'O1', 'sub-066': 'FC1'} {'sub-059': 'O1'} 26
## b2 n 73 74 61 bad {} {} 38
## a2b2 n 73 74 61 bad {} {} 52
## S2 n 107 86 73 bad {'sub-040': 'C4', 'sub-059': 'O1', 'sub-066': 'FC1'} {'sub-059': 'O1', 'sub-071': 'T7'} 68
## S2b2 n 107 86 73 bad {} {} 84
## code4 n 72 74 60 bad {'sub-021': 'C3', 'sub-040': 'C4', 'sub-063': 'Fz', 'sub-066': 'FC1'} {'sub-059': 'O1'} 96
## rule n 73 74 61 bad {'sub-040': 'C4', 'sub-059': 'O1', 'sub-066': 'FC1'} {'sub-059': 'O1'} 108
## topo n 73 74 61 bad {'sub-040': 'C4', 'sub-059': 'O1', 'sub-066': 'FC1'} {'sub-059': 'O1'} 119
mmn-amplitude
    adopted  reproduc [-2.247]
    a2       reproduc [-2.364]
    b2       reproduc [-2.18]
    a2b2     reproduc [-2.3]
    S2       reproduc [-2.29]
    S2b2     reproduc [-2.242]
    code4    reproduc [-2.264]
    rule     reproduc [-2.239]
    topo     reproduc [-2.237]
mmn-condition-amplitudes
[... 243 more lines not kept]
```

```
mmn_n_freq     73 r 0.425 mean 189.04 191.23 med|d| 1.0 worst {'COCOA_049': -16.0, 'COCOA_055': -17.0, 'COCOA_042': -48.0, 'SASA_018': -98.0}
mmn_n_rare     73 r 0.466 mean 67.89 68.6 med|d| 0.0 worst {'COCOA_072': 5.0, 'COCOA_045': -5.0, 'COCOA_042': -10.0, 'SASA_018': -31.0}
mmn_freq       73 r 0.988 mean 0.7 0.7 med|d| 0.108 worst {'COCOA_055': -0.37, 'COCOA_049': -0.44, 'COCOA_066': 0.46, 'SASA_018': 1.39}
mmn_rare       73 r 0.984 mean -1.55 -1.45 med|d| 0.103 worst {'SASA_020': -0.66, 'COCOA_049': -0.96, 'COCOA_027': -1.21, 'COCOA_055': -1.4}
mmn_diff       73 r 0.963 mean -2.25 -2.18 med|d| 0.141 worst {'SASA_026': -0.99, 'COCOA_055': -1.03, 'SASA_018': -1.34, 'SASA_013': 1.95}
mmn_bsme       73 r 0.741 mean 1.18 1.16 med|d| 0.033 worst {'COCOA_049': -0.34, 'SASA_014': 0.42, 'SASA_018': 0.53, 'SASA_013': 0.73}
mmn_asme_freq  73 r 0.686 mean 0.61 0.62 med|d| 0.014 worst {'SASA_020': -0.13, 'SASA_018': 0.29, 'SASA_014': -0.3, 'SASA_013': -0.53}
p3b_n_freq     74 r 0.771 mean 148.69 149.46 med|d| 1.0 worst {'COCOA_052': -24.0, 'COCOA_081': 33.0, 'COCOA_064': -43.0, 'COCOA_068': 61.0}
p3b_n_rare     74 r 0.887 mean 33.28 33.16 med|d| 0.0 worst {'COCOA_064': -5.0, 'COCOA_045': 6.0, 'COCOA_081': 10.0, 'COCOA_068': 12.0}
p3b_freq       74 r 0.952 mean 6.13 6.34 med|d| 0.394 worst {'SASA_016': -1.48, 'COCOA_058': 1.71, 'COCOA_064': -3.61, 'COCOA_068': 4.66}
p3b_rare       74 r 0.968 mean 12.05 12.29 med|d| 0.75 worst {'COCOA_046': 2.66, 'SASA_016': -3.58, 'COCOA_049': -3.66, 'COCOA_068': 4.15}
p3b_diff       74 r 0.956 mean 5.92 5.96 med|d| 0.457 worst {'COCOA_081': 2.23, 'COCOA_046': 2.57, 'COCOA_055': 2.57, 'COCOA_049': -3.58}
p3b_bsme       74 r 0.841 mean 1.56 1.71 med|d| 0.118 worst {'COCOA_033': -0.66, 'COCOA_081': -0.72, 'COCOA_049': -0.96, 'COCOA_068': -1.09}
dprime         74 r 0.99 mean 3.41 3.42 med|d| 0.0 worst {'COCOA_029': -0.0, 'COCOA_059': -0.08, 'COCOA_067': -0.17, 'SASA_031': -0.86}
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
p="entries/isbell-2024/claims_tests.py"; s=open(p).read()
s=s.replace("near = lambda v, target, tol: abs(v - target) <= tol","near = lambda v, target, tol: int(abs(v - target) <= tol)   # int, so that two can be added")
s=s.replace("k = near(B, target, tol) + (p < 0.05)","k = near(B, target, tol) + int(p < 0.05)")
s=s.replace('''    bad = []
    if reading["bad"] == "code4" and task == "auditory":
        bad = [SCALP.index(CODE_BAD[r["id"]])] if r["id"] in CODE_BAD else []
    else:
        # share of frequent trials beyond +/-200 uV per channel, z over the tested channels (IDEA_MMN_08_1)
        loss = (m["absmax"][use & ~rare][:, test] > 200).mean(0) * 100
        if loss.std() > 0:
            z = (loss - loss.mean()) / loss.std(ddof=1)
            bad = [test[i] for i in np.flatnonzero((loss > 10) & (z >= 3.29))]
''','''    bad = []
    # share of frequent trials beyond +/-200 uV per channel, z over the tested channels (IDEA_MMN_08_1)
    loss = (m["absmax"][use & ~rare][:, test] > 200).mean(0) * 100
    if loss.std() > 0:
        z = (loss - loss.mean()) / loss.std(ddof=1)
        bad = [test[i] for i in np.flatnonzero((loss > 10) & (z >= 3.29))]
    if reading["bad"] == "code4" and task == "auditory":     # within the cluster, the code's four instead
        bad = [i for i in bad if i not in cl] + ([SCALP.index(CODE_BAD[r["id"]])] if r["id"] in CODE_BAD else [])
''')
open(p,"w").write(s)
E
cd $TMPDIR/osf; grep -v '^\s*%\?\s*$' 4nwzd.m | sed -n 15,140p | cut -c1-240
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds005863\"){snapshots{tag created} } snapshot(datasetId:\"ds005863\",tag:\"1.0.0\"){files(recursive:true){filename size id}}}"}' > snap1.json; python3 -I - <<'E'
import json,os
d=json.load(open("snap1.json"))["data"]; print(d["dataset"]); f={x["filename"]:x for x in d["snapshot"]["files"]}; g={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/files.json"))}
print(len(f),len(g)); print([x for x in f if "sub-072/" in x and "eeg.eeg" in x],[x for x in g if "sub-072/" in x and "eeg.eeg" in x])
print("eeg files changed", sum(1 for x in f if x.endswith(".eeg") and x in g and f[x]["id"]!=g[x]["id"]), "only v1",[x for x in f if x not in g][:5],"only v2",[x for x in g if x not in f][:5])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/d1.py <<'E'
import pandas as pd,os,numpy as np
from scipy import stats
T0=os.environ["TMPDIR"]; T=pd.read_pickle(T0+"/T.pkl").set_index("IDEAID"); O=pd.read_csv(T0+"/osf/xkmzt.csv",encoding="utf-8-sig").set_index("ID"); O=O.apply(lambda c: pd.to_numeric(c,errors="coerce") if c.name not in("Project",) else c)
J=T.join(O,rsuffix="_o"); V=J[J.p3b_diff.notna()]
for a,b in (("p3b_asme_freq","P3b_frequent_aSME_cluster"),("p3b_asme_rare","P3b_rare_aSME_cluster"),("p3b_asme_freq_single","P3b_frequent_aSME_cluster"),("p3b_bsme","P3b_differencewave_bSME_cluster"),("mmn_asme_rare","MMN_rare_aSME_cluster")):
    q=V[a]/V[b]; print(a,b,"ratio quantiles",q.quantile([.1,.25,.5,.75,.9]).round(3).tolist(),"r",round(V[a].corr(V[b]),3))
print("consistency in OSF table: bsme vs sqrt(asme^2+asme^2): P3b",(O.P3b_differencewave_bSME_cluster/np.hypot(O.P3b_frequent_aSME_cluster,O.P3b_rare_aSME_cluster)).describe()[["mean","std","min","max"]].round(3).tolist(),"MMN",(O.MMN_differencewave_bSME_cluster/np.hypot(O.MMN_frequent_aSME_cluster,O.MMN_rare_aSME_cluster)).describe()[["mean","std"]].round(3).tolist())
b=(O.Exclude_MMN==0)&(O.Exclude_P3b==0)
for n,m in (("OSF n62",b),("OSF without COCOA_085",b&(O.index!="COCOA_085"))):
    print(n,stats.pearsonr(O.MMN_differencewave_amplitude_cluster[m],O.P3b_differencewave_amplitude_cluster[m]),m.sum())
print(O.loc["COCOA_085",["MMN_differencewave_amplitude_cluster","P3b_differencewave_amplitude_cluster"]])
E
$TMPDIR/v/bin/python $TMPDIR/d1.py
```

```
/tmp/claude-1001/d1.py:4: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.
  J=T.join(O,rsuffix="_o"); V=J[J.p3b_diff.notna()]
p3b_asme_freq P3b_frequent_aSME_cluster ratio quantiles [0.714, 0.799, 0.845, 0.897, 0.94] r 0.725
p3b_asme_rare P3b_rare_aSME_cluster ratio quantiles [0.661, 0.777, 0.842, 0.89, 0.958] r 0.802
p3b_asme_freq_single P3b_frequent_aSME_cluster ratio quantiles [0.747, 0.837, 0.886, 0.933, 1.0] r 0.76
p3b_bsme P3b_differencewave_bSME_cluster ratio quantiles [0.8, 0.884, 0.934, 0.981, 1.017] r 0.841
mmn_asme_rare MMN_rare_aSME_cluster ratio quantiles [0.942, 0.975, 0.994, 1.023, 1.045] r 0.885
consistency in OSF table: bsme vs sqrt(asme^2+asme^2): P3b [0.887, 0.071, 0.735, 1.053] MMN [0.971, 0.135]
OSF n62 PearsonRResult(statistic=np.float64(-0.2555073958914747), pvalue=np.float64(0.04503496581167629)) 62
OSF without COCOA_085 PearsonRResult(statistic=np.float64(-0.25155898231344037), pvalue=np.float64(0.05050439377687182)) 61
MMN_differencewave_amplitude_cluster   -0.001
P3b_differencewave_amplitude_cluster    4.950
Name: COCOA_085, dtype: float64
```

**Agent calls Bash**

```bash
cd  sed -n 100,470p tools/entry.py; ls questions | head -3; grep -n "archive: openneuro" -l attempts/*.yaml | head -3
```

```
def claims_paths() -> list[Path]:
    """Every claims file: the papers' own (claims/<paper>.yaml), and the per-dataset ones from before the cutover
    to paper-first records (claims/<paper>/<folder>.yaml)."""
    return sorted((ROOT / "claims").glob("*.yaml")) + sorted((ROOT / "claims").glob("*/*.yaml"))


def claims_target(data: dict) -> tuple:
    """How a claims file is looked up: its paper, and its dataset for a per-dataset file."""
    return (data.get("paper"), str((data.get("dataset") or {}).get("id")) if data.get("dataset") else None)


def lookup(index: dict, attempt: dict):
    """The claims an attempt was tested on: the per-dataset file of its one dataset if there is one, else the
    paper's own."""
    one = dataset_id(attempt)
    if one is not None and (attempt.get("paper"), one) in index:
        return index[(attempt.get("paper"), one)]
    return index.get((attempt.get("paper"), None))

@functools.cache
[... 355 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/d2.py <<'E'
exec(open(__import__("os").environ["TMPDIR"]+"/an.py").read().split('if __name__')[0])
import re,requests,io
from concurrent.futures import ThreadPoolExecutor
F=o.list_files()
S=Q[Q.s1]; print(S[["age","own_edu","parent_edu","parent_edu_all","ses"]].agg(["mean","std","count"]).round(3)); print("S2",Q[Q.s2][["age","parent_edu","ses"]].mean().round(2).to_dict(),Q.s2.sum())
from scipy import stats
two=S.s1_mmn&S.s1_p3b
for k in ("age","own_edu","parent_edu","parent_edu_all","ses"): t=stats.ttest_ind(S[k][~two],S[k][two]); print(k,round(t.statistic,2),round(t.pvalue,3))
print("n",(~two).sum(),two.sum(),r:=stats.pearsonr(S.parent_edu,S.ses),stats.pearsonr(S.parent_edu_all,S.ses))
T=c.table(R,Q,c.ADOPTED); ev=c.evaluate(T); ea=c.evaluate(T,"parent_edu_all")
for k in ev: print(k.ljust(50),ev[k][0],"|",ea[k][0])
for lo in (.005,.0005):
  for ms in ("error","left out"):
    for lt in ("as given","left out"):
      d=[c.dprime(R[(s,"visual")]["trials"],lo,ms,lt)[0] for s in T.index[T.p3b_diff.notna()]]; d=pd.Series(d); print(lo,ms,lt,round(d.mean(),3),"zmin",round(((d-d.mean())/d.std()).min(),2))
P2=P.set_index("participant_id").Highest_Adult_Edu; pub=fl.Parent_highest_edu_years.to_numpy()
# vmrk against events
def chk(n):
    v=o._get(F[n]["url"]).decode("utf8","replace"); e=o.read_tsv(F,n.replace("_eeg.vmrk","_events.tsv"))
    m=[l.split("=",1)[1].split(",") for l in v.splitlines() if re.match(r"Mk\d+=",l)]
    a=[(x[1].replace(" ",""),int(x[2])-1) for x in m if x[0]=="Stimulus"]; b=[(str(q).replace(" ",""),int(s)) for q,s in zip(e.value,e["sample"]) if re.match(r"S\s*\d",str(q))]
    return n,a==b,len(a),len(b),set(x[0] for x in m), bool(np.allclose(e.onset*500,e["sample"],atol=.6))
N=[n for n in F if "oddball" in n and n.endswith(".vmrk")]
with ThreadPoolExecutor(16) as ex: L=list(ex.map(chk,N))
print("vmrk match",sum(l[1] for l in L),len(L),[l for l in L if not l[1] or not l[5]][:6])
# timing of evoked responses
for task,k in (("auditory","mmn"),("visual","p3b")):
    W={}
    for (s,t),r in R.items():
        if t==task:
            ok,rare,cl,bad=c.trial_mask(r,c.ADOPTED)
            if ok.sum()>30: W[s]=r["runs"]["main"]["wave"][ok].mean((0,1))
    M=np.array(list(W.values())); g=M.mean(0); lag=[]
    for w in M:
        cc=[np.corrcoef(np.roll(w,-l)[15:85],((g*len(M)-w)/(len(M)-1))[15:85])[0,1] for l in range(-12,13)]; lag.append((np.argmax(cc)-12)*10)
    lag=np.array(lag); r0=np.array([np.corrcoef(w,g)[0,1] for w in M]); print(task,len(M),"lag ms quantiles",np.percentile(lag,[5,25,50,75,95]),"r0<0.3:",[(s,round(r,2),int(l)) for s,r,l in zip(W,r0,lag) if r<.3])
E
$TMPDIR/v/bin/python $TMPDIR/d2.py; date -u
```

```
age  own_edu  parent_edu  parent_edu_all     ses
mean   21.671   13.547      12.640          12.860   4.860
std     2.727    1.726       4.245           4.128   2.099
count  86.000   86.000      86.000          86.000  86.000
S2 {'age': 21.37, 'parent_edu': 13.18, 'ses': 4.81} 122
age -1.47 0.145
own_edu -0.99 0.325
parent_edu 0.66 0.513
parent_edu_all 1.01 0.315
ses 0.96 0.342
n 24 62 PearsonRResult(statistic=np.float64(0.3851846112157638), pvalue=np.float64(0.0002500998105498802)) PearsonRResult(statistic=np.float64(0.3943006107089876), pvalue=np.float64(0.00017231929209529095))
mmn-amplitude                                      reproduced | reproduced
mmn-condition-amplitudes                           reproduced | reproduced
p3b-amplitude                                      reproduced | reproduced
p3b-condition-amplitudes                           reproduced | reproduced
artifact-free-trial-counts                         reproduced | reproduced
erp-data-quality                                   partially_reproduced | partially_reproduced
mmn-p3b-data-quality-correlation                   partially_reproduced | partially_reproduced
ses-data-quality-null                              reproduced | reproduced
erp-data-quality (single channels)                 partially_reproduced | partially_reproduced
[... 28 more lines not kept]
```

**Agent**

The adopted reading is clear, and every event table matches its marker file. Before writing the notebook's figures I'll load the charting guidance, as the skill asks.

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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/4269729f40cd5de96f0ad76f33957674/dataviz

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
cd  sed -n 470,560p tools/entry.py; grep -n "def handover" -A45 tools/entry.py | head -80; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['outcomes'])[:3500]);print(json.dumps(s['properties']['findings'])[:3500]);print(json.dumps(s['properties']['inputs']))"; date -u
```

```
if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
    return report


def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')


# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
# from one run to the next (docs/protocol.md, Author, step 3).
UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")


def _derivation_checks(report: Report, where, code: str) -> None:
    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
[... 121 more lines not kept]
```

**Agent**

Writing the two notebooks now. A builder script will let me dry-run the analysis cells against the cache before committing to the long real run.

**Agent calls Bash**

```bash
cd  grep -n -i "slot\|#[0-9a-f]\{6\}" /tmp/claude-1001/bundled-skills/2.1.354/4269729f40cd5de96f0ad76f33957674/dataviz/references/palette.md | head -14
python3 - <<'E'
p="entries/isbell-2024/oddball.py"; s=open(p).read()
s=s.replace('''def _locations(''','''def fit_mne(y, rank, rng_seed):
    """The same fit by mne.preprocessing.infomax, to check fast_infomax."""
    from mne.preprocessing import infomax
    y = y - y.mean(1, keepdims=True)
    white = whiten(y, rank)
    W = infomax((white @ y).T, extended=True, block=block_size(y.shape[1]), w_change=1e-6, max_iter=512,
                random_state=int(rng_seed) % 2**32)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), {}


def _locations(''',1)
s=s.replace('def process(files, sub, task, pipelines=("main",)):','def process(files, sub, task, pipelines=("main",), fitter=fit_ica):')
s=s.replace("unmix, mixing, fit = fit_ica(x[ix]","unmix, mixing, fit = fitter(x[ix]")
s=s.replace('''def process_all(''','''def compare_fits(args):
    """One recording under both infomax implementations: components removed, and the largest difference between
    the two in any trial's cluster score (uV)."""
    files, sub, task = args
    a, b = (process(files, sub, task, fitter=f) for f in (fit_ica, fit_mne))
    ix = [SCALP.index(c) for c in CLUSTER[task]]
    d = [r["runs"]["main"]["score"][:, ix].mean(1) for r in (a, b)]
    return dict(sub=sub, task=task, removed_compiled=a["log"]["main"]["dropped"],
                removed_mne=b["log"]["main"]["dropped"], median_abs_diff_uv=float(np.median(np.abs(d[0] - d[1]))),
                mean_diff_uv=float((d[0] - d[1]).mean()))


def pool_map(fn, items, workers=4):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(fn, items))


def process_all(''')
a=s.index("    import multiprocessing as mp\n    from concurrent.futures import ProcessPoolExecutor\n    size"); 
s=s[:a]+s[a:].replace("    import multiprocessing as mp\n    from concurrent.futures import ProcessPoolExecutor\n    size","    size").replace('''    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        out = list(ex.map(_job, [(need(j), *j, tuple(pipelines)) for j in jobs]))
''','''    out = pool_map(_job, [(need(j), *j, tuple(pipelines) if callable(pipelines) is False else pipelines(j))
                          for j in jobs], workers)
''')
s=s.replace('''    """`process` for [(sub, task), ...] in parallel, largest recordings first. Returns {(sub, task): result}."""''','''    """`process` for [(sub, task), ...] in parallel, largest recordings first; pipelines may be a function of the
    job. Returns {(sub, task): result}."""''').replace('tuple(pipelines) if callable(pipelines) is False else pipelines(j)','pipelines(j) if callable(pipelines) else tuple(pipelines)')
open(p,"w").write(s)

p="claims/isbell-2024.yaml"; s=open(p).read()
link='''- id: osf-participants-link
  kind: link
  statement: The participants of the paper's analysis table on OSF can be found in the dataset by their
    participant IDs, and the two agree on what both describe.
  source: Data analytic plan (the data file on OSF); OSF data dictionary, variables ID, Exclude_MMN,
    Exclude_P3b and Exclude_finalsample
  data: with_labels
  depends_on: []
  criterion: Added by the author of the attempt, as docs/protocol.md asks when outside records are matched to a
    dataset's subjects. The OSF table is used for its participant IDs and exclusion flags only. Records are
    matched by the table's ID and the IDEAID column of participants.tsv. The link holds (reproduced) when all
    86 participants of the final sample are matched one to one, gender agrees for all of them, age agrees within
    half a year for all, own education, parent education and subjective SES agree for at least 90% each, and
    every recording the flags call usable is in the dataset. It is partially reproduced when all 86 are matched
    but one of the other parts fails, and not reproduced when fewer than 86 are matched.
'''.replace("  depends_on: []\n","")
s=s.replace("claims:\n- id: sample-characteristics","claims:\n"+link+"- id: sample-characteristics",1)
import re
for cid in ("sample-characteristics","mmn-amplitude","p3b-amplitude","dprime-performance"):
    i=s.index(f"- id: {cid}\n"); j=s.index("  criterion:",i); s=s[:j]+"  depends_on:\n  - osf-participants-link\n"+s[j:]
open(p,"w").write(s)
E
git diff --stat; git diff claims | grep '^[-+]' | head -50
```

```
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
52:| Slot | Hue | Light | Dark |
 claims/isbell-2024.yaml | 22 ++++++++++++++++++++++
 1 file changed, 22 insertions(+)
--- a/claims/isbell-2024.yaml
+++ b/claims/isbell-2024.yaml
+- id: osf-participants-link
+  kind: link
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,58p /tmp/claude-1001/bundled-skills/2.1.354/4269729f40cd5de96f0ad76f33957674/dataviz/references/palette.md
cat > $TMPDIR/build.py <<'PY'
import nbformat as nbf,sys,json,os
E="entries/isbell-2024/"
C=json.load(open(os.environ["TMPDIR"]+"/concl.json")) if os.path.exists(os.environ["TMPDIR"]+"/concl.json") else {}
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,tag=None):
    c=nbf.v4.new_code_cell(s.strip()); 
    if tag: c.metadata["tags"]=[tag] if isinstance(tag,str) else tag
    cells.append(c)
def res(cid): md("**Result: "+C.get(cid,"pending."))
import yaml
CL={c["id"]:c for c in yaml.safe_load(open("claims/isbell-2024.yaml"))["claims"]}
def claim(cid,body,note=""):
    c=CL[cid]; q=f'\n\n> {" ".join(c["quote"].split())}' if "quote" in c else ""
    md(f'## {cid}\n\n{" ".join(c["statement"].split())} ({" ".join(c["source"].split())}){q}\n\n{note}')
    code(body,"claim:"+cid); res(cid)
def save(name):
    nb=nbf.v4.new_notebook(cells=list(cells)); nb.metadata["kernelspec"]={"name":"python3","display_name":"Python 3","language":"python"}
    for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
    nbf.write(nb,E+name); cells.clear()

HEAD_TABLE="\n".join(f"| `{c}` | tested |" for c in CL)
md(f"""
# Childhood family SES and adult MMN and P3b (Isbell et al. 2024) on OpenNeuro ds005863

**Paper.** Isbell, Rodas De León and Richardson (2024), PLOS ONE 19(8), e0307406, doi:10.1371/journal.pone.0307406.
**Dataset.** OpenNeuro ds005863, snapshot 2.0.0, doi:10.18112/openneuro.ds005863.v2.0.0. The paper cites no version,
so the most recent published snapshot is used. The only other one, 1.0.0, holds the same EEG files (checked below).
**Claims.** From `claims/isbell-2024.yaml`, written from the version of record and S1 Text. The author of this
attempt added one check, `osf-participants-link`.

**What comes from outside the dataset.** The paper's analysis table on OSF (https://osf.io/43h75/) is read for
participant IDs and exclusion flags, which define the paper's sample (S1). Its amplitudes, SMEs and d' are only set beside
the ones computed here, to see where they differ. They enter no outcome.

**Processing.** `oddball.py` follows the Methods and the OSF scripts step by step, from the raw recordings:
mastoid reference, 0.1 to 40 Hz FIR, extended infomax ICA, ICLabel, epochs, artifact rejection. `claims_tests.py`
holds each criterion. A companion notebook, `seeds_isbell_2024.ipynb`, repeats the analysis under four more ICA and
bootstrap seeds.

**Readings.** The claims file names the open choices and which reading is adopted: (a1) frequent tones that do not follow
a rare one, against (a2) all of them; (b1) artifacts tested on all scalp channels, against (b2) the cluster only; the
paper's own sample (S1), against everyone in the dataset who passes the stated rules (S2). All are run.

| Claim | Status |
|---|---|
{HEAD_TABLE}
""")
code('''
import time
T0 = time.time()
import warnings
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import oddball as od, claims_tests as ct
from oddball import DATASET, VERSION                       # ds005863, 2.0.0
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)

files = od.list_files()
P = od.read_tsv(files, "participants.tsv")
osf, osf_sha = od.read_osf_table()
Q = od.questionnaire(P)
flags = osf.set_index("ID").reindex(Q.IDEAID)
Q["s1"] = (flags.Exclude_finalsample == 0).to_numpy()       # the paper's final sample
Q["s1_mmn"] = Q.s1 & (flags.Exclude_MMN == 0).to_numpy()
Q["s1_p3b"] = Q.s1 & (flags.Exclude_P3b == 0).to_numpy()
# S2, the paper's stated rules: questionnaire filled in about the right adults, both SES reports given. The ERP
# rules (chance performance, aSME outliers) are applied in claims_tests.table.
Q["s2"] = ~Q.wrong_adults & Q.parent_edu.notna() & Q.ses.notna()
S = Q[Q.s1]
has = lambda sub, task: f"{sub}/eeg/{sub}_task-{task}oddball_eeg.eeg" in files
jobs = [(s, t) for t in ("auditory", "visual") for s in Q.participant_id if has(s, t)]
print(f"{DATASET} {VERSION}: {len(files)} files, {len(P)} participants, {len(jobs)} oddball recordings")
print("participants.tsv id", files["participants.tsv"]["id"], "| OSF table sha256", osf_sha)
''')
code('''
in_s1 = set(S.participant_id)
def pipelines(job):
    """Every recording under the main pipeline; the paper's sample also under three processing variants."""
    return ("main", "filter", "ica29", "code") if job[0] in in_s1 else ("main",)

R = od.process_all(files, jobs, pipelines)
name = dict(zip(Q.participant_id, Q.IDEAID))
for (sub, task), r in R.items():
    r["id"] = name[sub]
print(f"{len(R)} recordings processed, {(time.time() - T0) / 60:.1f} min")
''')
md("""
## Data check

What was loaded, and each description checked against the values: channel names, unit and sampling rate (asserted for each
header in `oddball.read_eeg`), event tables against the recordings' own marker files, trial counts against the design,
duplicate recordings, and the timing of the evoked responses.
""")
code('''
import re
log = pd.DataFrame([{"sub": s, "task": t, "minutes": r["seconds"] / 60, "sd_uv": r["sd_uv"], "trials": len(r["trials"]),
                     "rare": int(r["trials"].rare.sum()), "a1_frequent": int((~r["trials"].rare & ~r["trials"].after_rare).sum())
                     if t == "auditory" else np.nan, **r["log"]["main"]} for (s, t), r in R.items()])
print("Recordings by task and project\\n", log.assign(project=log["sub"].map(name).str[:4]).groupby(["task", "project"]).size().to_string())
print("\\nRanges over recordings\\n", log.groupby("task")[["minutes", "sd_uv", "trials", "rare", "a1_frequent", "kept", "dropped", "steps", "restarts"]].agg(["min", "median", "max"]).round(2).T.to_string())
print("\\nICA fits that did not converge:", int((~log.converged).sum()), "| recordings with a channel left out before ICA:", int(log.bad_pre.str.len().gt(0).sum()))
print("\\nEye components removed (main):", log.dropped.value_counts().sort_index().to_dict())
q = Q[Q.s1]
print("\\nQuestionnaire, paper's sample\\n", q[["age", "gender", "own_edu", "parent_edu", "ses"]].describe().loc[["count", "mean", "std", "min", "max"]].round(2).to_string())
ids = pd.Series({k: v["id"] for k, v in files.items() if k.endswith(".eeg")})
print("\\nRecordings with identical checksums:", int(ids.duplicated().sum()), "of", len(ids))

def markers(job):
    stem = f"{job[0]}/eeg/{job[0]}_task-{job[1]}oddball"
    text = od._get(files[stem + "_eeg.vmrk"]["url"]).decode("utf-8", "replace")
    ev = od.read_tsv(files, stem + "_events.tsv")
    a = [(p[1].replace(" ", ""), int(p[2]) - 1) for p in (l.split("=", 1)[1].split(",") for l in text.splitlines() if re.match(r"Mk\\\\d+=", l)) if p[0] == "Stimulus"]
    b = [(str(v).replace(" ", ""), int(s)) for v, s in zip(ev["value"], ev["sample"]) if re.match(r"S\\\\s*\\\\d", str(v))]
    return a == b and len(a) > 0 and np.allclose(ev["onset"] * od.FS, ev["sample"], atol=0.6)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(8) as ex:
    same = list(ex.map(markers, jobs))
print(f"Event tables that equal the marker file, code by code and sample by sample: {sum(same)} of {len(same)}")
'''.replace("\\\\","\\"),"sanity")
code('''
# Do the events share the EEG's clock? Lag at which each participant's evoked response best matches the others' mean.
def evoked(task):
    out = {}
    for (s, t), r in R.items():
        ok = ct.trial_mask(r, ct.ADOPTED)[0] if t == task else np.zeros(1, bool)
        if ok.sum() > 30:
            out[s] = r["runs"]["main"]["wave"][ok].mean((0, 1))
    return pd.DataFrame(out).T
for task in ("auditory", "visual"):
    W = evoked(task); tot = W.sum()
    fit = []
    for s, w in W.iterrows():
        g = ((tot - w) / (len(W) - 1)).to_numpy()
        cc = [np.corrcoef(np.roll(w, -k)[15:85], g[15:85])[0, 1] for k in range(-12, 13)]
        fit.append((s, cc[12], (int(np.argmax(cc)) - 12) * 10))
    fit = pd.DataFrame(fit, columns=["sub", "r_at_0", "lag_ms"]); good = fit[fit.r_at_0 >= 0.3]
    print(f"{task}: {len(good)} of {len(fit)} recordings match the others' mean at r >= 0.3; their best lag is {good.lag_ms.median():.0f} ms (5th to 95th percentile {np.percentile(good.lag_ms, 5):.0f} to {np.percentile(good.lag_ms, 95):.0f})")
    print("   not established one by one (r < 0.3):", ", ".join(f"{a} {b:.2f}" for a, b in fit[fit.r_at_0 < 0.3][["sub", "r_at_0"]].to_numpy()))
''')
code('''
# The compiled infomax against mne's, on four recordings: components removed and trial scores.
check = [("sub-030", "auditory"), ("sub-030", "visual"), ("sub-120", "auditory"), ("sub-055", "visual")]
print(pd.DataFrame(od.pool_map(od.compare_fits, [(files, *c) for c in check])).round(3).to_string(index=False))
''')
md("""
The events equal the marker files, and the evoked responses of most participants line up at a lag near zero. For the recordings
listed as not established, a weak response cannot tell an offset from noise. The clock is consistent with the data, not
proven for each file.

### Problems found in the data
""")
code('''
# One visual recording is missing: listed in participants.tsv, used by the paper, absent from the files.
for s, t in (("s1_mmn", "auditory"), ("s1_p3b", "visual")):
    lost = Q[Q[s] & ~Q.participant_id.map(lambda x: has(x, t))]
    print(t, "recordings the paper used:", int(Q[s].sum()), "| missing:", lost[["participant_id", "IDEAID"]].values.tolist())
print(P.loc[P.participant_id == "sub-072", ["participant_id", "IDEAID", "EEG_Tasks"]].to_string(index=False))
print("sub-072 files:", sorted({k.split("task-")[1].split("_")[0] for k in files if k.startswith("sub-072/eeg")}))
old = od.requests.post("https://openneuro.org/crn/graphql", json={"query": '{snapshot(datasetId:"ds005863",tag:"1.0.0"){files(recursive:true){filename id directory}}}'}).json()["data"]["snapshot"]["files"]
old = {f["filename"]: f["id"] for f in old if not f["directory"]}
print("version 1.0.0: sub-072 visual oddball present:", any("sub-072_task-visual" in k for k in old), "| EEG files that differ from 2.0.0:", sum(old.get(k) != v["id"] for k, v in files.items() if k.endswith(".eeg")))
print("participants.tsv the same in both versions:", old["participants.tsv"] == files["participants.tsv"]["id"])
''',"finding-missing-visual")
code('''
# The BrainVision headers still name the files as they were before BIDS renaming, so readers cannot follow them.
def header(job):
    stem = f"{job[0]}/eeg/{job[0]}_task-{job[1]}oddball_eeg"
    h = od._get(files[stem + ".vhdr"]["url"]).decode("utf-8", "replace")
    return job[0], stem.split("/")[-1] + ".eeg", re.search("DataFile=(.*)", h).group(1).strip()
with ThreadPoolExecutor(8) as ex:
    H = pd.DataFrame(ex.map(header, jobs), columns=["sub", "file", "DataFile in header"])
print("headers whose DataFile is not the file beside them:", int((H.file != H["DataFile in header"]).sum()), "of", len(H))
print(H.head(3).to_string(index=False))
odd = H[[not d.startswith(name[s]) for s, d in zip(H["sub"], H["DataFile in header"])]]
print("DataFile under another participant's ID than participants.tsv gives:\\n", odd.assign(IDEAID=odd["sub"].map(name)).to_string(index=False))
''',"finding-header-names")
code('''
# Highest_Adult_Edu is described as the highest level of the parents or legal guardians, but counts siblings and cousins.
def level(y):
    return ("Less than a high school diploma" if y < 12 else "High school diploma" if y == 12 else "Some college, no degree" if y == 13
            else "Associate degree" if y == 14 else "Bachelor's degree" if y == 16 else "Professional or graduate degree")
d = Q[Q.parent_edu.notna() & (Q.parent_edu != Q.parent_edu_all)].merge(P[["participant_id", "Highest_Adult_Edu"]], on="participant_id")
d["level without siblings"] = d.parent_edu.map(level)
d["in paper's sample"] = d.s1
print(len(d), "participants whose best educated listed adult is a sibling or cousin;", int((d.Highest_Adult_Edu != d["level without siblings"]).sum()), "of them have a Highest_Adult_Edu above their parents' level")
print(d[["participant_id", "parent_edu", "parent_edu_all", "level without siblings", "Highest_Adult_Edu", "in paper's sample"]].to_string(index=False))
''',"finding-parent-education")
code('''
# Values that differ between participants.tsv and the paper's analysis table, over the paper's 86 participants.
f = flags[(flags.Exclude_finalsample == 0).to_numpy()]
A = S.set_index("IDEAID")
for col, theirs in (("age", "Age"), ("gender", "Gender_recoded"), ("own_edu", "Self_edu_years"), ("parent_edu", "Parent_highest_edu_years"), ("ses", "SubjectiveFamilySES")):
    x, y = A[col], pd.to_numeric(f[theirs]).reindex(A.index)
    diff = (x - y)[~np.isclose(x, y)]
    print(f"{col:10s} equal in {len(A) - len(diff)} of {len(A)}; mean here {x.mean():.2f}, paper's table {y.mean():.2f}; differences {diff.min() if len(diff) else 0:.2f} to {diff.max() if len(diff) else 0:.2f}")
    if 0 < len(diff) < 10:
        print("           ", {f"{A.participant_id[i]}": (float(x[i]), float(y[i])) for i in diff.index})
''',"finding-questionnaire-values")
code('''
# Practice trials carry the same codes as task trials, and nothing in the files marks them.
raw_n = {}
for s, t in jobs:
    if t == "visual":
        v = od.read_tsv(files, f"{s}/eeg/{s}_task-visualoddball_events.tsv")["value"].astype(str).str.replace(" ", "")
        raw_n[s] = int(v.str.fullmatch(r"S[1-5][1-5]").sum())
raw_n = pd.Series(raw_n)
print("stimulus codes per visual recording:", raw_n.value_counts().to_dict(), "| after removing a first run of 10:", pd.Series({s: len(R[(s, "visual")]["trials"]) for s in raw_n.index}).value_counts().to_dict())
print("recordings with lost trials:", {s: len(R[(s, "visual")]["trials"]) for s in raw_n.index if len(R[(s, "visual")]["trials"]) != 200})
print("events.json of the first recording mentions practice:", "practice" in od._get(files["sub-001/eeg/sub-001_task-visualoddball_events.json"]["url"]).decode().lower())
''',"finding-practice-trials")
code('''
# Channel descriptions: the sidecar counts 27 EEG channels, the files hold 26 scalp channels, and no channels.tsv says which are which.
import json
j = json.loads(od._get(files["sub-030/eeg/sub-030_task-visualoddball_eeg.json"]["url"]))
print({k: j[k] for k in ("EEGChannelCount", "EOGChannelCount", "MISCChannelCount", "EEGReference")}, "| recorded channels:", len(od.CHANNELS), "| scalp:", len(od.SCALP))
print("channels.tsv files:", sum(k.endswith("channels.tsv") for k in files), "| electrodes.tsv files:", sum(k.endswith("electrodes.tsv") for k in files))
''',"finding-channel-description")

md("""
## Every reading and variant

Readings (they decide): the adopted one; a2; b2; both; S2; S2 with b2; and, for parent education, every listed adult counted
in place of parents and guardians only. Variants (shown, they do not decide): the code's four bad channels; the filter cutoffs as
passband edges (`filter`); mastoids left out of the ICA (`ica29`); the scripts' filter, ICA channels and component rule together
(`code`); the scripts' component rule alone (`rule`); ICLabel maps from the scalp channels only (`topo`).
""")
code('''
READ = {"adopted (a1 b1 S1)": {}, "a2": dict(tones="a2"), "b2": dict(channels="b2"), "a2 b2": dict(tones="a2", channels="b2"),
        "S2": dict(sample="S2"), "S2 b2": dict(sample="S2", channels="b2")}
VARS = {"code4": dict(bad="code4"), **{k: dict(pipeline=k) for k in ("filter", "ica29", "code", "rule", "topo")}}
TAB = {k: ct.table(R, Q, {**ct.ADOPTED, **v}) for k, v in {**READ, **VARS}.items()}
EV = {k: ct.evaluate(t) for k, t in TAB.items()}
EV["all listed adults"] = ct.evaluate(TAB["adopted (a1 b1 S1)"], "parent_edu_all")
READINGS = [*READ, "all listed adults"]
T = TAB["adopted (a1 b1 S1)"]
OUT, SPLIT = {}, {}

def record(claim, outcome, by_reading):
    OUT[claim] = outcome
    SPLIT[claim] = sorted({v for v in by_reading.values()})
    print("\\noutcome under the adopted reading:", outcome, "| outcomes over the readings:", SPLIT[claim])

def show(claim, names, readings=None, key=None):
    """The claim's numbers and outcome under every reading and variant."""
    d = pd.DataFrame({k: [*np.round(e[key or claim][1], 3), e[key or claim][0]] for k, e in EV.items()}, index=[*names, "outcome"]).T
    d.insert(0, "role", ["reading" if k in READINGS else "variant" for k in d.index])
    print(d.sort_values("role", kind="stable").to_string())
    if key is None:
        record(claim, EV["adopted (a1 b1 S1)"][claim][0], {k: EV[k][claim][0] for k in READINGS})

print("participants with MMN, P3b and both:")
print(pd.DataFrame({k: (t.mmn_diff.notna().sum(), t.p3b_diff.notna().sum(), (t.n_tasks == 2).sum()) for k, t in TAB.items()}, index=["MMN", "P3b", "both"]).T.to_string())
print("\\nchannels the 10% and z rule excludes (adopted):", {f"{name[s]} {k}": v for k in ("mmn", "p3b") for s, v in T[f"{k}_bad"].dropna().items() if v})
print("the code's four (IDEA_MMN_08_6):", od.CODE_BAD)
print(f"{(time.time() - T0) / 60:.1f} min")
''')

claim("osf-participants-link",'''
A, B = S.set_index("IDEAID"), flags[(flags.Exclude_finalsample == 0).to_numpy()]
n_final = int((osf.Exclude_finalsample == 0).sum())
agree = {}
for col, theirs, tol in (("gender", "Gender_recoded", 0), ("age", "Age", 0.5), ("own_edu", "Self_edu_years", 0), ("parent_edu", "Parent_highest_edu_years", 0), ("ses", "SubjectiveFamilySES", 0)):
    agree[col] = float((np.abs(A[col] - pd.to_numeric(B[theirs])) <= tol + 1e-9).mean())
present = {t: (int(sum(has(s, t) for s in Q.participant_id[Q[k]])), int((osf["Exclude_" + n] == 0).sum())) for k, t, n in (("s1_mmn", "auditory", "MMN"), ("s1_p3b", "visual", "P3b"))}
print("final sample in the OSF table:", n_final, "| matched by IDEAID:", len(A), "| IDs unique in both:", P.IDEAID.is_unique and osf.ID.is_unique)
print("share that agrees:", {k: round(v, 3) for k, v in agree.items()})
print("usable recordings found (found, flagged):", present)
print("OSF participants not in the dataset:", osf.ID[~osf.ID.isin(P.IDEAID)].tolist())
full = agree["gender"] == 1 and agree["age"] == 1 and min(agree[k] for k in ("own_edu", "parent_edu", "ses")) >= 0.9 and all(a == b for a, b in present.values())
record("osf-participants-link", ct.NOT if len(A) < 86 else ct.REP if full else ct.PART, {"": ""})
''')
claim("sample-characteristics",'''
def sample(q, edu):
    v = [len(q), q.age.mean(), q[edu].mean(), q.ses.mean()]
    k = all(ct.near(a, b, c) for a, b, c in zip(v[1:], (21.84, 12.52, 4.89), (2.18, 1.25, 0.49)))
    return v, ct.REP if k and v[0] == 86 else ct.PART if k else ct.NOT
rows = {"S1": sample(S, "parent_edu"), "S1, all listed adults": sample(S, "parent_edu_all"), "S2": sample(Q[Q.s2], "parent_edu")}
print(pd.DataFrame({k: [*np.round(v, 2), o] for k, (v, o) in rows.items()}, index=["n", "age", "parent education", "subjective SES", "outcome"]).T.to_string())
print("SDs, S1 (paper 2.74, 4.26, 2.08):", S[["age", "parent_edu", "ses"]].std().round(2).to_dict(), "| female", round(1 - S.gender.mean(), 3))
record("sample-characteristics", rows["S1"][1], {k: v[1] for k, v in rows.items()})
d = pd.to_datetime(S.Date)
print("recording dates of the 86:", d.min().date(), "to", d.max().date(), "| before 23 February 2023:", int((d < "2023-02-23").sum()))
''')
claim("one-task-vs-both-tasks",'''
both = S.s1_mmn & S.s1_p3b
print("one task:", int((~both).sum()), "both:", int(both.sum()))
p = {}
for col, paper in (("age", -1.37), ("own_edu", 1.14), ("parent_edu", 0.81), ("ses", 0.87), ("parent_edu_all", 0.81)):
    a, b = S[col][~both], S[col][both]
    t = stats.ttest_ind(a, b); ci = t.confidence_interval()
    p[col] = t.pvalue
    print(f"{col:15s} one {a.mean():.2f} ({a.std():.2f})  both {b.mean():.2f} ({b.std():.2f})  t = {t.statistic:.2f} (paper {paper}), p = {t.pvalue:.3f}, 95% CI {ci.low:.2f} to {ci.high:.2f}")
print("share male, one task and both:", round(S.gender[~both].mean(), 3), round(S.gender[both].mean(), 3), "(not judged)")
main = ct.absence([p[k] for k in ("age", "own_edu", "parent_edu", "ses")], False)
record("one-task-vs-both-tasks", main, {"": main, "all adults": ct.absence([p[k] for k in ("age", "own_edu", "parent_edu_all", "ses")], False)})
''',"The groups are those of the paper's flags, so the participant whose visual recording is missing counts as having both.")

md("## ERP amplitudes\n\nGrand averages over the participants of the adopted reading, and the paper's own values per participant beside the ones computed here (a diagnosis, not used for an outcome).")
code('''
INK, MUTED, BLUE, ORANGE = "#191919", "#666666", "#257de0", "SLOT2"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False})
tt = np.arange(100) * 10 - 196
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
for a, (task, k, title) in zip(ax, (("auditory", "mmn", "Auditory, frontocentral cluster"), ("visual", "p3b", "Visual, parietal cluster"))):
    G = {"frequent": [], "rare": []}
    for s in T.index[T[f"{k}_diff"].notna()]:
        r = R[(s, task)]; ok, rare, cl, bad = ct.trial_mask(r, ct.ADOPTED)
        use = [od.CLUSTER[task].index(od.SCALP[c]) for c in cl]
        w = r["runs"]["main"]["wave"][:, use].mean(1)
        G["frequent"].append(w[ok & ~rare].mean(0)); G["rare"].append(w[ok & rare].mean(0))
    a.axvspan(*od.WINDOW[task], color="#eeeeee", lw=0); a.axhline(0, color="#cccccc", lw=0.8); a.axvline(0, color="#cccccc", lw=0.8)
    for lab, col in (("frequent", BLUE), ("rare", ORANGE)):
        m = np.mean(G[lab], 0); a.plot(tt, m, color=col, lw=2, label=lab)
        print(f"{title}, {lab}: n = {len(G[lab])}, plotted range {m.min():.2f} to {m.max():.2f} uV")
    a.set(title=title, xlabel="ms from the shifted code", ylabel="uV, positive up"); a.legend(frameon=False)
fig.tight_layout(); plt.show()

X = T.set_index("IDEAID"); O = osf.set_index("ID").reindex(X.index)
pairs = {"mmn_diff": "MMN_differencewave_amplitude_cluster", "mmn_freq": "MMN_frequent_amplitude_cluster", "mmn_rare": "MMN_rare_amplitude_cluster", "mmn_n_freq": "MMN_frequent_ERPTrialCounts", "mmn_n_rare": "MMN_rare_ERPTrialCounts", "mmn_bsme": "MMN_differencewave_bSME_cluster", "mmn_asme_freq": "MMN_frequent_aSME_cluster", "mmn_asme_rare": "MMN_rare_aSME_cluster",
         "p3b_diff": "P3b_differencewave_amplitude_cluster", "p3b_freq": "P3b_frequent_amplitude_cluster_", "p3b_rare": "P3b_rare_amplitude_cluster", "p3b_n_freq": "P3b_frequent_ERPTrialCounts", "p3b_n_rare": "P3b_rare_ERPTrialCounts", "p3b_bsme": "P3b_differencewave_bSME_cluster", "p3b_asme_freq": "P3b_frequent_aSME_cluster", "p3b_asme_rare": "P3b_rare_aSME_cluster", "dprime": "dprime"}
rows = {}
for a, b in pairs.items():
    y = pd.to_numeric(O[b], errors="coerce"); ok = X[a].notna() & y.notna(); d = X[a][ok] - y[ok]
    rows[a] = (int(ok.sum()), X[a][ok].mean(), y[ok].mean(), np.corrcoef(X[a][ok], y[ok])[0, 1], d.abs().median(), (X[a][ok] / y[ok]).median())
print("\\nper participant, here against the paper's table")
print(pd.DataFrame(rows, index=["n", "mean here", "mean paper", "r", "median |difference|", "median ratio"]).T.round(3).to_string())
''')
claim("mmn-amplitude",'''
show("mmn-amplitude", ["mean uV"])
x = T.mmn_diff.dropna(); t = stats.ttest_1samp(x, 0)
print(f"\\nadopted: n = {len(x)}, SD {x.std():.2f} (paper 1.52), range {x.min():.2f} to {x.max():.2f} (paper -5.83 to 1.44), t = {t.statistic:.2f}, p = {t.pvalue:.1e}")
print("by project:", T[T.mmn_diff.notna()].groupby(T.IDEAID.str[:4]).mmn_diff.agg(["size", "mean"]).round(2).T.to_dict())
''')
claim("mmn-condition-amplitudes",'show("mmn-condition-amplitudes", ["frequent uV", "rare uV"])\nprint("SDs (paper 1.32, 1.69):", T[["mmn_freq", "mmn_rare"]].std().round(2).to_dict())')
claim("p3b-amplitude",'''
show("p3b-amplitude", ["mean uV"])
x = T.p3b_diff.dropna(); t = stats.ttest_1samp(x, 0)
print(f"\\nadopted: n = {len(x)}, SD {x.std():.2f} (paper 3.36), range {x.min():.2f} to {x.max():.2f} (paper -1.04 to 15.93), t = {t.statistic:.2f}, p = {t.pvalue:.1e}")
print("by project:", T[T.p3b_diff.notna()].groupby(T.IDEAID.str[:4]).p3b_diff.agg(["size", "mean"]).round(2).T.to_dict())
''')
claim("p3b-condition-amplitudes",'show("p3b-condition-amplitudes", ["frequent uV", "rare uV"])\nprint("SDs (paper 2.96, 5.11):", T[["p3b_freq", "p3b_rare"]].std().round(2).to_dict())')
claim("artifact-free-trial-counts",'''
show("artifact-free-trial-counts", ["auditory frequent", "auditory rare", "visual frequent", "visual rare"])
c = ["mmn_n_freq", "mmn_n_rare", "p3b_n_freq", "p3b_n_rare"]
print("\\nadopted, SD, min, max (paper 170 to 196, 60 to 70, 68 to 160, 17 to 40):\\n", T[c].agg(["std", "min", "max"]).round(1).to_string())
print("participants with fewer than half the auditory frequent trials:", T.index[T.mmn_n_freq < 98].tolist())
''')
claim("erp-data-quality",'''
n6 = ["bSME MMN", "bSME P3b", "aSME aud freq", "aSME aud rare", "aSME vis freq", "aSME vis rare"]
print("reading (a), the cluster channel"); show("erp-data-quality", n6)
print("\\nreading (b), the mean of the single channels"); show("erp-data-quality", n6, key="erp-data-quality (single channels)")
print("\\nIn the paper's own table, bSME of the difference over sqrt(aSME freq^2 + aSME rare^2), which should be near 1:")
for k in ("MMN", "P3b"):
    v = osf[f"{k}_differencewave_bSME_cluster"] / np.hypot(osf[f"{k}_frequent_aSME_cluster"], osf[f"{k}_rare_aSME_cluster"])
    h = T[f"{k.lower()}_bsme"] / np.hypot(T[f"{k.lower()}_asme_freq"], T[f"{k.lower()}_asme_rare"])
    print(f"   {k}: paper median {v.median():.3f}, here {h.median():.3f}")
boot = [ct.evaluate(ct.table(R, Q, boot_offset=k))["erp-data-quality"] for k in (0, 1000, 2000, 3000, 4000)]
print("bootstrap seed and +1000 to +4000, bSME MMN and P3b:", [(round(v[0], 3), round(v[1], 3), o) for o, v in boot])
''')
claim("dprime-performance",'''
V = T.index[T.p3b_diff.notna()]; rows = {}
for low in (0.005, 0.0005):
    for missing in ("error", "left out"):
        for late in ("as given", "left out"):
            d = pd.Series([ct.dprime(R[(s, "visual")]["trials"], low, missing, late)[0] for s in V])
            rows[(low, missing, late)] = (d.mean(), d.std(), d.min(), d.max(), ((d - d.mean()) / d.std()).min(), ct.REP if ct.near(d.mean(), 3.42, 0.34) else ct.NOT)
D = pd.DataFrame(rows, index=["mean", "SD", "min", "max", "lowest z", "outcome"]).T
D.index.names = ["rate 0 set to", "no response", "outside 200-1000 ms"]
print(D.to_string(float_format=lambda v: f"{v:.3f}"))
hit = pd.Series({name[s]: 100 * T.p3b_hit[s] for s in V}); cr = pd.Series({name[s]: 100 * (1 - T.p3b_fa[s]) for s in V}); o = osf.set_index("ID")
eq = (abs(hit - o.P3b_rare_accuracy.reindex(hit.index)) < 0.1) & (abs(cr - o.P3b_frequent_accuracy.reindex(hit.index)) < 0.1)
print("\\nno response = error, times as given: accuracies equal the paper's table for", int(eq.sum()), "of", len(eq), "| others:", list(eq.index[~eq]))
print("S2 mean d':", round(TAB["S2"].dprime.mean(), 3), "| paper SD .70, range 1.89 to 5.15")
record("dprime-performance", rows[(0.005, "error", "as given")][-1], {**{k: v[-1] for k, v in rows.items()}, "S2": EV["S2"]["dprime-performance"][0]})
''')
md("## Correlations and regressions")
code('''
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2), sharex=True)
for a, k, lab in ((ax[0], "mmn_diff", "MMN, uV"), (ax[1], "p3b_diff", "P3b, uV")):
    d = T[["parent_edu", k]].dropna(); m = ct.ols(d[k], d.parent_edu)
    a.scatter(d.parent_edu, d[k], s=28, color=BLUE, edgecolor="white", lw=0.8)
    x = np.array([d.parent_edu.min(), d.parent_edu.max()]); a.plot(x, d[k].mean() + m["B"][0] * (x - d.parent_edu.mean()), color=INK, lw=1.5)
    a.set(xlabel="highest parent education, years", ylabel=lab, title=f"r = {ct.corr(d.parent_edu, d[k])['r']:.2f}, n = {len(d)}")
    print(f"{lab}: all {len(d)} points shown, x {x[0]:.0f} to {x[1]:.0f}, y {d[k].min():.2f} to {d[k].max():.2f}")
fig.tight_layout(); plt.show()
''')
claim("ses-measures-correlated",'''
rows = {"S1": ct.corr(S.parent_edu, S.ses), "S1, all listed adults": ct.corr(S.parent_edu_all, S.ses), "S2": ct.corr(Q[Q.s2].parent_edu, Q[Q.s2].ses)}
for v in rows.values(): v["outcome"] = ct.three(v["r"], 0.41, 0.041, v["p"], 1)
print(pd.DataFrame(rows).T.to_string())
print("paper's table, its own columns:", round(np.corrcoef(*osf[osf.Exclude_finalsample == 0][["Parent_highest_edu_years", "SubjectiveFamilySES"]].astype(float).T.to_numpy())[0, 1], 3))
record("ses-measures-correlated", rows["S1"]["outcome"], {k: v["outcome"] for k, v in rows.items()})
''')
for cid,names,extra in (
 ("p3b-parent-education-correlation",'["r","p","n"]',""),
 ("p3b-parent-education-step1",'["B","R2","SE","p","beta"]',""),
 ("p3b-parent-education-step2",'["B","SE","p","beta","R2"]',""),
 ("p3b-subjective-ses-null",'["B","SE","p","beta","R2 change"]',""),
 ("mmn-parent-education-null",'["B1","SE1","p1","B2","SE2","p2","r"]',""),
 ("mmn-subjective-ses-null",'["B","SE","p","R2 change"]',""),
 ("subjective-ses-erp-zero-order-null",'["r MMN","p MMN","r P3b","p P3b"]',""),
 ("mmn-p3b-correlation",'["r","p","n"]','''
u = osf[(osf.Exclude_MMN == 0) & (osf.Exclude_P3b == 0)]
for lab, w in (("all with both", u), ("without COCOA_085, whose visual recording is missing", u[u.ID != "COCOA_085"])):
    print(f"paper's own amplitudes, {lab}:", {k: round(float(v), 4) for k, v in ct.corr(w.MMN_differencewave_amplitude_cluster, w.P3b_differencewave_amplitude_cluster).items()})
c = ct.corr(T.mmn_diff, T.p3b_diff); z, h = np.arctanh(c["r"]), 1.96 / np.sqrt(c["n"] - 3)
print(f"95% CI of r here: {np.tanh(z - h):.2f} to {np.tanh(z + h):.2f}")
'''),
 ("mmn-p3b-data-quality-correlation",'["r","p","n"]','print("\\nsingle-channel reading"); show("mmn-p3b-data-quality-correlation", ["r","p","n"], key="mmn-p3b-data-quality-correlation (single channels)")\nb = [ct.evaluate(ct.table(R, Q, boot_offset=k))["mmn-p3b-data-quality-correlation"] for k in (0, 1000, 2000, 3000, 4000)]\nprint("bootstrap seeds:", [(round(v[0], 3), o) for o, v in b])'),
 ("ses-data-quality-null",'["r edu MMN","p","r ses MMN","p ","r edu P3b","p  ","r ses P3b","p   "]','print("\\nsingle-channel reading"); show("ses-data-quality-null", ["r edu MMN","p","r ses MMN","p ","r edu P3b","p  ","r ses P3b","p   "], key="ses-data-quality-null (single channels)")'),
 ("age-gender-null",'["r age MMN","p","r gender MMN","p ","r age P3b","p  ","r gender P3b","p   "]','''
for k in ("dprime", "mmn_bsme", "p3b_bsme"):
    print("variant,", k, {c: tuple(round(float(ct.corr(T[c], T[k])[q]), 3) for q in "rp") for c in ("age", "gender")})
'''),
 ("participant-education-null",'["r MMN","p","r P3b","p "]',""),
 ("p3b-dprime-null",'["r","p"]',""),
 ("ses-dprime-null",'["r edu","p","r ses","p "]',"")):
    claim(cid,f'show("{cid}", {names})\n{extra}')
claim("robust-to-dprime-outlier",'''
show("robust-to-dprime-outlier", ["lowest z of d'", "n below -3.29", "same without the lowest (1 = yes)"])
low = T.dprime[T.p3b_diff.notna()].idxmin(); U = T.copy(); U.loc[low, ["p3b_diff", "dprime"]] = np.nan
a, b = ct.outlier_effects(T), ct.outlier_effects(U)
print(f"\\nlowest d' {T.dprime[low]:.2f} ({low}); effects with and without that participant")
print(pd.DataFrame({k: (*a[k], *b[k]) for k in a}, index=["with", "p", "without", "p "]).T.round(3).to_string())
''',"z of the lowest d' under every reading of d' is in the table of dprime-performance.")
md("## Outcomes")
code('''
s = pd.DataFrame({"outcome": OUT, "readings differ": {k: len(v) > 1 for k, v in SPLIT.items()}})
print(s.to_string()); print("\\n", s.outcome.value_counts().to_dict()); print(f"total {(time.time() - T0) / 60:.1f} min")
''')
md(C.get("SUMMARY","## Summary\n\npending"))
save("reproduce_isbell_2024.ipynb")

md("""
# How much do the random seeds matter? (Isbell et al. 2024, ds005863 2.0.0)

Companion to `reproduce_isbell_2024.ipynb`. The ICA fit and the bSME bootstrap use random draws. The main notebook uses each claim's
own seed (`zlib.crc32` of `isbell-2024/mmn-amplitude`, `isbell-2024/p3b-amplitude` and `isbell-2024/erp-data-quality`).
This one repeats the whole analysis of the paper's sample, adopted reading, under those seeds plus 1000, 2000, 3000 and 4000.
""")
code('''
import time
T0 = time.time()
import numpy as np, pandas as pd
import oddball as od, claims_tests as ct
from oddball import DATASET, VERSION                       # ds005863, 2.0.0
pd.set_option("display.width", 200, "display.max_columns", 40)
files = od.list_files()
P = od.read_tsv(files, "participants.tsv")
osf, _ = od.read_osf_table()
Q = od.questionnaire(P)
flags = osf.set_index("ID").reindex(Q.IDEAID)
Q["s1"] = (flags.Exclude_finalsample == 0).to_numpy()
Q["s1_mmn"] = Q.s1 & (flags.Exclude_MMN == 0).to_numpy()
Q["s1_p3b"] = Q.s1 & (flags.Exclude_P3b == 0).to_numpy()
Q["s2"] = False
jobs = [(s, t) for t, k in (("auditory", "s1_mmn"), ("visual", "s1_p3b")) for s in Q.participant_id[Q[k]] if f"{s}/eeg/{s}_task-{t}oddball_eeg.eeg" in files]
SEEDS = ("seed1000", "seed2000", "seed3000", "seed4000")
R = od.process_all(files, jobs, SEEDS)
name = dict(zip(Q.participant_id, Q.IDEAID))
for (s, t), r in R.items():
    r["id"] = name[s]
print(f"{len(R)} recordings, {(time.time() - T0) / 60:.1f} min")
''')
code('''
log = pd.DataFrame([{"task": t, "seed": k, **v} for (s, t), r in R.items() for k, v in r["log"].items()])
print("recordings:", pd.Series([t for _, t in R]).value_counts().to_dict(), "| trials per recording:", sorted({len(r["trials"]) for r in R.values()}))
print("fits that did not converge:", int((~log.converged).sum()), "of", len(log))
print(log.groupby(["task", "seed"]).dropped.agg(["mean", "min", "max"]).round(2).to_string())
''',"sanity")
code('''
TAB = {k: ct.table(R, Q, {**ct.ADOPTED, "pipeline": k}, boot_offset=int(k[4:])) for k in SEEDS}
EV = {k: ct.evaluate(t) for k, t in TAB.items()}
for c in EV[SEEDS[0]]:
    print(c)
    for k in SEEDS:
        print(f"   {k}  {EV[k][c][0]:22s}", np.round(EV[k][c][1], 3).tolist())
''',"seeds")
md("**Result: "+C.get("SEEDS","pending."))
save("seeds_isbell_2024.ipynb")
PY
cat > $TMPDIR/dry.py <<'E'
import sys,os,glob,pickle,nbformat,time,io,contextlib,traceback
os.chdir("entries/isbell-2024"); sys.path.insert(0,"."); os.environ["MPLBACKEND"]="agg"
import oddball as od
C={}
for f in glob.glob(os.environ["TMPDIR"]+"/cache/*.pkl"):
    r=pickle.load(open(f,"rb")); 
    for k in od.PIPELINES: 
        if k!="main": r["runs"][k]=r["runs"]["main"]; r["log"][k]=r["log"]["main"]
    C[(r["sub"],r["task"])]=r
od.process_all=lambda F,J,p=None,workers=4:{j:C[j] for j in J}
g={"__name__":"dry"}
for c in nbformat.read(sys.argv[1],4).cells:
    if c.cell_type!="code": continue
    if "compare_fits" in c.source: continue
    print("-----",c.metadata.get("tags")); 
    try: exec(compile(c.source,"cell","exec"),g)
    except Exception: traceback.print_exc()
E
S2=$(sed -n 52,58p /tmp/claude-1001/bundled-skills/2.1.354/4269729f40cd5de96f0ad76f33957674/dataviz/references/palette.md | grep -m1 "^| 2" | grep -o '#[0-9a-f]\{6\}' | head -1); echo "slot2=$S2"; sed -i "s/SLOT2/$S2/" $TMPDIR/build.py
$TMPDIR/v/bin/python $TMPDIR/build.py && (timeout 900 $TMPDIR/v/bin/python -W ignore $TMPDIR/dry.py reproduce_isbell_2024.ipynb > $TMPDIR/dry1.txt 2>&1 & timeout 900 $TMPDIR/v/bin/python -W ignore $TMPDIR/dry.py seeds_isbell_2024.ipynb > $TMPDIR/dry2.txt 2>&1 & wait); grep -n "Traceback\|Error" $TMPDIR/dry*.txt; head -c 28000 $TMPDIR/dry1.txt; date -u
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
slot2=#f47230
/tmp/claude-1001/dry2.txt:1:Traceback (most recent call last):
/tmp/claude-1001/dry2.txt:15:TypeError: bad operand type for unary ~: 'float'
----- None
ds005863 2.0.0: 2149 files, 127 participants, 212 oddball recordings
participants.tsv id 7d5df92097c5320f6624f6c744a4759fa3578f48 | OSF table sha256 474912a73348e3664aadee80930cdb735dc624061dd40a5e417036c903aedc4e
----- None
212 recordings processed, 0.1 min
----- ['sanity']
Recordings by task and project
 task      project
[... 403 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n '/claim:mmn-parent-education-null/,$p' $TMPDIR/dry1.txt | grep -v "^code4\|^rule\|^filter\|^ica29\|^code " | cut -c1-190; sed -n 585,632p tools/entry.py; grep -n "def strip_conclusions" -A22 tools/entry.py
```

```
----- ['claim:mmn-parent-education-null']
                       role     B1    SE1     p1     B2    SE2     p2      r     outcome
adopted (a1 b1 S1)  reading  -0.04  0.041  0.338 -0.063  0.046  0.178 -0.114  reproduced
a2                  reading -0.036  0.039  0.366 -0.051  0.044  0.255 -0.107  reproduced
b2                  reading -0.045  0.041  0.275 -0.067  0.046  0.151 -0.129  reproduced
a2 b2               reading  -0.04  0.039  0.305 -0.054  0.044  0.225 -0.122  reproduced
S2                  reading -0.006  0.037   0.88 -0.028  0.041  0.489 -0.015  reproduced
S2 b2               reading -0.011  0.037  0.762 -0.032  0.041  0.432  -0.03  reproduced
all listed adults   reading -0.037  0.043  0.392 -0.061  0.048  0.212 -0.102  reproduced
topo                variant  -0.04  0.041  0.333 -0.062  0.046  0.174 -0.115  reproduced

outcome under the adopted reading: reproduced | outcomes over the readings: ['reproduced']
----- ['claim:mmn-subjective-ses-null']
                       role      B     SE      p R2 change     outcome
adopted (a1 b1 S1)  reading  0.102  0.094  0.278     0.017  reproduced
a2                  reading  0.067  0.089  0.458     0.008  reproduced
b2                  reading  0.096  0.093  0.305     0.015  reproduced
a2 b2               reading  0.061  0.089    0.5     0.006  reproduced
S2                  reading  0.111  0.085  0.194     0.016  reproduced
S2 b2               reading  0.103  0.086  0.232     0.014  reproduced
[... 255 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t7.py <<'E'
import sys,time,os; sys.path.insert(0,"entries/isbell-2024")
import oddball as o,pandas as pd,numpy as np,resource
if __name__=="__main__":
    F=o.list_files(); a=sys.argv[1]
    if a=="fits": print(pd.DataFrame(o.pool_map(o.compare_fits,[(F,"sub-030","auditory"),(F,"sub-055","visual")],2)).round(3).to_string())
    else:
        s,t=a.split(","); t0=time.time(); r=o.process(F,s,t,tuple(o.PIPELINES)); ix=[o.SCALP.index(c) for c in o.CLUSTER[t]]
        print(a,round(time.time()-t0,1),"s, rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
        for k,m in r["runs"].items(): print("  ",k,r["log"][k],"mean score",m["score"][:,ix].mean().round(3))
E
(timeout 170 $TMPDIR/v/bin/python $TMPDIR/t7.py fits & timeout 170 $TMPDIR/v/bin/python $TMPDIR/t7.py sub-030,auditory & timeout 170 $TMPDIR/v/bin/python $TMPDIR/t7.py sub-055,visual & wait)
$TMPDIR/v/bin/python - <<'E'
import pandas as pd,os,numpy as np
O=pd.read_csv(os.environ["TMPDIR"]+"/osf/xkmzt.csv",encoding="utf-8-sig"); o=O[O.Exclude_MMN==0]
x=o.MMN_rare_aSME_cluster; print(x.describe()); print(o.loc[(x<.6)|(x>1.5),["ID","MMN_frequent_aSME_cluster","MMN_rare_aSME_cluster","MMN_differencewave_bSME_cluster"]].to_string()); print("P3b bsme",O[O.Exclude_P3b==0].P3b_differencewave_bSME_cluster.mean())
E
```

```
sub      task  removed_compiled  removed_mne  median_abs_diff_uv  mean_diff_uv
0  sub-030  auditory                 2            2               0.206        -0.011
1  sub-055    visual                 3            3               0.110         0.009
sub-030,auditory 47.4 s, rss 0.721996
   main {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 74, 'restarts': 0, 'converged': True} mean score -0.166
   rule {'dropped': 2} mean score -0.166
   topo {'dropped': 2} mean score -0.166
   ica29 {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 74, 'restarts': 0, 'converged': True} mean score -0.198
   seed1000 {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 75, 'restarts': 0, 'converged': True} mean score -0.196
   seed2000 {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 75, 'restarts': 0, 'converged': True} mean score -0.194
   seed3000 {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 75, 'restarts': 0, 'converged': True} mean score -0.195
   seed4000 {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 74, 'restarts': 0, 'converged': True} mean score -0.207
   filter {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 76, 'restarts': 0, 'converged': True} mean score -0.151
   code {'kept': 0.7517518052955335, 'bad_pre': [], 'dropped': 2, 'steps': 75, 'restarts': 0, 'converged': True} mean score -0.152
sub-055,visual 66.6 s, rss 1.202768
   main {'kept': 0.8131339518962256, 'bad_pre': [], 'dropped': 3, 'steps': 76, 'restarts': 0, 'converged': True} mean score 3.114
   rule {'dropped': 3} mean score 3.114
   topo {'dropped': 1} mean score 3.377
   ica29 {'kept': 0.8131339518962256, 'bad_pre': [], 'dropped': 3, 'steps': 75, 'restarts': 0, 'converged': True} mean score 3.119
   seed1000 {'kept': 0.8131339518962256, 'bad_pre': [], 'dropped': 3, 'steps': 76, 'restarts': 0, 'converged': True} mean score 3.106
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/concl.py <<'E'
import json,os
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
c={
"osf-participants-link":"partially reproduced.** All 86 participants of the paper's final sample are matched one to one. Gender agrees for all, age within half a year for all, and own education, parent education and subjective SES for 96% to 99%. One recording the paper used is missing (74 of 75 visual, 73 of 73 auditory), so the last part of the check fails.",
"sample-characteristics":"reproduced.** The 86 participants are found, with a mean age of 21.67 years (paper 21.84), mean parent education of 12.64 years (12.52) and mean subjective SES of 4.86 (4.89). Counting every listed adult gives 12.86 years. Reading S2 finds 122 people, with the three means also in tolerance. Ten of the 86 were recorded before 23 February 2023, the start date the paper gives.",
"one-task-vs-both-tasks":"reproduced.** None of the four tests is significant (smallest p = .145, for age).",
"mmn-amplitude":"reproduced.** The mean MMN is -2.25 uV (paper -2.18, tolerance 0.22), over 73 participants. Every reading is within tolerance (-2.18 to -2.36 uV).",
"mmn-condition-amplitudes":"reproduced.** Frequent tones give 0.70 uV (paper 0.70) and rare tones -1.55 uV (paper -1.45, tolerance 0.20). The outcome rests on the adopted sample, since in reading S2 the rare mean, -1.66 uV, is just outside.",
"p3b-amplitude":"reproduced.** The mean P3b is 5.92 uV (paper 5.94, tolerance 0.59), over 74 of the paper's 75 participants. Every reading is within tolerance.",
"p3b-condition-amplitudes":"reproduced.** Frequent stimuli give 6.13 uV (paper 6.34) and rare ones 12.05 uV (paper 12.30), within tolerance under every reading.",
"artifact-free-trial-counts":"reproduced.** The means are 189.0 and 67.9 auditory trials (paper 191.1 and 68.6) and 148.7 and 33.3 visual trials (149.5 and 33.1). This rests on averaging only the frequent tones that do not follow a rare one. With all of them there are 257 frequent trials, far from the paper's 191 and its maximum of 196.",
"erp-data-quality":"partially reproduced.** Four of the six means are within tolerance: MMN bSME 1.18 (paper 1.16), P3b bSME 1.56 (1.72), and auditory aSME 0.61 and 1.02 (0.61 and 1.02). The visual aSME values, 0.71 and 1.41, are below the paper's 0.87 and 1.75. In the paper's own table the P3b bSME is a median 0.88 of what its two aSME values imply, against 0.99 for the MMN, so its visual aSME may have been scored in another way. The mean of single channels does not close the gap (0.74 and 1.48).",
"dprime-performance":"reproduced.** The mean d' is 3.41 (paper 3.42), and every reading of missing and late responses and of rates of 0 is within tolerance (3.41 to 3.67). With missing responses as errors and times as given, the accuracies equal the paper's table for 71 of 74 participants.",
"ses-measures-correlated":"reproduced.** r = .385, p = .0003, n = 86 (paper .41, tolerance .041). The other readings give .394 and .385.",
"p3b-parent-education-correlation":"reproduced.** r = .25, p = .032, n = 74 (paper .26). This rests on the paper's own sample: over everyone in the dataset who passes the stated rules (n = 86) r is .18 and not significant (p = .095).",
"p3b-parent-education-step1":"reproduced.** Each year of parent education goes with a P3b larger by 0.21 uV (paper 0.21), p = .032, R2 = .062 (paper .07). Beta is .25, equal to the correlation, so the .87 printed in Table 3 cannot be right. In reading S2 B is 0.15 and not significant (p = .095).",
"p3b-parent-education-step2":"reproduced.** With subjective SES in the model B is 0.25 (paper 0.27, tolerance 0.10), p = .022, beta .30 (paper .33), R2 .072 (paper .09). In reading S2 B is 0.17 and not significant (p = .107).",
"p3b-subjective-ses-null":"reproduced.** Subjective SES does not predict the P3b in Step 2 (B = -0.18, SE 0.21, p = .39; paper -.26, .20) and adds .010 to R2. No reading makes it significant.",
"mmn-parent-education-null":"reproduced.** Parent education does not predict the MMN in Step 1 (B = -0.04, SE 0.04, p = .34) or Step 2 (B = -0.06, SE 0.05, p = .18), r = -.11 (paper -.13), under every reading.",
"mmn-subjective-ses-null":"reproduced.** Subjective SES does not contribute to the MMN model (B = 0.10, SE 0.09, p = .28; paper .11, .10), and adds .017 to R2.",
"subjective-ses-erp-zero-order-null":"reproduced.** Subjective SES is correlated neither with the MMN (r = .06, p = .60) nor with the P3b (r = .02, p = .88).",
"mmn-p3b-correlation":"not reproduced.** r = -.23, p = .075, n = 61. The size and direction are close to the paper's -.26, but no reading is significant, and the criterion asks for that. The paper's result is itself at the threshold: its own amplitudes give p = .045 with all 62 participants and p = .0505 without the one whose visual recording is missing from the dataset. The 95% interval here, -.45 to .02, includes the paper's value.",
"mmn-p3b-data-quality-correlation":"partially reproduced.** The bSME values of the two tasks are positively and significantly correlated, r = .345, p = .006, n = 61. The value is just outside the paper's .31 plus or minus .031. The four other bootstrap seeds give .37.",
"ses-data-quality-null":"reproduced.** None of the four correlations is significant (smallest p = .27), under every reading.",
"age-gender-null":"reproduced.** None of the four correlations is significant. The nearest is age with the P3b, r = -.22, p = .059 (paper -.19). It rests on the paper's sample: in reading S2 that correlation is significant (r = -.235, p = .029).",
"participant-education-null":"reproduced.** Own education is correlated neither with the MMN (r = .00, p = .97) nor with the P3b (r = -.15, p = .21).",
"p3b-dprime-null":"reproduced.** r = -.02, p = .87 (paper -.01).",
"ses-dprime-null":"reproduced.** d' is correlated neither with parent education (r = -.13, p = .27) nor with subjective SES (r = .04, p = .72).",
"robust-to-dprime-outlier":"partially reproduced.** No participant has a d' z-score below -3.29. The lowest is -2.11, and no reading of d' goes below -2.4, as Table 1 of the paper also implies. Without the participant with the lowest d' every effect stays on the same side of p = .05 and none that is significant changes sign.",
"SEEDS":"the cell above gives the value and outcome of every claim under the four further seeds.** The attempt record gives the range over the five seeds, with the first from the main notebook.",
}
c["SUMMARY"]=f"""## Summary

The dataset holds the data behind this paper. From the raw recordings, and with the paper's participant list, the MMN, the P3b, the trial
counts and d' come out at the paper's values, and so does the main finding, that higher childhood parent education goes with a larger P3b.

| Claims | Outcome |
|---|---|
| Sample, amplitudes (4), trial counts, d', SES correlation, P3b with parent education (3), the nine claims of no relation, and one against both tasks | reproduced (21) |
| ERP data quality, its correlation between tasks, the d' outlier, and the link to the paper's table | partially reproduced (4) |
| MMN with P3b | not reproduced (1) |

{FAIL}

**What rests on a choice.** Seven outcomes differ between readings. Six rest on the paper's own sample, S1. In the wider sample S2, which adds
people recorded in 2024, the link between parent education and the P3b is weaker and not significant. The trial counts rest on leaving out
frequent tones that follow a rare one, which the paper does not state and its counts support.

**How the analysis differs from the paper's.** Python in place of EEGLAB and ERPLAB, with a compiled port of runica and ICLabel's network
through mne-icalabel; positions of the eye and mastoid electrodes assumed for ICLabel; 74 of 75 visual recordings; parent education coded again
from the dataset's answers. The rules that need a person looking at a plot (no visible evoked potential) are taken from the paper's exclusion flags in
S1 and replaced by the aSME outlier rule in S2.

**What was found about the dataset.** One visual recording is missing (sub-072). Every BrainVision header read names a file that does not exist under that
name. `Highest_Adult_Edu` counts siblings as parents for some participants. Practice trials are not marked. Ages and a few questionnaire answers
differ from the paper's table. No file says what the channels are, and the sidecars count one scalp channel too many."""
json.dump(c,open(os.environ["TMPDIR"]+"/concl.json","w"))
open("entries/isbell-2024/README.md","w").write(f"""# Childhood family SES and adult MMN and P3b (Isbell et al. 2024)

Tests the findings of Isbell, Rodas De León and Richardson (2024, PLOS ONE, doi:10.1371/journal.pone.0307406) on OpenNeuro
ds005863, snapshot 2.0.0, from the raw EEG of the passive auditory and active visual oddball tasks.

- `reproduce_isbell_2024.ipynb` has every claim, under every reading the claims file names and several processing variants.
- `seeds_isbell_2024.ipynb` repeats the analysis under four more seeds of the ICA and the bootstrap.
- `oddball.py` loads and processes a recording, `fast_infomax.py` is the compiled ICA, and `claims_tests.py` holds the tests and criteria.

**Outcome.** 21 of 26 claims are reproduced, 4 partially and 1 not (the correlation of MMN with P3b, r = -.23 against -.26, p = .075).
The count includes one check of the registry's own, that the paper's participants can be found in the dataset.
{FAIL}

**Outside the dataset.** The paper's table on OSF (https://osf.io/43h75/) gives the participant IDs and exclusion flags. Its measured values are
shown beside the ones computed here and enter no outcome.

**Checks made, with no problem found.** Channel names, units and sampling rate of the 212 oddball recordings; event tables equal to the marker files, code by
code and sample by sample; no recording deposited twice; trial counts equal to the design, apart from two visual recordings with lost data;
evoked responses at the same latency across participants, as far as each recording's response is strong enough to tell.
""")
open("entries/isbell-2024/requirements.in","w").write("mne\nmne-icalabel\nonnxruntime\nnumba\nnumpy\nscipy\npandas\nmatplotlib\nrequests\n")
open("entries/isbell-2024/entry.yaml","w").write("""schema_version: 1
name: isbell-2024
type: reproduction
title: Childhood family SES and adult MMN and P3b (Isbell et al. 2024)
description: Tests the findings of Isbell, Rodas De León and Richardson (2024) on OpenNeuro ds005863. It
  processes the raw EEG of the auditory and visual oddball tasks as the paper's Methods and scripts describe
  (mastoid reference, FIR filter, extended infomax ICA with ICLabel, artifact rejection), measures the MMN, the
  P3b, their data quality and d', and relates them to childhood parent education and subjective family SES.
license: Apache-2.0
notebooks:
- path: reproduce_isbell_2024.ipynb
  title: Reproducing Isbell et al. (2024) from OpenNeuro ds005863
  runtime_minutes: 45
- path: seeds_isbell_2024.ipynb
  title: The same analysis under four more random seeds
  runtime_minutes: 35
helpers:
- oddball.py
- fast_infomax.py
- claims_tests.py
related:
- id: openneuro:ds005863/2.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0307406
  relation: reproduces
""")
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
s=s.replace('any("sub-072_task-visual" in k','any("sub-072_task-visualoddball" in k').replace("int((~log.converged).sum())","int((log.converged == False).sum())")
s=s.replace("(round(v[0], 3), round(v[1], 3), o)","(round(float(v[0]), 3), round(float(v[1]), 3), o)").replace("[(round(v[0], 3), o)","[(round(float(v[0]), 3), o)")
s=s.replace('print("\\nper participant, here against','print(f"\\nMMN below 0 in {(T.mmn_diff < 0).sum()} of {T.mmn_diff.notna().sum()} participants, P3b above 0 in {(T.p3b_diff > 0).sum()} of {T.p3b_diff.notna().sum()}")\nprint("aSME below 0 in the paper\'s table, which is impossible:", osf.loc[osf.MMN_rare_aSME_cluster < 0, ["ID", "MMN_rare_aSME_cluster"]].values.tolist())\nprint("\\nper participant, here against')
s=s.replace("the evoked responses of most participants line up at a lag near zero.","the evoked responses line up at a median lag of zero. The spread is wide because\na lag of 100 ms fits a slow wave almost as well, so the check is of the group and not of each file.")
s=s.replace("""print("events.json of the first""","""r = osf[osf.Exclude_finalsample == 0]
print("events.json of the first""")
open(p,"w").write(s)
E
python3 $TMPDIR/concl.py && $TMPDIR/v/bin/python $TMPDIR/build.py
sed -i 's/^    if c.cell_type/    if "ONLYFIG" in os.environ and c.metadata.get("tags") and "sanity" not in c.metadata["tags"]: continue\n    if c.cell_type/; s/^g={/import matplotlib.pyplot as plt; plt.show=lambda n=[0]:(n.__setitem__(0,n[0]+1),plt.savefig(os.environ["TMPDIR"]+f"\/fig{n[0]}.png",dpi=80),plt.close())\ng={/' $TMPDIR/dry.py
(python3 tools/entry.py lock entries/isbell-2024 & ONLYFIG=1 timeout 500 $TMPDIR/v/bin/python -W ignore $TMPDIR/dry.py reproduce_isbell_2024.ipynb > $TMPDIR/dry3.txt 2>&1 & wait); grep -n "Traceback\|Error" $TMPDIR/dry3.txt; grep -n "below 0\|above 0\|converge" $TMPDIR/dry3.txt; ls $TMPDIR/fig*; python3 tools/entry.py check entries/isbell-2024; date -u
```

```
wrote isbell-2024/requirements.lock.txt (Python 3.13, with hashes)
44:ICA fits that did not converge: 0 | recordings with a channel left out before ICA: 6
/tmp/claude-1001/fig1.png
/tmp/claude-1001/fig2.png
0 error(s)
Wed Dec 30 08:29:12 UTC 2026
```

**Agent**

Two things to fix: one text insertion didn't match (an escaping slip), and I need to look at the figures.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/fix.py <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read()
old=r'''print("\\nper participant, here against'''
assert s.count(old)==1
new=r'''print(f"\\nMMN below 0 in {(T.mmn_diff < 0).sum()} of {T.mmn_diff.notna().sum()} participants, P3b above 0 in {(T.p3b_diff > 0).sum()} of {T.p3b_diff.notna().sum()}")
print("aSME below 0 in the paper's table, which is impossible:", osf.loc[osf.MMN_rare_aSME_cluster < 0, ["ID", "MMN_rare_aSME_cluster"]].values.tolist())
'''+old
s=s.replace(old,new); open(p,"w").write(s)
print("median lag of zero" in s, "visualoddball\" in k" in s)
E
python3 $TMPDIR/fix.py; $TMPDIR/v/bin/python $TMPDIR/build.py; ONLYFIG=1 timeout 400 $TMPDIR/v/bin/python -W ignore $TMPDIR/dry.py reproduce_isbell_2024.ipynb > $TMPDIR/dry3.txt 2>&1; grep -n "Traceback\|below 0\|above 0" $TMPDIR/dry3.txt; python3 tools/entry.py check entries/isbell-2024
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

```
True True
88:MMN below 0 in 70 of 73 participants, P3b above 0 in 72 of 74
89:aSME below 0 in the paper's table, which is impossible: [['SASA_013', -4.305], ['SASA_014', -2.83]]
0 error(s)
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd  date -u; time timeout 6900 python3 tools/entry.py all entries/isbell-2024 2>&1 | tail -25; date -u; ls -la executed/isbell-2024
```

```
Wed Dec 30 08:32:33 UTC 2026
Installed kernelspec registry-isbell-2024 in executed/isbell-2024/.venv/share/jupyter/kernels/registry-isbell-2024
0 error(s)
pass  reproduce_isbell_2024.ipynb  (2944 s)
pass  seeds_isbell_2024.ipynb  (2259 s)

real	86m57.624s
user	327m12.981s
sys	2m22.611s
Wed Dec 30 09:59:30 UTC 2026
total 296
drwxr-xr-x 3 runner runner   4096 Dec 30 09:59 .
drwxr-xr-x 3 runner runner   4096 Dec 30 08:32 ..
-rw-r--r-- 1 runner runner    483 Dec 30 09:59 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 30 08:32 .venv
-rw-r--r-- 1 runner runner 262334 Dec 30 09:21 reproduce_isbell_2024.ipynb
-rw-r--r-- 1 runner runner    274 Dec 30 09:59 result.json
-rw-r--r-- 1 runner runner  14156 Dec 30 09:59 seeds_isbell_2024.ipynb
```

**Agent**

Both notebooks passed (49 and 38 minutes). Now I'll check the real outputs against the conclusions, starting with the variants and seeds I hadn't seen before.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rd.py <<'E'
import nbformat,sys,re
def txt(c): return "".join(o.get("text","") if o.output_type=="stream" else "" for o in c.outputs)
nb=nbformat.read("executed/isbell-2024/reproduce_isbell_2024.ipynb",4)
for c in nb.cells:
    if c.cell_type=="code":
        t=txt(c); tag=(c.metadata.get("tags") or [""])[0]
        if tag.startswith("claim"): 
            print("##",tag); print("\n".join(l for l in t.splitlines() if re.match(r"adopted|filter|ica29|code |S2 |outcome|boot|adopted:|paper's own|a2 ",l)))
        elif "compare_fits" in c.source or "sanity" in tag or "finding-missing" in tag: print("##",tag,t[-1500:])
        elif "pd.DataFrame({\"outcome\"" in c.source: print(t[-400:])
print("=========== seeds")
for c in nbformat.read("executed/isbell-2024/seeds_isbell_2024.ipynb",4).cells:
    if c.cell_type=="code": print(txt(c))
E
python3 $TMPDIR/rd.py | cut -c1-185 > $TMPDIR/rd.txt; wc $TMPDIR/rd.txt; head -c 29500 $TMPDIR/rd.txt
```

```
458  3025 30895 /tmp/claude-1001/rd.txt
## sanity median    135.07   180.29
            max       788.20  1259.63
trials      min       333.00   177.00
            median    335.00   200.00
            max       335.00   200.00
rare        min        69.00    36.00
            median     70.00    40.00
            max        70.00    40.00
a1_frequent min       193.00      NaN
            median    195.00      NaN
            max       196.00      NaN
kept        min         0.56     0.62
            median      0.90     0.89
            max         1.00     0.99
dropped     min         0.00     0.00
            median      2.00     2.00
            max         8.00     8.00
steps       min        70.00    55.00
            median     74.00    77.00
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c 1500 $TMPDIR/rd.txt; cat >> $TMPDIR/concl.py <<'E'
def rep(k,a,b):
    assert a in c[k],(k,a); c[k]=c[k].replace(a,b)
rep("mmn-p3b-data-quality-correlation","The four other bootstrap seeds give .37.","The four other bootstrap seeds give .35 to .37. The three processing variants (filter, ica29, code) give .29 to .32, within tolerance, so the outcome is a matter of a few hundredths.")
rep("mmn-p3b-correlation","The 95% interval here","With the filter, ICA channels and component rule of the paper's scripts together (variant `code`), r is -.255 and p = .047, which would meet the criterion, but the Methods' version decides. The 95% interval here")
rep("erp-data-quality","does not close the gap (0.74 and 1.48).","does not close the gap (0.74 and 1.48). The scripts' processing (variant `code`) with the mean of single channels puts all six within tolerance (visual aSME 0.82 and 1.63).")
rep("robust-to-dprime-outlier","none that is significant changes sign.","none that is significant changes sign. In the variant `code` this fails, since there the correlation of MMN with P3b is at the threshold.")
rep("p3b-parent-education-correlation","(p = .095).","(p = .095). The variants with the scripts' filter give a stronger correlation, .31 (p = .008).")
rep("SUMMARY","The trial counts rest on","The correlation of MMN with P3b\ncrosses p = .05 with the processing choices of the paper's scripts (r = -.255, p = .047). The trial counts rest on")
json.dump(c,open(os.environ["TMPDIR"]+"/concl.json","w"))
E
cp executed/isbell-2024/reproduce_isbell_2024.ipynb $TMPDIR/exec_before.ipynb
python3 $TMPDIR/concl.py && $TMPDIR/v/bin/python $TMPDIR/build.py && python3 - <<'E'
import nbformat
for n in ("reproduce_isbell_2024.ipynb","seeds_isbell_2024.ipynb"):
    a=nbformat.read("entries/isbell-2024/"+n,4).cells; b=nbformat.read("executed/isbell-2024/"+n,4).cells
    print(n,len(a)==len(b),"code cells identical:",all(x.source==y.source for x,y in zip(a,b) if x.cell_type=="code"),"markdown changed:",sum(x.source!=y.source for x,y in zip(a,b) if x.cell_type!="code"))
E
git status --short | head; date -u
```

```
215, 0.066, 0.057, 0.627]
   seed3000  reproduced             [0.023, 0.847, -0.113, 0.341, -0.217, 0.064, 0.047, 0.692]
   seed4000  reproduced             [0.043, 0.72, -0.121, 0.306, -0.22, 0.06, 0.055, 0.645]
participant-education-null
   seed1000  reproduced             [0.004, 0.971, -0.141, 0.231]
   seed2000  reproduced             [0.015, 0.9, -0.142, 0.228]
   seed3000  reproduced             [-0.005, 0.966, -0.136, 0.249]
   seed4000  reproduced             [0.005, 0.969, -0.141, 0.232]
ses-dprime-null
   seed1000  reproduced             [-0.129, 0.274, 0.042, 0.72]
   seed2000  reproduced             [-0.129, 0.274, 0.042, 0.72]
   seed3000  reproduced             [-0.129, 0.274, 0.042, 0.72]
   seed4000  reproduced             [-0.129, 0.274, 0.042, 0.72]
p3b-dprime-null
   seed1000  reproduced             [-0.025, 0.833]
   seed2000  reproduced             [-0.013, 0.909]
   seed3000  reproduced             [-0.017, 0.884]
   seed4000  reproduced             [-0.015, 0.898]
mmn-p3b-correlation
   seed1000  not_reproduced         [-0.226, 0.08, 61.0]
[... 22 more lines not kept]
```

**Agent**

A code cell differs, and none should. I need to see which one before trusting this.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import nbformat,difflib
a=nbformat.read("entries/isbell-2024/reproduce_isbell_2024.ipynb",4).cells; b=nbformat.read("executed/isbell-2024/reproduce_isbell_2024.ipynb",4).cells
for i,(x,y) in enumerate(zip(a,b)):
    if x.source!=y.source and x.cell_type=="code": print(i,x.metadata,"\n".join(difflib.unified_diff(y.source.splitlines(),x.source.splitlines(),"executed","source",lineterm="",n=0)))
E
grep -n "mmn-p3b-data-quality-corr" executed/isbell-2024/.clean-run.json; cat executed/isbell-2024/.clean-run.json; git check-ignore executed; ls entries/isbell-2024
```

```
12 {'tags': ['finding-practice-trials']} --- executed
+++ source
@@ -10,0 +11 @@
+r = osf[osf.Exclude_finalsample == 0]
{
 "entry": "isbell-2024",
 "hash": "124b247c5624e46e9e422eb92abdc9f08d51c2ff80e4c1d63d206bd12ca5d3b6",
 "finished": 1798624771,
 "results": [
  {
   "notebook": "reproduce_isbell_2024.ipynb",
   "ok": true,
   "seconds": 2944,
   "sha256": "3dc09e84463f84f01b73acac48610c0dc98d3119c3c140663a23958be4759341"
  },
  {
   "notebook": "seeds_isbell_2024.ipynb",
   "ok": true,
   "seconds": 2259,
   "sha256": "1b18fadc33e02d9ba177188f1810bc27fb3add88d064074685dbded10cad1d24"
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/build.py"; s=open(p).read(); l="r = osf[osf.Exclude_finalsample == 0]\n"; s=s.replace(l+l,l); open(p,"w").write(s)
p="entries/isbell-2024/entry.yaml"; s=open(p).read()
if "python:" not in s: s=s.replace("license: Apache-2.0\n",'license: Apache-2.0\npython: "3.13"\n'); open(p,"w").write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py
cat > $TMPDIR/rec.py <<'E'
import nbformat,re,ast,yaml
def txt(c): return "".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
for n in ("reproduce_isbell_2024.ipynb","seeds_isbell_2024.ipynb"):
    a=nbformat.read("entries/isbell-2024/"+n,4).cells; b=nbformat.read("executed/isbell-2024/"+n,4).cells
    assert [x.source for x in a if x.cell_type=="code"]==[x.source for x in b if x.cell_type=="code"]; print(n,"code identical")
SE={}; cur=None
for l in txt([c for c in b if "seeds" in c.metadata.get("tags",[])][0]).splitlines():
    if not l.startswith(" "): cur=l.strip(); SE[cur]=[]
    else: SE[cur].append((l.split()[1],ast.literal_eval(l[l.index("["):])))
def seeds(cid,idx,main,labels):
    out=[]
    for i,m,lab in zip(idx,main,labels):
        v=[m]+[x[1][i] for x in SE[cid]]; out.append(f"{lab} {min(v):g} to {max(v):g}")
    same=len({x[0] for x in SE[cid]})==1
    return "Over the five seeds (ICA and bootstrap), "+", ".join(out)+(", with the same outcome." if same else ", OUTCOME DIFFERS.")
NB="reproduce_isbell_2024.ipynb"
R,PA,N="reproduced","partially_reproduced","not_reproduced"
S1="Adopts the paper's own sample (S1, by the exclusion flags of its OSF table), as the claims file directs. In S2, everyone in the dataset who passes the stated rules, the outcome differs."
A1="Assumes that only frequent tones that do not follow a rare one are averaged. The bin file is not deposited and the Methods do not say; Table C's maximum of 196 frequent trials fits this and not all frequent tones."
EEG=["Python in place of EEGLAB and ERPLAB. The ICA is a compiled port of runica with mne's learning rate, checked against mne's version on four recordings; ICLabel's network runs through mne-icalabel.",
     "The electrode position file is not deposited. For ICLabel the mastoids are put at TP9 and TP10, the lateral eye electrodes at AF9 and AF10 and the lower one below the right eye; with maps from the scalp channels alone (variant topo) the outcome is the same.",
     "Artifact channels are the 26 recorded scalp channels (reading b1, the better supported by the claims file); the cluster only (b2) gives the same outcome."]
V74="74 of the paper's 75 visual recordings; that of COCOA_085 (sub-072) is not in the dataset."
PE="Parent education is coded from the dataset's answers by Appendix A of S1 Text. Siblings and cousins, whom some participants listed, are left out, because the Methods (Objective childhood family SES) count a parent or legal guardian; counting them gives the same outcome."
o=[]
def add(cid,out,notes,meas=None,dev=(),assumed=False,s=None):
    d=dict(claim=cid,outcome=out,notebook=NB,output="claim:"+cid)
    if meas is not None: d["measured"]=meas
    if assumed: d["assumed"]=True
    d["notes"]=notes+(" "+seeds(cid,*s) if s else "")
    if dev: d["deviations"]=list(dev)
    o.append(d)
add("osf-participants-link",PA,"All 86 participants of the final sample are matched by IDEAID. Gender agrees for all, age within 0.42 years, own education for 96.5%, parent education for 97.7% and subjective SES for 98.8%. All 73 auditory recordings the flags call usable are present and 74 of 75 visual ones. The missing one bears on the P3b claims by one participant, and on mmn-p3b-correlation through its p-value.",dev=["This claim and its thresholds were written by the attempt's author after the participant tables had been read."])
add("sample-characteristics",R,"SDs 2.73, 4.25 and 2.10 (paper 2.74, 4.26, 2.08); 54.7% female. With every listed adult counted, parent education is 12.86. In S2, 122 participants with means 21.37, 13.18 and 4.81.",[86,21.67,12.64,4.86],[PE,"The criterion itself names S1, so the outcome does not rest on an assumption."])
add("one-task-vs-both-tasks",R,"24 with one task and 62 with both. Age t = -1.47, p = .145; own education t = -0.99, p = .325; parent education t = 0.66, p = .513; subjective SES t = 0.96, p = .342. Share male .58 and .40 (not judged). The paper prints a positive t for own education with an interval below zero; the sign here is negative.",dev=["Groups follow the paper's flags, so the participant whose visual recording is missing counts as having both.",PE])
add("mmn-amplitude",R,"n = 73, SD 1.49, t = -12.91, p = 2.0e-20, below 0 in 70 of 73. Readings -2.18 to -2.36 uV. Variants filter -2.24, ica29 -2.26, code -2.26. The paper's own values per participant correlate with these at r = .96. The rule for bad channels finds C4 in COCOA_052 and FC1 in COCOA_079, two of the code's four, and O1 in COCOA_072.",[-2.25],EEG,s=([0],[-2.247],["mean"]))
add("mmn-condition-amplitudes",R,"SDs 1.42 and 1.75 (paper 1.32, 1.69). In S2 the rare mean is -1.66, just outside the tolerance.",[0.70,-1.55],[S1,*EEG],True,([0,1],[.699,-1.547],["frequent","rare"]))
add("p3b-amplitude",R,"n = 74, SD 3.42, t = 14.91, p = 7.4e-24, above 0 in 72 of 74. Readings 5.92 to 6.00 uV. Variants filter 5.88 (one participant is left with too few trials), ica29 5.81, code 5.92.",[5.92],[V74,*EEG],s=([0],[5.92],["mean"]))
add("p3b-condition-amplitudes",R,"SDs 2.91 and 5.13 (paper 2.96, 5.11). Within tolerance under every reading and variant.",[6.13,12.05],[V74,*EEG],s=([0,1],[6.126,12.046],["frequent","rare"]))
add("artifact-free-trial-counts",R,"With all frequent tones (a2) the auditory frequent mean is 256.8. Question for the authors, which frequent tones does SAS_Tone_Binlist.txt put in the frequent bin?",[189.0,67.9,148.7,33.3],[A1,V74,*EEG],True,([0,2],[189.041,148.689],["auditory frequent","visual frequent"]))
add("erp-data-quality",PA,"Four of six within tolerance; the visual aSME values are 19% below the paper's. By the mean of single channels (reading b) they are 0.74 and 1.48, also partially reproduced. The variant with the scripts' filter, ICA channels and component rule gives 0.78 and 1.54, and with single channels all six are within tolerance. In the paper's table the P3b bSME is a median 0.88 of what its aSME values imply (MMN 0.99; here 0.99 for both). Question for the authors, how were the visual cluster aSME values scored?",[1.18,1.56,0.61,1.02,0.71,1.41],[V74,"The bootstrap resamples each condition's accepted trials and scores them directly, which equals averaging and then scoring.",*EEG],s=([0,1,4,5],[1.184,1.561,.705,1.414],["bSME MMN","bSME P3b","visual aSME frequent","rare"]))
add("dprime-performance",R,"SD .72, range 1.89 to 5.15 (paper .70, 1.89 to 5.15). The eight readings of rates of 0, missing and late responses give 3.41 to 3.67. With missing responses as errors and times as given, the accuracies equal those of the paper's table for 71 of 74 participants. No random draws.",[3.41],[V74,"For (b) and (c), which the paper leaves open, missing responses are counted as errors and responses as given; every reading gives the same outcome."])
add("ses-measures-correlated",R,"p = .00025, n = 86. All listed adults .394; S2 .385 (n = 122); the paper's own columns .407. No random draws.",[0.385],[PE])
add("p3b-parent-education-correlation",R,"p = .032, n = 74. In S2 r = .18, p = .095, n = 86, not reproduced. The variants with the scripts' filter give r = .31, p = .008, above the tolerance.",[0.25],[S1,V74,PE,*EEG],True,([0,1],[.25,.032],["r","p"]))
add("p3b-parent-education-step1",R,"SE 0.096, p = .032, beta .25, n = 74. Beta equals the correlation, so Table 3's .87 cannot be right. R2 is .062, 12% below .07; it does not decide. In S2 B = 0.15, p = .095, partially reproduced.",[0.21,0.062],[S1,V74,PE,*EEG],True,([0,3],[.21,.032],["B","p"]))
add("p3b-parent-education-step2",R,"SE 0.106, p = .022, beta .30, R2 .072 (paper .09). In S2 B = 0.17, p = .107, not reproduced.",[0.25],[S1,V74,PE,*EEG],True,([0,2],[.249,.022],["B","p"]))
add("p3b-subjective-ses-null",R,"B = -0.18, SE 0.21, p = .39, beta -.11, R2 change .010. Same under every reading and variant.",dev=[V74,PE,*EEG],s=([2],[.392],["p"]))
add("mmn-parent-education-null",R,"Step 1 B = -0.04, SE 0.04, p = .34; Step 2 B = -0.06, SE 0.05, p = .18; r = -.11. Same under every reading and variant.",dev=[PE,*EEG],s=([2,5],[.338,.178],["p in Step 1","in Step 2"]))
add("mmn-subjective-ses-null",R,"B = 0.10, SE 0.09, p = .28, R2 change .017. Same under every reading and variant.",dev=[PE,*EEG],s=([2],[.278],["p"]))
add("subjective-ses-erp-zero-order-null",R,"MMN r = .06, p = .60; P3b r = .02, p = .88. Same under every reading and variant.",dev=[V74,*EEG],s=([0,2],[.063,.019],["r MMN","r P3b"]))
add("mmn-p3b-correlation",N,"p = .075, n = 61, 95% CI -.45 to .02. The value is outside the tolerance of .026 by .005 and no reading is significant (p .055 to .137). The size and direction are close to the paper's. The paper's own amplitudes give p = .045 for its 62 participants and p = .0505 without COCOA_085, whose visual recording the dataset lacks. With the filter, ICA channels and component rule of the paper's scripts together (variant code) r = -.255, p = .047, which would meet the criterion. The outcome says little against the finding.",[-0.229],[V74,*EEG],s=([0,1],[-.229,.075],["r","p"]))
add("mmn-p3b-data-quality-correlation",PA,"p = .006, n = 61. Just outside the tolerance of .031. Single-channel reading .395. The variants filter, ica29 and code give .32, .31 and .29, within tolerance. With the ICA of the main notebook and only the bootstrap seed changed, .345 to .370.",[0.345],[V74,*EEG],s=([0],[.345],["r"]))
add("ses-data-quality-null",R,"MMN bSME with parent education r = .13, p = .27, and with subjective SES r = .10, p = .42; P3b bSME r = .10, p = .41, and r = -.03, p = .80. Same under every reading, the single-channel scores included.",dev=[V74,PE,*EEG],s=([1],[.266],["smallest p"]))
add("age-gender-null",R,"Age with MMN r = .04, p = .75; gender with MMN r = -.12, p = .31; age with P3b r = -.22, p = .059; gender with P3b r = .05, p = .67. In S2 age with P3b is significant (r = -.235, p = .029), partially reproduced. Of the variants outside the criterion, d' is related to neither, and MMN bSME to gender (r = -.26, p = .025).",dev=[S1,V74,"Ages are the dataset's, up to 0.42 years below the paper's table.",*EEG],assumed=True,s=([5],[.059],["p of age with P3b"]))
add("participant-education-null",R,"MMN r = .00, p = .97; P3b r = -.15, p = .21. Same under every reading and variant.",dev=[V74,*EEG],s=([3],[.211],["p of P3b"]))
add("p3b-dprime-null",R,"r = -.02, p = .87, n = 74. Same under every reading and variant.",dev=[V74,*EEG],s=([0],[-.02],["r"]))
add("ses-dprime-null",R,"Parent education r = -.13, p = .27; subjective SES r = .04, p = .72. No random draws.",dev=[V74,PE])
add("robust-to-dprime-outlier",PA,"No d' has z below -3.29. The lowest is -2.11 (sub-061, d' 1.89), and -1.88 to -2.38 over the readings of d'. Without that participant every coefficient and correlation stays on the same side of p = .05 (parent education B = 0.213, p = .030 in Step 1 and 0.265, p = .016 in Step 2). In the variant code it does not hold, as the correlation of MMN with P3b is at the threshold there.",dev=[V74,PE,*EEG],s=([0],[-2.105],["lowest z"]))
D=lambda kind,st,sev,out=None,ver=None,about=None: {k:v for k,v in dict(kind=kind,about=about,severity=sev,statement=st,versions=ver,notebook=NB if out else None,output=out).items() if v}
both=["1.0.0","2.0.0"]
f=[D("data_missing","The visual oddball recording of sub-072 (COCOA_085) is not in the dataset, though participants.tsv lists the task as completed and the paper's table counts it as usable. It is 1 of the paper's 75 P3b participants.","minor","finding-missing-visual",both),
 D("format_error","The BrainVision headers of all 212 oddball recordings still name their data file as it was before the BIDS renaming (DataFile=COCOA_024_TONE.eeg beside sub-012_task-auditoryoddball_eeg.eeg), so a reader that follows the header does not find the data. The header of sub-084 names EP_PILA_TONE_001 where participants.tsv gives COCOA_098.","minor","finding-header-names"),
 D("metadata_error","Highest_Adult_Edu is described as the highest level of the parents or legal guardians, but counts siblings. For 5 participants, 2 of them in the paper's sample, it is above the level of every parent or guardian listed.","major","finding-parent-education",both),
 D("other","The questionnaire values of the paper's 86 participants differ in places from the paper's analysis table. Age is lower for 85 of them, by up to 0.42 years (mean 21.67 against 21.85), own education differs for 3, and subjective SES for sub-121 (2 against 5). The files do not say which is right.","minor","finding-questionnaire-values",both,"data"),
 D("metadata_insufficient","86 of the 98 visual oddball recordings begin with 10 practice trials that carry the same codes as the task trials, and 12 do not. Neither the event tables nor their JSON files say so. Two recordings (sub-055, sub-127) have 177 and 182 task trials in place of 200, with a buffer overflow marked.","minor","finding-practice-trials"),
 D("metadata_insufficient","There is no channels.tsv or electrodes.tsv, so nothing says that HEL, HER and VER are eye electrodes and LM and RM mastoids. The sidecars count 27 EEG channels, and the files hold 26 scalp channels, since Cz was the online reference.","minor","finding-channel-description"),
 D("identifier_missing","Nothing in the dataset says which of the 127 participants are the 86 of the paper, or which recordings it left out and why. They can be told only from the exclusion flags of the paper's table on OSF, through the IDEAID column.","minor","claim:osf-participants-link"),
 D("methods_unavailable","Question for the authors. Which frequent tones are averaged for the MMN? The bin file SAS_Tone_Binlist.txt is not on OSF. This attempt averages those that do not follow a rare tone, which gives the paper's trial counts (189 against 191); all of them would give 257.",None),
 D("methods_unavailable","Question for the authors. How were the cluster aSME values of the visual task scored? Here they are 0.71 and 1.41 uV against 0.87 and 1.75, while the bSME of the same data agrees, and in the paper's table the P3b bSME is a median 0.88 of what its aSME values imply. The deposited script scores single channels.",None),
 D("code_mismatch","The scripts differ from the Methods in the ICA. They leave the mastoids out, where the Methods apply it to all channels but the bipolar ones, and also remove components with an eye probability of 95% or more whatever the brain probability. They pass 0.1 and 40 Hz as passband edges, which the Methods give as the -6 dB points. With the scripts' choices the correlation of MMN with P3b is significant here (p = .047), and with the Methods' it is not (p = .075).",None),
 D("paper_inconsistency","The Methods exclude 2 visual participants as aSME outliers without a visual evoked potential. The table on OSF excludes 4 of the final sample for poor data without one, and 4 more for accuracy at or below chance, a rule the Methods do not state.",None),
 D("paper_inconsistency","The Results report a d' outlier with a z-score below -3.29. The lowest z is -2.1 here and -2.2 in the paper's own table.",None),
 D("paper_inconsistency","Table 3 prints a standardized beta of .87 for parent education in Step 1 of the P3b model. With one predictor beta equals the correlation, .26 in the paper and .25 here.",None),
 D("paper_inconsistency","The Methods say data collection started on 23 February 2023. Ten of the 86 participants have an assessment date from 17 to 22 February 2023.",None),
 D("other","In the paper's table on OSF the aSME for rare tones is negative for two participants (SASA_013, -4.31, and SASA_014, -2.83), which a standard error cannot be. With them the column's mean is 0.89, and Table C prints 1.02.",None,about="paper")]
rec=dict(schema_version=3,id="isbell-2024-01",datasets=[dict(archive="openneuro",id="ds005863",version="2.0.0",doi="10.18112/openneuro.ds005863.v2.0.0",relation="primary")],
 paper="doi:10.1371/journal.pone.0307406",date="2026-12-30",entry="isbell-2024",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52692239074")),
 inputs=[dict(what="The paper's analysis table, for its participant IDs and exclusion flags, which define the paper's sample. Its measured values are shown beside the ones computed here and enter no outcome.",source="https://osf.io/43h75/ (ChildhoodSESAdultERPs_FinalDataset.csv, https://osf.io/download/xkmzt/, version 1, sha256 474912a73348e3664aadee80930cdb735dc624061dd40a5e417036c903aedc4e)"),
  dict(what="The paper's MMN and P3b scripts, read for parameters the Methods leave open.",source="https://osf.io/43h75/ (OSF storage, files dated 2024-02-16, read 2026-12-30)")],
 outcomes=o,findings=f)
class Dm(yaml.SafeDumper): pass
Dm.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.increase_indent(self,flow,True)
Dm.ignore_aliases=lambda *a: True
open("attempts/isbell-2024-01.yaml","w").write(yaml.dump(rec,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100))
import collections; print(collections.Counter(x["outcome"] for x in o),[x["claim"] for x in o if "DIFFERS" in x["notes"]])
E
python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/isbell-2024 && python3 tools/entry.py handover entries/isbell-2024; python3 tools/claims_check.py claims/isbell-2024.yaml 2>&1 | tail -4; grep -n "—\| rather" entries/isbell-2024/* attempts/isbell-2024-01.yaml | head; date -u
```

```
reproduce_isbell_2024.ipynb code identical
seeds_isbell_2024.ipynb code identical
Counter({'reproduced': 21, 'partially_reproduced': 4, 'not_reproduced': 1}) []
error: attempts/isbell-2024-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 27, column 1
could not find expected ':'
  in "<unicode string>", line 28, column 1
1 error(s)
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

grep: entries/isbell-2024/__pycache__: Is a directory
Wed Dec 30 10:01:15 UTC 2026
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the registry checked out at ` (branch `attempt/isbell-2024`). I follow `docs/protocol.md` (version **`pilot-20`**, read in full) for paper doi:10.1371/journal.pone.0307406 on OPENNEURO:ds005863 snapshot 2.0.0. The job is Author steps 1 to 5, then `python tools/entry.py handover entries/isbell-2024` (step 6), then a concise final report. The full user instructions are in section 6.

**Clock:** the run started at 06:17 UTC and is stopped at 11:17 UTC. At **10:32 UTC** stop analysing and finish. The last clock reading was 10:00:01 UTC.

**Final message must be a concise report with:**
1. The outcome per claim in a table.
2. What was found about the dataset; the assumptions made and questions for the paper's authors; questions asked of a reader (none).
3. Every point where the protocol was unclear, wrong or missing something, numbered, each with what I did.
4. The runtime and anything that failed.

## 2. Key Technical Concepts
- **Pipeline:** BrainVision raw read into memory; mean-mastoid reference; bipolar VEOG/HEOG; Hamming FIR of 16501 taps, 0.1 to 40 Hz; pre-ICA cleaning; extended infomax ICA; ICLabel (mne-icalabel, onnx); 20 ms code shift; epochs -200 to 800 ms; artifact rejection; cluster window means.
- **Main pipeline** (the Methods' version): -6 dB at 0.1/40 Hz, 31 ICA channels at rank 30, eye >= 80% and brain < 5%.
- **Variants:** `filter` (passband edges), `ica29` (no mastoids in the ICA), `code` (both, plus the scripts' component rule), `rule`, `topo` (ICLabel maps from scalp channels only), `code4` (the code's four bad channels).
- **Readings:** a1 (adopted) or a2 frequent tones; b1 (adopted) or b2 artifact channels; S1 (the paper's sample by OSF flags, adopted) or S2; all listed adults for parent education.
- **Seeds:** `zlib.crc32(b"isbell-2024/<claim>")`, plus +1000 to +4000.

## 3. Files and Code Sections
**Created by me in `entries/isbell-2024/`:**
- `oddball.py`: loading, processing, `process_all`, `compare_fits`.
- `fast_infomax.py`: numba port of runica/mne infomax.
- `claims_tests.py`: `table`, `evaluate`, criteria, `outlier`.
- `reproduce_isbell_2024.ipynb`, `seeds_isbell_2024.ipynb`, `README.md`, `entry.yaml`, `requirements.in`, `requirements.lock.txt` (Python 3.13).

**Changed but not created by me: `claims/isbell-2024.yaml`** (22 lines added, nothing else touched). I added the link claim `osf-participants-link` (`kind: link`, `data: with_labels`) and `depends_on: [osf-participants-link]` on `sample-characteristics`, `mmn-amplitude`, `p3b-amplitude` and `dprime-performance`. No statement, expected value or criterion was changed.

**Dev scripts in `$TMPDIR` (/tmp/claude-1001):**
- `build.py` writes both notebooks; run it as `$TMPDIR/v/bin/python $TMPDIR/build.py` from the repo root.
- `concl.py` writes `concl.json` and ALSO rewrites README.md, requirements.in and entry.yaml, and edits build.py. **Do not run it again.**
- `rd.py`/`rd.txt` hold extracted executed outputs. `cache/*.pkl` holds main-pipeline results. `exec_before.ipynb` is a copy of the executed main notebook.

**`executed/isbell-2024/`** (git-ignored): both executed notebooks and the `.clean-run.json` stamp.

**Still to be written: `attempts/isbell-2024-01.yaml`.** Format as in `attempts/fouke-2025-01.yaml`: schema_version 3, id, `datasets` list, paper, date, entry, provenance, inputs, outcomes, findings.

Untracked `.bash_profile`, `.bashrc`, `.gitconfig`, `.idea`, `.mcp.json`, `.profile`, `.ripgreprc`, `.vscode`, `.zprofile` and similar are sandbox placeholders. Leave them alone.

## 4. Errors and fixes
- **First full dev run timed out at 1 h with nothing saved.** Cause: the Python infomax re-estimates kurtosis on nearly every block when signs flip. Fixed with the numba port and per-recording caching.
- **`near()` returned numpy bools,** so `+` acted as OR and gave false "partial" outcomes. Fixed with `int(...)`.
- **The v1.0.0 check matched "visualsearch"** and wrongly said the missing file was there. Fixed to `visualoddball`; the real run says False.
- **mne returns 512 steps whenever it converges,** so that number is uninformative; the port reports true steps.
- **Wrong sentence found after the real run:** "four other bootstrap seeds give .37" (they give .354 to .370). Corrected in the source, together with statements about the `code`/`filter` variants, in 6 markdown cells.
- **OPEN, code cell mismatch:** re-running `concl.py` inserted a duplicate line `r = osf[osf.Exclude_finalsample == 0]` in the cell tagged `finding-practice-trials`. The source notebook has it twice, the executed copy once. It is harmless and unused. Fix: remove one of the two lines in `build.py`, rebuild, and confirm all code cells equal the executed copy.
- **OPEN, entry.yaml:** re-running `concl.py` rewrote it and so must have dropped the `python: "3.13"` line that `lock` had added. Put it back after `license:` by hand (no re-lock needed). `runtime_minutes` could be set to 49 and 38.

## 5. Problem Solving: checks run and results
- **`entry.py lock`:** ok. **`entry.py check`:** 0 errors before the real run; not yet run again after the text edits.
- **`entry.py all` (clean environment, 08:32 to 09:59 UTC):** both notebooks passed, 2944 s and 2259 s.
- After that run the source's markdown was edited, so the executed copies hold the older text in 6 markdown cells and the stamp no longer matches. A re-run (87 min) does not fit before 11:17. This must be disclosed.
- **Fits:** all ICA fits converged (0 failures; 588 of 588 in the seeds notebook). Compiled against mne infomax on 4 recordings: same number of components removed, mean score difference at most 0.011 uV, median absolute difference 0.08 to 0.23 uV.
- **Data checks:** 212 of 212 event tables equal the marker files; 0 duplicate checksums in 357 recordings. Median evoked lag is 0 ms, but the spread is wide, so timing is a group-level check only (11 auditory and 2 visual recordings not established singly).
- **Against the paper's per-participant table** (diagnosis only): MMN r = .963, median |difference| 0.141 uV; P3b r = .956, 0.457 uV; median trial-count difference 0 to 1; accuracies equal for 71 of 74 (others COCOA_059, COCOA_067, SASA_031).

**Outcomes (21 reproduced, 4 partial, 1 not; none seed sensitive).** `[A]` = readings differ, so `assumed: true` (resting on S1 unless noted).

| Claim | Outcome | Measured (main seed; seed range where random) |
|---|---|---|
| osf-participants-link | partial | 86/86 matched; gender 100%, age within 0.5 y 100%, own edu 96.5%, parent edu 97.7%, SES 98.8%; recordings 73/73 and 74/75. Thresholds were written after I had seen the data (say so) |
| sample-characteristics | reproduced | 86, 21.67, 12.64, 4.86 (SD 2.73, 4.25, 2.10); S2 n = 122 gives partial, but the criterion itself fixes S1 |
| one-task-vs-both-tasks | reproduced | p .145, .325, .513, .342; n 24 and 62 |
| mmn-amplitude | reproduced | -2.247 (-2.233 to -2.266), n 73, SD 1.49 |
| mmn-condition-amplitudes [A] | reproduced | 0.699, -1.547 (0.697 to 0.712; -1.535 to -1.555); S2 rare -1.662 gives partial |
| p3b-amplitude | reproduced | 5.92 (5.884 to 5.946), n 74, SD 3.42 |
| p3b-condition-amplitudes | reproduced | 6.126, 12.046 (6.103 to 6.135; 11.993 to 12.059) |
| artifact-free-trial-counts [A: a1] | reproduced | 189.04, 67.89, 148.69, 33.28 (seeds within 0.2); a2 gives 256.8 frequent, partial |
| erp-data-quality | partial | 1.184, 1.561, 0.611, 1.019, 0.705, 1.414; seeds near identical; visual aSME low; variant `code` with single-channel SMEs has all six in tolerance |
| dprime-performance | reproduced | 3.408; all 8 readings 3.408 to 3.668 |
| ses-measures-correlated | reproduced | .385, p .00025, n 86 |
| p3b-parent-education-correlation [A] | reproduced | .250, p .032, n 74 (.246 to .265); S2 .181, p .095, not reproduced; filter .307 (n 73), code .306, p .008 |
| p3b-parent-education-step1 [A] | reproduced | B .210, R2 .062, SE .096, p .032, beta .25 (B .204 to .220); S2 .153, p .095, partial |
| p3b-parent-education-step2 [A] | reproduced | B .249, SE .106, p .022, beta .297, R2 .072 (.241 to .264); S2 .166, p .107, not reproduced |
| p3b-subjective-ses-null | reproduced | B -.177, SE .206, p .392, R2 change .010 (p .324 to .425) |
| mmn-parent-education-null | reproduced | B -.040, SE .041, p .338; Step 2 -.063, .046, p .178; r -.114 |
| mmn-subjective-ses-null | reproduced | B .102, SE .094, p .278, R2 change .017 (p .234 to .278) |
| subjective-ses-erp-zero-order-null | reproduced | r .063 (p .599), .019 (p .875) |
| mmn-p3b-correlation | not reproduced | -.229, p .075, n 61 (-.217 to -.237, p .066 to .093); CI -.45 to .02; no reading significant; variant `code` -.255, p .047 would meet the criterion; the paper's own values give p .045 (n 62) and p .0505 without COCOA_085 |
| mmn-p3b-data-quality-correlation | partial | .345, p .006, n 61 (ICA and bootstrap seeds .345 to .391; bootstrap alone .345 to .370); filter .324, ica29 .309, code .293 are in tolerance |
| ses-data-quality-null | reproduced | r .132, .097, .096, -.030; smallest p .266 |
| age-gender-null [A] | reproduced | .038, -.120, -.221 (p .059), .050; seeds p .059 to .066; S2 age with P3b p .029, partial |
| participant-education-null | reproduced | .004 (p .973), -.147 (p .211) |
| p3b-dprime-null | reproduced | -.020, p .869 |
| ses-dprime-null | reproduced | -.129 (p .274), .042 (p .720) |
| robust-to-dprime-outlier | partial | lowest z -2.105, none below -3.29; stable without the lowest; variant `code` fails this |

Tested claims name notebook `reproduce_isbell_2024.ipynb` and output `claim:<id>`.

**Findings to record** (data findings need `severity`; cells are in `reproduce_isbell_2024.ipynb`; no critical ones):
1. `data_missing`, visual recording of sub-072 (COCOA_085) absent though listed in participants.tsv and used by the paper; versions 1.0.0 and 2.0.0; cell `finding-missing-visual`; minor or major.
2. `format_error`, all 212 oddball BrainVision headers name a DataFile that is not beside them; sub-084's names EP_PILA_TONE_001, not COCOA_098; `finding-header-names`; planned minor (easy to work around).
3. `metadata_error`, `Highest_Adult_Edu` counts siblings/cousins: 7 participants affected, 5 with a raised level, 2 of those 5 in the paper's sample (sub-010, sub-016); `finding-parent-education`.
4. `other`, about data: ages lower than the paper's table by up to 0.42 y (85 of 86); own_edu differs for sub-008, sub-010, sub-115; parent edu for sub-061 (14 vs 8) and sub-124 (16 vs 12), both step-parents; SES for sub-121 (2 vs 5); `finding-questionnaire-values`; minor.
5. `metadata_insufficient`, 10 practice trials unmarked in 86 of 98 visual files (84 with 210 codes, plus the two with lost data); sub-055 has 177 and sub-127 182 task trials after buffer overflows; `finding-practice-trials`; minor. A `metadata_insufficient` or `identifier_missing` finding and `inputs` are REQUIRED by the checker because a claim uses `with_labels`.
6. `metadata_error`/`metadata_insufficient`, no channels.tsv or electrodes.tsv; sidecar says 27 EEG channels, files hold 26 scalp; `finding-channel-description`; minor.
7. `methods_unavailable` (questions for the authors): bin files and AR channel list not deposited, so which frequent tones and which channels; how the visual aSME cluster score was made; how missing/late responses count in d'; which adults count as parents (step-parents were treated unevenly).
8. `code_mismatch`: scripts leave mastoids out of the ICA, also remove eye >= 95%, use brain <= 5% after rounding, and take 0.1/40 Hz as passband edges, unlike the Methods.
9. `paper_inconsistency`: Table 3 beta .87 (should be about .26); d' outlier z < -3.29 does not exist in the paper's own table (minimum -2.18); start date 23 Feb 2023 but 10 of the 86 were recorded 17 to 22 Feb; OSF table excludes 4 for no VEP and 4 for accuracy at or below chance while the Methods say 2 for aSME; impossible negative aSME for SASA_013 (-4.305) and SASA_014 (-2.83); in its table P3b bSME is a median .882 of what its aSMEs imply (MMN .993).

**Deviations to record:** Python for EEGLAB/ERPLAB; compiled infomax with mne's learning rate and annealing; assumed positions of eye and mastoid electrodes for ICLabel; 74 of 75 visual recordings; parent education recoded without siblings/cousins; a1, b1, S1 and the d' reading, each citing its passage; S2 replaces visual inspection with aSME |z| > 3.29 and drops rare accuracy <= 50%; bootstraps on trial scores.

**Input to record:** the OSF table ChildhoodSESAdultERPs_FinalDataset.csv (https://osf.io/43h75/, file https://osf.io/download/xkmzt/ version 1, sha256 474912a73348e3664aadee80930cdb735dc624061dd40a5e417036c903aedc4e), used for IDs and exclusion flags; its measured values only as a diagnosis; also the OSF scripts and data dictionary.

**Points on the protocol for the report** (candidates): whether `with_labels` fits a list of participants, and whether the author may add `depends_on` to the reader's claims; "assumed" when S1 is the paper's own sample; variants against readings when a variant changes an outcome; five ICA seeds need a second notebook and most of the run time; any text fix after a run invalidates the stamp and needs a full re-run; `finding` tags for a paper-side finding; the link criterion necessarily written after seeing the data; claims file's S2 needs visual judgement.

## 6. All user messages
There was one user request (the slow-command and task-tool notes that followed tool results came from the system, as did the dataviz skill text; they ask that slow commands be made faster/parallel without skipping checks or overloading the machine). The request, with constraints kept verbatim:

- "You are the author of a reproduction attempt in the reproduction registry. ... Follow docs/protocol.md exactly; it is the whole method. ... do not read docs/pilot-notes.md or other attempts: part of the point is to test whether the protocol alone is enough."
- "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files of the pinned snapshot (2.0.0, DOI 10.18112/openneuro.ds005863.v2.0.0) anonymously ... reading into memory. ... Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Do not commit or push: the workflow commits your changes."
- "Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/52692239074". Date 2026-12-30."
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently ... Ask a reader only when you believe the claims file misreads the paper."
- "Your final message is a report with: (1) the outcome per claim in a table; (2) what was found about the dataset; the assumptions you made and the questions for the paper's authors, if any; the questions you asked a reader, if any; (3) every point where the protocol was unclear, wrong, or missing something, numbered, each with what you did; (4) the runtime and anything that failed. Be concise."
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole ..."
- "Time: this run started at 06:17 UTC and is stopped at 11:17 UTC ... Check the clock with `date -u` between steps. At 10:32 UTC stop analysing and finish ... record each claim not yet tested as blocked ..., write the record, and run the entry's checks."

Standing constraints from the system: treat user and project details as private in requests to outside services; use they/them for people whose pronouns are not stated; stay in the sandbox; use `$TMPDIR` for temporary files.

Style check still due: the prose rules forbid bold other than the Result openers, and the main notebook's header cell uses bold labels (**Paper.**, **Dataset.** and so on), as do its Summary cell and the README (**Outcome.** and so on). These should be made plain.

## 7. Pending Tasks
1. Remove the duplicated code line, restore `python: "3.13"` in entry.yaml, remove the disallowed bold, rebuild, and confirm code cells equal the executed copy.
2. Write `attempts/isbell-2024-01.yaml`.
3. Run `python3 tools/entry.py check entries/isbell-2024`.
4. Run `python3 tools/entry.py handover entries/isbell-2024` (not yet run; it builds from the executed copies and strips conclusions, so the stale markdown does not reach the verifier's round 1 package).
5. Give the final report. Do not commit or push.

## 8. Current Work
I had corrected conclusion text in the source notebook after the clean run and was confirming that no code changed. The comparison showed one difference in cell 12 (`finding-practice-trials`): `+r = osf[osf.Exclude_finalsample == 0]`, the duplicate described in section 4. The seeds notebook is identical to its executed copy.

## 9. Optional Next Step
Fix the duplicate line in `$TMPDIR/build.py` (without running `concl.py`), restore the `python` line in `entry.yaml`, rebuild and re-compare, then write the attempt record, check, hand over and report. This continues my last stated step: "These are text-only fixes to conclusion cells, so I'll correct the source notebook, confirm no code cell changes, and disclose it." It serves the user's request to "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e07541f5-9e44-4371-a14d-c2735817217f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd 
head -40 attempts/isbell-2024-01.yaml; echo ----; head -45 attempts/fouke-2025-01.yaml; echo ---; cat entries/isbell-2024/entry.yaml; ls tools; grep -c '\*\*' entries/isbell-2024/*.ipynb entries/isbell-2024/README.md; grep -no '\*\*[^*]*\*\*' entries/isbell-2024/*.ipynb entries/isbell-2024/README.md | grep -v 'Result:'
```

```
schema_version: 3
id: isbell-2024-01
datasets:
-
archive: openneuro
id: ds005863
version: 2.0.0
doi: 10.18112/openneuro.ds005863.v2.0.0
relation: primary
paper: doi:10.1371/journal.pone.0307406
date: '2026-12-30'
entry: isbell-2024
provenance:
kind: agent
accountable:
name: CatalystNeuro
agent:
harness: Claude Code
model: claude-opus-5-6
protocol: pilot-20
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
sed -i 's/increase_indent(self,flow,True)/increase_indent(self,flow,False)/' $TMPDIR/rec.py
sed -i 's/runtime_minutes: 45/runtime_minutes: 49/;s/runtime_minutes: 35/runtime_minutes: 38/' entries/isbell-2024/entry.yaml
python3 - <<'E'
import os,re
for p in (os.environ["TMPDIR"]+"/build.py","entries/isbell-2024/README.md"):
    s=open(p).read()
    s,n=re.subn(r"\*\*(Paper\.|Dataset\.|Claims\.|What comes from outside the dataset\.|Processing\.|Readings\.|What rests on a choice\.|How the analysis differs from the paper's\.|What was found about the dataset\.|Outcome\.|Outside the dataset\.|Checks made, with no problem found\.)\*\*",r"\1",s); print(p,n); open(p,"w").write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py
grep -no '\*\*[^*]*\*\*' entries/isbell-2024/*.ipynb entries/isbell-2024/README.md | grep -v 'Result:'
python3 $TMPDIR/rec.py; python3 tools/entry.py check entries/isbell-2024; python3 tools/entry.py -h | head -40
grep -n "stamp\|clean-run\|clean run\|stale" docs/protocol.md tools/entry.py | head -40
grep -nE "—|\brather\b" entries/isbell-2024/*.* attempts/isbell-2024-01.yaml claims/isbell-2024.yaml| cut -c1-200 | head; git diff --stat; date -u
```

```
/tmp/claude-1001/build.py 6
entries/isbell-2024/README.md 3
entries/isbell-2024/reproduce_isbell_2024.ipynb:370:**ct.ADOPTED, **
entries/isbell-2024/reproduce_isbell_2024.ipynb:370:**READ, **
entries/isbell-2024/reproduce_isbell_2024.ipynb:1457:**What rests on a choice.**
entries/isbell-2024/reproduce_isbell_2024.ipynb:1462:**How the analysis differs from the paper's.**
entries/isbell-2024/reproduce_isbell_2024.ipynb:1467:**What was found about the dataset.**
reproduce_isbell_2024.ipynb code identical
seeds_isbell_2024.ipynb code identical
Counter({'reproduced': 21, 'partially_reproduced': 4, 'not_reproduced': 1}) []
0 error(s)
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
[... 49 more lines not kept]
```

**Agent**

Three labels remain in the summary cell; fix those, reread the edited text against the executed copy, check my record's numbers and the protocol's final steps, then hand over.

**Agent calls Bash**

```bash
cd 
grep -n "rests on a choice\|differs from the paper's\.\|found about the dataset" $TMPDIR/build.py $TMPDIR/concl.json $TMPDIR/concl.py | cut -c1-250
grep -n "concl" $TMPDIR/build.py | head
sed -n 480,560p docs/protocol.md
$TMPDIR/v/bin/python - <<'E'
import nbformat,difflib
n="reproduce_isbell_2024.ipynb"
a=nbformat.read("entries/isbell-2024/"+n,4).cells; b=nbformat.read("executed/isbell-2024/"+n,4).cells
for i,(x,y) in enumerate(zip(a,b)):
    if x.source!=y.source: print("CELL",i); print("\n".join(l for l in difflib.unified_diff(y.source.split("\n"),x.source.split("\n"),lineterm="",n=0)))
print(a[-1].source if a[-1].cell_type=="markdown" else a[-2].source)
E
cat entries/isbell-2024/README.md
```

````
/tmp/claude-1001/concl.json:1:{"osf-participants-link": "partially reproduced.** All 86 participants of the paper's final sample are matched one to one. Gender agrees for all, age within half a year for all, and own education, parent education and su
/tmp/claude-1001/concl.py:45:**What rests on a choice.** Seven outcomes differ between readings. Six rest on the paper's own sample, S1. In the wider sample S2, which adds
/tmp/claude-1001/concl.py:49:**How the analysis differs from the paper's.** Python in place of EEGLAB and ERPLAB, with a compiled port of runica and ICLabel's network
/tmp/claude-1001/concl.py:54:**What was found about the dataset.** One visual recording is missing (sub-072). Every BrainVision header read names a file that does not exist under that
3:C=json.load(open(os.environ["TMPDIR"]+"/concl.json")) if os.path.exists(os.environ["TMPDIR"]+"/concl.json") else {}
4. **Summary.** A table of all claims and outcomes, how the analysis differs
   from the paper's, and what was found about the dataset.

### 4. Lock, check and run

```bash
python tools/entry.py lock entries/<name>
python tools/entry.py all  entries/<name>    # check, then run from a clean environment
```

`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
`executed/<name>/` and confirm the conclusions still match the numbers: counts
near a threshold can move when a random split changes.

[... 169 more lines not kept]
````

**Agent calls Bash**

```bash
cd 
$TMPDIR/v/bin/python - <<'E'
import nbformat
b=nbformat.read("executed/isbell-2024/reproduce_isbell_2024.ipynb",4).cells
for i,c in enumerate(b):
    if c.cell_type=="code":
        t="".join(o.get("text","") for o in c.outputs if o.output_type=="stream")
        if t: print("==",i,c.metadata.get("tags")); print(t[:2600])
E
```

```
<persisted-output>
Output too large (45.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e07541f5-9e44-4371-a14d-c2735817217f/tool-results/b8b6d75fb.txt

Preview (first 2KB):
== 1 None
ds005863 2.0.0: 2149 files, 127 participants, 212 oddball recordings
participants.tsv id 7d5df92097c5320f6624f6c744a4759fa3578f48 | OSF table sha256 474912a73348e3664aadee80930cdb735dc624061dd40a5e417036c903aedc4e

== 2 None
212 recordings processed, 42.4 min

== 4 ['sanity']
Recordings by task and project
 task      project
auditory  COCO       95
          SASA       19
visual    COCO       82
          SASA       16

Ranges over recordings
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os,re
p=os.environ["TMPDIR"]+"/concl.json"; s=open(p).read()
s,n=re.subn(r"\*\*(What rests on a choice\.|How the analysis differs from the paper's\.|What was found about the dataset\.)\*\*",r"\1",s); print(n); open(p,"w").write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py; python3 $TMPDIR/rec.py
grep -no '\*\*[^*]*\*\*' entries/isbell-2024/*.ipynb | grep -v 'Result:'
sed -n 560,680p docs/protocol.md
$TMPDIR/v/bin/python - <<'E'
import nbformat,re,yaml
T=""
for n in ("reproduce_isbell_2024.ipynb","seeds_isbell_2024.ipynb"):
    for c in nbformat.read("executed/isbell-2024/"+n,4).cells:
        if c.cell_type=="code":
            for o in c.outputs: T+=o.get("text","")+str(o.get("data",{}).get("text/plain",""))+"\n"
open(__import__("os").environ["TMPDIR"]+"/out.txt","w").write(T)
vals=[(float(x),x) for x in re.findall(r"-?\d*\.?\d+(?:e-?\d+)?",T)]
def ok(x):
    d=len(x.split(".")[1].split("e")[0]) if "." in x else 0
    v=abs(float(x)); return any(abs(abs(a)-v)<=0.5001*10**-d*(10**int(x.split("e")[1]) if "e" in x else 1) for a,_ in vals)
r=yaml.safe_load(open("attempts/isbell-2024-01.yaml"))
for o in r["outcomes"]+r["findings"]:
    t=o.get("notes") or o["statement"]
    bad=[x for x in re.findall(r"(?<![\w-])-?\d*\.\d+(?:e-?\d+)?",t) if not ok(x)]
    if bad: print(o.get("claim") or o["statement"][:50],bad)
E
grep -n -i "asme\|sasa_01[34]" $TMPDIR/out.txt | head -40
```

```
3
reproduce_isbell_2024.ipynb code identical
seeds_isbell_2024.ipynb code identical
Counter({'reproduced': 21, 'partially_reproduced': 4, 'not_reproduced': 1}) []
entries/isbell-2024/reproduce_isbell_2024.ipynb:370:**ct.ADOPTED, **
entries/isbell-2024/reproduce_isbell_2024.ipynb:370:**READ, **
    on the dataset's page. A mismatch between the files and the paper is about
    the data: it is what a user of the dataset needs to know.
  - **the paper** (`about: paper`): the paper, its methods or its published
    code, with nothing wrong in the files. These are on the paper's page.

  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
  `format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
sed -n 285,520p $TMPDIR/out.txt | cut -c1-190
python3 tools/entry.py check entries/isbell-2024 && python3 tools/entry.py handover entries/isbell-2024; ls -la executed/isbell-2024 executed/isbell-2024/handover; git status --short | head -20; date -u
```

**Agent calls Bash**

```bash
cd 
sed -n 521,760p $TMPDIR/out.txt | cut -c1-190; git diff claims/isbell-2024.yaml
```

```
mmn_n_freq  mmn_n_rare  p3b_n_freq  p3b_n_rare
std        14.7         4.6        14.7         4.1
min        93.0        38.0        87.0        23.0
max       196.0        70.0       160.0        40.0
participants with fewer than half the auditory frequent trials: ['sub-114']

reading (a), the cluster channel
                       role bSME MMN bSME P3b aSME aud freq aSME aud rare aSME vis freq aSME vis rare               outcome
adopted (a1 b1 S1)  reading    1.184    1.561         0.611         1.019         0.705         1.414  partially_reproduced
a2                  reading    1.143    1.561         0.528         1.019         0.705         1.414  partially_reproduced
b2                  reading    1.194    1.583         0.608         1.033         0.711         1.435  partially_reproduced
a2 b2               reading    1.154    1.583         0.525         1.033         0.711         1.435  partially_reproduced
S2                  reading    1.174    1.583         0.608          1.01         0.713         1.435  partially_reproduced
S2 b2               reading    1.177    1.598         0.606         1.015         0.717         1.448  partially_reproduced
all listed adults   reading    1.184    1.561         0.611         1.019         0.705         1.414  partially_reproduced
code4               variant    1.184    1.561          0.61         1.019         0.705         1.414  partially_reproduced
filter              variant    1.191    1.693         0.616         1.025         0.761         1.538  partially_reproduced
ica29               variant    1.183    1.533         0.613         1.017         0.692         1.388  partially_reproduced
code                variant     1.18    1.701         0.613         1.014         0.778         1.536  partially_reproduced
rule                variant    1.183    1.561          0.61         1.019         0.705         1.414  partially_reproduced
[... 254 more lines not kept]
```

```
S2                  reading  0.506    0.0  73.0  partially_reproduced
S2 b2               reading  0.467    0.0  73.0  partially_reproduced
all listed adults   reading  0.395  0.002  61.0  partially_reproduced
code4               variant    0.4  0.001  61.0  partially_reproduced
filter              variant  0.365  0.004  60.0  partially_reproduced
ica29               variant  0.372  0.003  61.0  partially_reproduced
code                variant  0.333  0.009  61.0            reproduced
rule                variant  0.393  0.002  61.0  partially_reproduced
topo                variant  0.343  0.007  61.0  partially_reproduced

bootstrap seeds: [(0.345, 'partially_reproduced'), (0.367, 'partially_reproduced'), (0.37, 'partially_reproduced'), (0.367, 'partially_reproduced'), (0.354, 'partially_reproduced')]

                       role r edu MMN      p r ses MMN     p  r edu P3b    p   r ses P3b   p        outcome
adopted (a1 b1 S1)  reading     0.132  0.266     0.097  0.415     0.096  0.414     -0.03  0.798  reproduced
a2                  reading      0.12  0.313      0.08  0.502     0.096  0.414     -0.03  0.798  reproduced
b2                  reading     0.162  0.171     0.087  0.464     0.063  0.591    -0.038  0.748  reproduced
a2 b2               reading     0.151  0.203     0.073  0.538     0.063  0.591    -0.038  0.748  reproduced
S2                  reading     0.082  0.402     0.079  0.418     0.126  0.246       0.0  0.998  reproduced
S2 b2               reading      0.13  0.182      0.08   0.41     0.084  0.441     0.014  0.897  reproduced
all listed adults   reading     0.134  0.257     0.097  0.415     0.078  0.508     -0.03  0.798  reproduced
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
ls -la scripts | head -3
grep -nE "^(adopted|b2 |topo|all listed)" $TMPDIR/out.txt | awk '{print $1,$2,$3,$NF}' | sed -n 1,32p
python3 - <<'E'
import os,json
T=os.environ["TMPDIR"]
p=T+"/rec.py"; s=open(p).read()
a='The variants filter, ica29 and code give .32, .31 and .29, within tolerance.'
assert a in s
s=s.replace(a,'The variants filter, ica29, code and topo give .32, .31, .29 and .29, within tolerance.')
i=s.index('add("mmn-p3b-data-quality-correlation"'); j=s.index("\n",i)
line=s[i:j]; new=line.replace("[V74,*EEG]",'[V74,EEG[0],EEG[1].replace("the outcome is the same","r is .29, within tolerance, so this outcome depends on it"),EEG[2]]'); assert new!=line
s=s[:i]+new+s[j:]; open(p,"w").write(s)
p=T+"/concl.json"; d=json.load(open(p)); k="mmn-p3b-data-quality-correlation"
b="The three processing variants (filter, ica29, code) give .29 to .32"; assert b in d[k]
d[k]=d[k].replace(b,"Four of the six processing variants (filter, ica29, code, topo) give .29 to .32"); json.dump(d,open(p,"w"))
E
$TMPDIR/v/bin/python $TMPDIR/build.py; python3 $TMPDIR/rec.py
grep -c "code, topo" entries/isbell-2024/reproduce_isbell_2024.ipynb
python3 tools/entry.py check entries/isbell-2024 && python3 tools/entry.py handover entries/isbell-2024
grep -n "assumed for ICLabel\|topo" entries/isbell-2024/reproduce_isbell_2024.ipynb | cut -c1-260
grep -n "p3b-data-quality-corr" -A22 attempts/isbell-2024-01.yaml; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 30 06:14 scripts
118:adopted (a1 b1 61
120:b2 73 74 61
129:topo 73 74 61
192:adopted (a1 b1 reproduced
194:b2 reading -2.18 reproduced
198:all listed adults reproduced
204:topo variant -2.237 reproduced
208:adopted: n = 2.0e-20
212:adopted (a1 b1 reproduced
214:b2 reading 0.701 reproduced
218:all listed adults reproduced
224:topo variant 0.694 reproduced
230:adopted (a1 b1 reproduced
232:b2 reading 5.99 reproduced
236:all listed adults reproduced
242:topo variant 5.844 reproduced
246:adopted: n = 7.4e-24
250:adopted (a1 b1 reproduced
252:b2 reading 6.076 reproduced
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ["TMPDIR"]+"/rec.py"; s=open(p).read()
a='so this outcome depends on it"),EEG[2]]'; assert s.count(a)==1
s=s.replace(a,'so this outcome rests on the assumed positions"),EEG[2]],assumed=True'); open(p,"w").write(s)
E
python3 $TMPDIR/rec.py && python3 tools/entry.py check entries/isbell-2024
grep -c "assumed: true" attempts/isbell-2024-01.yaml; git diff --stat; ls entries/isbell-2024; date -u
```

```
reproduce_isbell_2024.ipynb code identical
seeds_isbell_2024.ipynb code identical
Counter({'reproduced': 21, 'partially_reproduced': 4, 'not_reproduced': 1}) []
0 error(s)
7
 claims/isbell-2024.yaml | 22 ++++++++++++++++++++++
 1 file changed, 22 insertions(+)
README.md
__pycache__
claims_tests.py
entry.yaml
fast_infomax.py
oddball.py
reproduce_isbell_2024.ipynb
requirements.in
requirements.lock.txt
seeds_isbell_2024.ipynb
Wed Dec 30 10:04:42 UTC 2026
```

**Agent**

# Reproduction attempt isbell-2024-01: report

I tested all 26 claims: 21 are reproduced, 4 partially reproduced, 1 not reproduced and none blocked. The attempt record is written, `entry.py check` gives 0 errors, and the handover package is built. Nothing was committed or pushed.

**I edited conclusion text after the clean run.** The code cells are identical to the executed copies. The header, six conclusions and the summary differ in the main notebook, so the run stamp no longer matches. A re-run takes about 87 minutes, which does not fit before 11:17.

## 1. Outcomes

(A) marks an outcome recorded as resting on an assumption. No outcome changes over the five seeds.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| osf-participants-link (added by me) | partial | 86 of 86 matched; 1 of 75 visual recordings missing |
| sample-characteristics | reproduced | n 86; 21.67, 12.64, 4.86 (21.84, 12.52, 4.89) |
| one-task-vs-both-tasks | reproduced | all p ≥ .145 |
| mmn-amplitude | reproduced | -2.25 uV (-2.18) |
| mmn-condition-amplitudes (A) | reproduced | 0.70, -1.55 uV |
| p3b-amplitude | reproduced | 5.92 uV (5.94) |
| p3b-condition-amplitudes | reproduced | 6.13, 12.05 uV |
| artifact-free-trial-counts (A) | reproduced | 189.0, 67.9, 148.7, 33.3 |
| erp-data-quality | partial | 4 of 6 within tolerance; visual aSME 0.71, 1.41 (0.87, 1.75) |
| dprime-performance | reproduced | 3.41 (3.42) |
| ses-measures-correlated | reproduced | r .385, p < .001 |
| p3b-parent-education-correlation (A) | reproduced | r .25, p .032 (.26) |
| p3b-parent-education-step1 (A) | reproduced | B 0.21, p .032 |
| p3b-parent-education-step2 (A) | reproduced | B 0.25, p .022 |
| p3b-subjective-ses-null | reproduced | p .39 |
| mmn-parent-education-null | reproduced | p .34, .18 |
| mmn-subjective-ses-null | reproduced | p .28 |
| subjective-ses-erp-zero-order-null | reproduced | r .06, .02 |
| mmn-p3b-correlation | **not reproduced** | r -.229, p .075, n 61 (-.26) |
| mmn-p3b-data-quality-correlation (A) | partial | r .345, p .006 (.31 ± .031) |
| ses-data-quality-null | reproduced | smallest p .27 |
| age-gender-null (A) | reproduced | smallest p .059 |
| participant-education-null | reproduced | p .97, .21 |
| p3b-dprime-null | reproduced | r -.02 |
| ses-dprime-null | reproduced | p .27, .72 |
| robust-to-dprime-outlier | partial | results stable, but no z is below -3.29 (lowest -2.11) |

- **The main finding depends on the sample.** Parent education relates to the P3b in the paper's own sample. Among everyone in the dataset who passes the stated rules (n = 86), r is .18 and p is .095.
- **The one failure is at the threshold.** The paper's own amplitudes give p = .045, or .0505 without the participant whose recording is missing. With the processing choices in the paper's scripts, I get r = -.255 and p = .047, which would meet the criterion.

## 2. Dataset, assumptions and questions

**Found in the dataset** (no critical problems)
- **Major:** `Highest_Adult_Edu` counts siblings, which raises the level for 5 participants, 2 of them in the paper's sample.
- **Minor:**
  - The visual recording of sub-072 is missing.
  - All 212 oddball headers name a data file that is not there.
  - 86 of 98 visual recordings start with 10 unmarked practice trials, and two others lost task trials.
  - There is no channel or electrode file.
  - Nothing says which participants or recordings the paper used.
  - Ages and a few questionnaire answers differ from the paper's table.

**Found in the paper**
- Table 3 prints a beta of .87 that should be about .26.
- The d' outlier it reports is not in its own table.
- The exclusion counts and the start date do not agree with its OSF table.
- Two aSME values in that table are negative, which is impossible.
- The scripts differ from the Methods in the filter edges and the ICA.

**Assumptions**
- The sample is the paper's own, taken from its OSF exclusion flags.
- Only frequent tones that do not follow a rare one are averaged.
- Artifacts are checked on all 26 scalp channels.
- Eye and mastoid electrode positions are assumed for ICLabel. This decides `mmn-p3b-data-quality-correlation`: with scalp channels only, r is .294, which is within tolerance.
- For d', missing responses count as errors.

**Questions for the authors**
1. Which frequent tones does the undeposited bin file select?
2. How were the visual cluster aSME values scored?

I asked a reader no questions.

## 3. Where the protocol was unclear or lacking

1. **Link claim for a participant list.** It is unclear whether `with_labels` covers an outside list of participants. I treated it as such and added a link claim.
2. **Editing the claims file.** It is unclear whether an author may add `depends_on` to existing claims. I added it to four; no statement, expected value or criterion changed.
3. **Link criterion.** It can only be written after seeing the data. I disclosed this as a deviation.
4. **`assumed` for the paper's own sample.** It is unclear whether using that sample counts as an assumption. I marked it where the wider sample changes the outcome, except for `sample-characteristics`, whose criterion fixes the sample.
5. **Processing variants.** The protocol does not say what to do when a variant, as opposed to a listed reading, changes an outcome. I kept the Methods' version and reported the variants.
6. **Assumptions no reading covers.** Electrode positions are an example. I marked `assumed` where they change the outcome.
7. **Five seeds with ICA.** This nearly doubles the run time. I put four seeds in a second notebook.
8. **Text edits invalidate the run stamp.** The protocol asks for conclusions to be checked after the run, but any correction then needs a full re-run. I edited the text and disclosed it.
9. **Visual judgement.** The wider sample needs someone to look for a visible evoked potential. I used the aSME outlier rule and the accuracy rule instead.

## 4. Runtime and failures

- **Clean run:** both notebooks passed, in 49 and 38 minutes. All ICA fits converged.
- **First development run:** it timed out after an hour with nothing saved, because the Python ICA was slow. I replaced it with a compiled version and checked that against the original on four recordings.
- **Errors fixed along the way:** a tolerance check gave false partial outcomes, and a file check wrongly reported the missing recording as present in version 1.0.0. Both were fixed before the clean run.
- **Timing check:** 11 auditory and 2 visual recordings had evoked responses too weak to confirm event timing one by one, so timing is confirmed only at group level.

## End of run

67 turns, 206 minutes, $11.57 at API prices, result: success.
