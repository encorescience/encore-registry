# widge-2019 · claims-check · run 51952016366

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims tools docs; wc paper/*.txt; cat claims/widge-2019.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/widge-2019.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc claims/widge-2019.yaml; for f in paper/*.txt; do echo "== $f"; python tools/claims_check.py claims/widge-2019.yaml "$f"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/widge-2019.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Widge, Zorowitz, Basu, Paulk, Cash, Eskandar, Deckersbach, Miller and Dougherty (2019),
2	# Nature Communications (doi:10.1038/s41467-019-09557-4), "Deep brain stimulation of the
3	# internal capsule enhances human cognitive control and prefrontal cortex function", on OpenNeuro
4	# dataset ds001784.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
6	# protocol as stated in docs/protocol.md.
7	#
8	# Text read: the version of record as served by Europe PMC (PMC6449385, open access JATS, flattened
9	# to text): main text, Methods, figure legends and Table 1, with the text of the one Supplementary
10	# Information PDF (Supplementary Figures 1 to 7, Supplementary Table 1). The supplement's pages were
11	# opened to read its figures. No PDF of the main text was under paper/, so the main figures were
12	# read from the figure files of the same Europe PMC record; the numbers of Figure 5a, 5b and 5e to
13	# 5h are printed only there. The quote checker therefore reports 0.86, 0.51 and 0.88 of
14	# fig5ab-rt-change-not-clinical as not found; they were confirmed in the figure.
15	# The peer review file was not read. The dataset was not looked at.
16	#
17	# Code read: https://github.com/mghneurotherapeutics/EMOTE-afMSIT at commit
18	# 16347125634f584175dcb16427db6a99740319fd. It holds notebooks for preprocessing
19	# (afMSIT_Preprocessing.ipynb), the EEG analyses (afMSIT_Primary.ipynb) and the figures
20	# (figures_01 original submission, figures_02 revision, figures_03 accepted version), and command
[... 880 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,620p paper/*.txt
```

**Agent calls Bash**

```bash
sed -n 620,940p paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -v 2>&1 | head -1; python -c "import fitz" ; which pdftoppm; grep -ln "^checks" claims/*.yaml | head -3; grep -h -A25 "^checks" claims/adams-2017.yaml | head -40; grep -n -i "check" tools/claims_check.py | head -30; curl -sS -m 30 -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/mghneurotherapeutics/EMOTE-afMSIT/16347125634f584175dcb16427db6a99740319fd/README.md
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 330,430p paper/*.txt | cut -c1-24000 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,430p paper/*.txt | tail -c +28001 | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 430,620p paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git init -q . && git fetch -q --depth 1 https://github.com/mghneurotherapeutics/EMOTE-afMSIT 16347125634f584175dcb16427db6a99740319fd 2>&1 | tail -3; git checkout -q FETCH_HEAD; git log -1 --format=%H; find . -path ./.git -prune -o -type f -print | head -50; mkdir -p $TMPDIR/pdf; python -m pip download pymupdf -d $TMPDIR/whl -q 2>&1 | tail -2; ls $TMPDIR/whl
```

```
16347125634f584175dcb16427db6a99740319fd
./.gitignore
./notebooks/figures_02.ipynb
./notebooks/afMSIT_Primary.ipynb
./notebooks/figures_01.ipynb
./notebooks/figures_03.ipynb
./notebooks/afMSIT_Preprocessing.ipynb
./README.md
./requirements.txt
./scripts/fsfast/meanfunc.py
./scripts/fsfast/selxavg3.csh
./scripts/fsfast/mkanalysis.csh
./scripts/cmdline/afMSIT_fwe.py
./scripts/cmdline/madrs_permutations.csh
./scripts/cmdline/afMSIT_permutations.csh
./scripts/cmdline/afMSIT_permutations.py
./scripts/cmdline/subject_permutations.py
./scripts/cmdline/rt_permutations.py
./scripts/cmdline/subject_permutations.csh
./scripts/cmdline/cmap_utils.py
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'E'
import json,glob,re
for f in glob.glob('code/notebooks/*.ipynb'):
    nb=json.load(open(f)); o=open('nb_'+f.split('/')[-1][:-6]+'.txt','w')
    print(f, nb['metadata'].get('kernelspec'), len(nb['cells']))
    k=0
    for i,c in enumerate(nb['cells']):
        o.write(f"\n##### cell {i} [{c['cell_type']}]\n"+''.join(c['source'])+'\n')
        for out in c.get('outputs',[]):
            t=''.join(out.get('text',[])) or ''.join(out.get('data',{}).get('text/plain',[]))
            o.write('---out '+t[:1500]+'\n')
            if 'image/png' in out.get('data',{}): o.write('[png]\n')
E
wc nb_*; cat nb_afMSIT_Preprocessing.txt | head -c 28000
```

```
code/notebooks/figures_02.ipynb {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'} 27
code/notebooks/afMSIT_Primary.ipynb {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'} 14
code/notebooks/figures_01.ipynb {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'} 51
code/notebooks/figures_03.ipynb {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'} 15
code/notebooks/afMSIT_Preprocessing.ipynb {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'} 18
   604   2003  22808 nb_afMSIT_Preprocessing.txt
   866   2546  29880 nb_afMSIT_Primary.txt
  2016   5614  66420 nb_figures_01.txt
   924   2535  29284 nb_figures_02.txt
   583   1749  19224 nb_figures_03.txt
  4993  14447 167616 total

##### cell 0 [markdown]
# Section 1: Preprocessing
## Behavior Analysis
### Generate trial regressors

##### cell 1 [code]
import os
import numpy as np
[... 596 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 29000 nb_afMSIT_Primary.txt
```

```
##### cell 0 [markdown]
# Section 2: Primary Analyses
## Sensor Space Analysis
### Prepare time domain epochs.

##### cell 1 [code]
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
[... 819 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python -m venv v >/dev/null; v/bin/pip install -q --no-index --no-deps whl/pymupdf-2*.whl; v/bin/python - <<'E'
import fitz,os
d=fitz.open('paper/10.1038-s41467-019-09557-4.supp-41467_2019_9557_MOESM1_ESM.pdf')
os.makedirs('pg',exist_ok=True)
for i in (1,3,5,7,8,9,10,11,12,13): d[i].get_pixmap(dpi=130).save(f'pg/p{i+1}.png')
E
ls pg; for i in 1 2 3 4 5; do curl -sS -L -m 60 -A "Mozilla/5.0" -o fig$i.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41467-019-09557-4/MediaObjects/41467_2019_9557_Fig${i}_HTML.png" -w "%{http_code} %{size_download}\n"; done
```

Result: the fetched text is not kept.

**Agent**

Text and pipeline code are read. Next are the permutation script, the figure notebooks and the figures themselves, since several criteria rest on them.

**Agent calls Bash**

```bash
cd $TMPDIR; cat code/scripts/cmdline/afMSIT_permutations.py; cat code/scripts/cmdline/afMSIT_permutations.csh | head -40
```

```
import os, sys
import numpy as np
from pandas import read_csv
from mne.stats.cluster_level import _find_clusters as find_clusters

'''
USAGE: The following script is designed to be a command-line callable 
permutations script for the EMOTE-DBS afMSIT data. Everything must 
be defined below.
'''

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
### Define paramters.
#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#

## Modeling parameters.
model = 'revised'
threshold = dict(start=0.1, step=1, h_power=2, e_power=1) # Mensen & Khatami (2013)
tail = 0
max_step = 1 
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "##### cell" nb_figures_01.txt | tr '\n' ' '; awk '/##### cell 12 /,/##### cell 20 /' nb_figures_01.txt | head -c 28000
```

```
2:##### cell 0 [markdown] 5:##### cell 1 [markdown] 8:##### cell 2 [code] 51:##### cell 3 [code] 64:##### cell 4 [markdown] 67:##### cell 5 [markdown] 70:##### cell 6 [code] 146:##### cell 7 [markdown] 149:##### cell 8 [code] 267:##### cell 9 [markdown] 270:##### cell 10 [code] 360:##### cell 11 [markdown] 363:##### cell 12 [markdown] 366:##### cell 13 [code] 408:##### cell 14 [markdown] 411:##### cell 15 [code] 513:##### cell 16 [code] 534:##### cell 17 [markdown] 537:##### cell 18 [code] 663:##### cell 19 [markdown] 666:##### cell 20 [code] 762:##### cell 21 [markdown] 765:##### cell 22 [code] 875:##### cell 23 [markdown] 878:##### cell 24 [markdown] 881:##### cell 25 [code] 1083:##### cell 26 [markdown] 1086:##### cell 27 [markdown] 1089:##### cell 28 [code] 1107:##### cell 29 [code] 1122:##### cell 30 [code] 1131:##### cell 31 [code] 1149:##### cell 32 [markdown] 1152:##### cell 33 [code] 1223:##### cell 34 [markdown] 1226:##### cell 35 [code] 1349:##### cell 36 [markdown] 1352:##### cell 37 [code] 1501:##### cell 38 [markdown] 1505:##### cell 39 [code] 1597:##### cell 40 [code] 1605:##### cell 41 [markdown] 1608:##### cell 42 [code] 1720:##### cell 43 [markdown] 1723:##### cell 44 [code] 1841:##### cell 45 [markdown] 1844:##### cell 46 [code] 1957:##### cell 47 [markdown] 1961:##### cell 48 [code] 1984:##### cell 49 [markdown] 1987:##### cell 50 [code] ##### cell 12 [markdown]
### Cluster Mass Calculations

##### cell 13 [code]
import numpy as np
from pandas import read_csv, concat

combined = []
for analysis in ['stim', 'resp']:
    
    ## Load info.
    df = read_csv('source/results/revised_%s_frequency_results.csv' %analysis)
    df = df[(df.Contrast=='DBS') & (df.Freq=='theta') & (df.FDR<0.05)]
    
    ## Define times.
    if analysis == 'stim': times = np.arange(0,1.5,1/1450.)
    elif analysis == 'resp': times = np.arange(-1,1,1/1450.)

    ## Make events mask.
    if analysis == 'stim': mask_eve = (times > 0.4) & (times < 1.127)
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; awk '/##### cell 27 /,/##### cell 34 /' nb_figures_01.txt | head -c 14000; awk '/##### cell 44 /,0' nb_figures_01.txt | head -c 14000
```

```
##### cell 27 [markdown]
### Figure S3: AIC Plot

##### cell 28 [code]
import rpy2
import numpy as np
import pylab as plt
import seaborn as sns
from pandas import DataFrame, read_csv
sns.set_style("white")
sns.set_context('notebook', font_scale=2)
%load_ext rpy2.ipython
%R require(lme4)
%matplotlib inline

## Load data.
df = read_csv('behavior/EMOTE_behav_data.csv')
df = df[np.where(df.responseTimes,True,False)].reset_index(drop=True)
df['DBSxInt'] = df.DBS * df.interference
df['AROxVAL'] = df.arousal * df.valence
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 29500 nb_figures_02.txt
```

```
##### cell 0 [markdown]
# Figures (Manuscript Revisions)

##### cell 1 [code]
import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
sns.set(style="white")
sns.set_context('notebook', font_scale=1.25)
np.random.seed(47404)
%matplotlib inline

##### cell 2 [markdown]
## Figure 1: Panels C/D should reflect SEM.

##### cell 3 [code]
import ptitprince as pt
from pandas import read_csv
sns.set_context('notebook', font_scale=2)
[... 904 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 19500 nb_figures_03.txt
```

```
##### cell 0 [markdown]
# Figures (Manuscript Accepted)

##### cell 1 [markdown]
# Figure 1, Panels C/D

##### cell 2 [code]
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
[... 563 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sleep 5; for i in 1 3 5; do curl -sS -L -m 60 -o fig$i.jpg "https://europepmc.org/articles/PMC6449385/bin/41467_2019_9557_Fig${i}_HTML.jpg" -w "%{http_code} %{size_download} %{content_type}\n"; done; curl -sS -L -m 60 -o fx.jpg "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6449385/supplementaryFiles?includeInlineImage=true" -w "%{http_code} %{size_download} %{content_type}\n"; file fig1.jpg fx.jpg
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; head -c 600 fig1.png; echo; head -c 300 fig1.jpg; echo
get(){ curl -sS -L -m 25 -A "Mozilla/5.0" -o "$1" "$2" -w "$1 %{http_code} %{size_download} %{content_type}\n"; }
get a1 "https://media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fs41467-019-09557-4/MediaObjects/41467_2019_9557_Fig5_HTML.png" &
get a2 "https://www.nature.com/articles/s41467-019-09557-4/figures/5" &
get a3 "https://www.nature.com/articles/s41467-019-09557-4.pdf" &
get a4 "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6449385/" &
get a5 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6449385/supplementaryFiles" &
get a6 "https://europepmc.org/api/fulltextRepo?pprId=PMC6449385&type=FILE&fileName=41467_2019_9557_Fig5_HTML.jpg" &
get a7 "https://pmc-oa-opendata.s3.amazonaws.com/?prefix=PMC6449385" &
get a8 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6449385/fullTextXML" &
wait; file a*; head -c 800 a7
python -c "
from math import comb
p=35/2016;print(sum(comb(2016,k)*p**k*(1-p)**(2016-k) for k in range(35)))"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p10.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p12.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p13.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p4.png"
}
```

```
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="icon" href="data:,">
  <meta http-equiv="CACHE-CONTROL" content="NO-CACHE">
  <title>Springer Nature</title>
  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      background: #fff;
      color: #405e6f;
      font: 1.125rem/1.6 system-ui, sans-serif;
    }
    header { border-bottom: 1px solid #d5e2e8; }
    .wrap { max-width: 64rem; margin: 0 auto; padding: 0 1.25rem; }
    .brand { display: block; width: 15rem; max-width:
<!DOCTYPE html><html lang="en-US"><head><title>Just a moment...</title><meta http-equiv="Content-Type" content="text/html; charset=UTF-8"><meta http-equiv="X-UA-Compatible" content="IE=Edge"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scal
[... 19 more lines not kept]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

PMC's open-data bucket has the figures.

**Agent calls Bash**

```bash
cd $TMPDIR; for i in 1 2 3 4 5; do curl -sS -m 25 -o F$i.jpg "https://pmc-oa-opendata.s3.amazonaws.com/PMC6449385.1/41467_2019_9557_Fig${i}_HTML.jpg" -w "%{http_code} %{size_download}\n" & done; wait; file F*.jpg; code/../v/bin/python - <<'E' 2>/dev/null
import pymupdf
for i,z in ((3,2.2),(4,2.2),(5,2.2)):
    d=pymupdf.open(f'F{i}.jpg'); d[0].get_pixmap(matrix=pymupdf.Matrix(z,z)).save(f'F{i}b.png')
E
ls F*b.png
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/F3b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/F4b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/F5b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/F2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/widge-2019.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""emotional pictures (72 control and 72 interference trials; 14 x 288 = 4032 trials). A picture
#   (IAPS) is shown for 400 ms, then the MSIT numbers for up to 1500 ms, then fixation for 3 to 5 s.
""","""emotional pictures (72 control and 72 interference trials; 14 x 288 = 4032 trials). A picture
#   (IAPS) is shown alone for 400 ms, then stays on behind the MSIT numbers for up to 1500 ms, then
#   fixation for 3 to 5 s.
""")
r("""    Morlet power at 4, 6 and 8 Hz (3 cycles) is averaged, divided by its median from -0.5 to -0.1 s
    before the picture, expressed in dB, and averaged over 0 to 400 ms after the MSIT onset and -200
    to 200 ms around the response.""","""    Morlet power at 4, 6 and 8 Hz (3 cycles) is averaged over trials, divided at each frequency by
    its median from -0.5 to -0.1 s before the picture, expressed in dB, reduced to the median of the
    three frequencies, and averaged over 0 to 400 ms after the MSIT onset and -200 to 200 ms around
    the response.""")
r("""    Single-trial source time courses of the label with the mean from -0.5 to -0.1 s before the
    picture subtracted, low-passed at 15 Hz,""","""    Single-trial source time courses of the label, baseline corrected from -0.5 to -0.1 s before the
    picture (the Methods subtract "the mean of this window from all trials for that specific
    subject", which leaves open whether the mean is per trial; the code subtracts each trial's own
    mean, per channel, before source localization, Preprocessing, cell 15, and that is used),
    low-passed at 15 Hz,""")
r("""because 10% of these times is about one sample of the
    downsampled power (9.7 ms).""","""because 10% of these times is only one or two samples of
    the downsampled power (9.7 ms each).""")
r("""The coefficient over the full scale (8 steps)
    is reported as well.""","""The coefficient over the full scale (8 steps)
    is reported as well, because the line drawn in the figure falls by only about 0.08 s from rating
    1 to rating 9.""")
new='''- id: discussion-dbs-theta-medial-lateral
  statement: DBS increased theta oscillations in both medial and lateral PFC, dorsally and ventrally.
  source: Discussion, paragraph 5; Abstract; Figure 3g; Supplementary Figure 3
  quote: We found enhanced theta oscillations in medial and lateral PFC, dorsally and ventrally
  criterion: >-
    From the clusters of fig3ef-dbs-specific-to-theta, the labels with a positive DBS theta cluster
    (corrected p < 0.05) in either time-lock, grouped as the Methods group them (EEG source
    localization), cingulate (rACC, dACC, mCC), dorsomedial PFC (SFG), dorsolateral PFC (the four MFG
    labels) and ventrolateral PFC (aIFG, pIFG). Medial PFC can be read as (a) the cingulate labels
    and SFG together or (b) SFG alone, as Results, paragraph 2 of the theta section names cingulate
    beside medial PFC. The paper's own figures show no DBS cluster in SFG and show them in left mCC
    and right rACC, so (a) is the reading used and (b) is reported. Reproduced when at least one
    medial, one dorsolateral and one ventrolateral label have such a cluster; partially reproduced
    when only one or two of the three groups do. The band is 4 to 8 Hz (Methods); the Abstract prints
    5 to 8 Hz.
  depends_on:
  - fig3ef-dbs-specific-to-theta
- id: results-aifg-largest-theta-effects
  statement: Anterior inferior frontal gyrus was the area with the largest theta effects of the task
    and of DBS.
  source: Results, Augmented conflict-evoked PFC theta is a biomarker of response to DBS, paragraph 1;
    Supplementary Figure 3
  quote: theta change in anterior inferior frontal gyrus (IFG), the area with the largest task and DBS
    theta effects, did correlate
  criterion: >-
    The paper does not say how the effects were ranked. The DBS effect is taken as the ON minus OFF
    theta power of Supplementary Figure 3, 0 to 400 ms after the MSIT onset, and the task effect as
    the theta power over the pre-picture baseline, all trials, in the same window (the window of
    Figure 3a), both with the power measure of fig3c-dbs-theta-aifg-stim. Reproduced when left aIFG
    has the largest value of the 20 labels for both; partially reproduced when it does for one. The
    same ranking from -200 to 200 ms around the response is reported beside it; there the figure
    draws left aIFG and left pMFG 1 at about the same height. The paper shows no task effect for the
    other labels, so the use of this window for it is an assumption.
'''
a='- id: fig3g-theta-cluster-timing\n'; r(a,new+a)
if not s.endswith('\n'): s+='\n'
s+='''checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, data. The picture was described as shown for 400 ms and then replaced by the numbers; the Methods say it stayed on-screen behind the MSIT stimulus for the trial. Corrected.
  - fig3ab-task-theta-peak-fz. The criterion averaged the three frequencies before the baseline; the code (figures_01, cell 15) averages over trials, normalizes each frequency, converts to dB and takes the median over frequencies. Corrected.
  - fig4c-dacc-erp-interference. The baseline step did not say that the Methods leave open whether the mean is per trial; the passage is now quoted, and the code (Preprocessing, cell 15), which subtracts it per trial and channel before source localization, settles it.
  - figs1a-valence-effect. Added what the figure's fitted line shows (a fall of about 0.08 s over the whole scale), as the arousal claim already does. The readings and the judgement are unchanged.
  - fig3d-dbs-theta-aifg-resp. The reason for the tolerance said 10% of the times is about one sample; for -199 ms it is two. Reworded, tolerance unchanged.
  - discussion-dbs-theta-medial-lateral. Added. The finding of the Abstract and the Discussion that DBS raised theta in both medial and lateral PFC had no claim.
  - results-aifg-largest-theta-effects. Added. The Results state that anterior IFG had the largest task and DBS theta effects, the ground for using it as the predictor, and no claim covered it.
  - No change. The values printed only in Figure 5a, 5b and 5e to 5h, and the clusters read from Figures 3 and 4 and Supplementary Figures 3 to 7, were read again in the figures (main figures from the PMC open data copy of PMC6449385) and agree. The three values the quote checker does not find (0.86, 0.51, 0.88) are printed in Figure 5a and 5b.
  - No change. The code was read at the commit the header names, and the cells cited in the criteria hold what they are cited for.
  - Open. figs1a-valence-effect and figs1b-arousal-effect. The 72 ms against neutral and the 59 ms per step do not fit the lines drawn in Supplementary Figure 1A and 1B, which suggest that the printed sizes are on another scale. The claims keep the paper's words; only the authors can settle it.
  - Open. figs4a-dbs-theta-fz. The legend prints the end of the response-locked cluster as 295 ms and the figure shows about -0.30 s; the claim follows the figure.
  - Open. figs4b-resting-theta-unchanged. The Methods say resting data were collected in four subjects (Experimental protocol) and analysed in five (resting-state data); Table 1 and the figure show five, which the claim uses.
  - Open. SFG parcels and the right aIFG parcel. Supplementary Table 1 and the code disagree or are incomplete, as the header says.
  - Open. The binomial test of the error rate, the zero of "nearly the entire" and "around the mean response time", and the ranking behind "largest" are not defined in the paper; each criterion says what it uses.
'''
open(p,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/widge-2019.yaml paper/*.txt; grep -n -i "—\|rather" claims/widge-2019.yaml; git status --short; python -c "
import yaml;d=yaml.safe_load(open('claims/widge-2019.yaml'));print(len(d['claims']),all(isinstance(x,str) for x in d['checks'][0]['changes']))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/the zero of "nearly the entire" and "around the mean response time"/the meaning of "nearly the entire" and of "around the mean response time"/' claims/widge-2019.yaml; python tools/claims_check.py claims/widge-2019.yaml paper/*.txt; git diff --stat; ls -la scripts | head -4
```

Result: not kept, because it reads the paper's text.

**Agent**

**`claims/widge-2019.yaml` is ready for an attempt.** It has been corrected, and a `checks` entry dated 2026-12-26 records `ready: true`.

**Checker result:** `39 claims, 39 quotes, 31 statistical values, 3 problems`. All quotes match word for word. The three problems are 0.86, 0.51 and 0.88 in `fig5ab-rt-change-not-clinical`. They are printed only in Figure 5a and 5b, where I confirmed them.

I read the full text, the supplement and its figures, Figures 2 to 5 (from the PMC open data copy) and the authors' code at the cited commit. I did not look at the dataset.

**Changes, by claim**
- **Header:** the picture stays on screen behind the MSIT numbers; it is not shown for only 400 ms.
- **`fig3ab-task-theta-peak-fz`:** the order of averaging now follows the code. Each frequency is normalized first, then the median over the three frequencies is taken.
- **`fig4c-dacc-erp-interference`:** the Methods are ambiguous on whether the baseline is per trial. The criterion now quotes them and follows the code, which does it per trial.
- **`figs1a-valence-effect`:** added what the figure's fitted line shows. The judgement is unchanged.
- **`fig3d-dbs-theta-aifg-resp`:** corrected the reason given for the tolerance. The tolerance is unchanged.
- **`discussion-dbs-theta-medial-lateral` (new):** DBS raised theta in both medial and lateral PFC. This headline finding had no claim.
- **`results-aifg-largest-theta-effects` (new):** anterior IFG had the largest task and DBS theta effects. The paper gives no ranking method, so the criterion states its assumption.

No claim ids changed, and no claim comes from outside this paper.

**Still open**
- The printed 72 ms (valence) and 59 ms per step (arousal) do not fit the lines drawn in Supplementary Figure 1. Only the authors can settle this.
- The Supplementary Figure 4A legend prints the end of the response-locked cluster as 295 ms, but the figure shows about -0.30 s. The claim uses -295 ms.
- The Methods give four subjects for resting data in one place and five in another. The claim uses five, as in Table 1.
- The atlas parcels for SFG and right aIFG are unclear, because Supplementary Table 1 and the code disagree or are incomplete.
- The paper does not define its binomial test, "nearly the entire", "around the mean response time" or "largest". Each criterion states what it uses.

Nothing was committed or pushed.

## End of run

37 turns, 4 minutes, $2.23 at API prices, result: success.
