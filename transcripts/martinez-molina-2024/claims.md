# martinez-molina-2024 · claims · run 53268656249

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; wc paper/*; ls claims tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-54244-8.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-54244-8.txt",
 "offset": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext; for i in 1 2 3; do pdftotext -layout paper/*MOESM${i}_ESM.pdf $TMPDIR/s$i.txt; wc $TMPDIR/s$i.txt; done; cat papers/datasets/martinez-molina-2024.yaml; grep -rn "ds005571" --include=*.yaml --include=*.json --include=*.csv -l . | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement exists only as PDF, so I'll read it, along with the archive description and code.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds005571.yaml; grep -n -A25 "ds005571" papers/manifest.yaml targets/openneuro.json | cut -c1-1500 | head -90; python -c "import fitz" ; python -c "import pypdf"; python -c "import pdfplumber"; python -c "import pdfminer"; which mutool qpdf gs pdftoppm; python --version
```

```
# Whether each paper OpenNeuro:ds005571 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds005571
date: '2027-01-02'
papers:
- doi: 10.1038/s41467-024-54244-8
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - Zenodo:13919426
    - Zenodo:13923690
  verdict: partial
  by: agent
  reason: The dataset holds the neural data of the paper's second and third experiments (MRI with the MSIT task, EEG with the Go-Nogo task), so its fMRI and TMS-EEG findings can be tested on it. The Go-Nogo behavioral experiment (30 subjects) and its replication (57 subjects) were other samples that the 29 subjects here cannot cover, and the paper places its behavioral data on Zenodo; where the images of the 56-subject fMRI replication sample are is uncertain, since the dataset has too few subjects to hold them.
  evidence:
[... 85 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-54244-8.supp-41467_2024_54244_MOESM1_ESM.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for r in 13919426 13923690; do curl -sSL -m 60 https://zenodo.org/api/records/$r | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d['metadata']['title'],d['metadata'].get('description','')[:1500],d['metadata'].get('related_identifiers'))
for f in d['files']:print(f['key'],f['size'],f['links']['self'])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sS -m 60 -o /dev/null -w '%{http_code} %{url_effective}\n' -L https://zenodo.org/api/records/13923690; curl -sSL -m 60 https://zenodo.org/api/records/13923690 | head -c 600; echo; pip install --target $TMPDIR/py pymupdf 2>&1 | tail -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/scripts; cat > $TMPDIR/scripts/x.py <<'E'
import sys,os
sys.path.insert(0,sys.argv[1]+'/py')
import pymupdf,glob
for i in (1,2,3):
    f=glob.glob(f'paper/*MOESM{i}_ESM.pdf')[0]
    d=pymupdf.open(f)
    open(f'{sys.argv[1]}/s{i}.txt','w').write('\n'.join(f'=== page {n+1}\n'+p.get_text(sort=True) for n,p in enumerate(d)))
    print(f,len(d))
E
python -I $TMPDIR/scripts/x.py $TMPDIR; wc $TMPDIR/s*.txt; cat $TMPDIR/s1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sleep 60; for r in 13919426 13923690; do curl -sSL -m 60 -o $TMPDIR/z$r.json -w '%{http_code}\n' https://zenodo.org/api/records/$r; sleep 15; done; for r in 13919426 13923690; do python3 - $TMPDIR/z$r.json <<'E'
import json,sys
try: d=json.load(open(sys.argv[1]))
except Exception as e: print(open(sys.argv[1]).read()[:300]); sys.exit()
print(d['metadata']['title'],d['metadata'].get('description','')[:1500],d['metadata'].get('related_identifiers'),d['metadata'].get('version'))
for f in d['files']:print(f['key'],f['size'],f['checksum'],f['links']['self'])
E
done
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s1.txt"
}
```

```
1	=== page 1
2	Supplementary Materials
3	Supplementary Figures
4	
5	
6	
7	
8	
9	Supplementary Fig. 1. Experimental design. Three experiments were carried out. Experiment
10	1: Behavioral study (n=30) with GNG task. Experiment 2: fMRI session with MSIT task (n=26).
11	Experiment 3: Two randomized EEG-TMS sessions, one in the SFG and other in the IFJ with
12	GNG task (n=24). In experiments 1 (n=57) and 2 (n=56), a replication of the analyses was done
13	with other data from the laboratory, obtaining the same reported results. GNG: Go Nogo; fMRI:
14	Functional Magnetic Resonance Imaging; SFG: Superior Frontal Gyrus; IFJ: Inferior Frontal
15	Junction; EEG: Electroencephalography, TMS: Transcranial Magnetic Stimulation.
16	
17	=== page 2
18	Supplementary Fig. 2. Predicted expectation of a conflicting stimulus (Nogo) for a sequence of
19	go stimuli. Each expectation is scaled with the respective adjusted beta value. Model M3(q) was
20	further scaled to make its variability more visible. Source data are provided as a SourceData file.
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sSL -m 40 -o $TMPDIR/z1.json -w '%{http_code}\n' https://zenodo.org/api/records/13919426; python3 - $TMPDIR/z1.json <<'E'
import json,sys
try: d=json.load(open(sys.argv[1]))
except Exception as e: print(open(sys.argv[1]).read()[:200]); sys.exit()
print(d['metadata']['title'],d['metadata'].get('description','')[:2500],d['metadata'].get('related_identifiers'))
for f in d['files']:print(f['key'],f['size'],f['checksum'],f['links']['self'])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.txt"
}
```

Result: the fetched text is not kept.

```
1	=== page 1
2	
3	=== page 2
4	Data
5	Policy information about availability of data
6	  All manuscripts must include a data availability statement. This statement should provide the following information, where applicable:
7	     - Accession codes, unique identifiers, or web links for publicly available datasets
8	     - A description of any restrictions on data availability
9	     - For clinical datasets or third party data, please ensure that the statement adheres to our policy
10	
11	The behavioral data generated in this study are provided in the Supplementary Information/Source Data file and are available in a public repository on zenodo (DOI:
12	10.5281/zenodo.13919426). The neuronal data generated in this study are available in a public repository on openNEURO (DOI: 10.18112/
13	openneuro.ds005571.v1.0.0)
14	
15	
16	Research involving human participants, their data, or biological material
17	Policy information about studies with human participants or human data. See also policy information about sex, gender (identity/presentation),
18	and sexual orientation and race, ethnicity and racism.
19	   Reporting on sex and gender                Sex was self-reported by participants and used to ensure balanced sex representation across all experiments. No specific
20	                                              analyses based on sex were conducted, as there were no hypotheses regarding sex differences related to the studied
[... 105 more lines not kept]
```

```
1	=== page 1
2	
3	=== page 2
4	Related point: in Fig. 1A, why is the green curve (EXP) first increasing but then starting to decrease within longer sequences
5	of No conflict stimuli? I think this corresponds to M2 (eq 3), which should continue to increase with nSeq, i.e. the number of
6	no conflict stimuli?
7	
8	2) The effect of the theta TMS stimulation compared to no theta stimulation was on average an increase of 2.5ms reaction
9	time for early compared to late trials (Fig. 3C, l. 304). This may be statistically significant, but it seems like a very small effect
10	in terms of behaviour. This should be reflected in the interpretation and phrasing of the results, including the abstract
11	(“compelling evidence”).
12	
13	3) How were the time frequency plots (Fig. 4 and 5) constructed? I could not find much information on this in the Methods.
14	First I thought these are spectrograms or differences of spectrograms, but the color scale are normalised beta values, these
15	are probably the regression coefficients from the correlation between power at a given time and frequency and the conflict
16	expectation from the model (as mentioned in l. 353)? please provide more details and elaborate on this analysis, also in Fig.
17	4. What do the shaded bins indicate, are these significant bins from the Cluster-based Permutation Test that is described in
18	the Methods? Are the p_corr values given in the figures the significance thresholds used for this visualisation? Why do they
19	differ, i.e. sometimes are 0.04 and sometimes <0.001? I assume these analyses were obtained from pooling over all
20	participants? How consistent were they within participants?
[... 923 more lines not kept]
```

**Agent**

The supplement is readable. The reporting summary's page 4 came out blank, so I'll render that page to an image. I'm also fetching the paper's code and listing its files without opening any data.

**Agent calls Bash**

```bash
cat > $TMPDIR/scripts/r.py <<'E'
import sys
sys.path.insert(0,sys.argv[1]+'/py')
import pymupdf,glob
d=pymupdf.open(glob.glob('paper/*MOESM2_ESM.pdf')[0])
for i in (0,3): d[i].get_pixmap(dpi=110).save(f'{sys.argv[1]}/p{i+1}.png')
d=pymupdf.open(glob.glob('paper/*MOESM1_ESM.pdf')[0])
d[4].get_pixmap(dpi=90).save(f'{sys.argv[1]}/sf6.png')
E
python -I $TMPDIR/scripts/r.py $TMPDIR
mkdir -p $TMPDIR/code && curl -sSL -m 100 -o $TMPDIR/code.zip -w '%{http_code} %{size_download}\n' https://zenodo.org/api/records/13919426/files/neurocics/Martinez-Molina2024-paper.zip/content; md5sum $TMPDIR/code.zip; unzip -l $TMPDIR/code.zip | head -200
git ls-remote https://github.com/neurocics/Martinez-Molina2024 2>&1 | head; git ls-remote https://github.com/neurocics/LAN_current 2>&1 | head -5
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code && unzip -qo ../code.zip '*.R' '*.r' '*.txt' '*.json' '*readme.md' -x '*DATA_MSIT*' && cd neuro*; cat readme.md Exp1/*.json MSIT/*.json; cat TMS/BEHAVIOR_TMS_models_.R
```

```
# Data and Code for "Lateral Prefrontal Theta Oscillations Causally Drive a Computational Mechanism Underlying Conflict Expectation and Adaptation" 

This repository contains data and code associated with the experiments reported in the paper *"Lateral Prefrontal Theta Oscillations Causally Drive a Computational Mechanism Underlying Conflict Expectation and Adaptation"* by María Paz Martínez-Molina, Gabriela Valdebenito-Oyarzo, Patricia Soto-Icaza, Francisco Zamorano, Alejandra Figueroa-Vargas, Patricio Carvajal-Paredes, Ximena Stecher, César Salinas, Antoni Valero-Cabré, Rafael Polania, and Pablo Billeke (2024, *Nature Communications*).

## Folder Structure

The repository is organized into three main folders, each corresponding to one of the experiments discussed in the paper:

### 1. `Exp1` - **Go-NoGo Behavioral Experiment**
This folder contains the data and scripts related to the first experiment, which focused on a Go-NoGo behavioral task designed to investigate conflict and adaptation processes.

#### Contents:
- `Behavioral_GNG.csv`: Data of Go-NoGo behavioral experiment.
- `Behavioral_GNG.json`: Metadata for `Behavioral_GNG.csv`.
- `Behavioral_GNG_replication.csv`: Data of Go-NoGo behavioral replication experiment.
- `Behavioral_GNG_replication.json`: Metadata for `Behavioral_GNG_replication.csv`.
- `.R` scripts: R scripts for data analysis.
- `.txt` files: JAGS model scripts for the analysis.

### 2. `MSIT` - **fMRI Experiment**
[... 546 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/neuro*; cat TMS/model_M3_DDM_2.txt TMS/model_M3_DDM_LR.txt TMS/model_M3_DDM_log.txt TMS/code_Figure_3.R
```

```
model {# LR provaide in dat

Q[1]=0.25
Exp[1] = 0.25
 
for (i in 2:nT) { # Trials 
Q[i] =  (1-T1[i])*(Q[i-1] +   LR[i]*(NGO[i-1] - Q[i-1]))   +  (T1[i])*Q[1]  #LR[idSub[i]]
Exp[i] = 1-((1-Q[i])^(Dseq[i]-1)) # espectative   
}



for (ii in Trt) { # Trials 


Drt[ii] ~ dwiener(y[ii],ta,0.5,nor) # beta = 0.5 no bias 

y[ii] <- beta0[idSub[ii]] +    
        beta1[idSub[ii]]*Exp[ii] + 
        beta2[idSub[ii]]*Uno[ii]*pError[ii] + # pErrorNG 
[... 479 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/neuro*; cat MSIT/model_msit_.R; for f in MSIT/DDM*.txt MSIT/model_DDM_LR_theta.txt; do echo "##### $f"; cat $f; done
```

```
# Optional generic preliminaries:
graphics.off() # This closes all of R's graphics windows.
rm(list=ls())  # Careful! This clears all of R's memory!
#------------------------------------------------------------------------------- 

# Load rjags library and the wiener module
library(runjags)
library(rjags)
library(loo)
library(lme4)
library(ggplot2)
library(patchwork)
library(rstatix)
load.module("wiener")

#setwd("[removed: a home directory path]/Library/CloudStorage/OneDrive-udd.cl/Working papers/Martinez_theta/OLDs/DATA/MSIT")
setwd("~/Documents/GitHub/Martinez-Molina2024/MSIT")
source("../HDIofMCMC.r") 


[... 761 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/neuro*; cat MSIT/code_Figure_2.R Exp1/code_Figure_1.R; cat Exp1/model_DDM_LR.txt Exp1/model_DDM_LR_theta.txt; sed -n 1,260p Exp1/BEHAVIOR_control_models_.R
```

```
# code Figure 2

# Optional generic preliminaries:
graphics.off() # This closes all of R's graphics windows.
rm(list=ls())  # Careful! This clears all of R's memory!
#------------------------------------------------------------------------------- 

# Load rjags library and the wiener module

library(plyr)
library(dplyr)
library(ggplot2)
library(ggcharts)

pv2str =  function(pval){
  if (pval<0.001){
    AST="***"} else {if (pval<0.01){
      AST="**"} else {if (pval<0.05){
        AST="*"}else{AST=""}}
    }  
[... 668 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; for n in 2 3 4 5; do curl -sSL -m 50 -o fig$n.png -w "$n %{http_code} %{size_download}\n" "https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41467-024-54244-8/MediaObjects/41467_2024_54244_Fig${n}_HTML.png"; done; file fig*.png
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/neuro*; sed -n 260,900p Exp1/BEHAVIOR_control_models_.R | grep -v '^ *$' | head -330; cat Exp1/model_Q_LR_DDM.txt | head -25
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/neuro*; head -120 Exp1/BEHAVIOR_replication_models_.R; echo =========MSIT; sed -n 1,130p MSIT/model_msit_replication_.R
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/lan; cd $TMPDIR; curl -sSL -m 100 -o lan.zip -w '%{http_code} %{size_download}\n' "https://zenodo.org/api/records/13923690/files/neurocics/LAN_current-Version.zip/content"; md5sum lan.zip; unzip -qo lan.zip '*.m' -d lan; cd lan; grep -rliE "envelope|phase.?amplitude|\bESC\b|_pac|pac_" --include=*.m . | head -30; grep -rliE "cluster.*perm|perm.*cluster|nonparametric|cl_random|lan_cluster" --include=*.m . | head -30
```

Result: the fetched text is not kept.

```
results0_DDM
chains = rbind(results0_DDM$mcmc[[1]], results0_DDM$mcmc[[2]], results0_DDM$mcmc[[3]])
DIC.M0ddm = mean(chains[,"deviance"]) + (sd(chains[,"deviance"])^2)/2
DIC.M0ddm
para_loo <- extend.jags(results0_DDM,drop.monitor = monitor,add.monitor = c("Drtlog"),check.stochastic = FALSE, sample = 200, adapt=0,
                        burnin=0, summarise=FALSE, method="parallel")
para_loo_M0ddm = rbind(para_loo$mcmc[[1]], para_loo$mcmc[[2]],para_loo$mcmc[[3]])
loo.M0ddm <- loo(para_loo_M0ddm)
waic.M0ddm <- waic(para_loo_M0ddm)
# Run the function that fits the models using JAGS
results_DDM <- run.jags(model="model_mixed_DDM.txt",
                    monitor=monitor, data=datall, n.chains=3, 
                    inits=c(inits1, inits2, inits3), plots = TRUE,
                    burnin=2000, sample=1000, thin=5,
                    modules=c("wiener"), method=c("parallel"))
summary(results_DDM)
chains = rbind(results_DDM$mcmc[[1]], results_DDM$mcmc[[2]], results_DDM$mcmc[[3]])
DIC.M1ddm = mean(chains[,"deviance"]) + (sd(chains[,"deviance"])^2)/2
DIC.M1ddm
# 
[... 336 more lines not kept]
```

```
# Optional generic preliminaries:
graphics.off() # This closes all of R's graphics windows.
rm(list=ls())  # Careful! This clears all of R's memory!
#------------------------------------------------------------------------------- 

# Load rjags library and the wiener module
library(runjags)
library(rjags)
library(loo)
load.module("wiener")
library(lme4)
library(rstatix)
library(ggplot2)
setwd("~/Documents/GitHub/Martinez-Molina2024/Exp1/")
source("../HDIofMCMC.r") 


pv2str =  function(pval){
  if (pval<0.001){
    AST="***"} else {if (pval<0.01){
[... 232 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig5.png"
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
cd $TMPDIR/lan/neuro*; ls; head -60 timefreq_stata.m; grep -nE "alpha|nbins|nrandom|permut|cluster|cl_random|baseline|neigh|elec_mat|wilcoxon|signrank" timefreq_stata.m | head -60; head -60 cl_random_2d.m; ls | grep -iE "model|glm|lm|cfc|couple|hilbert"; grep -rliE "hilbert|coupling|cross.?freq" --include=*.m . | grep -v fieldtrip | head; grep -rlE "b ?./ ?(se|stats.se)|stats\.t|\.stats\.se|glmfit|regstats" --include=*.m . | head
```

```
BA2json.m
BVpoint2txt.m
CSDtoolbox
Exgaus
FDRlan.m
FastICA_25
LAN_DEF.m
Nz.m
PLOT34_FT_fourier.m
WinMat.m
add_field.m
arreglaeventos.m
bar_wait.m
bst_duneuro_lan.m
busca_cfg.m
c_r_a.m
cellempty2.m
choise_var.m
chronux
cl_random_1d.m
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/lan/neuro*; sed -n 1095,1175p timefreq_stata.m; sed -n 1340,1440p timefreq_stata.m; echo ======; head -70 timefreq_1level.m; echo =====; head -60 rt/lan_model_stat.m; echo ====; head -60 freq_inter_band.m; grep -n "wilcoxon\|signrank" nonparametric.m | head; grep -rn -iE "envelope" --include=*.m . | grep -v -E "fieldtrip|eeglab" | head
```

```
%--  permute per subject 
            for g = unique(group)
                for s = 1:length(sujetos{group(1)})   % revisar!!!! 
                    switch data_type
                        case 'pow'
                            for cc = 1:length(cond)
                                    if group(cc)~=g, break, end
                                    paso{cc} = lan_getdatafile(v_fn{group(cc),cond(cc),s},v_pn{group(cc),cond(cc),s},v_vn_trials{group(cc),cond(cc),s});                            
                                    np{cc} = length(paso{cc}); 
                            end
                           paso = cat(2,paso{:});
                           paso = paso(randperm(length(paso)));
                           nll = 0;
                            for cc = 1:length(cond)
                            if group(cc)~=g, break, end    
                                paso2{cc} = mean(cat(4,paso{nll+1:nll+np{cc}}),4);  
                                v_freq{group(cc),cond(cc)}(:,:,:,s) = paso2{cc}(fr,:,:);  
                            end
                            clear paso*
                     case 't'
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls claims/*.yaml | wc -l; grep -lE "openneuro" claims/*.yaml | tail -3; grep -L "^dataset:" claims/*.yaml | tail -3; f=$(grep -L "^dataset:" claims/*.yaml | tail -1); head -60 $f; git status --short | head
```

```
776
claims/tso-2018.yaml
claims/vered-2026.yaml
claims/washington-2024.yaml
claims/zhong-2026.yaml
claims/zhu-2023.yaml
claims/zhu-2026.yaml
# Claims for Zhu, Oh, Trepka, Chen & Moore, eLife, "Dependence of contextual modulation in macaque
# V1 on interlaminar signal flow", doi:10.7554/elife.103255.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as JATS text from Europe PMC (PMC12774416): main text, Methods,
# and the legends of Figures 1 to 5, Figure 1-figure supplement 1 and Figure 4-figure supplement 1.
# Not available to this run: Supplementary files 1 to 3 (tables: selective neurons per recording;
# CCG asymmetries per recording; the GLMs), of which the text gives only the titles, and any PDF or
# figure image. The main numbers of files 1 and 3 are printed in the Results. The numbers of file 2
# and of Figure 4-figure supplement 1 are not, so the claims on them carry no expected values.
#
# Code read. https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/scripts/d.py <<'E'
import sys,re
t=open(sys.argv[1]).read().split('=== page 5')[1]
def m(c):
    o=ord(c)
    if 0x24<=o<=0x3b: return chr(o+2)
    if 0x3c<=o<=0x45: return chr(o+4)
    if 0x46<=o<=0x57: return chr(o+5)
    if 0x58<=o<=0x71: return chr(o+9)
    return c
d=''.join(map(m,t))
open(sys.argv[2],'w').write(d)
for k in ('smooth','electrode','sham','outlier','regressor','22 ','n=2','permut','envelope','rest period','parametric','interval'):
    for x in re.finditer(k,d): print(k,'|',' '.join(d[max(0,x.start()-150):x.end()+150].split()))
E
python3 $TMPDIR/scripts/d.py $TMPDIR/s3.txt $TMPDIR/reb.txt | cut -c1-420 | head -70; cd $TMPDIR/lan/neuro*; sed -n 60,230p freq_inter_band.m | grep -vE '^ *%|^ *$' | head -110; grep -n "cycles\|width" freq_lan.m waveletSpectro.m | head; grep -rn "ESC\b" --include=*.m . | grep -v -E "eeglab/|fieldtrip/" | head -5
```

```
smooth | in response to the rate of Nogo stimuli is crucial. Specifically, in the Go/No-Go task, the initial increase in conflict expectation is followed by a smooth transition into a decrease over longer sequences. The last decrease pattern is also observed in tasks with extended interstimulus intervals, such as
electrode | r-based permutation test. The p-value indicated in each chart represents the highest pcorrected value of the clusters highlighted for that chart. The electrodes highlighted indicate those with significant modulation.x AAA yjpn 35 Minor: V0W0306+ typo in Fig 3C x-axis label (I think the left one should be wS
electrode | 050:+ We thank the reviewer for this comment. We explained this aspect in the revised version of the manuscript. (Line 557) V0W050;+ Fig 4 & 5: What electrodes were the time-frequency plots derived from@ It seems implied that they are the black dots on the topo, but I didnzt see this explicitly stated. E0W
electrode | o, but I didnzt see this explicitly stated. E0W050;+ We appreciate the reviewerzs observation. In response to the comment, we have now indicated the electrodes in the plots in the figuresz legend of revised version of the manuscript. The time-frequency charts were extracted from frontal electrodes (F1, F2,
electrode | icated the electrodes in the plots in the figuresz legend of revised version of the manuscript. The time-frequency charts were extracted from frontal electrodes (F1, F2, F3, F4, Fz, FC1, FC2, FC3, FC4, and FCz). The highlighted electrodes indicate those with significant modulation as determined by the cluste
electrode | f the manuscript. The time-frequency charts were extracted from frontal electrodes (F1, F2, F3, F4, Fz, FC1, FC2, FC3, FC4, and FCz). The highlighted electrodes indicate those with significant modulation as determined by the cluster-based permutation test. V0W05032+ Line 660-661: This was confusing since I
regressor | rding at the beginning of each session. For the time-window between th
[... 131 more lines not kept]
```

**Agent**

I now have the full text, supplement, figures and code, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/martinez-molina-2024.yaml <<'E'
# Claims for Martinez-Molina et al. (2024), Nature Communications, "Lateral prefrontal theta
# oscillations causally drive a computational mechanism underlying conflict expectation and
# adaptation", doi:10.1038/s41467-024-54244-8.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as served by PubMed Central (PMC11564697, JATS flattened): main
# text, Methods and figure legends. The supplement as PDF: Supplementary Figures 1 to 6 and
# Supplementary Tables 1 to 5 (MOESM1), the Reporting Summary (MOESM2; its page on fMRI
# preprocessing read as an image) and the peer review file (MOESM3; its reply letter has a shifted
# font and was decoded and searched, not read in full). No PDF of the article was supplied; Figures 2
# to 5 were read as images on the publisher's site, because the corrected p-values of the EEG
# clusters and the time and frequency windows are printed only inside the panels. The Source Data
# file was not supplied or opened.
#
# p-values of Supplementary Table 4 (fMRI clusters) are in the supplement, not in paper/*.txt, so
# tools/claims_check.py asks for them to be confirmed by reading when it is given the main text only.
#
# Code read. Zenodo 10.5281/zenodo.13919426 (github.com/neurocics/Martinez-Molina2024, tag "paper",
# commit 64662a1ce415015ba73f51a576e87b0f6e5eae2e): R scripts and JAGS models of the three
# behavioural analyses, called R CODE below. Zenodo 10.5281/zenodo.13923690
# (github.com/neurocics/LAN_current, tag "Version", commit
# a714cdad9269d9dc6796b46ecd9ec2e7de7a496d): the general MATLAB toolbox, called LAN below. Neither
# holds the scripts of the fMRI analysis (no FSL design) or of the EEG analyses (no study script, no
# PAC settings, no source-analysis script). The R archive also holds the behavioural data tables;
# they were not opened. The dataset's files were not looked at; its archive listing names 29
# subjects, MRI and EEG, and the tasks MSIT, GNGA and GNGB.
#
# Data the paper used, as it reports them.
#   Experiment 1, behaviour, Go-Nogo (GNG), 30 subjects, two blocks of 150 stimuli. Green Go, red
#   Nogo, 300 ms, interstimulus interval 900 to 1400 ms, Nogo rate 0.25, 1 to 7 Go in a row.
#   Replication, 57 other subjects, letters X and O, sequence length not restricted.
#   Experiment 2, fMRI, Multi-Source Interference Task (MSIT), 26 subjects, runs of 3 to 8 congruent
#   or incongruent trials, conflict rate 0.5, stimulus 1000 ms, interval 1500 to 3000 ms. (The
#   Reporting Summary gives 150 +/- 20 trials, decision 2 to 4 s, interval 2 to 3 s.) 3T Siemens
#   Skyra, EPI, TR 2390 ms, TE 35 ms, 3 mm voxels; T1 and T2 at 1 mm. Replication, 56 other subjects.
#   Experiment 3, EEG with TMS, GNG, 24 subjects (18 of them also in Experiment 2), two sessions,
#   one with the coil over the left superior frontal gyrus (SFG, MNI -18 34 44) and one over the left
#   inferior frontal junction (IFJ, MNI -46 2 30). Per session four blocks of three sub-blocks of 100
#   stimuli; a sub-block is five runs of 20 stimuli, each after 2 s of TMS (10 pulses), in one
#   condition per sub-block (Figure 3A): theta (5 Hz), no-theta (arrhythmic) or sham (coil tilted).
#   EEG 64 channels, 5000 Hz, reference FCz, and a rest recording at the start of each session.
# Measured variables: stimulus type, onset, response, reaction time (RT) and accuracy per trial;
# BOLD; EEG. Codes in the R CODE: MSIT 11 congruent, 12 incongruent; GNG in TMS 10 Go, 21 Nogo;
# 50 sham, 51 theta, 52 no-theta; site A is SFG, site B is IFJ (plot labels of
# BEHAVIOR_TMS_models_.R).
# The paper places the behavioural data of all experiments on Zenodo (10.5281/zenodo.13919426) and
# the neuronal data on OpenNeuro. Claims on Experiment 1 and on the behaviour of the two replication
# samples are therefore `data: elsewhere`. The behaviour of Experiments 2 and 3 was recorded with the
# imaging and is left as `dataset`; the Zenodo tables are the named alternative source.
#
# Methods common to several claims, and the details left open. The criteria use these names.
#
# RT-MSIT (Results, MRI experiment, paragraph 2; model_msit_.R). Position in a run of same-type
#   trials; early = 1st and 2nd, late = 3rd to 5th. Higher expectation = early congruent and late
#   incongruent trials; lower = early incongruent and late congruent. Trials with RT above 100 ms,
#   whether or not the response was correct (R CODE). Per participant the median RT of each set
#   (R CODE), then a two-sided paired Wilcoxon test; mean difference and 95% CI from a paired t-test
#   (R CODE). Open: the Methods state no RT filter and no rule for errors. Readings (a) the R CODE,
#   (b) correct trials only.
#
# RT-TMS (Results, SFG TMS, paragraph 2; BEHAVIOR_TMS_models_.R). Early = 1st and 2nd Go of a
#   sequence, late = 3rd to 5th Go. RT between 40 and 1500 ms. Per participant, site and TMS
#   condition the median RT of early and of late trials (R CODE). Two-sided paired Wilcoxon tests,
#   uncorrected (Figure 3 legend), mean difference and CI from paired t-tests (R CODE).
#   Variant: in the R CODE "late" is every position from the 3rd on, with no upper limit, and no
#   filter on stimulus type is applied. The text is followed for the main result.
#   Open, T1: the tests have n = 22 participants (44 sessions) while 24 took part, and nothing says
#   which two were left out or why. Readings (a) every participant with both sessions, (b) if that
#   gives more than 22, also each result with the participants the Zenodo table holds.
#
# BAYES (Methods, Behavioral analysis and Equations 1 to 13; Results, Modeling conflict expectation;
#   JAGS files). Hierarchical Bayesian drift diffusion (Wiener) model of RT, all regressors on the
#   boundary, bias 0.5, drift and non-decision time (tau) free and common to the group, normal
#   participant-level betas, beta-distributed learning rate alpha per participant. Flat group priors
#   in the Methods; the JAGS files use normal(0, precision 0.001) for the means and uniform(0.001, 10)
#   for the SDs, which are followed. Three chains, burn-in at least 2000, thinning 5, 3000 samples
#   kept, Gelman-Rubin statistic near 1. pMCMC is twice the smaller posterior tail beyond the null
#   value (R CODE); HDI is the 95% highest density interval. DIC is mean deviance plus half its
#   variance (R CODE), LOOIC from the R package loo.
#   Expectation. Q(t) = Q(t-1) + alpha (C(t-1) - Q(t-1)), C = 1 for a conflict stimulus (Equation 4).
#   Ex = 1 - (1 - Q)^(nSeq - 1) for M3(seq) (Equation 3), Ex = Q for M3(Q). Q starts at 0.25 in GNG
#   and 0.5 in MSIT at a participant's (in TMS a session's) first trial (JAGS files).
#   GNG trials fitted: correct Go trials, 40 < RT < 1500 ms, first trial left out (R CODE), RT in ms.
#   MSIT trials fitted: RT above 100 ms, RT in s, error responses entered with negative sign as the
#   lower boundary (R CODE). MSIT regressors: Ex, conflict of the current trial, previous error.
#   Variants in the R CODE. pCE is coded as an error on the previous Nogo while the last term is any
#   previous error, not an omission error as in Equation 1. In the MSIT script the "previous error"
#   regressor is built from the accuracy column. In the MSIT script alpha is first estimated, then
#   fixed to each participant's posterior mean for the plotted fit. These do not define Ex.
#   TMS fit. alpha per participant from the fifth run of each sub-block (20% of trials), then fixed
#   for the fit on all trials (Methods). Open, B1, which summary of alpha is carried over. The R CODE
#   uses the posterior mode, which is followed. Equation 10 has TMS (either active condition),
#   TMStheta, TMSsfg, TMSsfg*theta, and their products with Ex.
#
# FMRI (Methods, Functional MRI data; Reporting Summary). FSL 6.0.6. Nonlinear registration (FNIRT)
#   to the 2 mm ICBM152 template. First level, three regressors of interest: conflict stimuli,
#   non-conflict stimuli, and expectancy (Ex = Q of BAYES for MSIT, trial by trial); motion parameters
#   and outlier volumes as nuisance regressors. Contrasts: conflict > non-conflict, and expectancy.
#   Second level, FLAME1 mixed effects, whole brain, clusters at z > 3.1, cluster p < 0.05 (FWE).
#   Open, F1, smoothing and high-pass filter. Readings (a) the defaults of FEAT, the FSL tool that
#   runs FLAME1 (5 mm FWHM, 100 s), (b) no smoothing, same filter.
#   Open, F2, event duration. Readings (a) the 1000 ms of the stimulus (Methods, MSIT task), (b) an
#   impulse at stimulus onset ("event-related analysis").
#   Open, F3, haemodynamic response function. It could change z-values; readings (a) FEAT's default
#   gamma function, (b) the double-gamma function also supplied by FSL.
#   Open, F4, which alpha gives Q. Readings (a) each participant's posterior mean, as model_msit_.R
#   stores it, (b) the group mean.
#   Open, F5, the rule for outlier volumes. fsl_motion_outliers defaults are a standard choice.
#   Centring of Q cannot matter, because the two stimulus regressors together cover every trial.
#   Main run: (a) for each. Then each opening is varied alone.
#   Location rule (the paper gives none). A cluster is at a place the paper names when it has a
#   significant voxel within 8 mm of the peak in Supplementary Table 4. 8 mm is the radius of a sphere
#   with the volume of the paper's left SFG cluster (250 voxels of 2 mm).
#
# EEG-POST (Methods, TMS electrophysiological analysis). Window after the last TMS pulse and before
#   the first Go. Pulses cut from -10 to 30 ms and filled by inverse-distance interpolation plus
#   noise (SD of the period -55 to -15 ms before the first pulse); 1000 Hz; 0.1 to 45 Hz; epochs -0.5
#   to 1.5 s around the last pulse; ICA to remove TMS, blink and eye components; trials rejected by
#   amplitude (150 uV, 3 SD) and by spectrum (2 SD over more than 10% of 0.5 to 40 Hz) and by eye;
#   mastoids removed; Morlet wavelets of 5 cycles. Power in dB relative to the session's rest
#   recording. First level, per session, a linear model over trials in each time-frequency bin with
#   regressors TMStheta and TMSno-theta, sham as the baseline. Second level, beta divided by its
#   standard error, two-sided Wilcoxon test over participants in each bin. Chart over F1, F2, F3, F4,
#   Fz, FC1, FC2, FC3, FC4, FCz (Figure 4 legend), 0.2 to 0.8 s (Figure 4).
# EEG-GO (same section). Window around Go stimuli, -0.5 to 1 s (Figure 5). 1000 Hz, automatic and
#   manual trial rejection, ICA, mastoids removed, noisy channels interpolated, Morlet wavelets, dB
#   relative to rest. First level per session with Go, preceding Nogo error, preceding Go error,
#   Expectancy, Expectancy*TMS, Expectancy*TMStheta, TMS, TMStheta. (The text counts seven and lists
#   eight; Go can be the intercept of a model of Go trials only.) With these terms the Expectancy
#   coefficient is that of sham. Expectancy is Ex of M3(seq) with the alphas of the TMS fit. Second
#   level and electrodes as in EEG-POST.
#   Open, E1, wavelet width around Go; 5 cycles, as stated for the other window, is followed.
# CLUSTER (Methods, Cluster-based permutation test). Bins with p < 0.05 of the same sign joined to
#   their neighbours; cluster statistic is the sum over its bins; 5000 permutations, each from null
#   models that permute the tested regressor within a participant; corrected p is the share of null
#   maxima above the cluster; significant below 0.05.
#   Open, E2, where clusters are formed. Readings (a) on the time-frequency chart of the mean of the
#   ten frontal electrodes ("applied to either the time-frequency chart or the sources"), (b) over
#   electrodes, time and frequency together, as timefreq_stata.m of LAN does.
#   Open, E3, the statistic summed. Readings (a) the Wilcoxon z, (b) minus the log of p (LAN).
#   Open, E4, number of null models per participant; a standard choice (at least 100) is used.
#   Open, E5, how "Ex regressor for SFG and IFJ sessions" pools sessions. Readings (a) each session
#   an observation, (b) the mean of a participant's two sessions.
#   Open, E6, the length of the rest recording used and the manual choices (trials, components).
#   These cannot be recovered and are stated with the author's own rule.
# SOURCE (Methods, EEG source estimation). Brainstorm, individual cortex, minimum-norm/LORETA
#   inverse with unconstrained orientations, five-layer finite-element model (DUNEuro), first
#   principal component per vertex, wavelets, then the same two levels and CLUSTER on the cortex.
#   Sources are shown only when electrodes and sources are both significant.
#   Open, S1, noise covariance, regularisation and the surface used for group statistics. Brainstorm
#   defaults are the only reading the paper points to.
#   Open, S2, what counts as right lateral prefrontal. Readings (a) the Brainnetome middle, inferior
#   and superior frontal gyrus parcels, the atlas the paper uses, (b) its area A9/46d right, the one
#   parcel the Figure 4 legend names.
schema_version: 2
paper: doi:10.1038/s41467-024-54244-8
claims:
# Experiment 1, Go-Nogo behaviour
- id: fig1c-gng-early-faster
  statement: In the Go-Nogo task (30 participants) the reaction time to the first two Go stimuli of
    a sequence is shorter than to the third to fifth, by 14.3 ms on average.
  source: Results, Behavioral experiment, paragraph 1; Figure 1C
  quote: the RTs for the initial trials were significantly faster and less accurate than the final
    trials (RT mean differences –14.3 ms
  statistics:
  - about: RT, early against late Go stimuli
    test: Wilcoxon test, two-sided
    statistic: effect size r = 0.7
    p: 8.8e-05
    n: 30 participants
  - about: mean RT difference, early minus late (ms)
    ci:
      level: 0.95
      low: -19.9
      high: -8.6
      unit: ms
  expected:
  - quantity: mean RT difference, early minus late
    value: -14.3
    tolerance: 5.7
    unit: ms
  criterion: Per participant the median RT of Go stimuli at positions 1 and 2 and at positions 3 to 5
    (positions from the Results; medians and the window 40 < RT < 1500 ms from
    BEHAVIOR_control_models_.R), two-sided paired Wilcoxon test. Reproduced when p < 0.05 with early
    faster and the mean difference is within tolerance (the half-width of the paper's CI). Partially
    reproduced when only the test holds.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: gng-early-less-accurate
  statement: In the Go-Nogo task the initial trials of a sequence are less accurate than the final
    trials, by 0.08 in accuracy rate.
  source: Results, Behavioral experiment, paragraph 1
  quote: accuracy rates ... differences 0.08, CI = [0.06 0.1], Wilcoxon test, p = 1.8e-6, effect size
    r = 0.8
  statistics:
  - about: accuracy, early against late
    test: Wilcoxon test
    statistic: effect size r = 0.8
    p: 1.8e-06
    n: 30 participants
  - about: difference in accuracy rate
    ci:
      level: 0.95
      low: 0.06
      high: 0.1
  expected:
  - quantity: difference in accuracy rate, late minus early
    value: 0.08
    tolerance: 0.02
  criterion: The paper does not define the accuracy of early and late trials. Readings (a) the share
    of Nogo stimuli correctly withheld after a sequence of one or two Go against three to five Go, as
    the replication is worded ("the Nogo stimuli preceded by short Go sequences were less accurately
    inhibited"); (b) BEHAVIOR_control_models_.R, the mean error over all stimuli with 40 < RT < 1500
    ms at positions below 3 against 3 to 5, in which a Nogo has position 0, so that every commission
    error falls in the early set. Two-sided paired Wilcoxon test over participants. Reproduced when,
    under one reading, p < 0.05 with early less accurate and the difference is within tolerance;
    partially reproduced when only the test holds.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: fig1d-gng-m3seq-best-model
  statement: Among five drift diffusion models of Go-Nogo reaction times, the one in which conflict
    expectation is the learned probability of the Go sequence, M3(seq), fits best by DIC and LOOIC.
  source: Results, Behavioral experiment, paragraph 2; Table 1; Figure 1D; Supplementary Table 1
  quote: Among the different models tested, the best-fitted model was M3(seq) (DDM, i.e., Wiener
    process
  expected:
  - quantity: DIC of M0 minus DIC of M3(seq)
    value: 233.0
    tolerance: 23.3
  - quantity: DIC of M1 minus DIC of M3(seq)
    value: 102.1
    tolerance: 10.2
  - quantity: DIC of M2 minus DIC of M3(seq)
    value: 71.7
    tolerance: 7.2
  - quantity: DIC of M3(Q) minus DIC of M3(seq)
    value: 63.3
    tolerance: 6.3
  criterion: BAYES, models M0, M1 (Ex = nSeq), M2 (Equation 3 with Q = 0.25), M3(seq) and M3(Q), all
    fitted to the same trials. Reproduced when M3(seq) has the lowest DIC and the lowest LOOIC and the
    DIC differences are within tolerance; partially reproduced when it is lowest on both but a
    difference is outside. The LOOIC differences of Table 1 (257.5, 109.6, 71.3, 61.6) and the
    lognormal models of Supplementary Table 1 are reported beside them.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: fig1e-gng-expectation-slows-rt
  statement: In the M3(seq) model conflict expectation lengthens Go reaction times (beta1 44.7), a
    previous commission error does too (beta2 19.3), a previous omission error does not (-3.6), and
    the learning rate is 0.29.
  source: Results, Behavioral experiment, paragraph 2; Figure 1E; Supplementary Table 2, Model 3 (seq)
    DDM
  quote: the regressor of conflict expectation had a significant impact on reaction time (β 1
    Expectation mean = 44.7, 95% high-density interval (HDI) of [35 54], p MCMC < 0.001
  statistics:
  - about: beta1, expectation
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 35
      high: 54
    n: 30 participants
  - about: beta2, previous commission error
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 8
      high: 29.3
  - about: beta3, previous omission error
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.49
    ci:
      level: 0.95
      low: -13
      high: 6
  - about: learning rate
    ci:
      level: 0.95
      low: 0.22
      high: 0.37
  expected:
  - quantity: beta1, expectation
    value: 44.7
    tolerance: 9.7
  - quantity: beta2, previous commission error
    value: 19.3
    tolerance: 11.3
  - quantity: learning rate, group mean
    value: 0.29
    tolerance: 0.08
  criterion: BAYES, M3(seq). Tolerances are the longer arm of each HDI. Reproduced when beta1 and
    beta2 are positive with pMCMC < 0.05, beta3 has pMCMC of 0.05 or more, and the expected values are
    within tolerance; partially reproduced when beta1 is positive with pMCMC < 0.05 and any other part
    fails. The third regressor is the previous omission error of Equation 1; the coding of
    model_DDM_LR.txt (any previous error) is a variant.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: gng-expectation-improves-nogo
  statement: Greater expectation raises the accuracy of inhibition on the following Nogo stimulus
    (beta a1 1.1).
  source: Results, Behavioral experiment, paragraph 2
  quote: Results showed a significant positive effect of expectation on the subsequent inhibitory
    control accuracy (β a1 mean = 1.1, HDI = [0.17 1.98], p MCMC = 0.012)
  statistics:
  - test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.012
    ci:
      level: 0.95
      low: 0.17
      high: 1.98
    n: 30 participants
  expected:
  - quantity: beta a1
    value: 1.1
    tolerance: 0.93
  criterion: BAYES with Equations 6 to 9, RT of the current Go and accuracy of the next Nogo fitted
    together. The repository has no script for this fit. The paper leaves open which coefficient 1.1
    is. Readings (a) beta a1 of Equation 9, (b) the product beta a1 * beta1, which the Methods call the
    influence of expectation on accuracy. Reproduced when, under one reading, the value is positive
    with pMCMC < 0.05 and within tolerance (longer arm of the HDI); partially reproduced when only
    sign and pMCMC hold.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: gng-theta-above-half
  statement: In the control model that mixes the two ways of computing expectation, most Go-Nogo
    participants use the sequence computation (theta 0.77, above 0.5).
  source: Results, Behavioral experiment, paragraph 2; Supplementary Table 2, Model 4 DDM
  quote: the control model showed that the θ parameter was greater than 0.5 (mean = 0.77, HDI ...
    [0.53 0.99], p MCMC = 0.03)
  statistics:
  - about: theta against 0.5
    test: Bayesian hypothesis test using pMCMC
    p: 0.03
    ci:
      level: 0.95
      low: 0.53
      high: 0.99
    n: 30 participants
  expected:
  - quantity: theta, posterior mean
    value: 0.77
    tolerance: 0.24
  criterion: BAYES with Equation 14, A per participant from a Bernoulli(theta), Ex by Equation 3 if A
    = 1 and Ex = Q if A = 0 (model_DDM_LR_theta.txt, uniform prior on theta). Whether pMCMC is one or
    two tails is open; BEHAVIOR_control_models_.R computes the single tail below 0.5, the definition
    of BAYES gives both. Reproduced when theta is above 0.5 with pMCMC < 0.05 under one of them and
    within tolerance.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: figs5-gng-replication-behaviour
  statement: In 57 other participants, with letters and unrestricted sequences, early Go stimuli are
    again answered faster (by 21 ms) and Nogo stimuli after short Go sequences are less accurately
    inhibited (by 0.09).
  source: Results, GNG behavioral replication sample; Supplementary Figure 5A
  quote: The early Go stimuli were faster (mean difference = –21 ms, CI = [–26, −15], Wilcoxon test, p
    = 7e-11, effect size r = 0.78), and the Nogo stimuli preceded by short Go sequences were less
    accurately inhibited (mean rate difference = 0.09
  statistics:
  - about: RT, early against late Go stimuli
    test: Wilcoxon test, two-sided
    statistic: effect size r = 0.78
    p: 7.0e-11
    ci:
      level: 0.95
      low: -26
      high: -15
      unit: ms
    n: 57 participants
  - about: Nogo accuracy after short against longer sequences
    test: Wilcoxon test
    statistic: effect size r = 0.86
    p: 1.0e-10
    ci:
      level: 0.95
      low: 0.07
      high: 0.11
    n: 57 participants
  expected:
  - quantity: mean RT difference, early minus late
    value: -21
    tolerance: 6
    unit: ms
  - quantity: difference in Nogo accuracy rate, late minus early
    value: 0.09
    tolerance: 0.02
  criterion: RT as in fig1c-gng-early-faster, accuracy under the two readings of
    gng-early-less-accurate (BEHAVIOR_replication_models_.R repeats the same code). Reproduced when
    both tests have p < 0.05 in the stated direction and both values are within tolerance (longer arm
    of the CI); partially reproduced when one of the two findings holds or a value is outside.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
- id: figs5-gng-replication-model
  statement: In the Go-Nogo replication sample the M3 drift diffusion model again fits best and the
    expectation regressor is above zero (beta1 51.7).
  source: Results, GNG behavioral replication sample; Supplementary Figure 5B and 5C
  quote: The M3 model with DDM fitted the data best, and the Ex regressor significantly differentiated
    from zero (β 1 Expectation mean = 51.7, 95% HDI ... [51 62], p MCMC < 0.001
  statistics:
  - about: beta1, expectation
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 51
      high: 62
    n: 57 participants
  expected:
  - quantity: beta1, expectation
    value: 51.7
    tolerance: 10.3
  criterion: BAYES, the models of fig1d-gng-m3seq-best-model. Tolerance is the upper arm of the HDI;
    the printed lower bound, 51, lies 0.7 below the mean and looks like a misprint. Reproduced when
    M3(seq) has the lowest DIC and beta1 is positive with pMCMC < 0.05 and within tolerance; partially
    reproduced when one of the two findings holds.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
# Experiment 2, MSIT behaviour
- id: fig2c-msit-expectation-slower
  statement: In the MSIT (26 participants) trials with higher predicted conflict expectation have
    longer reaction times than trials with lower expectation, by 70.6 ms.
  source: Results, MRI experiment on modeling MSIT, paragraph 2; Figure 2C
  quote: the trials with more predicted conflict expectation present slower RT (mean differences ...
    70.6 ms, CI = [85.9 55.3], p = 2.9e-8, effect size r = 0.87, Fig. 2C )
  statistics:
  - test: Wilcoxon test, two-sided
    statistic: effect size r = 0.87
    p: 2.9e-08
    ci:
      level: 0.95
      low: 55.3
      high: 85.9
      unit: ms
    n: 26 participants
  expected:
  - quantity: mean RT difference, higher minus lower expectation
    value: 70.6
    tolerance: 15.3
    unit: ms
  criterion: RT-MSIT. Reproduced when, under one reading, p < 0.05 with higher expectation slower and
    the mean difference is within tolerance (half-width of the CI); partially reproduced when only the
    test holds.
- id: msit-accuracy-incongruent
  statement: In the MSIT accuracy changes with expectation only in incongruent sequences, by 0.06; the
    early incongruent trials, where less conflict is expected, are the less accurate ones.
  source: Results, MRI experiment on modeling MSIT, paragraph 2; the direction from Results, MSIT
    replication sample, which says it replicates this finding
  quote: Accuracy modulation was found only for incongruent sequences representing conflict stimuli
    (mean rate differences ... 0.06, CI = [0.03 0.1], p = 0.0007, effect size r = 0.59)
  statistics:
  - about: accuracy in incongruent sequences, higher against lower expectation
    test: Wilcoxon test
    statistic: effect size r = 0.59
    p: 0.0007
    ci:
      level: 0.95
      low: 0.03
      high: 0.1
    n: 26 participants
  expected:
  - quantity: accuracy difference in incongruent sequences, late minus early
    value: 0.06
    tolerance: 0.04
  criterion: Early and late trials as in RT-MSIT, trials with RT above 100 ms. Per participant the mean
    accuracy of early and of late trials of one type, two-sided paired Wilcoxon test (model_msit_.R,
    which runs it for incongruent trials only). Whether trials without a response count as errors is
    not stated. Readings (a) they are left out, as the RT filter of the code does, (b) they count as
    errors. Reproduced when, under one reading, incongruent trials give p < 0.05 with late more
    accurate and the difference within tolerance, and congruent trials give p of 0.05 or more;
    partially reproduced when the incongruent effect holds but another part fails.
- id: fig2d-msit-model-betas
  statement: In the M3(Q) model of MSIT reaction times the learned probability of conflict lengthens
    the reaction time (beta1 1.07), and conflict stimuli are slower than non-conflict ones (beta 0.32).
  source: Results, MRI experiment on modeling MSIT, paragraph 2; Figure 2D
  quote: the probability of conflict significantly increases the RT in the MSIT task (β 1 Expectation
    mean = 1.07, HDI ... [0.74 1.43], p MCMC < 0.001 ... conflict stimuli are slower than no conflict
    stimuli (β Conflict mean = 0.32, HDI ... [0.22 0.41], p MCMC < 0.001)
  statistics:
  - about: beta1, expectation
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.74
      high: 1.43
    n: 26 participants
  - about: beta, conflict stimulus
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.22
      high: 0.41
    n: 26 participants
  expected:
  - quantity: beta1, expectation
    value: 1.07
    tolerance: 0.36
  - quantity: beta, conflict stimulus
    value: 0.32
    tolerance: 0.1
  criterion: BAYES, M3(Q) for MSIT. What 1.07 measures is open. Readings (a) the coefficient of Q on
    the boundary with RT in seconds, (b) half that coefficient, since code_Figure_2.R divides the chain
    of beta1 by two before plotting; and for alpha, (c) estimated in the same fit (Methods) or (d)
    fixed to each participant's posterior mean (model_msit_.R, the fit plotted). The betas that
    Supplementary Table 3 lists under M3(q) (0.23, 0.25, 0.06, 0.55) do not agree with the text and
    Figure 2D; the text is followed. Reproduced when both coefficients are positive with pMCMC < 0.05
    and, under one reading, within tolerance (longer arm of the HDI); partially reproduced when sign
    and pMCMC hold for both but a value does not, or for one only.
- id: msit-m3q-best-model
  statement: For the MSIT the model whose expectation equals the learned probability of conflict,
    M3(Q), has the smallest DIC and LOOIC of the models compared.
  source: Results, MRI experiment on modeling MSIT, paragraph 2; Supplementary Table 3
  quote: As predicted, the selected model presents the smallest DIC and LOOIC
  criterion: BAYES, models M0, M1, M2, M3(seq) and M3(Q) for MSIT. Reproduced when M3(Q) has both the
    lowest DIC and the lowest LOOIC; partially reproduced when it has the lowest DIC only. The paper's
    own table gives DIC 3436.1, 3432.0, 3506.5, 3438.6 and 3430.3 and LOOIC 3407.7, 3399.5, 3490.0,
    3395 and 3407 for M0, M1, M2, M3(seq) and M3(Q), so its LOOIC does not support the sentence. The
    models follow the equations (the same conflict and previous-error regressors in all). Variants from
    the R CODE, DDM_LR_exp.txt, used for M3(seq), computes Ex by Equation 3 but puts Q in the
    boundary, and DDM_exp.txt, used for M2, has the previous trial's conflict in place of the current
    one.
- id: msit-theta-below-half
  statement: In the control model for the MSIT, participants tend to use expectation equal to Q and not
    the sequence computation (theta 0.1, below 0.5).
  source: Results, MRI experiment on modeling MSIT, paragraph 2; Supplementary Table 3, M4
  quote: the control model M4 showed that the θ parameter was smaller than 0.5 (mean = 0.1, HDI ...
    [1e-6, 0.29], p MCMC = 0.01)
  statistics:
  - about: theta against 0.5
    test: Bayesian hypothesis test using pMCMC
    p: 0.01
    ci:
      level: 0.95
      low: 1.0e-06
      high: 0.29
    n: 26 participants
  expected:
  - quantity: theta, posterior mean
    value: 0.1
    tolerance: 0.19
  criterion: BAYES with Equation 14 for MSIT. MSIT/model_DDM_LR_theta.txt applies the expectation
    only on non-conflict trials and starts Q at 0.25; model_msit_.R names the file of Experiment 1
    instead. The text does not say either. Readings (a) expectation on all trials, Q from 0.5, as in
    the main MSIT model, (b) MSIT/model_DDM_LR_theta.txt as written. The one or two tails of pMCMC as
    in gng-theta-above-half. Reproduced when, under one reading, theta is below 0.5 with pMCMC < 0.05
    and within tolerance.
- id: figs6-msit-replication-behaviour
  statement: In 56 other participants, MSIT trials with less predicted expectation are faster (by 55
    ms), less accurate in incongruent sequences only (by 0.05), and the expectation regressor is above
    zero (beta1 1.08).
  source: Results, MSIT replication sample; Supplementary Figure 6
  quote: The trials with predicted less conflict expectation within a sequence were faster for both
    sequences (mean difference = –55 ms, CI = [–66 –43], Wilcoxon test, p = 1e-10, effect size r =
    0.86), and less accurate for incongruent sequences only (mean rate difference = 0.05, CI = [0.02
    0.07], Wilcoxon test, p = 0.001
  statistics:
  - about: RT, lower against higher expectation
    test: Wilcoxon test, two-sided
    statistic: effect size r = 0.86
    p: 1.0e-10
    ci:
      level: 0.95
      low: -66
      high: -43
      unit: ms
    n: 56 participants
  - about: accuracy in incongruent sequences
    test: Wilcoxon test
    statistic: effect size r = 0.42
    p: 0.001
    ci:
      level: 0.95
      low: 0.02
      high: 0.07
    n: 56 participants
  - about: beta1, expectation
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.77
      high: 1.36
    n: 56 participants
  expected:
  - quantity: mean RT difference, lower minus higher expectation
    value: -55
    tolerance: 12
    unit: ms
  - quantity: accuracy difference in incongruent sequences
    value: 0.05
    tolerance: 0.03
  - quantity: beta1, expectation
    value: 1.08
    tolerance: 0.31
  criterion: As fig2c-msit-expectation-slower, msit-accuracy-incongruent and fig2d-msit-model-betas,
    with their readings (model_msit_replication_.R repeats the same tests). "Faster for both
    sequences" is also tested in congruent and in incongruent trials apart. Reproduced when the three
    findings hold in direction and p < 0.05 and the values are within tolerance (longer arm of each
    interval); partially reproduced when one or two hold.
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.13919426
# Experiment 2, fMRI
- id: fig2e-expectation-sfg-parietal
  statement: BOLD activity correlates with trial-by-trial conflict expectation in the superior frontal
    gyrus of both hemispheres and in the medial parietal cortex.
  source: Results, MRI experiment on brain activity correlating with expectancy of conflict; Figure 2E;
    Supplementary Table 4, Regressor Q
  quote: the regressor of expectation (Ex) exhibited a significant correlation with bilateral activity
    in the superior frontal gyrus (SFG) (see Fig. 2C ) and the medial parietal cortex
  statistics:
  - about: left SFG cluster, 250 voxels, peak -18 34 44, z 3.85
    test: FLAME1 mixed effects, cluster threshold z > 3.1
    p: 0.00221
    corrected: cluster-wise FWE
    n: 26 participants
  - about: right SFG cluster, 142 voxels, peak 16 46 42, z 3.73
    test: FLAME1 mixed effects, cluster threshold z > 3.1
    p: 0.0337
    corrected: cluster-wise FWE
    n: 26 participants
  - about: medial parietal cluster, 294 voxels, peak 6 -46 28, z 3.62
    test: FLAME1 mixed effects, cluster threshold z > 3.1
    p: 0.000819
    corrected: cluster-wise FWE
    n: 26 participants
  criterion: FMRI, the expectancy contrast, positive direction, clusters at z > 3.1 and p < 0.05.
    Reproduced when significant clusters meet the location rule at all three peaks (left SFG, right
    SFG, medial parietal); partially reproduced when they do at one or two; not reproduced at none. The
    openings F1 to F5 are run as listed and every result shown.
  depends_on:
  - fig2d-msit-model-betas
- id: fig2e-expectation-peak-left-sfg
  statement: The frontal peak of the expectation regressor is in the left superior frontal gyrus, at
    MNI -18 34 44, which was taken as the TMS target.
  source: Results, SFG TMS at theta frequency, paragraph 1; Figure 2E; Supplementary Table 4
  quote: the left SFG (MNI ... [–18 34 44], peak coordinate for the Expectation regressor, see Fig. 2 )
    ... We selected the left hemisphere because we found that the peak of activity was located in this
    region
  expected:
  - quantity: peak x
    value: -18
    tolerance: 8
    unit: mm MNI
  - quantity: peak y
    value: 34
    tolerance: 8
    unit: mm MNI
  - quantity: peak z
    value: 44
    tolerance: 8
    unit: mm MNI
  criterion: FMRI, the expectancy contrast. The voxel of highest z among the frontal clusters that are
    significant. Tolerance from the location rule of FMRI, as the paper gives no spread and a tenth of
    a coordinate has no meaning. Reproduced when that voxel is in the left hemisphere and each
    coordinate is within tolerance; partially reproduced when it is in the left SFG but outside the
    tolerance.
  depends_on:
  - fig2e-expectation-sfg-parietal
- id: fig2e-conflict-fef-ifj
  statement: Conflict stimuli evoke more activity than non-conflict stimuli in the frontal eye field
    and the inferior frontal junction of both hemispheres, among other areas; the left peak in the
    inferior frontal junction is at MNI -46 2 30.
  source: Results, MRI experiment on brain activity correlating with expectancy of conflict; Figure 2E;
    Supplementary Table 4, Regressor I>C
  quote: the contrast between conflict and non-conflict stimuli presented a significant correlation
    with the activity in the frontal eye field and the inferior frontal junction (IFJ) in the lateral
    prefrontal cortex in both hemispheres, as well as other brain areas
  statistics:
  - about: left frontal cluster, 4058 voxels, peak -46 2 30, z 4.77
    test: FLAME1 mixed effects, cluster threshold z > 3.1
    p: 2.28e-21
    corrected: cluster-wise FWE
    n: 26 participants
  - about: right dorsal frontal cluster, 882 voxels, peak 42 0 58, z 4.22
    test: FLAME1 mixed effects, cluster threshold z > 3.1
    p: 1.79e-07
    corrected: cluster-wise FWE
    n: 26 participants
  - about: right inferior frontal cluster, 430 voxels, peak 42 10 30, z 4.23
    test: FLAME1 mixed effects, cluster threshold z > 3.1
    p: 0.000158
    corrected: cluster-wise FWE
    n: 26 participants
  criterion: FMRI, conflict > non-conflict, clusters at z > 3.1 and p < 0.05. IFJ by the location rule
    at -46 2 30 and 42 10 30, right frontal eye field at 42 0 58. The left frontal eye field has no
    peak of its own in the table; its cluster has its largest effect at -32 -2 70 (COPE-MAX), and the
    location rule is applied there. Reproduced when all four places have a significant cluster;
    partially reproduced for one to three.
- id: fig2e-replication-expectation
  statement: In 56 other participants the expectation regressor again shows activity in the superior
    frontal gyrus of both hemispheres that overlaps the first sample, and in the medial parietal
    cortex.
  source: Results, MSIT replication sample; Figure 2E, right panel
  quote: fMRI results also showed a bilateral activity in the superior frontal gyrus for the
    Expectation regressor, as illustrated in the overlaping area shown in the right panel of Fig. 2E ,
    as well as the intersection area in the medial parietal cortex
  criterion: FMRI on the 56 replication participants, with Q from their own behaviour. Reproduced when
    the significant clusters of the expectancy contrast share at least one voxel with those of
    fig2e-expectation-sfg-parietal in the left SFG, the right SFG and the medial parietal cortex;
    partially reproduced for one or two. The paper gives no table for this sample and names only
    OpenNeuro ds005571 for neuronal data. (The legend and the panel of Figure 2E give opposite colours
    to the two samples.)
  depends_on:
  - fig2e-expectation-sfg-parietal
# Experiment 3, behaviour under TMS
- id: fig3b-tms-late-slower
  statement: In the TMS sessions the third to fifth Go stimuli of a sequence are answered more slowly
    than the first two, by 7.1 ms on average (44 sessions).
  source: Results, SFG TMS at theta frequency, paragraph 2; Figure 3B
  quote: were slower than early trials (the 1st and 2nd stimuli, contrast late - early trails, mean
    difference 7.1 ms, CI = [4 10.2], median = 7.6; Wilcoxon test p = 0.0001, n = 44, r = 0.57
  statistics:
  - test: Wilcoxon test, two-sided
    statistic: r = 0.57
    p: 0.0001
    ci:
      level: 0.95
      low: 4
      high: 10.2
      unit: ms
    n: 44 sessions (22 participants)
  expected:
  - quantity: mean RT difference, late minus early
    value: 7.1
    tolerance: 3.1
    unit: ms
  criterion: RT-TMS, one value per session. Which TMS conditions enter is not stated in the text.
    Readings (a) sham only, as BEHAVIOR_TMS_models_.R does and as n = 44 implies with its medians per
    condition, (b) all three conditions pooled within a session. Reproduced when, under one reading, p
    < 0.05 with late slower and the mean is within tolerance (half-width of the CI); partially
    reproduced when only the test holds. The median difference (7.6 ms) is reported.
- id: fig3c-theta-sfg-sequence-effect
  statement: Over the SFG, theta TMS enlarges the slowing of late against early trials compared with
    arrhythmic TMS, by 2.5 ms on average.
  source: Results, SFG TMS at theta frequency, paragraph 2; Figure 3C
  quote: This effect was significantly greater as the theta TMS stimulation was applied in the SFG in
    comparison with arrhythmic TMS stimulation (mean difference = 2.5 ms, CI = [0.08 4.9], median =
    1.8, Wilcoxon test p = 0.04, r = 0.43, n = 22
  statistics:
  - test: Wilcoxon test, two-sided, uncorrected
    statistic: r = 0.43
    p: 0.04
    ci:
      level: 0.95
      low: 0.08
      high: 4.9
      unit: ms
    n: 22 participants
  expected:
  - quantity: mean of (late minus early) under theta minus the same under no-theta, SFG
    value: 2.5
    tolerance: 2.42
    unit: ms
  criterion: RT-TMS. Per participant, in the SFG session, late minus early RT under theta minus late
    minus early RT under no-theta; two-sided Wilcoxon signed-rank test. Reproduced when p < 0.05 with
    theta larger and the mean within tolerance (longer arm of the CI); partially reproduced when only
    the test holds. The variant of the R CODE for late trials is shown, as it could change a p-value
    this near 0.05.
- id: fig3c-theta-ifj-no-effect
  statement: Over the IFJ, theta TMS does not change the slowing of late against early trials compared
    with arrhythmic TMS (mean -2.2 ms, p = 0.2).
  source: Results, SFG TMS at theta frequency, paragraph 2; Figure 3C
  quote: No effect was found when theta TMS stimulation was applied in the IFJ (mean differences ...
    –2.2 ms, CI = [–6 1.7], median = –3.1, Wilcoxon test p = 0.2, r = 0.2, n = 22
  statistics:
  - test: Wilcoxon test, two-sided, uncorrected
    statistic: r = 0.2
    p: 0.2
    ci:
      level: 0.95
      low: -6
      high: 1.7
      unit: ms
    n: 22 participants
  criterion: A claim of absence, judged on the paper's test. The double difference of
    fig3c-theta-sfg-sequence-effect in the IFJ session, two-sided Wilcoxon signed-rank test.
    Reproduced when p is 0.05 or more, not reproduced when p < 0.05. The mean and its CI are reported
    beside the paper's.
- id: fig3c-theta-sfg-over-ifj
  statement: The effect of theta against arrhythmic TMS on the sequence slowing is larger over the SFG
    than over the IFJ, by 4.8 ms.
  source: Results, SFG TMS at theta frequency, paragraph 2; Figure 3C
  quote: the theta effect was significantly greater for the SFG than for the IFJ TMS stimulation (mean
    differences = 4.8 ms, CI = [0.2 9.4], Wilcoxon test p = 0.04, r = 0.44, n = 22
  statistics:
  - test: Wilcoxon test, two-sided, uncorrected
    statistic: r = 0.44
    p: 0.04
    ci:
      level: 0.95
      low: 0.2
      high: 9.4
      unit: ms
    n: 22 participants
  expected:
  - quantity: theta effect on late minus early RT, SFG minus IFJ
    value: 4.8
    tolerance: 4.6
    unit: ms
  criterion: RT-TMS. Per participant the double difference of the SFG session minus that of the IFJ
    session, two-sided Wilcoxon signed-rank test. Reproduced when p < 0.05 with SFG larger and the mean
    within tolerance (half-width of the CI); partially reproduced when only the test holds.
- id: fig3d-tms-expectation-slows-rt
  statement: In the model of the TMS sessions, conflict expectation lengthens reaction times under sham
    (beta1 14.3).
  source: Results, SFG TMS at theta frequency, paragraph 3; Figure 3D; Supplementary Table 5
  quote: increasing their reaction time in response to the conflict expectation (β 1 Ex mean ... 14.3,
    HDI ... [10.3, 18.3], p MCMC < 0.001
  statistics:
  - test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 10.3
      high: 18.3
    n: 24 participants
  expected:
  - quantity: beta1, expectation
    value: 14.3
    tolerance: 4
  criterion: BAYES, TMS fit, Equation 10. Which fit the value comes from is open. Readings (a) the RT
    model (Supplementary Table 5 gives 15.1, HDI 11.1 to 18.7), (b) the RT and accuracy model of
    Equations 11 to 13 (14.8, 10.6 to 18.8). Reproduced when, under one reading, beta1 is positive with
    pMCMC < 0.05 and within tolerance (half-width of the HDI); partially reproduced when only sign and
    pMCMC hold.
- id: tms-no-general-effect
  statement: Active TMS as such, whatever its rhythm or site, changes neither reaction time (beta8 0.4)
    nor the effect of expectation on it (beta4 1.52).
  source: Results, SFG TMS at theta frequency, paragraph 3; Figure 3D
  quote: the main effect of TMS, regardless of its frequency or target site, did not significantly
    impact participants' RT (β 8 TMS mean ... 0.4, HDI ... [–2.4, 3.0], p MCMC = 0.76; β 4 Ex*TMS mean
    ... 1.52, HDI ... [–3.5 6.5], p MCMC = 0.56)
  statistics:
  - about: beta8, TMS
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.76
    ci:
      level: 0.95
      low: -2.4
      high: 3.0
    n: 24 participants
  - about: beta4, Ex*TMS
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.56
    ci:
      level: 0.95
      low: -3.5
      high: 6.5
    n: 24 participants
  criterion: A claim of absence, judged on the paper's test. BAYES, TMS fit, Equation 10. Reproduced
    when beta8 and beta4 both have pMCMC of 0.05 or more; not reproduced when either is below. Their
    means and HDIs are reported.
- id: fig3d-theta-sfg-enhances-expectation
  statement: Theta TMS over the SFG strengthens the effect of expectation on reaction time, as a
    positive interaction of expectation, theta stimulation and SFG (beta7 9.3).
  source: Results, SFG TMS at theta frequency, paragraph 3; Figure 3D; Supplementary Table 5
  quote: theta stimulation over the SFG specifically resulted in an expectation-related increase in RT
    ... (β 7 Ex*TMS theta*SFG mean = 9.3, HDI = [3.5 16.3], p MCMC = 0.0006; Cohen'd mean = 0.83, HDI =
    [0.65 1.0]
  statistics:
  - about: beta7, Ex*TMStheta*SFG
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.0006
    ci:
      level: 0.95
      low: 3.5
      high: 16.3
    n: 24 participants
  - about: Cohen's d of beta7
    ci:
      level: 0.95
      low: 0.65
      high: 1.0
  expected:
  - quantity: beta7, Ex*TMStheta*SFG
    value: 9.3
    tolerance: 7.0
  criterion: BAYES, TMS fit, Equation 10, with the two readings of fig3d-tms-expectation-slows-rt
    (Supplementary Table 5 gives 8.0, HDI 1.9 to 13.8, and 7.5, HDI 1.2 to 13.6). Reproduced when,
    under one reading, beta7 is positive with pMCMC < 0.05 and within tolerance (longer arm of the
    HDI); partially reproduced when only sign and pMCMC hold. Cohen's d is reported, not decisive; the
    R CODE computes it as half of beta7 over its between-participant SD.
- id: tms-no-direct-accuracy-effect
  statement: TMS has no direct effect on the accuracy of Nogo inhibition (coefficient 0.042, p = 0.7).
  source: Results, SFG TMS at theta frequency, paragraph 3
  quote: the TMS stimulation had no direct effect on the accuracy (β 11a TMS SFG mean = 0.042, HDI =
    [–0.25 0.34], p MCMC = 0.7)
  statistics:
  - test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.7
    ci:
      level: 0.95
      low: -0.25
      high: 0.34
    n: 24 participants
  criterion: A claim of absence, judged on the paper's test. BAYES, TMS fit with Equations 11 to 13. No
    coefficient of Equation 13 is called beta 11a. Beta 11 of Equation 12 is TMStheta*sfg, so its
    counterpart beta a5 is taken as the paper's test; the words "TMS SFG" point to beta a4, which is
    shown as a variant with beta a2 and beta a3. Reproduced when beta a5 has pMCMC of 0.05 or more.
    Supplementary Table 5 gives -0.1 for beta a5 and 0.2 for beta a4, neither of them 0.042.
- id: tms-theta-sfg-improves-nogo
  statement: The part of expectation added by theta TMS over the SFG raises the accuracy of the
    following Nogo stimulus (0.27), as expectation itself does (0.44).
  source: Results, SFG TMS at theta frequency, paragraph 3
  quote: the impact of expectation given by TMS theta*SFG stimulation increase the accuracy of
    following Nogo stimuli (β a7 Ex*TMS theta*SFG mean = 0.27, HDI = [0.05 0.49], p MCMC = 0.002; β 1a
    Ex ... mean = 0.44 HDI = [0.19 0.68], p MCMC < 0.001)
  statistics:
  - about: Ex*TMStheta*SFG on Nogo accuracy
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.002
    ci:
      level: 0.95
      low: 0.05
      high: 0.49
    n: 24 participants
  - about: Ex on Nogo accuracy
    test: Bayesian hypothesis test using pMCMC, two-sided
    p: 0.001
    p_relation: "<"
    ci:
      level: 0.95
      low: 0.19
      high: 0.68
    n: 24 participants
  expected:
  - quantity: effect of Ex*TMStheta*SFG on Nogo accuracy (logit)
    value: 0.27
    tolerance: 0.22
  - quantity: effect of Ex on Nogo accuracy (logit)
    value: 0.44
    tolerance: 0.25
  criterion: BAYES, TMS fit with Equations 11 to 13. Equation 13 has no such coefficients; the Methods
    (after Equation 9) and BEHAVIOR_TMS_models_.R take the product of beta a1 with the beta of the
    regressor, so the values are beta a1 * beta7 and beta a1 * beta1. Sign so that positive means more
    accurate; model_M3_DDM_log.txt models the error and its sign is turned. That file also updates Q
    with the current trial, a variant; Equation 4 is followed. Reproduced when both products are
    positive with pMCMC < 0.05 and within tolerance (longer arm of the HDI); partially reproduced when
    sign and pMCMC hold for the first product but another part fails.
# Experiment 3, EEG after TMS
- id: fig4a-theta-tms-over-sham
  statement: After theta TMS over the SFG and before the first Go stimulus, frontal theta power is
    higher than after sham.
  source: Results, TMS stimulation in the SFG increases endogenous theta oscillation; Figure 4A
    (p-value and windows printed in the panel)
  quote: Rhythmic theta stimulation over the SFG significantly enhanced theta activity compared to sham
    stimulation (Fig. 4A )
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.04
    corrected: cluster-based permutation
  criterion: EEG-POST, the TMStheta regressor of the SFG sessions, CLUSTER. Reproduced when a positive
    cluster with corrected p < 0.05 overlaps 4 to 7 Hz and 0.3 to 0.6 s after the last pulse (the
    window printed in Figure 4). Readings E2 and E3 are each run.
- id: fig4a-source-right-lateral-pfc
  statement: The theta increase after theta TMS over the left SFG has its source in the right, that is
    contralateral, lateral prefrontal cortex.
  source: Results, TMS stimulation in the SFG increases endogenous theta oscillation; Figure 4A, right
    panel
  quote: Source analysis indicated the involvement of the right lateral prefrontal cortex
  criterion: EEG-POST and SOURCE, the TMStheta regressor of the SFG sessions, power over 4 to 7 Hz and
    0.3 to 0.6 s (Figure 4). Reproduced when a positive source cluster with corrected p < 0.05 lies in
    the right lateral prefrontal cortex, under one reading of S2. The regions of all significant
    clusters are listed.
  depends_on:
  - fig4a-theta-tms-over-sham
- id: fig4b-theta-over-arrhythmic-trend
  statement: Against arrhythmic TMS over the SFG, theta TMS shows the same tendency to higher theta
    power, but it does not survive cluster correction.
  source: Results, TMS stimulation in the SFG increases endogenous theta oscillation; Figure 4B
    (p-value printed in the panel)
  quote: We found the same tendency compared to arrhythmic stimulation, but the effect did not survive
    cluster correction (Fig. 4B )
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.14
    corrected: cluster-based permutation
  criterion: EEG-POST, TMStheta against TMSno-theta in the SFG sessions, CLUSTER. Reproduced when a
    positive cluster of bins with uncorrected p < 0.05 overlaps 4 to 7 Hz and 0.3 to 0.6 s and no
    positive cluster there has corrected p < 0.05. Partially reproduced when neither is present, as
    the correction then has nothing to remove. Not reproduced when a corrected cluster is there. The
    cluster is judged on the chart of the ten frontal electrodes (E2 reading a), which Figure 4B
    shows; the other readings are variants.
- id: fig4c-theta-sfg-over-ifj
  statement: Theta power after theta TMS is higher when the SFG is stimulated than when the IFJ is.
  source: Results, TMS stimulation in the SFG increases endogenous theta oscillation; Figure 4C
    (p-value printed in the panel)
  quote: We also observed higher theta activity than theta stimulation over the IFJ (Fig. 4C )
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.001
    p_relation: "<"
    corrected: cluster-based permutation
  criterion: EEG-POST, the TMStheta regressor of the SFG sessions against that of the IFJ sessions,
    paired within participant, CLUSTER. Reproduced when a positive cluster with corrected p < 0.05
    overlaps 4 to 7 Hz and 0.3 to 0.6 s. Readings E2 and E3 are each run.
- id: fig4-conjunction-near-fmri-site
  statement: The source regions common to theta over sham in the SFG and theta over the SFG against the
    IFJ lie in right frontal cortex, where the expectation regressor had modulated BOLD and opposite to
    the stimulated site.
  source: Results, TMS stimulation in the SFG increases endogenous theta oscillation; Figure 4, gray
    rectangle
  quote: a shared modulation was identified in a cortical region where we had observed modulation in the
    fMRI experiment, representing the contralateral stimulation area
  criterion: SOURCE for the contrasts of fig4a-theta-tms-over-sham and fig4c-theta-sfg-over-ifj; the
    conjunction is the set of vertices significant (corrected p < 0.05) and positive in both, as the
    Results and the panel have it (the legend names A and B, but B has no significant sources).
    Reproduced when the conjunction overlaps both the right SFG cluster of
    fig2e-expectation-sfg-parietal and the right Brainnetome area A9/46d, the two outlines of Figure
    4; partially reproduced when it overlaps one. For Figure 4C the legend calls the source left and
    the Results and the drawn surface right; the Results are followed.
  depends_on:
  - fig4a-theta-tms-over-sham
  - fig4c-theta-sfg-over-ifj
  - fig2e-expectation-sfg-parietal
# Experiment 3, EEG during the task
- id: fig5a-expectation-theta
  statement: Under sham, frontal theta power after the Go stimulus increases with conflict expectation.
  source: Results, The conflict expectation modulates the amplitude and the phase-amplitude coupling;
    Figure 5A (p-value and windows printed in the panel)
  quote: During the sham conditions, a post-stimulus modulation in theta oscillations related to
    conflict expectation was observed at the frontal electrodes in response to the Go stimulus (see
    Fig. 5A )
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.001
    p_relation: "<"
    corrected: cluster-based permutation
  criterion: EEG-GO, the Expectancy regressor in the SFG and IFJ sessions, CLUSTER. Reproduced when a
    positive cluster with corrected p < 0.05 overlaps 4 to 6 Hz and 0.3 to 0.55 s after the Go (the
    window printed in Figure 5A). Readings E2, E3 and E5 are each run.
  depends_on:
  - fig3d-tms-expectation-slows-rt
- id: fig5a-source-right-lateral-pfc
  statement: The theta modulation by expectation after the Go stimulus has its source in the right
    lateral prefrontal region.
  source: Results, The conflict expectation modulates the amplitude and the phase-amplitude coupling;
    Figure 5A, right panel
  quote: Source analysis revealed that this modulation was localized in the right lateral prefrontal
    region
  criterion: EEG-GO and SOURCE, the Expectancy regressor, power over 4 to 6 Hz and 0.3 to 0.55 s (Figure
    5A). Reproduced when a positive source cluster with corrected p < 0.05 lies in the right lateral
    prefrontal cortex, under one reading of S2. The regions of all significant clusters are listed,
    the left hemisphere included.
  depends_on:
  - fig5a-expectation-theta
- id: fig5b-expectation-pac
  statement: Conflict expectation goes with stronger phase-amplitude coupling between delta/theta phase
    and alpha/beta amplitude after the Go stimulus, over right central electrodes.
  source: Results, The conflict expectation modulates the amplitude and the phase-amplitude coupling;
    Figure 5B (p-value, window and bands printed in the panel)
  quote: the expectative of conflict correlated with an increased PAC between delta/theta and alpha/beta
    oscillations (Fig. 5B ). This modulation was placed over the right central electrodes
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.04
    corrected: cluster-based permutation
  criterion: Envelope-to-signal correlation per trial in the second after the Go (Figure 5B), then the
    model of EEG-GO with this value in place of power, the Expectancy regressor of the SFG and IFJ
    sessions, CLUSTER over phase frequency by amplitude frequency. The axes of Figure 5B run from about
    2.5 to 8 Hz for phase and 7 to 35 Hz for amplitude. The Methods do not describe the measure, and
    LAN has no function of that name. Its usual meaning, the Pearson correlation of the low-frequency
    signal with the amplitude envelope of the high-frequency one, is taken as what the name says.
    Open, the filters; readings (a) the 5-cycle Morlet wavelets used for power, (b) band-pass
    filters with the Hilbert transform, as LAN has them. Open, the electrodes of the chart; readings
    (a) the right central electrodes the text names (C2, C4, C6 and FC2, FCz), read from the map of
    Figure 5B, (b) every electrode, with clusters over electrodes too. Readings E5 as well. Reproduced
    when a positive cluster with corrected p < 0.05 overlaps 3 to 5 Hz phase and 8 to 12 Hz amplitude
    (the bands printed in Figure 5B) at right central electrodes; partially reproduced when it does so
    elsewhere on the scalp only.
  depends_on:
  - fig3d-tms-expectation-slows-rt
- id: fig5c-theta-tms-expectation-power
  statement: Theta TMS over the SFG adds to the modulation of frontolateral theta and alpha power by
    expectation (positive interaction of expectation and theta stimulation).
  source: Results, TMS stimulation modulates theta oscillations in lateral prefrontal regions, Figure
    5C (p-value and windows printed in the panel)
  quote: we found a positive modulation in frontolateral electrodes for both theta and alpha
    oscillations generated by TMS over SFG (Fig. 5C )
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.001
    p_relation: "<"
    corrected: cluster-based permutation
  criterion: EEG-GO, the Expectancy*TMStheta regressor of the SFG sessions, CLUSTER. Alpha is 8 to 12
    Hz at 0.25 to 0.45 s (Figure 5C). For theta the panel prints no window; 4 to 7 Hz (Figure 4) at any
    time after the Go is used. Reproduced when positive clusters with corrected p < 0.05 cover both
    bands after the Go; partially reproduced when they cover one. Readings E2 and E3 are each run.
  depends_on:
  - fig3d-tms-expectation-slows-rt
- id: fig5d-theta-tms-expectation-sfg-over-ifj
  statement: The interaction of expectation and theta stimulation in theta and alpha power is larger
    for TMS over the SFG than over the IFJ.
  source: Results, TMS stimulation modulates theta oscillations in lateral prefrontal regions, Figure
    5D (p-value and windows printed in the panel)
  quote: Contrasting the preceding interaction between the SFG and IFJ TMS, a similar modulation was
    detected involving theta and alpha oscillations (Fig. 5D )
  statistics:
  - test: Wilcoxon test with cluster-based permutation, two-sided
    p: 0.001
    p_relation: "<"
    corrected: cluster-based permutation
  criterion: As fig5c-theta-tms-expectation-power, for the Expectancy*TMStheta regressor of the SFG
    sessions against that of the IFJ sessions, paired within participant, with the same bands, windows
    and decision.
  depends_on:
  - fig3d-tms-expectation-slows-rt
- id: fig5cd-alpha-right-frontolateral-source
  statement: The alpha part of this modulation has its sources mainly in right frontolateral cortex with
    premotor and motor areas, and in the parietal region.
  source: Results, TMS stimulation modulates theta oscillations in lateral prefrontal regions, Figure
    5C and 5D, right panels
  quote: Scalp topographies and source analysis of this modulation reveal the prominent participation of
    alpha modulation in the right frontolateral region involving premotor and motor areas and the
    parietal region
  criterion: EEG-GO and SOURCE, power over 8 to 12 Hz and 0.25 to 0.45 s (Figure 5C and 5D), for both
    contrasts. Areas by the Brainnetome atlas, the one the paper uses, right precentral gyrus and area
    6 parcels for premotor and motor, right parietal parcels for parietal. Reproduced when, in both
    contrasts, positive source clusters with corrected p < 0.05 include both areas; partially
    reproduced when one contrast or one area does.
  depends_on:
  - fig5c-theta-tms-expectation-power
  - fig5d-theta-tms-expectation-sfg-over-ifj
- id: tms-no-pac-modulation
  statement: TMS does not change the relation between phase-amplitude coupling and conflict
    expectation.
  source: Results, TMS stimulation modulates theta oscillations in lateral prefrontal regions, last
    sentence
  quote: No modulation was found to TMS in the correlation between PAC modulation and conflict
    expectations
  criterion: A claim of absence, judged on the paper's test, CLUSTER on the coupling measure of
    fig5b-expectation-pac. The paper does not say which regressors or contrasts were tried. Those of
    the EEG-GO model that the sentence can mean are Expectancy*TMS and Expectancy*TMStheta in the SFG
    sessions, in the IFJ sessions, and SFG against IFJ. Reproduced when none has a cluster with
    corrected p < 0.05; not reproduced when any does. The filters and electrodes are those under which
    fig5b-expectation-pac is judged.
  depends_on:
  - fig5b-expectation-pac
E
python tools/claims_check.py claims/martinez-molina-2024.yaml paper/10.1038-s41467-024-54244-8.txt; echo; python tools/claims_check.py claims/martinez-molina-2024.yaml paper/10.1038-s41467-024-54244-8.txt $TMPDIR/s1.txt
grep -n "—\|[Rr]ather" claims/martinez-molina-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/martinez-molina-2024.yaml'
s=open(p).read()
a="final\n    trials (RT mean differences –14.3 ms"
assert s.count(a)==1
s=s.replace(a,"final\n    trials (RT ... mean differences –14.3 ms")
open(p,'w').write(s)
E
python tools/claims_check.py claims/martinez-molina-2024.yaml paper/10.1038-s41467-024-54244-8.txt; echo; python tools/claims_check.py claims/martinez-molina-2024.yaml paper/10.1038-s41467-024-54244-8.txt $TMPDIR/s1.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/martinez-molina-2024.yaml'));c=d['claims'];ids={x['id'] for x in c}
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],sum(x.get('data')=='elsewhere' for x in c))
print([y for x in c for y in x.get('depends_on',[]) if y not in ids], len(ids))
E
awk 'length>102' claims/martinez-molina-2024.yaml; grep -nE "—|[Rr]ather" claims/martinez-molina-2024.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/martinez-molina-2024.yaml` with 39 claims, and it is ready for the second reader. All 39 have a quote and a criterion, 30 have statistics, and 20 have expected values. Nine are `data: elsewhere` (Zenodo 10.5281/zenodo.13919426): the Go-Nogo behaviour samples and the behaviour of the MSIT replication sample.

**Checker:** every quote passes. Against the main text alone, the checker flags five fMRI cluster p-values as "not found, confirm by reading". They come from Supplementary Table 4, and with the supplement's text added there are 0 problems.

**Text read**
- **Paper:** version of record from PubMed Central (PMC11564697), including the Methods.
- **Supplement:** Figures 1–6, Tables 1–5 and the Reporting Summary. The authors' reply in the peer review file has a broken font, so I decoded and searched it but did not read it in full.
- **Figures 2–5:** viewed on the publisher's site, because the EEG cluster p-values and windows are printed only in the panels.
- **Code:** the paper's R/JAGS repository (commit `64662a1`) and the LAN toolbox (commit `a714cda`). I did not open the behavioural tables or the dataset's files.

**Details left open, with readings named in the file**
- **Reaction times:**
  - error trials in the MSIT: the code's filter, or correct trials only
  - which 22 of the 24 TMS participants entered the tests
  - sham only, or all conditions, for early against late trials
  - how "accuracy" of early and late trials is defined
- **Models:**
  - whether the MSIT beta is halved, as the plotting code does
  - how the learning rate is carried over
  - which TMS fit the printed betas come from
  - what "β11a" refers to
- **fMRI:** smoothing and filter, event duration, haemodynamic response, and which learning rate gives Q. The outlier rule uses FSL defaults. The paper gives no location tolerance, so I set 8 mm from its cluster size.
- **EEG:**
  - clusters formed on the frontal average or over all electrodes
  - the statistic summed in each cluster
  - how the two sessions are pooled
  - filters and electrodes for the phase-amplitude coupling
  - what counts as "right lateral prefrontal"

**Inconsistencies in the paper, noted in the file**
- Supplementary Table 3 does not support M3(Q) having the lowest LOOIC; M3(seq) is lower.
- The MSIT code for M3(seq) puts Q in the boundary where the sequence expectation should be.
- The TMS betas in the text differ from Supplementary Table 5.
- The legends of Figures 2E and 4 disagree with their panels or the Results.
- In the Go-Nogo accuracy code, every commission error falls in the "early" set.

**Missing from the paper**
- There is no fMRI design file and no EEG, coupling or source-analysis script in either repository.
- There is no script for the Experiment 1 accuracy model.
- There is no table for the fMRI replication, and no stated location for its images beyond ds005571.
- The Source Data file and the article PDF were not supplied.

## End of run

41 turns, 10 minutes, $3.69 at API prices, result: success.
