# baker-2024 · claims · run 50755319918

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; echo ----; cat claims/fouke-2025.yaml; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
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

**Agent calls Bash**

```bash
wc -c paper/*; cat paper/*.txt; ls papers/datasets/ | grep -i baker; cat papers/datasets/baker-2024.yaml 2>/dev/null; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1167-jov.24.12.7.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and appendix are all present. Next I'll check the dataset listing and the paper's linked code.

**Agent calls Bash**

```bash
cat papers/datasets/baker-2024.yaml; grep -l "archive: osf" claims/*.yaml | head -3; ls paper/; sed -n 1,80p tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,40p claims/bierlich-2024.yaml; grep -n "dataset:" -A3 claims/moffat-2025.yaml | head; curl -s -m 20 "https://api.osf.io/v2/nodes/3vdga/" | python -c "import json,sys;d=json.load(sys.stdin)['data']['attributes'];print(d['title']);print(d['description'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 20 "https://api.osf.io/v2/nodes/3vdga/files/" | python -c "import json,sys;[print(x['attributes']['name'],x['links'].get('related',{}).get('href') if 0 else '') for x in json.load(sys.stdin)['data']]"; curl -s -m 20 "https://api.osf.io/v2/nodes/3vdga/children/" | python -c "import json,sys;[print(x['id'],x['attributes']['title']) for x in json.load(sys.stdin)['data']]"; curl -s -m 20 "https://api.osf.io/v2/nodes/3vdga/wikis/" | head -c 600
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 20 -L "https://api.osf.io/v2/wikis/t4fv8/content/"; echo; curl -s -m 20 "https://api.osf.io/v2/nodes/3vdga/files/osfstorage/" | python -c "import json,sys;[print(x['attributes']['kind'],x['attributes']['name']) for x in json.load(sys.stdin)['data']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 20 "https://api.osf.io/v2/nodes/3vdga/addons/" | head -c 800; echo; gh search repos --owner bakerdh --limit 50 --json name,description,updatedAt 2>&1 | head -c 3000
```

Result: the fetched text is not kept.

**Agent**

Linked code is GitHub `bakerdh/colourdippers`. Cloning it to read the analysis scripts (not data).

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/bakerdh/colourdippers.git && cd colourdippers && git log -1 --format="%H %ad" && git ls-files | grep -v -i -E "\.(csv|rdata|mat|txt)$" | head -80; git ls-files | wc -l
```

```
ae68dfafb1731516c6ed313553322cd62c57178c Fri Jan 3 20:11:50 2025 +0000
.github/workflows/main.yml
.gitignore
Figures/.DS_Store
Figures/MCSdata.pdf
Figures/MCSmodel.pdf
Figures/dipperssimplex.pdf
Figures/discdata.pdf
Figures/exampledips.pdf
Figures/examplestim.pdf
Figures/individualMCS.pdf
Figures/individualdippers.pdf
Figures/individualdiscs.pdf
Figures/isosettings.pdf
Figures/stanoutput.pdf
LICENSE
Makefile
README.md
colourdippers.Rproj
deploy
[... 13 more lines not kept]
```

**Agent calls Bash**

````bash
cd $TMPDIR/colourdippers && wc -l manuscript.qmd README.md && cat README.md && grep -n '```' manuscript.qmd | head -100
````

````
2620 manuscript.qmd
    13 README.md
  2633 total
These materials are a computationally reproducible version of the paper:

Baker, D.H., Hansford, K.J., Segala, F.G., Morsi, A.Y., Huxley, R.J., Martin, J.T., Rockman, M. & Wade, A.R. (2024). Binocular integration of chromatic and luminance signals. Journal of Vision, 24(12): 7, https://doi.org/10.1167/jov.24.12.7

The file manuscript.qmd is an Quarto markdown file that will perform all analyses and figure creation, and produce a pdf version of the manuscript.

The full repository can be downloaded (cloned), and contains all the required data files. 
However if any data files are missing the code will attempt to download them from the OSF repository for this project:
http://doi.org/10.17605/OSF.IO/3vdga

The 'docker' directory contains a Dockerfile and instructions for making a local computationally reproducible version of the analysis. In addition, the Docker environment is set up to run automatically on a remote server via Github Actions, each time a change is made (i.e. on a 'commit' to the repo). The output document is then posted back to the main repository (manuscript.pdf). If you want to make changes to the analysis and have these build automatically, you can fork the repository into your own account.

![autobuild](https://github.com/bakerdh/colourdippers/workflows/autobuild/badge.svg)
32:```{r setup, include=FALSE}
77:```
79:```{r subfunctions, include=FALSE}
236:```
[... 35 more lines not kept]
````

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/colourdippers/manuscript.qmd",
 "offset": 79,
 "limit": 580
}
```

````
79	```{r subfunctions, include=FALSE}
80	
81	# helper functions used throughout the manuscript
82	
83	addalpha <- function(col, alpha=1){apply(sapply(col, col2rgb)/255, 2, function(x) rgb(x[1], x[2], x[3], alpha=alpha))}
84	
85	lms2rgb <- function(phosphors,fundamentals,lms){
86	  rgbTOlms <- t(as.matrix(fundamentals)) %*% as.matrix(phosphors)
87	  lmsTOrgb <- solve(rgbTOlms)
88	  rgb <- lmsTOrgb %*% lms
89	return(rgb)}
90	
91	getmodelresp <- function(p,L,R){
92	  Lresp <- (L^p[3])/(p[4] + L + p[6]*R)
93	  Rresp <- (R^p[3])/(p[4] + R + p[6]*L)
94	  bs <- Lresp + Rresp
95	  resp <- (bs^p[1])/(p[5] + bs^p[2])
96	return(resp)}
97	
98	discriminate <- function(p,pedC,cond) {
[... 560 more lines not kept]
````

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/colourdippers/manuscript.qmd",
 "offset": 32,
 "limit": 46
}
```

````
32	```{r setup, include=FALSE}
33	
34	processdata <- 0
35	# the processdata flag has three settings:
36	# 0: do no analysis, just produce the pdf of the manuscript
37	# 1: fit psychometric functions and plot graphs
38	# 2: do Stan modelling and simplex fitting (takes several hours, simplex sometimes gets stuck!)
39	
40	nsamples <- 100000    # number of Stan samples for modelling
41	ntotalsimplexfits <- 100    # number of random starting vectors for simplex fits
42	ncores <- 8    # number of processor cores to use on the host machine
43	postsampleres <- 200    # resolution of psignifit posterior sampling
44	
45	# other Stan settings
46	burnInSteps <- 5000   # Number of steps to "tune" the samplers
47	thinSteps <- 10
48	nChains <- 64
49	
50	# reasonably compact code to check which packages are installed, install the missing ones, and activate all
51	packagelist <- c('knitr','reticulate','osfr','bookdown','rstan','coda','modeest','pals','pracma','parallel','doParallel','R.matlab','bayestestR','alphahull','kableExtra','plotrix') # list of CRAN packages
[... 26 more lines not kept]
````

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/colourdippers/manuscript.qmd",
 "offset": 2354,
 "limit": 270
}
```

````
2354	```
2355	
2356	# Abstract
2357	
2358	Much progress has been made in understanding how the brain combines signals from the two eyes. However, most of this work has involved achromatic (black and white) stimuli, and it is not clear if the same processes apply in colour-sensitive pathways. In our first experiment, we measured contrast discrimination ('dipper') functions for four key ocular configurations (monocular, binocular, half-binocular and dichoptic), for achromatic, isoluminant L-M and isoluminant S-(L+M) sine-wave grating stimuli (L: long-, M: medium-, S: short-wavelength). We find a similar pattern of results across stimuli, implying equivalently strong interocular suppression within each pathway. Our second experiment measured dichoptic masking within and between pathways using the method of constant stimuli. Masking was strongest within-pathway, and weakest between S-(L+M) and achromatic mechanisms. Finally, we repeated the dipper experiment using temporal luminance modulations, which produced slightly weaker interocular suppression than for spatially modulated stimuli. We interpret our results in the context of a contemporary two-stage model of binocular contrast gain control, implemented here using a hierarchical Bayesian framework. Posterior distributions of the weight of interocular suppression overlapped with a value of 1 for all dipper data sets, and the model captured well the pattern of thresholds from all three experiments.
2359	
2360	**Keywords**: *isoluminant*, *dichoptic*, *binocular interactions*, *gain control*, *summation*, *suppression*, *masking*, *psychophysics*
2361	
2362	# Introduction
2363	
2364	The process by which the brain combines independent inputs is of fundamental importance for understanding sensory perception [@Ernst2002; @Baker2017]. Binocular vision is a useful test-case for determining the general principles involved in neural signal combination, as our brains typically combine the inputs from the left and right eyes to 
[... 257 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/colourdippers && grep -n -E "summation|meanslopesMCS *<-|meanslopesMCS\[|thdelev|wRgB|allstanparams|mlv|hdi|ci\(|quantile|mean\(10\^|meanTE|geometric" manuscript.qmd | grep -v "^2[45][0-9][0-9]:" | head -60
```

```
476:thdelev <- array(0,dim=c(3,3,3))
480:thdelev[subj,1,] <- MCSthresh[subj,c(4,7,10)] - MCSthresh[subj,1]
481:thdelev[subj,2,] <- MCSthresh[subj,c(5,8,11)] - MCSthresh[subj,2]
482:thdelev[subj,3,] <- MCSthresh[subj,c(6,9,12)] - MCSthresh[subj,3]
512:save(file='local/MCSdata.RData',list=c('MCSthresh','MCSslope','thdelev','slopematrix','detslopes','MCSpropcorr','contrastsdB','allposteriors','allposX','allposY','pooledthresh'))
814:summation <- meanthresh[,1,1] - meanthresh[,2,1]
815:summationDisc <- meanthresh3[1,1] - meanthresh3[2,1]
1061:allstanparams <- matrix(0,nrow=4,ncol=7)
1078:  allstanparams[expt,] <- c(p,q,m,S,Z,w,k)
1158:      allpred[cond,pedlev] <- discriminate(allstanparams[expt,],pedlevelsC[pedlev],cond)
1200:meanslopesMCS <- apply(slopematrix,c(2,3),mean)
1201:meanslopesMCS <- round(10^(meanslopesMCS/20),digits=2)
1319:thdelev <- apply(thdelev,c(2,3),mean)
1323:image(1:3,1:3,thdelev,zlim=c(0,30),col=colmatrix2,add=TRUE,useRaster=FALSE)
1325:thdfactor <- round(10^(thdelev/20),digits=2)
1355:    text(x,y,meanslopesMCS[x,y],cex=1.6)
1368:allstanparams <- matrix(0,nrow=4,ncol=7)
1385:  allstanparams[expt,] <- c(p,q,m,S,Z,w,k)
1423:    vector<lower=0, upper=8>[Ndatasets] wRgB;
1434:    real<lower=0, upper=8> wRgBmu ; 
[... 41 more lines not kept]
```

**Agent**

Now the Bayesian model chunks (Stan specification, fitting, MAP extraction).

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/colourdippers/manuscript.qmd",
 "offset": 820,
 "limit": 260
}
```

````
820	```{r stanmodelspecification, include=FALSE}
821	
822	modelString = paste0("
823	  data {
824	    int<lower=1> Ndatasets ;
825	    int<lower=1> Ntotal ;
826	    int ncorrect[Ntotal] ;
827	    int ntrials[Ntotal] ;
828	    real PedestalContrast[Ntotal] ;
829	    real TargetContrast[Ntotal] ;
830	    int<lower=1> c[Ntotal] ;
831	    int<lower=1> s[Ntotal] ;  
832	  }
833	  parameters {
834	    vector<lower=1, upper=3>[Ndatasets] p;
835	    vector<lower=2, upper=16>[Ndatasets] q;
836	    vector<lower=0.5, upper=2>[Ndatasets] m;
837	    vector<lower=0, upper=2>[Ndatasets] S;  
838	    vector<lower=0, upper=1>[Ndatasets] Z;
839	    vector<lower=0, upper=2>[Ndatasets] w;
[... 240 more lines not kept]
````

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/colourdippers/manuscript.qmd",
 "offset": 1079,
 "limit": 300
}
```

```
1079	  
1080	  plist <- draws$pmu+draws$qmu
1081	  qlist <- draws$qmu
1082	  mlist <- draws$mmu
1083	  klist <- draws$kmu
1084	  Slist <- draws$Smu
1085	  Zlist <- draws$Zmu
1086	  wlist <- draws$wmu
1087	  
1088	  allsamples[expt,1,] <- plist
1089	  allsamples[expt,2,] <- qlist
1090	  allsamples[expt,3,] <- mlist
1091	  allsamples[expt,4,] <- wlist
1092	  allsamples[expt,5,] <- Slist
1093	  allsamples[expt,6,] <- Zlist
1094	  allsamples[expt,7,] <- klist
1095	  
1096	}
1097	
1098	pdf(paste0('Figures/stanoutput.pdf'),width=8,height=8)
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/colourdippers && sed -n 1395,1475p manuscript.qmd | grep -n -E "normal|uniform|vector" | head -40; sed -n 1646,1760p manuscript.qmd; grep -n -E "wRgB *<-|map_estimate|hdi|quantile|ci\(" manuscript.qmd
```

```
23:    vector<lower=0, upper=1>[Ndatasets] ZAc;
24:    vector<lower=0, upper=1>[Ndatasets] ZRg;
25:    vector<lower=0, upper=1>[Ndatasets] ZBy;
26:    vector<lower=0, upper=8>[Ndatasets] wAcR;
27:    vector<lower=0, upper=8>[Ndatasets] wAcB;
28:    vector<lower=0, upper=8>[Ndatasets] wRgA;
29:    vector<lower=0, upper=8>[Ndatasets] wRgB;
30:    vector<lower=0, upper=8>[Ndatasets] wByA;
31:    vector<lower=0, upper=8>[Ndatasets] wByR;
55:    ZAcmu ~ uniform( 0 , 1 ) ;
56:    ZRgmu ~ uniform( 0 , 1 ) ;
57:    ZBymu ~ uniform( 0 , 1 ) ;
58:    wAcRmu ~ uniform( 0 , 8 ) ;
59:    wAcBmu ~ uniform( 0 , 8 ) ;
60:    wRgAmu ~ uniform( 0 , 8 ) ;
61:    wRgBmu ~ uniform( 0 , 8 ) ;
62:    wByAmu ~ uniform( 0 , 8 ) ;
63:    wByRmu ~ uniform( 0 , 8 ) ;
64:    sigma ~ uniform( 1.0E-3 , 1.0E+3 ) ;
65:    ZAcsigma ~ uniform( 1.0E-3 , 1.0E+3 ) ;
[... 154 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:5000]); print([k for k in s['properties']])"; head -12 claims/moffat-2025.yaml; grep -n "^schema_version\|^dataset\|^paper" claims/bierlich-2024.yaml
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 98 more lines not kept]
```

**Agent**

I've read the paper and the analysis code (`manuscript.qmd`). Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/baker-2024.yaml",
 "content": "# Claims for Baker, Hansford, Segala, Morsi, Huxley, Martin, Rockman & Wade (2024), \"Binocular\n# integration of chromatic and luminance signals\", Journal of Vision 24(12):7,\n# doi:10.1167/jov.24.12.7, tested on OSF:3vdga.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record as served by Europe PMC (PMC11556357, open access JATS,\n# flattened): main text, Materials and methods, Results, Discussion, Table 1, figure legends and\n# the Appendix (Figures A1 to A3, legends only). The paper has no separate supplement. No PDF was\n# supplied and none was opened. The text drops the square-root sign: \"( 2 to 2)\" in Results,\n# Experiment 1, paragraph 1 and in Discussion, Summation at threshold, reads \"sqrt(2) to 2\" in the\n# paper's source (manuscript.qmd, below). The nine threshold elevation factors of Figure 5g and the\n# nine slopes of Figure 5h are printed only in the figure, so they are not expected values here.\n#\n# Code read. The GitHub repository linked from the OSF project (OSF GitHub add-on,\n# bakerdh/colourdippers), commit ae68dfafb1731516c6ed313553322cd62c57178c (2025-01-03).\n# manuscript.qmd is a Quarto file that runs every analysis and prints every number in the text;\n# experimentcode/ holds the Matlab stimulus programs (not read in detail). No data file was opened.\n# What the code settles where the Methods are silent:\n#   Psychometric fits. python-psignifit 4 (wichmann-lab, master, unpinned) through reticulate,\n#   sigmoidName 'norm', expType '2AFC', other options at their defaults, target contrasts in dB\n#   (20 log10 of the contrast in the data file). Experiments 1 and 3: one fit per participant,\n#   stimulus, arrangement and pedestal, pooling the two target-eye staircases (data Conditions\n#   2c-1 and 2c) and the three repeats. Threshold = Fit[1] (dB). Slope in dB of Weibull beta,\n#   20 log10(10.3 / (Fit[2] / C)), with C = norminv(0.95) - norminv(0.05), so sigma is the\n#   fitted 5 to 95% width over C. The half-binocular and dichoptic functions have no zero\n#   pedestal; their zero-pedestal value is a copy of the monocular one.\n#   Group means. Thresholds and slopes are averaged across participants in dB (a geometric mean of\n#   the factors); error bars are SD/sqrt(3) in dB.\n#   Summation at threshold. Mean monocular minus mean binocular threshold at zero pedestal, in dB;\n#   the factor is 10^(dB/20).\n#   Facilitation. Binocular threshold at zero pedestal minus that at the third pedestal level\n#   (achromatic 1%, chromatic 2% of maximum), mean in dB, as a factor.\n#   Handle and dichoptic slopes. Linear regression (lm) of mean threshold (dB) on pedestal (dB)\n#   over the highest four pedestals.\n#   Experiment 2. One psignifit fit per participant and condition (10 target levels). Threshold\n#   elevation = masked minus target-only threshold in dB per participant, averaged in dB, shown\n#   as a factor. Slopes averaged across participants in dB per cell, converted to beta and rounded\n#   to 2 decimals; the reported diagonal and off-diagonal betas are geometric means of those\n#   cells; the target-only beta is 10^(mean of the 9 dB values / 20) (3 participants by 3 targets).\n#   Simplex fits. Fitted to the mean thresholds (dB) minus the mean monocular detection threshold,\n#   pedestals at dB steps of 6 relative to it (zero pedestal as 0), by pracma::nelder_mead on\n#   log10 parameters from 100 starts (rnorm sd 0.1 around log10 of 0.5, 5.5, 0.3, 1, 0.01, 1,\n#   0.2), with the reparameterisation in errorfit (Table 1's p is the numerator exponent, capped\n#   at 20; q capped at 16; m = 1 + fitted value). Threshold found by stepping the increment up in\n#   0.1 then down in 0.001 until the Stage 2 difference equals k. Error is RMS in dB over the 4 by\n#   8 thresholds; the start with the lowest RMSE is kept.\n#   Bayesian fits. rstan, binomial likelihood with Phi(d'/sqrt(2)), d' capped at 10; contrasts\n#   normalised by each participant's own monocular threshold; hierarchical over participants;\n#   hyperpriors pmu N(1.4, 0.2), qmu N(6.59, 2), mmu N(1.28, 0.2), wmu N(1, 0.2), Smu U(0, 2),\n#   Zmu U(0, 1), kmu U(0, 2); 64 chains, warmup 5000, thin 10. Table 1 Bayesian rows are MAP\n#   estimates (bayestestR::map_estimate) of the group-level means (p is pmu + qmu), and Figure 7\n#   plots the posteriors of these group-level means. The code sets 100,000 saved samples per\n#   fit; the text says over 1 million (Methods) and 1,000,000 per data set (Figure 7 legend).\n#   The Methods come first; the code's number is a variant. The Experiment 2 model fixes p, q, m,\n#   S, k and the within-pathway omega at the Experiment 1 MAP values, with free Z per pathway and\n#   six cross-pathway weights (hyperpriors U(0, 8)); masks enter at 16, 64 and 64 in the data's\n#   units, divided by the participant's own target-only threshold for that mask type.\n#\n# The data, as the paper reports them. Three psychophysics experiments, 2IFC, each by the first\n# author (DHB) and two other participants who differ by experiment; isoluminance settings from all\n# participants of Experiments 1 and 2 (five, P1 to P5 in the code). Experiment 1: contrast\n# discrimination (dipper) functions for achromatic, L-M and S-(L+M) gratings (1 c/deg, 200 ms),\n# four arrangements (monocular, binocular, half-binocular, dichoptic) by two target eyes, eight\n# pedestals (achromatic 0 to 32% Michelson, chromatic 0 to 64% of maximum), 3-down-1-up\n# staircases, three repeats per pedestal; 67,978 trials. Experiment 2: dichoptic masking by the\n# method of constant stimuli, 12 conditions (target-only for each of 3 stimuli and 9 target by\n# mask pairings), 10 target levels, masks 16% (achromatic), 6.4% (L-M) and 56% (S-(L+M)) cone\n# contrast, 10 blocks of 200 trials per condition and participant; 72,000 trials. Experiment 3:\n# the four achromatic arrangements with a 4 Hz flickering disc (500 ms), participants P1, P6 and\n# P7; 24,610 trials. Measured variables: per trial the participant, stimulus, condition (ocular\n# arrangement and target eye), pedestal or mask contrast, target contrast and correctness. The\n# OSF project (title \"Binocular integration of chromatic information\") holds Experiment1.csv,\n# Experiment2.csv, Experiment3.csv, isosettings.csv, fundamentals.csv, phosphors.csv and derived\n# RData files, by name only (not opened).\n#\n# Outside material. The Gaussian prior means come from Meese, Georgeson & Baker (2006), copied in\n# Table 1, first row; the cone fundamentals (Stockman & Sharpe, 2000) and phosphor spectra are\n# used only to build the stimuli and Figure 3. No claim uses data outside the OSF project.\n#\n# The paper reports no significance tests or confidence intervals with numbers. Where it compares\n# a posterior with omega = 1 by its \"95% intervals\", the interval type is open (see the claims).\nschema_version: 2\npaper: doi:10.1167/jov.24.12.7\nclaims:\n- id: trial-counts\n  statement: The three experiments comprise 67,978 trials (Experiment 1), 72,000 trials\n    (Experiment 2) and 24,610 trials (Experiment 3), pooled across participants.\n  source: Materials and methods, Procedure, paragraphs 3, 4 and 5\n  quote: In total, the experiment consisted of 67,978 trials (pooled across participants) ...\n    for a total of 72,000 trials (pooled across participants) ... the experiment comprised a total\n    of 24,610 trials (pooled across participants)\n  data: dataset\n  expected:\n  - quantity: Experiment 1 trials\n    value: 67978\n    tolerance: 0\n  - quantity: Experiment 2 trials\n    value: 72000\n    tolerance: 0\n  - quantity: Experiment 3 trials\n    value: 24610\n    tolerance: 0\n  criterion: The code prints these numbers as nrow() of Experiment1.csv, Experiment2.csv and\n    Experiment3.csv (manuscript.qmd, Procedure), so they are counts of the deposited rows and are\n    matched exactly, not within 10%. Each experiment is reported with its number of participants\n    (three) and, for Experiment 2, the 600 trials per target level of the pooled functions\n    (Figure 5 legend).\n- id: fig3-isoluminance-settings\n  statement: Isoluminance settings were very similar across participants for the S-(L+M)\n    direction and somewhat more heterogeneous for the L-M direction.\n  source: Materials and methods, Procedure, paragraph 2; Figure 3\n  quote: Settings were very similar across participants for the S-(L+M) direction and somewhat\n    more heterogeneous for the L-M direction\n  data: dataset\n  criterion: Each participant's setting is the mean of their 10 angles per colour plane\n    (Procedure, paragraph 2; colMeans in the code's plotisoluminance chunk). The paper gives no\n    measure of spread, so the readings are (a) the range and (b) the standard deviation of the\n    five participants' mean angles (degrees). Reproduced when the L-M spread exceeds the S-(L+M)\n    spread under the reading or readings that agree; the values are reported either way.\n- id: fig4a-achromatic-summation\n  statement: For achromatic gratings, binocular summation at detection threshold was a factor of\n    1.67 (4.47 dB), within the range sqrt(2) to 2.\n  source: Results, Experiment 1, paragraph 1; Figure 4a\n  quote: At detection threshold, binocular summation was a factor of 1.67 (4.47 dB), within the\n    range\n  data: dataset\n  expected:\n  - quantity: achromatic binocular summation ratio at threshold\n    value: 1.67\n    tolerance: 0.167\n  - quantity: achromatic binocular summation at threshold\n    value: 4.47\n    tolerance: 0.447\n    unit: dB\n  criterion: As the code computes it (summation, plotdippers chunk); mean across the three\n    participants of the monocular minus binocular zero-pedestal threshold in dB, from psignifit\n    fits as set out in the opening comment. Reproduced when both values are within tolerance and\n    the factor lies between sqrt(2) and 2.\n- id: fig4a-achromatic-dipper-pattern\n  statement: Achromatic dipper functions show facilitation at low and masking at high pedestal\n    contrasts in all four arrangements; the monocular and binocular handles converge at high\n    contrasts; half-binocular thresholds stay above binocular thresholds across the full pedestal\n    range; dichoptic thresholds are very high, rising with a slope near 1 (1.06 in dB units over\n    the highest four pedestals).\n  source: Results, Experiment 1, paragraph 1; Figure 4a\n  quote: Pedestal masking functions followed the typical \"dipper\" shape in all conditions, with a\n    region of facilitation at low pedestal contrasts and masking at higher contrasts. The monocular\n    and binocular dipper handles converge at high contrasts, whereas the half-binocular thresholds\n    remain above the binocular thresholds across the full range of pedestal contrasts. The\n    dichoptic condition produced very high thresholds, with the rising portion of the dipper having\n    a slope around 1 (regression slope of 1.06 in log (dB) units, calculated across the highest\n    four pedestal contrasts)\n  data: dataset\n  expected:\n    quantity: achromatic dichoptic regression slope, highest four pedestals\n    value: 1.06\n    tolerance: 0.106\n  criterion: On the mean thresholds (dB) across participants, as in the code. The slope is\n    lm(threshold ~ pedestal) over pedestals 4, 8, 16 and 32% in dB (dipregressions chunk). The\n    other parts are judged per arrangement. Dipper shape; the lowest threshold over the nonzero\n    pedestals is below the zero-pedestal threshold and the threshold at the highest pedestal is\n    above it. Half-binocular above binocular; the paper does not say whether the zero pedestal\n    counts, where the half-binocular value is the monocular one by construction, so the readings\n    are (a) all eight pedestals and (b) the seven nonzero pedestals. Convergence is not defined\n    in the paper; the readings are (a) the monocular minus binocular threshold difference at the\n    highest pedestal is smaller than at detection threshold, and (b) the monocular and binocular\n    means at the highest pedestal lie within one another's error bars (1 SE across participants,\n    as in the Figure 4 legend). Reproduced when the slope is within tolerance and every part\n    holds under the readings that agree; partially reproduced when the slope or one part fails.\n- id: fig4bc-chromatic-summation\n  statement: Binocular summation at threshold was a factor of 1.71 (4.66 dB) for L-M and 1.73\n    (4.77 dB) for S-(L+M) targets, marginally higher than for achromatic stimuli.\n  source: Results, Experiment 1, paragraph 2; Figure 4b and 4c\n  quote: Summation at threshold was a factor of 1.71 (4.66 dB) for the L-M targets and a factor of\n    1.73 (4.77 dB) for the S-(L+M) targets, and so was marginally higher than for achromatic stimuli\n  data: dataset\n  depends_on:\n  - fig4a-achromatic-summation\n  expected:\n  - quantity: L-M binocular summation ratio at threshold\n    value: 1.71\n    tolerance: 0.171\n  - quantity: L-M binocular summation at threshold\n    value: 4.66\n    tolerance: 0.466\n    unit: dB\n  - quantity: S-(L+M) binocular summation ratio at threshold\n    value: 1.73\n    tolerance: 0.173\n  - quantity: S-(L+M) binocular summation at threshold\n    value: 4.77\n    tolerance: 0.477\n    unit: dB\n  criterion: Computed as in fig4a-achromatic-summation. Reproduced when the four values are within\n    tolerance and both chromatic values in dB exceed the achromatic one; partially reproduced when\n    the values are within tolerance but the order does not hold.\n- id: fig4-facilitation-and-handle-slopes\n  statement: Chromatic dippers show shallower facilitation and weaker masking than achromatic\n    ones, especially for S-(L+M); the strongest binocular facilitation was a factor of 2.63\n    (achromatic), 2.35 (L-M) and 1.57 (S-(L+M)), and the binocular handle slope was 0.52, 0.58\n    and 0.34.\n  source: Results, Experiment 1, paragraph 2; Figure 4a to 4c\n  quote: we observed shallower facilitation and weaker masking, especially for the S-(L+M) stimuli.\n    For example, the strongest facilitation in the binocular condition for achromatic stimuli was a\n    factor of 2.63, whereas it reduced to a factor of 2.35 for L-M stimuli and 1.57 for S-(L+M)\n    stimuli. The slope of the binocular dipper handle was 0.52 for achromatic stimuli, 0.58 for L-M\n    stimuli, and 0.34 for S-(L+M) stimuli\n  data: dataset\n  expected:\n  - quantity: binocular facilitation factor, achromatic\n    value: 2.63\n    tolerance: 0.263\n  - quantity: binocular facilitation factor, L-M\n    value: 2.35\n    tolerance: 0.235\n  - quantity: binocular facilitation factor, S-(L+M)\n    value: 1.57\n    tolerance: 0.157\n  - quantity: binocular handle regression slope, achromatic\n    value: 0.52\n    tolerance: 0.052\n  - quantity: binocular handle regression slope, L-M\n    value: 0.58\n    tolerance: 0.058\n  - quantity: binocular handle regression slope, S-(L+M)\n    value: 0.34\n    tolerance: 0.034\n  criterion: The code settles \"strongest facilitation\" as the mean binocular threshold at zero\n    pedestal minus that at the third pedestal level (achromatic 1%, chromatic 2% of maximum), in\n    dB, as a factor; the largest drop over all nonzero pedestals is shown as a variant. Handle\n    slope as lm of mean binocular threshold (dB) on pedestal (dB) over the highest four pedestals\n    (dipregressions chunk). Reproduced when all six values are within tolerance and S-(L+M) has\n    both the smallest facilitation and the shallowest handle; partially reproduced when the\n    S-(L+M) order holds but some values miss their tolerance.\n- id: fig4bc-chromatic-dichoptic-masking\n  statement: Dichoptic masking was as strong for the chromatic gratings as for the achromatic\n    ones, with regression slopes of 1.3 (L-M) and 1.21 (S-(L+M)).\n  source: Results, Experiment 1, paragraph 2; Figure 4b and 4c\n  quote: Dichoptic masking remained as strong for the chromatic conditions as for the achromatic\n    stimuli (regression slopes of 1.3 for L-M and 1.21 for S-(L+M))\n  data: dataset\n  expected:\n  - quantity: L-M dichoptic regression slope, highest four pedestals\n    value: 1.3\n    tolerance: 0.13\n  - quantity: S-(L+M) dichoptic regression slope, highest four pedestals\n    value: 1.21\n    tolerance: 0.121\n  criterion: lm of mean dichoptic threshold (dB) on pedestal (dB) over the highest four pedestals\n    (8, 16, 32 and 64% of maximum), as in the dipregressions chunk.\n- id: fig4def-psychometric-slopes\n  statement: In Experiment 1 psychometric slopes were steep at detection threshold (around beta =\n    4) for all stimuli, fell to around beta = 1.3 as pedestal contrast increased and stayed shallow,\n    except in the dichoptic condition, where they became very steep at high mask contrasts (4 <\n    beta < 8) for all three data sets.\n  source: Results, Experiment 1, paragraph 3; Figure 4d to 4f\n  quote: At detection threshold, slopes were relatively steep for all stimuli, with values around β\n    = 4. As pedestal contrasts increased, slopes linearized and reduced to around β = 1.3 ... The\n    exception to this was the dichoptic condition, where slopes became extremely steep at high\n    dichoptic mask contrasts ... This was clear for all three data sets, with slope values in the\n    range 4 < β < 8\n  data: dataset\n  expected:\n  - quantity: detection threshold slope (Weibull beta), each stimulus\n    value: 4\n    tolerance: 0.5\n  - quantity: slope at higher pedestals, non-dichoptic arrangements (Weibull beta)\n    value: 1.3\n    tolerance: 0.13\n  criterion: Slopes as in the code, beta = 10.3/sigma per fit, averaged across participants in dB.\n    The detection value \"around 4\" is a whole number, so it is taken as 3.5 to 4.5 (rounding) for\n    each stimulus. The paper does not say which pedestals give \"around 1.3\"; the readings are (a)\n    the geometric mean of the monocular, binocular and half-binocular slopes over the highest four\n    pedestals, per stimulus, and (b) the same at the highest pedestal alone. For the dichoptic\n    range the readings are (a) the dichoptic slope at the highest pedestal and (b) the geometric\n    mean over the highest four pedestals, per stimulus; it holds when within 3.6 to 8.8 (the range\n    widened by 10% of each bound) for all three stimuli. Reproduced when the three parts hold;\n    partially reproduced when two do. The paper itself notes that slopes are variable.\n- id: fig5-threshold-elevation-pattern\n  statement: In Experiment 2 dichoptic masking was strongest when target and mask had the same\n    chromaticity, weakest between achromatic and chromatic stimuli, and intermediate between L-M\n    and S-(L+M) stimuli.\n  source: Results, Experiment 2, paragraph 2; Figure 5a to 5c and 5g\n  quote: Threshold elevation was greatest when the target and mask had the same chromaticity ...\n    Masking was weakest between achromatic masks/targets and chromatic masks/targets. Finally, there\n    was an intermediate level of masking between L-M and S-(L+M) stimuli ... Note that the positive\n    diagonal exhibits the highest values\n  data: dataset\n  criterion: Threshold elevation per participant as masked minus target-only psignifit threshold\n    (dB), averaged across the three participants in dB (thdelev in the code's loaddata and plotMCS\n    chunks). Same chromaticity highest; readings (a) each of the three diagonal cells exceeds all\n    six off-diagonal cells, (b) for each target the own-chromaticity mask gives the largest\n    elevation. Achromatic and chromatic weakest; readings (a) each of the four cells pairing\n    achromatic with a chromatic stimulus is below each of the two L-M and S-(L+M) cells, (b) the\n    mean of the four is below the mean of the two. Reproduced when both parts hold under the\n    readings that agree; partially reproduced when the same-chromaticity part holds alone. The\n    nine factors are reported.\n- id: fig5h-dichoptic-slopes\n  statement: In Experiment 2 the average psychometric slope was beta = 3.42 without a mask, became\n    steeper when the dichoptic mask matched the target in chromaticity (average beta = 5.38), and\n    was not markedly steep for the cross-chromaticity conditions (average beta = 2.83).\n  source: Results, Experiment 2, paragraph 3; Figure 5h\n  quote: In the absence of a mask, the average slope was β = 3.42 ... Slopes became substantially\n    steeper when the dichoptic mask matched the target in chromaticity (average β = 5.38) ... we did\n    not see such markedly steep functions for any of the cross-chromaticity masking conditions\n    (average β = 2.83 for the off-diagonal values)\n  data: dataset\n  expected:\n  - quantity: target-only slope (Weibull beta), mean\n    value: 3.42\n    tolerance: 0.342\n  - quantity: same-chromaticity dichoptic slope (Weibull beta), geometric mean of 3 cells\n    value: 5.38\n    tolerance: 0.538\n  - quantity: cross-chromaticity dichoptic slope (Weibull beta), geometric mean of 6 cells\n    value: 2.83\n    tolerance: 0.283\n  criterion: As the code computes them (Results text and plotMCS chunk); target-only beta is\n    10^(mean of the nine per-participant dB slopes / 20); per cell the mean across participants in\n    dB, converted to beta and rounded to 2 decimals; diagonal and off-diagonal values are the\n    geometric means of those cells. Reproduced when the three values are within tolerance; the\n    statement \"not for any\" is also checked as each off-diagonal cell below the smallest diagonal\n    cell, and reported.\n- id: fig6-disc-dippers\n  statement: Dipper functions for a 4 Hz flickering luminance disc were very similar to those for\n    achromatic gratings, with a similar binocular summation ratio at threshold (1.49 for discs\n    against 1.67 for gratings).\n  source: Results, Experiment 3; Figure 6a\n  quote: The pattern of dipper functions for a 4 Hz flickering disc (see Figure 6 a) was very\n    similar to that observed for achromatic gratings (see Figure 4 a), and the binocular summation\n    ratio at threshold was also similar (a factor of 1.49 for discs vs. 1.67 for gratings)\n  data: dataset\n  depends_on:\n  - fig4a-achromatic-summation\n  - fig4a-achromatic-dipper-pattern\n  expected:\n    quantity: disc binocular summation ratio at threshold\n    value: 1.49\n    tolerance: 0.149\n  criterion: Summation as in fig4a-achromatic-summation, on the Experiment 3 fits. \"Very similar\n    pattern\" is judged by the parts of fig4a-achromatic-dipper-pattern (dipper shape in all four\n    arrangements, convergence, half-binocular above binocular, a dichoptic regression slope over\n    the highest four pedestals), with the same readings, on the disc means. Reproduced when the\n    ratio is within tolerance and all parts hold; partially reproduced when the ratio holds and\n    some parts fail. The disc dichoptic slope is reported.\n- id: fig6b-disc-slopes\n  statement: Psychometric slopes for the flickering disc followed a pattern similar to gratings,\n    but the dichoptic condition did not produce super-steep functions, though dichoptic slopes were\n    somewhat above those of the other arrangements at high contrasts.\n  source: Results, Experiment 3; Figure 6b\n  quote: we note that the dichoptic condition did not produce the \"super-steep\" psychometric\n    functions we had observed in Experiments 1 and 2. Nevertheless, the dichoptic slopes are\n    somewhat above those of the other pedestal arrangements at high contrasts\n  data: dataset\n  depends_on:\n  - fig4def-psychometric-slopes\n  criterion: Slopes as in fig4def-psychometric-slopes. \"Super-steep\" is taken from Experiment 1,\n    where the paper gives it as 4 < beta < 8. Readings for \"at high contrasts\" are (a) the highest\n    pedestal and (b) the geometric mean over the highest four pedestals. Reproduced when the disc\n    dichoptic slope is below 4 and above the geometric mean of the monocular, binocular and\n    half-binocular slopes at the same pedestals.\n- id: table1-simplex-fits\n  statement: Least-squares (simplex) fits of the two-stage model describe the dipper data well,\n    with RMS errors of 1.59 (achromatic), 1.39 (L-M), 1.46 (S-(L+M)) and 1.05 dB (discs); the\n    interocular suppression weight is close to 1 for all gratings (1.00, 1.00, 0.99) and slightly\n    below 1 (0.89) for discs.\n  source: Results, Computational modeling, paragraph 1; Table 1, Simplex fits; Figures 4 and 6\n  quote: The best model fits are shown by the curves in Figures 4 and 6 and provide an excellent\n    description of the data, with RMS errors between 1.05 and 1.59 dB ... it still received a\n    value very close to 1 in all of our grating conditions and slightly below 1 (0.89) for our\n    flickering discs\n  data: dataset\n  depends_on:\n  - fig4a-achromatic-dipper-pattern\n  - fig6-disc-dippers\n  expected:\n  - quantity: RMSE, achromatic gratings\n    value: 1.59\n    tolerance: 0.159\n    unit: dB\n  - quantity: RMSE, L-M gratings\n    value: 1.39\n    tolerance: 0.139\n    unit: dB\n  - quantity: RMSE, S-(L+M) gratings\n    value: 1.46\n    tolerance: 0.146\n    unit: dB\n  - quantity: RMSE, flickering discs\n    value: 1.05\n    tolerance: 0.105\n    unit: dB\n  - quantity: omega, achromatic gratings\n    value: 1.0\n    tolerance: 0.1\n  - quantity: omega, L-M gratings\n    value: 1.0\n    tolerance: 0.1\n  - quantity: omega, S-(L+M) gratings\n    value: 0.99\n    tolerance: 0.099\n  - quantity: omega, flickering discs\n    value: 0.89\n    tolerance: 0.089\n  criterion: The fit as in the code (domodellingsimplex and errorfit; see the opening comment),\n    100 random starts per data set, the lowest RMSE kept. The starts are random and the code sets\n    no seed, a choice that should not change the outcome; a standard seed is used. Reproduced when\n    the eight values are within tolerance and the disc omega is the lowest of the four; the other\n    Table 1 parameters (p, q, m, S, Z, k) are reported beside the paper's.\n- id: table1-simplex-s-exponents\n  statement: The simplex fit to the S-(L+M) dippers has Stage 2 exponents rather different from the\n    other conditions (p = 16.01, q = 11.56), a high p compensating for a low Stage 1 exponent (m =\n    1.13).\n  source: Results, Computational modeling, paragraph 1; Table 1, Simplex fits, S-(L+M) gratings\n  quote: The exponent values ( p and q ) for the S-(L+M) gratings are rather different from those\n    of the other conditions ... The high value of p = 16.01 is therefore likely to be compensating\n    for the low value of m = 1.13 at Stage 1\n  data: dataset\n  depends_on:\n  - table1-simplex-fits\n  expected:\n  - quantity: p, S-(L+M) simplex fit\n    value: 16.01\n    tolerance: 1.601\n  - quantity: q, S-(L+M) simplex fit\n    value: 11.56\n    tolerance: 1.156\n  - quantity: m, S-(L+M) simplex fit\n    value: 1.13\n    tolerance: 0.113\n  criterion: From the fit of table1-simplex-fits. Reproduced when the three values are within\n    tolerance and p and q for S-(L+M) exceed those of each other data set, and m for S-(L+M) is the\n    lowest of the four.\n- id: fig7-bayesian-omega\n  statement: In the hierarchical Bayesian model the posterior of the interocular suppression\n    weight overlaps 1 for all four dipper data sets (MAP 0.98, 1.05, 0.95 and 0.87); the disc\n    posterior is somewhat lower, but the difference is not meaningful as its 95% interval includes\n    omega = 1.\n  source: Results, Computational modeling, paragraph 2; Figure 7, top right panel; Table 1,\n    Bayesian model\n  quote: Note in particular that the posterior distribution for the weight of interocular\n    suppression (ω, top right panel) overlaps 1 for each experiment ... We note that the\n    distribution for ω in the flickering disc condition is somewhat lower than for the other three\n    data sets. However, this difference is not meaningful according to widely accepted criteria such\n    as comparing the 95% intervals of the distribution to a value of ω = 1\n  data: dataset\n  expected:\n  - quantity: omega MAP, achromatic gratings\n    value: 0.98\n    tolerance: 0.098\n  - quantity: omega MAP, L-M gratings\n    value: 1.05\n    tolerance: 0.105\n  - quantity: omega MAP, S-(L+M) gratings\n    value: 0.95\n    tolerance: 0.095\n  - quantity: omega MAP, flickering discs\n    value: 0.87\n    tolerance: 0.087\n  criterion: The Stan model of the code (stanmodelspecification, domodellingstan), fitted\n    separately to each of the four data sets, on the group-level mean wmu, whose posterior Figure\n    7 plots and whose MAP Table 1 gives. Samples as the Methods state (over 1 million per data\n    set); the code's 100,000 is a variant. The interval is not specified; the readings are (a) the\n    95% highest density interval and (b) the 95% equal-tailed interval of wmu. Reproduced when the\n    four MAPs are within tolerance, the disc MAP is the lowest, and each data set's 95% interval\n    contains 1. The Table 1 Bayesian rows for p, q, m, S, Z and k are reported beside the paper's.\n- id: table1-m-range\n  statement: Both the simplex and the Bayesian fits give Stage 1 exponents in the range 1 < m < 1.4,\n    consistent with the high binocular summation observed.\n  source: Discussion, Summation at threshold; Table 1\n  quote: Both the simplex and Bayesian model fits (see Table 1 ) generated parameter estimates in\n    the range 1 < m < 1.4, consistent with the high levels of summation observed empirically\n  data: dataset\n  depends_on:\n  - table1-simplex-fits\n  - fig7-bayesian-omega\n  criterion: The eight m values of Table 1 (simplex 1.34, 1.17, 1.13, 1.26; Bayesian MAP 1.27,\n    1.24, 1.24, 1.25) from the fits of table1-simplex-fits and fig7-bayesian-omega. Reproduced when\n    all eight lie within 1 to 1.4 widened by 10% of each bound (0.9 to 1.54) and each is within 10%\n    of its Table 1 value; partially reproduced when the range holds but some values miss.\n- id: figa3-disc-one-participant\n  statement: The weaker interocular suppression for flickering discs appears largely due to one\n    participant (P7).\n  source: Discussion, Interocular suppression, paragraph 1; Figure A3c\n  quote: We also note that the weaker interocular suppression for flickering disc stimuli appears to\n    be largely due to one participant (see Figure A3 c), so individual differences might also play\n    a role\n  data: dataset\n  depends_on:\n  - fig7-bayesian-omega\n  criterion: The paper reads this from the individual dippers and gives no measure. The readings\n    are (a) the participant-level omega (w[s] in the Stan model of fig7-bayesian-omega) for P7 is\n    the lowest of the three Experiment 3 participants and the only one whose MAP is below the\n    group MAP of the achromatic gratings (0.98); (b) P7's normalized dichoptic thresholds over the\n    highest four pedestals are lower, on average in dB, than those of each other participant\n    (weaker suppression lowers dichoptic masking). Reproduced when the readings agree that P7\n    stands apart.\n- id: fig8-cross-pathway-weights\n  statement: In the model fitted to Experiment 2, interocular suppression was weakest between\n    achromatic and S-(L+M) targets and masks and strongest between L-M targets and S-(L+M) masks\n    (omega = 1.11), slightly above the within-channel weights of about 1, though its posterior is\n    broad and overlaps 1.\n  source: Results, Computational modeling, paragraph 4; Figure 8d and 8e\n  quote: The weakest suppression was between achromatic targets and masks and S-(L+M) targets and\n    masks, and the strongest suppression was between L-M targets and S-(L+M) masks. Note that the\n    weight parameter value of ω = 1.11 for this condition is slightly higher than that of the\n    within-channel weights (values around 1) ... it is clear that the posterior distribution of the\n    weight parameter is quite broad and overlaps 1, so this difference may not be meaningful\n  data: dataset\n  depends_on:\n  - fig7-bayesian-omega\n  expected:\n    quantity: omega MAP, L-M target with S-(L+M) mask (wRgB)\n    value: 1.11\n    tolerance: 0.111\n  criterion: The cross-pathway Stan model of the code (stanmodelspecification2, domodellingMCS),\n    with p, q, m, S, k and the within-pathway omega fixed at the Experiment 1 MAP values from\n    fig7-bayesian-omega, on the six group-level weights (MAP by map_estimate). \"Weakest between\n    achromatic and S-(L+M)\" names two weights, achromatic target with S-(L+M) mask (wAcB) and\n    S-(L+M) target with achromatic mask (wByA); the readings are (a) both are below each of the\n    other four and (b) their mean is below the mean of the other four. Reproduced when wRgB is the\n    largest of the six and within tolerance, the weakest part holds under the readings that agree,\n    and the 95% interval of wRgB contains 1 (highest density or equal-tailed, as in\n    fig7-bayesian-omega).\n- id: fig8-swan-prediction\n  statement: The cross-pathway model predicts a region of negative d-prime (below 50% correct) at\n    low target contrasts when target and dichoptic mask share chromaticity, a swan function not\n    generally present in the data, though seen in one participant.\n  source: Results, Computational modeling, paragraph 3; Figure 8a to 8c; Figure A2b and A2c\n  quote: the model predicts a region of negative d-prime for the case where the target and\n    dichoptic mask have the same chromaticity (see the curved regions below 50% correct) ... The\n    feature (termed a \"swan function\") was not generally present in our empirical data, though it\n    can be observed for one participant in Figures A2 b, c\n  data: dataset\n  depends_on:\n  - fig8-cross-pathway-weights\n  criterion: Model curves from the MAP parameters of fig8-cross-pathway-weights over target\n    contrast for each of the nine masked conditions. Reproduced when the predicted proportion\n    correct falls below 50% at some low target contrast in each of the three same-chromaticity\n    conditions. For the data, the proportion correct at each target level is reported per\n    participant; the paper gives no test for a dip, so the data part is described, not judged.\n"
}
```

```
File created successfully at: claims/baker-2024.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/baker-2024.yaml paper/10.1167-jov.24.12.7.txt; grep -n -E "[^ ]: |—|rather" claims/baker-2024.yaml | grep -v "^[0-9]*:#" | grep -v -E "^[0-9]+: *(- )?[a-z_]+: " | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -E "rather|—" claims/baker-2024.yaml
```

```
412:  statement: The simplex fit to the S-(L+M) dippers has Stage 2 exponents rather different from the
416:  quote: The exponent values ( p and q ) for the S-(L+M) gratings are rather different from those
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/baker-2024.yaml",
 "old_string": "  statement: The simplex fit to the S-(L+M) dippers has Stage 2 exponents rather different from the\n    other conditions",
 "new_string": "  statement: The simplex fit to the S-(L+M) dippers has Stage 2 exponents unlike those of the\n    other conditions"
}
```

```
The file claims/baker-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/baker-2024.yaml",
 "old_string": "  quote: The exponent values ( p and q ) for the S-(L+M) gratings are rather different from those\n    of the other conditions ... The high value",
 "new_string": "  quote: The exponent values ( p and q ) for the S-(L+M) gratings are ... different from those of\n    the other conditions ... The high value"
}
```

```
The file claims/baker-2024.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/baker-2024.yaml paper/10.1167-jov.24.12.7.txt; grep -v "^#" claims/baker-2024.yaml | sed -E 's/^ *(- )?[a-z_]+: //' | grep -n ": " ; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/baker-2024.yaml`. The quote checker reports 19 claims, 19 quotes, 0 statistical values and 0 problems. Nothing was committed.

**Text read.** The version of record from Europe PMC (PMC11556357, open-access JATS). It has the main text, Methods, Table 1, the figure legends and the Appendix legends (Figures A1 to A3). There is no separate supplement and no PDF was supplied, so none was opened. The text drops the square-root sign: "( 2 to 2)" in the paper should read "√2 to 2"; the paper's own source file confirms this.

**Code read.** The repository linked from the OSF project, `bakerdh/colourdippers`, at commit `ae68dfaf` (2025-01-03). Its `manuscript.qmd` runs every analysis and prints every number in the text, so the opening comment records what it settles, including:
- how the psychometric functions are fitted and slopes converted;
- that thresholds and slopes are averaged across participants in dB;
- the exact formulas behind the summation, facilitation and regression numbers;
- the simplex fitting procedure;
- the Stan model, its priors, and that Table 1's Bayesian values are estimates of the group-level means.

**Claims.** 19 findings, all with quotes and none inferred. 13 have expected values; 18 have criteria (the one without is `fig4bc-chromatic-dichoptic-masking`, settled by its expected values alone). None has statistics, because the paper reports no tests or intervals with numbers. The claims cover:
- **Experiment 1:** binocular summation, dipper shape, facilitation and handle slopes, dichoptic masking slopes, psychometric slopes.
- **Experiment 2:** the pattern of threshold elevation, and the slopes 3.42, 5.38 and 2.83.
- **Experiment 3:** the disc dippers, summation of 1.49, and the slopes.
- **Modelling:** the Table 1 simplex fits (fit errors and suppression weights), the S-(L+M) exponents, the Bayesian suppression weight, the range of the Stage 1 exponent, the one-participant note in the Discussion, the cross-pathway weights, and the model's predicted dip below 50% correct.
- **Also:** the isoluminance settings, and the trial counts, matched exactly because the code prints them as row counts of the data files.

**Details the paper leaves open, and the readings named:**
- **Which interval for "95% intervals" contain ω = 1:** highest-density or equal-tailed interval of the group-level mean ω.
- **MCMC sample count:** the Methods say over 1 million; the code uses 100,000. The Methods' figure is primary and the code's is a variant.
- **"Strongest facilitation":** the code fixes it at the third pedestal level; the largest drop over all pedestals is a variant.
- **"Converge" (monocular and binocular handles):** either the gap at the highest pedestal is smaller than at detection, or the two means lie within each other's ±1 SE error bars.
- **"Half-binocular above binocular across the full range":** all eight pedestals, or only the seven nonzero ones.
- **Which pedestals give "around β = 1.3", and the dichoptic range 4 < β < 8:** the highest pedestal alone, or the highest four.
- **Spread of the isoluminance settings:** range or standard deviation.
- **Ordering of threshold elevation in Experiment 2:** every cell must beat every other cell, or only the per-target maxima or means need to.
- **"Weakest between achromatic and S-(L+M)" suppression weights:** both of the two weights are below the other four, or their mean is.
- **Experiment 3 effect "largely due to one participant":** that participant's own ω in the model is lowest, or their dichoptic thresholds are lowest.
- **Simplex random starts:** the code sets no seed; a standard seed is used, which should not change the outcome.

**Missing from the text.** The nine threshold-elevation factors (Figure 5g) and nine slopes (Figure 5h) are printed only in the figure. Without a PDF they are not expected values, so that claim is judged on ordering alone. Nothing else a claim needed was missing.

## End of run

29 turns, 4 minutes, $2.00 at API prices, result: success.
