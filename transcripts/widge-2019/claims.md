# widge-2019 · claims · run 51948976775

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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

**Agent calls Bash**

```bash
cat tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls -la paper claims; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims | grep -i widge; python -c "
import json;print(json.dumps(json.load(open('schemas/claims.schema.json')),indent=1))" | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-019-09557-4.txt",
 "limit": 420,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext; python -c "import fitz" ; python -c "import pypdf"; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && wc $TMPDIR/supp.txt; cat papers/datasets/widge-2019.yaml; ls papers | head; ls questions | grep widge
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-019-09557-4.txt",
 "offset": 420,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool qpdf gs uv pip; python -m pip download pypdf -d $TMPDIR/x 2>&1 | tail -2
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-019-09557-4.supp-41467_2019_9557_MOESM1_ESM.pdf",
 "pages": "1-20"
}
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
Saved /tmp/claude-1001/x/pypdf-7.4.2-py3-none-any.whl
Successfully downloaded pypdf
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper text, Methods and supplement are all present. Next I'll read the paper's linked code to see which details it settles.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/mghneurotherapeutics/EMOTE-afMSIT repo && cd repo && git log -3 --format='%H %ad %s' && git ls-files | head -100 && du -sh .
```

```
16347125634f584175dcb16427db6a99740319fd Thu Mar 21 14:48:37 2019 -0400 Create LICENSE
6ac81328fee0cf59803ba98829fcf7dcc4087062 Fri Mar 8 10:22:19 2019 -0500 added requirements file
37c729f496fcdb3b4220f2f08c86f856a7f82cae Fri Mar 8 10:21:15 2019 -0500 public reorganization
.gitignore
LICENSE
README.md
notebooks/afMSIT_Preprocessing.ipynb
notebooks/afMSIT_Primary.ipynb
notebooks/figures_01.ipynb
notebooks/figures_02.ipynb
notebooks/figures_03.ipynb
requirements.txt
scripts/cmdline/afMSIT_fwe.py
scripts/cmdline/afMSIT_permutations.csh
scripts/cmdline/afMSIT_permutations.py
scripts/cmdline/afMSIT_sloc.py
scripts/cmdline/cmap_utils.py
scripts/cmdline/madrs_permutations.csh
scripts/cmdline/madrs_permutations.py
scripts/cmdline/rt_permutations.csh
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/venv && uv venv -q $TMPDIR/venv/v && uv pip install -q --python $TMPDIR/venv/v/bin/python pymupdf && $TMPDIR/venv/v/bin/python -I -c "
import fitz,sys
d=fitz.open(sys.argv[1])
for p in (1,2,3,5,7,8,9,11,12):
    d[p].get_pixmap(dpi=90).save(sys.argv[2]+'/s%02d.png'%(p+1))
" paper/*.pdf $TMPDIR; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code && python -I - <<'E'
import json,glob
for f in sorted(glob.glob('repo/notebooks/*.ipynb')):
    nb=json.load(open(f)); out=[]
    for i,c in enumerate(nb['cells']):
        out.append(f"##[{i}] {c['cell_type']}\n"+''.join(c['source']))
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            if t: out.append('>>> '+t[:2500])
    n=f.split('/')[-1][:-6]+'.txt'; s='\n'.join(out); open(n,'w').write(s); print(n,len(s))
E
wc -c repo/scripts/cmdline/*.py; cat repo/README.md
```

```
afMSIT_Preprocessing.txt 22627
afMSIT_Primary.txt 29739
figures_01.txt 65909
figures_02.txt 28996
figures_03.txt 19073
 1638 repo/scripts/cmdline/afMSIT_fwe.py
 4642 repo/scripts/cmdline/afMSIT_permutations.py
 2573 repo/scripts/cmdline/afMSIT_sloc.py
 2519 repo/scripts/cmdline/cmap_utils.py
 3999 repo/scripts/cmdline/madrs_permutations.py
 3217 repo/scripts/cmdline/rt_permutations.py
 4450 repo/scripts/cmdline/subject_permutations.py
23038 total
# afMSIT
Repository for code associated with:

> Widge, A. S., Zorowitz, S., Basu, I., Paulk, A. C., Cash, S. S., Eskandar, E. N., Deckersbach, T., Miller, E. K., Dougherty, D. D. Deep Brain Stimulation of the Internal Capsule Enhances Human Cognitive Control and Prefrontal Cortex Function. Nature Communications.

## Notes
Analysis code is stored in Jupyter notebooks found in the folder of the same name. Much of this code was written in 2016 with MNE version 0.12. Some functions have been changed/deprecated in the meanwhile.
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s06.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s02.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s08.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat afMSIT_Preprocessing.txt; cd - >/dev/null
```

```
##[0] markdown
# Section 1: Preprocessing
## Behavior Analysis
### Generate trial regressors
##[1] code
import os
import numpy as np
from pandas import concat, read_csv
from scipy.stats import gamma
def normalize(arr): return (arr - arr.min()) / (arr.max() - arr.min())

root_dir = '/space/sophia/2/users/EMOTE-DBS/afMSIT/behavior'
subjects = ['BRTU', 'CHDR', 'CRDA', 'JADE', 'JASE', 'M5', 'MEWA', 'S2']
threshold = 0.005

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Load / Concatenate / Prepare Data.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
df = []
for subject in subjects:
[... 566 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat afMSIT_Primary.txt; cd - >/dev/null
```

```
##[0] markdown
# Section 2: Primary Analyses
## Sensor Space Analysis
### Prepare time domain epochs.
##[1] code
import os
import numpy as np
from mne import read_epochs
from mne.filter import low_pass_filter
from pandas import read_csv, concat

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## Subject level parameters.
subjects = ['BRTU', 'CHDR', 'CRDA', 'JADE', 'JASE', 'M5', 'MEWA', 'S2']
task = 'msit'
event_id = ['FN', 'FI', 'NN', 'NI']
analysis = 'resp'
[... 832 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat repo/scripts/cmdline/{afMSIT_fwe,afMSIT_permutations,afMSIT_sloc,madrs_permutations,rt_permutations,subject_permutations}.py; cat repo/scripts/cmdline/*.csh; cd - >/dev/null
```

```
import os, sys
import numpy as np

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

space = sys.argv[1]
analysis = sys.argv[2]
label = sys.argv[3]
fmax = sys.argv[4]
model = sys.argv[5]

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Compute p-values.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

root_dir = '/space/sophia/2/users/EMOTE-DBS/afMSIT'
results_dir = os.path.join(root_dir, space, model)

[... 704 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && head -c 36000 figures_01.txt
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5d0154fd-ca5d-4568-a899-f8f0d8b81d6c/tool-results/b06ec78cj.txt

Preview (first 2KB):
##[0] markdown
# Figures (Original Submission)
##[1] markdown
### MSIT Overlay
##[2] code
import os
from surfer import Brain
%matplotlib qt4

fs_dir = '/autofs/space/sophia_002/users/EMOTE-DBS/freesurfs'
subj_dir = os.environ["SUBJECTS_DIR"]

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && tail -c +36001 figures_01.txt
```

```
'BIC'] * 6 ])
fits = DataFrame(dict(Fit = np.concatenate([AICs,BICs]),
                      Model = variables,
                      Metric = metrics))
fits.Fit = np.sign(fits.Fit) * np.log(np.abs(fits.Fit))
##[31] code
## Plotting
fig, ax = plt.subplots(1,1,figsize=(10,5))
sns.set(style="white", font_scale=1.75)
g = sns.pointplot(x='Model', y='Fit', hue='Metric', data=fits, 
               palette='colorblind', kind='point', ax=ax, legend=1)

## Flourishes
ax.legend_.set_title(None)
ax.set(xlabel='', yticks=[-8.52, -8.50, -8.48])
ax.set_xticklabels(fits.Model.unique(), ha='left', rotation=-15, fontsize='18')
ax.set_ylabel('Model Deviance (Log Scale)')

sns.despine()
plt.tight_layout()
[... 853 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat figures_02.txt
```

```
##[0] markdown
# Figures (Manuscript Revisions)
##[1] code
import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="white")
sns.set_context('notebook', font_scale=1.25)
np.random.seed(47404)
%matplotlib inline
##[2] markdown
## Figure 1: Panels C/D should reflect SEM.
##[3] code
import ptitprince as pt
from pandas import read_csv
sns.set_context('notebook', font_scale=2)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Load and preprocess data. 
[... 876 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat figures_03.txt
```

```
##[0] markdown
# Figures (Manuscript Accepted)
##[1] markdown
# Figure 1, Panels C/D
##[2] code
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pandas import read_csv
sns.set_style('white')
sns.set_context('notebook', font_scale=2.25)
%matplotlib inline

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Load and preprocess data. 
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## Load data.
df = read_csv('behavior/EMOTE_behav_data.csv')

[... 550 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n "^##\[" figures_01.txt | head -60; sed -n '/^##\[5\]/,/^##\[17\]/p' figures_01.txt | head -c 29000
```

```
1:##[0] markdown
3:##[1] markdown
5:##[2] code
47:##[3] code
59:##[4] markdown
61:##[5] markdown
63:##[6] code
138:##[7] markdown
140:##[8] code
257:##[9] markdown
259:##[10] code
348:##[11] markdown
350:##[12] markdown
352:##[13] code
393:##[14] markdown
395:##[15] code
496:##[16] code
516:##[17] markdown
518:##[18] code
643:##[19] markdown
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n '/^##\[17\]/,/^##\[32\]/p' figures_01.txt | head -c 29000
```

