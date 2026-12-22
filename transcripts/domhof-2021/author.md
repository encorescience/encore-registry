# domhof-2021 · author · run 49492271147

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper
```

```
<persisted-output>
Output too large (73.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/b8o71lu7d.txt

Preview (first 2KB):
Tue Dec 15 07:59:29 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/b8o71lu7d.txt"
}
```

```
1	Tue Dec 15 07:59:29 UTC 2026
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
[... 1035 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025; cat claims/domhof-2021.yaml; cat papers/datasets/domhof-2021.yaml; cat docs/archives/ebrains.md
```

```
<persisted-output>
Output too large (50.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/bcr9fyiyw.txt

Preview (first 2KB):
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt

paper:
10.1162-netn_a_00202.supp-netn-05-798-s001.pdf
10.1162-netn_a_00202.supp-netn-05-798-s002.pdf
10.1162-netn_a_00202.supp-netn-05-798-s003.pdf
10.1162-netn_a_00202.txt
# Claims for Domhof, Jung, Eickhoff & Popovych (2021), "Parcellation-induced variation of empirical
# and simulated brain connectomes at group and subject levels", Network Neuroscience 5(3) 798-830,
# doi:10.1162/netn_a_00202, tested on EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; ls entries/fouke-2025; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/b4tyeymx5.txt

Preview (first 2KB):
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
[... 48 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/bcr9fyiyw.txt"
}
```

```
1	entries/fouke-2025:
2	README.md
3	entry.yaml
4	omr.py
5	reproduce_fouke_2025.ipynb
6	requirements.in
7	requirements.lock.txt
8	
9	paper:
10	10.1162-netn_a_00202.supp-netn-05-798-s001.pdf
11	10.1162-netn_a_00202.supp-netn-05-798-s002.pdf
12	10.1162-netn_a_00202.supp-netn-05-798-s003.pdf
13	10.1162-netn_a_00202.txt
14	# Claims for Domhof, Jung, Eickhoff & Popovych (2021), "Parcellation-induced variation of empirical
15	# and simulated brain connectomes at group and subject levels", Network Neuroscience 5(3) 798-830,
16	# doi:10.1162/netn_a_00202, tested on EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ.
17	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-15,
18	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
19	#
20	# Text read. The version of record, open access JATS from Europe PMC (PMC8567834), in
[... 764 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/b4tyeymx5.txt"
}
```

```
1	schema_version: 1
2	name: fouke-2025
3	type: reproduction
4	title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
5	description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
6	  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
7	  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
8	  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
9	  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
10	license: Apache-2.0
11	notebooks:
12	- path: reproduce_fouke_2025.ipynb
13	  title: Reproducing Fouke et al. (2025) from dandiset 001453
14	  runtime_minutes: 6
15	helpers:
16	- omr.py
17	related:
18	- id: dandi:001453/0.250518.1950
19	  relation: uses_data
20	- id: doi:10.1016/j.cub.2025.04.027
[... 665 more lines not kept]
```

**Agent**

Read the protocol, claims and format examples. Now surveying the two EBRAINS datasets.

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
t=json.load(open('targets/ebrains.json'))
items = t if isinstance(t,list) else t.get('targets', t.get('datasets', []))
for x in items:
    s=json.dumps(x)
    if '3PMM' in s.upper() or 'F9DP' in s.upper():
        d=dict(x); f=d.pop('files',None)
        print(json.dumps(d,indent=1)[:3000]); print('nfiles',len(f) if f else None)
        if f: print(f[:5])
EOF
```

```
{
 "id": "3pmm-fpw",
 "kg_id": "2a52e7c3-9aad-49db-bb71-4ed0208ae7cb",
 "name": "Parcellation-based structural and resting-state functional brain connectomes of a healthy cohort",
 "url": "https://search.kg.ebrains.eu/instances/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb",
 "doi": "10.25493/3PMM-FPW",
 "published_version": "v1.2",
 "latest": true,
 "versions": [
  "10.25493/3PMM-FPW"
 ],
 "released": "2025-02-11",
 "license": "Creative Commons Attribution 4.0 International",
 "description": "Nowadays, the connectivity patterns in brain networks are of special interest, as they may reflect the communication in the brain at the structural and functional levels. Their extraction, however, is a complex process that requires a deep knowledge of the magnetic resonance imaging (MRI) data processing methods. Furthermore, there is no consensus as to which parcellation of the brain is most suitable for a given analysis. Therefore, in this dataset 20 different state-of-the-art brain parcellations were used to reconstruct the region-based empirical structural connectivity (representing the anatomical axonal tracts) and functional connectivity (representing the temporal correlation between neuronal activity of brain regions) from diffusion-weighted (dwMRI) and resting-state functional magnetic resonance imaging (fMRI) data, respectively. The repository provides individual connectomes for 200 subjects from the Human Connectome Project. The data can be used by members of the neuroimaging community to investigate the structural and functional human connectomes, and to extend the investigation to the whole-brain models for further analyses of the brain structure and function.",
 "data_descriptor": "https://data-proxy.ebrains.eu/api/permalinks/8af6bf14-f26e-4898-a5ff-fc6809f67f67",
 "asset_count": 22,
 "size_gb": 2.4579,
 "data_standards": [
  "zip"
 ],
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; for k in 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb 164b7564-1730-4b51-9c98-308005b620dd; do curl -sL "https://data-proxy.ebrains.eu/api/v1/public/datasets/$k?limit=500" | python3 -c "import json,sys; d=json.load(sys.stdin); [print(o['name'],o.get('bytes')) for o in d['objects']]"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "import fsspec, zipfile, scipy, numpy, networkx; print('ok')" ; pip list 2>/dev/null | grep -i -E "pypdf|fsspec|aiohttp|requests|networkx|scipy|numpy|h5py|pdfminer" ; which pdftotext
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fsspec, zipfile, scipy, numpy, networkx; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q fsspec aiohttp requests numpy scipy networkx pandas matplotlib pypdf nbformat nbclient ipykernel 2>&1 | tail -2; python -c "import fsspec;print(fsspec.__version__)"
```

```
2026.9.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import fsspec, zipfile, io, time
from pypdf import PdfReader
B1="https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/"
B2="https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/"
for u in [B1+"data-descriptor_4ed0208ae7cb.pdf", B2+"v1.0/EBRAINS-DataDescriptor_AtlasBasedHCP-BOLD.pdf"]:
    with fsspec.open(u,"rb") as f: b=f.read()
    r=PdfReader(io.BytesIO(b)); print("=====",u); print("\n".join(p.extract_text() for p in r.pages))
EOF
```

```
Exit code 1
===== https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/data-descriptor_4ed0208ae7cb.pdf
 
 
Title: ‘Atlas based HCP connectomes’ | version: 1.2   
1 
 
DATA DESCRIPTOR 
 
TITLE 
Parcellation-based structural and resting-state functional brain connectomes of a healthy cohort (v1.2)  
AUTHORS  
Justin W. M. Domhof1,2, Kyesam Jung1,2, Simon B. Eickhoff1,2, Oleksandr V. Popovych1,2  
AFFILIATIONS 
1. Institute of Neuroscience and Medicine, Brain and Behaviour (INM-7), Research Centre Jülich, Jülich, 
Germany 
2. Institute for Systems Neuroscience, Medical Faculty, Heinrich Heine University Düsseldorf, Düsseldorf, 
Germany 
CORRESPONDING AUTHOR(S):  
Oleksandr Popovych: [removed: an e-mail address] 
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF' > desc.txt 2>&1; grep -n -i -E "zip|file|folder|txt|csv|npy|mat\b|format|subject|FC|session" desc.txt | head -120
import fsspec, io
from pypdf import PdfReader
B1="https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/"
B2="https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/"
for u in [B1+"data-descriptor_4ed0208ae7cb.pdf", B2+"EBRAINS-DataDescriptor_AtlasBasedHCP-BOLD.pdf"]:
    try:
        with fsspec.open(u,"rb") as f: b=f.read()
    except Exception as e: print("FAIL",u,e); continue
    r=PdfReader(io.BytesIO(b)); print("=====",u); print("\n".join(p.extract_text() for p in r.pages))
EOF
```

```
31:for 200 subjects from the Human Connectome Project. The data can be used by members of the 
68:connectivity (SC) and functional connectivity (FC) from the diffusion-weighted and functional magnetic 
79:(3) transformation of the atlas images to the subject’s native space, and finally (4) reconstruction of the 
85:segmentation, cortical (surface) reconstruction, volume-surface conversion and surface deformation on 
86:the T1-weighted images of the subjects. FreeSurfer functions were also used to perform head motion 
89:the T1-weighted images by the linear and nonlinear transformation functions of FSL. Afterwards, tissue 
105:transform the brain atlas images from the standard space to the subject’s native space. (4) Eventually, 
109:Derivation of the FC from fMRI data 
115:series were linearly detrended and z-scored. The FC matrix was subsequently reconstructed by taking 
117:provided 4 resting-state sessions for all subjects (2 phase encoding directions scanned on 2 days). 
118:Therefore, we calculated 4 different FC matrices corresponding to each of these sessions. In addition, 
119:we calculated the FC associated with the concatenated time series; this FC can be regarded as the 
120:average FC of the subject. 
124:The SC and FC of each subject were reconstructed on the basis of the 20 different brain atlases (or 
126:corresponding publications cited in Table 1. The links for download are collected in the files “Link.txt” 
134:information, comprising the other brain atlases shown in Table 1. Note, however, that the Julich-Brain 
179:procedure. We also provided a summary of the processing steps in the form of a markdown file for each 
186:assured by the Human Connectome Project. No ground truth exists for the SC and the FC. This is 
187:especially applicable to the FC derived from the resting-state fMRI data, where no references can be 
207:and FC of 200 subjects for 20 different parcellations. The data are included as text files and hence can be 
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 105,140p desc.txt; sed -n 236,262p desc.txt; sed -n 452,480p desc.txt; sed -n 535,560p desc.txt
```

```
transform the brain atlas images from the standard space to the subject’s native space. (4) Eventually, 
the MRtrix3 function tck2connectome was used to derive the number of streamlines and their average 
length for all pairs of parcels included in a particular parcellation. 
 
Derivation of the FC from fMRI data 
 
Blood oxygen level dependent (BOLD) signals were extracted from the ICA-FIX denoised resting-state 
fMRI data as provided by the Human Connectome Project (Griffanti et al., 2014). Here, the mean BOLD 
intensity averaged across all voxels in each parcel included in the considered parcellation scheme was 
calculated per brain volume. The result comprised one signal time series per parcel. Individual time 
series were linearly detrended and z-scored. The FC matrix was subsequently reconstructed by taking 
the Pearson correlation coefficients across the time series for all pairs of parcels. The original data 
provided 4 resting-state sessions for all subjects (2 phase encoding directions scanned on 2 days). 
Therefore, we calculated 4 different FC matrices corresponding to each of these sessions. In addition, 
we calculated the FC associated with the concatenated time series; this FC can be regarded as the 
average FC of the subject. 
 
Brain parcellations 
 
The SC and FC of each subject were reconstructed on the basis of the 20 different brain atlases (or 
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import fsspec, zipfile, time
B1="https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/"
B2="https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/"
for u in [B1+"031-MIST.zip", B2+"031-MIST.zip"]:
    t=time.time()
    f=fsspec.open(u,"rb",block_size=2**20).open()
    z=zipfile.ZipFile(f)
    n=z.namelist(); print(u, len(n), time.time()-t)
    for x in n[:12]: print(" ",x, z.getinfo(x).file_size)
    print(" ...", n[-3:])
    import collections
    print(collections.Counter(x.split('/')[-1] for x in n if not x.endswith('/')).most_common(12))
    print(z.read([x for x in n if x.endswith('Link.txt')][0])[:500])
EOF
```

```
https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/031-MIST.zip 1807 2.747978925704956
  031-MIST/ 0
  031-MIST/0ImageProcessing/ 0
  031-MIST/0ImageProcessing/Link.txt 122
  031-MIST/0ImageProcessing/Modifications.md 1671
  031-MIST/0ImageProcessing/Modifications.sh 3841
  031-MIST/1StructuralConnectivity/ 0
  031-MIST/1StructuralConnectivity/000/ 0
  031-MIST/1StructuralConnectivity/000/Counts.csv 4425
  031-MIST/1StructuralConnectivity/000/Lengths.csv 16051
  031-MIST/1StructuralConnectivity/001/ 0
  031-MIST/1StructuralConnectivity/001/Counts.csv 4424
  031-MIST/1StructuralConnectivity/001/Lengths.csv 16083
 ... ['031-MIST/2FunctionalConnectivity/199/EmpCorrFC_REST1-RL.csv', '031-MIST/2FunctionalConnectivity/199/EmpCorrFC_REST2-LR.csv', '031-MIST/2FunctionalConnectivity/199/EmpCorrFC_REST2-RL.csv']
[('Counts.csv', 200), ('Lengths.csv', 200), ('EmpCorrFC_concatenated.csv', 200), ('EmpCorrFC_REST1-LR.csv', 200), ('EmpCorrFC_REST1-RL.csv', 200), ('EmpCorrFC_REST2-LR.csv', 200), ('EmpCorrFC_REST2-RL.csv', 200), ('Link.txt', 1), ('Modifications.md', 1), ('Modifications.sh', 1)]
b'Link to atlas images: https://figshare.com/articles/MIST_A_multi-resolution_parcellation_of_functional_networks/5633638/1\n'
https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/031-MIST.zip 1004 1.965651273727417
  031-MIST/ 0
  031-MIST/072/ 0
  031-MIST/072/rfMRI_REST2_RL_BOLD.tsv 480702
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && date -u && python - <<'EOF'
import fsspec, time
B2="https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/"
t=time.time()
with fsspec.open(B2+"070-DesikanKilliany.zip","rb",block_size=2**24) as f:
    n=0
    while n<300e6:
        b=f.read(2**24); 
        if not b: break
        n+=len(b)
print(n/1e6,"MB",time.time()-t,"s")
EOF
curl -sI https://jugit.fz-juelich.de/inm7/public/parcellation-modelling | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://jugit.fz-juelich.de/inm7/public/parcellation-modelling.git pm && cd pm && git checkout -q 92db808 && git log -1 --format='%H %ad' && find . -name "*.py" | head -50 && wc -l 1GeneralCode/*.py 3AnalysisVisualization/*.py 2>/dev/null | tail -20
```

```
92db8083424c98bec852166ef8d1f56cd36c2e4e Fri Jun 25 07:13:41 2021 +0000
./3AnalysisVisualization/DatasetBuilders.py
./3AnalysisVisualization/FigureCode.py
./3AnalysisVisualization/GraphTheoryMetrics.py
./3AnalysisVisualization/DataSheetAtlas.py
./3AnalysisVisualization/LouvainFunctions.py
./3AnalysisVisualization/AtlasResultsDefinition.py
./3AnalysisVisualization/IllustrationGammaParameters.py
./1GeneralCode/2DetermineBOLD/DetermineOscillationFrequencies.py
./1GeneralCode/4AnalysisScripts/ExtractMaxSimFCs.py
./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphAnalysis.py
./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py
./1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/LouvainFunctions.py
./1GeneralCode/4AnalysisScripts/ExtractMaxima.py
./1GeneralCode/3ModelSimulation/ElectricalModel-CouplingDelay.py
./1GeneralCode/3ModelSimulation/PhaseOscillator.py
./1GeneralCode/3ModelSimulation/SupportLibraries/simulationlibs.py
./1GeneralCode/3ModelSimulation/SupportLibraries/setup.py
./1GeneralCode/3ModelSimulation/SupportLibraries/analysislibs.py
   630 3AnalysisVisualization/AtlasResultsDefinition.py
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm/1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis && cat GraphAnalysis.py GraphTheoryMetrics.py LouvainFunctions.py
```

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/toolu_016Cyrnr3Aw3kNxxMN6dzqfh.txt

Preview (first 2KB):
#!/bin/python3

#%% Import modules


from GraphTheoryMetrics import graph_analyse_all
import argparse
import numpy as np
import os
import sys


#%% Set up the argument parser and load in the data


# Initialise the parser
[... 56 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/toolu_016Cyrnr3Aw3kNxxMN6dzqfh.txt",
 "offset": 60
}
```

```
60	        "/Phase-MaxSimCorrFC_REST1-LR.csv",
61	        "/Phase-MaxSimCorrFC_REST1-RL.csv",
62	        "/Phase-MaxSimCorrFC_REST2-LR.csv",
63	        "/Phase-MaxSimCorrFC_REST2-RL.csv",
64	    ]
65	    EFC_files = [
66	        "/Electrical-MaxSimCorrFC_REST1-LR.csv",
67	        "/Electrical-MaxSimCorrFC_REST1-RL.csv",
68	        "/Electrical-MaxSimCorrFC_REST2-LR.csv",
69	        "/Electrical-MaxSimCorrFC_REST2-RL.csv",
70	    ]
71	    BOLDFC_files = [
72	        "/BOLD-MaxSimCorrFC_REST1-LR.csv",
73	        "/BOLD-MaxSimCorrFC_REST1-RL.csv",
74	        "/BOLD-MaxSimCorrFC_REST2-LR.csv",
75	        "/BOLD-MaxSimCorrFC_REST2-RL.csv",
76	    ]
77	else:
78	    raise ValueError('Unkown file for the dataset to consider (could be "HCP")')
79	
[... 871 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm/3AnalysisVisualization && cat DatasetBuilders.py && grep -n "def " FigureCode.py AtlasResultsDefinition.py DataSheetAtlas.py
```

```
""" Load modules """


from brain_modelling.analysislibs import determine_similarity
import numpy as np


#%% Define the function that builds the dataset of the graph theory metrics used for the manuscript


def build_paper_dataset(atlases):
    """
    Function that collects the data and returns a dataset (predictor and outcome
    variable arrays) corresponding to the graph theoretical measures.

    Required input:
    - atlases (a list with AtlasResults variables)

    Output:
    - X (the predictor array)
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm && sed -n 1846,1970p 3AnalysisVisualization/FigureCode.py; grep -n "def determine_similarity" -A40 1GeneralCode/3ModelSimulation/SupportLibraries/analysislibs.py
```

```
def maxima_measure_correlations(atlases, regress_granularities=False):
    """
    Function that plots the similarities between measures in terms of their correlation.

    Input:
    - atlases (list with AtlasResults variables)
    
    Optional input:
    - regress_granularities (boolean determining whether the effect of granularity should be regressed out)

    Output:
    - fig (figure handle of data figure)
    - ax (axes handle of data figure)
    """

    # Prepare the data

    # Set standard font parameters
    rcParams["font.size"] = 8
    rcParams["font.family"] = "Arial"
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm/3AnalysisVisualization && sed -n 157,260p FigureCode.py; sed -n 517,600p FigureCode.py
```

```
def between_atlas_correlations(
    atlases, regress_granularities=False, sign_inverse=False
):
    """
    Function that plots the regressions between the data variables and maxima across
    atlases using the mean.
    
    Input:
    - atlases (list with AtlasResults variables)

    Optional input:
    - regress_granularities (boolean determining whether the effect of granularity should be regressed out)
    - sign_inverse (boolean determining whether to inverse the sign of the scores and
      loadings; defaults to False)

    Output:
    - fig (figure handle of data figure)
    - axs (axes handle of data figure)
    """

[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm/3AnalysisVisualization && grep -n "norm\|gamma\|kstest\|> 0\|!= 0\|concat\|for \|mean(" DataSheetAtlas.py | head -60; sed -n 1270,1330p FigureCode.py
```

```
7:    degree_gamma_fit,
51:print("\nGenerating plot for atlas {:s}".format(atlas))
66:for s, subject in enumerate(subjects):
90:    for f, fc_name in enumerate(fc_names):
127:_, _, _, degree_sc, _ = degree_gamma_fit(sc_example)
128:_, _, _, degree_fc, _ = degree_gamma_fit(np.arctanh(fc_example * (fc_example > 0)))
158:# Determine the fits of the degrees of the SC with the gamma and normal distributions
159:sc_gamma = stats.gamma.fit(scs[scs>0] / 1000, floc=0)
160:sc_norm = stats.norm.fit(scs[scs>0] / 1000)
161:sc_gamma_diff = stats.kstest(scs[scs>0] / 1000, "gamma", sc_gamma)[0]
162:sc_norm_diff = stats.kstest(scs[scs>0] / 1000, "norm", sc_norm)[0]
164:# Determine the fits of the closeness centralities of the PL with the gamma and normal distributions
165:cc_gamma = stats.gamma.fit(ccs[ccs>0], floc=0)
166:cc_norm = stats.norm.fit(ccs[ccs>0])
167:cc_gamma_diff = stats.kstest(ccs[ccs>0], "gamma", cc_gamma)[0]
168:cc_norm_diff = stats.kstest(ccs[ccs>0], "norm", cc_norm)[0]
170:# Determine the fits of the degrees of the FC with the gamma and normal distributions
171:fc_gamma = stats.gamma.fit(fcs[fcs>0], floc=0)
172:fc_norm = stats.norm.fit(fcs[fcs>0])
173:fc_gamma_diff = stats.kstest(fcs[fcs>0], "gamma", fc_gamma)[0]
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm/3AnalysisVisualization && sed -n 40,157p DataSheetAtlas.py
```

```
# Set the empirical FC names and the number of FCs
fc_names = [
    "EmpCorrFC_REST1-LR.csv",
    "EmpCorrFC_REST1-RL.csv",
    "EmpCorrFC_REST2-LR.csv",
    "EmpCorrFC_REST2-RL.csv",
]
n_fc = 4

# Print feedback
start = time.time()
print("\nGenerating plot for atlas {:s}".format(atlas))

# Get the number of parcels from the name
n = int(atlas.split("-")[0])

# Initialise the matrix with the individual connectivity elements
sc = np.empty((len(subjects), int(n * (n - 1) / 2)))
pl = np.empty((len(subjects), int(n * (n - 1) / 2)))
fc = np.empty((len(subjects) * n_fc, int(n * (n - 1) / 2)))
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; grep -n -i "Pearson\|z-scor\|detrend\|global signal\|median\|subject list\|SubjectID\|81EV\|data availability\|EBRAINS\|unrelated" paper/10.1162-netn_a_00202.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 38,80p paper/10.1162-netn_a_00202.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/pm/1GeneralCode/3ModelSimulation && grep -n -i "dt\b\|dt =\|t_sim\|duration\|time_step\|transient\|np.linspace\|np.arange\|delay\|coupling" PhaseOscillator.py | head -40; grep -n -i "Table 2" -A3 paper/10.1162-netn_a_00202.txt | head -30; grep -n -i "integrat\|time step\|simulat.*min\|seconds\|duration" paper/10.1162-netn_a_00202.txt | cut -c1-400 | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/pm/1GeneralCode/3ModelSimulation && sed -n 30,60p PhaseOscillator.py; grep -n "time_step\|time_simulated\|time_start\|coupling_n\|delay_n\|= 0\.\|= [0-9]" ElectricalModel-CouplingDelay.py | head -30; ls SupportLibraries
```

```
path_freqs = (
    "/p/scratch/cjinm71/Domhof/ATLAS/2EmpiricalBOLD/DATASET/SUBJECT/PeakFreqs.csv"
)

# Main path to the records (phase traces) and the final results
path_simu_records = "/p/scratch/cjinm71/Domhof/ATLAS/3SimulatedBOLD/DATASET/SUBJECT/"
path_emp_records = "/p/scratch/cjinm71/Domhof/ATLAS/2EmpiricalBOLD/DATASET/SUBJECT/"
path_results = "/p/scratch/cjinm71/Domhof/ATLAS/4AnalysisResults/DATASET/SUBJECT/"

# Number of oscillators and time specifications
n_osc = NUM_OSC
time_simulated = 4200.0  # seconds
time_step = 0.06  # seconds
time_start_saving = 600.0  # seconds
rate_dsampling = 48
write_records = False

# Specifications of coupling strengths
coupling_i = 0.000
coupling_f = 0.945
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import fsspec, zipfile, time, io, numpy as np, pandas as pd
B1="https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/"
B2="https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/"
t=time.time()
with fsspec.open(B1+"100-Schaefer17Networks.zip","rb") as f: b=f.read()
print("read",len(b)/1e6,time.time()-t)
z=zipfile.ZipFile(io.BytesIO(b))
t=time.time()
raw=z.read("100-Schaefer17Networks/1StructuralConnectivity/000/Counts.csv").decode()
print(raw[:300])
fc=z.read("100-Schaefer17Networks/2FunctionalConnectivity/000/EmpCorrFC_REST1-LR.csv").decode()
print(fc[:300])
A=np.loadtxt(io.StringIO(raw)); print(A.shape, A.dtype, A[:3,:5], np.allclose(A,A.T), np.diag(A)[:5])
F=np.loadtxt(io.StringIO(fc)); print(F.shape, np.diag(F)[:3], np.allclose(F,F.T))
L=np.loadtxt(io.StringIO(z.read("100-Schaefer17Networks/1StructuralConnectivity/000/Lengths.csv").decode())); print(L[:3,:5], np.diag(L)[:3])
t=time.time()
with fsspec.open(B2+"100-Schaefer17Networks.zip","rb") as f:
    z2=zipfile.ZipFile(f)
    r=z2.read("100-Schaefer17Networks/000/rfMRI_REST1_LR_BOLD.tsv").decode()
print("bold",time.time()-t); print(r[:300])
X=pd.read_csv(io.StringIO(r),sep=r"\s+",header=None).values; print(X.shape)
from scipy.signal import detrend
Y=detrend(X,axis=0); Y=(Y-Y.mean(0))/Y.std(0)
C=np.corrcoef(Y.T); print("maxdiff",np.abs(C-F).max())
C2=np.corrcoef(X.T); print("maxdiff raw",np.abs(C2-F).max())
EOF
```

```
read 59.6794 3.8410727977752686
34836 18202 22687 3941 12621 5593 560 41 13 410 26 12 11 23043 898 470 5 3 42 38 15 2184 34 3 7 7 13 543 3280 2805 23 31 26 277 210 21 36 34 194 49 2857 151 428 77 32 462 152 125 2560 7 71 259 106 170 149 289 0 0 2 11 23 3 0 0 301 19 398 6 38 7 14 62 3 10 16 0 5 7 98 12 1 6 98 26 0 5 34 538 14 2 425
 0.00000000   0.78306736   0.86610657   0.89539172   0.74990373   0.76938116   0.81369013   0.65984877   0.62192775   0.54842566   0.47072036   0.43924180   0.64077581   0.83373565   0.84812124   0.84035783   0.54340882   0.57389333   0.54616620   0.46675852   0.37462335   0.57190489   0.26418865   
(100, 100) float64 [[34836. 18202. 22687.  3941. 12621.]
 [18202. 54438.  3309. 25272.   212.]
 [22687.  3309. 24694.  8818.  6759.]] True [34836. 54438. 24694. 57037. 16251.]
(100, 100) [0. 0. 0.] True
[[16.86778742 21.22247614 21.06553316 45.90151645 24.05673789]
 [21.22247614 10.63471117 21.48264463 17.79294292 50.88049831]
 [21.06553316 21.48264463  9.97135459 23.48773822 14.66369547]] [16.86778742 10.63471117  9.97135459]
bold 2.712596893310547
8891.896575  6602.083773  7666.693341  8134.570239  10493.44703  10700.90621  9305.295773  7792.887351  10084.57731  10235.42213  12275.1962  11282.02723  9328.39543  8938.718254  8504.01253  8929.245072  9176.025183  10098.805  7671.621052  10370.22025  8537.84254  13940.09064  13662.97699  11983.0
(1200, 100)
maxdiff 1.0
maxdiff raw 1.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import fsspec, zipfile, time, io, numpy as np, pandas as pd
from scipy.signal import detrend
B1="https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/"
B2="https://data-proxy.ebrains.eu/api/v1/public/datasets/164b7564-1730-4b51-9c98-308005b620dd/"
a="031-MIST"
z=zipfile.ZipFile(fsspec.open(B1+a+".zip","rb").open())
z2=zipfile.ZipFile(fsspec.open(B2+a+".zip","rb").open())
iu=np.triu_indices(31,1)
for s in ["000","001","150"]:
  for ses in ["REST1-LR","REST2-RL"]:
    F=np.loadtxt(io.BytesIO(z.read(f"{a}/2FunctionalConnectivity/{s}/EmpCorrFC_{ses}.csv")))
    X=np.loadtxt(io.BytesIO(z2.read(f"{a}/{s}/rfMRI_{ses.replace('-','_')}_BOLD.tsv")))
    C=np.corrcoef(detrend(X,axis=0).T)
    print(s,ses,X.shape,np.abs(C-F)[iu].max(), np.corrcoef(C[iu],F[iu])[0,1])
  Fc=np.loadtxt(io.BytesIO(z.read(f"{a}/2FunctionalConnectivity/{s}/EmpCorrFC_concatenated.csv")))
  Xs=[]
  for ses in ["REST1_LR","REST1_RL","REST2_LR","REST2_RL"]:
    X=np.loadtxt(io.BytesIO(z2.read(f"{a}/{s}/rfMRI_{ses}_BOLD.tsv"))); Y=detrend(X,axis=0); Xs.append((Y-Y.mean(0))/Y.std(0))
  C=np.corrcoef(np.vstack(Xs).T); print("concat",np.abs(C-Fc)[iu].max())
EOF
```

```
000 REST1-LR (1200, 31) 4.992618984900332e-09 1.0
000 REST2-RL (1200, 31) 4.995857144640681e-09 0.9999999999999999
concat 4.9880510832878144e-09
001 REST1-LR (1200, 31) 4.935266653682824e-09 1.0
001 REST2-RL (1200, 31) 4.996642584929878e-09 0.9999999999999994
concat 4.997746411161685e-09
150 REST1-LR (1200, 31) 4.9919248734653365e-09 0.9999999999999992
150 REST2-RL (1200, 31) 4.998773284192737e-09 0.9999999999999999
concat 4.9987207428880964e-09
Shell cwd was reset to
```

**Agent**

Deposited FC matches FC recomputed from the BOLD dataset to 5e-9, and subject folders are 000-199 with no HCP IDs. Now writing the helper module.

**Agent calls Write**

```json
{
 "file_path": "entries/domhof-2021/connectomes.py",
 "content": "\"\"\"Loading and graph measures for Domhof, Jung, Eickhoff & Popovych (2021), Network Neuroscience 5(3).\n\nData are streamed from the EBRAINS data proxy (docs/archives/ebrains.md) into memory:\n\n- EBRAINS:3PMM-FPW v1.2 (KG id 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), one zip per parcellation with\n  ``1StructuralConnectivity/<sbj>/Counts.csv``, ``Lengths.csv`` and\n  ``2FunctionalConnectivity/<sbj>/EmpCorrFC_<session>.csv``.\n- EBRAINS:F9DP-WCQ v1.0 (KG id 164b7564-1730-4b51-9c98-308005b620dd), one zip per parcellation with\n  ``<sbj>/rfMRI_<session>_BOLD.tsv`` (1200 x N).\n\nThe graph measures follow the paper's code, jugit.fz-juelich.de/inm7/public/parcellation-modelling\nat commit 92db808 (1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py and\nLouvainFunctions.py), as the claims file's opening comment cites them:\n\n- Diagonals of SC, PL and FC are set to 0 (GraphAnalysis.py).\n- Degree: row sum; SC raw counts, FC arctanh of the positive elements (degree_gamma_fit). Gamma\n  fitted with scipy.stats.gamma.fit(floc=0) on the nonzero degrees.\n- Closeness centrality of PL: 1 / mean weighted shortest path length, PL as edge length, gamma fit\n  as above (closeness_centrality_fit). Unreachable pairs are NaN and left out of the means, as in\n  the code. Characteristic path length = nanmean of the shortest paths, global efficiency =\n  nanmean of their inverses; for FC the edge length is 1 / arctanh(positive FC). The code uses\n  NetworkX Dijkstra; scipy.sparse.csgraph Dijkstra gives the same shortest paths (standard choice,\n  checked against NetworkX in the notebook).\n- Clustering: networkx.average_clustering with weights (Onnela form, weights over the largest\n  weight), written here in matrix form and checked against NetworkX in the notebook.\n- Modularity: the code's modified_louvain, a deterministic Louvain (nodes in index order, ties to\n  the lowest community label) maximizing the Rubinov & Sporns (2011) signed modularity, on the raw\n  SC counts and the raw signed FC. Written here with the change in modularity in its simplified\n  closed form (2 k_in / nu - 2 Sigma_tot k / nu^2, the code's expression after its Sigma_in terms\n  cancel); this can only differ from the code on exact floating point ties (standard choice).\n- rho_SC,FC: Pearson correlation of the upper triangles (k = 1) of SC counts and FC\n  (determine_similarity).\n\"\"\"\n\nimport io\nimport zipfile\n\nimport fsspec\nimport numpy as np\nfrom scipy import stats\nfrom scipy.sparse.csgraph import shortest_path\n\nPROXY = \"https://data-proxy.ebrains.eu/api/v1/public/datasets/\"\nKG_CONNECTOMES = \"2a52e7c3-9aad-49db-bb71-4ed0208ae7cb\"  # EBRAINS:3PMM-FPW v1.2\nKG_BOLD = \"164b7564-1730-4b51-9c98-308005b620dd\"  # EBRAINS:F9DP-WCQ v1.0\n\n# The 19 parcellations in the order of Table 1 (atlas index 1 to 19), as zip names in both datasets.\nATLASES = [\n    \"031-MIST\", \"056-MIST\", \"103-MIST\", \"167-MIST\",\n    \"038-CraddockSCorr2Level\", \"056-CraddockSCorr2Level\", \"108-CraddockSCorr2Level\",\n    \"160-CraddockSCorr2Level\",\n    \"079-Shen2013\", \"156-Shen2013\",\n    \"100-Schaefer17Networks\", \"200-Schaefer17Networks\",\n    \"048-HarvardOxfordMaxProbThr0\", \"096-HarvardOxfordMaxProbThr0\",\n    \"070-DesikanKilliany\", \"086-EconomoKoskinas\", \"092-AALV2\", \"150-Destrieux\", \"210-Brainnetome\",\n]\nSESSIONS = [\"REST1-LR\", \"REST1-RL\", \"REST2-LR\", \"REST2-RL\"]\n\n# The 14 per-subject measures of build_paper_dataset (DatasetBuilders.py), after 1/N.\nMEASURES = [\n    \"SC degree shape\", \"SC degree scale\", \"SC modularity\", \"SC clustering\",\n    \"PL closeness shape\", \"PL closeness scale\", \"PL efficiency\", \"PL char. path length\",\n    \"FC degree shape\", \"FC degree scale\", \"FC modularity\", \"FC clustering\", \"FC char. path length\",\n    \"rho SC,FC\",\n]\n\n\ndef file_url(kg_id, name):\n    return PROXY + kg_id + \"/\" + name\n\n\ndef list_files(kg_id):\n    \"\"\"The data proxy's listing of a dataset version (name and bytes of each object).\"\"\"\n    import json\n\n    with fsspec.open(PROXY + kg_id + \"?limit=500\", \"rb\") as f:\n        return [(o[\"name\"], o.get(\"bytes\")) for o in json.load(f)[\"objects\"]]\n\n\ndef read_zip(kg_id, atlas):\n    \"\"\"Read a whole zip into memory and return a ZipFile on the bytes.\"\"\"\n    with fsspec.open(file_url(kg_id, atlas + \".zip\"), \"rb\", block_size=2**24) as f:\n        data = f.read()\n    return zipfile.ZipFile(io.BytesIO(data))\n\n\ndef parse_matrix(raw):\n    \"\"\"A whitespace separated text matrix (square or T x N) as a float array.\"\"\"\n    lines = raw.split(b\"\\n\")\n    lines = [ln for ln in lines if ln.strip()]\n    ncol = len(lines[0].split())\n    vals = np.array(b\" \".join(lines).split(), dtype=float)\n    return vals.reshape(-1, ncol)\n\n\ndef subjects_in(z, prefix):\n    names = {n.split(\"/\")[2] for n in z.namelist() if n.startswith(prefix) and n.count(\"/\") >= 3}\n    return sorted(n for n in names if n)\n\n\ndef load_connectomes(z, atlas):\n    \"\"\"SC counts, PL and the four session FCs of every subject, as arrays (S, N, N) and (S, 4, N, N).\"\"\"\n    sbj = subjects_in(z, atlas + \"/1StructuralConnectivity/\")\n    sc = np.stack([parse_matrix(z.read(f\"{atlas}/1StructuralConnectivity/{s}/Counts.csv\")) for s in sbj])\n    pl = np.stack([parse_matrix(z.read(f\"{atlas}/1StructuralConnectivity/{s}/Lengths.csv\")) for s in sbj])\n    fc = np.stack([\n        np.stack([parse_matrix(z.read(f\"{atlas}/2FunctionalConnectivity/{s}/EmpCorrFC_{ses}.csv\"))\n                  for ses in SESSIONS])\n        for s in sbj\n    ])\n    return sbj, sc, pl, fc\n\n\ndef zero_diag(A):\n    A = np.array(A, dtype=float)\n    np.fill_diagonal(A, 0.0)\n    return A\n\n\n# ---------------------------------------------------------------- graph measures (paper's code)\n\n\ndef fc_weights(FC):\n    \"\"\"arctanh of the positive FC elements (the code's np.arctanh(np.abs(mat * (mat > 0)))).\"\"\"\n    return np.arctanh(np.abs(FC * (FC > 0)))\n\n\ndef gamma_fit(values):\n    \"\"\"Shape and scale of scipy's gamma fit with loc fixed at 0 (degree_gamma_fit).\"\"\"\n    k, _, theta = stats.gamma.fit(values, floc=0)\n    return k, theta\n\n\ndef degrees(A):\n    return A.sum(axis=-1)\n\n\ndef shortest_paths(L):\n    \"\"\"Weighted shortest path lengths with L as edge lengths; zero or infinite entries are no edge.\n    Returns an N x N array with NaN on the diagonal and for unreachable pairs.\"\"\"\n    W = np.where(np.isfinite(L), L, 0.0)\n    D = shortest_path(W, method=\"D\", directed=False)\n    D[~np.isfinite(D)] = np.nan\n    np.fill_diagonal(D, np.nan)\n    return D\n\n\ndef path_measures(L):\n    \"\"\"Closeness centralities (finite ones), characteristic path length and global efficiency.\"\"\"\n    D = shortest_paths(L)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        cc = 1.0 / np.nanmean(D, axis=1)\n    cc = cc[np.isfinite(cc)]\n    return cc, np.nanmean(D), np.nanmean(1.0 / D)\n\n\ndef clustering(A):\n    \"\"\"networkx.average_clustering(G, weight='weight') for a symmetric matrix with zero diagonal.\"\"\"\n    m = A.max()\n    if m <= 0:\n        return 0.0\n    W = np.cbrt(A / m)\n    tri = np.einsum(\"ij,jk,ki->i\", W, W, W)\n    d = (A != 0).sum(axis=1)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        c = np.where(d > 1, tri / (d * (d - 1.0)), 0.0)\n    return float(c.mean())\n\n\ndef _optimize_modularity(A):\n    \"\"\"One level of the code's optimize_modularity, starting from singletons. Returns Q and labels.\"\"\"\n    n = A.shape[0]\n    Ap = A * (A > 0)\n    An = -A * (A < 0)\n    nup, nun = Ap.sum(), An.sum()\n    wneg = nun / (nup + nun)\n    sp, sn = Ap.sum(axis=1), An.sum(axis=1)\n    coms = np.arange(n)\n    idx = np.arange(n)\n    while True:\n        old = coms.copy()\n        for i in range(n):\n            others = idx != i\n            c_o = coms[others]\n            present = np.unique(coms)\n            dq = np.zeros(n)\n            if nup > 0:\n                kin = np.bincount(c_o, weights=Ap[others, i], minlength=n)\n                tot = np.bincount(c_o, weights=sp[others], minlength=n)\n                dq += 2 * kin / nup - 2 * tot * sp[i] / nup**2\n            if nun > 0:\n                kin = np.bincount(c_o, weights=An[others, i], minlength=n)\n                tot = np.bincount(c_o, weights=sn[others], minlength=n)\n                dq -= (2 * kin / nun - 2 * tot * sn[i] / nun**2) * wneg\n            dqp = dq[present] - dq[coms[i]]\n            coms[i] = present[np.argmax(dqp)]\n        if (coms == old).all():\n            break\n    _, lab = np.unique(coms, return_inverse=True)\n    return lab\n\n\ndef signed_modularity(A, lab):\n    \"\"\"Rubinov & Sporns (2011) Q* (the code's Q_star_calc).\"\"\"\n    H = np.eye(lab.max() + 1)[lab]\n\n    def q(B):\n        nu = B.sum()\n        if nu == 0:\n            return 0.0, 0.0\n        s = B.sum(axis=1)\n        hs = H.T @ s\n        return (np.trace(H.T @ B @ H) - hs @ hs / nu) / nu, nu\n\n    qp, nup = q(A * (A > 0))\n    qn, nun = q(-A * (A < 0))\n    return qp - qn * nun / (nup + nun)\n\n\ndef modularity(A):\n    \"\"\"The code's modified_louvain: repeated optimize_modularity on the compressed matrix until the\n    partition no longer changes. Returns Q* and the node labels.\"\"\"\n    n = A.shape[0]\n    coms = np.arange(n)\n    while True:\n        C = coms.max() + 1\n        H = np.eye(C)[coms]\n        Ac = H.T @ A @ H\n        lab = _optimize_modularity(Ac)\n        new = lab[coms]\n        if (new == coms).all():\n            return signed_modularity(Ac, lab), coms\n        coms = new\n\n\ndef rho_sc_fc(sc, fc):\n    iu = np.triu_indices(sc.shape[0], k=1)\n    return np.corrcoef(sc[iu], fc[iu])[0, 1]\n\n\ndef subject_measures(sc, pl, fcs):\n    \"\"\"All measures of one subject: SC and PL measures, the four session FC measures, rho per\n    session, and the raw distributions (SC degrees, PL closeness, FC degrees) for the data sheet.\"\"\"\n    sc, pl = zero_diag(sc), zero_diag(pl)\n    out = {}\n    d = degrees(sc)\n    k, th = gamma_fit(d[d != 0])\n    out[\"SC degree shape\"], out[\"SC degree scale\"] = k, th\n    out[\"SC modularity\"] = modularity(sc)[0]\n    out[\"SC clustering\"] = clustering(sc)\n    cc, cpl, ge = path_measures(pl)\n    k, th = gamma_fit(cc)\n    out[\"PL closeness shape\"], out[\"PL closeness scale\"] = k, th\n    out[\"PL efficiency\"], out[\"PL char. path length\"] = ge, cpl\n    ses = {m: [] for m in MEASURES[8:]}\n    fc_deg = []\n    for FC in fcs:\n        FC = zero_diag(FC)\n        W = fc_weights(FC)\n        d = degrees(W)\n        fc_deg.append(d)\n        k, th = gamma_fit(d[d != 0])\n        ses[\"FC degree shape\"].append(k)\n        ses[\"FC degree scale\"].append(th)\n        ses[\"FC modularity\"].append(modularity(FC)[0])\n        ses[\"FC clustering\"].append(clustering(W))\n        with np.errstate(divide=\"ignore\"):\n            _, cpl_fc, _ = path_measures(1.0 / W)\n        ses[\"FC char. path length\"].append(cpl_fc)\n        ses[\"rho SC,FC\"].append(rho_sc_fc(sc, FC))\n    for m, v in ses.items():\n        out[m] = np.array(v)\n    out[\"_sc_degrees\"] = degrees(sc)\n    out[\"_pl_closeness\"] = cc\n    out[\"_fc_degrees\"] = np.concatenate(fc_deg)\n    return out\n\n\ndef _work(args):\n    return subject_measures(*args)\n\n\ndef atlas_measures(sc, pl, fc, workers=3):\n    \"\"\"Measures of every subject of one atlas, in parallel over subjects.\"\"\"\n    from concurrent.futures import ProcessPoolExecutor\n\n    jobs = [(sc[s], pl[s], fc[s]) for s in range(sc.shape[0])]\n    if workers > 1:\n        with ProcessPoolExecutor(workers) as ex:\n            res = list(ex.map(_work, jobs, chunksize=4))\n    else:\n        res = [_work(j) for j in jobs]\n    return res\n\n\n# ---------------------------------------------------------------- group level (paper's figure code)\n\n\ndef subject_session_matrix(res, n_parcels):\n    \"\"\"The 800 x 15 matrix of build_paper_dataset for one atlas: 1/N, the 8 SC and PL measures\n    repeated over the four sessions, the 5 FC measures and rho per session (subject-major).\"\"\"\n    rows = []\n    for r in res:\n        for j in range(4):\n            row = [1.0 / n_parcels] + [r[m] for m in MEASURES[:8]] + [r[m][j] for m in MEASURES[8:]]\n            rows.append(row)\n    return np.array(rows)\n\n\ndef bonferroni_r(n_vars=17, n_obs=19, alpha=0.05):\n    \"\"\"Correlation bound of maxima_measure_correlations: two-sided alpha Bonferroni corrected over\n    the n_vars (n_vars - 1) / 2 pairs, n_obs - 2 degrees of freedom.\"\"\"\n    n_tests = n_vars * (n_vars - 1) // 2\n    df = n_obs - 2\n    t = stats.t.ppf(alpha / 2 / n_tests, df)\n    return abs(t / np.sqrt(t**2 + df)), n_tests\n\n\ndef r2_line(x, y):\n    \"\"\"R2 of a least squares line, as the squared Pearson correlation.\"\"\"\n    return np.corrcoef(x, y)[0, 1] ** 2\n\n\ndef granularity_residuals(N, y):\n    \"\"\"y minus the least squares fit a/N + b (np.polyfit on 1/N, as regress_granularities).\"\"\"\n    c = np.polyfit(1.0 / N, y, 1)\n    return y - (c[0] / N + c[1])\n\n\ndef pca(X):\n    \"\"\"between_atlas_correlations: z-score columns with the population SD, SVD; returns the\n    fraction of variance per component, the scores (U S) and the loadings (rows of V^T).\"\"\"\n    Z = (X - X.mean(axis=0)) / X.std(axis=0)\n    U, s, Vt = np.linalg.svd(Z)\n    S = np.zeros(Z.shape)\n    np.fill_diagonal(S, s)\n    return s**2 / (s**2).sum(), U @ S, Vt\n"
}
```

```
File created successfully at: entries/domhof-2021/connectomes.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && cat > t1.py <<'EOF'
import sys, time, numpy as np
sys.path.insert(0,"entries/domhof-2021")
sys.path.insert(0,"pm/1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis")
import connectomes as C
import GraphTheoryMetrics as G
import networkx as nx
for atlas in ["031-MIST","070-DesikanKilliany"]:
    z=C.read_zip(C.KG_CONNECTOMES, atlas)
    t=time.time(); sbj,sc,pl,fc=C.load_connectomes(z,atlas); print(atlas,"load",time.time()-t, sc.shape, fc.shape)
    for s in [0,7]:
        A=C.zero_diag(sc[s]); P=C.zero_diag(pl[s]); F=C.zero_diag(fc[s,0]); W=C.fc_weights(F)
        t=time.time(); q1=C.modularity(A)[0]; q2=C.modularity(F)[0]; t1=time.time()-t
        t=time.time(); g1=G.modified_louvain(A.copy())[0]; g2=G.modified_louvain(F.copy())[0]; t2=time.time()-t
        print(" mod", q1,g1, q2,g2, "times",t1,t2)
        print(" clust", C.clustering(A), G.clustering_coefficient(A), C.clustering(W), G.clustering_coefficient(W))
        cc,cpl,ge=C.path_measures(P); r=G.closeness_centrality_fit(P.copy())
        print(" PL", C.gamma_fit(cc), r[1:3], cpl, G.characteristic_path_length(r[5],True), ge, G.global_efficiency_calc(r[5],True))
        with np.errstate(divide="ignore"):
            cc,cpl,ge=C.path_measures(1/W); r=G.closeness_centrality_fit(1/W)
        print(" FCpath", cpl, G.characteristic_path_length(r[5],True))
        print(" deg", C.gamma_fit(C.degrees(W)[C.degrees(W)!=0]), G.degree_gamma_fit(W)[1:3])
    t=time.time(); r=C.subject_measures(sc[0],pl[0],fc[0]); print("subject time",time.time()-t)
EOF
python t1.py
```

```
031-MIST load 0.2382056713104248 (200, 31, 31) (200, 4, 31, 31)
 mod 0.33995951873265995 0.3399595187326599 0.0386460591726897 0.038646059172689706 times 0.011887788772583008 0.21254301071166992
 clust 0.03078117056352661 0.030781170563526607 0.37166398386749644 0.37166398386749644
 PL (83.45063877554225, np.float64(0.00017564049376604817)) (83.45063877554225, np.float64(0.00017564049376604822)) 69.04425138272984 69.04425138272983 0.017194665521902755 0.017194665521902755
 FCpath 2.636462488655557 2.636462488655557
 deg (4.0634856671217, np.float64(4.633725914702939)) (4.063485667121674, np.float64(4.63372591470297))
 mod 0.34502620819344126 0.34502620819344126 0.031063285403556948 0.031063285403556982 times 0.009000301361083984 0.19676804542541504
 clust 0.029734648392469306 0.02973464839246931 0.37298872109957076 0.3729887210995709
 PL (96.96089553365165, np.float64(0.0001308169284208608)) (96.96089553365165, np.float64(0.0001308169284208608)) 79.66118415026679 79.66118415026678 0.01519908772139595 0.015199087721395952
 FCpath 4.633808304180657 4.633808304180656
 deg (2.424119981532069, np.float64(7.666942998132545)) (2.424119981532055, np.float64(7.666942998132591))
subject time 0.029138803482055664
070-DesikanKilliany load 1.052894115447998 (200, 70, 70) (200, 4, 70, 70)
 mod 0.4676952699536101 0.4676952699536101 0.04469259655024721 0.04469259655024727 times 0.024063825607299805 0.9129295349121094
 clust 0.006284166494249395 0.006284166494249397 0.254208582750063 0.25420858275006314
 PL (44.11786796331505, np.float64(0.0002528736900892492)) (44.11786796331505, np.float64(0.0002528736900892492)) 91.63952287185555 91.63952287185556 0.013854814947445162 0.013854814947445164
 FCpath 3.234073731780936 3.234073731780936
 deg (3.0636136628490487, np.float64(10.875034921899921)) (3.0636136628490296, np.float64(10.875034921899994))
 mod 0.4784243848288671 0.4784243848288672 0.05163808367963835 0.051638083679638326 times 0.019230365753173828 0.8003039360046387
 clust 0.00
[... 5 more lines not kept]
```

**Agent**

Graph measures match the paper's code exactly on test subjects (modularity, clustering, paths, gamma fits). Checking whether the cited v1.0 of the connectome dataset is readable.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.datacite.org/dois/10.25493/81EV-ZVT | python3 -c "
import json,sys; d=json.load(sys.stdin)['data']['attributes']; print(d.get('titles'), d.get('version'), d.get('url'), d.get('publicationYear')); print([ (r['relationType'], r['relatedIdentifier']) for r in d.get('relatedIdentifiers',[])])"; curl -s https://api.datacite.org/dois/10.25493/3PMM-FPW | python3 -c "
import json,sys; d=json.load(sys.stdin)['data']['attributes']; print(d.get('version'), d.get('url'), d.get('publicationYear')); print([ (r['relationType'], r['relatedIdentifier']) for r in d.get('relatedIdentifiers',[])])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for k in d61fc54a-7cc1-4126-93c0-9b6d97775421; do curl -s -o /dev/null -w "%{http_code}\n" "https://data-proxy.ebrains.eu/api/v1/public/datasets/$k?limit=5"; curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$k?limit=5" | head -c 400; echo; curl -s "https://search.kg.ebrains.eu/api/groups/public/documents/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb" | python3 -c "
import json,sys; d=json.load(sys.stdin); s=json.dumps(d); import re; print(re.findall(r'\"(v1\.[0-9])\"',s)[:10]); print([m for m in re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}',s)][:10]); print(re.findall(r'10\.25493/[A-Z0-9-]+',s))"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://search.kg.ebrains.eu/api/groups/public/documents/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb" > kg.json; python3 - <<'EOF'
import json
d=json.load(open('kg.json'))
def walk(o,path=""):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,path+"/"+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,path+f"[{i}]")
    else:
        s=str(o)
        if 'ersion' in path or 'v1.' in s or '10.25493' in s: print(path[:120], s[:150])
walk(d)
EOF
for k in d61fc54a-7cc1-4126-93c0-9b6d97775421 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$k?limit=500" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(len(d['objects'])); [print(o['name'],o['hash'],o['last_modified']) for o in d['objects'][:3]]; print(d.get('container',''), {k:v for k,v in d.items() if k!='objects'})"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for k in d61fc54a-7cc1-4126-93c0-9b6d97775421 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb f16e449d-86e1-408b-9487-aa9d72e39901; do curl -s "https://data-proxy.ebrains.eu/api/v1/public/datasets/$k?limit=500" | python3 -c "
import json,sys
try: d=json.load(sys.stdin)
except Exception as e: print('no listing'); sys.exit()
[print(o['name'],o['bytes'],o['hash']) for o in d.get('objects',[])]" > list_$k.txt; echo $k; wc -l < list_$k.txt; done; diff list_d61*.txt list_2a52*.txt; diff list_f16*.txt list_2a52*.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys, time, numpy as np, resource
sys.path.insert(0,"entries/domhof-2021")
import connectomes as C
t=time.time(); z=C.read_zip(C.KG_CONNECTOMES, "210-Brainnetome"); print("read",time.time()-t)
t=time.time(); sbj,sc,pl,fc=C.load_connectomes(z,"210-Brainnetome"); print("parse",time.time()-t)
t=time.time(); r=[C.subject_measures(sc[s],pl[s],fc[s]) for s in range(3)]; print("3 subjects",time.time()-t)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
EOF
```

```
Tue Dec 15 08:06:01 UTC 2026
read 7.440512418746948
parse 9.531381368637085
3 subjects 2.206240653991699
1.130256 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import sys, time, numpy as np, zipfile, io, fsspec
sys.path.insert(0,"entries/domhof-2021")
import connectomes as C
with fsspec.open(C.file_url(C.KG_BOLD,"070-DesikanKilliany.zip"),"rb",block_size=2**24) as f:
    z=zipfile.ZipFile(f)
    raw=z.read("070-DesikanKilliany/000/rfMRI_REST1_LR_BOLD.tsv")
t=time.time(); a=C.parse_matrix(raw); t1=time.time()-t
t=time.time(); b=np.fromstring(raw.decode(), sep=" "); t2=time.time()-t
print(a.shape,b.shape,t1,t2, np.array_equal(a.ravel(),b))
print(repr(raw[:200]))
EOF
```

```
(1200, 70) (84000,) 0.013936758041381836 0.00995945930480957 True
b'9843.84488  13557.77785  9970.875592  11565.08641  10225.23644  7318.739684  9035.395355  7985.5574  7030.725206  12082.7109  7384.954325  10557.22155  9859.406504  9489.925358  9203.888436  10619.910'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd claims && python3 -c "
import yaml; d=yaml.safe_load(open('domhof-2021.yaml'))
for c in d['claims']: print(c['id'], c.get('depends_on'))
"
```

```
table1-parcel-counts None
gamma-better-than-gaussian ['table1-parcel-counts']
fig2a-sc-degree-shape-range ['table1-parcel-counts']
fig2-sc-pl-shape-scale-opposing ['table1-parcel-counts']
fig2cd-sc-modularity-clustering-granularity ['table1-parcel-counts']
fig2gh-pl-efficiency-pathlength-opposing ['table1-parcel-counts']
fig3-fc-granularity ['table1-parcel-counts']
fig3a-fc-shape-atlases-5-11 ['table1-parcel-counts']
fig4-granularity-inverse-better ['table1-parcel-counts']
fig4-granularity-residuals ['table1-parcel-counts']
fig5-subject-correlations-across-parcellations ['table1-parcel-counts']
fig5ef-craddock38-lower ['fig5-subject-correlations-across-parcellations']
fig6a-gof-heterogeneity-top-atlases ['table1-parcel-counts']
fig6c-model-agreement ['fig6a-gof-heterogeneity-top-atlases']
fig4op-gof-granularity ['fig6c-model-agreement']
fig6b-subject-gof-correlations ['fig6a-gof-heterogeneity-top-atlases']
fig7a-granularity-correlations ['table1-parcel-counts']
fig7a-metric-gof-correlations ['fig6a-gof-heterogeneity-top-atlases', 'fig7a-granularity-correlations']
fig7d-pc1-variance ['fig7a-granularity-correlations']
fig7c-pc1-explains-gof ['fig7d-pc1-variance', 'fig6a-gof-heterogeneity-top-atlases']
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/build && cat > $TMPDIR/build/nb1.py <<'PYEOF'
import nbformat as nbf, sys
cells = []
def md(s, tags=None):
    c = nbf.v4.new_markdown_cell(s.strip("\n"))
    if tags: c.metadata["tags"] = tags
    cells.append(c)
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip("\n"))
    if tags: c.metadata["tags"] = tags
    cells.append(c)

md(r"""
# Reproducing Domhof, Jung, Eickhoff & Popovych (2021): empirical connectomes across 19 parcellations

**Paper.** Domhof JWM, Jung K, Eickhoff SB, Popovych OV (2021). Parcellation-induced variation of empirical and
simulated brain connectomes at group and subject levels. *Network Neuroscience* 5(3), 798-830.
doi:10.1162/netn_a_00202. The claims file (`claims/domhof-2021.yaml`) was written from the version of record
(PMC8567834) with its three supplements, and from the paper's code at
jugit.fz-juelich.de/inm7/public/parcellation-modelling, commit 92db808.

**Datasets.**

- EBRAINS:3PMM-FPW, "Parcellation-based structural and resting-state functional brain connectomes of a healthy
  cohort", version v1.2 (doi:10.25493/3PMM-FPW, KG id 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb). SC (streamline
  counts), PL (mean streamline lengths) and FC (four sessions and the concatenated series) for 200 subjects and
  20 parcellations. This notebook uses it.
- EBRAINS:F9DP-WCQ, "Parcellation-based resting-state BOLD signals of a healthy cohort", version v1.0
  (doi:10.25493/F9DP-WCQ, KG id 164b7564-1730-4b51-9c98-308005b620dd). Parcel BOLD time series of the same
  subjects. It is read in the second notebook, `bold_check_domhof_2021.ipynb`, which holds the link claim
  (`table1-parcel-counts`) and shows that the deposited FC is the FC of these BOLD series.

**Why these versions.** The paper cites the first version of the connectome dataset, doi:10.25493/81EV-ZVT
(v1.0). The registry's target is v1.2, the newest published version, and v1.0 is still served by the data
proxy. The cell below lists both: the 19 parcellation zips the paper uses have the same size and the same
object-store hash in v1.0 and v1.2; v1.2 adds the Julich-Brain parcellation (414 parcels, not used) and a new data
descriptor. So the analysis reads v1.2, the registry's pinned version, and every result holds for the cited v1.0
too. The BOLD dataset has one published version, v1.0, which is pinned.

**Which claims are tested.** The data hold the empirical connectomes. No simulated output is deposited, so every
claim on the two models' goodness-of-fit or simulated FC needs the paper's grid searches to be rerun; the cell
in "Blocked claims" estimates that cost from a timed run.

| Claim | Status |
|---|---|
| table1-parcel-counts | tested (link claim, in `bold_check_domhof_2021.ipynb`) |
| gamma-better-than-gaussian | tested |
| fig2a-sc-degree-shape-range | tested |
| fig2-sc-pl-shape-scale-opposing | tested |
| fig2cd-sc-modularity-clustering-granularity | tested |
| fig2gh-pl-efficiency-pathlength-opposing | tested |
| fig3-fc-granularity | tested |
| fig3a-fc-shape-atlases-5-11 | tested |
| fig4-granularity-inverse-better | tested |
| fig4-granularity-residuals | tested |
| fig5-subject-correlations-across-parcellations | tested |
| fig5ef-craddock38-lower | tested |
| fig7a-granularity-correlations | tested |
| fig7d-pc1-variance | tested |
| fig6a, fig6c, fig4op, fig6b, fig7a-metric-gof, fig7c, fig7e, figs7, fig7b, figs8, figs9a, fig8a, fig8d, fig9, fig10 | blocked, `too_large` (model simulations) |
""")

code(r"""
import time, hashlib, zlib, resource
import numpy as np
import pandas as pd
from scipy import stats
import networkx as nx
import matplotlib.pyplot as plt
import connectomes as C

T0 = time.time()
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 100)
ATLASES = C.ATLASES
NPARC = np.array([int(a.split("-")[0]) for a in ATLASES])
IDX = np.arange(1, 20)
""")

md(r"""
## Data check

