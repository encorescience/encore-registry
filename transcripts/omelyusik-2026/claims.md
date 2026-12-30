# omelyusik-2026 · claims · run 52514475842

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; head -c 1500 paper/*.txt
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
 "file_path": "tools/claims_check.py"
}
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
ls -la paper; ls claims | grep -i omel; wc paper/*.txt; head -c 1500 paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2026.121718.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && unzip -qo $OLDPWD/paper/*.docx && ls -la word word/media; python3 -I -c "
import re,html
x=open('word/document.xml',encoding='utf8').read()
x=re.sub(r'</w:p>','\n',x);x=re.sub(r'</w:tc>',' | ',x)
print(html.unescape(re.sub(r'<[^>]+>','',x)))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/omelyusik-2026.yaml; grep -A8 -n omelyusik papers/keys.yaml; grep -L '^dataset:' claims/*.yaml | head -3
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuroimage.2026.121718
title: Frontotemporal bursting supports human working memory
datasets:
- archive: openneuro
  id: ds006136
  relation: primary
94:  10.1016/j.neuroimage.2026.121718: omelyusik-2026
95-  10.1016/j.neuron.2005.01.029: touryan-2005
96-  10.1016/j.neuron.2006.06.032: feierstein-2006
97-  10.1016/j.neuron.2007.07.013: lesica-2007
98-  10.1016/j.neuron.2009.08.037: mizuseki-2009
99-  10.1016/j.neuron.2010.09.015: churchland-2010
100-  10.1016/j.neuron.2011.06.015: gu-2011
101-  10.1016/j.neuron.2014.03.034: lee-2014
102-  10.1016/j.neuron.2014.04.031: rodgers-2014
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
```

**Agent**

Now the code, the supplement figures, and the archive description.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/V-Marco/FT-bursting-WM code && cd code && git log --format='%H %ad %s' | head -5; git ls-files | head -100; wc -c $(git ls-files) | tail -1
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds006136\"){latestSnapshot{tag description{Name Authors} readme}}}"}' | head -c 5000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/supp && python3 -I -c "
import re
r=open('word/_rels/document.xml.rels').read();m=dict(re.findall(r'Id=\"(\w+)\"[^>]*Target=\"(media[^\"]+)\"',r));m.update({b:a for a,b in re.findall(r'Target=\"(media[^\"]+)\"[^>]*Id=\"(\w+)\"',r)})
x=open('word/document.xml',encoding='utf8').read()
for t in re.finditer(r'r:embed=\"(\w+)\"|(?:Fig\. |Figure )(S\d+)\. ?',x): print(m.get(t[1]) or t[2])"; echo $TMPDIR
```

```
media/image1.png
S1
media/image2.png
media/image3.png
media/image4.png
media/image5.png
media/image6.png
media/image7.png
media/image8.png
media/image9.png
media/image10.png
media/image11.png
media/image12.png
media/image13.png
media/image14.png
media/image15.png
media/image16.png
media/image17.png
S17
media/image18.png
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat README.md requirements.txt utils.py matlab_scripts/*.m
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
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && for n in 23 4; do echo "##### $n"; python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']):
    print('--- cell',i,c['cell_type']);print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('>>OUT',''.join(t)[:900])" figure_$n.ipynb; done
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bde5424f-3a9c-4acb-a291-e0e287d2c028/tool-results/bz5yqsbxe.txt

Preview (first 2KB):
##### 23
--- cell 0 markdown
# Figures 2 and 3: Human WM is associated with bursting in LMFG and RMTG
--- cell 1 code
# Adjust the path to the root data folder containing dataset_description.json, sourcedata/, etc.
DATA_PATH = "/Volumes/External/dataset/"
SUBJECTS = [f"sub-P{k}" for k in range(1, 8)]
--- cell 2 code
import utils

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d
from scipy import signal
from sklearn.linear_model import LinearRegression
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open(sys.argv[1]))['cells']):
    print('--- cell',i,c['cell_type']);print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('>>OUT',''.join(t)[:900])" figure_5.ipynb
```

```
--- cell 0 markdown
# Figure 5: LMFG and RMTG are linked through PBC
--- cell 1 code
# Adjust the path to the root data folder containing dataset_description.json, sourcedata/, etc.
DATA_PATH = "/Volumes/External/dataset/"
SUBJECTS = [f"sub-P{k}" for k in range(1, 8)]
--- cell 2 code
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
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/V-Marco/burst_toolbox tb && cd tb && git checkout -q bc43e00; git log --format='%H %ad %s' | head -3; git ls-files; cat src/burst_toolbox/{dsp,stats}.py
```

```
bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054 Sat Jan 24 22:10:37 2026 -0600 add 2sample testing
71450204a1d5c552e056053060895b4e686c2424 Sat Jan 24 22:10:19 2026 -0600 add amplitude calc
1f2a758dc0dbdfed99631d13877fda0c67edd077 Sat Jan 24 22:10:05 2026 -0600 remove agg phase-burst distr return
.gitignore
LICENSE
README.md
examples/burst_detection_and_characterization.ipynb
examples/phase_burst_coupling.ipynb
examples/phase_locking.ipynb
pyproject.toml
src/burst_toolbox/__init__.py
src/burst_toolbox/bursts.py
src/burst_toolbox/coupling.py
src/burst_toolbox/dsp.py
src/burst_toolbox/stats.py
import numpy as np
from scipy import signal

def compute_amplitude(LFP: np.ndarray, freq_band: np.ndarray, fs: int = 1000) -> np.ndarray:
    '''
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/tb && cat src/burst_toolbox/{bursts,coupling}.py
```

```
import numpy as np
import pandas as pd
from scipy import signal

# ----------------------
# Single-trial functions
# ----------------------

def extract_burst_bounds(trial_bursts: np.ndarray) -> np.ndarray:
    '''
    Extract start and end time points of bursts from a binary vector of detected bursts in a trial.

    Parameters:
    ----------
    trial_bursts: np.ndarray of shape (time,)
        Burst binary vector.

    Returns:
    ----------
    bounds: np.ndarray of shape (num_bursts, 2)
[... 529 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open('figure_23.ipynb'))['cells']):
    if i>4: print('--- cell',i,c['cell_type']);print(''.join(c['source']))"
```

```
--- cell 5 code
# Compute power and detect high gamma and beta bursts
processed_data = []

for region in ["LMFG", "RMTG"]:
    for freq_band in ["beta", "high_gamma"]:
        for subject_channel in data[data["region"] == region]["sc"].unique():
            subject, channel = subject_channel.split("_")
            channel = int(channel)
            
            # Compute power
            channel_data = data[(data["subject"] == subject) & (data["channel"] == channel)]
            power = compute_power(LFP = channel_data[utils.LFP_COLS].to_numpy(), freq_band = utils.FREQ_BANDS[freq_band])

            # Detect bursts
            bursts = detect_bursts(
                power = power,
                reference_period = np.array([1, 1000]),
                min_dur_ms = 3 * 1000 / np.mean(utils.FREQ_BANDS[freq_band])
            )
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && python3 -I -c "
import json,sys
for i,c in enumerate(json.load(open('figure_4.ipynb'))['cells']):
    print('--- cell',i,c['cell_type']);print(''.join(c['source']))"
```

```
--- cell 0 markdown
## Figure 4: Burst rates in LMFG and RMTG differentiate WM performance
--- cell 1 code
# Adjust the path to the root data folder containing dataset_description.json, sourcedata/, etc.
DATA_PATH = "/Volumes/External/dataset/"
SUBJECTS = [f"sub-P{k}" for k in range(1, 8)]
--- cell 2 code
import utils

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.ndimage import uniform_filter1d

# Adjust the path to the location of burst_toolbox
import sys
sys.path.append("[removed: a home directory path]/burst_toolbox/src")

from burst_toolbox.dsp import compute_power
from burst_toolbox.stats import cluster_test_2samp
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/word/media && python3 -I -c "
from PIL import Image
for i in range(1,19):
    im=Image.open(f'image{i}.png');print(i,im.size)" || file *.png
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
image1.png:  PNG image data, 880 x 620, 8-bit/color RGBA, non-interlaced
image10.png: PNG image data, 1320 x 1510, 8-bit/color RGBA, non-interlaced
image11.png: PNG image data, 1318 x 1301, 8-bit/color RGBA, non-interlaced
image12.png: PNG image data, 853 x 486, 8-bit/color RGBA, non-interlaced
image13.png: PNG image data, 1321 x 757, 8-bit/color RGBA, non-interlaced
image14.png: PNG image data, 1319 x 1668, 8-bit/color RGBA, non-interlaced
image15.png: PNG image data, 1209 x 1512, 8-bit/color RGBA, non-interlaced
image16.png: PNG image data, 1320 x 595, 8-bit/color RGBA, non-interlaced
image17.png: PNG image data, 1318 x 1513, 8-bit/color RGBA, non-interlaced
image18.png: PNG image data, 1265 x 990, 8-bit/color RGBA, non-interlaced
image2.png:  PNG image data, 1319 x 1365, 8-bit/color RGBA, non-interlaced
image3.png:  PNG image data, 1319 x 975, 8-bit/color RGBA, non-interlaced
image4.png:  PNG image data, 1319 x 1298, 8-bit/color RGBA, non-interlaced
image5.png:  PNG image data, 1320 x 682, 8-bit/color RGBA, non-interlaced
image6.png:  PNG image data, 1319 x 1258, 8-bit/color RGBA, non-interlaced
image7.png:  PNG image data, 1210 x 1465, 8-bit/color RGBA, non-interlaced
[... 3 more lines not kept]
```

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
 "file_path": "/tmp/claude-1001/supp/word/media/image3.png"
}
```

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
 "file_path": "/tmp/claude-1001/supp/word/media/image1.png"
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

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image6.png"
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
 "file_path": "/tmp/claude-1001/supp/word/media/image12.png"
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

**Agent calls Bash**

```bash
cd $TMPDIR/supp && file teaser.png ../code/teaser.png; sed -n 1,400p claims/aksenov-2026.yaml | head -150
```

```
teaser.png:         cannot open `teaser.png' (No such file or directory)
../code/teaser.png: PNG image data, 5032 x 1372, 8-bit/color RGBA, non-interlaced
# Claims for Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier,
# "Assessing chance in neuro-vascular interactions", NeuroImage (2026), 121676, on DANDI:001689.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC12863138, JATS
# flattened to paper/10.1016-j.neuroimage.2025.121676.txt). Main text, Methods, Table 1 and
# the legends of Figures 1 to 5. No PDF was supplied, so the figures were not seen. The
# supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso
# regression) is not under paper/ and was not read. Only one finding rests on it (Figure
# S4, claim figs4-no-total-synchronization), and the main text states that finding; its
# statistics are not in the main text.
#
# Code read: github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
# cb6269caf76e87c9f0467ba35426e028364d6bb4 (2025-09-18), linked in the Data and code
# availability statement. It holds PaperCode/NeuronVasomotionFunc.py (lag matrix, rolling
# windows, AAFT surrogates through pyunicorn, the surrogate p-value, the CMA synchronization
# index and participation index), "Bootstrap Testing Final.ipynb" (the rolling window
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import scipy.signal,inspect,scipy;print(scipy.__version__)
s=inspect.getsource(scipy.signal.spectrogram);i=s.find(\"'angle', 'phase'\");print(s[-900:]);print([l for l in s.splitlines() if 'unwrap' in l])" || pip download --no-deps scipy -d $TMPDIR/sp -q; python3 -c "import yaml,jsonschema;print('ok')"
curl -s https://raw.githubusercontent.com/scipy/scipy/v1.14.0/scipy/signal/_spectral_py.py | grep -n -i "unwrap\|'phase'" 
sed -n 390,560p claims/aksenov-2026.yaml | head -90
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/omelyusik-2026.yaml <<'EOF'
# Claims for Omelyusik, Davis, Nair, Noudoost, Hackett, Smith, Rahimpour, Rolston & Kundu,
# "Frontotemporal bursting supports human working memory", NeuroImage 327 (2026), 121718, on
# OPENNEURO:ds006136.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC13143355, open access, JATS flattened
# to paper/10.1016-j.neuroimage.2026.121718.txt), with main text, Methods, Tables 1 and 2 and
# the legends of Figures 1 to 5; and the supplement (NIHMS2147048-supplement-1.docx, SI Methods
# and Results, Figures S1 to S18 with their images, Tables S1 and S2). No PDF was supplied, so
# the images of main Figures 1 to 5 were not seen. Quotes marked "supplement" in `source` are in
# the docx, not in the .txt; check them against text extracted from the docx.
#
# Code read: github.com/V-Marco/FT-bursting-WM, commit ba9ab099e8bd19a64af156172f8b90e64e312b1d
# (utils.py, figure_23.ipynb, figure_4.ipynb, figure_5.ipynb, matlab_scripts), and the package it
# requires, github.com/V-Marco/burst_toolbox, commit bc43e00dd1ff2d9b3929a2f345e4bbc93bd62054
# (dsp.py, bursts.py, stats.py, coupling.py). They cover Figures 2 to 5. They hold no code for
# the behaviour, the Spearman correlations, the trial-balanced PBC, the mutual information, or
# the choice of broadband-modulated channels. Listing the notebooks also showed the first rows
# of the printed LFP and power tables; no use was made of them. The stored figure outputs of the
# notebooks were not opened. From the archive, only the dataset's title and description were read.
#
# Data the paper used. Patients with epilepsy, intracranial macroelectrodes (depth or subdural),
# 30 kHz brought to 1 kHz, bipolar re-referenced, epoched into trials, artifact trials removed.
#   - Utah cohort, 7 subjects (P1 to P7), central fixation throughout. Broadband-modulated
#     channels analysed: LMFG 12 (3 subjects), RMFG 14 (4), LMTG 15 (5), RMTG 30 (5).
#     LMFG and RMTG are both present in P1 (3 and 4 channels) and P6 (6 and 9), giving 66 pairs.
#   - Missouri cohort, 6 subjects (MU1 to MU6), free viewing during encoding. LMFG 11, RMFG 6,
#     LMTG 29 (MU2's two sessions counted apart), RMTG 12.
#   - MU7, one more Missouri patient who held fixation. LMFG 5, RMFG 10, LMTG 4, RMTG 9.
#     The archive's description speaks of 13 subjects, and the paper has 14 with MU7.
#   - Trial: fixation 0 to 1000 ms, three stimuli of 500 ms (encoding, 1000 to 2500 ms), delay
#     of 4000 ms (2500 to 6500 ms), then search in a grid of 9. "Correct" is 3 of 3 items,
#     "incorrect" is 0 or 1 of 3. Trials with 2 of 3 are in neither group.
#
# Methods shared by the criteria, each with its source. The criteria cite them by name.
#   SELECTION. Broadband-modulated channels only (Methods, Detection of broadband-modulated
#     channels); the code takes them from the deposited "modulated" flag.
#   POWER. Butterworth band-pass applied forward and backward, squared absolute Hilbert
#     transform; beta 12 to 30 Hz, high gamma 70 to 140 Hz. Filter order 5 (Methods) is the main
#     result; order 6 (toolbox, dsp.py) is a variant.
#   BURSTS. Per channel, over all its trials in order. Threshold is the mean plus 2 SD of a
#     baseline trace, the fixation power (code, samples 1 to 1000) averaged over the current and
#     nine previous trials; the SD is over the time samples of that averaged trace (code; the
#     Methods do not say). For the first nine trials the first ten are used (code). Duration at
#     least 3 cycles of the band's mean frequency (21 and 105 Hz, so 143 and 28.6 ms). Bounds are
#     extended by up to 20 ms on each side while power exceeds 50% of the burst's peak.
#   RATE. The 1/trial burst rate is the mean over trials of the 0/1 burst vectors, per channel.
#     The trial-by-trial rate is the number of bursts per second in a trial.
#   PERIODS. For period averages, F 100 to 1000, E 1000 to 2500, D 2500 to 6000 ms (code,
#     figure_4.ipynb and figure_5.ipynb).
#   CLUSTER-FIX. Cluster test against fixation (legends of Figures 2, 3 and 5; Methods,
#     Statistical analyses). Windows of 200 ms stepped by 100 ms, on unsmoothed data; per window a
#     paired t statistic over channels (or channel pairs) of the window mean against the mean of
#     400 to 600 ms; 1000 permutations; windows with |t| > 1.96 joined into clusters of one sign;
#     cluster statistic the summed |t| (code, stats.py). Windows starting from 100 to 6100 ms are
#     read (code, the plotted range).
#   CLUSTER-PERF. The same between correct and incorrect trials, paired by channel (or pair).
#     For burst rates, windows of 200 ms with 75% overlap (step 50 ms) after subtracting the mean
#     of 200 to 800 ms (Figure 4 legend). For PBC and PPL, 50% overlap.
#   In both, the null is the open point.
#     (N-a) the Methods, which cite Maris and Oostenveld (2007). Each permutation is applied to
#     all windows together, the largest cluster of each permutation forms the null, and a cluster
#     is significant above its 0.95 quantile (p < 0.05). This is the main result.
#     (N-b) the code. stats.py stacks the nulls as windows by permutations and passes them to a
#     function that expects permutations by windows, so its "largest clusters" are formed across
#     permutations within a window, with separate permutations in each window. The quantile is
#     0.975, or 0.95 for burst rates "when working on the paper" (code comments). N-b is a
#     variant, with both quantiles shown.
#   PERIOD RULE. A change "during encoding" or "during the delay" holds when a significant cluster
#     of the stated sign has at least one window lying within 1000 to 2500 ms or 2500 to 6500
#     ms. The paper sets no minimum extent; the extent is reported.
#   GLME. Channel by period by performance values, model "y ~ period * performance +
#     (1|subject)" with MATLAB fitglme defaults, then anova(model) (code, glme_anova_2d.m, with
#     performance in the place of region; the printed DF2 of 66, 78, 84 and 174 equal the channels
#     times 6, less 6). Post-hoc tests are Tukey's from anovan with interaction and multcompare on
#     both factors, without subject. The coding of the factors is open and changes what a "main
#     effect" tests. (G-a) MATLAB's default reference coding, as the script runs it; the
#     reference levels are not stated, so each choice is shown. (G-b) effects coding, the usual
#     main effect. Both are run.
#   SPEARMAN. Per channel, Spearman's rank correlation over time of the beta and high gamma
#     1/trial rates in correct trials, unsmoothed (legend of Figure 2, smoothing is for display
#     only), at 1 ms. The span is open. (T-a) the whole trial, 0 to 6500 ms (Methods); (T-b) 0 to
#     6300 ms (the code's cut-off). The channels counted at p < 0.05 are (K-a) those of either
#     sign or (K-b) the negative ones. The average r is over (V-a) all channels or (V-b) those
#     with p < 0.05.
#   PBC. For each pair, trials common to both channels; beta phase (12 to 30 Hz) of the first,
#     high gamma bursts of the second, 18 bins of 20 degrees; counts summed over 150 ms from t
#     and over trials that have a burst; PBC(t) = (ln 18 - entropy) / ln 18 (Methods; coupling.py).
#   BALANCED PBC. As the supplement says (PBC versus WM performance). Per pair, correct trials
#     are shuffled and split into n parts of the size of the incorrect set, PBC is computed for each
#     part, and the one incorrect PBC is repeated n times. The shuffle's seed is a standard choice.
#
# Other open details, with their readings in the claims named. The broadband threshold
# (figs1-broadband-modulated); the trial-by-trial rate at period borders (s3 claims); the dPLI
# phase difference (fig5a claims); the Rayleigh correction (fig5d claims); the channel-pair count
# within an ROI (figs13-plv-rmtg); the mutual information estimator (figs12-mutual-information);
# the family of the behavioural models (behaviour-no-learning).
schema_version: 2
paper: doi:10.1016/j.neuroimage.2026.121718
claims:
- id: fig1b-performance
  statement: In the Utah cohort (7 subjects) 56% of trials had all 3 items correct, 31% had 2,
    11% had 1 and 2% had none.
  source: Results, paragraph 1; Figure 1b
  quote: "3 of 3 items correct: 56% ± 19%, 2 of 3 items correct: 31% ± 11%, 1 of 3 items correct:
    11% ± 8%, 0 of 3 items correct: 2% ± 1%"
  expected:
  - quantity: trials with 3 of 3 items correct, mean over subjects
    value: 56
    tolerance: 19
    unit: "%"
  - quantity: trials with 2 of 3 items correct, mean over subjects
    value: 31
    tolerance: 11
    unit: "%"
  - quantity: trials with 1 of 3 items correct, mean over subjects
    value: 11
    tolerance: 8
    unit: "%"
  - quantity: trials with 0 of 3 items correct, mean over subjects
    value: 2
    tolerance: 1
    unit: "%"
  criterion: Per subject, the percentage of trials with each number correct, then the mean over the
    7 subjects. The tolerance is the printed spread (SD or SEM is not said). The paper does not
    say whether trials later removed for artifacts are included. The readings are (a) all trials
    performed and (b) the trials kept for analysis. Reproduced when all four values are within
    tolerance under one reading.
- id: behaviour-no-learning
  statement: Performance did not change systematically over trials in the Utah cohort.
  source: Results, paragraph 1
  quote: We found no systematic learning effects over trials (1-way GLME with patient id as a
    random effect; F = 3.53, DF1 = 1, DF2 = 4405, p = 0.06)
  statistics:
  - test: 1-way GLME with patient id as a random effect
    statistic: F(1, 4405) = 3.53
    p: 0.06
  criterion: A claim of absence, judged on the paper's test. A GLME of performance on trial number
    with a random intercept for patient. Reproduced when p for trial number is not below 0.05.
    DF2 of 4405 means 4407 observations, which divides by 3, so the unit is read as the item
    (3 per trial, 1469 trials). The response distribution is not stated; fitglme's default
    (normal, identity link, as in the code's scripts) is the main result, and a binomial model
    with a logit link is a variant.
- id: behaviour-no-position-effect
  statement: The position of an item on the screen had no effect on performance for that item.
  source: Methods, Task design
  quote: we found no significant effect of item position on performance for that item (1-way GLME
    with subject id and item identity as random effects; F = 1.12, DF1 = 1, DF2 = 4405, p = 0.29)
  statistics:
  - test: 1-way GLME with subject id and item identity as random effects
    statistic: F(1, 4405) = 1.12
    p: 0.29
  criterion: A claim of absence, judged on the paper's test. A GLME of each item's 0/1 result on its
    position, with random intercepts for subject and item identity. DF1 of 1 for three positions
    means that position entered as a number. Reproduced when p for position is not below 0.05. The
    response distribution is treated as in behaviour-no-learning. The test needs each item's
    position and identity.
- id: figs1-broadband-modulated
  statement: 84% of the channels in PFC and 83% of those in MTG had significant broadband (30 to
    140 Hz) activity during the first stimulus (12 of 13 in LMFG, 14 of 18 in RMFG, 15 of 20 in
    LMTG and 30 of 34 in RMTG).
  source: Results, paragraph 2; Figure S1; Table 2
  quote: Overall, 84% of channels in PFC and 83% of channels in MTG showed significant
    stimulus-evoked activity
  expected:
  - quantity: modulated channels in PFC (LMFG and RMFG)
    value: 84
    tolerance: 8.4
    unit: "%"
  - quantity: modulated channels in MTG (LMTG and RMTG)
    value: 83
    tolerance: 8.3
    unit: "%"
  criterion: Broadband power (30 to 140 Hz, 5th order Butterworth forward and backward, squared
    Hilbert amplitude) in stimulus 1 (1000 to 1500 ms) that is 2 SD above or below the mean
    fixation power (Methods, Detection of broadband-modulated channels). The paper does not say
    what the SD is taken over, nor how stimulus power is summarised, and the code only reads the
    flag. The readings are (a) the SD over time of the trial-averaged fixation power, as in the
    code's burst threshold, against the mean of the trial-averaged stimulus power; (b) the same
    SD, with any time point of the trial-averaged stimulus power beyond it; (c) the SD over
    trials of each trial's mean fixation power, against the mean stimulus power. Reproduced when
    both percentages are within tolerance under one reading. The count of the deposited flags is
    reported beside it, as a check of the deposit and not as a test of the finding.
- id: fig2a-lmfg-power
  statement: In LMFG, trial-averaged beta power is suppressed and high gamma power is elevated,
    relative to fixation, during encoding and delay.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 1; Figure 2a
  quote: Trial-averaged beta power in LMFG was suppressed during encoding and delay periods,
    relative to fixation, and high gamma power was elevated relative to fixation
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 12 channels, 3 subjects, correct trials
  criterion: POWER averaged over correct trials per channel, less its mean over 400 to 600 ms,
    under SELECTION; CLUSTER-FIX and the PERIOD RULE (see the opening comment). Reproduced when
    beta has a negative cluster in encoding and in the delay, and high gamma a positive cluster
    in both. Partially reproduced when at least one band shows its change in at least one period
    and no cluster has the opposite sign in those periods.
- id: fig2b-single-trial-bursts
  statement: Single trials show brief bursts of beta and high gamma power, and such bursts are
    found in all four ROIs in all task periods.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 1; Figure 2b, Figure S2,
    Figure S3
  quote: Beta and high gamma bursts were detected in all ROIs during all time periods
  criterion: BURSTS on the Utah cohort's modulated channels. Reproduced when, for each of the four
    ROIs, both bands, and F, E and D (PERIODS), the mean trial-by-trial burst rate in correct
    trials and in incorrect trials (Figure S3a and S3b) is above zero. The median burst duration
    is reported, for the statement that bursts are brief.
- id: figs3-lmfg-delay-rate
  statement: In LMFG the delay-period trial-by-trial burst rate is 1.7 bursts per second for high
    gamma and 0.04 for beta.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 1; Figure S3a
  quote: Mean delay-period trial-by-trial burst rates were 1.7 ± 0.98 bursts per second for high
    gamma bursts and 0.04 ± 0.02 bursts per second for beta bursts
  expected:
  - quantity: LMFG high gamma burst rate, delay, correct trials
    value: 1.7
    tolerance: 0.98
    unit: bursts/s
  - quantity: LMFG beta burst rate, delay, correct trials
    value: 0.04
    tolerance: 0.02
    unit: bursts/s
  criterion: The sentence does not name the ROI or the trials; the bars of Figure S3a (correct
    trials) show these values for LMFG. Per channel, the mean over correct trials of the number
    of bursts in the delay over its length, then the mean over 12 channels. The delay is (a) 2500
    to 6000 ms (PERIODS) or (b) 2500 to 6500 ms (the task). A burst that crosses the border is
    (c) left out, as the toolbox's extract_burst_bounds does with bursts cut by the segment, or
    (d) counted. Reproduced when both values are within tolerance (the printed spread) under one
    combination.
- id: fig2c-lmfg-burst-rate
  statement: In LMFG the beta burst rate falls during encoding and delay, and the high gamma burst
    rate rises during the delay, relative to fixation.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 2; Figure 2c
  quote: there was decreased beta bursting during the encoding and delay periods and increased high
    gamma bursting during the delay period relative to fixation
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 12 channels, 3 subjects, correct trials
  criterion: The 1/trial RATE of correct trials per channel, less its mean over 400 to 600 ms;
    CLUSTER-FIX and the PERIOD RULE. Reproduced when beta has a negative cluster in encoding and
    in the delay and high gamma a positive cluster in the delay. Partially reproduced when one
    band's change holds, in at least one of its periods, and the other's does not. The abstract
    also has high gamma bursting increasing during encoding; that is reported and does not
    decide.
- id: figs4a-rmfg-power
  statement: In RMFG, trial-averaged beta power falls relative to fixation during encoding only,
    and high gamma power does not change.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 2; Figure S4a
  quote: Trial-averaged beta power decreased relative to fixation only during encoding and there was
    no change in high gamma power compared to baseline
  statistics:
  - about: beta power, encoding against fixation
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 14 channels, 4 subjects, correct trials
  criterion: As fig2a-lmfg-power, for RMFG. Reproduced when beta has a negative cluster in encoding,
    beta has none in the delay before 6200 ms, and high gamma has no cluster in either period.
    Partially reproduced when the encoding decrease holds and one of the absences does not. Figure
    S4a itself marks beta after about 6300 ms, which the text passes over, so clusters there are
    reported and do not decide.
- id: figs4c-rmfg-burst-rate
  statement: In RMFG, beta and high gamma burst rates do not change during the trial.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 2; Figure S4c
  quote: While beta and high gamma bursts were detected in this area ... their rates did not change
    during the trial
  criterion: A claim of absence, judged on the paper's test. As fig2c-lmfg-burst-rate, for RMFG (14
    channels, 4 subjects, correct trials). Reproduced when neither band has a significant cluster
    (p < 0.05) in encoding or in the delay before 6200 ms. The legend of Figure S4 says "for most
    of the task duration" and the panel marks beta after about 6200 ms, so clusters there are
    reported and do not decide.
- id: fig2d-lmfg-anticorrelation
  statement: In LMFG, beta and high gamma burst rates are negatively correlated over the trial
    (average r = -0.08, p < 0.05 in 9 of 12 channels).
  source: Results, Humans show bursts of power in PFC during WM, paragraph 3; Figure 2d
  quote: In LMFG, beta and gamma burst rates were negatively correlated over the full trial duration
    (average r = −0.08 with p < 0.05 for 9/12 channels
  statistics:
  - test: Spearman's rank correlation, per channel
    statistic: average r = -0.08
    p: 0.05
    p_relation: "<"
    n: 9 of 12 channels
  expected:
  - quantity: average Spearman r, LMFG
    value: -0.08
    tolerance: 0.008
  - quantity: channels with p < 0.05, of 12
    value: 9
    tolerance: 0.9
  criterion: SPEARMAN, for LMFG. Reproduced when both values are within tolerance under one
    combination of its readings. Partially reproduced when the average r is negative and more
    than half of the channels are negative with p < 0.05.
- id: figs4d-rmfg-anticorrelation
  statement: In RMFG, beta and high gamma burst rates are weakly anticorrelated over the trial
    (average r = -0.03, p < 0.05 in 12 of 14 channels).
  source: Figure S4d legend (supplement)
  quote: Anticorrelation between beta and high gamma burst rate over the trial (average r = -0.03
    with p < 0.05 for 12 / 14 channels)
  statistics:
  - test: Spearman's rank correlation, per channel
    statistic: average r = -0.03
    p: 0.05
    p_relation: "<"
    n: 12 of 14 channels
  expected:
  - quantity: average Spearman r, RMFG
    value: -0.03
    tolerance: 0.005
  - quantity: channels with p < 0.05, of 14
    value: 12
    tolerance: 1.2
  criterion: SPEARMAN, for RMFG, judged as fig2d-lmfg-anticorrelation. The tolerance on r is half of
    the last printed digit, which is wider than 10%.
- id: figs5-short-window-correlations
  statement: Over 150 ms windows, LMFG channels show both significant positive and significant
    negative correlations between beta and high gamma burst rates, so the anticorrelation of
    the whole trial is not seen at short times.
  source: Results, Humans show bursts of power in PFC during WM, paragraph 3; Figure S5a
  quote: over short time windows, individual channels within an ROI showed both significant positive
    and negative correlations (150 ms duration windows, Figure S5a ). This effect was not
    patient-specific ( p s < 0.05, 1-way ANOVA at each time point)
  statistics:
  - about: correlations by patient, at each time point
    test: 1-way ANOVA
    p: 0.05
    p_relation: "<"
  criterion: Per channel, Spearman's correlation of the two 1/trial rates (correct trials) in 150 ms
    windows with 90% overlap (15 ms steps; Figure S5 legend). Reproduced when, in most windows,
    LMFG has at least one channel with a significant positive (p < 0.05) and one with a
    significant negative correlation. The paper gives no count of windows, so "most" (over half)
    is this file's reading of a panel where both averages persist through the trial. The ANOVA of
    r on patient is reported and does not decide, since a p below 0.05 there would usually mean
    that patients differ, the opposite of what the sentence says.
- id: fig3a-rmtg-power
  statement: In RMTG, high gamma power is suppressed relative to fixation during encoding only, and
    beta power does not change.
  source: Results, Bursting also occurs in the human lateral temporal lobe during WM, paragraph 1;
    Figure 3a
  quote: High gamma power was suppressed in RMTG only during encoding with no change in beta power,
    relative to fixation
  statistics:
  - about: high gamma power, encoding against fixation
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 30 channels, 5 subjects, correct trials
  criterion: As fig2a-lmfg-power, for RMTG. Reproduced when high gamma has a negative cluster in
    encoding and none in the delay, and beta has no cluster in either period. Partially
    reproduced when the encoding suppression holds and one of the absences does not.
- id: fig3c-rmtg-beta-burst-rate
  statement: In RMTG the beta burst rate is elevated relative to fixation during encoding and delay.
  source: Results, Bursting also occurs in the human lateral temporal lobe during WM, paragraph 1;
    Figure 3c
  quote: delay-period beta burst rate in RMTG was elevated during encoding and delay periods relative
    to fixation
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 30 channels, 5 subjects, correct trials
  criterion: As fig2c-lmfg-burst-rate, for RMTG beta. Reproduced when beta has a positive cluster in
    encoding and in the delay; partially reproduced when in one of them only.
- id: figs3-rmtg-delay-rate
  statement: In RMTG the delay-period trial-by-trial burst rate is 0.72 bursts per second for high
    gamma and 0.19 for beta.
  source: Results, Bursting also occurs in the human lateral temporal lobe during WM, paragraph 1;
    Figure S3a
  quote: Mean delay-period trial-by-trial burst rates were 0.72 ± 0.23 bursts per second for high
    gamma bursts and 0.19 ± 0.1 bursts per second for beta bursts
  expected:
  - quantity: RMTG high gamma burst rate, delay, correct trials
    value: 0.72
    tolerance: 0.23
    unit: bursts/s
  - quantity: RMTG beta burst rate, delay, correct trials
    value: 0.19
    tolerance: 0.1
    unit: bursts/s
  criterion: As figs3-lmfg-delay-rate, for the 30 channels of RMTG, whose bars in Figure S3a show
    these values.
- id: figs6c-lmtg-beta-late-delay
  statement: In LMTG the beta burst rate rises relative to fixation at the end of the delay.
  source: Results, Bursting also occurs in the human lateral temporal lobe during WM, paragraph 1;
    Figure S6c
  quote: In LMTG, there was also an increase in beta band burst rate at the end of the delay period
    relative to fixation
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 15 channels, 5 subjects, correct trials
  criterion: As fig2c-lmfg-burst-rate, for LMTG beta. Reproduced when a positive cluster has a window
    within the last 1000 ms of the delay (5500 to 6500 ms; Figure S6c marks about 5600 to 6300
    ms). Partially reproduced when the only positive cluster is earlier in the delay.
- id: figs6a-lmtg-power
  statement: In LMTG neither beta nor high gamma power differs from fixation.
  source: Figure S6a legend (supplement)
  quote: Power in either band was not significantly different from baseline
  criterion: A claim of absence, judged on the paper's test. As fig2a-lmfg-power, for LMTG (15
    channels, 5 subjects, correct trials). Reproduced when neither band has a significant cluster
    (p < 0.05) in encoding or in the delay before 6200 ms. Figure S6a itself marks beta after
    about 6300 ms, against its legend, so clusters there are reported and do not decide.
- id: fig3d-rmtg-anticorrelation
  statement: In RMTG, high gamma and beta burst rates are anticorrelated over the trial (average r =
    -0.04, p < 0.05 in 24 of 30 channels).
  source: Results, Bursting also occurs in the human lateral temporal lobe during WM, paragraph 1;
    Figure 3d
  quote: RMTG high gamma and beta burst rates were significantly anticorrelated over the trial scheme
    ( Fig. 3d ; average r = −0.04 with p < 0.05 for 24/30 channels) but not when considering
    smaller 150 ms time windows
  statistics:
  - test: Spearman's rank correlation, per channel
    statistic: average r = -0.04
    p: 0.05
    p_relation: "<"
    n: 24 of 30 channels
  expected:
  - quantity: average Spearman r, RMTG
    value: -0.04
    tolerance: 0.005
  - quantity: channels with p < 0.05, of 30
    value: 24
    tolerance: 2.4
  criterion: SPEARMAN, for RMTG, judged as fig2d-lmfg-anticorrelation. The tolerance on r is half of
    the last printed digit, which is wider than 10%. The 150 ms windows (Figure S5c) are run as in
    figs5-short-window-correlations and reported.
- id: figs6d-lmtg-anticorrelation
  statement: In LMTG, high gamma and beta burst rates are weakly anticorrelated over the trial
    (average r = -0.01, p < 0.05 in 12 of 15 channels).
  source: Figure S6d legend (supplement); Discussion, Bursting in PFC and multisensory areas during
    human WM
  quote: Anticorrelation of high gamma and beta burst rates over the trial (average r = -0.01 with ps
    < 0.05 for 12 / 15 channels)
  statistics:
  - test: Spearman's rank correlation, per channel
    statistic: average r = -0.01
    p: 0.05
    p_relation: "<"
    n: 12 of 15 channels
  expected:
  - quantity: average Spearman r, LMTG
    value: -0.01
    tolerance: 0.005
  - quantity: channels with p < 0.05, of 15
    value: 12
    tolerance: 1.2
  criterion: SPEARMAN, for LMTG, judged as fig2d-lmfg-anticorrelation. The tolerance on r is half of
    the last printed digit, which is wider than 10%.
- id: fig4a-lmfg-gamma-performance
  statement: In LMFG, high gamma bursting during the delay is higher in correct than in incorrect
    trials.
  source: Results, Burst rates in left PFC and multisensory temporal areas vary with task
    performance; Figure 4a
  quote: there was a significant increase in high gamma bursting during the delay period and a decrease
    in beta bursting during the encoding periods for correct compared to incorrect trials
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 12 channels, 3 subjects
  criterion: The 1/trial RATE per channel in correct and in incorrect trials, each less its mean over
    200 to 800 ms; CLUSTER-PERF and the PERIOD RULE. Reproduced when high gamma has a cluster in
    the delay with correct above incorrect.
- id: fig4a-lmfg-beta-performance
  statement: In LMFG, beta bursting during encoding is lower in correct than in incorrect trials.
  source: Results, Burst rates in left PFC and multisensory temporal areas vary with task
    performance; Figure 4a
  quote: there was a significant increase in high gamma bursting during the delay period and a decrease
    in beta bursting during the encoding periods for correct compared to incorrect trials
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 12 channels, 3 subjects
  criterion: As fig4a-lmfg-gamma-performance. Reproduced when beta has a cluster in encoding with
    correct below incorrect.
- id: fig4a-rmtg-beta-performance
  statement: In RMTG, beta bursting is higher in correct than in incorrect trials, mainly during the
    delay.
  source: Results, Burst rates in left PFC and multisensory temporal areas vary with task
    performance; Figure 4a
  quote: In RMTG, there was a significant increase in beta bursting for correct trials compared to
    incorrect trials mainly during the delay period
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 30 channels, 5 subjects
  criterion: As fig4a-lmfg-gamma-performance, for RMTG beta. Reproduced when beta has a cluster in the
    delay with correct above incorrect, and more of the significant windows with that sign lie in
    the delay than before it. Partially reproduced when the delay cluster holds and the second
    part does not.
- id: fig4b-lmfg-period-averages
  statement: Averaged over task periods, LMFG burst rates of either band show no significant effect of
    performance, period or their interaction.
  source: Results, Burst rates in left PFC and multisensory temporal areas vary with task
    performance; Figure 4b
  quote: 2-way GLME, no significant effects of performance, task period or task × period interaction
    found for either burst type
  criterion: A claim of absence, judged on the paper's test. The 1/trial RATE less its mean over 200 to
    800 ms, averaged over F, E and D (PERIODS), per channel and performance (72 values); GLME.
    Reproduced when none of the three terms has p < 0.05 for either band. The main result is G-a,
    the model as the paper's script runs it; G-b is shown as a variant.
- id: fig4b-rmtg-beta-period
  statement: Averaged over task periods, the RMTG beta burst rate has a main effect of period, with no
    effect of performance and no interaction; RMTG high gamma has no significant effect.
  source: Results, Burst rates in left PFC and multisensory temporal areas vary with task
    performance; Figure 4b
  quote: "high gamma bursts: no significant effects found, beta bursts: no significant interaction
    between period × performance, no main effect of performance, main effect of period, F = 3.47,
    DF1 = 2, DF2 = 174, p = 0.03"
  statistics:
  - about: RMTG beta burst rate, main effect of period
    test: 2-way GLME
    statistic: F(2, 174) = 3.47
    p: 0.03
    n: 30 channels, 5 subjects, 3 periods, 2 performance conditions
  criterion: As fig4b-lmfg-period-averages, for RMTG. Reproduced when period has p < 0.05 for beta, and
    performance and the interaction for beta and all three terms for high gamma do not. Partially
    reproduced when the period effect holds and one of the absences does not. Run under G-a and
    G-b; the outcome is the one both give.
- id: figs7a-raw-rate-performance
  statement: Without baseline subtraction, the RMTG 1/trial burst rate has a main effect of
    performance, higher in correct trials for beta and lower for high gamma, and LMFG has no
    significant effects.
  source: Figure S7a legend (supplement); Results, Burst rates in left PFC and multisensory temporal
    areas vary with task performance
  quote: "RMTG: significant main effect of performance on raw high gamma (F = 5.01, DF1 = 1, DF2 =
    174, p = 0.03) and beta (F = 7.02, DF1 = 1, DF2 = 174, p = 0.009) burst rates; no other
    significant effects"
  statistics:
  - about: RMTG high gamma, main effect of performance
    test: 2-way GLME
    statistic: F(1, 174) = 5.01
    p: 0.03
  - about: RMTG beta, main effect of performance
    test: 2-way GLME
    statistic: F(1, 174) = 7.02
    p: 0.009
  criterion: The raw 1/trial RATE averaged over F, E and D (PERIODS); GLME under G-a and G-b.
    Reproduced when performance has p < 0.05 for both bands in RMTG, with the signs stated (read
    from the bars of Figure S7a), and no term has p < 0.05 in LMFG. Partially reproduced when the
    RMTG beta effect holds and another part does not.
- id: figs7a-rmfg-lmtg-raw-rate
  statement: Without baseline subtraction, the RMFG beta burst rate has a main effect of performance,
    and the LMTG high gamma and beta burst rates a main effect of period.
  source: Figure S7a legend (supplement)
  quote: "RMFG: significant main effect of performance on raw beta burst rate (F = 7.53, DF1 = 1, DF2
    = 78, p = 0.008); no other significant effects. LMTG: significant main effect of period on raw
    high gamma (F = 5.36, DF1 = 2, DF2 = 84, p = 0.006) and beta (F = 3.35, DF1 = 2, DF2 = 84, p =
    0.04) burst rates; no other significant effects"
  statistics:
  - about: RMFG beta, main effect of performance
    test: 2-way GLME
    statistic: F(1, 78) = 7.53
    p: 0.008
  - about: LMTG high gamma, main effect of period
    test: 2-way GLME
    statistic: F(2, 84) = 5.36
    p: 0.006
  - about: LMTG beta, main effect of period
    test: 2-way GLME
    statistic: F(2, 84) = 3.35
    p: 0.04
  criterion: As figs7a-raw-rate-performance, for RMFG and LMTG. Reproduced when the three effects have
    p < 0.05 and no other term of the four models does. Partially reproduced when at least one of
    the three holds.
- id: figs7bc-lmtg-gamma-incorrect
  statement: In LMTG, the high gamma burst rate is higher in incorrect than in correct trials,
    primarily during encoding and delay.
  source: Discussion, Bursting in PFC and multisensory areas during human WM, paragraph 5; Figure S7b
    and S7c
  quote: we did find elevated high gamma burst rate in LMTG for incorrect trials primarily during
    encoding and delay periods
  statistics:
  - about: main effect of period
    test: 2-way GLME
    statistic: F(2, 84) = 6.05
    p: 0.003
  - about: period by performance interaction
    test: 2-way GLME
    statistic: F(2, 84) = 3.76
    p: 0.03
  - about: correct against incorrect over time
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 15 channels, 5 subjects
  criterion: As fig4a-lmfg-gamma-performance, for LMTG high gamma. Reproduced when clusters with
    incorrect above correct lie in encoding and in the delay. Partially reproduced when in one of
    them only. The GLME of the baseline-subtracted period averages (Figure S7c) is reported beside
    it.
- id: figs3-trial-by-trial-glme
  statement: The trial-by-trial burst rate of RMTG beta has main effects of period and performance,
    being higher in the delay than in fixation in correct trials and higher in correct than in
    incorrect trials in the delay; the LMFG high gamma rate rises from fixation to delay in
    correct trials.
  source: Figure S3 and its legend (supplement); Results, Burst rates in left PFC and multisensory
    temporal areas vary with task performance
  quote: "RMTG, beta: significant main effect of period (F = 3.72, DF1 = 2, DF2 = 174, p = 0.03) and
    performance (F = 6.57, DF1 = 1, DF2 = 174, p = 0.01), no significant interaction"
  statistics:
  - about: RMTG beta, main effect of period
    test: 2-way GLME
    statistic: F(2, 174) = 3.72
    p: 0.03
  - about: RMTG beta, main effect of performance
    test: 2-way GLME
    statistic: F(1, 174) = 6.57
    p: 0.01
  - about: RMTG beta, fixation against delay, correct trials (printed on Figure S3a)
    test: post-hoc pairwise test
    p: 0.003
    corrected: Tukey
  - about: RMTG beta, delay, correct against incorrect (printed on Figure S3)
    test: post-hoc pairwise test
    p: 0.003
    corrected: Tukey
  - about: LMFG high gamma, fixation against delay, correct trials (printed on Figure S3a)
    test: post-hoc pairwise test
    p: 0.001
    p_relation: "<"
    corrected: Tukey
  criterion: Trial-by-trial RATE per channel, averaged over trials, by period and performance, with the
    period readings of figs3-lmfg-delay-rate; GLME under G-a and G-b, and its Tukey tests.
    Reproduced when both RMTG beta main effects and the three post-hoc comparisons have p < 0.05
    with the signs stated. Partially reproduced when at least one of the main effects and one of
    the post-hoc comparisons do. The legend's other effects (LMFG beta, RMFG beta, RMTG high gamma,
    LMTG beta) are reported.
- id: figs16-scales-with-number-correct
  statement: LMFG high gamma and RMTG beta burst rates scale with the number of items correct; they
    differ less from correct trials when incorrect trials are those with fewer than 3 items correct
    than when they are those with fewer than 2.
  source: Discussion, Bursting in PFC and multisensory areas during human WM, paragraph 1; Figure
    S16; supplement, Burst rate versus number correct
  quote: in LMFG, the high gamma burst rate was higher for correct trials and scaled with the number of
    correct responses
  statistics:
  - about: correct against fewer than 3 items correct
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 12 LMFG and 30 RMTG channels
  criterion: As fig4a-lmfg-gamma-performance, with incorrect trials redefined as 0, 1 or 2 items
    correct. Reproduced when, for LMFG high gamma and for RMTG beta, the mean over channels of the
    delay-period (D, PERIODS) rate, correct less incorrect, is positive under both definitions and
    smaller under the new one. Partially reproduced when that holds in one of the two. The paper
    compares the two figures by eye and gives no test of the scaling. The clusters under the new
    definition are reported (Figure S16 marks one in the delay for each).
- id: figs8b-parallel-dynamics
  statement: Burst rates change in parallel between left PFC and right MTG over the trial, LMFG high
    gamma with RMTG beta, and LMFG beta with RMTG high gamma.
  source: Results, Bursting in PFC is coupled with bursting in multisensory areas, paragraph 1; Figure
    S8b
  quote: high gamma and beta burst rates changed in parallel over the trial between PFC and multisensory
    temporal areas
  criterion: The paper shows the paired curves of Figure S8b and gives no measure of their likeness.
    The measure named here is the paper's only one for two burst rates over a trial, Spearman's
    correlation, taken between the ROI averages over channels of the 1/trial RATE in correct
    trials, unsmoothed, over T-a and T-b. Reproduced when r is positive with p < 0.05 for both
    pairs; partially reproduced for one. The outcome rests on this assumption.
- id: fig5a-dpli-correct
  statement: In correct trials LMFG leads RMTG in the beta band during the delay (directed phase lag
    index raised above fixation).
  source: Results, Directional phase lag index (dPLI); Figure 5a
  quote: We found that LMFG led multisensory RMTG ( Fig. 5a ). There was a significant dPLI elevation in
    the beta band during the delay period in correct trials
  statistics:
  - test: cluster-based permutation test over time and frequency
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  criterion: From figure_5.ipynb and coupling.py. For each of the 66 pairs (P1 and P6), common trials
    of the condition; the phase of scipy's spectrogram (default windows of 256 samples, 224 step);
    dPLI is the share of trials with LMFG phase ahead, less 0.5; the mean of time bins 1 to 3
    (centres 0.35 to 0.80 s) is subtracted; frequencies between 10 and 40 Hz; paired t against
    that baseline, 1000 permutations, clusters over time and frequency, |t| > 1.96, quantile 0.975
    of the largest cluster (0.95 as a variant). The phase difference is open. (a) Wrapped to -180
    to 180 degrees before its sign is taken, as in Stam and van Straaten (2012), whom the paper
    cites for the measure; (b) the raw difference of phases from scipy's mode "phase", which
    unwraps them, as the code does. Both are run. Reproduced when correct trials have a positive
    cluster with cells in 12 to 30 Hz and 2.5 to 6.5 s.
- id: fig5a-dpli-incorrect
  statement: In incorrect trials neither area leads for most of the delay, until RMTG leads in the last
    1.5 s before the search.
  source: Results, Directional phase lag index (dPLI); Figure 5a
  quote: No significant leader was found during incorrect trials for most of the delay period until RMTG
    led in the last 1.5 seconds prior to search
  statistics:
  - test: cluster-based permutation test over time and frequency
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  criterion: As fig5a-dpli-correct, in incorrect trials. Reproduced when a negative cluster has cells in
    12 to 30 Hz within 5.0 to 6.5 s, and fewer than half of the time bins from 2.5 to 5.0 s have
    any significant cell in that band ("for most of"). Partially reproduced when only the first
    part holds.
- id: fig5b-pbc-delay-raw
  statement: The coupling of RMTG high gamma bursts to LMFG beta phase (PBC, without baseline
    subtraction) is higher in the delay than in fixation in correct trials.
  source: Figure 5b legend
  quote: Delay-period PBC in the LMFG-RMTG pair was significantly different from fixation (pairwise
    post-hoc tests, Tukey correction)
  statistics:
  - about: fixation against delay (printed on Figure S9a, trial-balanced data)
    test: post-hoc pairwise test
    p: 0.001
    p_relation: "<"
    corrected: Tukey
  criterion: PBC with LMFG phase and RMTG bursts, correct trials, 66 pairs, averaged over F, E and D
    (PERIODS). A 1-way ANOVA on period with Tukey's test, as in glme_anova_1d.m. Reproduced when
    delay against fixation has p < 0.05 with the delay higher. The legend does not print the p of
    Figure 5b. The trial-balanced 2-way version is in figs9-pbc-performance.
- id: fig5c-pbc-top-down
  statement: PBC between LMFG beta phase and RMTG high gamma bursts is elevated relative to fixation
    during encoding and delay in correct trials.
  source: Results, Phase-burst coupling, paragraph 2; Figure 5c, top
  quote: Beta-high gamma PBC between left PFC and RMTG was significantly elevated during the encoding
    and delay periods, compared to fixation, in correct trials
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  criterion: PBC per pair, less its mean over 400 to 600 ms; CLUSTER-FIX over the 66 pairs and the
    PERIOD RULE. Reproduced when a positive cluster lies in encoding and in the delay; partially
    reproduced when in one of them only.
- id: fig5c-pbc-bottom-up
  statement: PBC in the opposite direction, between RMTG beta phase and LMFG high gamma bursts, stays at
    baseline.
  source: Results, Phase-burst coupling, paragraph 2; Figure 5c, bottom
  quote: beta-high gamma PBC between RMTG-LMFG, which is in the opposite anatomical direction, remained
    at baseline
  criterion: A claim of absence, judged on the paper's test. As fig5c-pbc-top-down, with RMTG phase and
    LMFG bursts. Reproduced when no significant cluster (p < 0.05) lies in encoding or the delay.
- id: figs18-pbc-by-patient
  statement: The elevation of PBC between LMFG beta phase and RMTG high gamma bursts is present in P6
    and MU7 taken alone.
  source: Figure S18a legend (supplement)
  quote: PBC was elevated above the baseline for P6 and MU7
  statistics:
  - test: cluster-based permutation test, per patient
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 54 pairs in P6, 45 in MU7
  criterion: As fig5c-pbc-top-down, for each patient alone. Reproduced when P6 and MU7 each have a
    positive cluster in encoding or the delay. If MU7 is not in the dataset, only the P6 part can
    be tested, and at most a partial outcome follows. P1 (12 pairs) is reported; Figure S18a marks
    it only near the start and end of the trial.
- id: fig5d-nonuniform-pairs
  statement: On average 13% of frontotemporal channel pairs have a delay-period distribution of high
    gamma bursts over beta phase that differs from uniform.
  source: Results, Phase-burst coupling, paragraph 2; Figure 5d
  quote: frontotemporal channel-pairs that showed a significant degree of non-uniformity (on average, 13%
    of channel-pairs, p < 0.05, Rayleigh test, Bonferroni-corrected
  expected:
  - quantity: channel pairs with a non-uniform distribution, mean of the two directions
    value: 13
    tolerance: 1.3
    unit: "%"
  criterion: From figure_5.ipynb. For each of the 66 pairs in each direction, the burst counts per
    phase bin summed over correct trials and over 3000 to 5500 ms (Methods, Phase-burst coupling);
    astropy's Rayleigh test on the counts placed at the bins' left edges. The Bonferroni
    correction is open. (a) The number of pairs, 0.05/66, the plain reading of the text; (b) 0.05
    over 66 times 4500, as the code has it. "On average" is taken as the mean of the two
    directions' percentages. Reproduced when this is within tolerance under one reading.
- id: fig5d-preferred-phase
  statement: In correct trials, delay-period RMTG high gamma bursts gather at the peak of LMFG beta (top
    two modes 40 and 0 degrees), and LMFG bursts at other phases of RMTG beta (-20 and 80 degrees).
  source: Results, Phase-burst coupling, paragraph 2; Figure 5d
  quote: "the gamma bursts in RMTG were at the peaks of beta phase in LMFG during correct trials. Namely,
    the modes of the distributions varied between directional ROI pairs (top 2 modes, degrees: beta
    (LMFG) – high gamma (RMTG): 40, 0; beta (RMTG) – high gamma (LMFG): −20, 80"
  depends_on:
  - fig5d-nonuniform-pairs
  expected:
  - quantity: first mode, LMFG beta phase and RMTG bursts
    value: 40
    tolerance: 20
    unit: degrees
  - quantity: second mode, LMFG beta phase and RMTG bursts
    value: 0
    tolerance: 20
    unit: degrees
  - quantity: first mode, RMTG beta phase and LMFG bursts
    value: -20
    tolerance: 20
    unit: degrees
  - quantity: second mode, RMTG beta phase and LMFG bursts
    value: 80
    tolerance: 20
    unit: degrees
  criterion: The pairs that pass in fig5d-nonuniform-pairs, each pair's counts normalised to a
    density, then averaged over pairs (figure_5.ipynb). The modes are the two phase bins with the
    highest mean density, labelled by the left edge (code). The tolerance is one bin of 20 degrees,
    the resolution of the measure. Each direction's two modes are matched in either order.
    Reproduced when all four match under one reading of the correction; partially reproduced when
    the two modes of LMFG phase and RMTG bursts match and the others do not.
- id: figs9-pbc-performance
  statement: With trial numbers balanced, delay-period PBC between LMFG beta phase and RMTG high gamma
    bursts is higher in correct than in incorrect trials.
  source: Results, Phase-burst coupling, paragraph 2; Figure S9; supplement, PBC versus WM performance
  quote: frontotemporal beta-high gamma PBC between left PFC and RMTG was elevated for correct compared
    to incorrect trials during the delay period
  statistics:
  - about: correct against incorrect over time
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  - about: delay, correct against incorrect (printed on Figure S9a)
    test: post-hoc pairwise test after 2-way ANOVA
    p: 0.001
    p_relation: "<"
    corrected: Tukey
  criterion: BALANCED PBC, all parts of all pairs pooled; CLUSTER-PERF with a step of 100 ms, and the
    PERIOD RULE. The baseline subtracted is not stated for this figure. It is (a) 400 to 600 ms, as
    in the other PBC figures, or (b) 200 to 800 ms, as in the performance figures. Reproduced when
    a cluster in the delay has correct above incorrect. The 2-way ANOVA with Tukey's test on raw
    PBC over F, E and D (Figure S9a) is reported. Repeating the incorrect value n times makes the
    observations dependent; a variant with one value per pair (the mean over parts) is shown.
- id: figs9-pbc-bottom-up-performance
  statement: For RMTG beta phase and LMFG high gamma bursts, PBC during the first stimulus is higher in
    incorrect than in correct trials.
  source: Supplement, PBC versus WM performance; Figure S9b, right
  quote: For the RMTG-LMFG pair, PBC during incorrect trials was significantly elevated during the
    stimulus 1 period of encoding
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  criterion: As figs9-pbc-performance, with RMTG phase and LMFG bursts. Reproduced when a cluster with
    incorrect above correct has a window within 1000 to 1500 ms.
- id: figs10-pbc-other-rois
  statement: PBC between LMFG beta phase and LMTG high gamma bursts, and within LMTG, is briefly elevated
    in the delay relative to fixation in correct trials.
  source: Results, Phase-burst coupling, paragraph 3; Figure S10a and S10b
  quote: delay period beta-high gamma PBC between LMFG-LMTG and within LMTG was briefly elevated relative
    to fixation during correct trials
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 24 LMFG-LMTG pairs (2 subjects); 15 LMTG channels (5 subjects)
  criterion: As fig5c-pbc-top-down, for the 24 LMFG and LMTG pairs of P1 and P3, and for the 15 LMTG
    channels with phase and bursts from the same channel (Methods, Phase-burst coupling).
    Reproduced when both have a positive cluster in the delay; partially reproduced when one does.
    "Briefly" is not judged, and the extent is reported.
- id: figs11-top-pbc-performance
  statement: Among the 20% of channel pairs or channels with the highest delay PBC, PBC is higher in
    correct than in incorrect trials between RMTG beta phase and LMFG bursts, within RMTG and within
    LMTG.
  source: Results, Phase-burst coupling, paragraph 3; Figure S11
  quote: beta-high gamma PBC between RMTG-LMFG, and within both RMTG and LMTG were elevated for correct
    compared to incorrect trials
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 13 pairs (1 subject), 6 RMTG channels (2 subjects), 3 LMTG channels (1 subject)
  criterion: The top 20% by mean delay PBC (D, PERIODS) in correct trials, then BALANCED PBC and
    CLUSTER-PERF as in figs9-pbc-performance. For RMTG phase and LMFG bursts the ranking is open.
    (a) By that direction's own PBC (supplement, Local and long-range PBC); (b) by PBC of LMFG
    phase and RMTG bursts (Figure S11 legend). Reproduced when all three have a cluster in the
    delay with correct above incorrect; partially reproduced when one or two do. Because the
    channels are chosen by their PBC in correct trials, the comparison favours correct trials;
    the size of the effect is reported with this note.
- id: figs12-mutual-information
  statement: Mutual information between LMFG and RMTG high gamma bursts does not depend on task period or
    performance.
  source: Results, Mutual information; Figure S12
  quote: There was no effect of task period or WM performance on mutual information ( Figure S12 ; 2-way
    GLME, all p s>0.05)
  statistics:
  - test: 2-way GLME, all terms
    p: 0.05
    p_relation: ">"
    n: 66 channel pairs, 2 subjects
  criterion: A claim of absence, judged on the paper's test. For each pair and trial, mutual information
    of the two 0/1 burst vectors in 100 to 900, 2600 to 3400, 4000 to 4800 and 5200 to 6000 ms, as
    the sum of the marginal entropies less the joint entropy, averaged over trials (supplement,
    Mutual information); GLME with four periods and performance. Reproduced when no term has p <
    0.05. The estimator, "adapted" from Gribkova et al. (2018), is not given further and is not in
    the code. The readings are (a) probabilities of the 0/1 states over the 1 ms samples of the
    window; (b) probabilities over bursts, from the number that co-occur and the numbers found in
    one channel only. The values of up to 1.5 bits in Figure S12 exceed the 1 bit that (a) allows,
    so the estimator differs from it. If the readings disagree the claim rests on an assumption
    or is blocked as underspecified.
- id: figs13-ppl-frontotemporal
  statement: Beta phase locking (PPL) between LMFG and RMTG falls below fixation in the second half of the
    delay in correct trials, and is higher in the delay in incorrect than in correct trials.
  source: Results, Phase-phase locking (PPL); Figure S13a and S13b, middle
  quote: There was a significant decrease in frontotemporal beta PPL between LMFG and RMTG during the
    second half of the delay period for correct trials ( Figure S13a ; p < 0.05, cluster test) and
    an increase in delay period beta PPL for incorrect vs correct trials
  statistics:
  - about: correct trials against fixation
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  - about: incorrect against correct trials
    test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 66 channel pairs, 2 subjects
  criterion: Per pair and common trial, the length of the mean over 150 ms from t of exp(i times the
    difference of the two beta phases), averaged over trials (supplement, Phase locking;
    phase_locking_value_hilb in coupling.py), less its mean over 100 to 900 ms (Figure S13
    legend). CLUSTER-FIX for correct trials, CLUSTER-PERF with a step of 100 ms between
    conditions. Reproduced when a negative cluster in correct trials lies within 4500 to 6500 ms and a
    cluster in the delay has incorrect above correct. Partially reproduced when one of the two
    holds.
- id: figs13-plv-rmtg
  statement: Beta phase locking (PLV) between channels within RMTG rises above fixation during encoding and
    delay in correct trials.
  source: Results, Phase-phase locking (PPL); Figure S13a, right
  quote: there was a significant increase in beta PLV within RMTG during both encoding and delay period for
    correct trials
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 166 channel pairs, 5 subjects
  criterion: As the first part of figs13-ppl-frontotemporal, for pairs of RMTG channels of the same
    subject. The measure is symmetric, and the printed 166 pairs equal the ordered pairs of 4, 5, 5,
    9 and 7 channels, so each pair enters twice. The readings are (a) the 166 ordered pairs, as
    printed; (b) the 83 distinct pairs. Reproduced when a positive cluster lies in encoding and in
    the delay; partially reproduced when in one of them only.
- id: figs14a-missouri-performance
  statement: The Missouri cohort (6 subjects) did better than the Utah cohort, with 76.5% of trials fully
    correct, 20.2% with 2 items, 3% with 1 and 0.3% with none.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 1; Figure S14a
  quote: "Patients performed better on this task compared to the Utah cohort (3 of 3 items correct: 76.5%
    ± 15.2%, 2 of 3 items correct: 20.2% ± 12.9%, 1 of 3 items correct: 3% ± 2.7%, 0 of 3 items
    correct: 0.3% ± 0.5%; p < 0.001"
  statistics:
  - test: chi-squared contingency test, Missouri against Utah
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: trials with 3 of 3 items correct, mean over subjects
    value: 76.5
    tolerance: 15.2
    unit: "%"
  - quantity: trials with 2 of 3 items correct, mean over subjects
    value: 20.2
    tolerance: 12.9
    unit: "%"
  - quantity: trials with 1 of 3 items correct, mean over subjects
    value: 3
    tolerance: 2.7
    unit: "%"
  - quantity: trials with 0 of 3 items correct, mean over subjects
    value: 0.3
    tolerance: 0.5
    unit: "%"
  criterion: Percentages as in fig1b-performance, under its two readings, with the printed spread as
    tolerance. The test is a chi-squared test on the table of cohort by number correct (0 to 3), on
    trial counts pooled over subjects; the paper does not describe the table, and this is the
    plain form. Reproduced when the four values are within tolerance and p < 0.001 with Missouri
    higher in 3 of 3. Partially reproduced when only the test holds.
- id: figs14c-missouri-burst-rates
  statement: In the Missouri cohort, neither the LMFG high gamma nor the RMTG beta burst rate in the delay
    differs from fixation.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 2; Figure S14c
  quote: Delay-period high gamma burst rate in LMFG ... and beta burst rate in RMTG were not significantly
    different from fixation
  criterion: A claim of absence, judged on the paper's test. As fig2c-lmfg-burst-rate, for MU1 to MU6
    (11 LMFG and 12 RMTG channels, correct trials). Reproduced when neither has a significant
    cluster (p < 0.05) in the delay.
- id: figs14c-rmtg-beta-rate-cohorts
  statement: The mean RMTG beta burst rate is 0.04 in both cohorts.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 2
  quote: mean beta burst rate in RMTG was 0.04 in the Utah cohort and 0.04 in the Missouri cohort
  expected:
  - quantity: mean RMTG beta 1/trial burst rate, Utah
    value: 0.04
    tolerance: 0.005
  - quantity: mean RMTG beta 1/trial burst rate, Missouri
    value: 0.04
    tolerance: 0.005
  criterion: The raw 1/trial RATE in correct trials, averaged over time and channels. The span is not
    stated. It is (a) the delay (D, PERIODS), the period of the sentence before it, or (b) the
    whole trial. The tolerance is half of the last printed digit. Reproduced when both cohorts are
    within tolerance under one reading.
- id: figs15c-missouri-lmfg-anticorrelation
  statement: In the Missouri cohort, LMFG high gamma and beta burst rates are anticorrelated over the trial
    (average r = -0.04, p < 0.05 in 9 of 11 channels), as in the Utah cohort.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 2; Figure S15c
  quote: high gamma burst rate in LMFG was significantly anticorrelated with the beta burst rate over the
    task schema ( Figure S15c ; average r = −0.04 with ps <0.05 for 9/11 channels)
  statistics:
  - test: Spearman's rank correlation, per channel
    statistic: average r = -0.04
    p: 0.05
    p_relation: "<"
    n: 9 of 11 channels
  expected:
  - quantity: average Spearman r, LMFG, Missouri
    value: -0.04
    tolerance: 0.005
  - quantity: channels with p < 0.05, of 11
    value: 9
    tolerance: 0.9
  criterion: SPEARMAN, for the LMFG channels of MU1 to MU6, judged as fig2d-lmfg-anticorrelation. The
    tolerance on r is half of the last printed digit.
- id: figs15c-missouri-mtg-anticorrelation
  statement: In the Missouri cohort, high gamma and beta burst rates are anticorrelated over the trial in
    both temporal ROIs, with p < 0.05 in 23 of 29 LMTG and 8 of 12 RMTG channels.
  source: Discussion, Bursting in PFC and multisensory areas during human WM, paragraph 5; Figure S15c
  quote: This bilateral MTG anticorrelation effect was reproduced in the Missouri cohort
  statistics:
  - about: LMTG (Figure S15c legend, supplement)
    test: Spearman's rank correlation, per channel
    statistic: average r = -0.03
    p: 0.05
    p_relation: "<"
    n: 23 of 29 channels
  - about: RMTG (Figure S15c legend, supplement)
    test: Spearman's rank correlation, per channel
    statistic: average r = -0.04
    p: 0.05
    p_relation: "<"
    n: 8 of 12 channels
  expected:
  - quantity: average Spearman r, LMTG, Missouri
    value: -0.03
    tolerance: 0.005
  - quantity: channels with p < 0.05, LMTG, of 29
    value: 23
    tolerance: 2.3
  - quantity: channels with p < 0.05, RMTG, of 12
    value: 8
    tolerance: 0.8
  criterion: SPEARMAN, for the LMTG channels (MU2's two sessions apart) and the RMTG channels of MU1 to
    MU6. The paper disagrees with itself on RMTG. The Results say the relationship "was opposite in
    RMTG (average r = -0.008 with ps < 0.05 for 8/14 channels)"; Figure S15c prints an average r of
    -0.04 over 12 channels, its legend says anticorrelation in 8 of 12, and the Discussion says
    the effect was reproduced. The average r for RMTG may match (a) -0.04 within 0.005 or (b)
    -0.008 within 0.0008. Reproduced when the listed values and one of these match and both
    averages are negative; partially reproduced when both averages are negative and the values do
    not all match.
- id: figs15c-missouri-rmfg-positive
  statement: In the Missouri cohort, RMFG high gamma and beta burst rates are positively correlated over the
    trial, in all 6 channels.
  source: Figure S15c and its legend (supplement)
  quote: Conversely, RMFG showed significant positive correlation (in 6/6 channels)
  statistics:
  - test: Spearman's rank correlation, per channel
    statistic: average r = 0.06
    p: 0.05
    p_relation: "<"
    n: 6 of 6 channels
  expected:
  - quantity: average Spearman r, RMFG, Missouri (printed on Figure S15c)
    value: 0.06
    tolerance: 0.006
  - quantity: channels with p < 0.05, of 6
    value: 6
    tolerance: 0.6
  criterion: SPEARMAN, for the RMFG channels of MU1 to MU6, where K-b counts the positive channels.
    Reproduced when both values match under one combination of the readings; partially reproduced
    when the average r is positive and more than half of the channels are positive with p < 0.05.
- id: figs14e-missouri-pbc
  statement: In the Missouri cohort, PBC over LMFG and RMTG pairs does not differ from fixation.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 2; Figure S14e
  quote: Baseline-subtracted beta-gamma PBC over LMFG and RMTG pairs was not significantly different from
    fixation
  criterion: A claim of absence, judged on the paper's test. As fig5c-pbc-top-down, in both directions,
    for the 16 LMFG and RMTG pairs of 3 subjects (MU1, MU4 and MU5; Figure S14 legend, Table S2).
    Reproduced when neither direction has a significant cluster (p < 0.05) in encoding or delay.
- id: figs17b-mu7-rmtg-beta
  statement: In patient MU7, who held fixation, the RMTG beta burst rate rises during encoding and the early
    delay.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 3; Figure S17b
  quote: RMTG beta burst rate was elevated during encoding and early delay period
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 9 channels, 1 subject, correct trials
  criterion: As fig2c-lmfg-burst-rate, for the 9 RMTG channels of MU7. Reproduced when a positive cluster
    has windows within encoding and extends past 2500 ms; partially reproduced when it lies in
    only one of the two.
- id: figs17c-mu7-pbc
  statement: In patient MU7, PBC between LMFG and RMTG is elevated above fixation, in both directions.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 3; Figure S17c
  quote: Fronto-temporal beta-gamma PBC was elevated for this patient as well
  statistics:
  - test: cluster-based permutation test
    p: 0.05
    p_relation: "<"
    corrected: cluster
    n: 45 channel pairs, 1 subject, correct trials
  criterion: As fig5c-pbc-top-down, for the 45 pairs of MU7, in both directions (the legend of Figure S17
    says "in both directions"). Reproduced when each direction has a positive cluster in encoding or
    the delay; partially reproduced when one does.
- id: mu7-performance
  statement: Patient MU7 had 48% of trials with 3 items correct, 35% with 2, 12% with 1 and 5% with none,
    lower than the other Missouri subjects and like the Utah cohort.
  source: Results, WM task variation tested in a separate cohort of patients, paragraph 3
  quote: "The patient's performance was lower compared to other MU subjects and comparable to the Utah cohort
    (3 of 3 items correct: 48%, 2 of 3 items correct: 35%, 1 of 3 items correct: 12%, 0 of 3 items
    correct: 5%)"
  expected:
  - quantity: trials with 3 of 3 items correct
    value: 48
    tolerance: 4.8
    unit: "%"
  - quantity: trials with 2 of 3 items correct
    value: 35
    tolerance: 3.5
    unit: "%"
  - quantity: trials with 1 of 3 items correct
    value: 12
    tolerance: 1.2
    unit: "%"
  - quantity: trials with 0 of 3 items correct
    value: 5
    tolerance: 0.5
    unit: "%"
  criterion: Percentages of MU7's trials, under the two readings of fig1b-performance. Reproduced when all
    four are within tolerance under one reading.
EOF
python3 -I -c "
import re,html,sys
x=open(sys.argv[1],encoding='utf8').read()
x=re.sub(r'</w:p>','\n',x)
print(html.unescape(re.sub(r'<[^>]+>','',x)))" $TMPDIR/supp/word/document.xml > $TMPDIR/supp.txt
echo MAIN; python tools/claims_check.py claims/omelyusik-2026.yaml paper/10.1016-j.neuroimage.2026.121718.txt
echo BOTH; python tools/claims_check.py claims/omelyusik-2026.yaml paper/10.1016-j.neuroimage.2026.121718.txt $TMPDIR/supp.txt
grep -n -i "—\|\brather\b" claims/omelyusik-2026.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/omelyusik-2026.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')])
i=[x['id'] for x in c];assert len(set(i))==len(i)"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts | head -3
python3 - <<'EOF'
p='claims/omelyusik-2026.yaml';s=open(p).read()
i=s.index("    one channel only. The values of up to 1.5 bits"); j=s.index("- id: figs13-ppl-frontotemporal")
s=s[:i]+"""    one channel only. Both are tables of two states by two, which cannot exceed 1 bit, while Figure
    S12 shows values up to about 1.5 bits, so the paper's estimator differs from both in a way it
    does not state. An outcome rests on this assumption, and if the readings disagree the claim is
    blocked as underspecified.
"""+s[j:]
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/omelyusik-2026.yaml paper/10.1016-j.neuroimage.2026.121718.txt $TMPDIR/supp.txt; grep -n -A24 'id: figs12' claims/omelyusik-2026.yaml; git status --short claims paper docs tools
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/omelyusik-2026.yaml` with 56 claims. It is not committed.

**Text and code read**
- **Paper:** the PubMed Central full text (PMC13143355), including Methods, tables and figure legends.
- **Supplement:** the docx, with its SI Methods, Figures S1 to S18 (images opened, except S2) and Tables S1 and S2.
- **Code:** `FT-bursting-WM` at `ba9ab09` and the package it requires, `burst_toolbox`, at `bc43e00`.
- **Exposure to data:** listing the notebooks also printed the first rows of their LFP and power tables. I made no use of them and did not open the stored figure outputs. From the archive I read only the title and description.

**Counts**

| | Claims |
|---|---|
| Quote | 56 of 56 |
| Criterion | 56 of 56 |
| Statistics | 40 |
| Expected values | 16 |

**Quote check:** there are 0 problems when the main text and text extracted from the supplement are checked together. Against the main `.txt` alone, the checker reports 15 problems: 9 quotes and 6 p-values. All 15 are supplement-only and match there. The second reader will need the docx extracted to text.

**Where the Methods and the code disagree** (Methods are the main result, code is the variant)
- **Cluster test:** the published code passes its null distributions with windows and permutations swapped, which is not the Maris and Oostenveld test the Methods cite. The code's threshold quantile also changed after the paper (0.95 to 0.975).
- **Filter order:** 5 in the Methods, 6 in the code.

**Details left open, with the readings named**
- **Broadband-modulated channels:** three readings of what the SD is taken over and how stimulus power is summarised.
- **Mixed models (GLME):** reference coding (the MATLAB default) or effects coding. The response distribution of the behavioural models is also open.
- **Spearman correlations:** the time span, which channels are counted, and which are averaged.
- **Trial-by-trial burst rate:** where the delay ends, and how bursts crossing a period border are counted.
- **Directed phase lag index (dPLI):** wrapped phase difference (the cited method) or raw unwrapped difference (the code).
- **Rayleigh test:** Bonferroni over pairs, or over pairs times 4500 as in the code.
- **Phase-burst coupling (PBC):** the baseline for correct against incorrect trials, and the ranking behind the top 20%.
- **Phase locking within RMTG:** ordered pairs (166, as printed) or distinct pairs (83).
- **Mutual information:** two estimators named, but neither can reach the roughly 1.5 bits shown in Figure S12. This claim may end up blocked as underspecified.
- **Behaviour:** whether percentages cover all trials or only those kept for analysis.
- **Mean RMTG beta burst rate (0.04):** over the delay or the whole trial.
- **No measure or threshold in the paper:** I chose one for the "parallel" burst rates (S8b), the short-window correlations (S5) and the scaling with number correct (S16). Each criterion says so.

**Missing or inconsistent in the paper**
- **Main figures:** no PDF was supplied, so I did not see the images of Figures 1 to 5. No claim depended on them alone.
- **Missouri RMTG correlation:** the Results give r = -0.008 in 8 of 14 channels and call it "opposite". Figure S15c gives r = -0.04 in 8 of 12 and calls it anticorrelated. Both values are named as readings.
- **Subject count:** the paper has 14 subjects including MU7, while the archive describes 13. The three MU7 claims, and part of the per-patient PBC claim, may not be testable.

## End of run

42 turns, 6 minutes, $2.53 at API prices, result: success.