```
##[17] markdown
### DLPFC_5-LH Theta
##[18] code
import os
import numpy as np
import pylab as plt
import seaborn as sns
from pandas import read_csv
sns.set(style="white", font_scale=1.00)

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define parameters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## I/O parameters.
space = 'source'
model_name = 'revised'

label = 'dlpfc_5-lh'
freq = 'theta'
[... 582 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/venv/v/bin/python -I -c "
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
p=d[7]; p.get_pixmap(dpi=220,clip=pymupdf.Rect(60,60,480,350)).save(sys.argv[2]+'/z4.png')
p=d[9]; p.get_pixmap(dpi=130).save(sys.argv[2]+'/z5.png')
" paper/*.pdf $TMPDIR
mkdir -p $TMPDIR/figs; for i in 1 2 3 4 5; do curl -sSL -m 60 -o $TMPDIR/figs/f$i.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41467-019-09557-4/MediaObjects/41467_2019_9557_Fig${i}_HTML.png" -w '%{http_code} %{size_download} %{content_type}\n'; done
```

Result: the fetched text is not kept.

**Agent**

The publisher's site returned 503 for every image. Europe PMC is where the supplied text came from, and it has a public open-access file service, so I'll try that once.

**Agent calls Bash**

```bash
rm -f $TMPDIR/figs/*; cd $TMPDIR/figs && curl -sSL -m 180 -o s.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6449385/supplementaryFiles?includeInlineImage=true" -w '%{http_code} %{size_download} %{content_type}\n'; file s.zip; python -I -m zipfile -l s.zip
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z5.png"
}
```

Result: the fetched text is not kept.

Result: no output.

Result: no output.

**Agent**

The supplement figure shows that the response-locked Fz cluster runs from about -0.61 to -0.30 s, so the printed "295" has lost its minus sign. Europe PMC also returned the main figures.

**Agent calls Bash**

```bash
cd $TMPDIR/figs && python -I -m zipfile -e s.zip out && ls out/*.jpg out/*/*.jpg 2>/dev/null; cd - >/dev/null
```

```
out/41467_2019_9557_Fig1_HTML.jpg
out/41467_2019_9557_Fig2_HTML.jpg
out/41467_2019_9557_Fig3_HTML.jpg
out/41467_2019_9557_Fig4_HTML.jpg
out/41467_2019_9557_Fig5_HTML.jpg
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/out/41467_2019_9557_Fig5_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/out/41467_2019_9557_Fig3_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/out/41467_2019_9557_Fig4_HTML.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/out/41467_2019_9557_Fig2_HTML.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/venv/v/bin/python scipy pillow; $TMPDIR/venv/v/bin/python -I - $TMPDIR <<'E'
import sys,math
from PIL import Image
from scipy import stats as s
im=Image.open(sys.argv[1]+'/figs/out/41467_2019_9557_Fig3_HTML.jpg')
im.crop((0,170,470,330)).resize((1410,480),3).save(sys.argv[1]+'/a.png')
im.crop((500,60,710,450)).resize((840,1560),3).save(sys.argv[1]+'/b.png')
def p(r,n):
    t=r*math.sqrt((n-2)/(1-r*r)); return round(2*s.t.sf(abs(t),n-2),3), round(2*s.norm.sf(abs(math.atanh(r))*math.sqrt(n-3)),3)
for r,ns in ((.76,(8,)),(.05,(13,14)),(-.49,(13,14)),(.14,(7,8))):
    for n in ns: print(r,n,p(r,n))
for cc in (True,False):
    z=(12.5-5-(.5 if cc else 0))/math.sqrt(25*11/12); print('MWU U=5 5v5 one/two sided',s.norm.sf(z),2*s.norm.sf(z))
E
grep -c . claims/athalye-2023.yaml; grep -ln "VALUE NOT FOUND\|printed in the figure" claims/*.yaml | head
```

```
0.76 8 (np.float64(0.029), np.float64(0.026))
0.05 13 (np.float64(0.871), np.float64(0.874))
0.05 14 (np.float64(0.865), np.float64(0.868))
-0.49 13 (np.float64(0.089), np.float64(0.09))
-0.49 14 (np.float64(0.075), np.float64(0.075))
0.14 7 (np.float64(0.765), np.float64(0.778))
0.14 8 (np.float64(0.741), np.float64(0.753))
MWU U=5 5v5 one/two sided 0.07183604090348011 0.14367208180696023
MWU U=5 5v5 one/two sided 0.05859254359906901 0.11718508719813801
1150
claims/allen-2026.yaml
claims/balakrishnan-2025.yaml
claims/berg-2020.yaml
claims/chinta-2023.yaml
claims/cogno-2023.yaml
claims/dalley-2026.yaml
claims/iram-2024.yaml
claims/lakhani-2024.yaml
claims/mannino-2024.yaml
claims/mizuseki-2009.yaml
```

**Agent**

