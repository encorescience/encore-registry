# jelsma-2025 · author · run 52633699700

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls . paper entries claims attempts docs docs/archives
```

```
<persisted-output>
Output too large (87.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bsvob9z4j.txt

Preview (first 2KB):
Tue Dec 29 23:28:52 UTC 2026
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
cat README.md docs/design.md docs/archives/openneuro.md claims/jelsma-2025.yaml
```

```
<persisted-output>
Output too large (63.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bh5mlg2xz.txt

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
 "file_path": "claims/jelsma-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Jelsma et al. (2025), "Structural and effective brain connectivity in focal epilepsy",
2	# NeuroImage: Reports, doi:10.1016/j.ynirp.2025.100274.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the full text as served by PubMed Central (PMC12489785, open access JATS flattened to
7	# text), with its Methods, and the supplement (Multimedia component 1, a Word file: its text,
8	# legends and the images of Figures S1 to S5). The main figures were not supplied and no PDF was
9	# there, so main figures were read from their legends only: the per-patient Jaccard indices and
10	# ratios of Figure 4, the per-patient coefficients of Figure 6 and the t-values of the elimination
11	# steps in Figure 7A are not recorded here. The per-patient values quoted from Figures S1, S2, S4
12	# and S5 were read from the supplement's images.
13	#
14	# Code read: https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
15	# a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4 ("the code" below). It holds the MATLAB detection of
16	# CCEPs (STReEF01), the building of the effective networks (STReEF02), the table for the model
17	# (STReEF03), the R script for the Jaccard test and the multilevel models (STReEF04) and the figure
18	# scripts (STReEF05, STReEF06). It does not hold the diffusion processing or the tractography. It
19	# reads its networks from a derivatives folder: per patient, <sub>_ses-1_Structural_Connectivity.mat
20	# (SC_matrix, VEA), <sub>_ses-1_Effective_Connectivity.mat (EC_matrix, ch_select, soz_select,
[... 477 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -la . paper entries claims attempts docs entries/fouke-2025; wc docs/design.md paper/* entries/fouke-2025/* attempts/fouke-2025-01.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 25,200p docs/archives/openneuro.md; ls -a; ls -la paper claims entries attempts entries/fouke-2025 questions papers papers/datasets | head -150; wc docs/design.md paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import requests,json,os
q='query{snapshot(datasetId:"ds005448",tag:"1.0.0"){id tag created readme description{Name} files(recursive:true){filename size annexed id urls}}}'
r=requests.post("https://openneuro.org/crn/graphql",json={"query":q});r.raise_for_status()
s=r.json()["data"]["snapshot"];json.dump(s,open(os.environ["TMPDIR"]+"/w/files.json","w"))
print(s["readme"]);print(len(s["files"]),sum(f["size"] or 0 for f in s["files"])/1e9)
for f in s["files"]:
  if 'sub-' not in f["filename"] or 'STREEF01' in f["filename"].upper() or 'deriv' in f["filename"]: print(f["filename"],f["size"])
print(s["files"][5])
E
which python uv; python -c "import requests,pandas,scipy" ; uv run --with requests python $TMPDIR/w/ls.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests,pandas,scipy
ModuleNotFoundError: No module named 'requests'
Installed 5 packages in 2ms
Dataset description
This dataset is part of a bigger dataset of intracranial EEG (iEEG)  called RESPect (Registry for Epilepsy Surgery Patients), a dataset recorded at the University Medical Center of Utrecht, the Netherlands.
This dataset consists of 13 patients with long-term recordings (5 patients recorded with electrocorticography and 8 patients recorded with stereo-encephalography. For a detailed description see Jelsma S.B. et al 2024, Structural and effective brain connectivity in focal epilepsy.

This data is organized according to the Brain Imaging Data Structure specification: A community-driven specification for organizing neurophysiology data along with its metadata. For more information on this data specification, see https://bids-specification.readthedocs.io/en/stable/ 

Each patient has their own folder (e.g., `sub-STREEF01`) which contains the iEEG recordings of that patient, as well as the metadata to understand the raw data and event timing.

In long-term recordings, data that are recorded within one monitoring period are logically grouped in the same BIDS session and stored across runs indicating the day and time point of recording in the monitoring period. We use the optional run key-value pair to specify the day and the start time of the recording (e.g. run-021315, day 2 after implantation, which is day 1 of the monitoring period, at 13:15).
The task key-value pair in long-term iEEG recordings describes the patient´s state during the recording of this file. A specific task called “SPESclin“ is defined when the clinical SPES protocol has been performed.

License
This dataset is made available under the Public Domain Dedication and License CC v1.0, whose full text can be f
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/*.txt | cut -c1-6000 | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/jelsma-2025.yaml; ls questions | head -3; ls papers papers/author-notes | grep -i jelsma; python tools/entry.py -h; ls tools
```

```
total 148
drwxr-xr-x   2 runner runner  4096 Dec 29 23:10 .
drwxr-xr-x 724 runner runner 24576 Dec 29 23:10 ..
-rw-r--r--   1 runner runner  2144 Dec 29 23:10 README.md
-rw-r--r--   1 runner runner   907 Dec 29 23:10 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 29 23:10 omr.py
-rw-r--r--   1 runner runner 79403 Dec 29 23:10 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 29 23:10 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 29 23:10 requirements.lock.txt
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
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/fouke-2025-01.yaml | cut -c1-1500 | head -c 28000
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
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; ls; python - <<'E'
import json,glob
for f in glob.glob('*.ipynb'):
  nb=json.load(open(f));print(f,nb['metadata'])
  for c in nb['cells']: print('-----',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:1300])
E
```

```
<persisted-output>
Output too large (50KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bqe7gy3eh.txt

Preview (first 2KB):
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
reproduce_fouke_2025.ipynb {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
----- markdown 55a2264c {}
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

[... 34 more lines not kept]
```

**Agent**

Next, read the paper in full and look at the derivatives.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.ynirp.2025.100274.txt",
 "limit": 215,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/look.py <<'E'
import json,os,io,requests,pandas as pd,scipy.io as sio,numpy as np
s=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));F={f["filename"]:f for f in s["files"]}
g=lambda n: requests.get(F[n]["urls"][0]).content
for n in ["CHANGES","dataset_description.json","participants.json","participants.tsv","derivatives/output_LMM_model.csv"]: print("==",n);print(g(n).decode())
d=pd.read_csv(io.BytesIO(g("derivatives/input_LMM_model.csv")));print(d.describe(include='all'));print(d.head());print(d.groupby(d.columns[0]).agg(['size','sum']))
def show(k,v,ind=0):
  if isinstance(v,np.ndarray):
    print(' '*ind,k,v.dtype if v.dtype.names is None else v.dtype.names,v.shape, v.ravel()[:6] if v.dtype.names is None and v.size else '')
    if v.dtype.names and v.size:
      for q in v.dtype.names: show(q,v.ravel()[0][q],ind+3)
  else: print(' '*ind,k,type(v),v)
for p in ["01","06","09"]:
  for n in F:
    if n.startswith("derivatives/sub-STREEF"+p):
      print("==",n)
      for k,v in sio.loadmat(io.BytesIO(g(n))).items():
        if k[0]!='_': show(k,v)
p="sub-STREEF01/ses-1/"
for n in F:
  if n.startswith("sub-STREEF01/ses-1/") and F[n]["size"]<2e5 and '021448' not in n: print("==",n);print(g(n).decode()[:2500])
E
uv run -q --with requests,pandas,scipy python $TMPDIR/w/look.py | cut -c1-600
```

**Agent calls Bash**

```bash
cd  git ls-remote https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI | head; curl -sL https://api.github.com/repos/UMCU-EpiLAB/umcuEpi_CCEP_DTI/git/trees/a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4?recursive=1 | grep '"path"'; which R Rscript octave matlab
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/b3h0vov6o.txt

Preview (first 2KB):
== CHANGES
1.0.0 2024-10-08
  - first version

== dataset_description.json
{
    "Name": "STReEF",
    "BIDSVersion": "Brain Imaging Data Structure Specification v1.6.0",
    "License": "CC0",
    "Authors": [
        "Jelsma S.B.",
        "Zijlmans M.",
        "Heijink I.B.",
        "Hoefnagels F.W.A.",
        "Raemakers M",
        "Bourez-Swart M.D.",
[... 43 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
tail -c +2000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/b3h0vov6o.txt
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bm4436531.txt

Preview (first 2KB):
	ses-1	45	female
sub-STREEF07	ses-1	50	female
sub-STREEF08	ses-1	50	female
sub-STREEF09	ses-1	25	male
sub-STREEF02	ses-1	27	female
sub-STREEF10	ses-1	16	female
sub-STREEF03	ses-1	37	male
sub-STREEF04	ses-1	44	male
sub-STREEF05	ses-1	17	male
sub-STREEF11	ses-1	17	female
sub-STREEF12	ses-1	14	female
sub-STREEF13	ses-1	10	male

== derivatives/output_LMM_model.csv
"","lmm1_predictor","lmm1_t_value","lmm2_predictor","lmm2_t_value","lmm3_predictor","lmm3_t_value","lmm_final_predictor","lmm_final_t_value","lmm_final_coef","lmm_final_CI_low","lmm_final_CI_high","lmm_final_p","statistical_tresh","ICC"
"1","(Intercept)",3.68600452664128,"(Intercept)",4.7163802666051,"(Intercept)",4.65719364651323,"(Intercept)",5.07110839843859,15.638464528134,9.58565935044823,21.6912697058197,4.8543267793129e-07,-1.64713107627201,0.372417326548103
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=https://raw.githubusercontent.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI/a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4; for f in R/STReEF04_Rmodel.R matlab/scripts/STReEF02_postprocessEC.m matlab/scripts/STReEF03_paramModel.m matlab/functions/calculate_topology.m matlab/functions/jaccard.m matlab/functions/ratio_SC_EC.m matlab/functions/construct_connectivity.m matlab/functions/visual_topology.m matlab/functions/visual_topology_predictor.m matlab/functions/visual_VEA.m matlab/functions/intermodal_similarity.m matlab/functions/load_derivatives_data.m; do echo "=== $f"; curl -sL $R/$f; done
```

**Agent calls Bash**

```bash
cd  sed -n 300,488p paper/*.txt
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/b8x9vuggg.txt

Preview (first 2KB):
=== R/STReEF04_Rmodel.R
#STReEF05_Rmodel
# This R code is developed for the manuscript 'Structural and
# Effective brain connectivity in focal epilepsy' by Jelsma et al. 

# author: Susanne Jelsma
# date: October 2021

# calculate the jaccard index, construct a linear multilevel model
-----------------------------------------------------------------------
 # SECTION 1 : calculate the jaccard index
-----------------------------------------------------------------------
  # install packages (only needed if you run this file for the first time)
  if (!require("BiocManager", quietly = TRUE))
    install.packages("BiocManager")
BiocManager::install()
[... 38 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bm4436531.txt",
 "allow_large": true
}
```

```
1		ses-1	45	female
2	sub-STREEF07	ses-1	50	female
3	sub-STREEF08	ses-1	50	female
4	sub-STREEF09	ses-1	25	male
5	sub-STREEF02	ses-1	27	female
6	sub-STREEF10	ses-1	16	female
7	sub-STREEF03	ses-1	37	male
8	sub-STREEF04	ses-1	44	male
9	sub-STREEF05	ses-1	17	male
10	sub-STREEF11	ses-1	17	female
11	sub-STREEF12	ses-1	14	female
12	sub-STREEF13	ses-1	10	male
13	
14	== derivatives/output_LMM_model.csv
15	"","lmm1_predictor","lmm1_t_value","lmm2_predictor","lmm2_t_value","lmm3_predictor","lmm3_t_value","lmm_final_predictor","lmm_final_t_value","lmm_final_coef","lmm_final_CI_low","lmm_final_CI_high","lmm_final_p","statistical_tresh","ICC"
16	"1","(Intercept)",3.68600452664128,"(Intercept)",4.7163802666051,"(Intercept)",4.65719364651323,"(Intercept)",5.07110839843859,15.638464528134,9.58565935044823,21.6912697058197,4.8543267793129e-07,-1.64713107627201,0.372417326548103
17	"2","ECD",2.58243571692413,"ECD",2.58640649531328,"ECD",2.53799259554613,"ECD",2.78946593063308,0.125621813459922,0.0372305224413457,0.214013104478499,0.00539730505978723,NA,NA
18	"3","NP",-3.14720574947774,"NP",-3.14915948839119,"NP",-3.05309901749652,"NP",-3.4664107051675,-0.132418430017154,-0.207396437902071,-0.0574404221322368,0.000553836422285557,NA,NA
19	"4","SOZ",-0.843498930167252,"SOZ",-0.84463766602736,NA,NA,NA,NA,NA,NA,NA,NA,NA,NA
20	"5","VEA",-0.0574396862839992,NA,NA,NA,NA,NA,NA,NA,NA,NA,NA,NA,NA
[... 623 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/b8x9vuggg.txt",
 "allow_large": true
}
```

```
1	=== R/STReEF04_Rmodel.R
2	#STReEF05_Rmodel
3	# This R code is developed for the manuscript 'Structural and
4	# Effective brain connectivity in focal epilepsy' by Jelsma et al. 
5	
6	# author: Susanne Jelsma
7	# date: October 2021
8	
9	# calculate the jaccard index, construct a linear multilevel model
10	-----------------------------------------------------------------------
11	 # SECTION 1 : calculate the jaccard index
12	-----------------------------------------------------------------------
13	  # install packages (only needed if you run this file for the first time)
14	  if (!require("BiocManager", quietly = TRUE))
15	    install.packages("BiocManager")
16	BiocManager::install()
17	BiocManager::install(c("qvalue"))
18	
19	install.packages("jaccard",dependencies = TRUE)
20	install.packages("Rcpp",dependencies = TRUE)
[... 895 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 380,470p paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; for u in https://raw.githubusercontent.com/ncchung/jaccard/master/R/jaccard.test.mca.R https://raw.githubusercontent.com/ncchung/jaccard/master/src/jaccard_mca_rcpp.cpp https://raw.githubusercontent.com/cran/jaccard/master/R/jaccard.test.mca.R https://raw.githubusercontent.com/cran/jaccard/master/R/jaccard.ev.R https://raw.githubusercontent.com/cran/jaccard/master/DESCRIPTION; do echo "== $u"; curl -sL $u; done; curl -sL "https://api.github.com/repos/cran/jaccard/git/trees/master?recursive=1" | grep '"path"\|"sha"' | head -50; git ls-remote https://github.com/cran/jaccard | head -5
cat > sup.py <<'E'
import zipfile,re,sys
z=zipfile.ZipFile(sys.argv[1]);x=z.read('word/document.xml').decode()
for p in re.findall(r'<w:p[ >].*?</w:p>',x,flags=re.S):
  t=''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',p)); 
  if t: print(t)
E
python -I sup.py paper/*.docx
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ex.py <<'E'
import json,os,io,requests,pandas as pd,scipy.io as sio,numpy as np
from concurrent.futures import ThreadPoolExecutor
s=json.load(open(os.environ["TMPDIR"]+"/w/files.json"));F={f["filename"]:f for f in s["files"]}
small=[n for n in F if (n.startswith("derivatives") or n.startswith("sub-")) and F[n]["size"]<5e6]
with ThreadPoolExecutor(8) as ex: C=dict(zip(small,ex.map(lambda n:requests.get(F[n]["urls"][0]).content,small)))
import pickle;pickle.dump(C,open("c.pkl","wb"))
tsv=lambda n: pd.read_csv(io.BytesIO(C[n]),sep="\t",na_values=[],keep_default_na=False)
T1={1:(104,112,37),2:(71,72,4),3:(61,64,4),4:(67,80,15),5:(58,64,11),6:(44,67,14),7:(47,88,4),8:(50,78,9),9:(101,121,0),10:(68,90,21),11:(47,89,11),12:(58,103,4),13:(81,142,0)}
csv=pd.read_csv(io.BytesIO(C["derivatives/input_LMM_model.csv"]))
fl=lambda a:[str(np.ravel(q)[0]) for q in a.ravel()]
for i in range(1,14):
  s=f"sub-STREEF{i:02d}";d=f"derivatives/{s}/"
  E=sio.loadmat(io.BytesIO(C[d+s+"_ses-1_Effective_Connectivity.mat"]));S=sio.loadmat(io.BytesIO(C[d+s+"_ses-1_Structural_Connectivity.mat"]))
  ec=E["EC_matrix"].astype(int);sc=S["SC_matrix"].astype(int);ch=fl(E["ch_select"]);xyz=np.c_[E["x_select"],E["y_select"],E["z_select"]].astype(float)
  el=[n for n in C if n.startswith(s) and n.endswith("electrodes.tsv")];et=tsv(el[0])
  runs=sorted(n for n in C if n.startswith(d) and n.endswith("N1sChecked.mat"));raw=sorted(n for n in C if n.startswith(s) and n.endswith("channels.tsv"))
  print("=====",i,E["modality"],"N",len(ec),T1[i],"sym",(sc==sc.T).all(),(ec==ec.T).all(),"diag",np.trace(sc),np.trace(ec),"vals",np.unique(sc),np.unique(ec),"soz",E["soz_select"].sum(),"VEA>64",(S["VEA"]>64).sum(),S["VEA"].max(),S["VEA"].min(), 'keys',[k for k in S if k[0]!='_'])
  print(" files",[r.split('_')[-2] for r in runs],[r.split('_')[-2] for r in raw], "eleccols",list(et.columns)[4:],et.group.value_counts().to_dict())
  e2=et[et.group!="other"].reset_index(drop=True)
  chk=[];sets=[];det=[]
  for r in runs:
    m=sio.loadmat(io.BytesIO(C[r]));chk.append(m["checked"].astype(int));sets.append(m["cc_stimsets"].astype(int));det.append(~np.isnan(m["n1_peak_sample"])&np.isfinite(m["n1_peak_sample"]))
    print("  ",r.split('_')[-2],str(m["dataName"][0]).split('/')[-1],m["checked"].shape,"until",m["checkUntilStimp"].ravel(),"checked",m["checked"].sum(),"det",det[-1].sum(),"chk not det",(chk[-1].astype(bool)&~det[-1]).sum(),"thr",m["amplitude_thresh"].ravel(),"names=elec",fl(m["ch"])==list(e2.name),"vals",np.unique(m["checked"]),[k for k in m if k[0]!='_' and k not in('ch','checked')])
    print("     stim name ok",all(fl(m["ch"])[a-1]==b for a,b in zip(sets[-1].ravel(),fl(m["cc_stimchans"]))))
    sp=np.nanpercentile(m["n1_peak_sample"][det[-1]],[0,50,100]);print("     lat ms",(sp-4097)/2.048)
  chk=np.hstack(chk);det=np.hstack(det);sets=np.vstack(sets)
  def net(c):
    M=np.zeros((len(c),)*2)
    for k,(a,b) in enumerate(sets): M[:,a-1]+=c[:,k];M[:,b-1]+=c[:,k]
    return ((M+M.T)>0).astype(int)
  cht=[tsv(n) for n in raw]
  bad=np.zeros(len(e2),bool)
  for c in cht:
    c=c[c.type.isin(["ECOG","SEEG"])];print("   chan names eq",list(c.name)==list(e2.name),c.status.value_counts().to_dict());
    if len(c)==len(e2): bad|=(c.status=="bad").values
  if "graymatter" in e2: exc=(e2.screw.str.lower()=="yes")|(e2.csf.str.lower()=="yes")|((e2.whitematter.str.lower()=="yes")&(e2.graymatter.str.lower()=="no"))|bad
  else: exc=(e2.silicon=="yes")|bad
  inc=~exc.values;print("  incl eq",list(e2.name[inc])==ch,inc.sum(),"n elec",len(e2))
  ix=[list(e2.name).index(c) for c in ch]
  print("  soz eq",((e2.soz.str.lower()=="yes").values[ix]==E["soz_select"].ravel().astype(bool)).all(),"xyz diff",np.nanmax(abs(e2[["x","y","z"]].astype(str).replace("n/a","nan").astype(float).values[ix]-xyz)),
   "EC rebuilt mismatches",(net(chk)[np.ix_(ix,ix)]!=ec).sum()/2,"det-only edges",net(det)[np.ix_(ix,ix)].sum()/2,"ec edges",ec.sum()/2)
  D=np.linalg.norm(xyz[:,None]-xyz[None],axis=2);np_=np.array([np.median(D[:,k][D[:,k]>0]) for k in range(len(D))])
  c=csv[csv.subj==i];print("  csv: SCD",(c.SCD.values==sc.sum(0)).all(),"ECD",(c.ECD.values==ec.sum(0)).all(),"NP",abs(c.NP.values-np_).max(),"SOZ",(c.SOZ.values==E["soz_select"].ravel()).all(),"VEA",(c.VEA.values==S["VEA"].ravel()).all(),"zero offdiag dist",((D==0).sum()-len(D))/2,"deg0 EC",(ec.sum(0)==0).sum(),"SC",(sc.sum(0)==0).sum())
  stim=np.unique(sets);print("  incl never stimulated",len([k for k in ix if k+1 not in stim]))
E
uv run -q --with requests,pandas,scipy python ex.py
```

```
===== 1 ['ecog'] N 104 (104, 112, 37) sym True True diag 0 0 vals [0 1] [0 1] soz 37 VEA>64 1 65 39 keys ['SC_matrix', 'VEA']
 files ['run-021250', 'run-021448'] ['run-021250', 'run-021448'] eleccols ['size', 'material', 'manufacturer', 'group', 'hemisphere', 'silicon', 'soz'] {'grid': 88, 'strip': 24, 'other': 21}
   run-021250 sub-STREEF01_ses-1_task-SPESclin_run-021250_ieeg.eeg (112, 56) until [56] checked 708 det 869 chk not det 0 thr [2.6] names=elec True vals [0 1] ['n1_peak_sample', 'n1_peak_amplitude', 'amplitude_thresh', 'n1_peak_range', 'dataName', 'cc_stimchans', 'cc_stimsets', 'epoch_length', 'epoch_prestim', 'dir', 'amp', 'reref', 'checkUntilStimp', 'check_ER_N1']
     stim name ok True
     lat ms [ 9.27734375 28.80859375 97.16796875]
   run-021448 sub-STREEF01_ses-1_task-SPESclin_run-021448_ieeg.eeg (112, 32) until [32] checked 341 det 404 chk not det 0 thr [2.6] names=elec True vals [0 1] ['n1_peak_sample', 'n1_peak_amplitude', 'amplitude_thresh', 'n1_peak_range', 'checkUntilStimp', 'dataName', 'cc_stimchans', 'cc_stimsets', 'epoch_length', 'epoch_prestim', 'dir', 'amp', 'reref', 'check_ER_N1']
     stim name ok True
     lat ms [ 9.27734375 31.73828125 99.609375  ]
   chan names eq True {'good': 104, 'bad': 8}
   chan names eq True {'good': 104, 'bad': 8}
  incl eq True 104 n elec 112
  soz eq True xyz diff 0.0 EC rebuilt mismatches 0.0 det-only edges 1503.0 ec edges 1212.0
  csv: SCD True ECD True NP 1.5569646324917201 SOZ True VEA True zero offdiag dist 0.0 deg0 EC 0 SC 10
  incl never stimulated 0
===== 2 ['ecog'] N 71 (71, 72, 4) sym True True diag 0 0 vals [0 1] [0 1] soz 4 VEA>64 1 72 35 keys ['SC_matrix', 'VEA']
 files ['run-021054'] ['run-021054'] eleccols ['size', 'material', 'manufacturer', 'group', 'hemisphere', 'silicon', 'soz'] {'other': 61, 'grid': 40, 'strip': 32}
   run-021054 sub-STREEF02_ses-1_task-SPESclin_run-021054_ieeg.eeg (72, 52) until [52] checked 782 det 879 chk not det 0 thr [2.6] names=elec True vals [0 1] ['n1_peak_sampl
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > np.py <<'E'
import pickle,io,numpy as np,pandas as pd,scipy.io as sio
C=pickle.load(open("c.pkl","rb"));csv=pd.read_csv(io.BytesIO(C["derivatives/input_LMM_model.csv"]))
for i in range(1,14):
  s=f"sub-STREEF{i:02d}";E=sio.loadmat(io.BytesIO(C[f"derivatives/{s}/{s}_ses-1_Effective_Connectivity.mat"]))
  X=np.c_[E["x_select"],E["y_select"],E["z_select"]].astype(float);D=np.linalg.norm(X[:,None]-X[None],axis=2);n=len(D);v=csv[csv.subj==i].NP.values
  O=np.array([np.delete(D[k],k) for k in range(n)])
  et=pd.read_csv(io.BytesIO(C[[k for k in C if k.startswith(s) and k.endswith("electrodes.tsv")][0]]),sep="\t",na_values=["n/a"]);et=et[et.group!="other"]
  A=et[["x","y","z"]].astype(float).dropna().values;DA=np.linalg.norm(X[:,None]-A[None],axis=2);DA0=np.where(DA<1e-9,np.nan,DA)
  f=lambda q:f"{np.abs(q-v).max():.4f}/{np.median(np.abs(q-v)):.4f}"
  print(i,n,"others",f(np.median(O,1)),"withself",f(np.median(D,1)),"all elec",f(np.nanmedian(DA0,1)),"all+self",f(np.median(DA,1)),"mean",f(O.mean(1)))
E
uv run -q --with requests,pandas,scipy python np.py
```

```
1 104 others 1.5570/0.2987 withself 0.0000/0.0000 all elec 5.7381/1.2356 all+self 5.6503/1.3565 mean 7.7521/1.8317
2 71 others 1.6555/0.2583 withself 0.0000/0.0000 all elec 2.7950/0.0000 all+self 2.5666/0.3004 mean 4.5463/1.5349
3 61 others 1.7559/0.3349 withself 0.0000/0.0000 all elec 4.3830/0.5919 all+self 3.2223/0.7599 mean 4.7402/1.1472
4 67 others 2.1387/0.3581 withself 0.0000/0.0000 all elec 2.7660/0.7478 all+self 2.7445/0.7348 mean 13.1463/5.3660
5 58 others 1.4220/0.3663 withself 0.0000/0.0000 all elec 3.3591/1.1338 all+self 3.8881/1.4252 mean 6.6951/2.1550
6 44 others 1.8954/0.2270 withself 0.0000/0.0000 all elec 6.0464/1.2347 all+self 5.8591/0.9284 mean 10.9303/3.2266
7 47 others 2.0497/0.4342 withself 0.0000/0.0000 all elec 35.5563/5.1909 all+self 21.6620/5.0022 mean 19.1672/8.3483
8 50 others 0.9829/0.2896 withself 0.0000/0.0000 all elec 9.7478/4.2572 all+self 9.6750/3.7822 mean 9.0831/3.2743
9 101 others 0.8768/0.1336 withself 0.0000/0.0000 all elec 7.4276/1.4053 all+self 7.5282/1.2788 mean 5.6363/1.3669
10 68 others 0.5951/0.1570 withself 0.0000/0.0000 all elec 5.3385/0.9042 all+self 5.8184/0.5542 mean 5.0833/1.8197
11 47 others 0.6973/0.1277 withself 0.0000/0.0000 all elec 5.9419/1.7793 all+self 5.7862/1.6174 mean 4.7775/1.9957
12 58 others 1.1346/0.1609 withself 0.0000/0.0000 all elec 9.1035/3.3804 all+self 8.9261/3.0469 mean 12.0878/4.9469
13 81 others 1.4113/0.2298 withself 0.0000/0.0000 all elec 7.2099/2.7060 all+self 7.4908/2.7694 mean 7.4863/3.3131
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; R=https://raw.githubusercontent.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI/a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4/matlab; for f in functions/rerefCCEPdata.m functions/preprocess_ECoG.m functions/load_ECoGdata.m functions/detect_n1peak_sEEG_ccep.m; do echo "=== $f"; curl -sL $R/$f; done; curl -sL $R/scripts/STReEF01_preprocessCCEP.m | sed -n 40,400p | head -c 9000; curl -sL $R/scripts/STReEF05_Figure5.m | tail -60
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bhrgp53j9.txt

Preview (first 2KB):
Tue Dec 29 23:30:56 UTC 2026
=== functions/rerefCCEPdata.m
% function to re-reference the data

% author: Dorien van Blooijs
% date: June 2019

% find 10 signals in the same stimulus trial with lowest variance and not
% being a bad channel and use that as reference signal to increase the
% signal-to-noise ratio

function dataBase = rerefCCEPdata(dataBase,subj,run,cfg)

fs = dataBase(subj).metadata(run).ccep_header.Fs;
tt = (1:cfg.epoch_length*fs)/fs - cfg.epoch_prestim;

[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import pickle,io,re,json,numpy as np,pandas as pd
C=pickle.load(open("c.pkl","rb"));F={f["filename"]:f for f in json.load(open("files.json"))["files"]}
for n in sorted(C):
  if n.endswith("_events.tsv"):
    e=pd.read_csv(io.BytesIO(C[n]),sep="\t",keep_default_na=False);s=e[e.trial_type=="electrical_stimulation"]
    k=s.groupby("electrical_stimulation_site").size()
    ch=pd.read_csv(io.BytesIO(C[n.replace("_events","_channels")]),sep="\t",keep_default_na=False)
    h=C[n.replace("_events.tsv","_ieeg.vhdr")].decode();nc=int(re.search(r"NumberOfChannels=(\d+)",h)[1]);j=json.loads(C[n.replace("_events.tsv","_ieeg.json")])
    eeg=F[n.replace("_events.tsv","_ieeg.eeg")]
    on=pd.to_numeric(s.onset);ss=pd.to_numeric(s.sample_start)
    print(n.split('/')[-1][:45],"stims",len(s),"pairs",len(k),"per pair",k.value_counts().to_dict(),"cur",s.electrical_stimulation_current.value_counts().to_dict(),s.sub_type.unique(),"nch",nc,len(ch),"fs",ch.sampling_frequency.unique(),"low",ch.low_cutoff.unique(),"high",ch.high_cutoff.unique(),ch.units.unique(),"dur",j["RecordingDuration"],eeg["size"]/nc/4/2048,"onset-sample",(on*2048+1-ss).abs().max(),re.findall(r"(?:BinaryFormat|SamplingInterval|DataOrientation)=(\S+)",h),re.findall(r"Ch1=.*",h), eeg["urls"][0][-80:])
print(C[[k for k in C if k.startswith("sub-STREEF06") and k.endswith("electrodes.tsv")][0]].decode()[:900])
print(pd.read_csv(io.BytesIO(C[[k for k in C if k.startswith("sub-STREEF06") and k.endswith("coordsystem.json")][0]]),sep="\0",engine='python').to_string())
E
uv run -q --with requests,pandas,scipy python ev.py; python - <<'E'
import json,os
s=json.load(open(os.environ["TMPDIR"]+"/w/files.json"))
print([f["filename"] for f in s["files"] if 'nii' in f["filename"] or 'anat' in f["filename"] or 'dwi' in f["filename"]])
E
```

```
sub-STREEF01_ses-1_task-SPESclin_run-021250_e stims 560 pairs 112 per pair {5: 112} cur {'0.008': 560} <StringArray>
['SPESclin']
Length: 1, dtype: str nch 133 133 fs [2048] low [468] high [0.15] <StringArray>
['µV', 'Adim.']
Length: 2, dtype: str dur 3244.875 3244.875 onset-sample 1.0 ['MULTIPLEXED', '4.882812e+02', 'IEEE_FLOAT_32'] ['Ch1=T01,,1\r'] s-1_task-SPESclin_run-021250_ieeg.eeg?versionId=.nemaXipMoGROuFihYrmgnhvbM3WEgBD
sub-STREEF01_ses-1_task-SPESclin_run-021448_e stims 318 pairs 64 per pair {5: 63, 3: 1} cur {'0.008': 318} <StringArray>
['SPESclin']
Length: 1, dtype: str nch 133 133 fs [2048] low [468] high [0.15] <StringArray>
['µV', 'Adim.']
Length: 2, dtype: str dur 1895.40625 1895.40625 onset-sample 1.0 ['MULTIPLEXED', '4.882812e+02', 'IEEE_FLOAT_32'] ['Ch1=T01,,1\r'] s-1_task-SPESclin_run-021448_ieeg.eeg?versionId=kdtVshDCi1dVqSqzj1xSCw4Vp3Rs9jV0
sub-STREEF02_ses-1_task-SPESclin_run-021054_e stims 530 pairs 104 per pair {5: 102, 10: 2} cur {'0.008': 530} <StringArray>
['SPESclin']
Length: 1, dtype: str nch 133 133 fs [2048] low [468] high [0.15] <StringArray>
['µV', 'Adim.']
Length: 2, dtype: str dur 3035.78125 3035.78125 onset-sample 1.0 ['MULTIPLEXED', '4.882812e+02', 'IEEE_FLOAT_32'] ['Ch1=T01,,1\r'] s-1_task-SPESclin_run-021054_ieeg.eeg?versionId=zdXem503qScR2RI3WlrNDkM4ItPSf4Cq
sub-STREEF03_ses-1_task-SPESclin_run-021318_e stims 520 pairs 104 per pair {5: 104} cur {'0.008': 350, '0.004': 170} <StringArray>
['SPESclin']
Length: 1, dtype: str nch 133 133 fs [2048] low [468] high [0.15] <StringArray>
['µV', 'Adim.']
Length: 2, dtype: str dur 3076.46875 3076.46875 onset-sample 1.0 ['MULTIPLEXED', '4.882812e+02', 'IEEE_FLOAT_32'] ['Ch1=F01,,1\r'] s-1_task-SPESclin_run-021318_ieeg.eeg?versionId=9NTpkbDQGbW2XbiINErzBzMAqLZUjPT7
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bhrgp53j9.txt; sed -n 48,330p $P | cut -c1-240
```

```
% determine which channels are included in CAR, with a minimum of
        % 10% of the total amount of channels
        totChan = sum(~isnan(these_epochs_data(:,1,1)))+2; %total good channels, including the two stimulus channels
        usedCAR = [find(idx_usedCAR ==1); sort_varChan_excl_usedCAR(1:(ceil(0.1*totChan)-sum(idx_usedCAR)))];
        CARlowvar = squeeze(median(these_epochs_data(usedCAR,nTrial,:),1,'omitnan'));

        these_epochs_data_reref(:,nTrial,:) = squeeze(these_epochs_data(:,nTrial,:)) - repmat(transpose(CARlowvar),[size(these_epochs_data,1),1]);

        dataBase(subj).metadata(run).ref(:,nTrial,nStimp,:) = CARlowvar;

    end

    % re-reference the individual trials
    dataBase(subj).metadata(run).cc_epoch_sorted_reref(:,:,nStimp,:) = these_epochs_data_reref;

    fprintf('--- Stimpair %s-%s ---\n', ...
        dataBase(subj).metadata(run).cc_stimchans{nStimp,1},...
        dataBase(subj).metadata(run).cc_stimchans{nStimp,2})

end
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bhrgp53j9.txt; sed -n 331,760p $P | cut -c1-240
```

```
% This version of the algorithm is adapted for sEEG data and validated in 
% three patients (age 10, 20 and 32).
% Validation done by comparing the performance of the code and visual
% assesment. Algorithm optimized by setting different parameters and
% comparing their performances.(see master's thesis Susanne Jelsma
% 'Structural and effective brain networks in focal epilepsy')

% For sEEG, the following 
% parameters are advised (sensitivity of 81%, specificity of 93%):

% - amplitude threshold of 3.5*SD with a min of 56 uV (minSD * threshold = 16 uV * 3.5)
%   recommended
% - N1 peak range of (10 to) 100 ms is recommended
% - sel = 0, which is how many samples around peak not considered as another peak
% - minSD = 16, minimum standard deviation (in uV) of prestimulus baseline

% original author: Dorien van Blooijs, UMC Utrecht, January 2018
% modified by: Jaap van der Aar, Dora Hermes, Dorien van Blooijs, Giulio
% Castegnaro, UMC Utrecht, 2019
% Susanne Jelsma UMC Utrecht, 2024
[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 36,50p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3abe7c4b-8df5-4cde-9a08-0e8e91ee19f1/tool-results/bhrgp53j9.txt
mkdir -p entries/jelsma-2025; cat > entries/jelsma-2025/streef.py <<'E'
"""Loading and measures for OPENNEURO:ds005448 ("STReEF"), snapshot 1.0.0.

Used by reproduce_jelsma_2025.ipynb (Jelsma et al. 2025, doi:10.1016/j.ynirp.2025.100274).

Where each parameter comes from:

- "the criterion": claims/jelsma-2025.yaml, which cites the paper and its code.
- "the code": https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
  a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4, linked by the paper.
- "the R package": jaccard 0.1.2, https://github.com/cran/jaccard at commit
  f6d3888a59067b5d2ab1751e948923bd480f8ed9, named in the Methods (Inter-modal similarity).

Everything is read into memory from the addresses the archive gives for the snapshot; nothing is
written to disk.
"""

import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import networkx as nx
import numpy as np
import pandas as pd
import requests
from scipy import io as sio
from scipy import optimize, special, stats

DATASET, TAG = "ds005448", "1.0.0"
PATIENTS = list(range(1, 14))
ECOG, SEEG = PATIENTS[:5], PATIENTS[5:]
NO_SOZ = [9, 13]  # SOZ not determined (Table 1)
DF_SMALL_FILE = 5_000_000  # bytes; everything except the recordings is smaller


def sub(p):
    return f"sub-STREEF{p:02d}"


def _get(url, headers=None, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2**k)


class Snapshot:
    """The file list of the pinned snapshot, and its small files, read on demand."""

    def __init__(self):
        query = (
            f'{{ snapshot(datasetId: "{DATASET}", tag: "{TAG}") '
            "{ files(recursive: true) { filename size annexed id urls } } }"
        )
        for k in range(5):
            r = requests.post(
                "https://openneuro.org/crn/graphql", json={"query": query}, timeout=120
            )
            if r.ok and r.json().get("data"):
                break
            time.sleep(2**k)
        self.files = {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        self._cache = {}

    def names(self, pattern):
        return sorted(n for n in self.files if re.search(pattern, n))

    def read(self, name):
        if name not in self._cache:
            self._cache[name] = _get(self.files[name]["urls"][0])
        return self._cache[name]

    def preload(self):
        """Fetch every file except the recordings (about 5 MB in all)."""
        small = [n for n, f in self.files.items() if (f["size"] or 0) < DF_SMALL_FILE]
        with ThreadPoolExecutor(8) as ex:
            list(ex.map(self.read, small))
        return small

    def tsv(self, name):
        return pd.read_csv(io.BytesIO(self.read(name)), sep="\t", keep_default_na=False)

    def csv(self, name):
        return pd.read_csv(io.BytesIO(self.read(name)))

    def mat(self, name):
        return sio.loadmat(io.BytesIO(self.read(name)))

    def read_range(self, name, start, stop):
        """Bytes start to stop (exclusive) of a recording, from its pinned object version."""
        data = _get(self.files[name]["urls"][0], {"Range": f"bytes={start}-{stop - 1}"})
        if len(data) != stop - start:
            raise IOError(f"{name}: asked for {stop - start} bytes, got {len(data)}")
        return data


def _strings(cell):
    return [str(np.ravel(c)[0]) for c in np.ravel(cell)]


def load_patient(snap, p):
    """The deposited networks of one patient and the CCEPs behind the effective one."""
    d = f"derivatives/{sub(p)}/{sub(p)}_ses-1_"
    e, s = snap.mat(d + "Effective_Connectivity.mat"), snap.mat(d + "Structural_Connectivity.mat")
    runs = []
    for n in snap.names(rf"^derivatives/{sub(p)}/.*_N1sChecked\.mat$"):
        m = snap.mat(n)
        runs.append(
            dict(
                file=n,
                run=re.search(r"run-(\d+)", n)[1],
                data_name=str(m["dataName"][0]),
                ch=_strings(m["ch"]),
                stimsets=m["cc_stimsets"].astype(int) - 1,
                checked=m["checked"].astype(bool),
                sample=m["n1_peak_sample"],
                amplitude=m["n1_peak_amplitude"],
            )
        )
    return dict(
        p=p,
        modality=str(e["modality"][0]),
        ch=_strings(e["ch_select"]),
        ec=e["EC_matrix"].astype(int),
        sc=s["SC_matrix"].astype(int),
        soz=e["soz_select"].ravel().astype(bool),
        vea=s["VEA"].ravel().astype(int),
        xyz=np.c_[e["x_select"], e["y_select"], e["z_select"]].astype(float),
        runs=runs,
    )


def contacts(snap, p):
    """electrodes.tsv without the rows of group 'other' (load_derivatives_data.m in the code)."""
    t = snap.tsv(f"{sub(p)}/ses-1/ieeg/{sub(p)}_ses-1_electrodes.tsv")
    return t[t.group != "other"].reset_index(drop=True)


def included(snap, p):
    """Included electrodes by the rule of the criterion's header (STReEF02 in the code)."""
    t = contacts(snap, p)
    yes = lambda c: t[c].str.lower() == "yes"
    if "graymatter" in t:
        out = yes("screw") | yes("csf") | (yes("whitematter") & (t.graymatter.str.lower() == "no"))
    else:
        out = yes("silicon")
    for n in snap.names(rf"^{sub(p)}/.*_channels\.tsv$"):
        c = snap.tsv(n)
        c = c[c.type.isin(["ECOG", "SEEG"])]
        assert list(c.name) == list(t.name)
        out |= (c.status == "bad").values
    return t, ~out.values


def effective_network(pat, which="checked"):
    """Both contacts of a stimulated pair joined to each contact with a CCEP, made symmetric
    (Methods, Effective connectivity; construct_connectivity.m), over the included electrodes.
    `which` is 'checked' (kept in the visual check) or 'detected' (the detector alone)."""
    ch = pat["runs"][0]["ch"]
    m = np.zeros((len(ch), len(ch)), bool)
    for r in pat["runs"]:
        hit = r["checked"] if which == "checked" else np.isfinite(r["sample"])
        for k, (a, b) in enumerate(r["stimsets"]):
            m[:, a] |= hit[:, k]
            m[:, b] |= hit[:, k]
    m |= m.T
    ix = [ch.index(c) for c in pat["ch"]]
    m = m[np.ix_(ix, ix)].astype(int)
    if which != "checked":
        np.fill_diagonal(m, 0)
    return m


# ---- measures between two networks -------------------------------------------------------------


def density(m, squared=False):
    """Methods, equation 1.3. `squared` divides by N squared, as jaccard.m in the code does."""
    n = len(m)
    return m.sum() / (n * n if squared else n * (n - 1))


def jaccard(sc, ec):
    """Methods, equation 1.1."""
    return (sc & ec).sum() / (sc | ec).sum()


def jaccard_expected(sc, ec, squared=False):
    """Methods, equation 1.2."""
    a, b = density(sc, squared), density(ec, squared)
    return a * b / (a + b - a * b)


def log_ratio(sc, ec):
    """Methods, equation 1.4: log10 of structural-only over effective-only connections."""
    return np.log10((sc > ec).sum() / (ec > sc).sum())


def jaccard_test(x, y, accuracy=1e-5):
    """The test of jaccard.test.mca in the R package (Chung et al. 2019), in Python.

    The m entries are independent draws of (x, y) with P(x) and P(y) at their observed rates and x
    independent of y. The statistic is the Jaccard index less its expectation under the rates of
    the draw, and the p-value the probability of an absolute value at least the observed one. The
    package adds up configurations from the most probable down until they hold 1 - `accuracy` of
    the probability, and divides by what they hold.

    Returns that p-value (`p_mca`, 0 when no configuration in that set is as extreme) and the
    p-value over the whole distribution (`p_all`), from every configuration within 9 standard
    deviations of the mean in each count.
    """
    x, y = np.ravel(x).astype(bool), np.ravel(y).astype(bool)
    m, px, py = len(x), x.mean(), y.mean()
    obs = (x & y).sum() / (x | y).sum() - px * py / (px + py - px * py)
    probs = np.array([px * py, px * (1 - py), (1 - px) * py, (1 - px) * (1 - py)])
    lf = special.gammaln(np.arange(m + 1) + 1.0)
    lp = np.log(probs)

    def span(q):
        w = 9 * np.sqrt(m * q * (1 - q)) + 9
        return np.arange(max(0, int(m * q - w)), min(m, int(m * q + w)) + 1)

    b, c = np.meshgrid(span(probs[1]), span(probs[2]), indexing="ij")
    edges = np.arange(0, 60, 0.01)  # drop in log-probability below the mode, for the ordering
    base = lf[m] - lf[b] - lf[c] + b * lp[1] + c * lp[2]
    top = -np.inf
    parts = []
    for a in span(probs[0]):
        d = m - a - b - c
        ok = d >= 0
        logp = np.where(ok, base - lf[a] - lf[np.maximum(d, 0)] + a * lp[0] + d * lp[3], -np.inf)
        qx, qy = (a + b) / m, (a + c) / m
        with np.errstate(invalid="ignore", divide="ignore"):
            t = a / (a + b + c) - qx * qy / (qx + qy - qx * qy)
        hit = np.abs(np.nan_to_num(t)) >= abs(obs) * (1 - 1e-12)
        top = max(top, logp.max())
        w = np.exp(logp)
        # bins of -logp, on a fixed grid, for the total and for the extreme configurations
        k = np.clip((-logp[ok] / 0.01).astype(int), 0, 6000)
        parts.append(
            (np.bincount(k, w[ok], 6001), np.bincount(k, w[ok] * hit[ok], 6001))
        )
    total, extreme = (sum(q[i] for q in parts) for i in (0, 1))
    cum = np.cumsum(total)
    last = np.searchsorted(cum, 1 - accuracy)
    return dict(
        statistic=obs,
        p_mca=extreme[: last + 1].sum() / cum[last],
        p_all=extreme.sum(),
        covered=cum[-1],
        m=m,
    )


# ---- node measures -----------------------------------------------------------------------------


def betweenness(m):
    """Methods, equation 1.6, for a binary undirected network. Rounded so that nodes that tie do
    not get different ranks from floating-point error."""
    g = nx.from_numpy_array(m)
    b = nx.betweenness_centrality(g, normalized=False)
    return np.round([b[k] for k in range(len(m))], 8)


def node_proximity(xyz, with_self=False):
    """Median Euclidean distance (mm) to the other included electrodes (Methods, Network topology;
    calculate_topology.m). `with_self` counts the zero distance of the electrode to itself too."""
    d = np.linalg.norm(xyz[:, None] - xyz[None], axis=2)
    if with_self:
        return np.median(d, axis=1)
    return np.array([np.median(np.delete(r, k)) for k, r in enumerate(d)])


def node_table(patients):
    """One row per included electrode of every patient."""
    rows = []
    for p, q in patients.items():
        rows.append(
            pd.DataFrame(
                dict(
                    subj=p,
                    ch=q["ch"],
                    SCD=q["sc"].sum(0),
                    ECD=q["ec"].sum(0),
                    BC_SC=betweenness(q["sc"]),
                    BC_EC=betweenness(q["ec"]),
                    NP=node_proximity(q["xyz"]),
                    NP_self=node_proximity(q["xyz"], with_self=True),
                    SOZ=q["soz"].astype(int),
                    VEA=q["vea"],
                )
            )
        )
    return pd.concat(rows, ignore_index=True)


# ---- statistics --------------------------------------------------------------------------------


def bh(p, alpha=0.05):
    """Benjamini-Hochberg step-up procedure (Methods, Network topology)."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    ok = p[o] <= alpha * np.arange(1, len(p) + 1) / len(p)
    out = np.zeros(len(p), bool)
    if ok.any():
        out[o[: np.max(np.nonzero(ok)) + 1]] = True
    return out


def bh_adjust(p):
    return stats.false_discovery_control(p, method="bh")


def own_rank(p, alpha=0.05):
    """The rule of the code's figure scripts: each p-value against its own rank / n x alpha."""
    p = np.asarray(p, float)
    r = stats.rankdata(p, method="ordinal")
    return p < alpha * r / len(p)


def correlations(nodes, a, b):
    """Spearman's rho of two columns per patient, two-sided, with both corrections."""
    rows = []
    for p, g in nodes.groupby("subj"):
        r = stats.spearmanr(g[a], g[b])
        rows.append((p, len(g), r.statistic, r.pvalue))
    t = pd.DataFrame(rows, columns=["patient", "n", "rho", "p"]).set_index("patient")
    t["sig"] = bh(t.p)
    t["sig_own_rank"] = own_rank(t.p)
    return t


QUANTILES = {"R type 7": "linear", "MATLAB prctile": "hazen"}


def quartiles(v):
    return {k: np.quantile(v, [0.25, 0.5, 0.75], method=q) for k, q in QUANTILES.items()}


def lmm(data, y, xs, group="subj"):
    """Linear model with a random intercept per group, by REML, the default of lme4's lmer.

    The likelihood is profiled over the ratio of the between-group to the residual variance.
    p-values and intervals use the t distribution with n - (fixed effects + 2) degrees of freedom,
    as the criterion says (852 for 857 electrodes and three fixed effects).
    """
    Y = data[y].to_numpy(float)
    X = np.column_stack([np.ones(len(data))] + [data[x].to_numpy(float) for x in xs])
    g = pd.factorize(data[group])[0]
    n, k = X.shape
    size = np.bincount(g)

    def whiten(theta2, v):
        # V^-1/2 for V = I + theta2 J in each group
        shrink = (1 - 1 / np.sqrt(1 + theta2 * size)) / size
        s = np.zeros((len(size),) + v.shape[1:])
        np.add.at(s, g, v)
        return v - (s * shrink.reshape(-1, *[1] * (v.ndim - 1)))[g]

    def fit(theta2):
        xw, yw = whiten(theta2, X), whiten(theta2, Y)
        xtx = xw.T @ xw
        beta = np.linalg.solve(xtx, xw.T @ yw)
        rss = ((yw - xw @ beta) ** 2).sum()
        s2 = rss / (n - k)
        dev = (n - k) * np.log(s2) + np.log(1 + theta2 * size).sum() + np.linalg.slogdet(xtx)[1]
        return dev, beta, s2, np.linalg.inv(xtx) * s2

    o = optimize.minimize_scalar(
        lambda q: fit(np.exp(q))[0], bounds=(-12, 6), method="bounded", options=dict(xatol=1e-10)
    )
    theta2 = float(np.exp(o.x))
    _, beta, s2, cov = fit(theta2)
    se = np.sqrt(np.diag(cov))
    df = n - k - 2
    t = beta / se
    half = stats.t.ppf(0.975, df) * se
    tab = pd.DataFrame(
        dict(coef=beta, se=se, t=t, p=2 * stats.t.sf(np.abs(t), df), low=beta - half, high=beta + half),
        index=["(Intercept)"] + list(xs),
    )
    between = theta2 * s2
    fixed = np.var(X @ beta, ddof=1)
    tot = fixed + between + s2
    return dict(
        table=tab,
        df=df,
        n=n,
        between=between,
        residual=s2,
        icc=between / (between + s2),
        fixed=fixed,
        r2_marginal=fixed / tot,
        r2_conditional=(fixed + between) / tot,
    )


# ---- the recordings ----------------------------------------------------------------------------


def evoked(snap, p, run, pair, shift=0):
    """The averaged, re-referenced response to one stimulated pair, from the raw recording.

    Follows the code (preprocess_ECoG.m, rerefCCEPdata.m): the ten pulses of a pair (either
    polarity), -2 to 2 s, less the median of -2 to -0.1 s; in each pulse, less the median of the
    low-variance signals. Reads only the bytes of those epochs. `shift` moves the epochs by that
    many samples, as a control. Returns channels x 8192 samples, in the order of `contacts`.
    """
    stem = f"{sub(p)}/ses-1/ieeg/{sub(p)}_ses-1_task-SPESclin_run-{run}_"
    ch = snap.tsv(stem + "channels.tsv")
    keep = ch.type.isin(["ECOG", "SEEG"]).values
    names = list(ch.name[keep])
    ev = snap.tsv(stem + "events.tsv")
    a, b = pair
    first = ev.index[ev.electrical_stimulation_site == f"{a}-{b}"]
    second = ev.index[ev.electrical_stimulation_site == f"{b}-{a}"]
    start = ev.loc[list(first) + list(second), "sample_start"].astype(int).values[:10] + shift
    eeg, nb = stem + "ieeg.eeg", 4 * len(ch)
    n_samples = snap.files[eeg]["size"] // nb
    start = [s for s in start if s - 4096 >= 0 and s + 4096 <= n_samples]

    def epoch(s):
        raw = snap.read_range(eeg, (s - 4096) * nb, (s + 4096) * nb)
        return np.frombuffer(raw, "<f4").reshape(-1, len(ch))[:, keep].T.astype(float)

    with ThreadPoolExecutor(5) as ex:
        trials = np.stack(list(ex.map(epoch, start)))
    tt = np.arange(1, 8193) / 2048 - 2
    base = (tt > -2) & (tt < -0.1)
    trials -= np.median(trials[:, :, base], axis=2, keepdims=True)
    trials[:, [names.index(a), names.index(b)]] = np.nan
    pre, post = (tt > -0.5) & (tt < -0.1), (tt > 0.01) & (tt < 0.1)
    for x in trials:
        v_car = np.var(np.nanmean(x, 0)[pre], ddof=1)
        v_pre, v_post = np.var(x[:, pre], axis=1, ddof=1), np.var(x[:, post], axis=1, ddof=1)
        used = list(np.flatnonzero((v_post < v_car) & (v_pre < v_car)))
        need = int(np.ceil(0.1 * (np.isfinite(x[:, 0]).sum() + 2)))
        rest = [k for k in np.argsort(v_post) if k not in used and np.isfinite(v_post[k])]
        used += rest[: max(0, need - len(used))]
        x -= np.median(x[used], axis=0)
    avg = trials.mean(0)
    return avg - np.median(avg[:, base], axis=1, keepdims=True), len(start)
E
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
% determine which channels have a variance lower than
        % the CAR
        idx_usedCAR = varChanccep < varCARprio & varChanprio < varCARprio;

        % I want minimal 5% of the electrodes included in the CARlowvar. If
        % the above does not result in at least 10% of the electrodes, I
        % will include the electrodes with lowest variance in the period
        % for ccep (0.01:0.1s), but first I remove the channels that are
        % already used in CARlowvar in the previous step
        [~,sort_varChan] = sort(varChanccep,'ascend');
        sort_varChan_excl_usedCAR = sort_varChan;
        sort_varChan_excl_usedCAR(ismember(sort_varChan,find(idx_usedCAR==1))) = [];

        % determine which channels are included in CAR, with a minimum of
        % 10% of the total amount of channels
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/1c1e1dc7860454a994682ae29ec01e50/dataviz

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
date -u; grep -n -i -m12 "slot\|#2a78\|surface" /tmp/claude-1001/bundled-skills/2.1.354/1c1e1dc7860454a994682ae29ec01e50/dataviz/references/palette.md | cut -c1-250
cd $TMPDIR/w; mkdir -p cpp; curl -sL https://raw.githubusercontent.com/cran/jaccard/f6d3888a59067b5d2ab1751e948923bd480f8ed9/src/jaccard_mca_rcpp.cpp > cpp/j.cpp; wc -l cpp/j.cpp
cat > cpp/Rcpp.h <<'E'
#pragma once
#include <vector>
#include <cstdio>
namespace Rcpp{ struct N{const char*n; double v; N(const char*a):n(a),v(0){} N operator=(double x){N r(n);r.v=x;return r;} };
inline N Named(const char*a){return N(a);} struct List{double a,b; static List create(N x,N y){List l;l.a=x.v;l.b=y.v;return l;}};}
E
sed -i 's/^#include <iostream>/#include <iostream>\n#include <cstdio>/' cpp/j.cpp
cat >> cpp/j.cpp <<'E'
int main(int c,char**v){auto r=jaccard_mca_rcpp(atof(v[1]),atof(v[2]),atoi(v[3]),atof(v[4]),1e-5);printf("%.12g %.12g\n",r.a/r.b,r.b);}
E
g++ -O2 -std=c++11 -Icpp cpp/j.cpp -o cpp/j && echo built
cat > dev.py <<'E'
import sys,time,subprocess,resource;sys.path.insert(0,"entries/jelsma-2025")
import streef as S,numpy as np,pandas as pd,pickle
pd.set_option("display.width",220)
rng=np.random.default_rng(0)
for m,px,py,mix in [(400,.2,.25,.1),(400,.2,.25,.2),(1500,.2,.23,.06),(1500,.1,.3,.1)]:
  z=rng.random(m)<mix;x=np.where(z,rng.random(m)<px,rng.random(m)<px);u=rng.random(m);y=np.where(z,x,u<py)
  t=S.jaccard_test(x,y);o=subprocess.run(["cpp/j",repr(float(x.mean())),repr(float(y.mean())),str(m),repr(float(t["statistic"]))],capture_output=True,text=True).stdout.split()
  print(m,t["p_mca"],o,t["p_all"],t["covered"])
sn=S.Snapshot();t0=time.time();sn.preload();print("pre",time.time()-t0)
P={p:S.load_patient(sn,p) for p in S.PATIENTS};pickle.dump(P,open("P.pkl","wb"))
rows=[]
for p,q in P.items():
  t0=time.time();r=S.jaccard_test(q["sc"],q["ec"]);iu=np.triu_indices(len(q["sc"]),1);r2=S.jaccard_test(q["sc"][iu],q["ec"][iu])
  det=S.effective_network(q,"detected")
  rows.append((p,S.density(q["sc"]),S.density(q["ec"]),S.jaccard(q["sc"],q["ec"]),S.jaccard_expected(q["sc"],q["ec"]),S.jaccard_expected(q["sc"],q["ec"],True),r["p_mca"],r["p_all"],r2["p_mca"],r2["p_all"],S.log_ratio(q["sc"],q["ec"]),S.density(det),S.jaccard(q["sc"],det),S.log_ratio(q["sc"],det),time.time()-t0))
T=pd.DataFrame(rows,columns="p dSC dEC JI exp exp2 pm pa pm1 pa1 ratio dDet JIdet rdet t".split()).set_index("p");print(T.to_string());print(T.median(),T.mean());print(S.quartiles(T.JI),S.quartiles(T.exp))
n=S.node_table(P);n.to_pickle("n.pkl")
for a,b in [("ECD","SCD"),("BC_EC","BC_SC"),("NP","SCD"),("NP_self","SCD"),("NP","ECD"),("NP_self","ECD"),("VEA","SCD")]: print(a,b);print(S.correlations(n,a,b).round(4).T.to_string())
n11=n[~n.subj.isin([9,13])]
for np_ in("NP","NP_self"):
  for d,xs in [(n,[]),(n11,[]),(n,["ECD",np_]),(n11,["ECD",np_,"SOZ","VEA"]),(n11,["ECD",np_,"SOZ"]),(n11,["ECD",np_])]:
    f=S.lmm(d,"SCD",xs);print(len(d),f["df"],"icc",f["icc"],"r2",f["r2_marginal"],f["r2_conditional"]);print(f["table"])
import statsmodels.formula.api as smf
f=smf.mixedlm("SCD~ECD+NP_self",n,groups=n.subj).fit(reml=True);print(f.summary())
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
uv run -q --with requests,pandas,scipy,networkx,statsmodels python dev.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > raw.py <<'E'
import sys,time;sys.path.insert(0,"entries/jelsma-2025")
import streef as S,numpy as np,resource
p=int(sys.argv[1]);sn=S.Snapshot();q=S.load_patient(sn,p)
for r in q["runs"][:1]:
  k=int(np.isfinite(r["sample"]).sum(0).argmax());pair=[r["ch"][i] for i in r["stimsets"][k]]
  f=np.isfinite(r["sample"][:,k]);i=np.flatnonzero(f);s=r["sample"][i,k].astype(int)-1;a=r["amplitude"][i,k]
  for sh in (0,2048):
    t0=time.time();e,n=S.evoked(sn,p,r["run"],pair,sh);v=e[i,s];print(p,r["run"],pair,n,len(i),"shift",sh,"r",np.corrcoef(v,a)[0,1],"med abs diff",np.median(abs(v-a)),"med amp",np.median(abs(a)),"max",abs(v-a).max(),round(time.time()-t0,1),"s",flush=True)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
cat > rest.py <<'E'
import pickle,sys;sys.path.insert(0,"entries/jelsma-2025")
import streef as S,numpy as np,pandas as pd,io
n=pd.read_pickle("n.pkl");P=pickle.load(open("P.pkl","rb"))
v=n.VEA;print("48-64",((v>=48)&(v<=64)).mean(),"of<=64",((v>=48)&(v<=64)).sum()/(v<=64).sum(),"n",((v>=48)&(v<=64)).sum(),(v>64).sum(),(v==0).sum(),(v>=48).mean());print(n.assign(b=(v>=48)&(v<=64)).groupby("subj").b.mean().round(3).to_dict())
sh=n.groupby("subj").SOZ.mean()*100;print(sh.round(1).to_dict(),"11",S.quartiles(sh.drop([9,13])),"13",S.quartiles(sh))
for c in("NP","NP_self"):
  g=n[~n.subj.isin([9,13])];k=0;l=0;o=[]
  for p,h in g.groupby("subj"):
    a,b=h[h.SOZ==1][c],h[h.SOZ==0][c];m=(a<h[c].median()).sum();o.append((p,round(a.median(),1),round(b.median(),1),m,len(a)));k+=a.median()<b.median();l+=m
  print(c,o,k,l,g.SOZ.sum())
rng=np.random.default_rng(1)
for p,q in P.items():
  D=np.linalg.norm(q["xyz"][:,None]-q["xyz"][None],axis=2);iu=np.triu_indices(len(D),1);f=lambda M:np.median(D[iu][M[iu]==1])
  sc=q["sc"];N=len(sc);sf=[]
  for _ in range(200): z=rng.permutation(N);sf.append(f(sc[np.ix_(z,z)]))
  r1=np.roll(sc,1,(0,1));r3=np.roll(sc,5,(0,1));print(p,"med dist SC edges",round(f(sc),1),"shift1",round(f(r1),1),"shift5",round(f(r3),1),"shuffled",np.round(np.quantile(sf,[0,.5]),1),"EC",round(f(q["ec"]),1))
E
RUN="uv run -q --with requests,pandas,scipy,networkx python"
$RUN rest.py > rest.out 2>&1 & $RUN raw.py 1 > r1.out 2>&1 & $RUN raw.py 6 > r6.out 2>&1 & wait; cat rest.out r1.out r6.out
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -c 9000; python -c "import yaml,jsonschema,nbformat; print('ok')"; sed -n 18,30p /tmp/claude-1001/bundled-skills/2.1.354/1c1e1dc7860454a994682ae29ec01e50/dataviz/references/palette.md; grep -rn "openneuro:" entries/*/entry.yaml | head -2
```

```
48-64 0.8051341890315052 of<=64 0.8165680473372781 n 690 12 1 0.8191365227537923
{1: 0.933, 2: 0.901, 3: 0.984, 4: 0.866, 5: 0.862, 6: 0.841, 7: 0.851, 8: 0.9, 9: 0.594, 10: 0.647, 11: 0.766, 12: 0.741, 13: 0.691}
{1: 35.6, 2: 5.6, 3: 6.6, 4: 22.4, 5: 19.0, 6: 31.8, 7: 8.5, 8: 18.0, 9: 0.0, 10: 30.9, 11: 23.4, 12: 6.9, 13: 0.0} 11 {'R type 7': array([ 7.70359501, 18.96551724, 27.14330413]), 'MATLAB prctile': array([ 7.30007337, 18.96551724, 29.01282854])} 13 {'R type 7': array([ 6.55737705, 18.        , 23.40425532]), 'MATLAB prctile': array([ 6.32648349, 18.        , 25.27377972])}
NP [(1, np.float64(49.6), np.float64(58.4), np.int64(30), 37), (2, np.float64(47.4), np.float64(47.3), np.int64(2), 4), (3, np.float64(46.1), np.float64(44.9), np.int64(2), 4), (4, np.float64(43.0), np.float64(48.6), np.int64(10), 15), (5, np.float64(36.7), np.float64(44.2), np.int64(8), 11), (6, np.float64(32.5), np.float64(32.9), np.int64(7), 14), (7, np.float64(57.9), np.float64(40.9), np.int64(0), 4), (8, np.float64(23.5), np.float64(26.1), np.int64(6), 9), (10, np.float64(30.4), np.float64(35.3), np.int64(14), 21), (11, np.float64(22.1), np.float64(26.7), np.int64(9), 11), (12, np.float64(27.6), np.float64(36.4), np.int64(4), 4)] 8 92 134
NP_self [(1, np.float64(49.4), np.float64(58.0), np.int64(29), 37), (2, np.float64(47.3), np.float64(47.3), np.int64(2), 4), (3, np.float64(45.8), np.float64(43.9), np.int64(2), 4), (4, np.float64(42.7), np.float64(47.7), np.int64(10), 15), (5, np.float64(36.1), np.float64(44.0), np.int64(8), 11), (6, np.float64(31.5), np.float64(32.8), np.int64(8), 14), (7, np.float64(57.5), np.float64(40.5), np.int64(0), 4), (8, np.float64(23.3), np.float64(25.7), np.int64(6), 9), (10, np.float64(30.3), np.float64(35.3), np.int64(14), 21), (11, np.float64(21.7), np.float64(26.3), np.int64(9), 11), (12, np.float64(27.4), np.float64(36.2), np.int64(4), 4)] 8 92 134
1 med dist SC edges 51.8 shift1 53.3 shift5 56.9 shuffled [51.  54.5] EC 26.5
2 med dist SC edges 33.
[... 18 more lines not kept]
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
[... 287 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ord.py <<'E'
import pickle,re,itertools,time,sys;import numpy as np;from scipy import stats
P=pickle.load(open("P.pkl","rb"))
def blocks(ch):
  g=[re.match(r"[A-Za-z']+",c)[0] for c in ch];o=[];
  for i,x in enumerate(g):
    if not o or o[-1][0]!=x:o.append((x,[]))
    o[-1][1].append(i)
  return o
for p,q in P.items():
  D=np.linalg.norm(q["xyz"][:,None]-q["xyz"][None],axis=2);sc,ec=q["sc"],q["ec"];b=blocks(q["ch"]);N=len(sc)
  J=lambda i:(sc[np.ix_(i,i)]&ec).sum()/(sc[np.ix_(i,i)]|ec).sum()
  # within/between block fraction
  near=D<15;np.fill_diagonal(near,False);print(p,[(x,len(i)) for x,i in b],"P(SC|<15mm)",round(sc[near].mean(),2),"P(SC|>=15)",round(sc[~near].mean(),3),"lag1 frac",round(np.mean(np.diag(sc,1)),2), "own dist rho",round(stats.spearmanr(D[np.triu_indices(N,1)],sc[np.triu_indices(N,1)])[0],3))
q=P[1];D=np.linalg.norm(q["xyz"][:,None]-q["xyz"][None],axis=2);sc,ec=q["sc"],q["ec"];b=blocks(q["ch"]);N=104
# sc in unknown order: perm assigns each SC position an electrode
res=[]
for o in itertools.permutations(range(len(b))):
  e=np.concatenate([b[k][1] for k in o])  # SC row i is electrode e[i]
  d=D[np.ix_(e,e)];E=ec[np.ix_(e,e)]
  res.append(((d*sc).sum()/sc.sum(),(sc&E).sum()/(sc|E).sum(),[b[k][0] for k in o]))
res.sort(key=lambda r:r[0]);print("identity",(D*sc).sum()/sc.sum());[print(r) for r in res[:6]]
res.sort(key=lambda r:-r[1]);[print(r) for r in res[:6]];print(np.median([r[1] for r in res]))
for x,i in b: 
  print(x,[(y,round(sc[np.ix_(i,j)].mean(),2)) for y,j in b])
# grid geometry within each block: SC prob for grid neighbours
for x,i in b: print(x,[q["ch"][k] for k in i])
import sys
r=lambda m:"\n".join("".join("#" if v else "." for v in w) for w in m)
print(r(sc))
E
uv run -q --with numpy,scipy python ord.py
```

```
1 [('T', 32), ('OT', 32), ('P', 16), ('vT', 6), ('sTv', 5), ('sTm', 7), ('sTa', 6)] P(SC|<15mm) 0.57 P(SC|>=15) 0.259 lag1 frac 0.51 own dist rho -0.033
2 [('T', 32), ('vT', 8), ('sTv', 7), ('sTm', 4), ('sTa', 4), ('sTov', 8), ('sToa', 8)] P(SC|<15mm) 0.66 P(SC|>=15) 0.17 lag1 frac 0.43 own dist rho -0.242
3 [('F', 61)] P(SC|<15mm) 0.71 P(SC|>=15) 0.383 lag1 frac 0.75 own dist rho -0.341
4 [('F', 31), ('IH', 10), ('T', 15), ('sT', 5), ('sF', 6)] P(SC|<15mm) 0.56 P(SC|>=15) 0.195 lag1 frac 0.45 own dist rho -0.379
5 [('T', 32), ('vT', 7), ('sTv', 5), ('sTa', 6), ('F', 8)] P(SC|<15mm) 0.74 P(SC|>=15) 0.271 lag1 frac 0.65 own dist rho -0.518
6 [('AR', 8), ('AHR', 6), ('GPR', 6), ('PHR', 6), ('YFR', 9), ('XFR', 9)] P(SC|<15mm) 0.48 P(SC|>=15) 0.034 lag1 frac 0.53 own dist rho -0.378
7 [('AR', 6), ('AHR', 6), ('PHR', 2), ('GPR', 2), ('AL', 8), ('AHL', 4), ('PHL', 4), ('GPL', 6), ('TML', 5), ('FL', 4)] P(SC|<15mm) 0.32 P(SC|>=15) 0.035 lag1 frac 0.33 own dist rho -0.358
8 [('AR', 4), ('AHR', 5), ('PHR', 7), ('AIR', 6), ('IPR', 5), ('TLR', 7), ('ALR', 6), ('OPR', 5), ('PLR', 5)] P(SC|<15mm) 0.54 P(SC|>=15) 0.217 lag1 frac 0.69 own dist rho -0.311
9 [('ACL', 10), ('GRL', 12), ('TAL', 5), ('FOL', 9), ('OL', 8), ('IFL', 7), ('PEL', 3), ('CL', 7), ('MFL', 7), ('MCL', 10), ('MML', 8), ('VR', 8), ('PR', 7)] P(SC|<15mm) 0.4 P(SC|>=15) 0.033 lag1 frac 0.61 own dist rho -0.36
10 [('AR', 8), ('AHR', 10), ('PHR', 9), ('MR', 7), ('PAR', 5), ('IPR', 10), ('POR', 9), ('TPR', 5), ('OR', 5)] P(SC|<15mm) 0.39 P(SC|>=15) 0.076 lag1 frac 0.63 own dist rho -0.279
11 [('AIL', 8), ('FOL', 4), ('MIL', 2), ('PIL', 8), ('ROL', 5), ('COL', 8), ('SOL', 6), ('POL', 6)] P(SC|<15mm) 0.55 P(SC|>=15) 0.184 lag1 frac 0.7 own dist rho -0.33
12 [('MIL', 6), ('AL', 8), ('IPL', 6), ('FOL', 13), ('TIL', 6), ('AHL', 7), ('PHL', 8), ('ACL', 4)] P(SC|<15mm) 0.45 P(SC|>=15) 0.027 lag1 frac 0.54 own dist rho -0.384
13 [('AIL', 10), ('MIL', 1), ('MFL', 14), ('MBL', 2), ('LBL', 7), ('CML', 7), ('FOL', 8), ('CAL', 8),
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n -i -A3 "data availab\|openneuro\|github" paper/*.txt | cut -c1-900; cat > $TMPDIR/w/q.py <<'E'
import sys;sys.path.insert(0,"entries/jelsma-2025")
import streef as S,numpy as np
sn=S.Snapshot()
for p in (9,13,1): t=S.contacts(sn,p);print(p,t.soz.value_counts().to_dict())
q=S.load_patient(sn,9);i=q["vea"].argmin();print(q["ch"][i],q["vea"][i],q["sc"][i].sum(),q["ec"][i].sum())
print(sn.names("^derivatives/(README|dataset_desc|.*json)"));print(sn.tsv("participants.tsv").to_string())
E
uv run -q --with requests,pandas,scipy,networkx python $TMPDIR/w/q.py; python -c "
import json;s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
print(json.dumps(s['properties']['findings'],indent=0)[:3500]); print(json.dumps(s['properties']['outcomes']['items'].get('allOf',''))[:900])"; grep -n "sanity\|finding-\|0 bytes\|large" tools/entry.py | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/build.py <<'PY'
import nbformat as nbf, yaml, re, sys
C={c["id"]:c for c in yaml.safe_load(open("claims/jelsma-2025.yaml"))["claims"]}
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip()); 
    if tags: c.metadata["tags"]=list(tags)
    cells.append(c)
def claim(i,src,result,extra=""):
    c=C[i]; md(f"### `{i}`\n\n> {' '.join(c['statement'].split())}\n\nSource: {' '.join(c['source'].split())}.\n\n{extra}")
    code(src,f"claim:{i}"); md("**Result: "+result)
ids=list(C)
md(f"""# Reproducing Jelsma et al. (2025) from OpenNeuro ds005448

**Paper.** Jelsma SB, Zijlmans M, Heijink IB, Hoefnagels FWA, Raemaekers M, Otte WM, van Blooijs D, van Klink NEC et al. (2025). Structural and effective brain connectivity in focal epilepsy. *NeuroImage: Reports*. [doi:10.1016/j.ynirp.2025.100274](https://doi.org/10.1016/j.ynirp.2025.100274). The claims file was written from the full text in PubMed Central (PMC12489785) and the supplement.

**Dataset.** [OPENNEURO:ds005448](https://openneuro.org/datasets/ds005448/versions/1.0.0), "STReEF", snapshot 1.0.0, doi:10.18112/openneuro.ds005448.v1.0.0. The paper names the dataset without a version. 1.0.0 is pinned because it is the only published snapshot (listed in the data check). The checksum (`id`) of every file read is printed at the end of the data check.

**What the dataset holds.** For 13 patients (5 ECoG, 8 sEEG): the recordings during single pulse electrical stimulation (SPES), electrode tables, and under `derivatives/` the authors' own structural and effective networks, the evoked responses (CCEPs) their detector found with the result of the visual check, the table given to the multilevel model, and that model's output. The diffusion MRI, T1 and CT images are not in it.

**What this tests.** The claims are tested on the authors' deposited networks, as the claims file asks. The effective networks are rebuilt from the deposited checked CCEPs, and the CCEP amplitudes are checked against the recordings. The structural networks can only be taken as they are. All measures and statistics are computed again here; the deposited model output is used only for comparison.

**Outside sources.** No outside data. The test of the R package `jaccard` was written in Python from its source (see `streef.py`).

| Claim | Tested or blocked |
|---|---|
"""+"\n".join(f"| `{i}` | Tested |" for i in ids))
code("""
import json
import re
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
from scipy import stats

import streef as S

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
INK, INK2, BLUE = "#191919", "#666666", "#257de0"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "text.color": INK, "font.size": 9})

snap = S.Snapshot()  # openneuro ds005448, snapshot 1.0.0
small = snap.preload()
P = {p: S.load_patient(snap, p) for p in S.PATIENTS}
nodes = S.node_table(P)
eleven = nodes[~nodes.subj.isin(S.NO_SOZ)]


def within(value, expected, tolerance):
    return f"{value:.4f} (paper {expected}, tolerance {tolerance:g}): " + (
        "within" if abs(value - expected) <= tolerance + 1e-12 else "OUTSIDE")
""")
md("## Data check\n\nCounts, units and ranges of what the analysis uses, and each description checked against the values. The counts of Table 1 are typed in for comparison only.")
code("""
q = '{ dataset(id: "ds005448") { snapshots { tag created } } }'
print("published snapshots:", requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60).json()["data"]["dataset"]["snapshots"])
print(len(snap.files), "files,", round(sum(f["size"] for f in snap.files.values()) / 1e9, 1), "GB; read here whole:", len(small))
table1 = {1: (104, 112, 37), 2: (71, 72, 4), 3: (61, 64, 4), 4: (67, 80, 15), 5: (58, 64, 11), 6: (44, 67, 14), 7: (47, 88, 4),
          8: (50, 78, 9), 9: (101, 121, None), 10: (68, 90, 21), 11: (47, 89, 11), 12: (58, 103, 4), 13: (81, 142, None)}
rows = []
for p, q in P.items():
    t, inc = S.included(snap, p)
    ix = [list(t.name).index(c) for c in q["ch"]]
    rows.append(dict(
        patient=p, modality=q["modality"], included=len(q["ch"]), all=len(t), soz=int(q["soz"].sum()), table1=table1[p],
        rule_gives_same=list(t.name[inc]) == q["ch"],
        soz_matches_tsv=bool(((t.soz == "yes").values[ix] == q["soz"]).all()),
        xyz_matches_tsv=bool(np.allclose(t[["x", "y", "z"]].iloc[ix].astype(float), q["xyz"])),
        symmetric=bool((q["sc"] == q["sc"].T).all() and (q["ec"] == q["ec"].T).all()),
        diag=int(np.trace(q["sc"]) + np.trace(q["ec"])),
        runs=len(q["runs"]), pairs=sum(len(r["stimsets"]) for r in q["runs"]),
        detected=sum(int(np.isfinite(r["sample"]).sum()) for r in q["runs"]), checked=sum(int(r["checked"].sum()) for r in q["runs"]),
        ec_rebuilt_differs=int((S.effective_network(q) != q["ec"]).sum())))
print(pd.DataFrame(rows).set_index("patient").to_string())
print("electrodes:", len(nodes), " (852 degrees of freedom in the paper = 857 - 5)")
print("values in the matrices:", sorted({int(v) for q in P.values() for v in np.unique(q["sc"])} | {int(v) for q in P.values() for v in np.unique(q["ec"])}))
print(nodes[["SCD", "ECD", "NP", "VEA"]].describe().loc[["min", "50%", "max"]].round(2).to_string(), "\\n(degrees in connections, NP in mm, VEA in mm3)")
hashes = {snap.files[r["file"]]["id"] for q in P.values() for r in q["runs"]}
eeg = snap.names("_ieeg.eeg$")
print("recordings:", len(eeg), "with", len({snap.files[n]["id"] for n in eeg}), "distinct checksums; CCEP files:", sum(len(q["runs"]) for q in P.values()), "with", len(hashes), "distinct")
print("patients with the same electrode coordinates as another:", sum(np.array_equal(P[a]["xyz"], P[b]["xyz"]) for a in P for b in P if a < b))
""","sanity")
code("""
# The deposited model table and model output, against the values computed here from the matrices
lmm_in = snap.csv("derivatives/input_LMM_model.csv")
for c in ["SCD", "ECD", "SOZ", "VEA"]:
    print(c, "in input_LMM_model.csv equals the matrices:", bool((lmm_in[c].values == nodes[c].values).all()))
print("largest difference in NP (mm):", round(np.abs(lmm_in.NP - nodes.NP).max(), 3), "| counting each electrode's zero distance to itself:", round(np.abs(lmm_in.NP - nodes.NP_self).max(), 6))

# Pulses, currents and sampling in the events and channel tables
for n in snap.names("_events.tsv$"):
    e = snap.tsv(n); e = e[e.trial_type == "electrical_stimulation"]
    pair = e.electrical_stimulation_site.map(lambda s: "-".join(sorted(s.split("-"))))
    c = snap.tsv(n.replace("_events", "_channels"))
    j = json.loads(snap.read(n.replace("_events.tsv", "_ieeg.json")))
    size = snap.files[n.replace("_events.tsv", "_ieeg.eeg")]["size"]
    print(n[4:12], n[-21:-11], "pulses", len(e), "| pairs", pair.nunique(), "| median pulses per pair", pair.value_counts().median(),
          "| A", sorted(set(e.electrical_stimulation_current)), "| Hz", list(c.sampling_frequency.unique()),
          "| duration s", j["RecordingDuration"], "file", size / 4 / len(c) / 2048)
""")
md("""**The recordings, the events and the CCEP files share one clock.** For each run, the stimulated pair with the most detected CCEPs is averaged from the raw recording as the code does, and its value at each deposited CCEP sample is compared with the deposited amplitude. Epochs one second late are the control. This also shows that each CCEP file belongs to the recording it is filed with.""")
code("""
rows = []
for p, q in P.items():
    for r in q["runs"]:
        found = np.isfinite(r["sample"])
        k = int(found.sum(0).argmax())
        ch = np.flatnonzero(found[:, k])
        at, amp = r["sample"][ch, k].astype(int) - 1, r["amplitude"][ch, k]
        pair = [r["ch"][i] for i in r["stimsets"][k]]
        erp, n = S.evoked(snap, p, r["run"], pair)
        late, _ = S.evoked(snap, p, r["run"], pair, shift=2048)
        rows.append((p, r["run"], "-".join(pair), n, len(ch), np.median(np.abs(amp)), np.abs(erp[ch, at] - amp).max(), np.median(np.abs(late[ch, at] - amp))))
clock = pd.DataFrame(rows, columns=["patient", "run", "pair", "pulses", "CCEPs", "median |amplitude| uV", "largest difference uV", "median difference, 1 s late"])
print(clock.round(3).to_string(index=False))
""")
md("""**The order of the structural nodes.** The structural files hold a matrix and a list of volumes without electrode names, so their rows can only be assumed to follow `ch_select` in the effective file. Streamline networks connect near areas more often than far ones. If the order is right, electrodes within 15 mm should be connected more often than under shuffled orders (1000 shuffles; 15 mm is a standard choice that spans the nearest grid neighbours at 10 mm).""")
code("""
rng = np.random.default_rng(zlib.crc32(b"jelsma-2025/sanity"))
rows = []
for p, q in P.items():
    d = np.linalg.norm(q["xyz"][:, None] - q["xyz"][None], axis=2)
    near = (d < 15) & ~np.eye(len(d), dtype=bool)
    null = [q["sc"][np.ix_(z, z)][near].mean() for z in (rng.permutation(len(d)) for _ in range(1000))]
    rows.append((p, q["sc"][near].mean(), np.mean(null), np.max(null), S.density(q["sc"])))
print(pd.DataFrame(rows, columns=["patient", "connected within 15 mm", "shuffled mean", "shuffled max", "density"]).round(3).to_string(index=False))
print("electrode names in the structural files:", [k for k in snap.mat(snap.names("STREEF01.*Structural")[0]) if k[0] != "_"])
""")
md("""The descriptions hold for the electrode counts, SOZ counts, coordinates, inclusion rule, sampling rate and duration, with the exceptions shown next. The effective networks rebuild exactly from the checked CCEPs. The CCEP amplitudes come back from the recordings. In every patient near electrodes are structurally connected more often than under any shuffle, which is consistent with the assumed node order but would not exclude a swap of a few nodes.

### Problems found in the files""")
code("""
# No images: only iEEG and derivatives, although each coordsystem.json points to a T1w image
print("data types:", sorted({n.split("/")[2] for n in snap.files if n.startswith("sub-") and n.count("/") > 2}))
print("NIfTI files:", len(snap.names(r"\\.nii")))
c = json.loads(snap.read(snap.names("coordsystem.json")[0]))["IntendedFor"]
print("IntendedFor:", c, "| in the snapshot:", c in snap.files)
""","finding-no-images")
code("""
# SOZ not determined in patients 9 and 13 (Table 1: ND), but every electrode is marked "no"
for p in S.NO_SOZ:
    print(S.sub(p), S.contacts(snap, p).soz.value_counts().to_dict())
print("description of soz:", json.loads(snap.read(f"{S.sub(9)}/ses-1/ieeg/{S.sub(9)}_ses-1_electrodes.json"))["soz"])
""","finding-soz-undetermined")
code("""
# Age and sex in participants.tsv against Table 1 of the paper
paper = {1: (15, "f"), 2: (28, "f"), 3: (37, "m"), 4: (44, "m"), 5: (18, "m"), 6: (45, "f"), 7: (50, "f"), 8: (50, "f"), 9: (25, "m"), 10: (17, "f"), 11: (17, "f"), 12: (14, "m"), 13: (10, "f")}
t = snap.tsv("participants.tsv").set_index("participant_id")
for p, (age, sex) in paper.items():
    r = t.loc[S.sub(p)]
    if int(r.age) != age or r.sex[0] != sex:
        print(S.sub(p), "file:", r.age, r.sex, "| Table 1:", age, sex)
""","finding-age-sex")
code("""
# Contact areas over the stated maximum of 64 mm3, and one of 0
print(nodes[(nodes.VEA > 64) | (nodes.VEA == 0)][["subj", "ch", "VEA", "SCD"]].to_string(index=False))
""","finding-vea-range")
code("""
# low_cutoff in BIDS is the high-pass edge, high_cutoff the low-pass edge; here they are swapped
for n in snap.names("_channels.tsv$"):
    c = snap.tsv(n)
    print(n[4:12], "low_cutoff", list(c.low_cutoff.unique()), "high_cutoff", list(c.high_cutoff.unique()), "| ieeg.json:",
          json.loads(snap.read(n.replace("_channels.tsv", "_ieeg.json")))["HardwareFilters"])
""","finding-cutoffs-swapped")
code("""
# The recording named inside a CCEP file is another patient's in seven patients; the data are not (clock check above)
for p, q in P.items():
    for r in q["runs"]:
        inside = re.search(r"sub-(STREEF\\d+)", r["data_name"])[1]
        if inside != S.sub(p)[4:]:
            print(r["file"].split("/")[-1], "-> dataName", r["data_name"].split("/")[-1])
""","finding-dataname")
code("""
# Derivatives come with no description, and the structural files with no electrode names
print("descriptions under derivatives/:", snap.names("^derivatives/.*(json|README|txt)$"))
for kind in ["Structural_Connectivity", "Effective_Connectivity", "N1sChecked"]:
    print(kind, [k for k in snap.mat(snap.names("STREEF06.*" + kind)[0]) if k[0] != "_"])
""","finding-derivatives-undescribed")
code("""
# Checksums of the files read (whole files; the recordings are read in part)
for n in sorted(small) + eeg:
    print(snap.files[n]["id"], n)
""")
md("## Similarity between the networks")
code("""
rows = []
for p, q in P.items():
    sc, ec = q["sc"], q["ec"]
    up = np.triu_indices(len(sc), 1)
    whole, once = S.jaccard_test(sc, ec), S.jaccard_test(sc[up], ec[up])
    det = S.effective_network(q, "detected")
    rows.append(dict(
        patient=p, modality=q["modality"], n=len(sc), dSC=S.density(sc), dEC=S.density(ec), dSC_N2=S.density(sc, True), dEC_N2=S.density(ec, True),
        JI=S.jaccard(sc, ec), JI_exp=S.jaccard_expected(sc, ec), JI_exp_N2=S.jaccard_expected(sc, ec, True),
        p_mca=whole["p_mca"], p_all=whole["p_all"], p_once_mca=once["p_mca"], p_once_all=once["p_all"], covered=whole["covered"],
        only_SC=int((sc > ec).sum() // 2), only_EC=int((ec > sc).sum() // 2), both=int((sc & ec).sum() // 2), ratio=S.log_ratio(sc, ec),
        dDet=S.density(det), JI_det=S.jaccard(sc, det), JI_exp_det=S.jaccard_expected(sc, det), ratio_det=S.log_ratio(sc, det)))
nets = pd.DataFrame(rows).set_index("patient")
print(nets[["modality", "n", "dSC", "dEC", "JI", "JI_exp", "only_SC", "only_EC", "both", "ratio"]].round(3).to_string())
""")
claim("network-density","""
print("(a) median over patients: structural", within(nets.dSC.median(), 0.20, 0.02), "| effective", within(nets.dEC.median(), 0.23, 0.023))
print("(b) mean over patients:   structural", within(nets.dSC.mean(), 0.20, 0.02), "| effective", within(nets.dEC.mean(), 0.23, 0.023))
print("patients with the structural network less dense:", int((nets.dSC < nets.dEC).sum()), "of 13")
print("variant, divided by N squared: median", nets.dSC_N2.median().round(4), nets.dEC_N2.median().round(4), "mean", nets.dSC_N2.mean().round(4), nets.dEC_N2.mean().round(4))
print("variant, effective networks from the detector alone: median", nets.dDet.median().round(4), "mean", nets.dDet.mean().round(4))
for m, g in nets.groupby("modality"):
    print(m, "median structural", g.dSC.median().round(3), "effective", g.dEC.median().round(3))
""","""reproduced.** With medians over patients (reading a) the densities are 0.200 and 0.240, both within tolerance, and the structural one is the lower. With means (reading b) they are 0.192 and 0.276, and the effective one is outside. The structural network is the less dense in 11 of 13 patients; patients 3 and 4 have it the other way, as does patient 1.""")
claim("ji-median","""
q = S.quartiles(nets.JI)
print("median", within(nets.JI.median(), 0.25, 0.025))
for k, v in q.items():
    print(k, "| Q1", within(v[0], 0.20, 0.02), "| Q3", within(v[2], 0.29, 0.029))
print("variant, detector alone: median", nets.JI_det.median().round(3), {k: v.round(3).tolist() for k, v in S.quartiles(nets.JI_det).items()})
print("range over patients", nets.JI.min().round(3), "to", nets.JI.max().round(3))
""","""reproduced.** The median is 0.252. The quartiles are 0.213 and 0.284 with R's definition and 0.207 and 0.288 with MATLAB's, all within tolerance. Without the visual check of the CCEPs the median would be 0.208.""")
claim("fig4a-ji-above-chance","""
adj = {k: S.bh_adjust(nets[k]) for k in ["p_mca", "p_all", "p_once_mca", "p_once_all"]}
print(pd.DataFrame({"JI": nets.JI, "expected": nets.JI_exp, "p (package, whole matrix)": adj["p_mca"], "p (all configurations)": adj["p_all"],
                    "variant: each pair once": adj["p_once_mca"], "each pair once, all configurations": adj["p_once_all"]}).to_string(float_format=lambda v: f"{v:.3g}"))
ok = (nets.JI > nets.JI_exp) & (adj["p_mca"] < 1e-4) & (adj["p_all"] < 1e-4)
print("above expectation with adjusted p < 0.0001:", int(ok.sum()), "of 13; largest p over all configurations", f"{adj['p_all'].max():.2g}", "and with each pair once", f"{adj['p_once_all'].max():.2g}")
print("median expected index", nets.JI_exp.median().round(3), {k: v.round(3).tolist() for k, v in S.quartiles(nets.JI_exp).items()}, "(abstract: 0.1, 0.07 to 0.17)")
print("variant, densities over N squared: median", nets.JI_exp_N2.median().round(3), "| smallest observed / expected", (nets.JI / nets.JI_exp).min().round(2))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.4))
ax[0].scatter(nets.index, nets.JI_exp, marker="_", s=120, color=INK2, linewidths=2, label="expected by chance")
ax[0].scatter(nets.index, nets.JI, s=45, color=BLUE, label="observed", edgecolors="white")
ax[0].set(xticks=S.PATIENTS, xlabel="patient (1 to 5 ECoG, 6 to 13 sEEG)", ylabel="Jaccard index", ylim=(0, 0.5))
ax[0].legend(frameon=False, loc="upper right", ncols=2)
ax[1].axhline(0, color=INK2, lw=0.8)
ax[1].vlines(nets.index, 0, nets.ratio, color=BLUE, lw=2)
ax[1].scatter(nets.index, nets.ratio, s=45, color=BLUE, edgecolors="white")
ax[1].set(xticks=S.PATIENTS, xlabel="patient (1 to 5 ECoG, 6 to 13 sEEG)", ylabel="log10 (structural only / effective only)", ylim=(-1.2, 0.5))
plt.tight_layout(); plt.show()
print("all points are inside the axes: index", nets.JI_exp.min().round(3), "to", nets.JI.max().round(3), "| ratio", nets.ratio.min().round(2), "to", nets.ratio.max().round(2))
""","""reproduced.** The index is above its expectation in all 13 patients, with adjusted p < 0.0001 in each. The package's sum gives 0, because no configuration it covers is as extreme; over all configurations the largest p is far below 0.0001, and it stays so when each pair of electrodes is counted once. The median expected index is 0.103, as in the abstract. The test takes connections as independent, which connections that share an electrode are not.""")
claim("fig4b-seeg-more-effective","""
g = nets.loc[S.SEEG]
print(g[["only_SC", "only_EC", "ratio", "ratio_det"]].round(3).to_string())
print("below zero:", int((g.ratio < 0).sum()), "of 8; closest to zero", g.ratio.max().round(3), "in patient", g.ratio.idxmax())
""","""reproduced.** The ratio is below zero in all eight sEEG patients. In patient 8 it is close to zero (-0.034). The variant with every detected CCEP (`ratio_det`) is below zero in all eight too.""")
claim("fig4b-ecog-ratio-varies","""
g = nets.loc[S.ECOG]
print(g[["only_SC", "only_EC", "ratio", "ratio_det"]].round(3).to_string())
print("positive:", int((g.ratio > 0).sum()), "negative:", int((g.ratio < 0).sum()), "range", g.ratio.min().round(3), "to", g.ratio.max().round(3))
""","""reproduced.** Three ECoG patients (1, 3, 4) have more structural-only connections and two (2, 5) more effective-only ones, over a range of -0.40 to 0.23.""")
claim("fig5-example-patients","""
a, b = nets.loc[5], nets.loc[4]
print("patient 5 index", within(a.JI, 0.36, 0.036), "| structural only", a.only_SC, "effective only", a.only_EC, "both", a.both, "| ratio", round(a.ratio, 3))
print("patient 4 index", within(b.JI, 0.21, 0.021), "| structural only", b.only_SC, "effective only", b.only_EC, "both", b.both, "| ratio", round(b.ratio, 3))
print("ratio of patient 4 above zero:", b.ratio > 0, "| patient 5 closer to zero:", abs(a.ratio) < abs(b.ratio))
""","""reproduced.** The indices are 0.365 (patient 5) and 0.213 (patient 4). Patient 4 has more structural-only than effective-only connections (ratio 0.23), and the ratio of patient 5 (-0.03) is the closer to zero.""")
md("## Node measures in each patient")
code("""
def show(t, extra=None):
    t = t.assign(p=t.p.map(lambda v: f"{v:.2g}"), rho=t.rho.round(3))
    print((t if extra is None else t.assign(**extra)).to_string())
""")
claim("fig6-degree-correlation","""
r = S.correlations(nodes, "ECD", "SCD")
show(r)
pos = r.sig & (r.rho > 0)
print("significant and positive:", int(pos.sum()), "of 13 (paper 9); without:", list(r.index[~pos]), "(paper 1, 4, 10, 12)")
print("significant and negative:", int((r.sig & (r.rho < 0)).sum()), "| before correction:", int(((r.p < 0.05) & (r.rho > 0)).sum()), "| variant, the code's FDR rule:", int((r.sig_own_rank & (r.rho > 0)).sum()))
print("not included in the count with patient 10:", "p =", round(r.p[10], 4), "against its line of", round(10 / 13 * 0.05, 4))

fig, axes = plt.subplots(2, 7, figsize=(14, 4.4))
for ax, p in zip(axes.flat, S.PATIENTS):
    g = nodes[nodes.subj == p]
    ax.scatter(g.ECD, g.SCD, s=14, color=BLUE, alpha=0.5, linewidths=0)
    ax.set_title(f"{p} ({P[p]['modality']}): rho {r.rho[p]:.2f}{' *' if r.sig[p] else ''}", fontsize=9)
    ax.set(xlim=(-2, None), ylim=(-2, None))
axes[1, 6].axis("off")
fig.supxlabel("effective degree"); fig.supylabel("structural degree")
plt.tight_layout(); plt.show()
print("* significant after correction. Axes fit each patient's data; degrees range over", nodes.ECD.min(), "to", nodes.ECD.max(), "effective and", nodes.SCD.min(), "to", nodes.SCD.max(), "structural")
""","""reproduced.** Nine patients have a significant positive correlation. The four without are 1, 4, 10 and 12, the ones the Discussion names. Patient 10 has p = 0.047 before correction and does not pass it.""")
claim("figs5-betweenness-correlation","""
r = S.correlations(nodes, "BC_EC", "BC_SC")
show(r)
print("p < 0.05 before correction:", int((r.p < 0.05).sum()), "(paper 4), patients", list(r.index[r.p < 0.05]))
print("after correction:", int(r.sig.sum()), "(paper 3), patients", {int(p): round(r.rho[p], 2) for p in r.index[r.sig]})
print("variant, the code's FDR rule:", int(r.sig_own_rank.sum()))
""","""reproduced.** Four patients (1, 2, 3, 5) have p < 0.05 and three (1, 2, 5) remain after correction. The correlation in patient 1 is negative (-0.25), so two of the three are positive, where the legend of Figure S5 says three are.""")
nptxt="Node proximity is computed to the other electrodes, as the Methods and the criterion say. The deposited table counts the electrode's zero distance to itself as well; that is shown as a variant."
claim("figs1-np-structural-degree","""
printed = [0.26, -0.44, -0.43, -0.54, -0.62, 0.14, -0.46, -0.45, -0.34, -0.48, -0.25, -0.43, -0.35]
r, v = S.correlations(nodes, "NP", "SCD"), S.correlations(nodes, "NP_self", "SCD")
show(r, {"printed in Figure S1": printed, "rho with self": v.rho.round(3)})
for name, t in [("to the others", r), ("with the distance to itself", v)]:
    print(name, "| negative:", int((t.sig & (t.rho < 0)).sum()), "(paper 10) | positive:", int((t.sig & (t.rho > 0)).sum()), "(paper 1), patients", list(t.index[t.sig & (t.rho > 0)]), "| none:", list(t.index[~t.sig]), "(paper 6, 11)")
print("largest difference from the printed values:", np.abs(r.rho - printed).max().round(3), "| code's FDR rule:", int(r.sig_own_rank.sum()), "significant")
""","""reproduced.** Ten patients have a significant negative correlation and patient 1 a positive one; patients 6 and 11 have none. The coefficients match those printed in Figure S1 to within 0.01.""",nptxt)
claim("figs2-np-effective-degree","""
printed = [-0.54, -0.59, -0.76, -0.32, -0.75, 0.0013, -0.79, -0.86, -0.73, -0.55, -0.58, -0.38, -0.68]
r, v = S.correlations(nodes, "NP", "ECD"), S.correlations(nodes, "NP_self", "ECD")
show(r, {"printed in Figure S2": printed, "rho with self": v.rho.round(3)})
for name, t in [("to the others", r), ("with the distance to itself", v)]:
    print(name, "| negative:", int((t.sig & (t.rho < 0)).sum()), "(paper 12) | none:", list(t.index[~t.sig]), "(paper 6)")
print("largest difference from the printed values:", np.abs(r.rho - printed).max().round(3), "| code's FDR rule:", int(r.sig_own_rank.sum()), "significant")
""","""reproduced.** Twelve patients have a significant negative correlation and patient 6 has none. The coefficients match those printed in Figure S2 to within 0.01.""",nptxt)
claim("figs3-vea-distribution","""
v = nodes.VEA
top = (v >= 48) & (v <= 64)
print("bins 0-16, 16-32, 32-48, 48-64 (last closed):", np.histogram(v[v <= 64], bins=[0, 16, 32, 48, 64])[0], "| above 64:", int((v > 64).sum()), "| range", v.min(), "to", v.max())
print("48 to 64 mm3:", int(top.sum()), "of", len(v), "=", top.mean().round(3), "| of the areas up to 64:", (top.sum() / (v <= 64).sum()).round(3))
print("per patient:", top.groupby(nodes.subj).mean().round(2).to_dict())
""","""reproduced.** 690 of 857 areas (81%) have a volume of 48 to 64 mm3, and more than half do in every patient (59 to 98%). Twelve areas are above the stated maximum of 64 mm3.""")
claim("figs4-vea-structural-degree","""
r = S.correlations(nodes, "VEA", "SCD")
show(r)
print("without a significant correlation:", int((~r.sig).sum()), "(paper 11) | with:", {int(p): round(r.rho[p], 2) for p in r.index[r.sig]}, "(paper: 2, -0.53; 9, 0.29) | patient 6 before correction p =", round(r.p[6], 3), "(paper 0.043)")
print("variant, the code's FDR rule:", int((~r.sig_own_rank).sum()), "without")
""","""reproduced.** Eleven patients have no significant correlation; patient 2 has a negative one (-0.53) and patient 9 a positive one (0.29).""")
md("""## The multilevel model

A linear model with a random intercept per patient, fitted by restricted maximum likelihood as `lmer` does (`streef.lmm`). The deposited `output_LMM_model.csv` holds the authors' own results, from the table in which node proximity counts the distance to itself. Fitting that table here must return them, which checks the fitting code.""")
code("""
out = snap.csv("derivatives/output_LMM_model.csv")
steps = [("lmm1_t_value", eleven, ["ECD", "NP_self", "SOZ", "VEA"]), ("lmm2_t_value", eleven, ["ECD", "NP_self", "SOZ"]), ("lmm3_t_value", eleven, ["ECD", "NP_self"]), ("lmm_final_t_value", nodes, ["ECD", "NP_self"])]
for col, d, xs in steps:
    t = S.lmm(d, "SCD", xs)["table"].t.values
    print(f"{col:18s} largest difference from the deposited t-values: {np.abs(t - out[col].dropna().values).max():.1e}")
final, final_self = S.lmm(nodes, "SCD", ["ECD", "NP"]), S.lmm(nodes, "SCD", ["ECD", "NP_self"])
print("\\nfinal model, 13 patients, degrees of freedom", final["df"]); print(final["table"].round(5).to_string())
print("\\nvariant, node proximity with the distance to itself"); print(final_self["table"].round(5).to_string())
""")
claim("fig7-icc","""
m, m11 = S.lmm(nodes, "SCD", []), S.lmm(eleven, "SCD", [])
print("13 patients:", within(m["icc"], 0.37, 0.037), "| between", round(m["between"], 2), "within", round(m["residual"], 2), "| deposited ICC", round(out.ICC[0], 4))
print("variant, the eleven patients with a delineated SOZ:", within(m11["icc"], 0.37, 0.037))
""","""reproduced.** The intraclass correlation is 0.372 over the 13 patients (0.351 over the eleven with a delineated SOZ).""")
claim("fig7b-ecd-predicts-scd","""
t = final["table"].loc["ECD"]
print("coefficient", within(t.coef, 0.13, 0.085), f"| 95% CI {t.low:.3f} to {t.high:.3f} (paper 0.04 to 0.21) | t({final['df']}) = {t.t:.2f} (paper 2.79) | p = {t.p:.4f} (paper 0.0054)")
v = final_self["table"].loc["ECD"]; print(f"variant, deposited node proximity: {v.coef:.4f}, t = {v.t:.3f}, p = {v.p:.4f}")
for p in S.PATIENTS:
    w = S.lmm(nodes[nodes.subj != p], "SCD", ["ECD", "NP"])["table"].loc["ECD"]
    print(f"without patient {p}: {w.coef:.3f}, p = {w.p:.2g}", end="; " if p % 3 else "\\n")
""","""reproduced.** The coefficient is 0.125 (95% CI 0.037 to 0.214), t(852) = 2.78, p = 0.0055. With the deposited node proximity it is 0.126 with t = 2.79 and p = 0.0054, the paper's values. The fits without one patient show how much it rests on each.""")
claim("fig7b-np-predicts-scd","""
t = final["table"].loc["NP"]
print("coefficient", within(t.coef, -0.13, 0.075), f"| 95% CI {t.low:.3f} to {t.high:.3f} (paper -0.21 to -0.06) | t({final['df']}) = {t.t:.2f} (paper -3.47) | p = {t.p:.5f} (paper < 0.0001)")
v = final_self["table"].loc["NP"]; print(f"variant, deposited node proximity: {v.coef:.4f}, t = {v.t:.3f}, p = {v.p:.6f} | p in the deposited output: {out.lmm_final_p[2]:.6f}")
""","""reproduced.** The coefficient is -0.133 per mm (95% CI -0.208 to -0.058), t(852) = -3.47. Its p-value is 0.00055, not below 0.0001 as the paper prints; the authors' deposited model output has 0.00055 as well.""")
claim("fig7b-model-r2","""
print("marginal", within(final["r2_marginal"], 0.04, 0.005), "| conditional", within(final["r2_conditional"], 0.42, 0.042))
print("variances: fixed", round(final["fixed"], 2), "between patients", round(final["between"], 2), "residual", round(final["residual"], 2))
print("variant, deposited node proximity:", round(final_self["r2_marginal"], 4), round(final_self["r2_conditional"], 4))
y, fit = nodes.SCD.values, final["table"].coef["(Intercept)"] + nodes[["ECD", "NP"]].values @ final["table"].coef[["ECD", "NP"]].values
size = nodes.groupby("subj").SCD.transform("size").values
u = pd.Series(y - fit).groupby(nodes.subj.values).transform("mean").values * size * final["between"] / (size * final["between"] + final["residual"])
print("another definition, squared correlation of the degree with the prediction: fixed effects", round(np.corrcoef(y, fit)[0, 1] ** 2, 4), "| with the patient effects", round(np.corrcoef(y, fit + u)[0, 1] ** 2, 4))
""","""reproduced, on an assumption about the definition.** With the variance-ratio definition the marginal R2 is 0.036 and the conditional 0.421, both within tolerance. The paper does not define the two values. The squared correlation, another definition in use, is printed above for comparison.""")
claim("fig7a-soz-vea-not-predictors","""
def eliminate(np_col):
    xs, removed = ["ECD", np_col, "SOZ", "VEA"], []
    while True:
        m = S.lmm(eleven, "SCD", xs); t = m["table"].drop("(Intercept)")
        print(t.round(4).to_string(), "| df", m["df"], "\\n")
        worst = t.p.idxmax()
        if t.p[worst] < 0.05:
            return xs, removed
        removed.append((worst, round(t.t[worst], 3), round(t.p[worst], 3))); xs = [x for x in xs if x != worst]
kept, removed = eliminate("NP")
print("removed, in order (t, p):", removed, "| kept:", kept)
print("line drawn in Figure 7:", round(abs(stats.t.ppf(0.05, 670)), 3), "| crossed by a removed predictor:", any(abs(r[1]) > abs(stats.t.ppf(0.05, 670)) for r in removed))
print("electrodes in the SOZ:", int(eleven.SOZ.sum()), "of", len(eleven))
""","""reproduced.** VEA leaves first (t = -0.05, p = 0.96) and the SOZ second (t = -0.85, p = 0.40), the paper's order, and neither crosses the lower line drawn in Figure 7. The interval for the SOZ (-3.1 to 1.2 connections) shows how little the sample says about it, as the paper notes.""")
claim("fig7a-final-model-eleven-patients","""
m = S.lmm(eleven, "SCD", ["ECD", "NP"])
print(m["table"].round(4).to_string(), "| df", m["df"], "| patients", eleven.subj.nunique())
""","""reproduced.** In the eleven patients the effective degree has a positive coefficient (0.144, p = 0.012) and node proximity a negative one (-0.133, p = 0.002).""")
md("## The seizure onset zone")
claim("soz-share-of-nodes","""
share = nodes.groupby("subj").SOZ.mean() * 100
print(share.round(1).to_dict())
for name, s in [("(a) eleven patients", share.drop(S.NO_SOZ)), ("(b) all 13, patients 9 and 13 at zero", share)]:
    for k, v in S.quartiles(s).items():
        print(name, "|", k, "| median", within(v[1], 18, 1.8), "| Q1", within(v[0], 7, 0.7), "| Q3", within(v[2], 25, 2.5))
""","""reproduced.** With all 13 patients and patients 9 and 13 at zero (reading b) the median is 18.0% and the quartiles are 6.6 and 23.4% (R) or 6.3 and 25.3% (MATLAB), all within tolerance. The eleven patients with a delineated SOZ have a median of 19.0%, also within tolerance, but no quartile definition puts both of their quartiles within it. The paper's 18% therefore counts the two patients whose SOZ was not determined as having none.""")
claim("soz-low-node-proximity","""
for col in ["NP", "NP_self"]:
    rows = []
    for p, g in eleven.groupby("subj"):
        a, b = g[g.SOZ == 1][col], g[g.SOZ == 0][col]
        rows.append((p, len(a), a.median(), b.median(), int((a < g[col].median()).sum())))
    t = pd.DataFrame(rows, columns=["patient", "SOZ nodes", "median SOZ", "median other", "SOZ nodes below patient median"]).set_index("patient")
    if col == "NP":
        print(t.round(1).to_string())
    print(col, "| (a) patients with the lower SOZ median:", int((t["median SOZ"] < t["median other"]).sum()), "of 11 | (b) SOZ nodes below their patient's median:",
          t.iloc[:, 3].sum(), "of", t.iloc[:, 0].sum(), "=", round(t.iloc[:, 3].sum() / t.iloc[:, 0].sum(), 3))
""","""reproduced.** The SOZ nodes have the lower median node proximity in 8 of 11 patients (reading a), and 92 of 134 SOZ nodes (69%) are below the median of their patient (reading b). Patients 2, 3 and 7, each with four SOZ nodes, do not show it.""")
md("""## Summary

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| `{i}` | Reproduced{' (assumption)' if i=='fig7b-model-r2' else ''} |" for i in ids)+"""

**How this differs from the paper's analysis.** The networks are the authors' own, deposited ones, so what is tested is the analysis from the networks on. The structural networks could not be rebuilt, as the images are not in the dataset. The effective ones were rebuilt from the checked CCEPs, and one stimulated pair per run was followed back to the recording. The detector was not run again over the whole recordings, so the code's departures from the Methods in baseline and reference are not tested. Node proximity follows the Methods, where the authors' table counts each electrode's distance to itself; no outcome depends on it. The `jaccard` and `lme4` computations were written in Python; the model returns the deposited t-values.

**What was found about the dataset.**

- It holds what is needed to repeat the analysis from the networks on, and its derivatives agree with its recordings and tables.
- The diffusion, T1 and CT images are not in it.
- Patients 9 and 13, whose SOZ was not determined, have every electrode marked as not in the SOZ.
- Age or sex differs from Table 1 in five patients; the sexes of patients 12 and 13 are the other way round.
- Twelve contact areas exceed the stated maximum of 64 mm3.
- The filter cutoff columns are swapped, seven patients' CCEP files name another patient's recording inside, and the derivatives have no description.

**What was found about the paper.** The p-value printed for node proximity (< 0.0001) is 0.00055 in the authors' own output. The Figure S5 legend counts three positive betweenness correlations where one of the three is negative. The definition of the two R2 values is not given.""")
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nbf.write(nb,"entries/jelsma-2025/reproduce_jelsma_2025.ipynb")
PY
cat > entries/jelsma-2025/requirements.in <<'E'
matplotlib
networkx
numpy
pandas
requests
scipy
E
cat > entries/jelsma-2025/entry.yaml <<'E'
schema_version: 1
name: jelsma-2025
type: reproduction
title: Structural and effective connectivity in focal epilepsy (Jelsma et al. 2025)
description: Tests the findings of Jelsma et al. (2025) on OpenNeuro ds005448, which holds intracranial
  EEG with single pulse electrical stimulation from 13 people with epilepsy and the authors' structural
  and effective networks. It compares the networks with the Jaccard index, correlates their node
  degree and betweenness, refits the multilevel model of the structural degree, and checks the
  deposited evoked responses against the recordings.
license: Apache-2.0
notebooks:
- path: reproduce_jelsma_2025.ipynb
  title: Reproducing Jelsma et al. (2025) from OpenNeuro ds005448
  runtime_minutes: 3
helpers:
- streef.py
related:
- id: openneuro:ds005448/1.0.0
  relation: uses_data
- id: doi:10.1016/j.ynirp.2025.100274
  relation: reproduces
E
python $TMPDIR/w/build.py && python tools/entry.py lock entries/jelsma-2025 2>&1 | tail -3; touch entries/jelsma-2025/README.md; time python tools/entry.py run entries/jelsma-2025 2>&1 | tail -25
cat > $TMPDIR/w/show.py <<'E'
import nbformat,glob
for f in glob.glob("executed/jelsma-2025/*.ipynb"):
  for c in nbformat.read(f,4).cells:
    if c.cell_type=="code":
      print("#####",c.metadata.get("tags"),c.source[:60].replace("\n"," "))
      for o in c.outputs: print((o.get("text") or o.get("data",{}).get("text/plain") or "\n".join(o.get("traceback",[])))[:3800])
E
python $TMPDIR/w/show.py > $TMPDIR/w/out.txt; wc $TMPDIR/w/out.txt; head -c 28000 $TMPDIR/w/out.txt
```

```
wrote jelsma-2025/requirements.lock.txt (Python 3.13, with hashes)
[32m   4288[39m                 [38;5;28;01melse[39;00m:
[32m   4289[39m                     new_index = index[loc]
[32m   4290[39m         [38;5;28;01melse[39;00m:
[32m-> [39m[32m4291[39m             loc = index.get_loc(key)
[32m   4292[39m 
[32m   4293[39m             [38;5;28;01mif[39;00m isinstance(loc, np.ndarray):
[32m   4294[39m                 [38;5;28;01mif[39;00m loc.dtype == np.bool_:

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/jelsma-2025/.venv/lib/python3.13/site-packages/pandas/core/indexes/base.py:3823[39m, in [36mIndex.get_loc[39m[34m(self, key)[39m
[32m   3818[39m     [38;5;28;01mif[39;00m [38;5;28misinstance[39m(casted_key, [38;5;28mslice[39m) [38;5;129;01mor[39;00m (
[32m   3819[39m         [38;5;28misinstance[39m(casted_key, abc.Iterable)
[32m   3820[39m         [38;5;129;01mand[39;00m [38;5;28many[39m([38;5;28misinstance[39m(x, [38;5;28mslice[39m) [38;5;28;01mfor[39;00m x [38;5;129;01min[39;00m casted_key)
[32m   3821[39m     ):
[32m   3822[39m         [38;5;28;01mraise[39;00m InvalidIndexError(key) [38;5;28;01mfrom[39;00m[38;5;250m [39m[34;01merr[39;00m
[32m-> [39m[32m3823[39m     [38;5;28;01mraise[39;00m [38;5;167;01mKeyError[39;00m(key) [38;5;28;01mfrom[39;00m[38;5;250m [39m[34;01merr[39;00m
[32m   3824[39m [38;5;28;01mexcept[39;00m [38;5;167;01mTypeError[39;00m:
[32m   3825[39m     [38;5;66;03m# If we have a listlike key, _check_indexing_error will raise[39;00m
[32m   3826[39m     [38;5;66;03m#  InvalidIndexError. Otherwise we fall through and re-raise[39;00m
[32m   3827[39m     [38;5;66;03m#  the TypeError.[39;00m
[... 11 more lines not kept]
```

**Agent**

The first full run failed with a KeyError late in the notebook. To debug quickly, I'll run its code cells directly and leave out the slow recording check, which already passed.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/fast.py <<'E'
import sys,json,traceback;sys.path.insert(0,"entries/jelsma-2025")
import matplotlib;matplotlib.use("Agg")
nb=json.load(open("entries/jelsma-2025/reproduce_jelsma_2025.ipynb"));g={}
for c in nb["cells"]:
  if c["cell_type"]!="code":continue
  s="".join(c["source"]);print("#####",c["metadata"].get("tags"),s[:50].split("\n")[0],flush=True)
  if "S.evoked" in s or s.startswith("# Checksums"): print("skipped in this quick run");continue
  try: exec(compile(s,"cell","exec"),g)
  except Exception: traceback.print_exc(file=sys.stdout)
E
time uv run -q --with-requirements entries/jelsma-2025/requirements.in python $TMPDIR/w/fast.py > $TMPDIR/w/out.txt 2>&1; grep -n -B12 "Error" $TMPDIR/w/out.txt | head -60; head -c 24000 $TMPDIR/w/out.txt
```

**Agent calls Bash**

```bash
sleep 45; tail -c +24000 $TMPDIR/w/out.txt
```

```
real	0m30.610s
user	0m24.486s
sys	0m1.965s
337-without patient 7: 0.119, p = 0.011; without patient 8: 0.124, p = 0.0079; without patient 9: 0.117, p = 0.02
338-without patient 10: 0.127, p = 0.011; without patient 11: 0.122, p = 0.01; without patient 12: 0.129, p = 0.0071
339-without patient 13: 0.148, p = 0.0031; ##### ['claim:fig7b-np-predicts-scd'] t = final["table"].loc["NP"]
340-coefficient -0.1326 (paper -0.13, tolerance 0.075): within | 95% CI -0.208 to -0.058 (paper -0.21 to -0.06) | t(852) = -3.47 (paper -3.47) | p = 0.00055 (paper < 0.0001)
341-Traceback (most recent call last):
342-  File "/home/runner/.cache/uv/archive-v0/ARP9RRLStn_uiCFO/lib/python3.13/site-packages/pandas/core/indexes/base.py", line 3816, in get_loc
343-    return self._engine.get_loc(casted_key)
344-           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
345-  File "pandas/_libs/index.pyx", line 172, in pandas._libs.index.IndexEngine.get_loc
346-  File "pandas/_libs/index.pyx", line 201, in pandas._libs.index.IndexEngine.get_loc
347-  File "pandas/_libs/hashtable_class_helper.pxi", line 7726, in pandas._libs.hashtable.PyObjectHashTable.get_item
348-  File "pandas/_libs/hashtable_class_helper.pxi", line 7734, in pandas._libs.hashtable.PyObjectHashTable.get_item
349:KeyError: 'NP'
--
358-  File "/home/runner/.cache/uv/archive-v0/ARP9RRLStn_uiCFO/lib/python3.13/site-packages/pandas/core/indexing.py", line 1342, in __getitem__
359-    return self._getitem_axis(maybe_callable, axis=axis)
360-           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 282 more lines not kept]
```

```
n    rho        p    sig  sig_own_rank  printed in Figure S2  rho with self
patient                                                                               
1        104 -0.544  2.5e-09   True          True               -0.5400         -0.547
2         71 -0.590    6e-08   True          True               -0.5900         -0.568
3         61 -0.763    9e-13   True          True               -0.7600         -0.766
4         67 -0.323   0.0078   True          True               -0.3200         -0.310
5         58 -0.748  1.6e-11   True          True               -0.7500         -0.750
6         44  0.001     0.99  False         False                0.0013          0.008
7         47 -0.794  2.9e-11   True          True               -0.7900         -0.790
8         50 -0.864  6.6e-16   True          True               -0.8600         -0.868
9        101 -0.726  8.3e-18   True          True               -0.7300         -0.725
10        68 -0.551  1.1e-06   True          True               -0.5500         -0.555
11        47 -0.583  1.7e-05   True          True               -0.5800         -0.595
12        58 -0.381   0.0032   True          True               -0.3800         -0.372
13        81 -0.684    2e-12   True          True               -0.6800         -0.692
to the others | negative: 12 (paper 12) | none: [6] (paper 6)
with the distance to itself | negative: 12 (paper 12) | none: [6] (paper 6)
largest difference from the printed values: 0.004 | code's FDR rule: 12 significant
##### ['claim:figs3-vea-distribution'] v = nodes.VEA
bins 0-16, 16-32, 32-48, 48-64 (last closed): [  9  33 113 690] | above 64: 12 | range 0 to 73
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import os
f=os.environ["TMPDIR"]+"/w/build.py";s=open(f).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('v = final_self["table"].loc["NP"]','v = final_self["table"].loc["NP_self"]')
r("less dense in 11 of 13 patients; patients 3 and 4 have it the other way, as does patient 1.","less dense in 10 of 13 patients; patients 1, 3 and 4 have it the other way.")
r("Jelsma SB, Zijlmans M, Heijink IB, Hoefnagels FWA, Raemaekers M, Otte WM, van Blooijs D, van Klink NEC et al. (2025)","Jelsma SB et al. (2025)")
r('print("not included in the count with patient 10:", "p =", round(r.p[10], 4), "against its line of", round(10 / 13 * 0.05, 4))','print("patient 10: p =", round(r.p[10], 4), "against its line of", round(10 / 13 * 0.05, 4))')
r('pd.set_option("display.width", 200)','np.set_printoptions(legacy="1.25")\npd.set_option("display.width", 200)')
r("end=\"; \" if p % 3 else \"\\\\n\")","end=\"; \" if p % 3 and p < 13 else \"\\\\n\")") if "end=\"; \" if p % 3 else \"\\\\n\")" in s else r('end="; " if p % 3 else "\\n")','end="; " if p % 3 and p < 13 else "\\n")')
r("The fits without one patient show how much it rests on each.","It stays positive with p < 0.05 when any one patient is left out (0.094 to 0.175).")
r("The squared correlation, another definition in use, is printed above for comparison.","With another definition, the squared correlation of the degree with the prediction, the conditional value is 0.42 as well but the marginal one is 0.006, outside its tolerance, so the outcome rests on the definition.")
open(f,"w").write(s)
E
cat > entries/jelsma-2025/README.md <<'E'
# Jelsma et al. (2025) from OpenNeuro ds005448

Tests the findings of [Jelsma et al. (2025)](https://doi.org/10.1016/j.ynirp.2025.100274),
"Structural and effective brain connectivity in focal epilepsy", on
[OPENNEURO:ds005448](https://openneuro.org/datasets/ds005448/versions/1.0.0), snapshot 1.0.0: the
intracranial EEG of 13 people with epilepsy during single pulse electrical stimulation, and the
structural and effective networks the authors made.

| Claim | Outcome |
|---|---|
| Structural networks are less dense than effective ones (0.20 and 0.23) | Reproduced |
| Median Jaccard index 0.25 (0.20 to 0.29) | Reproduced |
| Index above chance in all 13 patients | Reproduced |
| More effective-only connections in all eight sEEG patients | Reproduced |
| The balance differs between ECoG patients | Reproduced |
| Example patients 5 and 4 (index 0.36 and 0.21) | Reproduced |
| Structural and effective degree correlate in 9 of 13 patients | Reproduced |
| Betweenness correlates in four patients, three after correction | Reproduced |
| Intraclass correlation 0.37 | Reproduced |
| Effective degree predicts structural degree (0.13) | Reproduced |
| Node proximity predicts structural degree (-0.13) | Reproduced |
| Marginal and conditional R2 (0.04 and 0.42) | Reproduced, on an assumed definition |
| Seizure onset zone and area volume are not predictors | Reproduced |
| Final model in the eleven patients with a delineated onset zone | Reproduced |
| Node proximity and structural degree, 10 of 13 negative | Reproduced |
| Node proximity and effective degree, 12 of 13 negative | Reproduced |
| Most contact areas are 48 to 64 mm3 | Reproduced |
| Area volume and structural degree, 11 of 13 uncorrelated | Reproduced |
| Median 18% of nodes in the seizure onset zone | Reproduced |
| Onset zone nodes often have a low node proximity | Reproduced |

The claims are tested on the authors' deposited networks. The structural ones cannot be rebuilt, as
the diffusion and anatomical images are not in the dataset, so these outcomes speak for the analysis
from the networks on.

Checks made: electrode and onset zone counts against the paper's Table 1; the inclusion rule and
coordinates against the electrode and channel tables; the effective networks against the deposited
evoked responses (no difference); the amplitudes of those responses against the raw recordings, one
stimulated pair in each of the 18 runs; the node order of the structural networks against the
distances between electrodes; the multilevel model against the authors' deposited t-values; and
duplicated recordings (none).

The attempt record, with the differences from the paper's method and the problems found, is
[`attempts/jelsma-2025-01.yaml`](../../attempts/jelsma-2025-01.yaml).

- `reproduce_jelsma_2025.ipynb`: the analysis. It takes about two minutes.
- `streef.py`: loading of the snapshot's files, networks and recordings, the network measures, the
  Jaccard test and the random-intercept model. Other notebooks on this dataset can import it.
E
cat > $TMPDIR/w/att.py <<'E'
import yaml
N="reproduce_jelsma_2025.ipynb"
NET="Uses the authors' deposited structural networks as they are; the images needed to rebuild them are not in the dataset."
NPD="Node proximity is the median distance to the other electrodes, as the Methods and the criterion say. The authors' table counts the zero distance of each electrode to itself too (calculate_topology.m applies nonzeros, which would drop it); shown as a variant, same outcome."
FDR="The 13 patients are the family for the Benjamini-Hochberg correction, from the code; its rule without the step-up gives the same counts."
LM="The model was fitted in Python by restricted maximum likelihood, in place of lme4. On the authors' table it returns their deposited t-values to within 1e-7."
o=[]
def a(c,notes,dev,measured=None,**k):
    d=dict(claim=c,outcome="reproduced",notebook=N,output="claim:"+c)
    if measured is not None:d["measured"]=measured
    d.update(k);d["notes"]=notes;d["deviations"]=dev;o.append(d)
a("network-density","Medians over patients (reading a) 0.200 structural and 0.240 effective, both within tolerance. Means (reading b) 0.192 and 0.276, the effective one outside. Structural is the less dense in 10 of 13 patients (not in 1, 3 and 4). Divided by N squared, the medians are 0.198 and 0.235. Networks from the detector without the visual check have a median density of 0.363.",[NET,"The paper does not say whether its densities are medians or means. Both are shown; the claim is met with medians only."],[0.2004,0.24])
a("ji-median","Median 0.252. Quartiles 0.213 and 0.284 (R type 7) or 0.207 and 0.288 (MATLAB prctile), within tolerance under both. Range 0.168 to 0.383. From the detector without the visual check the median would be 0.208.",[NET,"The quartile definition is not given; both readings of the criterion match."],[0.2521,0.2135,0.2841])
a("fig4a-ji-above-chance","The index is above its expectation in all 13 patients (smallest ratio 1.31), adjusted p < 0.0001 in each. The package's sum is 0 in every patient, as no configuration it covers is as extreme; over all configurations the largest adjusted p is 1.3e-20, and 1.5e-10 with each pair of electrodes counted once. Median expected index 0.103 (0.072 to 0.163, or 0.070 to 0.171), beside the abstract's 0.1 (0.07 to 0.17). The test takes connections as independent, which connections sharing an electrode are not.",[NET,"The test of the R package jaccard (0.1.2) was written in Python from its source. It adds up configurations in order of probability as the package does, and also over the whole distribution."])
a("fig4b-seeg-more-effective","Log ratio of structural-only to effective-only connections below zero in 8 of 8 sEEG patients (-1.03 to -0.03). Patient 8 is close to zero (184 against 199 connections).",[NET])
a("fig4b-ecog-ratio-varies","Log ratios of patients 1 to 5 are 0.13, -0.40, 0.19, 0.23 and -0.03, three positive and two negative.",[NET])
a("fig5-example-patients","Patient 5 has an index of 0.365 with 240 structural-only and 259 effective-only connections (log ratio -0.03). Patient 4 has 0.213 with 346 and 203 (0.23).",[NET],[0.3651,0.2135])
a("fig6-degree-correlation","Nine patients have a significant positive correlation after correction (rho 0.27 to 0.58). The four without are 1, 4, 10 and 12, as the Discussion names. Patient 10 has p = 0.047 before correction, above its line of 0.038.",[NET,FDR],9)
a("figs5-betweenness-correlation","p < 0.05 in patients 1, 2, 3 and 5; 1, 2 and 5 remain after correction. The correlation of patient 1 is negative (-0.25), those of 2 and 5 are 0.39.",[NET,FDR],[4,3])
a("fig7-icc","0.372 over the 13 patients (between-patient variance 60.5, within 102.0); 0.351 over the eleven with a delineated seizure onset zone.",[NET,LM],0.3724)
a("fig7b-ecd-predicts-scd","Coefficient 0.125, 95% CI 0.037 to 0.214, t(852) = 2.78, p = 0.0055. With the node proximity of the authors' table, 0.126, t = 2.79, p = 0.0054, the paper's values. Leaving out any one patient gives 0.094 to 0.175 with p < 0.05.",[NET,LM,NPD],0.1253)
a("fig7b-np-predicts-scd","Coefficient -0.133 per mm, 95% CI -0.208 to -0.058, t(852) = -3.47, p = 0.00055. The printed p < 0.0001 does not hold; the authors' deposited model output has 0.00055 too.",[NET,LM,NPD],-0.1326)
a("fig7b-model-r2","Marginal 0.036 and conditional 0.421 by the variance ratio (fixed effects 6.1, between patients 64.7, residual 97.4), both within tolerance. By another definition, the squared correlation of the degree with the prediction, the conditional value is 0.42 but the marginal one 0.006, outside tolerance. Question for the paper's authors, which function or formula gave the marginal and conditional R2 (Results, Network topology, paragraph 2)? Neither the Methods nor the code says.",["Assumed that the two values are the variance ratios of a random-intercept model, the usual meaning of marginal and conditional R2 and the one the criterion gives.",NET,LM,NPD],[0.0362,0.4211],assumed=True)
a("fig7a-soz-vea-not-predictors","In the eleven patients VEA leaves first (-0.003 per mm3, 95% CI -0.10 to 0.10, t = -0.05, p = 0.96) and the SOZ second (-0.94 connections, 95% CI -3.13 to 1.24, t = -0.85, p = 0.40), the paper's order. Neither t-value crosses the line of 1.65 drawn in Figure 7. The interval for the SOZ is wide, as the paper says of its sample.",[NET,LM,NPD])
a("fig7a-final-model-eleven-patients","ECD 0.144 (t = 2.52, p = 0.012) and NP -0.133 (t = -3.07, p = 0.0023) in 675 electrodes of eleven patients. The elimination ends in this model.",[NET,LM,NPD])
a("figs1-np-structural-degree","Ten significant negative correlations, one positive (patient 1), none in patients 6 and 11. All coefficients are within 0.005 of those printed in Figure S1.",[NET,FDR,NPD],[10,1])
a("figs2-np-effective-degree","Twelve significant negative correlations, none in patient 6. All coefficients are within 0.005 of those printed in Figure S2.",[FDR,NPD],12)
a("figs3-vea-distribution","690 of 857 areas (81%) are 48 to 64 mm3; by patient 59% (patient 9) to 98% (patient 3). Twelve areas are above 64 mm3 (up to 73) and are not in that count.",[NET])
a("figs4-vea-structural-degree","No significant correlation in 11 patients. Patient 2 has rho = -0.53 and patient 9 has 0.29; patient 6 has p = 0.043 before correction, as Figure S4 prints.",[NET,FDR],11)
a("soz-share-of-nodes","With all 13 patients and patients 9 and 13 at zero (reading b), median 18.0%, quartiles 6.6 and 23.4 (R type 7) or 6.3 and 25.3 (MATLAB), all within tolerance. With the eleven delineated patients (reading a) the median is 19.0% and one quartile is outside under either definition (7.70 against a limit of 7.7, or 29.0 against 27.5).",["The paper does not say how patients 9 and 13 enter; all of the criterion's readings are shown. The claim is met with these two counted as having no onset zone nodes, though theirs was not determined."],[18.0,6.56,23.4])
a("soz-low-node-proximity","Both readings hold. (a) SOZ nodes have the lower median node proximity in 8 of 11 patients (not in 2, 3 and 7, with four SOZ nodes each). (b) 92 of 134 SOZ nodes (69%) are below their patient's median.",["The paper gives no measure for 'often low'; the two readings of the criterion are used and agree.",NPD])
fd=[]
def f(kind,st,sev=None,tag=None,**k):
    d=dict(kind=kind,statement=st);d.update(k)
    if sev:d["severity"]=sev
    if tag:d["notebook"]=N;d["output"]=tag
    fd.append(d)
f("data_missing","The diffusion MRI, T1 MRI and CT images the structural networks were made from are not in the dataset, so those networks cannot be checked or rebuilt. Each coordsystem.json names a T1w image under IntendedFor that is not there.","major","finding-no-images")
f("metadata_error","Every electrode of patients 9 and 13 is marked soz = no in electrodes.tsv, though the paper says their seizure onset zone could not be determined. Nothing in the dataset says so, and an analysis of onset zone electrodes would take these 263 electrodes as outside it.","major","finding-soz-undetermined")
f("metadata_error","Sex in participants.tsv is the reverse of the paper's Table 1 for patients 12 (female in the file, male in the paper) and 13 (male and female), and age is one year lower for patients 2, 5 and 10. The files do not show which source is right.","major","finding-age-sex")
f("other","Twelve electrode contact areas have a volume (VEA) of 65 to 73 mm3, over the paper's stated maximum of 64 mm3, and one included electrode (MCL5 of patient 9) has a volume of 0.","minor","finding-vea-range",about="data")
f("metadata_error","In all channels.tsv files low_cutoff holds 468 Hz and high_cutoff 0.15 Hz. BIDS defines low_cutoff as the high-pass edge and high_cutoff as the low-pass edge, so the two are swapped; the ieeg.json files have them right.","minor","finding-cutoffs-swapped")
f("metadata_error","The field dataName inside ten N1sChecked.mat files of seven patients (3, 4, 5, 7, 8, 9, 10) names another patient's recording, such as sub-STREEF10 in the file of sub-STREEF09. The contents belong to the patient the file is filed under; the amplitudes were matched to that recording for one stimulated pair per run.","minor","finding-dataname")
f("metadata_insufficient","The files under derivatives have no description, and the Structural_Connectivity.mat files carry no electrode names. Their rows are assumed to follow ch_select in the Effective_Connectivity.mat file, which fits the distances between electrodes in all 13 patients.","minor","finding-derivatives-undescribed")
f("methods_unavailable","Question for the paper's authors. How were the marginal and conditional R2 of the final model (0.04 and 0.42) computed? Neither the Methods nor the code says. The variance-ratio definition gives 0.036 and 0.421; the squared correlation with the prediction gives 0.006 and 0.42.")
f("paper_inconsistency","The p-value printed for node proximity in the final model, p < 0.0001, does not follow from t(852) = -3.47. It is 0.00055 here and in the authors' deposited output_LMM_model.csv.")
f("paper_inconsistency","The legend of Figure S5 says betweenness is positively correlated in 3 of 5 ECoG patients. Of the three patients significant after correction, patient 1 has a negative correlation (-0.25, as the figure itself prints).")
f("code_mismatch","Node proximity in the authors' model table (input_LMM_model.csv) is the median over all electrodes with the zero distance to itself included. The Methods define it over the other electrodes, and calculate_topology.m in the published code drops zeros. The difference is at most 2.1 mm and changes no outcome.")
f("other","The median of 18% of nodes in the seizure onset zone counts patients 9 and 13, whose onset zone was not determined, as having none. Over the eleven patients with a delineated zone it is 19%.",about="paper")
r=dict(schema_version=3,id="jelsma-2025-01",datasets=[dict(archive="openneuro",id="ds005448",version="1.0.0",doi="10.18112/openneuro.ds005448.v1.0.0",relation="primary")],paper="doi:10.1016/j.ynirp.2025.100274",date="2026-12-29",entry="jelsma-2025",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/52633699700")),outcomes=o,findings=fd)
class D(yaml.SafeDumper):
    def ignore_aliases(self,_):return True
    def increase_indent(self,flow=False,indentless=False):return super().increase_indent(flow,True)
open("attempts/jelsma-2025-01.yaml","w").write(yaml.dump(r,Dumper=D,sort_keys=False,width=98,allow_unicode=True))
ids=[c["id"] for c in yaml.safe_load(open("claims/jelsma-2025.yaml"))["claims"]];assert ids and set(ids)=={x["claim"] for x in o} and len(o)==len(ids),set(ids)^{x["claim"] for x in o}
E
python $TMPDIR/w/build.py && python $TMPDIR/w/att.py && time python tools/entry.py all entries/jelsma-2025 2>&1 | tail -8
python $TMPDIR/w/show.py > $TMPDIR/w/out.txt; grep -n -A24 "largest difference uV" $TMPDIR/w/out.txt; grep -n "Error" $TMPDIR/w/out.txt; grep -A4 "fig7b-np-pred" $TMPDIR/w/out.txt
grep -n "—\|rather" entries/jelsma-2025/*.{md,py,ipynb,yaml} attempts/jelsma-2025-01.yaml | head
python - <<'E'
import nbformat,base64,os
k=0
for c in nbformat.read("executed/jelsma-2025/reproduce_jelsma_2025.ipynb",4).cells:
  for o in c.get("outputs",[]):
    if "image/png" in o.get("data",{}): open(os.environ["TMPDIR"]+f"/w/f{k}.png","wb").write(base64.b64decode(o["data"]["image/png"]));k+=1
print(k)
E
echo $TMPDIR
```

```
error: attempts/jelsma-2025-01.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 34, column 1
could not find expected ':'
  in "<unicode string>", line 35, column 1
1 error(s)

real	0m8.536s
user	0m8.250s
sys	0m0.277s
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 169, in read
    buf = fp.read()
          ^^^^^^^
AttributeError: 'str' object has no attribute 'read'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/__init__.py", line 171, in read
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 26,37p attempts/jelsma-2025-01.yaml; sed -i '/def increase_indent/d' $TMPDIR/w/att.py; python $TMPDIR/w/att.py && python -c "import yaml;yaml.safe_load(open('attempts/jelsma-2025-01.yaml'))" && time python tools/entry.py all entries/jelsma-2025 2>&1 | tail -8
python $TMPDIR/w/show.py > $TMPDIR/w/out.txt; grep -n -A20 "largest difference uV" $TMPDIR/w/out.txt; grep -n "Error" $TMPDIR/w/out.txt; grep -A4 "fig7b-np-pred" $TMPDIR/w/out.txt
grep -n "—\|\brather\b" entries/jelsma-2025/*.{md,py,ipynb,yaml} attempts/jelsma-2025-01.yaml | head
python - <<'E'
import nbformat,base64,os
k=0
for c in nbformat.read("executed/jelsma-2025/reproduce_jelsma_2025.ipynb",4).cells:
  for o in c.get("outputs",[]):
    if "image/png" in o.get("data",{}): open(os.environ["TMPDIR"]+f"/w/f{k}.png","wb").write(base64.b64decode(o["data"]["image/png"]));k+=1
print(k)
E
```

```
claim: network-density
outcome: reproduced
notebook: reproduce_jelsma_2025.ipynb
output: claim:network-density
measured:
- 0.2004
- 0.24
notes: Medians over patients (reading a) 0.200 structural and 0.240 effective, both within tolerance.
Means (reading b) 0.192 and 0.276, the effective one outside. Structural is the less dense in 10 of
13 patients (not in 1, 3 and 4). Divided by N squared, the medians are 0.198 and 0.235. Networks from
the detector without the visual check have a median density of 0.363.
deviations:
Installed kernelspec registry-jelsma-2025 in executed/jelsma-2025/.venv/share/jupyter/kernels/registry-jelsma-2025
0 error(s)
pass  reproduce_jelsma_2025.ipynb  (92 s)

real	1m45.327s
user	0m53.841s
sys	0m5.768s
56: patient    run        pair  pulses  CCEPs  median |amplitude| uV  largest difference uV  median difference, 1 s late
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
f="entries/jelsma-2025/streef.py";s=open(f).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("""    start = ev.loc[list(first) + list(second), "sample_start"].astype(int).values[:10] + shift
""","""    site = ev.electrical_stimulation_site[ev.trial_type == "electrical_stimulation"]
    count = site.map(lambda x: "-".join(sorted(x.split("-")))).value_counts()
    most = int(count[count >= 5].median())
    start = ev.loc[list(first) + list(second), "sample_start"].astype(int).values[:most] + shift
""")
r("the ten pulses of a pair (either\n    polarity), -2 to 2 s,","the pulses of a pair (either\n    polarity; at most the median number per pair in the run, 10 in all runs but one), -2 to 2 s,")
open(f,"w").write(s)
E
uv run -q --with-requirements entries/jelsma-2025/requirements.in python $TMPDIR/w/raw.py 7
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/f1.png"
}
```

```
7 121622 ['GPL1', 'GPL2'] 12 28 shift 0 r 0.9999999999999999 med abs diff 0.0 med amp 252.294921875 max 0.0 2.9 s
7 121622 ['GPL1', 'GPL2'] 12 28 shift 2048 r -0.3962112720784891 med abs diff 232.84098307291666 med amp 252.294921875 max 2716.02783203125 2.2 s
0.46238
```

Result: no output.

Result: no output.

**Agent**

The patient 7 run now matches exactly as well, and both figures read cleanly. Last steps: a clean run, the checks and the handover package.

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/jelsma-2025 2>&1 | tail -4 && python tools/entry.py handover entries/jelsma-2025 | tail -5
python $TMPDIR/w/show.py > $TMPDIR/w/out2.txt; diff $TMPDIR/w/out.txt $TMPDIR/w/out2.txt; grep -c "0.000  " $TMPDIR/w/out2.txt; ls executed/jelsma-2025/handover; git status --short | head; git diff --stat; date -u
```

```
Installed kernelspec registry-jelsma-2025 in executed/jelsma-2025/.venv/share/jupyter/kernels/registry-jelsma-2025
0 error(s)
pass  reproduce_jelsma_2025.ipynb  (93 s)
wrote executed/jelsma-2025/handover
57,74c57,74
<        1 021250   OT62-OT63      10     31                227.319                  0.000                      234.370
<        1 021448     vT2-vT3      10     30                247.927                  0.000                      286.575
<        2 021054     T01-T02      10     36                212.891                  0.000                      211.726
<        3 021318     F10-F11      10     28                302.729                  0.000                      306.753
<        4 021259     F13-F14      10     16                270.322                  0.000                      314.343
<        4 021359     sF5-sF6      10     17                437.178                  0.000                      390.229
<        5 020958     T25-T26      10     36                374.600                  0.000                      430.916
<        6 211342 XFR03-XFR04      10     27                236.045                  0.000                      206.504
<        7 121622   GPL1-GPL2      10     28                252.295                480.183                      235.576
<        8 031031   TLR1-TLR2      10     26                113.640                  0.000                      109.338
<        8 031053   OPR2-OPR3      10     32                152.295                  0.000                      153.542
<        9 021140     OL4-OL5      10     46                151.099                  0.000                      156.348
<        9 021222   MCL4-MCL5      10     44                 92.205                  0.000                      106.433
<       10 021518     OR2-OR3       5     54                321.602                  0.000                      315.264
<       11 021420   PIL7-PIL8      10     39                190.596                  0.000              
[... 37 more lines not kept]
```

**Agent**

All 20 claims were tested and all 20 are reproduced, one of them on an assumption about how R² is defined. The entry passes its checks with 0 errors, the clean run succeeded, and the handover package is built. The work is not committed or verified.

The claims were tested on the authors' own deposited networks. The structural networks can't be rebuilt because the images are not in the dataset, so these outcomes cover the analysis from the networks onward.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `network-density` | reproduced | medians 0.200 and 0.240 (0.20, 0.23); the mean effective density, 0.276, is outside tolerance |
| `ji-median` | reproduced | 0.252, quartiles 0.213 to 0.284 (0.25, 0.20 to 0.29) |
| `fig4a-ji-above-chance` | reproduced | 13 of 13 patients, largest p 1.3e-20 |
| `fig4b-seeg-more-effective` | reproduced | 8 of 8; patient 8 is close to zero |
| `fig4b-ecog-ratio-varies` | reproduced | three positive, two negative |
| `fig5-example-patients` | reproduced | 0.365 and 0.213 (0.36, 0.21) |
| `fig6-degree-correlation` | reproduced | 9 of 13, with the same four exceptions |
| `figs5-betweenness-correlation` | reproduced | 4 patients, 3 after correction |
| `fig7-icc` | reproduced | 0.372 (0.37) |
| `fig7b-ecd-predicts-scd` | reproduced | 0.125, p = 0.0055 (0.13, p = 0.0054) |
| `fig7b-np-predicts-scd` | reproduced | -0.133, t = -3.47 (-0.13, -3.47) |
| `fig7b-model-r2` | reproduced, assumed | 0.036 and 0.421 (0.04, 0.42) |
| `fig7a-soz-vea-not-predictors` | reproduced | p = 0.40 and 0.96; same order of removal |
| `fig7a-final-model-eleven-patients` | reproduced | 0.144 and -0.133, both p < 0.05 |
| `figs1-np-structural-degree` | reproduced | 10 negative, 1 positive (10, 1) |
| `figs2-np-effective-degree` | reproduced | 12 negative (12) |
| `figs3-vea-distribution` | reproduced | 81% of areas are 48 to 64 mm³ |
| `figs4-vea-structural-degree` | reproduced | 11 uncorrelated (11) |
| `soz-share-of-nodes` | reproduced | 18.0%, quartiles 6.6 and 23.4 (18%, 7 to 25) |
| `soz-low-node-proximity` | reproduced | 8 of 11 patients; 69% of the onset zone nodes |

## 2. Dataset, assumptions and questions

**Checks that passed**
- The effective networks rebuild exactly from the deposited, visually checked responses.
- For one stimulated pair in each of the 18 runs, the response amplitudes come back from the raw recordings with no difference.
- The refitted models return the authors' deposited t-values to within 1e-7.

**Problems in the data**
- **Major:** the diffusion MRI, T1 and CT images are missing.
- **Major:** patients 9 and 13, whose seizure onset zone was not determined, have every electrode marked "no".
- **Major:** sex is reversed against Table 1 for patients 12 and 13. Age is also one year lower for patients 2, 5 and 10.
- **Minor:** 12 contact areas exceed the stated 64 mm³ maximum, and one is 0.
- **Minor:** the low and high filter cutoff columns are swapped.
- **Minor:** the response files of seven patients name another patient's recording inside.
- **Minor:** the derivatives have no description, and the structural files have no electrode names.

**Problems in the paper**
- The p < 0.0001 printed for node proximity is 0.00055, including in the authors' own output.
- The Figure S5 legend counts three positive correlations, but one of the three is negative.
- The table given to the model counts each electrode's zero distance to itself. This changes no outcome.
- The 18% onset zone share counts patients 9 and 13 as having none.

**Assumption, and the question for the authors:** how were the marginal and conditional R² computed? I assumed the usual variance ratios. Under another definition, squared correlation, the marginal value would be 0.006, outside tolerance.

**Questions to a reader:** none.

## 3. Protocol points

1. **Deposited results.** The protocol does not say how to treat authors' result files such as `output_LMM_model.csv`. I computed everything again and used that file only for comparison.
2. **Derived data as the starting point.** There is no outcome label for claims that can only be tested from derived data. I recorded this as a deviation on each claim it affects and in the README.
3. **Conflicts between file and paper.** The severity table does not cover a conflict where neither source can be shown right (the sex and age mismatch). I used the "at most major" rule.
4. **Readings that disagree.** "The outcome is the one they all give" sits awkwardly with criteria that accept a match under any one reading (`network-density`, `soz-share-of-nodes`). I followed the criterion and showed every reading.
5. **Variants listed only in the claims file's header.** It is unclear whether these must be run. I ran the network from the detector alone. I did not rerun the detector with the Methods' baseline and reference, which means streaming most of the 48 GB; the notebook summary says so.
6. **R packages.** Nothing says how to handle a method that exists only in R when the environment is Python only. I wrote the Jaccard test and the mixed model in Python. The Jaccard code agreed with the package's compiled source on moderate p-values, but differed in one extreme tail (2.7e-8 against 7.3e-8). That comparison was done outside the notebook.

## 4. Runtime and failures

The notebook runs in 93 s, and the session ended at about 23:45 UTC, well inside the limit. These failed and were fixed:
- The first full run stopped on a wrong column name.
- The first attempt record was invalid YAML.
- The recording check first missed patient 7, because I averaged ten pulses per pair where the authors' code uses that run's median of 12.

## End of run

45 turns, 16 minutes, $4.34 at API prices, result: success.
