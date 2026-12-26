# scarano-2023 · claims · run 51898410211

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt; cat tools/claims_check.py | head -80
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls claims | wc -l; ls claims/scarano*; wc paper/*.txt; cat tools/claims_check.py | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-023-30796-5.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl -i "22312216\|scarano" --include=* . --exclude-dir=.git | head; cat papers/datasets/scarano-2023.yaml 2>/dev/null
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
[... 359 more lines not kept]
```

**Agent**

The stored text only names the supplement and does not include it. Before deciding whether the results rest on it, I'll check how the registry records this.

**Agent calls Bash**

```bash
grep -n -B3 -A25 "s41598-023-30796-5" papers/manifest.yaml | head -80; grep -n -i "supplement" docs/*.md .github/workflows/papers.yml tools/*.py | cut -c1-260 | head -50
```

```
5503-    pdf: true
5504-    supplements: 0
5505-  figshare-22312216:
5506:  - doi: 10.1038/s41598-023-30796-5
5507-    status: stored
5508-    version: version of record
5509-    source: PubMed Central (NCBI E-utilities) JATS XML (PMC9995521)
5510-    pdf: false
5511-    supplements: 0
5512-  figshare-22656154:
5513-  - doi: 10.1038/s41467-023-40443-2
5514-    status: stored
5515-    version: version of record
5516-    source: PubMed Central (NCBI E-utilities) JATS XML (PMC10404252)
5517-    pdf: false
5518-    supplements: 3
5519-  figshare-23659896:
5520-  - doi: 10.1038/s41467-023-42380-6
5521-    status: stored
5522-    version: version of record
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR" && git clone --depth 50 https://github.com/tnowotny/bee_al_2021 code_repo 2>&1 | tail -3; cd code_repo && git log -5 --format='%H %ad %s' && ls -la && cat README* | head -80
```

```
Cloning into 'code_repo'...
c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 Wed Jan 31 09:47:09 2024 +0000 Update README.md
9917683e032cad3738eee7a6638fc1d2c701d623 Tue Nov 8 14:25:49 2022 +0000 Updated readme and small fix on comment in experiment3.py.
134242aa33c80c4734bef0544617eaf6ab565024 Wed Jul 28 19:27:30 2021 +0100 Updates to figure 3.
97a99ef5d253c8a2a3b24e4474e6216e786333d3 Tue Jul 27 12:25:08 2021 +0100 Merge branch 'main' of github.com:tnowotny/bee_al_2021
444fc023f1db85500d6c8826f7d8a8fc420353bd Tue Jul 27 12:23:39 2021 +0100 Chaged the range of A that's scanned for teh breadth scan.
total 24
drwxr-xr-x 4 runner runner 4096 Dec 26 04:58 .
drwx------ 7 runner runner 4096 Dec 26 04:58 ..
drwxr-xr-x 7 runner runner 4096 Dec 26 04:58 .git
-rw-r--r-- 1 runner runner 1071 Dec 26 04:58 LICENSE
-rw-r--r-- 1 runner runner 3031 Dec 26 04:58 README.md
drwxr-xr-x 2 runner runner 4096 Dec 26 04:58 src
# bee_al_2021
This repo contains a model of the bee antennal lobe (AL) intended to investigate odour responses in the antennal lobe. The results of using this model are published in (UNDER REVIEW).
The model uses PyGeNN, the Python interface for the GeNN simulator (https://github.com/genn-team/genn).

To use this software you will need PyGeNN installed (see http://genn-team.github.io/genn/documentation/4/html/d8/d99/Installation.html#pygenn for instructions).
There are 3 main python scripts that allow running different investigations of the model. The Jupyter notebooks are for analysing the data and making figures, including all figures in the publication. 

[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "supplement[a-z]* .*\(not in\|not stored\|not available\|missing\|not among\|not under\|not read\|not supplied\)" claims/*.yaml | head; grep -i -h "supplement.*\(not in\|not stored\|not available\|missing\|not among\|not under\|not read\|not supplied\)" claims/*.yaml | head -20
```

```
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/arbabi-2023.yaml
claims/arsenault-2019.yaml
claims/asari-2009.yaml
claims/azimi-2020.yaml
claims/baden-2016.yaml
claims/bezaire-2016.yaml
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
    paragraph 3; Figure S4A and S4B (supplement, not read); Methods, Statistical test for
    reported. The supplement's statistics were not read.
  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
# supplements 1 to 3; Figure 2, figure supplement 1; Figure 6, figure supplement 1) are not in
  criterion: The supplement's legend is not in the text read. For each of the 36 models, the
    Parameters used in this study). The supplement's legend is not in the text read, so the
    C over 60 min and back) is the alternative reading, as the supplement's legend is not in
  - Open, the figure supplements' legends are not in paper/, so the temperatures and windows of figs2, figs3, fig2s1 and fig6s1 rest on the main text; the Figure 10B pie-chart counts are not recorded.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code_repo/src"; wc -l *; cat experiment1.py | head -330; python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('*.ipynb')):
    print('=====',f)
    for c in json.load(open(f))['cells']:
        s=''.join(c['source'])
        print('--',c['cell_type']); print(s[:2500])
E
```

```
230 ALsim.py
    62 ALsimParameters.py
    85 OR.py
   183 check_genome.py
   140 experiment1.py
   107 experiment2.py
   126 experiment3.py
   378 figure2.ipynb
   703 figure3.ipynb
   909 figure_OR_interaction.ipynb
   443 figure_examples.ipynb
    30 genome.py
   133 helper.py
    71 neuron.py
   220 optimize.py
   114 scan_geo_breadth.py
     2 sim.py
   196 synapse.py
  4132 total
import numpy as np
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code_repo/src"; cat experiment3.py; cat experiment2.py | head -200; for f in *.py; do case $f in experiment*) ;; *) echo "== $f"; cat $f | head -150;; esac; done
```

```
<persisted-output>
Output too large (43.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/48298d71-0fdb-4f1e-9ab4-54b658a06cf4/tool-results/bznjm0rbl.txt

Preview (first 2KB):
import numpy as np
import matplotlib.pyplot as plt
import time
from helper import *
from ALsim import ALsim
import sim
import sys
import os
from ALsimParameters import std_paras
import random

"""
Run and experiment to investigate the effect of decreasing response with higher concentration. 
We generate N_odour-1 odours randomly with the following properties: 
1. Each odour has a a Gaussian profile of glomerulus binding (kp1) with sigma drawn from 
   Gauss(mu_sig,sig_sig). 
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p claims/azimi-2020.yaml; tail -30 claims/azimi-2020.yaml; grep -n "title\|description" -A6 papers/match/figshare-22312216.yaml | head -40; python3 - <<'E'
import json
d=json.load(open('targets/figshare.json'))
def f(o):
    if isinstance(o,dict):
        if any('22312216' in str(v) for v in o.values() if not isinstance(v,(list,dict))): print({k:o[k] for k in o if k in('id','name','title','description','summary')}); return
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(d)
E
```

```
# Claims for Azimi, Barzan, Spoida, Surdin, Wollenweber, Mark, Herlitze & Jancke (2020), eLife,
# "Separable gain control of ongoing and evoked activity in the visual cortex by serotonergic
# input", on Dryad 931zcrjgk.
# Text read: the open access full text of the eLife article (PMC7138610, JATS as served by Europe
# PMC), with Results, Materials and methods and the legends of all figure supplements. The stored
# text drops the equations and has no figures, so Equations 1 to 7 were read from the same article's
# XML at Europe PMC and Figures 3 to 9 with their supplements from the images eLife publishes. The
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# analysis code ("custom-written scripts in MATLAB"), so no code was read.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title and
# abstract on Dryad repeat the paper's, and the paper calls it the source data for Figures 3 to 9.
#
# The data the paper used. Adult ePet-Cre mice with ChR2 in serotonergic neurons of the dorsal raphe
# nucleus (DRN) and RCaMP in visual cortex.
#   Imaging, stimulus train: 8 anesthetized mice, 25 to 50 trials, 100 Hz frames, 30 s per condition.
#     Four conditions, V (10 gratings of 200 ms every 3 s), S (gray screen), Vph and Sph (the same
#     with 16 s of DRN photostimulation, from 2.5 s after recording onset).
#   MUA, stimulus train: 9 mice, 25 recordings, 104 multi-units, 10 to 20 trials, the same conditions.
[... 78 more lines not kept]
```

**Agent**

The results name the supplement for the individual EAG data and the model correlations. Figure 2's asterisks aren't in the text either. I'll check whether the open access article serves both.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/pub"; cd "$TMPDIR/pub"; B=https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-023-30796-5/MediaObjects
curl -sSL -m 60 -A Mozilla/5.0 -o art.html -w '%{http_code} %{size_download}\n' https://www.nature.com/articles/s41598-023-30796-5
grep -oE '(https:)?//(static-content|media)[^" ]+(ESM|Fig)[^" ]+' art.html | sort -u | head -40
grep -oiE 'Correction[^<]{0,120}' art.html | sort -u | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR/code_repo/src"; sed -n 55,126p experiment3.py; cat ALsimParameters.py; cat scan_geo_breadth.py | head -114; grep -n "def gauss_odor" -A25 helper.py; grep -n "def make_sdf" -A25 helper.py; sed -n 55,107p experiment2.py
```

```
label= "run"
paras["label"]= label+"_"+connect_I

# In this experiment run without PNs, LNs
paras["n"]["PNs"]= 0
paras["n"]["LNs"]= 0

# Assume a uniform distribution of Hill coefficients inspired by Rospars'
# work on receptors tiling the space of possible sigmoid responses

hill_exp= np.load(paras["dirname"]+"/"+label+"_hill.npy")

# Generate odors 
odors= []
# create a permutation that will be applied to both IAA and geosmin
the_shuffle= np.arange(paras["n_glo"])
random.shuffle(the_shuffle)
# Add a "IAA" odour 
od= gauss_odor(paras["n_glo"], paras["n_glo"]//2, paras["IAA_sigma"], paras["IAA_A"], paras["odor_clip"], paras["IAA_act"], 0.0, 1e-10, 1.0)
od[:,0]= od[the_shuffle,0]
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/pub"; head -c 1500 art.html; echo; E=https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9995521
curl -sSL -m 120 -o supp.zip -w '%{http_code} %{size_download} %{content_type}\n' $E/supplementaryFiles
file supp.zip; unzip -l supp.zip | head -40
curl -sSL -m 60 -o /dev/null -w '%{http_code}\n' "https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC9995521"
```

Result: the fetched text is not kept.

**Agent**

The Europe PMC bundle downloads slowly, probably because of the movie. I'll try the individual open access files in parallel, with short time limits.

**Agent calls Bash**

```bash
cd "$TMPDIR/pub"
S=https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-023-30796-5/MediaObjects/41598_2023_30796_MOESM1_ESM
g(){ curl -sSL -m 50 -o "$1" -w "$1 %{http_code} %{size_download} %{content_type}\n" "$2" 2>&1; }
g m1.pdf $S.pdf & g m1.docx $S.docx &
g s3list.xml "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC9995521" &
for i in 1 2 3 4; do g fig$i.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-023-30796-5/MediaObjects/41598_2023_30796_Fig${i}_HTML.png" & done
g supp2.zip https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9995521/supplementaryFiles &
wait; file *; grep -o '<Key>[^<]*' s3list.xml
```

```
m1.pdf 503 8739 text/html; charset=utf-8
m1.docx 503 8739 text/html; charset=utf-8
s3list.xml 200 3454 application/xml
fig3.png 503 8739 text/html; charset=utf-8
fig4.png 503 8739 text/html; charset=utf-8
fig2.png 503 8739 text/html; charset=utf-8
fig1.png 503 8739 text/html; charset=utf-8
curl: (28) Operation timed out after 50001 milliseconds with 0 bytes received
supp2.zip 000 0 
art.html:   HTML document, ASCII text, with very long lines (6192)
fig1.png:   HTML document, ASCII text, with very long lines (6192)
fig2.png:   HTML document, ASCII text, with very long lines (6192)
fig3.png:   HTML document, ASCII text, with very long lines (6192)
fig4.png:   HTML document, ASCII text, with very long lines (6192)
m1.docx:    HTML document, ASCII text, with very long lines (6192)
m1.pdf:     HTML document, ASCII text, with very long lines (6192)
s3list.xml: XML 1.0 document, ASCII text, with very long lines (3415)
supp.zip:   Zip archive data, at least v2.0 to extract, compression method=deflate
<Key>PMC9995521.1/41598_2023_30796_Fig1_HTML.jpg
<Key>PMC9995521.1/41598_2023_30796_Fig2_HTML.jpg
[... 9 more lines not kept]
```

**Agent**

PMC's open access bucket has the supplement and the figures.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/pmc"; cd "$TMPDIR/pmc"; B=https://pmc-oa-opendata.s3.amazonaws.com/PMC9995521.1
for f in 41598_2023_30796_Fig{1,2,3,4}_HTML.jpg 41598_2023_30796_MOESM1_ESM.docx PMC9995521.1.pdf; do curl -sSL -m 50 -o $f -w "$f %{http_code} %{size_download}\n" $B/$f & done; wait
mkdir -p docx && unzip -oq 41598_2023_30796_MOESM1_ESM.docx -d docx; ls -la docx/word/media
python3 -I - <<'E'
import re
s=open('docx/word/document.xml',encoding='utf8').read()
for p in re.findall(r'<w:p[ >].*?</w:p>',s,re.S):
    t=''.join(re.findall(r'<w:t[^>]*>([^<]*)|<m:t[^>]*>([^<]*)',p) and [a or b for a,b in re.findall(r'<w:t[^>]*>([^<]*)|<m:t[^>]*>([^<]*)',p)])
    r=re.findall(r'r:embed="([^"]+)"',p)
    if t or r: print(r,t)
E
grep -o 'Id="[^"]*"[^>]*media[^"]*' docx/word/_rels/document.xml.rels
```

```
41598_2023_30796_Fig1_HTML.jpg 200 53746
41598_2023_30796_Fig2_HTML.jpg 200 133546
41598_2023_30796_Fig3_HTML.jpg 200 201203
41598_2023_30796_Fig4_HTML.jpg 200 178144
PMC9995521.1.pdf 200 5330258
41598_2023_30796_MOESM1_ESM.docx 200 3212085
total 3128
drwxr-xr-x 2 runner runner    4096 Dec 26 05:01 .
drwxr-xr-x 5 runner runner    4096 Dec 26 05:01 ..
-rw-r--r-- 1 runner runner  493174 Jan  1  1980 image1.png
-rw-r--r-- 1 runner runner  386578 Jan  1  1980 image2.png
-rw-r--r-- 1 runner runner  392939 Jan  1  1980 image3.png
-rw-r--r-- 1 runner runner 1053733 Jan  1  1980 image4.png
-rw-r--r-- 1 runner runner  626158 Jan  1  1980 image5.png
-rw-r--r-- 1 runner runner   65141 Jan  1  1980 image6.png
-rw-r--r-- 1 runner runner  166426 Jan  1  1980 image7.png
[] Geosmin suppresses defensive behaviour and elicits unusual neural responses in honey bees. 
[] Supplementary material:
['rId8'] 
[] Supplementary Fig 1. Individual bees EAG responses. a-c) Voltage changes in response to different concentrations of IAA in presence or absence of geosmin. Individuals represented in red showed a bigger response amplitude in presence of geosmin than in its absence, while those represented in blue showed a comparative lower response when geosmin was present. Statistics are RM-ANOVA followed by Bonferroni multiple comparisons with Control, IAA3, and IAA1 respectively. (d-f). Normalised response amplitude for each individual, connected points correspond to responses from the same bee. Before the normalisation, 1 was added to all the values in (d), in order to prevent the normalising factor from having values between 0 and 1, which was the most frequent situation. Green continuous lines represent the mean normalised experimental response for each combination of odours. Green dashed lines denote the mean (normalised) expected activity from a purely additive interaction. Statistics are Friedman test followed by Dunn’s multiple comparisons with Control, IAA3, and IAA1 respectively. ****: p 
[... 19 more lines not kept]
```

**Agent**

The full supplement is available. Now the figures.

**Agent calls Bash**

```bash
cd "$TMPDIR/pmc"; echo $PWD; python3 -c "
from PIL import Image
for f in ['41598_2023_30796_Fig2_HTML.jpg','docx/word/media/image1.png','41598_2023_30796_Fig3_HTML.jpg']:
    print(f,Image.open(f).size)" ; which pdfimages pdftoppm
```

```
Exit code 1
/tmp/claude-1001/pmc
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/41598_2023_30796_Fig1_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/41598_2023_30796_Fig2_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/docx/word/media/image1.png"
}
```

Result: no output.

## Prompt

[Image: original 1568x2048, displayed at 1531x2000. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/41598_2023_30796_Fig3_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/41598_2023_30796_Fig4_HTML.jpg"
}
```

Result: no output.

**Agent**

Supplementary Figure 1's text is black on a transparent background, so I'll render it on white.

**Agent calls Bash**

```bash
cd "$TMPDIR/pmc"; which convert magick node; mkdir -p "$TMPDIR/scr"; cat > "$TMPDIR/scr/flat.py" <<'E'
import zlib,struct,sys
def run(src,dst):
    d=open(src,'rb').read(); i=8; z=b''
    while i<len(d):
        n,=struct.unpack('>I',d[i:i+4]); t=d[i+4:i+8]; b=d[i+8:i+8+n]; i+=12+n
        if t==b'IHDR': w,h,bd,ct,_,_,il=struct.unpack('>IIBBBBB',b)
        if t==b'IDAT': z+=b
    print(src,w,h,bd,ct,il)
    if ct!=6 or bd!=8 or il: return
    r=zlib.decompress(z); L=w*4; prev=bytearray(L); out=[]; p=0
    for y in range(h):
        f=r[p]; c=bytearray(r[p+1:p+1+L]); p+=1+L
        if f==1:
            for x in range(4,L): c[x]=(c[x]+c[x-4])&255
        elif f==2:
            c=bytearray((a+b)&255 for a,b in zip(c,prev))
        elif f==3:
            for x in range(L): c[x]=(c[x]+(((c[x-4] if x>3 else 0)+prev[x])>>1))&255
        elif f==4:
            for x in range(L):
                a=c[x-4] if x>3 else 0; b=prev[x]; e=prev[x-4] if x>3 else 0
                q=a+b-e; pa=abs(q-a); pb=abs(q-b); pc=abs(q-e)
                c[x]=(c[x]+(a if pa<=pb and pa<=pc else b if pb<=pc else e))&255
        prev=c; A=c[3::4]
        g=bytearray(w*3)
        for k in range(3): g[k::3]=bytes((v*a+255*(255-a))//255 for v,a in zip(c[k::4],A))
        out.append(b'\0'+bytes(g))
    ch=lambda t,b: struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b))
    open(dst,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(b''.join(out),6))+ch(b'IEND',b''))
run(sys.argv[1],sys.argv[2])
E
for i in 1 5 6 7; do timeout 60 python3 -I "$TMPDIR/scr/flat.py" docx/word/media/image$i.png f$i.png & done; wait; ls -la f*.png
python3 -I - <<'E'
t=open('PMC9995521.1.pdf','rb').read(); print(len(t))
E
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
docx/word/media/image6.png 1800 1203 8 6 0
docx/word/media/image5.png 1511 2048 8 6 0
docx/word/media/image7.png 2048 1365 8 6 0
docx/word/media/image1.png 1568 2048 8 6 0
-rw-r--r-- 1 runner runner 418023 Dec 26 05:01 f1.png
-rw-r--r-- 1 runner runner 600093 Dec 26 05:01 f5.png
-rw-r--r-- 1 runner runner  71221 Dec 26 05:01 f6.png
-rw-r--r-- 1 runner runner  89874 Dec 26 05:01 f7.png
5330258
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/f1.png"
}
```

Result: no output.

**Message**

[Image: original 1568x2048, displayed at 1531x2000. Multiply coordinates by 1.02 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/f6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pmc/f7.png"
}
```

Result: no output.

**Message**

[Image: original 2048x1365, displayed at 2000x1333. Multiply coordinates by 1.02 to map to original image.]

**Agent**

Everything needed is readable now. Two quick checks before writing: which corrections the printed p-values imply, and how the registry files claims about simulations.

**Agent calls Bash**

```bash
python3 -I - <<'E'
from math import *
def p(t,n):
    c=gamma((n+1)/2)/(sqrt(n*pi)*gamma(n/2)); N=20000;h=abs(t)/N
    f=lambda x:c*(1+x*x/n)**(-(n+1)/2)
    return 1-2*h*(sum(f(i*h) for i in range(1,N))+(f(0)+f(abs(t)))/2)
for t,n,q in [(3.3,47,.002),(2.4,47,.02),(1.1,47,.27),(.6,47,.57),(2.9,47,.006),(12.1,2,.013),(2.2,13,.047),(1.5,13,.17),(2.6,13,.043),(3.3,6,.02),(2.5,2,.14),(3.2,6,.028)]: print(t,n,round(p(t,n),4),'printed',q)
E
grep -h -B1 -A3 "where: .*[Gg]it[Hh]ub" claims/*.yaml | head -30
grep -l -i "simulat" claims/*.yaml | wc -l; grep -h -i -A6 "criterion: .*\(simulat\|the model\)" claims/*.yaml | head -50
```

```
3.3 47 0.0018 printed 0.002
2.4 47 0.0204 printed 0.02
1.1 47 0.2769 printed 0.27
0.6 47 0.5514 printed 0.57
2.9 47 0.0057 printed 0.006
12.1 2 0.0068 printed 0.013
2.2 13 0.0465 printed 0.047
1.5 13 0.1575 printed 0.17
2.6 13 0.022 printed 0.043
3.3 6 0.0164 printed 0.02
2.5 2 0.1296 printed 0.14
3.2 6 0.0186 printed 0.028
  data: elsewhere
  where: GitHub braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b9248288fa1e52b,
    Simulation directory (model code, rerun)
  criterion: Run Simulation/simulation.py as published (NEST 3.4, NESTML, 1000 granule and 12
    basket cells, channel reversal -85 mV, 20 pS, decay 50 ms, first second discarded; Methods,
--
  data: elsewhere
  where: the paper's per-cell scores, github.com/keon-arbabi/patch-seq-microglia at bb5c0e2
[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/scarano-2023.yaml <<'E'
# Claims for Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny & Haase (2023),
# Scientific Reports, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in
# honey bees", on Figshare 22312216.
E
grep -n -i "author\b\|authors:" -A8 papers/match/figshare-22312216.yaml | head -20; grep -oE '<name[^>]*><surname>[^<]*' -r "$TMPDIR/pmc" --include=*.xml | head; curl -sS -m 40 https://pmc-oa-opendata.s3.amazonaws.com/PMC9995521.1/PMC9995521.1.xml -o "$TMPDIR/pmc/a.xml"; python3 -I - <<E
import re
s=open("$TMPDIR/pmc/a.xml",encoding='utf8').read()
print(re.findall(r'<surname>([^<]*)',s)[:8]); print(re.findall(r'<related-article[^>]*>',s))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/scarano-2023.yaml <<'E'
# Claims for Scarano, Deivarajan Suresh, Tiraboschi, Cabirol, Nouvian, Nowotny & Haase (2023),
# Scientific Reports, "Geosmin suppresses defensive behaviour and elicits unusual neural responses in
# honey bees", on Figshare 22312216.
# Text read: the version of record (PMC9995521, JATS flattened) with its Results, Methods and legends.
# The stored text has neither figures nor the supplement. Figures 1 to 4 and Supplementary Information
# 1 (docx, Supplementary Figures 1 to 7 with legends) were read from the same article's files in the
# PubMed Central open access bucket (pmc-oa-opendata, PMC9995521.1). Supplementary Movies 1 and 2 were
# not viewed; no claim rests on them. All quotes are from the main text.
# Code read: github.com/tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8. It
# holds the antennal lobe model (PyGeNN) and the notebooks for its figures. It holds no analysis code
# for the stinging assay, the EAG or the imaging (the latter "custom MATLAB ... scripts", not linked).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title on
# Figshare calls it the research data for this paper. The registry's match record says it has three
# parts, the stinging assay, the EAG and the calcium imaging; the modelling is in the code above.
#
# The data the paper used. Forager honey bees (Apis mellifera ligustica), Rovereto, Italy. Geo is
# geosmin, IAA is isoamyl acetate, MO is mineral oil (solvent control). Concentrations are vol/vol.
#   Stinging assay: dyads of bees, six odour groups (MO, Geo 10^-6, Geo 10^-3, IAA 10^-1, IAA 10^-1 +
#     Geo 10^-6, IAA 10^-1 + Geo 10^-3), one 3 min trial per dyad, scored 1 when at least one bee
#     stings. Hive and dummy are recorded (random factors of the model).
#   EAG: 24 antennae (14 left, 10 right), one per bee, 15 stimuli (IAA 0, 10^-3, 10^-1, each with Geo
#     0, 10^-6, 10^-5, 10^-4, 10^-3), 2 s long, 10 repetitions.
#   Calcium imaging: 14 bees, fura2 in projection neurons, 10.1 Hz, up to 19 glomeruli (17, 18, 19, 23,
#     25, 28, 29, 33, 35, 36, 37, 38, 42, 43, 47, 48, 49, 52, 60), 3 s before, during and after each
#     stimulus, 10 trials. Odours are Geo 10^-6, Geo 10^-3, IAA 10^-1, the two mixtures, and
#     1-nonanol, acetophenone and 3-hexanol at 5 x 10^-3.
#
# Terms used in the criteria.
#   Stinging model (Methods, Behavioural experiments, Data analysis): a generalized linear model of
#     stinging with odour group as fixed factor, hive and dummy as random factors, pairwise
#     comparisons with glht (R), Benjamini-Hochberg FDR correction, significance at 0.05 (the groups'
#     letters in Figure 1b).
#   EAG amplitude (Methods, EAG, Data analysis): voltage averaged over 1 s before the stimulus
#     subtracted from the voltage averaged over 1 s after onset, averaged over the 10 repetitions.
#     The figures draw a voltage drop as a positive response, in microvolts.
#   Normalized EAG: within each IAA level, each bee's amplitude divided by its amplitude to that level
#     without geosmin. For IAA 0 (MO), 1 is added to all values first. As the amplitudes are in
#     microvolts (axis of Supplementary Fig. 1a), 1 means 1 microvolt.
#   EAG test: a Friedman test over the five stimuli of one IAA level, then Dunn's multiple comparisons
#     of each of the four geosmin concentrations with the stimulus without geosmin (Figure 2 legend).
#     Supplementary Fig. 1a to 1c shows a repeated-measures ANOVA with Bonferroni comparisons on the
#     amplitudes; it is a variant.
#   Glomerular response (Methods, calcium imaging): dF/F = -(F - Fb)/Fb with Fb the mean of the 3 s
#     before the stimulus, averaged over the 10 trials and over the 3 s stimulus (Figure 3c legend).
#   Imaging test: paired t-test over the bees in which the glomerulus was identified, with FDR
#     correction (Methods). Two-sided.
#
# Details the paper leaves open, with the readings its text allows. A criterion names those it needs.
#   Number of dyads: the Figure 1 legend and t(47) give 48 dyads per group. The Methods give 288 bees,
#     "48 bees per group", which would be 24 dyads. The bars of Figure 1b (5/48, 7/48, 21/48) fit 48.
#   Stinging model family: not stated, nor how many comparisons the FDR covers. The outcome is one
#     yes or no per trial, so a binomial model with logit link is the standard choice. Readings are,
#     for the FDR, (a) all 15 pairs of groups, (b) the pairs whose p-value the Results print, (c) no
#     correction. The printed p-values equal the two-sided p of the printed t(47) with no correction,
#     so (c) is what the text prints, while Figure 1b says the letters are corrected.
#   FDR family of the imaging tests: not stated. Readings are (a) the printed p-values, each the t
#     test's own or close to it, (b) Benjamini-Hochberg over the glomeruli within one odour
#     comparison, (c) over all glomeruli and the four odour comparisons. The printed p-values lie
#     between 1.0 and 2.0 times the uncorrected p of the printed t (for example t(13) = -2.2 gives
#     0.047 as printed, t(13) = -2.6 gives 0.022 against 0.043 printed), which is less than (b) over
#     19 glomeruli could give for so few significant ones. Reading (a) therefore uses the uncorrected
#     p-value at 0.05, and (b) and (c) are shown.
#   Sign of the printed t: for IAA against its mixtures the first-named minus the second fits Figure 3b.
#     For Geo 10^-6 against Geo 10^-3 the printed t is negative although Figure 3a shows the larger
#     response to 10^-6. Expected t values are therefore given as magnitudes, and the direction is
#     taken from the text and the figure.
#   Threshold for calling a glomerulus responding, tonic, phasic or inhibited: not stated.
#   Model: the seeds, odours and Hill exponents of the published run are not in the repository. The
#     Hill exponent n is not given in the Methods; the code draws it uniformly from 0.95 to 1.05 per
#     receptor type. k2 of "Geosmin" is 0.003 kHz in the Methods and the code and 0.03 kHz in the
#     Results (where the ratio to IAA is "roughly 1:3").
schema_version: 2
paper: doi:10.1038/s41598-023-30796-5
claims:
- id: fig1b-iaa-increases-stinging
  statement: Isoamyl acetate (10^-1) raises the share of trials with stinging from 15% with mineral
    oil to 50%.
  source: Results, Behavioural responses to geosmin, IAA, and their mixtures, paragraph 1; Figure 1b
  quote: In this group, in 15% of the trials, at least one of the two bees showed stinging behaviour
    against the dummy ... the stinging behaviour increased significantly to 50% stinging
  statistics:
  - test: GLM, pairwise comparison
    statistic: t(47) = 3.3
    p: 0.002
    corrected: FDR (Benjamini and Hochberg)
    n: 48 dyads per group
  expected:
  - quantity: trials with stinging, mineral oil
    value: 15
    tolerance: 1.5
    unit: "%"
  - quantity: trials with stinging, IAA 10^-1
    value: 50
    tolerance: 5
    unit: "%"
  criterion: The stinging model of the header, IAA against MO. Reproduced when both frequencies are
    within tolerance and IAA is higher with p < 0.05. The FDR family is open, with the three
    readings of the header. Should the random factors not be estimable, a GLM without them is shown
    as a deviation.
- id: fig1b-geosmin-alone-no-effect
  statement: Geosmin alone, at 10^-6 or 10^-3, does not change the frequency of stinging compared with
    mineral oil.
  source: Results, Behavioural responses to geosmin, IAA, and their mixtures, paragraph 1; Figure 1b
    (groups sharing the letter a)
  quote: If bees were exposed to geosmin within the arena, no effect on the frequency of stinging
    behaviour was observable
  criterion: A claim of absence, judged on the paper's test, the stinging model of the header with
    FDR-corrected pairwise comparisons (Figure 1b legend). Reproduced when neither geosmin
    concentration differs from MO at p < 0.05; not reproduced when either does. The correction is
    taken over all 15 pairs, as the letters of Figure 1b compare all groups; uncorrected p-values
    are shown. The frequencies are reported either way (the bars of Figure 1b are at about 0.10 for
    10^-6 and 0.15 for 10^-3).
- id: fig1b-low-geosmin-suppresses-iaa-stinging
  statement: Adding geosmin at 10^-6 to isoamyl acetate lowers the frequency of stinging to 25%,
    significantly below isoamyl acetate alone.
  source: Results, Behavioural responses to geosmin, IAA, and their mixtures, paragraph 2; Figure 1b
  quote: with a stinging probability of 25%, a significant reduction of the frequency of this behaviour
    compared with bees exposed to IAA only
  statistics:
  - test: GLM, pairwise comparison
    statistic: t(47) = 2.4
    p: 0.02
    corrected: FDR (Benjamini and Hochberg)
    n: 48 dyads per group
  expected:
    quantity: trials with stinging, IAA 10^-1 + Geo 10^-6
    value: 25
    tolerance: 2.5
    unit: "%"
  criterion: The stinging model of the header, IAA + Geo 10^-6 against IAA. Reproduced when the
    frequency is within tolerance and lower than with IAA at p < 0.05. The FDR family is open, with
    the three readings of the header.
- id: fig1b-low-geosmin-mixture-like-control
  statement: Stinging with isoamyl acetate plus geosmin at 10^-6 does not differ significantly from the
    mineral oil control.
  source: Results, Behavioural responses to geosmin, IAA, and their mixtures, paragraph 2; Figure 1b
  quote: There was no significant difference anymore with respect to the mineral oil control
  statistics:
  - test: GLM, pairwise comparison
    statistic: t(47) = 1.1
    p: 0.27
    corrected: FDR (Benjamini and Hochberg)
    n: 48 dyads per group
  criterion: A claim of absence, judged on the stinging model of the header with FDR over all 15 pairs
    (Figure 1b letters). Reproduced when IAA + Geo 10^-6 does not differ from MO at p < 0.05; not
    reproduced when it does. The uncorrected p-value and the difference in frequency are given.
- id: fig1b-high-geosmin-no-suppression
  statement: With geosmin at 10^-3 in the mixture the suppression is gone. Stinging occurs in 40% of
    trials, not significantly different from isoamyl acetate alone.
  source: Results, Behavioural responses to geosmin, IAA, and their mixtures, paragraph 3; Figure 1b
  quote: when the geosmin concentration in the mixture was 10 –3 , stinging was observed in 40% of the
    cases, which was not significantly different from the behaviour of the bees stimulated with IAA
    only
  statistics:
  - test: GLM, pairwise comparison
    statistic: t(47) = 0.6
    p: 0.57
    corrected: FDR (Benjamini and Hochberg)
    n: 48 dyads per group
  expected:
    quantity: trials with stinging, IAA 10^-1 + Geo 10^-3
    value: 40
    tolerance: 4
    unit: "%"
  criterion: A claim of absence, judged on the stinging model of the header with FDR over all 15 pairs
    (Figure 1b letters). Reproduced when the frequency is within tolerance and IAA + Geo 10^-3 does
    not differ from IAA at p < 0.05; not reproduced when it differs. The bar of Figure 1b is at about
    0.44, not 0.40; both lie within the tolerance. The uncorrected p-value is given.
- id: fig1b-high-geosmin-above-control
  statement: Stinging with isoamyl acetate plus geosmin at 10^-3 is significantly more frequent than
    with mineral oil.
  source: Results, Behavioural responses to geosmin, IAA, and their mixtures, paragraph 3; Figure 1b
  quote: this stinging frequency was again significantly higher than for control bees
  statistics:
  - test: GLM, pairwise comparison
    statistic: t(47) = 2.9
    p: 0.006
    corrected: FDR (Benjamini and Hochberg)
    n: 48 dyads per group
  criterion: The stinging model of the header, IAA + Geo 10^-3 against MO. Reproduced when the mixture
    is higher with p < 0.05. The FDR family is open, with the three readings of the header.
- id: fig2b-geosmin-dose-response
  statement: The antenna's response to geosmin grows with concentration and is significantly above the
    mineral oil control at 10^-4 and 10^-3.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 2;
    Figure 2b; Supplementary Fig. 1d
  quote: Results showed a response significantly different from the mineral oil control at a geosmin
    concentration of 10 –4 or higher. The signals followed the typical exponential amplitude increase
    in response to growing concentrations
  statistics:
  - about: Geo 10^-4 against MO
    test: Friedman test followed by Dunn's multiple comparisons
    p: 0.001
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 24 antennae
  - about: Geo 10^-3 against MO
    test: Friedman test followed by Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 24 antennae
  criterion: The EAG test of the header on the normalized amplitudes at IAA 0 (1 microvolt added).
    Reproduced when Geo 10^-4 and Geo 10^-3 are both above MO at p < 0.05 and the mean normalized
    response rises from 10^-5 to 10^-4 to 10^-3. No exponential fit is reported, so none is
    required. The means read from Figure 2b are about 3.7 and 6.7, given for comparison only.
- id: fig2b-low-geosmin-not-detected
  statement: The antenna's responses to geosmin at 10^-6 and 10^-5 do not differ significantly from the
    mineral oil control.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 2;
    Figure 2b
  quote: The responses to the lowest concentrations of geosmin (10 −5 and 10 –6 ) were not significantly
    different from the control
  criterion: A claim of absence, judged on the EAG test of the header on the normalized amplitudes at
    IAA 0 (Figure 2 legend). Reproduced when neither concentration differs from MO at p < 0.05; not
    reproduced when either does. The repeated-measures ANOVA with Bonferroni comparisons on the
    amplitudes is shown as a variant; Supplementary Fig. 1a marks 10^-5 as significant (**) under it.
- id: fig2c-iaa3-mixtures-increase
  statement: With isoamyl acetate at 10^-3, adding geosmin at 10^-4 or 10^-3 increases the antenna's
    response above isoamyl acetate alone.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 3;
    Figure 2c; Supplementary Fig. 1e
  quote: With Geosmin at concentrations 10 –4 or higher, the signals in response to mixtures were
    significantly increased in comparison to IAA-only stimulation
  statistics:
  - about: IAA 10^-3 + Geo 10^-4 against IAA 10^-3
    test: Friedman test followed by Dunn's multiple comparisons
    p: 0.01
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 24 antennae
  - about: IAA 10^-3 + Geo 10^-3 against IAA 10^-3
    test: Friedman test followed by Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 24 antennae
  criterion: The EAG test of the header on the normalized amplitudes at IAA 10^-3. Reproduced when both
    mixtures are above IAA alone at p < 0.05; partially reproduced when one is. The means read from
    Figure 2c are about 1.3 and 1.8, given for comparison only.
- id: fig2c-iaa3-geo6-not-significant
  statement: With isoamyl acetate at 10^-3, the response seems reduced by geosmin at 10^-6, but not
    significantly.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 3;
    Figure 2c; Supplementary Fig. 1b and 1e
  quote: which seemed reduced in the presence of Geosmin 10 –6 although the effect is not significant
  criterion: The EAG test of the header on the normalized amplitudes at IAA 10^-3. Reproduced when the
    mean normalized response to IAA 10^-3 + Geo 10^-6 is below 1 and does not differ from IAA alone
    at p < 0.05; not reproduced when it differs significantly. Partially reproduced when it is not
    significant but the mean is not below 1.
- id: fig2d-geo5-reduces-iaa-response
  statement: With isoamyl acetate at 10^-1, adding geosmin at 10^-5 significantly reduces the antenna's
    response.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 3;
    Figure 2d; Supplementary Fig. 1f
  quote: the signals showed a reduction when a Geosmin concentration of 10 –5 was present and in this
    case, the difference was significant with respect to IAA
  statistics:
  - test: Friedman test followed by Dunn's multiple comparisons
    p: 0.01
    corrected: Dunn's multiple comparisons
    n: 24 antennae
  criterion: The EAG test of the header on the normalized amplitudes at IAA 10^-1. Reproduced when the
    response to IAA 10^-1 + Geo 10^-5 is below IAA alone at p < 0.05. The mean read from Figure 2d is
    about 0.97, given for comparison only.
- id: figs1c-most-bees-reduced
  statement: In 18 of 24 bees (75%) the response to isoamyl acetate at 10^-1 is smaller when geosmin at
    10^-5 is present.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 3;
    Supplementary Fig. 1c
  quote: 75% of the bees (18 of 24) display a reduced response in presence of Geosmin at a concentration
    of 10 –5 compared to pure IAA at a concentration of 10 –1
  expected:
    quantity: bees with a smaller mean amplitude to IAA 10^-1 + Geo 10^-5 than to IAA 10^-1
    value: 18
    tolerance: 1.8
    unit: bees
  criterion: EAG amplitudes as in the header, not normalized (Supplementary Fig. 1c), counted per bee.
- id: fig2d-geo6-geo4-not-significant
  statement: With isoamyl acetate at 10^-1, geosmin at the behaviourally effective 10^-6 has no
    significant effect on the antenna's response, and no increase is seen until geosmin reaches 10^-3.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 4;
    Discussion, ORN responses, paragraph 1; Figure 2d
  quote: geosmin 10 –6 did not have a significant effect (Fig. 2 d) ... the expected significant increase
    is not observable until a geosmin concentration of 10 –3
  statistics:
  - about: IAA 10^-1 + Geo 10^-3 against IAA 10^-1
    test: Friedman test followed by Dunn's multiple comparisons
    p: 0.001
    p_relation: "<"
    corrected: Dunn's multiple comparisons
    n: 24 antennae
  criterion: The EAG test of the header on the normalized amplitudes at IAA 10^-1. Reproduced when
    Geo 10^-6 does not differ from IAA alone at p < 0.05, Geo 10^-4 is not significantly above it, and
    Geo 10^-3 is above it at p < 0.05. Not reproduced when Geo 10^-6 differs. Partially reproduced
    when Geo 10^-6 does not differ but another part fails.
- id: figs1f-mixture-below-sum
  statement: At isoamyl acetate 10^-1, the antenna's responses to the mixtures are lower than the sum of
    its responses to the two compounds alone.
  source: Results, Olfactory receptor neuron responses at the level of the antennae, paragraph 4;
    Supplementary Fig. 1f (dashed against continuous lines)
  quote: for the behaviourally tested concentration of IAA (10 –1 ), the response amplitudes to mixtures
    were lower than the sum of responses to the individual compounds
  criterion: No test is reported; the paper compares means. For each of the four geosmin
    concentrations, the mean normalized response to the mixture against the mean normalized response
    expected from a purely additive interaction (Supplementary Fig. 1 legend). How the expected value
    treats the solvent response is open. Readings are (a) (IAA + Geo) / IAA from each bee's
    amplitudes, (b) (IAA + Geo - MO) / IAA. Reproduced when the mixture mean is below the expected
    mean at all four concentrations; partially reproduced at three. The dashed lines read from
    Supplementary Fig. 1f are at about 1.01, 1.02, 1.07 and 1.14, given for comparison only.
- id: fig3a-geosmin-low-response-map
  statement: Geosmin at 10^-6 evokes responses in many of the imaged glomeruli, with tonic excitation in
    19, 28 and 36, phasic excitation in 25, 29, 35 and 49, and inhibition in 42, 48 and 60.
  source: Results, Projection neuron responses, paragraph 2; Figure 3a
  quote: It shows tonic excitatory responses in 3 glomeruli (19, 28, 36), phasic excitatory responses in
    other 4 (25, 29, 35, 49), and inhibition in at least 3 glomeruli (42, 48, 60)
  criterion: The paper gives no threshold and no definition of tonic or phasic, and reads them from the
    mean response curves of Figure 3a. The mean curve over bees of dF/F is computed per glomerulus.
    The sign is judged first. For the excited glomeruli the readings are (a) the mean over the 3 s
    stimulus is above zero, (b) the maximum of the mean curve during the stimulus exceeds the
    largest value before it (a standard choice for a brief phasic response); for the inhibited ones
    the mean over the 3 s is below zero. Reproduced when, under one reading, all ten glomeruli have
    the stated sign; partially reproduced when seven to nine do. The numbers for a partial outcome are
    this file's. Whether tonic glomeruli keep a larger share of their early (first second) response
    in the last second than phasic ones is reported and does not decide.
- id: fig3a-geosmin-broader-than-floral
  statement: Geosmin at 10^-6 activates more of the imaged glomeruli than the floral odours 1-nonanol,
    acetophenone and 3-hexanol do, which evoke comparable responses in at most 4 glomeruli.
  source: Results, Projection neuron responses, paragraph 2; Figure 3a
  quote: Geosmin at concentration 10 –6 elicits responses in various glomeruli, the spectrum turns out to
    be broader than those of the floral odour ... while the floral odours elicit comparable responses
    in only up to 4 glomeruli
  expected:
    quantity: largest number of glomeruli responding to one floral odour
    value: 4
    tolerance: 0.4
    unit: glomeruli
  criterion: The paper gives no threshold for a response. The nearest standard it gives is
    "comparable" to the ten geosmin responses it lists (fig3a-geosmin-low-response-map). Readings are
    (a) absolute mean dF/F over the 3 s stimulus at least as large as the smallest of those ten
    glomeruli for Geo 10^-6, (b) the largest absolute value of the mean curve during the stimulus at
    least as large as the smallest of the ten. Reproduced when, under one reading, geosmin has more
    responding glomeruli than each floral odour and no floral odour exceeds 4 (the paper says "up
    to", so fewer also agree). Partially reproduced when geosmin has the most but a floral odour
    exceeds 4.
- id: fig3a-geosmin-high-response-vanishes
  statement: The glomerular responses to geosmin almost completely disappear at the 1000-fold higher
    concentration of 10^-3.
  source: Results, Projection neuron responses, paragraph 2; Figure 3a
  quote: the responses to geosmin disappear almost completely at the 1000-fold higher concentration of 10
    –3 , suggesting a non-monotonic concentration dependence in the projection neuron (PN) response
    pattern
  criterion: The paper gives no measure of the overall disappearance; its tests are in the two claims on
    single glomeruli. From the glomerular response of the header averaged over bees, for the ten
    glomeruli the paper lists as responding to Geo 10^-6, the ratio of the mean absolute response to
    Geo 10^-3 to that to Geo 10^-6. Reproduced when the ratio is below 0.5 and the absolute response
    is smaller at 10^-3 in at least eight of the ten; partially reproduced when only one holds.
    Both bounds are this file's, as "almost completely" is not defined.
- id: fig3a-glomeruli-19-36-geosmin-concentration
  statement: Glomeruli 19 and 36 respond significantly more to geosmin at 10^-6 than at 10^-3.
  source: Results, Projection neuron responses, paragraph 2; Figure 3a and its legend
  quote: Differences between Geosmin 10 –6 and 10 –3 are significant for glomerulus 19 ( t (2) = − 12.1, p
    = 0.013) and glomerulus 36 ( t (13) = − 2.2, p = 0.047)
  statistics:
  - about: glomerulus 19
    test: paired t-test
    statistic: t(2) = -12.1
    p: 0.013
    corrected: FDR
    n: 3 bees
  - about: glomerulus 36
    test: paired t-test
    statistic: t(13) = -2.2
    p: 0.047
    corrected: FDR
    n: 14 bees
  expected:
  - quantity: absolute t, glomerulus 19, Geo 10^-6 against Geo 10^-3
    value: 12.1
    tolerance: 1.21
  - quantity: absolute t, glomerulus 36, Geo 10^-6 against Geo 10^-3
    value: 2.2
    tolerance: 0.22
  criterion: The imaging test of the header. Reproduced when both t values are within tolerance, the
    response to 10^-6 is the larger one, and both p-values are below 0.05 under reading (a) of the
    FDR family; readings (b) and (c) are shown. Partially reproduced when both differences have that
    direction and p < 0.05 but a t value is outside tolerance, or when one glomerulus meets
    everything. The printed sign of t is open (header).
- id: fig3a-glomerulus-28-not-significant
  statement: Glomerulus 28 also seems to respond more to geosmin at 10^-6 than at 10^-3, but the
    difference is not significant because responses vary across bees.
  source: Results, Projection neuron responses, paragraph 2; Figure 3a
  quote: The mean values suggest a difference also in glomerulus 28, but because of the high fluctuation
    across subjects, the effect is not significant
  statistics:
  - test: paired t-test
    statistic: t(13) = -1.5
    p: 0.17
    corrected: FDR
    n: 14 bees
  criterion: The imaging test of the header. Reproduced when the mean response of glomerulus 28 is larger
    for Geo 10^-6 and the paired t-test has p of 0.05 or more without correction (it then has under
    any FDR family). Not reproduced when the corrected test is significant under readings (b) and
    (c). When only the uncorrected test is significant, all are shown and the outcome is partial.
- id: fig3b-iaa-glomeruli-also-geosmin
  statement: All imaged glomeruli that respond to isoamyl acetate also respond to geosmin at 10^-6.
  source: Results, Projection neuron responses, paragraph 3; Discussion, PN responses, paragraph 1;
    Figure 3a and 3b
  quote: Noticeably, all glomeruli responding to IAA, seem also to be responding to geosmin
  criterion: The glomeruli responding to IAA are not listed and no threshold is given. The Discussion
    (Compatibility of the individual results, paragraph 3) says "only 2 responded strongly to IAA",
    which Figure 3b shows as 28 and 36. Readings are (a) the two glomeruli with the largest mean
    response to IAA; (b) every glomerulus whose mean response to IAA is above zero with p < 0.05 in a
    one-sample t-test over bees (a standard choice). A glomerulus responds to geosmin when it is one
    of the ten the Results list for 10^-6. Reproduced when every IAA glomerulus of one reading is
    among them and its mean response to Geo 10^-6 has the listed sign.
- id: fig3b-geo6-changes-iaa-response
  statement: Adding geosmin at 10^-6 to isoamyl acetate changes the response significantly in glomeruli
    49 and 52.
  source: Results, Projection neuron responses, paragraph 3; Figure 3b and its legend
  quote: Differences between pure IAA and IAA + Geosmin 10 –6 are significant for glomerulus 49 ( t (13) =
    -2.6, p = 0.043) and glomerulus 52 ( t (6) = − 3.3, p = 0.02)
  statistics:
  - about: glomerulus 49
    test: paired t-test
    statistic: t(13) = -2.6
    p: 0.043
    corrected: FDR
    n: 14 bees
  - about: glomerulus 52
    test: paired t-test
    statistic: t(6) = -3.3
    p: 0.02
    corrected: FDR
    n: 7 bees
  expected:
  - quantity: absolute t, glomerulus 49, IAA against IAA + Geo 10^-6
    value: 2.6
    tolerance: 0.26
  - quantity: absolute t, glomerulus 52, IAA against IAA + Geo 10^-6
    value: 3.3
    tolerance: 0.33
  criterion: The imaging test of the header. Reproduced when both t values are within tolerance with
    p < 0.05 under reading (a) of the FDR family; readings (b) and (c) are shown. Partially
    reproduced when both have p < 0.05 but a t value is outside tolerance, or when one glomerulus
    meets everything. The text does not state the direction; the sign of IAA minus mixture is
    reported (negative as printed, a larger response to the mixture).
- id: fig3b-glomerulus-19-not-significant
  statement: Glomerulus 19 also seems to differ between isoamyl acetate and its mixture with geosmin at
    10^-6, but not significantly, as it was identified in only three bees.
  source: Results, Projection neuron responses, paragraph 3; Figure 3b and 3c
  quote: Mean values suggest a difference also in glomerulus 19, but the glomerulus is clearly identified
    only in three bees (Fig. 3 c), so the effect is not significant
  statistics:
  - test: paired t-test
    statistic: t(2) = -2.5
    p: 0.14
    corrected: FDR
    n: 3 bees
  expected:
    quantity: bees with glomerulus 19 identified
    value: 3
    tolerance: 0.3
    unit: bees
  criterion: The imaging test of the header. Reproduced when glomerulus 19 is identified in three bees and
    its paired t-test has p of 0.05 or more without correction. Not reproduced when the corrected test
    is significant under readings (b) and (c) of the FDR family. Otherwise partial. The difference
    of the means is reported.
- id: fig3b-geo3-changes-iaa-response
  statement: With geosmin at 10^-3 the differences in glomeruli 49 and 52 disappear, and the mixture
    differs significantly from pure isoamyl acetate in glomerulus 43.
  source: Results, Projection neuron responses, paragraph 3; Figure 3b and its legend
  quote: These differences disappear for the mixture IAA + Geosmin 10 –3 . Response to this mixture is
    significantly different from response to pure IAA for glomerulus 43 ( t (6) = − 3.3, p = 0.02)
  statistics:
  - about: glomerulus 43
    test: paired t-test
    statistic: t(6) = -3.3
    p: 0.02
    corrected: FDR
    n: 7 bees
  expected:
    quantity: absolute t, glomerulus 43, IAA against IAA + Geo 10^-3
    value: 3.3
    tolerance: 0.33
  criterion: The imaging test of the header, IAA against IAA + Geo 10^-3. Reproduced when glomerulus 43
    has t within tolerance and p < 0.05 under reading (a) of the FDR family, and glomeruli 49 and 52
    have p of 0.05 or more without correction. Partially reproduced when only one of the two parts
    holds. Readings (b) and (c) are shown.
- id: fig3b-glomerulus-52-between-mixtures
  statement: The responses to the two mixtures, isoamyl acetate with geosmin at 10^-6 and at 10^-3,
    differ significantly in glomerulus 52.
  source: Results, Projection neuron responses, paragraph 3; Figure 3b legend
  quote: Responses to IAA + Geosmin 10 –6 and IAA + Geosmin 10 –3 differ significantly for glomerulus 52 (
    t (6) = 3.2, p = 0.028)
  statistics:
  - test: paired t-test
    statistic: t(6) = 3.2
    p: 0.028
    corrected: FDR
    n: 7 bees
  expected:
    quantity: absolute t, glomerulus 52, IAA + Geo 10^-6 against IAA + Geo 10^-3
    value: 3.2
    tolerance: 0.32
  criterion: The imaging test of the header. Reproduced when t is within tolerance and p < 0.05 under
    reading (a) of the FDR family; readings (b) and (c) are shown. Partially reproduced when p < 0.05
    but t is outside tolerance. The direction is reported (a larger response with 10^-6 if the
    printed t is first minus second).
- id: fig3b-mixture-is-sum
  statement: No significant interaction between geosmin and isoamyl acetate is detected in the imaged
    glomeruli; the responses to the mixtures appear to be the sum of the responses to the single
    compounds.
  source: Results, Projection neuron responses, paragraph 4; Discussion, PN responses, paragraph 3
  quote: A significant interaction between geosmin and IAA was not detectable and responses to the mixture
    seem to be accurately the sum of the single compound responses
  criterion: A claim of absence whose test is not named. The Methods name one test for the imaging data,
    the paired t-test with FDR correction, so that is used, per glomerulus, on each bee's response to
    the mixture against the sum of its responses to IAA and to geosmin alone, for both geosmin
    concentrations. The FDR family is open, over the glomeruli within one mixture or over all
    glomeruli and both mixtures. Reproduced when no glomerulus is significant at corrected
    p < 0.05 under either; not reproduced when one is under both. When the two families disagree the
    claim rests on an assumption. A geosmin by IAA interaction in a repeated-measures ANOVA cannot be
    formed without a response to the solvent, so it is a variant only if one was recorded. The mean
    difference from the sum is reported per glomerulus, with uncorrected p-values.
- id: fig3c-stereotyped-across-bees
  statement: The glomerular response pattern, averaged over the stimulus, is highly similar from bee to
    bee, as shown for isoamyl acetate with geosmin at 10^-6.
  source: Results, Projection neuron responses, paragraph 1; Figure 3c
  quote: these glomerular signals showed highly stereotypical response patterns across bees (Fig. 3 c shows
    the IAA geosmin mixture as an example)
  criterion: The paper shows this by a map and gives no measure, so one is fixed here. For IAA + Geo
    10^-6, the glomerular response of the header per bee, and Pearson's correlation between each pair
    of bees over the glomeruli identified in both. Reproduced when the median correlation is above
    0.5 and glomeruli 28 and 36, the two bright rows of Figure 3c, are the two strongest in the mean
    over bees. Partially reproduced when one holds. The bound of 0.5 is this file's.
- id: fig4d-model-geosmin-nonmonotonic
  statement: In the antennal lobe model, the projection neuron response to a broadly tuned odour
    ("Geosmin") first rises and then falls with concentration, while the response to an odour of
    average width and high activation ("IAA") is essentially monotonic.
  source: Results, Computational modelling, paragraph 2; Figure 4d
  quote: As can be seen in Fig. 4 d, “Geosmin” shows a non-monotonic response as a function of
    concentration while “IAA” is essentially monotonic
  data: elsewhere
  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
    rerun; the published run's output is not deposited)
  criterion: Run experiment1.py with ino 0 and connectivity hom, the settings of figure3.ipynb (100
    odours, 25 concentrations from 10^-7 to 10^-1, 3 s each). The response is the SDF (Gaussian, 100 ms)
    averaged over the 5 projection neurons of the strongest glomerulus and over the 3 s (Figure 4d
    legend; figure3.ipynb). Monotonicity m is as in the Methods. Reproduced when the "Geosmin" maximum
    lies below 10^-3 and its response at 10^-3 is less than half that maximum ("essentially
    disappears" there, Results, paragraph 4), and m of "IAA" is closer to 0 than m of "Geosmin".
    Figure 4d itself shows "IAA" falling slightly above 10^-2, so m = 0 is not required. The bound of
    a half is this file's. The seed is not given; ten runs with different seeds are a standard
    choice, and the outcome is that of the majority.
- id: figs6-monotonicity-width-correlation
  statement: Across the 100 model odours, broader receptor profiles go with less monotonic projection
    neuron responses (R = -0.802 for the maximal and -0.862 for the time-averaged response).
  source: Results, Computational modelling, paragraph 2; Supplementary Fig. 6 (R values in its legend)
  quote: We found that the monotonicity (see “ Methods ” for a formal definition) or lack thereof of odour
    responses strongly correlates with the width of the odour profile
  data: elsewhere
  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
    rerun; the published run's output is not deposited)
  expected:
  - quantity: Pearson R of odour width and monotonicity, maximal SDF
    value: -0.802
    tolerance: 0.0802
  - quantity: Pearson R of odour width and monotonicity, averaged SDF
    value: -0.862
    tolerance: 0.0862
  criterion: The run of fig4d-model-geosmin-nonmonotonic, m = (x(10^-1) - max(x)) / mean(x) over the 25
    concentrations, for the maximal and the averaged SDF. The glomerulus is open. Readings are (a) the
    strongest glomerulus over all concentrations (figure3.ipynb), (b) the maximum or average across
    all glomeruli (Methods, Monotonicity of odour responses in the model). The width is open too.
    Readings are (i) sigma of the profile (axis of Supplementary Fig. 6, where "Geosmin" is at 10),
    (ii) the standard deviation over receptor types of the profile divided by its maximum
    (figure3.ipynb). The notebook defines m with the opposite sign. Reproduced when, under one
    combination, both R values are within tolerance of the mean over ten seeds; partially reproduced
    when both are negative with p < 0.05. As "Geosmin" lies far from the other odours, R without it
    is reported.
- id: figs3-breadth-decisive
  statement: Of sensitivity, breadth and activation, the breadth of an odour's receptor profile decides
    whether the model's projection neuron response is non-monotonic; for very broad profiles the
    response vanishes.
  source: Results, Computational modelling, paragraph 2; Discussion, Neuronal network model; Supplementary
    Fig. 3, 4 and 5
  quote: We found that the breadth of the response was the decisive factor leading to non-monotonic
    response-concentration relationships in the PN
  data: elsewhere
  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
    rerun; the published run's output is not deposited)
  criterion: Run scan_geo_breadth.py with ino 0 and connectivity hom. It crosses three sensitivities (eta
    4.4 minus 1, 4.4, plus 1), three activations (k2 0.003 halved, as is, doubled) and eleven breadths
    (sigma 1 to 100), the grid of Supplementary Fig. 5. m of the averaged SDF of the strongest
    glomerulus is computed per odour. "Decisive" is not defined. Reproduced when, in all nine
    combinations of sensitivity and activation, m is lower at sigma 10 than at sigma 1 and the largest
    response at sigma 100 is below that at sigma 1, and the range of the mean m over breadths up to
    sigma 10 exceeds its range over sensitivities and over activations. Partially reproduced when the
    first part holds in at least five combinations. These bounds are this file's.
- id: fig4b-model-orn-mixture-suppression
  statement: In the model, when "Geosmin" activates receptors less than "IAA" does, the summed receptor
    neuron spikes to their mixtures show suppression effects like those of the EAG.
  source: Results, Computational modelling, paragraph 3; Figure 4b
  quote: the responses exhibited suppression effects that showed commonalities with the experimental
    observations
  data: elsewhere
  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
    rerun; the published run's output is not deposited)
  criterion: Run experiment3.py (receptor neurons only, the 15 stimuli of the EAG, peaks 30 receptor
    types apart) and sum the spikes of all receptor neurons per stimulus, as in figure2.ipynb. k2 of
    "Geosmin" is open. Readings are (a) 0.003 kHz (Methods; code), (b) 0.03 kHz (Results). The paper
    does not define the suppression. Its nearest definition is a mixture response below the sum of the
    single responses (Results, antennae, paragraph 4). Reproduced when, under one reading, at IAA
    10^-1 all four mixtures are below the sum of the single responses less the count without odour,
    and "Geosmin" alone rises with concentration. Whether any mixture falls below IAA alone is
    reported; in Figure 4b none does at IAA 10^-1.
- id: figs7-overlap-sets-interaction
  statement: In the model, geosmin suppresses the receptor neurons' response to IAA when the two receptor
    profiles overlap strongly, and the responses are more additive when they overlap little.
  source: Results, Computational modelling, paragraph 3; Supplementary Fig. 7
  quote: For small distances (large overlap), the syntopic suppression of IAA responses dominates, and for
    large distances (small overlap) the responses are more additive
  data: elsewhere
  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
    rerun; the published run's output is not deposited)
  criterion: experiment3.py run with the distance between the peaks (geo_shift) at 5, 10, 20, 30, 50 and
    80 receptor types (Supplementary Fig. 7), spikes summed as in fig4b-model-orn-mixture-suppression,
    with both readings of k2. Reproduced when, under one reading, at IAA 10^-1 the mixture with Geo
    10^-3 is below IAA alone at distances 5 and 10 and above it at 50 and 80, and the ratio of the
    mixture to the additive sum is higher at 80 than at 5.
- id: fig4e-model-patterns-like-imaging
  statement: The model's projection neuron patterns resemble the imaging data. "Geosmin" gives a moderate
    response at 10^-6 that essentially disappears at 10^-3, adding 10^-6 to "IAA" has almost no
    visible effect, and adding 10^-3 sharpens the response profile somewhat.
  source: Results, Computational modelling, paragraph 4; Figure 4e
  quote: Overall, the responses look similar to the experimental data with a moderate response to “Geosmin”
    10 –6 , which essentially disappears at 10 –3 . In the mixtures, adding “Geosmin” 10 –6 to IAA 10
    –1 has almost no visible effects while adding “Geosmin” 10 –3 appears to sharpen the response
    profile somewhat
  data: elsewhere
  where: GitHub tnowotny/bee_al_2021 at commit c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (model code,
    rerun; the published run's output is not deposited)
  criterion: Judged by eye in the paper, so measures are fixed here. Run experiment1.py, then
    experiment2.py for odours 0 and 1, with ino 0 and connectivity hom (figure2.ipynb), and take the
    SDF averaged over the 5 projection neurons of each glomerulus and the 3 s. Reproduced when (i) the
    largest glomerular response to "Geosmin" at 10^-3 is less than half that at 10^-6; (ii) the
    patterns of IAA 10^-1 with and without Geo 10^-6 correlate above 0.95 over glomeruli; (iii) with
    Geo 10^-3 the strongest tenth of the glomeruli of IAA alone gain on average more than the other
    responding ones (above zero to IAA). Partially reproduced when two hold. The bounds are this
    file's.
E
python tools/claims_check.py claims/scarano-2023.yaml paper/*.txt; echo exit $?
grep -n -w -i "rather" claims/scarano-2023.yaml; grep -nP "[\x{2014}]" claims/scarano-2023.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/scarano-2023.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')],sum(x.get('data')=='elsewhere' for x in c))"
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/scarano-2023.yaml` with 32 claims. The quote checker passes with 0 problems, and nothing is committed.

**Text read**
- **Main text:** the version of record (PMC9995521), including Methods and legends.
- **Supplement:** neither it nor the figures were under `paper/`. I took both from the article's files in PubMed Central's open access bucket and continued. The supplement is a docx with Supplementary Figs 1 to 7; the two movies were not viewed.
- **If the supplement must be stored first:** the second reader has only the stored text, so `41598_2023_30796_MOESM1_ESM.docx` should be added there. The R values in `figs6-monotonicity-width-correlation` appear only in it.
- **Code:** `tnowotny/bee_al_2021` at c07d766, which holds the antennal lobe model only. No analysis code is linked for the stinging, EAG or imaging data.

**Claims**

| Part | Claims |
|---|---|
| Stinging | 6 |
| EAG | 8 |
| Calcium imaging | 12 |
| Model (`data: elsewhere`, a rerun of the code) | 6 |

All 32 have quotes and criteria, 15 have statistics and 11 have expected values.

**Left open by the paper, with the readings named**
- **Stinging FDR:** all 15 pairs, only the printed pairs, or none. The printed p-values match uncorrected ones. The model family is not stated, so binomial is the standard choice.
- **Number of dyads:** the legend and t(47) give 48 per group, while the Methods' 288 bees imply 24. The bars fit 48.
- **Imaging FDR:** as printed, per odour comparison, or over all comparisons. The printed p-values are 1 to 2 times the uncorrected ones.
- **Sign of t:** it is inconsistent for geosmin 10⁻⁶ against 10⁻³, so t values are matched as magnitudes.
- **Imaging responses:** no threshold defines responding, tonic, phasic or inhibited glomeruli. The interaction test is not named, so I used the paired t-test from the Methods.
- **EAG additive sum:** with or without subtracting the solvent response.
- **Model:** geosmin's k2 is 0.003 in the Methods and code but 0.03 in the Results. The glomerulus and odour width used for monotonicity also have two readings each.

Where the paper judges by eye ("almost completely", "highly stereotypical"), the numerical bounds are mine; most are labelled "this file's" in the criterion.

**Missing from the paper**
- Exact EAG p-values, except one; the rest are asterisk bounds.
- p-values for the geosmin-only stinging comparisons.
- Any test for the additive EAG comparison or for stereotypy across bees.
- The published model run's seeds and output.

## End of run

34 turns, 7 minutes, $2.11 at API prices, result: success.