The recorded sample sizes check out. The printed resting-state p = 0.072 only comes from a one-sided Mann-Whitney test, which the claim has to say. Next, the zoomed cluster extents.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/b.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s04.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
grep -n -i "in the figure\|VALUE NOT FOUND" claims/allen-2026.yaml claims/cogno-2023.yaml claims/iram-2024.yaml | head -20; head -60 claims/allen-2026.yaml
```

```
claims/allen-2026.yaml:1001:  - Checker. The one VALUE NOT FOUND (fig1e-blood-pco2, -1655.776) is printed so in Supplementary Table 2; the checker formats it as -1655.78. Unchanged.
claims/cogno-2023.yaml:1478:  - Open. fig3b-locking-all records p = 6.1e-5 where the text prints "6.1 × 10 5" (the checker's VALUE NOT FOUND); with n = 15 and W = 120 the exact two-sided signed-rank p is 2/2^15 = 6.1e-5, so the value stands. The test's null value is not stated, as the criterion says.
claims/iram-2024.yaml:538:    and S3G print no p-value. The checker's VALUE NOT FOUND lines for these are values printed only
# Claims for Allen, Yan, Kuan et al. (2026), Communications Biology 9:229, "Neurometabolic
# rewiring in squid (Sepioteuthis lessoniana) optic lobes drives behavioral plasticity and visual
# integration under environmental acidification", on Dryad dataset doi:10.5061/dryad.rjdfn2zqz.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-25,
# protocol pilot-19 as stated in docs/protocol.md.
#
# Text read: the version of record (Communications Biology PDF, uploaded by Ben Dichter), its
# extracted text with the main text, Methods, figure legends and the one supplement PDF
# (Supplementary Figures 1 to 5 and Supplementary Tables 1 to 5). Figure pages 3, 7, 8, 9 and 10
# of the PDF were opened only to read the significance letters of Figures 1B to 1F, 2D and 2H and
# the axes of Figure 3C and 3D. The supplementary data files the Methods name ("Supplementary
# data: DET Results" and "GSEA results") are not under paper/; only the claim
# chronic-nachr-subunits-down rests on them.
#
# Code read: none. The paper links no code repository. Its Data availability says the
# bioinformatics code and "custom scripts, if any" are in the Dryad deposit itself, which the
# reader does not open; statistics were run in GraphPad Prism v10.2.3 and R v4.3.2 (logistic
[... 43 more lines not kept]
```

**Agent**

Before writing, I'm checking which reading of the unnamed "binomial test" gives the printed error rates and p = 0.48.

**Agent calls Bash**

```bash
$TMPDIR/venv/v/bin/python -I - <<'E'
from scipy import stats as s
print(35/2016,34/2016,247/4032, 14*288-247)
for a,b,l in ((35,34,'ON v OFF'),(34,35,'OFF v ON')):
    for alt in('two-sided','greater','less'):
        print(l,alt,round(s.binomtest(a,2016,b/2016,alternative=alt).pvalue,3), 'half', round(s.binomtest(a,69,.5,alternative=alt).pvalue,3))
print(s.fisher_exact([[35,1981],[34,1982]]), s.fisher_exact([[35,1981],[34,1982]],'greater'))
E
sed -n 60,130p claims/allen-2026.yaml
```

```
0.017361111111111112 0.016865079365079364 0.06125992063492063 3785
ON v OFF two-sided 0.862 half 1.0
ON v OFF greater 0.455 half 0.5
ON v OFF less 0.612 half 0.595
OFF v ON two-sided 0.932 half 1.0
OFF v ON greater 0.591 half 0.595
OFF v ON less 0.477 half 0.5
SignificanceResult(statistic=np.float64(1.029931407191852), pvalue=1.0) SignificanceResult(statistic=np.float64(1.029931407191852), pvalue=np.float64(0.49999999999999983))
# - The Results cite "Fig. 3E" and "Fig. 3F" for the left and front zone durations; these are Fig.
#   2E and 2F.
# - The Methods say the footage was recorded at five frames per second and that coordinates were
#   recorded every 0.1 s; the Fig. 2B legend counts 6,000 observations per squid (10 per s).
schema_version: 2
paper: doi:10.1038/s42003-025-09506-6
claims:
- id: fig1b-metabolic-rate
  statement: Routine metabolic rate was 16.9 (control), 18.9 (acute-OA) and 23.9 (chronic-OA) umol
    O2 per g fresh mass per h; chronic-OA squid had a 41% higher rate than controls, and acute-OA
    did not differ from either.
  source: Results, Metabolic and homeostatic performances, paragraph 1; Figure 1B; Supplementary
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/widge-2019.yaml <<'EOF'
# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
# Nature Communications 10:1536 (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
# dataset ds001784.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
# 5h are printed only there. The peer review file was not read. The dataset was not looked at.
#
# Code read: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit
# 16347125634f584175dcb16427db6a99740319fd. It holds notebooks for preprocessing
# (afMSIT_Preprocessing.ipynb), the EEG analyses (afMSIT_Primary.ipynb) and the figures
# (figures_01 original submission, figures_02 revision, figures_03 accepted version), and command
# line scripts for the permutation tests (scripts/cmdline/afMSIT_permutations.py and others). It
# holds no data. The code of the main response-time GLM and of the error-rate test is not in it.
# Below, "Primary", "Preprocessing" and "figures_0N" name these notebooks.
#
# Data the paper used.
# - 14 subjects with VCVS DBS (12 MDD, 2 OCD; six men, eight women), each tested with DBS ON and,
#   after at least 1 h, with DBS OFF. One block per state of the Multi-Source Interference Task with
#   emotional pictures (72 control and 72 interference trials; 14 x 288 = 4032 trials). A picture
#   (IAPS) is shown for 400 ms, then the MSIT numbers for up to 1500 ms, then fixation for 3 to 5 s.
#   Per trial: DBS state, interference, response time, correctness, trial number and the subject's
#   own valence and arousal rating (1 to 9) of the picture.
# - EEG, 60 channels at 1450 Hz, during the task; analysed in 8 subjects (Table 1, "Task EEG" Y:
#   rows 1, 2, 6, 7, 8, 9, 11 and 12). Presurgical T1 MRI and digitized electrodes give source time
#   courses in 20 cortical labels.
# - Resting eyes-open EEG, ON and OFF, analysed in 5 subjects (rows 2, 6, 10, 11 and 12).
# - The EEfRT effort task, ON and OFF, 9 subjects.
# - MADRS at pre-implant baseline and at the recording (Table 1), and a hypomania history (yes or
#   no), which the text does not list per subject.
# - MSIT without pictures or DBS in 8 epilepsy patients, part of another study.
# By its Data availability the paper deposits "Pre-processed but not analyzed EEG data (source time
# courses and sensor-space data) and related MRI files" in ds001784.
#
# Notes that bear on several claims.
# - Time base. In the code's stimulus-locked epochs, time 0 is the picture onset and the MSIT onset
#   is 0.4 s; the figures and the times printed in the paper have 0 at the MSIT onset. The mean
#   response is at 1.127 s after the picture, 0.727 s after the MSIT (figures_01).
# - Labels. The code's names are dlpfc_1 (pMFG 1), dlpfc_2 (pMFG 2), dlpfc_3 (aMFG 1), dlpfc_4
#   (aMFG 2), dlpfc_5 (aIFG), dlpfc_6 (pIFG), dmpfc (SFG), pcc (mCC), dacc and racc, each -lh, -rh.
#   Supplementary Table 1 gives SFG the parcels of caudalmiddlefrontal_1, which it also gives to
#   pMFG 1, and the code's label-building cell has no dmpfc, so the parcels of SFG are open.
#   For right aIFG the table has parstriangularis_1 and the code parstriangularis_2.
# - Source estimate. The Methods name the minimum norm estimate; the code applies it as dSPM (SNR 1,
#   normal orientation), and the axis of Supplementary Figure 2B reads dSPM.
# - The shared EEG methods are written out once: the power measure and the sliding regression in the
#   criterion of fig3c-dbs-theta-aifg-stim, the time-domain measure in fig4c-dacc-erp-interference.
schema_version: 2
paper: doi:10.1038/s41467-019-09557-4
claims:
- id: fig1c-interference-slows-rt
  statement: Cognitive interference slowed response times in the MSIT by 224 ms on average.
  source: Results, VCVS DBS enhances cognitive control, paragraph 1; Figure 1c
  quote: interference slowed RTs by 224 ms on average (t = 53.2 for Wald test of GLM coefficient, p <
    1e–20
  statistics:
  - test: Wald test of the coefficient in a mixed effects gamma GLM
    statistic: t = 53.2 (Results); t = 53.3 (Figure 1 legend)
    p: 1.0e-20
    p_relation: "<"
    n: 3785 trials from 14 subjects
  expected:
  - quantity: slowing of response time, interference against control
    value: 224
    tolerance: 22.4
    unit: ms
  criterion: >-
    The behavioral GLM of the Methods (Statistical analysis, behavior): per-trial response time,
    gamma distribution, identity link, random intercept for subject, fixed effects interference,
    DBS (both dummy coded), valence, arousal and trial number within the run, no interaction, all
    scaled to the 0 to 1 interval. Valence and arousal are the subjects' own ratings
    (Supplementary Figure 1 legend). Trials left out are missing responses, errors, trials after an
    error, and outliers under a gamma fitted to each subject's ON and OFF trials together. The
    Methods define an outlier as "RT likelihood <0.005"; the code (Preprocessing, cell 1) reads this
    as a cumulative probability below 0.005 or above 0.995, with the gamma's location fixed at 0,
    and that is used. The paper retains 3785 trials and excludes 247; the attempt reports its own
    counts beside these. "On average" can be read as (a) the GLM coefficient of interference in ms or
    (b) the difference of the mean response times of the retained trials. Reproduced when the
    slowing is within tolerance under either reading and the Wald test of the coefficient has p <
    0.05; partially reproduced when the coefficient is positive with p < 0.05 but neither reading is
    within tolerance. The code's only response-time GLM (figures_01, cell 29, for the AIC plot) uses
    an inverse link; it is shown as a variant.
- id: fig1d-dbs-speeds-rt
  statement: Subjects responded faster in the MSIT with DBS ON than OFF, by 34 ms on average.
  source: Results, VCVS DBS enhances cognitive control, paragraph 1; Figure 1d
  quote: subjects were on average 34 ms faster with DBS ON (t = −8.6, p < 1.33e–17
  statistics:
  - test: Wald test of the coefficient in a mixed effects gamma GLM
    statistic: t = -8.6
    p: 1.33e-17
    p_relation: "<"
    n: 3785 trials from 14 subjects
  expected:
  - quantity: reduction of response time, DBS ON against OFF
    value: 34
    tolerance: 3.4
    unit: ms
  criterion: >-
    The GLM and trial exclusions of fig1c-interference-slows-rt. "On average" can be read as (a) the
    GLM coefficient of DBS in ms or (b) the difference of the mean response times of the retained
    trials, ON against OFF. Reproduced when the reduction is within tolerance under either reading
    and the Wald test of the DBS coefficient has p < 0.05 with ON faster; partially reproduced when
    ON is faster with p < 0.05 but neither reading is within tolerance. The inverse link of the
    code's AIC cell (figures_01, cell 29) is shown as a variant.
- id: figs1d-no-dbs-interference-interaction
  statement: DBS and trial type did not interact in their effect on response time; the ON-OFF
    difference was about the same in control and interference trials.
  source: Results, VCVS DBS enhances cognitive control, paragraph 1; Supplementary Figure 1D
  quote: There was no interaction between DBS and trial type, i.e., the RT for both control and
    interference trials was reduced
  statistics:
  - about: DBS x Interference coefficient (Supplementary Figure 1D)
    test: Wald test of the interaction coefficient in the gamma GLM
    statistic: t = -1.68 (printed in the figure)
    p: 0.093
    ci:
      low: -0.031
      high: 0.002
    n: 3785 trials from 14 subjects
  criterion: >-
    A claim of absence, judged on the paper's test. The GLM of fig1c-interference-slows-rt with a DBS
    x Interference term added (Methods, Statistical analysis, behavior; Supplementary Figure 1C and
    1D). Reproduced when the interaction coefficient has p at or above 0.05, not reproduced when it
    is below. The coefficient with its 95% interval, and the ON-OFF difference of the mean response
    time in control and in interference trials, are given either way. The level of the printed
    interval (-0.031 to 0.002) is not stated.
- id: results-error-rate-unchanged
  statement: The MSIT error rate did not differ between DBS ON (1.74%) and OFF (1.69%).
  source: Results, VCVS DBS enhances cognitive control, paragraph 1
  quote: there was no difference in error rate between ON and OFF (1.74 vs. 1.69% respectively, p =
    0.48, binomial test
  statistics:
  - test: binomial test
    p: 0.48
  expected:
  - quantity: error rate, DBS ON
    value: 1.74
    tolerance: 0.174
    unit: percent
  - quantity: error rate, DBS OFF
    value: 1.69
    tolerance: 0.169
    unit: percent
  criterion: >-
    The binomial test is not described and is not in the code. The printed rates equal 35 and 34
    errors in 2016 trials per state (14 subjects x 144 trials), and an exact one-sided binomial test
    of 34 in 2016 against the rate 35/2016 gives p = 0.48, so that test is used, with all presented
    trials as the denominator. The errors counted can be read as (a) wrong responses only or (b)
    wrong and missed responses (the Methods count missed trials as incorrect in the practice blocks
    only). Reproduced when, under one reading, both rates are within tolerance and the test has p at
    or above 0.05; partially reproduced when the test finds no difference but no reading puts both
    rates within tolerance; not reproduced when the test has p < 0.05. The two-sided test is shown
    as a variant.
- id: figs1a-valence-effect
  statement: Response times were mildly longer with negative and shorter with positive pictures, a
    72 ms mean difference for the most positive or negative pictures against neutral.
  source: Supplementary Figure 1A
  quote: negative emotional valence caused a mild slowing and positive pictures a mild quickening, ...
    for a mean difference of 72 ms on the most positive/negative pictures compared to neutral ...
    (t=-2.01, p<0.044 for Wald test of regression coefficient in the generalized linear model)
  statistics:
  - test: Wald test of the coefficient in the gamma GLM
    statistic: t = -2.01
    p: 0.044
    p_relation: "<"
    n: 3785 trials from 14 subjects
  expected:
  - quantity: difference of the most positive or negative pictures from neutral
    value: 72
    tolerance: 7.2
    unit: ms
  criterion: >-
    The valence coefficient of the GLM of fig1c-interference-slows-rt, with the subjects' own 1 to 9
    ratings. The 72 ms can be read as (a) the coefficient times the 4 rating steps from neutral (5)
    to an end of the scale, or (b) the mean absolute difference of the observed mean response time
    at ratings 1 and 9 from that at rating 5, the black points of the figure. Reproduced when the
    coefficient is negative with p < 0.05 and one reading is within tolerance; partially reproduced
    when it is negative with p < 0.05 and neither is. The coefficient over the full scale (8 steps)
    is reported as well.
- id: figs1b-arousal-effect
  statement: More arousing pictures slowed responses, by a predicted 59 ms per step of the 9-point
    scale, a stronger effect than that of valence.
  source: Supplementary Figure 1B
  quote: emotional arousal had stronger effects on response times than valence, with a predicted ...
    slowing of 59 ms per step of the 9-point IAPS scale (t=4.5, p<7.1e-6, Wald test of regression ...
    coefficient)
  statistics:
  - test: Wald test of the coefficient in the gamma GLM
    statistic: t = 4.5
    p: 7.1e-6
    p_relation: "<"
    n: 3785 trials from 14 subjects
  expected:
  - quantity: slowing per step of the arousal scale
    value: 59
    tolerance: 5.9
    unit: ms
  criterion: >-
    The arousal coefficient of the GLM of fig1c-interference-slows-rt, with the subjects' own 1 to 9
    ratings, converted to ms per rating step as the legend words it. Reproduced when it is positive
    with p < 0.05, is within tolerance, and is larger in absolute size than the valence coefficient;
    partially reproduced when the sign, the test and the comparison with valence hold but the size
    does not. The coefficient over the 0 to 1 interval on which the Methods fit it (the whole scale,
    8 steps) is reported beside it, because 59 ms per step would mean 472 ms over the scale and the
    line drawn in the figure rises by about 0.2 s.
- id: figs1c-model-selection
  statement: Response times were best explained by a model with the main effects of interference,
    DBS, valence, arousal and trial number and no interaction terms.
  source: Methods, Statistical analysis, behavior, paragraph 2; Supplementary Figure 1C
  quote: The data were best explained by a model with the aforegoing main effects, but no interaction
    terms
  criterion: >-
    Akaike's information criterion of the GLM of fig1c-interference-slows-rt as terms are added in
    the order of Supplementary Figure 1C (interference, DBS, valence, arousal, trial number, arousal
    x valence), as in figures_01, cells 28 to 31. The legend says that Arousal x Valence, DBS x
    Arousal and DBS x Valence raised the criterion, and that DBS x Interference and Arousal x
    Interference lowered it marginally with confidence intervals that include zero. Reproduced when
    each main effect lowers the AIC and each of the five interactions, added alone to the main
    effects model, either raises it or has a 95% interval that includes zero; partially reproduced
    when this holds for the main effects but not for every interaction. The Methods fit an identity
    link and the code an inverse link; the identity link is the main result and the inverse link a
    variant.
- id: fig2b-eefrt-press-rate-unchanged
  statement: In the EEfRT, button-press rates did not differ between DBS ON and OFF, so DBS did not
    change movement speed.
  source: Figure 2b legend; Results, VCVS DBS enhances cognitive control, paragraph 1
  quote: Press rates under the two conditions were not significantly different (mixed effects Gamma
    regression with nine participants and 794 observations; t = 0.824, p = 0.410
  statistics:
  - test: mixed effects Gamma regression, DBS term
    statistic: t = 0.824
    p: 0.41
    n: 9 participants, 794 observations
  criterion: >-
    A claim of absence, judged on the paper's test. As in figures_03, cells 4 to 6: trials with
    missing values dropped, completed trials only, button-press rate regressed on DBS, reward and
    probability (both z-scored within subject) and choice, random intercept for subject, Gamma
    distribution with inverse link. The legend names only the regression; the rest is the code's.
    Reproduced when the DBS term has p at or above 0.05, not reproduced when it is below. The ON and
    OFF medians are given either way.
- id: fig2c-eefrt-choice-rt-slower
  statement: In the EEfRT, DBS lengthened choice response times, by a median of 66.1 ms, opposite to
    its effect in the MSIT.
  source: Figure 2c legend; Results, VCVS DBS enhances cognitive control, paragraph 1
  quote: DBS increased these RTs, with a median difference of 66.1 ms (mixed effects Gamma regression
    with nine participants and 809 observations; t = 4.231, p < 0.0001
  statistics:
  - test: mixed effects Gamma regression, DBS term
    statistic: t = 4.231
    p: 0.0001
    p_relation: "<"
    n: 9 participants, 809 observations
  expected:
  - quantity: median difference of choice response time, DBS ON minus OFF
    value: 66.1
    tolerance: 6.6
    unit: ms
  criterion: >-
    As in figures_03, cells 4 to 6: trials with missing values dropped, response times below 0.4 s
    and above a cumulative probability of 0.9999 under a gamma fitted to each subject (location 0)
    removed, response time regressed on DBS, reward and probability (z-scored within subject), random
    intercept for subject, Gamma distribution with inverse link. The code codes ON as 0 and OFF as 1,
    so its positive t means slower with ON. The median difference can be read as (a) the difference
    of the medians of the pooled ON and OFF trials or (b) the median over subjects of each subject's
    ON minus OFF difference of medians. Reproduced when ON is slower with p < 0.05 and one reading is
    within tolerance; partially reproduced when ON is slower with p < 0.05 but neither is.
- id: fig2d-eefrt-every-subject-slower
  statement: Every one of the nine EEfRT subjects had longer choice response times with DBS ON than
    OFF.
  source: Figure 2d legend
  quote: All subjects showed ON > OFF choice RTs in EEfRT, which likely represents increased
    deliberation
  expected:
  - quantity: subjects with longer choice response times ON than OFF
    value: 9
    tolerance: 0
    unit: subjects
  criterion: >-
    Per subject, choice response time ON against OFF, with the trials of fig2c-eefrt-choice-rt-slower.
    The figure's axis says median and the code that draws it takes means (figures_02, cell 11); both
    are readings. Reproduced when all nine subjects are slower with ON under either reading. The
    tolerance is zero because the claim is that all subjects show it; partially reproduced when
    seven or eight do.
- id: figs2a-no-practice-effect
  statement: Eight epilepsy patients who repeated the MSIT without DBS showed no change in response
    time from the first to the second block.
  source: Results, VCVS DBS enhances cognitive control, paragraph 1; Supplementary Figure 2A
  quote: a cohort of subjects who performed repeated blocks of MSIT without DBS manipulations showed no
    change in RT from block to block
  statistics:
  - about: first against second block (Supplementary Figure 2A)
    test: gamma GLM, block term
    statistic: t = 1.65 (legend); t = -1.65 (printed in the figure)
    p: 0.099
    n: 8 subjects
  criterion: >-
    A claim of absence, judged on the paper's test (Methods, Validation of MSIT behavioral results in
    epilepsy controls): a gamma GLM of trial response times with terms for block (first or second),
    conflict and trial number and a subject-specific intercept, mimicking
    fig1c-interference-slows-rt. Reproduced when the block term has p at or above 0.05, not
    reproduced when it is below. The size of the block effect is given either way. These recordings
    are from another study (reference 13); the paper names no deposit of them.
- id: fig3ab-task-theta-peak-fz
  statement: During the MSIT, non-phase-locked theta power rose over baseline with its maximum at the
    frontal midline sensor Fz.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Figure 3a and 3b; Supplementary Figure 4A legend; Methods, resting-state data
  quote: the cognitive effort required to perform MSIT increased the power of non-phase-locked theta
    oscillations throughout PFC (Fig. 3a, b)
  criterion: >-
    The Methods (resting-state data) call Fz "the scalp point of highest theta power during MSIT
    performance". As in figures_01, cells 15 and 16: for each of the 8 subjects the evoked response is
    subtracted, trials are pooled over subjects and DBS states on the channels all subjects share,
    Morlet power at 4, 6 and 8 Hz (3 cycles) is averaged, divided by its median from -0.5 to -0.1 s
    before the picture, expressed in dB, and averaged over 0 to 400 ms after the MSIT onset and -200
    to 200 ms around the response. Reproduced when the power at Fz is above baseline and Fz is the
    maximum of the scalp in both windows; partially reproduced when the maximum is at a sensor next
    to Fz or in one window only. No test is reported.
- id: fig3cd-task-theta-aifg
  statement: In left ventrolateral PFC (anterior inferior frontal gyrus) theta power was above
    baseline for the whole period after the MSIT onset.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Figure 3c
  quote: In ventrolateral PFC (anterior inferior frontal gyrus) particularly, theta power increased
    over baseline for the entire post-MSIT period (Fig. 3c, d
  criterion: >-
    The stimulus-locked theta power of left aIFG (measure of fig3c-dbs-theta-aifg-stim), averaged
    over trials, less its mean from -0.5 to -0.1 s before the picture, as figures_01, cell 18, plots
    it. No test is reported, so the sign is judged, from the MSIT onset to 1.1 s after it, the end of
    the plotted axis. The text can be read as (a) all trials together or (b) each DBS state on its
    own. Reproduced when power is above baseline at every sample under both readings; when only one
    holds, the outcome rests on the reading adopted (protocol, Reader, step 3). The drawn OFF curve
    dips slightly below zero just after the MSIT onset, which favors (a).
- id: fig3c-dbs-theta-aifg-stim
  statement: DBS increased task-evoked theta power in left anterior inferior frontal gyrus for nearly
    the whole decision period between the MSIT onset and the mean response.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Figure 3c
  quote: DBS potentiated that increase (p < 0.05, cluster mass corrected via permutation testing) for
    nearly the entire MSIT decision-making period (Fig. 3c)
  statistics:
  - test: sliding multivariate regression, DBS term, cluster mass permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation over time, then Benjamini-Hochberg FDR over labels and bands
    n: 8 subjects
  criterion: >-
    Power measure (Methods, Statistical analysis, EEG modulation). Data filtered 0.5 to 50 Hz, trials
    with amplitudes beyond 150 uV and the trials left out of the behavioral GLM removed (the second
    from Preprocessing, cell 15). The mean evoked response of each subject, DBS state and trial type
    is subtracted; single trials are convolved with Morlet wavelets (25 log-spaced frequencies, 2 to
    50 Hz, 3 cycles); power is divided by the average power from -0.5 to -0.1 s before the picture,
    per frequency, subject and DBS state, expressed in dB and averaged over 4 to 8 Hz (theta), 8 to
    15 Hz (alpha) or 15 to 30 Hz (beta). The code differs from the Methods in two ways, shown
    together as a variant: it first divides each trial's power by its own median over time, and it
    takes the baseline as a median over trials and time (Primary, cells 3 and 11).
    Sliding regression. Each subject's mean time course over all trials is subtracted. At each sample
    (every 14th, from Primary, cell 11) an ordinary least squares regression over single trials on
    interference, DBS, DBS x interference, valence, arousal and trial number, scaled to 0 to 1, gives
    a t value per term. Clusters are runs of samples with |t| > 1.96 and their mass is the sum of t;
    the null is the largest cluster mass in each of 1000 shuffles of the trial labels within subject
    (threshold, mass and shuffling from Primary, cell 13, and afMSIT_permutations.py; the Methods
    name only the test). Clusters shorter than 50 ms are dropped, and p-values are FDR corrected over
    all 20 labels and three bands together, within a regression term and a time-lock (within a term,
    from the code). Windows are -0.5 to 2.0 s from the picture onset and -1.0 to 1.0 s from the
    response.
    Judgement. For left aIFG theta, the share of the time from the MSIT onset to the mean response
    (0.727 s, or the attempt's own mean) that lies in clusters with a positive DBS effect and
    corrected p < 0.05. Figure 3c shows two clusters, from about -0.02 to 0.24 s and 0.26 to 0.77 s.
    Reproduced when the share is at least 90%, partially reproduced when there is such a cluster in
    this period but the share is lower, not reproduced when there is none. The paper gives no number
    for "nearly the entire"; the 90% is the registry's 10% tolerance.
- id: fig3d-dbs-theta-aifg-resp
  statement: DBS increased theta power in left anterior inferior frontal gyrus around the response,
    from 199 ms before to 120 ms after it.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Figure 3d
  quote: DBS potentiated that increase (p < 0.05, cluster mass corrected via permutation testing) ...
    and −199 ms to +120 ms around the response (Fig. 3d
  statistics:
  - test: sliding multivariate regression, DBS term, cluster mass permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation over time, then Benjamini-Hochberg FDR over labels and bands
    n: 8 subjects
  expected:
  - quantity: start of the DBS theta cluster, from the response
    value: -199
    tolerance: 50
    unit: ms
  - quantity: end of the DBS theta cluster, from the response
    value: 120
    tolerance: 50
    unit: ms
  criterion: >-
    The power measure and regression of fig3c-dbs-theta-aifg-stim on the response-locked epochs, with
    the same pre-picture baseline (Methods). Reproduced when left aIFG has a positive DBS cluster
    with corrected p < 0.05 whose limits are within tolerance; partially reproduced when a positive
    significant cluster overlaps -199 to 120 ms but its limits are not. The tolerance is 50 ms, the
    shortest cluster the paper keeps, because 10% of these times is about one sample of the
    downsampled power (9.7 ms).
- id: fig3ef-dbs-specific-to-theta
  statement: The DBS effect was specific to the theta band, with few changes in alpha or beta power.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Figure 3e and 3f; Supplementary Figures 3 and 7
  quote: The DBS effect was specific to the theta band, with few changes in other frequencies (Fig. 3e,
    f
  criterion: >-
    The power measure and regression of fig3c-dbs-theta-aifg-stim for all 20 labels, three bands and
    both time-locks. Supplementary Figure 3 marks significant DBS clusters in theta in six labels
    stimulus-locked (left mCC, pMFG 1, aMFG 2 and aIFG, right rACC and pIFG) and seven
    response-locked (left mCC, pMFG 1, aMFG 2 and aIFG, right aMFG 1, aIFG and pIFG), against alpha in
    one (left pMFG 1, response-locked) and beta in two (left pMFG 1, response-locked, and right rACC,
    stimulus-locked, the latter also in Supplementary Figure 7). Reproduced when theta clusters
    outnumber alpha and beta clusters together (labels with a DBS cluster at corrected p < 0.05,
    summed over the two time-locks) and alpha and beta together have at most three, the paper's
    number; partially reproduced when theta outnumbers them but they have more than three. The mean
    ON-OFF power of left aIFG, aMFG 2 and mCC in each band, over 0 to 400 ms after the MSIT onset and
    -200 to 200 ms around the response (Supplementary Figure 3 legend), is reported.
- id: figs3-dbs-theta-left-favored
  statement: DBS-induced theta changes occurred in several labels and favored the left hemisphere.
  source: Supplementary Figure 3 legend; Figure 3g
  quote: There were significant ON-OFF theta changes in multiple labels, as also reflected in main text
    ... These favored the left hemisphere, but were visible in some right-sided labels
  criterion: >-
    From the clusters of fig3ef-dbs-specific-to-theta, the summed duration of significant DBS theta
    clusters in the left labels as a share of that in all labels, both time-locks together, as in
    figures_01, cell 13. Reproduced when at least two labels have a cluster, the left share is above
    one half and at least one right label has a cluster; partially reproduced when the left share is
    above one half but no right label has one. The share the authors' code printed is not in the
    paper.
  depends_on:
  - fig3ef-dbs-specific-to-theta
- id: fig3g-theta-cluster-timing
  statement: Most of the significant DBS theta effect fell in the decision period, 79.93% of the
    stimulus-locked cluster mass between the MSIT onset and the mean response time and 87.73% of the
    response-locked mass before the response.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Figure 3g
  quote: 79.93% of the stimulus-locked significant theta cluster mass (summed across labels) was
    between the MSIT onset and the mean RT (Fig. 3g), whereas 87.73% of the significant
    response-locked mass was before the response
  expected:
  - quantity: stimulus-locked share between MSIT onset and mean response time
    value: 79.93
    tolerance: 7.99
    unit: percent
  - quantity: response-locked share before the response
    value: 87.73
    tolerance: 8.77
    unit: percent
  criterion: >-
    From the significant DBS theta clusters of all 20 labels (fig3ef-dbs-specific-to-theta). The
    share can be read as (a) the text's words, the sum over labels of the cluster mass (sum of t)
    inside the period over the sum of all of it, or (b) the code (figures_01, cell 13), the mean over
    clusters of the percentage of each cluster's duration inside the period, with stimulus-locked
    time counted from 0 to 1.5 s after the picture. The period is 0.4 to 1.127 s after the picture,
    and all times before 0 for the response-locked clusters. Reproduced when both shares are within
    tolerance under one reading; partially reproduced when one share is, or when both are above one
    half.
  depends_on:
  - fig3ef-dbs-specific-to-theta
- id: figs2b-source-oscillations
  statement: Source localization preserved oscillatory activity, seen as alternating positive and
    negative components in the left aIFG source time course.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Supplementary Figure 2B
  quote: We verified that the source localization preserved oscillatory activity
  criterion: >-
    The paper shows this by eye in the grand average time course of the left aIFG label, ON and OFF
    trials separately, low-passed at 15 Hz (figures_02, cell 21), and gives no measure. Reproduced
    when, between the picture onset and 1.4 s after the MSIT onset, each of the two curves changes
    direction repeatedly with both positive and negative values, shown in the figure; not reproduced
    when the values have one sign throughout, as a power or unsigned estimate would. The spectrum
    of the single-trial time courses is not reported by the paper.
- id: figs2cd-theta-non-phase-locked
  statement: Most of the task-related low-frequency power in the source signal was non-phase-locked;
    the phase-locked part showed very little change.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Supplementary Figure 2C and 2D
  quote: the majority of the task-related activity was non-phase-locked
  criterion: >-
    As in figures_02, cells 23, 25 and 26, for left aIFG: single-trial Morlet power with and without
    prior subtraction of the evoked response of each subject, DBS state and trial type; median over
    trials per subject and state, divided by its median from -0.5 to -0.1 s before the picture,
    averaged over subjects and states, in dB. The first is the non-phase-locked power and the
    difference of the two is the phase-locked power. The code subtracts the median evoked response in
    these panels and the Methods the mean; the mean is the main result and the median a variant.
    Averaged over 4 to 8 Hz from the MSIT onset to the mean response (0.727 s), reproduced when the
    non-phase-locked increase is larger than the absolute phase-locked change. The panels show whole
    maps, so this average is a summary fixed here, with the paper's theta band and decision period.
- id: figs4a-dbs-theta-fz
  statement: At sensor Fz DBS raised theta power, with clusters at -224 to 268 ms and 529 to 683 ms
    from the MSIT onset and from 614 to 295 ms before the response, and did not change alpha or beta
    power.
  source: Supplementary Figure 4A and its legend
  quote: Performing MSIT increased theta power over ... baseline, and that increase was augmented by DBS
    (p<0.05 cluster significance after FDR ... clusters at -224 to 268 ms and 529-683 ms stimulus- ...
    locked and -614 to 295 ms response-locked. No such changes are present in alpha or beta bands
  statistics:
  - test: sliding multivariate regression, DBS term, cluster permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation over time, then FDR over frequency bands
    n: 8 subjects
  expected:
  - quantity: start of the first stimulus-locked cluster, from the MSIT onset
    value: -224
    tolerance: 50
    unit: ms
  - quantity: end of the first stimulus-locked cluster, from the MSIT onset
    value: 268
    tolerance: 50
    unit: ms
  - quantity: start of the second stimulus-locked cluster, from the MSIT onset
    value: 529
    tolerance: 50
    unit: ms
  - quantity: end of the second stimulus-locked cluster, from the MSIT onset
    value: 683
    tolerance: 50
    unit: ms
  - quantity: start of the response-locked cluster, from the response
    value: -614
    tolerance: 50
    unit: ms
  - quantity: end of the response-locked cluster, from the response
    value: -295
    tolerance: 50
    unit: ms
  criterion: >-
    The power measure and regression of fig3c-dbs-theta-aifg-stim on sensor Fz, FDR corrected over
    the three bands only (Methods). The legend prints the response-locked cluster as "-614 to 295
    ms"; the shading in the figure runs from about -0.61 to -0.30 s, so the end is taken as -295 ms.
    Tolerances are 50 ms, the shortest cluster the paper keeps. Reproduced when the three theta
    clusters are found with a positive DBS effect and limits within tolerance, and alpha and beta
    have no DBS cluster; partially reproduced when Fz has a significant positive theta cluster in at
    least one time-lock but the limits, the number of clusters or the other bands differ.
- id: figs4a-no-interference-theta-fz
  statement: Interference did not change theta power significantly at sensor Fz, though it had small
    alpha and beta clusters.
  source: Supplementary Figure 4A and its legend
  quote: Theta-band Interference effects ... were not significant at this sensor, although we do see
    small clusters of alpha- and beta-band ... change
  criterion: >-
    A claim of absence, judged on the paper's test, the regression of figs4a-dbs-theta-fz, term
    interference, both time-locks. Reproduced when no theta cluster of the interference term has a
    corrected p < 0.05, not reproduced when one does. The interference clusters in alpha
    (response-locked, about 0.5 to 0.65 s in the figure) and beta (stimulus-locked, two between about
    0.65 and 0.9 s) are reported beside it.
- id: figs4b-resting-theta-unchanged
  statement: Eyes-open resting-state theta power at Fz did not differ between DBS ON and OFF.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    1; Supplementary Figure 4B
  quote: theta power in resting-state recordings from the same subjects did not change between DBS ON
    and OFF conditions
  statistics:
  - about: resting theta power at Fz, ON against OFF (Supplementary Figure 4B)
    test: Mann-Whitney U test
    statistic: U = 5.00
    p: 0.072
    n: 5 subjects
  criterion: >-
    A claim of absence, judged on the paper's test. Per subject and state, 60 non-overlapping 1 s
    artifact-free epochs of eyes-open rest at Fz, multitaper spectrum to 30 Hz, mean power from 4 to 8
    Hz (Methods, resting-state data). The Methods can be read as testing all epochs pooled; the
    printed U = 5.00 is only possible with one value per subject (five against five), as in the code
    (figures_02, cells 14 to 16, the median spectrum over epochs in dB), so that is the test. The
    printed p = 0.072 is the one-sided p of U = 5 with continuity correction, the default of older
    scipy versions; the two-sided p is 0.14. Reproduced when the one-sided test of OFF above ON has p
    at or above 0.05, not reproduced when it is below; the two-sided p and the test on pooled epochs
    are shown as variants. The code's epochs start 0.2 s early for a baseline and are rejected beyond
    150 uV.
- id: figs4c-resting-theta-per-subject
  statement: Resting theta power was higher with DBS OFF in two of five subjects, essentially
    unchanged in three and higher with DBS ON in none.
  source: Supplementary Figure 4C and its legend
  quote: Resting theta power is increased with DBS ... OFF in 2/5 subjects, essentially unchanged in
    3/5, and decreased in none
  expected:
  - quantity: subjects with higher resting theta power with DBS OFF
    value: 2
    tolerance: 0
    unit: subjects
  - quantity: subjects with lower resting theta power with DBS OFF
    value: 0
    tolerance: 0
    unit: subjects
  criterion: >-
    Per subject, resting theta power as in figs4b-resting-theta-unchanged. The paper does not say what
    counts as increased or unchanged. The readings are (a) the only test the Methods give for these
    data, a Mann-Whitney U test at p < 0.05 of the 60 OFF against the 60 ON epochs of a subject, and
    (b) by eye, whether the OFF and ON spectra of the figure are apart over 4 to 8 Hz, for which the
    differences in dB are listed. Reproduced when (a) gives the counts exactly, which small counts
    require; partially reproduced when OFF is higher in one to three subjects and lower in none. When
    (a) and (b) disagree the outcome rests on the reading adopted.
- id: fig3g-dbs-separate-from-interference
  statement: The DBS effect was separate in location and frequency from the interference effect; DBS
    acted on theta power in lateral PFC and cingulate, while interference acted on evoked
    potentials along the dorsal midline and on theta only in left dACC.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    2; Figures 3g and 4g
  quote: The DBS effect was separate in location and frequency from task-induced Interference effects
    (Fig. 3g vs. Fig. 4g
  criterion: >-
    From the stimulus-locked regressions of fig3ef-dbs-specific-to-theta and
    fig4g-interference-arousal-only, the labels with a significant cluster (corrected p < 0.05) for
    each term. In Figure 3g no label has both a DBS and an interference theta cluster (interference
    has one, in left dACC), and in Figure 4g DBS has no evoked potential cluster. Reproduced when no
    label has theta clusters of both terms, DBS has theta but no evoked potential clusters, and
    interference has evoked potential clusters; partially reproduced when DBS has theta and no evoked
    potential clusters but some label has theta clusters of both. Left mCC has DBS theta and
    interference evoked potential clusters in the paper's own figures, so overlap across the two
    measures does not count against the claim.
  depends_on:
  - fig3ef-dbs-specific-to-theta
  - fig4g-interference-arousal-only
- id: figs1-no-eeg-dbs-interference-interaction
  statement: The DBS x Interference interaction had no significant effect in the EEG analysis.
  source: Supplementary Figure 1C legend
  quote: The EEG analysis included the DBS x Interference term on the basis of a pre- ... specified
    hypothesis, although no effects were ultimately found for that interaction term
  criterion: >-
    A claim of absence, judged on the paper's test, the regression of fig3c-dbs-theta-aifg-stim
    (theta, alpha and beta) and that of fig4c-dacc-erp-interference (time domain), term DBS x
    interference, for the 20 labels and both time-locks. Reproduced when no cluster has a corrected p
    < 0.05, not reproduced when one does. The number and place of any clusters are given, with the
    result at sensors Fz and FCz.
- id: fig4c-dacc-erp-interference
  statement: Interference changed the source-localized evoked potential of the left dACC from 291 to
    473 ms after the MSIT onset, the only significant cluster in that label.
  source: Figure 4c legend
  quote: signifying a difference between conditions (based on coefficients of sliding multivariate
    regression) from 291 to 473 ms. This is the only cluster in this label that survived FDR
    correction for multi-label testing; no DBS effect survived
  statistics:
  - test: sliding multivariate regression, interference term, cluster mass permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation over time, then FDR over labels
    n: 8 subjects
  expected:
  - quantity: start of the interference cluster, from the MSIT onset
    value: 291
    tolerance: 50
    unit: ms
  - quantity: end of the interference cluster, from the MSIT onset
    value: 473
    tolerance: 50
    unit: ms
  criterion: >-
    Time-domain measure (Methods, EEG preprocessing and Statistical analysis, EEG modulation).
    Single-trial source time courses of the label with the mean from -0.5 to -0.1 s before the
    picture subtracted, low-passed at 15 Hz, downsampled by 3, cut to -0.5 to 2.0 s from the picture
    or -1.0 to 1.0 s from the response, entered in the sliding regression and cluster test of
    fig3c-dbs-theta-aifg-stim, with FDR over the 20 labels (within a term and a time-lock, from
    Primary, cell 13). The legend does not name the zero of its times; the gray bar on the figure's
    axis, whose zero is the MSIT onset, spans 291 to 473 ms. Tolerances are 50 ms, the shortest
    cluster the paper keeps. Reproduced when left dACC has an interference cluster with corrected p <
    0.05 and limits within tolerance and no other significant interference or DBS cluster in either
    time-lock; partially reproduced when it has an interference cluster that overlaps 291 to 473 ms
    but the limits or the number differ.
- id: fig4ef-no-dbs-effect-on-erp
  statement: DBS had no significant effect on source-localized evoked potentials after correction for
    multiple testing.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    2; Figure 4e to 4g
  quote: In time-domain evoked potentials, almost no DBS effect survived multiple-testing correction
    (Fig. 4; Supplementary Fig. 5
  criterion: >-
    A claim of absence, judged on the paper's test, the regression of fig4c-dacc-erp-interference,
    DBS term, 20 labels, both time-locks. "Almost no" allows for the sensor FCz, which has its own
    claim (figs5cd-dbs-erp-fcz); the Figure 4 legend says that no DBS effect survived in left dACC
    and that only interference and arousal had effects in any region. Reproduced when no label has a
    DBS cluster with corrected p < 0.05, not reproduced when one does. The labels and times of any
    are given.
- id: fig4g-interference-arousal-only
  statement: Interference and arousal were the only factors that changed source evoked potentials,
    with interference effects throughout the dorsal frontal midline.
  source: Figure 4g legend
  quote: Interference and arousal were the only factors that significantly influenced ERP amplitude in
    any region, with Interference effects throughout the dorsal frontal midline
  criterion: >-
    The stimulus-locked regression of fig4c-dacc-erp-interference for the 20 labels and all terms.
    Figure 4g shows interference clusters in left dACC, mCC, SFG and aMFG 1 and right SFG, and an
    arousal cluster in left pMFG 2. The dorsal frontal midline is taken as dACC, mCC and SFG, the
    midline labels in which the figure shows them. Reproduced when interference has a cluster with
    corrected p < 0.05 in each of dACC, mCC and SFG in at least one hemisphere and no term other than
    interference and arousal has one; partially reproduced when interference has clusters in one or
    two of the three, or another term also has one. The parcels of SFG are open; the readings are the
    caudalmiddlefrontal_1 of Supplementary Table 1 and the source time course the authors deposited
    under the name dmpfc, if the dataset has it.
- id: figs5ab-interference-erp-fcz
  statement: At sensor FCz interference changed the response-locked evoked potential before the
    response but had no significant stimulus-locked effect.
  source: Supplementary Figure 5A and 5B and legend
  quote: Interference effects reached pre-specified statistical significance thresholds in the
    response- ... locked analysis before the response (B, p<0.001), but not in the stimulus-locked
    analysis at this ... sensor (A)
  statistics:
  - about: response-locked interference effect
    test: sliding multivariate regression, cluster permutation test
    p: 0.001
    p_relation: "<"
    n: 8 subjects
  criterion: >-
    The time-domain measure and regression of fig4c-dacc-erp-interference at sensor FCz, without FDR
    correction, as the legend says. Reproduced when an interference cluster with p < 0.05 lies before
    the response in the response-locked analysis (the figure shades about -0.70 to -0.58 s and -0.46
    to -0.22 s) and none is significant in the stimulus-locked analysis; partially reproduced when
    only the first holds.
- id: figs5cd-dbs-erp-fcz
  statement: DBS slightly changed the evoked potential at sensor FCz in both the stimulus-locked and
    the response-locked analysis.
  source: Supplementary Figure 5C and 5D and legend
  quote: DBS slightly altered ERPs in both stimulus- (C, p=0.024) and response-locked (D, ... p=0.024)
    regressions
  statistics:
  - about: stimulus-locked DBS effect
    test: sliding multivariate regression, cluster permutation test
    p: 0.024
    n: 8 subjects
  - about: response-locked DBS effect
    test: sliding multivariate regression, cluster permutation test
    p: 0.024
    n: 8 subjects
  criterion: >-
    The measure and regression of figs5ab-interference-erp-fcz, DBS term, no FDR correction.
    Reproduced when both time-locks have a DBS cluster with p < 0.05; partially reproduced when one
    does. The figure shades about 0.36 to 0.48 s after the MSIT onset and 0 to 0.1 s after the
    response, with ON more positive; the attempt's times and signs are reported beside these.
- id: figs7-interference-alpha-beta-timing
  statement: Significant interference effects on alpha and beta power all fell around the mean
    response time.
  source: Supplementary Figure 7 and its legend
  quote: Similarly, all significant alpha- and beta-band effects of Interference occur around the mean
    ... response time
  criterion: >-
    The stimulus-locked regression of fig3c-dbs-theta-aifg-stim, interference term, alpha and beta,
    20 labels. The paper does not define "around". The readings are (a) the span in which all the
    figure's interference clusters lie, about 0.5 to 1.1 s after the MSIT onset (1.1 s is the end of
    the plotted axis), and (b) the 200 ms on each side of the mean response (0.727 s) that the paper
    uses for the response elsewhere, which each cluster must overlap. Reproduced when there are such
    clusters and all of them meet the readings; when the readings disagree the outcome rests on the
    one adopted. Several clusters of the figure itself fall outside (b), so (a) is the better
    supported.
- id: figs6-theta-rt-correlation
  statement: Across subjects, the DBS-induced change in theta power correlated with the DBS-induced
    change in response time, with correlations above 0.25 in absolute size in half of the tested
    labels.
  source: Results, DBS' effects on cognitive control are linked to PFC theta oscillations, paragraph
    2; Supplementary Figure 6
  quote: ON–OFF theta power changes at the single subject level correlated with subjects' RT improvement
    ... we observed ... potentially meaningful correlations (absolute magnitude above 0.25) in half
    our tested labels
  expected:
  - quantity: left labels, of ten, with a correlation above 0.25 in absolute size in either time-lock
    value: 5
    tolerance: 1
    unit: labels
  criterion: >-
    As in figures_01, cell 46, and the legend: for the ten left labels, each of the 8 subjects' ON
    minus OFF theta power (measure of fig3c-dbs-theta-aifg-stim) averaged over trials and over 0 to
    400 ms after the MSIT onset, or -200 to 200 ms around the response, and Pearson's r with the ON
    minus OFF difference of the mean response time of the same trials. A label counts when either
    time-lock exceeds 0.25; so counted, the figure has five (SFG, pMFG 2, aMFG 2, aIFG and pIFG). The
    tolerance is one label, a tenth of those tested. The stated direction, more theta with faster
    responses, is a negative r; in the figure it holds in SFG, aMFG 2 and aIFG, while pMFG 2 and pIFG
    are positive. Reproduced when the count is within tolerance and r is negative in left aMFG 2 and
    aIFG in both time-locks; partially reproduced when one of the two holds. The paper gives no p-value
    here.
- id: fig5c-theta-madrs-correlation
  statement: The DBS-induced theta change in left aIFG correlated with the change in depression score
    from the pre-implant baseline (r = 0.76). With both changes signed as in Figure 5c, subjects with
    a larger theta increase had improved less.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Figure 5c; Discussion, paragraph 5
  quote: significantly correlated with improvement in depressive symptoms from pre-operative baseline (n
    = 8, r = 0.76, p = 0.03 by Fisher Z-transform ... In our data, a greater DBS-induced theta change
    was associated with a smaller clinical effect
  statistics:
  - test: Pearson correlation, p by Fisher Z-transform
    statistic: r = 0.76
    p: 0.03
    n: 8 subjects
  expected:
  - quantity: Pearson correlation of the theta change with the MADRS change (now minus baseline)
    value: 0.76
    tolerance: 0.076
  criterion: >-
    Per subject, the ON minus OFF difference of mean theta power in left aIFG, stimulus-locked
    (measure of fig3c-dbs-theta-aifg-stim), over the period of the significant DBS clusters, taken as
    the code takes it, from the start of the first to the end of the last (figures_02, cell 9; the
    Methods say the integrated height over the cluster period, which differs by a constant factor
    only). The MADRS change is the score at recording minus baseline (FU and BL in Table 1), so that
    negative is improvement. Reproduced when Pearson's r is within tolerance and p < 0.05 by Fisher's
    Z; partially reproduced when r is positive with p < 0.05 but out of tolerance. The p of the t
    distribution, which the code uses, is shown beside it (both round to 0.03 for r = 0.76 and n = 8).
    If the attempt finds no significant cluster, the period read from Figure 3c (about -0.02 to 0.77 s
    from the MSIT onset) is used and stated as an assumption.
  depends_on:
  - fig3c-dbs-theta-aifg-stim
- id: fig5d-theta-response-auc
  statement: The DBS-induced theta change separated clinical responders from non-responders with an
    area under the ROC curve of 0.87.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Figure 5d
  quote: area under curve 0.87 with confidence interval (CI) 0.57–1.0; Fig. 5c, d
  statistics:
  - test: area under the ROC curve, 1000 bootstrap draws over subjects
    statistic: AUC = 0.87
    ci:
      low: 0.57
      high: 1.0
    n: 8 subjects
  expected:
  - quantity: area under the ROC curve
    value: 0.87
    tolerance: 0.087
  criterion: >-
    The theta change of fig5c-theta-madrs-correlation against response, defined as a MADRS at
    recording of at most half the baseline (Methods, 50% improvement; figures_02, cell 9). By Table 1
    this makes five responders and three non-responders among the 8 EEG subjects. As in the code, an
    area below 0.5 is replaced by one minus itself, in the bootstrap draws too, so the interval cannot
    fall below 0.5; the unflipped area and interval are shown as a variant. Reproduced when the area
    is within tolerance. The tolerance is 10% and not the printed interval, because that interval is
    the spread over resampled subjects and the attempt uses the same subjects.
  depends_on:
  - fig5c-theta-madrs-correlation
- id: fig5ab-rt-change-not-clinical
  statement: The DBS-induced change in response time did not correlate with the clinical response to
    DBS.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Figure 5a and 5b
  quote: ON–OFF RT changes alone did not correlate with subjects' clinical response to DBS (Fig. 5a, b
  statistics:
  - about: response time change against MADRS change (printed in Figure 5a)
    test: Pearson correlation, p by Fisher Z-transform
    statistic: r = 0.05
    p: 0.86
  - about: response time change, responders against non-responders (printed in Figure 5b)
    test: area under the ROC curve, 1000 bootstrap draws over subjects
    statistic: AUC = 0.53
    ci:
      low: 0.51
      high: 0.88
  criterion: >-
    A claim of absence, judged on the paper's test, Pearson's correlation (p by Fisher's Z) of each
    subject's mean ON minus OFF response time with the MADRS change of fig5c-theta-madrs-correlation.
    The figure prints no n; its r and p agree with all 14 subjects, who are used. The Methods do not
    say which trials enter the mean; the trials retained for the GLM are used, and all trials with a
    response are shown as a variant. Reproduced when p is at or above 0.05, not reproduced when it is
    below. The r and the area under the curve for response (as in fig5d-theta-response-auc) are given
    either way.
- id: fig5eh-hypomania-weak-association
  statement: Neither the response time change nor the theta change with DBS was strongly associated
    with a history of hypomania.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Figure 5e to 5h
  quote: Neither RT nor theta EEG was strongly associated with hypomania (Fig. 5e–h
  statistics:
  - about: response time change against hypomania (printed in Figure 5e)
    test: Pearson correlation, p by Fisher Z-transform
    statistic: r = -0.49
    p: 0.09
  - about: response time change, area under the ROC curve (printed in Figure 5f)
    test: area under the ROC curve, 1000 bootstrap draws over subjects
    statistic: AUC = 0.83
    ci:
      low: 0.56
      high: 1.0
  - about: theta change against hypomania (printed in Figure 5g)
    test: Pearson correlation, p by Fisher Z-transform
    statistic: r = 0.14
    p: 0.76
  - about: theta change, area under the ROC curve (printed in Figure 5h)
    test: area under the ROC curve, 1000 bootstrap draws over subjects
    statistic: AUC = 0.58
    ci:
      low: 0.5
      high: 1.0
  criterion: >-
    A claim of absence, judged on the paper's test, Pearson's correlation (p by Fisher's Z) of
    hypomania ever during DBS treatment (0 or 1) with the response time change of
    fig5ab-rt-change-not-clinical and with the theta change of fig5c-theta-madrs-correlation.
    Reproduced when both have p at or above 0.05, not reproduced when either is below. The r values
    and areas under the curve are given either way. One subject without hypomania data is left out
    (Methods); the printed r and p agree with 13 subjects for response time and 7 for theta. Table 1
    does not list hypomania; the paper takes it from its reference 28.
  depends_on:
  - fig5c-theta-madrs-correlation
EOF
python tools/claims_check.py claims/widge-2019.yaml paper/10.1038-s41467-019-09557-4.txt
grep -nP "—|\brather\b" claims/widge-2019.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts .idea 2>&1 | head; grep -n "1536" paper/*.txt papers/manifest.yaml | head -3
python - <<'E'
p='claims/widge-2019.yaml'; s=open(p).read()
a="""Reproduced when the one-sided test of OFF above ON has p
    at or above 0.05, not reproduced when it is below; the two-sided p and the test on pooled epochs
    are shown as variants."""
b="""Reproduced when the one-sided test, in the direction of the
    observed difference as that default takes it, has p at or above 0.05, not reproduced when it is
    below; the two-sided p and the test on pooled epochs are shown as variants."""
assert s.count(a)==1; s=s.replace(a,b)
a="# Nature Communications 10:1536 (doi"; assert a in s
s=s.replace(a,"# Nature Communications (doi")
a="""# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
# 5h are printed only there."""
assert a in s
s=s.replace(a,a+""" The quote checker therefore reports 0.86, 0.51 and 0.88 of
# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.""")
open(p,'w').write(s)
import yaml; d=yaml.safe_load(s)['claims']; ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')], all(x in ids for c in d for x in c.get('depends_on',[])), max(map(len,s.splitlines())))
E
python tools/claims_check.py claims/widge-2019.yaml paper/10.1038-s41467-019-09557-4.txt; sed -n 8,18p claims/widge-2019.yaml; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/widge-2019.yaml'; s=open(p).read()
a="they were confirmed in the figure. The peer review file was not read. The dataset was not looked at."
assert a in s
s=s.replace(a,"they were confirmed in the figure.\n# The peer review file was not read. The dataset was not looked at.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/widge-2019.yaml paper/10.1038-s41467-019-09557-4.txt | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/widge-2019.yaml` with 37 claims, and nothing is committed. All 37 quotes pass the checker, and the file fits the schema. The checker still exits non-zero because 0.86, 0.51 and 0.88 are printed only inside Figure 5a and 5b. I confirmed them there, and the file's opening comment says so.

## Text read
- **Paper:** the version of record from Europe PMC (PMC6449385), with main text, Methods, legends and Table 1.
- **Supplement:** the one Supplementary Information PDF (Figures 1 to 7, Table 1).
- **Main figures:** `paper/` has no main-text PDF, so I downloaded the figure files from the same Europe PMC record.
- **Code:** the authors' GitHub repository `EMOTE-afMSIT` at commit `16347125`.
- **Not opened:** the dataset and the peer review file.

## Counts
| Claims | Quotes | With statistics | With criteria | With expected values |
|---|---|---|---|---|
| 37 | 37 | 20 | 37 | 15 |

## Details the paper leaves open, with the readings named
- **224 ms and 34 ms response time effects:** the model coefficient, or the difference in raw means.
- **72 ms valence effect:** the coefficient over four rating steps, or the observed means.
- **Error rate:** wrong answers only, or wrong plus missed.
- **EEfRT (second task):**
  - The 66.1 ms median difference is either pooled or per subject.
  - The per-subject plot uses either medians or means.
- **Theta above baseline:** all trials together, or each DBS state separately.
- **79.93% and 87.73% cluster shares:** summed cluster mass, as the text says, or mean share of cluster duration, as the code does.
- **"Unchanged" resting theta per subject:** a per-subject test, or by eye.
- **"Around the response" for alpha and beta:** the span seen in the figure, or within 200 ms.
- **Brain region SFG:** the supplement gives it the same parcels as pMFG 1, and the code does not define it.

**Set by the registry, not the paper:**
- "Nearly the entire" decision period is judged at 90% coverage.
- Cluster start and end times get a 50 ms tolerance, the shortest cluster the paper keeps.

## Points for the second reader
- **Sign error:** the supplement prints a cluster at Fz as "-614 to 295 ms", but its figure shows it ending near -295 ms. I used -295.
- **Resting-state p = 0.072:** this matches a one-sided test; two-sided it is about 0.14.
- **Error-rate p = 0.48:** the test is not described. A one-sided exact binomial test on 35 and 34 errors out of 2016 trials gives this value.
- **Theta and depression score (r = 0.76):** the sign means a larger theta increase went with less improvement. The Discussion says this, but the Results wording suggests the opposite.
- **Methods and code differ:** they disagree on power normalisation and on the response time model's link function. The Methods are the main result and the code is a variant.

## Missing from the paper
- Hypomania history per subject is not listed; the paper takes it from its reference 28.
- No deposit is named for the epilepsy control data.
- The repository lacks the code for the main response time model and the error-rate test.

## End of run

47 turns, 7 minutes, $3.23 at API prices, result: success.
