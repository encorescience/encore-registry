# moradi-2023 · claims-check · run 52753941677

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper tools docs claims; cat claims/moradi-2023.yaml; for f in paper/*.txt; do wc $f; python tools/claims_check.py claims/moradi-2023.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7ccc20-de14-4870-bcb8-15cd17251198/tool-results/b0b1ntr53.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/moradi-2023.yaml"
}
```

```
1	# Claims for Moradi, van den Berg, Mirjebreili, Kosten, Verhoye, Amiri & Keliris (2023), iScience
2	# 26, 107454, "Early classification of Alzheimer's disease phenotype based on hippocampal
3	# electrophysiology in the TgF344-AD rat model". Its data are in OpenNeuro ds004598; the paper
4	# cites version 1.0.0 (doi:10.18112/openneuro.ds004598.v1.0.0).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-30, protocol as stated in docs/protocol.md, reader role.
7	#
8	# Text read: the full text in PubMed Central (PMC10432721, open access JATS, flattened,
9	# paper/10.1016-j.isci.2023.107454.txt), with Results, Discussion, STAR Methods and legends, and
10	# the supplement (PDF, mmc1: Figures S1 to S6, Table S1, Data S1 and Data S2). No PDF of the main
11	# article was supplied, so Figures 1 to 8 were not seen. The bar heights of Figures 4 and 7 are
12	# printed nowhere in the text; those claims rest on the sentences and on Table 1.
13	#
14	# Code read: github.com/Research-lab-KUMS/AD-project at commit
15	# 6a903f192ea7570f01657c8eec7b14195d05e3df, with the outputs saved in its notebooks.
16	# - LFS/MATLAB: preprocessing.m, single_channel_spectrum.m, PSD.m, bar_plot_PSD.m, MI_index.m,
17	#   buz_coupling.m, chronux.m, HVS.m.
18	# - LFS/Python: classification.ipynb, statistics.ipynb, figure.ipynb. They read wt_final.csv and
19	#   tg_final.csv (one row per session), which are not in the repository.
20	# - HFS: Spike_sorting.ipynb, VRD.ipynb, ISI.ipynb. ISI.ipynb computes PySpike's
[... 726 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; for f in paper/*.txt; do wc $f; python tools/claims_check.py claims/moradi-2023.yaml $f; done; grep -n "Reader" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/^## .*Reader/,/^## .*Author/p' docs/protocol.md | cut -c1-600
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 137 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.107454.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.107454.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/Research-lab-KUMS/AD-project code 2>&1 | tail -3; cd code && git log -1 --format=%H && find . -type f -not -path './.git/*' | head -50; cd  grep -n -A12 "^checks:" claims/adams-2017.yaml claims/ali-2023.yaml | head -60; git status --short
```

```
6a903f192ea7570f01657c8eec7b14195d05e3df
./HFS/VRD.ipynb
./HFS/ISI.ipynb
./HFS/.DS_Store
./HFS/Spike_sorting.ipynb
./LFS/Python/classification.ipynb
./LFS/Python/statistics.ipynb
./LFS/Python/figure.ipynb
./LFS/MATLAB/chronux.m
./LFS/MATLAB/PSD.m
./LFS/MATLAB/HVS.m
./LFS/MATLAB/single_channel_spectrum.m
./LFS/MATLAB/bar_plot_PSD.m
./LFS/MATLAB/MI_index.m
./LFS/MATLAB/preprocessing.m
./LFS/MATLAB/run_preprocessing.m
./LFS/MATLAB/buz_coupling.m
./README.md
./.DS_Store
./LICENSE
[... 38 more lines not kept]
```

**Agent**

Now the code.

**Agent calls Bash**

```bash
cd $TMPDIR/code/LFS/MATLAB; for f in *.m; do echo "=== $f"; cat $f; done
```

```
=== HVS.m
rootdir = 'D:\Projects\SpikeSorting\data';
save_path='D:\Projects\SpikeSorting\report\hvs\';
filelist = dir(fullfile(rootdir, '\**\final\**\*.mat'));
hvs_table=table;
for n=1:length(filelist)
    clearvars -except rootdir save_path filelist n hvs_table
    load([filelist(n).folder '\' filelist(n).name])
    data(:,[9,7,14])=[];
    srate=1000;
    % bandpass 6 12hz
    order=3;
    fl=6;
    fh=12;
    wn= [fl fh] / (srate/2);
    type= 'bandpass';
    [b,a]= butter(order,wn,type);
    data_6_12= filtfilt(b,a,data);
    
    % bandpass 1 4hz
[... 709 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb.py <<'E'
import json,sys
for p in sys.argv[1:]:
    print("=====",p)
    for i,c in enumerate(json.load(open(p))['cells']):
        s=''.join(c['source']).strip()
        if s: print(f"--[{i}] {c['cell_type']}\n{s}")
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or o.get('evalue','')
            if t: print("  >>",t[:1200])
E
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py LFS/Python/statistics.ipynb LFS/Python/classification.ipynb | cut -c1-400 | head -700
```

```
===== LFS/Python/statistics.ipynb
--[0] code
import pandas as pd
from scipy.stats import shapiro, kstest ,mannwhitneyu ,sem
from scipy.stats import mannwhitneyu
%config Completer.use_jedi = False
--[1] code
# Loading mean PSD of each mouse
wt=pd.read_csv('D:/Projects/SpikeSorting/matlab_files/wt_final.csv')
tg=pd.read_csv('D:/Projects/SpikeSorting/matlab_files/tg_final.csv')
--[2] code
wt['label']=0
tg['label']=1
--[3] markdown
# Mean
--[4] code
for col in wt.columns[:-2]: # excluding 2 last columns(column name and column label)
    print("Mean of " + col + " Band",end=' : ')
    print(np.mean(wt[col].values))
  >> Mean of Delta Band : 1.2977355328121714
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py LFS/Python/figure.ipynb HFS/Spike_sorting.ipynb | cut -c1-300 | head -600
```

```
===== LFS/Python/figure.ipynb
--[0] code
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
%config Completer.use_jedi = False
--[1] code
# Loading mean PSD of each mouse
wt=pd.read_csv('D:/Projects/SpikeSorting/matlab_files/wt_final.csv')
tg=pd.read_csv('D:/Projects/SpikeSorting/matlab_files/tg_final.csv')
--[2] code
wt['label']=0
tg['label']=1
--[3] code
df=pd.concat([wt,tg],axis=0,ignore_index=True)
names=df['name']
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/VRD.ipynb | cut -c1-400 | head -700
```

```
<persisted-output>
Output too large (31KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7ccc20-de14-4870-bcb8-15cd17251198/tool-results/blsqy4y9k.txt

Preview (first 2KB):
===== HFS/VRD.ipynb
--[0] code
#%% Importing
# import pyspike as spk
import plotly.express as px
import mne
import scipy.io as sio
# Importing Spike Trains
import numpy as np
from elephant.statistics import mean_firing_rate
from elephant.statistics import time_histogram, instantaneous_rate
import matplotlib.pyplot as plt
from IPython import get_ipython
from quantities import ms, s, Hz
from elephant.spike_train_generation import homogeneous_poisson_process, homogeneous_gamma_process
from neo.core import SpikeTrain
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/ISI.ipynb | cut -c1-400 | head -700
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1e7ccc20-de14-4870-bcb8-15cd17251198/tool-results/bkdku67s1.txt

Preview (first 2KB):
===== HFS/ISI.ipynb
--[0] code
import pyspike as spk
import scipy.io as sio
# Importing Spike Trains
import numpy as np
from elephant.statistics import mean_firing_rate
from elephant.statistics import time_histogram, instantaneous_rate
import matplotlib.pyplot as plt
from IPython import get_ipython
from quantities import ms, s, Hz
from elephant.spike_train_generation import homogeneous_poisson_process, homogeneous_gamma_process
from neo.core import SpikeTrain
from scipy.fft import fft, ifft
get_ipython().run_line_magic('matplotlib', 'qt')
--[1] code
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/VRD.ipynb | cut -c1-260 | grep -v loadmat | sed -n '20,420p' | head -c 27000
```

```
from elephant.spike_train_dissimilarity import victor_purpura_distance
--[1] code



--[2] code
TG1_D1N =[]
for i in TG1_D1:
    if i.startswith('i'):
        TG1_D1N.append(TG1_D1[i][0])

TG2_D1N =[]
for i in TG2_D1:
    if i.startswith('i'):
        TG2_D1N.append(TG2_D1[i][0])

TG3_D1N =[]
for i in TG3_D1:
    if i.startswith('i'):
        TG3_D1N.append(TG3_D1[i][0])
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/ISI.ipynb | cut -c1-260 | grep -v loadmat | sed -n '16,420p' | head -c 27000; python3 - <<'E'
try:
  from scipy.stats import mannwhitneyu
except Exception as e: print(e)
from functools import lru_cache
from math import comb
@lru_cache(None)
def c(u,m,n):
    if u<0: return 0
    if m==0 or n==0: return int(u==0)
    return c(u-n,m-1,n)+c(u,m,n-1)
for u in (18,28,4,0): print(u,2*sum(c(k,7,11) for k in range(u+1))/comb(18,7))
E
```

```
--[1] code



--[2] code
TG1_D1N =[]
for i in TG1_D1:
    if i.startswith('i'):
        TG1_D1N.append(TG1_D1[i][0])

TG2_D1N =[]
for i in TG2_D1:
    if i.startswith('i'):
        TG2_D1N.append(TG2_D1[i][0])

TG3_D1N =[]
for i in TG3_D1:
    if i.startswith('i'):
        TG3_D1N.append(TG3_D1[i][0])

[... 392 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/VRD.ipynb | cut -c1-330 | sed -n '/^--\[20\]/,$p' | grep -vE '^assert|^principalComponents_' | head -c 28000
```

```
--[20] code
--[21] code
W3D1 = len(spiketrain_WT3_D1_list)
W4D1 = len(spiketrain_WT4_D1_list)
W5D1 = len(spiketrain_WT5_D1_list)
W6D1 = len(spiketrain_WT6_D1_list)
W4D2 = len(spiketrain_WT4_D2_list)
W5D2 = len(spiketrain_WT5_D2_list)
W6D2 = len(spiketrain_WT6_D2_list)
W4D3 = len(spiketrain_WT4_D3_list)
--[22] code
--[23] code
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn import tree

y_pred = []
y_total = []
[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/ISI.ipynb | cut -c1-330 | sed -n '/^--\[18\]/,$p' | grep -vE '^assert|^principalComponents_' | head -c 20000
```

```
--[18] code
W3D1 = len(spiketrain_WT3_D1_list)
W4D1 = len(spiketrain_WT4_D1_list)
W5D1 = len(spiketrain_WT5_D1_list)
W6D1 = len(spiketrain_WT6_D1_list)
W4D2 = len(spiketrain_WT4_D2_list)
W5D2 = len(spiketrain_WT5_D2_list)
W6D2 = len(spiketrain_WT6_D2_list)
W4D3 = len(spiketrain_WT4_D3_list)
--[19] code
--[20] code
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn import tree

count = 0
Acc   = 0
model = RandomForestClassifier()
[... 295 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 https://raw.githubusercontent.com/NeuralEnsemble/elephant/v0.11.2/elephant/spike_train_dissimilarity.py | sed -n '/^def van_rossum/,/^def _/p'; curl -sL -m 60 https://raw.githubusercontent.com/mariomulansky/PySpike/master/pyspike/generic.py | sed -n '/_generic_distance_matrix/,$p'; curl -sL -m 60 https://raw.githubusercontent.com/mariomulansky/PySpike/master/pyspike/spike_sync.py | sed -n '/^def spike_sync_matrix/,/^###/p'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code; python3 -I $TMPDIR/nb.py HFS/ISI.ipynb | grep -A25 "Number of mouse used" | tail -30; python3 -I $TMPDIR/nb.py HFS/ISI.ipynb | grep -E "^ACC|>> ACC"; cd  grep -hiE "SEM.{0,60}toleranc|toleranc.{0,80}SEM" claims/*.yaml | head -30; sed -n 1,110p tools/claims_check.py; grep -nE "—|\brather\b" claims/moradi-2023.yaml
```

```
print('Number of mouse used:',count)
print(Acc / count)
  >> ACC for TG1_D1 is:  1.0
ACC for TG2_D1 is:  0.5714285714285714
ACC for TG3_D1 is:  1.0
ACC for TG4_D1 is:  1.0
ACC for TG5_D1 is:  1.0
ACC for TG2_D2 is:  0.8
ACC for TG3_D2 is:  0.0
ACC for TG4_D2 is:  1.0
ACC for TG5_D2 is:  1.0
ACC for TG2_D3 is:  0.6666666666666666
ACC for WT4_D1 is:  0.5
ACC for WT5_D1 is:  1.0
ACC for WT6_D1 is:  0.6666666666666666
ACC for WT4_D2 is:  1.0
ACC for WT5_D2 is:  0.0
ACC for WT6_D2 is:  0.4
ACC for WT4_D3 is:  0.5
Number of mouse used: 17
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re
p='claims/moradi-2023.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''#   each genotype. The RF result is also shown for other random states.
''','''#   each genotype. The RF result is also shown for other random states. The Methods name the scheme
#   "leave-one-subject-out" but define a fold as one recording session; leaving out all sessions of
#   a rat together is shown as a variant, here and in (E).
''')
r('''#   threshold of 4 but does not pass it to the sorter). The sorter's version and other settings
#   are not given.
''','''#   threshold of 4 but does not pass it to the sorter). The sorter's version and other settings
#   are not given. VRD.ipynb and ISI.ipynb read spikes exported from Tridesclous project folders,
#   not the output of Spike_sorting.ipynb, so the run behind the paper's units is not in the code.
''')
r('''#   Every claim that uses VR-d names these as "the three readings of tau".
''','''#   Every claim that uses VR-d names these as "the three readings of tau".
#   The code departs from Data S2 in two distances, shown as variants under the protocol's rule that
#   the Methods come first. VR-d: Data S2 prints the integral of the squared difference over tau with
#   no square root; VRD.ipynb calls elephant's van_rossum_distance, which returns the square root.
#   ES-d: Data S2 prints 1 - (c(m|n) + c(n|m)) / sqrt(N_m N_n), a distance; ISI.ipynb uses PySpike's
#   spike_sync_matrix, a similarity with its own normalization, and sets missing values to 0 (the
#   Methods text also says that ES-d "measures similarity instead of dissimilarity").
''')
r('''# is printed as 90.09, where 10 of 11 sessions is 90.91.
#
# Tolerances are 10% of the reported value. The printed SEMs are spreads between sessions, not the
# uncertainty of recomputing the same sessions, so they are not used as tolerances.
''','''# is printed as 90.09, where 10 of 11 sessions is 90.91. The HFS total in Table 1 (91.70) is higher
# than both genotype accuracies beside it (87.90 and 85.71), which no average of the two can be. The
# Methods give the spreads as SEM; the Figure 3 legend calls those of its plots standard deviations.
#
# Tolerances. For a mean printed with a spread (band powers, modulation indices), that spread, as the
# protocol asks. The one exception is theta power in TG, whose printed spread of 1.2 repeats the mean
# and is taken as a misprint; 0.18 is used, the SEM saved in statistics.ipynb. Every other
# tolerance is 10% of the reported value, since the paper gives no uncertainty for it.
''')
for q,v,o,n in [('delta power, WT','1.29','0.129','0.03'),('delta power, TG','1.09','0.109','0.08'),
 ('theta power, WT','1.39','0.139','0.19'),('theta power, TG','1.2','0.12','0.18'),
 ('slow gamma power, WT','0.13','0.013','0.008'),('slow gamma power, TG','0.075','0.0075','0.008'),
 ('fast gamma power, WT','0.048','0.0048','0.0024'),('fast gamma power, TG','0.023','0.0023','0.0026'),
 ('theta to fast gamma, WT','11.173','1.1173','0.7218'),('theta to fast gamma, TG','6.1287','0.61287','0.7508'),
 ('theta to slow gamma, WT','9.3609','0.93609','1.0717'),('theta to slow gamma, TG','4.2137','0.42137','0.5085')]:
    r(f'{q}\n    value: {v}\n    tolerance: {o}\n',f'{q}\n    value: {v}\n    tolerance: {n}\n')
r('''  quote: when the slow and fast gamma oscillations were considered, it was immediately apparent that
''','''  quote: no apparent difference among TG and WT rats when the delta and theta frequency bands were
    considered with the samples of the two groups close to each other and a high degree of overlap
    between the distributions ... when the slow and fast gamma oscillations were considered, it was immediately apparent that
''')
r('''scaled by group size, as pairplot draws them. Reproduced when, under both readings, slow gamma
    and fast gamma each have a smaller overlap than delta and than theta; partially reproduced
    when only one gamma band does; not reproduced when neither does.
''','''scaled by group size, as pairplot draws them. For a reading, reproduced when slow gamma and
    fast gamma each have a smaller overlap than delta and than theta, partially reproduced when
    only one gamma band does, not reproduced when neither does. The outcome is the one both
    readings give; if they differ, the author adopts one as an assumption.
''')
r('''    The raw index is the length of the mean of amplitude times exp(i phase). It is z-scored by the
    mean and SD of 200 surrogates, in which the amplitude is rotated by a random lag of at least 1 s
    and at most the length less 1 s. The session's''','''    The raw index is the length of the mean of amplitude times exp(i phase). It is z-scored by the
    mean and SD of 200 surrogates, in which the amplitude is rotated by a random lag of at least 1 s
    and at most the length less 1 s (MI_index.m). MI_index.m saves the absolute value of the z-score,
    so a channel below its surrogates counts as positive; the Methods' formula is signed. The
    signed value is used and the absolute one is shown as a variant. The session's''')
r('''phase of theta, and this gamma is attenuated in TG rats.''','''phase of theta, and slow and fast gamma seem to be attenuated in TG rats.''')
r('''    each session. The recording's polarity''','''    each session. The outcome is the one both readings give; if they differ, the author adopts one
    as an assumption. The recording's polarity''')
r('''    holds only in part; not reproduced otherwise. Level-one predictions''','''    holds only in part; not reproduced otherwise. Table 1 also prints 100 for the stacked model's
    precision and recall, which follow from the accuracies and are reported. Level-one predictions''')
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-30
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, tolerances, and the six claims on band power and modulation index (fig2-delta-no-difference, fig2-theta-no-difference, fig2-slow-gamma-reduced, fig2-fast-gamma-reduced, fig3c-fast-gamma-mi-reduced, fig3c-slow-gamma-mi-reduced). The file used 10% and set the printed spreads aside; the protocol asks for the paper's stated spread where there is one. The twelve tolerances are now the printed spreads. For theta in TG the printed 1.2 repeats the mean, so 0.18 is used, the SEM saved in statistics.ipynb.
  - Header (C). Added that the Methods call the scheme leave-one-subject-out while defining a fold as one recording session; leaving out a whole rat is now a named variant.
  - Header (D). Added that VRD.ipynb and ISI.ipynb read spikes exported from Tridesclous folders, not the output of Spike_sorting.ipynb.
  - Header (E). Added two departures of the code from Data S2 that the file did not mention, as variants. elephant's van_rossum_distance returns a square root that Data S2 does not print, and PySpike's spike_sync_matrix is a similarity with its own normalization where Data S2 defines a distance.
  - Header, disagreements in the paper. Added that the HFS total of 91.70 in Table 1 is above both genotype accuracies, and that the Figure 3 legend says standard deviation where the Methods say SEM.
  - fig1-gamma-separates-groups. The quote covered only gamma; added the sentence on delta and theta, which the statement also reports. The criterion gave no outcome for the case where the two readings of overlap disagree; it now does.
  - fig3c-fast-gamma-mi-reduced (and the slow gamma claim, which uses its method). Added that MI_index.m saves the absolute value of the z-score while the Methods' formula is signed; signed is the main result, absolute a variant.
  - fig3b-gamma-phase. The statement said gamma is attenuated in TG; the paper says it seems to be. Reworded. The criterion now says what happens when its two readings disagree.
  - table1-stacked-perfect. Added that Table 1 also prints precision and recall of 100, which follow from the accuracies.
  - Open. The time constant of the van Rossum distance has no unit in Data S2 and another value in the code; three readings are kept.
  - Open. The sorter's version and settings are not given and the spike trains are not deposited with the code, so every spike-train claim rests on a new sorting.
  - Open. The paper gives two HFS totals, 80.23 in the Results and 91.70 in Table 1; nothing in it settles which is right, and either may be matched.
  - Open. How the stacked model was tested, and which session per rat and which k gave Figure S5, are in neither the paper nor the code; the readings are in the criteria.
  - Open. The margins for "close to chance", "similar" and "comparable" (10 percentage points) and the measures for findings judged by eye (Figures 1, 5 and 6) are the file's assumptions, named as such; the paper gives none.
  - Open. The PDF of the main article was not supplied, so Figures 1 to 8 were not checked by eye.
'''
open(p,'w').write(s)
E
python3 $TMPDIR/fix.py && python tools/claims_check.py claims/moradi-2023.yaml paper/*.txt
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/moradi-2023.yaml'))
print(len(d['claims']),d['checks'][0]['ready'],[type(x).__name__ for x in d['checks'][0]['changes']])
for c in d['claims']:
  if c['id'].startswith(('fig2','fig3c')): print(c['id'],[(e['value'],e['tolerance']) for e in c.get('expected',[])])
E
grep -nE "—|\brather\b" claims/moradi-2023.yaml; git diff --stat; git diff | grep '^-' | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/moradi-2023.yaml: 28 claims, 27 quotes, 7 statistical values, 0 problems`, both before and after my edits.

I checked every claim against the text, the supplement (figures included) and the authors' code at the cited commit. The file is **ready** for an attempt. All the main findings have a claim, no claim comes from outside this paper, and no ids changed.

**Changes, by claim**
- **Four `fig2` band-power claims and two `fig3c` modulation-index claims:** tolerances were 10%. They are now the paper's printed spreads, as the protocol asks. This tightens some a lot, such as delta in WT from 0.129 to 0.03. The printed spread for theta in TG (1.2) repeats the mean, so I used 0.18, from the authors' notebook.
- **`fig1-gamma-separates-groups`:** the quote now also covers delta and theta. The criterion says what happens if the two overlap readings disagree.
- **`fig3b-gamma-phase`:** "is attenuated" is now "seem to be attenuated", as in the paper. The criterion has a rule for when its readings disagree.
- **`fig3c` claims:** the code saves the absolute z-score, while the Methods' formula is signed. The signed value decides, and the absolute value is a variant.
- **`table1-stacked-perfect`:** now notes the printed precision and recall of 100.
- **Shared methods in the header:**
  - Leaving out a whole rat is a variant, because the Methods say "leave-one-subject-out" but define folds by session.
  - The code's van Rossum distance (square root) and event synchronization (a similarity) differ from Data S2, and are now variants.
  - The code reads its spikes from a sorting run that is not in the repository.
- **Contradictions in the paper, now listed in the header:**
  - The spike-based total of 91.70% in Table 1 is higher than both genotype accuracies.
  - The Figure 3 legend says SD where the Methods say SEM.

**Still open**
- The van Rossum time constant has no unit in Data S2 and a different value in the code, so three readings are kept.
- The sorter version, its settings and the spike trains are not available, so every spike-based claim rests on a new sorting.
- The paper gives two totals for the spike-based model, 80.23% and 91.70%. Either may be matched.
- The paper and code do not say how the stacked model was tested, or which sessions and k gave Figure S5.
- The margins for "close to chance", "similar" and "comparable", and the measures for findings judged by eye, are the file's own assumptions and are labelled so.
- No PDF of the main article was supplied, so Figures 1 to 8 were not checked by eye.

## End of run

21 turns, 2 minutes, $1.76 at API prices, result: success.
