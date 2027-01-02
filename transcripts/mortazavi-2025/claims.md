# mortazavi-2025 · claims · run 53313457740

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n "^#" docs/protocol.md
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-pnasnexus-pgaf204.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/mortazavi-2025.yaml; cat tools/claims_check.py | head -150; grep -l "^  datasets:" claims/*.yaml | head -3; grep -rn "ds006105\|ds006108" --include=* . -l | head
```

```
total 80
drwxr-xr-x  2 runner runner  4096 Jan  2 15:08 .
drwxr-xr-x 20 runner runner  4096 Jan  2 15:08 ..
-rw-r--r--  1 runner runner 71717 Jan  2 15:08 10.1093-pnasnexus-pgaf204.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/pnasnexus/pgaf204
title: Deconstructing neural predictors of risky choice
datasets:
- archive: openneuro
  id: ds006105
  relation: primary
- archive: openneuro
  id: ds006108
  relation: primary
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
[... 133 more lines not kept]
```

**Agent**

The supplement isn't under `paper/`. I'll check how the registry records that, and how earlier reader runs handled it, before deciding whether the stop rule applies.

**Agent calls Bash**

```bash
grep -n -B3 -A25 "pgaf204" papers/manifest.yaml | head -80; cat papers/match/openneuro-ds00610{5,8}.yaml; cat transcripts/match/openneuro-ds006105/paper-match-report.md transcripts/match/openneuro-ds006108/paper-match-report.md; grep -n -A12 "ds006105\|ds006108" targets/openneuro.json | head -60
```

```
6754-    pdf: false
6755-    supplements: 1
6756-  openneuro-ds006105:
6757:  - doi: 10.1093/pnasnexus/pgaf204
6758-    status: stored
6759-    version: as served by PubMed Central
6760-    source: PubMed Central (PMC12230699, JATS)
6761-    pdf: false
6762-    supplements: 0
6763-  openneuro-ds006108:
6764:  - doi: 10.1093/pnasnexus/pgaf204
6765-    status: stored
6766-    version: as served by PubMed Central
6767-    source: PubMed Central (PMC12230699, JATS)
6768-    pdf: false
6769-    supplements: 0
6770-  openneuro-ds006136:
6771-  - doi: 10.1016/j.neuroimage.2026.121718
6772-    status: stored
6773-    version: as served by PubMed Central
[... 147 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "supplement[a-z ]* \(was\|is\|were\|are\) not\|without the supplement\|supplement.*not \(read\|available\|under\)" claims/*.yaml | wc -l; for f in $(grep -il "supplement.*not \(read\|available\|under\|supplied\)" claims/*.yaml | head -12); do echo "== $f"; head -40 $f | grep -i -A3 supplement | head -12; done; grep -rn -i "supplement" docs/*.md docs/agents/*.md | grep -v "^docs/protocol.md" | head -40; ls papers tools
```

```
106
== claims/aimon-2019.yaml
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
# supplied. The reference list is empty in the extracted text, so reference 26 (the two-photon data
== claims/aksenov-2026.yaml
# supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso
# regression) is not under paper/ and was not read. Only one finding rests on it (Figure
# S4, claim figs4-no-total-synchronization), and the main text states that finding; its
# statistics are not in the main text.
== claims/allen-2026.yaml
# extracted text with the main text, Methods, figure legends and the one supplement PDF
# (Supplementary Figures 1 to 5 and Supplementary Tables 1 to 5). Figure pages 3, 7, 8, 9 and 10
# of the PDF were opened only to read the significance letters of Figures 1B to 1F, 2D and 2H and
# the axes of Figure 3C and 3D. The supplementary data files the Methods name ("Supplementary
# data: DET Results" and "GSEA results") are not under paper/; only the claim
# chronic-nachr-subunits-down rests on them.
#
--
[... 170 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 40 -o /dev/null -w "%{http_code}\n" "https://api.osf.io/v2/nodes/fvd69/files/?view_only=d84508a56bcb42468f80a720fdd68192"; curl -sS -m 40 "https://api.osf.io/v2/nodes/fvd69/files/osfstorage/?view_only=d84508a56bcb42468f80a720fdd68192" | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,sys
V="view_only=d84508a56bcb42468f80a720fdd68192"
def go(u,d=0):
    while u:
        j=json.load(urllib.request.urlopen(u,timeout=60))
        for f in j['data']:
            a=f['attributes'];print(a['materialized_path'],a['size'],a['date_modified'],a['extra'].get('hashes',{}).get('md5'),f['links'].get('download',''))
            if a['kind']=='folder': go(f['relationships']['files']['links']['related']['href'],d+1)
        u=j['links'].get('next')
for i in ("657a2c469116290150bd0a02","68fbfcb7fba3e2b29649789c"):
    go(f"https://api.osf.io/v2/nodes/fvd69/files/osfstorage/{i}/?{V}")
E
python3 -I $TMPDIR/ls.py
```

```
/Code/behavioral_analyses.Rmd 17688 2024-07-25T17:44:16.565962 336a6eb3df0056d3bb1b117b3b093d0f https://osf.io/download/jcena/?view_only=d84508a56bcb42468f80a720fdd68192
/Code/plot_VOItimecourses.Rmd 17475 2024-07-25T17:44:30.274165 4d7490df053e1dad4235ac0e8fd0a445 https://osf.io/download/h3ds7/?view_only=d84508a56bcb42468f80a720fdd68192
/Code/predictChoice.Rmd 6347 2024-07-25T17:44:52.734782 989f6bcea8247bed69a2bb55dddd43a5 https://osf.io/download/2xf6u/?view_only=d84508a56bcb42468f80a720fdd68192
/Code/individual_difference_analyses.Rmd 10830 2024-07-25T18:39:22.057141 e5395cb11b08954c071a934b269d57a3 https://osf.io/download/n98sg/?view_only=d84508a56bcb42468f80a720fdd68192
/Manuscript/lm25pnasn.pdf 5882769 2025-10-24T22:25:14.071963 5f1ce97584510258808707da6568af53 https://osf.io/download/fpev5/?view_only=d84508a56bcb42468f80a720fdd68192
/Manuscript/pgaf204_supplementary_data.docx 64578168 2025-10-24T23:17:20.656722 ad85303cc17b0ef35718dbbe41cf5790 https://osf.io/download/atc5r/?view_only=d84508a56bcb42468f80a720fdd68192
```

**Agent**

The paper's own OSF project has the supplement, the article PDF and all the analysis code. I'll download them to a temp directory.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf && V="view_only=d84508a56bcb42468f80a720fdd68192"; O=$TMPDIR/osf
for p in jcena:behavioral_analyses.Rmd h3ds7:plot_VOItimecourses.Rmd 2xf6u:predictChoice.Rmd n98sg:individual_difference_analyses.Rmd fpev5:main.pdf atc5r:supp.docx; do curl -sSL -m 600 -o $O/${p#*:} "https://osf.io/download/${p%%:*}/?$V"; done
md5sum $O/*; which pandoc pdftotext libreoffice
cat > $TMPDIR/docx.py <<'E'
import zipfile,sys
import xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
z=zipfile.ZipFile(sys.argv[1]);r=E.fromstring(z.read('word/document.xml'))
def t(p): return ''.join((x.text or '') if x.tag==W+'t' else ('\t' if x.tag==W+'tab' else '') for x in p.iter() if x.tag in(W+'t',W+'tab'))
def walk(b):
    for c in b:
        if c.tag==W+'p':
            s=t(c)
            if any('drawing' in x.tag or 'pict' in x.tag for x in c.iter()): s='[IMAGE] '+s
            if s.strip(): print(s)
        elif c.tag==W+'tbl':
            print('<TABLE>')
            for row in c.iter(W+'tr'): print(' | '.join(' '.join(t(p) for p in ce.iter(W+'p')) for ce in row.findall(W+'tc')))
            print('</TABLE>')
        elif c.tag==W+'sdt': walk(c.find(W+'sdtContent'))
walk(r.find(W+'body'))
print([ (i.filename,i.file_size) for i in z.infolist() if 'media' in i.filename])
E
python3 -I $TMPDIR/docx.py $O/supp.docx > $O/supp.txt; wc $O/supp.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat $TMPDIR/osf/supp.txt | cut -c1-3000 | head -c 29500
```

**Agent calls Bash**

```bash
cat $TMPDIR/osf/supp.txt | cut -c1-3000 | tail -c +29501
```

```
[IMAGE]  
Supplementary Information for
Deconstructing neural predictors of risky choice
Leili Mortazavi, Charlene C. Wu, Elnaz Ghasemi, & Brian Knutson*
Department of Psychology, Stanford University, Stanford, CA, 94305, United States of America
*Corresponding author: Brian Knutson
Email:  [removed: an e-mail address]
This PDF file includes:
Figures S1 to S12 
Tables S1 to S13 
Supplemental methods
[IMAGE] 
Fig. S1. Behavioral results for the skewed gambling and replication samples. (a) & (b). Percent choice of each gamble type. Gray lines connect each individual’s choices across gamble types. (c) & (d). Response times for each gamble type. After observing the gambles for the first 2 seconds of each trial, response prompts appeared beside each option and remained on the screen for 4 seconds. Response times were calculated relative to response prompt onsets. Comparisons indicated a significant main effect of gamble type on response time in original but not the replication sample (original: F(2,148)=5.48, p=.005 sphericity corrected; replication: F(2,62)=0.96, p=.39 sphericity corrected), such that individuals responded faster on symmetric versus positively skewed gambles (t(74)=–3.40, p=.001 uncorrected; p=.003 Bonferroni corrected; all other ts >–1.9 , ps > .19). (e) & (f) Distributions of total task earnings.   
[IMAGE] 
Original (N=75) & Replication (N=32)
Generalization 1 (N=15)
Generalization 2 (N=108)
Fig. S2. Task trial structure and timing for each sample. (a) The Skewed Gambles Task used in the original and replication samples included a 2-second pre-choice period before the left or right response prompt appeared. Brain activity during this pre-choice period was used in all analyses to temporally predict subsequent choice. (b) & (c) The Mixed Gambles Task used in the two generalization samples presented the gamble at the beginning of the trial, after which subjects could immediately respond. Therefore, the trial structure of the Mixed Gambles tasks did not allow cl
[... 360 more lines not kept]
```

```
ioral | Self-reported
Predictors | Estimates | std. Error | Statistic | p | Estimates | std. Error | Statistic | p | Estimates | std. Error | Statistic | p | Estimates | std. Error | Statistic | p
(Intercept) | 0.13(-1.6 – 1.9) | 0.88 | 0.15 | 0.882 | 3.32(-1.8 – 8.5) | 2.58 | 1.29 | 0.203 | 2.53(-0.7 – 5.8) | 1.62 | 1.56 | 0.124 | 6.63(-0.7 – 14.0) | 3.67 | 1.80 | 0.076
AIns (negative skew) | -12.52 *(-23.9 – -1.2) | 5.69 | -2.20 | 0.031 | -13.3*(-24.5 – -2.0) | 5.62 | -2.36 | 0.021 | -15.01 *(-26.5 – -3.5) | 5.78 | -2.60 | 0.012 | -11.81 *(-23.0 – -0.7) | 5.58 | -2.11 | 0.038
NAcc (negative skew) | 0.74(-9.6 – 11.1) | 5.17 | 0.14 | 0.886 |  |  |  |  |  |  |  |  |  |  |  | 
MPFC (negative skew) | -8.29 *(-16.1 – -0.5) | 3.92 | -2.12 | 0.038 |  |  |  |  |  |  |  |  |  |  |  | 
Sex (M vs. F) |  |  |  |  | -0.70(-2.7 – 1.3) | 1.02 | -0.68 | 0.496 |  |  |  |  |  |  |  | 
Education (years) |  |  |  |  | -0.11(-0.5 – 0.2) | 0.17 | -0.67 | 0.505 |  |  |  |  |  |  |  | 
% risky choice |  |  |  |  |  |  |  |  | -1.90(-7.8 – 4.0) | 2.95 | -0.65 | 0.521 |  |  |  | 
% risky choice (negative skew) |  |  |  |  |  |  |  |  | -0.60(-3.7 – 2.5) | 1.55 | -0.39 | 0.700 |  |  |  | 
Risk aversion |  |  |  |  |  |  |  |  |  |  |  |  | -0.96 *(-1.8 – -0.1) | 0.44 | -2.15 | 0.036
Investment approach |  |  |  |  |  |  |  |  |  |  |  |  | -0.81(-2.7 – 1.1) | 0.94 | -0.86 | 0.392
% cash (windfall)  |  |  |  |  |  |  |  |  |  |  |  |  | 0.72(-1.9 – 3.3) | 1.29 | 0.56 | 0.581
Assets | 0.46 ***(0.3 – 0.7) | 0.09 | 4.88 | <0.001 | 0.43***(0.2– 0.6) | 0.10 | 4.25 | <0.001 | 0.43 ***(0.2 – 0.6) | 0.10 | 4.56 | <0.001 | 0.38 ***(0.2 – 0.6) | 0.10 | 3.79 | <0.001
Observations | 71 | 71 | 71 | 70
R2 / R2 adjusted | 0.326 / 0.285 | 0.290 / 0.247 | 0.293 / 0.251 | 0.329 / 0.277
AIC | 384.395 | 388.085 | 387.760 | 381.073
log-Likelihood | -186.198 | -188.043 | -187.880 | -183.536
* p<0.05   ** p<0.01   *** p<0.001
</TABLE>
[... 252 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat predictChoice.Rmd; echo =======; cat individual_difference_analyses.Rmd
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat behavioral_analyses.Rmd
```

````
---
title: "predict choice"
author: "Leili Mortazavi"
date: "02/20/2023"
output: html_document
---


```{r packages}
library(readr)
library("modelsummary")    
library(sjPlot)           # for making a nice table out of model outputs
library(sjmisc)           # for making a nice table out of model outputs
library(sjlabelled)       # for making a nice table out of model outputs
# install.packages("webshot")
library(webshot)          # for converting the output of the model to png
library(tidyverse)
library(lme4)
library(ggpubr)           # for stat_cor()
library(sysfonts)         # for importing font
[... 493 more lines not kept]
````

````
---
title: 'analysis of behavioral data across original and replication datasets'
author: "Leili Mortazavi"
date: "12/23/2022"
output: pdf_document
---


```{r packages}
library(lme4)
library(ez)
# install.packages("see")
library(see)
library(ggpubr)
library(showtext)
library(tidyverse)
```

```{r setup, include = FALSE}
knitr::opts_chunk$set(warning=FALSE, message=FALSE)
[... 504 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat plot_VOItimecourses.Rmd
```

````
---
title: 'plot timecourses'
author: "Leili & Elnaz"
date: "1/21/2023"
output: pdf_document
---

```{r packages}
library(tidyverse)
library(reshape2)   # for adding a shape to the plot
library(ggpubr)     # for adding correlation coefficients and p-values to the plot
library(ez)
library(lme4)
library(showtext)
```


```{r set plot theme}
theme_set(theme_classic() + 
            theme(text = element_text(family = "Arial"),
[... 382 more lines not kept]
````

**Agent calls Bash**

```bash
which pdftoppm mutool gs convert; python3 -c "import fitz" 2>&1; python3 -c "import pypdf" 2>&1; python3 -c "import PIL; print('pil')" 2>&1; which uv pip
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL; print('pil')
    ^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/main.pdf",
 "pages": "3-9"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uvc; uv venv -q $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python pymupdf pillow && cat > $TMPDIR/pdf.py <<'E'
import fitz,sys,io,zipfile
from PIL import Image
O=sys.argv[1]
d=fitz.open(O+'/main.pdf'); print(len(d))
t='\n'.join(f'##PAGE {i+1}\n'+p.get_text() for i,p in enumerate(d)); open(O+'/main.txt','w').write(t)
for i,p in enumerate(d):
    if i<11: p.get_pixmap(dpi=130).save(f'{O}/p{i+1}.png')
z=zipfile.ZipFile(O+'/supp.docx')
for n in z.namelist():
    if 'media' in n:
        im=Image.open(io.BytesIO(z.read(n))).convert('RGB'); im.thumbnail((1500,1500)); im.save(O+'/s_'+n.split('/')[-1].split('.')[0]+'.png'); print(n,im.size)
E
$TMPDIR/v/bin/python -I $TMPDIR/pdf.py $TMPDIR/osf; grep -n "centered on MNI\|y = \|37, y\|Code\|accuracy" -A2 $TMPDIR/osf/main.txt | head -80; grep -n "Fig\. [1-5]\.\|##PAGE" $TMPDIR/osf/main.txt
```

```
/tmp/claude-1001/v/lib/python3.13/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
15
word/media/image17.jpeg (495, 1500)
word/media/image1.png (991, 252)
word/media/image2.tiff (1457, 1093)
word/media/image3.png (1304, 1464)
word/media/image4.tiff (1430, 799)
word/media/image5.tiff (1430, 797)
word/media/image6.tiff (1500, 1384)
word/media/image7.tiff (1500, 1384)
word/media/image8.tiff (1500, 1385)
word/media/image9.png (1125, 1500)
word/media/image10.tiff (1500, 1124)
word/media/image16.png (1114, 1114)
word/media/image11.tiff (1373, 897)
word/media/image13.tiff (1500, 1125)
word/media/image14.tiff (1431, 1256)
word/media/image15.jpeg (1429, 1071)
word/media/image12.tiff (1388, 914)
[... 74 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/p9.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat claims/anderson-2025.yaml | head -150; python3 - <<'E'
import json
s=json.load(open('schemas/claims.schema.json')); print(json.dumps(s,indent=0)[:9000])
E
ls $TMPDIR/osf; sed -n 200,232p $TMPDIR/osf/main.txt
```

```
# Claims for "Sensorimotor integration enhances temperature stimulus processing" (2025), PLOS
# Computational Biology, doi:10.1371/journal.pcbi.1013134, tested on DANDI:000888, 000889, 000485
# and 000486.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record, paper/10.1371-journal.pcbi.1013134.txt (PubMed Central
# PMC12151342, JATS XML flattened), with main text, figure legends, Methods and the legends of S1 and
# S2 Figs. Its supplement section, and the PDF under paper/, hold a reviewer's report, which is not
# used. The flattened text drops the equations and the Data Availability statement, so both were read
# in the JATS XML of the same article (Europe PMC). Figures 1 to 4 and S1 and S2 Figs were opened at
# the publisher; a value read from a figure by eye is marked as such.
#
# Seen of the datasets: titles, descriptions, version identifiers and, in the same archive listing,
# the asset counts (52, 52, 37 and 36). No file name, file or data was opened.
#
# Datasets, from the Data Availability statement. Main Plaid experiments 000888, main Replay
# experiments 000889, Plaid hyperparameter set 000485, Replay hyperparameter set 000486. It cites version
# 0.241014.2127 of each of the four. The analysis
# code reads the lab's raw files and not the NWB files; the raw files are at Zenodo
[... 552 more lines not kept]
```

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/v/bin/python scipy; $TMPDIR/v/bin/python -I - <<'E'
from scipy.stats import t,chi2
for n,x,d in [("orig nacc",9.84,74),("orig mpfc",5.32,74),("rep nacc",4.90,31),("rep mpfc",3.66,31),("g1 nacc",4.86,14),("g1 mpfc",4.23,14),("g2 nacc",3.8,107),("g2 mpfc",3.14,107),("skew o",4.18,74),("skew r31",1.68,31),("skew r74",1.68,74),("pn o",4.34,74),("pn r",3.81,31),("pn r74",3.81,74),("symneg",3.64,74),("sympos",2.39,74),("ains",1.19,74),("debt",2.41,68),("asset",.98,68)]:
    p=t.sf(x,d); print(n,*(f"{k}x1s={p*k:.3g}" for k in(1,2,3,6)),"2s=%.3g 2sx3=%.3g"%(2*p,6*p))
E
python3 - <<'E'
import json,urllib.request
for i,v in(("ds006105","1.0.1"),("ds006105","1.0.0"),("ds006108","1.0.0")):
    q={"query":'{snapshot(datasetId:"%s",tag:"%s"){description{Name Authors} readme}}'%(i,v)}
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps(q).encode(),{"Content-Type":"application/json"})
    try: print(i,v,json.dumps(json.load(urllib.request.urlopen(r,timeout=60)),indent=0)[:3500])
    except Exception as e: print(i,v,e)
E
python3 - <<'E'
import yaml,glob
k=0
for f in sorted(glob.glob('claims/*.yaml')):
    d=yaml.safe_load(open(f))
    if not any('datasets' in c for c in d['claims']): continue
    e=[c for c in d['claims'] if c.get('data')=='elsewhere']
    n=[c['id'] for c in d['claims'] if 'datasets' not in c and c.get('data')!='elsewhere']
    print(f,len(d['claims']),'elsewhere with ds',sum('datasets' in c for c in e),'without',sum('datasets' not in c for c in e),[c['where'][:80] for c in e[:2]],'non-elsewhere w/o ds',n[:3])
    k+=1
    if k>25: break
E
grep -n "datasets\b\|elsewhere" tools/entry.py tools/paper_records.py | head -30
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/s_image3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/s_image10.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/s_image9.png"
}
```

```
orig nacc 1x1s=2.19e-15 2x1s=4.39e-15 3x1s=6.58e-15 6x1s=1.32e-14 2s=4.39e-15 2sx3=1.32e-14
orig mpfc 1x1s=5.32e-07 2x1s=1.06e-06 3x1s=1.6e-06 6x1s=3.19e-06 2s=1.06e-06 2sx3=3.19e-06
rep nacc 1x1s=1.43e-05 2x1s=2.86e-05 3x1s=4.29e-05 6x1s=8.58e-05 2s=2.86e-05 2sx3=8.58e-05
rep mpfc 1x1s=0.000465 2x1s=0.00093 3x1s=0.0014 6x1s=0.00279 2s=0.00093 2sx3=0.00279
g1 nacc 1x1s=0.000126 2x1s=0.000252 3x1s=0.000379 6x1s=0.000757 2s=0.000252 2sx3=0.000757
g1 mpfc 1x1s=0.00042 2x1s=0.00084 3x1s=0.00126 6x1s=0.00252 2s=0.00084 2sx3=0.00252
g2 nacc 1x1s=0.00012 2x1s=0.000241 3x1s=0.000361 6x1s=0.000722 2s=0.000241 2sx3=0.000722
g2 mpfc 1x1s=0.00109 2x1s=0.00218 3x1s=0.00328 6x1s=0.00655 2s=0.00218 2sx3=0.00655
skew o 1x1s=3.95e-05 2x1s=7.9e-05 3x1s=0.000118 6x1s=0.000237 2s=7.9e-05 2sx3=0.000237
skew r31 1x1s=0.0515 2x1s=0.103 3x1s=0.155 6x1s=0.309 2s=0.103 2sx3=0.309
skew r74 1x1s=0.0486 2x1s=0.0972 3x1s=0.146 6x1s=0.292 2s=0.0972 2sx3=0.292
pn o 1x1s=2.22e-05 2x1s=4.45e-05 3x1s=6.67e-05 6x1s=0.000133 2s=4.45e-05 2sx3=0.000133
pn r 1x1s=0.000309 2x1s=0.000618 3x1s=0.000926 6x1s=0.00185 2s=0.000618 2sx3=0.00185
pn r74 1x1s=0.000142 2x1s=0.000285 3x1s=0.000427 6x1s=0.000855 2s=0.000285 2sx3=0.000855
symneg 1x1s=0.000251 2x1s=0.000502 3x1s=0.000753 6x1s=0.00151 2s=0.000502 2sx3=0.00151
sympos 1x1s=0.0097 2x1s=0.0194 3x1s=0.0291 6x1s=0.0582 2s=0.0194 2sx3=0.0582
ains 1x1s=0.119 2x1s=0.238 3x1s=0.357 6x1s=0.714 2s=0.238 2sx3=0.714
debt 1x1s=0.00933 2x1s=0.0187 3x1s=0.028 6x1s=0.056 2s=0.0187 2sx3=0.056
asset 1x1s=0.165 2x1s=0.331 3x1s=0.496 6x1s=0.992 2s=0.331 2sx3=0.992
ds006105 1.0.1 {
[... 118 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'PY'
import yaml,re
HEAD='''# Claims for Mortazavi, Wu, Ghasemi & Knutson (2025), "Deconstructing neural predictors of risky
# choice", PNAS Nexus 4(7), doi:10.1093/pnasnexus/pgaf204, tested on OpenNeuro ds006105 and ds006108.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (version pilot-21, Reader).
#
# Text read. The version of record, paper/10.1093-pnasnexus-pgaf204.txt (PubMed Central PMC12230699,
# JATS flattened), with main text, Methods, Tables 1 and 2 and figure legends. The supplement was not
# under paper/. It was read from the OSF project the paper links (osf.io/fvd69, folder Manuscript,
# pgaf204_supplementary_data.docx, md5 ad85303cc17b0ef35718dbbe41cf5790), with Figures S1 to S12,
# Tables S1 to S13 and Supplemental Methods. The article PDF there (lm25pnasn.pdf, md5
# 5f1ce97584510258808707da6568af53) was opened for Figures 2 to 5. Quotes are all from the main text.
#
# Code read. The same OSF project, folder Code, files dated 2024-07-25 (OSF has no commits; md5 given).
# behavioral_analyses.Rmd (336a6eb3df0056d3bb1b117b3b093d0f), plot_VOItimecourses.Rmd
# (4d7490df053e1dad4235ac0e8fd0a445), predictChoice.Rmd (989f6bcea8247bed69a2bb55dddd43a5) and
# individual_difference_analyses.Rmd (e5395cb11b08954c071a934b269d57a3). They start from a table of VOI
# time courses. No code for preprocessing, whole-brain regression, SVM-RFE, the ACC analysis, the
# t-tests on VOI activity or the regressions of Tables S6 to S11 is there. The code predates the
# paper's final models (predictChoice.Rmd fits NAcc, AIns and their interaction, without MPFC).
# The OSF folder Data was not opened or listed.
#
# Seen of the datasets: title and README of each, and the registry's match notes (75 subjects each, same
# file counts and sizes). No file was opened. Data Availability cites ds006105 version 1.0.0 for the
# original sample. Both READMEs describe the same thing, the original sample of 75 on this task, so the two
# look like two deposits of one sample. Claims on the original sample name both. The subjects are to be
# counted once; ds006105 is the one the paper cites, and ds006108 a second copy if the contents agree.
#
# Data the paper used.
# Original sample, n = 75 right-handed adults (25 women, 50 men, 26.31 +/- 7.05 years), from two groups of 27
#   and 48, after exclusion of 8 for head motion and 1 for making no risky choice. Skewed Gambles Task, one
#   run, 72 trials, 24 of each gamble type, all of expected value 0. Negatively skewed (25% -5.25, 75%
#   +1.75), symmetric (50% +/-3.05), positively skewed (25% +5.25, 75% -1.75). Trial (Fig. S2) of 2 s gamble
#   and safe option one above the other, 4 s response period with left and right prompts, 2 s outcome, 2 to
#   6 s interval. GE 3T, TR 2 s, TE 25 ms, 2.9 mm isotropic, 46 slices. Variables used are choice, gamble
#   type, gamble position (top or bottom), button (left or right), outcome, response time, running total.
# Replication sample, n = 32, same task (Leong et al. 2016). No raw data deposit is named. Its behavioral and VOI
#   data are at OSF fvd69 (Data Availability; the code selects it as dataset "Replication").
# Generalization sample 1, n = 15 of 16 (one missed over 30% of trials), Mixed Gambles Task, OpenNeuro ds000005
#   version 00001. Generalization sample 2, n = 108 (54 equal range, 54 unequal range), ds001734 version 1.0.4.
# Questionnaire on assets and debt, 71 subjects of the original (59) and replication (12) samples, OSF fvd69.
#
# SHARED METHODS, cited in the criteria by letter.
#
# (P) Preprocessing. Methods, Neuroimaging data preprocessing. AFNI 19.3.08. First six volumes (12 s) dropped,
#   slice timing and motion correction, 4 mm FWHM smoothing, conversion to percent signal change over
#   the scan, high-pass filter at 90 s (0.011 Hz), alignment to the T1 and to the MNI template
#   mni_icbm152_t1_tal_nlin_asym_09a at 2.9 mm. Registrations were adjusted by hand where needed, which cannot
#   be repeated. Whether the deposited runs still hold the first six volumes, and so how event onsets relate to
#   the first volume, is for the author to establish from the data.
#
# (V) VOI activity. Methods, VOI activity timecourse analyses. Spheres of 8 mm diameter, both hemispheres
#   averaged, at MNI NAcc (+/-12, 12, -7), MPFC (+/-6, 49, -8), AIns (+/-37, 18, -5). The Methods print
#   y = -18 for AIns, which is behind the anterior insula. Figures 3g, 4c and S6 label slices through the
#   NAcc and anterior insula y = -10 to -15 and the frontal pole side y = -50, the AFNI sign convention in
#   which anterior is negative, so -18 is read as 18 mm anterior (reading a). The literal y = -18 with anterior
#   positive is reading (b). Volumes that moved over 0.5 mm from the one before, and values over 3 SD from
#   the subject's mean, are left out.
#   Prechoice activity is the value of the volume 6 s after trial onset (Methods, lag of 6 s; the code keeps
#   time == 6), one value per trial. Averaging the volumes at 6 and 8 s is a variant, as the legend of Figure 2
#   highlights 6 to 8 s. Trials without a response are left out (code, !is.na(gamble)).
#
# (T) VOI t-tests. Methods, Univariate VOI analyses. Mean activity per subject and condition, then a paired
#   t-test over subjects. One-sided in the stated direction and Bonferroni corrected. The number of tests is
#   not stated; the printed P of MPFC (1.6e-6 for t(74) = 5.32) is three times the one-sided P, so three, one
#   per VOI, is used. Alpha 0.05.
#
# (L) Trial-by-trial logistic model. Methods, Multivariate VOI analyses. glmer(gamble ~ 1 + NAcc + MPFC + AIns +
#   (1 | subject), binomial). P from the Wald z of each predictor (Table 2; summary() in predictChoice.Rmd). The
#   Methods also describe comparison with a model holding only the intercepts, which tests all predictors together;
#   dropping one predictor at a time is a variant. Scale of the predictors, which sets the odds ratio, is open.
#   Reading (a), centered on the sample mean and left in percent signal change (code, scale = F). Reading (b), z-scored
#   (Methods, "standardized fits"). Odds ratios are compared with the paper's 95% CI, and the tolerance under
#   `expected` is the distance from the value to the nearer end of that interval.
#
# (G) Whole-brain regression. Methods, Univariate whole-brain analyses. Per subject in native space, seven task
#   regressors (trial onset, choice, outcome as unit regressors; prechoice risky against safe on the first
#   volume; gamble top against bottom on the first two volumes; left against right button on the second or
#   third volume by response time; gain against loss on the fourth volume) and eight controls (six motion, CSF,
#   white matter), convolved with a single gamma function; volumes over 0.5 mm censored. Maps turned to Z,
#   warped to MNI, one-sample tests over subjects (3dttest++ -Clustsim), gray matter mask dilated by two voxels.
#   Clusters of 10 or more face-touching voxels at P < 0.0001 (original) or P < 0.00015 (replication), with two
#   midline voxels left out for the cluster table. Left open are the coordinates of the CSF and white matter
#   spheres and the coding of contrasts on trials without a response or without a gamble outcome.
#   The paper names clusters by atlas label and then by hand. Here a region counts as found when a surviving
#   cluster of the stated sign holds voxels inside the region; for NAcc and MPFC the region is the sphere of (V),
#   for others the AAL label (the paper's atlas). The peaks of Table S1 are compared and reported.
#
# (S) SVM-RFE. Methods, Multivariate whole-brain analyses, and Table S3. LinearSVC with C = 0.0001 on all
#   voxels of the dilated gray matter mask, one pattern per trial at the stated lag, 5% of voxels with the lowest
#   weights removed at each step until 1% remain, leave-one-subject-out cross-validation, classes balanced by
#   random undersampling to the smaller class, accuracy averaged over folds, chance 50%. The accuracy
#   reported is that of the number of voxels that did best (Table S3). Lag 6 s except 4 s for button press. Open,
#   with the readings allowed. Undersampling (a) over the pooled training trials and the test subject's trials
#   separately, or (b) within every subject. Patterns (a) as percent signal change or (b) z-scored per voxel. For
#   gamble position, button and outcome, the volume is (a) the first volume of the phase modeled in (G), or (b)
#   the average of the phase's volumes. Table S3 gives optima of 0.13% and 0.78% of voxels, below the 1% at which the
#   Methods stop, so elimination is continued to 0.1% where those are tested. Maps show the top 30% of voxels
#   over the 75 folds.
#
# (B) Behavior. behavioral_analyses.Rmd. Percent risky choice is the mean of choice (1 risky, 0 safe) over answered
#   trials, per subject, then mean, SD and median over subjects. For the ANOVA and the pairwise tests the code
#   divides the number of risky choices by 72, so a missed trial counts as not risky; the code is followed and the
#   percentage of answered trials is a variant. Repeated-measures ANOVA with ezANOVA, sphericity corrected (readings
#   Greenhouse-Geisser or Huynh-Feldt, as it prints both). Pairwise paired t-tests, two-sided, Bonferroni over three.
#
# (I) Individual differences. Methods, Individual difference analyses. Per subject the mean prechoice activity of
#   the three VOIs, entered together in a linear regression on percent risky choice. "Standardized beta" in
#   the text is the t statistic of the coefficient, as Tables S6 and S7 show (for example MPFC 2.57 under
#   Statistic). Sample is open. Figure 5 and the code for it use the original 75 subjects (reading a), while Tables S6 and
#   S7 give 71 observations, the number of the combined subjects who reported finances (reading b, which needs the
#   replication VOI data and the questionnaire at OSF fvd69). An outcome from the datasets alone is that of reading (a).
#   Percent risky choice over all gambles is the mean of the three gamble types' percentages (code). The Spearman rho
#   in Figure 5 is over the original 75 with a one-sided P; the code computes Pearson for panels d and e, where the legend
#   says Spearman, and the legend is followed.
#
# (F) Finances. Text and individual_difference_analyses.Rmd. Combined 71 subjects, linear regression of total debt or
#   assets (questionnaire items 22 and 15, as category codes) on prechoice VOI activity and the other of the two.
#   "Standardized beta" is again the t statistic.
#
# Alpha is 0.05 throughout (stars of Table 2). Random seeds are not given. Tolerances are 10% of the value unless
# stated. Spreads reported as SD over subjects describe the sample and are not used as tolerances.
#
# Inconsistencies in the paper that bear on the claims. The comparisons of skewed gambles in the replication sample are
# printed with 74 degrees of freedom, though n = 32. The text cites Figure S5 for the AIns skewness result, which is
# in Figure S7. In Table S4 the headings of the second and third models are swapped (the chi-squared values follow from
# the log-likelihoods once they are exchanged). Figure 4c gives 65, 65, 86 and 66% where Table S3 gives 66.2, 64.6, 86.5
# and 67.1%. The text gives P = 0.46 (one-tailed) for NAcc in the model of Table S6, where P is 0.917 (two-tailed).
# Table 1 and the text give the replication sample's ages as up to 65 years, the supplement as up to 85.
'''
D=['openneuro-ds006105','openneuro-ds006108']
OSF='OSF fvd69 (osf.io/fvd69), anonymized behavioral, questionnaire and VOI data of the original and replication samples'
G1='OpenNeuro ds000005 version 00001 (Tom et al. 2007)'
G2='OpenNeuro ds001734 version 1.0.4 (Botvinik-Nezer et al. 2020)'
C=[]
def E(q,v,t=None,u=None):
    d={'quantity':q,'value':v,'tolerance':t if t is not None else round(abs(v)*.1,4)}
    if u: d['unit']=u
    return d
def S(p,test=None,stat=None,rel=None,about=None,corr=None,n=None,ci=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    if p is not None:
        d['p']=p
        if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if ci:d['ci']={'level':.95,'low':ci[0],'high':ci[1]}
    if n:d['n']=n
    return d
def c(id,st,src,q=None,inf=None,crit=None,exp=None,stats=None,where=None,dep=None,nods=False):
    d={'id':id,'statement':st,'source':src}
    if q:d['quote']=q
    if inf:d['inferred']=inf
    if where:d['data']='elsewhere';d['where']=where
    elif not nods:d['datasets']=D
    if dep:d['depends_on']=dep
    if exp:d['expected']=exp
    if stats:d['statistics']=stats
    if crit:d['criterion']=crit
    C.append(d)
P='%'
RB='Results, Individuals show comparable risky choice behavior across tasks, paragraph 1'
RB2=RB[:-1]+'2'
UV='Results, Univariate VOI analyses'
UW='Results, Univariate whole-brain analyses, paragraph '
MV='Results, Multivariate VOI analyses'
MW='Results, Multivariate whole-brain analyses, paragraph '
DS='Results, Neural predictors of risky choice dissociate from sensory and motor processing, paragraph '
ID='Results, Neural predictors of risky choice account for individual differences in risk preference, paragraph '
NORAW=' The raw images of the replication sample are in no deposit the paper names, so the claim rests on data in neither dataset.'
# ---- behavior original
c('fig1c-orig-risky-choice-rate','In the original sample subjects chose the gamble on 62.74% of trials on average (median 65.28%).',RB+'; Figure 1c',
 q='subjects chose gambles on an average of 62.74% of trials in the original sample (SD = 19.07; median = 65.28',
 exp=[E('mean percent risky choice, original sample',62.74,u=P),E('median percent risky choice, original sample',65.28,u=P)],
 crit='Shared method B. Reproduced when mean and median are both within tolerance, partially when one is. The SD (19.07) is reported beside the paper\'s.')
c('figs1a-orig-choice-by-gamble-type','In the original sample symmetric gambles were chosen most often (70.74%), then positively skewed (61.61%), then negatively skewed gambles (55.75%).',RB+'; Figure S1a',
 q='Subjects chose symmetric gambles most often (original: 70.74 ± 25.26 SD, median = 75.00 ... followed by positively skewed gambles (original: 61.61% ± 29.79 SD, median = 66.67 ... and then by negatively skewed gambles (original: 55.75% ± 36.74 SD, median = 66.67',
 exp=[E('mean percent risky choice, symmetric',70.74,u=P),E('mean percent risky choice, positively skewed',61.61,u=P),E('mean percent risky choice, negatively skewed',55.75,u=P)],
 crit='Shared method B, per gamble type. Reproduced when the three means are in the stated order and within tolerance, partially when only the order holds.')
c('orig-gamble-type-anova','Gamble type had a significant main effect on risky choice in the original sample.',RB,
 q='ANOVA indicated a significant main effect of gamble type on risky choice in the original sample and a marginally significant effect in the replication sample (original: F (2,148) = 4.85, P = 0.018 sphericity corrected',
 stats=[S(.018,'repeated-measures ANOVA, main effect of gamble type','F(2,148) = 4.85',corr='sphericity corrected',n='75 subjects')],
 crit='Shared method B (ANOVA). Reproduced when the corrected P is below 0.05 under both sphericity corrections, not reproduced when it is above under both.')
c('orig-symmetric-over-negative','In the original sample symmetric gambles were chosen significantly more often than negatively skewed gambles.',RB,
 q='choice of symmetric gambles significantly exceeded that of negatively skewed gambles in both samples (original: t (74) = 3.64, P = 0.002',
 stats=[S(.002,'paired t-test','t(74) = 3.64',corr='Bonferroni, three comparisons',n='75 subjects')],
 crit='Shared method B (pairwise tests). Reproduced when the symmetric percentage is higher and the corrected P is below 0.05.')
c('orig-symmetric-over-positive-marginal','In the original sample symmetric gambles were chosen marginally more often than positively skewed gambles.',RB,
 q='but marginally exceeded that of positively skewed gambles only in the original sample (original: t (74) = 2.39, P = 0.058',
 stats=[S(.058,'paired t-test','t(74) = 2.39',corr='Bonferroni, three comparisons',n='75 subjects')],
 crit='Shared method B (pairwise tests). The paper sets no bound for "marginally"; it uses the word for P = 0.058 and 0.054. Read as a corrected P from 0.05 to below 0.10, a conventional bound fixed here. Reproduced when symmetric is higher with P in that range, partially when symmetric is higher with P below 0.05, not reproduced otherwise.')
c('orig-positive-vs-negative-no-difference','Choice of positively and negatively skewed gambles did not differ significantly in the original sample.',RB+'; Figure S1',
 q='Choices of positively versus negatively skewed gambles did not significantly differ in either sample ( t < 1.9, P > 0.7',
 stats=[S(.7,'paired t-test','t < 1.9','>',corr='Bonferroni, three comparisons',n='75 subjects')],
 crit='A claim of absence, judged on the paper\'s paired t-test (shared method B). Reproduced when the corrected two-sided P is 0.05 or more. The printed bounds do not fit each other for the original sample (t = 1.9 would give a corrected P near 0.2), so the value of P is reported and does not decide.')
c('figs1c-orig-response-time','In the original sample response time depended on gamble type, with faster responses to symmetric than to positively skewed gambles.','Figure S1c and legend (supplement)',
 inf='Stated only in the legend of Figure S1 in the supplement, which is not in the stored text. It gives the ANOVA and the t-tests.',
 stats=[S(.005,'repeated-measures ANOVA, main effect of gamble type','F(2,148) = 5.48',about='response time by gamble type',corr='sphericity corrected',n='75 subjects'),S(.003,'paired t-test','t(74) = -3.40',about='symmetric against positively skewed',corr='Bonferroni',n='75 subjects')],
 crit='behavioral_analyses.Rmd. Mean response time per subject and gamble type, measured from the onset of the response prompts (legend of Figure S1), then ANOVA and paired t-tests as in shared method B. Reproduced when the corrected ANOVA P is below 0.05 and symmetric is faster than positively skewed with a corrected P below 0.05. Partially reproduced when only one holds.')
# ---- VOI univariate original
def tt(id,st,q,stats,src,cond,**k):
    c(id,st,src,q=q,stats=stats,crit=f'Shared methods P, V and T. {cond} Reproduced when the difference has the stated direction and its corrected one-sided P is below 0.05. The t value is reported beside the paper\'s.'+k.pop('extra',''),**k)
tt('fig2-orig-nacc-before-risky','In the original sample prechoice NAcc activity was higher before risky than before safe choices.','NAcc and MPFC activity was higher prior to risky than safe choices ... in both the original sample (NAcc: t (74) = 9.84, P = 3e−16',[S(3e-16,'paired t-test, one-sided','t(74) = 9.84',corr='Bonferroni',n='75 subjects')],UV+'; Figure 2','NAcc, risky against safe trials.')
tt('fig2-orig-mpfc-before-risky','In the original sample prechoice MPFC activity was higher before risky than before safe choices.','NAcc and MPFC activity was higher prior to risky than safe choices ... MPFC: t (74) = 5.32, P = 1.6e−6, one-sided, Bonferroni corrected',[S(1.6e-6,'paired t-test, one-sided','t(74) = 5.32',corr='Bonferroni',n='75 subjects')],UV+'; Figure 2','MPFC, risky against safe trials.')
c('fig2-orig-ains-univariate-null','In univariate analyses prechoice AIns activity did not significantly predict safe choices.',UW+'3; Figure 2',
 q='Although AIns activity did not significantly predict safe choices (Figs. 2 and S3 ; | t| < −1.19, P > 0.24) in univariate regional and whole-brain analyses',
 stats=[S(.24,'paired t-test','|t| < 1.19 (printed as |t| < -1.19)','>')],
 crit='A claim of absence. Shared methods P and V, and the paired t-test of T for AIns, risky against safe trials, two-sided and uncorrected (the printed P of 0.24 is the two-sided P of t = 1.19 with 74 degrees of freedom). Reproduced when P is 0.05 or more, under reading (a) of the AIns coordinates; reading (b) is shown. The sample is not named; the original sample is tested here. The whole-brain part is in orig-no-safe-clusters.')
tt('figs7a-orig-ains-skewed','In the original sample prechoice AIns activity was higher on skewed than on symmetric gamble trials.','skewed gamble trials increased AIns prechoice activity relative to symmetric gambles in the original sample ( t (74) = 4.18, P < 0.00001 one-sided, Bonferroni corrected)',[S(1e-5,'paired t-test, one-sided','t(74) = 4.18','<',corr='Bonferroni',n='75 subjects')],UV+'; Figure S7a (cited in the text as S5a)','AIns, positively and negatively skewed trials pooled (legend of Figure S7) against symmetric trials. Both readings of the AIns coordinates are run.')
tt('figs7c-orig-nacc-positive-skew','In the original sample prechoice NAcc activity was higher on positively than on negatively skewed gamble trials.','positively versus negatively skewed gamble trials increased NAcc prechoice activity in both samples (original: t (74) = 4.34, P < 0.0001 one-sided, Bonferroni corrected',[S(1e-4,'paired t-test, one-sided','t(74) = 4.34','<',corr='Bonferroni',n='75 subjects')],UV+'; Figure S7c','NAcc, positively against negatively skewed trials.')
# ---- whole brain original
c('figs3a-orig-nacc-clusters','In the original sample whole-brain regression found increased activity in the bilateral NAcc before risky choices.',UW+'1; Figure S3a; Table S1',
 q='increased activity in mesolimbic brain regions, including the NAcc and MPFC, preceded risky choice in the original sample',
 crit='Shared methods P and G, contrast of risky against safe choice, model without response time. Reproduced when surviving positive clusters hold voxels in both the left and the right NAcc sphere, partially when in one. Table S1 gives peaks of Z 7.79 at (13.1, 9.6, -7) and Z 8.04 at (-10.2, 15.4, -4.1).')
c('figs3a-orig-mpfc-clusters','In the original sample whole-brain regression found increased activity in the MPFC before risky choices.',UW+'1; Figure S3a; Table S1',
 q='increased activity in mesolimbic brain regions, including the NAcc and MPFC, preceded risky choice in the original sample',
 crit='Shared methods P and G, as for figs3a-orig-nacc-clusters. The MPFC clusters of Table S1 peak at (-7.2, 38.6, -1.2) with Z 5.43 and (10.2, 38.6, -4.1) with Z 5.53, about 10 mm behind the MPFC spheres of shared method V, so two readings of the region are allowed, (a) the spheres and (b) 8 mm diameter spheres at these two peaks. Reproduced when a surviving positive cluster holds voxels of the region under either reading.')
c('figs3a-orig-additional-clusters','In the original sample clusters in dorsomedial prefrontal, anterior cingulate, posterior insula, precentral and postcentral, and thalamic regions also preceded risky choice.',UW+'1; Figure S3a; Table S1',
 q='Additional clusters of activity preceding risky choice appeared in dorsomedial prefrontal, anterior cingulate, posterior insula, precentral and postcentral gyri, and thalamic regions',
 crit='Shared methods P and G, contrast of risky against safe choice, without response time. For each of the six regions named, whether a surviving positive cluster has its peak in the AAL label of the region. AAL has one insula label, so its part behind y = 0 is taken as posterior, a choice fixed here (the peak in Table S1 is at y = -10.8). Reproduced when all six are found, partially when two to five are, not reproduced below two. The paper gives no measure of agreement; this one is fixed here.')
c('figs4-orig-response-time-model','Adding a parametric response time regressor left the clusters that precede risky choice in the original sample similar.',UW+'1; Figure S4; Table S1',
 q='a model including a parametric response time regressor revealed similar clusters in the original sample',
 crit='Shared method G, with and without a regressor for response time on the second volume of each trial (Methods). "Similar" has no measure in the paper. Reproduced when the model with response time gives surviving positive clusters in the NAcc of both sides and in the MPFC (as in figs3a-orig-mpfc-clusters), as the model without it does in Table S1, partially when it gives NAcc only. The overlap of the two thresholded maps is reported.')
c('orig-no-safe-clusters','In the original sample no whole-brain cluster was significantly more active before safe choices.',UW+'1',
 q='No activation clusters significantly predicted safe choices in either the original or replication samples in univariate whole-brain analyses',
 crit='A claim of absence, judged on shared method G, risky against safe choice. Reproduced when no negative cluster of 10 or more voxels survives at P < 0.0001, in the model without response time. The replication sample is in rep-wholebrain-nacc-not-mpfc.')
# ---- logistic
T2='; Table 2'
def orr(pre,fig,smp,N,obs,vals,quote,where=None,extra=''):
    for v,(o,lo,hi,z,p,rel) in vals.items():
        null=p>.05
        word={'nacc':'NAcc','mpfc':'MPFC','ains':'AIns'}[v]
        if null: st=f'In {smp} prechoice {word} activity did not significantly predict risky choice trial by trial.'
        else: st=f'In {smp} {"lower" if o<1 else "higher"} prechoice {word} activity predicted risky choice trial by trial (odds ratio {o:.2f}).'
        cr='Shared methods P, V and L.'+extra
        if v=='ains': cr+=' Both readings of the AIns coordinates are run.'
        if null: cr+=' A claim of absence, judged on the Wald test of this predictor. Reproduced when its P is 0.05 or more.'
        else: cr+=f' Reproduced when the odds ratio is {"below" if o<1 else "above"} 1 with P below 0.05 and, under one reading of the predictor scale, lies inside the paper\'s 95% CI ({lo} to {hi}). Partially reproduced when the direction and significance hold and the odds ratio is outside it.'
        ex=None if null else [E(f'odds ratio, {word}',o,round(min(o-lo,hi-o),2))]
        c(f'{fig}-{pre}-{v}-odds',st,MV+f'; Figure {fig[3:]}'+T2,q=quote[v],exp=ex,
          stats=[S(p,'mixed-effects logistic regression, Wald z',f'odds ratio {o:.2f}, z = {z}',rel,ci=(lo,hi),n=f'{N} subjects, {obs} trials')],crit=cr,where=where)
qa='across all four samples, higher NAcc and lower AIns activity consistently predicted risky choices'
qm='higher MPFC activity also predicted risky choices in three out of the four samples'
Q={'nacc':qa,'ains':qa,'mpfc':qm}
orr('orig','fig3b','the original sample',75,'5,288',{'nacc':(4.29,3.49,5.26,13.89,.001,'<'),'mpfc':(1.30,1.14,1.49,3.83,.001,'<'),'ains':(.53,.44,.65,-6.19,.001,'<')},Q)
AUC=' The ROC curve is described only as the performance of each model. Predictions are read as (a) the fitted probabilities of the model on the same trials, with the subject intercepts (the code loads broom "for getting model predictions with augment", whose fitted values include them), or (b) the fixed effects alone. Reproduced when the AUC is within tolerance under one reading.'
def auc(id,smp,fig,v,dep,where=None):
    c(id,f'The model of NAcc, MPFC and AIns activity separated risky from safe choices in {smp} with an area under the ROC curve of {v}.',f'Figure {fig}, lower panel',
      inf='The value is printed only inside the figure; the legend says that ROC curves describe the performance of each model.',exp=[E(f'AUC, {smp}',v)],dep=dep,where=where,crit='Shared methods P, V and L.'+AUC)
auc('fig3b-orig-auc','the original sample','3b',.76,['fig3b-orig-nacc-odds'])
c('tables4-orig-ains-improves-model','In the original sample a model with AIns activity fitted choice significantly better than models with NAcc alone or with NAcc and MPFC.',UW+'3; Table S4',
 q='a model including AIns activity significantly outperformed models including only NAcc activity ( χ 2 = 27.74, P < 0.0001) or NAcc and MPFC activity ( χ 2 = 38.72, P < 0.0001',
 stats=[S(1e-4,'likelihood ratio test','chi-squared = 27.74','<',about='NAcc + AIns against NAcc',n='75 subjects, 5,288 trials'),S(1e-4,'likelihood ratio test','chi-squared = 38.72','<',about='NAcc + MPFC + AIns against NAcc + MPFC',n='75 subjects, 5,288 trials')],
 crit='Shared methods P, V and L. Likelihood ratio tests (anova() in predictChoice.Rmd) of NAcc + AIns against NAcc, and of NAcc + MPFC + AIns against NAcc + MPFC, on the same trials, each with one degree of freedom. The pairs follow from the log-likelihoods of Table S4. Reproduced when both have P below 0.05, partially when one does. Both readings of the AIns coordinates are run.')
def task(id,smp,vals,obs,where=None,ng=''):
    sk,rt=vals
    c(id,f'In {smp} subjects chose the safe option more often on skewed than on symmetric trials, and responded more slowly when choosing it, in a model that also held VOI activity.',MV+'; Table S5',
     q='subjects chose the safe option more often on skewed versus symmetric gamble trials and responded more slowly while making safe choices',where=where,
     exp=[E('odds ratio, skewed against symmetric',sk[0],round(min(sk[0]-sk[1],sk[2]-sk[0]),2)),E('odds ratio, response time',rt[0],round(min(rt[0]-rt[1],rt[2]-rt[0]),2))],
     stats=[S(.001,'mixed-effects logistic regression, Wald z',f'odds ratio {sk[0]}, z = {sk[3]}','<',about='skewed against symmetric',ci=sk[1:3],n=obs),S(.001,'mixed-effects logistic regression, Wald z',f'odds ratio {rt[0]}, z = {rt[3]}','<',about='response time',ci=rt[1:3],n=obs)],
     crit='Shared methods P, V and L, with added predictors for skewed (1) against symmetric (0), positively (1) against negatively (-1) skewed with symmetric 0 (coding of plot_VOItimecourses.Rmd), total gain up to the previous trial (legend of Figure S12) and response time. Scale of response time is open, read as (a) seconds from the prompts or (b) z-scored. Reproduced when both odds ratios are below 1 with P below 0.05 and lie inside the paper\'s 95% CI under one reading, partially when only direction and significance hold.')
task('tables5-orig-task-predictors','the original sample',((.54,.47,.63,-8.51),(.58,.51,.66,-7.96)),'75 subjects, 5,287 trials')
# ---- SVM original
c('fig3g-orig-svm-features','In the original sample whole-brain classification gave prechoice NAcc activity positive weight for risky choice and AIns activity negative weight.',MW+'1; Figure 3g; Figure S6',
 q='prechoice NAcc activity classified risky choices but prechoice ventral and dorsal AIns activity instead classified safe choices',
 crit='Shared methods P and S, risky against safe choice at a lag of 6 s. The map is the top 30% of voxels over the 75 folds (legend of Figure 3). How voxels are ranked over folds is open, read as (a) the number of folds in which a voxel is kept, or (b) the absolute mean weight. Reproduced when the map holds positive voxels in the NAcc sphere and negative voxels in the anterior insula on both sides, partially when this holds on one side or for one region. The anterior insula is the AAL insula label in front of y = 0, a bound fixed here, since the paper\'s ventral and dorsal parts go beyond its sphere.')
c('fig3h-orig-svm-accuracy','Whole-brain SVM-RFE classified risky against safe choices in the original sample with 65% leave-one-subject-out accuracy, above the 50% chance level.',MW+'1; Figure 3h; Table S3',
 q='These features classified risky choice with similar but slightly lower cross-validated accuracy (i.e. 60.14 versus 65% LOSO in the original sample',
 exp=[E('leave-one-subject-out accuracy, whole brain',65,u=P)],
 crit='Shared methods P and S, lag 6 s. Table S3 gives 64.6% at 21.5% of voxels. Reproduced when the accuracy is within tolerance under the readings of S. The accuracy over subjects is also compared with 50%.')
c('orig-voi-loso-accuracy','Regression on the three VOIs alone classified risky choice in the original sample with 63% leave-one-subject-out accuracy, slightly below the whole-brain classifier.',MW+'1',
 q='the features also classified risky choice with similar but slightly higher cross-validated accuracy (65 versus 63% LOSO in the original sample',
 exp=[E('leave-one-subject-out accuracy, VOI regression',63,u=P)],dep=['fig3h-orig-svm-accuracy'],
 crit='Shared methods P and V. How the regression was cross-validated is not described. It is read as logistic regression on NAcc, MPFC and AIns activity, trained on all but one subject and tested on the one left out at a threshold of 0.5, averaged over subjects. Class balance is open, (a) undersampled as in shared method S, or (b) not balanced. Reproduced when the accuracy is within tolerance and not above that of fig3h-orig-svm-accuracy under one reading, partially when only the first holds.')
c('tables3-orig-svm-optimum','For risky choice in the original sample the classifier did best with a 6 s lag and C = 0.0001.',MW+'1; Table S3',
 q='In the original dataset, maximum accuracy was achieved with a 6 s hemodynamic lag (similar to the lag used in VOI analyses) and a C -value of 0.0001',
 crit='Shared methods P and S, with C of 0.0001, 1 and 1000 and lags of 4 and 6 s, in the whole-brain mask (Table S3, rows with "brain mask"). Reproduced when the highest of the six accuracies is at 6 s and C = 0.0001, partially when 6 s is better at each C and the best C is another. Table S3 gives 57.5, 55.4 and 55.0% at 4 s and 64.5, 62.2 and 62.3% at 6 s.')
c('figs6-orig-svm-other-safe-features','In the original sample prechoice activity in the left anterior cingulate, right amygdala and bilateral dorsomedial prefrontal cortex also classified safe choices.',MW+'1; Figure S6',
 q='prechoice activity in the left anterior cingulate cortex, right amygdala, and bilateral dorsomedial prefrontal cortex also predicted safe choices',
 crit='Shared methods P and S, and the map of fig3g-orig-svm-features. Coordinates are not given. Regions are the AAL labels for left anterior cingulate, right amygdala, and left and right medial superior frontal gyrus. Reproduced when negatively weighted voxels are in all four, partially when in two or three.')
ACC=' No coordinates or definition of the region are given. Readings are (a) the negatively weighted cluster in the left anterior cingulate of the original sample\'s SVM-RFE map (Figure S6), and (b) the AAL left anterior cingulate label. Model lmer(response time ~ 1 + ACC + (1 | subject)), after Methods, Multivariate VOI analyses, on prechoice activity as in shared method V. The printed "standardized beta" is read as the t statistic, as in Tables S6 and S7. The number of tests corrected for is not stated; the replication P is three times the uncorrected one, so three is used. Reproduced when the coefficient is positive with a corrected two-sided P below 0.05 under both readings.'
def acc(id,smp,q,p,rel,b,where=None,nods=False,ex=''):
    c(id,f'In {smp} higher prechoice activity in the left anterior cingulate predicted slower responses.',MW+'2',q=q,where=where,nods=nods,
      stats=[S(p,'mixed-effects regression, two-sided',f'standardized beta = {b}',rel,corr='Bonferroni')],crit='Shared method P.'+ACC+ex)
acc('orig-acc-slower-responses','the original sample','left anterior cingulate cortex prechoice activity robustly predicted slower responses across both Skewed Gambles Task samples (original: standardized β = 10.14, P < 0.00001 two-sided, Bonferroni corrected',1e-5,'<',10.14)
# ---- dissociation
c('figs8a-orig-position-visual','In the original sample showing the gamble at the top against the bottom changed activity in visual cortex and not in mesolimbic regions.',DS+'2; Figure S8a; Table S1',
 q='presentation of the gamble on the top versus bottom of the screen influenced activity in associated primary visual cortical regions but did not influence activity in mesolimbic regions',
 crit='Shared methods P and G, contrast of top against bottom. Reproduced when surviving clusters are in the AAL cuneus (positive) and lingual gyrus (negative), the signs of Table S1, and none holds voxels in the NAcc or MPFC spheres. Partially reproduced when the visual clusters are found and a mesolimbic one is too, or only one of cuneus and lingual gyrus is found.')
c('figs8a-orig-choice-not-sensorimotor','In the original sample activity in visual or motor regions did not precede risky against safe choice, while NAcc and MPFC activity did.',DS+'2; Figure S8a',
 q='NAcc and MPFC activity preceded risky versus safe choice, but activity in visual or motor regions did not',
 dep=['figs3a-orig-nacc-clusters','figs3a-orig-mpfc-clusters'],
 crit='A claim of absence for visual and motor regions. Shared methods P and G, risky against safe choice. Reproduced when no surviving cluster has its peak in the AAL calcarine, cuneus or lingual labels, or in the precentral or postcentral labels. The paper is not consistent here, as its own Table S1 lists precentral, postcentral and left cuneus clusters for this contrast in this sample; they are to be reported beside the result.')
c('figs8a-orig-button-motor','In the original sample a left against right button press changed activity in contralateral motor cortex, contralateral thalamus and ipsilateral cerebellum, and not in mesolimbic regions.',DS+'2; Figure S8a; Table S1',
 q='Responding with a left or right button press increased activity in contralateral motor cortex, contralateral thalamus, and ipsilateral cerebellum, but did not influence activity in mesolimbic regions',
 crit='Shared methods P and G, contrast of right against left. Motor cortex is the AAL precentral and postcentral labels. Reproduced when surviving clusters are positive in left motor cortex and right cerebellum and negative in right motor cortex, left cerebellum and right thalamus (Table S1 lists no left thalamus cluster), and none holds voxels in the NAcc or MPFC spheres. Partially reproduced when the motor cortex part holds and another does not.')
c('figs8a-orig-outcome-mesolimbic','In the original sample gains against losses after risky choices raised activity in NAcc and MPFC, and in visual and premotor cortex.',DS+'2; Figure S8a; Table S1',
 q='Subsequent feedback notification of risky choice outcomes contrasting gains versus losses, did however, elicit correlated activity in mesolimbic regions including the NAcc and MPFC, as well as visual and premotor cortical regions',
 crit='Shared methods P and G, contrast of gain against loss after risky choices. Reproduced when surviving positive clusters hold voxels in the NAcc spheres of both sides and the MPFC spheres, and others are in visual (AAL lingual or inferior occipital) and premotor cortex (AAL supplementary motor area or precentral). Partially reproduced when NAcc and MPFC hold and another does not.')
def svm(id,st,q,v,tab,what,reg,conj):
    c(id,st,DS+'3; Figure 4c; Table S3',q=q,exp=[E(f'leave-one-subject-out accuracy, {what}',v,u=P)],
      crit=f'Shared methods P and S. {conj} Table S3 gives {tab}. Reproduced when the accuracy is within tolerance and the map (top 30% of voxels over folds) has {reg}. Partially reproduced when only one holds.')
svm('fig4c-orig-position-visual','In the original sample visual cortex activity classified whether the gamble was at the top or bottom of the screen, with 65% accuracy.','activity in the primary visual cortex classified gamble presentation location (i.e. screen top versus bottom)',65,'66.2% at 0.13% of voxels','gamble position','voxels in the AAL calcarine, cuneus or lingual labels and none in the NAcc spheres','Top against bottom, lag 6 s.')
svm('fig4c-orig-button-motor','In the original sample motor cortex activity contralateral to the hand classified left against right button presses, with 86% accuracy.','contralateral motor cortical activity classified button press responses (i.e. right versus left)',86,'86.5% at 0.78% of voxels','button press','positive voxels in left and negative voxels in right motor cortex (AAL precentral and postcentral) for right against left, and none in the NAcc spheres','Right against left, lag 4 s.')
svm('fig4c-orig-outcome-mpfc-nacc','In the original sample MPFC and NAcc activity classified gains against losses after risky choices, with 66% accuracy.','MPFC and NAcc activity classified outcomes after risky choice (i.e. gain versus loss',66,'67.1% at 2.5% of voxels','outcome','positive voxels in the NAcc and MPFC spheres','Gain against loss after risky choices, lag 6 s.')
# ---- individual differences
def fig5(id,st,src,q,p,rel,b,rho,rp,rrel,voi,cond,neg=False,rtest='Spearman correlation, one-sided'):
    c(id,st,src,q=q,stats=[S(p,'multiple linear regression, one-tailed',f'standardized beta = {b}',rel,about='coefficient in the model with all three VOIs'),S(rp,rtest,f'rho = {rho}',rrel,about='simple correlation, stars in the figure',n='75 subjects (code)')],
      crit=f'Shared methods P, V and I, {cond}. Reproduced when the {voi} coefficient is {"negative" if neg else "positive"} with a one-tailed P below 0.05 in the regression, and Spearman rho has the same sign with a one-sided P below 0.05. Partially reproduced when one of the two holds.'+(' Both readings of the AIns coordinates are run.' if voi=='AIns' else ''))
c('fig5a-nacc-not-associated','Across subjects, average prechoice NAcc activity over all gambles was not associated with percent risky choice.',ID+'2; Figure 5a; Table S6',
 q='NAcc activity was not significantly associated (standardized β = 0.10, P = 0.46',stats=[S(.46,'multiple linear regression','standardized beta = 0.10')],
 crit='A claim of absence. Shared methods P, V and I, all gambles, judged on the NAcc coefficient in the regression with all three VOIs. Reproduced when its one-tailed P is 0.05 or more. Figure 5a gives rho = -0.13, shown as a variant.')
fig5('fig5b-mpfc-more-risky-choice','Across subjects, higher average prechoice MPFC activity went with more risky choices overall.',ID+'2; Figure 5b; Table S6','MPFC activity was positively associated (standardized β = 2.57, P = 0.006 one-tailed',.006,None,2.57,.32,.01,'<','MPFC','all gambles')
fig5('fig5c-ains-fewer-risky-choice','Across subjects, higher average prechoice AIns activity went with fewer risky choices overall.',ID+'2; Figure 5c; Table S6','AIns activity was negatively associated with percent risky choices overall (standardized β = −2.42, P = 0.009 one-tailed',.009,None,-2.42,-.34,.01,'<','AIns','all gambles',True)
fig5('fig5d-nacc-positive-skew','Across subjects, higher NAcc activity on positively skewed trials went with more choices of positively skewed gambles.',ID+'3; Figure 5d; Table S7','average NAcc prechoice response was most strongly associated with percent risky choices of positively skewed gambles (standardized β = 4.65, P < 0.001',.001,'<',4.65,.57,.001,'<','NAcc','activity and choices of positively skewed gambles only')
fig5('fig5e-mpfc-symmetric','Across subjects, higher MPFC activity on symmetric trials went with more choices of symmetric gambles.',ID+'3; Figure 5e; Table S7','Mean MPFC prechoice response was also associated with percent risky choices of symmetric gambles (standardized β = 2.14, P = 0.018 one-tailed',.018,None,2.14,.23,.05,'<','MPFC','activity and choices of symmetric gambles only')
fig5('fig5f-ains-negative-skew','Across subjects, higher AIns activity on negatively skewed trials went with fewer choices of negatively skewed gambles.',ID+'3; Figure 5f; Table S7','average AIns prechoice response was most strongly associated with percent safe choices of negatively skewed gambles (standardized β = 3.19, P = 0.001 one-tailed',.001,None,'3.19 for safe choices (-3.19 for risky choices, Table S7)',-.21,.05,'<','AIns','activity and choices of negatively skewed gambles only',True)
c('figs9-ains-trend-with-loss','The negative association of AIns activity with risky choice grew with the size of the potential loss, weakest for positively skewed and strongest for negatively skewed gambles.',ID+'3; Figure S9; Table S7',
 q='the magnitude of association between AIns activity and percent risky choices showed a linear trend with respect to the magnitude but not probability of potential loss across gamble types (i.e. weakest on positively skewed gambles but strongest on negatively skewed gambles',
 dep=['fig5f-ains-negative-skew'],
 crit='Shared methods P, V and I, one regression per gamble type. The paper reports no test of the trend. Measure is open, read as (a) the coefficient (Table S7, -0.69 positively skewed, -1.21 symmetric, -1.69 negatively skewed) or (b) its t statistic (-2.07, -2.98, -3.19; Figure S9). Reproduced when the three are negative and ordered positively skewed, symmetric, negatively skewed from weakest to strongest under both readings, partially under one.')
# ---- replication, OSF
RO=' The data are the VOI time courses at OSF, already preprocessed, so shared method P does not apply.'
def OS(s): return s.replace('Shared methods P, V','Shared methods V').replace('Shared methods P and V','Shared method V')+RO
n0=len(C)
c('fig1d-rep-risky-choice-rate','In the replication sample subjects chose the gamble on 57.25% of trials on average (median 61.97%).',RB+'; Figure 1d',q='on an average of 57.25% of trials in the replication sample (SD = 22.05; median = 61.97',where=OSF,
 exp=[E('mean percent risky choice, replication sample',57.25,u=P),E('median percent risky choice, replication sample',61.97,u=P)],crit='Shared method B. Reproduced when mean and median are both within tolerance, partially when one is.')
c('figs1b-rep-choice-by-gamble-type','In the replication sample symmetric gambles were chosen most often (67.14%), then positively skewed (57.82%), then negatively skewed gambles (47.02%).',RB+'; Figure S1b',q='replication: 67.14% ± 31.42, median = 80.89), followed by positively skewed gambles ... replication: 57.82% ± 35.42 SD, median = 66.67), and then by negatively skewed gambles ... replication: 47.02% ± 32.32 SD, median = 46.83',where=OSF,
 exp=[E('mean percent risky choice, symmetric',67.14,u=P),E('mean percent risky choice, positively skewed',57.82,u=P),E('mean percent risky choice, negatively skewed',47.02,u=P)],crit='Shared method B, per gamble type. Reproduced when the three means are in the stated order and within tolerance, partially when only the order holds.')
c('rep-gamble-type-anova-marginal','The effect of gamble type on risky choice was marginal in the replication sample.',RB,q='a marginally significant effect in the replication sample ... replication: F (2,62) = 3.27, P = 0.054 sphericity corrected',where=OSF,
 stats=[S(.054,'repeated-measures ANOVA, main effect of gamble type','F(2,62) = 3.27',corr='sphericity corrected',n='32 subjects')],crit='Shared method B (ANOVA). "Marginal" is read as a corrected P from 0.05 to below 0.10, as in orig-symmetric-over-positive-marginal. Reproduced when P is in that range under one sphericity correction, partially when it is below 0.05 under both.')
c('rep-symmetric-over-negative','In the replication sample symmetric gambles were chosen significantly more often than negatively skewed gambles.',RB,q='choice of symmetric gambles significantly exceeded that of negatively skewed gambles in both samples ... replication: t (31) = 3.33, P = 0.007',where=OSF,
 stats=[S(.007,'paired t-test','t(31) = 3.33',corr='Bonferroni, three comparisons',n='32 subjects')],crit='Shared method B (pairwise tests). Reproduced when the symmetric percentage is higher and the corrected P is below 0.05.')
c('rep-positive-skew-no-difference','In the replication sample choice of positively skewed gambles differed significantly neither from symmetric nor from negatively skewed gambles.',RB,q='marginally exceeded that of positively skewed gambles only in the original sample ... replication: t (31) = 1.16, P = 0.77 ). Choices of positively versus negatively skewed gambles did not significantly differ in either sample'.replace(' ).',').'),where=OSF,
 stats=[S(.77,'paired t-test','t(31) = 1.16',about='symmetric against positively skewed',corr='Bonferroni, three comparisons',n='32 subjects')],crit='A claim of absence, judged on the two paired t-tests of shared method B. Reproduced when both corrected two-sided P values are 0.05 or more.')
c('figs1d-rep-response-time-null','In the replication sample response time did not depend on gamble type.','Figure S1d and legend (supplement)',inf='Stated only in the legend of Figure S1 in the supplement, which is not in the stored text.',where=OSF,
 stats=[S(.39,'repeated-measures ANOVA, main effect of gamble type','F(2,62) = 0.96',corr='sphericity corrected',n='32 subjects')],crit='A claim of absence, judged on the ANOVA of figs1c-orig-response-time. Reproduced when the corrected P is 0.05 or more.')
tt('fig2-rep-nacc-mpfc-before-risky','In the replication sample prechoice NAcc and MPFC activity was higher before risky than before safe choices.','NAcc and MPFC activity was higher prior to risky than safe choices ... and the replication sample (NAcc: t (31) = 4.90, P = 1.13e−05; MPFC: t (31) = 3.66, P = 0.0015, one-sided, Bonferroni corrected',[S(1.13e-5,'paired t-test, one-sided','t(31) = 4.90',about='NAcc',corr='Bonferroni',n='32 subjects'),S(.0015,'paired t-test, one-sided','t(31) = 3.66',about='MPFC',corr='Bonferroni',n='32 subjects')],UV+'; Figure 2','NAcc and MPFC, risky against safe trials, each tested.',where=OSF,extra=' Both regions must pass; partially reproduced when one does.')
c('figs7b-rep-ains-skewed-null','In the replication sample AIns activity did not differ significantly between skewed and symmetric gamble trials.',UV+'; Figure S7b (cited in the text as S5b)',q='but not in the replication sample ( t (74) = 1.68, P = 0.14 one-sided, Bonferroni corrected',where=OSF,
 stats=[S(.14,'paired t-test, one-sided','t(74) = 1.68',corr='Bonferroni',n='32 subjects, though printed with 74 degrees of freedom')],crit='A claim of absence. Shared methods V and T, AIns, skewed against symmetric trials. Reproduced when the corrected one-sided P is 0.05 or more.')
tt('figs7d-rep-nacc-positive-skew','In the replication sample prechoice NAcc activity was higher on positively than on negatively skewed gamble trials.','positively versus negatively skewed gamble trials increased NAcc prechoice activity in both samples ... replication: t (74) = 3.81, P = 0.0002 one-sided, Bonferroni corrected',[S(2e-4,'paired t-test, one-sided','t(74) = 3.81',corr='Bonferroni',n='32 subjects, though printed with 74 degrees of freedom')],UV+'; Figure S7d','NAcc, positively against negatively skewed trials.',where=OSF)
orr('rep','fig3c','the replication sample',32,'2,212',{'nacc':(2.74,2.09,3.58,7.34,.001,'<'),'mpfc':(1.58,1.28,1.94,4.31,.001,'<'),'ains':(.57,.43,.75,-3.97,.001,'<')},Q,where=OSF)
auc('fig3c-rep-auc','the replication sample','3c',.78,['fig3c-rep-nacc-odds'],OSF)
task('tables5-rep-task-predictors','the replication sample',((.43,.35,.54,-7.59),(.74,.63,.86,-3.79)),'32 subjects, 2,212 trials',where=OSF)
c('rep-voi-loso-accuracy','Regression on the three VOIs classified risky choice in the replication sample with 58% leave-one-subject-out accuracy.',MW+'1',q='60 versus 58% LOSO in the replication sample',where=OSF,exp=[E('leave-one-subject-out accuracy, VOI regression, replication sample',58,u=P)],
 crit='Method and readings as in orig-voi-loso-accuracy. Whether the regression was trained within the replication sample or on the original sample is also open; "LOSO in the replication sample" supports the first, which is the main reading, and the second is the other. Reproduced when the accuracy is within tolerance under one reading.')
for d in C[n0:]:
    cr=d['criterion'].replace('Shared methods P, V and','Shared methods V and').replace('Shared methods P and V','Shared method V').replace(' Both readings of the AIns coordinates are run.','')
    d['criterion']=cr+(' The VOI time courses at OSF are already preprocessed, so shared method P and the AIns coordinates are not open here.' if 'Shared methods V' in cr or 'voi' in d['id'] else '')
# replication raw, not public
c('figs3b-rep-nacc-not-mpfc','In the replication sample whole-brain regression found NAcc activity before risky choices, while MPFC did not survive cluster correction and no cluster predicted safe choices.',UW+'1; Figure S3b; Table S1',nods=True,
 q='In the replication sample, more focused activity in mesolimbic regions, including the NAcc, preceded risky choices, but activity in the MPFC did not survive cluster correction',
 crit='Shared methods P and G at P < 0.00015, without response time. Reproduced when surviving positive clusters are in the NAcc of both sides, none is in the MPFC (region as in figs3a-orig-mpfc-clusters) and no negative cluster survives.'+NORAW)
c('fig3h-rep-svm-accuracy','Features selected in the original sample classified risky choice in the replication sample with 60.14% cross-validated accuracy.',MW+'1; Figure 3h',nods=True,
 q='These features classified risky choice with similar but slightly lower cross-validated accuracy (i.e. 60.14 versus 65% LOSO in the original sample',exp=[E('leave-one-subject-out accuracy, replication sample',60.14,u=P)],dep=['fig3h-orig-svm-accuracy'],
 crit='Shared methods P and S. Voxels whose weights in the original sample pass Z > 3.89 form a mask, and the SVM is run once in the replication sample without elimination (Results). Reproduced when the accuracy is within tolerance.'+NORAW)
acc('rep-acc-slower-responses','the replication sample','replication: standardized β = 3.66, P = 0.0008 two-sided, Bonferroni corrected), consistent with a proposed role in choice conflict',.0008,None,3.66,nods=True,ex=' The ACC is not among the VOIs the paper\'s code reads from the OSF table.'+NORAW)
c('figs8b-rep-univariate-dissociation','In the replication sample gamble position changed visual activity, button press changed contralateral motor activity, and neither changed mesolimbic activity.',DS+'2; Figure S8b; Table S1',nods=True,
 q='In both original and replication samples, univariate whole-brain analyses indicated that, as hypothesized, presentation of the gamble on the top versus bottom of the screen influenced activity in associated primary visual cortical regions but did not influence activity in mesolimbic regions',
 crit='Shared methods P and G at P < 0.00015. Judged as figs8a-orig-position-visual and figs8a-orig-button-motor, except that Table S1 lists no thalamus cluster for this sample, so it is not required.'+NORAW)
c('fig4c-rep-svm-accuracies','In the replication sample the classifiers of gamble position, choice, button press and outcome reached 61, 60, 86 and 68% accuracy.','Figure 4c, row "Out-of-sample"',nods=True,
 inf='The accuracies are printed only inside Figure 4c; the legend says that in-sample and out-of-sample rates are given below each column.',
 exp=[E('accuracy, gamble position',61,u=P),E('accuracy, choice',60,u=P),E('accuracy, button press',86,u=P),E('accuracy, outcome',68,u=P)],
 crit='As fig3h-rep-svm-accuracy, for each of the four classifications. Reproduced when all four are within tolerance, partially when two or three are.'+NORAW)
# ---- generalization 1
X1=' Generalization sample 1 (16 subjects less the one who missed over 30% of trials, Supplemental Methods), strong and weak accept pooled as risky, strong and weak reject as safe (Methods).'
X2=' Generalization sample 2, strong and weak accept pooled as risky, strong and weak reject as safe, with an added 0.15 Hz low-pass filter (Methods). With a TR of 1 s two details are open. Prechoice activity is (a) the mean of the volumes at 6 and 7 s, which cover the first 2 s after the lag, or (b) the volume at 6 s. The volumes dropped at the start are (a) six or (b) 12 s, as the Methods give both.'
c('fig1g-gen1-acceptance-rate','In the first generalization sample subjects accepted the gamble on 51.24% of trials on average (median 48.51%).',RB2+'; Figure 1g',q='in the first generalization sample ( 8 ) ( n = 15), subjects accepted the gamble on an average of 51.24% of the trials (only the unequal range condition; SD = 22.20%; median = 48.51',where=G1,
 exp=[E('mean percent accepted',51.24,u=P),E('median percent accepted',48.51,u=P)],crit='Percent accepted over answered trials per subject, as in shared method B.'+X1+' Reproduced when mean and median are within tolerance, partially when one is.')
tt('fig2-gen1-nacc-mpfc-before-risky','In the first generalization sample prechoice NAcc and MPFC activity was higher before accepted than before rejected gambles.','the first generalization sample (NAcc: t (14) = 4.86, P = 0.0003; MPFC: t (14) = 4.23, P = 0.0003, one-sided, Bonferroni corrected',[S(3e-4,'paired t-test, one-sided','t(14) = 4.86',about='NAcc',corr='Bonferroni',n='15 subjects'),S(3e-4,'paired t-test, one-sided','t(14) = 4.23',about='MPFC',corr='Bonferroni',n='15 subjects')],UV+'; Figure 2','NAcc and MPFC, accepted against rejected gambles, each tested.'+X1,where=G1,extra=' Both regions must pass; partially reproduced when one does.')
Q1=dict(Q,mpfc='MPFC activity also predicted risky choices in three out of the four studies (all but d)')
orr('gen1','fig3d','the first generalization sample',15,'3,700',{'nacc':(2.44,1.93,3.07,7.53,.001,'<'),'mpfc':(1.06,.91,1.23,.71,.479,None),'ains':(.78,.64,.94,-2.57,.010,None)},Q1,where=G1,extra=X1)
auc('fig3d-gen1-auc','the first generalization sample','3d',.77,['fig3d-gen1-nacc-odds'],G1)
GG=' One task regressor of interest (accept against reject on the first volume), two trial-phase regressors and the eight controls (Methods, Univariate whole-brain analyses, generalization datasets).'
c('figs5a-gen1-nacc-ofc','In the first generalization sample NAcc and medial orbitofrontal activity correlated with accepting gambles in the whole brain.',UW+'2; Figure S5a; Table S2',q='In both generalization samples, NAcc and medial orbitofrontal cortex activity were correlated with risky choice',where=G1,
 crit='Shared methods P and G, with clusters of 6 or more voxels at P < 0.00015.'+GG+X1+' Medial orbitofrontal cortex is the AAL label of that name. Reproduced when surviving positive clusters are in a NAcc (Table S2 lists the right one only) and the medial orbitofrontal cortex, partially when in one of them. The Table S2 NAcc peak (6, 10, -2) is beside the sphere, so an 8 mm diameter sphere at that peak is a second reading of the region.')
acc('gen1-acc-slower-responses','the first generalization sample','generalization sample 1: standardized β = 7.30, P < 0.00001 two-sided, Bonferroni corrected',1e-5,'<','7.30',where=G1,ex=X1)
# ---- generalization 2
c('fig1h-gen2-acceptance-rate','In the second generalization sample subjects accepted the gamble on 55.38% of trials on average (median 54.69%).',RB2+'; Figure 1h',q='in the second generalization sample ( 17 ), subjects accepted the gamble on an average of 55.38% of the trials overall ( n = 108; SD = 18.72%; median = 54.69',where=G2,
 exp=[E('mean percent accepted',55.38,u=P),E('median percent accepted',54.69,u=P)],crit='Percent accepted over answered trials per subject, as in shared method B, strong and weak responses pooled. Reproduced when mean and median are within tolerance, partially when one is.')
c('fig1h-gen2-unequal-range-higher','In the second generalization sample gambles were accepted more often in the unequal range condition (65.73%) than in the equal range condition (45.02%).',RB2+'; Figure 1h',q='subjects in the unequal range condition accepted the gambles more frequently ( n = 54; mean = 65.73 ± 17.27 SD; median = 68.36; Fig. 1 h) than subjects in the equal range condition ( n = 54; mean = 45.02 ± 13.82 SD; median = 48.42',where=G2,
 exp=[E('mean percent accepted, unequal range',65.73,u=P),E('mean percent accepted, equal range',45.02,u=P)],crit='As fig1h-gen2-acceptance-rate, per condition. The paper reports no test of the difference. Reproduced when both means are within tolerance and the unequal range mean is higher, partially when only the order holds.')
tt('fig2-gen2-nacc-mpfc-before-risky','In the second generalization sample prechoice NAcc and MPFC activity was higher before accepted than before rejected gambles.','the second generalization sample (NAcc: t (107) = 3.80, P = 0.0003; MPFC: t (107) = 3.14:, P = 0.003, one-sided, Bonferroni corrected',[S(3e-4,'paired t-test, one-sided','t(107) = 3.80',about='NAcc',corr='Bonferroni',n='108 subjects'),S(.003,'paired t-test, one-sided','t(107) = 3.14',about='MPFC',corr='Bonferroni',n='108 subjects')],UV+'; Figure 2','NAcc and MPFC, accepted against rejected gambles, each tested.'+X2,where=G2,extra=' Both regions must pass; partially reproduced when one does.')
orr('gen2','fig3e','the second generalization sample',108,'26,644',{'nacc':(1.16,1.08,1.24,4.26,.001,'<'),'mpfc':(1.13,1.05,1.20,3.51,.001,'<'),'ains':(.91,.84,.98,-2.52,.012,None)},Q,where=G2,extra=X2)
auc('fig3e-gen2-auc','the second generalization sample','3e',.72,['fig3e-gen2-nacc-odds'],G2)
c('figs5b-gen2-whole-brain','In the second generalization sample NAcc, medial orbitofrontal, MPFC and dorsomedial prefrontal activity correlated with accepting gambles, and lateral orbitofrontal, putamen, postcentral and cerebellar activity with rejecting them.',UW+'2; Figure S5b; Table S2',
 q='In the second generalization sample, activity in MPFC, dorsomedial prefrontal cortex, retrosplenial cortex, precentral and postcentral gyri, and middle temporal gyrus were also correlated with risky choice, while activity in the lateral orbitofrontal cortex, putamen, postcentral gyrus, occipital lobe, and cerebellum correlated were correlated with safe choices',where=G2,
 crit='Shared methods P and G, with clusters of 25 or more voxels at P < 0.00015.'+GG+X2+' The statement leaves out the regions that Table S2 does not list with the stated sign (occipital lobe) or that bear least on the finding. Reproduced when surviving clusters of the stated sign are in all eight regions, partially when NAcc and one medial prefrontal region are found with positive sign, not reproduced otherwise. Regions are the spheres of V for NAcc and MPFC and AAL labels for the others.')
acc('gen2-acc-slower-responses','the second generalization sample','generalization sample 2: standardized β = 27.65, P < 0.00001 two-sided, Bonferroni corrected',1e-5,'<',27.65,where=G2,ex=X2)
# ---- finances
FN=' The VOI data of both samples and the questionnaire are at OSF; the datasets cannot supply the replication sample.'
c('assets-debt-correlated','Across the 71 subjects who reported them, assets and debt were positively correlated (R = 0.47).',ID+'4',q='Since assets and debt were positively associated ( R = 0.47, P < 0.0001)',where=OSF,exp=[E('correlation of assets and debt',.47)],stats=[S(1e-4,'correlation','R = 0.47','<',n='71 subjects')],
 crit='Shared method F. The coefficient is not named, so Pearson and Spearman are the readings. Reproduced when R is within tolerance with P below 0.05 under one.')
c('figs10a-nacc-assets-null','NAcc responses to positively skewed gambles were not significantly associated with assets.',ID+'5; Figure S10a; Table S8',q='NAcc responses to positively skewed gambles were not significantly associated with more assets (standardized β = −0.98, P = 0.17',where=OSF,stats=[S(.17,'linear regression controlling for debt','standardized beta = -0.98',n='71 subjects')],
 crit='A claim of absence. Shared method F, regression of assets on NAcc activity on positively skewed trials and debt (code). Reproduced when the two-sided P of NAcc is 0.05 or more. The printed P is the one-tailed P of t = -0.98. The model with all three VOIs (Table S8, t = -1.13) is a variant.'+FN)
c('figs10b-ains-less-debt','Higher AIns responses to negatively skewed gambles were associated with less debt, controlling for assets.',ID+'5; Figure S10b; Table S9',q='AIns responses to negatively skewed gambles were associated with less debt (standardized β = −2.41, P = 0.018 one-tailed Bonferroni corrected',where=OSF,stats=[S(.018,'linear regression controlling for assets, one-tailed','standardized beta = -2.41',corr='Bonferroni',n='71 subjects')],
 crit='Shared method F, regression of debt on AIns activity on negatively skewed trials and assets (code). The printed P is twice the one-tailed P of t = -2.41, so the correction is for two tests (debt and assets). Reproduced when the AIns coefficient is negative with a corrected one-tailed P below 0.05. Table S9 gives t = -2.20 with all three VOIs, shown as a variant.'+FN)
c('tables9-mpfc-assets-debt','MPFC responses to negatively skewed gambles were associated with more assets and less debt, and the association of AIns with less debt held beside them.',ID+'5; Table S9',q='While MPFC responses to negatively skewed gambles were also associated with life financial outcomes (i.e. positively with assets and negatively with debt; Table S9 ), these unpredicted associations did not diminish the predicted association of AIns activity with reduced debt',where=OSF,
 stats=[S(.022,'linear regression, two-tailed','t = 2.34',about='MPFC and assets (Table S9)',n='71 subjects'),S(.038,'linear regression, two-tailed','t = -2.12',about='MPFC and debt (Table S9)',n='71 subjects'),S(.031,'linear regression, two-tailed','t = -2.20',about='AIns and debt, same model (Table S9)',n='71 subjects')],
 crit='Shared method F, with NAcc, MPFC and AIns activity on negatively skewed trials together (Table S9), one model for assets controlling for debt and one for debt controlling for assets. Reproduced when MPFC is positive for assets and negative for debt and AIns negative for debt, each with a two-tailed P below 0.05. Partially reproduced when one or two hold.'+FN)
c('tables10-ains-debt-robust','The association of AIns activity with less debt held after controlling, one at a time, for sex, education, risky choice, risk aversion, investment approach and cash allocation.',ID+'6; Tables S10 and S11; Figure S10c',
 q='the association of AIns activity with reduced debt remained robust even after controlling for potential individual difference confounds including sex (standardized β = −2.40, P = 0.01 one-tailed), education (standardized β = −2.36, P = 0.01 one-tailed), percent risky choice on negatively skewed gambles (standardized β = −2.58, P = 0.006 one-tailed), percent risky choice overall (standardized β = −2.59, P = 0.006 one-tailed), self-reported risk aversion (standardized β = −2.29, P = 0.01 one-tailed ... self-reported investment approach (standardized β = −2.42, P = 0.009 one-tailed ... proportion of a windfall (i.e. $10,000) allocated to cash (versus equities and bonds; standardized β = −2.39, P = 0.01 one-tailed',where=OSF,dep=['figs10b-ains-less-debt'],
 stats=[S(p,'linear regression, one-tailed',f'standardized beta = {b}',about=f'AIns and debt, controlling for assets and {a}') for a,b,p in (('sex','-2.40',.01),('education','-2.36',.01),('risky choice on negatively skewed gambles','-2.58',.006),('risky choice overall','-2.59',.006),('risk aversion','-2.29',.01),('investment approach','-2.42',.009),('windfall allocated to cash','-2.39',.01))],
 crit='Shared method F, the model of figs10b-ains-less-debt with one covariate added at a time. Risk aversion is the mean of items 25a, 25b and 25d, investment approach item 24, cash item 23c (Results, Supplemental Methods). One subject lacks risk aversion (Methods). Reproduced when AIns is negative with an uncorrected one-tailed P below 0.05 in all seven models, partially in four to six.'+FN)
c('tables12-hurdle-amount-of-debt','A hurdle model tied AIns activity to the amount of debt and not to whether there was any.',ID+'7; Tables S12 and S13',q='the association of AIns responses to negatively skewed gambles with debt was driven by variation in debt rather than its mere presence',where=OSF,dep=['figs10b-ains-less-debt'],
 stats=[S(.012,'truncated Poisson part of a hurdle model, one-tailed','standardized beta = -2.27',about='largest of the range over models'),S(.016,'truncated Poisson part of a hurdle model, one-tailed','standardized beta = -2.13',about='smallest of the range over models')],
 crit='Methods, Individual difference analyses, hurdle() of the R package pscl 1.5.5.1, truncated Poisson for the count and binomial logit for zero. Outcome is the debt category less 1, so that the lowest is 0 (code). Covariates are assets and, in turn, the demographic, behavioral and self-reported groups of Table S12. Reproduced when AIns is negative with a one-tailed P below 0.05 in the count part and not significant in the zero part (two-tailed P of 0.05 or more) in all three models, partially in one or two. Table S12 gives z of -2.27, -2.19 and -2.19, against the -2.27 to -2.13 of the text. The code\'s model without assets is a variant.'+FN)
def clean(o):
    if isinstance(o,dict): return {k:clean(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [clean(x) for x in o]
    return re.sub(r' +',' ',o) if isinstance(o,str) else o
class Dm(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
body=yaml.dump(clean({'schema_version':2,'paper':'doi:10.1093/pnasnexus/pgaf204','claims':C}),Dumper=Dm,sort_keys=False,allow_unicode=True,width=100)
open('claims/mortazavi-2025.yaml','w').write(HEAD+body)
print(len(C),*(sum(k in d for d in C) for k in('quote','inferred','statistics','expected','criterion')))
print(len({d['id'] for d in C}),[d['id'] for d in C])
from collections import Counter
print(Counter(d.get('where',('D' if 'datasets' in d else 'none'))[:22] for d in C))
ids={d['id'] for d in C}; print([x for d in C for x in d.get('depends_on',[]) if x not in ids])
for d in C:
    for k in('statement','criterion','source','inferred'):
        if re.search(r'—|\brather\b|\brep-wholebrain',d.get(k,'')): print('STYLE',d['id'],k)
if re.search(r'—|\brather\b',HEAD): print('HEAD STYLE')
PY
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/mortazavi-2025.yaml paper/10.1093-pnasnexus-pgaf204.txt; grep -n "rep-wholebrain\|—" claims/mortazavi-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('is in rep-wholebrain-nacc-not-mpfc.','is in figs3b-rep-nacc-not-mpfc.')
r("# Table 1 and the text give the replication sample's ages as up to 65 years, the supplement as up to 85.","# The Results give the replication sample's ages as 18 to 65 years, the supplement as 18 to 85.")
r(" q='In the second generalization sample, activity in MPFC,"," q='NAcc and medial orbitofrontal cortex activity were correlated with risky choice ... In the second generalization sample, activity in MPFC,")
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py | tail -2
python tools/claims_check.py claims/mortazavi-2025.yaml paper/10.1093-pnasnexus-pgaf204.txt
echo "--- with supplement"; python tools/claims_check.py claims/mortazavi-2025.yaml paper/10.1093-pnasnexus-pgaf204.txt $TMPDIR/osf/supp.txt
python3 - <<'E'
import yaml
d={c['id']:c for c in yaml.safe_load(open('claims/mortazavi-2025.yaml'))['claims']}
for i in('fig3b-orig-ains-odds','fig3c-rep-ains-odds','rep-voi-loso-accuracy','fig2-rep-nacc-mpfc-before-risky','fig5f-ains-negative-skew','orig-acc-slower-responses','fig3d-gen1-mpfc-odds','rep-gamble-type-anova-marginal'): print(yaml.dump(d[i],sort_keys=False,allow_unicode=True,width=110))
E
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mortazavi-2025.yaml` with 86 claims. It passes the schema, and all 79 quotes match the stored text.

**The supplement was not under `paper/`.** I read it, the article PDF and the analysis code from the OSF project the paper links (osf.io/fvd69). To keep to the stop rule strictly, add `pgaf204_supplementary_data.docx` from that project to `paper/`.

## Text read
- **Main text:** version of record, PMC12230699, with Methods.
- **Supplement:** Figures S1–S12, Tables S1–S13 and Supplemental Methods.
- **PDF:** used for Figures 2–5.
- **Code:** four R Markdown files, identified by md5 in the file header. I did not open the OSF Data folder or any dataset file.

## Claims
| | Count |
|---|---|
| With a quote | 79 (the other 7 have an `inferred` note) |
| With statistics | 50 |
| With expected values | 33 |
| With a criterion | 86 |

| Data the claims rest on | Claims |
|---|---|
| Original sample, both datasets | 43 |
| Replication sample and finances, OSF | 21 |
| ds000005 | 8 |
| ds001734 | 9 |
| Raw replication images, not deposited | 5 |

- **Claims with no `datasets:` field:** the 38 `elsewhere` claims, as in other claims files, and the 5 on undeposited images.
- **Checker:** against the stored text alone it flags four values, in `tables5-rep-task-predictors` and `tables9-mpfc-assets-debt`. They are in supplement tables, and with the supplement included it reports 0 problems.
- **Possible duplicate deposit:** both dataset READMEs describe the same 75 subjects, so the file says to count them once.

## Details left open, with the readings named
- **Anterior insula position:** the Methods print y = −18, which is behind the anterior insula. The figures use the opposite sign convention, so +18 is the main reading and −18 the other.
- **Odds ratio scale:** activity centered in percent signal change (code), or z-scored (Methods).
- **Individual differences sample:** the original 75 (Figure 5 code), or 71 (Tables S6 and S7).
- **SVM classifier:** how classes were balanced, how patterns were scaled, which volumes were used, and how voxels were ranked across folds.
- **VOI regression accuracy (63% and 58%):** class balancing, and which sample trained the replication model.
- **Anterior cingulate region:** no coordinates are given, so either the classifier's cluster or the atlas label.
- **ROC curves:** predictions with or without subject intercepts.
- **Smaller choices:** the ANOVA sphericity correction, response time scale, MPFC cluster region, measure of the insula trend, type of assets–debt correlation, and the volumes used or dropped in ds001734.
- **Bounds I set:** the paper gives no measure for "marginal", "similar" or whether a brain region counts as found. Each is marked in the file as fixed here.

## Missing from the paper
- Raw images for the replication sample.
- Code for preprocessing, whole-brain regression, the SVM and the anterior cingulate analysis. The code for the choice model predates the published one and leaves out MPFC.

The file header also lists inconsistencies within the paper, such as 74 degrees of freedom printed for a sample of 32 and swapped column headings in Table S4.

## End of run

30 turns, 7 minutes, $3.03 at API prices, result: success.
