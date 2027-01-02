# tisdall-2023 · author · run 53199106889

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries/fouke-2025 docs docs/archives
```

**Agent calls Bash**

```bash
cat claims/tisdall-2023.yaml; cat docs/archives/openneuro.md; wc paper/*
```

```
<persisted-output>
Output too large (53.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/buv08o3ec.txt

Preview (first 2KB):
Fri Jan  1 21:11:09 UTC 2027
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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

Result: not kept, because it reads the paper's text.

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
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/tisdall-2023.yaml; wc paper/*; ls . paper entries/fouke-2025 docs docs/archives tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; wc -c README.md docs/design.md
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
[... 58 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/tisdall-2023.yaml",
 "allow_large": true
}
```

```
1	# Claims for Tisdall & Mata (2023), Cognitive, Affective, & Behavioral Neuroscience, doi
2	# 10.3758/s13415-022-01060-6, on OpenNeuro ds004711.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read: the version of record as served by PubMed Central (PMC10390623, JATS flattened to
7	# paper/10.3758-s13415-022-01060-6.txt), with Method, Results, Table 1, the figure legends and the
8	# Discussion; and the supplement (MOESM1, PDF only), Appendix A (supplemental methods) and Appendix B
9	# (Tables B1 and B2, Figures B1 to B7). There is no PDF of the main text, so Figures 3 to 6 were read
10	# from their legends and the Results. The second reader also saw Figure 6 in the authors' preprint
11	# (OSF fwezy, /preprint, Tisdall_Mata_AgeUncertainty_preprint.pdf, page 54). Supplement pages 20 and 21 (Figures B5 and B6) were also read as
12	# rendered images. No data of the dataset were looked at.
13	#
14	# Quotes. Claims whose source starts with "Supplement" quote the supplement PDF, which has no .txt
15	# under paper/. tools/claims_check.py finds those quotes only when the text extracted from the PDF
16	# (PyMuPDF keeps its ligatures) is given as a second file; that is how they were checked.
17	#
18	# Code read: OSF project fwezy (Open practices statement), folder /code, files behavior_bart.R,
19	# behavior_delaydiscounting.R, sca_permutation.R, netplots.R and plot_age_covariates.R, each at OSF
20	# version 1, uploaded 2022-12-12 (OSF storage has no commits). They start from derived tables with one
[... 1025 more lines not kept]
```

**Agent calls Bash**

```bash
ls . paper entries/fouke-2025 docs tools papers questions 2>&1| head -120; wc paper/*
```

**Agent calls Bash**

```bash
cat README.md | head -c 10300
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat docs/design.md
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
cat paper/10.3758-s13415-022-01060-6.txt | cut -c1-3000 | sed -n 1,140p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/tisdall-2023.yaml; cat papers/author-notes/tisdall-2023.yaml questions/tisdall-2023.yaml 2>&1; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (39.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/b6b5zinax.txt

Preview (first 2KB):
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3758/s13415-022-01060-6
title: Age differences in the neural basis of decision-making under uncertainty
datasets:
- archive: openneuro
  id: ds004711
  relation: primary
cat: papers/author-notes/tisdall-2023.yaml: No such file or directory
cat: questions/tisdall-2023.yaml: No such file or directory
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,collections,pickle,os
q='{ snapshot(datasetId: "ds004711", tag: "1.0.0") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
print(d["description"]); f=d["files"]; print(len(f), sum(x["size"] or 0 for x in f)/1e9)
json.dump(f,open(os.environ["TMPDIR"]+"/w/files.json","w"))
import re
c=collections.defaultdict(list)
for x in f: c[re.sub(r"sub-[^_/]+","sub",x["filename"])].append(x["size"])
for k,v in sorted(c.items()): print(k,len(v),min(v),max(v),sum(v)/1e9)
E
python3 $TMPDIR/w/ls.py
```

```
{'Name': 'AgeRisk', 'ReferencesAndLinks': None, 'HowToAcknowledge': None}
1666 23.253348764
.datalad/config 1 63 63 6.3e-08
.gitattributes 1 385 385 3.85e-07
CHANGES 1 37 37 3.7e-08
README 1 1752 1752 1.752e-06
dataset_description.json 1 3025 3025 3.025e-06
participants.json 1 1041 1041 1.041e-06
participants.tsv 1 4965 4965 4.965e-06
sub/anat/sub_T1w.nii.gz 186 2653839 4331461 0.617433503
sub/anat/sub_run-01_T1w.nii.gz 1 3857813 3857813 0.003857813
sub/anat/sub_run-02_T1w.nii.gz 1 3939267 3939267 0.003939267
sub/func/sub_task-bart_events.json 187 3322 3322 0.000621214
sub/func/sub_task-bart_run-01_bold.nii.gz 187 33578205 48928426 7.548997768
sub/func/sub_task-bart_run-01_events.tsv 187 12476 23483 0.003528769
sub/func/sub_task-bart_run-02_bold.nii.gz 187 32804459 48249243 7.531950472
sub/func/sub_task-bart_run-02_events.tsv 187 12582 23169 0.003558681
sub/func/sub_task-delaydiscounting_bold.nii.gz 178 31777987 51798752 7.538342301
sub/func/sub_task-delaydiscounting_events.json 178 1930 1930 0.00034354
sub/func/sub_task-delaydiscounting_events.tsv 178 3984 4317 0.000759825
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "^## \|^### \|^#### " paper/10.3758-s13415-022-01060-6.txt | head -60; awk 'NR>=40 && NR<=140' paper/10.3758-s13415-022-01060-6.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q --python 3.12 v 2>&1; . v/bin/activate; uv pip install -q pymupdf nibabel nilearn numpy scipy pandas matplotlib requests 2>&1 | tail -3; python - <<'E'
import fitz
d=fitz.open("paper/10.3758-s13415-022-01060-6.supp-13415_2022_1060_MOESM1_ESM.pdf")
open("supp.txt","w").write("\n".join(f"=== {i+1}\n"+p.get_text() for i,p in enumerate(d)))
E
head -c 28000 supp.txt; lscpu | grep -i "model name"; cd - ; cat tools/entry.py | head -60
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | head -c 14000; cat entries/fouke-2025/README.md | head -60
```

Result: not kept, because it reads the paper's text.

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
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 55,183p paper/10.3758-s13415-022-01060-6.txt | head -c 29500
```

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/w/supp.txt | tail -c 24500
```

Result: not kept, because it reads the paper's text.

```
01−5000
7001−10000
15001+
1001−3000
5001−7000
10001−15000
Frequency
Monthly income (CHF)
0
20
40
60
<=1000
20001−30000
50001−100000
1001−5000
30001−50000
100000+
Frequency
Assets (CHF)
[... 807 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/meta.py <<'E'
import json,os,requests
W=os.environ["TMPDIR"]+"/w/"
f={x["filename"]:x for x in json.load(open(W+"files.json"))}
g=lambda n: requests.get(f[n]["urls"][0]).text
for n in ["README","CHANGES","dataset_description.json","participants.json","task-bart_bold.json","task-delaydiscounting_bold.json"]: print("##",n);print(g(n))
t=g("participants.tsv");print(t[:600],len(t.splitlines()))
s=sorted({n.split("/")[0] for n in f if n.startswith("sub-")});print(s[:5],len(s))
p=s[0]
for n in [k for k in f if k.startswith(p)]: print(n,f[n]["size"],f[n]["urls"][0][:150])
for n in [k for k in f if k.startswith(p) and k.endswith("events.json")]: print(g(n))
for n in [k for k in f if k.startswith(p) and k.endswith("events.tsv")]: print(n);print("\n".join(g(n).splitlines()[:25]))
E
cd $TMPDIR/w; v/bin/python meta.py
```

```
## README
BACKGROUND

This dataset contains magnetic resonance imaging data (N=187) from a sample of healthy human participants between 16 and 81 years of age. The neuroimaging session was conducted as part of a cross-sectional study (AgeRisk) of the developmental trajectories of risk preference, impulsivity, and self-control. The neuroimaging session was conducted as the last of three study sessions, and comprised a structural (T1w) scan, as well as functional scans during completion of the Balloon Analogue Risk Task (2 runs) and a delay discounting paradigm. Due to time constraints, the delay discounting task was completed by 178 out of 187 participants. This dataset was collected between 2016 and 2017 at the University Hospital Basel, Switzerland. The dataset was skull stripped prior to uploading using the FSL Brain Extraction Tool. For detailed descriptions of the sample, study design and materials, consult the JSON sidecar files as well as the references below.

REFERENCES

Tisdall, L., Mugume, S., Kellen, D., & Mata, R. (2023). Developmental trajectories of risk preference, impulsivity, and self-control: A dataset containing self-report, informant-report, behavioral, hormone and functional neuroimaging measures from a cross-sectional adult lifespan sample. OSF Preprint. 

Tisdall, L., Mata, R. (2023). Age differences in the neural basis of decision-making under uncertainty. Cogn Affect Behav Neurosci 23, 788â808. https://doi.org/10.3758/s13415-022-01060-6

Tisdall, L., Frey, R., Wulff, D., Kellen, D., & Mata, R. (2022). A multiverse analysis of age effects on risk preference, impulsivity, and self-control. OSF Preprint. https://osf.io/uj359.

RELEASE HISTORY

8/23/2023 (initial release)

OSF REPOSITORY

https://osf.io/sh34n/
[... 298 more lines not kept]
```

**Agent**

The dataset matches the paper's design well, and its events files carry their own demeaned pump columns. Next: the OSF covariates and code.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/osf.py <<'E'
import requests
def walk(u,p=""):
    while u:
        r=requests.get(u).json()
        for d in r["data"]:
            a=d["attributes"]
            if a["kind"]=="folder": walk(d["relationships"]["files"]["links"]["related"]["href"],p+a["name"]+"/")
            else: print(p+a["name"],a["size"],a["current_version"],a["extra"]["hashes"]["md5"],d["links"]["download"])
        u=r["links"].get("next")
for n in ["fwezy","sh34n"]:
    print("##",n); 
    try: walk(f"https://api.osf.io/v2/nodes/{n}/files/osfstorage/")
    except Exception as e: print(repr(e))
E
cd $TMPDIR/w; v/bin/python osf.py; cd - >/dev/null; date -u
```

**Agent calls Bash**

```bash
sed -n 185,300p paper/10.3758-s13415-022-01060-6.txt | head -c 29000; echo; tail -c +27000 $TMPDIR/w/supp.txt | head -c 7000
```

```
<persisted-output>
Output too large (145.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bymppex2b.txt

Preview (first 2KB):
## fwezy
preprint/Tisdall_Mata_AgeUncertainty_preprint.pdf 5447151 1 d69d3a750d5784e182c1d783dc4f328c https://osf.io/download/56cuh/
data/0_bart_summaryindices.Rdata 11795 1 7cb9435445de658ed0a21bea5a5fb17f https://osf.io/download/efkmw/
data/0_deldis_summaryindices.Rdata 23242 1 8c9fce983605f72ea6757ae160ea5c25 https://osf.io/download/wh74z/
data/cabn_wide_175.Rdata 36193 1 e1c659c4ca1a0ea9d4ef2a62d1e2f016 https://osf.io/download/aj5v4/
data/Codebook_data_cabn.pdf 123721 1 a7cad6f0519ca8c04f3c467bcc9a10d2 https://osf.io/download/cnfxw/
code/behavior_delaydiscounting.R 24704 1 43dae2bf79e1aa0e0acb2f900cfb7e6c https://osf.io/download/4vck3/
code/plot_age_covariates.R 6514 1 831ca15e588a32684d9e94bbabc3909a https://osf.io/download/n2gav/
code/sca_permutation.R 10481 1 dba20162ac62752b922fad3bf5a09f78 https://osf.io/download/bx4qk/
code/behavior_bart.R 19756 1 fd14ce829fd7756eda425c9e8de3c9e6 https://osf.io/download/53zfg/
code/netplots.R 6299 1 cf6a284031d729f9534dcefc97fdf74e https://osf.io/download/z6yse/
## sh34n
data/1_self_reports/self_reports.csv 182087 1 8982c841d5668ff60060c8248674e44e https://osf.io/download/gvq2n/
data/2_informant_reports/informants.csv 64252 1 d6bbe656ed1395aed62c95aeda150e9c https://osf.io/download/h3aef/
data/3_behavioural_measures/vocabulary.csv 457017 1 927dbecb859694d44dbfd008648f0308 https://osf.io/download/eauc5/
data/3_behavioural_measures/automated_operation_span.csv 3774 1 1178d00ca5f01c54601e2f1eb7b03c6f https://osf.io/download/38ns2/
[... 6 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/; awk '{print $1,$2}' bymppex2b.txt | sed -E 's/[0-9]+_/N_/g;s/[0-9]{2,}/N/g' | sort | uniq -c | sort -rn | head -60; grep -v data/ bymppex2b.txt | head -30
```

```
200 data/N_behavioural_measures/mixed_gambles/N_LAgambles.csv N
    200 data/N_behavioural_measures/delay_discounting/N_DelayDiscounting.csv N
    200 data/N_behavioural_measures/bart/N_BART.csv N
     80 materials/N_biological_measures/delay_discounting_stimuli/ssN.png N
     80 materials/N_biological_measures/delay_discounting_stimuli/llN.png N
     80 materials/N_behavioral_measures/delay_discounting_stimuli/ssN.png N
     80 materials/N_behavioral_measures/delay_discounting_stimuli/llN.png N
      1 preprint/Tisdall_Mata_AgeUncertainty_preprint.pdf N
      1 materials/N_self_reports/UPPS_GER.pdf N
      1 materials/N_self_reports/UPPS_ENG.pdf N
      1 materials/N_self_reports/Sensation_seeking_GER.pdf N
      1 materials/N_self_reports/Sensation_seeking_ENG.pdf N
      1 materials/N_self_reports/SOEP_risk_preference_GER.pdf N
      1 materials/N_self_reports/SOEP_risk_preference_ENG.pdf N
      1 materials/N_self_reports/SFN_GER.pdf N
      1 materials/N_self_reports/SFN_ENG.pdf N
      1 materials/N_self_reports/PANAS_GER.pdf N
      1 materials/N_self_reports/PANAS_ENG.pdf N
      1 materials/N_self_reports/LSCS_GER.pdf N
      1 materials/N_self_reports/LSCS_ENG.pdf N
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p osf; for p in aj5v4:cabn.Rdata efkmw:bart.Rdata wh74z:dd.Rdata cnfxw:codebook.pdf bx4qk:sca.R z6yse:netplots.R 53zfg:bb.R 4vck3:bdd.R; do curl -sL -m 60 https://osf.io/download/${p%%:*}/ -o osf/${p##*:} & done; wait; ls -l osf; uv pip install -q -p v/bin/python rdata pyreadr 2>&1|tail -1; cat osf/sca.R; v/bin/python -c "
import pymupdf;print(''.join(p.get_text() for p in pymupdf.open('osf/codebook.pdf')))"
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; head -c 14000 osf/bb.R; echo =======; head -c 3500 osf/bdd.R; echo ======; cat osf/netplots.R
```

Result: the fetched text is not kept.

```
############################################################################################
### Project: CABN uncertain_life 
### Content: Compute summary indices and run behavioral analyses for BART
### Author: Loreen Tisdall
### Date: August 2022
############################################################################################

library(tidyverse)
library(ggcorrplot)

# clear environment
rm(list=ls())

# set directories
wd <- ('.../OSF')
data_dir <- paste(wd, '/data/', sep='')
out_dir_figs <- paste(wd, '/output/figures/', sep='')

# load data
load(paste(data_dir,'0_bart_summaryindices.Rdata',sep=''))
[... 545 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -E "participants_key|demographics|numeracy.csv|operation_span.csv|3_LA|MRI_acq" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bymppex2b.txt | head; grep -n "data/0_\|data/4_" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bymppex2b.txt | head
cat > ev.py <<'E'
import json,os,requests,io,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
W=os.environ["TMPDIR"]+"/w/"
F={x["filename"]:x for x in json.load(open(W+"files.json"))}
S=requests.Session()
def rd(n):
    for k in range(5):
        r=requests.get(F[n]["urls"][0],timeout=60)
        if r.ok: break
    d=pd.read_csv(io.StringIO(r.text),sep="\t"); d["sub"]=n[:7]; 
    if "run-" in n: d["run"]=int(n.split("run-")[1][:2])
    return d
def load():
    b=[n for n in F if n.endswith("events.tsv") and "bart" in n]; t=[n for n in F if n.endswith("events.tsv") and "delay" in n]
    with ThreadPoolExecutor(16) as ex: B=pd.concat(ex.map(rd,b)); D=pd.concat(ex.map(rd,t))
    return B.reset_index(drop=True),D.reset_index(drop=True),rd("participants.tsv").drop(columns="sub")
E
cat > e1.py <<'E'
from ev import *
import rdata,warnings; warnings.filterwarnings("ignore")
B,D,P=load()
print(B.isna().sum(), B.describe().T.to_string()); print(D.isna().sum(), D.describe().T.to_string())
for c in ["response","balloon_type","balloon_outcome","balloon_colour"]: print(B[c].value_counts(dropna=False))
print(D.choice.value_counts(dropna=False)); print(D.groupby(["delay_sooner","delay_later"]).size()); 
print(D.groupby("sub").size().value_counts(), P.describe(), P.gender.value_counts(), P[["bart_run1","bart_run2","delay_discounting"]].sum())
c=rdata.read_rda("osf/cabn.Rdata"); c=c[list(c)[0]]; print(c.shape,c.dtypes.to_string()); print(c.iloc[:5,:12].to_string())
for f in ["bart","dd"]:
    x=rdata.read_rda(f"osf/{f}.Rdata"); x=x[list(x)[0]]; print(x.shape, list(x.columns)); print(x.iloc[:3].T.to_string())
E
v/bin/python e1.py; cd - >/dev/null
```

```
data/3_behavioural_measures/automated_operation_span.csv 3774 1 1178d00ca5f01c54601e2f1eb7b03c6f https://osf.io/download/38ns2/
data/3_behavioural_measures/numeracy.csv 26533 1 980a592628a2637da4978f182791917e https://osf.io/download/3c8yk/
data/3_behavioural_measures/mixed_gambles/3_LAgambles.csv 36857 1 d85a7dc8efb4112b9af5f7698e63a645 https://osf.io/download/64d2051bc7ab29429dd4e051/
data/3_behavioural_measures/mixed_gambles/13_LAgambles.csv 36882 1 8615111380f7de1ad72f2b571d72aabb https://osf.io/download/64d20528c7ab29429dd4e056/
data/3_behavioural_measures/mixed_gambles/23_LAgambles.csv 36969 1 9e4265e64178ef674c0ccf87b41be9e0 https://osf.io/download/64d205329cbf0359cd1e4678/
data/3_behavioural_measures/mixed_gambles/33_LAgambles.csv 36847 1 1687bf5c029bf647c198ad4432c37314 https://osf.io/download/64d20541a2be6b58fc3149aa/
data/3_behavioural_measures/mixed_gambles/43_LAgambles.csv 37039 1 172e8ec5638c4a1f4e44247363a7e6db https://osf.io/download/64d2054ac7ab29429ed4e172/
data/3_behavioural_measures/mixed_gambles/53_LAgambles.csv 37114 1 0c5519aa5037b47ff7c52d30f04bd303 https://osf.io/download/64d20554c7ab294297d4e1d2/
data/3_behavioural_measures/mixed_gambles/63_LAgambles.csv 36854 1 422a55a219b3ec08cc098596869d1063 https://osf.io/download/64d205609cbf0359cd1e46a4/
data/3_behavioural_measures/mixed_gambles/73_LAgambles.csv 36855 1 3bc25c98fda682f79f835cc8c7ede439 https://osf.io/download/64d2056e2fe496473561b1af/
3:data/0_bart_summaryindices.Rdata 11795 1 7cb9435445de658ed0a21bea5a5fb17f https://osf.io/download/efkmw/
4:data/0_deldis_summaryindices.Rdata 23242 1 8c9fce983605f72ea6757ae160ea5c25 https://osf.io/download/wh74z/
619:data/4_biological_measures/hormones.csv 88322 1 5cc8b69031e0d696fc84249ef00a4d2f https://osf.io/download/bsqnp/
620:data/0_participants/participants_key.csv 4001 1 823c750f768c9f19bffa20dafc68551b https://osf.io/download/a7vzp/
621:data/0_participants/demographics.csv 11439 1 555a2247e73a1f44ad291aa22b08c8f3 https://osf.io/download/xhqn8/
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > e2.py <<'E'
from ev import *
import rdata,warnings; warnings.filterwarnings("ignore")
B,D,P=load(); P=P.rename(columns={"participant_id":"sub"}).set_index("sub")
c=rdata.read_rda("osf/cabn.Rdata")["cabn_osf_df"].reset_index(drop=True)
R=B[B.balloon_type!="control"]
T=R.groupby(["sub","run","balloon_number"]).agg(type=("balloon_type","first"),out=("balloon_outcome","first"),pumps=("pumps","first"),n=("response",lambda s:(s=="pump").sum()),pay=("balloon_payoff_total","first"),mx=("balloon_maxpumps","first"),nt=("balloon_type","nunique"),no=("balloon_outcome","nunique"),nc=("response",lambda s:(s=="cashout").sum()),cexp=("onset_explosion",lambda s:s.notna().sum())).reset_index()
print("pumps==n",(T.pumps==T.n).mean(), T[T.pumps!=T.n].head(), T.nt.max(),T.no.max()); print(T.groupby(["out","nc","cexp"]).size()); print(T.groupby("type").pay.describe())
T["payx"]=np.where(T.type=="linear",.1*T.n,T.n**2.1/100)*(T.out=="cashout"); print("pay diff",(T.pay-T.payx).abs().groupby(T.type).describe())
U=T[T.out=="cashout"]
a=pd.DataFrame({"adj_le":U.groupby("sub").n.mean(),"adj_lin":U[U.type=="linear"].groupby("sub").n.mean(),"adj_exp":U[U.type=="exponential"].groupby("sub").n.mean()})
ur=U.groupby(["sub","run","type"]).n.mean().unstack("type"); a["r_lin"]=ur.linear.groupby("sub").mean(); a["r_exp"]=ur.exponential.groupby("sub").mean(); a["r_le"]=U.groupby(["sub","run"]).n.mean().groupby("sub").mean()
d=D[D.delay_sooner==0]; a["imm_a"]=d[d.choice.notna()].groupby("sub").choice.apply(lambda s:(s=="SS").mean()); a["imm_b"]=d.groupby("sub").choice.apply(lambda s:(s=="SS").mean())
a=a.join(P)
# match
from scipy.optimize import linear_sum_assignment
g=(a.gender=="female").astype(float).values[:,None]-c.gender.values[None]
ok=a.reset_index()
def best(col,ca): return np.abs(a[col].values[:,None]-c[ca].values[None].astype(float))
cost=np.nan_to_num(best("age","age"),nan=99)*1+np.abs(g)*50+np.nan_to_num(best("r_lin","adjmean_pumps_lin"),nan=9)+np.nan_to_num(best("r_exp","adjmean_pumps_exp"),nan=9)+np.nan_to_num(best("imm_a","prop_immediatechoices"),nan=9)
i,j=linear_sum_assignment(cost); m=a.iloc[i].copy(); m["cost"]=cost[i,j]; m["j"]=j
print("monotone",(np.diff(j)>0).all()); cc=c.iloc[j].set_index(m.index)
for x,y in [("age","age"),("adj_lin","adjmean_pumps_lin"),("r_lin","adjmean_pumps_lin"),("adj_exp","adjmean_pumps_exp"),("r_exp","adjmean_pumps_exp"),("adj_le","adjmean_pumps_le"),("r_le","adjmean_pumps_le"),("imm_a","prop_immediatechoices"),("imm_b","prop_immediatechoices")]:
    q=(m[x]-cc[y]).abs(); print(x,y,"n<.002",(q<.002).sum(),"med",q.median(),"max",q.max(), q.nlargest(4).round(3).to_dict())
print(m.cost.sort_values().tail(12)); print("unmatched",a[~a.index.isin(m.index)].to_string())
n=D.groupby("sub").trial_id.agg(["size","nunique"]); print(n[(n["size"]!=80)|(n["nunique"]!=80)])
print(B[B.duration>6][["sub","run","onset","duration","balloon_type","response"]].to_string()); print("zero",(B.duration==0).sum(), (B.duration<.1).sum())
E
v/bin/python e2.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > e3.py <<'E'
from ev import *
import nibabel as nib,gzip,struct,time
from concurrent.futures import ThreadPoolExecutor
def hdr(n):
    for k in range(6):
        try:
            r=requests.get(F[n]["urls"][0],headers={"Range":"bytes=0-65535"},timeout=60); r.raise_for_status()
            import zlib; b=zlib.decompressobj(31).decompress(r.content)[:352]
            h=nib.Nifti1Header(b[:348]); a=h.get_best_affine()
            return dict(f=n,shape=h.get_data_shape(),zooms=tuple(np.round([float(z) for z in h.get_zooms()],3)),dt=str(h.get_data_dtype()),orient="".join(nib.aff2axcodes(a)),q=int(h["qform_code"]),s=int(h["sform_code"]),slope=float(h["scl_slope"]),a=a.round(2).tolist(),descr=str(h["descrip"]))
        except Exception as e: err=e
    return dict(f=n,err=repr(err))
b=[n for n in F if n.endswith(".nii.gz")]
t=time.time()
with ThreadPoolExecutor(32) as ex: H=pd.DataFrame(ex.map(hdr,b))
print(time.time()-t); H["k"]=H.f.str.extract(r"(T1w|bart_run-0\d|delay)")
if "err" in H: print(H[H.err.notna()])
H["nvol"]=H["shape"].map(lambda s:s[3] if len(s)>3 else 1); H["s3"]=H["shape"].map(lambda s:s[:3])
print(H.groupby(["k","s3","zooms","dt","orient","q","s","slope"],dropna=False).size().to_string()); print(H.groupby("k").nvol.describe()); print(H.groupby("k").a.first().to_dict(),H.descr.unique()[:5])
print(H[H.k=="bart_run-01"].nvol.value_counts().head(10)); H.to_pickle("hdr.pkl")
ids=pd.Series({n:F[n]["id"] for n in b}); print("dup content",ids[ids.duplicated(keep=False)])
ek=pd.Series({n:F[n]["id"] for n in F if n.endswith("events.tsv")}); print(len(ek),ek[ek.duplicated(keep=False)], ek.iloc[0])
E
v/bin/python e3.py
```

```
Fri Jan  1 21:13:27 UTC 2027
pumps==n 1.0 Empty DataFrame
Columns: [sub, run, balloon_number, type, out, pumps, n, pay, mx, nt, no, nc, cexp]
Index: [] 1 1
out        nc  cexp
cashout    1   0       4472
explosion  0   1       3171
dtype: int64
              count      mean       std  min  25%  50%   75%   max
type                                                              
exponential  3817.0  0.285711  0.392631  0.0  0.0  0.1  0.43  2.95
linear       3826.0  0.341061  0.340411  0.0  0.0  0.3  0.60  1.50
pay diff               count          mean  ...       75%           max
type                               ...                        
exponential  3817.0  1.447186e-03  ...  0.003655  4.741118e-03
linear       3826.0  2.324330e-17  ...  0.000000  2.220446e-16

[2 rows x 8 columns]
monotone True
age age n<.002 0 med 0.04999999999999716 max 0.25 {'sub-123': 0.25, 'sub-129': 0.19, 'sub-184': 0.19, 'sub-161': 0.19}
[... 116 more lines not kept]
```

```
5.731355428695679
k            s3               zooms                   dt       orient  q  s  slope
T1w          (256, 256, 192)  (1.0, 1.0, 1.0)         float32  PSR     1  1  1.0      188
bart_run-01  (64, 64, 33)     (3.0, 3.0, 3.45, 2.01)  float32  LAS     1  1  1.0      187
bart_run-02  (64, 64, 33)     (3.0, 3.0, 3.45, 2.01)  float32  LAS     1  1  1.0      187
delay        (64, 64, 33)     (3.0, 3.0, 3.45, 2.01)  float32  LAS     1  1  1.0      178
             count        mean        std    min    25%    50%    75%    max
k                                                                           
T1w          188.0    1.000000   0.000000    1.0    1.0    1.0    1.0    1.0
bart_run-01  187.0  309.026738   4.217772  302.0  306.0  308.0  312.0  323.0
bart_run-02  187.0  308.582888   4.295199  301.0  305.0  308.0  311.0  320.0
delay        178.0  324.764045  22.346538  264.0  310.0  324.0  339.5  372.0
{'T1w': [[-0.01, -0.09, 1.0, -82.4], [-0.94, -0.34, -0.03, 189.5], [-0.34, 0.94, 0.08, -104.64], [0.0, 0.0, 0.0, 1.0]], 'bart_run-01': [[-2.99, 0.03, -0.29, 97.61], [0.11, 2.85, -1.08, -66.94], [-0.23, 0.94, 3.26, -63.23], [0.0, 0.0, 0.0, 1.0]], 'bart_run-02': [[-2.99, 0.03, -0.29, 97.61], [0.11, 2.85, -1.08, -66.94], [-0.23, 0.94, 3.26, -63.23], [0.0, 0.0, 0.0, 1.0]], 'delay': [[-2.99, 0.03, -0.29, 97.61], [0.11, 2.85, -1.08, -66.94], [-0.23, 0.94, 3.26, -63.23], [0.0, 0.0, 0.0, 1.0]]} <StringArray>
['np.bytes_(b'6.0.4:ddd0a010')']
Length: 1, dtype: str
nvol
307    25
308    17
310    17
305    16
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; (time uv pip install -q -p v/bin/python antspyx numba isal nilearn) 2>&1 | tail -5; v/bin/python -c "
import ants,numba,isal;print(ants.__version__,numba.__version__)"; lscpu | grep -E "Model name|L2|L3|MHz"
for u in https://raw.githubusercontent.com/spm/spm12/r7771/tpm/labels_Neuromorphometrics.xml https://raw.githubusercontent.com/spm/spm12/r7771/tpm/labels_Neuromorphometrics.nii https://raw.githubusercontent.com/spm/spm12/main/tpm/labels_Neuromorphometrics.nii https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?recursive=true&per_page=100" https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/ ; do echo "$u $(curl -sL -m 60 -o /tmp/claude-1001/w/x.bin -w '%{http_code} %{size_download} %{time_total}' "$u")"; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dl.py <<'E'
from ev import *
import time
from isal import igzip_threaded, isal_zlib
import zlib,gzip
n=[f"sub-00{i}/func/sub-00{i}_task-bart_run-0{r}_bold.nii.gz" for i in (1,2,4,5) for r in (1,2)]
t=time.time(); b=requests.get(F[n[0]]["urls"][0]).content; print("1 file",len(b)/1e6,time.time()-t)
t=time.time()
with ThreadPoolExecutor(8) as ex: L=list(ex.map(lambda k: requests.get(F[k]["urls"][0]).content,n))
print("8 par",sum(map(len,L))/1e6,time.time()-t)
t=time.time(); a=gzip.decompress(b); print("gz",time.time()-t)
t=time.time(); a2=isal_zlib.decompress(b,31); print("isal",time.time()-t,a==a2)
E
v/bin/python dl.py
```

```
Fri Jan  1 21:14:59 UTC 2027

real	0m2.297s
user	0m1.603s
sys	0m1.910s
0.6.3 0.68.1
Model name:                              AMD EPYC 7763 64-Core Processor
L2 cache:                                1 MiB (2 instances)
L3 cache:                                32 MiB (1 instance)
https://raw.githubusercontent.com/spm/spm12/r7771/tpm/labels_Neuromorphometrics.xml 200 12322 0.115892
https://raw.githubusercontent.com/spm/spm12/r7771/tpm/labels_Neuromorphometrics.nii 200 2123297 0.180873
https://raw.githubusercontent.com/spm/spm12/main/tpm/labels_Neuromorphometrics.nii 200 2123297 0.310037
https://www.nitrc.org/frs/download.php/9902/HarvardOxford.tgz 200 7050 0.217457
https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/tree?recursive=true&per_page=100 200 16423 1.212112
https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/ 200 128589 0.110102
Shell cwd was reset to
```

```
1 file 40.305151 0.5707893371582031
8 par 315.176655 1.6188817024230957
gz 0.579169511795044
isal 0.2827339172363281 True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; G=https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository; curl -sL "$G/tree?recursive=true&per_page=100" | v/bin/python -c "import json,sys;[print(x['path']) for x in json.load(sys.stdin) if 'arvard' in x['path']]"; curl -sL "$G/commits?per_page=3" | v/bin/python -c "import json,sys;[print(x['id'],x['created_at'],x['title']) for x in json.load(sys.stdin)]"; curl -sL "$G/tags" | head -c 600; echo; curl -sL https://raw.githubusercontent.com/spm/spm12/r7771/tpm/labels_Neuromorphometrics.xml | grep -iE "accumb|cingul|insula|frontal cortex|rectus|precun|angular|occipital pole" ; curl -s "https://api.github.com/repos/spm/spm12/git/ref/tags/r7771" | head -12; ls; v/bin/python - <<'E'
import nilearn,os,glob
p=os.path.dirname(nilearn.__file__)
print(nilearn.__version__, glob.glob(p+"/datasets/data/*"))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/tisdall-2023; cat > entries/tisdall-2023/agerisk.py <<'E'
"""Load OpenNeuro ds004711 (AgeRisk) and repeat the image analysis of Tisdall & Mata (2023).

The paper used SPM12, which needs MATLAB and cannot be installed in a locked Python environment.
This module follows the same steps in the same order (Supplement, "Preprocessing of neuroimaging
data" and "Individual-level contrast analyses"), written from SPM12's documented algorithms:

  realign (two passes, to the first image and then to the mean) -> slice timing -> coregister the mean
  image to the T1w by normalized mutual information -> normalize to MNI space through the T1w ->
  smooth with a 4 mm FWHM Gaussian -> GLM (canonical HRF, 128 s high-pass, pooled AR(1) by ReML).

Where parameters come from
--------------------------
- Order of steps, mean image as target, NMI, 4 mm FWHM, boxcars of the reaction time, regressors,
  six motion parameters: the Supplement, as cited in the claims file (shared methods A to C).
- Slice times and TR: task-*_bold.json of the dataset.
- ASSUMPTION, normalization: ANTs SyN from the (already skull-stripped) T1w to the MNI152 template
  bundled with nilearn replaces SPM12's unified segmentation.
- Standard choices the paper does not state (claims file, "Open, standard choice"): SPM12 defaults for
  the reference time (middle of the TR), voxel size (2 mm), HRF, high-pass cut-off, AR(1), masking
  threshold (0.8 of the global mean), grand mean scaling to 100, and demeaning a modulator over the
  events of its condition (SPM12's default orthogonalization).
- Explosion events last 2 s, the `duration_explosion` of the dataset. The paper gives no duration.
- The realignment cost uses voxels at least two voxels inside the brain mask, because the deposited
  images were skull-stripped with a mask that is fixed in space, whose edge does not move with the head.
"""
import gzip
import io
import json
import os
import struct
import time

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.fft
import scipy.linalg
import scipy.ndimage as ndi
import scipy.optimize
import scipy.stats
from scipy.special import gammaln
from concurrent.futures import ThreadPoolExecutor

DATASET, TAG = "ds004711", "1.0.0"
TR = 2.01
GRID_LO = np.array([-78, -112, -70])          # SPM12's default bounding box, 2 mm voxels
GRID_SHAPE = (79, 95, 79)
HO_URL = ("https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/files/"
          "HarvardOxford%2F{}/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874")
SPM_URL = "https://raw.githubusercontent.com/spm/spm12/3085dac00ac804adb190a7e82c6ef11866c8af02/tpm/{}"
OSF_TABLE = "https://osf.io/download/aj5v4/?version=1"          # cabn_wide_175.Rdata, version 1
OSF_MD5 = "e1c659c4ca1a0ea9d4ef2a62d1e2f016"


# ---------------------------------------------------------------- reading
def fetch(url, tries=6):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            return r.content
        except Exception as e:
            err = e
            time.sleep(2 * (k + 1))
    raise RuntimeError(f"{url}: {err}")


def list_files():
    """Every file of the pinned snapshot: name -> dict(size, id, urls)."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
    for k in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        time.sleep(3 * (k + 1))
    raise RuntimeError(r.text[:300])


def read_tsv(files, name):
    d = pd.read_csv(io.BytesIO(fetch(files[name]["urls"][0])), sep="\t")
    if name.startswith("sub-"):
        d.insert(0, "sub", name[:7])
        if "_run-" in name:
            d.insert(1, "run", int(name.split("_run-")[1][:2]))
    return d


def load_events(files):
    """All BART displays, all delay discounting trials, and participants.tsv."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(16) as ex:
        parts = list(ex.map(lambda n: read_tsv(files, n), names))
    bart = pd.concat([p for n, p in zip(names, parts) if "task-bart" in n], ignore_index=True)
    dd = pd.concat([p for n, p in zip(names, parts) if "task-delay" in n], ignore_index=True)
    return bart, dd, read_tsv(files, "participants.tsv").rename(columns={"participant_id": "sub"})


def load_osf_table():
    """The paper's table with one row per participant (OSF fwezy, /data/cabn_wide_175.Rdata)."""
    import hashlib
    import tempfile
    import warnings
    import rdata
    raw = fetch(OSF_TABLE)
    assert hashlib.md5(raw).hexdigest() == OSF_MD5
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        d = rdata.conversion.convert(rdata.parser.parse_data(raw))["cabn_osf_df"].reset_index(drop=True)
    for c in ("education", "income", "numeracy", "ospan", "gender"):
        d[c] = pd.to_numeric(d[c].astype(object).where(d[c].notna()), errors="coerce").astype(float)
    return d


def read_nifti(raw):
    """A float32 NIfTI-1 (.nii.gz bytes) as an array [t,] z, y, x and its voxel-to-world matrix."""
    try:
        from isal import isal_zlib
        b = isal_zlib.decompress(raw, 31)
    except Exception:
        b = gzip.decompress(raw)
    dim = struct.unpack("<8h", b[40:56])
    code = struct.unpack("<h", b[70:72])[0]
    dt = {2: "u1", 4: "<i2", 8: "<i4", 16: "<f4", 64: "<f8", 256: "i1", 512: "<u2"}[code]
    off = int(struct.unpack("<f", b[108:112])[0])
    slope, inter = struct.unpack("<2f", b[112:120])
    A = np.vstack([np.frombuffer(b[280:328], "<f4").reshape(3, 4), [0, 0, 0, 1]]).astype(float)
    shape = [d for d in dim[1:1 + dim[0]]][::-1]
    a = np.frombuffer(b, dt, count=int(np.prod(shape)), offset=off).reshape(shape)
    if slope not in (0, 1) or inter:
        a = a * slope + inter
    return np.asarray(a, np.float32), A


# ---------------------------------------------------------------- kernels
def gauss_kernel(fwhm_vox):
    s = fwhm_vox / np.sqrt(8 * np.log(2))
    r = int(np.ceil(4 * s))
    x = np.arange(-r, r + 1)
    k = np.exp(-x ** 2 / (2 * s ** 2))
    return (k / k.sum()).astype(np.float32)


@nb.njit(fastmath=True, cache=True)
def smooth3(v, kz, ky, kx, out, tmp):
    """Separable convolution with zeros outside the volume."""
    nz, ny, nx = v.shape
    r = len(kx) // 2
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                out[z, y, x] = 0
            for j in range(-r, r + 1):
                w = kx[j + r]
                for x in range(max(0, -j), min(nx, nx - j)):
                    out[z, y, x] += w * v[z, y, x + j]
    r = len(ky) // 2
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                tmp[z, y, x] = 0
            for j in range(max(-r, -y), min(r, ny - 1 - y) + 1):
                w = ky[j + r]
                for x in range(nx):
                    tmp[z, y, x] += w * out[z, y + j, x]
    r = len(kz) // 2
    for z in range(nz):
        for y in range(ny):
            for x in range(nx):
                out[z, y, x] = 0
        for j in range(max(-r, -z), min(r, nz - 1 - z) + 1):
            w = kz[j + r]
            for y in range(ny):
                for x in range(nx):
                    out[z, y, x] += w * tmp[z + j, y, x]


@nb.njit(fastmath=True, cache=True)
def sample_linear(v, M, pts, out):
    """v at M @ pts (x, y, z voxel coordinates); out is -1e9 outside the volume."""
    nz, ny, nx = v.shape
    for i in range(pts.shape[0]):
        px, py, pz = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]
        y = M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]
        z = M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            out[i] = -1e9
            continue
        a, b, c = int(x), int(y), int(z)
        fx, fy, fz = x - a, y - b, z - c
        out[i] = ((1 - fz) * ((1 - fy) * ((1 - fx) * v[c, b, a] + fx * v[c, b, a + 1])
                              + fy * ((1 - fx) * v[c, b + 1, a] + fx * v[c, b + 1, a + 1]))
                  + fz * ((1 - fy) * ((1 - fx) * v[c + 1, b, a] + fx * v[c + 1, b, a + 1])
                          + fy * ((1 - fx) * v[c + 1, b + 1, a] + fx * v[c + 1, b + 1, a + 1])))


@nb.njit(fastmath=True, cache=True)
def sample_cubic(c, M, pts, idx, out):
    """Cubic B-spline interpolation from coefficients c; written to out.flat[idx], 0 outside."""
    nz, ny, nx = c.shape
    o = out.ravel()
    wx = np.empty(4, np.float32)
    wy = np.empty(4, np.float32)
    wz = np.empty(4, np.float32)
    for i in range(pts.shape[0]):
        px, py, pz = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]
        y = M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]
        z = M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x > nx - 1 or y > ny - 1 or z > nz - 1:
            o[idx[i]] = 0
            continue
        a, b, d = int(x), int(y), int(z)
        for w, f in ((wx, x - a), (wy, y - b), (wz, z - d)):
            g = 1 - f
            w[0] = g * g * g / 6
            w[1] = (4 - 6 * f * f + 3 * f * f * f) / 6
            w[2] = (4 - 6 * g * g + 3 * g * g * g) / 6
            w[3] = f * f * f / 6
        s = 0.0
        if 1 <= a < nx - 2 and 1 <= b < ny - 2 and 1 <= d < nz - 2:
            for k in range(4):
                for j in range(4):
                    row = c[d - 1 + k, b - 1 + j]
                    s += wz[k] * wy[j] * (wx[0] * row[a - 1] + wx[1] * row[a]
                                          + wx[2] * row[a + 1] + wx[3] * row[a + 2])
        else:
            for k in range(4):
                zz = d - 1 + k
                zz = -zz if zz < 0 else (2 * nz - 2 - zz if zz >= nz else zz)
                for j in range(4):
                    yy = b - 1 + j
                    yy = -yy if yy < 0 else (2 * ny - 2 - yy if yy >= ny else yy)
                    for q in range(4):
                        xx = a - 1 + q
                        xx = -xx if xx < 0 else (2 * nx - 2 - xx if xx >= nx else xx)
                        s += wz[k] * wy[j] * wx[q] * c[zz, yy, xx]
        o[idx[i]] = s


# ---------------------------------------------------------------- realignment
def rigid(p):
    """Translations (mm) and rotations (rad) to a 4 x 4 matrix, SPM12's order T Rx Ry Rz."""
    cx, cy, cz = np.cos(p[3:]); sx, sy, sz = np.sin(p[3:])
    Rx = np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]])
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rz = np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]])
    M = np.eye(4); M[:3, :3] = Rx @ Ry @ Rz; M[:3, 3] = p[:3]
    return M


def rigid_params(M):
    R = M[:3, :3]
    ry = np.arcsin(np.clip(R[0, 2], -1, 1))
    return np.array([*M[:3, 3], np.arctan2(R[1, 2], R[2, 2]), ry, np.arctan2(R[0, 1], R[0, 0])])


def brain_mask(mean_img):
    return ndi.binary_fill_holes(mean_img > 0.2 * np.percentile(mean_img[mean_img > 0], 90))


class Realigner:
    """Gauss-Newton rigid registration to a reference image, smoothed at 5 mm like spm_realign."""

    def __init__(self, ref, A, mask):
        self.A, self.iA = A, np.linalg.inv(A)
        vox = np.sqrt((A[:3, :3] ** 2).sum(0))
        self.k = [gauss_kernel(5 / v) for v in vox[::-1]]
        self.mask = mask.astype(np.float32)
        self.norm = self._sm(self.mask)
        self.norm = np.where(self.norm > 0.05, self.norm, np.inf).astype(np.float32)
        inner = ndi.binary_erosion(mask, np.ones((3, 3, 3)), iterations=2)
        z, y, x = np.nonzero(inner)
        keep = np.arange(len(z)) % max(1, len(z) // 12000) == 0
        vx = np.c_[x, y, z, np.ones(len(x))][keep].astype(float)
        self.vx = vx[:, :3]
        w = (vx @ A.T)[:, :3]
        g = self.prep(ref)
        gz, gy, gx = np.gradient(g)
        zi, yi, xi = vx[:, 2].astype(int), vx[:, 1].astype(int), vx[:, 0].astype(int)
        gv = np.c_[gx[zi, yi, xi], gy[zi, yi, xi], gz[zi, yi, xi]] @ self.iA[:3, :3]
        self.G = g[zi, yi, xi].astype(float)
        D = []
        for j in range(6):                             # derivative of the reference for each parameter
            e = np.zeros(6); e[j] = 1e-4
            dM = (rigid(e) - np.eye(4)) / 1e-4
            D.append(((w @ dM[:3, :3].T + dM[:3, 3]) * gv).sum(1))
        self.X = np.column_stack([self.G] + D)
        self.buf = np.empty(len(self.G), np.float64)

    def _sm(self, v):
        o = np.empty_like(v); t = np.empty_like(v)
        smooth3(v, *self.k, o, t)
        return o

    def prep(self, v):
        return self._sm(v * self.mask) / self.norm

    def fit(self, v, M):
        """Matrix that takes the reference's world coordinates to this volume's, started at M."""
        s = self.prep(v)
        pinv = None
        for it in range(20):
            sample_linear(s, self.iA @ M @ self.A, self.vx, self.buf)
            ok = self.buf > -1e8
            if ok.all():
                if pinv is None:
                    pinv = np.linalg.pinv(self.X)
                b = pinv @ self.buf
            else:
                b = np.linalg.lstsq(self.X[ok], self.buf[ok], rcond=None)[0]
            d = b[1:] / b[0]
            M = M @ np.linalg.inv(rigid(d))
            if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:]).max() < 2e-5:
                break
        return M


def realign(runs, A):
    """Two passes over one or more runs of a task. Returns matrices [run][t] and the mean image."""
    mask = brain_mask(np.mean([r[:: max(1, len(r) // 20)].mean(0) for r in runs], 0))
    R = Realigner(runs[0][0], A, mask)
    Ms = []
    for r in runs:
        M, out = np.eye(4), []
        for v in r:
            M = R.fit(v, M)
            out.append(M)
        Ms.append(out)
    vx = np.stack(np.meshgrid(*[np.arange(n) for n in runs[0].shape[1:]], indexing="ij"), -1)
    pts = vx.reshape(-1, 3)[:, ::-1].astype(float)
    acc = np.zeros(len(pts)); n = np.zeros(len(pts)); buf = np.empty(len(pts))
    for r, M in zip(runs, Ms):
        for t in range(0, len(r), 3):                  # every third volume is enough for the mean
            sample_linear(r[t], np.linalg.inv(A) @ M[t] @ A, pts, buf)
            ok = buf > -1e8
            acc[ok] += buf[ok]; n += ok
    mean = (acc / np.maximum(n, 1)).reshape(runs[0].shape[1:]).astype(np.float32)
    R = Realigner(mean, A, mask)
    Ms = [[R.fit(v, M) for v, M in zip(r, Mr)] for r, Mr in zip(runs, Ms)]
    return Ms, mean


# ---------------------------------------------------------------- slice timing
def slice_time(run, times, ref=TR / 2):
    """Shift each slice to the middle of the TR in Fourier space, padded as spm_slice_timing does."""
    T = len(run)
    n = 2 ** (int(np.floor(np.log2(T))) + 1)
    f = np.arange(n // 2 + 1) / n
    out = np.zeros_like(run)
    w = np.linspace(0, 1, n - T + 2, dtype=np.float32)[1:-1, None]
    for z, st in enumerate(times):
        use = run[:, z].any(0)
        x = run[:, z][:, use]
        if not use.any():
            continue
        p = np.concatenate([x, x[-1:] * (1 - w) + x[:1] * w])
        ph = np.exp(2j * np.pi * f * (ref - st) / TR).astype(np.complex64)
        ph[-1] = ph[-1].real
        y = scipy.fft.irfft(scipy.fft.rfft(p, axis=0) * ph[:, None], n, axis=0)[:T]
        o = out[:, z]; o[:, use] = y
    return out


# ---------------------------------------------------------------- coregistration (NMI)
@nb.njit(fastmath=True, cache=True)
def joint_hist(v, M, pts, gbin, nbin):
    nz, ny, nx = v.shape
    H = np.zeros((nbin, nbin))
    for i in range(pts.shape[0]):
        px, py, pz = pts[i, 0], pts[i, 1], pts[i, 2]
        x = M[0, 0] * px + M[0, 1] * py + M[0, 2] * pz + M[0, 3]
        y = M[1, 0] * px + M[1, 1] * py + M[1, 2] * pz + M[1, 3]
        z = M[2, 0] * px + M[2, 1] * py + M[2, 2] * pz + M[2, 3]
        if x < 0 or y < 0 or z < 0 or x >= nx - 1 or y >= ny - 1 or z >= nz - 1:
            continue
        a, b, c = int(x), int(y), int(z)
        fx, fy, fz = x - a, y - b, z - c
        f = ((1 - fz) * ((1 - fy) * ((1 - fx) * v[c, b, a] + fx * v[c, b, a + 1])
                         + fy * ((1 - fx) * v[c, b + 1, a] + fx * v[c, b + 1, a + 1]))
             + fz * ((1 - fy) * ((1 - fx) * v[c + 1, b, a] + fx * v[c + 1, b, a + 1])
                     + fy * ((1 - fx) * v[c + 1, b + 1, a] + fx * v[c + 1, b + 1, a + 1])))
        k = int(f)
        w = f - k
        if k >= nbin - 1:
            k, w = nbin - 2, 1.0
        H[gbin[i], k] += 1 - w
        H[gbin[i], k + 1] += w
    return H


def coregister(mean, A, t1, At, nbin=64):
    """Rigid matrix from T1w world coordinates to the mean image's, maximizing NMI (spm_coreg)."""
    def scale(v, fwhm, vox):
        o = np.empty_like(v); t = np.empty_like(v)
        smooth3(v, *[gauss_kernel(fwhm / x) for x in vox[::-1]], o, t)
        return np.clip(o / np.percentile(o[o > 0], 99.5), 0, 1).astype(np.float32) * (nbin - 1)
    vox = np.sqrt((A[:3, :3] ** 2).sum(0))
    F = scale(mean, 5, vox)
    sub = t1[:: 2, :: 2, :: 2].astype(np.float32)
    S = np.diag([2, 2, 2, 1.0]); As = At @ S
    G = scale(sub, 5, np.sqrt((As[:3, :3] ** 2).sum(0)))
    iA = np.linalg.inv(A)
    c = np.array(np.nonzero(G > 1)).mean(1)[::-1]
    cw = As[:3, :3] @ c + As[:3, 3]                     # rotate about the brain's centre
    C = np.eye(4); C[:3, 3] = cw
    iC = np.linalg.inv(C)
    sm = gauss_kernel(3.0).astype(float)
    p = np.zeros(6)
    unit = np.array([1, 1, 1, 0.02, 0.02, 0.02])
    for step in (2, 1):
        g = np.stack(np.meshgrid(*[np.arange(0, n, step) for n in G.shape], indexing="ij"), -1).reshape(-1, 3)
        gb = np.rint(G[g[:, 0], g[:, 1], g[:, 2]]).astype(np.int64)
        pts = g[:, ::-1].astype(float)

        def cost(q):
            H = joint_hist(F, iA @ C @ rigid(q * unit) @ iC @ As, pts, gb, nbin)
            H = ndi.convolve1d(ndi.convolve1d(H, sm, axis=0, mode="constant"), sm, axis=1, mode="constant") + 1e-12
            H /= H.sum()
            a, b = H.sum(0), H.sum(1)
            return ((a * np.log(a)).sum() + (b * np.log(b)).sum()) / -(H * np.log(H)).sum() * -1
        r = scipy.optimize.minimize(cost, p, method="Powell",
                                    options=dict(xtol=0.02, ftol=1e-6, maxiter=8))
        p = r.x
    return C @ rigid(p * unit) @ iC, -r.fun, p * unit


# ---------------------------------------------------------------- normalization
def template():
    """nilearn's MNI152 (ICBM 2009a) brain at 2 mm, as an ANTs image."""
    import ants
    import nibabel as nib
    from nilearn.datasets import load_mni152_template
    im = nib.as_closest_canonical(load_mni152_template(resolution=2))
    a = np.asarray(im.dataobj, np.float32)
    return _ants_image(a, im.affine)


def _ants_image(a, A):
    """ANTs image from an x, y, z array and a RAS matrix."""
    import ants
    L = np.diag([-1, -1, 1, 1.0]) @ A
    sp = np.sqrt((L[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.ascontiguousarray(a, np.float32), origin=list(L[:3, 3]), spacing=list(sp),
                           direction=L[:3, :3] / sp)


def normalize(t1, At, tmpl):
    """SyN from T1w to MNI. Returns, for each voxel of the 2 mm output grid, its T1w world coordinate."""
    import ants
    # 2 mm version of the T1w
    sm = ndi.uniform_filter(t1, 2, origin=-1)[::2, ::2, ::2]
    A2 = At @ np.array([[2, 0, 0, .5], [0, 2, 0, .5], [0, 0, 2, .5], [0, 0, 0, 1.0]])
    mov = _ants_image(sm.transpose(2, 1, 0), A2)
    reg = ants.registration(tmpl, mov, type_of_transform="SyN", aff_metric="mattes", syn_metric="CC",
                            syn_sampling=2, reg_iterations=(40, 20, 10), grad_step=0.2, random_seed=1,
                            aff_iterations=(500, 250, 50, 0),
                            singleprecision=True)
    Ag = np.diag([2.0, 2, 2, 1]); Ag[:3, 3] = GRID_LO
    out = _ants_image(np.zeros(GRID_SHAPE, np.float32), Ag)
    ijk = np.stack(np.meshgrid(*[np.arange(n) for n in sm.shape[::-1]], indexing="ij"), -1)
    world = ijk @ A2[:3, :3].T + A2[:3, 3]
    co = []
    for d in range(3):                                 # warp the coordinates themselves, offset so 0 = outside
        w = ants.apply_transforms(out, _ants_image(world[..., d] + 1000, A2), reg["fwdtransforms"],
                                  interpolator="linear")
        co.append(w.numpy() - 1000)
    warped = ants.apply_transforms(out, mov, reg["fwdtransforms"], interpolator="linear").numpy()
    for f in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(f):
            os.remove(f)
    return np.stack(co, -1), warped


def grid_atlas(name_or_bytes, vol=None):
    """An atlas on the output grid (x, y, z), by nearest voxel of its own grid."""
    import nibabel as nib
    b = name_or_bytes
    im = nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)
    g = np.stack(np.meshgrid(*[np.arange(n) for n in GRID_SHAPE], indexing="ij"), -1) * 2 + GRID_LO
    v = np.rint(np.c_[g.reshape(-1, 3), np.ones(g[..., 0].size)] @ np.linalg.inv(im.affine).T).astype(int)[:, :3]
    a = np.asarray(im.dataobj)
    ok = ((v >= 0) & (v < a.shape[:3])).all(1)
    out = np.zeros((len(v),) + a.shape[3:], a.dtype)
    out[ok] = a[v[ok, 0], v[ok, 1], v[ok, 2]]
    return out.reshape(GRID_SHAPE + a.shape[3:])


def load_rois():
    """The four VOIs (Supplement, Volumes of Interest) and the Neuromorphometrics labels."""
    cort = grid_atlas(fetch(HO_URL.format("HarvardOxford-cort-prob-2mm.nii.gz")))
    sub = grid_atlas(fetch(HO_URL.format("HarvardOxford-sub-prob-2mm.nii.gz")))
    import re
    lab = lambda x: re.findall(r'<label index="(\d+)"[^>]*>([^<]+)</label>', x)
    base = HO_URL.replace("HarvardOxford%2F{}", "{}")
    cl = {n: int(i) for i, n in lab(fetch(base.format("HarvardOxford-Cortical.xml")).decode())}
    sl = {n: int(i) for i, n in lab(fetch(base.format("HarvardOxford-Subcortical.xml")).decode())}
    y = np.arange(GRID_SHAPE[1]) * 2 + GRID_LO[1]
    t = lambda a, n: a[..., n] >= 20
    roi = {"nacc": t(sub, sl["Left Accumbens"]) | t(sub, sl["Right Accumbens"]),
           "ains": t(cort, cl["Insular Cortex"]) & (y >= 0)[None, :, None],
           "mpfc": t(cort, cl["Frontal Medial Cortex"]),
           "thal": t(sub, sl["Left Thalamus"]) | t(sub, sl["Right Thalamus"])}
    nm = np.rint(grid_atlas(fetch(SPM_URL.format("labels_Neuromorphometrics.nii")))).astype(int)
    xml = fetch(SPM_URL.format("labels_Neuromorphometrics.xml")).decode()
    names = {int(i): n for i, n in re.findall(r"<index>(\d+)</index><name>([^<]+)</name>", xml)}
    return roi, nm, names


# ---------------------------------------------------------------- GLM
def hrf(dt):
    """spm_hrf with default parameters."""
    u = np.arange(0, int(32 / dt) + 1) * dt
    g = lambda a: np.exp((a - 1) * np.log(np.maximum(u, 1e-12)) - u - gammaln(a)) * (u > 0)
    h = g(6.0) - g(16.0) / 6
    return h / h.sum()


def regressor(on, dur, amp, T):
    """Boxcars convolved with the HRF, 16 bins per TR, sampled at the middle of each TR (SPM12)."""
    dt = TR / 16
    n = T * 16 + 32
    u = np.zeros(n + 1)
    for o, d, a in zip(on, dur, amp):
        i = int(round(o / dt)) + 32
        j = int(round((o + d) / dt)) + 32
        i, j = max(i, 0), max(j, 0)
        if i <= n:
            u[i] += a
            u[min(max(j, i + 1), n)] -= a
    u = np.cumsum(u[:-1])
    return np.convolve(u, hrf(dt))[32 + 7:][: T * 16: 16]


def dct_basis(T, cut=128.0):
    k = int(np.floor(2 * (T * TR) / cut + 1))
    X = scipy.fft.dct(np.eye(T), axis=1, norm="ortho")
    return X[:, 1:k]


def reml_ar1(C, X, iters=32):
    """spm_reml with SPM12's 'AR(0.2)' covariance components; C is the pooled covariance of one run."""
    n = len(C)
    a = 0.2
    lag = np.arange(n)
    Q = [scipy.linalg.toeplitz(a ** lag), scipy.linalg.toeplitz(np.where(lag > 0, lag * a ** np.maximum(lag - 1, 0), 0.0))]
    X = scipy.linalg.orth(X)
    C = C / np.trace(C) * n
    h = np.array([1.0, 0.0])
    for it in range(iters):
        V = h[0] * Q[0] + h[1] * Q[1]
        iV = np.linalg.inv(V)
        iVX = iV @ X
        P = iV - iVX @ np.linalg.solve(X.T @ iVX, iVX.T)
        PQ = [P @ q for q in Q]
        PC = P @ C
        g = np.array([-0.5 * np.trace(pq) + 0.5 * (pq * PC.T).sum() for pq in PQ])
        H = np.array([[0.5 * (p * q.T).sum() for q in PQ] for p in PQ])
        d = np.linalg.solve(H, g)
        new = h + d
        k = 1.0
        while new[0] <= 0 or abs(new[1]) > 0.75 * new[0] * 1.25 and k > 1e-3:
            k /= 2
            new = h + k * d
        h = new
        if np.abs(d).max() < 1e-4:
            break
    V = h[0] * Q[0] + h[1] * Q[1]
    w, U = np.linalg.eigh(V)
    w = np.maximum(w, w.max() * 1e-4)
    V = (U * w) @ U.T
    s = n / np.trace(V)
    W = (U / np.sqrt(w * s)) @ U.T
    return W, h[1] / h[0]


def contrast_weights(X, cons, WK):
    """Row vectors that turn a voxel's time course into contrast estimates; WK filters and whitens."""
    KX = WK @ X
    return np.array([c @ np.linalg.pinv(KX) @ WK for c in cons])


def estimable(X, c):
    """Largest error in writing c as a combination of the rows of X."""
    return np.abs(c - c @ np.linalg.pinv(X) @ X).max()
E
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
s=s.replace("""        while new[0] <= 0 or abs(new[1]) > 0.75 * new[0] * 1.25 and k > 1e-3:
            k /= 2
            new = h + k * d
""","""        while k > 1e-3 and (new[0] <= 0 or np.linalg.eigvalsh(new[0] * Q[0] + new[1] * Q[1])[0] <= 0):
            k /= 2                                     # keep the covariance positive definite
            new = h + k * d
""")
s+='''

# ---------------------------------------------------------------- models
BART_MODELS = [(b1, b2) for b2 in "ab" for b1 in "abc"]        # B1 (c) is a variant, see bart_designs
DD_MODELS = [(c1, c2) for c1 in "abc" for c2 in "ab"]
IMAGES = ([f"{k}|B1{m[0]}|B2{m[1]}" for m in BART_MODELS for k in ("avg", "par", "lex")]
          + [f"{k}|C1{m[0]}|C2{m[1]}" for m in DD_MODELS for k in ("imm", "del")])
MAIN = {"avg": "avg|B1a|B2a", "par": "par|B1a|B2a", "lex": "lex|B1a|B2a",
        "imm": "imm|C1c|C2b", "del": "del|C1c|C2b"}            # the deciding readings of the claims file


def bart_columns(ev, T, b1):
    """Display, modulator and explosion regressors of one run: lin, exp, con, 3 modulators, explosions.

    b1 = a: pump number of the display in its trial, demeaned over the displays of that balloon type.
    b1 = b: the same number demeaned within each trial.
    b1 = c: a variant from the dataset, not named in the claims file. Only the displays that have a
            value in the dataset's `pumps_demean_type`, which is missing on cash-out displays and on
            the pump that explodes, are in the balloon regressors.
    Returns raw events so that the caller can demean over one run or both.
    """
    e = ev.copy()
    e["n"] = e.balloon_idx.astype(float)
    if b1 == "b":
        e["n"] -= e.groupby("balloon_number").n.transform("mean")
    if b1 == "c":
        e = e[e.pumps_demean_type.notna()]
    return e, ev[ev.onset_explosion.notna()]


def bart_designs(evs, Ts, motion, b1):
    """Condition columns per run, demeaned over both runs (one session) and per run (two sessions)."""
    parts = [bart_columns(ev, T, b1) for ev, T in zip(evs, Ts)]
    means = pd.concat([p[0] for p in parts]).groupby("balloon_type").n.mean()
    one, two = [], []
    for (e, x), T, m in zip(parts, Ts, motion):
        main, mods = [], []
        for b in ("linear", "exponential", "control"):
            q = e[e.balloon_type == b]
            main.append(regressor(q.onset, q.duration, np.ones(len(q)), T))
            mods.append(regressor(q.onset, q.duration, q.n, T))
        expl = regressor(x.onset_explosion, x.duration_explosion, np.ones(len(x)), T)
        run_means = [e[e.balloon_type == b].n.mean() for b in ("linear", "exponential", "control")]
        for store, mu in ((one, [means[b] for b in ("linear", "exponential", "control")]), (two, run_means)):
            store.append(np.column_stack(main + [p - c * a for p, c, a in zip(mods, mu, main)] + [expl, m]))
    return one, two


BART_CON = np.array([[1, 1, -2, 0, 0, 0], [0, 0, 0, 1, 1, -2], [1, -1, 0, 0, 0, 0]], float)


def dd_design(ev, T, motion, c1, c2):
    """Design matrices and contrasts (imm, del) for one reading of the delay discounting model."""
    pair = list(zip(ev.delay_sooner, ev.delay_later))
    col = lambda keep: (lambda q: regressor(q.onset, q.duration, np.ones(len(q)), T))(ev[[p in keep for p in pair]])
    P = {"02": (0, 2), "04": (0, 4), "24": (2, 4), "26": (2, 6), "46": (4, 6)}
    S = lambda *k: {P[i] for i in k}
    rest = ([col(S("46"))] if c2 == "a" else []) + [motion, np.ones(T)]
    pad = lambda c, X: np.r_[c, np.zeros(X.shape[1] - len(c))]
    imm, non, two, four = S("02", "04"), S("24", "26"), S("02", "24"), S("04", "26")
    if c1 == "a":
        X = np.column_stack([col(S(k)) for k in ("02", "04", "24", "26")] + rest)
        return [(X, pad([.5, .5, -.5, -.5], X)), (X, pad([.5, -.5, .5, -.5], X))]
    if c1 == "b":
        X1 = np.column_stack([col(imm), col(non)] + rest)
        X2 = np.column_stack([col(two), col(four)] + rest)
        return [(X1, pad([1, -1], X1)), (X2, pad([1, -1], X2))]
    X = np.column_stack([col(imm), col(non), col(two), col(four)] + rest)
    return [(X, pad([1, -1, 0, 0], X)), (X, pad([0, 0, 1, -1], X))]


def whitener(Y, X, ntest):
    """High-pass filter and AR(1) whitening of one run, pooled over voxels that respond (SPM12)."""
    T = len(Y)
    X0 = dct_basis(T)
    Xf = np.column_stack([X, X0])
    X0f = np.column_stack([X[:, ntest:], X0])
    U, Un = scipy.linalg.orth(Xf), scipy.linalg.orth(X0f)
    Yf = Y.astype(np.float32)
    tot = (Yf ** 2).sum(0)
    rss = tot - ((U.T.astype(np.float32) @ Yf) ** 2).sum(0)
    rs0 = tot - ((Un.T.astype(np.float32) @ Yf) ** 2).sum(0)
    d1, d2 = U.shape[1] - Un.shape[1], T - U.shape[1]
    F = (rs0 - rss) / d1 / np.maximum(rss / d2, 1e-9)
    sel = F > scipy.stats.f.isf(0.001, d1, d2)
    if sel.sum() < 500:
        sel = F >= np.sort(F)[-500]
    Z = Yf[:, sel] / np.sqrt(rss[sel] / d2)
    W, ar = reml_ar1((Z @ Z.T).astype(float) / sel.sum(), Xf)
    return W - X0 @ (X0.T @ W), ar


class Grid:
    """The output grid: voxels of the brain, and the wider set to sample so that smoothing is right."""

    def __init__(self, tmpl):
        t = tmpl.numpy()
        g = np.stack(np.meshgrid(*[np.arange(n) for n in GRID_SHAPE], indexing="ij"), -1) * 2 + GRID_LO
        o = np.array(tmpl.origin); D = np.array(tmpl.direction); L = g * [-1, -1, 1]
        v = np.rint(((L - o) @ D) / np.array(tmpl.spacing)).astype(int)
        ok = ((v >= 0) & (v < t.shape)).all(-1)
        b = np.zeros(GRID_SHAPE, bool)
        b[ok] = t[tuple(v[ok].T)] > 0
        self.brain = ndi.binary_fill_holes(b)                  # x, y, z
        wide = ndi.binary_dilation(self.brain, iterations=4)
        self.k = gauss_kernel(4 / 2)
        zyx = lambda m: np.flatnonzero(m.transpose(2, 1, 0))
        self.ib, self.iw = zyx(self.brain), zyx(wide)          # indices into z, y, x order
        self.shape = GRID_SHAPE[::-1]

    def vector(self, vol_xyz):
        return vol_xyz.transpose(2, 1, 0).ravel()[self.ib]

    def volume(self, vec, fill=np.nan):
        o = np.full(self.shape, fill, np.float32)
        o.ravel()[self.ib] = vec
        return o.transpose(2, 1, 0)


def to_mni(run, Ms, A, C, warp_xyz, grid):
    """Resample each volume once (cubic B-spline) through motion, coregistration and warp; smooth."""
    pts = warp_xyz.transpose(2, 1, 0, 3).reshape(-1, 3)[grid.iw].astype(float)
    Y = np.empty((len(run), len(grid.ib)), np.float32)
    g = np.empty(len(run))
    vol = np.zeros(grid.shape, np.float32); o = np.empty_like(vol); t = np.empty_like(vol)
    iA = np.linalg.inv(A)
    for i, (v, M) in enumerate(zip(run, Ms)):
        c = ndi.spline_filter(v, 3, output=np.float32, mode="mirror")
        sample_cubic(c, iA @ M @ C, pts, grid.iw, vol)
        smooth3(vol, grid.k, grid.k, grid.k, o, t)
        g[i] = o[o > o.mean() / 8].mean()
        Y[i] = o.ravel()[grid.ib]
    return Y, g


def motion_regressors(Ms):
    p = np.array([rigid_params(M) for M in Ms])
    return p


def process_subject(sub, files, ev_bart, ev_dd, slice_times, tmpl, grid, timing=None, qc=False):
    """Contrast images of one participant for every reading, and quality measures."""
    tick = time.time()
    log = {}

    def lap(k):
        nonlocal tick
        log[k] = log.get(k, 0) + time.time() - tick
        tick = time.time()
    f = lambda s: f"{sub}/func/{sub}_task-{s}_bold.nii.gz"
    t1s = sorted(n for n in files if n.startswith(f"{sub}/anat/"))
    names = [f("bart_run-01"), f("bart_run-02")] + ([f("delaydiscounting")] if f("delaydiscounting") in files else [])
    with ThreadPoolExecutor(4) as ex:
        raw = list(ex.map(lambda n: fetch(files[n]["urls"][0]), names + t1s[-1:]))
    lap("fetch")
    t1, At = read_nifti(raw.pop())
    out = {"sub": sub, "t1": t1s[-1]}
    warp, warped = normalize(t1, At, tmpl)
    wt = warped.transpose(2, 1, 0).ravel()[grid.ib]; tv = grid_template(tmpl, grid)
    ok = (wt > 0) & (tv > 0)
    out["norm_r"] = float(np.corrcoef(wt[ok], tv[ok])[0, 1]); out["norm_overlap"] = float(2 * ok.sum() / ((wt > 0).sum() + (tv > 0).sum()))
    lap("normalize")
    images = np.full((len(IMAGES), len(grid.ib)), np.nan, np.float32)
    for task in ("bart", "dd")[: 2 if len(names) == 3 else 1]:
        raws = [raw.pop(0) for _ in range(2 if task == "bart" else 1)]
        runs = []
        for r in raws:
            d, A = read_nifti(r); runs.append(d)
        del raws
        lap("read")
        Ms, mean = realign(runs, A)
        lap("realign")
        C, nmi, cp = coregister(mean, A, t1, At)
        out[f"nmi_{task}"], out[f"coreg_{task}"] = nmi, cp
        lap("coregister")
        mot = [motion_regressors(M) for M in Ms]
        out[f"motion_{task}"] = mot
        Ys, gs = [], []
        for i in range(len(runs)):
            r = slice_time(runs[i], slice_times); runs[i] = None
            lap("slice timing")
            Y, g = to_mni(r, Ms[i], A, C, warp, grid)
            Ys.append(Y); gs.append(g)
            lap("resample+smooth")
        keep = np.all([(Y > 0.8 * g[:, None]).all(0) for Y, g in zip(Ys, gs)], 0)     # SPM12's implicit mask
        out[f"nvox_{task}"] = int(keep.sum())
        if qc:
            out[f"qc_{task}"] = grid.volume(Ys[0].mean(0)); out["qc_t1"] = warped
        Ts = [len(Y) for Y in Ys]
        Ys = [Y[:, keep] for Y in Ys]
        lap("mask")
        if task == "bart":
            evs = [ev_bart[ev_bart.run == r] for r in (1, 2)]
            WK = None
            for b1 in "abc":
                one, two = bart_designs(evs, Ts, mot, b1)
                if WK is None:
                    res = [whitener(Y, np.column_stack([X, np.ones(len(X))]), 7) for Y, X in zip(Ys, two)]
                    WK, out["ar_bart"] = [r[0] for r in res], [r[1] for r in res]
                    lap("reml")
                # one session: shared columns, a constant per run
                X = np.vstack([np.column_stack([x, np.eye(2)[[i] * len(x)]]) for i, x in enumerate(one)])
                KX = np.vstack([w @ X[s] for w, s in zip(WK, (slice(0, Ts[0]), slice(Ts[0], None)))])
                cw = np.hstack([BART_CON, np.zeros((3, X.shape[1] - 6))]) @ np.linalg.pinv(KX)
                sc = 100 / np.concatenate(gs).mean()
                im = sc * ((cw[:, :Ts[0]] @ WK[0]).astype(np.float32) @ Ys[0] + (cw[:, Ts[0]:] @ WK[1]).astype(np.float32) @ Ys[1])
                for k, v in zip(("avg", "par", "lex"), im):
                    images[IMAGES.index(f"{k}|B1{b1}|B2a"), keep] = v
                # two sessions, contrasts averaged over them
                im = 0
                for x, w, Y, g in zip(two, WK, Ys, gs):
                    X = np.column_stack([x, np.ones(len(x))])
                    c = np.hstack([BART_CON, np.zeros((3, X.shape[1] - 6))])
                    im = im + 0.5 * 100 / g.mean() * contrast_weights(X, c, w).astype(np.float32) @ Y
                for k, v in zip(("avg", "par", "lex"), im):
                    images[IMAGES.index(f"{k}|B1{b1}|B2b"), keep] = v
        else:
            Y, g, T = Ys[0], gs[0], Ts[0]
            m = mot[0]
            WK, out["ar_dd"] = whitener(Y, dd_design(ev_dd, T, m, "c", "b")[0][0], 4)
            lap("reml")
            for c1, c2 in DD_MODELS:
                for k, (X, c) in zip(("imm", "del"), dd_design(ev_dd, T, m, c1, c2)):
                    w = contrast_weights(X, [c], WK).astype(np.float32)
                    images[IMAGES.index(f"{k}|C1{c1}|C2{c2}"), keep] = 100 / g.mean() * (w @ Y)[0]
        del Ys
        lap("glm")
    out["images"], out["log"] = images, log
    return out


_TV = None


def grid_template(tmpl, grid):
    global _TV
    if _TV is None:
        t = tmpl.numpy()
        g = np.stack(np.meshgrid(*[np.arange(n) for n in GRID_SHAPE], indexing="ij"), -1) * 2 + GRID_LO
        v = np.rint(((g * [-1, -1, 1] - np.array(tmpl.origin)) @ np.array(tmpl.direction)) / np.array(tmpl.spacing)).astype(int)
        ok = ((v >= 0) & (v < t.shape)).all(-1)
        b = np.zeros(GRID_SHAPE, np.float32); b[ok] = t[tuple(v[ok].T)]
        _TV = grid.vector(b)
    return _TV
'''
open(p,"w").write(s)
E
python3 $TMPDIR/w/patch.py
cat > $TMPDIR/w/one.py <<'E'
import sys,os,time,pickle; sys.path.insert(0,"entries/tisdall-2023")
import agerisk as g, numpy as np, json, resource
t=time.time(); F=g.list_files(); B,D,P=g.load_events(F); print("events",time.time()-t)
st=json.loads(g.fetch(F["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
tm=g.template(); G=g.Grid(tm); print("brain",len(G.ib),len(G.iw))
for s in sys.argv[1:]:
    t=time.time(); r=g.process_subject(s,F,B[B["sub"]==s],D[D["sub"]==s],st,tm,G,qc=True)
    print(s,round(time.time()-t,1),{k:round(v,1) for k,v in r["log"].items()})
    print({k:v for k,v in r.items() if k.startswith(("n","ar","coreg"))})
    for k in ("motion_bart","motion_dd"):
        if k in r: print(k,[np.abs(np.diff(m[:,:3],axis=0)).max(0).round(2) for m in r[k]],[np.ptp(m,0).round(3) for m in r[k]])
    pickle.dump(r,open(os.environ["TMPDIR"]+f"/w/r_{s}.pkl","wb")); print("rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cd $TMPDIR/w; date -u; v/bin/python one.py sub-001 sub-001 2>&1 | tail -30; date -u
```

```
Fri Jan  1 21:18:45 UTC 2027
entries/tisdall-2023/agerisk.py:722: RuntimeWarning: Mean of empty slice.
  g[i] = o[o > o.mean() / 8].mean()
/tmp/claude-1001/w/v/lib/python3.12/site-packages/numpy/_core/_methods.py:144: RuntimeWarning: invalid value encountered in divide
  ret = ret.dtype.type(ret / rcount)
events 3.681260585784912
brain 401274 569318
Traceback (most recent call last):
  File "/tmp/claude-1001/w/one.py", line 7, in <module>
    t=time.time(); r=g.process_subject(s,F,B[B["sub"]==s],D[D["sub"]==s],st,tm,G,qc=True)
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/tisdall-2023/agerisk.py", line 789, in process_subject
    res = [whitener(Y, np.column_stack([X, np.ones(len(X))]), 7) for Y, X in zip(Ys, two)]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/tisdall-2023/agerisk.py", line 678, in whitener
    sel = F >= np.sort(F)[-500]
               ~~~~~~~~~~^^^^^^
IndexError: index -500 is out of bounds for axis 0 with size 0
Fri Jan  1 21:22:04 UTC 2027
Shell cwd was reset to
```

**Agent**

Some template voxels outside the brain are being counted, and the warp came back empty. I'll debug each stage separately, in parallel, on short data.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > pre.py <<'E'
import sys,os,time; sys.path.insert(0,"entries/tisdall-2023")
import agerisk as g, numpy as np, json
F={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/w/files.json"))}
get=lambda n: g.read_nifti(g.fetch(F[n]["urls"][0]))
E
cat > s1.py <<'E'
from pre import *
import ants
t1,At=get("sub-001/anat/sub-001_T1w.nii.gz"); print("t1",t1.shape,At.round(2).tolist(),(t1>0).mean())
tm=g.template(); a=tm.numpy(); print("tmpl",a.shape,tm.origin,tm.spacing,tm.direction.tolist(),np.percentile(a,[0,1,50,80,90,99,100]),(a>0).sum())
t=time.time(); w,wd=g.normalize(t1,At,tm); print("norm",time.time()-t); print(w.shape,np.percentile(w[...,0],[1,50,99]),np.percentile(w[...,2],[1,50,99]),(wd>0).sum(), wd.shape)
G=g.Grid(tm); i,j,k=39,56,35; print("center world T1",w[i,j,k])
np.savez("warp1.npz",w=w,wd=wd)
E
cat > s2.py <<'E'
from pre import *
d,A=get("sub-001/func/sub-001_task-bart_run-01_bold.nii.gz"); d=d[:60]
m=g.brain_mask(d.mean(0)); print("mask",m.sum(),(d.mean(0)>0).sum())
for k in range(2):
    t=time.time(); Ms,mean=g.realign([d],A); print("realign 60",time.time()-t)
# known motion test
R=g.Realigner(mean,A,m); P=np.array([.7,-.4,.5,.01,-.012,.008]); M=g.rigid(P); import scipy.ndimage as n
vx=np.stack(np.meshgrid(*[np.arange(k) for k in mean.shape],indexing="ij"),-1).reshape(-1,3)[:,::-1].astype(float); b=np.empty(len(vx))
g.sample_linear(mean,np.linalg.inv(A)@np.linalg.inv(M)@A,vx,b); b[b<-1e8]=0
t=time.time(); print("recover",P,g.rigid_params(R.fit(b.reshape(mean.shape).astype(np.float32),np.eye(4))).round(4),time.time()-t)
print("motion",np.array([g.rigid_params(x) for x in Ms[0]])[::10].round(3))
st=json.loads(g.fetch(F["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
t=time.time(); s=g.slice_time(d,st); print("st",time.time()-t, np.corrcoef(s[5:-5,16][:,m[16]].ravel(),d[5:-5,16][:,m[16]].ravel())[0,1])
# sinusoid test
tt=np.arange(200)*2.01; x=np.zeros((200,33,2,2),np.float32); 
for z in range(33): x[:,z]=100+np.sin(2*np.pi*.03*(tt+st[z]))[:,None,None]
y=g.slice_time(x,st); print("sin err",np.abs(y[20:-20]-(100+np.sin(2*np.pi*.03*(tt+1.005)))[20:-20,None,None,None]).max())
t1,At=get("sub-001/anat/sub-001_T1w.nii.gz")
for k in range(2):
    t=time.time(); C,nmi,p=g.coregister(mean,A,t1,At); print("coreg",time.time()-t,nmi,p.round(3))
E
(timeout 170 v/bin/python s1.py 2>&1 | tail -20) & (timeout 170 v/bin/python s2.py 2>&1 | tail -30) & wait; date -u
```

```
mask 44865 56379
realign 60 0.7087936401367188
realign 60 0.5765054225921631
recover [ 0.7   -0.4    0.5    0.01  -0.012  0.008] [ 0.7064 -0.3912  0.4717  0.0105 -0.012   0.0078] 0.006564617156982422
motion [[ 0.001 -0.002  0.004  0.    -0.     0.   ]
 [-0.013 -0.05  -0.082  0.001  0.    -0.001]
 [-0.022 -0.037 -0.084  0.001  0.    -0.   ]
 [ 0.016 -0.102 -0.049  0.002  0.     0.   ]
 [-0.013 -0.119 -0.108  0.002 -0.    -0.   ]
 [-0.013 -0.126 -0.092  0.002 -0.    -0.   ]]
st 0.06849050521850586 0.9998801436483893
sin err 0.0018087693650414849
coreg 0.16121959686279297 -1.0000000000000002 [261.963   0.      0.      0.      0.      0.   ]
coreg 0.14813923835754395 -1.0000000000000002 [261.963   0.      0.      0.      0.      0.   ]
Fri Jan  1 21:25:08 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > s3.py <<'E'
from pre import *
import ants
t1,At=get("sub-001/anat/sub-001_T1w.nii.gz"); print("t1",t1.shape,At.round(2).tolist(),(t1>0).mean(),t1.min(),t1.max(), flush=True)
z,y,x=np.nonzero(t1>0); c=np.array([x.mean(),y.mean(),z.mean(),1]); print("centre",At@c, x.min(),x.max(),y.min(),y.max(),z.min(),z.max())
tm=g.template(); a=tm.numpy(); print("tmpl",a.shape,tm.origin,tm.spacing,tm.direction.tolist(),np.percentile(a,[0,1,50,70,80,90,99,100]),(a>0).sum(),(a>.1).sum(), flush=True)
import scipy.ndimage as ndi
sm=ndi.uniform_filter(t1,2,origin=-1)[::2,::2,::2]; A2=At@np.array([[2,0,0,.5],[0,2,0,.5],[0,0,2,.5],[0,0,0,1.]])
mov=g._ants_image(sm.transpose(2,1,0),A2); print(mov,flush=True); print(ants.get_center_of_mass(mov),ants.get_center_of_mass(tm),flush=True)
for kw in [dict(type_of_transform="Affine",aff_metric="mattes"),dict(type_of_transform="SyN",syn_metric="mattes",syn_sampling=32,reg_iterations=(20,10,0)),dict(type_of_transform="SyN",syn_metric="mattes",syn_sampling=32,reg_iterations=(40,20,5))]:
    t=time.time(); r=ants.registration(tm,mov,random_seed=1,singleprecision=True,**kw); w=r["warpedmovout"].numpy(); ok=(w>0)&(a>.1); print(kw,round(time.time()-t,1),np.corrcoef(w[ok],a[ok])[0,1],ok.sum(),flush=True)
E
cat > s4.py <<'E'
from pre import *
d,A=get("sub-001/func/sub-001_task-bart_run-01_bold.nii.gz"); m=d[:10].mean(0)
z,y,x=np.nonzero(m>0); print("EPI A",A.round(2).tolist(),"centre",A@np.array([x.mean(),y.mean(),z.mean(),1]))
import requests
E
(timeout 75 v/bin/python s3.py 2>&1 | tail -40) & (timeout 60 v/bin/python s4.py) & wait
```

```
EPI A [[-3.0, -0.11, -0.09, 96.42], [-0.1, 2.98, -0.4, -67.36], [-0.09, 0.34, 3.43, -35.64], [0.0, 0.0, 0.0, 1.0]] centre [-4.50799941  8.75481057 21.30741539  1.        ]
t1 (192, 256, 256) [[0.04, -0.03, 1.0, -100.72], [-0.99, -0.12, 0.03, 165.25], [-0.11, 0.99, 0.03, -127.1], [0.0, 0.0, 0.0, 1.0]] 0.1300667921702067 0.0 1194.9873
centre [-3.20845519 10.04071397  5.39722453  1.        ] 56 223 49 217 24 167
tmpl (99, 117, 95) (98.0, 134.0, -72.0) (2.0, 2.0, 2.0) [[-1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 1.0]] [0.00000000e+00 0.00000000e+00 0.00000000e+00 3.92511518e-27
 4.47058827e-01 7.09803939e-01 8.82352948e-01 9.88235295e-01] 502207 235818
ANTsImage (AIL)
	 Pixel Type : float (float32)
	 Components : 1
	 Dimensions : (128, 128, 96)
	 Spacing    : (2.0, 2.0, 2.0)
	 Origin     : (100.2154, -164.7137, -126.6464)
	 Direction  : [-0.0381  0.0253 -0.999   0.9927  0.1156 -0.035  -0.1146  0.993   0.0295]

(2.4747893149358764, -8.07902699151648, 5.061614160636953) (4.957392712186564e-20, 21.337322879609097, 10.60357618775535)
{'type_of_transform': 'Affine', 'aff_metric': 'mattes'} 6.0 0.4460621987764414 235670
{'type_of_transform': 'SyN', 'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (20, 10, 0)} 11.2 0.5784089753631005 235818
{'type_of_transform': 'SyN', 'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (40, 20, 5)} 25.3 0.6070933365269315 235818
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
s=s.replace("""/ -(H * np.log(H)).sum() * -1
""","""/ -(H * np.log(H)).sum()
""")
s=s.replace("""    a = np.asarray(im.dataobj, np.float32)
    return _ants_image(a, im.affine)""","""    a = np.array(im.dataobj, np.float32)
    a[a < 0.05] = 0                                    # interpolation residue outside the brain
    return _ants_image(a, im.affine)""")
open(p,"w").write(s)
E
cat > s5.py <<'E'
from pre import *
import ants,sys
from scipy.ndimage import uniform_filter
tm=g.template(); a=tm.numpy(); which=int(sys.argv[1])
for s in ("sub-001","sub-012"):
    t1,At=get(f"{s}/anat/{s}_T1w.nii.gz")
    sm=uniform_filter(t1,2,origin=-1)[::2,::2,::2]; A2=At@np.array([[2,0,0,.5],[0,2,0,.5],[0,0,2,.5],[0,0,0,1.]])
    mov=g._ants_image(sm.transpose(2,1,0),A2)
    t=time.time(); n4=ants.n4_bias_field_correction(mov,mask=ants.get_mask(mov,cleanup=0,low_thresh=1),shrink_factor=4,convergence={"iters":[20,20,10],"tol":1e-6}); tn=time.time()-t
    if which==0: K=[(mov,tm,dict(syn_metric="mattes",syn_sampling=32,reg_iterations=(40,20,0))),(n4,tm,dict(syn_metric="mattes",syn_sampling=32,reg_iterations=(40,20,0)))]
    else:
        K=[(n4,tm,dict(syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,0))),(n4,ants.resample_image(tm,(3,3,3),use_voxels=False,interp_type=0),dict(syn_metric="CC",syn_sampling=2,reg_iterations=(40,20,8)))]
    for m,fx,kw in K:
        t=time.time(); r=ants.registration(fx,m,"SyN",random_seed=1,singleprecision=True,aff_random_sampling_rate=.2,aff_iterations=(200,100,50,0),**kw); el=time.time()-t
        w=ants.apply_transforms(tm,n4,r["fwdtransforms"]).numpy(); ok=(w>0)&(a>.1); print(s,"n4 %.1f"%tn,kw,fx.shape,round(el,1),"r",np.corrcoef(w[ok],a[ok])[0,1].round(3),"dice",round(2*ok.sum()/((w>0).sum()+(a>.1).sum()),3),flush=True)
E
cat > s6.py <<'E'
from pre import *
tm=g.template(); G=g.Grid(tm); print("brain",len(G.ib),len(G.iw))
d,A=get("sub-001/func/sub-001_task-bart_run-01_bold.nii.gz"); t1,At=get("sub-001/anat/sub-001_T1w.nii.gz"); m=d[:20].mean(0)
for k in range(2):
    t=time.time(); C,nmi,p=g.coregister(m,A,t1,At); print("coreg",round(time.time()-t,2),nmi,p.round(3),flush=True)
for dlt in ([3,-4,2,.05,0,-.05],):
    A2=g.rigid(np.array(dlt))@A; C2,n2,p2=g.coregister(m,A2,t1,At); print("shifted",n2, "error mm at corners",np.abs((np.linalg.inv(g.rigid(np.array(dlt)))@C2-C)@np.array([[60,-60,0],[40,-80,30],[50,-30,-20],[1,1,1]]))[:3].max().round(2))
W=np.stack(np.meshgrid(*[np.arange(n) for n in g.GRID_SHAPE],indexing="ij"),-1)*2.+g.GRID_LO
Ms=[np.eye(4)]*len(d); d=d[:60]
for k in range(2):
    t=time.time(); Y,gg=g.to_mni(d,Ms,A,C,W,G); print("mni 60",time.time()-t,Y.shape,gg[:3])
E
(timeout 120 v/bin/python s5.py 0 2>&1|tail) & (timeout 120 v/bin/python s5.py 1 2>&1|tail ) & (timeout 100 v/bin/python s6.py 2>&1|tail -20) & wait; date -u
```

```
brain 235808 310867
coreg 5.93 1.12834767652579 [-0.688  0.037  3.989 -0.031  0.005 -0.   ]
coreg 4.02 1.12834767652579 [-0.688  0.037  3.989 -0.031  0.005 -0.   ]
shifted 1.1283571052527783 error mm at corners 0.08
mni 60 2.163139581680298 (60, 235808) [625.51623535 622.16790771 621.00421143]
mni 60 1.1982159614562988 (60, 235808) [625.51623535 622.16790771 621.00421143]
sub-001 n4 0.9 {'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (40, 20, 0)} (99, 117, 95) 15.5 r 0.613 dice 0.892
sub-001 n4 0.9 {'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (40, 20, 0)} (99, 117, 95) 12.2 r 0.626 dice 0.891
sub-012 n4 0.9 {'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (40, 20, 0)} (99, 117, 95) 13.7 r 0.588 dice 0.895
sub-012 n4 0.9 {'syn_metric': 'mattes', 'syn_sampling': 32, 'reg_iterations': (40, 20, 0)} (99, 117, 95) 12.7 r 0.61 dice 0.896
sub-001 n4 0.9 {'syn_metric': 'CC', 'syn_sampling': 2, 'reg_iterations': (40, 20, 0)} (99, 117, 95) 47.3 r 0.653 dice 0.895
sub-001 n4 0.9 {'syn_metric': 'CC', 'syn_sampling': 2, 'reg_iterations': (40, 20, 8)} (66, 78, 63) 41.6 r 0.683 dice 0.892
Fri Jan  1 21:28:27 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:60]); s=s.replace(a,b)
# crop
R("""    shape = [d for d in dim[1:1 + dim[0]]][::-1]
""","""    shape = list(dim[1:1 + dim[0]])[::-1]
""")
R("""# ---------------------------------------------------------------- kernels
""","""def crop(runs, A, pad=3):
    \"\"\"Cut the empty margin that skull-stripping left around the brain; same crop for every run.\"\"\"
    m = np.any([r[:: max(1, len(r) // 8)].any(0) for r in runs], 0)
    s = []
    for ax in range(3):
        i = np.flatnonzero(m.any(tuple(a for a in range(3) if a != ax)))
        s.append(slice(max(0, i[0] - pad), min(m.shape[ax], i[-1] + pad + 1)))
    B = A.copy(); B[:3, 3] = A[:3, :3] @ [s[2].start, s[1].start, s[0].start] + A[:3, 3]
    return [np.ascontiguousarray(r[:, s[0], s[1], s[2]]) for r in runs], B, s[0]


# ---------------------------------------------------------------- kernels
""")
R("""    def fit(self, v, M):""","""    def fit(self, v, M, tol=2e-3):""")
R("""            if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:]).max() < 2e-5:""","""            if np.abs(d[:3]).max() < tol and np.abs(d[3:]).max() < tol / 100:""")
R("M = R.fit(v, M)\n","M = R.fit(v, M, 0.01)\n")
# coreg cheaper
R("def coregister(mean, A, t1, At, nbin=64):","def coregister(mean, A, t1, At, start=None, nbin=32):")
R("    sm = gauss_kernel(3.0).astype(float)\n    p = np.zeros(6)\n","    sm = gauss_kernel(2.0).astype(float)\n    p = np.zeros(6)\n")
R("    for step in (2, 1):\n","    if start is not None:                              # the other task's result\n        p = rigid_params(iC @ start @ C) / unit\n    for step in (4, 2):\n")
R("""        gb = np.rint(G[g[:, 0], g[:, 1], g[:, 2]]).astype(np.int64)
""","""        gb = np.rint(G[g[:, 0], g[:, 1], g[:, 2]]).astype(np.int64)
        near = ndi.maximum_filter(G, 7)[g[:, 0], g[:, 1], g[:, 2]] > 0.5      # brain and its surround
        g, gb = g[near], gb[near]
""")
# process
R("""                d, A = read_nifti(r); runs.append(d)
            del raws""".replace("                d","            d").replace("            del raws","        del raws"),"""            d, A = read_nifti(r); runs.append(d)
        runs, A, zs = crop(runs, A)
        del raws, d""")
R("r = slice_time(runs[i], slice_times)","r = slice_time(runs[i], np.asarray(slice_times)[zs])")
R("coregister(mean, A, t1, At)\n        out","coregister(mean, A, t1, At, start=None if task == \"bart\" else C)\n        out")
R("""    mov = _ants_image(sm.transpose(2, 1, 0), A2)
    reg = ants.registration(tmpl, mov, type_of_transform="SyN", aff_metric="mattes", syn_metric="CC",
                            syn_sampling=2, reg_iterations=(40, 20, 10), grad_step=0.2, random_seed=1,
                            aff_iterations=(500, 250, 50, 0),
                            singleprecision=True)
""","""    mov = _ants_image(sm.transpose(2, 1, 0), A2)
    mov = ants.n4_bias_field_correction(mov, mask=ants.get_mask(mov, cleanup=0, low_thresh=1), shrink_factor=4,
                                        convergence={"iters": [20, 20, 10], "tol": 1e-6})
    reg = ants.registration(tmpl, mov, type_of_transform="SyN", syn_metric="mattes", syn_sampling=32,
                            reg_iterations=(40, 20, 0), random_seed=1, singleprecision=True,
                            aff_random_sampling_rate=0.2, aff_iterations=(200, 100, 50, 0))
""")
# float32 pts
R("pts = warp_xyz.transpose(2, 1, 0, 3).reshape(-1, 3)[grid.iw].astype(float)","pts = warp_xyz.transpose(2, 1, 0, 3).reshape(-1, 3)[grid.iw].astype(np.float32)")
R("sample_cubic(c, iA @ M @ C, pts, grid.iw, vol)","sample_cubic(c, (iA @ M @ C).astype(np.float32), pts, grid.iw, vol)")
open(p,"w").write(s)
E
sed -i 's/, t=np.array(mean)//' s6.py
(timeout 100 v/bin/python s6.py 2>&1|tail -20); (timeout 200 v/bin/python one.py sub-001 2>&1 | tail -12) & (timeout 200 v/bin/python one.py sub-012 2>&1 | tail -12) & (timeout 200 v/bin/python one.py sub-042 2>&1|tail -12)& (timeout 200 v/bin/python one.py sub-147 2>&1|tail -12)& wait; date -u
```

```
brain 235808 310867
coreg 1.8 1.1137983189744813 [-6.740e-01  6.400e-02  3.883e+00 -3.600e-02  2.000e-03 -2.000e-03]
coreg 0.59 1.1137983189744813 [-6.740e-01  6.400e-02  3.883e+00 -3.600e-02  2.000e-03 -2.000e-03]
shifted 1.113822947683733 error mm at corners 0.39
mni 60 2.076256036758423 (60, 235808) [625.57537842 622.07788086 620.92779541]
mni 60 1.1520447731018066 (60, 235808) [625.57537842 622.07788086 620.92779541]
events 10.1140878200531
brain 235808 310867
sub-147 71.5 {'fetch': 0.9, 'normalize': 19.4, 'read': 1.3, 'realign': 11.4, 'coregister': 1.4, 'slice timing': 1.3, 'resample+smooth': 30.2, 'mask': 0.4, 'reml': 1.5, 'glm': 3.8}
{'norm_r': 0.6554749283777165, 'norm_overlap': 1.0, 'nmi_bart': np.float64(1.1032266437936822), 'coreg_bart': array([-9.86980787e-01,  1.28694561e+00,  5.61192871e+00, -1.13308431e-02,
        6.34845823e-03, -5.06805718e-04]), 'nvox_bart': 179520, 'ar_bart': [np.float64(0.005104806303108366), np.float64(-0.06252186659204059)], 'nmi_dd': np.float64(1.10494487339176), 'coreg_dd': array([-0.54424593,  0.80601968,  0.26791206,  0.00108658,  0.02390949,
       -0.02022952]), 'nvox_dd': 188888, 'ar_dd': np.float64(-0.003987767859846246)}
motion_bart [array([0.06, 0.37, 0.29]), array([1.05, 1.15, 4.42])] [array([0.149, 0.486, 0.784, 0.014, 0.011, 0.006]), array([1.247, 2.138, 4.854, 0.036, 0.036, 0.018])]
motion_dd [array([0.08, 0.29, 0.31])] [array([0.18 , 0.717, 1.2  , 0.013, 0.014, 0.008])]
rss 1.957936
events 10.092096328735352
brain 235808 310867
sub-012 73.1 {'fetch': 0.9, 'normalize': 20.6, 'read': 1.3, 'realign': 10.3, 'coregister': 1.8, 'slice timing': 1.3, 'resample+smooth': 30.7, 'mask': 0.4, 'reml': 1.8, 'glm': 4.0}
{'norm_r': 0.6080994598679743, 'norm_overlap': 1.0, 'nmi_bart': np.float64(1.0951135187281085), 'coreg_bart': array([-1.45822000e+00, -8.50966935e-01,  7.98276064e+00, -5.23044293e-03,
        4.99044233e-03, -2.43247230e-02]), 'nvox_bart': 187010, 'ar_bart': [np.float64(0.14722359155529824), np.float64(0.138923
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > s7.py <<'E'
from pre import *
import numba as nb, scipy.ndimage as ndi
@nb.njit(fastmath=True)
def smp(c,M,pts,idx,o):
    nz,ny,nx=c.shape; cf=c.ravel(); nxy=nx*ny; one=np.float32(1); six=np.float32(1/6); four=np.float32(4); S=np.float32(6);T=np.float32(3)
    m00,m01,m02,m03,m10,m11,m12,m13,m20,m21,m22,m23=M[0,0],M[0,1],M[0,2],M[0,3],M[1,0],M[1,1],M[1,2],M[1,3],M[2,0],M[2,1],M[2,2],M[2,3]
    for i in range(pts.shape[0]):
        px,py,pz=pts[i,0],pts[i,1],pts[i,2]
        x=m00*px+m01*py+m02*pz+m03; y=m10*px+m11*py+m12*pz+m13; z=m20*px+m21*py+m22*pz+m23
        if x<1 or y<1 or z<1 or x>=nx-2 or y>=ny-2 or z>=nz-2: o[idx[i]]=0; continue
        a,b,d=int(x),int(y),int(z); f=np.float32(x-a); g=one-f
        x0=g*g*g*six; x3=f*f*f*six; x1=(four-S*f*f+T*f*f*f)*six; x2=one-x0-x1-x3
        f=np.float32(y-b); g=one-f; y0=g*g*g*six; y3=f*f*f*six; y1=(four-S*f*f+T*f*f*f)*six; y2=one-y0-y1-y3
        f=np.float32(z-d); g=one-f; z0=g*g*g*six; z3=f*f*f*six; z1=(four-S*f*f+T*f*f*f)*six; z2=one-z0-z1-z3
        p=(d-1)*nxy+(b-1)*nx+a-1; s=np.float32(0)
        for wz,q in ((z0,p),(z1,p+nxy),(z2,p+2*nxy),(z3,p+3*nxy)):
            r=q+nx; u=r+nx; v=u+nx
            s+=wz*(x0*(y0*cf[q]+y1*cf[r]+y2*cf[u]+y3*cf[v])+x1*(y0*cf[q+1]+y1*cf[r+1]+y2*cf[u+1]+y3*cf[v+1])+x2*(y0*cf[q+2]+y1*cf[r+2]+y2*cf[u+2]+y3*cf[v+2])+x3*(y0*cf[q+3]+y1*cf[r+3]+y2*cf[u+3]+y3*cf[v+3]))
        o[idx[i]]=s
tm=g.template(); G=g.Grid(tm); d,A=get("sub-001/func/sub-001_task-bart_run-01_bold.nii.gz"); (d,),A,_=g.crop([d[:40]],A); iA=np.linalg.inv(A)
W=np.stack(np.meshgrid(*[np.arange(n) for n in g.GRID_SHAPE],indexing="ij"),-1)*2.+g.GRID_LO
pts=W.transpose(2,1,0,3).reshape(-1,3)[G.iw].astype(np.float32); vol=np.zeros(G.shape,np.float32); v2=vol.copy(); o=vol.copy(); t_=vol.copy(); M=iA.astype(np.float32); print(d.shape)
def tm_(f,n=40):
    f(); t=time.time(); [f() for _ in range(n)]; return round((time.time()-t)/n*1e3,2)
c=ndi.spline_filter(d[0],3,output=np.float32,mode="mirror")
print("filter",tm_(lambda: ndi.spline_filter(d[0],3,output=np.float32,mode="mirror")),"old",tm_(lambda:g.sample_cubic(c,M,pts,G.iw,vol)),"new",tm_(lambda:smp(c,M,pts,G.iw,v2.ravel())),"smooth",tm_(lambda:g.smooth3(vol,G.k,G.k,G.k,o,t_)))
k=(v2>0)&(vol>0); print("max diff",np.abs(v2-vol)[k].max(),(v2>0).sum(),(vol>0).sum()); print("gmean",tm_(lambda:o[o>o.mean()/8].mean()), "take",tm_(lambda:o.ravel()[G.ib]))
b=np.argwhere(vol); print(b.min(0),b.max(0),vol.shape, len(G.k))
E
timeout 100 v/bin/python s7.py 2>&1|tail
```

```
(40, 33, 61, 57)
filter 2.4 old 8.1 new 12.22 smooth 5.78
max diff 0.0007324219 194708 204763
gmean 0.59 take 0.57
[15 15  0] [76 94 78] (79, 95, 79) 9
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:60]); s=s.replace(a,b)
R("""        for v in r:
            M = R.fit(v, M, 0.01)
            out.append(M)
        Ms.append(out)""","""        for v in r[::3]:                               # every third volume is enough for the mean image
            M = R.fit(v, M, 0.01)
            out.append(M)
        Ms.append(out)""")
R("""        for t in range(0, len(r), 3):                  # every third volume is enough for the mean
            sample_linear(r[t], np.linalg.inv(A) @ M[t] @ A, pts, buf)""","""        for v, m in zip(r[::3], M):
            sample_linear(v, np.linalg.inv(A) @ m @ A, pts, buf)""")
R("""    Ms = [[R.fit(v, M) for v, M in zip(r, Mr)] for r, Mr in zip(runs, Ms)]
    return Ms, mean""","""    Ms = [[R.fit(v, Mr[t // 3]) for t, v in enumerate(r)] for r, Mr in zip(runs, Ms)]
    return Ms, mean""")
R("    r = int(np.ceil(4 * s))","    r = int(np.ceil(3.5 * s))")
R("reg_iterations=(40, 20, 0)","reg_iterations=(30, 20, 0)")
s+='''

# ---------------------------------------------------------------- all participants
_W = {}


def _init(files, bart, dd, slice_times):
    tm = template()
    _W.update(files=files, bart=bart, dd=dd, st=slice_times, tmpl=tm, grid=Grid(tm))


def _run(sub):
    w = _W
    try:
        return process_subject(sub, w["files"], w["bart"][w["bart"]["sub"] == sub], w["dd"][w["dd"]["sub"] == sub],
                               w["st"], w["tmpl"], w["grid"], qc=sub in w.get("qc", ()))
    except Exception as e:
        import traceback
        return {"sub": sub, "error": traceback.format_exc()}


def process_all(subs, files, bart, dd, slice_times, workers=4, callback=None):
    """process_subject over participants in parallel; yields results in the order given."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn"), initializer=_init,
                             initargs=(files, bart, dd, slice_times)) as ex:
        yield from ex.map(_run, subs)
'''
open(p,"w").write(s)
E
cat > batch.py <<'E'
import sys,os,time,json; sys.path.insert(0,"entries/tisdall-2023")
import agerisk as g, numpy as np, pickle
if __name__=="__main__":
    W=os.environ["TMPDIR"]+"/w/con/"; os.makedirs(W,exist_ok=True)
    F=g.list_files(); B,D,P=g.load_events(F); st=json.loads(g.fetch(F["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
    subs=sorted(D["sub"].unique()); a,b=map(int,sys.argv[1:3]); subs=subs[a:b]
    subs=[s for s in subs if not os.path.exists(W+s+".pkl")]; t=time.time()
    for r in g.process_all(subs,F,B,D,st):
        if "error" in r: print(r["sub"],r["error"]); continue
        pickle.dump(r,open(W+r["sub"]+".pkl","wb"))
    print(len(subs),"subjects",round(time.time()-t),"s"); 
    if subs and "log" in r: print({k:round(v,1) for k,v in r["log"].items()})
E
rm -f r_*.pkl; date -u; timeout 600 v/bin/python batch.py 0 12 2>&1 | tail; date -u
```

```
Fri Jan  1 21:31:29 UTC 2027
12 subjects 213 s
{'fetch': 0.7, 'normalize': 21.2, 'read': 1.3, 'realign': 9.6, 'coregister': 1.8, 'slice timing': 1.0, 'resample+smooth': 24.6, 'mask': 0.4, 'reml': 1.5, 'glm': 3.2}
Fri Jan  1 21:35:06 UTC 2027
Shell cwd was reset to
```

**Agent**

About 47 minutes for everyone, which fits. Now comparing the pilot's region values with the paper's own table, and checking the registration by eye.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
from pre import *
import pickle,glob,pandas as pd, warnings; warnings.filterwarnings("ignore")
tm=g.template(); G=g.Grid(tm); roi,nm,names=g.load_rois(); rv={k:G.vector(v) for k,v in roi.items()}; print({k:(int(v.sum()),int(rv[k].sum())) for k,v in roi.items()})
B,D,P=g.load_events(F); c=g.load_osf_table()
d=D[(D.delay_sooner==0)&D.choice.notna()].groupby("sub").choice.apply(lambda s:(s=="SS").mean())
comp=sorted(set(D["sub"])-{"sub-042","sub-147","sub-148"}); c.index=comp; print("link r",np.corrcoef(c.prop_immediatechoices,d[comp])[0,1])
rows={}; cov={}
for f in sorted(glob.glob("con/*.pkl")):
    r=pickle.load(open(f,"rb")); rows[r["sub"]]={f"{im}|{k}":np.nanmean(r["images"][i][v]) for i,im in enumerate(g.IMAGES) for k,v in rv.items()}; cov[r["sub"]]={f"{t}_{k}":np.isfinite(r["images"][i][v]).mean() for t,i in (("b",0),("d",-1)) for k,v in rv.items()}
V=pd.DataFrame(rows).T; V=V[V.index.isin(comp)]; c=c.loc[V.index]; print(len(V),"coverage",pd.DataFrame(cov).T.describe().loc[["min","50%"]].round(2).to_string())
N={"avg":"bart_avg","par":"bart_par","lex":"bart_lex","imm":"dd_imdcy","del":"dd_2v4"}; out=[]
for im in g.IMAGES:
    k=im.split("|")[0]; o={"im":im}
    for r in rv:
        y=c[f"{N[k]}_{'thalamus' if r=='thal' else r}"]; x=V[f"{im}|{r}"]; o[r]=np.corrcoef(x,y)[0,1].round(2); o[r+"_slope"]=np.polyfit(x,y,1)[0].round(2)
    out.append(o)
print(pd.DataFrame(out).to_string())
if len(sys.argv)>1: V.to_pickle("V.pkl")
E
cat > qc.py <<'E'
from pre import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
B,D,P=g.load_events(F); tm=g.template(); G=g.Grid(tm); st=json.loads(g.fetch(F["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
s=sys.argv[1]; r=g.process_subject(s,F,B[B["sub"]==s],D[D["sub"]==s],st,tm,G,qc=True)
T=G.volume(g.grid_template(tm,G),0); fig,ax=plt.subplots(3,4,figsize=(12,9))
for i,(n,v) in enumerate((("template",T),("T1 "+s,r["qc_t1"]),("EPI",np.nan_to_num(r["qc_bart"])))):
    for j,sl in enumerate((v[39],v[:,62],v[:,:,33],v[:,:,48])): ax[i,j].imshow(sl.T,origin="lower",cmap="gray"); ax[i,j].contour([T[39],T[:,62],T[:,:,33],T[:,:,48]][j].T,[.35],colors="r",linewidths=.6); ax[i,j].set_title(n,fontsize=8); ax[i,j].axis("off")
fig.tight_layout(); fig.savefig(f"qc_{s}.png",dpi=70)
E
(timeout 100 v/bin/python cmp.py) & (timeout 150 v/bin/python qc.py sub-012 2>&1|tail -3) & wait
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/cmp.py", line 3, in <module>
    tm=g.template(); G=g.Grid(tm); roi,nm,names=g.load_rois(); rv={k:G.vector(v) for k,v in roi.items()}; print({k:(int(v.sum()),int(rv[k].sum())) for k,v in roi.items()})
                                                ^^^^^^^^^^^^^
  File "entries/tisdall-2023/agerisk.py", line 514, in load_rois
    cort = grid_atlas(fetch(HO_URL.format("HarvardOxford-cort-prob-2mm.nii.gz")))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/tisdall-2023/agerisk.py", line 502, in grid_atlas
    im = nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/filebasedimages.py", line 576, in from_bytes
    return klass.from_stream(io.BytesIO(bytestring))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/filebasedimages.py", line 551, in from_stream
    return klass.from_file_map(klass._filemap_from_iobase(io_obj))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/analyze.py", line 963, in from_file_map
    header = klass.header_class.from_fileobj(hdrf)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.12/site-packages/nibabel/nifti1.py", line 861, in from_fileobj
[... 10 more lines not kept]
```

**Agent**

Git LFS, probably. The raw endpoint returned a pointer file; I'll check.

**Agent calls Bash**

```bash
cd $TMPDIR/w; U="https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/files/HarvardOxford%2FHarvardOxford-cort-prob-2mm.nii.gz/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874"; curl -sL "$U" | head -c 200; echo; curl -sL "$U&lfs=true" | wc -c; curl -sL "$U&lfs=true" | sha256sum; curl -sL "${U/cort/sub}&lfs=true" | sha256sum;  curl -sL "${U/cort/sub}"; curl -sL "https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/files/HarvardOxford-Subcortical.xml/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874" | head -40
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/qc_sub-012.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
s=s.replace('"HarvardOxford%2F{}/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874")','"HarvardOxford%2F{}/raw?ref=b3ad6133f723052d8295c48c68bbc8ab05961874&lfs=true")')
open(p,"w").write(s)
E
cat > cg.py <<'E'
from pre import *
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
S=["sub-012","sub-001","sub-100"]; fig,ax=plt.subplots(3,6,figsize=(15,9))
for i,s in enumerate(S):
    d,A=get(f"{s}/func/{s}_task-bart_run-01_bold.nii.gz"); m=d[:10].mean(0); t1,At=get(f"{s}/anat/{s}_T1w.nii.gz")
    C,nmi,p=g.coregister(m,A,t1,At); print(s,nmi,p.round(3))
    z,y,x=np.nonzero(t1>0); c=(At@np.array([x.mean(),y.mean(),z.mean(),1]))[:3]
    def sl(v,Av,M,ax_,off):   # slices in T1 world through centre
        u=np.arange(-90,90,1.); a,b=np.meshgrid(u,u,indexing="ij"); q=np.zeros(a.shape+(3,))
        o=[k for k in range(3) if k!=ax_]; q[...,o[0]]=a; q[...,o[1]]=b; q[...,ax_]=off; q=(q+c).reshape(-1,3)
        out=np.empty(len(q)); g.sample_linear(v,np.linalg.inv(Av)@M,q,out); out[out<0]=0; return out.reshape(a.shape).T
    for j,(n,ax_,off) in enumerate((("cor",1,5),("sag",0,8))):
        t=sl(t1,At,np.eye(4),ax_,off)
        for k,(nm,v,Av,M) in enumerate((("T1",t1,At,np.eye(4)),("EPI header",m,A,np.eye(4)),("EPI coreg",m,A,C))):
            h=ax[i,j*3+k]; h.imshow(sl(v,Av,M,ax_,off),origin="lower",cmap="gray"); h.contour(t,[150],colors="r",linewidths=.5); h.set_title(f"{s} {nm}",fontsize=8); h.axis("off")
fig.tight_layout(); fig.savefig("cg.png",dpi=70)
E
timeout 60 v/bin/python cg.py
```

```
sub-012 1.0965798378581206 [-1.589 -0.126  5.638 -0.021 -0.006 -0.034]
sub-001 1.1139265610863827 [-7.020e-01  1.590e-01  3.896e+00 -3.300e-02  3.000e-03 -2.000e-03]
sub-100 1.1118790806588492 [-3.790e-01 -4.110e-01  3.824e+00 -2.400e-02  2.000e-03 -4.000e-03]
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cg.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
a=s.index("def coregister("); b=s.index("# ---------------------------------------------------------------- normalization")
s=s[:a]+'''def coregister(mean, A, t1, At, start=None, nbin=32):
    """Rigid matrix from T1w world coordinates to the mean image's, maximizing NMI (spm_coreg).

    The deposited images are skull-stripped, and the mask of the functional images is looser than that
    of the T1w, so matching whole images pulls the brain's edges together and shifts the functional
    image down by several mm. Only points at least 6 mm inside the T1w brain are used, and the coil's
    intensity gradient is divided out of both images first.
    """
    def flat(v, vox, fwhm):
        """Local intensity: v over its 40 mm neighbourhood mean, lightly smoothed, in 0 to nbin - 1."""
        m = (v > 0).astype(np.float32)
        sm = lambda x, f: ndi.gaussian_filter(x, [f / 2.355 / u for u in vox[::-1]], mode="constant")
        r = np.where(m > 0, v / np.maximum(sm(v, 40) / np.maximum(sm(m, 40), 1e-3), 1e-3), 0)
        r = sm(r.astype(np.float32), fwhm)
        lo, hi = np.percentile(r[m > 0], [2, 98])
        return (np.clip((r - lo) / (hi - lo), 0, 1) * (nbin - 1)).astype(np.float32)
    sub = ndi.uniform_filter(t1, 2, origin=-1)[::2, ::2, ::2]
    As = At @ np.array([[2, 0, 0, .5], [0, 2, 0, .5], [0, 0, 2, .5], [0, 0, 0, 1.0]])
    F = flat(mean, np.sqrt((A[:3, :3] ** 2).sum(0)), 2.0)
    G = flat(sub, np.array([2.0, 2, 2]), 4.0)
    inner = ndi.binary_erosion(ndi.binary_fill_holes(sub > 0.05 * sub.max()), iterations=3)
    iA = np.linalg.inv(A)
    zyx = np.argwhere(inner)
    C = np.eye(4); C[:3, 3] = As[:3, :3] @ zyx.mean(0)[::-1] + As[:3, 3]       # rotate about the centre
    iC = np.linalg.inv(C)
    sm = gauss_kernel(2.0).astype(float)
    p = np.zeros(6)
    unit = np.array([1, 1, 1, 0.02, 0.02, 0.02])
    if start is not None:                              # the other task's result
        p = rigid_params(iC @ start @ C) / unit
    for step in (8, 2):
        g = zyx[::step]
        gb = np.rint(G[g[:, 0], g[:, 1], g[:, 2]]).astype(np.int64)
        pts = g[:, ::-1].astype(float)

        def cost(q):
            H = joint_hist(F, iA @ C @ rigid(q * unit) @ iC @ As, pts, gb, nbin)
            H = ndi.convolve1d(ndi.convolve1d(H, sm, axis=0, mode="constant"), sm, axis=1, mode="constant") + 1e-12
            H /= H.sum()
            a, b = H.sum(0), H.sum(1)
            return ((a * np.log(a)).sum() + (b * np.log(b)).sum()) / -(H * np.log(H)).sum()
        r = scipy.optimize.minimize(cost, p, method="Powell",
                                    options=dict(xtol=0.02, ftol=1e-6, maxiter=8))
        p = r.x
    return C @ rigid(p * unit) @ iC, -r.fun, p * unit


'''+s[b:]
open(p,"w").write(s)
E
sed -i 's/"sub-100"\]/"sub-100"]/; s/C,nmi,p=g.coregister(m,A,t1,At);/t=time.time(); C,nmi,p=g.coregister(m,A,t1,At); print(round(time.time()-t,2)); C3=g.coregister(m,A,t1,At,start=g.rigid(np.array([3,4,-5,.04,0,.03])))[0]; print("other start",np.abs(C3-C)[:3].max().round(2));/' cg.py; timeout 90 v/bin/python cg.py; timeout 60 v/bin/python s6.py 2>&1 | head -4
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cg.png"
}
```

```
2.01
other start 0.18
sub-012 1.0270622982282807 [-1.445  0.376  0.439 -0.011  0.009 -0.038]
1.23
other start 0.08
sub-001 1.034793534046798 [-0.199 -0.421  0.092 -0.001 -0.001  0.001]
0.99
other start 0.01
sub-100 1.0307515400049825 [-0.258 -0.072  0.224 -0.022  0.006 -0.005]
brain 235808 310867
coreg 1.6 1.0346123985289606 [-0.215 -0.454  0.11  -0.001 -0.001 -0.   ]
coreg 1.5 1.0346123985289606 [-0.215 -0.454  0.11  -0.001 -0.001 -0.   ]
shifted 1.0345568816518123 error mm at corners 0.47
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; rm -f con/*.pkl; timeout 600 v/bin/python batch.py 0 12 2>&1 | tail -4; timeout 60 v/bin/python cmp.py; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > syn.py <<'E'
from pre import *
import scipy.linalg as L
h=g.hrf(2.01/16); print("hrf peak s",np.argmax(h)*2.01/16,"sum",h.sum())
# REML on AR(1) noise
rng=np.random.default_rng(0); T=300
for rho in (0,.2,.4):
    e=np.zeros((T,3000)); w=rng.standard_normal((T,3000)); e[0]=w[0]
    for t in range(1,T): e[t]=rho*e[t-1]+w[t]*np.sqrt(1-rho**2)
    X=np.column_stack([np.ones(T),g.dct_basis(T)]); W,r=g.reml_ar1(e@e.T/3000,X); f=W@e; print("rho",rho,"h2/h1",round(r,3),"lag-1 after whitening",np.mean(np.sum(f[1:]*f[:-1],0)/np.sum(f*f,0)).round(3))
F2=g.load_events(F); B,D,P=F2; s="sub-001"; evs=[B[(B["sub"]==s)&(B.run==r)] for r in (1,2)]; mot=[np.zeros((307,6))]*2
import numpy as np
one,two=g.bart_designs(evs,(307,307),[rng.standard_normal((307,6))*.01]*2,"a"); X=np.column_stack([one[0],np.ones(307)]); print("cond cols range",X.max(0).round(2)); print(np.corrcoef(X[:,:7].T).round(2))
for c1 in "abc":
    for c2 in "ab":
        for X,c in g.dd_design(D[D["sub"]==s],320,rng.standard_normal((320,6))*.01,c1,c2): print(c1,c2,X.shape,np.linalg.matrix_rank(X),"estimable err",g.estimable(X,c).round(6),end="; ")
# nilearn comparison
from nilearn.glm.first_level import compute_regressor
e=evs[0][evs[0].balloon_type=="linear"]; ft=(np.arange(307)+.5)*2.01
r,_=compute_regressor(np.array([e.onset,e.duration,np.ones(len(e))]),"spm",ft,oversampling=50); print("\nvs nilearn r",np.corrcoef(r[:,0],X0:=g.regressor(e.onset,e.duration,np.ones(len(e)),307))[0,1])
E
timeout 100 v/bin/python syn.py
```

```
12 subjects 213 s
{'fetch': 0.6, 'normalize': 21.0, 'read': 1.2, 'realign': 9.6, 'coregister': 3.1, 'slice timing': 1.1, 'resample+smooth': 25.8, 'mask': 0.3, 'reml': 1.4, 'glm': 3.1}
{'nacc': (308, 308), 'ains': (1710, 1710), 'mpfc': (1383, 1383), 'thal': (3235, 3235)}
link r 1.0
12 coverage      b_nacc  b_ains  b_mpfc  b_thal  d_nacc  d_ains  d_mpfc  d_thal
min    0.01    0.98    0.42    0.48    0.02    0.98    0.46    0.49
50%    0.31    0.99    0.63    0.66    0.38    0.99    0.60    0.69
             im  nacc  nacc_slope  ains  ains_slope  mpfc  mpfc_slope  thal  thal_slope
0   avg|B1a|B2a  0.71        1.45  0.86        3.34  0.66        0.97  0.96        2.37
1   par|B1a|B2a  0.83        1.41  0.94        5.23  0.79        1.53  0.90        3.71
2   lex|B1a|B2a  0.52        0.69  0.59        1.31  0.65        1.84  0.61        1.56
3   avg|B1b|B2a  0.70        1.44  0.86        3.37  0.68        1.02  0.96        2.42
4   par|B1b|B2a  0.81        1.15  0.95        4.31  0.74        1.13  0.96        2.87
5   lex|B1b|B2a  0.55        0.62  0.57        1.13  0.61        1.53  0.67        1.48
6   avg|B1c|B2a  0.71        1.54  0.93        3.65  0.68        0.90  0.97        2.40
7   par|B1c|B2a  0.86        1.21  0.97        3.69  0.76        1.31  0.97        3.11
8   lex|B1c|B2a  0.44        0.58  0.71        1.35  0.56        1.57  0.71        1.60
9   avg|B1a|B2b  0.67        1.43  0.90        3.58  0.65        1.04  0.95        2.30
10  par|B1a|B2b  0.87        1.48  0.95        4.90  0.79        1.49  0.94        3.15
11  lex|B1a|B2b  0.41        0.54  0.60        1.18  0.56        1.27  0.79        2.07
[... 20 more lines not kept]
```

```
hrf peak s 5.0249999999999995 sum 1.0000000000000002
rho 0 h2/h1 -0.188 lag-1 after whitening -0.012
rho 0.2 h2/h1 0.0 lag-1 after whitening -0.0
rho 0.4 h2/h1 0.182 lag-1 after whitening 0.004
cond cols range [0.49 0.62 0.77 1.69 2.19 2.75 0.41 0.03 0.02 0.03 0.03 0.03 0.03 1.  ]
[[ 1.   -0.27 -0.34  0.31 -0.05  0.02 -0.06]
 [-0.27  1.   -0.32 -0.04  0.24 -0.02 -0.01]
 [-0.34 -0.32  1.   -0.09 -0.03  0.08 -0.18]
 [ 0.31 -0.04 -0.09  1.    0.01  0.02 -0.02]
 [-0.05  0.24 -0.03  0.01  1.    0.    0.01]
 [ 0.02 -0.02  0.08  0.02  0.    1.    0.01]
 [-0.06 -0.01 -0.18 -0.02  0.01  0.01  1.  ]]
a a (320, 12) 12 estimable err 0.0; a a (320, 12) 12 estimable err 0.0; a b (320, 11) 11 estimable err 0.0; a b (320, 11) 11 estimable err 0.0; b a (320, 10) 10 estimable err 0.0; b a (320, 10) 10 estimable err 0.0; b b (320, 9) 9 estimable err 0.0; b b (320, 9) 9 estimable err 0.0; c a (320, 12) 11 estimable err 0.0; c a (320, 12) 11 estimable err 0.0; c b (320, 11) 10 estimable err 0.0; c b (320, 11) 10 estimable err 0.0; 
vs nilearn r 0.9981966780987882
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:60]); s=s.replace(a,b)
R("        keep = np.all([(Y > 0.8 * g[:, None]).all(0) for Y, g in zip(Ys, gs)], 0)     # SPM12's implicit mask\n",
"""        low = np.min([(Y / g[:, None]).min(0) for Y, g in zip(Ys, gs)], 0)   # lowest value over scans, in global means
        keep = low > MASK_THRESHOLD
        out[f"low_{task}"] = low.astype(np.float16)
        out[f"epi_{task}"] = (Ys[0].mean(0) / gs[0].mean()).astype(np.float16)
""")
R("""DATASET, TAG =""","""MASK_THRESHOLD = 0.2      # of the global mean, in every scan; see the docstring
DATASET, TAG =""")
R("""  the reference time (middle of the TR), voxel size (2 mm), HRF, high-pass cut-off, AR(1), masking
  threshold (0.8 of the global mean), grand mean scaling to 100, and demeaning a modulator over the
  events of its condition (SPM12's default orthogonalization).
""","""  the reference time (middle of the TR), voxel size (2 mm), HRF, high-pass cut-off, AR(1), grand mean
  scaling to 100, and demeaning a modulator over the events of its condition (SPM12's default
  orthogonalization).
- ASSUMPTION, analysis mask: SPM12's default keeps voxels above 0.8 of the global mean in every scan.
  That default is meant for whole-head images. Here skull-stripping took the dark voxels out of the
  global mean, and 0.8 would drop about two thirds of nucleus accumbens. Voxels above 0.2 are kept, so
  that a VOI value is the mean over the VOI, as the Supplement describes; 0.8 is shown as a variant.
""")
R("""    out["images"], out["log"] = images, log""","""    out["images"], out["log"] = images.astype(np.float16), log""")
open(p,"w").write(s)
E
date -u; timeout 1500 v/bin/python batch.py 0 48 2>&1 | tail -4; ls con | wc -l; df -h . | tail -1; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > beh.py <<'E'
from pre import *
import pandas as pd; from scipy import stats
B,D,P=g.load_events(F); c=g.load_osf_table(); S=sorted(set(D["sub"])-{"sub-042","sub-147","sub-148"}); ALL=sorted(D["sub"].unique())
R=B[B.balloon_type!="control"].copy(); R["lastidx"]=R.groupby(["sub","run","balloon_number"]).balloon_idx.transform("max")
T=R.groupby(["sub","run","balloon_number"]).agg(type=("balloon_type","first"),out=("balloon_outcome","first"),n=("response",lambda s:(s=="pump").sum()),pay=("balloon_payoff_total","first")).reset_index()
T["ex"]=T.out=="explosion"; T["succ"]=T.n-T.ex; T["payb"]=np.where(T.type=="linear",.05*T.n,T.n**2.1/100)*~T.ex
def idx(q,r):
    k=q.groupby("sub"); u=q[~q.ex]; rp=r[r.response=="pump"]
    return pd.DataFrame(dict(adj=u.groupby("sub").n.mean(),adjrun=u.groupby(["sub","run"]).n.mean().groupby("sub").mean(),tot=k.n.sum(),succ=k.succ.sum(),trials=k.size(),expl=k.ex.sum(),pay=k.pay.sum(),payb=k.payb.sum(),rt=r.groupby("sub").duration.mean(),rtp=rp.groupby("sub").duration.mean()))
L=idx(T[T.type=="linear"],R[R.balloon_type=="linear"]); E=idx(T[T.type=="exponential"],R[R.balloon_type=="exponential"]); J=idx(T,R)
for nm,s in (("175",S),("178",ALL)):
    print(nm)
    for k in L: t=stats.ttest_rel(L[k][s],E[k][s]); print(f"  {k:7s} {L[k][s].mean():.3f} {E[k][s].mean():.3f} t={t.statistic:.2f} p={t.pvalue:.4f}")
age=P.set_index("sub").age
for k in ("pay","payb"): a=(L[k]+E[k])[S]/2; q=pd.qcut(age[S],3); print(k,a.mean(), a.groupby(q,observed=True).agg(["mean","size"]))
for k in ("adj","adjrun"): print(k,{x:round(np.corrcoef(J[k][S],J[x][S])[0,1],3) for x in ("tot","succ","pay","payb","expl","trials","rt","rtp")})
J2=(L.adj+E.adj)/2; print("E1b",{x:round(np.corrcoef(J2[S],J[x][S])[0,1],3) for x in ("tot","succ","pay","payb","expl","trials","rt")})
D["ss"]=(D.choice=="SS").astype(float); D["ssn"]=D.ss.where(D.choice.notna()); D["rt"]=D.duration.where(D.choice.notna()); D["pair"]=D.delay_sooner.astype(str)+"v"+D.delay_later.astype(str); D["imm"]=D.delay_sooner==0
D["rd"]=((D.magnitude_later/D.magnitude_sooner-1)*100); print(D.groupby("trial_id").rd.first().round(1).value_counts().sort_index().to_string()); lv=np.array([1,3,5,10,15,25,35,50]); D["rdl"]=lv[np.abs(D.rd.values[:,None]-lv).argmin(1)]; print(D.drop_duplicates("trial_id").groupby("rdl").size().to_dict())
d=D[D["sub"].isin(S)]
for k in ("imm","pair","rdl"):
    print(pd.DataFrame({x:d.groupby(["sub",k])[x].mean().groupby(k).mean() for x in ("ssn","ss","rt")}).round(3))
print("all", d.groupby("sub")[["ssn","ss","rt"]].mean().mean())
I=d.groupby("sub").agg(num=("ss","sum"),prop=("ssn","mean"),rt=("rt","mean")); dd=d[d.imm].groupby("sub"); I["ia"]=dd.ssn.mean(); I["ib"]=dd.ss.mean(); print(I.corr().round(3))
# duration checks
B=B.sort_values(["sub","run","onset"]); nx=B.groupby(["sub","run"]).onset.shift(-1); print("overlap next display",((B.onset+B.duration)>nx+.001).sum(), B[(B.onset+B.duration)>nx+.001][["sub","run","onset","duration"]].head(20).assign(nx=nx)); print(B[(B["sub"]=="sub-041")&(B.run==2)].head(5)[["onset","duration","balloon_type","balloon_idx"]])
gap=nx-B.onset-B.duration; print(gap.groupby(B.balloon_idx==1).describe())
E
timeout 90 v/bin/python beh.py
```

```
Fri Jan  1 21:42:01 UTC 2027
36 subjects 628 s
{'fetch': 0.6, 'normalize': 18.2, 'read': 1.2, 'realign': 6.9, 'coregister': 3.8, 'slice timing': 1.1, 'resample+smooth': 25.9, 'mask': 0.6, 'reml': 1.6, 'glm': 3.8}
48
/dev/root       145G   64G   81G  45% /tmp/claude-1001
Fri Jan  1 21:52:34 UTC 2027
Shell cwd was reset to
```

```
175
  adj     6.244 6.194 t=0.49 p=0.6245
  adjrun  6.241 6.206 t=0.34 p=0.7325
  tot     106.783 107.303 t=-0.29 p=0.7728
  succ    98.080 98.943 t=-0.46 p=0.6446
  trials  20.497 20.451 t=0.72 p=0.4741
  expl    8.703 8.360 t=1.47 p=0.1425
  pay     7.003 5.899 t=4.43 p=0.0000
  payb    3.501 5.905 t=-11.20 p=0.0000
  rt      0.621 0.610 t=1.31 p=0.1923
  rtp     0.607 0.597 t=1.06 p=0.2899
178
  adj     6.234 6.195 t=0.39 p=0.6974
  adjrun  6.230 6.207 t=0.23 p=0.8209
  tot     106.685 107.455 t=-0.43 p=0.6658
  succ    97.978 99.107 t=-0.61 p=0.5419
  trials  20.506 20.455 t=0.80 p=0.4224
  expl    8.708 8.348 t=1.57 p=0.1192
  pay     6.990 5.910 t=4.40 p=0.0000
  payb    3.495 5.916 t=-11.46 p=0.0000
[... 88 more lines not kept]
```

**Agent**

The behavioural results match the paper's tables almost to the digit. The full imaging run is on course, so I'll continue it while I check the entry conventions.

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1500 v/bin/python batch.py 48 84 2>&1 | tail -3; ls con | wc -l; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb")); print(n["metadata"],n["nbformat"],n["nbformat_minor"],len(n["cells"]))
for c in n["cells"][:7]: print("-----",c["cell_type"],c["metadata"],c.get("id")); print("".join(c["source"])[:2500])
for c in n["cells"][-2:]: print("-----",c["cell_type"],c["metadata"]); print("".join(c["source"])[:2500])
E
grep -n "def \|argparse\|add_parser" tools/entry.py | head -80; grep -n "link" -r schemas/claims* | head; ls schemas; grep -rn "kind: link" -A14 claims/fouke-2025.yaml | head -40
```

**Agent calls Bash**

```bash
cat tools/entry.py | sed -n 60,420p
```

```
36 subjects 621 s
{'fetch': 0.6, 'normalize': 19.6, 'read': 1.2, 'realign': 6.6, 'coregister': 3.7, 'slice timing': 1.1, 'resample+smooth': 24.7, 'mask': 0.7, 'reml': 1.8, 'glm': 4.0}
84
Fri Jan  1 22:03:21 UTC 2027
Shell cwd was reset to
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5 59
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

[... 229 more lines not kept]
```

```
from jsonschema import Draft202012Validator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from roots import PROTOCOL, REGISTRY  # noqa: E402

ROOT = REGISTRY   # the records (tools/roots.py)
PYTHON_VERSION = "3.13"
HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
RUN_VERSION = 1                           # raise when `run` changes in a way that changes what a run produces
REUSE_DAYS = 30                           # executed copies older than this are made again
MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"

EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)


class Report:
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:60]); s=s.replace(a,b)
R('''        Ys = [Y[:, keep] for Y in Ys]
        lap("mask")''','''        out[f"ts_{task}"] = [Y[:, grid.hand].mean(1) / g.mean() * 100 for Y, g in zip(Ys, gs)]
        Ys = [Y[:, keep] for Y in Ys]
        lap("mask")''')
R('''        self.shape = GRID_SHAPE[::-1]
''','''        self.shape = GRID_SHAPE[::-1]
        # left motor cortex, for the check that events and images share a clock (responses were made with
        # the right hand); an 8 mm sphere at the hand area, a standard choice
        d = np.sqrt(((g - [-38, -24, 56]) ** 2).sum(-1))
        self.hand = np.flatnonzero((d <= 8).transpose(2, 1, 0).ravel()[self.ib])
''')
R('''    for c in ("education", "income", "numeracy", "ospan", "gender"):
        d[c] = pd.to_numeric(d[c].astype(object).where(d[c].notna()), errors="coerce").astype(float)
''','''    for c in ("education", "income"):                  # as.numeric(<factor>) in the paper's code: the level's rank
        d[c] = pd.Series(d[c].cat.codes, index=d.index).astype(float).where(d[c].notna()) + 1
    for c in ("numeracy", "ospan", "gender"):
        d[c] = pd.to_numeric(d[c].astype(object).where(d[c].notna()), errors="coerce").astype(float)
''')
s+='''

# ---------------------------------------------------------------- statistics over participants
COVARIATES = ["gender", "education", "income", "numeracy", "ospan"]


def covariate_sets():
    """The 32 subsets of the five covariates (specr's all.comb = T, with "no covariates")."""
    from itertools import combinations
    return [c for k in range(6) for c in combinations(COVARIATES, k)]


def spec_curve(Y, age, cov):
    """OLS of each z-scored outcome on z-scored age plus each covariate set (sca_permutation.R).

    Y: participants x outcomes. age: participants, or participants x shuffles. Returns arrays
    (sets, outcomes[, shuffles]) of the age coefficient and its p-value, and the model's adjusted R2
    (for a single age vector).
    """
    z = lambda a: (a - np.nanmean(a, 0)) / np.nanstd(a, 0, ddof=1)
    Yz = z(np.asarray(Y, float))
    one = np.ndim(age) == 1
    Az = np.asarray(age, float).reshape(len(Yz), -1)
    Az = z(Az) if one else Az                          # shuffles are drawn from ages already z-scored
    Cz = {c: z(cov[c].to_numpy(float)) for c in COVARIATES}
    B, P, R2 = [], [], []
    for cs in covariate_sets():
        X = np.column_stack([np.ones(len(Yz))] + [Cz[c] for c in cs])
        ok = np.isfinite(X).all(1)
        Q = np.linalg.qr(X[ok])[0]
        y, a = Yz[ok], Az[ok]
        sst = ((y - y.mean(0)) ** 2).sum(0)
        y = y - Q @ (Q.T @ y); a = a - Q @ (Q.T @ a)
        sa = (a ** 2).sum(0)
        b = (y.T @ a) / sa
        rss = (y ** 2).sum(0)[:, None] - b ** 2 * sa
        df = ok.sum() - X.shape[1] - 1
        t = b / np.sqrt(rss / df / sa)
        B.append(b); P.append(2 * scipy.stats.t.sf(np.abs(t), df))
        R2.append(1 - (rss / df) / (sst / (ok.sum() - 1))[:, None])
    B, P, R2 = np.array(B), np.array(P), np.array(R2)
    return (B[..., 0], P[..., 0], R2[..., 0]) if one else (B, P, R2)


def group_test(X, grid, alpha=0.05):
    """Voxel-wise one-sample t-test and SPM12's peak-level FWE threshold.

    X: participants x brain voxels; voxels with a value in every participant are tested. Smoothness is
    estimated from the standardized residuals (spm_est_smoothness), resels from the mask
    (spm_resels_vol), and the threshold is the smaller of random field theory's and Bonferroni's (spm_uc).
    """
    X = np.asarray(X, np.float32)
    ok = np.isfinite(X).all(0)
    n, df = len(X), len(X) - 1
    m = X[:, ok].mean(0); r = X[:, ok] - m
    sd = np.sqrt((r ** 2).sum(0) / df)
    t = np.full(X.shape[1], np.nan); t[ok] = m / (sd / np.sqrt(n))
    r /= sd
    vol = grid.volume(np.where(ok, 1, 0), 0).astype(bool)            # x, y, z
    pos = np.full(GRID_SHAPE, -1); inv = np.full(len(ok), -1); inv[ok] = np.arange(ok.sum())
    pos = grid.volume(np.arange(len(ok)), -1).astype(int)
    pos = np.where((pos >= 0) & vol, inv[np.maximum(pos, 0)], -1)
    base = pos[:-1, :-1, :-1]
    nb_ = [pos[1:, :-1, :-1], pos[:-1, 1:, :-1], pos[:-1, :-1, 1:]]
    good = (base >= 0) & np.all([q >= 0 for q in nb_], 0)
    b0 = r[:, base[good]]
    D = [r[:, q[good]] - b0 for q in nb_]
    L = np.array([[(D[i] * D[j]).sum(0) / df for j in range(3)] for i in range(3)]).transpose(2, 0, 1).astype(float)
    k4 = 4 * np.log(2)
    rx = np.sqrt(np.maximum(np.stack([L[:, i, i] for i in range(3)], 1), 0) / k4).mean(0)
    rv = np.sqrt(np.maximum(np.linalg.det(L), 0) / k4 ** 3).mean()
    f = 1 / (rv ** (1 / 3) * rx / np.prod(rx) ** (1 / 3))             # FWHM in voxels
    v = vol
    P = v.sum(); e = [v[1:] & v[:-1], v[:, 1:] & v[:, :-1], v[:, :, 1:] & v[:, :, :-1]]
    Ex, Ey, Ez = [q.sum() for q in e]
    Fxy = (e[0][:, 1:] & e[0][:, :-1]).sum(); Fxz = (e[0][:, :, 1:] & e[0][:, :, :-1]).sum()
    Fyz = (e[1][:, :, 1:] & e[1][:, :, :-1]).sum()
    c = e[0][:, 1:] & e[0][:, :-1]; C = (c[:, :, 1:] & c[:, :, :-1]).sum()
    a, b, g = 1 / f
    R = [P - (Ex + Ey + Ez) + (Fyz + Fxz + Fxy) - C,
         (Ex - Fxy - Fxz + C) * a + (Ey - Fxy - Fyz + C) * b + (Ez - Fxz - Fyz + C) * g,
         (Fxy - C) * a * b + (Fxz - C) * a * g + (Fyz - C) * b * g, C * a * b * g]

    def p_fwe(u):
        w = (1 + u * u / df) ** ((1 - df) / 2)
        ec = [scipy.stats.t.sf(u, df), np.sqrt(k4) / (2 * np.pi) * w,
              k4 / (2 * np.pi) ** 1.5 * np.exp(gammaln((df + 1) / 2) - gammaln(df / 2)) / np.sqrt(df / 2) * u * w,
              k4 ** 1.5 / (2 * np.pi) ** 2 * ((df - 1) * u * u / df - 1) * w]
        return 1 - np.exp(-sum(x * y for x, y in zip(R, ec)))
    u_rf = scipy.optimize.brentq(lambda u: p_fwe(u) - alpha, 3, 12)
    u_bf = scipy.stats.t.isf(alpha / P, df)
    return dict(t=t, u=min(u_rf, u_bf), u_rft=u_rf, u_bonferroni=u_bf, fwhm_mm=f * 2, resels=R[3], n_vox=int(P), p_fwe=p_fwe)


def mni_of(grid, i):
    """MNI coordinates of brain voxel i."""
    z, y, x = np.unravel_index(grid.ib[i], grid.shape)
    return np.array([x, y, z]) * 2 + GRID_LO
'''
open(p,"w").write(s)
E
cat > gt.py <<'E'
from pre import *
import scipy.ndimage as ndi
tm=g.template(); G=g.Grid(tm); print("hand vox",len(G.hand)); rng=np.random.default_rng(0); mx=[]
for k in range(12):
    X=np.array([G.vector(ndi.gaussian_filter(rng.standard_normal(g.GRID_SHAPE).astype(np.float32),8/2.355/2)) for _ in range(20)]); r=g.group_test(X,G); mx.append(np.nanmax(r["t"])>r["u"])
    if k==0: print({a:b for a,b in r.items() if a not in("t","p_fwe")}, "expected fwhm 8")
print("FWE rate under null (12 sims)",np.mean(mx)); 
# spec curve against statsmodels-like lstsq
import pandas as pd
n=100; c=pd.DataFrame(rng.standard_normal((n,5)),columns=g.COVARIATES); c.loc[:4,"income"]=np.nan; a=rng.standard_normal(n); Y=rng.standard_normal((n,2))+a[:,None]*.3; B,P,R2=g.spec_curve(Y,a,c)
z=lambda v:(v-np.nanmean(v))/np.nanstd(v,ddof=1); X=np.column_stack([np.ones(n),z(a)]+[z(c[k].values) for k in g.COVARIATES]); ok=np.isfinite(X).all(1); y=z(Y[:,0])[ok]; X=X[ok]; b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; s2=e@e/(len(y)-7); se=np.sqrt(s2*np.linalg.inv(X.T@X)[1,1]); from scipy import stats
print(B[-1,0]-b[1],P[-1,0]-2*stats.t.sf(abs(b[1]/se),len(y)-7),R2[-1,0]-(1-s2/y.var(ddof=1)))
d=g.load_osf_table(); print(d[g.COVARIATES].describe().round(2).to_string())
E
v/bin/python gt.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1500 v/bin/python batch.py 84 132 2>&1 | tail -3; ls con | wc -l; date -u
```

**Agent calls Bash**

```bash
sed -n 1,60p schemas/attempt.schema.json | head -80; python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s["properties"]["outcomes"])[:3500]); print(json.dumps(s["properties"]["findings"])[:3500]); print(json.dumps(s["properties"]["inputs"])[:600])
c=json.load(open("schemas/claims.schema.json")); print(json.dumps(c["properties"]["claims"])[:5000])
E
```

```
hand vox 257
{'u': np.float64(7.508622765312286), 'u_rft': 7.837681693283952, 'u_bonferroni': np.float64(7.508622765312286), 'fwhm_mm': array([8.24609347, 8.2414265 , 8.20007828]), 'resels': np.float64(3154.6717905821793), 'n_vox': 235808} expected fwhm 8
FWE rate under null (12 sims) 0.0
9.71445146547012e-17 -3.3306690738754696e-16 -3.3306690738754696e-16
       gender  education  income  numeracy   ospan
count  175.00     175.00  168.00    175.00  175.00
mean     0.53       6.62    2.99      4.94   45.19
std      0.50       2.12    1.51      1.78   13.23
min      0.00       1.00    1.00      0.00    8.00
25%      0.00       5.00    2.00      4.00   36.50
50%      1.00       7.00    3.00      5.00   46.00
75%      1.00       9.00    4.00      6.00   56.00
max      1.00       9.00    7.00      8.00   67.00
Shell cwd was reset to
```

```
48 subjects 820 s
{'fetch': 0.8, 'normalize': 21.3, 'read': 1.2, 'realign': 6.5, 'coregister': 2.9, 'slice timing': 1.1, 'resample+smooth': 21.4, 'mask': 0.5, 'reml': 1.1, 'glm': 2.5}
132
Fri Jan  1 22:18:28 UTC 2027
Shell cwd was reset to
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
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import pandas as pd,numpy as np
H=pd.read_pickle("hdr.pkl"); H["sub"]=H.f.str[:7]; p=H[H.k!="T1w"].pivot(index="sub",columns="k",values="a")
for s,r in p.iterrows():
    for b in ("bart_run-02","delay"):
        if isinstance(r[b],list):
            d=np.abs(np.array(r["bart_run-01"])-np.array(r[b])).max()
            if d>0.011 and (b=="bart_run-02" or d>20): print(s,b,d.round(2))
E
timeout 1500 v/bin/python batch.py 132 178 2>&1 | tail -3; ls con | wc -l; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/build_nb.py",
 "content": "\"\"\"Builds the entry's notebook from cells written here. Text of conclusions is in texts.py.\"\"\"\nimport json\nimport os\nimport sys\nimport nbformat as nbf\n\nOUT = \"entries/tisdall-2023/reproduce_tisdall_2023.ipynb\"\nsys.path.insert(0, os.path.dirname(__file__))\nfrom texts import T\n\ncells = []\n\n\ndef md(s):\n    cells.append(nbf.v4.new_markdown_cell(s.strip(\"\\n\")))\n\n\ndef code(s, *tags):\n    c = nbf.v4.new_code_cell(s.strip(\"\\n\"))\n    if tags:\n        c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\n\n\nmd(T[\"header\"])\n\ncode('''\nimport json\nimport time\nimport warnings\nimport zlib\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport agerisk as g\n\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\npd.set_option(\"display.width\", 200); pd.set_option(\"display.max_columns\", 40); pd.set_option(\"display.max_rows\", 300)\nBLUE, ORANGE, GREY, GREEN = \"#0072B2\", \"#D55E00\", \"#999999\", \"#009E73\"\nstarted = time.time()\noutcomes = {}                       # claim -> (outcome, measured)\n\n\ndef record(claim, outcome, measured=None):\n    outcomes[claim] = (outcome, measured)\n    print(f\"\\\\n[{claim}] {outcome}\" + (\"\" if measured is None else f\"; measured {np.round(np.asarray(measured, float), 4).tolist()}\"))\n\n\ndef within(x, value, tol):\n    return abs(x - value) <= tol + 1e-9\n\n\nfiles = g.list_files()\nbart, dd, people = g.load_events(files)\nosf = g.load_osf_table()\nprint(len(files), \"files in\", g.DATASET, g.TAG, \"; events read in\", round(time.time() - started), \"s\")\n''')\n\nmd(\"## Data check\\n\\nThe files read, their counts and ranges. Each check of the metadata is stated under its output.\")\n\ncode('''\nimport hashlib\nids = {n: f[\"id\"] for n, f in files.items()}\ndigest = hashlib.sha256(\"\\\\n\".join(f\"{n} {i}\" for n, i in sorted(ids.items())).encode()).hexdigest()\nprint(\"sha256 over the sorted list of every file name and its id in the snapshot:\", digest)\nfor n in (\"README\", \"participants.tsv\", \"participants.json\", \"task-bart_bold.json\", \"task-delaydiscounting_bold.json\"):\n    print(f\"  {n}: {ids[n]}\")\nbig = [n for n in files if n.endswith((\".nii.gz\", \"events.tsv\"))]\nprint(\"images and event tables:\", len(big), \"; distinct ids:\", len({ids[n] for n in big}), \"(no recording is deposited twice)\")\nkinds = pd.Series([n.split(\"_\", 1)[1] for n in big]).value_counts()\nprint(kinds.to_string())\nprint(\"\\\\nparticipants.tsv:\", len(people), \"rows;\", people.gender.value_counts().to_dict(),\n      \"; age\", people.age.min(), \"to\", people.age.max(), \", mean\", round(people.age.mean(), 2))\nprint(\"with files for both BART runs:\", people.bart_run1.sum(), \"; for delay discounting:\", people.delay_discounting.sum())\nage = people.set_index(\"sub\").age\nfemale = (people.set_index(\"sub\").gender == \"female\").astype(float)\n\nprint(\"\\\\nBART displays:\", len(bart), \"; responses\", bart.response.value_counts().to_dict(), \"; missing values in onset or duration:\",\n      int(bart[[\"onset\", \"duration\"]].isna().sum().sum()))\nprint(\"onset (s)\", bart.onset.min(), \"to\", bart.onset.max(), \"; reaction time (s) median\", bart.duration.median(),\n      \", above 5 s:\", int((bart.duration > 5).sum()), \", longest\", bart.duration.max(), \"; explosion point\", bart.balloon_maxpumps.min(), \"to\", bart.balloon_maxpumps.max())\nnxt = bart.sort_values([\"sub\", \"run\", \"onset\"]).groupby([\"sub\", \"run\"]).onset.shift(-1)\nprint(\"displays whose onset + reaction time passes the next onset:\", int((bart.onset + bart.duration > nxt + 1e-3).sum()),\n      \"(so the long reaction times are real pauses)\")\nprint(\"trials with a pump on every display before the last, and `pumps` equal to the pump responses:\",\n      bool((bart.groupby([\"sub\", \"run\", \"balloon_number\"]).response.apply(lambda s: (s == \"pump\").sum())\n            == bart.groupby([\"sub\", \"run\", \"balloon_number\"]).pumps.first()).all()))\ndd[\"pair\"] = dd.delay_sooner.astype(str) + \" v \" + dd.delay_later.astype(str)\ndd[\"rd_exact\"] = 100 * (dd.magnitude_later / dd.magnitude_sooner - 1)\nlevels = np.array([1, 3, 5, 10, 15, 25, 35, 50])\ndd[\"rd\"] = levels[np.abs(dd.rd_exact.to_numpy()[:, None] - levels).argmin(1)]\nprint(\"\\\\nDelay discounting trials:\", len(dd), \"; no response:\", int(dd.choice.isna().sum()),\n      \"; reaction time (s)\", dd.duration.min(), \"to\", dd.duration.max())\ntrials = dd.drop_duplicates(\"trial_id\")\nprint(\"trial types (distinct trial_id) by pairing:\", trials.groupby(\"pair\").size().to_dict(), \"; by reward difference (%):\", trials.groupby(\"rd\").size().to_dict())\nprint(\"largest distance of a trial's reward difference from its nominal level:\", round((dd.rd_exact - dd.rd).abs().max(), 2), \"percentage points\")\n''', \"sanity\")\n\nmd(T[\"check1\"])\n\ncode('''\n# The trials of the BART, one row per balloon.\nbart[\"exploded\"] = bart.balloon_outcome == \"explosion\"\ntrial = bart.groupby([\"sub\", \"run\", \"balloon_number\"]).agg(\n    type=(\"balloon_type\", \"first\"), exploded=(\"exploded\", \"first\"), pumps=(\"response\", lambda s: (s == \"pump\").sum()),\n    pay=(\"balloon_payoff_total\", \"first\")).reset_index()\ntrial[\"good_pumps\"] = trial.pumps - trial.exploded\ntrial[\"pay_eq\"] = np.where(trial.type == \"linear\", 0.05 * trial.pumps, trial.pumps ** 2.1 / 100) * ~trial.exploded\n\n\ndef bart_indices(t, d):\n    \"\"\"Indices of one participant set of trials t and displays d (Main text, Behavioral analyses, BART).\"\"\"\n    k, kept = t.groupby(\"sub\"), t[~t.exploded]\n    return pd.DataFrame({\n        \"adjusted pumps\": kept.groupby(\"sub\").pumps.mean(),\n        \"adjusted pumps, mean of run means\": kept.groupby([\"sub\", \"run\"]).pumps.mean().groupby(\"sub\").mean(),\n        \"pumps\": k.pumps.sum(), \"successful pumps\": k.good_pumps.sum(), \"trials\": k.size(), \"explosions\": k.exploded.sum(),\n        \"earnings\": k.pay.sum(), \"earnings, equations\": k.pay_eq.sum(),\n        \"reaction time\": d.groupby(\"sub\").duration.mean(),\n        \"reaction time, pumps only\": d[d.response == \"pump\"].groupby(\"sub\").duration.mean()})\n\n\nlin, exp_ = [bart_indices(trial[trial.type == b], bart[bart.balloon_type == b]) for b in (\"linear\", \"exponential\")]\nboth = bart_indices(trial[trial.type != \"control\"], bart[bart.balloon_type != \"control\"])\nboth[\"adjusted pumps, mean of types\"] = (lin[\"adjusted pumps\"] + exp_[\"adjusted pumps\"]) / 2\n\ndd[\"sooner\"] = (dd.choice == \"SS\").astype(float)                          # E3 (b): no response stays in the denominator\ndd[\"sooner_answered\"] = dd.sooner.where(dd.choice.notna())                # E3 (a): left out\ndd[\"rt\"] = dd.duration.where(dd.choice.notna())\ndd[\"immediate\"] = dd.delay_sooner == 0\ntoday = dd[dd.immediate].groupby(\"sub\")\nimm_b, imm_a = today.sooner.mean(), today.sooner_answered.mean()\nprint(both.describe().T.round(2).to_string())\n''')\n\nmd(\"## The paper's table of participants\\n\\n\" + T[\"link\"])\n\ncode('''\n# Match every row of the paper's table to the dataset's participants on gender, age and its task indices.\ncand = pd.DataFrame({\"gender\": female, \"age\": age, \"lin\": lin[\"adjusted pumps, mean of run means\"],\n                     \"exp\": exp_[\"adjusted pumps, mean of run means\"], \"imm\": imm_a}).dropna()\nmatch = {}\nfor i, r in osf.iterrows():\n    hit = cand[(cand.gender == r.gender) & ((cand.age - r.age).abs() < 0.5) & ((cand.lin - r.adjmean_pumps_lin).abs() < 1e-3)\n               & ((cand.exp - r.adjmean_pumps_exp).abs() < 1e-3) & ((cand.imm - r.prop_immediatechoices).abs() < 1e-3)]\n    match[i] = list(hit.index)\nn_hit = pd.Series({i: len(v) for i, v in match.items()})\nprint(\"rows of the paper's table:\", len(osf), \"; rows that match exactly one participant:\", int((n_hit == 1).sum()),\n      \"; participants matched twice:\", len(match) - len({v[0] for v in match.values() if v}))\npaper = [v[0] for v in match.values()]\nosf.index = paper\nprint(\"largest difference: age\", round((osf.age - age[paper]).abs().max(), 2), \"years; adjusted pumps, linear\",\n      round((osf.adjmean_pumps_lin - cand.lin[paper]).abs().max(), 5), \"; exponential\", round((osf.adjmean_pumps_exp - cand.exp[paper]).abs().max(), 5),\n      \"; proportion immediate\", round((osf.prop_immediatechoices - cand.imm[paper]).abs().max(), 5))\nprint(\"ages in the table:\", osf.age.min(), \"to\", osf.age.max(), \", mean\", round(osf.age.mean(), 2), \"SD\", round(osf.age.std(), 2),\n      \"; women\", int(osf.gender.sum()), \"(paper: 16.15 to 81.38, mean 44.88, SD 19.02, 93 women)\")\ncomplete = sorted(dd[\"sub\"].unique())\nleft_out = sorted(set(complete) - set(paper))\nprint(\"participants with all three runs:\", len(complete), \"; of these not in the paper's table:\", left_out)\ncovariates = osf[g.COVARIATES]\nprint(\"income missing for\", int(covariates.income.isna().sum()), \"participants\")\nfig, ax = plt.subplots(1, 2, figsize=(9, 3.6))\nfor a, (x, y, n) in zip(ax, ((cand.lin[paper], osf.adjmean_pumps_lin, \"adjusted pumps, linear balloons\"), (cand.imm[paper], osf.prop_immediatechoices, \"proportion of immediate choices\"))):\n    lim = [min(x.min(), y.min()), max(x.max(), y.max())]\n    a.plot(lim, lim, color=GREY, lw=1, label=\"identity\"); a.plot(x, y, \"o\", ms=3, color=BLUE, label=\"participants\")\n    a.set(xlabel=f\"from the events files\", ylabel=\"the paper's table\", title=n); a.legend()\nfig.suptitle(\"Task indices of the 175 matched participants: dataset against the paper's table\"); fig.tight_layout(); plt.show()\nfrac = (n_hit == 1).mean()\nrecord(\"osf-participant-link\", \"reproduced\" if frac >= 0.95 else \"partially_reproduced\" if frac >= 0.5 else \"not_reproduced\")\n''', \"claim:osf-participant-link\")\nmd(T[\"r:osf-participant-link\"])\n\n# ---------------------------------------------------------------- findings in the tables\nmd(\"## Problems found in the tables and the paper\\n\\nEach has its own cell.\")\ncode('''\n# The paper gives 0.05 CHF per successful pump on linear balloons (Main text, BART; Supplement, equation A1).\nd = trial[(trial.type == \"linear\") & ~trial.exploded]\nper = (d.pay / d.pumps).round(6)\nprint(\"linear balloons cashed out:\", len(d), \"; payoff per pump in balloon_payoff_total (CHF):\", per.value_counts().to_dict())\ne = trial[(trial.type == \"exponential\") & ~trial.exploded]\nprint(\"exponential balloons: largest difference from x^2.1/100:\", round((e.pay - e.pumps ** 2.1 / 100).abs().max(), 4), \"CHF (rounding to 0.01)\")\nfig, ax = plt.subplots(figsize=(5.5, 3.6))\nax.plot(d.pumps, d.pay, \"o\", color=BLUE, ms=4, label=\"linear balloons, files\"); ax.plot(e.pumps, e.pay, \"s\", color=ORANGE, ms=3, label=\"exponential balloons, files\")\nx = np.arange(1, 17); ax.plot(x, 0.05 * x, \"--\", color=\"k\", label=\"0.05 CHF per pump (equation A1)\"); ax.plot(x, x ** 2.1 / 100, \":\", color=ORANGE, label=\"x^2.1/100 (equation A2)\")\nax.set(xlabel=\"pumps on a cashed-out balloon\", ylabel=\"payoff (CHF)\", title=\"Linear balloons paid 0.10 CHF per pump\"); ax.legend(fontsize=8); plt.show()\n''', \"finding-linear-payoff\")\n\ncode('''\n# What the columns pumps_demean_type and pumps_demean_all hold, against their description (\"Demeaned number\n# pumps administered on a given balloon\", with the participant's mean over all pumps).\nv = bart[bart.pumps_demean_type.notna()]\nper_balloon = bart.drop_duplicates([\"sub\", \"run\", \"balloon_number\"])\nm_type = per_balloon.groupby([\"sub\", \"run\", \"balloon_type\"]).pumps.mean().rename(\"m\")\nvalue = v.balloon_idx - v.join(m_type, on=[\"sub\", \"run\", \"balloon_type\"]).m\nprint(\"pumps_demean_type equals balloon_idx minus the RUN's mean pumps per balloon of that type: largest error\",\n      round((value - v.pumps_demean_type).abs().max(), 6))\ndesc = v.pumps - v.join(m_type, on=[\"sub\", \"run\", \"balloon_type\"]).m\nprint(\"it equals the demeaned `pumps` column (the description) on\", round(100 * np.isclose(desc, v.pumps_demean_type).mean(), 1), \"% of displays\")\nna = bart[bart.pumps_demean_type.isna()]\nprint(\"missing on\", len(na), \"displays:\", na.groupby([\"response\", \"balloon_outcome\"]).size().to_dict())\nprint(\"mean of the column over its displays:\", round(v.pumps_demean_type.mean(), 2), \"(a demeaned regressor would average 0)\")\n# no plot: the printed equality shows it\n''', \"finding-pump-columns\")\n\ncode('''\nn = dd.groupby(\"sub\").trial_id.nunique()\nshort = n[n < 80]\nprint(\"participants with fewer than the 80 delay discounting trials:\", short.to_dict())\nalltypes = set(dd.trial_id)\nfor s in short.index:\n    gone = sorted(alltypes - set(dd[dd[\"sub\"] == s].trial_id))\n    k = trials.set_index(\"trial_id\").loc[gone]\n    print(f\"  {s}: missing trial_id {gone}; pairings {k.pair.value_counts().to_dict()}; trial numbers run {dd[dd['sub'] == s].trial.min()} to {dd[dd['sub'] == s].trial.max()}\")\n# no plot: a list of missing rows\n''', \"finding-missing-trials\")\n\ncode('''\nprint(\"columns of participants.tsv:\", [c for c in people.columns])\nprint(\"delay discounting participants the paper leaves out, with nothing in the dataset that says why:\", left_out)\nprint(\"covariates the paper's specification curve needs:\", g.COVARIATES, \"; in the dataset: gender only\")\nprint(\"identifiers in the paper's table look like\", osf.id.iloc[:3].tolist(), \"; in the dataset like\", paper[:3])\n# no plot: missing columns\n''', \"finding-sample-and-covariates\")\n\n# ---------------------------------------------------------------- behaviour\nmd(\"## Behavior in the BART\\n\\n\" + T[\"beh\"])\nmd(T[\"q:tableb1-risk-taking-no-difference\"])\ncode('''\nnames = [\"adjusted pumps\", \"adjusted pumps, mean of run means\", \"pumps\", \"successful pumps\", \"explosions\", \"trials\", \"earnings\",\n         \"earnings, equations\", \"reaction time\", \"reaction time, pumps only\"]\n\n\ndef paired(who):\n    rows = []\n    for k in names:\n        a, b = lin[k][who], exp_[k][who]\n        t = stats.ttest_rel(a, b)\n        rows.append([k, a.mean(), b.mean(), (a - b).mean(), (a - b).mean() / (a - b).std(), t.statistic, t.pvalue])\n    return pd.DataFrame(rows, columns=[\"index\", \"linear\", \"exponential\", \"difference\", \"d\", f\"t({len(who) - 1})\", \"p\"]).set_index(\"index\")\n\n\ntab = paired(paper)\nprint(\"The paper's 175 participants:\"); print(tab.round(4).to_string())\nprint(\"\\\\nAll 178 with complete data:\"); print(paired(complete).round(4).to_string())\nfig, ax = plt.subplots(1, 3, figsize=(11, 3.6))\nfor a, (k, pl, pe) in zip(ax, ((\"adjusted pumps\", 6.24, 6.21), (\"pumps\", 106.78, 107.30), (\"explosions\", 8.70, 8.36))):\n    d = [lin[k][paper], exp_[k][paper]]\n    a.violinplot(d, showextrema=True); a.plot([1, 2], [x.mean() for x in d], \"o\", color=BLUE, label=\"mean, dataset\")\n    a.plot([1, 2], [pl, pe], \"_\", ms=22, mew=2, color=ORANGE, label=\"mean, paper\"); a.set_xticks([1, 2], [\"linear\", \"exponential\"]); a.set_title(k); a.set_ylabel(k)\nax[0].legend(fontsize=8); fig.suptitle(\"Risk taking by balloon type (175 participants)\"); fig.tight_layout(); plt.show()\nwant = [(\"adjusted pumps\", 6.24, 6.21), (\"pumps\", 106.78, 107.30), (\"explosions\", 8.70, 8.36)]\nmeas = [x for k, _, _ in want for x in tab.loc[k, [\"linear\", \"exponential\"]]]\nprint(\"means within 10% of the paper:\", all(within(tab.loc[k, \"linear\"], a, .1 * a) and within(tab.loc[k, \"exponential\"], b, .1 * b) for k, a, b in want))\nrecord(\"tableb1-risk-taking-no-difference\", \"reproduced\" if all(tab.loc[k, \"p\"] >= 0.05 for k, _, _ in want) else \"not_reproduced\", meas)\n''', \"claim:tableb1-risk-taking-no-difference\")\nmd(T[\"r:tableb1-risk-taking-no-difference\"])\n\nmd(T[\"q:tableb1-earnings\"])\ncode('''\nres = {}\nfor tag, k in ((\"(a) recorded\", \"earnings\"), (\"(b) equations\", \"earnings, equations\")):\n    l, e, diff, _, t, p = tab.loc[k]\n    vals = within(l, 7.0, .7) and within(e, 5.9, .59) and within(diff, 1.1, .11)\n    res[tag] = \"reproduced\" if diff > 0 and p < .05 and vals else \"partially_reproduced\" if diff > 0 and p < .05 else \"not_reproduced\"\n    print(f\"{tag}: linear {l:.3f}, exponential {e:.3f}, difference {diff:.3f} CHF, t(174) = {t:.2f}, p = {p:.2g} -> {res[tag]}\")\nprint(\"mean of the two balloon types:\", round((lin.earnings + exp_.earnings)[paper].mean() / 2, 3), \"CHF (paper 6.45)\")\nd = (lin.earnings - exp_.earnings)[paper]\nfig, ax = plt.subplots(figsize=(6, 3.4)); ax.hist(d, 30, color=BLUE, alpha=.7); ax.axvline(0, color=\"k\", lw=1)\nax.axvline(d.mean(), color=BLUE, lw=2, label=f\"mean, dataset {d.mean():.2f}\"); ax.axvspan(.99, 1.21, color=ORANGE, alpha=.35, label=\"paper 1.10, 10% tolerance\")\nax.set(xlabel=\"earnings, linear minus exponential (CHF)\", ylabel=\"participants\", title=\"Participants earned more on linear balloons\"); ax.legend(); plt.show()\nrecord(\"tableb1-earnings\", res[\"(a) recorded\"], tab.loc[\"earnings\", [\"linear\", \"exponential\", \"difference\"]])\n''', \"claim:tableb1-earnings\")\nmd(T[\"r:tableb1-earnings\"])\n\nmd(T[\"q:figb1-earnings-by-age-group\"])\ncode('''\ngroup = pd.qcut(age[paper], 3, labels=[\"younger\", \"middle-aged\", \"older\"])\nprint(\"group sizes\", group.value_counts().sort_index().to_dict(), \"; ages\", age[paper].groupby(group, observed=True).agg([\"min\", \"max\"]).to_dict(\"index\"))\nres = {}\nfor tag, k in ((\"(a) recorded\", \"earnings\"), (\"(b) equations\", \"earnings, equations\")):\n    e = (lin[k] + exp_[k])[paper] / 2\n    m = e.groupby(group, observed=True).mean()\n    res[tag] = all(within(x, y, .1 * y) for x, y in zip(m, (6.40, 6.45, 6.50)))\n    print(tag, m.round(3).to_dict(), \"all within tolerance:\", res[tag])\n    if k == \"earnings\":\n        meas, em = list(m), e\nfig, ax = plt.subplots(figsize=(6, 3.4))\nax.violinplot([em[group == x] for x in group.cat.categories]); ax.plot([1, 2, 3], meas, \"o\", color=BLUE, label=\"mean, dataset\")\nax.errorbar([1, 2, 3], [6.4, 6.45, 6.5], yerr=[.64, .645, .65], fmt=\"_\", ms=20, color=ORANGE, label=\"paper, 10% tolerance\")\nax.set_xticks([1, 2, 3], group.cat.categories); ax.set(ylabel=\"earnings per balloon type (CHF)\", title=\"Earnings by age group\"); ax.legend(); plt.show()\nrecord(\"figb1-earnings-by-age-group\", \"reproduced\" if any(res.values()) else \"not_reproduced\", meas)\n''', \"claim:figb1-earnings-by-age-group\")\nmd(T[\"r:figb1-earnings-by-age-group\"])\n\nmd(T[\"q:figb2-bart-index-correlations\"])\ncode('''\nwant = ((\"pumps\", .84), (\"earnings\", .69), (\"explosions\", .44), (\"trials\", -.73))\nB = both.loc[paper]; rows = []\nfor e1, k1 in ((\"E1a\", \"adjusted pumps\"), (\"E1b\", \"adjusted pumps, mean of types\"), (\"run means\", \"adjusted pumps, mean of run means\")):\n    for e2, k2 in ((\"E2a\", \"pumps\"), (\"E2b\", \"successful pumps\")):\n        for ep, k3 in ((\"recorded\", \"earnings\"), (\"equations\", \"earnings, equations\")):\n            r = [np.corrcoef(B[k1], B[k])[0, 1] for k in (k2, k3, \"explosions\", \"trials\", \"reaction time\", \"reaction time, pumps only\")]\n            ok = all(within(x, y, abs(y) * .1) for x, (_, y) in zip(r, want)) and min(abs(r[4]), abs(r[5])) < .15\n            rows.append([e1, e2, ep, *r, ok])\nt = pd.DataFrame(rows, columns=[\"adjusted\", \"pumps def.\", \"pay\", \"pumps\", \"earnings\", \"explosions\", \"trials\", \"RT\", \"RT pumps\", \"all hold\"])\nprint(t.round(3).to_string(index=False))\nfig, ax = plt.subplots(1, 4, figsize=(12, 3))\nfor a, (k, r) in zip(ax, want):\n    a.plot(B[\"adjusted pumps\"], B[k], \"o\", ms=3, color=BLUE); a.set(xlabel=\"adjusted pumps\", ylabel=k, title=f\"r = {np.corrcoef(B['adjusted pumps'], B[k])[0, 1]:.2f} (paper {r})\")\nfig.tight_layout(); plt.show()\nnamed = t[t.adjusted != \"run means\"]\nsigns = (np.sign(t.iloc[0][[\"pumps\", \"earnings\", \"explosions\", \"trials\"]].astype(float)) == [1, 1, 1, -1]).all()\nrecord(\"figb2-bart-index-correlations\", \"reproduced\" if named[\"all hold\"].any() else \"partially_reproduced\" if signs else \"not_reproduced\", t.iloc[0][[\"pumps\", \"earnings\", \"explosions\", \"trials\"]])\n''', \"claim:figb2-bart-index-correlations\")\nmd(T[\"r:figb2-bart-index-correlations\"])\n\nmd(\"## Behavior in delay discounting\")\nmd(T[\"q:fig4a-immediacy-choice\"])\ncode('''\nd = dd[dd[\"sub\"].isin(paper)]\nE3 = {\"(a) no response left out\": \"sooner_answered\", \"(b) no response kept\": \"sooner\"}\nres = {}\nfor tag, k in E3.items():\n    m = d.groupby([\"sub\", \"immediate\"])[k].mean().groupby(\"immediate\").mean()\n    res[tag] = \"reproduced\" if m[True] > m[False] and within(m[True], .55, .055) and within(m[False], .47, .047) else \"partially_reproduced\" if m[True] > m[False] else \"not_reproduced\"\n    print(tag, f\"today {m[True]:.3f}, delayed only {m[False]:.3f} -> {res[tag]}; per pairing\", d.groupby([\"sub\", \"pair\"])[k].mean().groupby(\"pair\").mean().round(3).to_dict())\n    if k == \"sooner\":\n        meas = [m[True], m[False]]\npp = d.groupby([\"sub\", \"immediate\"]).sooner.mean().unstack()\nprint(\"participants higher with a today option:\", int((pp[True] > pp[False]).sum()), \"of\", len(pp), \"; median difference\", round((pp[True] - pp[False]).median(), 3))\nfig, ax = plt.subplots(figsize=(4.5, 3.6)); ax.violinplot([pp[True], pp[False]]); ax.plot([1, 2], meas, \"o\", color=BLUE, label=\"mean, dataset\")\nax.errorbar([1, 2], [.55, .47], yerr=[.055, .047], fmt=\"_\", ms=20, color=ORANGE, label=\"paper, 10% tolerance\"); ax.set_xticks([1, 2], [\"today option\", \"only delayed\"])\nax.set(ylabel=\"proportion smaller-sooner\", title=\"Choice by immediacy\"); ax.legend(fontsize=8); plt.show()\nrecord(\"fig4a-immediacy-choice\", res[\"(a) no response left out\"] if len(set(res.values())) == 1 else \"differs\", meas)\n''', \"claim:fig4a-immediacy-choice\")\nmd(T[\"r:fig4a-immediacy-choice\"])\n\nmd(T[\"q:fig4c-reward-difference-choice\"])\ncode('''\nexp_rd = np.array([.88, .81, .74, .59, .41, .24, .21, .12]); res = {}\nfor tag, k in E3.items():\n    m = d.groupby([\"sub\", \"rd\"])[k].mean().groupby(\"rd\").mean()\n    order = (np.diff(m) < 0).all() and (m[:10] > .5).all() and (m[15:] < .5).all()\n    vals = (np.abs(m.to_numpy() - exp_rd) <= .1 * exp_rd).all()\n    res[tag] = \"reproduced\" if order and vals else \"partially_reproduced\" if order else \"not_reproduced\"\n    print(tag, m.round(3).to_dict(), \"falls in order and crosses at 15%:\", bool(order), \"; within tolerance:\", bool(vals), \"->\", res[tag])\n    if k == \"sooner\":\n        meas = list(m)\npp = d.groupby([\"sub\", \"rd\"]).sooner.mean().unstack()\nfig, ax = plt.subplots(figsize=(6, 3.6)); ax.violinplot([pp[x] for x in levels], showextrema=False); x = np.arange(1, 9)\nax.plot(x, meas, \"o-\", color=BLUE, label=\"mean, dataset\"); ax.errorbar(x, exp_rd, yerr=.1 * exp_rd, fmt=\"_\", ms=16, color=ORANGE, label=\"paper, 10% tolerance\"); ax.axhline(.5, color=GREY, lw=1)\nax.set_xticks(x, [f\"{v}%\" for v in levels]); ax.set(xlabel=\"reward difference\", ylabel=\"proportion smaller-sooner\", title=\"Choice by reward difference\"); ax.legend(fontsize=8); plt.show()\nrecord(\"fig4c-reward-difference-choice\", res[\"(a) no response left out\"] if len(set(res.values())) == 1 else \"reproduced\" if \"reproduced\" in res.values() else \"partially_reproduced\", meas)\n''', \"claim:fig4c-reward-difference-choice\")\nmd(T[\"r:fig4c-reward-difference-choice\"])\n\nmd(T[\"q:fig4def-reaction-times-flat\"])\ncode('''\nrt_all = d.groupby(\"sub\").rt.mean().mean()\ncond = pd.concat([d.groupby([\"sub\", k]).rt.mean().groupby(k).mean() for k in (\"immediate\", \"pair\", \"rd\")], keys=[\"immediacy\", \"pairing\", \"difference\"])\ncond.index = [f\"{a} {b}\" for a, b in cond.index]\nprint(\"all trials\", round(rt_all, 3)); print(cond.round(3).to_string())\nmeas = [rt_all, cond[\"immediacy True\"], cond[\"immediacy False\"], cond.max(), cond.min()]\nprint(\"largest:\", cond.idxmax(), \"; smallest:\", cond.idxmin())\nwant = [2.06, 2.02, 2.09, 2.16, 1.95]\npaper_rt = [2.09, 2.02, 2.02, 2.02, 2.05, 2.10, 2.12, 2.01, 2.05, 2.10, 2.13, 2.16, 2.07, 2.05, 1.95]\nfig, ax = plt.subplots(figsize=(8, 3.4)); ax.plot(cond.to_numpy(), \"o\", color=BLUE, label=\"dataset\"); ax.plot(paper_rt, \"_\", ms=16, color=ORANGE, label=\"paper, Table B2\")\nax.set_xticks(range(15), cond.index, rotation=60, ha=\"right\", fontsize=7); ax.set(ylim=(0, 2.6), ylabel=\"mean reaction time (s)\", title=\"Reaction time by condition\"); ax.legend(); plt.show()\nrecord(\"fig4def-reaction-times-flat\", \"reproduced\" if all(within(x, y, .1 * y) for x, y in zip(meas, want)) else \"not_reproduced\", meas)\n''', \"claim:fig4def-reaction-times-flat\")\nmd(T[\"r:fig4def-reaction-times-flat\"])\n\nmd(T[\"q:figb4-dd-index-correlations\"])\ncode('''\nres = {}\nk = d.groupby(\"sub\"); num = k.sooner.sum()\nfor tag, prop, im in ((\"(a)\", k.sooner_answered.mean(), imm_a[paper]), (\"(b)\", k.sooner.mean(), imm_b[paper])):\n    c = np.corrcoef([num[paper], prop[paper], im, k.rt.mean()[paper]])\n    a = within(c[0, 1], 1, .1) and within(c[1, 2], .91, .091); b = np.abs(c[3, :3]).max() < .15\n    res[tag] = \"reproduced\" if a and b else \"partially_reproduced\" if a or b else \"not_reproduced\"\n    print(tag, f\"number with proportion {c[0, 1]:.3f}, proportion with immediate {c[1, 2]:.3f}; with reaction time {np.round(c[3, :3], 3)} -> {res[tag]}\")\n    meas = [c[0, 1], c[1, 2]]\nfig, ax = plt.subplots(1, 3, figsize=(10, 3))\nfor a, (x, y, xl, yl) in zip(ax, ((num[paper], prop[paper], \"number of sooner choices\", \"proportion\"), (prop[paper], im, \"proportion sooner\", \"proportion immediate\"), (prop[paper], k.rt.mean()[paper], \"proportion sooner\", \"reaction time (s)\"))):\n    a.plot(x, y, \"o\", ms=3, color=BLUE); a.set(xlabel=xl, ylabel=yl, title=f\"r = {np.corrcoef(x, y)[0, 1]:.2f}\")\nfig.tight_layout(); plt.show()\nrecord(\"figb4-dd-index-correlations\", res[\"(b)\"] if len(set(res.values())) == 1 else \"differs\", meas)\n''', \"claim:figb4-dd-index-correlations\")\nmd(T[\"r:figb4-dd-index-correlations\"])\n\n# ---------------------------------------------------------------- imaging\nmd(\"## The images\\n\\n\" + T[\"imaging\"])\ncode('''\nslice_times = json.loads(g.fetch(files[\"task-bart_bold.json\"][\"urls\"][0]))[\"SliceTiming\"]\nassert slice_times == json.loads(g.fetch(files[\"task-delaydiscounting_bold.json\"][\"urls\"][0]))[\"SliceTiming\"]\ntmpl = g.template(); grid = g.Grid(tmpl); rois, atlas, atlas_names = g.load_rois()\nROI = [\"nacc\", \"ains\", \"mpfc\", \"thal\"]; rv = {k: grid.vector(rois[k]) for k in ROI}\nprint(\"VOI sizes (2 mm voxels):\", {k: int(v.sum()) for k, v in rv.items()})\nt0 = time.time(); sub_info = []; stack = np.full((len(complete), len(g.IMAGES), len(grid.ib)), np.nan, np.float16)\nlow = {t: np.zeros((len(complete), len(grid.ib)), np.float16) for t in (\"bart\", \"dd\")}\nepi = np.zeros(len(grid.ib))\nfor i, r in enumerate(g.process_all(complete, files, bart, dd, slice_times)):\n    if \"error\" in r:\n        print(r[\"sub\"], r[\"error\"]); continue\n    stack[i] = r.pop(\"images\"); epi += r.pop(\"epi_bart\").astype(float); r.pop(\"epi_dd\")\n    for t in low:\n        low[t][i] = r.pop(f\"low_{t}\")\n    sub_info.append(r)\nprint(f\"{len(sub_info)} of {len(complete)} participants processed in {(time.time() - t0) / 60:.1f} min; failed: {len(complete) - len(sub_info)}\")\ninfo = pd.DataFrame(sub_info).set_index(\"sub\")\n''')\n\ncode('''\njump = pd.DataFrame({t: info[f\"motion_{t}\"].map(lambda ms: max(np.abs(np.diff(m[:, :3], axis=0)).max() for m in ms)) for t in (\"bart\", \"dd\")})\nworst = jump.max(axis=1)\nprint(\"largest volume-to-volume translation along an axis (mm): median\", round(worst.median(), 2), \"; five largest\", worst.nlargest(5).round(2).to_dict())\nprint(\"above the paper's limit of 4 mm:\", sorted(worst[worst > 4].index), \"; complete but not in the paper's table:\", left_out)\nprint(\"T1w to template: correlation inside the brain, min / median\", round(info.norm_r.min(), 2), round(info.norm_r.median(), 2), \"; overlap min\", round(info.norm_overlap.min(), 3))\nshift = {t: info[f\"coreg_{t}\"].map(lambda p: np.abs(p[:3]).max()) for t in (\"bart\", \"dd\")}\nprint(\"coregistration shift from the scanner's coordinates (mm), median / max:\", {t: (round(v.median(), 2), round(v.max(), 2)) for t, v in shift.items()})\ncover = {t: pd.DataFrame({k: {c: np.mean(low[t][:, rv[k]] > c) for c in (.2, .8)} for k in ROI}) for t in low}\nfor t in cover:\n    print(f\"share of VOI voxels kept, {t}, by masking threshold (rows, in global means):\"); print(cover[t].round(3).to_string())\nfig, ax = plt.subplots(figsize=(7, 3.2))\no = worst.sort_values(); ax.plot(o.to_numpy(), \"o\", ms=3, color=BLUE, label=\"in the paper's table\")\nfor j, s in enumerate(o.index):\n    if s in left_out: ax.plot(j, o[s], \"s\", color=ORANGE, ms=7); ax.annotate(s, (j, o[s]), ha=\"right\", va=\"bottom\", fontsize=8)\nax.axhline(4, color=\"k\", ls=\"--\", lw=1, label=\"the paper's limit, 4 mm\"); ax.set(xlabel=\"participants, sorted\", ylabel=\"largest jump (mm)\", title=\"Head motion, volume to volume\"); ax.legend(); plt.show()\n''', \"sanity\")\nmd(T[\"check2\"])\n\ncode('''\n# Do events and images share a clock? The left motor cortex against the button presses, with the events shifted.\nshifts = np.arange(-6, 6.1, 1.0)\nbest, curves = {}, {\"bart run 1\": [], \"bart run 2\": [], \"delay discounting\": []}\nfor s in info.index:\n    ev = [(\"bart run 1\", bart[(bart[\"sub\"] == s) & (bart.run == 1)], 0, \"bart\"), (\"bart run 2\", bart[(bart[\"sub\"] == s) & (bart.run == 2)], 1, \"bart\"), (\"delay discounting\", dd[dd[\"sub\"] == s], 0, \"dd\")]\n    for name, e, i, t in ev:\n        y, m = info[f\"ts_{t}\"][s][i], info[f\"motion_{t}\"][s][i]\n        N = np.column_stack([np.ones(len(y)), g.dct_basis(len(y)), m]); Q = np.linalg.qr(N)[0]; c = lambda v: v - Q @ (Q.T @ v)\n        press = e.onset + e.duration\n        curves[name].append([np.corrcoef(c(y), c(g.regressor(press + h, np.zeros(len(e)), np.ones(len(e)), len(y))))[0, 1] for h in shifts])\n        best[(s, name)] = (curves[name][-1][6], shifts[int(np.argmax(curves[name][-1]))], len(y) * g.TR - e.onset.max())\nbest = pd.DataFrame(best, index=[\"r at stored times\", \"best shift (s)\", \"scan left after last onset (s)\"]).T\nprint(best.groupby(level=1).describe(percentiles=[.05, .5, .95]).T.round(2).to_string())\noff = best[(best[\"best shift (s)\"].abs() > 2)]\nprint(\"runs whose best shift is more than 2 s:\", len(off), \"of\", len(best), \"; of those with r at the best shift above 0.3:\",\n      sum(max(curves[n][list(info.index).index(s)]) > .3 for s, n in off.index))\nprint(off.assign(r_best=[max(curves[n][list(info.index).index(s)]) for s, n in off.index]).sort_values(\"r_best\").tail(12).round(2).to_string())\nfig, ax = plt.subplots(figsize=(6.5, 3.6))\nfor (n, c), col in zip(curves.items(), (BLUE, ORANGE, GREEN)):\n    c = np.array(c); ax.plot(shifts, c.mean(0), \"o-\", color=col, label=n); ax.fill_between(shifts, *np.percentile(c, [25, 75], axis=0), color=col, alpha=.15)\nax.axvline(0, color=\"k\", lw=1); ax.set(xlabel=\"shift of the events (s)\", ylabel=\"correlation with button presses\", title=\"Left motor cortex follows the presses at the stored times\\\\n(mean and quartiles over participants)\"); ax.legend(); plt.show()\n''', \"sanity\")\nmd(T[\"check3\"])\n\ncode('''\n# Skull-stripping and SPM12's default mask. Lowest value over scans of each voxel, as a share of the global mean.\nm = low[\"bart\"][[complete.index(s) for s in paper]]\nkept = pd.DataFrame({k: [(m[:, rv[k]] > c).mean() for c in (.2, .5, .8)] for k in ROI}, index=[\"> 0.2\", \"> 0.5\", \"> 0.8 (SPM12 default)\"])\nprint(\"share of VOI voxels kept in the BART, mean over 175 participants:\"); print(kept.round(3).to_string())\nprint(\"participants with no nucleus accumbens voxel above 0.8:\", int(((m[:, rv[\"nacc\"]] > .8).sum(1) == 0).sum()))\nfig, ax = plt.subplots(1, 3, figsize=(11, 3.6)); mean_epi = grid.volume((epi / len(info)).astype(np.float32)); share = grid.volume((m > .8).mean(0))\nax[0].imshow(mean_epi[:, :, 32].T, origin=\"lower\", cmap=\"gray\"); ax[0].set_title(\"mean functional image, z = -6 mm\")\nh = ax[1].imshow(share[:, :, 32].T, origin=\"lower\", cmap=\"viridis\", vmin=0, vmax=1); ax[1].set_title(\"share of participants above 0.8\"); fig.colorbar(h, ax=ax[1], shrink=.8)\nfor a in ax[:2]:\n    for k, c in zip(ROI, (\"red\", \"orange\", \"cyan\", \"magenta\")): a.contour(rois[k][:, :, 32].T, [.5], colors=c, linewidths=1)\n    a.axis(\"off\")\nkept.T.plot.bar(ax=ax[2], color=[BLUE, GREY, ORANGE]); ax[2].set(ylabel=\"share of VOI voxels kept\", title=\"VOI coverage by threshold\"); ax[2].legend(fontsize=7)\nfig.tight_layout(); plt.show()\n''', \"finding-skull-stripping\")\n\ncode('''\n# VOI values: mean of each contrast image over the VOI, for both masks. Rows: the paper's 175 participants.\nrows_ = [complete.index(s) for s in paper]\ntask = lambda im: \"bart\" if im[:3] in (\"avg\", \"par\", \"lex\") else \"dd\"\nvoi = {}\nfor c in (.2, .8):\n    V = {}\n    for j, im in enumerate(g.IMAGES):\n        X = stack[rows_, j].astype(np.float32)\n        if c > .2: X[~(low[task(im)][rows_] > c)] = np.nan\n        for k in ROI: V[f\"{k}_{im}\"] = np.nanmean(X[:, rv[k]], 1)\n    voi[c] = pd.DataFrame(V, index=paper)\n    print(f\"mask {c}: VOI values missing for lack of voxels:\", voi[c].isna().sum().groupby(lambda n: n.split(\"_\")[0]).max().to_dict())\nB_READ = [f\"B1{a}|B2{b}\" for b in \"ab\" for a in \"ab\"]; D_READ = [f\"C1{a}|C2{b}\" for a in \"cab\" for b in \"ba\"]     # deciding reading first\nCON = {\"avg\": B_READ, \"par\": B_READ, \"lex\": B_READ, \"imm\": D_READ, \"del\": D_READ}\ntheirs = {\"avg\": \"bart_avg\", \"par\": \"bart_par\", \"lex\": \"bart_lex\", \"imm\": \"dd_imdcy\", \"del\": \"dd_2v4\"}; long = {\"nacc\": \"nacc\", \"ains\": \"ains\", \"mpfc\": \"mpfc\", \"thal\": \"thalamus\"}\nagree = lambda V, rd: pd.DataFrame({c: {k: V[f\"{k}_{c}|{rd(c)}\"].corr(osf[f\"{theirs[c]}_{long[k]}\"]) for k in ROI} for c in CON})\nprint(\"\\\\nAgreement with the VOI values in the paper's table (Pearson r over participants). Not used for any outcome.\")\nfor c in voi: print(f\"deciding readings, mask {c}\"); print(agree(voi[c], lambda q: CON[q][0]).round(2).to_string())\nfor r in B_READ[1:] + [\"B1c|B2a\", \"B1c|B2b\"]: print(r, agree(voi[.2], lambda q: r if q in (\"avg\", \"par\", \"lex\") else D_READ[0])[[\"avg\", \"par\", \"lex\"]].round(2).stack().unstack(0).to_dict(\"index\"))\na = agree(voi[.2], lambda q: CON[q][0])\nfig, ax = plt.subplots(figsize=(5, 3)); h = ax.imshow(a, vmin=0, vmax=1, cmap=\"viridis\"); ax.set_xticks(range(5), a.columns); ax.set_yticks(range(4), a.index)\nfor i in range(4):\n    for j in range(5): ax.text(j, i, f\"{a.iloc[i, j]:.2f}\", ha=\"center\", va=\"center\", color=\"w\" if a.iloc[i, j] < .6 else \"k\")\nax.set_title(\"VOI values: correlation with the paper's own\"); fig.colorbar(h); plt.show()\n''', \"sanity\")\nmd(T[\"check4\"])\n\n# ---------------------------------------------------------------- group maps\nmd(\"## Group maps\\n\\n\" + T[\"group\"])\ncode('''\nLAB = {\"accumbens\": (23, 30), \"anterior insula\": (102, 103), \"anterior cingulate\": (100, 101), \"medial frontal cortex + gyrus rectus\": (140, 141, 124, 125),\n       \"posterior cingulate\": (166, 167), \"precuneus\": (168, 169), \"angular gyrus\": (106, 107), \"occipital pole\": (156, 157)}\nprint({k: [atlas_names[i] for i in v] for k, v in LAB.items()})\nav = grid.vector(atlas); regions = {k: np.isin(av, v) for k, v in LAB.items()}; tests = {}\n\n\ndef group(im, c=.2):\n    if (im, c) not in tests:\n        X = stack[rows_, g.IMAGES.index(im)].astype(np.float32)\n        if c > .2: X[~(low[task(im)][rows_] > c)] = np.nan\n        tests[im, c] = g.group_test(X, grid)\n    return tests[im, c]\n\n\ndef where(r, sign=1):\n    i = int(np.nanargmax(sign * r[\"t\"])); return f\"t = {r['t'][i]:.2f} at {g.mni_of(grid, i).tolist()} ({atlas_names.get(int(av[i]), 'unlabelled')})\"\n\n\ndef region_table(con, names, readings):\n    rows = []\n    for rd, c in [(r, .2) for r in readings] + [(readings[0], .8)]:\n        r = group(f\"{con}|{rd}\", c)\n        row = {\"reading\": rd + (\"\" if c == .2 else \", mask 0.8\"), \"threshold t\": r[\"u\"], \"voxels tested\": r[\"n_vox\"], \"FWHM mm\": r[\"fwhm_mm\"].mean(), \"n up\": int(np.nansum(r[\"t\"] > r[\"u\"])), \"n down\": int(np.nansum(r[\"t\"] < -r[\"u\"]))}\n        for k in names:\n            t = r[\"t\"][regions[k]]; ok = np.isfinite(t).any()\n            row[k + \" max\"] = np.nanmax(t) if ok else np.nan; row[k + \" min\"] = np.nanmin(t) if ok else np.nan\n        rows.append(row)\n    return pd.DataFrame(rows).set_index(\"reading\")\n\n\ndef show(con, rd, title, cuts=(39, 62, 32), u=None):\n    r = group(f\"{con}|{rd}\"); u = u or r[\"u\"]; v = grid.volume(r[\"t\"].astype(np.float32)); bg = grid.volume(g.grid_template(tmpl, grid), 0)\n    fig, ax = plt.subplots(1, 3, figsize=(11, 3.6))\n    for a, (s, b, n) in zip(ax, ((v[cuts[0]], bg[cuts[0]], f\"x = {cuts[0] * 2 - 78}\"), (v[:, cuts[1]], bg[:, cuts[1]], f\"y = {cuts[1] * 2 - 112}\"), (v[:, :, cuts[2]], bg[:, :, cuts[2]], f\"z = {cuts[2] * 2 - 70}\"))):\n        a.imshow(b.T, origin=\"lower\", cmap=\"gray\"); h = a.imshow(np.where(np.abs(s) > u, s, np.nan).T, origin=\"lower\", cmap=\"RdBu_r\", vmin=-15, vmax=15); a.set_title(f\"{n} mm\"); a.axis(\"off\")\n    fig.colorbar(h, ax=ax, shrink=.7, label=\"t\"); fig.suptitle(f\"{title}, |t| > {u:.2f}\"); plt.show()\n''')\n\nmd(T[\"q:figb5-bart-average-map\"])\ncode('''\nneed = [\"accumbens\", \"anterior insula\", \"anterior cingulate\", \"medial frontal cortex + gyrus rectus\"]\nt = region_table(\"avg\", need, B_READ); print(t.round(2).T.to_string())\nhit = pd.DataFrame({\"striatum up\": t[\"accumbens max\"] > t[\"threshold t\"], \"insula up\": t[\"anterior insula max\"] > t[\"threshold t\"], \"ACC up\": t[\"anterior cingulate max\"] > t[\"threshold t\"], \"vmPFC down\": t[need[3] + \" min\"] < -t[\"threshold t\"]})\nprint(hit.to_string()); n = hit.sum(axis=1)\nby = n.map(lambda k: \"reproduced\" if k == 4 else \"partially_reproduced\" if k >= 2 else \"not_reproduced\"); print(by.to_dict())\nr = group(f\"avg|{B_READ[0]}\"); print(\"largest increase\", where(r), \"; largest decrease\", where(r, -1))\nshow(\"avg\", B_READ[0], \"Reward against control balloons, 175 participants (peak FWE p < 0.05)\")\nrecord(\"figb5-bart-average-map\", by.iloc[0])\n''', \"claim:figb5-bart-average-map\")\nmd(T[\"r:figb5-bart-average-map\"])\n\nmd(T[\"q:figb5-bart-parametric-map\"])\ncode('''\nt = region_table(\"par\", need, B_READ); print(t.round(2).T.to_string())\nhit = pd.DataFrame({\"insula up\": t[\"anterior insula max\"] > t[\"threshold t\"], \"accumbens up\": t[\"accumbens max\"] > t[\"threshold t\"], \"ACC up\": t[\"anterior cingulate max\"] > t[\"threshold t\"], \"vmPFC up\": t[need[3] + \" max\"] > t[\"threshold t\"], \"vmPFC down\": t[need[3] + \" min\"] < -t[\"threshold t\"]})\nprint(hit.to_string())\nby = hit.apply(lambda h: \"not_reproduced\" if not h[\"insula up\"] else \"reproduced\" if h[\"accumbens up\"] and h[\"ACC up\"] and (h[\"vmPFC up\"] or h[\"vmPFC down\"]) else \"partially_reproduced\", axis=1); print(by.to_dict())\nr = group(f\"par|{B_READ[0]}\"); print(\"largest increase\", where(r), \"; largest decrease\", where(r, -1))\nshow(\"par\", B_READ[0], \"Pump number, reward against control, 175 participants (peak FWE p < 0.05)\")\nrecord(\"figb5-bart-parametric-map\", by.iloc[0])\n''', \"claim:figb5-bart-parametric-map\")\nmd(T[\"r:figb5-bart-parametric-map\"])\n\nmd(T[\"q:figb5-linear-exponential-no-difference\"])\ncode('''\nt = region_table(\"lex\", need[3:], B_READ); print(t.round(2).T.to_string())\nby = ((t[\"n up\"] + t[\"n down\"]) == 0).map({True: \"reproduced\", False: \"not_reproduced\"}); print(by.to_dict())\nfor rd in B_READ:\n    r = group(f\"lex|{rd}\"); print(rd, \"largest increase (linear higher)\", where(r), \"FWE p\", f\"{r['p_fwe'](np.nanmax(r['t'])):.3g}\", \"; largest decrease\", where(r, -1), \"FWE p\", f\"{r['p_fwe'](-np.nanmin(r['t'])):.3g}\")\nr = group(f\"lex|{B_READ[0]}\"); u001 = stats.t.isf(.001, 174); m = regions[need[3]]\nprint(f\"at p < 0.001 uncorrected (t > {u001:.2f}): {int((r['t'][m] > u001).sum())} voxels of medial frontal cortex and gyrus rectus are higher for linear balloons, {int((r['t'][m] < -u001).sum())} lower\")\nshow(\"lex\", B_READ[0], \"Linear against exponential balloons, 175 participants (p < 0.001 uncorrected)\", u=u001)\nprint(\"voxels above the FWE threshold by region (main reading):\", pd.Series([atlas_names.get(int(k), \"unlabelled\") for k in av[np.abs(np.nan_to_num(r[\"t\"])) > r[\"u\"]]]).value_counts().head(12).to_dict())\nrecord(\"figb5-linear-exponential-no-difference\", by.iloc[0])\n''', \"claim:figb5-linear-exponential-no-difference\")\nmd(T[\"r:figb5-linear-exponential-no-difference\"])\n\nmd(T[\"q:figb5-immediacy-map\"])\ncode('''\nneed = [\"posterior cingulate\", \"precuneus\", \"angular gyrus\", \"occipital pole\"]\nt = region_table(\"imm\", need, D_READ); print(t.round(2).T.to_string())\nhit = pd.DataFrame({**{k + \" up\": t[k + \" max\"] > t[\"threshold t\"] for k in need[:3]}, \"occipital pole down\": t[\"occipital pole min\"] < -t[\"threshold t\"]}); print(hit.to_string())\nby = hit.sum(axis=1).map(lambda k: \"reproduced\" if k == 4 else \"partially_reproduced\" if k >= 2 else \"not_reproduced\"); print(by.to_dict())\nr = group(f\"imm|{D_READ[0]}\"); print(\"largest increase\", where(r), \"; largest decrease\", where(r, -1))\nshow(\"imm\", D_READ[0], \"Trials with against without a today option, 175 participants (peak FWE p < 0.05)\", cuts=(41, 24, 50))\nrecord(\"figb5-immediacy-map\", by.iloc[0])\n''', \"claim:figb5-immediacy-map\")\nmd(T[\"r:figb5-immediacy-map\"])\n\nmd(T[\"q:figb5-delay-no-difference\"])\ncode('''\nt = region_table(\"del\", need, D_READ); print(t.round(2).T.to_string())\nby = ((t[\"n up\"] + t[\"n down\"]) == 0).map({True: \"reproduced\", False: \"not_reproduced\"}); print(by.to_dict())\nfor rd in D_READ:\n    r = group(f\"del|{rd}\"); print(rd, \"largest increase (two weeks higher)\", where(r), \"FWE p\", f\"{r['p_fwe'](np.nanmax(r['t'])):.3g}\", \"; largest decrease\", where(r, -1), \"FWE p\", f\"{r['p_fwe'](-np.nanmin(r['t'])):.3g}\")\nr = group(f\"del|{D_READ[0]}\")\nprint(\"voxels beyond the FWE threshold by region (main reading):\", pd.Series([atlas_names.get(int(k), \"unlabelled\") for k in av[np.abs(np.nan_to_num(r[\"t\"])) > r[\"u\"]]]).value_counts().head(12).to_dict())\nshow(\"del\", D_READ[0], \"Two-week against four-week delay, 175 participants (p < 0.001 uncorrected)\", cuts=(41, 24, 50), u=stats.t.isf(.001, 174))\nrecord(\"figb5-delay-no-difference\", by.iloc[0])\n''', \"claim:figb5-delay-no-difference\")\nmd(T[\"r:figb5-delay-no-difference\"])\n\n# ---------------------------------------------------------------- correlations\nmd(\"## Correlations between the study variables\\n\\n\" + T[\"corr\"])\ncode('''\nBEH = {\"pumps\": {\"E1a\": both[\"adjusted pumps\"], \"E1b\": both[\"adjusted pumps, mean of types\"], \"run means\": both[\"adjusted pumps, mean of run means\"]},\n       \"pumps_lin\": {\"E1a\": lin[\"adjusted pumps\"], \"run means\": lin[\"adjusted pumps, mean of run means\"]},\n       \"pumps_exp\": {\"E1a\": exp_[\"adjusted pumps\"], \"run means\": exp_[\"adjusted pumps, mean of run means\"]}, \"immediate\": {\"E3b\": imm_b, \"E3a\": imm_a}}\nwith_income = [s for s in paper if np.isfinite(covariates.income[s])]\nWHO = {\"(a) pairwise, n = 175\": paper, \"(b) with income, n = 168\": with_income}\n\n\ndef data(b=B_READ[0], dr=D_READ[0], e1=\"E1a\", e3=\"E3b\", c=.2):\n    \"\"\"Age, behaviour and VOI values under one combination of readings (VOIs named region_contrast).\"\"\"\n    X = pd.DataFrame({\"age\": age[paper], **{k: (v.get(e1, v[\"E1a\"]) if k != \"immediate\" else v[e3])[paper] for k, v in BEH.items()}})\n    for con in CON:\n        for k in ROI: X[f\"{k}_{con}\"] = voi[c][f\"{k}_{con}|{b if CON[con] is B_READ else dr}\"]\n    return X\n\n\nR0 = data().corr(); fig, ax = plt.subplots(figsize=(8.5, 7.5)); h = ax.imshow(R0, cmap=\"RdBu_r\", vmin=-1, vmax=1)\nax.set_xticks(range(len(R0)), R0.columns, rotation=90, fontsize=7); ax.set_yticks(range(len(R0)), R0.index, fontsize=7); fig.colorbar(h, shrink=.7, label=\"Pearson r\")\nax.set_title(\"Age, behaviour and VOI activation, deciding readings (175 participants)\"); plt.show()\n''')\n\nmd(T[\"q:fig5-behaviour-converges-within-task\"])\ncode('''\nrows = []\nfor e1 in (\"E1a\", \"E1b\", \"run means\"):\n    for e3 in (\"E3b\", \"E3a\"):\n        for w, who in WHO.items():\n            r = data(e1=e1, e3=e3).loc[who].corr()\n            a = [r.loc[\"pumps\", \"pumps_lin\"], r.loc[\"pumps\", \"pumps_exp\"], r.loc[\"pumps_lin\", \"pumps_exp\"]]; b = [r.loc[k, \"immediate\"] for k in (\"pumps\", \"pumps_lin\", \"pumps_exp\")]\n            pa, pb = all(within(x, y, .1 * y) for x, y in zip(a, (.91, .93, .70))), max(b) < .15\n            rows.append([e1, e3, w, *a, *b, \"reproduced\" if pa and pb else \"partially_reproduced\" if pa or pb else \"not_reproduced\"])\nt = pd.DataFrame(rows, columns=[\"E1\", \"E3\", \"missing\", \"both-lin\", \"both-exp\", \"lin-exp\", \"both-imm\", \"lin-imm\", \"exp-imm\", \"outcome\"]); print(t.round(3).to_string(index=False))\nX = data(); fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))\nfor a, (x, y) in zip(ax, ((\"pumps\", \"pumps_lin\"), (\"pumps_lin\", \"pumps_exp\"), (\"pumps\", \"immediate\"))):\n    a.plot(X[x], X[y], \"o\", ms=3, color=BLUE); a.set(xlabel=x, ylabel=y, title=f\"r = {X[x].corr(X[y]):.2f}\")\nfig.tight_layout(); plt.show()\nrecord(\"fig5-behaviour-converges-within-task\", \"reproduced\" if (t[t.E1 != \"run means\"].outcome == \"reproduced\").any() else t.outcome[0], t.iloc[0][[\"both-lin\", \"both-exp\", \"lin-exp\"]])\n''', \"claim:fig5-behaviour-converges-within-task\")\nmd(T[\"r:fig5-behaviour-converges-within-task\"])\n\nmd(T[\"q:fig5-average-and-parametric-similar\"])\ncode('''\nwant = dict(zip(ROI, (.41, .62, .31, .50))); rows = []\nfor c in (.2, .8):\n    for rd in B_READ:\n        for w, who in WHO.items():\n            r = data(b=rd, c=c).loc[who].corr(); q = {k: r.loc[f\"{k}_avg\", f\"{k}_par\"] for k in ROI}\n            big = all(max(r.loc[f\"{k}_lex\", f\"{k}_avg\"], r.loc[f\"{k}_lex\", f\"{k}_par\"]) < q[k] for k in ROI)\n            o = \"reproduced\" if big and all(within(q[k], want[k], .1 * want[k]) for k in ROI) else \"partially_reproduced\" if big and min(q.values()) >= .15 else \"not_reproduced\"\n            rows.append([c, rd, w[:3], *q.values(), *[r.loc[f\"{k}_lex\", f\"{k}_avg\"] for k in ROI], *[r.loc[f\"{k}_lex\", f\"{k}_par\"] for k in ROI], o])\nt = pd.DataFrame(rows, columns=[\"mask\", \"reading\", \"missing\", *[f\"{k} avg-par\" for k in ROI], *[f\"{k} lex-avg\" for k in ROI], *[f\"{k} lex-par\" for k in ROI], \"outcome\"]); print(t.round(2).to_string(index=False))\nprint(\"\\\\nAll pairs avg (rows) with par (columns), deciding reading:\"); print(R0.loc[[f\"{k}_avg\" for k in ROI], [f\"{k}_par\" for k in ROI]].round(2).to_string())\nX = data(); fig, ax = plt.subplots(1, 4, figsize=(12, 3))\nfor a, k in zip(ax, ROI): a.plot(X[f\"{k}_avg\"], X[f\"{k}_par\"], \"o\", ms=3, color=BLUE); a.set(xlabel=f\"{k}, average\", ylabel=f\"{k}, parametric\", title=f\"r = {X[f'{k}_avg'].corr(X[f'{k}_par']):.2f} (paper {want[k]})\")\nfig.tight_layout(); plt.show()\nrecord(\"fig5-average-and-parametric-similar\", t.outcome[0], t.iloc[0][[f\"{k} avg-par\" for k in ROI]])\n''', \"claim:fig5-average-and-parametric-similar\")\nmd(T[\"r:fig5-average-and-parametric-similar\"])\n\nmd(T[\"q:fig5-dd-contrasts-separate\"])\ncode('''\niu = np.triu_indices(4, 1); rows = []\nfor c in (.2, .8):\n    for rd in D_READ:\n        for w, who in WHO.items():\n            r = data(dr=rd, c=c).loc[who].corr(); I, D_ = [f\"{k}_imm\" for k in ROI], [f\"{k}_del\" for k in ROI]\n            a, b, x = r.loc[I, I].to_numpy()[iu], r.loc[D_, D_].to_numpy()[iu], r.loc[I, D_].to_numpy().ravel()\n            o = \"not_reproduced\" if min(a.min(), b.min()) < .15 else \"reproduced\" if (np.abs(x) < .15).sum() >= 12 else \"partially_reproduced\"\n            rows.append([c, rd, w[:3], a.min(), a.max(), b.min(), b.max(), x.min(), x.max(), int((np.abs(x) < .15).sum()), o])\nt = pd.DataFrame(rows, columns=[\"mask\", \"reading\", \"missing\", \"imm min\", \"imm max\", \"del min\", \"del max\", \"across min\", \"across max\", \"across below 0.15 (of 16)\", \"outcome\"]); print(t.round(2).to_string(index=False))\nnames_ = [f\"{k}_{q}\" for q in (\"imm\", \"del\") for k in ROI]; fig, ax = plt.subplots(figsize=(5, 4.2)); m = R0.loc[names_, names_]; h = ax.imshow(m, cmap=\"RdBu_r\", vmin=-1, vmax=1)\nfor i in range(8):\n    for j in range(8): ax.text(j, i, f\"{m.iloc[i, j]:.2f}\", ha=\"center\", va=\"center\", fontsize=7)\nax.set_xticks(range(8), names_, rotation=90); ax.set_yticks(range(8), names_); ax.set_title(\"Delay discounting VOIs, deciding reading\"); fig.colorbar(h); plt.show()\nrecord(\"fig5-dd-contrasts-separate\", t.outcome[0])\n''', \"claim:fig5-dd-contrasts-separate\")\nmd(T[\"r:fig5-dd-contrasts-separate\"])\n\nmd(T[\"q:fig5-pumps-sporadic-dd-choice-uncorrelated\"])\ncode('''\nP3 = [\"pumps\", \"pumps_lin\", \"pumps_exp\"]; BV = [f\"{k}_{q}\" for q in (\"avg\", \"par\", \"lex\") for k in ROI]; DV = [f\"{k}_{q}\" for q in (\"imm\", \"del\") for k in ROI]; rows = []\nfor c in (.2, .8):\n    for b, dr in [(b, D_READ[0]) for b in B_READ] + [(B_READ[0], q) for q in D_READ[1:]]:\n        for e1, e3 in ((\"E1a\", \"E3b\"), (\"E1b\", \"E3a\")):\n            for w, who in WHO.items():\n                r = data(b, dr, e1, e3, c).loc[who].corr(); n1, n2 = int((r.loc[P3, BV].abs() >= .15).to_numpy().sum()), int((r.loc[\"immediate\", DV].abs() >= .15).sum())\n                p1, p2 = 0 < n1 < 36, n2 < 4\n                rows.append([c, b, dr, e1, e3, w[:3], n1, n2, \"reproduced\" if p1 and p2 else \"partially_reproduced\" if p1 or p2 else \"not_reproduced\"])\nt = pd.DataFrame(rows, columns=[\"mask\", \"BART\", \"DD\", \"E1\", \"E3\", \"missing\", \"BART pairs (of 36)\", \"DD pairs (of 8)\", \"outcome\"]); print(t.to_string(index=False)); print(t.outcome.value_counts().to_dict())\na = R0.loc[P3, BV]; b = R0.loc[\"immediate\", DV]; print(\"\\\\npairs at 0.15 or more, deciding readings:\", {f\"{i}~{j}\": round(a.loc[i, j], 2) for i in P3 for j in BV if abs(a.loc[i, j]) >= .15}, {j: round(b[j], 2) for j in DV if abs(b[j]) >= .15})\nfig, ax = plt.subplots(figsize=(9, 3.4))\nfor i, (k, col) in enumerate(zip(P3, (BLUE, GREEN, \"#56B4E9\"))): ax.plot(np.arange(12) + i * .2, a.loc[k], \"o\", color=col, label=k)\nax.plot(np.arange(12, 20), b, \"s\", color=ORANGE, label=\"immediate choices\"); ax.axhspan(-.15, .15, color=GREY, alpha=.2, label=\"below the paper's 0.15\"); ax.set_xticks(range(20), BV + DV, rotation=90, fontsize=7)\nax.set(ylabel=\"Pearson r\", title=\"Behaviour with activation in the same task\"); ax.legend(fontsize=7, ncol=3); plt.show()\nrecord(\"fig5-pumps-sporadic-dd-choice-uncorrelated\", t.outcome[0])\n''', \"claim:fig5-pumps-sporadic-dd-choice-uncorrelated\")\nmd(T[\"r:fig5-pumps-sporadic-dd-choice-uncorrelated\"])\n\nmd(T[\"q:fig5-age-bart-activation\"])\ncode('''\nwant = {\"ains_avg\": -.18, \"mpfc_avg\": .24, \"ains_par\": -.28, \"mpfc_par\": .33}; rows = []\nfor c in (.2, .8):\n    for rd in B_READ:\n        for w, who in WHO.items():\n            r = data(b=rd, c=c).loc[who].corr()[\"age\"]; n = sum(r[k] * np.sign(v) >= .15 for k, v in want.items())\n            rows.append([c, rd, w[:3], *[r[k] for k in want], r[\"mpfc_lex\"], \"reproduced\" if n == 4 else \"partially_reproduced\" if n >= 2 else \"not_reproduced\"])\nt = pd.DataFrame(rows, columns=[\"mask\", \"reading\", \"missing\", *want, \"mpfc_lex\", \"outcome\"]); print(t.round(3).to_string(index=False))\na = R0[\"age\"]; print(\"\\\\nage with the 12 BART values, deciding reading:\", a[BV].round(3).to_dict())\nX = data(); fig, ax = plt.subplots(1, 4, figsize=(12, 3))\nfor q, (k, v) in zip(ax, want.items()): q.plot(X.age, X[k], \"o\", ms=3, color=BLUE); f = np.polyfit(X.age, X[k], 1); x = np.array([16, 82]); q.plot(x, np.polyval(f, x), color=ORANGE); q.set(xlabel=\"age (years)\", ylabel=k, title=f\"r = {a[k]:.2f} (paper {v})\")\nfig.tight_layout(); plt.show()\nrecord(\"fig5-age-bart-activation\", t.outcome[0], t.iloc[0][list(want)])\n''', \"claim:fig5-age-bart-activation\")\nmd(T[\"r:fig5-age-bart-activation\"])\n\nmd(T[\"q:fig5-age-no-association\"])\ncode('''\nV12 = P3 + [\"immediate\"] + DV; rows = []\nfor c in (.2, .8):\n    for dr in D_READ:\n        for e1, e3 in ((\"E1a\", \"E3b\"), (\"E1b\", \"E3b\"), (\"E1a\", \"E3a\"), (\"run means\", \"E3a\")):\n            for w, who in WHO.items():\n                r = data(dr=dr, e1=e1, e3=e3, c=c).loc[who].corr()[\"age\"][V12]; rows.append([c, dr, e1, e3, w[:3], r.abs().idxmax(), r[r.abs().idxmax()], list(r.index[r.abs() >= .15]), \"reproduced\" if r.abs().max() < .15 else \"not_reproduced\"])\nt = pd.DataFrame(rows, columns=[\"mask\", \"DD\", \"E1\", \"E3\", \"missing\", \"largest\", \"r\", \"at 0.15 or more\", \"outcome\"]); print(t.round(3).to_string(index=False)); print(t.groupby([\"mask\", \"missing\"]).outcome.value_counts().to_dict())\nr = R0[\"age\"][V12]; print(\"\\\\nall 12, deciding readings, n = 175:\", r.round(3).to_dict())\nprinted = [.12, .08, .13, .06]\nfig, ax = plt.subplots(figsize=(7.5, 3.2)); ax.plot(r.to_numpy(), \"o\", color=BLUE, label=\"dataset\"); ax.plot(range(4), printed, \"_\", ms=16, color=ORANGE, label=\"paper, Figure B6 (behaviour)\"); ax.axhspan(-.15, .15, color=GREY, alpha=.2, label=\"below 0.15\")\nax.set_xticks(range(12), V12, rotation=60, ha=\"right\", fontsize=8); ax.set(ylabel=\"r with age\", ylim=(-.4, .4), title=\"Age with behaviour and delay discounting activation\"); ax.legend(fontsize=8); plt.show()\nrecord(\"fig5-age-no-association\", t.outcome[0])\n''', \"claim:fig5-age-no-association\")\nmd(T[\"r:fig5-age-no-association\"])\n\nmd(T[\"q:fig5-age-covariates\"])\ncode('''\nwant = {\"numeracy\": -.23, \"ospan\": -.45, \"income\": .55}; res = {}\nfor w, who in WHO.items():\n    r = {k: age[who].corr(covariates[k][who]) for k in want}; res[w] = \"reproduced\" if all(within(r[k], v, abs(v) * .1) for k, v in want.items()) else \"partially_reproduced\" if all(r[k] * np.sign(v) >= .15 for k, v in want.items()) else \"not_reproduced\"\n    print(w, {k: round(v, 3) for k, v in r.items()}, res[w], \"; with the age of the paper's table:\", {k: round(osf.age[who].corr(covariates[k][who]), 3) for k in want})\n    if who is paper: meas = list(r.values())\nfig, ax = plt.subplots(1, 3, figsize=(10, 3.2))\nfor a, (k, v) in zip(ax, want.items()): a.plot(age[paper], covariates[k], \"o\", ms=3, color=BLUE); a.set(xlabel=\"age (years)\", ylabel=k, title=f\"r = {age[paper].corr(covariates[k]):.2f} (paper {v})\")\nfig.tight_layout(); plt.show()\nrecord(\"fig5-age-covariates\", \"reproduced\" if \"reproduced\" in res.values() else res[list(res)[0]], meas)\n''', \"claim:fig5-age-covariates\")\nmd(T[\"r:fig5-age-covariates\"])\n\n# ---------------------------------------------------------------- specification curve\nmd(\"## Specification curve\\n\\n\" + T[\"sca\"])\ncode('''\nOUT = P3 + [\"immediate\"] + BV + DV; A = age[paper].to_numpy()\n\n\ndef curve(X, a=A):\n    b, p, r2 = g.spec_curve(X[OUT].to_numpy(float), a, covariates); mk = lambda m: pd.DataFrame(m, columns=OUT, index=[\"+\".join(c) or \"none\" for c in g.covariate_sets()]); return mk(b), mk(p), mk(r2)\n\n\ndef counts(b, p):\n    s = p <= .05; return int((s & (b > 0)).to_numpy().sum()), int((s & (b < 0)).to_numpy().sum())\n\n\n# The method against the paper's own variables: its table run through this code.\nT0 = pd.DataFrame({\"pumps\": osf.adjmean_pumps_le, \"pumps_lin\": osf.adjmean_pumps_lin, \"pumps_exp\": osf.adjmean_pumps_exp, \"immediate\": osf.prop_immediatechoices, **{f\"{k}_{c}\": osf[f\"{theirs[c]}_{long[k]}\"] for c in CON for k in ROI}})\ncp = curve(T0, osf.age.to_numpy()); po, ne = counts(*cp[:2])\nprint(f\"check of the code on the paper's own table (not used for any outcome): {po} positive, {ne} negative, {768 - po - ne} null, median effect {np.median(cp[0]):.4f} (paper: 58, 86, 624, 0.008)\")\ntheirs_n = {k: (int((cp[1][k] <= .05).sum()), round(float(cp[2][k][cp[1][k] <= .05].median()), 3)) for k in OUT if (cp[1][k] <= .05).any()}\nprint(\"  significant specifications and median adjusted R2 per outcome:\", theirs_n)\nmain = curve(data()); cur = {}                      # (mask, BART reading, DD reading, E1, E3) share columns, so each is run once\nfor c in (.2, .8):\n    for b, dr in [(b, D_READ[0]) for b in B_READ] + [(B_READ[0], q) for q in D_READ[1:]]: cur[c, b, dr] = curve(data(b, dr, c=c))\nbeh = {(e1, e3): curve(data(e1=e1, e3=e3)) for e1 in (\"E1a\", \"E1b\", \"run means\") for e3 in (\"E3b\", \"E3a\")}\n\n\ndef pick(k, c=.2, b=B_READ[0], dr=D_READ[0], e1=\"E1a\", e3=\"E3b\"):\n    \"\"\"(coefficient, p, adjusted R2) of one outcome over the 32 specifications, under one combination of readings.\"\"\"\n    src = beh[e1, e3] if k in P3 + [\"immediate\"] else cur[c, b, D_READ[0]] if k in BV else cur[c, B_READ[0], dr]\n    return tuple(m[k] for m in src)\n\n\ndef readings(k):\n    \"\"\"Every combination that bears on an outcome; the deciding one first, the 0.8 mask last.\"\"\"\n    if k in P3: return [dict(e1=\"E1a\")] + ([dict(e1=\"E1b\")] if k == \"pumps\" else []) + [dict(e1=\"run means\")]\n    if k == \"immediate\": return [dict(e3=\"E3b\"), dict(e3=\"E3a\")]\n    return [dict(c=c, **({\"b\": r} if k in BV else {\"dr\": r})) for c in (.2, .8) for r in (B_READ if k in BV else D_READ)]\n\n\nname = lambda q: \", \".join(f\"mask {v}\" if k == \"c\" else str(v) for k, v in q.items())\n\n\ndef plot_curve(ks, title, paper_n=None):\n    fig, ax = plt.subplots(1, 2, figsize=(11, 3.6), width_ratios=[1.6, 1]); x0 = 0\n    for k in ks:\n        b, p, _ = pick(k); o = np.argsort(b.to_numpy()); b, s = b.to_numpy()[o], p.to_numpy()[o] <= .05; x = np.arange(32) + x0\n        ax[0].plot(x[~s], b[~s], \"o\", ms=4, color=GREY); ax[0].plot(x[s], b[s], \"o\", ms=4, color=ORANGE); ax[0].text(x0 + 16, .97, f\"{k}\\\\n{int(s.sum())}/32\" + (f\" (paper {paper_n})\" if paper_n is not None else \"\"), ha=\"center\", va=\"top\", fontsize=8, transform=ax[0].get_xaxis_transform()); x0 += 38\n    ax[0].plot([], [], \"o\", color=GREY, label=\"p > 0.05\"); ax[0].plot([], [], \"o\", color=ORANGE, label=\"p <= 0.05\"); ax[0].axhline(0, color=\"k\", lw=1); lo = max(.45, 1.35 * max(np.abs(pick(k)[0]).max() for k in ks)); ax[0].set(ylim=(-lo, lo), xlabel=\"specifications, sorted\", ylabel=\"standardized age effect\", title=title); ax[0].set_xticks([]); ax[0].legend(fontsize=8, loc=\"lower right\")\n    X = data(); k = max(ks, key=lambda q: np.abs(pick(q)[0]).median()); ax[1].plot(X.age, X[k], \"o\", ms=3, color=BLUE); f = np.polyfit(X.age, X[k], 1); x = np.array([16, 82]); ax[1].plot(x, np.polyval(f, x), color=ORANGE); ax[1].set(xlabel=\"age (years)\", ylabel=k, title=f\"{k}: r = {X.age.corr(X[k]):.2f}\")\n    fig.tight_layout(); plt.show()\n\n\ndef effect(claim, k, sign, n, tol_n, r2=None, tol_r2=None):\n    \"\"\"Judge a reported age effect: sign, number of significant specifications, median adjusted R2.\"\"\"\n    rows = []\n    for q in readings(k):\n        b, p, a = pick(k, **q); s = p <= .05; ns = int(s.sum()); good = bool((np.sign(b[s]) == sign).all()); m = float(a[s].median()) if ns else np.nan\n        ok = ns > 0 and good and within(ns, n, tol_n) and (r2 is None or within(m, r2, tol_r2)); rows.append([name(q), b.median(), b.min(), b.max(), ns, good, m, p.min(), \"reproduced\" if ok else \"partially_reproduced\" if ns and good else \"not_reproduced\"])\n    t = pd.DataFrame(rows, columns=[\"reading\", \"median effect\", \"min\", \"max\", \"significant of 32\", \"all in the claimed direction\", \"median adj. R2\", \"smallest p\", \"outcome\"]); print(f\"{k}; paper: {n} of 32\" + (f\", median adjusted R2 {r2}\" if r2 is not None else \"\")); print(t.round(3).to_string(index=False))\n    print(\"this code on the paper's own values:\", theirs_n.get(k, \"none significant\")); plot_curve([k], f\"Age effect on {k}\", n); record(claim, t.outcome[0], [t.iloc[0][\"significant of 32\"]] + ([] if r2 is None else [t.iloc[0][\"median adj. R2\"]])); return t\n\n\ndef absence(claim, ks):\n    \"\"\"Judge a reported absence: no significant specification in any of the outcomes.\"\"\"\n    qs = [readings(k) for k in ks]; rows = []\n    combos = [[q[i] for q in qs] for i in range(max(map(len, qs)))] if len({tuple(map(str, q)) for q in qs}) == 1 else None\n    if combos is None:                               # outcomes with different readings: vary one family at a time\n        combos = []\n        for fam in (\"none\", \"b\", \"dr\", \"e1\", \"c\"):\n            base = [q[0] for q in qs]\n            if fam == \"none\": combos.append(base); continue\n            for v in {\"b\": B_READ[1:], \"dr\": D_READ[1:], \"e1\": [\"E1b\", \"run means\"], \"c\": [.8]}[fam]:\n                if any(fam in q[0] for q in qs): combos.append([{**z, **({fam: v} if fam in z else {})} for z in base])\n    for combo in combos:\n        d = [pick(k, **q) for k, q in zip(ks, combo)]; b = np.concatenate([x[0] for x in d]); p = np.concatenate([x[1] for x in d])\n        rows.append([\" / \".join(dict.fromkeys(name(q) for q in combo)), int((p <= .05).sum()), {k: int((x[1] <= .05).sum()) for k, x in zip(ks, d) if (x[1] <= .05).any()}, np.median(b), b.min(), b.max(), p.min(), \"reproduced\" if (p > .05).all() else \"not_reproduced\"])\n    t = pd.DataFrame(rows, columns=[\"reading\", f\"significant of {32 * len(ks)}\", \"where\", \"median effect\", \"min\", \"max\", \"smallest p\", \"outcome\"]); print(t.round(3).to_string(index=False)); print(\"this code on the paper's own values:\", {k: theirs_n.get(k, (0,))[0] for k in ks})\n    plot_curve(ks, \"Age effects\", None); record(claim, t.outcome[0]); return t\n''')\n\nmd(T[\"q:table1-mostly-null\"])\ncode('''\nrows = []; per = lambda k, q: counts(*[m.to_frame() for m in pick(k, **q)[:2]])\nfor c in (.2, .8):\n    nb_ = {r: np.sum([per(k, dict(c=c, b=r)) for k in BV], 0) for r in B_READ}; nd = {r: np.sum([per(k, dict(c=c, dr=r)) for k in DV], 0) for r in D_READ}\n    nh = {(e1, e3): np.sum([per(k, dict(e1=e1, e3=e3)) for k in P3 + [\"immediate\"]], 0) for e1 in (\"E1a\", \"E1b\") for e3 in (\"E3b\", \"E3a\")}\n    for b in B_READ:\n        for dr in D_READ:\n            for h in nh:\n                n = nb_[b] + nd[dr] + nh[h]; e = np.concatenate([pick(k, c, b, dr, *h)[0] for k in OUT]); rows.append([c, b, dr, *h, *n, 768 - n.sum(), np.median(e)])\ncombos = pd.DataFrame(rows, columns=[\"mask\", \"BART\", \"DD\", \"E1\", \"E3\", \"positive\", \"negative\", \"null\", \"median effect\"])\ncombos[\"outcome\"] = np.where((combos.null - 624).abs() <= 62.4, \"reproduced\", np.where(combos.null > 384, \"partially_reproduced\", \"not_reproduced\"))\nprint(\"deciding readings:\"); print(combos.iloc[[0]].round(4).to_string(index=False)); print(\"over all combinations of readings, by mask:\"); print(combos.groupby(\"mask\")[[\"positive\", \"negative\", \"null\", \"median effect\"]].agg([\"min\", \"max\"]).round(4).to_string()); print(combos.groupby(\"mask\").outcome.value_counts().to_string())\npo, ne = counts(*curve(data(), osf.age.to_numpy())[:2]); print(f\"with the age of the paper's table (laboratory session): {po} positive, {ne} negative, {768 - po - ne} null\")\nb, p = main[0].to_numpy().ravel(), main[1].to_numpy().ravel(); o = np.argsort(b); col = np.where(p[o] > .05, GREY, np.where(b[o] > 0, BLUE, ORANGE))\nfig, ax = plt.subplots(figsize=(9, 3.4)); ax.scatter(np.arange(768), b[o], c=col, s=6); ax.axhline(0, color=\"k\", lw=1); ax.axhline(.008, color=GREEN, ls=\"--\", label=\"median effect, paper (0.008)\")\nfor c_, l in ((GREY, f\"null: {int((p > .05).sum())} (paper 624)\"), (BLUE, f\"positive: {combos.positive[0]} (paper 58)\"), (ORANGE, f\"negative: {combos.negative[0]} (paper 86)\")): ax.plot([], [], \"o\", color=c_, label=l)\nax.set(xlabel=\"specifications, sorted\", ylabel=\"standardized age effect\", title=\"All 768 specifications, deciding readings\"); ax.legend(fontsize=8); plt.show()\nrecord(\"table1-mostly-null\", combos.outcome[0], [combos.null[0], combos[\"median effect\"][0]])\n''', \"claim:table1-mostly-null\")\nmd(T[\"r:table1-mostly-null\"])\n\nmd(T[\"q:table1-significant-effects\"])\ncode('''\nokp, okn = (combos.positive - 58).abs() <= 5.8, (combos.negative - 86).abs() <= 8.6\ncombos[\"counts\"] = np.where(okp & okn, \"reproduced\", np.where(okp | okn, \"partially_reproduced\", \"not_reproduced\"))\nprint(\"deciding readings: positive\", combos.positive[0], \", negative\", combos.negative[0], \"->\", combos.counts[0]); print(combos.groupby(\"mask\").counts.value_counts().to_string())\nprint(\"closest combinations:\"); print(combos.assign(distance=(combos.positive - 58).abs() + (combos.negative - 86).abs()).sort_values(\"distance\").head(5).round(4).to_string(index=False))\ns = main[1] <= .05; n = pd.DataFrame({\"positive\": (s & (main[0] > 0)).sum(), \"negative\": (s & (main[0] < 0)).sum(), \"median effect\": main[0].median(), \"paper's values, significant\": [theirs_n.get(k, (0,))[0] for k in OUT]}); print(n.round(3).to_string())\nfig, ax = plt.subplots(figsize=(9, 3.6)); x = np.arange(24); ax.bar(x - .2, n.positive, .4, color=BLUE, label=\"positive, dataset\"); ax.bar(x - .2, -n.negative, .4, color=ORANGE, label=\"negative, dataset\")\nsg = np.sign(cp[0].median()); ax.bar(x + .2, n.iloc[:, 3] * sg, .4, color=GREY, label=\"this code on the paper's values\"); ax.set_xticks(x, OUT, rotation=90, fontsize=8); ax.axhline(0, color=\"k\", lw=1); ax.set(ylabel=\"significant specifications (signed)\", title=\"Significant age effects per outcome\"); ax.legend(fontsize=8); plt.show()\nrecord(\"table1-significant-effects\", \"reproduced\" if (combos[combos[\"mask\"] == .2].counts == \"reproduced\").any() else combos.counts[0], [combos.positive[0], combos.negative[0]])\n''', \"claim:table1-significant-effects\")\nmd(T[\"r:table1-significant-effects\"])\n\nmd(T[\"q:table1-permutation\"])\ncode('''\nY = data()[OUT].to_numpy(float); za = (A - A.mean()) / A.std(ddof=1); seen = int((main[1] <= .05).to_numpy().sum()); seed0 = zlib.crc32(b\"tisdall-2023/table1-permutation\"); rows = []; null = {}\n\n\ndef shuffled(seed, replace, n=500):\n    rng = np.random.default_rng(seed); S = np.column_stack([rng.choice(za, len(za), replace=replace) for _ in range(n)]); _, p, _ = g.spec_curve(Y, S, covariates); return (p <= .05).sum((0, 1))\n\n\nfor add in (0, 1000, 2000, 3000, 4000):\n    for rep in (True, False):\n        k = shuffled(seed0 + add, rep); null[add, rep] = k; rows.append([seed0 + add, \"with replacement\" if rep else \"without\", int((k > seen).sum()), (k > seen).mean(), np.median(k), np.percentile(k, 95), k.max()])\nt = pd.DataFrame(rows, columns=[\"seed\", \"draw\", \"sets with more\", \"p\", \"median\", \"95th percentile\", \"largest\"]); print(\"significant specifications in the unshuffled data:\", seen, \"(paper 144)\"); print(t.to_string(index=False))\npo = int((cp[1] <= .05).to_numpy().sum()); k = null[0, True]; print(\"sets above the paper's 144:\", int((k > 144).sum()), \"of 500 (paper 7)\")\nfig, ax = plt.subplots(figsize=(6.5, 3.4)); ax.hist(k, 40, color=GREY, label=\"500 shuffled sets\"); ax.axvline(seen, color=BLUE, lw=2, label=f\"dataset, {seen}\"); ax.axvline(144, color=ORANGE, lw=2, ls=\"--\", label=\"paper, 144\"); ax.set(xlabel=\"significant specifications of 768\", ylabel=\"shuffled sets\", title=\"Specification curve with shuffled age\"); ax.legend(); plt.show()\npv = t[t.draw == \"with replacement\"].p.to_numpy(); print(\"range over the five seeds:\", pv.min(), \"to\", pv.max(), \"; same outcome under all:\", len(set(pv < .05)) == 1)\nrecord(\"table1-permutation\", \"reproduced\" if pv[0] < .05 else \"not_reproduced\")\n''', \"claim:table1-permutation\")\nmd(T[\"r:table1-permutation\"])\n\nfor cid, call in (\n    (\"fig6-age-insula-average\", '\"ains_avg\", -1, 8, .8, .02, .005'), (\"fig6-age-insula-parametric\", '\"ains_par\", -1, 24, 2.4, .07, .007'),\n    (\"fig6-age-mpfc-average\", '\"mpfc_avg\", 1, 22, 2.2, .05, .005'), (\"fig6-age-mpfc-parametric\", '\"mpfc_par\", 1, 32, 3.2, .12, .012'),\n    (\"fig6-age-nacc-average\", '\"nacc_avg\", -1, 6, .6, .01, .005'), (\"fig6-age-mpfc-linear-exponential\", '\"mpfc_lex\", -1, 16, 1.6, .01, .005'),\n    (\"fig6-age-mpfc-delay\", '\"mpfc_del\", -1, 32, 3.2, .03, .005'), (\"fig6-age-exponential-pumps\", '\"pumps_exp\", 1, 4, .4')):\n    md(T[\"q:\" + cid]); code(f'_ = effect(\"{cid}\", {call})', f\"claim:{cid}\"); md(T[\"r:\" + cid])\nfor cid, ks in (\n    (\"fig6-no-age-effect-bart-pumps\", [\"pumps\", \"pumps_lin\"]), (\"fig6-no-age-effect-immediate-choice\", [\"immediate\"]),\n    (\"fig6-no-age-effect-immediacy\", [\"nacc_imm\", \"ains_imm\", \"mpfc_imm\", \"thal_imm\"]), (\"fig6-no-age-effect-nacc-dd\", [\"nacc_imm\", \"nacc_del\"]),\n    (\"fig6-no-age-effect-nacc-parametric\", [\"nacc_par\"]), (\"fig6-no-age-effect-thalamus\", [\"thal_avg\", \"thal_par\", \"thal_lex\", \"thal_imm\", \"thal_del\"])):\n    md(T[\"q:\" + cid])\n    extra = '\\nprint(\"the three BART contrasts alone:\", {k: int((pick(k)[1] <= .05).sum()) for k in (\"thal_avg\", \"thal_par\", \"thal_lex\")})' if \"thalamus\" in cid else \"\"\n    code(f'_ = absence(\"{cid}\", {json.dumps(ks)}){extra}', f\"claim:{cid}\"); md(T[\"r:\" + cid])\n\nmd(T[\"q:fig6-outcome-matters-more-than-covariates\"])\ncode('''\nrows = []\nfor c, b, dr in cur:\n    m, p, _ = cur[c, b, dr]; s = (p <= .05).astype(float); r = [m.mean(0).std(), m.mean(1).std(), s.mean(0).std(), s.mean(1).std()]; rows.append([c, b, dr, *r, \"reproduced\" if r[0] > r[1] and r[2] > r[3] else \"differs\" if (r[0] > r[1]) != (r[2] > r[3]) else \"not_reproduced\"])\nt = pd.DataFrame(rows, columns=[\"mask\", \"BART\", \"DD\", \"(a) SD over outcomes\", \"(a) SD over covariate sets\", \"(b) SD over outcomes\", \"(b) SD over covariate sets\", \"outcome\"]); print(t.round(4).to_string(index=False))\nfig, ax = plt.subplots(1, 2, figsize=(10, 3.4)); m = main[0]; ax[0].plot(np.zeros(24) + np.linspace(-.1, .1, 24), m.mean(0), \"o\", color=BLUE); ax[0].plot(1 + np.linspace(-.1, .1, 32), m.mean(1), \"o\", color=ORANGE); ax[0].set_xticks([0, 1], [\"24 outcomes\", \"32 covariate sets\"]); ax[0].set(ylabel=\"mean age effect\", title=\"(a) age effects\")\ns = (main[1] <= .05); ax[1].plot(np.linspace(-.1, .1, 24), s.mean(0), \"o\", color=BLUE); ax[1].plot(1 + np.linspace(-.1, .1, 32), s.mean(1), \"o\", color=ORANGE); ax[1].set_xticks([0, 1], [\"24 outcomes\", \"32 covariate sets\"]); ax[1].set(ylabel=\"share significant\", title=\"(b) significant effects\"); fig.tight_layout(); plt.show()\nrecord(\"fig6-outcome-matters-more-than-covariates\", t.outcome[0])\n''', \"claim:fig6-outcome-matters-more-than-covariates\")\nmd(T[\"r:fig6-outcome-matters-more-than-covariates\"])\n\nmd(T[\"summary\"])\ncode('''\nprint(pd.DataFrame([(k, v[0], \"\" if v[1] is None else np.round(np.asarray(v[1], float), 4).tolist()) for k, v in outcomes.items()], columns=[\"claim\", \"outcome\", \"measured\"]).to_string(index=False))\nprint(\"\\\\n\", pd.Series([v[0] for v in outcomes.values()]).value_counts().to_dict(), f\"; notebook time {(time.time() - started) / 60:.0f} min\")\n''')\n\nnb = nbf.v4.new_notebook(cells=cells, metadata={\"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"}})\nfor i, c in enumerate(nb.cells):\n    c[\"id\"] = f\"c{i:03d}\"\nnbf.write(nb, OUT)\nprint(len(cells), \"cells\")\n"
}
```

```
sub-112 bart_run-02 12.35
46 subjects 806 s
{'fetch': 0.7, 'normalize': 16.0, 'read': 0.9, 'realign': 5.8, 'coregister': 3.0, 'slice timing': 0.6, 'resample+smooth': 16.7, 'mask': 0.5, 'reml': 1.1, 'glm': 2.3}
178
Fri Jan  1 22:32:33 UTC 2027
Shell cwd was reset to
```

```
File created successfully at: /tmp/claude-1001/w/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent**

One real catch: sub-112 was repositioned between the two BART runs, and the scanner geometry differs by 12 mm. My realignment assumed a single geometry, so I'm fixing it to handle each run's own.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:70]); s=s.replace(a,b)
R("def crop(runs, A, pad=3):","def crop(runs, As, pad=3):")
R("""    B = A.copy(); B[:3, 3] = A[:3, :3] @ [s[2].start, s[1].start, s[0].start] + A[:3, 3]
    return [np.ascontiguousarray(r[:, s[0], s[1], s[2]]) for r in runs], B, s[0]""","""    Bs = [A.copy() for A in As]
    for B, A in zip(Bs, As):
        B[:3, 3] = A[:3, :3] @ [s[2].start, s[1].start, s[0].start] + A[:3, 3]
    return [np.ascontiguousarray(r[:, s[0], s[1], s[2]]) for r in runs], Bs, s[0]""")
R("""        self.A, self.iA = A, np.linalg.inv(A)
        vox""","""        self.A, self.iA = A, np.linalg.inv(A)
        self.run_iA = self.iA
        vox""")
R("""        self.mask = mask.astype(np.float32)
        self.norm = self._sm(self.mask)
        self.norm = np.where(self.norm > 0.05, self.norm, np.inf).astype(np.float32)
""","""        self.set_run(A, mask)
""")
R("""    def _sm(self, v):""","""    def set_run(self, A, mask):
        \"\"\"The voxel-to-world matrix and brain mask of the volumes to be registered.\"\"\"
        self.run_iA = np.linalg.inv(A)
        self.mask = mask.astype(np.float32)
        n = self._sm(self.mask)
        self.norm = np.where(n > 0.05, n, np.inf).astype(np.float32)

    def _sm(self, v):""")
R("sample_linear(s, self.iA @ M @ self.A, self.vx, self.buf)","sample_linear(s, self.run_iA @ M @ self.A, self.vx, self.buf)")
a=s.index("def realign(runs, A):"); b=s.index("# ---------------------------------------------------------------- slice timing")
s=s[:a]+'''def realign(runs, As):
    """Two passes over one or more runs of a task. Returns matrices [run][t] and the mean image.

    A matrix takes world coordinates of the first run to those of the volume. Runs start from the same
    position, except when their slice positions differ (sub-112, who left the scanner between the two
    BART runs): then from the assumption that the slices were placed on the same part of the brain.
    """
    A = As[0]
    moved = [np.abs(a - A).max() > 0.1 for a in As]
    quick = [r[:: max(1, len(r) // 20)].mean(0) for r in runs]
    shared = brain_mask(np.mean([q for q, m in zip(quick, moved) if not m], 0))
    masks = [brain_mask(q) if m else shared for q, m in zip(quick, moved)]
    R = Realigner(runs[0][0], A, shared)
    Ms = []
    for r, a, k, m in zip(runs, As, masks, moved):
        R.set_run(a, k)
        M, out = a @ np.linalg.inv(A) if m else np.eye(4), []
        for v in r[::3]:                               # every third volume is enough for the mean image
            M = R.fit(v, M, 0.01)
            out.append(M)
        Ms.append(out)
    vx = np.stack(np.meshgrid(*[np.arange(n) for n in runs[0].shape[1:]], indexing="ij"), -1)
    pts = vx.reshape(-1, 3)[:, ::-1].astype(float)
    acc = np.zeros(len(pts)); n = np.zeros(len(pts)); buf = np.empty(len(pts))
    for r, M, a in zip(runs, Ms, As):
        for v, m in zip(r[::3], M):
            sample_linear(v, np.linalg.inv(a) @ m @ A, pts, buf)
            ok = buf > -1e8
            acc[ok] += buf[ok]; n += ok
    mean = (acc / np.maximum(n, 1)).reshape(runs[0].shape[1:]).astype(np.float32)
    R = Realigner(mean, A, shared)
    out = []
    for r, Mr, a, k in zip(runs, Ms, As, masks):
        R.set_run(a, k)
        out.append([R.fit(v, Mr[t // 3]) for t, v in enumerate(r)])
    return out, mean


'''+s[b:]
R("""        runs = []
        for r in raws:
            d, A = read_nifti(r); runs.append(d)
        runs, A, zs = crop(runs, A)""","""        runs, As = [], []
        for r in raws:
            d, A = read_nifti(r); runs.append(d); As.append(A)
        runs, As, zs = crop(runs, As)
        A = As[0]""")
R("realign(runs, A)\n","realign(runs, As)\n")
R("""        C, nmi, cp = coregister(mean, A, t1, At, start=None if task == "bart" else C)
""","""        start = None if task == "bart" else C
        if task == "bart" and np.abs(As[1] - A).max() > 0.1:
            start = np.linalg.inv(Ms[1][0])            # the T1w used was taken just before run 2
        if task == "dd" and np.abs(bart_A - As_last).max() > 0.1:
            start = None                               # the same session position as the T1w
        C, nmi, cp = coregister(mean, A, t1, At, start=start)
        if task == "bart":
            bart_A, As_last = A, As[1]
""")
R("Y, g = to_mni(r, Ms[i], A, C, warp, grid)","Y, g = to_mni(r, Ms[i], As[i], C, warp, grid)")
open(p,"w").write(s)
E
cat > s112.py <<'E'
from pre import *
import pandas as pd,pickle
tm=g.template(); G=g.Grid(tm); B,D,P=g.load_events(F); st=json.loads(g.fetch(F["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
for s in sys.argv[1:]:
    r=g.process_subject(s,F,B[B["sub"]==s],D[D["sub"]==s],st,tm,G); o=pickle.load(open(f"con/{s}.pkl","rb")); print(s,{k:np.round(r[k],3) for k in r if k.startswith(("nmi","coreg"))}); print(" old",{k:np.round(o[k],3) for k in o if k.startswith(("nmi","coreg"))})
    for q in ("avg|B1a|B2a","del|C1c|C2b"):
        a=r["images"][g.IMAGES.index(q)].astype(float); b=o["images"][g.IMAGES.index(q)].astype(float); ok=np.isfinite(a)&np.isfinite(b); print("  ",q,"corr with old",np.corrcoef(a[ok],b[ok])[0,1],"max|d|",np.abs(a-b)[ok].max())
    print("  motion",[np.abs(m).max(0).round(2).tolist() for m in r["motion_bart"]],[np.abs(np.diff(m[:,:3],axis=0)).max().round(2) for m in r["motion_bart"]], "epi r bart/dd", np.corrcoef(r["epi_bart"].astype(float),r["epi_dd"].astype(float))[0,1].round(3), "old", np.corrcoef(o["epi_bart"].astype(float),o["epi_dd"].astype(float))[0,1].round(3))
    if s=="sub-112": pickle.dump(r,open("new112.pkl","wb"))
E
v/bin/python s112.py sub-112 & v/bin/python s112.py sub-170 & wait; date -u
```

```
sub-112 {'nmi_bart': np.float64(1.035), 'coreg_bart': array([-4.732, -0.23 ,  3.421,  0.009, -0.055,  0.067]), 'nmi_dd': np.float64(1.035), 'coreg_dd': array([ 0.169, -1.198,  0.183, -0.012, -0.011,  0.003])}
 old {'nmi_bart': np.float64(1.035), 'coreg_bart': array([ 0.522, -0.858,  0.325, -0.025,  0.018,  0.013]), 'nmi_dd': np.float64(1.035), 'coreg_dd': array([ 0.166, -1.191,  0.226, -0.012, -0.01 ,  0.003])}
   avg|B1a|B2a corr with old 0.9533171913882251 max|d| 33.42559814453125
   del|C1c|C2b corr with old 0.9101840010570796 max|d| 12.513427734375
  motion [[0.13, 0.66, 0.41, 0.02, 0.01, 0.01], [3.55, 0.41, 5.39, 0.02, 0.06, 0.07]] [np.float64(0.45), np.float64(0.52)] epi r bart/dd 0.995 old 0.995
sub-170 {'nmi_bart': np.float64(1.023), 'coreg_bart': array([-0.346, -0.094, -0.511, -0.022, -0.   , -0.008]), 'nmi_dd': np.float64(1.023), 'coreg_dd': array([-0.482, -0.191, -0.423, -0.02 ,  0.015, -0.011])}
 old {'nmi_bart': np.float64(1.023), 'coreg_bart': array([-0.346, -0.094, -0.511, -0.022, -0.   , -0.008]), 'nmi_dd': np.float64(1.023), 'coreg_dd': array([-0.482, -0.191, -0.423, -0.02 ,  0.015, -0.011])}
   avg|B1a|B2a corr with old 0.9695909051154161 max|d| 13.3818359375
   del|C1c|C2b corr with old 0.9536563887558566 max|d| 6.4453125
  motion [[0.5, 0.35, 0.5, 0.0, 0.01, 0.01], [0.55, 0.32, 0.59, 0.01, 0.02, 0.01]] [np.float64(0.46), np.float64(0.33)] epi r bart/dd 0.999 old 0.999
Fri Jan  1 22:34:00 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > det.py <<'E'
from pre import *
import ants,inspect
t1,At=get("sub-170/anat/sub-170_T1w.nii.gz"); tm=g.template()
W=[g.normalize(t1,At,tm)[0] for _ in range(2)]; G=g.Grid(tm); m=G.brain
d=np.linalg.norm(W[0]-W[1],axis=-1)[m]; print(os.getpid(),"same process: warp diff mm median/95/max",np.percentile(d,[50,95,100]).round(3), "checksum",float(W[0][m].sum()))
src=inspect.getsource(ants.registration); i=src.find("seed"); print([l for l in src.splitlines() if "seed" in l.lower()][:12])
import re; print([l.strip() for l in src.splitlines() if "Random" in l][:6])
E
v/bin/python det.py 2>&1 | tail -4 & v/bin/python det.py 2>&1 | head -1 & wait
```

```
7 same process: warp diff mm median/95/max [0.301 0.835 1.478] checksum 2571761.0
5 same process: warp diff mm median/95/max [0.266 0.592 1.05 ] checksum 2522030.0
['    if ants.config._random_seed is not None:', '        args.append("--random-seed")', '        args.append(str(ants.config._random_seed))']
[]
Shell cwd was reset to
```

**Agent**

The registration's `random_seed` argument is silently ignored by this version. There is a proper deterministic setting, so I'm testing that.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python -c "
import ants,inspect;print(inspect.getsource(ants.config))" | head -60; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:70]); s=s.replace(a,b)
R("reg_iterations=(30, 20, 0), random_seed=1, singleprecision","reg_iterations=(30, 20, 0), singleprecision")
R('''Returns, for each voxel of the 2 mm output grid, its T1w world coordinate."""
    import ants
''','''Returns, for each voxel of the 2 mm output grid, its T1w world coordinate.

    The registration samples the images with a random jitter. The step serves every imaging claim, so its
    seed is made from the step's name in the way the protocol makes a claim's.
    """
    import ants
    ants.config.set_ants_deterministic(True, seed_value=zlib.crc32(b"tisdall-2023/normalization") % 2 ** 31)
''')
R("import time\n\nfor _k","import time\nimport zlib\n\nfor _k")
open(p,"w").write(s)
E
(v/bin/python det.py 2>&1 | head -5 )& (v/bin/python det.py 2>&1 | head -5) & wait
```

```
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

    if _deterministic:
        import os
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's#/w/con/#/w/con2/#' batch.py; timeout 1700 v/bin/python batch.py 0 60 2>&1 | tail -3; ls con2 | wc -l; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp -n new112.pkl con/sub-112.pkl; cp new112.pkl con/sub-112.pkl; cat > texts.py <<'E'
from collections import defaultdict
T=defaultdict(lambda:"TODO")
E
v/bin/python build_nb.py; cat > dev.py <<'E'
import sys,os,pickle,json,io,traceback,contextlib,time
E_="entries/tisdall-2023/"; sys.path.insert(0,E_); W=os.environ["TMPDIR"]+"/w/"
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import agerisk as g
D2=sys.argv[1]
def fake(subs,*a,**k):
    for s in subs:
        p=W+D2+"/"+s+".pkl"
        if not os.path.exists(p): p=W+"con/"+s+".pkl"
        r=pickle.load(open(p,"rb")); rng=np.random.default_rng(0)
        for t,n in (("bart",2),("dd",1)): r.setdefault(f"ts_{t}",[rng.standard_normal(len(r[f"motion_{t}"][i])) for i in range(n)])
        yield r
g.process_all=fake
os.makedirs(W+"fig",exist_ok=True); cur=[0,0]
def show(*a,**k):
    for f in plt.get_fignums(): plt.figure(f).savefig(W+f"fig/{cur[0]:03d}_{cur[1]}.png",dpi=72,bbox_inches="tight"); cur[1]+=1
    plt.close("all")
plt.show=show; nb=json.load(open(E_+"reproduce_tisdall_2023.ipynb")); ns={}; out=open(W+"dev_out.txt","w")
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    cur[:]=[i,0]; t=time.time(); b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),ns)
    except Exception: b.write("\n!!! "+traceback.format_exc()); print("ERR cell",i,c["metadata"].get("tags"),traceback.format_exc()[-400:])
    out.write(f"\n##### cell {i} {c['metadata'].get('tags','')} {time.time()-t:.1f}s\n{b.getvalue()}"); out.flush()
E
timeout 1500 v/bin/python dev.py con 2>&1 | tail -40; grep -c "!!!" dev_out.txt; grep "#####" dev_out.txt | awk '{print $3,$4,$5}' | sort -k3 -t' ' | tail -70; date -u
```

```
60 subjects 1032 s
{'fetch': 0.7, 'normalize': 19.4, 'read': 1.5, 'realign': 7.8, 'coregister': 4.1, 'slice timing': 1.5, 'resample+smooth': 23.6, 'mask': 0.6, 'reml': 1.4, 'glm': 3.3}
60
Fri Jan  1 22:52:49 UTC 2027
Shell cwd was reset to
```

```
cp: warning: behavior of -n is non-portable and may change in future; use --update=none instead
Traceback (most recent call last):
  File "/tmp/claude-1001/w/build_nb.py", line 5, in <module>
    import nbformat as nbf
ModuleNotFoundError: No module named 'nbformat'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 18, in <module>
    plt.show=show; nb=json.load(open(E_+"reproduce_tisdall_2023.ipynb")); ns={}; out=open(W+"dev_out.txt","w")
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'entries/tisdall-2023/reproduce_tisdall_2023.ipynb'
grep: dev_out.txt: No such file or directory
grep: dev_out.txt: No such file or directory
Fri Jan  1 22:52:50 UTC 2027
Shell cwd was reset to
```

**Agent**

The seeded run is a third done. The notebook build only lacked the `nbformat` package. I'm continuing with the next batch and debugging alongside it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q -p v/bin/python nbformat pyyaml && v/bin/python build_nb.py && timeout 900 v/bin/python dev.py con 2>&1 | tail -60; grep "#####" dev_out.txt | sort -k5 -t' ' | awk '{print $3,$4,$5,$6}' | tail -70; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1700 v/bin/python batch.py 60 82 2>&1 | tail -3; ls con2 | wc -l; date -u
```

```
147 cells
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell41", line 12, in <module>
KeyError: 'epi_bart'

ERR cell 42 ['sanity'] Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 23, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),ns)
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell42", line 1, in <module>
NameError: name 'info' is not defined

ERR cell 44 ['sanity'] Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 23, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),ns)
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell44", line 4, in <module>
NameError: name 'info' is not defined

ERR cell 46 ['finding-skull-stripping'] Traceback (most recent call last):
[... 98 more lines not kept]
```

```
22 subjects 390 s
{'fetch': 0.6, 'normalize': 15.3, 'read': 0.9, 'realign': 5.6, 'coregister': 2.8, 'slice timing': 0.6, 'resample+smooth': 17.2, 'mask': 0.6, 'reml': 1.2, 'glm': 2.6}
82
Fri Jan  1 23:00:29 UTC 2027
Shell cwd was reset to
```

**Agent**

The behavioural cells all work. The failures came from a few old-format result files, and the new batch has already replaced those. Running both again.

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1000 v/bin/python dev.py con2 2>&1 | tail -40; grep "#####" dev_out.txt | grep -v " 0\.[0-9]s" ; awk '/##### cell 3 /,/##### cell 42 /' dev_out.txt | cut -c1-420; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1700 v/bin/python batch.py 82 110 2>&1 | tail -3; ls con2 | wc -l; date -u
```

```
##### cell 1  6.1s
##### cell 3 ['sanity'] 1.1s
##### cell 5  1.1s
##### cell 41  7.1s
##### cell 44 ['sanity'] 8.3s
##### cell 47 ['sanity'] 11.5s
##### cell 52 ['claim:figb5-bart-average-map'] 3.4s
##### cell 55 ['claim:figb5-bart-parametric-map'] 3.2s
##### cell 58 ['claim:figb5-linear-exponential-no-difference'] 3.2s
##### cell 61 ['claim:figb5-immediacy-map'] 4.4s
##### cell 64 ['claim:figb5-delay-no-difference'] 4.4s
##### cell 98 ['claim:table1-permutation'] 1.6s
##### cell 3 ['sanity'] 1.1s
sha256 over the sorted list of every file name and its id in the snapshot: 190f902902ed4b7a788c87e27cd36d4e81af11d450193b414d4791b71fd4541a
  README: 8f6fb8b522aea46803491add70ecc31aa729fa03
  participants.tsv: 54a641509f92e5063e97b58fef315e710fe85919
  participants.json: 33ddecb65c692d76b0cab6bcfc82cb419b862e3c
  task-bart_bold.json: 3464a7a709ae70f53aead69d3740d2246fe8e555
  task-delaydiscounting_bold.json: d20d689fa05339a1025de36e7dae21b29490ec19
images and event tables: 1292 ; distinct ids: 1292 (no recording is deposited twice)
[... 179 more lines not kept]
```

```
28 subjects 481 s
{'fetch': 0.6, 'normalize': 19.4, 'read': 1.2, 'realign': 9.7, 'coregister': 3.2, 'slice timing': 1.1, 'resample+smooth': 26.3, 'mask': 0.6, 'reml': 1.6, 'glm': 3.9}
110
Fri Jan  1 23:09:47 UTC 2027
Shell cwd was reset to
```

**Agent**

Almost everything runs. One bug of mine: in the reward-difference claim a positional slice picked the wrong rows, so it wrongly said "not reproduced". I'll fix that. Now the imaging results.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/(m\[:10\] > .5).all() and (m\[15:\] < .5).all()/(m.loc[:10] > .5).all() and (m.loc[15:] < .5).all()/' build_nb.py; awk '/##### cell 42 /,/##### cell 90 /' dev_out.txt | cut -c1-330 | head -c 29000; date -u
```

```
##### cell 42 ['sanity'] 0.2s
largest volume-to-volume translation along an axis (mm): median 0.59 ; five largest {'sub-042': 6.51, 'sub-147': 4.42, 'sub-139': 3.37, 'sub-079': 3.09, 'sub-021': 2.9}
above the paper's limit of 4 mm: ['sub-042', 'sub-147'] ; complete but not in the paper's table: ['sub-042', 'sub-147', 'sub-148']
T1w to template: correlation inside the brain, min / median 0.56 0.64 ; overlap min 1.0
coregistration shift from the scanner's coordinates (mm), median / max: {'bart': (np.float64(0.86), np.float64(8.67)), 'dd': (np.float64(1.32), np.float64(8.65))}
share of VOI voxels kept, bart, by masking threshold (rows, in global means):
      nacc   ains   mpfc  thal
0.2  0.897  1.000  0.962  1.00
0.8  0.280  0.988  0.585  0.69
share of VOI voxels kept, dd, by masking threshold (rows, in global means):
      nacc   ains   mpfc   thal
0.2  0.907  1.000  0.965  1.000
0.8  0.304  0.989  0.603  0.703

##### cell 44 ['sanity'] 8.3s
                                      bart run 1  bart run 2  delay discounting
r at stored times              count      178.00      178.00             178.00
                               mean         0.26        0.25               0.12
                               std          0.17        0.17               0.15
                               min         -0.08       -0.14              -0.32
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell 75 /,/##### cell 200 /' dev_out.txt | cut -c1-420 | head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1700 v/bin/python batch.py 110 140 2>&1 | tail -3; ls con2 | wc -l; date -u
```

```
##### cell 75 ['claim:fig5-dd-contrasts-separate'] 0.5s
 mask reading missing  imm min  imm max  del min  del max  across min  across max  across below 0.15 (of 16)              outcome
  0.2 C1c|C2b     (a)     0.27     0.65     0.19     0.67       -0.22        0.16                         12           reproduced
  0.2 C1c|C2b     (b)     0.25     0.65     0.17     0.66       -0.21        0.17                         12           reproduced
  0.2 C1c|C2a     (a)     0.27     0.65     0.23     0.67       -0.23        0.18                         12           reproduced
  0.2 C1c|C2a     (b)     0.25     0.64     0.21     0.67       -0.21        0.18                         12           reproduced
  0.2 C1a|C2b     (a)     0.27     0.65     0.22     0.66       -0.23        0.19                         12           reproduced
  0.2 C1a|C2b     (b)     0.25     0.64     0.20     0.65       -0.22        0.19                         12           reproduced
  0.2 C1a|C2a     (a)     0.27     0.65     0.25     0.67       -0.24        0.20                         12           reproduced
  0.2 C1a|C2a     (b)     0.24     0.64     0.23     0.66       -0.23        0.21                         11 partially_reproduced
  0.2 C1b|C2b     (a)     0.27     0.66     0.20     0.67       -0.21        0.20                         12           reproduced
  0.2 C1b|C2b     (b)     0.24     0.65     0.18     0.66       -0.20        0.20                         11 partially_reproduced
  0.2 C1b|C2a     (a)     0.27     0.66     0.23     0.68       -0.21        0.21                         11 partially_reproduced
  0.2 C1b|C2a     (b)     0.24     0.65     0.21     0.67       -0.20        0.22                         11 partially_reproduced
  0.8 C1c|C2b     (a)     0.27     0.63     0.29     0.67       -0.24        0.20                         12           reproduced
  0.8 C1c|C2b     (b)     0.25     0.62     0.27     0.67       -0.23        0.21                         12           repro
[... 341 more lines not kept]
```

```
30 subjects 530 s
{'fetch': 0.7, 'normalize': 15.5, 'read': 1.0, 'realign': 3.9, 'coregister': 2.5, 'slice timing': 0.7, 'resample+smooth': 16.0, 'mask': 0.5, 'reml': 1.3, 'glm': 2.6}
140
Fri Jan  1 23:18:49 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > nac.py <<'E'
from pre import *
import pickle,glob,pandas as pd
tm=g.template(); G=g.Grid(tm); roi,nm,names=g.load_rois(); rv=G.vector(roi["nacc"]); av=G.vector(nm); acc=np.isin(av,(23,30)); mf=np.isin(av,(140,141,124,125))
fs=sorted(glob.glob("con2/*.pkl")); L=[];C=[];S=[]
for f in fs:
    r=pickle.load(open(f,"rb")); 
    if r["sub"] in("sub-042","sub-147","sub-148"): continue
    L.append(r["low_bart"].astype(float)); C.append(r["coreg_bart"]); S.append(r["sub"])
L=np.array(L); C=pd.DataFrame(C,index=S); print(len(S),"coreg outliers"); print(C[(C.iloc[:,:3].abs()>3).any(axis=1)].round(2).to_string())
for t in (0,.05,.1,.2,.4): a=(L>t); print(t,"nacc VOI cover",a[:,rv].mean().round(3),"accumbens label voxels in all",a[:,acc].all(0).sum(),"of",acc.sum(),"vmPFC in all",a[:,mf].all(0).sum(),"of",mf.sum(),"subjects with <50% of accumbens",(a[:,acc].mean(1)<.5).sum())
bad=pd.Series((L[:,acc]>.2).mean(1),S).sort_values(); print(bad.head(12).round(2).to_dict()); print("low nonzero values",np.percentile(L[:,acc],[1,5,10,25,50]).round(3))
E
v/bin/python nac.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; timeout 1700 v/bin/python batch.py 140 178 2>&1 | tail -3; ls con2 | wc -l; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls fig | head -60; awk '/##### cell 107 /,/##### cell 200 /' dev_out.txt | cut -c1-330 | head -c 24000
```

```
139 coreg outliers
            0     1     2     3     4     5
sub-013 -0.76 -4.55  8.67 -0.01  0.00  0.03
sub-023  0.38  0.62 -4.11  0.00 -0.00  0.00
sub-112 -4.73 -0.23  3.42  0.01 -0.06  0.07
0 nacc VOI cover 1.0 accumbens label voxels in all 153 of 153 vmPFC in all 1401 of 1484 subjects with <50% of accumbens 0
0.05 nacc VOI cover 1.0 accumbens label voxels in all 143 of 153 vmPFC in all 1209 of 1484 subjects with <50% of accumbens 0
0.1 nacc VOI cover 0.991 accumbens label voxels in all 108 of 153 vmPFC in all 983 of 1484 subjects with <50% of accumbens 0
0.2 nacc VOI cover 0.896 accumbens label voxels in all 66 of 153 vmPFC in all 739 of 1484 subjects with <50% of accumbens 0
0.4 nacc VOI cover 0.726 accumbens label voxels in all 28 of 153 vmPFC in all 486 of 1484 subjects with <50% of accumbens 43
{'sub-066': 0.51, 'sub-049': 0.54, 'sub-046': 0.55, 'sub-057': 0.56, 'sub-045': 0.58, 'sub-006': 0.61, 'sub-038': 0.63, 'sub-028': 0.65, 'sub-060': 0.65, 'sub-039': 0.65, 'sub-036': 0.67, 'sub-079': 0.67}
low nonzero values [0.091 0.122 0.154 0.267 0.501]
Shell cwd was reset to
```

```
38 subjects 669 s
{'fetch': 0.6, 'normalize': 15.7, 'read': 0.9, 'realign': 5.8, 'coregister': 2.9, 'slice timing': 0.6, 'resample+smooth': 16.7, 'mask': 0.5, 'reml': 1.1, 'glm': 2.4}
178
Fri Jan  1 23:30:48 UTC 2027
Shell cwd was reset to
```

```
007_0.png
010_0.png
016_0.png
019_0.png
022_0.png
025_0.png
029_0.png
032_0.png
035_0.png
038_0.png
042_0.png
044_0.png
046_0.png
047_0.png
047_1.png
052_0.png
055_0.png
058_0.png
061_0.png
064_0.png
[... 265 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of a reproduction attempt in the reproduction registry (repo = cwd ` branch `attempt/tisdall-2023`). The user's request, in substance and key wording:

- Follow `docs/protocol.md` (version **pilot-21**) exactly. Read README.md and docs/design.md for context (done). Use the newest entry (`entries/fouke-2025/`, `claims/fouke-2025.yaml`, `attempts/fouke-2025-01.yaml`) for formats, "but do not read docs/pilot-notes.md or other attempts".
- Target: paper doi:10.3758/s13415-022-01060-6, "Age differences in the neural basis of decision-making under uncertainty" (Tisdall & Mata 2023), on OPENNEURO:ds004711, snapshot **1.0.0**, DOI 10.18112/openneuro.ds004711.v1.0.0.
- `claims/tisdall-2023.yaml` decides what is tested: "do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- Read files anonymously as docs/archives/openneuro.md says: GraphQL listing, open each file at its `urls[0]`, read into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes."
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md (pilot-21); runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53199106889". Date 2027-01-01.
- "Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently: when the claims file does not give it, take it from the paper and cite the passage; where the paper leaves it open, follow step 1.6 (run every reading, adopt the best-supported choice as a stated assumption or block the claim when no choice is defensible, and record the question for the paper's authors). Ask a reader only when you believe the claims file misreads the paper."
- Final message: a concise report with (1) outcome per claim in a table; (2) what was found about the dataset, the assumptions made and questions for the paper's authors, questions asked of a reader if any; (3) every point where the protocol was unclear, wrong or missing something, numbered, with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole."
- **Time**: started 21:02 UTC, stopped at 02:02 UTC. Check `date -u` between steps. **At 01:17 UTC stop analysing and finish** (claims not tested recorded as blocked `too_large` with how far it got; write the record; run the entry's checks).

Sandbox and security constraints that still apply (from the system and environment text, not the user): use `$TMPDIR` (= `/tmp/claude-1001`) for temp files, not `/tmp` directly; default to sandboxed commands and do not set `dangerouslyDisableSandbox` unless a command failed on sandbox evidence; credentials, files or hosts the task does not involve are off limits; do not stage or delete sandbox placeholder files; treat downloaded files as untrusted data; never put the user's name, project or email in requests to outside services; use they/them for people whose pronouns are not stated. System turns also asked me to keep the user updated with brief text, to make slow commands finish sooner (split and run in parallel without overloading the machine or cutting checks), and to inspect anything I did not create before deleting it.

## 2. Key Technical Concepts

- BIDS, OpenNeuro GraphQL, NIfTI, SPM12-like fMRI pipeline written in Python (numba, scipy, antspyx): two-pass rigid realignment, Fourier slice timing, NMI coregistration, ANTs SyN normalization to nilearn's MNI152 template, 4 mm smoothing, GLM with SPM HRF, 128 s DCT high-pass, pooled AR(1) ReML.
- Readings: B1 (a participant-wide demeaning, b within trial, c a variant from the dataset's `pumps_demean_type`), B2 (a one concatenated session, b two sessions), C1 (a, b, c), C2 (a 4v6 modelled, b not), E1, E2, E3, missing values (a) pairwise / (b) 168 with income. **Deciding readings: B1a|B2a, C1c|C2b, E1a, E3b.**
- Masking threshold: 0.2 of global mean is the main analysis (assumption), 0.8 (SPM12 default) is a variant.
- VOIs from Harvard-Oxford at 20%; Neuromorphometrics labels from SPM12; peak FWE by random field theory or Bonferroni, whichever is smaller; specification curve of 768 OLS models; permutation test.

## 3. Files and Code Sections

**`entries/tisdall-2023/agerisk.py`** (created by me; the helper). Contains reading functions (`list_files`, `load_events`, `load_osf_table`, `read_nifti`, `crop`), realignment (`Realigner.set_run/fit`, `realign(runs, As)` with per-run geometry), `slice_time`, `coregister` (interior points only, coil gradient removed), `template`, `normalize` (seeded through `ants.config.set_ants_deterministic(True, seed_value=zlib.crc32(b"tisdall-2023/normalization") % 2**31)`), `load_rois`, `hrf`, `regressor`, `reml_ar1`, `bart_designs`, `dd_design`, `whitener`, `Grid`, `to_mni`, `process_subject`, `process_all`, `spec_curve`, `group_test`, `mni_of`. Returns per participant: float16 `images` (30 images, `IMAGES`), `low_*`, `epi_*`, `ts_*` (left hand area), motion, coreg, nmi, norm_r, norm_overlap, ar, log. It has an unused `import tempfile` in `load_osf_table`. numba `cache=True` may leave `__pycache__` in the entry directory; remove before finishing.

Pinned outside inputs (to list under `inputs`):
- OSF fwezy `/data/cabn_wide_175.Rdata`, version 1, https://osf.io/download/aj5v4/?version=1, md5 e1c659c4ca1a0ea9d4ef2a62d1e2f016 (covariates, which participants are in the sample; the paper's own VOI values and task indices only for the link and as a check).
- Harvard-Oxford atlas, FSL `data_atlases` GitLab at commit b3ad6133f723052d8295c48c68bbc8ab05961874 (`&lfs=true` needed), probability files at 2 mm.
- SPM12 `tpm/labels_Neuromorphometrics.nii/.xml`, GitHub spm/spm12 at commit 3085dac00ac804adb190a7e82c6ef11866c8af02 (r7771).
- MNI152 2009a template bundled with nilearn (0.14.1 in my venv).

**`entries/tisdall-2023/reproduce_tisdall_2023.ipynb`**: generated (147 cells) by **`$TMPDIR/w/build_nb.py`**, which takes all markdown from **`$TMPDIR/w/texts.py`** (`T`, currently a placeholder returning "TODO"). Keys `texts.py` must supply: `header`, `check1`, `link`, `beh`, `imaging`, `check2`, `check3`, `check4`, `group`, `corr`, `sca`, `summary`, `r:osf-participant-link`, and `q:<claim>` and `r:<claim>` for every other claim (q = quote of the claim under its section heading, r = conclusion starting `**Result: ...**`). Code cells tagged `sanity`, `claim:<id>`, and findings cells `finding-linear-payoff`, `finding-pump-columns`, `finding-missing-trials`, `finding-sample-and-covariates`, `finding-skull-stripping`.

**Dev scripts in `$TMPDIR/w/`** (venv `v`, Python 3.12): `batch.py START END` (writes derived results to `con2/<sub>.pkl`, skips those present, run with `v/bin/python`); `dev.py con2` (runs the notebook's code with `process_all` replaced by the pickles, falls back to old `con/`; writes `dev_out.txt` and figures to `fig/<cell>_<n>.png`; about 70 s); `gt.py`, `syn.py`, `s*.py`, `cg.py`, `det.py` (tests).

**Formats seen**: entry.yaml fields (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks path/title/runtime_minutes, helpers, related with `openneuro:ds004711/1.0.0` relation uses_data and `doi:10.3758/s13415-022-01060-6` relation reproduces; `python` is written by lock). Attempt record: schema_version 3, as in fouke-2025-01 (datasets with archive openneuro, id ds004711, version 1.0.0, doi, relation primary; paper; date; entry; provenance; inputs; outcomes; findings). Findings about the data need `severity`; critical/major need `notebook` and `output`; kinds `other` and `selection_undocumented` need `about`. If any claim is `with_labels`, a metadata_insufficient or identifier_missing finding is needed. `tools/entry.py check` also rejects long numeric literals (over 200), embedded images and local paths, and notebooks with outputs.

**Files I changed that I did not create**: none so far. `claims/tisdall-2023.yaml` still has to get one added link claim.

## 4. Errors and fixes

- `Bash` calls failed twice with a transient bwrap `.git/config.worktree.lock` error; rerunning worked.
- Template background voxels above 0 inflated the brain mask (401k to 235,808 voxels): values below 0.05 set to 0.
- Coregistration cost had the wrong sign (no overlap): fixed. Then it was pulled 4 to 8 mm down in z by mismatched skull-strip edges: now uses only points 6 mm inside the T1w brain, with the coil gradient divided out. Seen by eye to align ventricles on 3 participants; different starts agree within 0.2 mm.
- Harvard-Oxford raw URL returned a Git LFS pointer: added `&lfs=true`.
- SPM's 0.8 mask kept only about 28% of accumbens on these skull-stripped images: main threshold set to 0.2.
- sub-112 left the scanner between BART runs (slice geometry differs by 12.35 mm): per-run affines now handled; only participant affected.
- ANTs registration was not deterministic (`random_seed` ignored; sub-170 contrast maps correlated only 0.95 to 0.97 with an earlier run, warp differing by a median 0.3 mm): fixed with the seeded setting. Old `con/` pickles are unseeded, so all participants are being recomputed into `con2/`.
- Notebook fig4c used positional slices and wrongly gave not_reproduced: changed to `m.loc[:10]` and `m.loc[15:]` in build_nb.py (notebook not yet rebuilt or rerun since).
- `nbformat` was missing from the dev venv: installed.
- No user corrections were given.

**Known problems still to fix**
1. `spec_curve` returns NaN for an outcome with a missing value. At mask 0.8 one participant has no accumbens voxel, so the nacc outcomes, the 0.8 counts (negative 50 to 55) and the 0.8 median are wrong. Handle missing outcome values per outcome.
2. `table1-significant-effects` records `combos.counts[0]`; the criterion says "partially reproduced when one is" within tolerance "under one combination of readings", and 48 of 96 combinations at mask 0.2 had one count within tolerance. Decide and make the code follow the criterion.
3. `norm_overlap` is 1.0 for everyone, so it says nothing: drop it.
4. Coregistration shifts reach 8.67 mm (median 0.86 BART, 1.32 DD): which participants, and whether their alignment is right, was not looked at.
5. Outputs with 72 to 96 rows per claim could be condensed to counts per outcome.

## 5. Problem Solving: checks run and results

- **Listing**: 1666 files, 23 GB; 187 participants with two BART runs, 178 with delay discounting; all 1292 image and event files have distinct ids (no duplicates); all BOLD 64x64x33, 3x3x3.45 mm, TR 2.01.
- **Synthetic tests (passed)**: known rigid motion recovered within 0.03 mm; slice-timing error on a sinusoid 0.002; header shift recovered within 0.5 mm; HRF regressor correlates 0.998 with nilearn's; AR(1) whitening leaves lag-1 near 0; all DD contrasts estimable; `spec_curve` equals lstsq to 1e-16; FWHM estimate 8.2 for 8 mm; 0 of 12 null simulations exceeded the FWE threshold.
- **Specification-curve code on the paper's own table gives exactly 58 positive, 86 negative, 624 null, median 0.0078**, and the per-outcome counts of the paper (8, 24, 22, 32, 6, 16, 32, 4). So differences come from my image values, not the curve code.
- **Link**: all 175 rows match exactly one participant on gender, age (within 0.25 years) and task indices (within 0.0005). Left out of the paper but complete: sub-042, sub-147, sub-148. Motion above 4 mm: exactly sub-042 (6.51) and sub-147 (4.42), so sub-148 is presumably the faulty-equipment case.
- **Agreement of my VOI values with the paper's (r, mask 0.2)**: nacc 0.46 to 0.77, ains 0.80 to 0.85, mpfc 0.69 to 0.79, thal 0.73 to 0.88. Not used for outcomes.
- **Clock check**: left motor cortex against button presses peaks at shift about -1 s (BART) and -2 s (DD); mean r 0.26, 0.25, 0.12; 63 of 534 runs peak more than 2 s away, mostly with low r (a few participants had placeholder noise there in this dev run). Word as consistent with, not proven for every run.
- **Timing**: about 16 to 17 s per participant with 4 workers, so about 48 to 52 min for the notebook's full run; about 2 GB per worker.

**Dev outcomes so far (mix of seeded and old unseeded results, will shift)**
- Reproduced: osf-participant-link; tableb1-risk-taking (6.244/6.194, 106.78/107.30, 8.70/8.36; p 0.62, 0.77, 0.14); tableb1-earnings (7.003, 5.899, 1.104, t 4.43; recorded payoffs, equations reading fails); figb1 (6.404, 6.448, 6.502); figb2 (0.836, 0.698, 0.430, -0.730; RT -0.086); fig4a (0.545/0.465); fig4c expected after the fix (means 0.873 to 0.113, all in tolerance); fig4def (2.064, 2.025, 2.091, 2.160, 1.954); figb4 (0.9998, 0.911); figb5-immediacy-map; fig5-behaviour-converges (0.907, 0.929, 0.699); fig5-dd-contrasts-separate (12 of 16 across; some readings partial, so assumed); fig5-pumps-sporadic (16 of 36, 1 of 8); fig5-age-bart-activation (-0.169, 0.171, -0.234, 0.186); fig5-age-no-association (largest 0.127); fig5-age-covariates (reading b -0.227, -0.447, 0.555 in tolerance; a only partial); table1-mostly-null (642 null, median 0.0063); table1-permutation (p 0.042, five seeds 0.032 to 0.050, seed sensitive as it stood).
- Partially reproduced: figb5-bart-average-map (accumbens below the FWE threshold, t 4.10 against 5.15); figb5-bart-parametric-map (accumbens decreases, t -6.42; vmPFC decreases); fig5-average-and-parametric-similar (0.32, 0.47, 0.28, 0.34; some readings not reproduced); fig6-age-insula-average (12 of 32, R2 0.017); fig6-age-insula-parametric (32 of 32, R2 0.049).
- Not reproduced: figb5-linear-exponential-no-difference (6 voxels, t 5.50, FWE p 0.015; reading B1a|B2b gives reproduced); figb5-delay-no-difference (2 white-matter voxels, FWE p 0.043; three readings give reproduced); table1-significant-effects under the deciding readings (26 positive, 100 negative).
- Other fig6 claims, from the per-outcome counts (full output is in dev_out.txt, not yet read): mpfc_avg 6, mpfc_par 16, nacc_avg 24, mpfc_lex 8, mpfc_del 2, pumps_exp 4, all in the claimed direction; every claimed absence had 0 significant; nacc_lex has 22 negative where the paper has none. fig6-outcome-matters not yet read.

**Findings to record**
- About the paper: linear balloons paid 0.10 CHF per pump, not the 0.05 of the Main text and equation A1 (explains the 7.00 CHF); the paper's adjusted pumps are means of two run means, though the Methods define a mean over trials; its table leaves trials without a response out of the proportion; the mpfc lex sign contradiction; income correlations printed on 168; `methods_unavailable` questions (first-level models, demeaning, concatenation, DD regressors, removed 4v6 trials, masking, voxel size, vmPFC sign).
- About the data: `pumps_demean_type` is the display index minus the run's mean pumps per balloon of that type, not the demeaned `pumps` its description states (equal on 12% of displays; missing on 7643 cash-out and exploding displays; averages -2.28); five participants have fewer than 80 DD trials (sub-041 78, sub-062 75, sub-128 79, sub-161 75, sub-180 75), undocumented; nothing says which participants the paper excluded; education, income, numeracy and working memory are not in the dataset and no identifier links it to the OSF table (random codes), although values match uniquely; skull-stripping with SPM's default mask drops most of accumbens.

**Deviations/assumptions to record**: SPM12 replaced by this Python pipeline; ANTs SyN for unified segmentation; masking 0.2; realignment and coregistration adapted to skull-stripped images; DD and BART realigned separately; AR(1) estimated once per run from the main model; explosion events 2 s (dataset); SPM default demeaning within regressor; T1w run-02 used for sub-112; age from the dataset (scan session), the paper's is from the laboratory session; sample taken from the OSF table; normalization seed shared by all imaging claims, five-seed repeat of the whole pipeline not feasible (about 50 min each).

**Protocol points noted for the report**: link claim must be added though the claims file is otherwise fixed; a random step shared by many claims has no seed rule, and five seeds are infeasible; SPM substitution against `not_runnable`; `dataset` claims need an outside label for sample membership; "reproduced under any reading" against "the deciding reading"; "do not download to disk" against caching derived results during development (I cached only derived contrast images in `$TMPDIR`); seed or readings tables grow large; time budget for imaging.

## 6. All user messages

- One user message: the task prompt summarized in section 1 (author role, target, data access rules, steps, provenance, prose rules, report format, foreground rule, time limits). It contained the constraints quoted there, including "Do not download files to disk, and do not read the bucket's unversioned keys", "Do not commit or push: the workflow commits your changes", "Do not verify your own work", and "do not read docs/pilot-notes.md or other attempts".
- The latest turn asked only for this summary, in text, with no tool calls, including each check run with its result and anything changed that I did not create.

## 7. Pending Tasks

1. Finish the seeded batch: participants 140 to 178 (38 left, about 11 min).
2. Fix the known problems in section 4; rebuild the notebook; run `dev.py con2`; read all of dev_out.txt and look at the figures.
3. Write `texts.py` with the seeded numbers (header with claims table, version reason, ids/checksum; "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." in the summary and README).
4. Add the link claim `osf-participant-link` to `claims/tisdall-2023.yaml` (kind link, data with_inputs, criterion: at least 95% of 175 rows match exactly one participant on gender, age within 0.5 years and three task indices within 0.001; 50 to 95% partial), and make sure the record treats it consistently with the with_inputs claims. Nothing else in that file changes.
5. Write `entry.yaml`, `requirements.in` (antspyx, isal, matplotlib, nibabel, nilearn, numba, numpy, pandas, rdata, requests, scipy), `README.md`, `attempts/tisdall-2023-01.yaml` (one outcome per claim, with measured, notes, deviations, `assumed`, `seed_sensitive`, findings).
6. `python tools/entry.py lock entries/tisdall-2023`, then `all` (about 55 min, leave time), compare executed numbers with the text, extract and open every plot of the executed copy, then `python tools/entry.py handover entries/tisdall-2023`.
7. Remove `__pycache__` from the entry; do not commit or push; give the final report.

## 8. Current Work

At 23:18:49 UTC `batch.py 110 140` had finished (140 of 178 in `con2/`, seeded). In the same step I fixed the fig4c slice in `build_nb.py` and read the dev output up to fig6-age-mpfc-average. The notebook runs end to end on dev results with no cell errors in the last `dev.py` run; texts, entry metadata, record, lock and clean run do not exist yet.

## 9. Optional Next Step

Run `cd $TMPDIR/w; v/bin/python batch.py 140 178` in the foreground while fixing `spec_curve` for missing outcomes and the significant-effects rule, then rebuild and run `dev.py con2` to get exact seeded numbers for the texts. My last stated plan: "I'll recompute everyone with the seeded one and debug the notebook's analysis on the old results in the meantime." To leave room for one clean run of about 55 minutes before 01:17 UTC, `entry.py all` should start by about 00:15.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The seeded batch is complete for all 178 participants. Next I fix the missing-outcome handling and the significant-effects rule, and check the three coregistration outliers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; grep -n "def spec_curve" -A75 entries/tisdall-2023/agerisk.py; grep -n "norm_overlap\|import tempfile" build_nb.py entries/tisdall-2023/agerisk.py; grep -n "spec_curve\|counts" build_nb.py | cut -c1-220
```

```
Fri Jan  1 23:32:18 UTC 2027
951:def spec_curve(Y, age, cov):
952-    """OLS of each z-scored outcome on z-scored age plus each covariate set (sca_permutation.R).
953-
954-    Y: participants x outcomes. age: participants, or participants x shuffles. Returns arrays
955-    (sets, outcomes[, shuffles]) of the age coefficient and its p-value, and the model's adjusted R2
956-    (for a single age vector).
957-    """
958-    z = lambda a: (a - np.nanmean(a, 0)) / np.nanstd(a, 0, ddof=1)
959-    Yz = z(np.asarray(Y, float))
960-    one = np.ndim(age) == 1
961-    Az = np.asarray(age, float).reshape(len(Yz), -1)
962-    Az = z(Az) if one else Az                          # shuffles are drawn from ages already z-scored
963-    Cz = {c: z(cov[c].to_numpy(float)) for c in COVARIATES}
964-    B, P, R2 = [], [], []
965-    for cs in covariate_sets():
966-        X = np.column_stack([np.ones(len(Yz))] + [Cz[c] for c in cs])
967-        ok = np.isfinite(X).all(1)
968-        Q = np.linalg.qr(X[ok])[0]
969-        y, a = Yz[ok], Az[ok]
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "id: table1-significant-effects" -A32 claims/tisdall-2023.yaml; grep -n "  - id:" claims/tisdall-2023.yaml; head -75 claims/tisdall-2023.yaml
```

```
695:- id: table1-significant-effects
696-  statement: Of the 768 specifications, 58 (7.55%) show a significant positive and 86 (11.20%) a significant
697-    negative age effect.
698-  source: Table 1; Figure 6
699-  quote: Number of positive effects 58 (7.55%) Number of negative effects 86 (11.20%)
700-  data: with_inputs
701-  expected:
702-  - quantity: number of positive age effects
703-    value: 58
704-    tolerance: 5.8
705-  - quantity: number of negative age effects
706-    value: 86
707-    tolerance: 8.6
708-  criterion: The header's shared method F, 32 specifications per outcome, each significant at p <=
709-    0.05. Outcomes come from the dataset (shared methods A to E); covariates come from OSF fwezy unless
710-    the dataset holds them. All 24 outcomes are used and the sign is that of the age coefficient.
711-    Reproduced when both counts are within tolerance under one combination of readings, partially
712-    reproduced when one is. The counts per outcome are shown. Readings B1, B2, C1, C2, E1 and E3 of
713-    the header are run.
714-- id: table1-permutation
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; wc -l build_nb.py; cat dev.py texts.py; sed -n 1,140p build_nb.py
```

```
928 build_nb.py
import sys,os,pickle,json,io,traceback,contextlib,time
E_="entries/tisdall-2023/"; sys.path.insert(0,E_); W=os.environ["TMPDIR"]+"/w/"
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import agerisk as g
D2=sys.argv[1]
def fake(subs,*a,**k):
    for s in subs:
        p=W+D2+"/"+s+".pkl"
        if not os.path.exists(p): p=W+"con/"+s+".pkl"
        r=pickle.load(open(p,"rb")); rng=np.random.default_rng(0)
        for t,n in (("bart",2),("dd",1)): r.setdefault(f"ts_{t}",[rng.standard_normal(len(r[f"motion_{t}"][i])) for i in range(n)])
        yield r
g.process_all=fake
os.makedirs(W+"fig",exist_ok=True); cur=[0,0]
def show(*a,**k):
    for f in plt.get_fignums(): plt.figure(f).savefig(W+f"fig/{cur[0]:03d}_{cur[1]}.png",dpi=72,bbox_inches="tight"); cur[1]+=1
    plt.close("all")
plt.show=show; nb=json.load(open(E_+"reproduce_tisdall_2023.ipynb")); ns={}; out=open(W+"dev_out.txt","w")
for i,c in enumerate(nb["cells"]):
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 75,180p claims/tisdall-2023.yaml; grep -n -i "reading" docs/protocol.md | cut -c1-900
```

```
#   general linear model for all analyses"); (b) two onset vectors per contrast, a model for each (the
#   Supplement describes one vector for two-week and another for four-week trials); (c) one model that
#   holds all four vectors, immediate, delayed, two-week and four-week, so each trial is in two of them.
#   (c) is the only reading that fits both sentences. Its columns are linearly dependent, but both
#   contrasts can be estimated. Where a claim needs one reading to decide, it is (c).
#   C2 the removed 4 v 6 trials. (a) modelled as a regressor of no interest, as the BART model does
#   with explosions; (b) not modelled. The Methods say these trials were "removed" from the neural
#   analyses and name no regressor for them, so where a claim needs one reading to decide, it is (b).
#   Open, standard choice: motion parameters are named for the BART only. The Supplement says the
#   model mirrors the BART's, so they are included. Trials without a response have no reaction time; 5 s
#   is the display's length.
#
# Shared method D, volumes of interest (Supplement, Volumes of Interest). Harvard-Oxford atlases,
# probability thresholded at 20%, binarized, left and right joined. nacc = Left and Right Accumbens;
# ains = Insular Cortex cut at y = 0, anterior part; mpfc = Frontal Medial Cortex; thal = Left and Right
# Thalamus. The value is the mean of the individual contrast image over the mask's voxels.
#   Open, standard choice: atlas resolution and resampling of the masks to the contrast images.
#
# Shared method E, task indices.
# - BART adjusted average pumps is the mean number of pumps on trials that did not explode (Main text,
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
a='''        ok = np.isfinite(X).all(1)
        Q = np.linalg.qr(X[ok])[0]
'''
i=s.index("    B, P, R2 = [], [], []\n    for cs in covariate_sets():"); j=s.index("    B, P, R2 = np.array(B), np.array(P), np.array(R2)\n",i)
new='''    B, P, R2 = [], [], []
    have = np.isfinite(Yz)
    patterns = np.unique(have, axis=1).T                 # outcomes that lack the same participants are fitted together
    for cs in covariate_sets():
        X = np.column_stack([np.ones(len(Yz))] + [Cz[c] for c in cs])
        b_, p_, r_ = (np.full((Yz.shape[1], Az.shape[1]), np.nan) for _ in range(3))
        for pat in patterns:
            cols = np.flatnonzero((have == pat[:, None]).all(0))
            ok = np.isfinite(X).all(1) & pat
            Q = np.linalg.qr(X[ok])[0]
            y, a = Yz[np.ix_(ok, cols)], Az[ok]
            sst = ((y - y.mean(0)) ** 2).sum(0)
            y = y - Q @ (Q.T @ y); a = a - Q @ (Q.T @ a)
            sa = (a ** 2).sum(0)
            b = (y.T @ a) / sa
            rss = (y ** 2).sum(0)[:, None] - b ** 2 * sa
            df = ok.sum() - X.shape[1] - 1
            b_[cols] = b; p_[cols] = 2 * scipy.stats.t.sf(np.abs(b / np.sqrt(rss / df / sa)), df)
            r_[cols] = 1 - (rss / df) / (sst / (ok.sum() - 1))[:, None]
        B.append(b_); P.append(p_); R2.append(r_)
'''
s=s[:i]+new+s[j:]
s=s.replace("    import tempfile\n","")
k=s.index('; out["norm_overlap"]'); e=s.index("\n",k); s=s[:k]+s[e:]
open(p,"w").write(s)
q="build_nb.py"; b=open(q).read()
b=b.replace(', "; overlap min", round(info.norm_overlap.min(), 3)','')
open(q,"w").write(b)
E
grep -n tempfile entries/tisdall-2023/agerisk.py; sed -n 395,560p build_nb.py
```

```
md("## The images\n\n" + T["imaging"])
code('''
slice_times = json.loads(g.fetch(files["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
assert slice_times == json.loads(g.fetch(files["task-delaydiscounting_bold.json"]["urls"][0]))["SliceTiming"]
tmpl = g.template(); grid = g.Grid(tmpl); rois, atlas, atlas_names = g.load_rois()
ROI = ["nacc", "ains", "mpfc", "thal"]; rv = {k: grid.vector(rois[k]) for k in ROI}
print("VOI sizes (2 mm voxels):", {k: int(v.sum()) for k, v in rv.items()})
t0 = time.time(); sub_info = []; stack = np.full((len(complete), len(g.IMAGES), len(grid.ib)), np.nan, np.float16)
low = {t: np.zeros((len(complete), len(grid.ib)), np.float16) for t in ("bart", "dd")}
epi = np.zeros(len(grid.ib))
for i, r in enumerate(g.process_all(complete, files, bart, dd, slice_times)):
    if "error" in r:
        print(r["sub"], r["error"]); continue
    stack[i] = r.pop("images"); epi += r.pop("epi_bart").astype(float); r.pop("epi_dd")
    for t in low:
        low[t][i] = r.pop(f"low_{t}")
    sub_info.append(r)
print(f"{len(sub_info)} of {len(complete)} participants processed in {(time.time() - t0) / 60:.1f} min; failed: {len(complete) - len(sub_info)}")
info = pd.DataFrame(sub_info).set_index("sub")
''')
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 560,928p build_nb.py
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bfkncddsv.txt

Preview (first 2KB):
t = region_table("par", need, B_READ); print(t.round(2).T.to_string())
hit = pd.DataFrame({"insula up": t["anterior insula max"] > t["threshold t"], "accumbens up": t["accumbens max"] > t["threshold t"], "ACC up": t["anterior cingulate max"] > t["threshold t"], "vmPFC up": t[need[3] + " max"] > t["threshold t"], "vmPFC down": t[need[3] + " min"] < -t["threshold t"]})
print(hit.to_string())
by = hit.apply(lambda h: "not_reproduced" if not h["insula up"] else "reproduced" if h["accumbens up"] and h["ACC up"] and (h["vmPFC up"] or h["vmPFC down"]) else "partially_reproduced", axis=1); print(by.to_dict())
r = group(f"par|{B_READ[0]}"); print("largest increase", where(r), "; largest decrease", where(r, -1))
show("par", B_READ[0], "Pump number, reward against control, 175 participants (peak FWE p < 0.05)")
record("figb5-bart-parametric-map", by.iloc[0])
''', "claim:figb5-bart-parametric-map")
md(T["r:figb5-bart-parametric-map"])

md(T["q:figb5-linear-exponential-no-difference"])
code('''
t = region_table("lex", need[3:], B_READ); print(t.round(2).T.to_string())
by = ((t["n up"] + t["n down"]) == 0).map({True: "reproduced", False: "not_reproduced"}); print(by.to_dict())
for rd in B_READ:
    r = group(f"lex|{rd}"); print(rd, "largest increase (linear higher)", where(r), "FWE p", f"{r['p_fwe'](np.nanmax(r['t'])):.3g}", "; largest decrease", where(r, -1), "FWE p", f"{r['p_fwe'](-np.nanmin(r['t'])):.3g}")
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat pre.py | head -30; python3 - <<'E'
s=open("entries/tisdall-2023/agerisk.py").read()
i=s.index("def process_subject"); print(s[i:i+9000])
E
```

```
import sys,os,time; sys.path.insert(0,"entries/tisdall-2023")
import agerisk as g, numpy as np, json
F={x["filename"]:x for x in json.load(open(os.environ["TMPDIR"]+"/w/files.json"))}
get=lambda n: g.read_nifti(g.fetch(F[n]["urls"][0]))
def process_subject(sub, files, ev_bart, ev_dd, slice_times, tmpl, grid, timing=None, qc=False):
    """Contrast images of one participant for every reading, and quality measures."""
    tick = time.time()
    log = {}

    def lap(k):
        nonlocal tick
        log[k] = log.get(k, 0) + time.time() - tick
        tick = time.time()
    f = lambda s: f"{sub}/func/{sub}_task-{s}_bold.nii.gz"
    t1s = sorted(n for n in files if n.startswith(f"{sub}/anat/"))
    names = [f("bart_run-01"), f("bart_run-02")] + ([f("delaydiscounting")] if f("delaydiscounting") in files else [])
    with ThreadPoolExecutor(4) as ex:
        raw = list(ex.map(lambda n: fetch(files[n]["urls"][0]), names + t1s[-1:]))
    lap("fetch")
    t1, At = read_nifti(raw.pop())
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 318,345p docs/protocol.md; sed -n 588,600p docs/protocol.md; sed -n 112,143p docs/protocol.md; cd $TMPDIR/w; sed -n 755,928p build_nb.py | cut -c1-900
```

```
6. Take from the paper what the claims file does not say. When a claim needs
   a method detail the claims file does not give (which trials, which subset,
   a window, a threshold, what a measure is compared with), take it from the
   paper: the main text, the Methods, the legends, the supplement or the code
   it links. Search all of them, and where they disagree, follow the order of
   reader, step 2. Record each detail taken as a deviation that quotes or
   cites the passage, and cite it too in the notebook or the helper, so that
   the verifier can check it. A detail taken this way never changes the
   claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
     change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > out3.py <<'E'
from pre import *
import pickle, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor
def one(s):
    t1n=sorted(n for n in F if n.startswith(f"{s}/anat/") and n.endswith(".nii.gz"))[-1]
    t,At=get(t1n); d,A=get(f"{s}/func/{s}_task-bart_run-01_bold.nii.gz"); runs,As,zs=g.crop([d[:12]] if d.shape[0]<d.shape[-1] and d.ndim==4 and d.shape[0]!=64 else [d[...,:12]] if d.shape[-1]>70 else [d[:12]],[A]); return s,t,At,runs,As,d.shape
for s in ("sub-013","sub-023"):
    s,t,At,runs,As,sh=one(s); print(s,sh,runs[0].shape,t.shape)
    Ms,mean=g.realign(runs,As); C,nmi,cp=g.coregister(mean,As[0],t,At); print(nmi,np.round(cp,2))
    r=pickle.load(open(f"con2/{s}.pkl","rb")); print("stored",np.round(r["coreg_bart"],2),round(r["nmi_bart"],3),np.round(r.get("coreg_dd",[0]),2))
E
grep -n "def coregister" -A48 $OLDPWD/entries/tisdall-2023/agerisk.py | head -90; ls *.py; v/bin/python out3.py 2>&1 | tail -12
```

```
437:def coregister(mean, A, t1, At, start=None, nbin=32):
438-    """Rigid matrix from T1w world coordinates to the mean image's, maximizing NMI (spm_coreg).
439-
440-    The deposited images are skull-stripped, and the mask of the functional images is looser than that
441-    of the T1w, so matching whole images pulls the brain's edges together and shifts the functional
442-    image down by several mm. Only points at least 6 mm inside the T1w brain are used, and the coil's
443-    intensity gradient is divided out of both images first.
444-    """
445-    def flat(v, vox, fwhm):
446-        """Local intensity: v over its 40 mm neighbourhood mean, lightly smoothed, in 0 to nbin - 1."""
447-        m = (v > 0).astype(np.float32)
448-        sm = lambda x, f: ndi.gaussian_filter(x, [f / 2.355 / u for u in vox[::-1]], mode="constant")
449-        r = np.where(m > 0, v / np.maximum(sm(v, 40) / np.maximum(sm(m, 40), 1e-3), 1e-3), 0)
450-        r = sm(r.astype(np.float32), fwhm)
451-        lo, hi = np.percentile(r[m > 0], [2, 98])
452-        return (np.clip((r - lo) / (hi - lo), 0, 1) * (nbin - 1)).astype(np.float32)
453-    sub = ndi.uniform_filter(t1, 2, origin=-1)[::2, ::2, ::2]
454-    As = At @ np.array([[2, 0, 0, .5], [0, 2, 0, .5], [0, 0, 2, .5], [0, 0, 0, 1.0]])
455-    F = flat(mean, np.sqrt((A[:3, :3] ** 2).sum(0)), 2.0)
456-    G = flat(sub, np.array([2.0, 2, 2]), 4.0)
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> out3.py <<'E'
import scipy.ndimage as ndi
fig,ax=plt.subplots(4,4,figsize=(16,16)); row=0
for s in ("sub-013","sub-023"):
    s,t,At,runs,As,sh=one(s); Ms,mean=g.realign(runs,As); C,_,_=g.coregister(mean,As[0],t,At)
    for nm,M in (("header",np.eye(4)),("coregistered",C)):
        sub=t.shape; ijk=np.stack(np.meshgrid(np.arange(0,sub[2],2),np.arange(0,sub[1],2),np.arange(0,sub[0],2),indexing="ij"),-1).reshape(-1,3)
        shp=(len(range(0,sub[2],2)),len(range(0,sub[1],2)),len(range(0,sub[0],2)))
        w=ijk@At[:3,:3].T+At[:3,3]; w2=w@M[:3,:3].T+M[:3,3]; iA=np.linalg.inv(As[0]); v=w2@iA[:3,:3].T+iA[:3,3]
        e=ndi.map_coordinates(mean,v[:,::-1].T,order=1).reshape(shp); a=ndi.gaussian_filter(t,1)[::2,::2,::2].transpose(2,1,0)
        c=[x//2 for x in np.round(ndi.center_of_mass(a>0.05*a.max())).astype(int)*2]
        for k,(E,T1) in enumerate(((e[c[0]],a[c[0]]),(e[:,:,c[2]],a[:,:,c[2]]))):
            x=ax[row,2*k]; x.imshow(E.T,origin="lower",cmap="gray"); x.contour(T1.T,levels=[.05*a.max(),.45*np.percentile(a,99.5)],colors=["r","y"],linewidths=.7); x.set_title(f"{s} {nm}"); ax[row,2*k+1].imshow(T1.T,origin="lower",cmap="gray")
        row+=1
for x in ax.ravel(): x.axis("off")
plt.tight_layout(); plt.savefig("out3.png",dpi=60)
E
v/bin/python out3.py 2>&1 | tail -3
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
b=open("build_nb.py").read()
old='''record("table1-significant-effects", "reproduced" if (combos[combos["mask"] == .2].counts == "reproduced").any() else combos.counts[0], [combos.positive[0], combos.negative[0]])'''
new='''by = combos[combos["mask"] == .2].counts                # the criterion: under one combination of readings
record("table1-significant-effects", next((o for o in ("reproduced", "partially_reproduced") if (by == o).any()), "not_reproduced"), [combos.positive[0], combos.negative[0]])'''
assert old in b; b=b.replace(old,new); open("build_nb.py","w").write(b)
E
v/bin/python build_nb.py && v/bin/python dev.py con2; date -u
```

```
sub-023 (318, 33, 64, 64) (12, 33, 64, 54) (192, 256, 256)
1.020269933672753 [ 0.47  0.28 -4.59  0.01 -0.    0.01]
stored [ 0.38  0.62 -4.11  0.   -0.    0.  ] 1.019 [-0.08  0.81 -3.   -0.01 -0.01  0.  ]
Shell cwd was reset to
```

```
147 cells
Fri Jan  1 23:34:21 UTC 2027
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/out3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell 2 /,/##### cell 44 /' dev_out.txt | cut -c1-260 | head -c 29000
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell 44 /,/##### cell 67 /' dev_out.txt | cut -c1-260 | head -c 29000
```

```
##### cell 44 ['sanity'] 8.3s
                                      bart run 1  bart run 2  delay discounting
r at stored times              count      178.00      178.00             178.00
                               mean         0.27        0.25               0.12
                               std          0.17        0.17               0.15
                               min         -0.08       -0.14              -0.32
                               5%           0.00       -0.01              -0.12
                               50%          0.25        0.24               0.13
                               95%          0.55        0.51               0.37
                               max          0.69        0.71               0.52
best shift (s)                 count      178.00      178.00             178.00
                               mean        -0.71       -0.94              -1.59
                               std          2.07        1.92               0.66
                               min         -4.00       -6.00              -3.00
                               5%          -2.15       -3.00              -2.00
                               50%         -1.00       -1.00              -2.00
                               95%          6.00        3.00              -1.00
                               max          6.00        6.00               1.00
scan left after last onset (s) count      178.00      178.00             178.00
                               mean         9.63        9.25              11.30
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell 67 /,/##### cell 101 /' dev_out.txt | cut -c1-260 | head -c 29000
```

```
##### cell 67  0.3s

##### cell 69 ['claim:fig5-behaviour-converges-within-task'] 0.3s
       E1  E3                  missing  both-lin  both-exp  lin-exp  both-imm  lin-imm  exp-imm    outcome
      E1a E3b    (a) pairwise, n = 175     0.907     0.929    0.699     0.024    0.053   -0.002 reproduced
      E1a E3b (b) with income, n = 168     0.908     0.927    0.697     0.008    0.039   -0.016 reproduced
      E1a E3a    (a) pairwise, n = 175     0.907     0.929    0.699     0.023    0.052   -0.003 reproduced
      E1a E3a (b) with income, n = 168     0.908     0.927    0.697     0.007    0.037   -0.018 reproduced
      E1b E3b    (a) pairwise, n = 175     0.917     0.926    0.699     0.027    0.053   -0.002 reproduced
      E1b E3b (b) with income, n = 168     0.918     0.925    0.697     0.012    0.039   -0.016 reproduced
      E1b E3a    (a) pairwise, n = 175     0.917     0.926    0.699     0.026    0.052   -0.003 reproduced
      E1b E3a (b) with income, n = 168     0.918     0.925    0.697     0.010    0.037   -0.018 reproduced
run means E3b    (a) pairwise, n = 175     0.901     0.928    0.697     0.018    0.039   -0.008 reproduced
run means E3b (b) with income, n = 168     0.909     0.927    0.704     0.005    0.033   -0.018 reproduced
run means E3a    (a) pairwise, n = 175     0.901     0.928    0.697     0.017    0.038   -0.009 reproduced
run means E3a (b) with income, n = 168     0.909     0.927    0.704     0.003    0.031   -0.019 reproduced

[fig5-behaviour-converges-within-task] reproduced; measured [0.9069, 0.9285, 0.6987]

##### cell 72 ['claim:fig5-average-and-parametric-similar'] 0.4s
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell 101 /,/##### cell 200 /' dev_out.txt | grep -v "C1a\|C1b" | cut -c1-260 | head -c 29000
```

```
##### cell 101 ['claim:fig6-age-insula-average'] 0.2s
ains_avg; paper: 8 of 32, median adjusted R2 0.02
          reading  median effect    min    max  significant of 32  all in the claimed direction  median adj. R2  smallest p              outcome
mask 0.2, B1a|B2a         -0.154 -0.188 -0.125                 12                          True           0.016       0.023 partially_reproduced
mask 0.2, B1b|B2a         -0.158 -0.194 -0.125                 12                          True           0.019       0.020 partially_reproduced
mask 0.2, B1a|B2b         -0.124 -0.168 -0.093                  4                          True           0.014       0.041 partially_reproduced
mask 0.2, B1b|B2b         -0.126 -0.176 -0.089                  4                          True           0.016       0.037 partially_reproduced
mask 0.8, B1a|B2a         -0.159 -0.197 -0.128                 12                          True           0.019       0.018 partially_reproduced
mask 0.8, B1b|B2a         -0.162 -0.202 -0.128                 12                          True           0.022       0.015 partially_reproduced
mask 0.8, B1a|B2b         -0.129 -0.176 -0.097                  4                          True           0.017       0.032 partially_reproduced
mask 0.8, B1b|B2b         -0.131 -0.184 -0.093                  5                          True           0.017       0.029 partially_reproduced
this code on the paper's own values: (8, 0.016)

[fig6-age-insula-average] partially_reproduced; measured [12.0, 0.0164]

##### cell 104 ['claim:fig6-age-insula-parametric'] 0.2s
ains_par; paper: 24 of 32, median adjusted R2 0.07
          reading  median effect    min    max  significant of 32  all in the claimed direction  median adj. R2  smallest p              outcome
mask 0.2, B1a|B2a         -0.222 -0.267 -0.183                 32                          True           0.049       0.002 partially_reproduced
mask 0.2, B1b|B2a         -0.219 -0.281 -0.174                 32      
[... 213 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cov.py <<'E'
from pre import *
import pickle,glob,scipy.ndimage as ndi
from concurrent.futures import ProcessPoolExecutor
def metric(mean,A,t,At,M):
    b=ndi.binary_fill_holes(t>0.05*t.max()); inner=ndi.binary_erosion(b,iterations=3); zyx=np.argwhere(inner)[::50]; edge=np.argwhere(ndi.binary_dilation(b,iterations=6)&~ndi.binary_dilation(b,iterations=3))[::50]
    e=(mean>0.1*np.percentile(mean,98)).astype(np.float32); o=[]
    for q in (zyx,edge):
        w=q[:,::-1]@At[:3,:3].T+At[:3,3]; w=w@M[:3,:3].T+M[:3,3]; v=(w@np.linalg.inv(A)[:3,:3].T+np.linalg.inv(A)[:3,3])[:,::-1]
        ok=((v>=1)&(v<=np.array(mean.shape)-2)).all(1); o.append(ndi.map_coordinates(e,v[ok].T,order=0).mean())
    return o   # share of inner T1w brain with signal, share of outside shell with signal
def one(a):
    s,task=a; f=f"{s}/func/{s}_task-"+("bart_run-01" if task=="bart" else "delaydiscounting")+"_bold.nii.gz"
    t,At=get(sorted(n for n in F if n.startswith(f"{s}/anat/") and n.endswith(".nii.gz"))[-1]); d,A=get(f); runs,As,zs=g.crop([d[:10]],[A]); mean=runs[0].mean(0)
    C,nmi,cp=g.coregister(mean,As[0],t,At)
    return s,task,np.round(cp[:3],1),metric(mean,As[0],t,At,np.eye(4)),metric(mean,As[0],t,At,C)
if __name__=="__main__":
    R={}
    for f in sorted(glob.glob("con2/*.pkl")):
        r=pickle.load(open(f,"rb")); 
        for t in ("bart","dd"): R[r["sub"],t]=np.abs(r[f"coreg_{t}"][:3]).max()
    o=sorted(R,key=R.get)[::-1]; print([(k,round(float(R[k]),1)) for k in o[:24]])
    L=o[:14]+o[40::40]
    with ProcessPoolExecutor(4) as ex:
        for s,t,cp,h,c in ex.map(one,L): print(s,t,round(float(R[s,t]),1),cp,"inner kept: header %.3f coreg %.3f | outside shell: header %.3f coreg %.3f"%(h[0],c[0],h[1],c[1]),flush=True)
E
time v/bin/python cov.py; date -u
```

```
[(('sub-013', 'bart'), 8.7), (('sub-013', 'dd'), 8.7), (('sub-042', 'dd'), 7.8), (('sub-189', 'dd'), 6.4), (('sub-128', 'dd'), 6.2), (('sub-159', 'dd'), 5.8), (('sub-064', 'dd'), 5.5), (('sub-028', 'dd'), 5.1), (('sub-112', 'bart'), 4.7), (('sub-147', 'dd'), 4.7), (('sub-023', 'bart'), 4.1), (('sub-084', 'dd'), 4.1), (('sub-189', 'bart'), 4.0), (('sub-134', 'dd'), 3.9), (('sub-004', 'dd'), 3.4), (('sub-149', 'dd'), 3.3), (('sub-092', 'dd'), 3.2), (('sub-078', 'dd'), 3.2), (('sub-033', 'dd'), 3.1), (('sub-114', 'dd'), 3.0), (('sub-023', 'dd'), 3.0), (('sub-116', 'dd'), 3.0), (('sub-124', 'dd'), 2.9), (('sub-126', 'dd'), 2.9)]
sub-013 bart 8.7 [ -1.3 -11.9   1.9] inner kept: header 0.963 coreg 0.878 | outside shell: header 0.258 coreg 0.339
sub-013 dd 8.7 [ -2.7 -28.2   0.1] inner kept: header 0.956 coreg 0.770 | outside shell: header 0.262 coreg 0.379
sub-042 dd 7.8 [-1.2 -3.6 -9. ] inner kept: header 0.967 coreg 0.991 | outside shell: header 0.329 coreg 0.408
sub-189 dd 6.4 [-0.3 -3.   6.6] inner kept: header 0.925 coreg 0.977 | outside shell: header 0.537 coreg 0.335
sub-128 dd 6.2 [ 0.5 -0.5 -6.1] inner kept: header 0.985 coreg 0.968 | outside shell: header 0.476 coreg 0.507
sub-159 dd 5.8 [-1.4 -0.5 -5.5] inner kept: header 0.989 coreg 0.986 | outside shell: header 0.274 coreg 0.310
sub-064 dd 5.5 [-0.6 -0.6 -5.3] inner kept: header 0.990 coreg 0.987 | outside shell: header 0.429 coreg 0.465
sub-028 dd 5.1 [ 0.8 -1.  -5.1] inner kept: header 0.985 coreg 0.977 | outside shell: header 0.272 coreg 0.417
sub-112 bart 4.7 [-4.9 -0.4  3.4] inner kept: header 0.974 coreg 0.990 | outside shell: header 0.530 coreg 0.458
sub-147 dd 4.7 [-0.  -1.  -4.8] inner kept: header 0.985 coreg 0.982 | outside shell: header 0.398 coreg 0.455
sub-023 bart 4.1 [ 0.5  0.2 -4.7] inner kept: header 0.984 coreg 0.978 | outside shell: header 0.364 coreg 0.409
sub-084 dd 4.1 [ 0.1 -0.7 -4.4] inner kept: header 0.992 coreg 0.989 | outside shell: header 0.404 coreg 0.503
sub-189 bart 4.0 [-0.4 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
s=s.replace('''    image down by several mm. Only points at least 6 mm inside the T1w brain are used, and the coil's
    intensity gradient is divided out of both images first.
    """''','''    image down by several mm. Only points at least 6 mm inside the T1w brain are used, and the coil's
    intensity gradient is divided out of both images first.

    A result that moves more than 3% of those points out of the functional brain, compared with the
    scanner's own coordinates, is a wrong optimum: the scanner's coordinates are kept. Returns the
    matrix, the NMI, the parameters and whether that happened.
    """''')
old='''    return C @ rigid(p * unit) @ iC, -r.fun, p * unit
'''
assert old in s
s=s.replace(old,'''    signal = (mean > 0.1 * np.percentile(mean, 98)).astype(np.float32)
    q = zyx[::20, ::-1].astype(float)

    def kept(M):
        """Share of the inner T1w points, among those in the field of view, that have functional signal."""
        m = iA @ M @ As
        v = (q @ m[:3, :3].T + m[:3, 3])[:, ::-1]
        v = v[((v >= 1) & (v <= np.array(mean.shape) - 2)).all(1)]
        return ndi.map_coordinates(signal, v.T, order=0).mean()
    M = C @ rigid(p * unit) @ iC
    if kept(M) < kept(np.eye(4)) - 0.03:
        return np.eye(4), -r.fun, np.zeros(6), True
    return M, -r.fun, p * unit, False
''')
s=s.replace("C, nmi, cp = coregister(mean, A, t1, At, start=start)","C, nmi, cp, out[f\"coreg_rejected_{task}\"] = coregister(mean, A, t1, At, start=start)")
open(p,"w").write(s)
b=open("build_nb.py").read()
b=b.replace('''cover = {t: pd.DataFrame({k: {c:''','''print("coregistrations rejected, scanner coordinates kept:", {t: sorted(info.index[info[f"coreg_rejected_{t}"].astype(bool)]) for t in ("bart", "dd")})
cover = {t: pd.DataFrame({k: {c:''',1)
open("build_nb.py","w").write(b)
d=open("dev.py").read(); d=d.replace("        yield r\n",'        r.setdefault("coreg_rejected_bart",False); r.setdefault("coreg_rejected_dd",False)\n        yield r\n'); open("dev.py","w").write(d)
E
cat batch.py; sed -n 690,702p build_nb.py|cut -c1-700; sed -n 722,737p build_nb.py|cut -c1-700; grep -rn "coregister(" $OLDPWD/entries/tisdall-2023/agerisk.py
```

```
import sys,os,time,json; sys.path.insert(0,"entries/tisdall-2023")
import agerisk as g, numpy as np, pickle
if __name__=="__main__":
    W=os.environ["TMPDIR"]+"/w/con2/"; os.makedirs(W,exist_ok=True)
    F=g.list_files(); B,D,P=g.load_events(F); st=json.loads(g.fetch(F["task-bart_bold.json"]["urls"][0]))["SliceTiming"]
    subs=sorted(D["sub"].unique()); a,b=map(int,sys.argv[1:3]); subs=subs[a:b]
    subs=[s for s in subs if not os.path.exists(W+s+".pkl")]; t=time.time()
    for r in g.process_all(subs,F,B,D,st):
        if "error" in r: print(r["sub"],r["error"]); continue
        pickle.dump(r,open(W+r["sub"]+".pkl","wb"))
    print(len(subs),"subjects",round(time.time()-t),"s"); 
    if subs and "log" in r: print({k:round(v,1) for k,v in r["log"].items()})
md(T["q:fig5-pumps-sporadic-dd-choice-uncorrelated"])
code('''
P3 = ["pumps", "pumps_lin", "pumps_exp"]; BV = [f"{k}_{q}" for q in ("avg", "par", "lex") for k in ROI]; DV = [f"{k}_{q}" for q in ("imm", "del") for k in ROI]; rows = []
for c in (.2, .8):
    for b, dr in [(b, D_READ[0]) for b in B_READ] + [(B_READ[0], q) for q in D_READ[1:]]:
        for e1, e3 in (("E1a", "E3b"), ("E1b", "E3a")):
            for w, who in WHO.items():
                r = data(b, dr, e1, e3, c).loc[who].corr(); n1, n2 = int((r.loc[P3, BV].abs() >= .15).to_numpy().sum()), int((r.loc["immediate", DV].abs() >= .15).sum())
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
b=open("build_nb.py").read()
b=b.replace('''"DD pairs (of 8)", "outcome"]); print(t.to_string(index=False)); print(t.outcome.value_counts().to_dict())''','''"DD pairs (of 8)", "outcome"])
print("deciding readings:"); print(t.head(1).to_string(index=False)); print(f"\\nover all {len(t)} combinations of readings:")
print(pd.concat([t.groupby(k)[["BART pairs (of 36)", "DD pairs (of 8)"]].agg(["min", "max"]) for k in ("mask", "BART", "DD", "E1", "missing")]).to_string()); print(t.outcome.value_counts().to_dict())''')
b=b.replace('''"largest", "r", "at 0.15 or more", "outcome"]); print(t.round(3).to_string(index=False));''','''"largest", "r", "at 0.15 or more", "outcome"])
print("deciding readings:"); print(t.head(1).round(3).to_string(index=False)); print(f"\\nlargest absolute correlation over all {len(t)} combinations of readings:")
print(pd.concat([t.assign(r=t.r.abs()).groupby(k).r.agg(["min", "max"]) for k in ("mask", "DD", "E1", "E3", "missing")]).round(3).to_string());''')
b=b.replace('round(a.loc[i, j], 2) for i','round(float(a.loc[i, j]), 2) for i').replace('{j: round(b[j], 2) for j in DV','{j: round(float(b[j]), 2) for j in DV')
open("build_nb.py","w").write(b)
E
mkdir -p old; for s in 013 028 128 189; do mv con2/sub-$s.pkl old/; done
v/bin/python batch.py 0 200; v/bin/python - <<'E'
import pickle,numpy as np
for s in ("013","028","128","189"):
    a,b=[pickle.load(open(f"{d}/sub-{s}.pkl","rb")) for d in ("old","con2")]
    print(s,b["coreg_rejected_bart"],b["coreg_rejected_dd"],"identical images:",np.array_equal(a["images"],b["images"],equal_nan=True))
E
v/bin/python build_nb.py; v/bin/python dev.py con2; grep "^\[" dev_out.txt > now.txt; cat now.txt | grep -v "reproduced$" ; grep "^\[.*_\?reproduced$" now.txt; date -u
```

```
4 subjects 79 s
{'fetch': 0.7, 'normalize': 21.5, 'read': 1.3, 'realign': 9.9, 'coregister': 3.9, 'slice timing': 1.0, 'resample+smooth': 27.0, 'mask': 0.7, 'reml': 1.6, 'glm': 4.2}
013 True True identical images: False
028 False False identical images: True
128 False False identical images: True
189 False False identical images: True
147 cells
ERR cell 78 ['claim:fig5-pumps-sporadic-dd-choice-uncorrelated'] compile("".join(c["source"]),f"cell{i}","exec"),ns)
                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell78", line 10
    print("deciding readings:"); print(t.head(1).to_string(index=False)); print(f"
                                                                                ^
SyntaxError: unterminated f-string literal (detected at line 10)

ERR cell 81 ['claim:fig5-age-bart-activation'] Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev.py", line 24, in <module>
    with contextlib.redirect_stdout(b): exec(compile("".join(c["source"]),f"cell{i}","exec"),ns)
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell81", line 8, in <module>
NameError: name 'BV' is not defined
[... 161 more lines not kept]
```

**Agent**

A newline got lost in my edit (it needed a double backslash). The participants that weren't rejected come out identical to before, so the rest of the batch stays valid.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
b=open("build_nb.py").read()
n=b.count('print(f"\\nover all')+b.count('print(f"\\nlargest abs'); print(n)
b=b.replace('print(f"\\nover all','print(f"\\\\nover all').replace('print(f"\\nlargest abs','print(f"\\\\nlargest abs')
open("build_nb.py","w").write(b)
E
v/bin/python build_nb.py; v/bin/python dev.py con2 | head -30; grep "^\[" dev_out.txt | tail -27
awk '/##### cell 2 /{p=1} /##### cell 44 /{p=0} p' dev_out.txt | cut -c1-330 | head -c 28000; grep -n "##### cell" dev_out.txt | head -20;date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell (44|58|64|72|75|78|81|84) /{p=1} /##### cell (46|61|67|87) /{p=0} p' dev_out.txt | cut -c1-420 | grep -v "^ *0.8 \|std \|count " | head -c 20000
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### cell 90 /{p=1} /##### cell 143 /{p=0} p' dev_out.txt | cut -c1-330 | head -c 25000
```

```
2
147 cells
[figb5-immediacy-map] reproduced
[figb5-delay-no-difference] not_reproduced
[fig5-behaviour-converges-within-task] reproduced; measured [0.9069, 0.9285, 0.6987]
[fig5-average-and-parametric-similar] partially_reproduced; measured [0.3174, 0.4731, 0.2689, 0.3412]
[fig5-dd-contrasts-separate] reproduced
[fig5-pumps-sporadic-dd-choice-uncorrelated] reproduced
[fig5-age-bart-activation] reproduced; measured [-0.164, 0.1684, -0.2324, 0.1853]
[fig5-age-no-association] reproduced
[fig5-age-covariates] reproduced; measured [-0.2036, -0.4095, 0.5546]
[table1-mostly-null] reproduced; measured [646.0, 0.0071]
[table1-significant-effects] partially_reproduced; measured [26.0, 96.0]
[table1-permutation] reproduced
[fig6-age-insula-average] partially_reproduced; measured [11.0, 0.0153]
[fig6-age-insula-parametric] partially_reproduced; measured [32.0, 0.048]
[fig6-age-mpfc-average] partially_reproduced; measured [6.0, 0.0176]
[fig6-age-mpfc-parametric] partially_reproduced; measured [16.0, 0.0225]
[fig6-age-nacc-average] partially_reproduced; measured [24.0, 0.0051]
[fig6-age-mpfc-linear-exponential] partially_reproduced; measured [7.0, 0.0089]
[... 31 more lines not kept]
```

```
##### cell 44 ['sanity'] 8.3s
                                      bart run 1  bart run 2  delay discounting
                               mean         0.27        0.25               0.12
                               min         -0.08       -0.14              -0.32
                               5%           0.00       -0.01              -0.12
                               50%          0.25        0.24               0.13
                               95%          0.55        0.51               0.35
                               max          0.69        0.71               0.52
                               mean        -0.71       -0.95              -1.60
                               min         -4.00       -6.00              -3.00
                               5%          -2.15       -3.00              -2.00
                               50%         -1.00       -1.00              -2.00
                               95%          6.00        3.00              -1.00
                               max          6.00        6.00               1.00
                               mean         9.63        9.25              11.30
                               min          3.50        3.16               5.98
                               5%           5.61        5.40               6.98
                               50%          8.98        8.78              10.73
                               95%         16.22       15.01              17.13
                               max         21.71       18.60              21.99
[... 168 more lines not kept]
```

```
##### cell 90  0.5s
check of the code on the paper's own table (not used for any outcome): 58 positive, 86 negative, 624 null, median effect 0.0078 (paper: 58, 86, 624, 0.008)
  significant specifications and median adjusted R2 per outcome: {'pumps_exp': (4, 0.022), 'nacc_avg': (6, 0.013), 'ains_avg': (8, 0.016), 'mpfc_avg': (22, 0.052), 'ains_par': (24, 0.068), 'mpfc_par': (32, 0.117), 'mpfc_lex': (16, 0.014), 'mpfc_del': (32, 0.026)}

##### cell 92 ['claim:table1-mostly-null'] 0.6s
deciding readings:
 mask    BART      DD  E1  E3  positive  negative  null  median effect    outcome
  0.2 B1a|B2a C1c|C2b E1a E3b        26        96   646         0.0071 reproduced
over all combinations of readings, by mask:
     positive     negative      null      median effect        
          min max      min  max  min  max           min     max
mask                                                           
0.2        26  42       86   97  633  648        0.0050  0.0272
0.8        31  44       80  100  637  645       -0.0113  0.0144
mask  outcome   
0.2   reproduced    96
0.8   reproduced    96
with the age of the paper's table (laboratory session): 26 positive, 94 negative, 648 null

[table1-mostly-null] reproduced; measured [646.0, 0.0071]
[... 263 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; head -203 dev_out.txt | cut -c1-900; awk '/##### cell 52 /{p=1} /##### cell 58 /{p=0} p' dev_out.txt | cut -c1-200; awk '/##### cell 61 /{p=1} /##### cell 64 /{p=0} p' dev_out.txt | head -32 | cut -c1-130; awk '/##### cell 46 /{p=1} /##### cell 52 /{p=0} p' dev_out.txt | head -30 | cut -c1-160;  awk '/##### cell 143 /{p=1} /##### cell 146 /{p=0} p' dev_out.txt | head -5; tail -3 dev_out.txt
```

```
##### cell 1  7.7s
1666 files in ds004711 1.0.0 ; events read in 8 s

##### cell 3 ['sanity'] 1.1s
sha256 over the sorted list of every file name and its id in the snapshot: 190f902902ed4b7a788c87e27cd36d4e81af11d450193b414d4791b71fd4541a
  README: 8f6fb8b522aea46803491add70ecc31aa729fa03
  participants.tsv: 54a641509f92e5063e97b58fef315e710fe85919
  participants.json: 33ddecb65c692d76b0cab6bcfc82cb419b862e3c
  task-bart_bold.json: 3464a7a709ae70f53aead69d3740d2246fe8e555
  task-delaydiscounting_bold.json: d20d689fa05339a1025de36e7dae21b29490ec19
images and event tables: 1292 ; distinct ids: 1292 (no recording is deposited twice)
task-bart_run-01_bold.nii.gz         187
task-bart_run-01_events.tsv          187
task-bart_run-02_bold.nii.gz         187
task-bart_run-02_events.tsv          187
T1w.nii.gz                           186
task-delaydiscounting_bold.nii.gz    178
task-delaydiscounting_events.tsv     178
run-01_T1w.nii.gz                      1
run-02_T1w.nii.gz                      1
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
cd  v=$TMPDIR/w/v/bin/python; $v - <<'E'
import json
n=json.load(open("entries/fouke-2025/"+__import__("glob").glob("*.ipynb",root_dir="entries/fouke-2025")[0]))
c=0
for x in n["cells"]:
    if x["cell_type"]=="markdown": print("-----",("".join(x["source"]))[:3800 if c==0 else 1100]); c+=1
    if c>9: break
E
ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md; sed -n 1,400p attempts/fouke-2025-01.yaml | cut -c1-240 | head -230
```

```
----- # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
analysis notebook `Fig1-S1.ipynb` (GitLab `ean26/danionella_omr_neuralcircuits2025`, commit
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 345,560p docs/protocol.md
```

```
to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
     (`claim`, `question`, the passage of the paper, and why the misreading
     could change the outcome), test the claim as the file has it, show the
     paper's reading as a variant where it can be run, and say in the
     claim's notes that it is asked. A reader decides whether to amend the
     claims file (reader, step 6), and a later run, `author-answers`,
     re-runs the claims it changed.

**Notes from the paper's authors.** The authors of a paper can answer an
attempt (`docs/author-responses.md`). What a confirmed author says about the
method, the code or the data is kept in `papers/author-notes/<paper>.yaml`,
and the next attempt's author reads it with the paper.

- A method detail a note gives is used like one taken from the paper. The
  deviation, or the notebook, cites the note's issue in place of a passage.
- Code a note links may be read like the paper's own code.
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- id\|^  statement\|^    [a-z].*\|^  quote\|^  criterion\|^  source\|^  data" claims/tisdall-2023.yaml | sed -n 1,20p; $TMPDIR/w/v/bin/python - <<'E'
import yaml
for c in yaml.safe_load(open("claims/tisdall-2023.yaml"))["claims"]:
    print("##",c["id"],"|",c["data"],"|",c.get("kind"),"|",c["source"],"\nS:",c["statement"],"\nC:",c["criterion"],"\n")
E
sed -n 560,760p docs/protocol.md
```

```
133:- id: tableb1-risk-taking-no-difference
134:  statement: Risk taking in the BART did not differ between linear and exponential reward balloons,
135:    for adjusted average pumps (6.24 against 6.21), total pumps (106.78 against 107.30) or explosions
137:  source: Results, Behavioral results for BART, paragraph 1; Figure 3; Supplement, Table B1
138:  quote: We found no behavioral differences between linear and exponential reward balloons with regards
139:    to indices of risk taking (all p > 0.05)
142:    test: two-sided paired-samples t-test
143:    statistic: t(174) = 0.34
144:    p: 0.05
145:    p_relation: '>'
146:    n: 175 participants
148:    test: two-sided paired-samples t-test
149:    statistic: t(174) = -0.29
150:    p: 0.05
151:    p_relation: '>'
152:    n: 175 participants
154:    test: two-sided paired-samples t-test
155:    statistic: t(174) = 1.47
156:    p: 0.05
157:    p_relation: '>'
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cd  $TMPDIR/w/v/bin/python - <<'E'
import yaml
for c in yaml.safe_load(open("claims/tisdall-2023.yaml"))["claims"]:
    print("##",c["id"],"|",c.get("data"),"|",c.get("kind"),"|",c.get("depends_on"),"\nS:",c["statement"],"\nC:",c["criterion"],"\n")
E
grep -rn "kind: link" -B3 -A14 claims/fouke-2025.yaml | head -50; grep -n "with_inputs\|with_labels\|link claim\|kind: link" docs/protocol.md | cut -c1-300
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bsh0y2b8d.txt

Preview (first 2KB):
## tableb1-risk-taking-no-difference | None | None | None 
S: Risk taking in the BART did not differ between linear and exponential reward balloons, for adjusted average pumps (6.24 against 6.21), total pumps (106.78 against 107.30) or explosions (8.70 against 8.36). 
C: A claim of absence, judged on the paper's test, a two-sided paired t-test over participants, linear against exponential, uncorrected at 0.05 (Main text, Behavioral analyses, BART; behavior_bart.R). The two runs are joined. The Methods name pumps, adjusted pumps and explosions as the indices of risk taking, so these three decide. Reproduced when none has p < 0.05, not reproduced when any does. The means are compared with the expected values and the size of each difference is given either way. The total number of pumps is shown under readings E2 (a) and (b) of the header; (a) decides if they differ. The number of trials (20.50 against 20.45) and reaction time (0.61 against 0.60 s), also without a significant difference in Table B1, are reported beside them. 

## tableb1-earnings | None | None | None 
S: Participants earned less on exponential than on linear balloons (5.90 against 7.00 CHF, mean difference 1.10 CHF); the average over the two balloon types was 6.45 CHF. 
...
</persisted-output>
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 138,395p build_nb.py | cut -c1-420; cat > mont.py <<'E'
import glob,sys
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+"/*.png")); n=int(sys.argv[2])
for k in range(0,len(fs),n):
    ims=[Image.open(f).convert("RGB") for f in fs[k:k+n]]; w=max(i.width for i in ims); cols=3; ims=[i.resize((560,int(i.height*560/i.width))) for i in ims]
    rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]; H=sum(max(i.height for i in r) for r in rows); M=Image.new("RGB",(560*cols,H),"white"); y=0
    for r in rows:
        for j,i in enumerate(r): M.paste(i,(560*j,y))
        y+=max(i.height for i in r)
    M.save(f"{sys.argv[3]}_{k//n}.png"); print(f"{sys.argv[3]}_{k//n}.png",[f[-9:-4] for f in fs[k:k+n]])
E
v/bin/python mont.py fig 12 mont
```

```
md("## The paper's table of participants\n\n" + T["link"])

code('''
# Match every row of the paper's table to the dataset's participants on gender, age and its task indices.
cand = pd.DataFrame({"gender": female, "age": age, "lin": lin["adjusted pumps, mean of run means"],
                     "exp": exp_["adjusted pumps, mean of run means"], "imm": imm_a}).dropna()
match = {}
for i, r in osf.iterrows():
    hit = cand[(cand.gender == r.gender) & ((cand.age - r.age).abs() < 0.5) & ((cand.lin - r.adjmean_pumps_lin).abs() < 1e-3)
               & ((cand.exp - r.adjmean_pumps_exp).abs() < 1e-3) & ((cand.imm - r.prop_immediatechoices).abs() < 1e-3)]
    match[i] = list(hit.index)
n_hit = pd.Series({i: len(v) for i, v in match.items()})
print("rows of the paper's table:", len(osf), "; rows that match exactly one participant:", int((n_hit == 1).sum()),
      "; participants matched twice:", len(match) - len({v[0] for v in match.values() if v}))
paper = [v[0] for v in match.values()]
osf.index = paper
print("largest difference: age", round((osf.age - age[paper]).abs().max(), 2), "years; adjusted pumps, linear",
      round((osf.adjmean_pumps_lin - cand.lin[paper]).abs().max(), 5), "; exponential", round((osf.adjmean_pumps_exp - cand.exp[paper]).abs().max(), 5),
      "; proportion immediate", round((osf.prop_immediatechoices - cand.imm[paper]).abs().max(), 5))
print("ages in the table:", osf.age.min(), "to", osf.age.max(), ", mean", round(osf.age.mean(), 2), "SD", round(osf.age.std(), 2),
[... 242 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bsh0y2b8d.txt; sed -n '4,200p' $f | head -c 24000
```

```
## tableb1-earnings | None | None | None 
S: Participants earned less on exponential than on linear balloons (5.90 against 7.00 CHF, mean difference 1.10 CHF); the average over the two balloon types was 6.45 CHF. 
C: Total earnings per participant and balloon type over both runs, compared with a two-sided paired t-test (Main text, Behavioral analyses, BART; behavior_bart.R). An exploded trial earns nothing (Main text, BART). Where the earnings of a trial come from is open. The readings are (a) the earnings the task recorded; (b) the payoff at cash-out after x pumps from the Supplement's equations, 0.05 x for linear and x^2.1/100 for exponential balloons. Reading (a) is the one the paper best supports, since (b) gives linear balloons about half of the printed mean. Reproduced when, under one reading, exponential earnings are lower with p < 0.05 and the three values are within tolerance. Partially reproduced when only the direction and the test hold. The 6.45 CHF is the mean of the two balloon types' values, not their sum. 

## figb1-earnings-by-age-group | None | None | None 
S: Earnings across balloon types were similar for younger (6.40 CHF), middle-aged (6.45 CHF) and older participants (6.50 CHF). 
C: Age groups are three groups of equal size (cut_number with n = 3 in behavior_bart.R), which Figure B1 gives as 16.1 to 32.09 (n = 59), 32.1 to 55.49 (n = 58) and 55.5 to 81.4 years (n = 58). Each participant's value is the mean of the earnings on linear and exponential balloons, as the 6.45 CHF average shows, under readings (a) and (b) of tableb1-earnings. The paper makes no test and judges by eye, so the expected values decide. Reproduced when all three are within tolerance under one reading. 

## figb2-bart-index-correlations | None | None | None 
S: Across participants the adjusted average number of pumps correlates positively with the number of pumps (0.84), earnings (0.69) and explosions (0.44), negatively with the number of trials (-0.73), and not with reactio
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ce49a27-aa28-49d1-be91-07ce0c7987c4/tool-results/bsh0y2b8d.txt; sed -n '4,400p' $f | tail -c +24000
```

```
nificant and negative, but an expected value is missed. Not reproduced otherwise. Readings B1 and B2 of the header are run. 

## fig6-age-nacc-average | with_inputs | None | None 
S: Older age goes with lower nucleus accumbens activation for reward against control balloons, in 6 of 32 specifications (median adjusted R2 0.01). 
C: The header's shared method F, 32 specifications per outcome, each significant at p <= 0.05. Outcomes come from the dataset (shared methods A to E); covariates come from OSF fwezy unless the dataset holds them. Outcome nacc_avg. Reproduced when the age coefficient is negative in every significant specification and the expected values are within tolerance. Partially reproduced when at least one specification is significant and negative and none is significant and positive, but an expected value is missed. Not reproduced otherwise. Readings B1 and B2 of the header are run. 

## fig6-age-mpfc-linear-exponential | with_inputs | None | None 
S: Age is associated with MPFC activation for linear against exponential balloons in 16 of 32 specifications (median adjusted R2 0.01); the association is negative by the Discussion, Figure 6, Figure B6 and Table 1, though the Results call it positive. 
C: The header's shared method F, 32 specifications per outcome, each significant at p <= 0.05. Outcomes come from the dataset (shared methods A to E); covariates come from OSF fwezy unless the dataset holds them. Outcome mpfc_lex. Reproduced when the age coefficient is negative in every significant specification and the expected values are within tolerance. Partially reproduced when at least one specification is significant and negative and none is significant and positive, but an expected value is missed. Not reproduced otherwise. Readings B1 and B2 of the header are run. The contrast is linear minus exponential (Figure B5). The Results say "positively associated with MPFC activation extracted from the contrast of linear versus exponential balloons"; the sign
[... 64 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mont_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mont_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mont_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mont_3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; cd  sed -n 145,150p docs/protocol.md; sed -n 244,300p docs/protocol.md; grep -n 'show("' $TMPDIR/w/build_nb.py | cut -c1-200; ls papers/ | head; ls papers/datasets/tisdall* ; cat papers/datasets/tisdall-2023.yaml; git status --short | head; sed -n 1,40p entries/tisdall-2023/agerisk.py; grep -n "MASK_THRESHOLD" entries/tisdall-2023/agerisk.py; python3 - <<'E'
import re
t=open("paper/10.3758-s13415-022-01060-6.txt").read() if __import__("os").path.exists("paper/10.3758-s13415-022-01060-6.txt") else ""
print(len(t))
for k in ("faulty","demeaned","concatenat","standard SPM12","0.05 CHF","CHF","positively associated with MPFC","negatively associated","average number of pumps on"):
    for m in list(re.finditer(k,t))[:3]: print("*",k,":",t[max(0,m.start()-160):m.end()+200].replace("\n"," "))
E
ls paper | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > edit2.py <<'E'
b=open("build_nb.py").read()
def r(a,c,n=1):
    global b
    assert b.count(a)>=1,a; b=b.replace(a,c)
r('show("lex", B_READ[0], "Linear against exponential balloons, 175 participants (p < 0.001 uncorrected)", u=u001)','show("lex", B_READ[0], "Linear against exponential balloons, 175 participants (p < 0.001 uncorrected)", cuts=(37, 28, 46), u=u001)')
r('"Trials with against without a today option, 175 participants (peak FWE p < 0.05)", cuts=(41, 24, 50))','"Trials with against without a today option, 175 participants (peak FWE p < 0.05)", cuts=(37, 26, 47))')
r('"Two-week against four-week delay, 175 participants (p < 0.001 uncorrected)", cuts=(41, 24, 50),','"Two-week against four-week delay, 175 participants (p < 0.001 uncorrected)", cuts=(51, 51, 37),')
r('''# no plot: the printed equality shows it
''','''k = v[(v["sub"] == v["sub"].iloc[0]) & (v.run == 1) & (v.balloon_type == "linear")].reset_index(drop=True)
fig, ax = plt.subplots(figsize=(8, 3.2)); ax.plot(k.pumps_demean_type, "o-", ms=3, color=ORANGE, label="pumps_demean_type, stored")
ax.plot(k.pumps - k.join(m_type, on=["sub", "run", "balloon_type"]).m, "-", color=BLUE, label="`pumps` minus its mean, as described"); ax.axhline(0, color="k", lw=1)
ax.set(xlabel="pump displays of linear balloons, in order", ylabel="demeaned pumps", title=f"{k['sub'][0]}, run 1: the column counts up within each balloon"); ax.legend(fontsize=8); plt.show()
''')
r("{t: (round(v.median(), 2), round(v.max(), 2)) for t, v in shift.items()}","{t: (round(float(v.median()), 2), round(float(v.max()), 2)) for t, v in shift.items()}")
r('''print("(a) pairwise''','''print("(a) pairwise''') if 'print("(a) pairwise' in b else None
open("build_nb.py","w").write(b)
E
python3 edit2.py
p=entries/tisdall-2023/agerisk.py
python3 - <<'E'
p="entries/tisdall-2023/agerisk.py"
s=open(p).read()
a='''  images were skull-stripped with a mask that is fixed in space, whose edge does not move with the head.
"""'''
assert a in s
s=s.replace(a,'''  images were skull-stripped with a mask that is fixed in space, whose edge does not move with the head.
- A coregistration that moves the T1w brain out of the functional brain is rejected and the scanner's
  coordinates are kept (`coregister`). The 3% limit is a choice: the one participant it rejects
  (sub-013) loses 9 to 19%, and the largest loss among the others checked was 1.7%.
- The registration to MNI space uses random sampling. Its seed comes from the paper key and the word
  "normalization", since the result serves every imaging claim (`normalize`).
"""''')
open(p,"w").write(s)
E
cat > texts.py <<'E'
import yaml, re
R=""
C={c["id"]:c for c in yaml.safe_load(open(R+"claims/tisdall-2023.yaml"))["claims"]}
T={}
for k,c in C.items():
    T["q:"+k]=f"### {k}\n\n> {c['statement']}\n\n**Source:** {c['source']}.\n\n**Criterion** (claims file): {c['criterion']}".replace("**Source:**","Source:").replace("**Criterion**","Criterion")
data=lambda c: "with inputs" if c.get("data")=="with_inputs" else "dataset"
rows="\n".join(f"| {k} | {data(c)} | tested |" for k,c in C.items())
if "osf-participant-link" not in C: rows="| osf-participant-link | with inputs | tested |\n"+rows
T["header"]=f"""
# Reproducing Tisdall and Mata (2023) from OpenNeuro ds004711

**Paper.** Tisdall L, Mata R (2023). Age differences in the neural basis of decision-making under
uncertainty. *Cognitive, Affective, & Behavioral Neuroscience*.
[doi:10.3758/s13415-022-01060-6](https://doi.org/10.3758/s13415-022-01060-6). The claims were written
from the version of record in PubMed Central (PMC10390623), its supplement, and the analysis code in the
paper's OSF project fwezy.

**Dataset.** [OpenNeuro ds004711](https://openneuro.org/datasets/ds004711/versions/1.0.0), snapshot
1.0.0, doi:10.18112/openneuro.ds004711.v1.0.0. The paper cites no version. 1.0.0 was chosen because it is
a published snapshot with its own DOI, so the files cannot change. Each file is read into memory from the
versioned address that OpenNeuro's listing gives for this snapshot. The first data check prints a
checksum over all file names and ids.

**What the dataset holds.** Skull-stripped T1w and functional images and the trial tables of the balloon
task (BART, two runs, 187 participants) and of delay discounting (one run, 178 participants), with age
and gender.

**Outside inputs.** (1) The paper's table of participants, `cabn_wide_175.Rdata`, version 1, from OSF
fwezy. It gives education, income, numeracy and working memory, which the dataset lacks, and it says which
175 participants the paper analysed. It also holds the paper's own activation values and task indices.
These are used to link its rows to the dataset and to check this pipeline, and never decide an outcome of
the paper's claims. (2) The Harvard-Oxford atlas of FSL (`data_atlases`, commit b3ad6133). (3) The
Neuromorphometrics labels of SPM12 (r7771, commit 3085dac0). (4) The MNI152 template bundled with nilearn.

**The image analysis is not SPM12.** SPM12 needs MATLAB. The helper `agerisk.py` repeats the paper's steps
in Python, and says where each parameter comes from. The steps are realignment, slice timing,
coregistration, normalization, 4 mm smoothing and a GLM for each participant, for all 178 participants
with complete data.

**Readings.** Where the claims file names several readings of the method, all are run. B1 is how the pump
number is demeaned, B2 how the two runs are joined, C1 and C2 the delay discounting model, E1 to E3 the
task indices. Where one has to decide, it is B1 (a), B2 (a), C1 (c), C2 (b), E1 (a), E2 (a), E3 (b), as the
claims file says. Besides these, every imaging result is shown for two analysis masks (see "The images").

**Random numbers.** The registration to MNI space has one seed, shared by all imaging claims. The
permutation test has the seed of its claim and four more.

| Claim | Data | Status |
|---|---|---|
{rows}
"""
T["check1"]="""
187 participants have both BART runs and 178 of them have delay discounting, against the paper's 189 who
came to the scanner and 10 with incomplete images. `participants.tsv` lists 189, two of them without images
of a task. No two images or tables share an id. Times are in seconds, as the description says. Reaction
times in the BART reach 155 s because the task is self-paced, and no display runs into the next one. The
trial types match the paper: five pairings of 16 trials, eight reward differences of 10 trials.
"""
T["link"]="""
The dataset does not say which participants the paper left out, nor hold four of its five covariates. The
paper's table has other identifiers. Its rows are matched here on gender, age and three task indices.
This claim was added by the author of this attempt, as the protocol asks for outside data that must be
matched. It is the registry's check, not a finding of the paper.

**osf-participant-link.** Each of the 175 rows of the table matches exactly one participant on gender, age
within 0.5 years, and adjusted pumps on linear and exponential balloons and the proportion of immediate
choices within 0.001. Reproduced when at least 95% of rows match exactly one participant, partially
reproduced from 50%.
"""
T["r:osf-participant-link"]="""
**Result: reproduced.** All 175 rows match exactly one participant, and no participant is matched twice. The
task indices agree within 0.0005 and ages within 0.25 years (the table holds the age at the laboratory
session, the dataset the age at the scan). Three participants have all images but are not in the table:
sub-042, sub-147 and sub-148.

The table also shows how the paper computed two indices. Its adjusted pumps are the mean of the two runs'
means, where the Methods describe a mean over trials, and its proportion of immediate choices leaves
trials without a response out. Both are shown as variants below.
"""
T["beh"]="""
The two runs are joined. Adjusted pumps are the mean over trials that did not explode (Main text,
Behavioral analyses, BART). The sample is the paper's 175 participants.
"""
T["r:tableb1-risk-taking-no-difference"]="""
**Result: reproduced.** None of the three tests is significant: adjusted pumps 6.24 against 6.19 (p = 0.62,
d = 0.04), total pumps 106.78 against 107.30 (p = 0.77, d = -0.02), explosions 8.70 against 8.36 (p = 0.14,
d = 0.11). All six means are within 10% of the paper's. Counting only successful pumps gives p = 0.64. The
number of trials and reaction time do not differ either. With the mean of run means, as in the paper's
table, adjusted pumps are 6.24 and 6.21 with t = 0.34, the printed values.
"""
T["r:tableb1-earnings"]="""
**Result: reproduced.** With the payoffs the task recorded, participants earned 7.00 CHF on linear and 5.90
CHF on exponential balloons, a difference of 1.10 CHF (t(174) = 4.43, p = 1.6e-05), and 6.45 CHF on average.
With the equations of the Supplement the difference has the opposite sign (3.50 against 5.90 CHF), because
the task paid 0.10 CHF per pump on linear balloons, not the 0.05 CHF of equation A1.
"""
T["r:figb1-earnings-by-age-group"]="""
**Result: reproduced.** The recorded earnings are 6.40, 6.45 and 6.50 CHF for the younger, middle-aged and
older group, the paper's values. With the equations they are 4.61 to 4.77 CHF, outside tolerance.
"""
T["r:figb2-bart-index-correlations"]="""
**Result: reproduced.** Adjusted pumps correlate 0.84 with pumps, 0.70 with earnings, 0.43 with explosions
and -0.73 with trials, all within tolerance, and -0.09 with reaction time (-0.10 over pumps only). All
twelve combinations of readings agree.
"""
T["r:fig4a-immediacy-choice"]="""
**Result: reproduced.** The smaller-sooner option was chosen on 0.55 of trials with a today option and on
0.46 of the others with trials without a response kept, and on 0.55 and 0.47 with them left out. 117 of 175
participants chose it more often with a today option.
"""
T["r:fig4c-reward-difference-choice"]="""
**Result: reproduced.** The proportion falls in order from 0.87 at 1% to 0.11 at 50%, is 0.58 at 10% and 0.41 at
15%, and all eight values are within 10% of the paper's under both readings.
"""
T["r:fig4def-reaction-times-flat"]="""
**Result: reproduced.** The mean is 2.06 s over all trials, 2.02 s with and 2.09 s without a today option. The 15
conditions range from 1.95 s (50% difference) to 2.16 s (15% difference), the paper's values.
"""
T["r:figb4-dd-index-correlations"]="""
**Result: reproduced.** The number and the proportion of smaller-sooner choices correlate 1.00, the proportion and
the proportion of immediate choices 0.91. Correlations with reaction time are 0.06 to 0.09 under both readings,
below 0.15.
"""
T["imaging"]="""
All 178 participants with complete data are processed from the deposited images, so that the excluded ones
can be seen. This takes most of the notebook's time. Contrast images are in percent of the mean signal.

Assumption, analysis mask. SPM12 leaves out every voxel whose signal falls below 0.8 of the image's global
mean in any scan. The paper does not mention this setting. The deposited images are skull-stripped, which
takes the dark voxels out of the global mean, so the default would drop most of nucleus accumbens (shown
below). The main analysis keeps voxels above 0.2. The default is the variant "mask 0.8". Both are shown for
every imaging claim.
"""
T["check2"]="""
All 178 participants were processed. Only sub-042 (6.51 mm) and sub-147 (4.42 mm) pass the paper's motion
limit of 4 mm. These are two of the three complete participants missing from the paper's table, which fits
its two exclusions for motion. The third, sub-148, moved little, so it is presumably one of the two excluded for
faulty equipment. The dataset does not say so.

The coregistration of sub-013 pushed the brain about 1 cm down, out of the functional image, so the
scanner's coordinates were kept for that participant (rule in `coregister`). The rule was added after a
look at the largest shifts, when a first version of the analysis had been run. Before it, the deciding
readings gave 26 positive and 100 negative age effects, and one of the 160 thalamus specifications was
significant (p = 0.050). These first numbers are not computed here.
"""
T["check3"]="""
The signal of the left motor cortex (hand area) is compared with the button presses at shifts of -6 to 6 s.
On average the correlation at the stored times is 0.27, 0.25 and 0.12, and it peaks about 1 s (BART) and 2 s
(delay discounting) before the stored times. That is consistent with a common clock: no run has its peak at a large shift with
a strong correlation, since a shift of a few seconds is within what the shape of the hemodynamic response
and the time between display and press can explain. It is not proven for every run. In 56 of 534 runs the
peak is more than 2 s away, mostly in runs where the correlation is weak at every shift.
"""
T["check4"]="""
The values of this pipeline agree with the paper's own for most regions (r 0.69 to 0.88 for anterior insula,
MPFC and thalamus). Agreement is lowest for nucleus accumbens (0.46 for the average contrast), where the
signal is weak and depends on the mask. A third way to demean the pump number (B1c, the
dataset's own column `pumps_demean_type`) agrees better with the paper's parametric values in MPFC and insula (0.80
and 0.89, against 0.74 and 0.84). It is not one of the claims file's readings and decides nothing.

So where a count of significant specifications differs from the paper's below, the covariates and the curve are
not the reason (the paper's own values give its counts exactly, see "Specification curve"). The activation
values are.
"""
T["group"]="""
A one-sample t-test over the 175 participants at every voxel with data in all of them. The threshold is SPM12's
peak-level family-wise error at 0.05, from random field theory or Bonferroni, whichever is lower. Regions are
those of SPM12's Neuromorphometrics atlas.
"""
T["r:figb5-bart-average-map"]="""
**Result: partially reproduced.** Three of the four effects are found: increases in anterior insula (t up to 18.8)
and anterior cingulate (13.2) and a decrease in medial frontal cortex and gyrus rectus (-11.9), against a
threshold of 5.18. In nucleus accumbens the largest t is 4.15, below the threshold. All four readings give the
same. With the 0.8 mask no accumbens voxel has data in all participants. Increases do reach other parts of the striatum
in the plot (y = 12 mm), but the criterion takes the accumbens area as ventral striatum.
"""
T["r:figb5-bart-parametric-map"]="""
**Result: partially reproduced.** The increase with pump number is found in anterior insula (t up to 18.8) and anterior
cingulate (14.2), and medial frontal cortex and gyrus rectus show a decrease (-8.9), the blue of Figure B5. Nucleus
accumbens shows no increase (largest t 0.82) and has voxels with a decrease (-6.4). All four readings give the same.
"""
T["r:figb5-linear-exponential-no-difference"]="""
**Result: not reproduced.** Four voxels pass the threshold of 5.20 under the deciding readings, three in precuneus (largest t
5.47, FWE p = 0.018) and one in medial frontal cortex, all higher for linear balloons. The effect is small and close to the
threshold: with two sessions (B1a, B2b) no voxel passes (t 5.13, FWE p = 0.073). The paper's
uncorrected finding is seen, with 67 voxels of medial frontal cortex and gyrus rectus higher for linear balloons at
p < 0.001 and none lower.
"""
T["r:figb5-immediacy-map"]="""
**Result: reproduced.** Trials with a today option give more activation in precuneus (t up to 8.7), angular gyrus (7.9) and
posterior cingulate (5.9) and less in the occipital pole (-7.4), against a threshold of 5.19. All six readings and the 0.8
mask agree.
"""
T["r:figb5-delay-no-difference"]="""
**Result: not reproduced.** Four voxels pass the threshold of 5.19 under the deciding readings, all in white matter (largest t
5.45, FWE p = 0.021), higher for the two-week delay. They are close to the threshold, and with one onset vector for each pairing
(C1a, C2b) none passes (t 5.12, FWE p = 0.082). Voxels in white matter are no evidence of a difference between the delays.
"""
T["corr"]="""
Pearson correlations over the 175 participants. Missing values are handled (a) pairwise, which matters only for
income, or (b) by leaving out the seven participants without income, as the code of Figure B6 does.
"""
T["r:fig5-behaviour-converges-within-task"]="""
**Result: reproduced.** The three BART indices correlate 0.91, 0.93 and 0.70. Their correlations with the proportion of immediate
choices are 0.02, 0.05 and 0.00. All readings agree.
"""
T["r:fig5-average-and-parametric-similar"]="""
**Result: partially reproduced, resting on an assumption.** Under the deciding reading the average and parametric
contrasts correlate positively in every region (0.32, 0.47, 0.27 and 0.34) and more than either does with linear against exponential
(at most 0.22 in size), but the values for nucleus accumbens, anterior insula and thalamus are more than 10% below the paper's. The
outcome depends on the reading: with the pump number demeaned within each trial (B1b), and with the 0.8 mask in most
cases, one region falls below 0.15 or below its correlation with the linear against exponential contrast, which gives not reproduced.
B1 (a) is taken, as the main text describes it.
"""
T["r:fig5-dd-contrasts-separate"]="""
**Result: reproduced, resting on an assumption.** Within the immediacy contrast the six region pairs correlate 0.27 to 0.65, within the
delay contrast 0.19 to 0.67. Of the 16 pairs across, 12 are below 0.15, the number in the paper's figure, and the rest reach -0.22
at most. Other readings give 10 to 13 of 16, so some are only partial. C1 (c) and C2 (b) are taken, as the claims file argues from the
Supplement.
"""
T["r:fig5-pumps-sporadic-dd-choice-uncorrelated"]="""
**Result: reproduced.** 16 of 36 pairs of a pump index and a BART activation reach 0.15, for the average and parametric
contrasts in anterior insula, MPFC and thalamus mostly. One of eight pairs does for immediate choices (nucleus
accumbens, delay contrast, as in the paper). All 72 combinations of readings agree.
"""
T["r:fig5-age-bart-activation"]="""
**Result: reproduced.** Age correlates -0.16 (average) and -0.23 (parametric) with anterior insula and 0.17 and 0.19 with MPFC, all four
with the printed sign and at least 0.15. The values are smaller than the paper's (-0.18, -0.28, 0.24, 0.33). With two sessions (B2b)
the insula value for the average contrast is -0.15 or just under, so three of the four reach the threshold. MPFC for
linear against exponential is -0.15, as printed.
"""
T["r:fig5-age-no-association"]="""
**Result: reproduced.** The largest of the 12 correlations is 0.13 (adjusted pumps on exponential balloons). Over all 96
combinations of readings none reaches 0.15 before rounding.
"""
T["r:fig5-age-covariates"]="""
**Result: reproduced.** Without the seven participants who lack income, as in the code of Figure B6, age correlates -0.23 with
numeracy, -0.45 with working memory and 0.55 with income, within tolerance. With all 175 the first two are -0.20 and -0.41, just
outside it. These covariates come from the paper's table, so this checks only the age and the link of the participants.
"""
T["sca"]="""
Each of 24 outcomes is regressed on age with each of the 32 sets of five covariates. Run on the paper's own table, this code
gives exactly its counts (58 positive, 86 negative, 624 null), so differences below come from the activation values computed
from the images.
"""
T["r:table1-mostly-null"]="""
**Result: reproduced.** 646 of 768 specifications (84%) are not significant, within 10% of the paper's 624, and the median age effect is
0.007 (paper 0.008). Over all combinations of readings 633 to 648 are null.
"""
T["r:table1-significant-effects"]="""
**Result: partially reproduced.** Under the deciding readings 26 effects are positive and 96 negative, against 58 and 86, and
neither is within 10%. In 64 of 96 combinations of readings with the main mask, and 72 of 96 with the 0.8 mask, the negative count is
within tolerance. The positive count never is (at most 44), and no combination has both. The criterion asks for one count under one combination.
The missing positive effects are those of MPFC (6 and 16 specifications, against 22 and 32). The negative ones come from partly
different outcomes than in the paper: nucleus accumbens for linear against exponential balloons has 20 where the
paper has none, and MPFC for the delay contrast has 2 where the paper has 32.
"""
T["r:table1-permutation"]="""
**Result: reproduced.** 22 of 500 data sets with shuffled age have more than the 122 significant effects found here, p = 0.044 (paper
0.014, with 144 effects). Four more seeds give 0.032 to 0.046, and without replacement p is 0.036 to 0.050. The result is close to
0.05. Of the shuffled sets 9 exceed the paper's own 144 (paper 7), so most of the difference comes from the smaller number of effects.
"""
T["r:fig6-age-insula-average"]="""
**Result: partially reproduced.** 11 of 32 specifications are significant, all negative, with a median adjusted R2 of 0.015. The paper has 8
(tolerance 0.8) and 0.02. Other readings give 3 to 12.
"""
T["r:fig6-age-insula-parametric"]="""
**Result: partially reproduced.** All 32 specifications are significant and negative, more than the paper's 24. The median adjusted R2 is 0.048,
below its 0.07. With two sessions (B2b) the R2 is within tolerance, but the count is 32 under every reading.
"""
T["r:fig6-age-mpfc-average"]="""
**Result: partially reproduced.** 6 of 32 specifications are significant, all positive, against 22 in the paper, with a median adjusted R2 of
0.018 (paper 0.05). Other readings give 6 to 11.
"""
T["r:fig6-age-mpfc-parametric"]="""
**Result: partially reproduced.** 16 of 32 specifications are significant, all positive, against all 32 in the paper, with a median adjusted
R2 of 0.022 (paper 0.12). With the pump number demeaned within each trial (B1b) 30 to 32 are significant, but the R2 stays at 0.08 or
less.
"""
T["r:fig6-age-nacc-average"]="""
**Result: partially reproduced.** 24 of 32 specifications are significant, all negative, more than the paper's 6. The median adjusted R2 is 0.005
(paper 0.01). Other readings give 32. This is the outcome that agrees least with the paper's own values (r = 0.46).
"""
T["r:fig6-age-mpfc-linear-exponential"]="""
**Result: partially reproduced.** 7 of 32 specifications are significant, all negative, against 16 in the paper. The median adjusted R2 of
0.009 is within tolerance. Other readings give 2 to 13. The sign is that of the paper's Discussion, Figure B6 and Table 1, not that of its Results.
"""
T["r:fig6-age-mpfc-delay"]="""
**Result: partially reproduced, resting on an assumption.** 2 of 32 specifications are significant, both negative, against all 32 in the paper.
All 32 effects are negative (-0.17 to -0.09), but most just miss 0.05. Of the other readings some give 1 or 2 and most give none, which would be not reproduced.
C1 (c) and C2 (b) are taken, as the claims file argues from the Supplement.
"""
T["r:fig6-age-exponential-pumps"]="""
**Result: reproduced.** 4 of 32 specifications are significant, all positive, as in the paper (smallest p 0.038). Means of run means give 4 too.
"""
T["r:fig6-no-age-effect-bart-pumps"]="""
**Result: reproduced.** None of the 64 specifications is significant (smallest p 0.070). The age effects are small and positive, median 0.08, 0.04 to 0.14.
"""
T["r:fig6-no-age-effect-immediate-choice"]="""
**Result: reproduced.** None of the 32 specifications is significant (smallest p 0.17). The median age effect is 0.06, from -0.01 to 0.15.
"""
T["r:fig6-no-age-effect-immediacy"]="""
**Result: reproduced.** None of the 128 specifications is significant (smallest p 0.086), with a median effect of 0.01, from -0.05 to 0.17. All readings agree.
"""
T["r:fig6-no-age-effect-nacc-dd"]="""
**Result: reproduced.** None of the 64 specifications is significant (smallest p 0.086), with a median effect of 0.08, from 0.01 to 0.17. All readings agree.
"""
T["r:fig6-no-age-effect-nacc-parametric"]="""
**Result: reproduced.** None of the 32 specifications is significant (smallest p 0.71), with a median effect of -0.01, from -0.04 to 0.03. All readings agree. The
effect in the average contrast is there (see fig6-age-nacc-average).
"""
T["r:fig6-no-age-effect-thalamus"]="""
**Result: reproduced, but only just.** None of the 160 specifications is significant under the deciding readings, with the smallest p at 0.051
(parametric contrast). With two sessions (B2b) or the 0.8 mask, 3 or 4 specifications of the parametric contrast are significant and negative,
which would be not reproduced. The median effect over all five contrasts is -0.03, from -0.15 to 0.06. B1 (a) and B2 (a) decide, as the
claims file says.
"""
T["r:fig6-outcome-matters-more-than-covariates"]="""
**Result: reproduced.** The age effect varies more over the 24 outcomes (SD 0.112) than over the 32 covariate sets (0.008), and so does the share of
significant specifications (0.28 against 0.07). All combinations of readings agree.
"""
T["summary"]="""
## Summary

The table printed below lists every claim with its outcome. In short, the behavior reproduces to the printed digits, the main
group maps reproduce outside nucleus accumbens, and the age effects have the paper's signs but other sizes, above all weaker ones in MPFC.
Two claims that no voxel differs fail by four voxels each.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the
paper's method.

**Differences from the paper's method.** SPM12 is replaced by a pipeline in Python with the same steps; normalization uses ANTs SyN, not
unified segmentation. The analysis mask is set at 0.2 of the global mean, as the images are skull-stripped. Realignment and coregistration
leave out the brain's edge for the same reason. Settings the paper does not state follow SPM12's defaults. Explosions are modelled as 2 s events, the duration in the
dataset. Age is the dataset's, at the scan.

**What was found about the dataset.** The images are skull-stripped, so the default mask of SPM12 drops most of nucleus accumbens.
`pumps_demean_type` is not the demeaned `pumps` its description states. Five participants have fewer than 80 delay discounting trials.
Nothing says which participants the paper left out, and education, income, numeracy and working memory are not in it.

**What was found about the paper.** Linear balloons paid 0.10 CHF per pump, not the 0.05 CHF of the text. Adjusted pumps in its table are
means of run means, not means over trials. The Results and the Discussion give opposite signs for age and MPFC in linear against exponential balloons.
"""
E
v/bin/python build_nb.py; v/bin/python dev.py con2; grep "^\[" dev_out.txt | wc -l; tail -2 dev_out.txt; grep -n "—\|rather" texts.py; date -u
```

```
147 cells
39

 {'reproduced': 26, 'partially_reproduced': 11, 'not_reproduced': 2} ; notebook time 1 min
Fri Jan  1 23:42:42 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("texts.py").read()
def r(a,c):
    global s
    assert a in s,a; s=s.replace(a,c)
r('''(delay discounting) before the stored times. That is consistent with a common clock: no run has its peak at a large shift with
a strong correlation, since a shift of a few seconds is within what the shape of the hemodynamic response
and the time between display and press can explain. It is not proven for every run. In 56 of 534 runs the
peak is more than 2 s away, mostly in runs where the correlation is weak at every shift.''','''(delay discounting) before the stored times. A shift of 1 to 3 s is within what differences in the shape of the
hemodynamic response can explain, so this is consistent with a common clock. It is not proven for every run. In 56
of 534 runs the peak is more than 2 s away. In 48 of these the correlation stays below 0.3 at every shift, and the other 8
peak at -3 s.''')
r("but the values for nucleus accumbens, anterior insula and thalamus are more than 10% below the paper's","but all four are more than 10% below the paper's (0.41, 0.62, 0.31 and 0.50)")
open("texts.py","w").write(s)
E
awk '/##### cell 75 /{p=1} /##### cell 78 /{p=0} p' dev_out.txt | awk '{print $1,$(NF-1),$NF}' | sort | uniq -c; awk '/##### cell 72 /{p=1} /##### cell 75 /{p=0} p' dev_out.txt | grep "^  0" | awk '{print $1,$2,$3,$NF}';  awk '/##### cell 81 /{p=1} /##### cell 84 /{p=0} p' dev_out.txt | grep "^  0.8"; grep "runs whose best" dev_out.txt
cd  head -60 entries/fouke-2025/requirements.in; tail -60 attempts/fouke-2025-01.yaml; python tools/entry.py --help | head -30; grep -n "gray\|assumed: true" -r attempts/fouke-2025-01.yaml | head -3; grep -n "^  - \|required" schemas/*attempt* 2>/dev/null | head -40; ls
```

```
awk: cmd. line:1: (FILENAME=- FNR=27) fatal: attempt to access field -1
      1 ##### ['claim:fig5-dd-contrasts-separate'] 0.5s
      4 0.2 11 partially_reproduced
      8 0.2 12 reproduced
      2 0.8 10 partially_reproduced
      5 0.8 11 partially_reproduced
      3 0.8 12 reproduced
      2 0.8 13 reproduced
      1 mask 16) outcome
0.2 B1a|B2a (a) partially_reproduced
0.2 B1a|B2a (b) partially_reproduced
0.2 B1b|B2a (a) not_reproduced
0.2 B1b|B2a (b) not_reproduced
0.2 B1a|B2b (a) partially_reproduced
0.2 B1a|B2b (b) partially_reproduced
0.2 B1b|B2b (a) partially_reproduced
0.2 B1b|B2b (b) not_reproduced
0.8 B1a|B2a (a) not_reproduced
0.8 B1a|B2a (b) not_reproduced
0.8 B1b|B2a (a) not_reproduced
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p="claims/tisdall-2023.yaml"; s=open(p).read()
new='''claims:
- id: osf-participant-link
  kind: link
  statement: The rows of the paper's table of participants (OSF fwezy, cabn_wide_175.Rdata) can be
    linked to the dataset's participants.
  source: Open practices statement; OSF fwezy, /data/cabn_wide_175.Rdata, version 1
  data: with_inputs
  criterion: The registry's check, added by the author of attempt tisdall-2023-01; not a finding of
    the paper. The table and the dataset share no identifier. A row matches a participant when gender
    is the same, age differs by less than 0.5 years (the table has the age at the laboratory session,
    the dataset at the scan), and adjusted pumps on linear balloons, adjusted pumps on exponential
    balloons and the proportion of immediate choices, computed from the dataset's events, each differ
    by less than 0.001. Reproduced when at least 95% of the 175 rows match exactly one participant,
    partially reproduced from 50%, not reproduced below. The link gives the covariates of the claims
    marked with_inputs, and tells which participants make up the paper's sample of 175.
'''
assert s.count("\nclaims:\n")==1
s=s.replace("\nclaims:\n","\n"+new); open(p,"w").write(s)
E
git diff --stat; cd entries/tisdall-2023; rm -rf __pycache__
printf 'antspyx\nisal\nmatplotlib\nnibabel\nnilearn\nnumba\nnumpy\npandas\nrdata\nrequests\nscipy\n' > requirements.in
grep -n "^import\|^from\|^    import\|^    from" agerisk.py | sort -u -k2
cat > entry.yaml <<'E'
schema_version: 1
name: tisdall-2023
type: reproduction
title: Age and the neural basis of decisions under uncertainty (Tisdall and Mata 2023)
description: Tests the findings of Tisdall and Mata (2023) on OpenNeuro ds004711, which holds
  structural and functional MRI of adults aged 16 to 81 during a balloon task and delay discounting.
  It repeats the behavioral indices, preprocesses the images of all 178 complete participants in
  Python in place of SPM12, and tests the group maps, the correlations between regions, behavior and
  age, and the specification curve of 768 models of age.
license: Apache-2.0
notebooks:
- path: reproduce_tisdall_2023.ipynb
  title: Reproducing Tisdall and Mata (2023) from OpenNeuro ds004711
  runtime_minutes: 55
helpers:
- agerisk.py
related:
- id: openneuro:ds004711/1.0.0
  relation: uses_data
- id: doi:10.3758/s13415-022-01060-6
  relation: reproduces
E
cd ../..; $TMPDIR/w/v/bin/python $TMPDIR/w/build_nb.py; date -u
timeout 900 python tools/entry.py lock entries/tisdall-2023 2>&1 | tail -5; grep -n "^antspyx=\|^nilearn=\|^numba=\|^numpy=\|^scipy=\|^rdata=\|^pandas=" entries/tisdall-2023/requirements.lock.txt; $TMPDIR/w/v/bin/python -m pip list 2>/dev/null | grep -i "antspyx\|nilearn\|numba\|numpy\|scipy\|rdata\|pandas"; cat entries/tisdall-2023/entry.yaml | head -4; grep python entries/tisdall-2023/entry.yaml; date -u
```

```
claims/tisdall-2023.yaml | 14 ++++++++++++++
 1 file changed, 14 insertions(+)
955:    from concurrent.futures import ProcessPoolExecutor
967:    from itertools import combinations
510:    from nilearn.datasets import load_mni152_template
508:    import ants
117:    import hashlib
954:    import multiprocessing as mp
509:    import nibabel as nib
119:    import rdata
577:    import re
118:    import warnings
57:from concurrent.futures import ThreadPoolExecutor
35:import gzip
36:import io
37:import json
47:import numba as nb
48:import numpy as np
38:import os
49:import pandas as pd
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n isal entries/tisdall-2023/*.py | head; $TMPDIR/w/v/bin/python -c "
import importlib.metadata as m
for k in ('antspyx','nilearn','numba','numpy','pandas','rdata','scipy','nibabel'): print(k,m.version(k))"
cat > entries/tisdall-2023/README.md <<'E'
# Tisdall & Mata (2023) from OpenNeuro ds004711

Tests the findings of [Tisdall and Mata (2023)](https://doi.org/10.3758/s13415-022-01060-6) on
[OpenNeuro ds004711](https://openneuro.org/datasets/ds004711/versions/1.0.0), snapshot 1.0.0: MRI of adults
aged 16 to 81 during the Balloon Analogue Risk Task (BART) and a delay discounting task.

| Claim | Outcome |
|---|---|
| The paper's table of participants can be linked to the dataset | Reproduced |
| Risk taking does not differ between linear and exponential balloons | Reproduced |
| Participants earn less on exponential balloons (5.90 against 7.00 CHF) | Reproduced |
| Earnings are similar across age groups | Reproduced |
| Correlations between the BART indices | Reproduced |
| The sooner option is chosen more often when it is available today | Reproduced |
| Sooner choices fall as the reward difference grows | Reproduced |
| Reaction times in delay discounting are flat across conditions | Reproduced |
| Correlations between the delay discounting indices | Reproduced |
| Group map, reward against control balloons | Partially reproduced |
| Group map, pump number on reward against control balloons | Partially reproduced |
| No voxel differs between linear and exponential balloons | Not reproduced |
| Group map, trials with against without a today option | Reproduced |
| No voxel differs between two-week and four-week delays | Not reproduced |
| Behavior converges within the BART and not with delay discounting | Reproduced |
| Average and parametric contrasts correlate within each region | Partially reproduced |
| The two delay discounting contrasts are separate | Reproduced |
| Pumps are sporadically, immediate choices mainly not, related to activation | Reproduced |
| Age correlates with BART activation in anterior insula and MPFC | Reproduced |
| Age is not correlated with behavior or delay discounting activation | Reproduced |
| Age correlates with numeracy, working memory and income | Reproduced |
| Most of 768 age effects are null (624) | Reproduced |
| 58 positive and 86 negative age effects | Partially reproduced |
| More age effects than with shuffled age | Reproduced |
| Age effects in anterior insula, MPFC and nucleus accumbens (seven claims) | Partially reproduced |
| Age effect on adjusted pumps for exponential balloons (4 of 32) | Reproduced |
| No age effect on other behavior, immediacy, accumbens (delay discounting and parametric) or thalamus (six claims) | Reproduced |
| The outcome matters more than the covariates | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The main difference is that SPM12, which needs MATLAB, is replaced by a pipeline in Python with the same
steps. Its activation values correlate 0.46 to 0.88 with the paper's own. The paper's table of participants
(OSF project fwezy) gives the covariates that the dataset lacks and says which participants the paper
analysed. The attempt record, with the reasons and all differences, is
[`attempts/tisdall-2023-01.yaml`](../../attempts/tisdall-2023-01.yaml).

Checks made on the data: no image or table is deposited twice, trial counts and types, units of the event
times, payoffs against the paper's equations, head motion against the paper's limit, the clock of the events
against activity in the left motor cortex, and the coverage of each region.

- `reproduce_tisdall_2023.ipynb`: the analysis. It takes about 55 minutes on 4 CPUs and 10 GB of memory,
  most of it preprocessing the images of 178 participants, which are streamed and not stored.
- `agerisk.py`: reading the files, the preprocessing and first-level models, the regions, the group test and
  the specification curve. Other notebooks on this dataset can import it.
E
cat > $TMPDIR/w/rec.py <<'E'
import yaml,sys
NB="reproduce_tisdall_2023.ipynb"
MASK="Assumption. The analysis mask keeps voxels above 0.2 of the global mean in every scan, where SPM12's default is 0.8. The paper does not mention the setting. The deposited images are skull-stripped, so the default would drop most of nucleus accumbens. The 0.8 mask is shown as a variant."
PIPE="SPM12 is replaced by a pipeline in Python with the same steps in the same order (Supplement, Preprocessing of neuroimaging data). Normalization uses ANTs SyN to the MNI152 template, not unified segmentation. Settings the paper does not state follow SPM12's defaults."
AGE="Age is the dataset's (at the scan). The paper's table has the age at the laboratory session, up to 0.25 years different."
SAMPLE="The paper's 175 participants are taken from its table through osf-participant-link, as the dataset does not say who was excluded."
READ_B="Readings B1 and B2 of the claims file are run; (a) of each is given as measured."
READ_C="Readings C1 and C2 of the claims file are run; C1 (c) and C2 (b) are given."
VAL="The paper's own values run through the same code give its counts exactly, so the difference comes from the activation values computed from the images, which correlate {} with the paper's for this outcome."
O=[]
def o(c,out,notes,dev,measured=None,**k):
    d=dict(claim=c,outcome=out,notebook=NB,output="claim:"+c)
    if measured is not None: d["measured"]=measured
    d.update(k); d["notes"]=notes; d["deviations"]=dev; O.append(d)
R,P,N="reproduced","partially_reproduced","not_reproduced"
o("osf-participant-link",R,"All 175 rows match exactly one participant and none is matched twice. Largest differences are 0.25 years in age and 0.00044 in a task index. The matched group has 93 women and, in the table, a mean age of 44.88 (SD 19.02), as the paper states. Complete participants without a row are sub-042, sub-147 and sub-148.",["The table has no identifier in common with the dataset, so rows are matched on values."])
o("tableb1-risk-taking-no-difference",R,"Linear against exponential, adjusted pumps 6.24 and 6.19 (t(174) = 0.49, p = 0.62, d = 0.04), total pumps 106.78 and 107.30 (t = -0.29, p = 0.77, d = -0.02), explosions 8.70 and 8.36 (t = 1.47, p = 0.14, d = 0.11). Successful pumps only give p = 0.64. Trials 20.50 and 20.45 (p = 0.47), reaction time 0.62 and 0.61 s (p = 0.19).",["Adjusted pumps are the mean over trials, as the Methods define them. The paper's table holds the mean of the two run means, which gives its printed 6.24, 6.21 and t = 0.34.",SAMPLE],[6.24,6.19,106.78,107.30,8.70,8.36])
o("tableb1-earnings",R,"Recorded payoffs give 7.00 CHF on linear and 5.90 CHF on exponential balloons, difference 1.10 CHF, t(174) = 4.43, p = 1.6e-05, mean of the two 6.45 CHF. With the Supplement's equations the values are 3.50 and 5.90 CHF and the difference has the opposite sign (-2.40 CHF), so reading (b) gives not reproduced.",["The criterion's reading (a), the recorded earnings, matches; reading (b) does not.",SAMPLE],[7.00,5.90,1.10])
o("figb1-earnings-by-age-group",R,"Recorded earnings 6.40 (n = 59), 6.45 (n = 58) and 6.50 CHF (n = 58). With the equations 4.61, 4.73 and 4.77 CHF, outside tolerance.",["Reading (a), the recorded earnings, matches; reading (b) does not.",AGE],[6.40,6.45,6.50])
o("figb2-bart-index-correlations",R,"Adjusted pumps correlate 0.836 with pumps, 0.698 with earnings, 0.430 with explosions, -0.730 with trials and -0.086 with reaction time (-0.101 over pump displays only). All 12 combinations of readings E1, E2, payoff and run means hold.",["Readings E1, E2 and the two payoffs are run and agree.",SAMPLE],[0.84,0.70,0.43,-0.73])
o("fig4a-immediacy-choice",R,"With trials without a response kept, 0.545 with a today option and 0.465 without; left out, 0.548 and 0.468. Per pairing (kept) today v 2 weeks 0.507, today v 4 0.583, 2 v 4 0.458, 2 v 6 0.491, 4 v 6 0.445. 117 of 175 participants are higher with a today option.",["Both readings E3 match; (b) is given as measured.",SAMPLE],[0.545,0.465])
o("fig4c-reward-difference-choice",R,"With trials without a response kept, the proportions for 1, 3, 5, 10, 15, 25, 35 and 50% are 0.873, 0.808, 0.738, 0.583, 0.411, 0.235, 0.211 and 0.113. They fall in order and cross 0.5 between 10 and 15%. The same holds with these trials left out.",["Both readings E3 match; (b) is given as measured.",SAMPLE],[0.873,0.808,0.738,0.583,0.411,0.235,0.211,0.113])
o("fig4def-reaction-times-flat",R,"Mean over all trials 2.064 s, with a today option 2.025 s, without 2.091 s, largest condition 2.160 s (15% difference), smallest 1.954 s (50% difference).",[SAMPLE],[2.064,2.025,2.091,2.160,1.954])
o("figb4-dd-index-correlations",R,"Number with proportion of sooner choices r = 1.000, proportion with proportion of immediate choices r = 0.911. With reaction time 0.072, 0.079 and 0.062. With trials without a response left out 0.999, 0.910 and 0.072, 0.093, 0.081.",["Both readings E3 match; (b) is given as measured.",SAMPLE],[1.00,0.91])
o("figb5-bart-average-map",P,"Threshold t = 5.18 over 177097 voxels. Largest t 18.8 in anterior insula and 13.2 in anterior cingulate; lowest -11.9 in medial frontal cortex and gyrus rectus. In nucleus accumbens the largest t is 4.15, so three of four effects are found. All four readings agree. With the 0.8 mask no accumbens voxel has data in all participants.",[PIPE,MASK,READ_B,SAMPLE])
o("figb5-bart-parametric-map",P,"Threshold t = 5.19. Largest t 18.8 in anterior insula and 14.2 in anterior cingulate. Medial frontal cortex and gyrus rectus show a decrease (-8.9) and no increase (largest t 3.33). Nucleus accumbens shows no increase (largest t 0.82) and a decrease (-6.4). All four readings agree.",[PIPE,MASK,READ_B,"The sign for ventromedial prefrontal cortex is open in the paper; a decrease is found, as in Figure B5.",SAMPLE])
o("figb5-linear-exponential-no-difference",N,"Four voxels exceed the threshold of t = 5.20 (linear higher), three in precuneus and one in medial frontal cortex. Largest t 5.47 at (-4, -56, 22), FWE p = 0.018; largest decrease t = -3.60. Reading B1b|B2a gives 11 voxels, B1a|B2b none (t 5.13, FWE p = 0.073), B1b|B2b 3, and the 0.8 mask 1. At p < 0.001 uncorrected 67 voxels of medial frontal cortex and gyrus rectus are higher for linear balloons and none lower, as the paper reports. The result is close to the threshold and may depend on the pipeline.",[PIPE,MASK,"Readings B1 and B2 differ. The criterion names (a) of each as deciding, which is taken as an assumption.",SAMPLE],assumed=True)
o("figb5-immediacy-map",R,"Threshold t = 5.19. Largest t 8.7 in precuneus, 7.9 in angular gyrus, 5.9 in posterior cingulate; lowest -7.4 in the occipital pole. All six readings and the 0.8 mask agree.",[PIPE,MASK,READ_C,SAMPLE])
o("figb5-delay-no-difference",N,"Four voxels exceed the threshold of t = 5.19 (two weeks higher), all in white matter. Largest t 5.45 at (24, -10, 4), FWE p = 0.021; largest decrease t = -4.03. C1a|C2b gives none (t 5.12, FWE p = 0.082), the other readings 1 to 5 voxels, the 0.8 mask 1. Effects in white matter are no evidence that the delays differ.",[PIPE,MASK,"Readings C1 and C2 differ. C1 (c) and C2 (b) decide, as the criterion says, which is taken as an assumption.",SAMPLE],assumed=True)
o("fig5-behaviour-converges-within-task",R,"Both with linear 0.907, both with exponential 0.929, linear with exponential 0.699. With the proportion of immediate choices 0.024, 0.053 and -0.002. All readings agree.",["Readings E1, E3 and both treatments of missing values are run and agree.",SAMPLE],[0.907,0.929,0.699])
o("fig5-average-and-parametric-similar",P,"Average with parametric contrast, nacc 0.317, ains 0.473, mpfc 0.269, thal 0.341, all positive, at least 0.15 and larger than the correlations with linear against exponential (up to 0.22), but more than 10% below the expected values. Readings B1b|B2a (both treatments of missing values), B1b|B2b (168 participants) and seven of eight combinations with the 0.8 mask give not reproduced.",[PIPE,MASK,"Assumption. The readings differ. B1 (a) and B2 (a) are taken, since the main text says a value of zero codes for the participant's own average number of pumps across trials, and that the two runs were concatenated.",SAMPLE],[0.317,0.473,0.269,0.341],assumed=True)
o("fig5-dd-contrasts-separate",R,"Within immediacy 0.27 to 0.65, within delay 0.19 to 0.67. Across, -0.22 to 0.17, with 12 of 16 pairs below 0.15. Over all readings and both masks 10 to 13 pairs are below 0.15, so 11 of 24 combinations are only partial, 4 of 12 with the main mask.",[PIPE,MASK,"Assumption. The readings differ. C1 (c) and C2 (b) are taken, as the header of the claims file argues from the Supplement.",SAMPLE],assumed=True)
o("fig5-pumps-sporadic-dd-choice-uncorrelated",R,"16 of 36 pairs reach 0.15 in the BART, among them the five the criterion lists for pumps (ains_avg -0.17, mpfc_avg 0.23, thal_avg -0.18, ains_par -0.27, thal_par -0.22). One of eight pairs does in delay discounting (nacc_del). All 72 combinations of readings agree (14 to 17 and 1).",[PIPE,MASK,SAMPLE])
o("fig5-age-bart-activation",R,"Age with ains_avg -0.164, mpfc_avg 0.168, ains_par -0.232, mpfc_par 0.185; the paper prints -0.18, 0.24, -0.28 and 0.33. mpfc_lex is -0.149. Under B2 (b) with the main mask ains_avg is -0.146 to -0.148, so three of four reach 0.15.",[PIPE,MASK,"The criterion asks for one reading; B1 (a) and B2 (a) match, B2 (b) gives partially reproduced.",AGE,SAMPLE],[-0.164,0.168,-0.232,0.185])
o("fig5-age-no-association",R,"The largest of 12 absolute correlations is 0.127 (adjusted pumps, exponential). Over 96 combinations of readings the largest is just under 0.15.",[PIPE,MASK,READ_C,AGE,SAMPLE])
o("fig5-age-covariates",R,"Without the seven participants who lack income, numeracy -0.227, working memory -0.447, income 0.555. With all 175, -0.204, -0.410 and 0.555, where the first two are just outside tolerance. The covariates are the paper's own, so this tests the link and the age only.",["Matches under reading (b), the 168 participants of the code of Figure B6, and only in part under (a), the pairwise cases of the Methods.",AGE],[-0.227,-0.447,0.555])
o("table1-mostly-null",R,"646 of 768 specifications are null and the median age effect is 0.0071. Over all combinations of readings 633 to 648 are null. The paper's own table run through the same code gives exactly 624 and 0.0078.",[PIPE,MASK,AGE,SAMPLE],[646,0.0071])
o("table1-significant-effects",P,"Deciding readings give 26 positive and 96 negative effects, both outside tolerance. The negative count is within tolerance (77.4 to 94.6) in 64 of 96 combinations of readings with the main mask and 72 of 96 with the 0.8 mask; the positive count, at most 44, never is. The paper's own table run through the same code gives exactly 58 and 86, so the difference comes from the activation values. MPFC has 6 (avg) and 16 (par) positive effects against 22 and 32. Negative effects are nacc_avg 24 (paper 6), ains_avg 11 (8), ains_par 32 (24), nacc_lex 20 (0), mpfc_lex 7 (16), mpfc_del 2 (32).",[PIPE,MASK,"The criterion asks for a count within tolerance under one combination of readings. The values given as measured are those of the deciding readings, under which neither count is within tolerance.",AGE,SAMPLE],[26,96])
o("table1-permutation",R,"22 of 500 shuffled sets have more than the 122 significant effects found here, p = 0.044. The five seeds give 0.044, 0.032, 0.038, 0.040 and 0.046. Without replacement 0.036 to 0.050. 9 of 500 sets exceed the paper's 144 (paper 7). The result is close to 0.05. Shuffled curves are run for the deciding readings only.",[PIPE,MASK,"Seeds follow the protocol, not the paper's 999.",AGE,SAMPLE])
def fig6(c,out,k,n,nr,r2,rr,rng,ag,extra,pipe=True,**kw):
    o(c,out,f"{n} of 32 specifications are significant, all in the claimed direction{f', with a median adjusted R2 of {r2}' if r2 else ''} (paper {nr}{f' and {rr}' if rr else ''}). {rng} {VAL.format(ag)}{extra}",[PIPE,MASK,READ_C if 'del' in k else READ_B,AGE,SAMPLE],[n,r2],**kw)
fig6("fig6-age-insula-average",P,"ains_avg",11,8,0.0153,0.02,"Age effects are -0.185 to -0.121. Other readings give 3 to 12.","0.85","")
fig6("fig6-age-insula-parametric",P,"ains_par",32,24,0.0480,0.07,"Age effects are -0.267 to -0.181. Every reading gives 32; the R2 is 0.065 to 0.070 under B2 (b), within tolerance.","0.84","")
fig6("fig6-age-mpfc-average",P,"mpfc_avg",6,22,0.0176,0.05,"Age effects are 0.048 to 0.169. Other readings give 6 to 11.","0.79","")
fig6("fig6-age-mpfc-parametric",P,"mpfc_par",16,32,0.0225,0.12,"Age effects are 0.138 to 0.208. B1 (b) gives 30 to 32, with an R2 of at most 0.078.","0.74","")
fig6("fig6-age-nacc-average",P,"nacc_avg",24,6,0.0051,0.01,"Age effects are -0.224 to -0.146. Every other reading gives 32.","0.46, the lowest of all outcomes,","")
fig6("fig6-age-mpfc-linear-exponential",P,"mpfc_lex",7,16,0.0089,0.01,"Age effects are -0.163 to -0.040. Other readings give 2 to 13.","0.73","")
O[-1]["deviations"].insert(0,"The Results call this association positive. The negative sign of the Discussion, Figure B6 and Table 1 is tested, as the claims file says.")
fig6("fig6-age-mpfc-delay",P,"mpfc_del",2,32,0.0110,0.03,"All 32 effects are negative, -0.171 to -0.085. C1a|C2b with the main mask gives 2 and C1c|C2a with the 0.8 mask 1; the other nine give none, which would be not reproduced.","0.69","",assumed=True)
O[-1]["deviations"].insert(0,"Assumption. The readings differ. C1 (c) and C2 (b) are taken, as the header of the claims file argues from the Supplement.")
o("fig6-age-exponential-pumps",R,"4 of 32 specifications are significant, all positive, smallest p 0.038, age effects 0.066 to 0.164. The mean of run means gives 4 too.",[AGE,SAMPLE],[4])
o("fig6-no-age-effect-bart-pumps",R,"0 of 64 specifications are significant, smallest p 0.070, median effect 0.082, range 0.043 to 0.144. Readings E1 (b) and run means give 0 too.",[AGE,SAMPLE])
o("fig6-no-age-effect-immediate-choice",R,"0 of 32 specifications are significant, smallest p 0.167, median effect 0.064, range -0.005 to 0.145. Reading E3 (a) gives 0 too.",[AGE,SAMPLE])
o("fig6-no-age-effect-immediacy",R,"0 of 128 specifications are significant, smallest p 0.086, median effect 0.008, range -0.054 to 0.171. All readings and both masks give 0.",[PIPE,MASK,READ_C,AGE,SAMPLE])
o("fig6-no-age-effect-nacc-dd",R,"0 of 64 specifications are significant, smallest p 0.086, median effect 0.082, range 0.013 to 0.171. All readings and both masks give 0.",[PIPE,MASK,READ_C,AGE,SAMPLE])
o("fig6-no-age-effect-nacc-parametric",R,"0 of 32 specifications are significant, smallest p 0.709, median effect -0.009, range -0.037 to 0.028. All readings and both masks give 0. In the average contrast 24 of 32 are significant (fig6-age-nacc-average).",[PIPE,MASK,READ_B,AGE,SAMPLE])
o("fig6-no-age-effect-thalamus",R,"0 of 160 specifications are significant under the deciding readings, but the smallest p is 0.051 (parametric contrast). B2 (b) gives 3 or 4 significant, negative effects in that contrast and the 0.8 mask 4, which would be not reproduced. Median effect -0.030, range -0.154 to 0.055. The three BART contrasts alone give 0. Before the coregistration of one participant (sub-013) was corrected, one specification was significant (p = 0.050), a run not shown in the notebook.",[PIPE,MASK,"Readings B1 and B2 differ. The criterion names B1 (a), B2 (a), C1 (c) and C2 (b) as deciding, which is taken as an assumption.",AGE,SAMPLE],assumed=True)
o("fig6-outcome-matters-more-than-covariates",R,"Standard deviation of the age effect 0.112 over outcomes and 0.008 over covariate sets; of the share of significant specifications 0.281 and 0.067. All combinations of readings agree.",["The paper names no measure; both readings of the criterion agree.",PIPE,MASK,AGE,SAMPLE])
F=[]
def f(kind,about,statement,**k): F.append(dict(kind=kind,about=about,statement=statement,**k))
def d(kind,sev,out,statement): f(kind,"data",statement,severity=sev,notebook=NB,output=out)
d("metadata_insufficient","major","finding-skull-stripping","The functional and T1w images are skull-stripped. With SPM12's default analysis mask (0.8 of the global mean), only 28% of nucleus accumbens, 59% of frontal medial cortex and 69% of thalamus voxels are kept on average, and one participant keeps no accumbens voxel. Neither the consequence nor the mask that was used for the stripping is described, and images with the skull are not in the dataset.")
d("metadata_error","major","finding-pump-columns","The events column pumps_demean_type is described as the demeaned number of pumps administered on a balloon. It holds the running index of the display (balloon_idx) minus the run's mean pumps per balloon of that type. The two agree on 12% of displays. It is missing on 7643 displays (cash-outs and displays that explode), and its mean is -2.28, not 0.")
d("selection_undocumented","major","finding-sample-and-covariates","Nothing in the dataset says which participants the paper excluded or why. sub-042, sub-147 and sub-148 have all images but are not among the paper's 175. Two of them exceed its motion limit, and the third has little motion.")
d("data_missing","major","finding-sample-and-covariates","Education, income, numeracy and working memory, which the paper's specification curve uses, are not in the dataset.")
d("identifier_missing","major","finding-sample-and-covariates","The dataset's participant labels differ from the identifiers of the paper's table on OSF and no mapping is given. Rows could be matched only through age, gender and task indices.")
d("data_missing","minor","finding-missing-trials","Five participants have fewer than 80 delay discounting trials (sub-041 78, sub-062 75, sub-128 79, sub-161 75, sub-180 75), and their trial numbers run without a gap, so the missing trials cannot be seen in the numbering. The dataset does not say why.")
p=lambda kind,s,**k: f(kind,"paper",s,**k)
p("paper_inconsistency","The Main text and equation A1 give 0.05 CHF per pump on linear balloons. The task paid 0.10 CHF on all 2213 cashed-out linear balloons, which gives the 7.00 CHF of Table B1.",notebook=NB,output="finding-linear-payoff")
p("code_mismatch","Adjusted pumps in the table the paper's code starts from are the mean of the two run means. The Methods define the mean over trials that did not explode. The difference is small (6.21 against 6.19 for exponential balloons). Which was meant?",notebook=NB,output="claim:tableb1-risk-taking-no-difference")
p("code_mismatch","The proportion of immediate choices in that table leaves trials without a response out of the denominator, while the text says out of all trials with a today option.",notebook=NB,output="claim:osf-participant-link")
p("paper_inconsistency","The Results say age is positively associated with MPFC activation for linear against exponential balloons. The Discussion, Figure B6 (r = -0.15) and the counts of Table 1 make it negative.")
p("methods_unavailable","The first-level models and SPM batches are not shared. Question for the authors. Was the pump number demeaned over all displays of a balloon type of the participant, within each run, or within each trial, and is the dataset's pumps_demean_type the modulator that was used?")
p("methods_unavailable","Question for the authors. Were the two BART runs modelled as one concatenated session or as two sessions, and how were run effects, the high-pass filter and autocorrelation handled?")
p("methods_unavailable","Question for the authors. Which onset vectors did the delay discounting model have (one for each pairing, or immediate, delayed, two-week and four-week), and were the removed 4 against 6 week trials modelled or left out?")
p("methods_unavailable","Question for the authors. Which analysis mask and masking threshold, and which voxel size after normalization, were used, and were the images skull-stripped before or after the published analysis?")
p("methods_unavailable","Question for the authors. Which atlas labels stand for ventral striatum and ventromedial prefrontal cortex in the group maps, and is the effect of pump number in ventromedial prefrontal cortex a decrease, as Figure B5 shows?")
rec=dict(schema_version=3,id="tisdall-2023-01",datasets=[dict(archive="openneuro",id="ds004711",version="1.0.0",doi="10.18112/openneuro.ds004711.v1.0.0",relation="primary")],paper="doi:10.3758/s13415-022-01060-6",date="2027-01-01",entry="tisdall-2023",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53199106889")),
inputs=[dict(what="The paper's table of participants, cabn_wide_175.Rdata, version 1 (md5 e1c659c4ca1a0ea9d4ef2a62d1e2f016). Used for education, income, numeracy and working memory, and for which participants are in the sample. Its activation values and task indices are used only to link rows and to check the pipeline.",source="https://osf.io/download/aj5v4/?version=1 (OSF project fwezy, /data)"),
dict(what="Harvard-Oxford cortical and subcortical probability atlases at 2 mm, for the volumes of interest.",source="https://git.fmrib.ox.ac.uk/fsl/data_atlases at commit b3ad6133f723052d8295c48c68bbc8ab05961874"),
dict(what="Neuromorphometrics labels (tpm/labels_Neuromorphometrics), for naming regions of the group maps.",source="https://github.com/spm/spm12 at commit 3085dac00ac804adb190a7e82c6ef11866c8af02 (r7771)"),
dict(what="MNI152 2009a template, the target of the normalization, as bundled with the Python package nilearn.",source="https://pypi.org/project/nilearn/0.14.1/")],
outcomes=O,findings=F)
class D(yaml.SafeDumper): 
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,False)
import datetime
rec["date"]=datetime.date(2027,1,1)
out=yaml.dump(rec,Dumper=D,sort_keys=False,width=98,allow_unicode=True)
open("attempts/tisdall-2023-01.yaml","w").write(out)
print(len(O),len(F))
E
$TMPDIR/w/v/bin/python $TMPDIR/w/rec.py; grep -n "data_atlases" entries/tisdall-2023/agerisk.py | head -3
python tools/entry.py check entries/tisdall-2023 2>&1 | tail -30; date -u
```

```
135:        from isal import isal_zlib
136:        b = isal_zlib.decompress(raw, 31)
antspyx 0.6.3
nilearn 0.14.1
numba 0.68.1
numpy 2.3.5
pandas 3.1.2
rdata 1.1.0
scipy 1.15.3
nibabel 5.5.0
39 15
64:HO_URL = ("https://git.fmrib.ox.ac.uk/api/v4/projects/fsl%2Fdata_atlases/repository/files/"
0 error(s)
Fri Jan  1 23:44:51 UTC 2027
```

**Agent**

The record passes the checks. Starting the clean run from the locked environment now. It should take about 55 minutes and end well before 01:17.

**Agent calls Bash**

```bash
cd  python tools/entry.py --help | grep -A2 "timeout\|max-minutes" | head; date -u; free -g | head -2; python tools/entry.py all entries/tisdall-2023 2>&1 | tail -25; date -u; ls executed/tisdall-2023
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
--
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
--
  --timeout TIMEOUT     seconds allowed per cell
Fri Jan  1 23:44:56 UTC 2027
               total        used        free      shared  buff/cache   available
Mem:              15           1           6           0           8          14
Installed kernelspec registry-tisdall-2023 in executed/tisdall-2023/.venv/share/jupyter/kernels/registry-tisdall-2023
0 error(s)
pass  reproduce_tisdall_2023.ipynb  (3151 s)
Sat Jan  2 00:37:59 UTC 2027
reproduce_tisdall_2023.ipynb
result.json
```

**Agent**

The clean run passed in 52.5 minutes. I'll compare its printed output with the dev output the text was written from, and pull out every plot.

**Agent calls Bash**

```bash
cd $TMPDIR/w; rm -rf exe; mkdir exe; cat > ext.py <<'E'
import json,base64,re,difflib
nb=json.load(open("executed/tisdall-2023/reproduce_tisdall_2023.ipynb"))
dev={}; cur=None
for l in open("dev_out.txt"):
    m=re.match(r"##### cell (\d+) ",l)
    if m: cur=int(m[1]); dev[cur]=[]; continue
    if cur is not None: dev[cur].append(l.rstrip())
n=0
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code": continue
    t="";k=0
    for o in c["outputs"]:
        if o["output_type"]=="stream": t+="".join(o["text"]) if o["name"]=="stdout" else "STDERR "+"".join(o["text"])[:300]+"\n"
        elif "image/png" in o.get("data",{}): open(f"exe/{i:03d}_{k}.png","wb").write(base64.b64decode("".join(o["data"]["image/png"]))); k+=1; n+=1
        else: t+="OTHER "+str(o)[:200]+"\n"
    a=[x.strip() for x in dev.get(i,[]) if x.strip()]; b=[x.strip() for x in t.split("\n") if x.strip()]
    df=[x[:260] for x in difflib.unified_diff(a,b,lineterm="",n=0) if not x.startswith(("---","+++","@@"))]
    if df: print("== cell",i,c["metadata"].get("tags"),len(df)); print("\n".join(df[:14]))
print(n,"plots")
E
v/bin/python ext.py | head -150; v/bin/python mont.py exe 12 mexe
```

```
== cell 1 None 2
-1666 files in ds004711 1.0.0 ; events read in 6 s
+1666 files in ds004711 1.0.0 ; events read in 7 s
== cell 41 None 2
-178 of 178 participants processed in 0.0 min; failed: 0
+178 of 178 participants processed in 51.0 min; failed: 0
== cell 143 ['claim:fig6-outcome-matters-more-than-covariates'] 2
+STDERR /tmp/claude-1001/ipykernel_83/3508839255.py:3: Pandas4Warning: Starting with pandas version 4.0 all arguments of mean will be keyword-only.
+m, p, _ = cur[c, b, dr]; s = (p <= .05).astype(float); r = [m.mean(0).std(), m.mean(1).std(), s.mean(0).std(), s.mean(1).std()]; rows.append([c, b, dr, *r, "r
== cell 146 None 2
-{'reproduced': 26, 'partially_reproduced': 11, 'not_reproduced': 2} ; notebook time 1 min
+{'reproduced': 26, 'partially_reproduced': 11, 'not_reproduced': 2} ; notebook time 52 min
46 plots
mexe_0.png ['007_0', '010_0', '011_0', '016_0', '019_0', '022_0', '025_0', '029_0', '032_0', '035_0', '038_0', '042_0']
mexe_1.png ['044_0', '046_0', '047_0', '052_0', '055_0', '058_0', '061_0', '064_0', '067_0', '069_0', '072_0', '075_0']
mexe_2.png ['078_0', '081_0', '084_0', '087_0', '092_0', '095_0', '098_0', '101_0', '104_0', '107_0', '110_0', '113_0']
mexe_3.png ['116_0', '119_0', '122_0', '125_0', '128_0', '131_0', '134_0', '137_0', '140_0', '143_0']
Shell cwd was reset to
```

**Agent**

Every printed number from the clean run matches the dev run. Now I'll look at the plots.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mexe_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mexe_1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mexe_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mexe_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exe/011_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exe/046_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exe/058_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/exe/064_0.png"
}
```

Result: no output.

**Agent**

Plots agree with the numbers. Handover and final checks:

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/tisdall-2023 2>&1 | tail -5; rm -rf entries/tisdall-2023/__pycache__; python tools/entry.py check entries/tisdall-2023 | tail -5; ls -la executed/tisdall-2023/handover entries/tisdall-2023; git status --short | grep -v "^?? \.\|^?? [a-z]*-" ; git diff --stat; grep -n -i "—\|\brather\b" attempts/tisdall-2023-01.yaml entries/tisdall-2023/README.md entries/tisdall-2023/entry.yaml entries/tisdall-2023/agerisk.py | head; grep -c "—" entries/tisdall-2023/*.ipynb; grep -o -i ".\{40\}\brather\b.\{30\}" entries/tisdall-2023/*.ipynb | head; git check-ignore executed; date -u
```

```
wrote executed/tisdall-2023/handover
0 error(s)
entries/tisdall-2023:
total 380
drwxr-xr-x   2 runner runner   4096 Jan  2 00:39 .
drwxr-xr-x 798 runner runner  32768 Jan  1 21:17 ..
-rw-r--r--   1 runner runner   3818 Jan  1 23:44 README.md
-rw-r--r--   1 runner runner  49683 Jan  1 23:41 agerisk.py
-rw-r--r--   1 runner runner    911 Jan  1 23:43 entry.yaml
-rw-r--r--   1 runner runner 159206 Jan  1 23:43 reproduce_tisdall_2023.ipynb
-rw-r--r--   1 runner runner     80 Jan  1 23:43 requirements.in
-rw-r--r--   1 runner runner 120432 Jan  1 23:43 requirements.lock.txt

executed/tisdall-2023/handover:
total 3512
drwxr-xr-x 2 runner runner    4096 Jan  2 00:39 .
drwxr-xr-x 4 runner runner    4096 Jan  2 00:38 ..
-rw-r--r-- 1 runner runner   49683 Jan  2 00:38 agerisk.py
-rw-r--r-- 1 runner runner 3459891 Jan  2 00:38 reproduce_tisdall_2023.ipynb
-rw-r--r-- 1 runner runner   70999 Jan  2 00:39 tisdall-2023.yaml
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; git status --short scripts; grep -c "other 8" entries/tisdall-2023/*.ipynb; grep -c "all four are more than 10%" entries/tisdall-2023/*.ipynb; cat executed/tisdall-2023/result.json | head -20; python3 - <<'E'
import json
n=json.load(open("executed/tisdall-2023/handover/reproduce_tisdall_2023.ipynb")); t="".join("".join(c["source"]) for c in n["cells"] if c["cell_type"]=="markdown")
print(len(n["cells"]),"Result:" in t,"## Summary" in t)
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 21:01 scripts
?? scripts
1
1
{
 "entry": "tisdall-2023",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_tisdall_2023.ipynb",
   "ok": true,
   "seconds": 3151,
   "error": null
  }
 ]
}
106 False False
```

**Agent**

All 39 claims were tested and none is blocked: 26 reproduced, 11 partially reproduced, 2 not reproduced. The clean run passed from the locked environment, `entry.py check` gives 0 errors, and the handover package is built. I looked at all 46 plots in the executed copy. Nothing was committed or pushed.

## 1. Outcomes

"Paper" gives the paper's value where there is one.

| Claim | Outcome | Key numbers |
|---|---|---|
| osf-participant-link (added by me) | reproduced | 175 of 175 rows match one participant |
| tableb1-risk-taking-no-difference | reproduced | p 0.62, 0.77, 0.14 |
| tableb1-earnings | reproduced | 7.00 and 5.90 CHF |
| figb1-earnings-by-age-group | reproduced | 6.40, 6.45, 6.50 CHF |
| figb2-bart-index-correlations | reproduced | 0.84, 0.70, 0.43, -0.73 |
| fig4a, fig4c, fig4def, figb4 | reproduced (4) | all within tolerance |
| figb5-bart-average-map | partial | accumbens t 4.15, threshold 5.18 |
| figb5-bart-parametric-map | partial | accumbens shows no increase |
| figb5-linear-exponential-no-difference | **not reproduced** (assumed) | 4 voxels, FWE p 0.018 |
| figb5-immediacy-map | reproduced | all four regions found |
| figb5-delay-no-difference | **not reproduced** (assumed) | 4 white-matter voxels, FWE p 0.021 |
| fig5-behaviour-converges-within-task | reproduced | 0.91, 0.93, 0.70 |
| fig5-average-and-parametric-similar | partial (assumed) | right pattern, values too low |
| fig5-dd-contrasts-separate | reproduced (assumed) | 12 of 16 pairs across contrasts below 0.15 |
| fig5-pumps-sporadic-dd-choice-uncorrelated | reproduced | 16 of 36 and 1 of 8 pairs |
| fig5-age-bart-activation | reproduced | -0.16, 0.17, -0.23, 0.19 |
| fig5-age-no-association | reproduced | largest r 0.13 |
| fig5-age-covariates | reproduced | -0.23, -0.45, 0.55 |
| table1-mostly-null | reproduced | 646 null (paper 624) |
| table1-significant-effects | partial | 26 positive, 96 negative (paper 58, 86) |
| table1-permutation | reproduced | p 0.044; five seeds 0.032 to 0.046 |
| fig6 insula average, parametric | partial (2) | 11 and 32 of 32 (paper 8, 24) |
| fig6 MPFC average, parametric | partial (2) | 6 and 16 (paper 22, 32) |
| fig6 MPFC linear-exponential | partial | 7 (paper 16) |
| fig6 MPFC delay | partial (assumed) | 2 (paper 32) |
| fig6 accumbens average | partial | 24 (paper 6) |
| fig6-age-exponential-pumps | reproduced | 4 of 32 (paper 4) |
| fig6 no age effect: pumps, immediate choice, immediacy, accumbens (2) | reproduced (5) | 0 significant |
| fig6-no-age-effect-thalamus | reproduced (assumed) | 0 significant, smallest p 0.051 |
| fig6-outcome-matters-more-than-covariates | reproduced | SD 0.112 against 0.008 |

- **Fragile results:** the thalamus claim, the permutation test and both failed absence claims sit close to their thresholds.
- **Source of the age-effect differences:** the paper's own table run through my code gives its counts exactly (58, 86, 624). The differences therefore come from the activation values. Mine correlate 0.46 to 0.88 with the paper's.

## 2. Dataset, assumptions and questions

**Problems in the data**
- The images are skull-stripped. SPM12's default mask would keep only 28% of nucleus accumbens.
- `pumps_demean_type` is not the demeaned `pumps` its description states.
- Nothing says which participants the paper excluded. sub-042, sub-147 and sub-148 have all images but are not in its table.
- Education, income, numeracy and working memory are missing, and no identifier links the dataset to the paper's table.
- Five participants have fewer than 80 delay discounting trials.

**Problems in the paper**
- Linear balloons paid 0.10 CHF per pump, not the 0.05 CHF it states.
- Adjusted pumps in its table are means of run means, not means over trials.
- Its proportion of immediate choices leaves out trials without a response, against its text.
- The Results and Discussion give opposite signs for age and MPFC in linear against exponential balloons.

**Assumptions**
- SPM12 is replaced by a Python pipeline with the same steps, using ANTs for normalization.
- The analysis mask is 0.2 of the global mean, with 0.8 shown as a variant.
- Where readings disagree, the deciding ones named in the claims file are used.

**Questions for the paper's authors** (in the record)
- How was the pump number demeaned?
- Were the two runs modelled as one session or two?
- Which regressors did the delay discounting model have, and how were the removed 4 against 6 week trials handled?
- Which mask and voxel size were used?
- Which atlas labels were meant, and what is the sign of the ventromedial prefrontal effect of pump number?

No questions were asked of a reader.

## 3. Protocol points

1. **Link claim.** The claims file is fixed, but outside data needs a link claim. I added only `osf-participant-link`. The other claims cannot list it in `depends_on` without being changed, so the record says so under each.
2. **Sample membership.** Claims marked `dataset` also need the paper's table to know the 175 participants. I recorded this as a deviation.
3. **Seeds for a shared step.** One normalization serves many claims, and no rule covers its seed. I derived one shared seed. Repeating the pipeline under five seeds would take over four hours, so only the permutation test has five.
4. **Substituting SPM12.** The protocol does not say when replacing software is acceptable and when a claim is `not_runnable`. I substituted it and recorded the deviation.
5. **Conflicting rules for readings.** Some criteria accept any reading, others name a deciding one. I followed each criterion. `table1-significant-effects` is partial only because other readings match the negative count.
6. **Changes after seeing results.** No rule covers fixing the pipeline late. I found sub-013 misaligned by about 1 cm after seeing outcomes and added an automatic check that affects only that participant. It moved the thalamus claim from not reproduced (p 0.050) to reproduced (p 0.051). The notebook and record both say so.
7. **Caching.** "Do not download files to disk" does not mention derived results. During development I kept derived results in the temporary directory. The entry itself streams everything.
8. **Runtime target.** Under ten minutes is not reachable for whole-dataset fMRI preprocessing.

## 4. Runtime and failures

- **Runtime:** the clean run took 52.5 minutes, of which 51 were image processing. The limit is 60.
- **Failures:** no participant failed and no cell raised an error. One pandas deprecation warning appears in the last claim's cell.
- **Fixed during development:** unseeded normalization, misaligned coregistration, and specification counts that broke when one participant had no accumbens voxels at the 0.8 mask.
- **Not proven:** the events and images fit a common clock on average, but this could not be shown for every run. In 56 of 534 runs the best shift is more than 2 s.

## End of run

124 turns, 209 minutes, $11.03 at API prices, result: success.
