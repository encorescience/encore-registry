# tisdall-2023 · claims · run 53177364214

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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims schemas; wc paper/*.txt; cat schemas/claims.schema.json | head -c 15000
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
ls -la paper; wc paper/*; ls claims | grep -i tisd; cat schemas/claims.schema.json | head -c 20000; grep -rn ds004711 --include=* . -l 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 48000 paper/*.txt | head -c 24500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 49000 paper/*.txt | tail -c +24501
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +49001 paper/*.txt | head -c 24500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/tisdall-2023.yaml papers/match/openneuro-ds004711.yaml; grep -n -A12 tisdall papers/manifest.yaml | head -40; which pdftotext; python -c "import fitz" ; python -c "import pypdf"
```

```
Exit code 1
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3758/s13415-022-01060-6
title: Age differences in the neural basis of decision-making under uncertainty
datasets:
- archive: openneuro
  id: ds004711
  relation: primary
# Whether each paper OpenNeuro:ds004711 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004711
date: '2027-01-01'
papers:
- doi: 10.3758/s13415-022-01060-6
  relation: metadata
  checks:
    text: true
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +73501 paper/*.txt | head -c 9000; echo; echo ======; grep -n -i 'osf.io\|Open practices' -A3 paper/*.txt | tail -c 2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3758-s13415-022-01060-6.supp-13415_2022_1060_MOESM1_ESM.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/py $TMPDIR/osf; pip install --target $TMPDIR/py pypdf 2>&1 | tail -1; curl -sL "https://api.osf.io/v2/nodes/fwezy/files/osfstorage/?page[size]=100" | head -c 6000
```

Result: the fetched text is not kept.

**Agent**

The main text is read; next come the supplement (PDF only) and the OSF code.

**Agent calls Bash**

```bash
cd $TMPDIR && PYTHONPATH=$TMPDIR/py python - "$OLDPWD"/paper/*.pdf > supp.txt <<'E'
import sys,pypdf
r=pypdf.PdfReader(sys.argv[1])
for i,p in enumerate(r.pages): print(f"=== page {i+1}"); print(p.extract_text())
E
wc supp.txt; head -c 28000 supp.txt; cd "$OLDPWD"
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/supp.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sSL -g -m 60 -w '\n%{http_code}\n' "https://api.osf.io/v2/nodes/fwezy/files/osfstorage/?page[size]=100" | head -c 3000; tail -c +82500 paper/*.txt | head -c 2500
```

```
(uncorrected)
3 9
5 9
2-week delay > 4-week delay 
Average contrast activation 
x = 7 / y = -16 / z = 4 (MNI) 
p<0.001 (uncorrected)
3 5
3 5
Figure B5
Group-level whole brain contrast activation maps for neural correlates of
decision-making under uncertainty (N=175).
=== page 21
AGE DIFFERENCES IN DECISION-MAKING UNDER UNCERTAINTY 21
Bivariate associations
−0.090.010.55−0.23−0.450.120.080.130.06−0.13−0.180.240.050.04−0.280.330.030.040.05−0.150.07−0.07−0.03−0.02−0.020.010.1−0.140.01
0−0.22−0.370.07−0.05−0.04−0.04−0.050.030.06−0.080.03−0.020.06−0.02−0.040.010.020.06−0.090.03−0.1−0.030.02−0.05−0.12−0.1−0.08
0.090.240.110.060.060.050−0.060−0.11−0.10.060.070.190.040.050.030.030.040.060.030.120.010.02−0.070−0.02
0.02−0.180.10.070.1−0.04−0.09−0.140.12−0.07−0.01−0.220.22−0.070.060.09−0.140.16−0.17−0.010.05−0.020.130.14−0.010.12
0.270.10.060.12−0.15−0.060.05−0.12−0.110.020.030.020.03−0.17−0.14−0.02−0.030.070.140.070.040.04−0.02−0.01−0.04
[... 150 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The supplement extracts cleanly, and its Figure B6 matrix gives the age correlations. Now the OSF listing, names first, so I open code and no data.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
def ls(u,d=0):
    while u:
        j=json.load(urllib.request.urlopen(u.replace('[','%5B').replace(']','%5D'),timeout=60))
        for f in j['data']:
            a=f['attributes']; print(a['materialized_path'],a['size'],a['date_modified'],f['links'].get('download',''),a['current_version'])
            if a['kind']=='folder': ls(f['relationships']['files']['links']['related']['href'],d+1)
        u=j['links'].get('next')
ls("https://api.osf.io/v2/nodes/fwezy/files/osfstorage/")
n=json.load(urllib.request.urlopen("https://api.osf.io/v2/nodes/fwezy/",timeout=60))['data']['attributes'];print(n['title'],n['description'],n['date_modified'])
E
python $TMPDIR/ls.py
```

```
/output/ None None  1
/output/figures/ None None  1
/output/tables/ None None  1
/preprint/ None None  1
/preprint/Tisdall_Mata_AgeUncertainty_preprint.pdf 5447151 2022-12-12T14:40:40.975204 https://osf.io/download/56cuh/ 1
/data/ None None  1
/data/0_bart_summaryindices.Rdata 11795 2022-12-12T14:44:11.504568 https://osf.io/download/efkmw/ 1
/data/0_deldis_summaryindices.Rdata 23242 2022-12-12T14:44:12.216535 https://osf.io/download/wh74z/ 1
/data/cabn_wide_175.Rdata 36193 2022-12-12T14:44:12.251856 https://osf.io/download/aj5v4/ 1
/data/Codebook_data_cabn.pdf 123721 2022-12-12T14:44:22.030230 https://osf.io/download/cnfxw/ 1
/code/ None None  1
/code/behavior_delaydiscounting.R 24704 2022-12-12T14:45:57.270009 https://osf.io/download/4vck3/ 1
/code/plot_age_covariates.R 6514 2022-12-12T14:45:57.442699 https://osf.io/download/n2gav/ 1
/code/sca_permutation.R 10481 2022-12-12T14:45:58.199742 https://osf.io/download/bx4qk/ 1
/code/behavior_bart.R 19756 2022-12-12T14:45:58.251391 https://osf.io/download/53zfg/ 1
/code/netplots.R 6299 2022-12-12T14:45:58.483770 https://osf.io/download/z6yse/ 1
Age differences in decision-making under uncertainty Humans globally are reaping the benefits of longer lives. Yet, longer life spans also require engaging with consequential but often uncertain decisions well into old age. Previous research has yielded mixed findings with regards to life span differences in how individuals make decisions under uncertainty. One factor contributing to the heterogeneity of findings is the the diversity of paradigms that cover different aspects of uncertainty and tap into different cognitive and affective mechanisms. In this study, 175 participants (53.14% females, mean age = 44.9 years, SD = 19.0, age range = 16 to 81) completed functional neuroimaging versions of two prominent paradigms in this area, the Balloon Analogue Risk Task and the Delay Discounting Task. Guided by neurobiological accounts of age-related changes in decision-making under unce
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for x in 4vck3:dd n2gav:cov bx4qk:sca 53zfg:bart z6yse:net; do curl -sSL -m 60 -o ${x#*:}.R https://osf.io/download/${x%:*}/; done; sha256sum *.R; cat sca.R bart.R
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat dd.R | head -c 26000
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat net.R cov.R
```

Result: the fetched text is not kept.

```
################################################################
### Project: CABN uncertain_life 
### Content: Analyse delay discounting performance in fMRI session
### Author: Loreen Tisdall
### Date: August 2022
################################################################

library(tidyverse)
library(ggcorrplot)

# clear environment
rm(list=ls())

# set directories
wd <- ('.../OSF')
data_dir <- paste(wd, '/data/', sep='')
out_dir_figs <- paste(wd, '/output/figures/', sep='')

# load data
load(paste(data_dir,'0_deldis_summaryindices.Rdata',sep=''))
[... 481 more lines not kept]
```

```
#######################################################################################
### Project: CABN uncertain_life 
### Content: Script generates network plots
### Author: Loreen Tisdall
### Date: August 2022
#######################################################################################

# load libraries
library(tidyverse)
library(viridis)
library(ggcorrplot)
library(igraph)
library(qgraph)

# clear environment
rm(list=ls())

# set directories
wd <- ('.../OSF')
data_dir <- paste(wd, '/data/', sep='')
[... 258 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/osf/sca.R | tail -n +45
```

```
# prepare the data
sca_dat <- cabn_osf_df  %>%
  mutate(age = scale(age),
        education = scale(as.numeric(education)),
        income = scale(as.numeric(income)),
        numeracy = scale(numeracy),
        ospan = scale(as.numeric(ospan)),
        aa_BART_adj = scale(adjmean_pumps_le),
        aa_BART_adj_lin = scale(adjmean_pumps_lin),
        aa_BART_adj_exp = scale(adjmean_pumps_exp),
        aa_DD_imm = scale(prop_immediatechoices),
        BART_nacc_avg = scale(bart_avg_nacc),
        BART_ains_avg = scale(bart_avg_ains),
        BART_mpfc_avg = scale(bart_avg_mpfc),
        BART_thal_avg = scale(bart_avg_thalamus),
        BART_nacc_par = scale(bart_par_nacc),
        BART_ains_par = scale(bart_par_ains),
        BART_mpfc_par = scale(bart_par_mpfc),
        BART_thal_par = scale(bart_par_thalamus),
        BART_nacc_lex = scale(bart_lex_nacc),
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
head -n 190 $TMPDIR/osf/bart.R; grep -n "t.test\|cut_number\|cor(" $TMPDIR/osf/bart.R
```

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
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t claims | head -3; grep -l "BART\|Harvard-Oxford" claims/*.yaml | head; grep -ln "OSF\|osf.io" claims/*.yaml | head -5; grep -h "where:" claims/*.yaml | head -8; grep -n "with_inputs" docs/protocol.md | head -20
```

```
zhuang-2025.yaml
zynudheen-2026.yaml
zhu-2026.yaml
claims/bierlich-2024.yaml
claims/brennan-2016.yaml
claims/burleigh-2023.yaml
claims/domhof-2021.yaml
claims/eichert-2020.yaml
claims/fajardo-valdez-2024.yaml
claims/gherman-2018.yaml
claims/kobayashi-2022.yaml
claims/maffei-2020.yaml
claims/mcguire-2014.yaml
claims/baker-2024.yaml
claims/banjac-2025.yaml
claims/bierlich-2024.yaml
claims/blakey-2025.yaml
claims/braunwarth-2026.yaml
  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
  where: The bead widths are in the paper's S1 Data (sheet Figure S2; under paper/ as the .s037.xlsx
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "claims_check\|supp\|pdftotext" -r .github/workflows/papers.yml tools/*.py | head -40; grep -ln -i "supplement.*PDF\|supp-.*pdf" claims/*.yaml | head; pip install --target $TMPDIR/py pymupdf 2>&1 | tail -1
cat > $TMPDIR/r.py <<'E'
import sys,fitz,os
d=fitz.open(sys.argv[1]); t=os.environ['TMPDIR']
open(t+'/supp_mu.txt','w').write('\n'.join(p.get_text() for p in d))
d[20].get_pixmap(dpi=170).save(t+'/p21.png')
d[19].get_pixmap(dpi=90).save(t+'/p20.png')
E
PYTHONPATH=$TMPDIR/py python $TMPDIR/r.py paper/*.pdf; grep -n "di.*erences" $TMPDIR/supp_mu.txt | head -5; grep -n "increased activation in ventral" $TMPDIR/supp_mu.txt; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

PyMuPDF keeps the ligatures, so supplement quotes can be exact. Checking the matrix layout by eye.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p21.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p20.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -A12 "^- id" claims/mcguire-2014.yaml | head -60; head -40 claims/adams-2017.yaml
```

```
123:- id: fig2c-cpp-learning
124-  statement: Participants learned more from surprising outcomes; the behavioural coefficient for
125-    change-point probability is positive (median 0.53).
126-  source: Results, Behavioral results, paragraph 3; Figure 2C
127-  quote: participants learned more when outcomes were surprising as indexed by CPP (median
128-    coefficient=0.53, IQR 0.40 to 0.76, signed-rank p <0.001)
129-  statistics:
130-  - test: signed-rank
131-    p: 0.001
132-    p_relation: "<"
133-    n: 32 participants
134-  expected:
135-  - quantity: median CPP coefficient (beta2) over participants
--
142:- id: fig2c-ru-learning
143-  statement: Participants learned more when their beliefs were more uncertain; the behavioural
144-    coefficient for relative uncertainty is positive (median 0.32).
145-  source: Results, Behavioral results, paragraph 3; Figure 2C
146-  quote: when beliefs were more uncertain as indexed by RU (median=0.32, IQR 0.11 to 0.44,
147-    signed-rank p <0.001
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "quote" claims/*.yaml | grep "#" | grep -i "supp\|pdf" | head -20; grep -n -i -A3 "inferred:.*\(supp\|PDF\)" claims/*.yaml | head -40; grep -n "claims" .github/workflows/papers.yml | head -40
```

```
claims/aminoff-2015.yaml:104:# Quotes. Four claims (tables2-, tables3- and the two figs2-) quote the S1 Supporting Methods PDF. The
claims/aminoff-2015.yaml:105:# quote checker finds them only when the text extracted from that PDF is given as a second file.
claims/andreassen-2022.yaml:13:# paper/10.1073-pnas.2207052119.supp-sapp.pdf. Values quoted from those tables have no sentence
claims/asari-2009.yaml:8:# as a replacement glyph); they were read from context, and quotes are cut around them. The PDF
claims/bai-2025.yaml:16:# The two quotes from the supplement are not in the main text file. They were checked with
claims/bennett-2024.yaml:9:# S1 to S6). The supplement holds figure legends only; its numbers are quoted from those legends.
claims/burleigh-2023.yaml:11:# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
claims/capurro-2026.yaml:11:# Quotes whose source is the Supplementary Results come from the supplement PDF, which has no .txt under
claims/cavanagh-2021.yaml:8:# quotes of the claims whose source begins with "Supplement" are in the .docx, so tools/claims_check.py
claims/chang-2023.yaml:11:# figure supplement is printed in the Results, which is quoted; what the panels show was read from
claims/chen-2026.yaml:61:# Quotes and statistics added 2026-10-19 from the full text (Europe PMC PMC13522591; Supplementary
claims/churchland-2012.yaml:30:# Quotes added 2026-10-19 from the full text (Europe PMC PMC3393826) and the Supplementary
claims/day-2011.yaml:10:# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
claims/economo-2018.yaml:24:# quoted from the main text, which cites Supplementary Table 1.
claims/eichert-2020.yaml:9:# them comes from the text and legends. The supplement is not in the text the quote checker reads, so
claims/eichert-2020.yaml:11:# finding, a quote of that part with the supplement named under source.
claims/feierstein-2006.yaml:9:# quotes are cut ar
[... 45 more lines not kept]
```

**Agent**

The matrix layout is confirmed, so I have what I need. Writing the file through a small generator so the shared method text stays consistent across claims.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml, sys
HEAD = '''# Claims for Tisdall & Mata (2023), Cognitive, Affective, & Behavioral Neuroscience, doi
# 10.3758/s13415-022-01060-6, on OpenNeuro ds004711.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC10390623, JATS flattened to
# paper/10.3758-s13415-022-01060-6.txt), with Method, Results, Table 1, the figure legends and the
# Discussion; and the supplement (MOESM1, PDF only), Appendix A (supplemental methods) and Appendix B
# (Tables B1 and B2, Figures B1 to B7). There is no PDF of the main text, so Figures 3 to 6 were read
# from their legends and the Results. Supplement pages 20 and 21 (Figures B5 and B6) were also read as
# rendered images. No data of the dataset were looked at.
#
# Quotes. Claims whose source starts with "Supplement" quote the supplement PDF, which has no .txt
# under paper/. tools/claims_check.py finds those quotes only when the text extracted from the PDF
# (PyMuPDF keeps its ligatures) is given as a second file; that is how they were checked.
#
# Code read: OSF project fwezy (Open practices statement), folder /code, files behavior_bart.R,
# behavior_delaydiscounting.R, sca_permutation.R, netplots.R and plot_age_covariates.R, each at OSF
# version 1, uploaded 2022-12-12 (OSF storage has no commits). They start from derived tables with one
# row per participant. They settle the t-tests, correlations, the specification curve and the
# permutations. They do not hold the scoring of raw task logs, the SPM preprocessing, the first-level
# models, the VOI extraction or the group maps, and no other code is linked. The derived tables in
# /data and their codebook were not opened.
#
# Data the paper used.
# - 189 participants came to one neuroimaging session of a larger study. Excluded are 10 with no or
#   incomplete fMRI data, 2 for faulty equipment and 2 for head motion, which leaves 175 (93 female,
#   mean age 44.88 years, SD 19.02, range 16.15 to 81.38).
# - Siemens 3T Prisma, 20-channel coil. T1w MPRAGE at 1 mm. EPI with TR 2010 ms, TE 30 ms, flip angle
#   78 degrees, 3 mm voxels, 33 slices, interleaved bottom to top.
# - BART, two runs, self-paced. Three balloon types, linear reward, exponential reward (red or blue,
#   counterbalanced) and grey control. Explosion points uniform from 1 to 16. Variables are balloon type,
#   pump number in the trial, choice (pump or cash out), reaction time, explosion and earnings.
#   Mean number of trials 20.50 linear, 20.45 exponential and 20.59 control.
# - Delay discounting, 80 trials, smaller-sooner against larger-later. Five delay pairings of 16 trials
#   (today v 2 weeks, today v 4, 2 v 4, 2 v 6, 4 v 6 weeks) by eight reward differences (1, 3, 5, 10, 15,
#   25, 35, 50%). Variables are the choice and the reaction time; a trial ends after 5 s without response.
# - Covariates, from the laboratory session of the larger study: gender, education, monthly income
#   (missing for 7 participants), numeracy (0 to 8) and working memory (operation span, 0 to 75). The
#   paper gives their location as OSF fwezy. Claims that need them are marked with_inputs. The same OSF
#   table (cabn_wide_175.Rdata, by its use in the code) also holds the paper's own VOI values and task
#   indices. Only covariates may be taken from it; every outcome is to be computed from the dataset.
#
# Shared method A, preprocessing (Supplement, Preprocessing of neuroimaging data; SPM12). In this order:
# two-pass realignment to the mean image, slice time correction, coregistration to the T1w, segmentation
# and normalization to MNI space through the T1w, smoothing with a 4 mm FWHM Gaussian. Participants with
# more than 4 mm absolute volume-to-volume translation are excluded.
#   Open, standard choice to be stated: reference slice, normalized voxel size, and the SPM settings the
#   paper does not mention (canonical HRF, 128 s high-pass filter, AR(1)), for which SPM12 defaults are
#   the natural reading since the paper says it used the standard SPM12 routines.
#
# Shared method B, BART model (Main text, Individual-level contrast analyses for the BART; Supplement,
# same heading). One GLM concatenated over the two runs. Each balloon display is a boxcar from display
# onset for its reaction time. Separate onset vectors for linear, exponential and control displays, each
# with a parametric modulator, the demeaned pump number; an onset vector for explosions; six motion
# parameters. Contrasts: avg = reward (linear and exponential) minus control displays; par = pump-number
# modulators of reward minus that of control; lex = linear minus exponential displays (direction from
# Figure B5, "Linear reward > Exponential reward").
#   Open, could change the outcome, readings to run:
#   B1 demeaning of the pump number. (a) over all displays of that balloon type of the participant ("a
#   value of zero would code for the participant's own average number of pumps (across trials)"); (b)
#   within each trial ("the demeaned pump number with regard to the entire trial").
#   B2 concatenation. (a) one session with the runs' scans joined and run effects, filter and
#   autocorrelation handled per run; (b) two sessions in one model with contrasts summed over them.
#   Open, standard choice: duration of the explosion events (the Methods give none).
#
# Shared method C, delay discounting model (same places). One GLM. Each trial is a boxcar from display
# onset for its reaction time. The 16 trials of 4 v 6 weeks are left out of the neural analysis.
# Contrasts: imm = 32 trials with a today option minus 32 without (2 v 4 and 2 v 6 weeks); del = 32
# trials with a two-week delay (today v 2, 2 v 4) minus 32 with a four-week delay (today v 4, 2 v 6)
# (direction from Figure B5, "2-week delay > 4-week delay").
#   Open, could change the outcome, readings to run:
#   C1 regressors. (a) one onset vector for each of the four pairings, both contrasts from one model ("one
#   general linear model for all analyses"); (b) two onset vectors per contrast, a model for each (the
#   Supplement describes one vector for two-week and another for four-week trials).
#   C2 the removed 4 v 6 trials. (a) modelled as a regressor of no interest; (b) not modelled.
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
#   Behavioral analyses, BART), for linear, exponential and both reward balloons together.
#   E1, open for both balloons together: (a) mean over all unexploded reward trials; (b) mean of the two
#   balloon types' values.
#   E2, open for the total number of pumps: (a) every pump press, with the one that explodes; (b)
#   successful pumps only.
# - Delay discounting proportion of immediate choices is the share of today choices on trials with a
#   today option. E3, open for trials without a response: (a) left out of the denominator; (b) kept in it
#   ("out of all trials with a today option").
#
# Shared method F, specification curve (Main text, Specification curve analysis; sca_permutation.R). OLS
# of each z-scored outcome on z-scored age plus one of the 32 subsets of gender (a factor), education,
# income, numeracy and working memory (each as a number, z-scored). 24 outcomes: BART adjusted pumps
# (both, linear, exponential), proportion of immediate choices, and nacc, ains, mpfc, thal for the
# contrasts avg, par, lex, imm and del. Z-scoring is over all participants with a value, before any
# income-related loss. Specifications with income have 168 participants, others 175. An age effect is
# significant at p <= 0.05, uncorrected. Adjusted R2 is that of the whole model, covariates
# included, as specr returns it (the code does not show the medians being taken).
#
# Tolerances are 10% of the reported value, or half the last printed digit where that is larger (an
# adjusted R2 printed as 0.01 cannot be held closer than 0.005).
#
# Where the paper disagrees with itself.
# - Age and mpfc for lex. The Results say "positively associated"; the Discussion says "negatively
#   associated", Figure B6 prints r = -0.15, and the 86 negative effects of Table 1 are reached only when
#   these 16 count as negative (8 + 24 + 6 + 32 + 16), as the 58 positive ones are without them
#   (4 + 22 + 32). The negative sign is taken.
# - Figure B6 was made with listwise complete cases (netplots.R, use = 'complete.obs', so 168), while the
#   Methods and the network plot of Figure 5 use pairwise complete cases.
# - Equation A1 gives linear balloons 0.05 CHF per pump. With 6.24 pumps on about 11.8 cashed-out trials
#   that is about 3.7 CHF, not the 7.00 CHF of Table B1. See tableb1-earnings.
# - Immediacy is once described as against trials starting "in two or in four weeks", but the 4 v 6 week
#   trials are said to be removed just before. The removal is followed.
'''
C=[]
def claim(id,statement,source,quote=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    for f in ('inferred','statistics','data','depends_on','expected','criterion'):
        if f in k: d[f]=k[f]
    C.append(d)
def ex(q,v,t=None,u=None):
    d=dict(quantity=q,value=v,tolerance=round(abs(v)*.1,5) if t is None else t)
    if u: d['unit']=u
    return d

# ---- behaviour, BART
TT='two-sided paired-samples t-test'
claim('tableb1-risk-taking-no-difference',
 'Risk taking in the BART did not differ between linear and exponential reward balloons, for adjusted average pumps (6.24 against 6.21), total pumps (106.78 against 107.30) or explosions (8.70 against 8.36).',
 'Results, Behavioral results for BART, paragraph 1; Figure 3; Supplement, Table B1',
 'We found no behavioral differences between linear and exponential reward balloons with regards to indices of risk taking (all p > 0.05)',
 statistics=[dict(about=a,test=TT,statistic=s,p=.05,p_relation='>',n='175 participants') for a,s in
  [('adjusted average pumps','t(174) = 0.34'),('total number of pumps','t(174) = -0.29'),('number of explosions','t(174) = 1.47')]],
 expected=[ex('adjusted average pumps, linear, mean',6.24),ex('adjusted average pumps, exponential, mean',6.21),
  ex('total number of pumps, linear, mean',106.78),ex('total number of pumps, exponential, mean',107.30),
  ex('number of explosions, linear, mean',8.70),ex('number of explosions, exponential, mean',8.36)],
 criterion='A claim of absence, judged on the paper\'s test, a two-sided paired t-test over participants, linear against exponential, uncorrected at 0.05 (Main text, Behavioral analyses, BART; behavior_bart.R). The two runs are joined. The Methods name pumps, adjusted pumps and explosions as the indices of risk taking, so these three decide. Reproduced when none has p < 0.05, not reproduced when any does. The means are compared with the expected values and the size of each difference is given either way. The total number of pumps follows readings E2 (a) and (b) of the header. The number of trials (20.50 against 20.45) and reaction time (0.61 against 0.60 s), also without a significant difference in Table B1, are reported beside them.')
claim('tableb1-earnings',
 'Participants earned less on exponential than on linear balloons (5.90 against 7.00 CHF, mean difference 1.10 CHF); the average over the two balloon types was 6.45 CHF.',
 'Results, Behavioral results for BART, paragraph 1; Supplement, Table B1',
 'participants earned significantly less money on exponential compared to linear balloons (mean difference = 1.10 CHF, p < 0.001)',
 statistics=[dict(test=TT,statistic='t(174) = 4.43',p=.001,p_relation='<',n='175 participants')],
 expected=[ex('earnings on linear balloons, mean',7.00,u='CHF'),ex('earnings on exponential balloons, mean',5.90,u='CHF'),ex('mean difference, linear minus exponential',1.10,u='CHF')],
 criterion='Total earnings per participant and balloon type over both runs, compared with a two-sided paired t-test (Main text, Behavioral analyses, BART; behavior_bart.R). An exploded trial earns nothing (Main text, BART). Where the earnings of a trial come from is open. The readings are (a) the earnings the task recorded; (b) the payoff at cash-out after x pumps from the Supplement\'s equations, 0.05 x for linear and x^2.1/100 for exponential balloons. Reading (a) is the one the paper best supports, since (b) gives linear balloons about half of the printed mean. Reproduced when, under one reading, exponential earnings are lower with p < 0.05 and the three values are within tolerance. Partially reproduced when only the direction and the test hold. The 6.45 CHF is the mean of the two balloon types\' values, not their sum.')
claim('figb1-earnings-by-age-group',
 'Earnings across balloon types were similar for younger (6.40 CHF), middle-aged (6.45 CHF) and older participants (6.50 CHF).',
 'Results, Behavioral results for BART, paragraph 1; Supplement, Figure B1',
 'earnings across balloon types were similar for younger (6.40 CHF), middle-aged (6.45 CHF), and older participants (6.50 CHF)',
 expected=[ex('mean earnings, younger',6.40,u='CHF'),ex('mean earnings, middle-aged',6.45,u='CHF'),ex('mean earnings, older',6.50,u='CHF')],
 criterion='Age groups are three groups of equal size (cut_number with n = 3 in behavior_bart.R), which Figure B1 gives as 16.1 to 32.09 (n = 59), 32.1 to 55.49 (n = 58) and 55.5 to 81.4 years (n = 58). Each participant\'s value is the mean of the earnings on linear and exponential balloons, as the 6.45 CHF average shows, under readings (a) and (b) of tableb1-earnings. The paper makes no test and judges by eye, so the expected values decide. Reproduced when all three are within tolerance under one reading.')
claim('figb2-bart-index-correlations',
 'Across participants the adjusted average number of pumps correlates positively with the number of pumps (0.84), earnings (0.69) and explosions (0.44), negatively with the number of trials (-0.73), and not with reaction time (-0.1).',
 'Results, Behavioral results for BART, paragraph 2; Supplement, Figure B2',
 'the adjusted average number of pumps was positively correlated with number of pumps ( r P e a r s o n = 0.84), earnings ( r P e a r s o n = 0.69) and number of explosions ( r P e a r s o n = 0.44), highly negatively correlated with number of trials ( r P e a r s o n = − 0.73), but not correlated with reaction time on reward balloons ( r P e a r s o n = − 0.1)',
 expected=[ex('Pearson r, adjusted pumps with number of pumps',.84),ex('Pearson r, adjusted pumps with earnings',.69),ex('Pearson r, adjusted pumps with explosions',.44),ex('Pearson r, adjusted pumps with number of trials',-.73)],
 criterion='Pearson correlations over the 175 participants of indices on both reward balloon types together (behavior_bart.R; Figure B2 legend). Adjusted pumps follows readings E1, number of pumps readings E2, and earnings the readings of tableb1-earnings. Reproduced when, under one combination of readings, the four values are within tolerance and the correlation with reaction time has an absolute value below 0.15, the size the paper treats as no association (Results, Bivariate associations, paragraph 2). Partially reproduced when all four signs hold but some values are outside tolerance. The printed r with reaction time is -0.1. Reaction time is the mean over reward balloon displays; whether cash-out choices count is open, and both readings are shown.')

# ---- behaviour, DD
PD='Proportion of smaller-sooner choices per participant and trial type, averaged over participants (Main text, Behavioral analyses, Delay discounting; behavior_delaydiscounting.R). Trials without a response follow readings E3 (a) and (b) of the header, applied to the trial type\'s own trials. '
claim('fig4a-immediacy-choice',
 'The smaller-sooner option was chosen more often when it was available today (0.55) than when both options were delayed (0.47).',
 'Results, Behavioral results for delay discounting, paragraph 1; Figure 4a and 4b; Supplement, Table B2',
 'a higher mean proportion of sooner choices for trade-offs with immediate options than for sets with delayed rewards only (Fig. 4 , panel a and b)',
 expected=[ex('proportion smaller-sooner, immediate option present, mean',.55),ex('proportion smaller-sooner, only delayed options, mean',.47)],
 criterion=PD+'All five pairings are used, so 32 trials have a today option and 48 do not. The paper reports no test. Reproduced when the mean with a today option is the higher and both values are within tolerance under one reading. Partially reproduced when only the order holds. The means per pairing (today v 2 weeks 0.51, today v 4 weeks 0.59, 2 v 4 weeks 0.46, 2 v 6 weeks 0.50, 4 v 6 weeks 0.45) are reported.')
claim('fig4c-reward-difference-choice',
 'Smaller-sooner choices become less frequent as the reward difference grows, and fall below 50% from a difference of 15%.',
 'Results, Behavioral results for delay discounting, paragraph 1; Figure 4c; Supplement, Table B2',
 'Taking the smaller-sooner option was also more frequent for smaller differences between the sooner and the later options, dropping below 50% (i.e., higher proportion of delayed choices) for options with a difference of at least 15% between the smaller and the larger payment',
 expected=[ex(f'proportion smaller-sooner at {p}% difference, mean',v) for p,v in [(1,.88),(3,.81),(5,.74),(10,.59),(15,.41),(25,.24),(35,.21),(50,.12)]],
 criterion=PD+'Each of the eight differences has 10 trials. Reproduced when the eight means fall in order from 1% to 50%, those for 1 to 10% are above 0.5 and those for 15% and more below it, and the values are within tolerance, under one reading. Partially reproduced when the order and the crossing hold but some values are outside tolerance. The paper reports no test.')
claim('fig4def-reaction-times-flat',
 'Reaction times in delay discounting did not differ markedly with immediacy, delay or reward difference (means between 1.95 and 2.16 s).',
 'Results, Behavioral results for delay discounting, paragraph 1; Figure 4d to 4f; Supplement, Table B2',
 'We did not see marked reaction time differences as a function of immediacy, delay, or reward difference',
 expected=[ex('reaction time, all trials, mean',2.06,u='s'),ex('reaction time, immediate option present, mean',2.02,u='s'),ex('reaction time, only delayed options, mean',2.09,u='s'),ex('largest mean over the 15 conditions of Table B2 (15% difference)',2.16,u='s'),ex('smallest mean over the 15 conditions of Table B2 (50% difference)',1.95,u='s')],
 criterion='Mean reaction time per participant and condition, over trials with a response, averaged over participants (Main text, Behavioral analyses, Delay discounting). The paper makes no test and gives no threshold for a marked difference, so the expected values decide. The 15 conditions are the two levels of immediacy, five pairings and eight reward differences. Reproduced when all five values are within tolerance.')
claim('figb4-dd-index-correlations',
 'The number and the proportion of smaller-sooner choices are almost perfectly correlated, and neither these nor the proportion of immediate choices is strongly associated with reaction time.',
 'Results, Behavioral results for delay discounting, paragraph 2; Supplement, Figure B4',
 'the number and proportion of smaller-sooner choices was highly correlated, yet we found no evidence for strong associations between choice and reaction time (Fig. B4 )',
 expected=[ex('Pearson r, number with proportion of smaller-sooner choices',1.0),ex('Pearson r, proportion of smaller-sooner with proportion of immediate choices',.91)],
 criterion='Pearson correlations over the 175 participants (behavior_delaydiscounting.R) of the number of smaller-sooner choices, their proportion, the proportion of today choices on trials with a today option (readings E3) and the mean reaction time over all trials (Figure B4 legend). Reproduced when both values are within tolerance and the three correlations with reaction time, printed as 0.07, 0.09 and 0.08, are below 0.15 in absolute value, the size the paper treats as no association (Results, Bivariate associations, paragraph 2). Partially reproduced when one of the two parts holds.')

# ---- group maps
GM='Supplement, Group-level maps of activation differences, '
GC='Individual contrast images from the header\'s shared methods A and {m} enter a voxel-wise one-sample t-test over the 175 participants (Supplement, Group-level contrast analyses of brain activation differences), whole brain, {t}. '
FWE='peak-level family-wise error'
REG='The paper labels regions with the Neuromorphometrics atlas of SPM12 and gives no coordinates or cluster table, so a region counts as found when at least one significant voxel lies in it. '
def g(about=None,rel='<'):
    d=dict(test='voxel-wise one-sample t-test',p=.05,p_relation=rel,corrected=FWE,n='175 participants')
    if about: d['about']=about
    return [d]
claim('figb5-bart-average-map',
 'At the group level, reward against control balloons increased activation in ventral striatum, anterior insula and anterior cingulate cortex, and decreased it in ventromedial prefrontal cortex.',
 GM+'BART, Reward balloons versus control balloons; Figure B5, first panel',
 'increased activation in ventral striatum, anterior insular cortex, and anterior cingulate cortex, as well as decreased activation in (ventromedial) prefrontal cortex (corrected using peak-level family-wise error correction, p<0.05)',
 statistics=g(),
 criterion=GC.format(m='B (contrast avg)',t='at peak-level FWE p < 0.05')+REG+'Reproduced when the three increases and the decrease are all found, partially reproduced when two or three of the four are. Reading B2 of the header is run both ways.')
claim('figb5-bart-parametric-map',
 'At the group level, activation in anterior insula rises with the number of pumps more on reward than on control balloons, with significant effects also in nucleus accumbens, ventromedial prefrontal cortex and anterior cingulate.',
 GM+'BART, Parametric risk; Figure B5, second panel',
 'we speciﬁcally found that anterior insula activation diﬀerences parametrically track number of pumps; the more pumps are administered on a given trial, the higher the insula activation diﬀerences. Similar patterns were observed for nucleus accumbens and (ventromedial) prefrontal cortex, as well as anterior cingulate',
 statistics=g(),
 criterion=GC.format(m='B (contrast par)',t='at peak-level FWE p < 0.05')+REG+'The sign for ventromedial prefrontal cortex is open. The sentence reads as (a) an increase there too, while the map of Figure B5 shows in blue (b) a decrease; either is accepted and the sign found is reported. Reproduced when the increase is found in anterior insula, nucleus accumbens and anterior cingulate and an effect in ventromedial prefrontal cortex. Partially reproduced when the insula increase is found but another region is not. Readings B1 and B2 of the header are run.')
claim('figb5-linear-exponential-no-difference',
 'At the group level, no voxel differs between linear and exponential reward balloons after correction for multiple comparisons.',
 GM+'BART, Linear versus exponential rewards; Figure B5, third panel',
 'when controlling for multiple comparisons, we found no activation diﬀerences between reward balloons following a linear versus exponential reward function',
 statistics=g(rel='>'),
 criterion='A claim of absence. '+GC.format(m='B (contrast lex)',t='in both directions, at peak-level FWE p < 0.05')+'Reproduced when no voxel is significant, not reproduced when any is. The largest t value and its place are given either way, and whether ventromedial prefrontal cortex is higher for linear balloons at p < 0.001 uncorrected, as the paper reports.')
claim('figb5-immediacy-map',
 'At the group level, trials with an immediate option increased activation in posterior cingulate, precuneus and angular gyrus and decreased it in the occipital pole, compared with trials without one.',
 GM+'Delay Discounting, Immediacy; Figure B5, fourth panel',
 'mainly posterior regions including posterior cingulate gyrus, precuneus, and angular gyrus survived corrected for multiple comparisons (peak-level FWE, p<0.05) at the level of the whole brain. We also obtained a bilateral cluster of activation decreases for immediate versus delayed option trials in the occipital pole (peak-level FWE, p<0.05',
 statistics=g(),
 criterion=GC.format(m='C (contrast imm)',t='at peak-level FWE p < 0.05')+REG+'Reproduced when the three increases and the decrease are all found, partially reproduced when two or three of the four are. Readings C1 and C2 of the header are run.')
claim('figb5-delay-no-difference',
 'At the group level, no voxel differs between trials with a two-week and a four-week delay after correction for multiple comparisons.',
 GM+'Delay Discounting, Delay; Figure B5, fifth panel',
 'none of the increased and decreased activation diﬀerences observed for this contrast survived correction methods (peak-level FWE, p>0.05)',
 statistics=g(rel='>'),
 criterion='A claim of absence. '+GC.format(m='C (contrast del)',t='in both directions, at peak-level FWE p < 0.05')+'Reproduced when no voxel is significant, not reproduced when any is. The largest t value and its place are given either way. Readings C1 and C2 of the header are run; (a) of each is the model the Methods describe and decides if they differ.')

# ---- bivariate
CORR='Pearson correlations (Main text, Individual differences analyses, Bivariate associations) between {w}, from the header\'s shared methods A to E. Missing values are handled (a) pairwise, as the Methods and the network plot have it, or (b) by leaving out participants without income, as the code of Figure B6 does (netplots.R), which gives 168. '
B='Results, Bivariate associations between study variables, '
claim('fig5-behaviour-converges-within-task',
 'Behavioural indices converge within the BART and diverge between the BART and delay discounting, where they are uncorrelated.',
 B+'paragraph 1; Figure 5; Supplement, Figure B6',
 'behavioral indices between paradigms diverged (that is, were not or negatively correlated and thus were located further away from each other in the network plot) whereas behavioral indices within paradigm (for the BART) converged',
 expected=[ex('Pearson r, adjusted pumps, both with linear balloons',.91),ex('Pearson r, adjusted pumps, both with exponential balloons',.93),ex('Pearson r, adjusted pumps, linear with exponential balloons',.70)],
 criterion=CORR.format(w='the three BART adjusted-pump indices and the proportion of immediate choices')+'Reproduced when, under one reading, the three correlations within the BART are within tolerance and each of the three with delay discounting (printed as 0, 0.03 and -0.02) is below 0.15, the plot\'s threshold for an association. Partially reproduced when one part holds.')
claim('fig5-average-and-parametric-similar',
 'In each region, BART activation for reward against control balloons correlates positively with that for the parametric contrast, while the linear against exponential contrast forms a separate cluster.',
 B+'paragraph 1; Figure 5; Supplement, Figure B6',
 'BART neural indices extracted from the average contrast of reward versus control balloons and from the parametric modulation contrast showed strong positive associations, suggesting that these two contrasts capture similar neural processes. Interestingly, this did not apply to BART indicators extracted from the contrast of linear versus exponential reward balloons',
 expected=[ex('Pearson r, avg with par, nucleus accumbens',.41),ex('Pearson r, avg with par, anterior insula',.62),ex('Pearson r, avg with par, MPFC',.31),ex('Pearson r, avg with par, thalamus',.50)],
 criterion=CORR.format(w='the VOI values of the contrasts avg, par and lex')+'The paper names no test and no pairs. Same-region pairs are taken from Figure B6 as the direct comparison. Reproduced when, under one reading, the four avg with par correlations are within tolerance and, for each region, the correlations of lex with avg and with par are both smaller than that of avg with par. Partially reproduced when the four are positive and at least 0.15, the plot\'s threshold, and larger than those with lex, but some are outside tolerance. The full matrix is shown, since not all avg with par pairs across regions are positive in Figure B6. Readings B1 and B2 are run.')
claim('fig5-dd-contrasts-separate',
 'Delay discounting activations correlate strongly across regions within the immediacy contrast and within the delay contrast, but not between the two contrasts.',
 B+'paragraph 1; Figure 5; Supplement, Figure B6',
 'neural markers from delay discounting correlated strongly within contrast, but were not associated across contrast',
 criterion=CORR.format(w='the VOI values of the contrasts imm and del')+'The paper gives no number in words. Figure B6 prints 0.25 to 0.60 for the six region pairs within imm, 0.30 to 0.65 for the six within del, and -0.17 to 0.11 for the 16 pairs across. The plot\'s threshold of 0.15 is the paper\'s own measure of an association, and a few pairs across reach it in Figure B6 (-0.16, -0.17, -0.17 and -0.15), so "not associated" cannot mean none. Reproduced when all 12 pairs within a contrast are at least 0.15 and at least 12 of the 16 across, the number in Figure B6, are below it in absolute value. Partially reproduced when the 12 within hold and fewer across do. Readings C1 and C2 are run.')
claim('fig5-pumps-sporadic-dd-choice-uncorrelated',
 'Pumping in the BART is sporadically associated with BART activation, whereas the proportion of immediate choices is mainly uncorrelated with delay discounting activation.',
 B+'paragraph 1; Figure 5; Supplement, Figure B6',
 'although behavioral markers of pumping behavior in the BART were sporadically associated with BART neural markers, the proportion of immediate choices in delay discounting was mainly uncorrelated with neural markers of delay discounting contrasts',
 criterion=CORR.format(w='each task\'s behavioural indices and the same task\'s VOI values')+'An association is an absolute r of at least 0.15, the plot\'s threshold. "Sporadically" and "mainly" have no stated bounds. They are read as some but not all of the 36 BART pairs (three indices by 12 VOI values), and fewer than half of the eight delay discounting pairs. Figure B6 shows associations for pumps with ains_avg, mpfc_avg, thal_avg, ains_par and thal_par, and for immediate choices with nacc_del (-0.24) and thal_del (-0.15) only. Reproduced when both parts hold, partially reproduced when one does. The pairs are listed.')
claim('fig5-age-bart-activation',
 'Age correlates with BART activation, mainly for the average and parametric reward against control contrasts, negatively in anterior insula and positively in MPFC.',
 B+'paragraph 2; Figure 5; Supplement, Figure B6',
 'age was associated with neural indices extracted from the BART (primarily with indices from the average reward vs. control balloons contrast and the parametric risk modulation contrast)',
 expected=[ex('Pearson r, age with anterior insula, avg',-.18),ex('Pearson r, age with MPFC, avg',.24),ex('Pearson r, age with anterior insula, par',-.28),ex('Pearson r, age with MPFC, par',.33)],
 criterion=CORR.format(w='age and the 12 BART VOI values')+'The regions and signs come from Figure B6. The paper\'s measure of an association is an absolute r of at least 0.15. Reproduced when, under one reading, the four correlations have the printed sign and reach 0.15. Partially reproduced when two or three do. The claim is about the presence of associations, so the comparison with the expected values is reported but does not decide. All 12 values are shown, with MPFC for lex, printed as -0.15. Readings B1 and B2 are run.')
claim('fig5-age-no-association',
 'Age is not associated with behaviour in either task or with activation in either delay discounting contrast (all absolute correlations below 0.15).',
 B+'paragraph 2; Figure 5; Supplement, Figure B6',
 'age was not associated (i.e., absolute correlation coefficient lower than 0.15) with behavioral indices from either paradigm, and was also not associated with neural markers extracted from delay discounting contrast analyses',
 criterion='A claim of absence, judged on the paper\'s threshold. '+CORR.format(w='age and the four behavioural indices and eight delay discounting VOI values')+'Reading (a) is the one the Methods state and decides; (b) is a variant. Reproduced when all 12 absolute correlations are below 0.15, not reproduced when any is not. All are given. Figure B6 prints 0.12, 0.08, 0.13 and 0.06 for behaviour and at most 0.14 in size (MPFC for del, -0.14) for activation. Readings C1 and C2 are run.')
claim('fig5-age-covariates',
 'Age is negatively associated with numeracy and working memory and positively with income.',
 B+'paragraph 2; Figure 5; Supplement, Figure B6',
 'As expected, age was negatively associated with indices of cognitive capacity and positively associated with income',
 data='with_inputs',
 expected=[ex('Pearson r, age with numeracy',-.23),ex('Pearson r, age with working memory',-.45),ex('Pearson r, age with income',.55)],
 criterion=CORR.format(w='age and three covariates')+'Income is the ordered bracket as a number (netplots.R). Covariates come from OSF fwezy unless the dataset holds them. Reproduced when the three values are within tolerance under one reading, partially reproduced when the signs hold and each reaches 0.15 in size.')

# ---- SCA
S='Results, Specification curve analysis, '
SC='The header\'s shared method F, 32 specifications per outcome, each significant at p <= 0.05. Outcomes come from the dataset (shared methods A to E); covariates come from OSF fwezy unless the dataset holds them. '
def R(m): return 'Readings '+('B1 and B2' if m=='B' else 'B2' if m=='B2' else 'C1 and C2' if m=='C' else m)+' of the header are run.'
claim('table1-mostly-null',
 'Most age effects are null: 624 of the 768 specifications (81.25%) are not significant, and the median standardized age effect is 0.008.',
 S+'paragraph 1; Table 1; Figure 6',
 'we obtained mainly null effects of age on varying operationalizations of uncertainty, both for behavioral and neural markers (n null effects = 624). This conclusion is also reflected in the median age effect across all 768 unique specifications being 0.008 (i.e., close to zero)',
 data='with_inputs',
 expected=[ex('number of null age effects out of 768',624),ex('median standardized age effect',.008)],
 criterion=SC+'All 24 outcomes are used. Reproduced when the number of null effects is within tolerance, partially reproduced when it is outside but more than half of the 768. The median is given beside its expected value but does not decide, because the paper uses it only to say that it is close to zero. '+R('B1, B2, C1, C2, E1 and E3'))
claim('table1-significant-effects',
 'Of the 768 specifications, 58 (7.55%) show a significant positive and 86 (11.20%) a significant negative age effect.',
 'Table 1; Figure 6',
 'Number of positive effects 58 (7.55%) Number of negative effects 86 (11.20%)',
 data='with_inputs',
 expected=[ex('number of positive age effects',58),ex('number of negative age effects',86)],
 criterion=SC+'All 24 outcomes are used and the sign is that of the age coefficient. Reproduced when both counts are within tolerance under one combination of readings, partially reproduced when one is. The counts per outcome are shown. '+R('B1, B2, C1, C2, E1 and E3'))
claim('table1-permutation',
 'The set of significant age effects is larger than expected by chance: 7 of 500 data sets with shuffled age gave more than the observed 144 significant specifications (p = 0.014).',
 'Results, Permutation testing; Table 1; Supplement, Figure B7',
 'seven yielded a higher number of significant effects than observed in the unshuffled data (number of significant effects in the unshuffled data = 144)',
 statistics=[dict(test='permutation test of the specification curve, 500 shuffled data sets',p=.014,n='500 shuffled data sets')],
 data='with_inputs',depends_on=['table1-significant-effects'],
 criterion='Age is drawn with replacement from its own values, 500 times, and the whole curve is computed each time (Main text, Permutation testing; sca_permutation.R, which sets seed 999). The p-value is the share of shuffled sets with strictly more significant effects, of either sign, than this run\'s own unshuffled curve. Reproduced when it is below 0.05. The seed and the random generator are a standard choice. The paper states no threshold for this test, so the 0.05 it uses elsewhere is applied; the printed 0.014 is compared. A permutation without replacement is shown as a variant.')
def outc(id,st,src,q,name,n,r2,sign,m):
    e=[ex(f'significant specifications out of 32, {name}',n)]
    if r2: e.append(ex('median adjusted R2 over the significant specifications',r2,max(.005,round(r2*.1,4))))
    opp='positive' if sign=='negative' else 'negative'
    claim(id,st,src,q,data='with_inputs',expected=e,
     criterion=SC+f'Outcome {name}. Reproduced when the age coefficient is {sign} in every significant specification and the expected values are within tolerance. Partially reproduced when at least one specification is significant and {sign} and none is significant and {opp}, but an expected value is missed. Not reproduced otherwise. '+R(m))
P2=S+'paragraph 2; Figure 6'
outc('fig6-age-insula-average','Older age goes with lower anterior insula activation for reward against control balloons, in 8 of 32 specifications (median adjusted R2 0.02).',P2,
 'age was negatively associated with insula activation extracted from the contrast of reward and control balloons (median adjusted R 2 = 0.02 for eight significant specifications)','ains_avg',8,.02,'negative','B2')
outc('fig6-age-insula-parametric','Older age goes with lower anterior insula activation for the parametric modulation of reward against control balloons, in 24 of 32 specifications (median adjusted R2 0.07).',P2,
 'age was negatively associated with insula activation ... the contrast between parametric modulation of risk in reward versus control balloons (median adjusted R 2 = 0.07 for 24 significant specifications)','ains_par',24,.07,'negative','B')
outc('fig6-age-mpfc-average','Older age goes with higher MPFC activation for reward against control balloons, in 22 of 32 specifications (median adjusted R2 0.05).',P2,
 'age correlated positively with MPFC activation extracted from the contrast of reward and control balloons (median adjusted R 2 = 0.05 for 22 significant specifications)','mpfc_avg',22,.05,'positive','B2')
outc('fig6-age-mpfc-parametric','Older age goes with higher MPFC activation for the parametric modulation of reward against control balloons, in all 32 specifications (median adjusted R2 0.12).',P2,
 'age correlated positively with ... MPFC activation extracted from the contrast of parametric modulation of risk in reward versus control balloons (median adjusted R 2 = 0.12 for 32 significant specifications)','mpfc_par',32,.12,'positive','B')
outc('fig6-age-nacc-average','Older age goes with lower nucleus accumbens activation for reward against control balloons, in 6 of 32 specifications (median adjusted R2 0.01).',P2,
 'negatively associated with nucleus accumbens activation differences extracted from the reward versus control balloons contrast (median adjusted R 2 = 0.01 for six significant specifications)','nacc_avg',6,.01,'negative','B2')
outc('fig6-age-mpfc-linear-exponential','Age is associated with MPFC activation for linear against exponential balloons in 16 of 32 specifications (median adjusted R2 0.01); the association is negative by the Discussion, Figure B6 and Table 1, though the Results call it positive.',
 'Discussion, Summary of results and implications, paragraph 3; the counts from '+P2+'; Table 1; Supplement, Figure B6',
 'age was negatively associated with medial prefrontal cortex activation for a novel contrast of linear versus exponential reward balloons','mpfc_lex',16,.01,'negative','B2')
C[-1]['criterion']+=' The contrast is linear minus exponential (Figure B5). The Results say "positively associated with MPFC activation extracted from the contrast of linear versus exponential balloons"; the sign is fixed as negative for the reasons in the header, and the contradiction is recorded as a deviation.'
outc('fig6-age-mpfc-delay','The difference in MPFC activation between two-week and four-week delays becomes smaller with age, in all 32 specifications (median adjusted R2 0.03).',S+'paragraph 1; Figure 6',
 'We did see an effect of age on Medial Prefrontal Cortex (MPFC) activation differences for the delay contrast (median adjusted R 2 = 0.03 for 32 significant specifications), suggesting that the difference in MPFC activation for delays of two weeks versus four weeks becomes smaller with increasing age','mpfc_del',32,.03,'negative','C')
C[-1]['criterion']+=' The contrast is two-week minus four-week delay (Figure B5). The negative sign is read from "becomes smaller", from r = -0.14 in Figure B6 and from the count of negative effects in Table 1.'
outc('fig6-age-exponential-pumps','Older age goes with more adjusted pumps on exponential balloons in 4 of 32 specifications (12.5%).',P2,
 'we observed positive age effects for four (12.5%) unique specifications that included the adjusted number of pumps for exponential balloons as an outcome variable','aa_BART_adj_exp (adjusted average pumps on exponential balloons)',4,None,'positive','B')
C[-1]['criterion']=C[-1]['criterion'].replace(R('B'),'No imaging data are used.').replace('an expected value is missed','the expected count is missed')
def null(id,st,src,q,names,k,rd,extra=''):
    claim(id,st,src,q,data='with_inputs',criterion='A claim of absence, judged on the paper\'s test. '+SC+f'Outcomes {names}. Reproduced when none of the {k} specifications has a significant age effect, not reproduced when any does. The number that are significant, and the median and range of the age coefficients, are given either way. '+extra+rd)
null('fig6-no-age-effect-bart-pumps','Age has no effect on adjusted pumps over both reward balloons or over linear balloons.',
 'Discussion, Summary of results and implications, paragraph 1; '+P2,
 'we found no robust age effects on risk-taking behavior in the BART','adjusted average pumps over both balloons and over linear balloons',64,
 'Readings E1 of the header are run; they bear on both balloons together only.','The paper reports age effects for the exponential balloons alone (fig6-age-exponential-pumps), and the 58 positive effects of Table 1 leave none for these two outcomes. ')
null('fig6-no-age-effect-immediate-choice','Older adults did not choose the immediate option less often than younger participants.',S+'paragraph 1; Figure 6',
 'older adults did not take the immediate option less often than younger participants','proportion of immediate choices',32,'Readings E3 of the header are run; (b) is the one worded in the Results and decides if they differ.')
null('fig6-no-age-effect-immediacy','Age has no effect on activation for immediate against delayed options in any of the four regions.',S+'paragraph 1; Figure 6',
 'nor did we find evidence for neural activation differences in the four regions of interest for the immediacy contrast','nacc_imm, ains_imm, mpfc_imm and thal_imm',128,R('C')+' (a) of each decides if they differ.')
null('fig6-no-age-effect-nacc-dd','Age has no effect on nucleus accumbens activation during delay discounting, which suggests preserved reward sensitivity.',S+'paragraph 1; Figure 6',
 'we found no effect of age on nucleus accumbens activation differences, suggestive of preserved reward sensitivity during delay discounting','nacc_imm and nacc_del',64,R('C')+' (a) of each decides if they differ.')
null('fig6-no-age-effect-nacc-parametric','Age affects nucleus accumbens activation in the average but not in the parametric contrast of reward against control balloons.',
 'Discussion, Summary of results and implications, paragraph 3; Figure 6',
 'we only found negative effects of age on nucleus accumbens activation for the average but not the parametric contrast analysis of reward versus control balloons','nacc_par',32,R('B')+' (a) of each decides if they differ.','The effect in the average contrast is judged in fig6-age-nacc-average. ')
null('fig6-no-age-effect-thalamus','Age has no effect on thalamus activation in any contrast.',P2,
 'Regardless of contrast, we found no associations between age and thalamus activation differences','thal_avg, thal_par, thal_lex, thal_imm and thal_del',160,'Readings B1, B2, C1 and C2 of the header are run; (a) of each decides if they differ.','The sentence closes the paragraph on the BART but says "regardless of contrast", and Table 1 leaves no significant thalamus effect in either task; the three BART contrasts alone are shown as a variant. ')
claim('fig6-outcome-matters-more-than-covariates',
 'The choice of outcome (task, contrast and region) seems to change the estimated age effect more than the choice of covariates.',
 S+'paragraph 3; Figure 6',
 'operationalization—that is, how we assess individual differences in uncertainty-based decisions—seems to play a potentially larger role than the inclusion or exclusion of different covariates',
 data='with_inputs',depends_on=['table1-significant-effects'],
 criterion=SC+'The paper judges this by eye from Figure 6 and names no measure, so the measure is open. The readings its text allows are (a) the spread of the age coefficients over the 24 outcomes, averaged over covariate sets, against their spread over the 32 covariate sets, averaged over outcomes (standard deviations); (b) the same comparison for the share of significant specifications. Reproduced when the spread over outcomes is larger under both. If they differ, the outcome rests on an assumption or is blocked as methods_underspecified.')

class D(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, False) if False else super().increase_indent(flow, indentless)
for c in C:
    for f in ('statement','criterion','source'):
        if f in c and ': ' in c[f]: c[f]=c[f].replace(': ',', ') if f!='source' else c[f]
doc=dict(schema_version=2,dataset=dict(archive='openneuro',id='ds004711'),paper='doi:10.3758/s13415-022-01060-6',claims=C)
open(sys.argv[1],'w').write(HEAD+yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=96))
E
python $TMPDIR/gen.py claims/tisdall-2023.yaml
python tools/claims_check.py claims/tisdall-2023.yaml paper/10.3758-s13415-022-01060-6.txt
echo ---; python tools/claims_check.py claims/tisdall-2023.yaml paper/10.3758-s13415-022-01060-6.txt $TMPDIR/supp_mu.txt
grep -n -i "—\|rather" claims/tisdall-2023.yaml; grep -c "" claims/tisdall-2023.yaml; for f in quote inferred statistics criterion expected; do echo $f $(grep -c "^  $f:" claims/tisdall-2023.yaml); done
git log --stat -3 -- claims | head -5; grep -L "^dataset:" claims/*.yaml | wc -l; grep -l "^dataset:" claims/*.yaml | wc -l; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open('gen.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
r("dataset=dict(archive='openneuro',id='ds004711'),","")
r("operationalization—that is, how we assess individual differences in uncertainty-based decisions—seems to play","operationalization ... seems to play")
r("'B1 and B2' if m=='B' else 'B2' if m=='B2'","'B1 and B2' if m in ('B','B2')")
r("Reading B2 of the header is run both ways.","Readings B1 and B2 of the header are run.")
r("and whether ventromedial prefrontal cortex is higher for linear balloons at p < 0.001 uncorrected, as the paper reports.","and whether ventromedial prefrontal cortex is higher for linear balloons at p < 0.001 uncorrected, as the paper reports. Readings B1 and B2 of the header are run; (a) of each is the one the main text supports and decides if they differ.")
r("ﬁ","fi"); r("ﬀ","ff")
open('gen.py','w').write(s)
E
cd 
python $TMPDIR/gen.py claims/tisdall-2023.yaml
P=paper/10.3758-s13415-022-01060-6.txt
python tools/claims_check.py claims/tisdall-2023.yaml $P
python tools/claims_check.py claims/tisdall-2023.yaml $P $TMPDIR/supp_mu.txt
grep -n -i "—\|rather" claims/tisdall-2023.yaml; sed -n '128,330p;560,720p' claims/tisdall-2023.yaml; grep -c "data: with_inputs" claims/tisdall-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/tisdall-2023.yaml` with 38 claims. It passes the schema, and every quote was checked, though five of them only against text I extracted from the supplement PDF. Nothing was committed.

**Text read**
- **Main text:** version of record from PubMed Central (PMC10390623). It has no PDF, so I read Figures 3 to 6 from their legends and the Results.
- **Supplement:** MOESM1, Appendices A and B, supplied only as a PDF. I also viewed Figures B5 and B6 as images.
- **Code:** the five R scripts on OSF `fwezy` (version 1, 2022-12-12). I did not open the data tables or the codebook there, or look at the dataset.

**Claims**

| | Count |
|---|---|
| Claims | 38 |
| With quotes | 38 |
| With statistics | 8 |
| With expected values | 22 |
| With criteria | 38 |
| Marked `with_inputs` | 19 |

Five group-map quotes (`figb5-*`) come from the supplement. `claims_check.py` reports them as not found against the main `.txt` alone. It reports 0 problems when the text extracted from the PDF is added as a second file. The file's opening comment says so.

**Details the paper leaves open, with the readings named**
- **BART model:** whether pump number is demeaned over all displays of a balloon type or within each trial; whether the two runs are joined as one session or modelled as two.
- **Delay discounting model:** one model with four onset vectors, or a model per contrast; whether the removed 4 v 6 week trials are modelled as no interest or left out.
- **Task indices:**
  - adjusted pumps pooled over trials, or averaged over the two balloon types
  - total pumps with or without the exploding pump
  - trials without a response in or out of the denominator
  - BART reaction time with or without cash-out choices
- **Earnings:** recorded by the task, or computed from the supplement's equations. The equations give about 3.7 CHF for linear balloons, not the printed 7.00.
- **Correlations:** pairwise cases (Methods) or complete cases, n = 168 (the code for Figure B6).
- **Parametric group map:** the sign in ventromedial prefrontal cortex; the text suggests an increase, the figure shows a decrease.
- **Outcome against covariates:** the paper names no measure for this comparison, so two readings are given.
- **Standard choices:** slice reference, voxel size, SPM defaults, explosion duration, motion parameters for delay discounting, and mask resampling.

**Contradiction in the paper**
- The Results call the age effect on medial prefrontal cortex for linear against exponential balloons positive. The Discussion, Figure B6 and the Table 1 counts make it negative, so I fixed it as negative and recorded the contradiction.

**Missing from the paper**
- There is no code for task scoring, SPM preprocessing, first-level models, region extraction or group maps.
- There is no coordinate table for the group maps.
- The covariates (education, income, numeracy, working memory) are on OSF `fwezy`. The same table also holds the paper's own outcome values, so the file says to take only covariates from it.

## End of run

30 turns, 5 minutes, $2.19 at API prices, result: success.
