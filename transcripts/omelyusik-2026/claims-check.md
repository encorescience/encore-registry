# omelyusik-2026 · claims-check · run 52518938647

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/omelyusik-2026.yaml "$t"; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/omelyusik-2026.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston & Kundu,
2	# "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, on
3	# OPENNEURO:ds006136.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-29, protocol as stated in docs/protocol.md (pilot-20).
6	#
7	# Text read: the full text as served by PubMed Central (PMC13143355, open access, JATS flattened
8	# to paper/10.1016-j.neuroimage.2026.121718.txt), with main text, Methods, Tables 1 and 2 and
9	# the legends of Figures 1 to 5; and the supplement (NIHMS2147048-supplement-1.docx, SI Methods
10	# and Results, Figures S1 to S18 with their images, Tables S1 and S2). No PDF was supplied, so
11	# the images of main Figures 1 to 5 were not seen. Quotes marked "supplement" in `source` are in
12	# the docx, not in the .txt; check them against text extracted from the docx.
13	#
14	# Code read: github.com/V-Marco/FT-bursting-WM, commit ba9ab099e8bd19a64af156172f8b90e64e312b1d
15	# (utils.py, figure_23.ipynb, figure_4.ipynb, figure_5.ipynb, matlab_scripts), and the package it
16	# requires, github.com/V-Marco/burst_toolbox, commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
17	# (dsp.py, bursts.py, stats.py, coupling.py). They cover Figures 2 to 5. They hold no code for
18	# the behaviour, the Spearman correlations, the trial-balanced PBC, the mutual information, or
19	# the choice of broadband-modulated channels. Listing the notebooks also showed the first rows
20	# of the printed LFP and power tables; no use was made of them. The stored figure outputs of the
[... 1136 more lines not kept]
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
ls -laR paper | head -60; cat paper/*.txt | fold -s -w 4000 | sed -n '1,200p' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +29001 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; grep -l "supplement" claims/*.yaml | head; grep -n -A25 "^checks:" claims/aksenov-2026.yaml claims/abadchi-2020.yaml | head -70; ls papers | head -30; cat papers/datasets/omelyusik-2026.yaml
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

[... 164 more lines not kept]
```

**Agent**

Now the supplement and the code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp $TMPDIR/code && cd $TMPDIR/supp && unzip -qo paper/*.docx && ls -la word/media | head -40; python3 -I - <<'E'
import re,html,os
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'<w:instrText.*?</w:instrText>','',x,flags=re.S)
x=re.sub(r'<mc:Fallback>.*?</mc:Fallback>','',x,flags=re.S)
x=re.sub(r'</w:p>','\n',x); x=re.sub(r'</w:tc>',' | ',x)
t=html.unescape(re.sub(r'<[^>]+>','',x))
open('../supp.txt','w').write(re.sub(r'\n\s*\n+','\n',t))
E
wc ../supp.txt; head -c 29000 ../supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; for r in FT-bursting-WM burst_toolbox; do git clone -q https://github.com/V-Marco/$r 2>&1 | tail -3; done; ls -R . | head -60; git -C FT-bursting-WM log -1 --format=%H; git -C burst_toolbox log -1 --format=%H
```

```
.:
FT-bursting-WM
burst_toolbox

./FT-bursting-WM:
LICENSE
README.md
figure_23.ipynb
figure_4.ipynb
figure_5.ipynb
matlab_scripts
requirements.txt
teaser.png
utils.py

./FT-bursting-WM/matlab_scripts:
glme_anova_1d.m
glme_anova_2d.m

./burst_toolbox:
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; git -C burst_toolbox log --format='%H %ad %s' | head; git -C burst_toolbox diff --stat bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054 HEAD; cat FT-bursting-WM/README.md FT-bursting-WM/requirements.txt FT-bursting-WM/utils.py FT-bursting-WM/matlab_scripts/*.m; cd burst_toolbox/src/burst_toolbox; cat dsp.py bursts.py stats.py coupling.py
```

```
<persisted-output>
Output too large (45KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d2c212-fe0c-4816-a8a0-84704c738aeb/tool-results/bgrjbq40q.txt

Preview (first 2KB):
68a97ea2219e924add4de30ca7066f1327c625ef Tue Oct 20 18:03:09 2026 +0000 fix spectrogram dimensions
0299bc903e08e7db458946951b424f1cdacebada Wed Sep 30 22:55:37 2026 -0500 add ignore nan conditions in default cluster test stats
b002813ea55699269a33996ee712ee867649685f Tue Sep 15 15:00:51 2026 -0500 fix documnentation
0bd84c811fee2d13c77c6663127d61d435658dd5 Fri Sep 11 16:35:13 2026 -0500 implement a corrected version of pbc calculation; implement pac calculation; implement more efficient phase angle counting
a3c83b3254ec5e1c871511c83aa35d2b79536c21 Mon Aug 17 14:58:43 2026 -0500 update spectrogram_multitaper func
08598a9b39f4c62025d141e26dece49f7d936b32 Mon Apr 6 10:26:08 2026 -0500 add multitaper spectrogram
323d7c21cc6292586ff0976cca6fc60faa07b26b Mon Apr 6 10:20:54 2026 -0500 Merge remote-tracking branch 'refs/remotes/origin/main'
7460a399092821d22ac539cc44a7c916e872d0ff Mon Apr 6 10:20:50 2026 -0500 local updates
05294d8d3bbb8bc32c83862da54f6be66d92edb7 Thu Jan 29 15:02:45 2026 -0600 Create LICENSE
5ee0cc1db1bb3f24a4fbbb8b068d92defac6ced6 Mon Jan 26 16:03:52 2026 -0600 Delete LICENSE
 LICENSE                                       | 222 +++++-
 examples/pbc_pac_data.ipynb                   | 143 ++++
 examples/phase_burst_coupling.ipynb           | 961 --------------------------
 examples/phase_burst_coupling_synthetic.ipynb | 279 ++++++++
 pyproject.toml                                |   3 +-
 src/burst_toolbox/bursts.py                   |   5 +-
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/FT-bursting-WM; for n in 23 4 5; do echo "######## $n"; python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']): print(f'--[{i} {c[\"cell_type\"]}]'); print(''.join(c['source']))" figure_$n.ipynb; done
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d2c212-fe0c-4816-a8a0-84704c738aeb/tool-results/b68qn8ejm.txt

Preview (first 2KB):
######## 23
--[0 markdown]
# Figures 2 and 3: Human WM is associated with bursting in LMFG and RMTG
--[1 code]
# Adjust the path to the root data folder containing dataset_description.json, sourcedata/, etc.
DATA_PATH = "/Volumes/External/dataset/"
SUBJECTS = [f"sub-P{k}" for k in range(1, 8)]
--[2 code]
import utils

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d
from scipy import signal
from sklearn.linear_model import LinearRegression
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c 4200; grep -n "Table 1\|Table 2" -A25 paper/*.txt | tail -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; cat FT-bursting-WM/README.md FT-bursting-WM/requirements.txt FT-bursting-WM/utils.py FT-bursting-WM/matlab_scripts/*.m; cd burst_toolbox; git checkout -q bc43e00; cat src/burst_toolbox/dsp.py src/burst_toolbox/bursts.py
```

```
# Frontotemporal bursting supports human working memory

> Omelyusik, Vladimir, Tyler S. Davis, Satish S. Nair, Behrad Noudoost, Patrick D. Hackett, Elliot H. Smith, Shervin Rahimpour, John D. Rolston, and Bornali Kundu. ["Frontotemporal bursting supports human working memory."](https://www.sciencedirect.com/science/article/pii/S1053811926000364) NeuroImage (2026): 121718.

![](teaser.png)

## Requirements

- The dataset can be downloaded from OpenNeuro: [doi.org/10.18112/openneuro.ds006136.v1.0.0](https://doi.org/10.18112/openneuro.ds006136.v1.0.0)
- Python 3.10 and MATLAB_R2024b. 
- Python dependencies specified in `requirements.txt`.
- [`burst_toolbox`](https://github.com/V-Marco/burst_toolbox) package, using commit `bc43e00`.

## Results

- Human WM is associated with bursting in LMFG and RMTG (Figure 2 and 3): [figure_23.ipynb](figure_23.ipynb)
- Burst rates in LMFG and RMTG differentiate WM performance (Figure 4): [figure_4.ipynb](figure_4.ipynb)
- LMFG and RMTG are linked through phase-burst coupling (Figure 5): [figure_5.ipynb](figure_5.ipynb)

Sample MATLAB scripts for estimating 1D and 2D GLME and ANOVA can be found in `matlab_scripts/`.
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/burst_toolbox; git checkout -q bc43e00; cat src/burst_toolbox/stats.py src/burst_toolbox/coupling.py
```

```
import numpy as np
from skimage import measure
from scipy.stats import ttest_rel, permutation_test

def cluster_correct(
        null_distrs: np.ndarray, 
        observed_t_stats: np.ndarray, 
        initial_detection_threshold: float = 1.96, 
        stat_q_threshold: float = 0.975):
    '''
    Apply cluster correction to the results of a permutation test.
    
    Parameters:
    ----------
    null_distrs: np.ndarray of shape (permutations, time) or (permutations, d1, d2)
        Null distributions.

    observed_t_stats: np.ndarray of shape (time,) or (d1, d2)
        Observed t-statistics.

[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/burst_toolbox; git diff bc43e00 68a97ea -- src | head -600
```

```
diff --git a/src/burst_toolbox/bursts.py b/src/burst_toolbox/bursts.py
index 379f66d..629f4e3 100644
--- a/src/burst_toolbox/bursts.py
+++ b/src/burst_toolbox/bursts.py
@@ -265,7 +265,10 @@ def make_burst_summary(
             burst_characteristics.append([duration, interval_to_the_next_burst, ampspr, frequency, n_cycles])
         
         # Summarize per trial
-        burst_characteristics = np.nanmean(np.array(burst_characteristics), axis = 0)
+        if len(burst_bounds) == 0:
+            burst_characteristics = np.ones(5) * np.nan
+        else:
+            burst_characteristics = np.nanmean(np.array(burst_characteristics), axis = 0)
         assert len(burst_characteristics) == 5
 
         for val_idx, key in enumerate(["burst_duration", "inter_burst_interval", "burst_ampspr", "burst_frequency", "burst_n_cycles"]):
diff --git a/src/burst_toolbox/coupling.py b/src/burst_toolbox/coupling.py
index b1ecfab..c626121 100644
--- a/src/burst_toolbox/coupling.py
+++ b/src/burst_toolbox/coupling.py
[... 530 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/FT-bursting-WM; for n in 23 4; do echo "######## $n"; python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']): print(f'--[{i} {c[\"cell_type\"]}]'); print(''.join(c['source']))" figure_$n.ipynb; done | head -c 28000
```

```
######## 23
--[0 markdown]
# Figures 2 and 3: Human WM is associated with bursting in LMFG and RMTG
--[1 code]
# Adjust the path to the root data folder containing dataset_description.json, sourcedata/, etc.
DATA_PATH = "/Volumes/External/dataset/"
SUBJECTS = [f"sub-P{k}" for k in range(1, 8)]
--[2 code]
import utils

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d
from scipy import signal
from sklearn.linear_model import LinearRegression

# Adjust the path to the location of burst_toolbox
import sys
sys.path.append("[removed: a home directory path]/burst_toolbox/src")
[... 608 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/FT-bursting-WM; python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']): print(f'--[{i} {c[\"cell_type\"]}]'); print(''.join(c['source']))" figure_5.ipynb | head -c 29000
```

```
--[0 markdown]
# Figure 5: LMFG and RMTG are linked through PBC
--[1 code]
# Adjust the path to the root data folder containing dataset_description.json, sourcedata/, etc.
DATA_PATH = "/Volumes/External/dataset/"
SUBJECTS = [f"sub-P{k}" for k in range(1, 8)]
--[2 code]
import utils

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from scipy.ndimage import uniform_filter1d
from scipy.stats import permutation_test, ttest_rel
from astropy.stats import rayleightest

# Adjust the path to the location of burst_toolbox
import sys
sys.path.append("[removed: a home directory path]/burst_toolbox/src")
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/omelyusik-2026.yaml paper/*.txt $TMPDIR/supp.txt; python - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=0)[:9000])
E
cd $TMPDIR/supp && python3 - <<'E'
import re
r=dict(re.findall(r'Id="(\w+)"[^>]*Target="(media/[^"]+)"',open('word/_rels/document.xml.rels').read()))
r.update({a:b for b,a in re.findall(r'Target="(media/[^"]+)"[^>]*Id="(\w+)"',open('word/_rels/document.xml.rels').read())})
x=open('word/document.xml',encoding='utf8').read()
for m in re.finditer(r'r:embed="(\w+)"|Fig(?:ure|\.) S\d+\.',x): print(m.group(0), r.get(m.group(1),''))
E
file word/media/*
```

Result: not kept, because it reads the paper's text.

**Agent**

All 15 checker problems are supplement quotes or values, and they pass once the supplement text is added. Next, the supplement figures.

**Agent calls Bash**

```bash
echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image6.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image18.png"
}
```

Result: no output.

**Agent**

The statistics, channel counts and figure readings all check out. I found a few things to correct and will apply them now.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
p='claims/omelyusik-2026.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""# Data the paper used. Patients with epilepsy,""","""# Data version. The paper cites doi:10.18112/openneuro.ds006136.v1.0.0 (Data and code availability).
#
# Data the paper used. Patients with epilepsy,""")
r("""#     cluster statistic the summed |t| (code, stats.py). Windows starting from 100 to 6100 ms are
#     read (code, the plotted range).
""","""#     cluster statistic the summed |t| (code, stats.py). Windows starting from 100 to 6100 ms are
#     read (code, the plotted range). The paper's own range went further. A comment in
#     figure_5.ipynb says window starts of 100 to 6400 ms were used for the paper, and Figures S4
#     and S6 mark windows up to about 6500 ms. Windows to the end of the trial are a variant.
""")
r("""#     and over trials that have a burst; PBC(t) = (ln 18 - entropy) / ln 18 (Methods; coupling.py).
""","""#     and over trials that have a burst; PBC(t) = (ln 18 - entropy) / ln 18 (Methods; coupling.py).
#     The phase is the angle of the Hilbert transform after a Butterworth band-pass of order 6,
#     forward and backward (coupling.py; the Methods give no order for the phase). Later commits of
#     the toolbox redefine PBC with a penalty for low counts. The paper's formula and its pinned
#     commit (README, bc43e00) have none, so the later form is not used.
""")
r("""    that baseline, 1000 permutations, clusters over time and frequency, |t| > 1.96, quantile 0.975
    of the largest cluster (0.95 as a variant). The""","""    that baseline, 1000 permutations, clusters over time and frequency, |t| > 1.96, quantile 0.95
    of the largest cluster (p < 0.05, Figure 5 legend, as in N-a; the code's 0.975 is a variant). The""")
r("""  statistics:
  - about: fixation against delay (printed on Figure S9a, trial-balanced data)
    test: post-hoc pairwise test
    p: 0.001
    p_relation: "<"
    corrected: Tukey
  criterion: PBC with LMFG""","""  criterion: PBC with LMFG""")
r("""    delay against fixation has p < 0.05 with the delay higher. The legend does not print the p of
    Figure 5b. The trial-balanced 2-way version is in figs9-pbc-performance.""","""    delay against fixation has p < 0.05 with the delay higher. The legend gives no p for Figure 5b,
    so none is recorded. Figure S9a prints p < 0.001 for the same comparison in the trial-balanced
    2-way ANOVA, which is a different test (see figs9-pbc-performance).""")
r("""  source: Results, WM task variation tested in a separate cohort of patients, paragraph 3; Figure S17c
""","""  source: Results, WM task variation tested in a separate cohort of patients, paragraph 3 (which cites
    Figure S18); Figure S17c and its legend; Figure S18a
""")
r("""    four are within tolerance under one reading.
""","""    four are within tolerance under one reading. The paper gives no test of the comparison with the
    other subjects. It is reported beside the values of fig1b-performance and
    figs14a-missouri-performance and does not decide.
""") if s.count("    four are within tolerance under one reading.\n")==1 else None
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-29
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text, the supplement (docx text and the images of Figures S1 and S3 to S18) and
    the code at the two commits the file names. The checker run on the .txt alone reports 15 problems,
    all quotes or p-values of the supplement. With the text of the docx added it reports none.
  - Opening comment, data version. The paper cites version 1.0.0 of ds006136 and the file did not say so;
    added.
  - Opening comment, CLUSTER-FIX. The window range was given as the code's plotted range only. A code
    comment and Figures S4 and S6 show that the paper's range went to the end of the trial; added as a
    variant.
  - Opening comment, PBC. The filter order for the phase was missing (6 in coupling.py, the Methods give
    none); added. Also added that later toolbox commits redefine PBC, so that the pinned commit is used.
  - fig5a-dpli-correct (and fig5a-dpli-incorrect, which follows it), criterion. The main quantile was the
    code's 0.975, against the file's own rule N-a and the legend's p < 0.05. It is now 0.95, with 0.975 as
    the variant.
  - fig5b-pbc-delay-raw, statistics removed. The p < 0.001 recorded there is printed on Figure S9a, for the
    trial-balanced 2-way ANOVA, and is not the test of Figure 5b, whose legend gives no p. The criterion
    now says so.
  - figs17c-mu7-pbc, source. The quoted sentence cites Figure S18, not S17; both are now named.
  - mu7-performance, criterion. The statement compares MU7 with the two cohorts and the criterion was silent
    on it. The paper gives no test, so the comparison is reported and does not decide.
  - Open. The images of main Figures 1 to 5 are not under paper/. Claims on them rest on the text and
    legends, and any p-value printed only on those panels is not recorded.
  - Open. figs8b-parallel-dynamics is judged by a measure the paper does not apply to this finding, as its
    criterion says. An outcome rests on that assumption.
  - Open. figs12-mutual-information, the estimator cannot be recovered from the paper or the code, as its
    criterion says.
  - Open. figs15c-missouri-mtg-anticorrelation, the Results (r = -0.008, 8 of 14 channels, "opposite") and
    Figure S15c (r = -0.04, 8 of 12 channels, anticorrelated) contradict each other. Both values are kept
    as readings.
  - Open. figs5-short-window-correlations, "not patient-specific" is printed with ps < 0.05, which would
    usually mean the opposite. The ANOVA is reported and does not decide.
  - Open. Secondary results shown only in the supplement have no claim of their own. They are the absence of
    period differences in the Missouri trial-by-trial rates (Figure S15a), the Missouri LMTG and RMFG burst
    rates (Figure S15b) and the RMFG comparison of correct and incorrect trials (Figure S7b and S7c).
"""
open(p,'w').write(s)
E
python $TMPDIR/edit.py
python tools/claims_check.py claims/omelyusik-2026.yaml paper/*.txt; python tools/claims_check.py claims/omelyusik-2026.yaml paper/*.txt $TMPDIR/supp.txt
grep -nE "—|\brather\b" claims/omelyusik-2026.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/omelyusik-2026.yaml'));print(len(d['claims']),[type(x).__name__ for x in d['checks'][0]['changes']]);print(d['claims'][-1]['criterion'])"
git status --short; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `omelyusik-2026` is ready for an attempt (`ready: true`). I corrected eight points and left six open.

**Checker**
- **Paper `.txt` alone:** `56 claims, 56 quotes, 51 statistical values, 15 problems`. All 15 are quotes or p-values that appear only in the supplement (`.docx`).
- **With the supplement's text added:** `56 claims, 56 quotes, 51 statistical values, 0 problems`.

I also read supplement Figures S1 and S3 to S18, and the paper's code at the two commits the file names.

**Changes**
- **Opening comment:**
  - It now names the dataset version the paper cites (ds006136 v1.0.0).
  - The paper's cluster-test windows ran to the end of the trial, further than the code's plotted range. The longer range is added as a variant.
  - It now gives the filter order for the beta phase in phase-burst coupling (PBC). It also warns that later toolbox commits redefine PBC, so the pinned commit must be used.
- **`fig5a-dpli-correct`, and `fig5a-dpli-incorrect` which follows it:** the main cluster quantile is now 0.95, to match the legend's p < 0.05. The code's 0.975 is now the variant.
- **`fig5b-pbc-delay-raw`:** I removed a p < 0.001 that belongs to a different test, the trial-balanced ANOVA in Figure S9a.
- **`figs17c-mu7-pbc`:** the source now also names Figure S18, which the quoted sentence cites.
- **`mu7-performance`:** the criterion now says the comparison with the other cohorts is reported but does not decide the outcome.

**Still open**
- The images of main Figures 1 to 5 were not supplied, so any p-value printed only on those panels is not recorded.
- `figs8b-parallel-dynamics` is judged by a measure the paper does not apply to this finding, so its outcome rests on an assumption.
- `figs12-mutual-information`: the estimator cannot be recovered from the paper or the code.
- `figs15c-missouri-mtg-anticorrelation`: the paper contradicts itself on RMTG (r = -0.008 in 8 of 14 channels, against r = -0.04 in 8 of 12). Both are kept as readings.
- `figs5-short-window-correlations`: "not patient-specific" is printed with ps < 0.05, which would usually mean the opposite. That test does not decide the outcome.
- The main findings all have claims. A few secondary results shown only in the supplement (Figures S15a, S15b, and the RMFG panels of S7b and S7c) do not.

Nothing was committed or pushed.

## End of run

37 turns, 2 minutes, $2.08 at API prices, result: success.
