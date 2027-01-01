# reteig-2022 · claims · run 52880699916

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "^#+ |[Rr]eader",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
13:- The **reader** reads the paper and writes the claims file: every finding,
14:  and how each is to be tested, taken from the paper. A second reader checks
15:  it against the paper. Readers never see the dataset's data.
19:  lacks it takes from the paper, citing the passage, and it asks a reader
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
32:`author`, `author-answers` when a reader answered a question on the claims
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
85:     reader check the statement against the paper without opening it. For a
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
175:A second reader, in a separate run, checks the claims file against the paper:
186:### 6. Answer questions
188:A reader is asked only when the author or a verifier believes the claims file
192:takes it from the paper. The reader, who has not seen the data, checks each
194:Where it is, the reader amends the claim, and the question's `answer` says
196:the claim stands. The reader marks each question answered in
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -80; wc paper/*.txt; cat schemas/claims.schema.json; head -c 1500 paper/*.txt; ls; ls dandi openneuro candidates papers 2>/dev/null | head -50; grep -rl "ds001810" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
head -330 paper/*.txt | fold -s -w 4000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -n +331 paper/*.txt; cat papers/datasets/reteig-2022.yaml papers/match/openneuro-ds001810.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/334b5da4-5d20-4233-9692-0d293d737164/tool-results/b4tc0zpkj.txt"
}
```

```
1	DOI: 10.1371/journal.pone.0262718
2	Version: as served by PubMed Central
3	Source: PubMed Central (PMC8794161, JATS)
4	Stored: 2026-12-28
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Effects of tDCS on the attentional blink revisited: A statistical evaluation of a replication attempt
8	
9	The attentional blink (AB) phenomenon reveals a bottleneck of human information processing: the second of two targets is often missed when they are presented in rapid succession among distractors. In our previous work, we showed that the size of the AB can be changed by applying transcranial direct current stimulation (tDCS) over the left dorsolateral prefrontal cortex (lDLPFC) (London & Slagter, Journal of Cognitive Neuroscience , 33 , 756–68, 2021). Although AB size at the group level remained unchanged, the effects of anodal and cathodal tDCS were negatively correlated: if a given individual’s AB size decreased from baseline during anodal tDCS, their AB size would increase during cathodal tDCS, and vice versa. Here, we attempted to replicate this finding. We found no group effects of tDCS, as in the original study, but we no longer found a significant negative correlation. We present a series of statistical measures of replication success, all of which confirm that both studies are not in agreement. First, the correlation here is significantly smaller than a conservative estimate of the original correlation. Second, the difference between the correlations is greater than expected due to sampling error, and our data are more consistent with a zero-effect than with the original estimate. Finally, the overall effect when combining both studies is small and not significant. Our findings thus indicate that the effects of lDPLFC-tDCS on the AB are less substantial than observed in our initial study. Although this should be quite a common scenario, null findings can be difficult to interpret and are still under-represent
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cd $TMPDIR && mkdir -p code && cd code && curl -sSL -m 60 "https://api.osf.io/v2/nodes/y6hsf/files/osfstorage/?format=json" | head -c 3000; echo; curl -sSL -m 60 https://zenodo.org/api/records/4782446 | head -c 4000; echo; git ls-remote https://github.com/lcreteig/sNIBS-AB-study.git 2>&1 | head -3
```

Result: the fetched text is not kept.

**Agent**

The analysis code is on Zenodo and GitHub. I'll fetch it and list its contents only, so that any bundled data files stay unopened.

**Agent calls Bash**

```bash
cd $TMPDIR/code && git clone -q https://github.com/lcreteig/AB-tDCS.git 2>&1 | tail -2; cd AB-tDCS && git log --oneline | head -20; git tag; git rev-parse v1.0.0; git ls-files | grep -v '^renv/' | xargs -d '\n' ls -la | awk '{print $5,$9,$10,$11}' | head -150
```

```
0afabfb Adapt paper to match published version
de099aa Add DOI for repo
657b019 Re-build site for preprint
3a2e662 Add path so render command runs when copy/pasted
52520d7 Merge branch 'binder-rebase'
ec91d11 Add missing deps (rmdformats, ggbeeswarm, ggm)
84202e3 Add latex, data, and additional scripts
8afa42d Add binder
4137b2b Update README with reproducibility info
bbda94e Update bibliography
3bfe18a Update preprint yaml (fix missing author note)
c652662 Update paper, incorporate feedback from co-authors
47fb2c4 Update references to London & Slagter
0eb2d0b Update site after rerunning code
203c1d4 Small tweaks to all code; rerun; adapt environment
90a18a1 Add reproducible environment for the paper
f70579c Publish initial site version
a07c024 Minor wording edits
cc50695 Synch changelog dates with OpenNeuro
776ff21 Fix bug causing NAs in data frame
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; for f in *.docx; do echo "=== $f"; python3 -I - "$f" <<'E'
import sys,zipfile,re
from xml.etree import ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r=E.fromstring(zipfile.ZipFile(sys.argv[1]).read('word/document.xml'))
def t(e): return ''.join(x.text or '' for x in e.iter(W+'t'))
for b in r.find(W+'body'):
    if b.tag==W+'tbl':
        for row in b.iter(W+'tr'): print(' | '.join(t(c) for c in row.iter(W+'tc')))
    else: print(t(b))
E
done; ls /usr/bin/pdftotext && pdftotext -layout *.pdf -
```

```
Exit code 2
=== 10.1371-journal.pone.0262718.supp-pone.0262718.s002.docx
Intensity rating1 | Confidence rating2
 | none | a little | moderate | strong | very strong | n/a | unlikely | possibly | likely | very likely
anodal session |  |  |  |  |  |  |  |  | 
burning | 23 | 11 | 8 | 4 | 0 | 23 | 0 | 2 | 7 | 14
dizziness | 43 | 3 | 0 | 0 | 0 | 43 | 1 | 2 | 0 | 0
fatigue | 22 | 9 | 12 | 2 | 1 | 24 | 13 | 8 | 1 | 0
headache | 32 | 9 | 3 | 1 | 1 | 34 | 1 | 10 | 1 | 0
itching | 18 | 17 | 7 | 4 | 0 | 18 | 1 | 4 | 8 | 15
nauseau | 43 | 2 | 1 | 0 | 0 | 43 | 1 | 1 | 1 | 0
pain | 41 | 3 | 2 | 0 | 0 | 40 | 1 | 0 | 4 | 1
tingling | 11 | 21 | 9 | 5 | 0 | 11 | 0 | 4 | 12 | 19
cathodal session |  |  |  |  |  |  |  |  | 
burning | 26 | 9 | 5 | 2 | 1 | 25 | 0 | 1 | 7 | 10
dizziness | 40 | 2 | 0 | 1 | 0 | 39 | 0 | 2 | 1 | 1
fatigue | 15 | 13 | 6 | 8 | 1 | 18 | 12 | 9 | 4 | 0
headache | 30 | 7 | 4 | 2 | 0 | 31 | 0 | 8 | 2 | 2
itching | 18 | 14 | 9 | 2 | 0 | 18 | 0 | 0 | 15 | 10
nauseau | 41 | 2 | 0 | 0 | 0 | 40 | 0 | 2 | 0 | 1
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AB-tDCS && git ls-files | grep -vE '^(renv|EEG|docs)/' ; cat README.md EEG/README EEG/task-attentionalblink_events.json EEG/CHANGES; cat src/func/*.R src/lib/*.R 2>/dev/null | head -400
```

```
.Rprofile
.binder/apt.txt
.binder/postBuild
.binder/runtime.txt
.gitignore
AB-tDCS.Rproj
LICENSE
README.md
paper/AB-tDCS.bib
paper/AB-tDCS_appendix.Rmd
paper/AB-tDCS_paper.Rmd
paper/README.md
paper/figures/figure_1_procedure.png
paper/figures/figure_2_task.png
paper/r-references.bib
renv.lock
site/README.md
site/_site.yml
site/build_site.R
site/footer.html
[... 529 more lines not kept]
```

**Agent calls Bash**

````bash
cd $TMPDIR/code/AB-tDCS && f=$(git ls-files | grep -E 'paper\.Rmd$'); echo $f; git diff --stat v1.0.0 HEAD | tail -5; grep -vE '^\s*$' $f | awk '/^```\{r/{p=1} p{print} /^```$/{p=0}' | head -700; echo =====INLINE; grep -oE '`r [^`]+`' $f
````

````
paper/AB-tDCS_paper.Rmd
 docs/site_libs/navigation-1.1/codefolding.js       |    17 +-
 paper/AB-tDCS.bib                                  |     6 +
 paper/AB-tDCS_appendix.Rmd                         |    19 +-
 paper/AB-tDCS_paper.Rmd                            |    43 +-
 49 files changed, 13399 insertions(+), 2313 deletions(-)
```{r setup, results='hide', message=FALSE, warning=FALSE}
#Setup
library(knitr) # rmarkdown output
library(papaja) # APA formatted manuscripts
library(here) # (relative) file paths
library(ggm) # partial correlations
library(psychometric) # confidence intervals for (partial) correlations
library(pwr) # power analysis
library(TOSTER) # equivalence tests
library(predictionInterval) # prediction intervals
library(metafor) # meta-analysis
library(afex) # analysis of factorial experiments (repeated measures anova)
library(tidyverse)  # importing, transforming, and visualizing data frames
library(cowplot) # themes and placement of graphs (installed from github)
[... 458 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/AB-tDCS && git rev-parse HEAD; git diff v1.0.0 HEAD -- paper/AB-tDCS_paper.Rmd src | grep '^[+-]' | cut -c1-600; cat src/README.md; sed -n 1,400p task/mainTask.sce; git log --format='%h %ad' -3; git log --format='%h %ad %s' -- docs/AB-tDCS_paper_files | head; python3 -c "import scipy,numpy;print(scipy.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/AB-tDCS && echo $PWD; grep -vE '^\s*$' src/AB-tDCS_replication-analyses.Rmd | cut -c1-900 | head -420; echo ======GROUP; grep -vE '^\s*$' src/AB-tDCS_group.Rmd | cut -c1-600 | sed -n 1,400p | grep -nE 'aov|filter|exclu|sphericity|type|afex|bayes|T1' | head -60
```

````
/tmp/claude-1001/code/AB-tDCS
---
title: AB-tDCS
subtitle: Replication analyses
author: Leon Reteig
date: "`r format(Sys.time(), '%d %B, %Y')`"
output: 
  rmdformats::html_clean:
    highlight: pygments
    gallery: true
    includes:
      in_header: header.html # prevent overlap with navbar
  github_document:
    toc: true
    toc_depth: 3
---
# Setup environment
```{r setup}
# Load packages
library(tidyverse)  # importing, transforming, and visualizing data frames
[... 249 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/code/AB-tDCS && awk '/begin_pcl/{p=1} p' task/mainTask.sce; cat src/README.md | head -60; cat task/README.md | head -60; cat src/func/load_data.Rmd | head -90; git log --format='%h %ad %s' -4 -- docs/AB-tDCS_paper_files; pwd
```

```
begin_pcl;

# Experiment parameters
int nBlocks = 2; #estimate that 4 blocks of around 50 trials can be done in 20 minutes; 1 extra block for fast subjects
int nTrials = 6;

# Stimulus properties
rgb_color defColor = rgb_color(128,128,128);
rgb_color T1color = rgb_color(255,0,0);
rgb_color T2color = rgb_color(0,255,0);
int T1posMin = 5;
int T1posMax = 5;

# Experiment conditions
array<int> lags[3] = {3,3,8}; # all desired lag positions for T2.
#If you add the same lag more than once, there will be proportionally more of these trials (e.g. {3,3,8} means 2 times as many lag 3 trials as lag 8 trials).
#Note that the array size indicator x ("lags[x]") must always match the number of elements (so in the above example x should be 3)!

array <int> allTrials[nTrials];
loop int i = 1 until i > lags.count() begin # for each lag
[... 326 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/AB-tDCS/docs/AB-tDCS_paper_files/figure-html/fig-rep-estimate-1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/AB-tDCS/docs/AB-tDCS_paper_files/figure-html/fig-corr-1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import numpy as np
from scipy import stats, integrate, special, optimize
def ci(r,n,l=.95):
    z=np.arctanh(r);h=stats.norm.ppf((1+l)/2)/np.sqrt(n-3);return np.tanh([z-h,z+h]).round(4)
def pw(r,n):  # pwr.r.test two-sided
    ttt=stats.t.ppf(.975,n-2);rc=np.sqrt(ttt**2/(ttt**2+n-2));zr=np.arctanh(r)+r/(2*(n-1));zrc=np.arctanh(rc)
    return stats.norm.cdf((zr-zrc)*np.sqrt(n-3))+stats.norm.cdf((-zr-zrc)*np.sqrt(n-3))
for n in(33,34):
  s=optimize.brentq(lambda r:pw(r,n)-.33,.01,.9);print('sesoi',n,s)
  for n2 in(39,40):
    for r in(.015,.02,.025):
      z=(np.arctanh(r)+np.arctanh(s))*np.sqrt(n2-3);print(n2,r,'p',1-stats.norm.cdf(z),ci(r,n2,.9))
for r in (.015,.02,.021,.025): t=r*np.sqrt(37/(1-r*r));print(r,2*stats.t.sf(abs(t),37))
def PI(r,n,m):
    l,u=ci(r,n);l2,u2=ci(r,m);return r-np.sqrt((r-l)**2+(u2-r)**2),r+np.sqrt((u-r)**2+(r-l2)**2)
print('PI',PI(-.45,33,39),PI(-.45,34,40)); print(ci(-.45,33),ci(-.45,34),ci(.02,39),ci(.02,40))
for a,b in((33,39),(34,40)):
    z=(np.arctanh(-.45)*(a-3)+np.arctanh(.02)*(b-3))/(a+b-6);se=1/np.sqrt(a+b-6)
    print('meta',np.tanh([z,z-1.96*se,z+1.96*se]),2*stats.norm.sf(abs(z/se)))
print('pooled',ci(-.18,73),ci(-.18,74))
# exact reduced likelihood of r given rho
def lik(rho,n,r): return (1-rho**2)**((n-1)/2)*(1-rho*r)**(-(n-1.5))*special.hyp2f1(.5,.5,n-.5,(1+rho*r)/2)
for no,nr in((33,39),(34,40)):
  num=integrate.quad(lambda p:lik(p,no,-.45)*lik(p,nr,.02),-1,1)[0]/integrate.quad(lambda p:lik(p,no,-.45),-1,1)[0]
  print('BF0r',lik(0,nr,.02)/num)
for e in [(5.84,1,38),(7.25,1.77,67.17),(2.77,1.77,67.17),(432.11,1,38),(29.23,1,38),(6.64,1.89,71.87),(11.24,1,38),(9.94,1.92,73.08),(5.55,1,38)]: print(e,stats.f.sf(*e))
E
python3 $TMPDIR/c.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy 2>&1 | tail -2; $TMPDIR/v/bin/python $TMPDIR/c.py; sed -n '/Function to calculate change/,/^}/p' $TMPDIR/code/AB-tDCS/src/func/behavioral_analysis.R | head -5; grep -n -B2 -A12 'AE\b\|n_distinct\|filter' $TMPDIR/code/AB-tDCS/paper/AB-tDCS_appendix.Rmd | head -90
```

**Agent calls Bash**

```bash
ls claims | wc -l; grep -l 'data: with_inputs' claims/*.yaml | head -3; head -90 claims/alagapan-2016.yaml; grep -n -i 'tolerance' claims/a*.yaml | grep -iE '#|reason|because|interval' | head -12
```

Result: not kept, because it reads the paper's text.

```
739
claims/adams-2017.yaml
claims/agarwal-2018.yaml
claims/alasfour-2024.yaml
# Claims for Alagapan, Schmidt, Lefebvre, Hadar, Shin & Frohlich (2016), PLoS Biology,
# "Modulation of Cortical Oscillations by Low-Frequency Direct Cortical Stimulation Is
# State-Dependent", doi:10.1371/journal.pbio.1002424. Dataset ZENODO:45811.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC4811434, open access JATS), in
# paper/10.1371-journal.pbio.1002424.txt: main text, Materials and Methods, Tables 1 and 2, figure
# legends and the legends of S1 to S5 Fig (the whole supplement). That file drops the displayed
# equations, so they were read in the JATS at Europe PMC. No PDF was supplied. Figures 1, 2 and 4
# and S1, S3, S4 and S5 Fig were viewed as images from the publisher's site. Values read off a
# figure are marked as such and are approximate.
#
# Code read. None. The paper links no analysis or model code ("custom scripts written in Matlab").
# It links only the Zenodo record, of which the title and description alone were read, not the file.
#
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/AB-tDCS && grep -nE 'very comparable|SD = |M = |sd\(' paper/AB-tDCS_paper.Rmd | cut -c1-900; grep -n 'very comparable' docs/AB-tDCS_paper.html | cut -c1-1500; mkdir -p $TMPDIR/osf; curl -sSL -m 60 -o $TMPDIR/osf/j.R -w '%{http_code} %{size_download}\n' https://osf.io/v7nux/download; grep -n -A45 'repBfR0' $TMPDIR/osf/j.R | head -90; grep -vE '^\s*$' src/AB-tDCS_anodal-vs-cathodal.Rmd | grep -nE 'cor|post' | cut -c1-300 | head -40; cat $TMPDIR/osf/j.R | head -c 300
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/AB-tDCS/docs/AB-tDCS_paper_files/figure-html/fig-group-1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/code/AB-tDCS/docs/AB-tDCS_paper_files/figure-html/fig-corr-pooled-1.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,196p $TMPDIR/osf/j.R | grep -vE '^\s*$'; md5sum $TMPDIR/osf/j.R
```

```
###############################################################################
### Compute Bayes factors for Pearson's correlation coefficient
### 
### Last revised: 06-01-2015
### Author: Josine Verhagen, [removed: an e-mail address]
### www.alexander-ly.com
# See Ly, A., Verhagen, A. J. & Wagenmakers, E.-J. (2014). 
# 	Harold Jeffreys's Default Bayes Factor Hypothesis Tests: 
# 		Explanation, Extension, and Application in Psychology. 
# 	Manuscript submitted for publication.
#
# 
###############################################################################
require("hypergeo")
# 0. Prior specification
priorRho <- function(rho, alpha=1) {
	priorDensity <- 2^(1-2*alpha)*(1-rho^2)^(alpha-1)
	logNormalisationConstant <- -lbeta(alpha, alpha)
	result <- exp(logNormalisationConstant)*priorDensity
	return(result)
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/reteig-2022.yaml <<'E'
# Claims for Reteig, Newman, Ridderinkhof & Slagter (2022), PLoS ONE, "Effects of tDCS on the
# attentional blink revisited: A statistical evaluation of a replication attempt",
# doi:10.1371/journal.pone.0262718. Dataset OPENNEURO:ds001810.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC8794161, JATS flattened to text), in
# paper/10.1371-journal.pone.0262718.txt: main text, Methods, Tables 1 to 3 and all legends. Of the
# supplement, S1 Table and S2 Table were read in full; S1 Fig was supplied as a PDF and only its
# legend was read (S1 Table holds its numbers). No PDF of the article was supplied, so Figures 3 to 6
# were viewed as the images that the paper's own R Markdown source renders (docs/AB-tDCS_paper_files
# in the code repository, committed as "Adapt paper to match published version").
#
# Code read. github.com/lcreteig/AB-tDCS at commit 0afabfbe0e078c357c4538c9b9f8dc3780ad12d0 (Zenodo
# 10.5281/zenodo.4782446 is its earlier tag v1.0.0). It holds the R Markdown source of the paper
# (paper/AB-tDCS_paper.Rmd), the analysis functions (src/func/behavioral_analysis.R), notebooks with
# further analyses (src/*.Rmd), the task program (task/mainTask.sce) and the EEG preprocessing code.
# The replication Bayes factor function was read at osf.io/v7nux, the address the source gives.
# The repository also holds metadata and event files of one example participant of the dataset. They
# were listed, not opened. The dataset's README and its key to the event codes were read as its
# description. No behavioural data were opened.
#
# Data the paper used.
#   Study 2, the paper's own experiment. 48 participants took part and 8 were excluded after session
#     one (6 with T1 accuracy below 63%, 1 headache, 1 dropped out). The final sample is 40 (29
#     female, mean age 20.94, SD 2.45, range 18 to 28; S2 Table prints the SD as 4.25). Two sessions
#     about a week apart, one with anodal and one with cathodal tDCS over F3 (1 mA, 20 min). 18 had
#     anodal first and 22 cathodal first. Each session has three blocks of about 20 min, baseline
#     (called pre in the code), tDCS and post. Each trial has T1 at position 5 of 15 letters, T2 at
#     lag 3 or lag 8 (twice as many lag 3 trials), and two typed answers. Measured variables are T1
#     correct and T2 correct per trial. EEG was recorded in all blocks and not analysed in the paper.
#     The code excludes S03, S14, S25, S29, S31, S38, S43 and S46 (load_data.Rmd).
#   Study 1, London & Slagter (2021), 34 participants, lags 2, 4 and 10. Its accuracies per
#     participant are on OSF, doi:10.17605/OSF.IO/Y6HSF (AB-tDCS_study1.txt), with the behavioural
#     files of study 2. They are not part of the dataset.
#   The archive describes the dataset as the EEG of study 2, with event codes that give each trial's
#     lag and whether T1 and T2 were answered correctly. It says one block (sub-07, cathodal post)
#     could not be converted and is there as a source file only.
#
# Methods fixed by the paper, cited in the criteria as M1 to M6.
# M1 Accuracy. Per participant, stimulation, block and lag, T1 accuracy is the share of trials with T1
#    correct, and T2|T1 accuracy the share of T1-correct trials with T2 correct (Methods, Group-level
#    analysis). The code uses every trial written to the log, with no other trial rejection
#    (load_data_study2). A line is written once both answers are given, and an answer is correct
#    only when it matches the target it was asked for, so swapped answers count as wrong
#    (mainTask.sce).
# M2 ANOVA. Repeated measures ANOVA with within factors Lag (3, 8), Block (baseline, tDCS, post) and
#    Stimulation (anodal, cathodal) and between factor Session order, Greenhouse-Geisser corrected
#    degrees of freedom and p, generalized eta squared (Methods, Group-level analysis). The code
#    calls aov_car of the afex package with its defaults, which are type III sums of squares and
#    sum-to-zero contrasts. Threshold p < .05.
# M3 Change scores. AB magnitude is T2|T1 accuracy at lag 8 minus lag 3. A change score is AB
#    magnitude in the tDCS (or post) block minus the baseline block of the same session (Methods,
#    Individual differences analysis).
# M4 Partial correlation. Pearson correlation of the anodal with the cathodal change scores over
#    participants, partialling out Session order (Methods, Individual differences analysis), coded as
#    one two-valued covariate. p from t with n - 3 degrees of freedom, two-sided (pcor and pcor.test
#    of ggm, in pcorr_anodal_cathodal). The 95% CI is Fisher z with standard error 1/sqrt(m - 3),
#    where m is the number of participants minus one (CIr of psychometric, n_study2_pc in the code).
# M5 Sample sizes of the follow-up tests. The text gives 34 and 40. The code enters 33 and 39, "one
#    less due to additional variable in partial correlation". The text does not state this, so the
#    code settles it. 34 and 40 are shown as a variant.
# M6 Pooled lag 3. In study 1, T2|T1 at "lag 3" is the mean of lags 2 and 4, and lag 10 is the long lag
#    (Methods, Pooling the data; create_lag3_study1).
#
# Tolerances. A correlation has the half-width of its printed 95% confidence interval, as the protocol
# asks. These are wide, so the attempt also says whether each correlation rounds to the printed
# value. Means have 10% and not the printed SD, which is the spread among participants and not the
# uncertainty of the mean. Other reasons are given in the claim.
#
# Claims of absence are judged on the paper's test alone. Reproduced when it gives p >= .05, not
# reproduced when it gives p < .05.
#
# Points where the paper disagrees with itself.
#  - The T2|T1 accuracy "at lag 3" compared between studies is printed as 0.64 for study 2, while
#    Table 1 gives 0.40 to 0.49 at lag 3. The mean over both lags in Table 1 is about 0.64. See
#    pooled-lag3-comparable.
#  - The text says lag 8 performance declined somewhat from the first to the second session. In Table 1
#    it declines in the cathodal-first group, and in the anodal-first group only at baseline. See
#    t2-learning-across-sessions.
#
# Left out. The sample sizes needed for given power or precision (84 and 134, Discussion) are
# calculations with no data. The differences listed in S2 Table are methods.
schema_version: 2
paper: doi:10.1371/journal.pone.0262718
claims:
- id: trial-counts
  statement: Participants completed on average 130 short lag trials (SD 17, range 78 to 163) and 65 long
    lag trials (SD 9, range 39 to 87) per 20-minute block.
  source: Methods, Task, last paragraph; S2 Table
  quote: On average, participants completed 130 short lag trials ( SD = 17; range = 78–163) and 65 long
    lag trials ( SD = 9; range = 39–87) per 20-minute block.
  expected:
  - quantity: mean number of lag 3 trials per block
    value: 130
    tolerance: 13
    unit: trials
  - quantity: mean number of lag 8 trials per block
    value: 65
    tolerance: 6.5
    unit: trials
  criterion: Trials with both answers given are counted per participant, stimulation and block for each
    lag (M1), and the mean, SD, minimum and maximum are taken over all 240 blocks of the 40
    participants, as the code does (chunk "trial counts" of AB-tDCS_paper.Rmd). Reproduced when both
    means are within tolerance. The SDs and ranges are reported next to the printed ones and not
    judged.
- id: table1-t2-accuracy
  statement: Mean T2|T1 accuracy in the twelve combinations of block, stimulation and lag, given apart
    for the two session orders, lies between 0.40 and 0.49 at lag 3 and between 0.78 and 0.86 at lag 8.
  source: Table 1
  inferred: Numbers from Table 1; no sentence states them.
  expected:
  - quantity: anodal first, anodal session, baseline, lag 3
    value: 0.395
    tolerance: 0.0395
  - quantity: anodal first, cathodal session, baseline, lag 3
    value: 0.486
    tolerance: 0.0486
  - quantity: cathodal first, anodal session, baseline, lag 3
    value: 0.469
    tolerance: 0.0469
  - quantity: cathodal first, cathodal session, baseline, lag 3
    value: 0.423
    tolerance: 0.0423
  - quantity: anodal first, anodal session, baseline, lag 8
    value: 0.826
    tolerance: 0.0826
  - quantity: anodal first, cathodal session, baseline, lag 8
    value: 0.819
    tolerance: 0.0819
  - quantity: cathodal first, anodal session, baseline, lag 8
    value: 0.854
    tolerance: 0.0854
  - quantity: cathodal first, cathodal session, baseline, lag 8
    value: 0.855
    tolerance: 0.0855
  - quantity: anodal first, anodal session, tDCS, lag 3
    value: 0.415
    tolerance: 0.0415
  - quantity: anodal first, cathodal session, tDCS, lag 3
    value: 0.450
    tolerance: 0.045
  - quantity: cathodal first, anodal session, tDCS, lag 3
    value: 0.460
    tolerance: 0.046
  - quantity: cathodal first, cathodal session, tDCS, lag 3
    value: 0.444
    tolerance: 0.0444
  - quantity: anodal first, anodal session, tDCS, lag 8
    value: 0.787
    tolerance: 0.0787
  - quantity: anodal first, cathodal session, tDCS, lag 8
    value: 0.819
    tolerance: 0.0819
  - quantity: cathodal first, anodal session, tDCS, lag 8
    value: 0.830
    tolerance: 0.083
  - quantity: cathodal first, cathodal session, tDCS, lag 8
    value: 0.849
    tolerance: 0.0849
  - quantity: anodal first, anodal session, post, lag 3
    value: 0.437
    tolerance: 0.0437
  - quantity: anodal first, cathodal session, post, lag 3
    value: 0.451
    tolerance: 0.0451
  - quantity: cathodal first, anodal session, post, lag 3
    value: 0.453
    tolerance: 0.0453
  - quantity: cathodal first, cathodal session, post, lag 3
    value: 0.447
    tolerance: 0.0447
  - quantity: anodal first, anodal session, post, lag 8
    value: 0.783
    tolerance: 0.0783
  - quantity: anodal first, cathodal session, post, lag 8
    value: 0.825
    tolerance: 0.0825
  - quantity: cathodal first, anodal session, post, lag 8
    value: 0.840
    tolerance: 0.084
  - quantity: cathodal first, cathodal session, post, lag 8
    value: 0.846
    tolerance: 0.0846
  criterion: T2|T1 accuracy per participant and cell (M1), averaged over the participants of each session
    order (18 anodal first, 22 cathodal first), as Table 1 and the function T2_desc of the paper's
    source do. Reproduced when all 24 means are within tolerance, partially reproduced when more than
    half are. The SDs are reported next to the printed ones (sample SD, function sd) and not judged.
- id: t2-lag-effect
  statement: There is a clear attentional blink. T2|T1 accuracy is higher at lag 8 than at lag 3.
  source: Results, Group-level analysis, paragraph 1; Table 2; Figure 3
  quote: There was a clear attentional blink effect on average (main effect of Lag, F [1,38] = 432.11, p
    <.001), as T2|T1 accuracy for lag 8 was higher than lag 3.
  statistics:
  - about: main effect of Lag on T2|T1 accuracy
    test: repeated measures ANOVA
    statistic: F(1, 38) = 432.11
    p: 0.001
    p_relation: "<"
    n: 40 participants
  criterion: The ANOVA of M2 on T2|T1 accuracy (M1). Reproduced when the main effect of Lag has p < .05
    and mean accuracy is higher at lag 8. F and generalized eta squared (.634 in Table 2) are
    reported. The Figure 3 legend adds that lag 8 accuracy is on par with T1 accuracy. The paper
    gives no test of that, so both means are reported and not judged.
- id: t2-no-group-tdcs-effect
  statement: tDCS has no significant effect on the attentional blink at the group level. The interaction
    of Block, Stimulation and Lag on T2|T1 accuracy is not significant.
  source: Results, Group-level analysis, paragraph 2; Table 2; Figure 3
  quote: As in the original study [ 20 ], this interaction was not significant ( F [1.77,67.17] = 2.77, p
    = .076).
  statistics:
  - about: Block x Stimulation x Lag on T2|T1 accuracy
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.77, 67.17) = 2.77
    p: 0.076
    n: 40 participants
  criterion: A claim of absence, judged on the term the paper names, "Effects of tDCS at the group-level
    should manifest as a three-way interaction between Block, Stimulation, and Lag", in the ANOVA of
    M2 on T2|T1 accuracy (M1). Reproduced when its Greenhouse-Geisser corrected p is .05 or more, not
    reproduced when it is below. F and generalized eta squared (.001 in Table 2) are reported.
- id: t2-four-way-interaction
  statement: The higher-order interaction of Session order, Block, Stimulation and Lag on T2|T1 accuracy
    is significant.
  source: Results, Group-level analysis, paragraph 2; Table 2
  quote: However, the higher-order interaction with Session order did reach significance ( F [1.77,67.17]
    = 7.25, p = .002).
  statistics:
  - about: Session order x Block x Stimulation x Lag on T2|T1 accuracy
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.77, 67.17) = 7.25
    p: 0.002
    n: 40 participants
  criterion: The ANOVA of M2 on T2|T1 accuracy (M1). Reproduced when this term has a Greenhouse-Geisser
    corrected p < .05.
- id: t2-learning-across-sessions
  statement: From the first to the second session the attentional blink became smaller, as lag 3
    performance improved while lag 8 performance declined somewhat (interaction of Session order,
    Stimulation and Lag).
  source: Results, Group-level analysis, paragraph 2; Tables 1 and 2
  quote: From the first to the second session, lag 3 performance improved, while lag 8 performance
    declined somewhat (leading to a smaller attentional blink).
  statistics:
  - about: Session order x Stimulation x Lag on T2|T1 accuracy
    test: repeated measures ANOVA
    statistic: F(1, 38) = 5.84
    p: 0.021
    n: 40 participants
  criterion: The ANOVA of M2 on T2|T1 accuracy (M1), and the change of mean accuracy from session one to
    session two at each lag. Which blocks the described change is taken over is open. The readings
    are (a) the mean of the three blocks, as the interaction named has no Block factor, and (b) the
    baseline block alone, which the same paragraph singles out. Means are taken over all 40
    participants. Reproduced when the interaction has p < .05 and, under one reading, accuracy rises
    at lag 3 and falls at lag 8. Partially reproduced when the interaction has p < .05 and AB
    magnitude (M3) falls under one reading, but lag 8 accuracy does not. By the means of Table 1, lag
    8 accuracy falls under (b) and not under (a).
- id: t2-learning-stronger-anodal-first
  statement: The change from the first to the second session was stronger in participants who received
    anodal tDCS first than in the cathodal-first group, and the largest difference between the anodal
    and cathodal session was already there in the baseline block.
  source: Results, Group-level analysis, paragraph 2; Table 1
  quote: This change was stronger in participants that received anodal tDCS in the first session, and less
    pronounced in the cathodal-first group. ... the largest difference between the anodal and cathodal
    session occurred in the baseline block already
  criterion: The paper gives no test beyond the interactions of Table 2, so this is judged on the means
    of T2|T1 accuracy (M1), as in Table 1. The paper does not fix two details. The measure of the
    change can be (a) the AB magnitude (M3), as the sentence before ends with "a smaller attentional
    blink", or (b) T2|T1 accuracy at lag 3. The blocks can be (i) the mean of the three blocks or (ii)
    the baseline block. Reproduced when, under one combination, the change from session one to session
    two (smaller blink, or higher lag 3 accuracy) is larger in the anodal-first group, and, with the
    same measure, the largest absolute difference between the anodal and cathodal session over the
    three blocks and two groups is in the baseline block. Partially reproduced when one of the two
    parts holds. Every combination is shown.
- id: t2-session-order-by-stimulation
  statement: T2|T1 accuracy shows a significant interaction of Session order and Stimulation, and no
    significant main effect of Session order, Block or Stimulation.
  source: Table 2
  inferred: Read from the rows of Table 2; no sentence of the text states these terms.
  statistics:
  - about: Session order x Stimulation
    test: repeated measures ANOVA
    statistic: F(1, 38) = 5.55
    p: 0.024
    n: 40 participants
  - about: main effect of Session order
    test: repeated measures ANOVA
    statistic: F(1, 38) = 0.33
    p: 0.568
    n: 40 participants
  - about: main effect of Block
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.91, 72.71) = 1.13
    p: 0.328
    n: 40 participants
  - about: main effect of Stimulation
    test: repeated measures ANOVA
    statistic: F(1, 38) = 2.47
    p: 0.125
    n: 40 participants
  criterion: The ANOVA of M2 on T2|T1 accuracy (M1). Reproduced when the interaction has p < .05 and each
    of the three main effects has p >= .05. Partially reproduced when the interaction has p < .05 and
    one or more main effects do too. Not reproduced otherwise.
- id: t1-mean-accuracy
  statement: Participants identified T1 correctly in 82% of trials on average.
  source: Results, Group-level analysis, paragraph 3; Figure 3
  quote: On average, participants correctly identified T1 in 82% of trials ( Fig 3 )
  expected:
    quantity: mean T1 accuracy
    value: 82
    tolerance: 8.2
    unit: "%"
  criterion: The unweighted mean of T1 accuracy (M1) over all participants, stimulations, blocks and lags,
    as the code takes it (mean_T1 in AB-tDCS_paper.Rmd). Reproduced when it is within tolerance.
- id: t1-lag-effect
  statement: T1 accuracy is slightly lower at lag 3 than at lag 8.
  source: Results, Group-level analysis, paragraph 3; Table 3
  quote: T1 accuracy was also slightly lower for lag 3 than lag 8 (main effect of Lag, F [1,38] = 29.23, p
    <.001).
  statistics:
  - about: main effect of Lag on T1 accuracy
    test: repeated measures ANOVA
    statistic: F(1, 38) = 29.23
    p: 0.001
    p_relation: "<"
    n: 40 participants
  criterion: The ANOVA of M2 on T1 accuracy (M1). Reproduced when the main effect of Lag has p < .05 and
    mean T1 accuracy is lower at lag 3. The size of the difference is reported, as "slightly" has no
    number in the paper.
- id: t1-block-effect
  statement: T1 accuracy decreases within a session.
  source: Results, Group-level analysis, paragraph 3; Table 3
  quote: There was a main effect of Block, reflecting that T1 accuracy decreased within a session ( F
    [1.89,71.87] = 6.64, p = .003).
  statistics:
  - about: main effect of Block on T1 accuracy
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.89, 71.87) = 6.64
    p: 0.003
    n: 40 participants
  criterion: The ANOVA of M2 on T1 accuracy (M1). The paper does not say between which blocks accuracy
    fell. The readings are (a) it falls at each step, baseline above tDCS above post, and (b) it is
    lower in the post block than at baseline. Reproduced when the main effect of Block has a
    Greenhouse-Geisser corrected p < .05 and the block means follow one of the readings.
- id: t1-decrease-across-sessions
  statement: T1 accuracy also decreases from the first to the second session.
  source: Results, Group-level analysis, paragraph 3; Table 3
  quote: "Finally, T1 performance also decreased across the sessions (interaction between Session order and
    Stimulation: F [1,38] = 11.24, p = .002)."
  statistics:
  - about: Session order x Stimulation on T1 accuracy
    test: repeated measures ANOVA
    statistic: F(1, 38) = 11.24
    p: 0.002
    n: 40 participants
  criterion: The ANOVA of M2 on T1 accuracy (M1). Reproduced when the interaction has p < .05 and mean T1
    accuracy, over blocks, lags and the 40 participants, is lower in the second session than in the
    first.
- id: t1-no-group-tdcs-effect
  statement: tDCS has no significant effect on T1 accuracy at the group level.
  source: Results, Group-level analysis, last paragraph; Table 3; Figure 3
  quote: In sum, we conclude that there is no significant effect of tDCS on the attentional blink or T1
    accuracy at the group level
  statistics:
  - about: Block x Stimulation on T1 accuracy
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.92, 73.08) = 0.24
    p: 0.777
    n: 40 participants
  - about: Block x Stimulation x Lag on T1 accuracy
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.86, 70.75) = 0.31
    p: 0.718
    n: 40 participants
  criterion: A claim of absence, judged on the ANOVA of M2 on T1 accuracy (M1). The term is open, as the
    paper names the three-way interaction of Block, Stimulation and Lag as the sign of a group effect
    of tDCS, but does so for the attentional blink. For T1 accuracy itself an effect of tDCS could
    also show as Block x Stimulation. Both terms of Table 3 are therefore required. Reproduced when
    both have a Greenhouse-Geisser corrected p >= .05, not reproduced when either is below. The main
    effect of Stimulation (F = 0.00, p = .996 in Table 3) is reported and not judged, as it includes
    the baseline block, before any stimulation.
- id: t1-order-block-stimulation
  statement: T1 accuracy shows a significant interaction of Session order, Block and Stimulation.
  source: Table 3
  inferred: Read from a row of Table 3; the text does not mention this term.
  statistics:
  - about: Session order x Block x Stimulation on T1 accuracy
    test: repeated measures ANOVA, Greenhouse-Geisser corrected
    statistic: F(1.92, 73.08) = 9.94
    p: 0.001
    p_relation: "<"
    n: 40 participants
  criterion: The ANOVA of M2 on T1 accuracy (M1). Reproduced when this term has a Greenhouse-Geisser
    corrected p < .05.
- id: fig4-no-correlation-tdcs
  statement: The effects of anodal and cathodal tDCS on AB magnitude (tDCS minus baseline) are not
    significantly correlated across participants, and the correlation is not negative as it was in the
    original study.
  source: Results, Individual differences, paragraph 2; Figure 4, left panel
  quote: However, here the resulting correlation did not go in the same direction ( r (37) = .02,
    95%CI[-0.30, 0.33]), and was not significant ( p = .899).
  expected:
    quantity: partial correlation of anodal and cathodal change scores, tDCS minus baseline
    value: 0.02
    tolerance: 0.32
  statistics:
  - about: partial correlation, tDCS minus baseline
    test: partial correlation adjusting for Session order
    statistic: r(37) = .02
    p: 0.899
    ci:
      level: 0.95
      low: -0.3
      high: 0.33
    n: 40 participants
  criterion: A claim of absence, judged on the paper's test, the partial correlation of M4 on the change
    scores of M3 for the tDCS block. Reproduced when p >= .05, not reproduced when p < .05. The
    correlation, its sign and its 95% CI are reported. A small negative value with p >= .05 does not
    overturn the claim, and is noted, since the printed r is close to 0. The tolerance is the
    half-width of the printed interval.
- id: fig4-no-correlation-post
  statement: The change scores for the block after tDCS (post minus baseline) are not significantly
    correlated between the anodal and cathodal sessions either (r = .08, p = .616).
  source: Figure 4, right panel
  quote: The effects of anodal and cathodal tDCS are not correlated in the present study. ... The partial
    correlation coefficients (attempting to adjust for Session order) and p-values are printed in the
    upper left.
  expected:
    quantity: partial correlation of anodal and cathodal change scores, post minus baseline
    value: 0.08
    tolerance: 0.32
  criterion: A claim of absence, judged on the partial correlation of M4 on the change scores of M3 for
    the post block. Reproduced when p >= .05, not reproduced when p < .05. The numbers r(37) = .08 and
    p = .616 are printed only inside the figure, and were read from the image in the code repository.
    They are not in the text, so p is not listed under statistics. The figure gives no interval. The
    tolerance is the half-width of the 95% CI that M4 gives for the same sample size at r near 0.
- id: no-signal-inconsistent
  statement: The new result is "no signal, inconsistent". Its 95% confidence interval includes 0 and
    excludes the original correlation of -.45.
  source: Results, Individual differences, paragraph 2
  quote: we obtained no signal (the 95% confidence interval includes 0, and therefore the correlation is
    not significant), and our result is inconsistent (the 95% confidence interval excludes the point
    estimate of the original correlation [ 20 ])
  statistics:
  - about: partial correlation, tDCS minus baseline
    test: 95% confidence interval of the partial correlation
    ci:
      level: 0.95
      low: -0.3
      high: 0.33
    n: 40 participants
  depends_on:
  - fig4-no-correlation-tdcs
  criterion: The 95% CI of M4 around the correlation of fig4-no-correlation-tdcs. Reproduced when it
    includes 0 and excludes -.45, the original estimate as printed in the paper. Partially reproduced
    when only one of the two holds.
- id: study1-negative-correlation
  statement: In the original study the change scores (tDCS minus baseline) in the anodal and cathodal
    sessions were negatively correlated.
  source: Results, Individual differences, paragraph 1; Figure 6, first row
  quote: a negative correlation between AB magnitude change scores (comparing the tDCS and baseline
    blocks) in the anodal and cathodal sessions ( r (31) = -.45, 95%CI[-0.68, -0.12], p = .009)
  data: elsewhere
  where: OSF doi:10.17605/OSF.IO/Y6HSF, AB-tDCS_study1.txt (data of London & Slagter 2021)
  expected:
    quantity: partial correlation of anodal and cathodal change scores in study 1
    value: -0.45
    tolerance: 0.28
  statistics:
  - about: partial correlation in study 1, tDCS minus baseline
    test: partial correlation adjusting for Session order
    statistic: r(31) = -.45
    p: 0.009
    ci:
      level: 0.95
      low: -0.68
      high: -0.12
    n: 34 participants
  criterion: The paper's code recomputes this from the study 1 data with the methods of M3 and M4. The
    short lag is lag 2 and the long lag is lag 10, following the Discussion ("the difference in T2|T1
    accuracy between the shortest and longest lag") and calc_ABmag, on the trials without a prime
    (format_study2). Reproduced when r is within tolerance and negative with p < .05. The tolerance is
    the half-width of the printed interval.
- id: equivalence-inferiority
  statement: The correlation is statistically inferior. It is significantly less negative than -.27, the
    correlation the original study had 33% power to detect.
  source: Results, Is the correlation in study 2 significantly small?, paragraph 2; Figure 6, third row
  quote: An inferiority test shows that the correlation here is significantly less negative than − r 33% (
    p = .038) ( Fig 6 ), although only by a small margin.
  expected:
    quantity: correlation the original study had 33% power to detect (r33%)
    value: 0.27
    tolerance: 0.027
  statistics:
  - about: correlation in study 2 against -r33%
    test: one-sided equivalence (inferiority) test
    p: 0.038
    n: 40 participants
  depends_on:
  - fig4-no-correlation-tdcs
  criterion: r33% is the correlation with 33% power in a two-sided test at alpha .05 for the original
    sample (Methods, Equivalence tests; pwr.r.test in the code). The inferiority test compares Fisher
    z of the observed correlation with that of -r33%, standard error 1/sqrt(n - 3), one-sided at alpha
    .05 (TOSTr of TOSTER, its p for the lower bound). The sample sizes are 33 and 39 (M5), with 34 and
    40 as a variant. Reproduced when r33% is within tolerance and p < .05, which is the same as the
    90% CI excluding -r33%. Figure 6 prints that interval as -.25 to .29. The only thing taken from
    study 1 is its sample size, which the paper prints, so the test runs on the dataset.
- id: prediction-interval
  statement: The new correlation falls outside the 95% prediction interval (-0.82 to -0.05) around the
    original correlation, so the two studies are inconsistent.
  source: Results, Is the correlation in this study (study 2) different from the previous study (study 1)?,
    paragraph 2; Figure 6, fourth row
  quote: The 95% PI[-0.82, -0.05] around the original correlation ( r = -.45) is very wide, so almost any
    negative correlation would fall within it. However, it does not include the replication result ( r
    = .02)
  data: with_inputs
  expected:
  - quantity: lower bound of the 95% prediction interval
    value: -0.82
    tolerance: 0.082
  - quantity: upper bound of the 95% prediction interval
    value: -0.05
    tolerance: 0.01
  depends_on:
  - fig4-no-correlation-tdcs
  - study1-negative-correlation
  criterion: The prediction interval for a correlation of the paper's reference 38, as pi.r of the
    predictionInterval package computes it from the original r and the two sample sizes, 33 and 39 in
    the code (M5), with 34 and 40 as a variant. With r1 the original correlation, l1 and u1 its 95%
    CI, and l2 and u2 the 95% CI around the same r1 at the size of the new study (Fisher z), the bounds
    are r1 - sqrt((r1 - l1)^2 + (u2 - r1)^2) and r1 + sqrt((u1 - r1)^2 + (r1 - l2)^2). Reproduced when
    both bounds are within tolerance and the correlation of fig4-no-correlation-tdcs is outside the
    interval. Partially reproduced when only the second holds. The original r comes from the study 1
    data on OSF (doi:10.17605/OSF.IO/Y6HSF) or, failing that, from the paper as -.45. The tolerance of
    the upper bound is 0.01 and not 10%, since rounding the original r to -.45 alone moves that bound
    by almost 0.01.
- id: replication-bayes-factor
  statement: The data are 9.66 times more likely if the correlation is absent than if it is as in the
    original study, which is moderate to strong evidence that the effect did not replicate.
  source: Results, Is the correlation in this study (study 2) different from the previous study (study 1)?,
    last paragraph
  quote: This replication Bayes factor expresses that the data are BF 0 r = 9.66 times more likely under H
    0 than under H r .
  data: with_inputs
  expected:
    quantity: replication Bayes factor BF0r
    value: 9.66
    tolerance: 0.966
  depends_on:
  - fig4-no-correlation-tdcs
  - study1-negative-correlation
  criterion: The replication Bayes factor for correlations of the paper's reference 40, with the posterior
    of the correlation in study 1 as the prior under Hr (Methods, Replication bayes factor). The text
    does not give the prior behind that posterior. The code settles it, as repBfR0 (osf.io/v7nux) uses
    its default, uniform from -1 to 1, and evaluates prior over posterior density at 0 with sample
    sizes 33 and 39 (M5). 34 and 40 are shown as a variant. The original r comes from the study 1 data
    on OSF (doi:10.17605/OSF.IO/Y6HSF) or, failing that, from the paper as -.45. Reproduced when BF0r is
    within tolerance. Partially reproduced when it is outside but above 3, the lower limit of
    "moderate evidence" in the paper's scheme.
- id: meta-analysis
  statement: The meta-analytic correlation over both studies is small and not significant (r = -0.20).
  source: Results, Is the effect significant when combining study 1 and 2?, paragraph 2; Figure 6, fifth row
  quote: The meta-analytic estimate of the correlation is r = -0.20, 95%CI[-0.42, 0.04], p = .094 ( Fig 6
    ).
  data: with_inputs
  expected:
    quantity: meta-analytic correlation
    value: -0.20
    tolerance: 0.23
  statistics:
  - about: overall correlation in studies 1 and 2
    test: fixed-effects meta-analysis
    p: 0.094
    ci:
      level: 0.95
      low: -0.42
      high: 0.04
    n: 34 and 40 participants
  depends_on:
  - fig4-no-correlation-tdcs
  - study1-negative-correlation
  criterion: A fixed-effects meta-analysis of the two partial correlations, weighted by sample size
    (Methods, Meta-analysis). The code settles the scale and the sizes, Fisher z with variance 1/(n -
    3) and n of 33 and 39 (rma of metafor, measure ZCOR, method FE; M5), and transforms the estimate
    back to r. 34 and 40 are shown as a variant. The original r comes from the study 1 data on OSF
    (doi:10.17605/OSF.IO/Y6HSF) or, failing that, from the paper as -.45. A claim of absence.
    Reproduced when the two-sided p is .05 or more, not reproduced when it is below. The estimate and
    its CI are reported. The tolerance is the half-width of the printed interval.
- id: pooled-correlation
  statement: When the participants of both studies are pooled (n = 74), the partial correlation is -.18,
    much smaller than in the first study and not significant.
  source: Results, Is the effect significant when combining study 1 and 2?, last paragraph; Figure 5;
    Figure 6, last row
  quote: The partial correlation based on the pooled data is r (71) = -.18. Thus, the correlation across a
    combination of both samples is a lot smaller than in the first study [ 20 ], and slightly smaller
    still than the meta-analytic estimate
  data: with_inputs
  expected:
    quantity: partial correlation over the pooled participants
    value: -0.18
    tolerance: 0.23
  criterion: Study 1 is given a "lag 3" condition (M6), change scores are computed per participant in both
    studies (M3), and the partial correlation of M4 for the tDCS block is taken over the 74
    participants, with Session order as the only covariate and no term for study, as the code does.
    The Figure 6 legend says it is not significant because the 95% CI overlaps with zero. The paper
    gives no p on purpose (Methods, Pooling the data). The figure prints the interval as -.39 to .06,
    and the code computes it with n = 73. Reproduced when the 95% CI includes 0, not reproduced when it
    excludes 0. Whether r is smaller in size than the original -.45 and than the meta-analytic
    estimate is reported. The tolerance is the half-width of the interval in the figure. The study 1
    data are on OSF (doi:10.17605/OSF.IO/Y6HSF).
- id: pooled-lag3-comparable
  statement: With lags 2 and 4 of the original study averaged into a lag 3 condition, T2|T1 accuracy at lag
    3 is very comparable in the two studies (0.65 and 0.64).
  source: Results, Is the effect significant when combining study 1 and 2?, paragraph 3
  quote: "The resulting T2|T1 accuracies at lag 3 are very comparable across the two studies (study 1: M =
    0.65, SD = 0.26; study 2: M = 0.64, SD = 0.24)."
  data: with_inputs
  expected:
  - quantity: mean T2|T1 accuracy, study 1
    value: 0.65
    tolerance: 0.065
  - quantity: mean T2|T1 accuracy, study 2
    value: 0.64
    tolerance: 0.064
  criterion: Means and SDs of T2|T1 accuracy over participants, stimulations and blocks (M1), with the lag
    3 condition of M6 in study 1. The text says lag 3, but the value for study 2 does not fit its own
    Table 1, where lag 3 is 0.40 to 0.49. The numbers are typed into the paper's source, with no code
    that computes them. The readings are (a) lag 3 alone, as written, and (b) both lags together (lag 3
    with lag 8, and in study 1 the made lag 3 with lag 10), which fits Table 1. Reproduced when both
    means are within tolerance under one reading. If only (b) matches, the notes say that the numbers
    are not lag 3 accuracy, and report how far apart the studies are at lag 3 alone. The study 1 data
    are on OSF (doi:10.17605/OSF.IO/Y6HSF).
- id: fig5-larger-spread-study1
  statement: The original sample appears to have a larger spread of AB magnitude change scores than the
    present one.
  source: Discussion, paragraph on the difference in lags; Figure 5
  quote: Indeed, from Fig 5 it seems that the previous sample [ 20 ] had a larger spread, at least in the
    change scores for AB magnitude.
  data: with_inputs
  criterion: The change scores plotted in Figure 5, tDCS minus baseline (M3), with the lag 3 condition of
    M6 in study 1. The paper judges the spread by eye and gives no measure. The readings are (a) the
    standard deviation and (b) the range over participants. Reproduced when, under one reading, the
    spread is larger in study 1 for both the anodal and the cathodal session. Partially reproduced
    when it is larger for one session only. No test is made, as the paper makes none. The study 1 data
    are on OSF (doi:10.17605/OSF.IO/Y6HSF).
- id: overall-not-replicated
  statement: All the replication analyses agree that the present study did not successfully replicate the
    original one.
  source: Results, last paragraph; Figure 6
  quote: In sum, all the analyses we conducted seem to support the same conclusion ... that the current
    study is not a successful replication of the previous [ 20 ]
  data: with_inputs
  depends_on:
  - fig4-no-correlation-tdcs
  - equivalence-inferiority
  - prediction-interval
  - replication-bayes-factor
  - meta-analysis
  - pooled-correlation
  criterion: Judged on the decisions of the claims it depends on, not on their exact numbers. They are (1)
    the correlation in study 2 has p >= .05, (2) the inferiority test has p < .05, (3) the correlation
    is outside the prediction interval, (4) BF0r is above 1, in favour of the null, (5) the
    meta-analysis has p >= .05, and (6) the 95% CI of the pooled correlation includes 0. Reproduced
    when all six hold, partially reproduced when (1) and at least three others hold, not reproduced
    otherwise.
- id: s1-side-effects
  statement: Tingling was the most often reported side effect of tDCS in both the anodal and the cathodal
    session, and nausea, pain and dizziness were reported in few sessions.
  source: S1 Table; S1 Fig
  inferred: Read from the counts of S1 Table; no sentence of the paper states it.
  data: elsewhere
  where: OSF doi:10.17605/OSF.IO/Y6HSF, tDCS_AE.csv
  expected:
  - quantity: anodal sessions with tingling of any intensity (of 46)
    value: 35
    tolerance: 3.5
    unit: sessions
  - quantity: cathodal sessions with tingling of any intensity (of 43)
    value: 38
    tolerance: 3.8
    unit: sessions
  criterion: Per sensation and stimulation, the number of sessions with an intensity above none, over all
    89 sessions with a questionnaire, including those of excluded participants (S1 Fig legend; the
    appendix source applies no exclusion). Reproduced when both counts are within tolerance, tingling
    has the highest count in both sessions, and nausea, pain and dizziness have the three lowest.
E
python tools/claims_check.py claims/reteig-2022.yaml paper/10.1371-journal.pone.0262718.txt; grep -nE '—|\brather\b' claims/reteig-2022.yaml; git status --short; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/reteig-2022.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
from collections import Counter;print(Counter(x.get('data','dataset') for x in c))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/reteig-2022.yaml` with 27 claims. The quote checker reports 0 problems.

**Text read**
- **Paper:** the version of record from PubMed Central (PMC8794161), including the Methods, Tables 1 to 3 and all legends.
- **Supplement:** S1 and S2 Tables in full. For S1 Fig I read only the legend, since S1 Table holds its numbers.
- **Figures:** no article PDF was supplied. I viewed Figures 3 to 6 as rendered in the authors' code repository.
- **Code:** `lcreteig/AB-tDCS` at commit `0afabfb`, plus the Bayes factor function on OSF that it links. The repository also holds one example participant's event and metadata files, which I listed but did not open.

**Counts**

| Item | Claims |
|---|---|
| With a quote | 23 |
| With an `inferred` note instead | 4 |
| With statistics | 15 |
| With expected values | 13 |
| With a criterion | 27 |

By data used, 18 claims need the dataset alone. Another 7 also need the original study's data (study 1, on OSF), and 2 rest only on OSF data.

**Details left open, with the readings named**
- **Change across sessions (T2|T1):** all three blocks or baseline only. For the claim that it was stronger in the anodal-first group, the measure is also open: blink size or lag 3 accuracy.
- **T1 decrease within a session:** a fall at every step, or only post below baseline.
- **"No tDCS effect" on T1:** the paper names no term, so both Block × Stimulation and the three-way interaction with Lag must be non-significant.
- **Study 2 "lag 3" mean of 0.64:** this conflicts with Table 1 (0.40 to 0.49). It fits the mean over both lags, so both readings are listed.
- **"Larger spread" in study 1:** standard deviation or range.

**Settled by the code, not the text**
- The follow-up tests use sample sizes 33 and 39, where the text says 34 and 40 (kept as a variant).
- The Bayes factor uses a uniform prior.
- The ANOVA uses type III sums of squares.

**Points for the second reader**
- **Lag 8 decline:** the text says lag 8 accuracy fell between sessions, but by Table 1 this holds at baseline and not over all blocks.
- **Numbers only in figure images:** the post-block correlation (r = .08, p = .616), the 90% interval and the pooled interval. They are in the criteria or expected values, not under statistics.
- **Wide tolerances:** the correlation tolerances follow the printed 95% intervals, as the protocol asks. The file therefore also asks whether each result rounds to the printed value.

Nothing a claim needed was missing from the paper.

## End of run

27 turns, 4 minutes, $2.00 at API prices, result: success.
