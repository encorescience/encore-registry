# moradi-2023 · claims · run 52749022128

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 375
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
[... 355 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.107454.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the supplement and the paper's code.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; python -c "import pypdf" ; python -c "import fitz"; pdftotext -layout paper/*.pdf $TMPDIR/s.txt && cat $TMPDIR/s.txt; cat papers/datasets/moradi-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone https://github.com/Research-lab-KUMS/AD-project code 2>&1 | tail -3; cd code && git log | head -20 && git ls-files | head -100 && du -sh .
```

```
Cloning into 'code'...
commit 6a903f192ea7570f01657c8eec7b14195d05e3df
Author: Research-lab-KUMS <41107170+Research-lab-KUMS@users.noreply.github.com>
Date:   Thu Jun 15 09:17:29 2023 +0330

    Update README.md

commit 1283890f38ce7970fa4e71d3f6077ced9a36b518
Author: https://github.com/mariomulansky/PySpike.git <62336594+farazmoradi@users.noreply.github.com>
Date:   Sun Apr 23 19:58:53 2023 -0400

    update

commit 5f26175e7f72d37a811e3876c74e89b56b507df3
Author: https://github.com/mariomulansky/PySpike.git <62336594+farazmoradi@users.noreply.github.com>
Date:   Sun Apr 23 19:03:05 2023 -0400

    name update

commit f69dcdd034d66659debc2606a3087adf6087cf62
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.isci.2023.107454.supp-mmc1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat README.md; for f in LFS/MATLAB/*.m; do echo "=== $f"; cat "$f"; done
```

```
# AD-project
## Detection of Alzheimer´s Disease Phenotype using Machine Learning Classifiers and early Electrophysiological Aberrations in the Hippocampus of the TgF344-AD Rat Model
=== LFS/MATLAB/HVS.m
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
[... 711 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > nb.py <<'E'
import json,sys
for p in sys.argv[1:]:
    print("=====",p)
    for i,c in enumerate(json.load(open(p))["cells"]):
        print(f"--[{i}] {c['cell_type']}"); print("".join(c["source"])[:6000])
        for o in c.get("outputs",[]):
            t="".join(o.get("text",[])) or "".join(o.get("data",{}).get("text/plain",[])) or str(o.get("evalue",""))
            print("  >>",t[:1800])
E
python -I nb.py code/LFS/Python/*.ipynb
```

```
===== code/LFS/Python/classification.ipynb
--[0] code
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import LeaveOneOut
--[1] code
def knn(df):
    data=df.to_numpy()
    X=data[:,:-1]
    y=data[:,-1]
    loo = LeaveOneOut()
    ture_preds=0
    miss_classified_index=[]
    all_y=[]
    all_probs=[]
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -I nb.py code/HFS/*.ipynb
```

```
<persisted-output>
Output too large (51.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24d97c1-c2ed-4c9a-b8b1-2ab60998f241/tool-results/b8k9tt1mz.txt

Preview (first 2KB):
===== code/HFS/ISI.ipynb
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
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -I nb.py code/HFS/*.ipynb > hfs.txt; wc hfs.txt; cut -c1-400 hfs.txt | sed -n '40,420p'
```

```
1334  4093 52853 hfs.txt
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

TG4_D1N =[]
for i in TG4_D1:
    if i.startswith('i'):
        TG4_D1N.append(TG4_D1[i][0])

[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cut -c1-400 hfs.txt | sed -n '420,1300p'
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24d97c1-c2ed-4c9a-b8b1-2ab60998f241/tool-results/b62gvt3bi.txt

Preview (first 2KB):
T3D2 = len(spiketrain_TG3_D2_list)
T4D2 = len(spiketrain_TG4_D2_list)
T5D2 = len(spiketrain_TG5_D2_list)
T2D3 = len(spiketrain_TG2_D3_list)
T3D3 = len(spiketrain_TG3_D3_list)
--[17] code
principalComponents_TG1_D1 = principalComponents_TG[0:T1D1,:]
assert T1D1==principalComponents_TG1_D1.shape[0]
principalComponents_TG2_D1 = principalComponents_TG[T1D1:T1D1+T2D1,:]
assert T2D1==principalComponents_TG2_D1.shape[0]
principalComponents_TG3_D1 = principalComponents_TG[T1D1+T2D1:T1D1+T2D1+T3D1,:]
assert T3D1==principalComponents_TG3_D1.shape[0]
principalComponents_TG4_D1 = principalComponents_TG[T1D1+T2D1+T3D1:T1D1+T2D1+T3D1+T4D1,:]
assert T4D1==principalComponents_TG4_D1.shape[0]
principalComponents_TG5_D1 = principalComponents_TG[T1D1+T2D1+T3D1+T4D1:T1D1+T2D1+T3D1+T4D1+T5D1:]
assert T5D1==principalComponents_TG5_D1.shape[0]
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
try:
    import scipy.stats as s
    import itertools
    from scipy.stats._mannwhitneyu import _mwu_state
except Exception as e: print(e)
from functools import lru_cache
from math import comb
@lru_cache(None)
def f(m,n,u):
    if u<0: return 0
    if m==0 or n==0: return int(u==0)
    return f(m-1,n,u-n)+f(m,n-1,u)
for u in (18,24,25,28,29,4,0,5): print(u, 2*sum(f(7,11,k) for k in range(u+1))/comb(18,7))
E
```

```
No module named 'scipy'
18 0.06925590749120161
24 0.2109100050276521
25 0.24629210658622425
28 0.37493715434891906
29 0.42515082956259426
4 0.0007541478129713424
0 6.284565108094519e-05
5 0.0011940673705379589
```

**Agent calls Bash**

```bash
cd $TMPDIR && cut -c1-300 hfs.txt | sed -n '455,760p' | grep -v 'principalComponents_[TW][GT][0-9]_D[0-9].*=\|^assert'
```

```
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
for i in range(19):
     if i ==0:
          X_test  = principalComponents_TG1_D1
          if X_test.shape[0] != 0:
               count += 1
               y_test  = np.zeros(X_test.shape[0])
               X1      = np.concatenate((principalComponents_TG2_D1,principalComponents_TG3_D1,principalComponents_TG4_D1,principalComponents_TG5_D1,principalComponents_TG2_D2,principalComponents_TG3_D2,
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && cut -c1-300 hfs.txt | sed -n '760,1334p' | grep -v 'principalComponents_[TW][GT][0-9]_D[0-9] =\|^assert\|sio.loadmat\|^ *if i.startswith\|_D.N.append\|^for i in range(len(\|^ *TG = list\|^ *WT = list\|_list = \[\]\|_list.append\|^ *if len' | head -420
```

```
--[3] code
WT4_D1N =[]
for i in WT4_D1:

WT5_D1N =[]
for i in WT5_D1:

WT6_D1N =[]
for i in WT6_D1:

WT4_D2N =[]
for i in WT4_D2:

WT5_D2N =[]
for i in WT5_D2:

WT6_D2N =[]
for i in WT6_D2:

WT4_D3N =[]
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "TG = list\|WT = list\|if len(\|tau" hfs.txt | cut -c1-200 | sed -n '1,200p' | sort -k2 -u | head -60; sed -n '1285,1334p' hfs.txt | cut -c1-300; python -I - <<'E'
import json
for f in ("ISI","VRD"):
    for i,c in enumerate(json.load(open(f"code/HFS/{f}.ipynb"))["cells"]):
        s="".join(c["source"])
        if "KNeigh" in s: print(f,i,len(s)); print(s[-1500:])
E
```

```
933:#      TG = list(TG1_D2[i] / 10000)
907:#      WT = list(WT3_D1[i] / 10000)
934:#      if len(TG) > threshold_spike and len(TG) < threshold_spike_2:
908:#      if len(WT) > threshold_spike and len(WT) < threshold_spike_2:
212:     TG = list(TG1_D1[i] )
877:     TG = list(TG1_D1[i] / 10000)
218:     TG = list(TG2_D1[i] )
883:     TG = list(TG2_D1[i] / 10000)
264:     TG = list(TG2_D2[i] )
939:     TG = list(TG2_D2[i] / 10000)
308:     TG = list(TG2_D3[i] )
986:     TG = list(TG2_D3[i] / 10000)
224:     TG = list(TG3_D1[i] )
889:     TG = list(TG3_D1[i] / 10000)
270:     TG = list(TG3_D2[i] )
945:     TG = list(TG3_D2[i] / 10000)
314:     TG = list(TG3_D3[i] )
992:     TG = list(TG3_D3[i] / 10000)
230:     TG = list(TG4_D1[i] )
895:     TG = list(TG4_D1[i] / 10000)
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p img && python -I - <<'E'
import json,base64
for f in ("LFS/Python/figure","HFS/ISI","HFS/VRD"):
    for i,c in enumerate(json.load(open(f"code/{f}.ipynb"))["cells"]):
        for j,o in enumerate(c.get("outputs",[])):
            d=o.get("data",{})
            if "image/png" in d:
                p=f"img/{f.replace('/','_')}_{i}_{j}.png"; open(p,"wb").write(base64.b64decode(d["image/png"])); print(p)
E
pwd; ls claims 2>/dev/null; ls paper; cd  grep -ln "leave-one\|LOSO\|random forest" claims/*.yaml | head
```

```
img/LFS_Python_figure_5_0.png
img/LFS_Python_figure_9_0.png
/tmp/claude-1001
10.1016-j.isci.2023.107454.supp-mmc1.pdf
10.1016-j.isci.2023.107454.txt
claims/adams-2017.yaml
claims/anjum-2024.yaml
claims/arsenault-2019.yaml
claims/balakrishnan-2025.yaml
claims/berg-2020.yaml
claims/boran-2019.yaml
claims/boran-2022.yaml
claims/brezovec-2022.yaml
claims/chandak-2023.yaml
claims/chartrand-2023.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/LFS_Python_figure_9_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/LFS_Python_figure_5_0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
head -60 claims/zutshi*.yaml claims/bender-2026.yaml 2>/dev/null | cut -c1-200 | head -90; grep -n "openneuro" docs/archives.md | head
```

```
==> claims/bender-2026.yaml <==
# Claims for Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore & Vrabec (2026), IEEE Trans Neural
# Syst Rehabil Eng, "Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve
# Modulation in Rat Model". Its data are in SPARC dataset 655 (doi:10.26275/5cwo-mkpz).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access full text in Europe PMC (PMC13021142, JATS flattened,
# paper/10.1109-tnsre.2026.3663907.txt), with Methods, Results, Discussion and figure legends.
# The paper cites no supplement. No PDF was supplied, so the figures were not seen; claims rest
# on the text and the legends. The displayed equations (heart rate error, controller output) are
# missing from the text; no criterion needs them.
#
# Code: the paper links no analysis code. Metrics were calculated in Spike2 v10 (CED) and
# statistics in JMP Pro 18; the controller was custom LabVIEW 2024 software. The paper names
# COSMIIC.org as the source of the stimulator; its public repositories
# (github.com/COSMIIC-Community), listed by name and description on 2026-12-26, show hardware,
# firmware and documentation, and none described as this controller or this analysis. No
# criterion takes a detail from code. The archive's record also names a protocol
# (doi:10.17504/protocols.io.8epv5yo56l1b/v1). The paper does not cite it and it was not read.
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/moradi-2023.yaml <<'E'
# Claims for Moradi, van den Berg, Mirjebreili, Kosten, Verhoye, Amiri & Keliris (2023), iScience
# 26, 107454, "Early classification of Alzheimer's disease phenotype based on hippocampal
# electrophysiology in the TgF344-AD rat model". Its data are in OpenNeuro ds004598; the paper
# cites version 1.0.0 (doi:10.18112/openneuro.ds004598.v1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the full text in PubMed Central (PMC10432721, open access JATS, flattened,
# paper/10.1016-j.isci.2023.107454.txt), with Results, Discussion, STAR Methods and legends, and
# the supplement (PDF, mmc1: Figures S1 to S6, Table S1, Data S1 and Data S2). No PDF of the main
# article was supplied, so Figures 1 to 8 were not seen. The bar heights of Figures 4 and 7 are
# printed nowhere in the text; those claims rest on the sentences and on Table 1.
#
# Code read: github.com/Research-lab-KUMS/AD-project at commit
# 6a903f192ea7570f01657c8eec7b14195d05e3df, with the outputs saved in its notebooks.
# - LFS/MATLAB: preprocessing.m, single_channel_spectrum.m, PSD.m, bar_plot_PSD.m, MI_index.m,
#   buz_coupling.m, chronux.m, HVS.m.
# - LFS/Python: classification.ipynb, statistics.ipynb, figure.ipynb. They read wt_final.csv and
#   tg_final.csv (one row per session), which are not in the repository.
# - HFS: Spike_sorting.ipynb, VRD.ipynb, ISI.ipynb. ISI.ipynb computes PySpike's
#   spike_sync_matrix (event synchronization) in variables named ISI; no code for the ISI
#   distance is there.
# - Not in the code: the stacked model, the phase plot of Figure 3B, the choice of one session
#   per rat for Figures S4 to S6, and the spike trains.
#
# Data the paper used. Male rats, 6 months old, 5 TgF344-AD (TG) and 4 wild-type (WT) littermates,
# with a 16-channel laminar silicon probe (100 um spacing) in the right dorsal hippocampus and
# two neck EMG wires, recorded wirelessly at 10 kHz while moving freely on a linear track, on two
# or three days. 14 intracranial and 2 EMG channels were recorded. The three intracranial
# channels outside the hippocampus were dropped, leaving 11. In the code the EDF has 17 columns;
# columns 5, 11 and 17 (EMG and WIFI) are removed, then channels 7, 9 and 14 of the remaining 14.
# Of 20 sessions, WT3_D1 and TG1_D2 were excluded for noise and saturation. The 18 analysed
# (Table S1), with duration in s and units found by the sorter:
#   TG1 D1 1624, 4; TG2 D1 1488, 8; TG3 D1 1821, 2; TG4 D1 1563, 2; TG5 D1 1140, 1;
#   TG2 D2 1720, 7; TG3 D2 1801, 2; TG4 D2 1668, 3; TG5 D2 1592, 2; TG2 D3 1801, 3;
#   TG3 D3 1610, 2; WT4 D1 1049, 2; WT5 D1 1506, 2; WT6 D1 1417, 3; WT4 D2 1590, 2;
#   WT5 D2 1528, 3; WT6 D2 1575, 5; WT4 D3 1416, 2.
# So 11 TG sessions from 5 rats and 7 WT sessions from 3 rats. Mean duration (Methods) is 1620.72 s
# for TG and 1440.14 s for WT, which Table S1 gives too. The unit of every test is the session.
#
# METHODS SHARED BY THE CRITERIA, which name them by letter.
#
# (A) Band power of a session. First and last 60 s removed; 3rd-order Butterworth band-pass 0.1 to
#   300 Hz applied forward and backward; downsampled to 1000 Hz (Methods, Preprocessing of LFP
#   signals; preprocessing.m). Per channel, Welch PSD with a 2 s window (Methods, Power spectrum
#   analysis), Hann, 500 samples of overlap, 100000-point FFT (single_channel_spectrum.m), divided
#   by its mean from 0.5 to 1 Hz (Methods; bar_plot_PSD.m). A band's power is the mean of the
#   normalized PSD in the band, edges included (bar_plot_PSD.m); delta 1 to 4, theta 4 to 12,
#   slow gamma 30 to 50, fast gamma 50 to 100 Hz (Methods). The session's value is the mean over
#   the 11 channels. The code that averages channels into the session table is not in the
#   repository; bar_plot_PSD.m averages channels in the same way. The Discussion once gives slow
#   gamma as 25 to 50 Hz; the Methods, Results and code all have 30 to 50 Hz.
#
# (B) Group test. Two-sided Mann-Whitney U test on session values, 7 WT against 11 TG
#   (Quantification and statistical analysis; Results). The printed p-values for delta (0.069) and
#   theta (0.375) are those of the exact two-sided test at U = 18 and U = 28, the U values saved in
#   statistics.ipynb, so the exact test is used. That notebook itself prints p-values half as
#   large (delta 0.035, theta 0.183), which are one-sided; they are shown as a variant.
#
# (C) LFS classifiers. Input is the session table of (A), 18 rows. Leave-one-session-out
#   cross-validation (Methods, Machine learning classifiers, "the number of folds is equal to the
#   number of recording samples"; LeaveOneOut in classification.ipynb). RF with scikit-learn
#   defaults and 100 trees; SVM with defaults and an rbf kernel; k-NN with k = 5 (Methods).
#   Features standardized on the training sessions for SVM and k-NN and not for RF, and random
#   state 0 (classification.ipynb; the Methods are silent). The code departs from the Methods in
#   two places, shown as variants: RF with the entropy criterion, and LinearSVC in place of the rbf
#   SVM. Accuracy is the percentage of sessions classified correctly, over all sessions and within
#   each genotype. The RF result is also shown for other random states.
#
# (D) Spike trains. Band-pass 300 to 4900 Hz and common average reference, then Tridesclous through
#   SpikeInterface, detection threshold 4 MAD, no manual curation (Methods, Spike sorting and unit
#   extraction), on the 11 hippocampal channels (Methods, Preprocessing of LFP signals), negative
#   peaks (Spike_sorting.ipynb). Spikes from 60 s to 960 s are kept (truncate() in VRD.ipynb and
#   ISI.ipynb; Methods, "for 900 s of recordings"), then units with more than 600 and fewer than
#   360000 spikes (Methods and code). Variants from Spike_sorting.ipynb: 14 channels, high-pass at
#   300 Hz only before the sorter, and the sorter's default parameters (the notebook sets a
#   threshold of 4 but does not pass it to the sorter). The sorter's version and other settings
#   are not given.
#
# (E) HFS features and classifiers. For each genotype apart, the matrix of distances between all
#   its units, pooled over sessions, is reduced by PCA to three components, so that a unit's
#   features come from the units of its own genotype (Data S1, N_TG x N_TG and N_WT x N_WT to
#   N_TG x 3 and N_WT x 3; VRD.ipynb and ISI.ipynb fit the PCA on each group). This lets the
#   genotype into the features before any cross-validation. A PCA of one matrix over the units of
#   both genotypes is shown as a variant and does not decide an outcome. Distances are those of
#   Data S2: van Rossum (VR-d), inter-spike interval (ISI-d) and event synchronization (ES-d). RF
#   (defaults, 100 trees), SVM (defaults, rbf) and k-NN (k = 5) as in the Methods, with no
#   scaling (VRD.ipynb). Each fold leaves out all units of one session (Methods; VRD.ipynb). A
#   session's score is the fraction of its units classified correctly, and an accuracy is the mean
#   over sessions (VRD.ipynb), over all sessions for the total and within a genotype for TG or WT.
#   The random state of the RF is not set in the HFS code; 0 is used, as in the LFS code, and the
#   spread over other states is shown. In some folds the code repeats one session and omits
#   another in training; that is taken as a slip and not followed.
#   Open, the VR-d time constant. Readings: (a) 0.05 s, from Data S2, which prints 0.05 with no
#   unit; (b) 10 s, what VRD.ipynb computes, since it gives spike times in seconds the label ms and
#   sets tau to 10 ms; (c) 10 ms, the value VRD.ipynb writes.
#   Every claim that uses VR-d names these as "the three readings of tau".
#
# Other details left open, with the readings in the criteria: how "substantial separation",
# "similar", "comparable" and "close to chance" are judged; the stretch of recording for the
# modulation index; the sessions and k of the six-rat control; the training set of the feature
# importance; how the stacked model was cross-validated.
#
# The paper disagrees with itself in these places. The HFS total accuracy is 80.23% in the Results
# and 91.70% in Table 1. The Methods give the unit counts of WT and TG the wrong way round against
# Table S1. The MI effect is p < 0.001 in the Results and p < 0.01 in the Figure 3 legend. The
# spread of theta power in TG is printed as 1.2, where statistics.ipynb has 0.18. LFS accuracy in TG
# is printed as 90.09, where 10 of 11 sessions is 90.91.
#
# Tolerances are 10% of the reported value. The printed SEMs are spreads between sessions, not the
# uncertainty of recomputing the same sessions, so they are not used as tolerances.
#
# Left out: Figure 2B (time-frequency plots, no finding stated apart from Figure 2A and 2C); the
# detection of high-voltage spindles (a method with no result reported); Figure S3 (example
# correlograms); Figure S6 (VR-d features of six rats, no finding stated in words).
schema_version: 2
paper: doi:10.1016/j.isci.2023.107454
claims:
- id: fig1-gamma-separates-groups
  statement: Across recording sessions the distributions of normalized slow and fast gamma power
    are substantially separated between TG and WT rats, while those of delta and theta power
    overlap to a high degree.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 1; Figure 1
  quote: when the slow and fast gamma oscillations were considered, it was immediately apparent that
    the separation between the distributions of PSD values across the two groups was substantial
  criterion: >-
    Session band powers as in (A). The paper judges the overlap by eye on the univariate
    distributions of Figure 1, which figure.ipynb draws as kernel densities with the defaults of
    seaborn's pairplot. The measure of overlap is open. Here it is the area shared by the two
    groups' kernel densities, read (a) with each density of area 1, or (b) with the densities
    scaled by group size, as pairplot draws them. Reproduced when, under both readings, slow gamma
    and fast gamma each have a smaller overlap than delta and than theta; partially reproduced
    when only one gamma band does; not reproduced when neither does.
- id: fig2-broadband-trend
  statement: TG animals show a general trend of reduced normalized power across the spectrum.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 2; Figure 2A and 2C
  quote: A general trend of broadband reduced power was observed in the TG animals.
  criterion: >-
    Session band powers as in (A). The paper gives no test for the trend; its evidence is the four
    band means (Results; Figure 2C) and the mean spectra (Figure 2A). Reproduced when the TG mean
    is below the WT mean in all four bands; partially reproduced when it is in three; not
    reproduced otherwise. The share of frequencies from 1 to 100 Hz at which the TG group mean
    spectrum (mean over channels and sessions, PSD.m) lies below the WT one is reported.
- id: fig2-delta-no-difference
  statement: Average normalized delta power (1 to 4 Hz) does not differ significantly between WT
    (1.29) and TG (1.09) sessions.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 2; Figure 2C
  quote: "We found no significant differences in the average normalized power for delta and theta
    oscillations (Delta; WT: 1.29 ± 0.03; TG: 1.09 ± 0.08; p = 0.069"
  statistics:
  - test: Mann-Whitney U test
    p: 0.069
    n: 7 WT and 11 TG recording sessions
  expected:
  - quantity: mean normalized delta power, WT
    value: 1.29
    tolerance: 0.129
  - quantity: mean normalized delta power, TG
    value: 1.09
    tolerance: 0.109
  criterion: >-
    Session delta power as in (A), tested as in (B) at 0.05 (the paper calls 0.069 not
    significant). A claim of absence, judged on that test. Not reproduced when p < 0.05. When p is
    0.05 or more, reproduced if both means are within tolerance and partially reproduced if not.
    The size of the difference is given either way.
- id: fig2-theta-no-difference
  statement: Average normalized theta power (4 to 12 Hz) does not differ significantly between WT
    (1.39) and TG (1.2) sessions.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 2; Figure 2C
  quote: "We found no significant differences in the average normalized power for delta and theta
    oscillations ... Theta; WT: 1.39 ± 0.19; TG: 1.2 ± 1.2; p = 0.375"
  statistics:
  - test: Mann-Whitney U test
    p: 0.375
    n: 7 WT and 11 TG recording sessions
  expected:
  - quantity: mean normalized theta power, WT
    value: 1.39
    tolerance: 0.139
  - quantity: mean normalized theta power, TG
    value: 1.2
    tolerance: 0.12
  criterion: >-
    Session theta power as in (A), tested as in (B) at 0.05. A claim of absence, judged on that
    test. Not reproduced when p < 0.05. When p is 0.05 or more, reproduced if both means are
    within tolerance and partially reproduced if not. The size of the difference is given either
    way.
- id: fig2-slow-gamma-reduced
  statement: Average normalized slow gamma power (30 to 50 Hz) is significantly lower in TG (0.075)
    than in WT (0.13) sessions.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 2; Figure 2C
  quote: "for both slow (30–50 Hz) and fast (50–100 Hz) gamma oscillations a significant reduction in
    the average PSD was observed (Slow gamma; WT: 0.13 ± 0.008; TG: 0.075 ± 0.008; p < 0.001"
  statistics:
  - test: Mann-Whitney U test
    p: 0.001
    p_relation: "<"
    n: 7 WT and 11 TG recording sessions
  expected:
  - quantity: mean normalized slow gamma power, WT
    value: 0.13
    tolerance: 0.013
  - quantity: mean normalized slow gamma power, TG
    value: 0.075
    tolerance: 0.0075
  criterion: >-
    Session slow gamma power as in (A), tested as in (B). Reproduced when TG is lower with
    p < 0.05 and both means are within tolerance; partially reproduced when TG is significantly
    lower but a mean is outside its tolerance; not reproduced otherwise. Whether p is also below
    the printed bound of 0.001 is reported.
- id: fig2-fast-gamma-reduced
  statement: Average normalized fast gamma power (50 to 100 Hz) is significantly lower in TG (0.023)
    than in WT (0.048) sessions.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 2; Figure 2C
  quote: "a significant reduction in the average PSD was observed ... Fast gamma; WT: 0.048 ± 0.0024;
    TG: 0.023 ± 0.0026; p < 0.001"
  statistics:
  - test: Mann-Whitney U test
    p: 0.001
    p_relation: "<"
    n: 7 WT and 11 TG recording sessions
  expected:
  - quantity: mean normalized fast gamma power, WT
    value: 0.048
    tolerance: 0.0048
  - quantity: mean normalized fast gamma power, TG
    value: 0.023
    tolerance: 0.0023
  criterion: >-
    Session fast gamma power as in (A), tested as in (B). Reproduced when TG is lower with
    p < 0.05 and both means are within tolerance; partially reproduced when TG is significantly
    lower but a mean is outside its tolerance; not reproduced otherwise. Whether p is also below
    the printed bound of 0.001 is reported.
- id: fig3c-fast-gamma-mi-reduced
  statement: The normalized modulation index of fast gamma amplitude by theta phase is significantly
    lower in TG (6.13) than in WT (11.17) sessions.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 3; Figure 3C
  quote: "The analysis revealed a significant reduction in normalized MI for both fast gamma ( Figure
    3 C fast gamma; WT: 11.1730 ± 0.7218; TG 6.1287 ± 0.7508; Mann–Whitney U test p < 0.001"
  statistics:
  - test: Mann-Whitney U test
    p: 0.001
    p_relation: "<"
    n: 7 WT and 11 TG recording sessions
  expected:
  - quantity: mean normalized modulation index, theta to fast gamma, WT
    value: 11.173
    tolerance: 1.1173
  - quantity: mean normalized modulation index, theta to fast gamma, TG
    value: 6.1287
    tolerance: 0.61287
  criterion: >-
    LFP preprocessed as in (A), without the spectral normalization. Per channel, the method of
    Canolty et al. as in the Methods (Time-frequency analysis of power and frequency coupling) and
    MI_index.m. The amplitude is the Hilbert envelope of the 50 to 100 Hz signal and the phase the
    Hilbert angle of the 4 to 12 Hz signal, both filtered with EEGLAB's eegfilt at its defaults.
    The raw index is the length of the mean of amplitude times exp(i phase). It is z-scored by the
    mean and SD of 200 surrogates, in which the amplitude is rotated by a random lag of at least 1 s
    and at most the length less 1 s. The session's value is the mean over the 11 channels
    (Methods, "averaging across all other channels"). The random seed is a standard choice. The
    stretch of recording is open, and the z-score grows with its length. Readings: (a) the whole
    recording less its first and last 60 s (Methods, "computed for all data from each rat";
    MI_index.m); (b) the 15 min after the first minute (Methods, the snippet chosen in the same
    paragraph). Tested as in (B). For a reading, the result is reproduced when TG is lower with
    p < 0.05 and both means are within tolerance, partially reproduced when TG is significantly
    lower but a mean is outside its tolerance, and not reproduced otherwise. The claim is
    reproduced if either reading reproduces it; if not, partially reproduced if either does so in
    part. The Figure 3B legend gives theta as 5 to 12 Hz, shown as a variant.
- id: fig3c-slow-gamma-mi-reduced
  statement: The normalized modulation index of slow gamma amplitude by theta phase is significantly
    lower in TG (4.21) than in WT (9.36) sessions.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 3; Figure 3C
  quote: "slow gamma coupling in TG ( Figure 3 C slow gamma; WT: 9.3609 ± 1.0717; TG: 4.2137 ± 0.5085;
    Mann–Whitney U test p < 0.001"
  statistics:
  - about: as given in the Results
    test: Mann-Whitney U test
    p: 0.001
    p_relation: "<"
    n: 7 WT and 11 TG recording sessions
  - about: as given in the Figure 3 legend
    p: 0.01
    p_relation: "<"
    n: 7 WT and 11 TG recording sessions
  expected:
  - quantity: mean normalized modulation index, theta to slow gamma, WT
    value: 9.3609
    tolerance: 0.93609
  - quantity: mean normalized modulation index, theta to slow gamma, TG
    value: 4.2137
    tolerance: 0.42137
  criterion: >-
    As fig3c-fast-gamma-mi-reduced, with the amplitude taken from the 30 to 50 Hz signal (Methods;
    Figure 3C legend), the same two readings of the stretch of recording and the same rule for the
    outcome.
- id: fig3b-gamma-phase
  statement: In WT rats large slow and fast gamma oscillations occur from the peak to the falling
    phase of theta, and this gamma is attenuated in TG rats.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 3; Figure 3B
  quote: large amplitude slow and fast gamma oscillations occur in the peak to falling phase of theta
    oscillations in WT; however, slow and fast gamma oscillations seem to be attenuated in TG
  depends_on:
  - fig3c-fast-gamma-mi-reduced
  - fig3c-slow-gamma-mi-reduced
  criterion: >-
    The paper shows this on two WT and two TG rats that it does not name, and the code for Figure 3B
    is not in the repository, so all sessions are used. The preferred phase is the angle of the
    mean of amplitude times exp(i phase), which MI_index.m computes, with filters as in
    fig3c-fast-gamma-mi-reduced and 0 degrees at the theta peak. A session's phase is the
    circular mean over its 11 channels. "Peak to falling phase" is the half cycle from peak (0) to
    trough (180 degrees). Reproduced when, for both slow and fast gamma, the circular mean over the
    WT sessions lies in that half cycle and the mean normalized modulation index is lower in TG
    than in WT; partially reproduced when that holds for one gamma band; not reproduced otherwise.
    Open is whether channels are averaged, since theta phase shifts with depth; the readings are
    (a) the circular mean over channels and (b) the channel with the largest normalized index in
    each session. The recording's polarity is taken as stored, and the number of WT sessions in
    the half cycle is reported.
- id: figs2-channel-mi-higher-in-wt
  statement: Over all channels of all animals the normalized modulation index is higher in WT than in
    TG rats, for slow and for fast gamma.
  source: Figure S2A and S2B
  inferred: The title of Figure S2 states it; it is in the supplement's PDF only, and the main text
    cites the figure without stating a result.
  depends_on:
  - fig3c-fast-gamma-mi-reduced
  - fig3c-slow-gamma-mi-reduced
  criterion: >-
    The per-channel normalized modulation indices of the two fig3c claims, one point per channel and
    session (11 channels in 18 sessions), as Figure S2 plots them. The figure gives no test.
    Reproduced when the WT mean over points exceeds the TG mean for both gamma bands, partially
    reproduced when for one, not reproduced when for neither. The raw index and the mean gamma
    amplitude, also plotted there, are reported.
- id: fig4-all-bands-best-gamma-removal-drops
  statement: The three classifiers (RF, k-NN, SVM) tell TG from WT sessions best when given all four
    frequency bands, and their accuracy drops when fast and slow gamma are removed.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 4; Figure 4A
  quote: When all frequency bands were used as input of the classifiers (RF, k-NN, and SVM) the model
    performance was, as expected, maximum. However, the discrimination performance dropped
    significantly after eliminating fast and slow gamma oscillations
  criterion: >-
    Classifiers as in (C), on four feature sets reached by removing bands one by one (Figure 4
    legend), in the order of classification.ipynb and Figure S5, namely all four bands; without
    fast gamma; theta and delta; theta alone. The paper reports no test for "significantly", so
    the accuracies are compared. A classifier agrees when its total accuracy with all four bands
    is at least as high as with every other set and higher than with theta and delta. Reproduced
    when all three agree, partially reproduced when two do, not reproduced otherwise. For
    reference, classification.ipynb prints, in the order of the sets, RF 94.4, 77.8, 55.6, 50.0;
    k-NN 83.3, 66.7, 61.1, 50.0; SVM (LinearSVC) 83.3, 72.2, 44.4, 55.6.
- id: disc-theta-delta-near-chance
  statement: With only theta and delta power as input, classification of the genotype is close to
    chance.
  source: Discussion, paragraph 8 (Using the information and insights); Figure 4A
  quote: if only theta and delta band information is used, classification is close to chance levels
  criterion: >-
    Total accuracy on theta and delta for each classifier as in (C). The paper defines neither
    chance nor "close". Readings of chance: (a) 50%, two classes; (b) 61.1%, the share of the larger
    class (11 of 18 sessions). "Close" is taken as within 10 percentage points, an assumption the
    paper does not fix. Reproduced when, under one reading, the mean accuracy of the three
    classifiers is within that margin; not reproduced otherwise. Each classifier's accuracy is
    reported.
- id: disc-lfs-rf-highest
  statement: The three classifiers perform similarly on average on the low-frequency features, with
    the random forest reaching the highest total accuracy.
  source: Discussion, paragraph 8 (Using the information and insights), which cites Figure 5 where
    Figure 4 is meant
  quote: Comparing the performance of different ML classifiers, we observed that their performance was
    similar on average, with the RF achieving the highest total classification
  criterion: >-
    Classifiers and feature sets as in fig4-all-bands-best-gamma-removal-drops. The RF part holds
    when the RF's total accuracy with all four bands is higher than those of SVM and k-NN. "Similar
    on average" is not defined; it is taken as the mean accuracy over the four feature sets
    differing by no more than 10 percentage points between any two classifiers, an assumption.
    Reproduced when both hold, partially reproduced when one does, not reproduced when neither
    does.
- id: fig4d-gamma-importance
  statement: In a random forest trained on the four bands, slow and fast gamma have a higher
    importance (mean decrease in impurity) than delta and theta.
  source: Figure 4D legend; Results, Low-frequency signal (LFS) analysis, paragraph 4
  quote: The MDI for each frequency band (higher values indicate higher effects). Slow and fast gamma
    bands showed higher MDI.
  criterion: >-
    Session band powers as in (A); a random forest with scikit-learn defaults and 100 trees
    (Methods, Feature importance and Machine learning classifiers), random state 0 (figure.ipynb),
    and its impurity-based importances. The training set is open in the Methods. Readings: (a) all
    18 sessions; (b) the 75% of sessions drawn by a stratified split with random state 42, as in
    figure.ipynb. For a reading the finding holds when slow gamma and fast gamma each exceed both
    delta and theta. Reproduced when it holds under either reading, partially reproduced when
    under neither but one gamma band exceeds both delta and theta, not reproduced otherwise. The
    spread over random states is reported.
- id: table1-lfs-rf-accuracy
  statement: The random forest on low-frequency band power classifies 94.44% of sessions correctly,
    with about 90% of TG and 100% of WT sessions correct.
  source: Table 1, row LFS (RF); Results, Concatenation of HFS and LFS analysis
  quote: LFS (RF) %90.09 %100 %94.44 %95.13 %94.44
  expected:
  - quantity: total accuracy
    value: 94.44
    tolerance: 9.444
    unit: "%"
  - quantity: accuracy in TG
    value: 90.09
    tolerance: 9.009
    unit: "%"
  - quantity: accuracy in WT
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: precision
    value: 95.13
    tolerance: 9.513
    unit: "%"
  - quantity: recall
    value: 94.44
    tolerance: 9.444
    unit: "%"
  criterion: >-
    RF on all four bands as in (C). Precision and recall are averages over the two classes weighted
    by class size, the form that gives the printed 95.13 and 94.44 for one TG session in error; the
    paper does not say which form it used. Reproduced when all five values are within tolerance;
    partially reproduced when the total accuracy is and another value is not; not reproduced when
    the total accuracy is not. The code's entropy criterion is shown as a variant.
- id: figs5-one-session-per-rat
  statement: With one session from each of six rats (3 TG, 3 WT), as a control for unequal numbers of
    sessions, all three classifiers still classify every rat correctly from the four frequency
    bands.
  source: Results, Low-frequency signal (LFS) analysis, paragraph 5; Figure S5A
  quote: as a control, the results of the LFS classification task were reproduced with a selection of
    an unbiased sample (one sample from each subject) to ensure that the same results could be
    achieved
  expected:
  - quantity: total accuracy with all four bands, RF
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: total accuracy with all four bands, SVM
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: total accuracy with all four bands, k-NN
    value: 100
    tolerance: 10
    unit: "%"
  criterion: >-
    Rats TG1, TG2, TG3, WT4, WT5 and WT6 (Figures S4 and S5), classifiers as in (C), leaving out one
    rat at a time. The values are read from the bars of Figure S5A. Two details are open. The
    session taken from each rat: (a) day 1 for every rat, the only day all six have; (b) the
    combination whose band powers are closest to the points of Figure S4 (delta about 0.55, 0.67
    and 0.92 in TG and 1.15, 1.32 and 1.37 in WT). The k of k-NN: with five training rats k = 5
    always votes for the class of the three, which is the wrong one, so k = 5 cannot give the
    figure's 100%; the readings are k = 1 and k = 3, within the 1 to 9 that the Methods say were
    tried, and k = 5 is shown. Reproduced when, under one reading of each, all three classifiers
    are within tolerance; partially reproduced when two are; not reproduced otherwise. The share
    of all possible one-session-per-rat combinations that give 100% is reported.
- id: methods-unit-counts
  statement: Spike sorting finds 36 units in the 11 TG sessions and 19 in the 7 WT sessions; after the
    limits on spike number 29 and 18 remain, in 17 sessions, TG3_D3 having none.
  source: STAR Methods, Spike sorting and unit extraction, paragraph 2; Table S1
  quote: After considering this criterion, the number of samples was reduced to 17 and TG3_D3 was
    removed. Also, the number of units for WT and TG has reduced from 36 to 29 and 19 to 18.
  expected:
  - quantity: units found by the sorter, TG
    value: 36
    tolerance: 3.6
    unit: units
  - quantity: units found by the sorter, WT
    value: 19
    tolerance: 1.9
    unit: units
  - quantity: units kept, TG
    value: 29
    tolerance: 2.9
    unit: units
  - quantity: units kept, WT
    value: 18
    tolerance: 1.8
    unit: units
  criterion: >-
    Sorting and limits as in (D). The sentence gives 36 to 29 to WT and 19 to 18 to TG. Table S1 sums
    to 36 units in TG and 19 in WT, and the labels saved in VRD.ipynb hold 29 TG and 18 WT units, so
    the genotypes are taken as swapped in the sentence. Reproduced when all four counts are within
    tolerance; partially reproduced when the two counts of units kept are, or the two counts
    before the limits are; not reproduced otherwise. The count per session is shown beside
    Table S1, with the sessions left without units.
- id: fig5-vrd-tg-inconsistent
  statement: Van Rossum distances between WT units are generally small, while those between TG units
    are inconsistent, some spike trains lying far from the others.
  source: Results, High-frequency signal (HFS) analysis, paragraph 2; Figure 5A and 5B, left panels
  quote: we can observe that the VR distance between WT units is generally small. However, the
    distance between TG units is not consistent, and some spike trains have considerable distance
    from the others.
  depends_on:
  - methods-unit-counts
  criterion: >-
    VR-d between all pairs of units of one genotype, as in (D) and (E). The paper judges the
    matrices by eye and gives no measure. "Generally small" is read as a lower mean over pairs in WT
    than in TG, and "not consistent" as a larger SD over pairs in TG than in WT. Under each of the
    three readings of tau, the finding holds when both are so and holds in part when one is.
    Reproduced when it holds under one reading; partially reproduced when it holds only in part;
    not reproduced otherwise. The Mann-Whitney U test that the Methods name for spike-train metrics,
    for which no result is printed, is reported on the pairs.
- id: fig5-isi-es-similar
  statement: The ISI and event synchronization distances have similar values and variability among TG
    and among WT units.
  source: Results, High-frequency signal (HFS) analysis, paragraph 2; Figure 5A and 5B, middle and
    right panels
  quote: the ISI distances among both TG and WT spike trains demonstrate similar values and
    variability ... like ISI-d, the ES-d values and variability across the two groups are similar
  depends_on:
  - methods-unit-counts
  criterion: >-
    ISI-d and ES-d between all pairs of units of one genotype, as in (D) and (E). A claim of absence
    that the paper judges by eye. The only test it names for spike-train metrics is the two-sided
    Mann-Whitney U test (Quantification and statistical analysis), used here at 0.05, TG against
    WT, for each metric. What a sample is, is open. Readings: (a) the distance of each pair of
    units, the values Figure 5 shows; (b) each unit's mean distance to the other units of its
    genotype, since pairs that share a unit are not independent. For a reading, reproduced when
    neither metric differs, partially reproduced when one does, not reproduced when both do. The
    outcome is the one both readings give; if they differ, the author adopts one as an assumption.
    Means and SDs by genotype are given for both metrics.
- id: methods-pca-variance
  statement: Three principal components explain 98.8% (TG) and 95.3% (WT) of the variance of the van
    Rossum distances, 71.4% and 74.8% for the ISI distance, and 72.7% and 57.2% for the event
    synchronization distance.
  source: STAR Methods, Machine learning classifiers, paragraph 1
  quote: "Van Rossum distance variance explained by the first three components: TG (98.8%), WT (95.3%).
    Inter spike interval distance: TG (71.4%), WT (74.8%). Event synchronization distance: TG
    (72.7%), WT (57.2%)."
  depends_on:
  - methods-unit-counts
  expected:
  - quantity: variance explained, VR-d, TG
    value: 98.8
    tolerance: 9.88
    unit: "%"
  - quantity: variance explained, VR-d, WT
    value: 95.3
    tolerance: 9.53
    unit: "%"
  - quantity: variance explained, ISI-d, TG
    value: 71.4
    tolerance: 7.14
    unit: "%"
  - quantity: variance explained, ISI-d, WT
    value: 74.8
    tolerance: 7.48
    unit: "%"
  - quantity: variance explained, ES-d, TG
    value: 72.7
    tolerance: 7.27
    unit: "%"
  - quantity: variance explained, ES-d, WT
    value: 57.2
    tolerance: 5.72
    unit: "%"
  criterion: >-
    The PCA of each genotype's distance matrix as in (E), the explained variance ratios of the first
    three components summed (VRD.ipynb), under the three readings of tau. Reproduced when, under
    one of them, all six values are within tolerance; partially reproduced when at least three are;
    not reproduced otherwise.
- id: fig6-vrd-wt-cluster
  statement: In the space of the first three principal components WT units form a tight cluster apart
    from the TG units for the van Rossum distance, while for the ISI and event synchronization
    distances the two groups are intermixed.
  source: Results, High-frequency signal (HFS) analysis, paragraph 3; Figure 6
  quote: in the case of VR-d the data points of the WT group are very close to each other forming a
    cluster that is separated from the datapoints of the AD group ... For the other two metrics,
    ISI-d and ES-d, the data points of the two groups are intermixed
  depends_on:
  - methods-unit-counts
  criterion: >-
    Features as in (E). The paper judges the figure by eye and gives no measure. "Very close to each
    other" is read as a smaller mean distance to the group's centroid for WT than for TG units in
    the VR-d features. "Separated" against "intermixed" is read with the paper's own neighbour
    classifier, as a higher total k-NN accuracy (k = 5, as in (E)) for VR-d than for ISI-d and for
    ES-d. Under each of the three readings of tau, the finding holds when both are so and holds in
    part when one is. Reproduced when it holds under one reading; partially reproduced when it holds
    only in part; not reproduced otherwise.
- id: fig7a-vrd-best-isi-worst
  statement: Of the three spike-train distances, the van Rossum distance gives the highest total
    classification accuracy with all three classifiers, and the ISI distance the lowest.
  source: Results, High-frequency signal (HFS) analysis, paragraph 4; Figure 7A
  quote: the features based on the VR-d providing the highest total classification accuracy for all
    classifiers while the ISI-d had the lowest total performance
  depends_on:
  - methods-unit-counts
  criterion: >-
    Total accuracies as in (E) for RF, SVM and k-NN on each metric, under the three readings of tau.
    "Lowest total performance" is read as the lowest mean over the three classifiers. Reproduced
    when, under one reading of tau, VR-d is highest for every classifier and ISI-d has the lowest
    mean; partially reproduced when, under one, VR-d is highest for every classifier but ISI-d is
    not lowest, or VR-d has the highest mean over classifiers and ISI-d the lowest; not reproduced
    otherwise.
- id: fig7c-wt-accuracy
  statement: For WT rats the van Rossum distance gives the highest accuracy, 100% with SVM and k-NN,
    the ISI distance performs very poorly, and event synchronization is in between.
  source: Results, High-frequency signal (HFS) analysis, paragraph 4; Figure 7C
  quote: For the WT group VR-d showed clearly the highest accuracy reaching 100% for SVM and k-NN
    classifiers while ISI-d performed very poorly; ES-d had intermediate performance.
  depends_on:
  - methods-unit-counts
  expected:
  - quantity: accuracy in WT, VR-d, SVM
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: accuracy in WT, VR-d, k-NN
    value: 100
    tolerance: 10
    unit: "%"
  criterion: >-
    WT accuracies as in (E), under the three readings of tau. The order is judged on each metric's
    mean over the three classifiers, since the sentence names no classifier for ISI-d and ES-d.
    Reproduced when, under one reading of tau, both expected values are within tolerance and the
    order is VR-d above ES-d above ISI-d; partially reproduced when one of these two parts holds;
    not reproduced otherwise. "Very poorly" has no number in the text, and the ISI-d accuracies are
    reported.
- id: fig7b-tg-accuracy
  statement: For TG rats the maximum classification accuracy is in general lower than for WT, but
    comparable across the three spike-train distances.
  source: Results, High-frequency signal (HFS) analysis, paragraph 4; Figure 7B
  quote: For the TG group, on the other hand, the maximum classification accuracy was in general less
    but comparable for each metric.
  depends_on:
  - methods-unit-counts
  criterion: >-
    TG accuracies as in (E), under the three readings of tau. "Maximum" is read as the best of the
    three classifiers. The first part holds when the highest TG accuracy over all metrics and
    classifiers is below the highest WT accuracy. "Comparable" is not defined; it is taken as the
    three metrics' maxima in TG lying within 10 percentage points of one another, an assumption.
    Reproduced when, under one reading of tau, both parts hold; partially reproduced when one does;
    not reproduced otherwise.
- id: disc-isi-genotype-dissociation
  statement: Classification with the ISI distance is accurate for TG animals but poor for WT animals.
  source: Discussion, paragraph 9 (Having established that low frequency); Figure 7B and 7C
  quote: the ISI-d performance was dissociated between the two genotype groups showing high
    classification performance in TG animals but low in WT
  depends_on:
  - methods-unit-counts
  criterion: >-
    ISI-d accuracies in TG and in WT as in (E). "High" and "low" have no number in the text. They are
    read against 50%, chance for two classes. A classifier agrees when its accuracy is above 50% in
    TG and below 50% in WT. Reproduced when all three classifiers agree; partially reproduced when
    one or two do, or when TG is higher than WT for all three without that; not reproduced
    otherwise.
- id: disc-vrd-over-80-others-chance
  statement: The van Rossum distance gives a total accuracy above 80%, while the ISI and event
    synchronization distances are on average close to chance.
  source: Discussion, paragraph 9 (Having established that low frequency); Figure 7A
  quote: We found that VR-d provided the highest classification performance with over 80% total accuracy
    while the ISI-d and ES-d performance was on average close to chance levels.
  depends_on:
  - methods-unit-counts
  criterion: >-
    Total accuracies as in (E). The first part holds when the best of the three classifiers on VR-d
    exceeds 80% under one of the three readings of tau. The second is judged on the mean accuracy
    over the three classifiers and the two metrics. The paper defines neither chance nor "close".
    Readings of chance: (a) 50%, two classes; (b) 58.8%, the share of the larger class (10 of the 17
    sessions with units). "Close" is taken as within 10 percentage points, an assumption. The second
    part holds when it does under (a) or (b). Reproduced when both parts hold, partially
    reproduced when one does, not reproduced when neither does. The accuracy of each metric and
    classifier is reported. For reference, ISI.ipynb prints 71.2% for the RF on event
    synchronization.
- id: table1-hfs-rf-accuracy
  statement: The random forest on van Rossum distance features classifies the genotype with a total
    accuracy of 91.70% in Table 1 (80.23% in the text), 87.90% for TG and 85.71% for WT.
  source: Table 1, row HFS (RF - VR-d); Results, Concatenation of HFS and LFS analysis
  quote: we have achieved 80.23 and 94.44%, respectively, using high and low-frequency features ...
    HFS (RF - VR-d) %87.90 %85.71 %91.70 %75 %83.33
  depends_on:
  - methods-unit-counts
  expected:
  - quantity: total accuracy, Table 1
    value: 91.7
    tolerance: 9.17
    unit: "%"
  - quantity: total accuracy, Results text
    value: 80.23
    tolerance: 8.023
    unit: "%"
  - quantity: accuracy in TG
    value: 87.9
    tolerance: 8.79
    unit: "%"
  - quantity: accuracy in WT
    value: 85.71
    tolerance: 8.571
    unit: "%"
  - quantity: precision
    value: 75
    tolerance: 7.5
    unit: "%"
  - quantity: recall
    value: 83.33
    tolerance: 8.333
    unit: "%"
  criterion: >-
    RF on VR-d as in (E), under the three readings of tau. The two printed totals are two readings of
    one number, and either may be matched. Accuracy is the mean over sessions of the fraction of
    units correct, as in VRD.ipynb, whose saved output gives the printed 87.90 for TG and 90.92 in
    total; the paper does not say, and the fraction of all units correct is a second reading.
    Precision and recall are taken over units with WT as the positive class, as in VRD.ipynb, whose
    output gives the printed 75 and 83.33. Reproduced when, under one reading of tau and one of
    accuracy, a total, the TG and WT accuracies, precision and recall are all within tolerance;
    partially reproduced when a total is within tolerance and another value is not; not reproduced
    otherwise.
- id: table1-stacked-perfect
  statement: Stacking the low-frequency and high-frequency models with a logistic regression
    classifies every session correctly (100%), better than either model alone, and one straight
    line separates the genotypes in the space of the two models' predictions.
  source: Results, Concatenation of HFS and LFS analysis; Figure 8B; Table 1, row Stacked
  quote: using the combination of high- and low-frequency features using stacking models, the accuracy
    was 100%, and the feature space of two classes was easily separable with a single line
  depends_on:
  - table1-lfs-rf-accuracy
  - table1-hfs-rf-accuracy
  expected:
  - quantity: total accuracy, stacked model
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: accuracy in TG, stacked model
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: accuracy in WT, stacked model
    value: 100
    tolerance: 10
    unit: "%"
  criterion: >-
    Level one is the RF of table1-lfs-rf-accuracy and the RF on VR-d of table1-hfs-rf-accuracy
    (Results). P1 is the first model's predicted probability for a session and P2 the second's,
    averaged over the session's units (Figure 8 legend), both predicted with the session left out,
    as the Methods evaluate both models. The meta-model is a logistic regression on P1 and P2
    (Results; Data S1) with scikit-learn defaults, a standard choice. The sessions are the 17 with
    units (Methods). The stacked model is not in the code, and how it was tested is open. Readings:
    (a) leave-one-session-out for the meta-model too, the Methods' scheme; (b) fitted and scored on
    the same sessions, as the line in Figure 8B suggests. Under a reading of tau and one of the
    test, the finding holds when the three accuracies are within tolerance, the total is higher than
    that of each level-one model on the same sessions (a session counts as correct for the
    high-frequency model when P2 is on the right side of 0.5), and a straight line separates the
    genotypes in the plane of P1 and P2. It holds in part when the total is within tolerance and
    another part fails. Reproduced when it holds under one reading; partially reproduced when it
    holds only in part; not reproduced otherwise. Level-one predictions from models trained on the
    same session are shown as a variant only.
E
python tools/claims_check.py claims/moradi-2023.yaml paper/*.txt; grep -n "—\|–\|rather" claims/moradi-2023.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/moradi-2023.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')])
E
```

**Agent calls Bash**

```bash
sed -n '179,201p' paper/*.txt | grep -v '^$' | cut -c1-70 | cat -n
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^y_pred$/{f=1} f' $TMPDIR/hfs.txt | grep -c '[01]\.0'
python - <<'E'
p='claims/moradi-2023.yaml';s=open(p).read()
a="""and the labels saved in VRD.ipynb hold 29 TG and 18 WT units, so
    the genotypes are taken as swapped in the sentence."""
b="""and the outputs saved in VRD.ipynb (47 unit predictions, a
    recall of 15 in 18 for WT) fit 29 TG and 18 WT units, so the genotypes are taken as swapped in
    the sentence."""
assert a in s; s=s.replace(a,b)
a="""output gives the printed 87.90 for TG and 90.92 in
    total;"""
b="""output gives the printed 87.90 for TG, but 95.24
    for WT and 90.92 in total;"""
assert a in s; s=s.replace(a,b)
open(p,'w').write(s)
print((.8571428+.6+1/3+7)/10,(6+2/3)/7)
E
python tools/claims_check.py claims/moradi-2023.yaml paper/*.txt; git status --short claims; ls -la scripts | head -3; awk 'length>102' claims/moradi-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/moradi-2023.yaml`. It has 28 claims, and the checker reports 0 problems against the main text.

**Read**
- **Main text:** the PubMed Central full text (PMC10432721), including the STAR Methods.
- **Supplement:** the mmc1 PDF, with Figures S1–S6, Table S1 and Data S1–S2.
- **Code:** `Research-lab-KUMS/AD-project` at commit `6a903f1`, including its saved notebook outputs.
- I did not look at the dataset.

**Counts**

| | Claims |
|---|---|
| With a quote | 27 |
| Inferred (Figure S2, whose title is only in the supplement PDF) | 1 |
| With statistics | 6 (7 p-values) |
| With expected values | 13 |
| With a criterion | 28 |

**Details left open, and the readings named**
- **Van Rossum time constant (all van Rossum claims):** 0.05 s from Data S2, which prints no unit; 10 s, which the code effectively computes; or 10 ms, as the code labels it.
- **Recording used for the modulation index:** the whole session less its first and last 60 s, or the 15-minute snippet.
- **Theta phase (Figure 3B):** averaged over channels, or taken from the channel with the strongest coupling.
- **Overlap of distributions (Figure 1):** densities of equal area, or scaled by group size.
- **Feature importance:** trained on all 18 sessions, or on the code's 75% split.
- **Six-rat control:** day 1 for every rat, or the sessions closest to Figure S4. For k-NN, k = 1 or 3, because k = 5 on five training rats always votes for the wrong class.
- **ISI and event-synchronization similarity:** tested on pairs of units, or on unit means.
- **High-frequency accuracy:** mean over sessions, or over all units; the total may match either printed value.
- **Stacked model:** meta-model cross-validated, or scored on the sessions it was fitted to.
- **"Close to chance", "comparable", "similar on average":** the paper gives no margin. I used 10 percentage points and marked it as an assumption; chance is read as 50% or the majority-class share.
- **Figures 5 and 6:** judged by eye in the paper, so the criteria name simple measures for them.

**Problems in the paper, noted in the file**
- The high-frequency total accuracy is 80.23% in the text but 91.70% in Table 1.
- The unit counts for WT and TG are swapped in the Methods compared with Table S1.
- The modulation index p-value bound differs between the Results and the Figure 3 legend.
- PCA is fitted separately on each genotype, so genotype enters the features before cross-validation. The criteria follow the paper here, and a joint PCA is shown as a variant.
- The printed delta and theta p-values match an exact two-sided test. The code's notebook prints one-sided values, which would make delta significant (0.035).

**Missing**
- There is no PDF of the main article, so I did not see Figures 1–8. The bar heights in Figures 4 and 7 are not in the text.
- The repository has no code for the stacked model, the ISI distance or Figure 3B, and no spike trains or session power tables.
- The spike sorter's version and most of its settings are not given.

## End of run

25 turns, 5 minutes, $2.24 at API prices, result: success.