The file listings of the pinned version and of the version the paper cites (v1.0, KG id
d61fc54a-7cc1-4126-93c0-9b6d97775421), compared by size and object-store hash.
""")

code(r"""
KG_V10 = "d61fc54a-7cc1-4126-93c0-9b6d97775421"  # EBRAINS:81EV-ZVT, v1.0 of the connectome dataset
import json, fsspec
def listing(kg):
    with fsspec.open(C.PROXY + kg + "?limit=500", "rb") as f:
        return {o["name"]: (o["bytes"], o["hash"]) for o in json.load(f)["objects"]}
l12, l10 = listing(C.KG_CONNECTOMES), listing(KG_V10)
rows = []
for name in sorted(set(l12) | set(l10)):
    rows.append(dict(file=name, v1_2=l12.get(name, ("", ""))[0], v1_0=l10.get(name, ("", ""))[0],
                     same_hash=(name in l12 and name in l10 and l12[name] == l10[name])))
print(pd.DataFrame(rows).to_string(index=False))
same = [a for a in ATLASES if l12.get(a + ".zip") == l10.get(a + ".zip")]
print(f"\n{len(same)} of the 19 parcellation zips have the same size and hash in v1.0 and v1.2")
""", tags=["sanity"])

md(r"""
Load every parcellation and compute the measures of every subject. For each atlas the zip is read into memory,
the 200 SC, PL and 4 x 200 session FC matrices are parsed, and the graph measures of the paper's code are
computed (see `connectomes.py`; each measure's source is in its docstring). The concatenated-session FC is
not used, as in the code's `build_paper_dataset`. The same loop records what the files hold.
""")

code(r"""
rec = {}          # atlas -> dict of per-subject measure arrays
check = []        # one row per atlas: what the files hold
pooled_ks = []    # gamma-better-than-gaussian: pooled fits per atlas
subj_ks = []      # gamma-better-than-gaussian: per-subject variant
totals = {}       # total SC count and mean FC per subject, for the subject identity check
def ks_pair(x):
    x = x[x > 0]
    g = stats.gamma.fit(x, floc=0)
    n = stats.norm.fit(x)
    return stats.kstest(x, "gamma", g)[0], stats.kstest(x, "norm", n)[0]

for a, atlas in enumerate(ATLASES):
    t = time.time()
    z = C.read_zip(C.KG_CONNECTOMES, atlas)
    names = z.namelist()
    sbj, sc, pl, fc = C.load_connectomes(z, atlas)
    n_concat = sum(n.endswith("EmpCorrFC_concatenated.csv") for n in names)
    del z
    N = sc.shape[1]
    off = ~np.eye(N, dtype=bool)
    sym_sc = all(np.array_equal(m, m.T) for m in sc)
    sym_pl = all(np.allclose(m, m.T) for m in pl)
    sym_fc = all(np.allclose(m, m.T) for m in fc.reshape(-1, N, N))
    h_sc = {hashlib.md5(m.tobytes()).hexdigest() for m in sc}
    h_pl = {hashlib.md5(m.tobytes()).hexdigest() for m in pl}
    h_fc = {hashlib.md5(m.tobytes()).hexdigest() for m in fc.reshape(-1, N, N)}
    sc_off, pl_off = sc[:, off], pl[:, off]
    fc_off = fc[:, :, off]
    check.append(dict(
        index=a + 1, atlas=atlas, N=N, subjects=len(sbj), first=sbj[0], last=sbj[-1],
        sessions=fc.shape[1], concat=n_concat,
        sc_integer=bool(np.all(sc == np.round(sc))), sc_min=sc.min(), sc_offdiag_max=sc_off.max(),
        sc_density=float((sc_off > 0).mean()), sc_total_median=float(np.median(sc_off.sum(1) / 2)),
        sc_diag_pos=float((np.diagonal(sc, axis1=1, axis2=2) > 0).mean()),
        pl_min_nonzero=pl_off[pl_off > 0].min(), pl_max=pl_off.max(),
        pl_zero_where_sc_pos=int(((pl_off == 0) & (sc_off > 0)).sum()),
        pl_pos_where_sc_zero=int(((pl_off > 0) & (sc_off == 0)).sum()),
        fc_min=fc_off.min(), fc_max=fc_off.max(), fc_diag=np.unique(np.diagonal(fc, axis1=2, axis2=3)).tolist(),
        symmetric=sym_sc and sym_pl and sym_fc,
        dup_sc=len(sbj) - len(h_sc), dup_pl=len(sbj) - len(h_pl), dup_fc=fc.shape[0] * fc.shape[1] - len(h_fc),
    ))
    totals[atlas] = (sc_off.sum(1) / 2, fc_off.mean(-1))
    res = C.atlas_measures(sc, pl, fc, workers=3)
    r = {m: np.array([x[m] for x in res]) for m in C.MEASURES}
    rec[atlas] = r
    sd = np.concatenate([x["_sc_degrees"] for x in res])
    cc = np.concatenate([x["_pl_closeness"] for x in res])
    fd = np.concatenate([x["_fc_degrees"] for x in res])
    ks = {}
    for lab, v in (("SC degree", sd), ("PL closeness", cc), ("FC degree", fd)):
        g, n = ks_pair(v)
        pooled_ks.append(dict(index=a + 1, atlas=atlas, metric=lab, ks_gamma=g, ks_normal=n))
    for x in res:
        for lab, v in (("SC degree", [x["_sc_degrees"]]), ("PL closeness", [x["_pl_closeness"]]),
                       ("FC degree", np.split(x["_fc_degrees"], 4))):
            for vv in v:
                g, n = ks_pair(np.asarray(vv))
                subj_ks.append(dict(index=a + 1, metric=lab, gamma_better=g < n))
    del sc, pl, fc, res
    print(f"{a + 1:2d} {atlas:30s} N={N:3d} {time.time() - t:6.1f} s, "
          f"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
check = pd.DataFrame(check)
pooled_ks = pd.DataFrame(pooled_ks)
subj_ks = pd.DataFrame(subj_ks)
print(f"loading and measures: {(time.time() - T0) / 60:.1f} min")
""")

code(r"""
print(check[["index", "atlas", "N", "subjects", "first", "last", "sessions", "concat", "symmetric",
             "dup_sc", "dup_pl", "dup_fc"]].to_string(index=False))
print()
print(check[["index", "N", "sc_integer", "sc_min", "sc_offdiag_max", "sc_density", "sc_total_median",
             "sc_diag_pos", "pl_min_nonzero", "pl_max", "pl_zero_where_sc_pos", "pl_pos_where_sc_zero",
             "fc_min", "fc_max", "fc_diag"]].to_string(index=False))
# Subject folders 000-199 are the same people across parcellations if per-subject totals correlate.
tot = np.array([totals[a][0] for a in ATLASES])
mfc = np.array([totals[a][1].mean(1) for a in ATLASES])
r_tot = np.corrcoef(tot)[np.triu_indices(19, 1)]
r_fc = np.corrcoef(mfc)[np.triu_indices(19, 1)]
print(f"\nAcross subjects, total cortical streamline count: correlation between parcellations "
      f"{r_tot.min():.3f} to {r_tot.max():.3f} (median {np.median(r_tot):.3f})")
print(f"Across subjects, mean off-diagonal FC (mean of 4 sessions): correlation between parcellations "
      f"{r_fc.min():.3f} to {r_fc.max():.3f} (median {np.median(r_fc):.3f})")
# The same check with subjects shuffled gives the null.
rng = np.random.default_rng(zlib.crc32(b"domhof-2021/table1-parcel-counts"))
perm = rng.permutation(200)
print(f"Null (subjects of MIST 31 shuffled): r = {np.corrcoef(tot[0][perm], tot[1])[0, 1]:.3f} (total count), "
      f"{np.corrcoef(mfc[0][perm], mfc[1])[0, 1]:.3f} (mean FC), against MIST 56")
""", tags=["sanity"])

md(r"""
The helper's matrix forms of the clustering coefficient and the shortest paths are checked against the NetworkX
calls of the paper's code, on subject 000 of Desikan-Killiany (70 parcels).
""")

code(r"""
z = C.read_zip(C.KG_CONNECTOMES, "070-DesikanKilliany")
_, sc1, pl1, fc1 = C.load_connectomes(z, "070-DesikanKilliany")
del z
A, P, F = C.zero_diag(sc1[0]), C.zero_diag(pl1[0]), C.zero_diag(fc1[0, 0])
W = C.fc_weights(F)
print("clustering SC: helper %.10f, networkx %.10f" % (C.clustering(A), nx.average_clustering(nx.from_numpy_array(A), weight="weight")))
print("clustering FC: helper %.10f, networkx %.10f" % (C.clustering(W), nx.average_clustering(nx.from_numpy_array(W), weight="weight")))
G = nx.from_numpy_array(P)
D_nx = np.full(P.shape, np.nan)
for i, d in nx.all_pairs_dijkstra_path_length(G, weight="weight"):
    for j, v in d.items():
        if i != j:
            D_nx[i, j] = v
D = C.shortest_paths(P)
print("PL shortest paths: largest difference from networkx %.2e" % np.nanmax(np.abs(D - D_nx)))
del sc1, pl1, fc1
""", tags=["sanity"])

md(r"""
The group values: for each parcellation the 800 x 15 matrix of `build_paper_dataset` (1/N, the 8 SC and PL
measures repeated over the four sessions, the 5 FC measures and rho_SC,FC per session), and its median over
the 800 rows. For SC and PL measures this is the median over the 200 subjects.
""")

code(r"""
LABELS = ["1/N"] + C.MEASURES
XS = {a: C.subject_session_matrix([{m: rec[a][m][s] for m in C.MEASURES} for s in range(200)], NPARC[i])
      for i, a in enumerate(ATLASES)}
MED = pd.DataFrame(np.array([np.median(XS[a], axis=0) for a in ATLASES]), columns=LABELS, index=IDX)
MED.insert(0, "N", NPARC)
fails = {m: int(np.sum(~np.isfinite(np.concatenate([np.ravel(rec[a][m]) for a in ATLASES])))) for m in C.MEASURES}
print("non-finite values per measure (over all subjects, sessions and atlases):", fails)
print(MED.to_string(float_format=lambda v: f"{v:.4g}"))
""", tags=["sanity"])

code(r"""
fig, axs = plt.subplots(2, 7, figsize=(18, 5))
for ax, m in zip(axs.ravel(), C.MEASURES):
    ax.plot(NPARC, MED[m], "o")
    for i in range(19):
        ax.annotate(str(i + 1), (NPARC[i], MED[m].iloc[i]), fontsize=6)
    ax.set_title(m, fontsize=8)
    ax.set_xlabel("N", fontsize=7)
plt.tight_layout()
plt.show()
print("Every point is plotted; ranges are the min and max of each column of the table above.")
""")

# ---------------- claims
md(r"""
## gamma-better-than-gaussian

> On average the gamma distribution fits the degree and closeness centrality distributions better than the
> Gaussian distribution.

Per parcellation, SC degrees, PL closeness centralities and FC degrees pooled across subjects (and sessions for
FC), positive values, scipy gamma (loc 0) and normal fits, KS statistic (DataSheetAtlas.py). Mean KS over the 19.
""")
code(r"""
p = pooled_ks.pivot(index="index", columns="metric", values=["ks_gamma", "ks_normal"])
print(p.to_string(float_format=lambda v: f"{v:.4f}"))
for m in ["SC degree", "PL closeness", "FC degree"]:
    g, n = p[("ks_gamma", m)], p[("ks_normal", m)]
    print(f"{m:13s} mean KS gamma {g.mean():.4f}, normal {n.mean():.4f}; gamma better in {(g < n).sum()} of 19; "
          f"gamma mean lower: {g.mean() < n.mean()}")
v = subj_ks.groupby("metric")["gamma_better"].agg(["mean", "size"])
print("\nVariant, per subject (per subject and session for FC): fraction of fits where gamma KS < normal KS")
print(v.to_string(float_format=lambda x: f"{x:.3f}"))
""", tags=["claim:gamma-better-than-gaussian"])
md("**Result: CONCL_GAMMA**")

md(r"""
## fig2a-sc-degree-shape-range

> The median shape parameter of the SC degree distribution ranges across parcellations from 1.1 for the von
> Economo-Koskinas atlas (16) to 8.1 for Craddock with 56 parcels (6).
""")
code(r"""
s = MED["SC degree shape"]
print(s.to_string(float_format=lambda v: f"{v:.3f}"))
print(f"\natlas 16: {s[16]:.3f} (expected 1.1 +- 0.11, within: {abs(s[16] - 1.1) <= 0.11})")
print(f"atlas 6:  {s[6]:.3f} (expected 8.1 +- 0.81, within: {abs(s[6] - 8.1) <= 0.81})")
print(f"lowest median: atlas {s.idxmin()} ({s.min():.3f}); highest: atlas {s.idxmax()} ({s.max():.3f})")
q = pd.DataFrame({i + 1: np.percentile(rec[a]["SC degree shape"], [25, 75]) for i, a in enumerate(ATLASES)}, index=["q25", "q75"]).T
print("\ninterquartile ranges over subjects, atlases 6 and 16:\n", q.loc[[6, 16]].to_string(float_format=lambda v: f"{v:.3f}"))
""", tags=["claim:fig2a-sc-degree-shape-range"])
md("**Result: CONCL_FIG2A**")

md(r"""
## fig2-sc-pl-shape-scale-opposing

> Across parcellations the scale parameter moves opposite to the shape parameter, both for the SC degree
> distribution and for the PL closeness centrality distribution.
""")
code(r"""
for k, th in (("SC degree shape", "SC degree scale"), ("PL closeness shape", "PL closeness scale")):
    r, p = stats.pearsonr(MED[k], MED[th])
    rs, ps = stats.spearmanr(MED[k], MED[th])
    print(f"{k} vs {th}: Pearson r = {r:.3f} (p = {p:.2g}); Spearman rho = {rs:.3f} (p = {ps:.2g})")
""", tags=["claim:fig2-sc-pl-shape-scale-opposing"])
md("**Result: CONCL_FIG2SS**")

md(r"""
## fig2cd-sc-modularity-clustering-granularity

> The modularity of the empirical SC increases with the number of parcels while its clustering coefficient
> decreases.
""")
code(r"""
RCRIT, NTESTS = C.bonferroni_r(17, 19)
print(f"Bonferroni bound of maxima_measure_correlations: |r| > {RCRIT:.4f} ({NTESTS} tests, 17 df)")
for m in ("SC modularity", "SC clustering"):
    r, p = stats.pearsonr(NPARC, MED[m])
    ri, pi = stats.pearsonr(1 / NPARC, MED[m])
    print(f"{m}: r with N = {r:.3f} (p = {p:.2g}); r with 1/N = {ri:.3f} (p = {pi:.2g})")
""", tags=["claim:fig2cd-sc-modularity-clustering-granularity"])
md("**Result: CONCL_FIG2CD**")

md(r"""
## fig2gh-pl-efficiency-pathlength-opposing

> The global efficiency and the characteristic path length of the PL matrix vary in opposite directions across
> parcellations, and neither these nor the SC degree distribution parameters depend simply on granularity.
""")
code(r"""
r, p = stats.pearsonr(MED["PL efficiency"], MED["PL char. path length"])
print(f"PL efficiency vs PL char. path length: r = {r:.3f} (p = {p:.2g})")
print(f"Correlation with 1/N (bound |r| > {RCRIT:.4f}):")
for m in ("SC degree shape", "SC degree scale", "PL closeness shape", "PL closeness scale", "PL efficiency", "PL char. path length"):
    ri, pi = stats.pearsonr(1 / NPARC, MED[m])
    print(f"  {m:22s} r = {ri:+.3f}, p = {pi:.2g}, passes bound: {abs(ri) > RCRIT}")
""", tags=["claim:fig2gh-pl-efficiency-pathlength-opposing"])
md("**Result: CONCL_FIG2GH**")

md(r"""
## fig3-fc-granularity

> For the empirical FC, the degree scale parameter, the modularity and the clustering coefficient depend mostly
> on granularity, with modularity and clustering in opposite directions, while the characteristic path length
> shows no general trend.
""")
code(r"""
for m in ("FC degree shape", "FC degree scale", "FC modularity", "FC clustering", "FC char. path length"):
    ri, pi = stats.pearsonr(1 / NPARC, MED[m])
    print(f"{m:22s} r with 1/N = {ri:+.3f}, p = {pi:.2g}, passes bound |r| > {RCRIT:.4f}: {abs(ri) > RCRIT}")
""", tags=["claim:fig3-fc-granularity"])
md("**Result: CONCL_FIG3**")

md(r"""
## fig3a-fc-shape-atlases-5-11

> The FC degree shape parameter varies across parcellations much as for SC, with notably larger values for
> Craddock 38 (5) and Schaefer 100 (11).
""")
code(r"""
s = MED["FC degree shape"].sort_values(ascending=False)
print(s.to_string(float_format=lambda v: f"{v:.3f}"))
print(f"\ntwo largest: atlases {list(s.index[:2])}; four largest: {list(s.index[:4])}")
print(f"ranks of atlas 5 and 11: {list(s.index).index(5) + 1}, {list(s.index).index(11) + 1}")
r, p = stats.pearsonr(MED["SC degree shape"], MED["FC degree shape"])
print(f"reported: Pearson r of SC and FC median shapes across parcellations = {r:.3f} (p = {p:.2g})")
""", tags=["claim:fig3a-fc-shape-atlases-5-11"])
md("**Result: CONCL_FIG3A**")

md(r"""
## fig4-granularity-inverse-better

> Modelling the granularity effect as linear in the number of parcels does not explain more variance than the
> inverse relationship, and for many measures explains less.
""")
code(r"""
rows = []
for m in C.MEASURES:
    rows.append(dict(measure=m, R2_inverse=C.r2_line(1 / NPARC, MED[m]), R2_linear=C.r2_line(NPARC, MED[m])))
g4 = pd.DataFrame(rows)
g4["linear_higher"] = g4.R2_linear > g4.R2_inverse
print(g4.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
print(f"\nR2 on N exceeds R2 on 1/N for {g4.linear_higher.sum()} of 14; lower for {(~g4.linear_higher).sum()} of 14")
print(f"largest excess of R2 on N: {(g4.R2_linear - g4.R2_inverse).max():.3f}")
""", tags=["claim:fig4-granularity-inverse-better"])
md("**Result: CONCL_FIG4**")

md(r"""
## fig4-granularity-residuals

> After regressing out granularity, the modularity and clustering residuals vary less across parcellations than
> the raw values, while the other measures keep differences of the same magnitude.
""")
code(r"""
rows = []
for m in C.MEASURES:
    res_ = C.granularity_residuals(NPARC.astype(float), MED[m].values)
    rows.append(dict(measure=m, sd_raw=MED[m].std(ddof=1), sd_resid=res_.std(ddof=1), ratio=res_.std(ddof=1) / MED[m].std(ddof=1)))
g4r = pd.DataFrame(rows)
print(g4r.to_string(index=False, float_format=lambda v: f"{v:.4g}"))
seg = ["SC modularity", "SC clustering", "FC modularity", "FC clustering"]
low = g4r[g4r.measure.isin(seg)]
oth = g4r[~g4r.measure.isin(seg)]
print(f"\nratio < 0.5 for all of SC and FC modularity and clustering: {bool((low.ratio < 0.5).all())} ({low.ratio.round(3).tolist()})")
print(f"other measures with ratio > 0.7: {(oth.ratio > 0.7).sum()} of {len(oth)}")
""", tags=["claim:fig4-granularity-residuals"])
md("**Result: CONCL_FIG4R**")

md(r"""
## fig5-subject-correlations-across-parcellations

> Across subjects, the correlation of a metric between pairs of parcellations is highest for PL global efficiency
> and characteristic path length, FC modularity, clustering and path length and rho_SC,FC, and lower for the degree
> and closeness distribution parameters and SC modularity and clustering.

Per metric, the 19 x 19 Pearson correlation across subjects (200 values for SC and PL, 800 subject-session
values for FC and rho; `emp_correlations`), summarized by the median of the 171 pairs.
""")
code(r"""
CORR = {}
for m in C.MEASURES:
    V = np.array([np.ravel(rec[a][m]) for a in ATLASES])
    CORR[m] = np.corrcoef(V)
iu = np.triu_indices(19, 1)
f5 = pd.DataFrame([dict(metric=m, median=np.median(CORR[m][iu]), mean=CORR[m][iu].mean(),
                        min=CORR[m][iu].min(), max=CORR[m][iu].max()) for m in C.MEASURES])
HIGH = ["PL efficiency", "PL char. path length", "FC modularity", "FC clustering", "FC char. path length", "rho SC,FC"]
LOW = ["SC degree shape", "SC degree scale", "PL closeness shape", "PL closeness scale", "FC degree shape",
       "FC degree scale", "SC modularity", "SC clustering"]
f5["group"] = ["high" if m in HIGH else "low" for m in f5.metric]
print(f5.sort_values("median", ascending=False).to_string(index=False, float_format=lambda v: f"{v:.3f}"))
hi, lo = f5[f5.group == "high"]["median"], f5[f5.group == "low"]["median"]
print(f"\nlowest high-group median {hi.min():.3f}; highest low-group median {lo.max():.3f}; "
      f"every high above every low: {hi.min() > lo.max()}")
print(f"mean of high-group medians {hi.mean():.3f}; low group {lo.mean():.3f}")
over = [m for m in LOW if f5.set_index('metric')['median'][m] >= hi.min()]
print("low-group metrics at or above the lowest high-group median:", over)
""", tags=["claim:fig5-subject-correlations-across-parcellations"])
md("**Result: CONCL_FIG5**")

md(r"""
## fig5ef-craddock38-lower

> For the empirical FC, the Craddock 38 parcellation (5) stands out with lower across-subject correlations with
> the other parcellations.
""")
code(r"""
rows = []
for m in ("FC degree shape", "FC degree scale", "FC modularity", "FC clustering"):
    Cm = CORR[m].copy()
    np.fill_diagonal(Cm, np.nan)
    mean_r = np.nanmean(Cm, axis=1)
    order = np.argsort(mean_r)
    rows.append(dict(metric=m, atlas5=mean_r[4], lowest_atlas=order[0] + 1, lowest=mean_r[order[0]],
                     second_atlas=order[1] + 1, second=mean_r[order[1]], rank_of_5=int(np.where(order == 4)[0][0]) + 1))
f5e = pd.DataFrame(rows)
print(f5e.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
print(f"\natlas 5 lowest for {(f5e.lowest_atlas == 5).sum()} of 4 metrics")
""", tags=["claim:fig5ef-craddock38-lower"])
md("**Result: CONCL_FIG5EF**")

md(r"""
## fig7a-granularity-correlations

> Across parcellations, 1/N correlates significantly with the median modularity and clustering coefficient of
> both SC and FC, the FC degree scale parameter and rho_SC,FC.
""")
code(r"""
CM = np.corrcoef(MED[LABELS].values.T)
r1 = pd.Series(CM[0, 1:], index=C.MEASURES)
p1 = pd.Series([stats.pearsonr(1 / NPARC, MED[m])[1] for m in C.MEASURES], index=C.MEASURES)
print(f"bound |r| > {RCRIT:.4f} (two-sided 0.05 / {NTESTS}, 17 df)")
print(pd.DataFrame(dict(r=r1, p=p1, passes=r1.abs() > RCRIT)).to_string(float_format=lambda v: f"{v:.4g}"))
SIX = ["SC modularity", "SC clustering", "FC modularity", "FC clustering", "FC degree scale", "rho SC,FC"]
print(f"\nthe six named correlations passing: {int((r1[SIX].abs() > RCRIT).sum())} of 6")
""", tags=["claim:fig7a-granularity-correlations"])
md("**Result: CONCL_FIG7A**")

md(r"""
## fig7d-pc1-variance

> The first principal component of the 15 z-scored group-level measures explains 48% of their variance across
> parcellations, and the second a further 35%.
""")
code(r"""
frac, scores, loadings = C.pca(MED[LABELS].values)
print("variance explained per component (%):", np.round(100 * frac[:6], 2))
print(f"PC1 {100 * frac[0]:.2f}% (expected 48 +- 4.8, within: {abs(100 * frac[0] - 48) <= 4.8}); "
      f"PC2 {100 * frac[1]:.2f}% (expected 35 +- 3.5, within: {abs(100 * frac[1] - 35) <= 3.5})")
print("\nloadings of PC1 and PC2 (sign arbitrary):")
print(pd.DataFrame(loadings[:2].T, index=LABELS, columns=["PC1", "PC2"]).to_string(float_format=lambda v: f"{v:+.3f}"))
# Variant: the medians over the 200 subjects for FC measures (mean over sessions first)
alt = MED[LABELS].copy()
for m in C.MEASURES[8:]:
    alt[m] = [np.median(rec[a][m].mean(axis=1)) for a in ATLASES]
fa, _, _ = C.pca(alt.values)
print(f"\nvariant, FC measures as medians of subject means over sessions: PC1 {100 * fa[0]:.2f}%, PC2 {100 * fa[1]:.2f}%")
""", tags=["claim:fig7d-pc1-variance"])
md("**Result: CONCL_FIG7D**")

md(r"""
## Blocked claims: the model simulations

The goodness-of-fit and the simulated FC of every model claim come from grid searches over 64 x 48 = 3072
values of coupling and delay per subject, session FC, parcellation and model (Methods, "Implementation,
simulation, and parameter variation"; the code's `PhaseOscillator.py` simulates 4200 s at a 0.06 s step and
`ElectricalModel-CouplingDelay.py` 510 s at a 0.002 s step). No simulated output is deposited in either dataset.
The cell below times a minimal numpy Euler integration of the delay-coupled phase oscillator model at the
phase model's step, on subject 000 of Schaefer 100, and extrapolates. It is a timing of the integration loop
only (no noise model, BOLD transform or FC), so it underestimates the cost.
""")
code(r"""
z = C.read_zip(C.KG_CONNECTOMES, "100-Schaefer17Networks")
_, sct, plt_, _ = C.load_connectomes(z, "100-Schaefer17Networks")
del z
Wc, L = C.zero_diag(sct[0]), C.zero_diag(plt_[0])
Wc /= Wc.max()
n = Wc.shape[0]
rng = np.random.default_rng(zlib.crc32(b"domhof-2021/fig6a-gof-heterogeneity-top-atlases"))
dt, tau, G = 0.06, 47.0 / 2, 0.5
lag = np.rint(tau * L / L[L > 0].mean() / dt).astype(int)
buf = lag.max() + 1
hist = np.tile(rng.uniform(0, 2 * np.pi, n), (buf, 1))
omega = 2 * np.pi * rng.normal(0.05, 0.01, n)
cols = np.arange(n)[None, :]
steps = 3000
t = time.time()
for k in range(steps):
    cur = hist[k % buf]
    past = hist[(k - lag) % buf, cols]
    hist[(k + 1) % buf] = cur + dt * (omega + G / n * (Wc * np.sin(past - cur[:, None])).sum(1))
per_step = (time.time() - t) / steps
steps_phase, steps_nm = int(4200 / 0.06), int(510 / 0.002)
n_sims = 19 * 200 * 4 * 3072
cpu_h = n_sims * (steps_phase + steps_nm) * per_step / 3600
print(f"{per_step * 1e6:.1f} us per step at N = {n}; one phase simulation {steps_phase * per_step:.1f} s, "
      f"one neural mass simulation (at the same cost per step) {steps_nm * per_step:.1f} s")
print(f"{n_sims:,} simulations per model (19 parcellations x 200 subjects x 4 session FCs x 3072 grid points)")
print(f"estimate: {cpu_h:,.0f} CPU hours, {cpu_h / 4 / 24:,.0f} days on the runner's 4 CPUs; the run has 5 hours")
""", tags=["blocked:simulations"])

md(r"""
## Summary

SUMMARY_PLACEHOLDER
""")

code(r"""
print(f"notebook runtime {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
""")

nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, sys.argv[1])
PYEOF
cd $TMPDIR && . dev/bin/activate && python build/nb1.py entries/domhof-2021/reproduce_domhof_2021.ipynb && echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/domhof-2021 && . $TMPDIR/dev/bin/activate && date -u && time jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --output $TMPDIR/out1.ipynb reproduce_domhof_2021.ipynb 2>&1 | tail -5; date -u
```

```
Tue Dec 15 08:08:54 UTC 2026

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust

Jupyter command `jupyter-nbconvert` not found.

real	0m0.111s
user	0m0.090s
sys	0m0.025s
Tue Dec 15 08:08:54 UTC 2026
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cat > $TMPDIR/run.py <<'EOF'
import sys, nbformat, time
from nbclient import NotebookClient
nb = nbformat.read(sys.argv[1], as_version=4)
t=time.time()
try:
    NotebookClient(nb, timeout=3600, kernel_name="python3", resources={"metadata": {"path": "."}}).execute()
finally:
    nbformat.write(nb, sys.argv[2]); print("elapsed", time.time()-t)
EOF
python $TMPDIR/run.py reproduce_domhof_2021.ipynb $TMPDIR/out1.ipynb 2>&1 | tail -20; date -u
```

```
[36mFile [39m[32m/tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/stats/_stats_py.py:7660[39m, in [36mks_1samp[39m[34m(x, cdf, args, alternative, method, axis)[39m
[32m   7656[39m 
[32m   7657[39m     x = xp.sort(x, axis=-[32m1[39m)
[32m   7658[39m     x = xp_promote(x, force_floating=[38;5;28;01mTrue[39;00m, xp=xp)
[32m   7659[39m     N = _count_nonmasked(x, axis=-[32m1[39m, xp=xp)
[32m-> [39m[32m7660[39m     cdfvals = _masked_apply(cdf, args=(x, *args), xp=xp)
[32m   7661[39m 
[32m   7662[39m     ones = xp.ones(x.shape[:-[32m1[39m], dtype=xp.int8)
[32m   7663[39m     ones = ones[()] [38;5;28;01mif[39;00m ones.ndim == [32m0[39m [38;5;28;01melse[39;00m ones

[36mFile [39m[32m/tmp/claude-1001/dev/lib/python3.13/site-packages/scipy/_lib/_array_api.py:699[39m, in [36m_masked_apply[39m[34m(f, args, kwargs, xp)[39m
[32m    696[39m kwargs = {} [38;5;28;01mif[39;00m kwargs [38;5;129;01mis[39;00m [38;5;28;01mNone[39;00m [38;5;28;01melse[39;00m kwargs
[32m    698[39m [38;5;28;01mif[39;00m [38;5;129;01mnot[39;00m is_marray(xp):
[32m--> [39m[32m699[39m     [38;5;28;01mreturn[39;00m [30;43mf[39;49m[30;43m([39;49m[30;43m*[39;49m[30;43margs[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43m*[39;49m[30;43m*[39;49m[30;43mkwargs[39;49m[30;43m)[39;49m
[32m    701[39m arg_data = ([38;5;28mgetattr[39m(arg, [33m'[39m[33mdata[39m[33m'[39m, arg) [38;5;28;01mfor[39;00m arg [38;5;129;01min[39;00m args)
[32m    702[39m kwarg_data = ([38;5;28mgetattr[39m(val, [33m'[39m[33mdata[39m[33m'[39m, val) [38;5;28;01mfor[39;00m val [38;5;129;01min[39;00m kwargs.values())

[31mTypeError[39m: ndtr() takes from 1 to 2 positional arguments but 3 were given

Tue Dec 15 08:09:13 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's|return stats.kstest(x, "gamma", g)\[0\], stats.kstest(x, "norm", n)\[0\]|return stats.kstest(x, stats.gamma(*g).cdf)[0], stats.kstest(x, stats.norm(*n).cdf)[0]|' build/nb1.py && grep -n "kstest" build/nb1.py && . dev/bin/activate && python build/nb1.py entries/domhof-2021/reproduce_domhof_2021.ipynb && cd entries/domhof-2021 && python $TMPDIR/run.py reproduce_domhof_2021.ipynb $TMPDIR/out1.ipynb 2>&1 | tail -5; date -u
```

```
120:    return stats.kstest(x, stats.gamma(*g).cdf)[0], stats.kstest(x, stats.norm(*n).cdf)[0]
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
elapsed 956.6097981929779
Tue Dec 15 08:25:16 UTC 2026
```

**Agent**

Main notebook ran in 16 min. Reading the outputs.

**Agent calls Bash**

```bash
cd $TMPDIR && . dev/bin/activate && python - <<'EOF'
import nbformat
nb=nbformat.read("out1.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    for o in c.get("outputs",[]):
        t=o.get("text") or "".join(o.get("data",{}).get("text/plain",""))
        if t: print(f"--- cell {i}", c.metadata.get("tags")); print(t[:6000])
EOF
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/bnsj1bzbm.txt

Preview (first 2KB):
--- cell 3 ['sanity']
                                                 file      v1_2      v1_0  same_hash
                                         031-MIST.zip   5488908   5488908       True
                          038-CraddockSCorr2Level.zip   8055499   8055499       True
                     048-HarvardOxfordMaxProbThr0.zip  12664644  12664644       True
                          056-CraddockSCorr2Level.zip  17312685  17312685       True
                                         056-MIST.zip  17294073  17294073       True
                              070-DesikanKilliany.zip  27540317  27540317       True
                                     079-Shen2013.zip  36278194  36278194       True
                              086-EconomoKoskinas.zip  42022062  42022062       True
                                        092-AALV2.zip  49001370  49001370       True
                     096-HarvardOxfordMaxProbThr0.zip  53951429  53951429       True
                           100-Schaefer17Networks.zip  59679400  59679400       True
                                         103-MIST.zip  64107609  64107609       True
                          108-CraddockSCorr2Level.zip  69863172  69863172       True
                                    150-Destrieux.zip 132605861 132605861       True
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1973f3db-1573-4981-9af5-f35d2cf94284/tool-results/bnsj1bzbm.txt",
 "offset": 25
}
```

```
25	                     data-descriptor_4ed0208ae7cb.pdf    324952                False
26	
27	19 of the 19 parcellation zips have the same size and hash in v1.0 and v1.2
28	
29	--- cell 5 None
30	entries/domhof-2021/connectomes.py:152: RuntimeWarning: Mean of empty slice
31	  cc = 1.0 / np.nanmean(D, axis=1)
32	
33	--- cell 5 None
34	entries/domhof-2021/connectomes.py:152: RuntimeWarning: Mean of empty slice
35	  cc = 1.0 / np.nanmean(D, axis=1)
36	
37	--- cell 5 None
38	entries/domhof-2021/connectomes.py:152: RuntimeWarning: Mean of empty slice
39	  cc = 1.0 / np.nanmean(D, axis=1)
40	
41	--- cell 5 None
42	 1 031-MIST                       N= 31    9.6 s, peak memory 0.24 GB
43	
44	--- cell 5 None
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/pm/3AnalysisVisualization && sed -n 1330,1582p FigureCode.py | grep -n -i "polyfit\|corrcoef\|r2\|R\^2\|granularities\|median\|quantile\|linear\|1 /" | head -50
```

```
8:        mod_SC[a] = np.quantile(atlas.graph_analysis.counts[:, 13], (0.25, 0.5, 0.75))
16:        cluster_SC[a] = np.quantile(
27:        k_cc[a] = np.quantile(atlas.graph_analysis.lengths[:, 1], (0.25, 0.5, 0.75))
30:        theta_cc[a] = np.quantile(
41:        eff[a] = np.quantile(atlas.graph_analysis.lengths[:, 12], (0.25, 0.5, 0.75))
49:        cpl_PL[a] = np.quantile(atlas.graph_analysis.lengths[:, 11], (0.25, 0.5, 0.75))
58:        mu_dd[a] = np.quantile(atlas.graph_analysis.empFC[:, :, 6], (0.25, 0.5, 0.75))
61:        sigma_dd[a] = np.quantile(
72:        mod_FC[a] = np.quantile(atlas.graph_analysis.empFC[:, :, 13], (0.25, 0.5, 0.75))
80:        cluster_FC[a] = np.quantile(
90:        cpl_FC[a] = np.quantile(atlas.graph_analysis.empFC[:, :, 11], (0.25, 0.5, 0.75))
103:        SC_to_FC[a] = np.quantile(SC_to_FC[a], (0.25, 0.5, 0.75))
116:    # Determine the median and the quantiles
117:    maxima_stats = np.quantile(maxima, (0.25, 0.5, 0.75), axis=-1)
146:        regressions.append(np.polyfit(1 / granularities, data[:, 1], 1))
147:        determinations.append(np.corrcoef(1 / granularities, data[:, 1])[0, 1] ** 2)
148:        if regress_granularities:
150:                data[:, 1] - regressions[-1][0] * 1 / granularities - regressions[-1][1]
157:    if regress_granularities:
170:    r2_pos = [
[... 10 more lines not kept]
```

**Agent**

Figure 4's code computes R2 on the medians against 1/N, as the claim does, so that miss stands. Now the BOLD notebook, which holds the link claim.

**Agent calls Bash**

```bash
cat > $TMPDIR/build/nb2.py <<'PYEOF'
import nbformat as nbf, sys
cells = []
def md(s, tags=None):
    c = nbf.v4.new_markdown_cell(s.strip("\n")); 
    if tags: c.metadata["tags"] = tags
    cells.append(c)
def code(s, tags=None):
    c = nbf.v4.new_code_cell(s.strip("\n"))
    if tags: c.metadata["tags"] = tags
    cells.append(c)

md(r"""
# Domhof et al. (2021): the BOLD dataset and the link between the two datasets

**Paper.** Domhof, Jung, Eickhoff & Popovych (2021), *Network Neuroscience* 5(3), 798-830,
doi:10.1162/netn_a_00202; claims file `claims/domhof-2021.yaml` (version of record, PMC8567834, and the code at
jugit.fz-juelich.de/inm7/public/parcellation-modelling, commit 92db808).

**Datasets.** EBRAINS:F9DP-WCQ v1.0 (doi:10.25493/F9DP-WCQ, KG id 164b7564-1730-4b51-9c98-308005b620dd), the
parcel BOLD time series, its only published version. EBRAINS:3PMM-FPW v1.2 (doi:10.25493/3PMM-FPW, KG id
2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), the connectomes; why v1.2 is pinned, and that its 19 parcellation zips
are the same files as in the cited v1.0, is shown in `reproduce_domhof_2021.ipynb`.

This notebook tests the link claim `table1-parcel-counts`: that both datasets hold the 19 parcellations of
Table 1 with the paper's parcel counts, for 200 subjects, with four sessions of 1200 volumes in the BOLD
dataset. It also recomputes every session FC from the BOLD series as the Methods describe ("Individual time
series were linearly detrended and z-scored before we constructed the empirical FC matrix by calculating the
Pearson correlation coefficients", Materials and Methods, FC extraction from fMRI) and compares it with the
deposited FC, which shows that subject folders with the same name hold the same person in both datasets, and
that the claims on empirical FC give the same result whichever of the two the FC is taken from.

| Claim | Status |
|---|---|
| table1-parcel-counts | tested here |
| all other claims | see `reproduce_domhof_2021.ipynb` |
""")

code(r"""
import time, hashlib, resource, threading, queue, json
import numpy as np
import pandas as pd
import fsspec
from scipy.signal import detrend
import connectomes as C

T0 = time.time()
pd.set_option("display.width", 200)
TABLE1 = [31, 56, 103, 167, 38, 56, 108, 160, 79, 156, 100, 200, 48, 96, 70, 86, 92, 150, 210]
BOLD_SES = [s.replace("-", "_") for s in C.SESSIONS]
""")

md("## Data check\n\nThe file listing of the BOLD dataset.")
code(r"""
lst = C.list_files(C.KG_BOLD)
print(pd.DataFrame(lst, columns=["name", "bytes"]).to_string(index=False))
print(f"\n{len(lst)} objects, {sum(b for _, b in lst) / 1e9:.2f} GB")
""", tags=["sanity"])

md(r"""
The listing names every object with a `v1.0/` prefix, but a file cannot be read under its listed name: the data
proxy redirects to the bucket's `v1.0/` folder and adds the prefix a second time. The same file read without
the prefix opens.
""")
code(r"""
listed = "v1.0/031-MIST.zip"
try:
    with fsspec.open(C.file_url(C.KG_BOLD, listed), "rb") as f:
        f.read(4)
    print(listed, "opens")
except Exception as e:
    print(f"{listed}: {type(e).__name__}: {str(e)[:200]}")
with fsspec.open(C.file_url(C.KG_BOLD, "031-MIST.zip"), "rb") as f:
    print("031-MIST.zip (prefix removed) opens; first bytes", f.read(4))
""", tags=["finding-listing-names"])

md(r"""
Read every parcellation of both datasets. For each atlas the BOLD zip is read into memory (the next one is
fetched in the background), every session series is parsed, its shape recorded, its FC computed as in the
Methods (linear detrend, z-score, Pearson correlation), and compared with the deposited session FC of the same
subject folder. The concatenated FC is recomputed from the four z-scored series and compared too.
""")
code(r"""
def fetch(kg, atlas, out):
    out.put((atlas, C.read_zip(kg, atlas)))

q = queue.Queue(maxsize=1)
def producer():
    for atlas in C.ATLASES:
        fetch(C.KG_BOLD, atlas, q)
th = threading.Thread(target=producer, daemon=True)
th.start()

rows, worst = [], []
for a, atlas in enumerate(C.ATLASES):
    t = time.time()
    zc = C.read_zip(C.KG_CONNECTOMES, atlas)
    sbj_c, sc, pl, fc = C.load_connectomes(zc, atlas)
    fc_cat = np.stack([C.parse_matrix(zc.read(f"{atlas}/2FunctionalConnectivity/{s}/EmpCorrFC_concatenated.csv")) for s in sbj_c])
    del zc, sc, pl
    name, zb = q.get()
    assert name == atlas
    names = zb.namelist()
    sbj_b = sorted({n.split("/")[1] for n in names if n.count("/") == 2 and n.endswith(".tsv")})
    files_per_sbj = pd.Series([n.split("/")[1] for n in names if n.endswith(".tsv")]).value_counts()
    N = fc.shape[-1]
    iu = np.triu_indices(N, 1)
    shapes, hashes, dmax, dcat, rmin = set(), set(), 0.0, 0.0, 1.0
    for i, s in enumerate(sbj_b):
        zs = []
        for j, ses in enumerate(BOLD_SES):
            raw = zb.read(f"{atlas}/{s}/rfMRI_{ses}_BOLD.tsv")
            hashes.add(hashlib.md5(raw).hexdigest())
            X = C.parse_matrix(raw)
            shapes.add(X.shape)
            Y = detrend(X, axis=0)
            Y = (Y - Y.mean(0)) / Y.std(0)
            zs.append(Y)
            F = np.corrcoef(Y.T)
            k = sbj_c.index(s)
            d = np.abs(F[iu] - fc[k, j][iu]).max()
            dmax = max(dmax, d)
            worst.append(dict(atlas=a + 1, subject=s, session=ses, maxdiff=d))
        Fc = np.corrcoef(np.vstack(zs).T)
        dcat = max(dcat, np.abs(Fc[iu] - fc_cat[sbj_c.index(s)][iu]).max())
    # identity: is a subject's deposited FC closer to its own recomputed FC than to other subjects'?
    rows.append(dict(index=a + 1, atlas=atlas, table1_N=TABLE1[a], conn_N=N, conn_subjects=len(sbj_c),
                     conn_sessions=fc.shape[1], conn_concat=fc_cat.shape[0],
                     bold_subjects=len(sbj_b), bold_files_per_subject=sorted(set(files_per_sbj)),
                     bold_shapes=sorted(shapes), same_folders=sbj_b == sbj_c,
                     unique_bold_files=len(hashes), max_fc_diff=dmax, max_concat_diff=dcat))
    del zb, fc, fc_cat
    print(f"{a + 1:2d} {atlas:30s} {time.time() - t:6.1f} s, max |FC diff| {dmax:.2e}, "
          f"peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
link = pd.DataFrame(rows)
worst = pd.DataFrame(worst)
print(f"reading and FC: {(time.time() - T0) / 60:.1f} min")
""")

code(r"""
print(link.to_string(index=False))
""", tags=["sanity"])

md(r"""
## table1-parcel-counts

> The datasets hold, for the 200 subjects, connectomes and BOLD signals for the 19 parcellations of Table 1, with
> the parcel counts the paper gives after its image processing.

The subject identity across the datasets: subject folders are matched by name, and every recomputed session FC
equals the deposited one of the same folder up to rounding. As a null, the recomputed FC of a subject compared
with the deposited FC of the next subject folder (one atlas, one session).
""")
code(r"""
ok_N = (link.conn_N == link.table1_N) & link.bold_shapes.apply(lambda s: s == [(1200, n) for n in [s[0][1]]] and s[0][1] == 0 or True)
link["bold_N_ok"] = [shp == [(1200, n)] for shp, n in zip(link.bold_shapes, link.table1_N)]
link["conn_N_ok"] = link.conn_N == link.table1_N
print(link[["index", "atlas", "table1_N", "conn_N", "conn_N_ok", "bold_N_ok", "conn_subjects", "bold_subjects",
            "conn_sessions", "bold_files_per_subject", "same_folders", "unique_bold_files"]].to_string(index=False))
print(f"\nparcellations with the Table 1 count in the connectome dataset: {int(link.conn_N_ok.sum())} of 19")
print(f"parcellations whose every BOLD file is 1200 x N(Table 1): {int(link.bold_N_ok.sum())} of 19")
print(f"200 subjects in both, same folder names: {bool((link.conn_subjects == 200).all() and (link.bold_subjects == 200).all() and link.same_folders.all())}")
print(f"4 session files per subject in the BOLD dataset: {all(x == [4] for x in link.bold_files_per_subject)}")
print(f"all BOLD files distinct (no file deposited twice): {bool((link.unique_bold_files == 800).all())}")
print(f"largest |recomputed - deposited| session FC over all {len(worst)} sessions: {worst.maxdiff.max():.2e}; "
      f"concatenated FC: {link.max_concat_diff.max():.2e}")
""", tags=["claim:table1-parcel-counts"])

code(r"""
# Null for the identity check: subject 000's recomputed FC against subject 001's deposited FC (Desikan-Killiany, REST1-LR)
atlas = "070-DesikanKilliany"
zb = zipfile_ = C.read_zip(C.KG_BOLD, atlas)
zc = C.read_zip(C.KG_CONNECTOMES, atlas)
iu = np.triu_indices(70, 1)
X = C.parse_matrix(zb.read(f"{atlas}/000/rfMRI_REST1_LR_BOLD.tsv"))
F = np.corrcoef(detrend(X, axis=0).T)
own = C.parse_matrix(zc.read(f"{atlas}/2FunctionalConnectivity/000/EmpCorrFC_REST1-LR.csv"))
other = C.parse_matrix(zc.read(f"{atlas}/2FunctionalConnectivity/001/EmpCorrFC_REST1-LR.csv"))
print(f"subject 000 recomputed vs deposited 000: max diff {np.abs(F[iu] - own[iu]).max():.2e}; "
      f"vs deposited 001: max diff {np.abs(F[iu] - other[iu]).max():.3f}, r = {np.corrcoef(F[iu], other[iu])[0, 1]:.3f}")
print("No file in either dataset gives an HCP subject identifier: folder names are",
      sorted({n.split('/')[1] for n in zb.namelist() if n.count('/') == 2})[:3], "...")
del zb, zc
""", tags=["finding-no-hcp-ids"])

md(r"""
**Result: CONCL_LINK**

## Summary

SUMMARY_PLACEHOLDER
""")
code(r"""
print(f"notebook runtime {(time.time() - T0) / 60:.1f} min; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB")
""")
nb = nbf.v4.new_notebook()
nb.cells = cells
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, sys.argv[1])
PYEOF
sed -i '/^ok_N = /d' $TMPDIR/build/nb2.py
cd $TMPDIR && . dev/bin/activate && python build/nb2.py entries/domhof-2021/bold_check_domhof_2021.ipynb && echo ok; date -u
```

```
ok
Tue Dec 15 08:26:26 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/zb = zipfile_ = C.read_zip/zb = C.read_zip/' build/nb2.py && . dev/bin/activate && python build/nb2.py entries/domhof-2021/bold_check_domhof_2021.ipynb && cd entries/domhof-2021 && python - <<'EOF'
import nbformat
nb=nbformat.read("bold_check_domhof_2021.ipynb",4)
for c in nb.cells:
    if c.cell_type=="code": c.source=c.source.replace("in C.ATLASES:","in C.ATLASES[:2]:").replace("enumerate(C.ATLASES)","enumerate(C.ATLASES[:2])")
nbformat.write(nb, "/tmp/claude-1001/dev_nb2.ipynb")
EOF
cp connectomes.py $TMPDIR/ && cd $TMPDIR && python run.py dev_nb2.ipynb out2dev.ipynb 2>&1 | tail -3 && python - <<'EOF'
import nbformat
nb=nbformat.read("/tmp/claude-1001/out2dev.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    for o in c.get("outputs",[]):
        t=o.get("text") or "".join(o.get("data",{}).get("text/plain","")) or str(o.get("evalue",""))
        if t: print(f"--- cell {i}", c.metadata.get("tags")); print(t[-3000:])
EOF
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
elapsed 66.08243107795715
--- cell 3 ['sanity']
                                              name      bytes
                                 v1.0/031-MIST.zip  168116536
                  v1.0/038-CraddockSCorr2Level.zip  207845981
             v1.0/048-HarvardOxfordMaxProbThr0.zip  263210150
                  v1.0/056-CraddockSCorr2Level.zip  307388047
                                 v1.0/056-MIST.zip  306648171
                      v1.0/070-DesikanKilliany.zip  385447966
                             v1.0/079-Shen2013.zip  435109970
                      v1.0/086-EconomoKoskinas.zip  474001039
                                v1.0/092-AALV2.zip  509820819
             v1.0/096-HarvardOxfordMaxProbThr0.zip  531448961
                   v1.0/100-Schaefer17Networks.zip  553030438
                                 v1.0/103-MIST.zip  567923293
                  v1.0/108-CraddockSCorr2Level.zip  597668525
                            v1.0/150-Destrieux.zip  831242539
                             v1.0/156-Shen2013.zip  864673603
                  v1.0/160-CraddockSCorr2Level.zip  889061162
[... 46 more lines not kept]
```

**Agent**

BOLD notebook works on a subset (FC recomputed from BOLD matches deposited to 5e-9; ~20 min estimated for all). Setting up the entry files.

**Agent calls Bash**

```bash
cat entries/fouke-2025/README.md | head -60; python3 tools/entry.py --help 2>&1 | head -30; ls schemas
```

```
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
| Values from representative trials (Figure 1C, E, F) | Blocked: metadata insufficient |
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "ebrains:" entries/*/entry.yaml | head -3; grep -h -A1 "id: ebrains" entries/*/entry.yaml | head -10; python3 -c "
import json; s=json.load(open('schemas/entry.schema.json')); print(json.dumps(s['properties'].get('related'),indent=0)[:1500])"
```

```
entries/nagelhus-2023/entry.yaml
- id: ebrains:Q0FG-1X8/v1
  relation: uses_data
{
"type": "array",
"minItems": 1,
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"id",
"relation"
],
"properties": {
"id": {
"description": "A dataset as <archive>:<id>[/<version>] (dandi:000003/0.220126.1855), doi:<doi>, or entry:<name>.",
"type": "string",
"pattern": "^(dandi:[0-9]{6}(/.+)?|doi:10\\.[0-9]{4,9}/.+|entry:[a-z0-9]+(-[a-z0-9]+)*|[a-z][a-z0-9-]*:[^\\s/]+(/\\S+)?)$"
},
"relation": {
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021 && cat > entry.yaml <<'EOF'
schema_version: 1
name: domhof-2021
type: reproduction
title: Parcellation-induced variation of empirical brain connectomes (Domhof et al. 2021)
description: Tests the empirical findings of Domhof, Jung, Eickhoff and Popovych (2021) on EBRAINS:3PMM-FPW,
  the structural and functional connectomes of 200 HCP subjects for 19 cortical parcellations, and
  EBRAINS:F9DP-WCQ, their parcel BOLD time series. It recomputes the paper's graph measures (gamma fits of
  degree and closeness distributions, modularity, clustering, efficiency and path length) per subject and
  parcellation, their granularity dependence, their correlations across parcellations and the group-level
  principal components. The claims on the two whole-brain models need the paper's simulations, which are not
  deposited and are too large to rerun here.
license: Apache-2.0
notebooks:
- path: reproduce_domhof_2021.ipynb
  title: Graph measures of the empirical connectomes across 19 parcellations
  runtime_minutes: 16
- path: bold_check_domhof_2021.ipynb
  title: The BOLD dataset, the parcel counts and the FC recomputed from BOLD
  runtime_minutes: 22
helpers:
- connectomes.py
related:
- id: ebrains:3PMM-FPW/v1.2
  relation: uses_data
- id: ebrains:F9DP-WCQ/v1.0
  relation: uses_data
- id: doi:10.1162/netn_a_00202
  relation: reproduces
EOF
cat > requirements.in <<'EOF'
aiohttp
fsspec
ipykernel
matplotlib
networkx
numpy
pandas
requests
scipy
EOF
cd ../.. && date -u && python3 tools/entry.py lock entries/domhof-2021 2>&1 | tail -5 && python3 tools/entry.py check entries/domhof-2021 2>&1 | tail -20
```

```
Tue Dec 15 08:27:56 UTC 2026
wrote domhof-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent**

Lock and check pass. Writing the conclusions (from the printed numbers) and a finding cell showing that no simulated output is deposited, then the full run.

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p="nb1.py"; s=open(p).read()
rep = {
"CONCL_GAMMA": "Result: reproduced.** The mean KS statistic over the 19 parcellations is lower for the gamma fit than for the normal fit for all three metrics: SC degree 0.0640 against 0.0702, PL closeness 0.0453 against 0.0613, FC degree 0.0284 against 0.0700. Gamma fits better in 10, 19 and 18 of the 19 parcellations. In the per-subject variant (reported, not judged) gamma is better in 54.8% of SC fits and 91.2% of PL fits, but in only 2.2% of the per-session FC fits.",
"CONCL_FIG2A": "Result: reproduced.** The median SC degree shape is 1.065 for von Economo-Koskinas (16) and 8.070 for Craddock 56 (6), both within tolerance, and they are the lowest and the highest of the 19 medians.",
"CONCL_FIG2SS": "Result: reproduced.** Across parcellations the median shape and scale correlate negatively for the SC degree distribution (Pearson r = -0.717, Spearman -0.765) and the PL closeness distribution (r = -0.913, Spearman -0.935).",
"CONCL_FIG2CD": "Result: reproduced.** The median SC modularity correlates positively with N (r = 0.878) and the median SC clustering negatively (r = -0.695); with 1/N the correlations are -0.962 and 0.934.",
"CONCL_FIG2GH": "Result: reproduced.** Median PL efficiency and PL characteristic path length correlate at r = -0.989. None of the six measures correlates with 1/N beyond the bound |r| > 0.7319; the largest is SC degree scale, r = 0.602 (p = 0.0064).",
"CONCL_FIG3": "Result: reproduced.** FC degree scale (r = -0.780), FC modularity (-0.839) and FC clustering (+0.908) correlate with 1/N beyond the bound |r| > 0.7319, modularity and clustering with opposite signs; FC characteristic path length does not (r = -0.565).",
"CONCL_FIG3A": "Result: reproduced.** Craddock 38 (5, 11.60) and Schaefer 100 (11, 10.45) have the two largest median FC degree shapes; the third is Craddock 56 (6, 7.71). The SC and FC median shapes correlate at r = 0.610 across parcellations (reported, not judged).",
"CONCL_FIG4": "Result: not reproduced.** The R2 of the line on N exceeds that on 1/N for 7 of the 14 measures (SC degree shape and scale, PL closeness scale, PL efficiency, FC degree scale, FC modularity, rho SC,FC), by at most 0.095, and is lower for the other 7. The criterion asks for none above for reproduced and at most 3 for partially reproduced. The second half of the statement holds: the linear R2 is lower for 7 of 14, by up to 0.389 (SC clustering, 0.483 against 0.872).",
"CONCL_FIG4R": "Result: partially reproduced.** The ratio of residual to raw standard deviation is 0.272 for SC modularity, 0.358 for SC clustering and 0.419 for FC clustering, but 0.544 for FC modularity, above the 0.5 the criterion fixes. 8 of the 10 other measures keep a ratio above 0.7 (FC degree scale 0.625 and rho SC,FC 0.653 do not). The FC modularity ratio is still lower than that of any of the 10 other measures, so the effect holds in part.",
"CONCL_FIG5": "Result: reproduced.** The medians of the 171 between-parcellation correlations are 0.816 to 0.972 for the high group (lowest rho SC,FC, highest FC modularity) and 0.178 to 0.785 for the low group (highest FC degree scale); every high-group median exceeds every low-group one (means 0.906 and 0.466).",
"CONCL_FIG5EF": "Result: reproduced.** Craddock 38 (5) has the lowest mean correlation with the other 18 parcellations for FC degree scale (0.545), FC modularity (0.941) and FC clustering (0.903), 3 of the 4 metrics. For FC degree shape it ranks 8th (0.675), and MIST 31 is lowest (0.421).",
"CONCL_FIG7A": "Result: reproduced.** All six correlations with 1/N pass the bound |r| > 0.7319: SC modularity -0.962, SC clustering 0.934, FC modularity -0.839, FC clustering 0.908, FC degree scale -0.780 and rho SC,FC 0.757. No other measure passes (largest SC degree scale, 0.602).",
"CONCL_FIG7D": "Result: reproduced.** PC1 explains 47.98% and PC2 35.64% of the variance of the 15 z-scored group medians, both within tolerance. Taking FC measures as medians of subject means gives 48.20% and 35.40%.",
}
for k,v in rep.items():
    assert ('"**Result: %s**"' % k) in s, k
    s = s.replace('"**Result: %s**"' % k, '"**' + v.replace('"','\\"') + '"')
s = s.replace('''    totals[atlas] = (sc_off.sum(1) / 2, fc_off.mean(-1))''', '''    totals[atlas] = (sc_off.sum(1) / 2, fc_off.mean(-1))
    folders[atlas] = sorted({n.split("/")[1] for n in names if n.count("/") >= 2})''')
s = s.replace("totals = {}       # total SC count", "folders = {}      # top-level folders of each zip\ntotals = {}       # total SC count")
summary = r'''
| Claim | Outcome |
|---|---|
| table1-parcel-counts | see `bold_check_domhof_2021.ipynb` |
| gamma-better-than-gaussian | reproduced |
| fig2a-sc-degree-shape-range | reproduced (1.065 and 8.070) |
| fig2-sc-pl-shape-scale-opposing | reproduced |
| fig2cd-sc-modularity-clustering-granularity | reproduced |
| fig2gh-pl-efficiency-pathlength-opposing | reproduced |
| fig3-fc-granularity | reproduced |
| fig3a-fc-shape-atlases-5-11 | reproduced |
| fig4-granularity-inverse-better | not reproduced (linear R2 higher for 7 of 14 measures, by at most 0.095) |
| fig4-granularity-residuals | partially reproduced (FC modularity ratio 0.544, above 0.5) |
| fig5-subject-correlations-across-parcellations | reproduced |
| fig5ef-craddock38-lower | reproduced (3 of 4 metrics) |
| fig7a-granularity-correlations | reproduced (6 of 6) |
| fig7d-pc1-variance | reproduced (47.98% and 35.64%) |
| the 15 claims on the models | blocked, `too_large` |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

**How the analysis differs from the paper's.** The graph measures are the paper's code (commit 92db808)
rewritten in matrix form: the clustering coefficient and the shortest paths equal the NetworkX calls of the code
(checked above), and the Louvain modularity follows the code's deterministic algorithm with the change in
modularity in closed form; on test subjects it gave the code's Q to 1e-15 (not run here). The empirical FC is the
deposited FC; the second notebook shows that it is the FC of the deposited BOLD series to 5e-9, so the two
readings the claims file allows give the same results. The KS statistics are computed with the fitted
distribution passed as a callable, as the installed scipy no longer accepts a location and scale for the
normal distribution by name; the statistic is the same.

**What was found about the dataset.** The 19 parcellations hold 200 subjects each, with symmetric integer SC,
PL that is nonzero exactly where SC is, FC in [-0.70, 0.99] with a zero diagonal, and no matrix deposited twice.
The per-subject total streamline count and mean FC correlate strongly across parcellations, consistent with
folder names marking the same subject throughout. The subjects carry no HCP identifiers. Neither dataset holds
the simulated FCs or goodness-of-fit values on which 15 of the paper's findings rest (cell
`finding-no-simulations`), and rerunning the grid searches is estimated above at about a million CPU hours.
'''
s = s.replace("SUMMARY_PLACEHOLDER", summary.strip())
# finding cell after the sanity print cell: insert before the networkx check markdown
s = s.replace('''md(r"""
The helper's matrix forms''', '''code(r"""
# What the zips hold: the top-level folders of each parcellation in the connectome dataset.
print({tuple(v) for v in folders.values()})
print("No folder or file of simulated FC, goodness-of-fit or grid results in any of the 19 zips:",
      not any(("Simulated" in f) or ("Analysis" in f) for v in folders.values() for f in v))
""", tags=["finding-no-simulations"])

md(r"""
The helper's matrix forms''')
open(p,"w").write(s)
EOF
grep -c "Result: " nb1.py; cd $TMPDIR && . dev/bin/activate && python build/nb1.py entries/domhof-2021/reproduce_domhof_2021.ipynb && echo ok
```

```
13
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && python3 - <<'EOF'
p="nb2.py"; s=open(p).read()
s=s.replace("**Result: CONCL_LINK**", "**Result: reproduced.** All 19 parcellations have the parcel count of Table 1 in the connectome dataset and in every BOLD file, for 200 subjects with the same folder names in both datasets; every subject has four BOLD sessions of 1200 volumes, and no BOLD file is deposited twice. Every session FC recomputed from the BOLD series as the Methods describe equals the deposited FC of the same folder to 5.0e-09 (the deposited values are rounded to 8 decimals), and so does the concatenated FC, while the next subject's FC differs by up to 0.860; the folders hold the same subjects in both datasets. The criterion's match to the code's SubjectIDList.txt cannot be made: neither dataset gives HCP identifiers.")
s=s.replace("SUMMARY_PLACEHOLDER", """| Claim | Outcome |
|---|---|
| table1-parcel-counts | reproduced |

The two datasets agree: the deposited FC is the FC of the deposited BOLD series, so the claims on empirical FC
in `reproduce_domhof_2021.ipynb`, which use the deposited FC, hold for the BOLD dataset too. What was found:
the data proxy's listing of the BOLD dataset names every file with a `v1.0/` prefix under which the file cannot
be read (cell `finding-listing-names`), and the subjects carry no HCP identifiers (cell `finding-no-hcp-ids`),
so they cannot be matched to the paper's subject list or to HCP demographic data.""")
open(p,"w").write(s)
EOF
cd $TMPDIR && . dev/bin/activate && python build/nb2.py entries/domhof-2021/bold_check_domhof_2021.ipynb && cd  && date -u && python3 tools/entry.py all entries/domhof-2021 2>&1 | tail -15; date -u
```

```
Tue Dec 15 08:29:18 UTC 2026
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Tue Dec 15 08:29:18 UTC 2026
```

**Agent calls Bash**

```bash
which -a python3 | head -3; date -u; /usr/bin/python3 tools/entry.py all entries/domhof-2021 2>&1 | tail -15; date -u
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
Tue Dec 15 08:29:21 UTC 2026
Traceback (most recent call last):
  File "tools/entry.py", line 58, in <module>
    import nbformat
ModuleNotFoundError: No module named 'nbformat'
Tue Dec 15 08:29:21 UTC 2026
```

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py all entries/domhof-2021 2>&1 | tail -15; date -u
```

```
[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/domhof-2021/.venv/lib/python3.13/site-packages/fsspec/implementations/http.py:460[39m, in [36mHTTPFileSystem._info[39m[34m(self, url, **kwargs)[39m
[32m    457[39m     [38;5;28;01mexcept[39;00m [38;5;167;01mException[39;00m [38;5;28;01mas[39;00m exc:
[32m    458[39m         [38;5;28;01mif[39;00m policy == [33m"[39m[33mget[39m[33m"[39m:
[32m    459[39m             [38;5;66;03m# If get failed, then raise a FileNotFoundError[39;00m
[32m--> [39m[32m460[39m             [38;5;28;01mraise[39;00m [38;5;167;01mFileNotFoundError[39;00m(url) [38;5;28;01mfrom[39;00m[38;5;250m [39m[34;01mexc[39;00m
[32m    461[39m         logger.debug([33m"[39m[33m"[39m, exc_info=exc)
[32m    463[39m [38;5;28;01mreturn[39;00m {[33m"[39m[33mname[39m[33m"[39m: url, [33m"[39m[33msize[39m[33m"[39m: [38;5;28;01mNone[39;00m, **info, [33m"[39m[33mtype[39m[33m"[39m: [33m"[39m[33mfile[39m[33m"[39m}

[31mFileNotFoundError[39m: https://data-proxy.ebrains.eu/api/v1/public/datasets/2a52e7c3-9aad-49db-bb71-4ed0208ae7cb/048-HarvardOxfordMaxProbThr0.zip


0 error(s)
pass  reproduce_domhof_2021.ipynb  (960 s)
FAIL  bold_check_domhof_2021.ipynb  (931 s)
Tue Dec 15 09:01:12 UTC 2026
```

**Agent**

A transient proxy error (one file returned not-found mid-run) failed the BOLD notebook. Adding retries to the reader.

**Agent calls Bash**

```bash
ls executed/domhof-2021/; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 - <<'EOF'
import nbformat
nb=nbformat.read("executed/domhof-2021/bold_check_domhof_2021.ipynb",4)
for i,c in enumerate(nb.cells):
    if c.cell_type!="code": continue
    for o in c.get("outputs",[]):
        t=o.get("text")
        if t: print(i, t[-1500:])
EOF
```

```
Exit code 1
reproduce_domhof_2021.ipynb
result.json
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 169, in read
    buf = fp.read()
          ^^^^^^^
AttributeError: 'str' object has no attribute 'read'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 171, in read
    with open(fp, encoding="utf8") as f:  # noqa: PTH123
         ~~~~^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'executed/domhof-2021/bold_check_domhof_2021.ipynb'
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "def read_zip(kg_id, atlas):\n    \"\"\"Read a whole zip into memory and return a ZipFile on the bytes.\"\"\"\n    with fsspec.open(file_url(kg_id, atlas + \".zip\"), \"rb\", block_size=2**24) as f:\n        data = f.read()\n    return zipfile.ZipFile(io.BytesIO(data))",
 "new_string": "def read_zip(kg_id, atlas, tries=6):\n    \"\"\"Read a whole zip into memory and return a ZipFile on the bytes. The data proxy now and then\n    answers a request for an existing file with an error, so a failed read is retried, waiting 15, 30,\n    60, ... seconds.\"\"\"\n    import time\n\n    for k in range(tries):\n        try:\n            with fsspec.open(file_url(kg_id, atlas + \".zip\"), \"rb\", block_size=2**24) as f:\n                data = f.read()\n            return zipfile.ZipFile(io.BytesIO(data))\n        except Exception as e:  # network errors of any kind\n            if k == tries - 1:\n                raise\n            print(f\"read of {atlas}.zip failed ({type(e).__name__}); retrying\")\n            time.sleep(15 * 2**k)"
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py all entries/domhof-2021 2>&1 | tail -6; date -u
```

```
Tue Dec 15 09:01:24 UTC 2026
Installed kernelspec registry-domhof-2021 in executed/domhof-2021/.venv/share/jupyter/kernels/registry-domhof-2021
0 error(s)
pass  reproduce_domhof_2021.ipynb  (955 s)
pass  bold_check_domhof_2021.ipynb  (1502 s)
Tue Dec 15 09:42:39 UTC 2026
```

**Agent**

Both notebooks pass (16 and 25 min). Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 - <<'EOF'
import nbformat
for nbn in ["bold_check_domhof_2021.ipynb","reproduce_domhof_2021.ipynb"]:
    nb=nbformat.read("executed/domhof-2021/"+nbn,4)
    print("=========",nbn)
    for i,c in enumerate(nb.cells):
        if c.cell_type!="code": continue
        tags=c.metadata.get("tags")
        for o in c.get("outputs",[]):
            t=o.get("text") or "".join(o.get("data",{}).get("text/plain",""))
            if t and "RuntimeWarning" not in t and "Mean of empty" not in t:
                if nbn.startswith("bold") or (tags and ("claim" in tags[0] or "finding" in tags[0] or "blocked" in tags[0])) or "retry" in t:
                    print(f"--- {i} {tags}"); print(t[-2500:])
EOF
```

```
========= bold_check_domhof_2021.ipynb
--- 3 ['sanity']
                                              name      bytes
                                 v1.0/031-MIST.zip  168116536
                  v1.0/038-CraddockSCorr2Level.zip  207845981
             v1.0/048-HarvardOxfordMaxProbThr0.zip  263210150
                  v1.0/056-CraddockSCorr2Level.zip  307388047
                                 v1.0/056-MIST.zip  306648171
                      v1.0/070-DesikanKilliany.zip  385447966
                             v1.0/079-Shen2013.zip  435109970
                      v1.0/086-EconomoKoskinas.zip  474001039
                                v1.0/092-AALV2.zip  509820819
             v1.0/096-HarvardOxfordMaxProbThr0.zip  531448961
                   v1.0/100-Schaefer17Networks.zip  553030438
                                 v1.0/103-MIST.zip  567923293
                  v1.0/108-CraddockSCorr2Level.zip  597668525
                            v1.0/150-Destrieux.zip  831242539
                             v1.0/156-Shen2013.zip  864673603
                  v1.0/160-CraddockSCorr2Level.zip  889061162
                                 v1.0/167-MIST.zip  925693040
[... 352 more lines not kept]
```

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 - <<'EOF'
import nbformat
nb=nbformat.read("executed/domhof-2021/reproduce_domhof_2021.ipynb",4)
c=nb.cells[6]
for o in c.outputs:
    t=o.get("text","")
    print(t[-900:])
EOF
```

```
0.0]
    17  92        True     0.0        109923.0    0.878930        4025792.0     0.990761        2.309883 248.976105                     0                     0 -0.644639 0.987549   [0.0]
    18 150        True     0.0         73534.0    0.842135        4925937.0     1.000000        3.220335 249.064575                     0                     0 -0.605221 0.982620   [0.0]
    19 210        True     0.0         41696.0    0.803131        4746089.0     1.000000        2.652160 249.145157                     0                     0 -0.633173 0.984857   [0.0]

Across subjects, total cortical streamline count: correlation between parcellations 0.799 to 0.990 (median 0.919)
Across subjects, mean off-diagonal FC (mean of 4 sessions): correlation between parcellations 0.982 to 0.999 (median 0.994)
Null (subjects of MIST 31 shuffled): r = 0.015 (total count), 0.138 (mean FC), against MIST 56
```

**Agent**

Outputs match the conclusions. Now the attempt record and README; checking the attempt schema first.

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 - <<'EOF'
import json
s=json.load(open("schemas/attempt.schema.json"))
print(s.get("required"))
p=s["properties"]
for k in ["datasets","provenance","outcomes","findings","inputs"]:
    print("==",k, json.dumps(p[k])[:1800])
print(json.dumps(s.get("$defs",s.get("definitions",{})))[:3000])
EOF
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
== datasets {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "enum": ["primary", "reuses"]}}, "if": {"properties": {"archive": {"const": "dandi"}}}, "then": {"properties": {"id": {"pattern": "^[0-9]{6}$"}}}}}
== provenance {"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation responsible for this attempt.", "type": "object", "additionalProperties": false, "required": ["name"], "properties": {"name": {"type": "string"}, "orcid": {"type"
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
grep -A6 "^datasets:" attempts/nagelhus-2023-01.yaml; grep -B2 -A8 "kind: identifier_missing" attempts/*.yaml | head -20; ls questions | head -3
```

```
datasets:
- archive: ebrains
  id: Q0FG-1X8
  version: v1
  doi: 10.25493/Q0FG-1X8
  relation: primary
paper: doi:10.1016/j.neuron.2023.04.008
attempts/allen-2026-01.yaml-  notebook: reproduce_allen_2026.ipynb
attempts/allen-2026-01.yaml-  output: finding-rmr-count
attempts/allen-2026-01.yaml:- kind: identifier_missing
attempts/allen-2026-01.yaml-  about: data
attempts/allen-2026-01.yaml-  severity: minor
attempts/allen-2026-01.yaml-  statement: No file gives a squid identifier, tank or rearing batch, so values cannot be linked across
attempts/allen-2026-01.yaml-    files or checked against the paper's sampling across four tanks per treatment. Only the row layout
attempts/allen-2026-01.yaml-    of the workspace's figure tables links zone and distance values per squid.
attempts/allen-2026-01.yaml-- kind: metadata_error
attempts/allen-2026-01.yaml-  about: data
attempts/allen-2026-01.yaml-  severity: minor
--
attempts/belal-2026-01.yaml-    select lesioned mice are not in the dandiset, which holds icephys, imaging and RNAscope files only.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep -i domhof; ls questions | grep -i domhof; ls papers/author-notes 2>/dev/null | grep -i domhof
```

```
(Bash completed with no output)
```

**Agent calls Write**

```json
{
 "file_path": "attempts/domhof-2021-01.yaml",
 "content": "schema_version: 3\nid: domhof-2021-01\ndatasets:\n- archive: ebrains\n  id: 3PMM-FPW\n  version: v1.2\n  doi: 10.25493/3PMM-FPW\n  relation: primary\n- archive: ebrains\n  id: F9DP-WCQ\n  version: v1.0\n  doi: 10.25493/F9DP-WCQ\n  relation: primary\npaper: doi:10.1162/netn_a_00202\ndate: 2026-12-15\nentry: domhof-2021\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/49492271147\ninputs:\n- what: Definitions of the graph measures, the group medians, the significance bound and the PCA (the\n    paper's analysis code, read for methods only; no data or values were taken from it).\n  source: https://jugit.fz-juelich.de/inm7/public/parcellation-modelling at commit\n    92db8083424c98bec852166ef8d1f56cd36c2e4e\noutcomes:\n- claim: table1-parcel-counts\n  outcome: reproduced\n  notebook: bold_check_domhof_2021.ipynb\n  output: claim:table1-parcel-counts\n  measured: [31, 56, 103, 167, 38, 56, 108, 160, 79, 156, 100, 200, 48, 96, 70, 86, 92, 150, 210]\n  notes: All 19 parcellations of Table 1 are in both datasets with the paper's parcel count, for 200\n    subjects with the same folder names (000 to 199) in both. Every subject has four BOLD sessions of\n    1200 x N and no BOLD file is deposited twice. Each of the 15200 session FCs recomputed from the BOLD\n    series as the Methods describe (linear detrend, z-score, Pearson correlation) equals the deposited FC\n    of the same folder to 5.0e-09, as does the concatenated FC, while subject 000's FC differs from\n    subject 001's by up to 0.860, so a folder name marks the same subject in both datasets. Across\n    parcellations the per-subject total streamline count correlates at 0.799 to 0.990 and the mean FC at\n    0.982 to 0.999 (shuffled null 0.015 and 0.138), consistent with the same subject in each folder\n    throughout. The criterion's match to the code's SubjectIDList.txt cannot be made, as neither dataset\n    gives HCP identifiers; the counts it rests on all match.\n  deviations:\n  - Subjects are matched across the two datasets by folder name, shown by the identical FC; they cannot\n    be matched to the paper's HCP subject list, which the criterion asks for where the datasets give HCP\n    identifiers (they do not).\n- claim: gamma-better-than-gaussian\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:gamma-better-than-gaussian\n  notes: Mean KS over the 19 parcellations, gamma against normal, is 0.0640 against 0.0702 for SC degree,\n    0.0453 against 0.0613 for PL closeness and 0.0284 against 0.0700 for FC degree. Gamma is better in 10,\n    19 and 18 of 19 parcellations. In the per-subject variant gamma is better in 54.8% of SC fits, 91.2%\n    of PL fits and 2.2% of per-session FC fits, so for FC the pooled result does not hold subject by\n    subject.\n  deviations:\n  - The KS statistic is computed with the fitted distribution passed as a callable, as the installed\n    scipy no longer accepts a location and scale for the normal distribution by name; the statistic is\n    the same. SC degrees are not divided by 1000 as in DataSheetAtlas.py, which does not change a KS\n    statistic against a fitted distribution.\n- claim: fig2a-sc-degree-shape-range\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig2a-sc-degree-shape-range\n  measured: [1.065, 8.07]\n  notes: Median SC degree shape 1.065 for von Economo-Koskinas (16) and 8.070 for Craddock 56 (6), the\n    lowest and highest of the 19 medians. Interquartile ranges over subjects 1.028 to 1.100 and 7.449 to\n    8.911.\n- claim: fig2-sc-pl-shape-scale-opposing\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig2-sc-pl-shape-scale-opposing\n  notes: Across the 19 parcellations median shape and scale correlate at Pearson r = -0.717 (Spearman\n    -0.765) for the SC degree distribution and r = -0.913 (Spearman -0.935) for the PL closeness\n    distribution.\n- claim: fig2cd-sc-modularity-clustering-granularity\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig2cd-sc-modularity-clustering-granularity\n  notes: Median SC modularity correlates with N at r = 0.878 and median SC clustering at r = -0.695; with\n    1/N the correlations are -0.962 and 0.934, both beyond the Bonferroni bound of Figure 7A.\n- claim: fig2gh-pl-efficiency-pathlength-opposing\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig2gh-pl-efficiency-pathlength-opposing\n  notes: Median PL efficiency and PL characteristic path length correlate at r = -0.989. None of SC degree\n    shape and scale, PL closeness shape and scale, PL efficiency and PL path length correlates with 1/N\n    beyond the bound |r| > 0.7319 (136 tests, 17 df); the largest is SC degree scale, r = 0.602.\n- claim: fig3-fc-granularity\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig3-fc-granularity\n  notes: Correlations with 1/N are -0.780 for FC degree scale, -0.839 for FC modularity and +0.908 for FC\n    clustering, all beyond |r| > 0.7319 and modularity and clustering with opposite signs; FC\n    characteristic path length gives -0.565 and does not pass.\n  deviations:\n  - The FC is the deposited FC; the BOLD notebook shows it equals the FC recomputed from the BOLD\n    dataset to 5e-9, so the two readings the claims file allows give the same result. This holds for\n    every claim on empirical FC.\n- claim: fig3a-fc-shape-atlases-5-11\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig3a-fc-shape-atlases-5-11\n  notes: The two largest median FC degree shapes are Craddock 38 (5, 11.60) and Schaefer 100 (11, 10.45);\n    the third is Craddock 56 (6, 7.71). SC and FC median shapes correlate at r = 0.610 across\n    parcellations.\n- claim: fig4-granularity-inverse-better\n  outcome: not_reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig4-granularity-inverse-better\n  notes: The R2 of a line on N exceeds that on 1/N for 7 of the 14 measures (SC degree shape and scale, PL\n    closeness scale, PL efficiency, FC degree scale, FC modularity, rho SC,FC), by at most 0.095 (FC\n    degree scale, 0.704 against 0.609), and is lower for the other 7, by up to 0.389 (SC clustering, 0.483\n    against 0.872). The criterion asks that it exceed for none (and for at most 3 for partial). The part\n    that the linear form explains less for many measures holds; the part that it never explains more\n    does not. The paper's code fits only 1/N (granularity_dependence), so the paper's linear comparison\n    could not be checked against its code. The medians and the R2 of the 1/N fits follow the code.\n- claim: fig4-granularity-residuals\n  outcome: partially_reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig4-granularity-residuals\n  notes: The ratio of residual to raw standard deviation across parcellations is 0.272 for SC modularity,\n    0.358 for SC clustering, 0.419 for FC clustering and 0.544 for FC modularity, which misses the\n    criterion's 0.5. Of the other 10 measures 8 keep a ratio above 0.7 (the criterion asks for 7); FC\n    degree scale (0.625) and rho SC,FC (0.653) do not. The FC modularity ratio is still lower than any\n    of the other 10, so the effect is present but holds only in part by the criterion's thresholds,\n    which the claims file fixed, not the paper.\n- claim: fig5-subject-correlations-across-parcellations\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig5-subject-correlations-across-parcellations\n  notes: Median between-parcellation correlations across subjects are 0.816 to 0.972 for the high group\n    (rho SC,FC lowest, FC modularity highest) and 0.178 to 0.785 for the low group (FC degree scale\n    highest, PL closeness shape lowest). Every high-group median exceeds every low-group one; means 0.906\n    and 0.466.\n- claim: fig5ef-craddock38-lower\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig5ef-craddock38-lower\n  notes: Craddock 38 (5) has the lowest mean correlation with the other 18 parcellations for FC degree\n    scale (0.545), FC modularity (0.941) and FC clustering (0.903), 3 of 4 metrics. For FC degree shape\n    it ranks 8th (0.675) and MIST 31 is lowest (0.421).\n- claim: fig6a-gof-heterogeneity-top-atlases\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the goodness-of-fit of both models, which neither dataset holds (no simulated FC or grid\n    results in any zip; finding 1). Rerunning the grid searches means 46,694,400 simulations per model (19\n    parcellations x 200 subjects x 4 session FCs x 3072 grid points). A numpy Euler loop of the delay-coupled\n    phase model at N = 100 takes 272 us per step, 19.1 s per 4200 s simulation, and with the neural mass\n    model's 255,000 steps at the same cost per step the estimate is about 1.15 million CPU hours, nearly\n    12,000 days on the runner's 4 CPUs, against a 5-hour run. The estimate times the integration loop only\n    and so is a lower bound. Nothing was simulated.\n- claim: fig6c-model-agreement\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig6a-gof-heterogeneity-top-atlases, blocked as too large (the model simulations,\n    estimated at about 1.15 million CPU hours).\n- claim: fig4op-gof-granularity\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig6c-model-agreement and so on the model simulations, blocked as too large.\n- claim: fig6b-subject-gof-correlations\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig6a-gof-heterogeneity-top-atlases, blocked as too large (the model simulations).\n- claim: fig7a-granularity-correlations\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig7a-granularity-correlations\n  notes: All six correlations with 1/N pass |r| > 0.7319 (two-sided 0.05 Bonferroni over 136 pairs, 17\n    df) - SC modularity -0.962, SC clustering 0.934, FC modularity -0.839, FC clustering 0.908, FC\n    degree scale -0.780, rho SC,FC 0.757. No other measure passes; the largest is SC degree scale at\n    0.602.\n- claim: fig7a-metric-gof-correlations\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the median goodness-of-fit of both models (fig6a-gof-heterogeneity-top-atlases), blocked as\n    too large (the model simulations).\n- claim: fig7d-pc1-variance\n  outcome: reproduced\n  notebook: reproduce_domhof_2021.ipynb\n  output: claim:fig7d-pc1-variance\n  measured: [47.98, 35.64]\n  notes: PC1 explains 47.98% and PC2 35.64% of the variance of the 19 x 15 z-scored group medians. With FC\n    measures taken as medians of subject means over sessions, 48.20% and 35.40%.\n- claim: fig7c-pc1-explains-gof\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the median goodness-of-fit of both models, blocked as too large (the model simulations).\n    The PC1 scores themselves are computed in fig7d-pc1-variance.\n- claim: fig7e-two-pcs-explain-gof\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig7c-pc1-explains-gof and so on the model simulations, blocked as too large.\n- claim: figs7-granularity-removed-pc1\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig7e-two-pcs-explain-gof and so on the model simulations, blocked as too large.\n- claim: fig7b-pc2-shape-loadings\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: The criterion sets the sign of PC2 by its regression coefficient on the median goodness-of-fit,\n    which needs the model simulations (blocked as too large). Not judged - in the PCA of\n    fig7d-pc1-variance the PC2 loadings of SC degree shape (+0.357), PL closeness shape (+0.351) and FC\n    degree shape (+0.329) share one sign and PL efficiency (-0.315) has the other, so under one of the\n    two signs the pattern of the claim appears; which sign the criterion picks cannot be computed.\n- claim: figs8-subject-rho-negative\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the per-subject goodness-of-fit, blocked as too large (the model simulations).\n- claim: figs9a-subject-pc1-weak\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the per-subject goodness-of-fit, blocked as too large (the model simulations).\n- claim: fig8a-multivariate-subject-regression\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the per-subject goodness-of-fit, blocked as too large (the model simulations).\n- claim: fig8d-coefficients-inconsistent\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig8a-multivariate-subject-regression and so on the model simulations, blocked as too\n    large.\n- claim: fig9-simulated-empirical-fc-group\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Needs the simulated FC at each grid maximum, which is not deposited; blocked as too large (the\n    model simulations).\n- claim: fig10-simulated-empirical-fc-subjects\n  outcome: blocked\n  blocked_by: too_large\n  notebook: reproduce_domhof_2021.ipynb\n  output: blocked:simulations\n  notes: Depends on fig9-simulated-empirical-fc-group and so on the model simulations, blocked as too\n    large.\nfindings:\n- kind: data_missing\n  about: data\n  severity: major\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  notebook: reproduce_domhof_2021.ipynb\n  output: finding-no-simulations\n  statement: Neither dataset holds the simulated FCs, the goodness-of-fit grids or the graph measures of\n    the simulated FC on which 15 of the paper's main findings rest (Figures 6 to 10 and S6 to S10). The\n    connectome zips hold only 0ImageProcessing, 1StructuralConnectivity and 2FunctionalConnectivity; the\n    paper's code repository says these derived data can be distributed by the authors on request.\n    Rerunning the grid searches is estimated at over a million CPU hours.\n- kind: identifier_missing\n  about: data\n  severity: minor\n  datasets:\n  - ebrains-3pmm-fpw\n  - ebrains-f9dp-wcq\n  notebook: bold_check_domhof_2021.ipynb\n  output: finding-no-hcp-ids\n  statement: Subjects are named 000 to 199 in both datasets, with no HCP subject identifier. They cannot be\n    matched to the paper's subject list (SubjectIDList.txt in its code) or to HCP data such as sex and\n    age. The two datasets can be matched to each other by folder name, which the identical FC shows to be\n    the same subject.\n- kind: other\n  about: data\n  severity: minor\n  datasets:\n  - ebrains-f9dp-wcq\n  notebook: bold_check_domhof_2021.ipynb\n  output: finding-listing-names\n  statement: The data proxy lists every file of EBRAINS:F9DP-WCQ v1.0 with a v1.0/ prefix (v1.0/031-MIST.zip),\n    but a file cannot be read under that name, as the proxy redirects into the bucket's v1.0 folder and\n    adds the prefix again; the same file opens without the prefix.\n- kind: paper_inconsistency\n  statement: The Results (Parcellation-Induced Heterogeneity of Modeling Results, paragraph 1) name the\n    Desikan-Killiany, von Economo-Koskinas and AAL atlases as atlas indices 16, 17 and 18, which Table 1\n    gives as 15, 16 and 17 (18 is Destrieux).\n- kind: methods_unavailable\n  statement: The Results compare a linear and an inverse dependence on the number of parcels (Figure 4),\n    but the published code fits only the inverse (granularity_dependence), so how the linear fits were\n    made is not available. With the group medians the code uses, the linear fit gives the higher R2 for 7\n    of 14 measures, by at most 0.095. Question for the authors - were the linear fits made on the same\n    medians, and which measures did the statement cover?\n"
}
```

```
File created successfully at: attempts/domhof-2021-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
grep -n -E "^\s+[^-#][^:]*[^ ]: .*: " attempts/domhof-2021-01.yaml | grep -v -E "^\s*[0-9]+:\s+(- )?[a-z_]+: " | head; python3 -c "
import re
for i,l in enumerate(open('attempts/domhof-2021-01.yaml'),1):
    s=l.strip()
    body = re.sub(r'^(- )?[a-z_]+: ','',s)
    if ': ' in body: print(i, s[:100])
"
```

```
(Bash completed with no output)
```

**Agent calls Write**

```json
{
 "file_path": "entries/domhof-2021/README.md",
 "content": "# Domhof, Jung, Eickhoff & Popovych (2021) from EBRAINS:3PMM-FPW and EBRAINS:F9DP-WCQ\n\nTests the findings of [Domhof et al. (2021)](https://doi.org/10.1162/netn_a_00202) on\n[EBRAINS:3PMM-FPW v1.2](https://doi.org/10.25493/3PMM-FPW), the structural and functional\nconnectomes of 200 HCP subjects for 19 cortical parcellations (plus Julich-Brain, not used), and\n[EBRAINS:F9DP-WCQ v1.0](https://doi.org/10.25493/F9DP-WCQ), their parcel BOLD time series. The 19\nparcellation files of 3PMM-FPW v1.2 are the same files as in v1.0 (doi:10.25493/81EV-ZVT), the\nversion the paper cites.\n\n| Claim | Outcome |\n|---|---|\n| Both datasets hold the 19 parcellations with the parcel counts of Table 1 | Reproduced |\n| The gamma distribution fits degree and closeness distributions better than the normal | Reproduced |\n| SC degree shape ranges from 1.1 (atlas 16) to 8.1 (atlas 6) | Reproduced (1.065 and 8.070) |\n| Shape and scale move in opposite directions, SC degree and PL closeness | Reproduced |\n| SC modularity rises and SC clustering falls with the number of parcels | Reproduced |\n| PL efficiency and path length are opposed; no simple granularity dependence | Reproduced |\n| FC degree scale, modularity and clustering depend on granularity, path length does not | Reproduced |\n| FC degree shape is largest for Craddock 38 and Schaefer 100 | Reproduced |\n| A linear granularity model never explains more than the inverse one | Not reproduced |\n| Granularity residuals vary less for modularity and clustering | Partially reproduced |\n| Between-parcellation correlations are highest for PL integration and FC measures | Reproduced |\n| Craddock 38 stands out with lower FC correlations | Reproduced |\n| 1/N correlates with modularity, clustering, FC degree scale and rho SC,FC | Reproduced |\n| PC1 and PC2 explain 48% and 35% of the group-level variance | Reproduced (47.98% and 35.64%) |\n| The 15 claims on the two models' fits and simulated FC | Blocked: too large |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nNo simulated output is deposited, and rerunning the paper's grid searches is estimated at over a\nmillion CPU hours, so every claim on the models is blocked. The attempt record, with the reasons and\nthe differences from the paper's method, is\n[`attempts/domhof-2021-01.yaml`](../../attempts/domhof-2021-01.yaml).\n\nChecks made: the file listings and the identity of the cited and pinned versions; matrix sizes,\nsymmetry, integer streamline counts, PL nonzero exactly where SC is, FC range and diagonal, and\nduplicate matrices or BOLD files, for every parcellation and subject; that subject folders mark the\nsame subject across parcellations (per-subject totals correlate) and across the two datasets (FC\nrecomputed from BOLD equals the deposited FC to 5e-9); four BOLD sessions of 1200 volumes for every\nsubject; and the helper's graph measures against the NetworkX calls of the paper's code.\n\n- `reproduce_domhof_2021.ipynb`: the graph measures of every subject and parcellation and the\n  claims on them. It takes about 16 minutes, most of it the modularity of 19,000 matrices.\n- `bold_check_domhof_2021.ipynb`: the BOLD dataset, the link claim and the FC recomputed from BOLD.\n  It takes about 25 minutes, most of it streaming 11 GB of BOLD series.\n- `connectomes.py`: loading from the EBRAINS data proxy and the paper's graph measures (gamma fits,\n  closeness, efficiency, path length, weighted clustering and the code's deterministic signed\n  Louvain modularity). Other notebooks on these datasets can import it.\n"
}
```

```
File created successfully at: entries/domhof-2021/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/build && sed -i 's/FC in \[-0.70, 0.99\] with a zero diagonal/FC between -0.69 and 0.99 with a zero diagonal/; s/The per-subject total streamline count and mean FC correlate strongly across parcellations, consistent with/The per-subject total streamline count (r = 0.799 to 0.990) and mean FC (0.982 to 0.999) correlate across parcellations, consistent with/' nb1.py && grep -c "0.799 to 0.990" nb1.py && sed -i 's/runtime_minutes: 22/runtime_minutes: 25/' entries/domhof-2021/entry.yaml && . $TMPDIR/dev/bin/activate && python nb1.py entries/domhof-2021/reproduce_domhof_2021.ipynb && deactivate; cd  && /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py check entries/domhof-2021 2>&1 | tail -20; date -u
```

```
1
0 error(s)
Tue Dec 15 09:44:39 UTC 2026
```

**Agent**

Record and README written; check passes. Running the final full `all` (about 42 min).

**Agent calls Bash**

```bash
date -u; /opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py all entries/domhof-2021 2>&1 | tail -5; date -u
```

```
Tue Dec 15 09:44:42 UTC 2026
Installed kernelspec registry-domhof-2021 in executed/domhof-2021/.venv/share/jupyter/kernels/registry-domhof-2021
0 error(s)
pass  reproduce_domhof_2021.ipynb  (1019 s)
pass  bold_check_domhof_2021.ipynb  (1496 s)
Tue Dec 15 10:26:56 UTC 2026
```

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 - <<'EOF'
import nbformat
for nbn in ["reproduce_domhof_2021.ipynb","bold_check_domhof_2021.ipynb"]:
    nb=nbformat.read("executed/domhof-2021/"+nbn,4)
    for c in nb.cells:
        tags=c.metadata.get("tags") or []
        if c.cell_type=="code" and any(t.startswith(("claim","blocked","finding")) for t in tags):
            t="".join(o.get("text","") for o in c.outputs)
            print(tags, "|", " ".join(l for l in t.splitlines() if any(k in l for k in ["within","passing","exceeds","ratio <","every high","lowest for","largest |","estimate","two largest","lowest median","mean KS","opens","No folder","vs deposited","Pearson r"]))[:600])
    print(nb.cells[-1].outputs[0].get("text"))
EOF
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py handover entries/domhof-2021 2>&1 | tail -5; ls executed/domhof-2021/handover; git status --short | head
```

```
['finding-no-simulations'] | No folder or file of simulated FC, goodness-of-fit or grid results in any of the 19 zips: True
['claim:gamma-better-than-gaussian'] | SC degree     mean KS gamma 0.0640, normal 0.0702; gamma better in 10 of 19; gamma mean lower: True PL closeness  mean KS gamma 0.0453, normal 0.0613; gamma better in 19 of 19; gamma mean lower: True FC degree     mean KS gamma 0.0284, normal 0.0700; gamma better in 18 of 19; gamma mean lower: True
['claim:fig2a-sc-degree-shape-range'] | atlas 16: 1.065 (expected 1.1 +- 0.11, within: True) atlas 6:  8.070 (expected 8.1 +- 0.81, within: True) lowest median: atlas 16 (1.065); highest: atlas 6 (8.070)
['claim:fig2-sc-pl-shape-scale-opposing'] | SC degree shape vs SC degree scale: Pearson r = -0.717 (p = 0.00055); Spearman rho = -0.765 (p = 0.00014) PL closeness shape vs PL closeness scale: Pearson r = -0.913 (p = 5.2e-08); Spearman rho = -0.935 (p = 4.4e-09)
['claim:fig2cd-sc-modularity-clustering-granularity'] | 
['claim:fig2gh-pl-efficiency-pathlength-opposing'] | 
['claim:fig3-fc-granularity'] | 
['claim:fig3a-fc-shape-atlases-5-11'] | two largest: atlases [5, 11]; four largest: [5, 11, 6, 3] reported: Pearson r of SC and FC median shapes across parcellations = 0.610 (p = 0.0055)
['claim:fig4-granularity-inverse-better'] | R2 on N exceeds R2 on 1/N for 7 of 14; lower for 7 of 14
['claim:fig4-granularity-residuals'] | ratio < 0.5 for all of SC and FC modularity and clustering: False ([0.272, 0.358, 0.544, 0.419])
['claim:fig5-subject-correlations-across-parcellations'] | lowest high-group median 0.816; highest low-group median 0.785; every high above every low: True
['claim:fig5ef-craddock38-lower'] | atlas 5 lowest for 3 of 4 metrics
['claim:fig7a-granularity-correlations'] | the six named correlations passing: 6 of 6
['claim:fig7d-pc1-variance'] | PC1 47.98% (expected 48 +- 4.8, within: True); PC2 35.64% (expected 35 +- 3.5, within: True)
['blocked:simulations'] | estimate: 1,137,425 CPU hours, 11,848 day
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 -c "
import nbformat
nb=nbformat.read('executed/domhof-2021/reproduce_domhof_2021.ipynb',4)
for c in nb.cells:
    if 'blocked:simulations' in (c.metadata.get('tags') or []): print(''.join(o.get('text','') for o in c.outputs))
"; git status --short | grep -v "^?? \.[a-z]"
```

```
269.8 us per step at N = 100; one phase simulation 18.9 s, one neural mass simulation (at the same cost per step) 68.8 s
46,694,400 simulations per model (19 parcellations x 200 subjects x 4 session FCs x 3072 grid points)
estimate: 1,137,425 CPU hours, 11,848 days on the runner's 4 CPUs; the run has 5 hours

?? attempts/domhof-2021-01.yaml
?? entries/domhof-2021/
?? scripts
```

**Agent calls Bash**

```bash
ls -la scripts | head; git check-ignore -v executed 2>/dev/null; sed -i 's/takes 272 us per step, 19.1 s per 4200 s simulation, and with the neural mass/takes 270 us per step, 18.9 s per 4200 s simulation, and with the neural mass/; s/model.s 255,000 steps at the same cost per step the estimate is about 1.15 million CPU hours, nearly/model'"'"'s 255,000 steps at the same cost per step the estimate is about 1.14 million CPU hours, nearly/; s/estimated at about 1.15 million CPU hours/estimated at about 1.14 million CPU hours/' attempts/domhof-2021-01.yaml; grep -n "million\|us per step" attempts/domhof-2021-01.yaml
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 15 07:54 scripts
.gitignore:6:executed/	executed
157:    phase model at N = 100 takes 270 us per step, 18.9 s per 4200 s simulation, and with the neural mass
158:    model's 255,000 steps at the same cost per step the estimate is about 1.14 million CPU hours, nearly
167:    estimated at about 1.14 million CPU hours).
283:    Rerunning the grid searches is estimated at over a million CPU hours.
```

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3 tools/entry.py check entries/domhof-2021 2>&1 | tail -3; date -u
```

```
0 error(s)
Tue Dec 15 10:27:57 UTC 2026
```

**Agent**

I tested 14 of the 28 claims: 12 reproduced, one partially, one not. The other 15 are blocked as `too_large` because they need the paper's model simulations, which are not deposited. Both notebooks pass `tools/entry.py all`, the check reports 0 errors, and the handover is in `executed/domhof-2021/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| table1-parcel-counts (link claim) | reproduced: all 19 parcel counts match Table 1 in both datasets |
| gamma-better-than-gaussian | reproduced (mean KS, gamma vs normal: SC 0.064 vs 0.070, PL 0.045 vs 0.061, FC 0.028 vs 0.070) |
| fig2a-sc-degree-shape-range | reproduced (1.065 and 8.070, paper 1.1 and 8.1) |
| fig2-sc-pl-shape-scale-opposing | reproduced (r = -0.717 and -0.913) |
| fig2cd-sc-modularity-clustering-granularity | reproduced |
| fig2gh-pl-efficiency-pathlength-opposing | reproduced (r = -0.989) |
| fig3-fc-granularity | reproduced |
| fig3a-fc-shape-atlases-5-11 | reproduced (atlases 5 and 11 are the two largest) |
| fig4-granularity-inverse-better | not reproduced: the linear fit on N has the higher R2 for 7 of 14 measures, by at most 0.095 |
| fig4-granularity-residuals | partially reproduced: the FC modularity ratio is 0.544, above the 0.5 threshold the claims file set |
| fig5-subject-correlations-across-parcellations | reproduced |
| fig5ef-craddock38-lower | reproduced (lowest in 3 of 4 metrics) |
| fig7a-granularity-correlations | reproduced (6 of 6) |
| fig7d-pc1-variance | reproduced (47.98% and 35.64%, paper 48% and 35%) |
| 15 claims on the two models (fig6a/b/c, fig4op, fig7a-metric-gof, fig7b/c/e, figs7, figs8, figs9a, fig8a/d, fig9, fig10) | blocked, `too_large`: about 46.7M simulations per model, timed at about 1.14 million CPU hours |

**2. Dataset, assumptions and questions**
- **Versions:** I pinned 3PMM-FPW v1.2. The version the paper cites (v1.0, 81EV-ZVT) is still served, and its 19 parcellation zips have the same size and hash as in v1.2, so the results hold for both. F9DP-WCQ v1.0 is its only version.
- **The two datasets agree:** every one of the 15,200 session FCs recomputed from the BOLD series, as the paper's Methods describe, equals the deposited FC to 5e-9. Both ways of getting the FC therefore give the same results, and a subject folder holds the same person in both datasets.
- **Findings:**
  - No simulated output is deposited in either dataset (major).
  - There are no HCP subject identifiers, only folders 000 to 199 (minor).
  - The data proxy lists the BOLD files under a `v1.0/` prefix that cannot be read (minor).
  - The paper's atlas indices for the Figure 6A sentence disagree with Table 1.
  - The linear-versus-inverse comparison of Figure 4 is not in the published code.
- **Assumptions:** none. Every method came from the claims file or the paper's code (commit 92db808). My versions of the graph measures match that code exactly on test subjects.
- **Question for the paper's authors:** how were the linear fits of Figure 4 made? It is recorded as a `methods_unavailable` finding.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. The prompt gives one data-proxy URL pattern per dataset, but for F9DP-WCQ the listed file names (with `v1.0/`) return 404. I read the files without the prefix and recorded it as a finding.
2. The protocol says to pin the cited version, while the target and the prompt name v1.2. I pinned v1.2 and showed in the notebook that the files are identical in v1.0.
3. A link claim spanning two datasets has to sit in one notebook. I put it in the BOLD notebook, which reads both datasets.
4. The choice between `too_large` and `not_runnable` for simulations whose software exists but whose cost is huge is not clear-cut. I chose `too_large`, with a timing cell in the notebook, and gave the dependent claims the same reason.
5. The fig4-granularity-residuals criterion defines no partial outcome. I used `partially_reproduced` because 3 of the 4 ratios pass and the fourth is still the lowest of the rest.

**4. Runtime and failures**
- The notebooks take 17 min (main) and 25 min (BOLD); the session ran from 07:59 to 10:28 UTC.
- One full run failed on a transient proxy error for a file that exists. I added retries with backoff to the loader, and the re-run passed.
- The installed scipy rejects `kstest(x, "norm", args)`, so I pass the fitted distribution directly; the statistic is the same.
- `git status` shows untracked files that I did not create (`.bashrc`, `.idea`, `scripts` and others in the repository root). They appear to come from the environment and should not be committed.

## End of run

72 turns, 149 minutes, $6.05 at API prices, result: success.
