# tuna-2025 · claims · run 51701776220

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*; cat tools/claims_check.py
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
cat schemas/claims.schema.json; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-025-08580-0.txt",
 "limit": 480
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-025-08580-0.txt",
 "offset": 480,
 "limit": 480
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-025-08580-0.txt",
 "offset": 1160
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | head -20; grep -rl "tuna-2025\|002052" --include=* papers docs questions 2>/dev/null; cat papers/datasets/tuna-2025.yaml; head -80 claims/bakker-2025.yaml
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml

papers/datasets:
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
[... 92 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-025-08580-0.txt",
 "offset": 955,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/002052.yaml; grep -n -A12 "tuna-2025\|002052" papers/manifest.yaml | head -60; curl -sS -m 30 https://api.dandiarchive.org/api/dandisets/002052/ | head -c 3000; echo; curl -sS -m 30 https://api.dandiarchive.org/api/dandisets/002052/versions/draft/ | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description')); print(d.get('relatedResource')); print(d.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
which pdftoppm; python -c "import fitz; print(fitz.__doc__)"; python -c "import yaml,jsonschema"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
```

**Agent**

The text is complete: main text, Methods and supplementary figures. The one missing item is the source-data xlsx. Next, the paper's code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/marenlab/Aversive-Coding-in-the-Reuniens.git repo; cd repo && git log --format='%H %ad %s' | head; git ls-files -s | head -100; find . -path ./.git -prune -o -type f -print0 | xargs -0 wc -c
```

```
87cc6d2d3cc464d2b3c3bb754de819755b7cc1c0 Sun Mar 1 10:25:01 2026 -0300 Update README.md
f80063d5b8a11352596cf4db316b3207bcb320e0 Sun Mar 1 10:05:33 2026 -0300 Update
5f6712384d85a440452919a298708095342e40c4 Fri Aug 29 12:18:28 2025 -0500 Update - August 2025
d966ccdf2a329884ecad6deb2117897b1f0d53c2 Fri Feb 28 16:03:00 2025 -0300 update 02/28/2025
853d07d88c7659c6401fc9d7935eec8f3fda6559 Fri Feb 28 15:50:43 2025 -0300 Create Hierarchical_Clustering.ipynb
cc1f231fb61866448b6854a5dbd8265b539db346 Fri Feb 28 10:33:23 2025 -0300 Update README.md
9334eec6abab14ebcc6a9359bc799157a5e1e1b8 Fri Feb 28 10:32:10 2025 -0300 Initial commit
100755 2c7092616c07fc28cbafd7a51194dc9587ab51bb 0	Behavior_MedPc_.m
100755 4bae8cfdad482ed13596f2dd0a939ebb2a56fc42 0	Fiber_photometry_zscore.m
100644 4d410dd662d6ca7f5ed5e424ee044f6c0e0ae780 0	Hierarchical_Clustering.ipynb
100644 1961e5536c6cb21cdbafc57f607ac893729788b9 0	README.md
100755 853baf9c6c3826f16320eb9bb81a0003f4e922d7 0	ZeroOnesCount.m
  1131 ./ZeroOnesCount.m
  1425 ./README.md
423596 ./Hierarchical_Clustering.ipynb
  6134 ./Fiber_photometry_zscore.m
 11405 ./Behavior_MedPc_.m
443691 total
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && cat README.md ZeroOnesCount.m Fiber_photometry_zscore.m Behavior_MedPc_.m
```

```
# Associative coding of conditioned fear in the thalamic nucleus reuniens in rodents and humans

**Authors**  
Tuğçe Tuna¹², Michael S. Totty³, Muhammad Badarnee⁴, Flávio Afonso Gonçalves Mourão⁵, Shaun Peters¹, Mohammad R. Milad⁴, Stephen Maren⁵⁶*

---

**Affiliations**  
1. Department of Psychological and Brain Sciences, Texas A&M University, College Station, TX, USA  
2. Institute for Neuroscience, Texas A&M University, College Station, TX, USA  
3. Department of Biostatistics, Johns Hopkins Bloomberg School of Public Health, Baltimore, MD, USA  
4. Faillace Department of Psychiatry and Behavioral Sciences, McGovern Medical School, University of Texas Health Science Center at Houston, Houston, TX, USA  
5. Beckman Institute for Advanced Science and Technology, University of Illinois Urbana-Champaign, Urbana, IL, USA  
6. Department of Psychology, University of Illinois Urbana-Champaign, Champaign, IL, USA  

---

**Project**  
This research project was conducted at the Maren Lab, Department of Psychological and Brain Sciences, Texas A&M University, and formed part of the PhD research of Tuğçe Tuna and Michael S. Totty.

[... 606 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && python3 -I - <<'E'
import json
n=json.load(open('Hierarchical_Clustering.ipynb'))
for i,c in enumerate(n['cells']):
    print('##',i,c['cell_type']); print(''.join(c['source'])[:6000])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t: print('-->',t[:700])
E
```

```
## 0 code
from google.colab import drive
drive.mount('/content/drive')
--> Mounted at /content/drive

## 1 markdown
**Hierarchical clustering analysis. **

Initially, the magnitude of individual neuronal activity was normalized using a logarithmic transformation (Levenstein & Okun, 2023), followed by Z-score normalization calculated using the mean and standard deviation during the 1-second pre-CS onset or pre-freezing period. Subsequently, the data were smoothed over time using a Gaussian filter (σ ≈ 3).

A hierarchical cluster tree was then generated using Ward’s method (Ward, 1963), as previously described (Leppla et al., 2023), and implemented with the Scikit-learn Python library (version 1.6.9). A cutoff threshold of ~30% of the maximum dataset value was determined using the Elbow Criterion, which evaluates the total within-cluster sum of squares as a function of the number of clusters.

Clusters containing fewer than three units and units not falling into a cluster were discarded.

## 2 code
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.ndimage import gaussian_filter1d

[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-025-08580-0.pdf",
 "pages": "4-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-025-08580-0.supp1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement figures settle the trial blocks and window axes. I need the main figures for the same reason, so I'll try a PDF renderer in the temp directory.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/pylib pymupdf 2>&1 | tail -2; mkdir -p $TMPDIR/fig; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0, sys.argv[1])
import pymupdf
d=pymupdf.open(sys.argv[2])
for p in (2,4,5,6,7,9):
    d[p-1].get_pixmap(dpi=170).save(f"{sys.argv[3]}/p{p}.png")
E
python3 -I $TMPDIR/r.py $TMPDIR/pylib paper/10.1038-s42003-025-08580-0.pdf $TMPDIR/fig; ls -la $TMPDIR/fig; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p9.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -A4 "^3[89]\. \|^4[0-2]\. \|^3[89]\.$\|^40\.$" paper/10.1038-s42003-025-08580-0.txt; f=paper/10.1038-s42003-025-08580-0.txt; grep -n "smooth\|pMAT\|VideoFreeze\|peak" $f; grep -ln "request" claims/*.yaml | head -5; cp paper/*.txt $TMPDIR/ ; git status --short
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/code && git clone -q --depth 1 https://github.com/djamesbarker/pMAT.git pmat; cd pmat && git log -1 --format='%H %ad'; git ls-files | grep -i "\.m$" | head -60; grep -rniE "polyfit|controlFit|control_fit|smooth\(|lowess|zscore|normDat|delta490" --include=*.m . | head -50
```

```
320c349fe5068ae1104ce8ba6f862e151459075e Mon Jul 26 12:15:00 2021 -0400
pMAT v1-2 MATLAB/Debleach v2/BASIC_PHOTOMETRY_SCRIPT_FOR_DEBUGGING.m
pMAT v1-2 MATLAB/Debleach v2/DeltaF.m
pMAT v1-2 MATLAB/Debleach v2/FP_DEBLEACHED.m
pMAT v1-2 MATLAB/Debleach v2/FP_SPIKECOUNT.m
pMAT v1-2 MATLAB/Functions/AUCPeak.m
pMAT v1-2 MATLAB/Functions/DeltaF.m
pMAT v1-2 MATLAB/Functions/DeltaFevent.m
pMAT v1-2 MATLAB/Functions/DownSample.m
pMAT v1-2 MATLAB/Functions/ExcelPrint.m
pMAT v1-2 MATLAB/Functions/FastPrint.m
pMAT v1-2 MATLAB/Functions/FastPrintv2.m
pMAT v1-2 MATLAB/Functions/TrialPETHAUC.m
pMAT v1-2 MATLAB/Functions/TrialPETHDeltaF.m
pMAT v1-2 MATLAB/Functions/TrialPETHTrace.m
pMAT v1-2 MATLAB/Functions/TrialPETHZScore.m
pMAT v1-2 MATLAB/Functions/shadedErrorBar.m
pMAT v1-2 MATLAB/TDTSDK/OpenExLive/OpenExLive.m
pMAT v1-2 MATLAB/TDTSDK/OpenExLive/TDEV.m
pMAT v1-2 MATLAB/TDTSDK/RZUDP/TDTUDP.m
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd "$TMPDIR/code/pmat/pMAT v1-2 MATLAB" && cat Functions/DeltaF.m Functions/TrialPETHDeltaF.m Functions/TrialPETHZScore.m Functions/AUCPeak.m; grep -n "BinInput\|PreInput\|PostInput\|BaseL\|Baseline\|BLStart" pmat.m | head -50
```

```
function [Delta490] = DeltaF(Ch490,Ch405,varargin)
% Smooth and process 490 channel and control channel data for fiber
% photometry. 

%Inputs:
% 1--Ch490-GCamp Channel
% 2--Ch405-isosbestic control channel
% 3--Start time- Set a specific sample to start at
% 4--End time-specify a specific ending sample


if length(varargin)==1
    Ch490=Ch490(1,varargin{1}:end)'; %GCaMP
    Ch405=Ch405(1,varargin{1}:end)'; %Isosbestic Control
elseif length(varargin)==2
    Ch490=Ch490(1,varargin{1}:varargin{2})'; %GCaMP
    Ch405=Ch405(1,varargin{1}:varargin{2})'; %Isosbestic Control
end

F490=smooth(Ch490,0.002,'lowess'); 
[... 790 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sSL -m 40 "https://pubmed.ncbi.nlm.nih.gov/?term=Henze+Buzsaki+Action+potential+threshold+hippocampal+pyramidal+2001&format=abstract" | sed 's/<[^>]*>//g' | grep -i "derivative\|threshold" | head
```

Result: the fetched text is not kept.

**Agent**

The code and the figure axes settle several details the Methods leave silent, so I can write the claims file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/a.yaml <<'E'
# Claims for Tuna, Totty, Badarnee, Mourao, Peters, Milad & Maren (2025), Communications Biology
# 8, 1142, doi:10.1038/s42003-025-08580-0, on DANDI:002052.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record (PDF supplied by a person, extracted to
# paper/10.1038-s42003-025-08580-0.txt): main text, Methods, figure legends, the Supplementary
# Results with Figures S1 to S4 (supp1), and the description of additional files (supp2). Figures
# 1 to 6 and S1 to S4 were opened for axes, trial blocks and markers. The Supplementary Data file
# (an xlsx of the source data of each graph) was not under paper/ and was not read; no claim
# needs it, but it could settle some of the readings named below. Of the dataset, only the title,
# description and archive summary were read.
#
# Code read: github.com/marenlab/Aversive-Coding-in-the-Reuniens at commit
# 87cc6d2d3cc464d2b3c3bb754de819755b7cc1c0 (2026-03-01), named under Code availability. It holds
# Behavior_MedPc_.m (freezing bouts from a movement signal, with ZeroOnesCount.m),
# Fiber_photometry_zscore.m (z-score of peri-event dF/F exported from pMAT) and
# Hierarchical_Clustering.ipynb (normalization, smoothing, Ward clustering; the stored run is on CS
# onset, early joined to late extinction). It has no code for the unit z-scores, the CS-evoked
# peaks, the third derivative, the signal power, the fMRI or the statistics. The Methods compute
# dF/F with pMAT; github.com/djamesbarker/pMAT was read at commit
# 320c349fe5068ae1104ce8ba6f862e151459075e.
#
# Data the paper used.
#   Rats, fiber photometry: 9 Long-Evans rats (5 male, 4 female), AAV8-CaMKII-GCaMP6f and an optic
#   fiber in the nucleus reuniens (RE); 470 nm and 410 nm (isosbestic; Figure 2A prints 415 nm)
#   interleaved, 40 Hz each (Neurophotometrics FP3200); freezing from video (VideoFreeze).
#   Conditioning photometry n = 7; context extinction retrieval n = 7 (no freezing data for two
#   females, Figure S1).
#   Rats, single units: 24 implanted, 23 analyzed (13 male, 10 female), 16-channel arrays (21) or
#   32-channel probes (3) in RE, Plexon, 40 kHz, manual sorting; freezing from load cells. Units: 85
#   habituation, 110 conditioning, 115 context extinction, 131 context extinction retrieval, 103
#   cued extinction, 80 extinction retrieval. Units were not followed across days.
#   Sessions, 24 h apart: day 1 habituation, context A, 5 CS (10 s, 2 kHz, 80 dB) at 60 s
#   intervals; day 2 conditioning, context B, 5 CS with a 1 s, 1.0 mA shock (US) at 60 s intervals;
#   days 3 and 4 context extinction and its retrieval, context B, 20 min, no stimuli; days 5 and 6
#   cued extinction, context C, 45 CS alone at 30 s intervals; day 7 extinction retrieval, context
#   C, 5 CS alone at 30 s intervals. 180 s without stimuli before the first CS.
#   Humans: fMRI (BOLD) in 293 (conditioning), 311 (extinction) and 412 (extinction retrieval)
#   participants. The paper offers these data on request only, and the archive's description of
#   DANDI:002052 names the rat recordings alone. The claims on them are kept for coverage; they are
#   the paper's own recordings (data left at its default), and no public archive is named.
#
# Common methods. The criteria cite these by the names in brackets.
#   [FRZ] Freezing. Percentage of time freezing (Methods, Behavioral procedures). A bout is a run of
#     movement at or below 5 (percent) lasting at least 1 s, at 5 samples per s; initiation is its
#     first sample, termination its first sample plus its length (Behavior_MedPc_.m, whose plot
#     labels list 23 animals, so it is the electrophysiology code). The paper gives no VideoFreeze
#     threshold or minimum bout for the photometry rats. Readings: (a) the bouts or freezing
#     percentages stored with the recording, if there are any; (b) the code's rule, 5 percent and
#     1 s. BL is the 180 s before the first CS. A trial's freezing is that of the 10 s CS
#     (Behavior_MedPc_.m separates CS from ITI epochs and averages the CS epochs for the lab's
#     graph; the text says "CS-evoked freezing"); the CS plus the interval after it is a variant.
#     Cued extinction is BL and 9 blocks of 5 trials, context sessions are five 4-min blocks (axes
#     of Figures 2D and 4C).
#   [DAY] Cued extinction ran on two days of 45 trials (Methods; Figure 2C) and the figures show one
#     session of 45. The Results do not say which. Readings: (a) the first day, supported by the
#     variable name Extinctionday1movementdata in Behavior_MedPc_.m and by the rise from a low BL to
#     the highest freezing in block 1; (b) the second day; (c) early trials from the first day and
#     late trials from the second. (a) is the best supported.
#   [DFF] dF/F with pMAT (Methods, Data analysis). For each event window pMAT smooths both channels
#     (lowess, span 0.002), fits the isosbestic to the 470 nm signal by a line, takes (470 - fit) /
#     fit and sets the first point to zero (TrialPETHDeltaF.m, AUCPeak.m); it also drops events
#     closer together than the window. The authors' script reads column 3 of that output, the mean
#     dF/F over the events of an animal. dF/F from one fit over the session (DeltaF.m) is a variant.
#   [PFT] Photometry at freezing transitions. Per animal and session, [DFF] from -2 to 2 s around
#     each initiation and each termination, averaged over events, then z-scored by the mean and SD
#     of the first half of the window (-2 to 0 s); the animal's value is the mean z over the second
#     half, 0 to 2 s (Fiber_photometry_zscore.m; axes of Figure 3C, G, K). Tests over animals, the
#     value against zero (one-sample t, "Start" and "Stop") and Start against Stop (paired t), read
#     from the degrees of freedom and the markers of Figure 3D, H, L; the paper does not name them.
#     Whether bouts shorter than the 2 s window enter is not stated. Readings: (a) all bouts of
#     [FRZ]; (b) only bouts of 2 s or more.
#   [PCS] Photometry at CS onset, CS offset and US. Average peak of the z-scored dF/F (legend of
#     Figure 2M, N). The baseline and the peak's window are not stated. Readings of the baseline:
#     (a) mean and SD of the 2 s before the event (Fiber_photometry_zscore.m, which labels its
#     panels CS Onset and CS Offset); (b) mean and SD of the 5 s before CS onset (axes of Figure 2E
#     to H; pMAT's default baseline), used for onset, offset and US alike; (c) pMAT's own z, median
#     and MAD of that 5 s baseline. Readings of the measure: (i) the maximum in the 2 s after the
#     event (window of the script); (ii) the mean of those 2 s (mean_pos_z in the script). Values
#     are taken on the animal's trace averaged over the trials compared, or trial by trial where
#     Trials is a factor. (a) with (i) is the best supported.
#   [UCS] Units at the CS and US (Methods, Data analysis). Firing rate in 50 ms bins, z-scored to
#     the baseline (CS-free) period and averaged over the trials compared; a unit is CS- or
#     US-responsive when any 50 ms bin in the first 250 ms after CS or US onset has z of 3 or more.
#     Not stated: the baseline's extent and whether z is taken before or after averaging. Readings
#     of the baseline: (a) the 5 s before each CS (axes of Figure 4D); (b) the 180 s before the
#     first CS; (c) all CS-free time of the session. Readings of the order: (i) z per trial, then the
#     mean (the order of the Methods sentence); (ii) the trial-averaged histogram, then z. Early
#     and late extinction are the first and last 10 trials (Results). Evoked firing at onset or
#     offset is the peak z in the 250 ms after it (legend of Figure 4F, G for "peak"; Methods for
#     250 ms, which they give for onsets only).
#   [UFT] Units at freezing transitions. Per unit and session, the firing rate in 50 ms bins from -1
#     to 1 s around each initiation and each termination ([FRZ]), averaged over events; log(1 + x),
#     z-score by the mean and SD of 1 s of baseline, Gaussian smoothing with sigma 3 bins (Methods,
#     Hierarchical clustering analysis; the notebook). The baseline is "the 1-second pre-CS onset or
#     pre-freezing period" (Methods). The notebook takes the first half of each window, which at
#     termination is the last second of freezing. Readings at termination: (a) the second before
#     freezing initiation (Methods as written); (b) the window's own first second (the notebook, and
#     Figure 6A, whose termination trace is centered on zero before time 0). Units with zero SD in
#     the baseline are dropped (notebook). Bins of 50 ms are those of the Methods for all firing,
#     and match the 39 degrees of freedom of the test in Figure 6A (40 bins in 2 s).
#   [PEAK] Freezing against non-freezing firing in Figures 6B, D to I and S4 is "peak normalized
#     firing" per epoch, the second before and the second after the transition. How the peak is
#     signed is not stated. Readings: (a) the maximum in non-freezing and the minimum in freezing
#     epochs, reversed for the clusters that rise with freezing, which is what the signs of the
#     plotted values imply (non-freezing near +0.5 although its baseline mean is zero); (b) the
#     value of largest magnitude, with its sign, in every epoch; (c) the maximum in every epoch. By
#     construction (a) favors the claimed direction, so the mean per epoch is shown as a variant
#     and the notes say whether the effect holds without (a).
#   [CLU] Clustering (Methods; notebook). The two normalized windows of [UFT] (or CS onset and
#     offset) are joined; Euclidean distances on the middle half of the joined matrix (the second
#     after the first event and the second before the second event), Ward linkage, cut at 30% of the
#     largest linkage distance; clusters of fewer than three units dropped. Distances on the whole
#     joined matrix, which the notebook uses for its elbow plot, are a variant.
#   [STAT] p < 0.05; repeated-measures ANOVA followed by Tukey's test (Methods, Statistics), in
#     GraphPad Prism. Sex enters as a between-animal factor where the degrees of freedom show it
#     (F5,35 and F2,14 for 9 rats, F5,105 and F9,189 for 23). Fractional or reduced degrees of
#     freedom (F1.418,7.092; F2,18) show a Geisser-Greenhouse correction in some tests. Where the
#     paper prints whole ones the uncorrected test is the main result and the corrected a variant.
#     Tests are two-sided (not stated; a standard choice).
#   When the readings of a claim give different outcomes, the protocol's rule applies: the reading
#   the paper best supports, as an assumption.
#
# Oddities of the paper, recorded as printed: F10,40 for freezing at extinction retrieval does not
# fit 9 rats and 5 trials; the third-derivative test for extinction has t7 (8 rats) where the
# legend gives n = 9; Figure 4F marks p = 0.004 with three asterisks; Figure 3Q (signal power) has no
# result in the text and is not a claim here.
schema_version: 2
paper: doi:10.1038/s42003-025-08580-0
claims:
- id: fig1b-human-conditioning-cs-plus
  statement: In humans, BOLD activity in the RE during conditioning (first 4 trials) is higher to
    the CS+ than to the CS-, on average and at each of the four trials.
  source: Results, BOLD activity in the human RE, paragraph 2; Figure 1B, Conditioning
  quote: >-
    During conditioning, we observed a differential level of BOLD activity to the CS+ and CS−within
    the RE
  statistics:
  - about: CS+ against CS-, mean of 4 trials
    test: t-test
    statistic: t(291) = 5.44, Cohen's d = 0.32
    p: 0.001
    p_relation: "<"
    ci: {level: 0.95, low: 0.11, high: 0.23}
    n: 293 participants by the legend (291 degrees of freedom)
  - about: main effect of CS
    test: repeated-measures ANOVA
    statistic: F(1, 291) = 29.63
    p: 0.001
    p_relation: "<"
  - about: main effect of Trial
    test: repeated-measures ANOVA
    statistic: F(2.9, 848.4) = 3.76
    p: 0.011
  - about: Trial x CS interaction
    test: repeated-measures ANOVA
    statistic: F(2.9, 844.2) = 0.66
    p: 0.57
  - {about: "CS+ > CS-, trial 1", test: post-hoc, p: 0.033, corrected: FDR}
  - {about: "CS+ > CS-, trial 2", test: post-hoc, p: 0.001, p_relation: "<", corrected: FDR}
  - {about: "CS+ > CS-, trial 3", test: post-hoc, p: 0.02, corrected: FDR}
  - {about: "CS+ > CS-, trial 4", test: post-hoc, p: 0.02, corrected: FDR}
  criterion: >-
    Per participant, the GLM beta averaged over the voxels of the RE mask, for each CS+ and CS- trial
    (Methods, Activation analyses). Reproduced when a paired t-test on the means of the first 4
    trials gives CS+ above CS- at p < 0.05 and the CS effect of the Trial x CS repeated-measures
    ANOVA has p < 0.05; partially reproduced when one of the two holds. Needs the human fMRI data.
- id: fig1b-human-extinction-no-difference
  statement: In humans, the RE's BOLD signal does not differ between CS+ and CS- during extinction
    learning; it falls across trials for both.
  source: Results, BOLD activity in the human RE, paragraph 3; Figure 1B, Extinction
  quote: >-
    During extinction learning, we found no difference between the overall signal to the CS+ and CS−
  statistics:
  - about: CS+ against CS-, mean of 4 trials
    test: t-test
    statistic: t(309) = 1.23, Cohen's d = 0.07
    p: 0.22
    ci: {level: 0.95, low: -0.02, high: 0.10}
    n: 311 participants by the legend (309 degrees of freedom)
  - about: main effect of Trial
    test: repeated-measures ANOVA
    statistic: F(3, 927) = 7.79
    p: 0.001
    p_relation: "<"
  - about: main effect of CS
    test: repeated-measures ANOVA
    statistic: F(1, 309) = 1.51
    p: 0.22
  - about: Trial x CS interaction
    test: repeated-measures ANOVA
    statistic: F(3, 927) = 1.04
    p: 0.37
  criterion: >-
    A claim of absence, on the paper's test, a paired t-test of the mean of the first 4 trials, CS+
    against CS-, at p < 0.05 (Methods, Activation analyses). Reproduced when it is not significant;
    the size of the difference and the Trial effect are reported. Needs the human fMRI data.
- id: fig1b-human-retrieval-cs-plus-early
  statement: In humans, the RE's BOLD signal at extinction retrieval is higher to the CS+ than to the
    CS-, a difference that comes from the first two trials.
  source: Results, BOLD activity in the human RE, paragraph 4; Figure 1B, Extinction retrieval
  quote: >-
    In the extinction retrieval phase, our results pointed to a general heightened BOLD signal in
    response to CS+ compared to CS− ... However, this overall difference was mainly derived from the
    very early trials of the retrieval test (first 2 trials)
  statistics:
  - about: CS+ against CS-, mean of 4 trials
    test: t-test
    statistic: t(411) = 4.07, Cohen's d = 0.20
    p: 0.001
    p_relation: "<"
    ci: {level: 0.95, low: 0.05, high: 0.16}
    n: 412 participants
  - about: main effect of Trial
    test: repeated-measures ANOVA
    statistic: F(2.9, 1208.17) = 7.27
    p: 0.001
    p_relation: "<"
  - about: main effect of CS
    test: repeated-measures ANOVA
    statistic: F(1, 411) = 16.55
    p: 0.001
    p_relation: "<"
  - about: Trial x CS interaction
    test: repeated-measures ANOVA
    statistic: F(2.93, 1204.02) = 2.48
    p: 0.06
  - {about: "CS+ > CS-, trial 1", test: post-hoc, p: 0.004, corrected: FDR}
  - {about: "CS+ > CS-, trial 2", test: post-hoc, p: 0.008, corrected: FDR}
  - {about: "CS+ > CS-, trial 3", test: post-hoc, p: 0.053, corrected: FDR}
  - {about: "CS+ > CS-, trial 4", test: post-hoc, p: 0.84, corrected: FDR}
  criterion: >-
    Measure as in fig1b-human-conditioning-cs-plus. Reproduced when the paired t-test on the means of
    4 trials gives CS+ above CS- at p < 0.05 and the FDR-corrected post-hocs are significant for
    trials 1 and 2 and not for 3 and 4; partially reproduced when only the overall difference holds.
    Needs the human fMRI data.
- id: fig1d-human-intrinsic-connectivity
  statement: In humans, the RE has significant positive intrinsic (resting-state) connectivity with
    the dACC, sgACC, vmPFC, amygdala and hippocampus.
  source: Results, BOLD activity in the human RE, paragraph 5; Figure 1D
  quote: >-
    The connectivity analysis revealed positive significant intrinsic connectivity of the RE with the
    dorsal anterior cingulate cortex (dACC), subgenual ACC (sgACC), ventromedial prefrontal cortex
    (vmPFC), amygdala, and HPC
  criterion: >-
    Seed-based connectivity in CONN, Fisher-transformed correlations of the RE with each of the five
    regions with task activity regressed out, t-tests against zero with FDR (Methods, Intrinsic
    connectivity). Reproduced when all five are positive at corrected p < 0.05, partially when three
    or four are. Needs the human fMRI data.
- id: fig1c-human-no-task-connectivity
  statement: In humans, the RE shows no significant task-related connectivity with these fear-network
    regions during conditioning, extinction or extinction retrieval.
  source: Results, BOLD activity in the human RE, paragraph 5; Figure 1C
  quote: >-
    we found no significant connectivity values with any of the main ‘fear network’ regions during
    conditioning, extinction, and extinction retrieval
  criterion: >-
    A claim of absence, on the paper's test, generalized psychophysiological interaction with the RE
    as seed, CS+ against CS- blocks of the first 8 trials, paired t-tests with FDR at p < 0.05
    (Methods, Task-related connectivity). Reproduced when none of the five regions is significant in
    any phase. Needs the human fMRI data.
- id: fig2d-photometry-habituation-freezing
  statement: The photometry rats freeze little during habituation, with no change across trials.
  source: Results, Calcium activity in the rat RE, paragraph 2; Figure 2D, Habituation
  quote: >-
    despite all animals exhibiting low freezing (no main effect of Trials: F5,35 = 1.171, p = 0.34)
  statistics:
  - about: main effect of Trials
    test: repeated-measures ANOVA
    statistic: F(5, 35) = 1.171
    p: 0.34
    n: 9 rats
  criterion: >-
    A claim of absence, on the paper's test. Freezing by [FRZ], BL and 5 CS trials, ANOVA with Trials
    within and Sex between rats ([STAT]). Reproduced when the Trials effect has p of 0.05 or more;
    the mean freezing per trial is reported.
- id: fig2d-photometry-conditioning-freezing
  statement: The photometry rats acquire conditioned freezing across the five conditioning trials.
  source: Results, Calcium activity in the rat RE, paragraph 2; Figure 2D, Conditioning
  quote: >-
    as animals acquired fear of the CS (main effect of Trials: F5,35 = 5.062, p = 0.0014)
  statistics:
  - about: main effect of Trials
    test: repeated-measures ANOVA
    statistic: F(5, 35) = 5.062
    p: 0.0014
    n: 9 rats
  criterion: >-
    Freezing by [FRZ], BL and 5 CS trials, ANOVA with Trials within and Sex between rats ([STAT]).
    Reproduced when the Trials effect has p < 0.05 and mean freezing in trial 5 is above BL.
- id: fig2e-habituation-cs-response
  statement: RE calcium activity responds moderately to the novel CS during habituation.
  source: Results, Calcium activity in the rat RE, paragraph 2; Figure 2E
  quote: >-
    During habituation, the RE was moderately responsive to the novel CS (Fig. 2E, t8 = 4.688, p =
    0.0016)
  statistics:
  - about: CS-evoked activity in habituation
    test: t-test
    statistic: t(8) = 4.688
    p: 0.0016
    n: 9 rats
  criterion: >-
    CS-onset response by [PCS], averaged over the 5 habituation trials, one value per rat. What the
    t-test compares is not stated; 8 degrees of freedom with 9 rats allow (1) a one-sample test
    against zero and (2) a paired test against the same measure in the pre-CS baseline. Reproduced
    when the response is positive at p < 0.05. A maximum over a window is above zero by chance, so
    the mean (reading ii of [PCS]) is reported beside it.
- id: fig2j-conditioning-cs-evoked
  statement: CS-evoked RE calcium activity rises across conditioning trials, but the increase is not
    statistically significant.
  source: Results, Calcium activity in the rat RE, paragraph 2; Figure 2F, 2I and 2J
  quote: >-
    though the increases in CS-evoked activity were not statistically significant (no main effect of
    Trials: F1.418,7.092 = 1.767, p = 0.2338)
  statistics:
  - about: main effect of Trials, CS-evoked activity
    test: repeated-measures ANOVA
    statistic: F(1.418, 7.092) = 1.767
    p: 0.2338
    n: 7 rats
  criterion: >-
    CS-onset response by [PCS] for each of the 5 conditioning trials. Judged on the paper's test, the
    Trials effect of a Geisser-Greenhouse corrected repeated-measures ANOVA; 5 error degrees of
    freedom per effect degree fit 7 rats with Sex between. Reproduced when the mean of trial 5 is
    above that of trial 1 and the effect has p of 0.05 or more; partially reproduced when it is not
    significant and there is no rise; not reproduced when it is significant. The paper does not
    name the two rats left out of conditioning; all rats with usable conditioning recordings are
    used.
- id: fig2k-us-evoked
  statement: The RE shows strong US-evoked calcium activity from the first conditioning trial, which
    does not change significantly across trials.
  source: Results, Calcium activity in the rat RE, paragraph 2; Figure 2K
  quote: >-
    The RE also showed strong US-evoked activity during the first conditioning trial, which did not
    change significantly across trials (no main effect of Trials: F4,20 = 1.156, p = 0.3597)
  statistics:
  - about: main effect of Trials, US-evoked activity
    test: repeated-measures ANOVA
    statistic: F(4, 20) = 1.156
    p: 0.3597
    n: 7 rats
  criterion: >-
    US-evoked response by [PCS] aligned to US onset, per trial, same rats and ANOVA as
    fig2j-conditioning-cs-evoked, uncorrected degrees of freedom. Reproduced when the Trials effect
    has p of 0.05 or more and the mean first-trial US response exceeds the mean first-trial CS
    response (Figure 2J against 2K; the text gives no test for "strong"); partially reproduced when
    only the first holds.
- id: fig2jk-stimulus-by-trials
  statement: When CS- and US-evoked responses are normalized to each rat's maximum, they change
    differently across conditioning trials (Stimulus x Trials interaction).
  source: Results, Calcium activity in the rat RE, paragraph 2, last sentence
  quote: >-
    A repeated-measures ANOVA on the CS−and US-evoked responses normalized to the percent of maximum
    response for each animal confirmed these observations (Stimulus x Trials interaction: F4,59 =
    2.82, p = 0.033)
  statistics:
  - about: Stimulus x Trials interaction
    test: repeated-measures ANOVA
    statistic: F(4, 59) = 2.82
    p: 0.033
    n: 7 rats
  criterion: >-
    Responses of the two claims this depends on, as a percent of maximum per rat. Not stated is which
    maximum. Readings: (1) each rat's maximum for that stimulus over its 5 trials; (2) each rat's
    maximum over both stimuli. The printed 59 error degrees of freedom fit neither a fully
    repeated-measures design on 7 rats (24) nor a stated model, so the main test is the
    repeated-measures ANOVA the text names, Stimulus and Trials within rats, and an ANOVA with rat
    as a random intercept only is a variant. Reproduced when the interaction has p < 0.05.
  depends_on: [fig2j-conditioning-cs-evoked, fig2k-us-evoked]
- id: fig2d-photometry-extinction-freezing
  statement: The photometry rats extinguish freezing to the CS across the cued extinction session.
  source: Results, Calcium activity in the rat RE, paragraph 3; Figure 2D, Cued Extinction
  quote: >-
    all animals successfully extinguished fear to CS and exhibited a reduction in freezing across
    trials (main effect of Trial blocks: F2,18 = 6.408, p = 0.006)
  statistics:
  - about: main effect of Trial blocks
    test: repeated-measures ANOVA
    statistic: F(2, 18) = 6.408
    p: 0.006
    n: 9 rats
  criterion: >-
    Freezing by [FRZ] and [DAY], BL and 9 blocks of 5 trials, ANOVA with Trial blocks within and Sex
    between rats, Geisser-Greenhouse corrected ([STAT]). Reproduced when the block effect has p <
    0.05 and mean freezing in block 9 is below block 1.
- id: figs1a-photometry-extinction-sex
  statement: In the photometry rats, females freeze less than males during cued extinction, with a
    similar rate of extinction.
  source: Results, Calcium activity in the rat RE, paragraph 3; Figure S1A, Extinction
  quote: >-
    There was a sex difference with the females showing less freezing compared to males (main effect
    of Sex: F1,7 = 34.45, p = 0.0006) but similar rates of extinction learning (no Sex x Trial blocks
    interaction: F9,63 = 1.057, p = 0.4067)
  statistics:
  - about: main effect of Sex
    test: repeated-measures ANOVA
    statistic: F(1, 7) = 34.45
    p: 0.0006
    n: 5 male and 4 female rats
  - about: Sex x Trial blocks interaction
    test: repeated-measures ANOVA
    statistic: F(9, 63) = 1.057
    p: 0.4067
  criterion: >-
    The ANOVA of fig2d-photometry-extinction-freezing. Reproduced when Sex has p < 0.05 with females
    lower and the interaction has p of 0.05 or more; partially reproduced when only the Sex effect
    holds.
  depends_on: [fig2d-photometry-extinction-freezing]
- id: fig2m-cs-onset-decreases
  statement: RE calcium responses at CS onset are larger in the first five than in the last five
    trials of cued extinction.
  source: Results, Calcium activity in the rat RE, paragraph 3; Figure 2G, 2L and 2M
  quote: >-
    we compared CS-evoked activity at the CS onset during early (first five) vs late (last five)
    extinction trials and observed a significant difference (main effect of Time: F2,14 = 12.13, p =
    0.0013; Early vs Late posthoc: p = 0.0056)
  statistics:
  - about: main effect of Time (early, late, extinction retrieval)
    test: repeated-measures ANOVA
    statistic: F(2, 14) = 12.13
    p: 0.0013
    n: 9 rats
  - {about: early against late extinction, test: Tukey post-hoc, p: 0.0056}
  criterion: >-
    CS-onset response by [PCS] and [DAY], per rat, for the first 5 and last 5 of the 45 extinction
    trials and the 5 retrieval trials. ANOVA with Time within and Sex between rats (the degrees of
    freedom), then Tukey. Reproduced when Time has p < 0.05 and early exceeds late at p < 0.05;
    partially reproduced when only the Time effect holds with early above late.
- id: fig2n-cs-offset-decreases
  statement: RE calcium activity rises at CS offset in early extinction trials, and this response
    diminishes across extinction.
  source: Results, Calcium activity in the rat RE, paragraph 3; Figure 2G and 2N
  quote: >-
    The RE also displayed increased activity at the time of CS offset; this effect was evident during
    early extinction trials, which diminished across extinction training (main effect of Time: F2,14 =
    12.72, p = 0.0013; Early vs Late post-hoc: p = 0.0102)
  statistics:
  - about: main effect of Time (early, late, extinction retrieval)
    test: repeated-measures ANOVA
    statistic: F(2, 14) = 12.72
    p: 0.0013
    n: 9 rats
  - {about: early against late extinction, test: Tukey post-hoc, p: 0.0102}
  criterion: >-
    CS-offset response by [PCS] and [DAY], trials and ANOVA as in fig2m-cs-onset-decreases.
    Reproduced when the mean early response is above zero, Time has p < 0.05 and early exceeds late
    at p < 0.05; partially reproduced when the post-hoc fails and the rest holds.
- id: fig2d-photometry-retrieval-freezing
  statement: The photometry rats freeze little at extinction retrieval, with no change across trials.
  source: Results, Calcium activity in the rat RE, paragraph 4; Figure 2D, Extinction Retrieval
  quote: >-
    During extinction retrieval, all animals displayed low freezing levels, demonstrating successful
    extinction memory retrieval (no main effect of Trials: F10,40 = 1.17, p = 0.3365)
  statistics:
  - about: main effect of Trials
    test: repeated-measures ANOVA
    statistic: F(10, 40) = 1.17
    p: 0.3365
    n: 9 rats by the legend
  criterion: >-
    A claim of absence, on the paper's test. Freezing by [FRZ], BL and 5 CS trials, ANOVA with Trials
    within and Sex between rats. The printed F10,40 fits no design the text gives, so the design of
    the other five-trial sessions (F5,35) is used. Reproduced when Trials has p of 0.05 or more; mean
    freezing is reported beside the first extinction block.
- id: fig2mn-retrieval-low
  statement: At extinction retrieval, CS-evoked RE calcium activity is lower than in early extinction
    and like that of late extinction, at both CS onset and offset.
  source: Results, Calcium activity in the rat RE, paragraph 4; Figure 2H, 2M and 2N
  quote: >-
    We found that CS-evoked activity in the RE was also low (Fig. 2H) compared to early extinction for
    both CS onset (Tukey’s post-hoc: p = 0.0114) and CS offset (Tukey’s post-hoc: p = 0.0103);
    CS-evoked activity during the retrieval trials was like late extinction activity for both CS onset
    and offset (p > 0.05)
  statistics:
  - {about: "early extinction against retrieval, CS onset", test: Tukey post-hoc, p: 0.0114, n: 9 rats}
  - {about: "early extinction against retrieval, CS offset", test: Tukey post-hoc, p: 0.0103, n: 9 rats}
  - {about: "late extinction against retrieval, onset and offset", test: Tukey post-hoc, p: 0.05, p_relation: ">"}
  criterion: >-
    Tukey comparisons of the two ANOVAs this depends on. Reproduced when retrieval is below early
    extinction at p < 0.05 and does not differ from late extinction, for onset and for offset;
    partially reproduced when this holds for one of the two.
  depends_on: [fig2m-cs-onset-decreases, fig2n-cs-offset-decreases]
- id: fig2o-calcium-freezing-correlation
  statement: CS-evoked RE calcium activity correlates positively with CS-evoked freezing across early
    extinction, late extinction and extinction retrieval (r2 = 0.376).
  source: Results, Calcium activity in the rat RE, paragraph 4; Figure 2O
  quote: >-
    CS-evoked calcium activity in the RE strongly correlates with CS-evoked freezing behavior across
    extinction and extinction retrieval (Fig. 2O, r2 = .376, p = 0.0007)
  statistics:
  - test: linear regression
    statistic: r2 = .376
    p: 0.0007
    n: 27 points, 9 rats in 3 phases (Figure 2O)
  expected:
  - {quantity: r2 of CS-onset response on freezing, value: 0.376, tolerance: 0.0376}
  criterion: >-
    One point per rat and phase (legend of Figure 2O), the CS-onset response of
    fig2m-cs-onset-decreases against mean freezing ([FRZ]) in the same trials; ordinary least
    squares over all points. Reproduced when the slope is positive at p < 0.05 and r2 is within
    tolerance under one reading; partially reproduced when the slope holds and r2 does not.
  depends_on: [fig2m-cs-onset-decreases]
- id: fig3a-context-freezing
  statement: The photometry rats freeze more during context extinction and context retrieval than
    during habituation; the fall from extinction to retrieval is not significant.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 1; Figure 3A
  quote: >-
    Animals showed high freezing levels during context extinction and context retrieval sessions
    compared to habituation (mixed model main effect: p < 0.0001; Hab vs Ext post-hoc: p < 0.0001, Hab
    vs Ret post-hoc: p = 0.0018)
  statistics:
  - {about: main effect of session, test: mixed model, p: 0.0001, p_relation: "<", n: "9, 9 and 7 rats"}
  - {about: habituation against context extinction, test: post-hoc, p: 0.0001, p_relation: "<"}
  - {about: habituation against context retrieval, test: post-hoc, p: 0.0018}
  - {about: context extinction against context retrieval, test: post-hoc, p: 0.0644, p_relation: "<"}
  criterion: >-
    Average freezing per rat and session ([FRZ]), mixed model with session fixed and rat random, Tukey
    post-hocs ([STAT]). For habituation the text says exposure to a context before conditioning.
    Readings: (1) the whole habituation session; (2) its 180 s before the first CS. Reproduced when
    both comparisons with habituation have p < 0.05 with habituation lower and extinction does not
    differ from retrieval (p of 0.05 or more); partially reproduced when the first two hold alone.
- id: fig3d-habituation-no-change
  statement: During habituation, RE calcium activity does not change between bouts of activity and
    immobility.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 2; Figure 3C and 3D
  quote: >-
    We found no significant changes in RE activity between bouts of activity and immobility during the
    habituation session (Fig. 3C-D, Start vs Stop: t5 = 0.819, p = 0.45)
  statistics:
  - {about: Start against Stop, test: t-test, statistic: t(5) = 0.819, p: 0.45, n: 6 rats}
  criterion: >-
    A claim of absence, on the paper's test. Method [PFT] on the habituation session. The paper does
    not say why 6 of 9 rats enter; the rats with at least one immobility bout are used. Reproduced
    when Start against Stop has p of 0.05 or more; the tests against zero (ns in Figure 3D) are
    reported.
- id: fig3h-extinction-transitions
  statement: During context extinction, RE calcium activity falls at freezing initiation and rises at
    freezing termination.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 2; Figure 3G and 3H
  quote: >-
    initiation of freezing behavior was associated with a marked decrease in RE activity (Fig. 3H, L,
    Extinction: Start: t8 = 4.239, p = 0.0028; Retrieval: Start: t6 = 4.099, p = 0.0064), whereas
    termination of freezing was associated with an increase in RE activity (Fig. 3H, L, Extinction:
    Stop: t8 = 6.254, p = 0.0002
  statistics:
  - {about: Start, test: t-test, statistic: t(8) = 4.239, p: 0.0028, n: 9 rats}
  - {about: Stop, test: t-test, statistic: t(8) = 6.254, p: 0.0002, n: 9 rats}
  criterion: >-
    Method [PFT] on the context extinction session. Reproduced when Start is below zero and Stop above
    zero, each at p < 0.05; partially reproduced when one of them is. Start against Stop (*** in
    Figure 3H) is reported.
- id: fig3l-retrieval-transitions
  statement: During context extinction retrieval, RE calcium activity falls at freezing initiation and
    rises at freezing termination.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 2; Figure 3K and 3L
  quote: >-
    Retrieval: Start: t6 = 4.099, p = 0.0064), whereas termination of freezing was associated with an
    increase in RE activity ... Retrieval: Stop: t6 = 6.858, p = .0005
  statistics:
  - {about: Start, test: t-test, statistic: t(6) = 4.099, p: 0.0064, n: 7 rats}
  - {about: Stop, test: t-test, statistic: t(6) = 6.858, p: 0.0005, n: 7 rats}
  criterion: >-
    Method [PFT] on the context extinction retrieval session. Reproduced when Start is below zero and
    Stop above zero, each at p < 0.05; partially reproduced when one of them is.
- id: fig3n-activity-leads-termination
  statement: The rise in RE calcium activity begins about 500 ms before freezing ends, in both context
    extinction and retrieval.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 2; Figure 3M and 3N
  quote: >-
    we used the third derivative of smoothed and averaged calcium traces40 (Fig. 3M) and found that the
    increase in RE activity began ~500 ms prior to freezing termination (Fig. 3N, Extinction: t7 =
    11.67, p < .0001; Retrieval: t6 = 7.767, p = 0.0002)
  statistics:
  - {about: "extinction, onset time against zero", test: t-test, statistic: t(7) = 11.67, p: 0.0001, p_relation: "<", n: 9 rats by the legend (7 degrees of freedom)}
  - {about: "retrieval, onset time against zero", test: t-test, statistic: t(6) = 7.767, p: 0.0002, n: 7 rats}
  expected:
  - {quantity: "mean lead of RE activation before freezing end, context extinction", value: 0.5, tolerance: 0.12, unit: s}
  - {quantity: "mean lead of RE activation before freezing end, context retrieval", value: 0.5, tolerance: 0.12, unit: s}
  criterion: >-
    Per rat and session, the z-scored trace of [PFT] at termination, averaged over bouts and smoothed;
    the onset is the time of the maximum of its third derivative in the second before freezing ends
    (Figure 3M, window -1 to 1 s, arrow on that peak). The smoothing is not given and could move the
    result. Readings: (1) the notebook's Gaussian filter, sigma 3 samples, on the 40 Hz trace; (2)
    the same filter with sigma 3 bins of 50 ms, the time scale it has for units; (3) pMAT's lowess
    alone. The times are tested against zero per session (one-sample t, from the degrees of freedom
    and markers of Figure 3N). The tolerance is wider than 10% because the text says "~500 ms" for
    two days whose plotted means are near 0.54 and 0.39 s. Reproduced when both sessions have a
    lead above zero at p < 0.05 and both means are within tolerance; partially reproduced when the
    tests hold and a mean is outside.
- id: fig3n-closer-in-retrieval
  statement: The rise in RE activity starts closer to freezing termination during context retrieval
    than during context extinction.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 2; Figure 3N
  quote: >-
    increases in RE activity occurred in closer temporal proximity to freezing termination during
    retrieval compared to extinction (Fig. 3N; t5 = 2.795, p = 0.0382)
  statistics:
  - {about: extinction against retrieval, test: t-test, statistic: t(5) = 2.795, p: 0.0382, n: 6 rats (from the degrees of freedom of a paired test)}
  criterion: >-
    The onset times of fig3n-activity-leads-termination, paired t-test over the rats with both sessions
    (5 degrees of freedom allow a paired test only). Reproduced when the lead is shorter in retrieval
    at p < 0.05. The rat dropped to reach 6 is not named; all rats with both are used.
  depends_on: [fig3n-activity-leads-termination]
- id: fig3ei-extinction-retrieval-same-size
  statement: The size of the RE activity change at freezing initiation and at termination does not
    differ between context extinction and context retrieval.
  source: Results, RE calcium activity tracks defensive freezing behavior, paragraph 2; Figure 3E and 3I
  quote: >-
    there was no difference between extinction and retrieval days on freezing driven RE activation (Fig.
    3E, Ext vs Ret post-hoc: p = 0.5047) or suppression (Fig. 3I, Ext vs Ret post-hoc: p = 0.7503)
  statistics:
  - {about: "Figure 3E, extinction against retrieval", test: post-hoc, p: 0.5047, n: 9 and 7 rats}
  - {about: "Figure 3I, extinction against retrieval", test: post-hoc, p: 0.7503, n: 9 and 7 rats}
  criterion: >-
    A claim of absence, on the paper's test. The [PFT] values at initiation (Figure 3E) and termination
    (3I) for habituation, extinction and retrieval (6, 9 and 7 rats), one model for each with session
    fixed and rat random (as for Figure 3A; the test is not named for these panels), Tukey post-hocs.
    Reproduced when extinction and retrieval do not differ at p < 0.05 in either panel. The legend
    makes 3E initiation and 3I termination, while the sentence words them the other way; the claim
    holds for both. Comparisons with habituation (significant for termination only in the figure) are
    reported.
  depends_on: [fig3d-habituation-no-change, fig3h-extinction-transitions, fig3l-retrieval-transitions]
- id: fig3op-slope-same
  statement: The time and the amplitude of the maximum slope of RE activity around freezing termination
    do not differ between context extinction and retrieval.
  source: Figure 3O and 3P
  inferred: Read from the "ns" markers in Figure 3O and 3P; the legend defines the measures and no
    sentence states the result.
  criterion: >-
    A claim of absence. On the smoothed traces of fig3n-activity-leads-termination, the time and height
    of the maximum of the first derivative within -1 to 1 s of freezing end (Figure 3M; the legend says
    "prior to freezing termination", but plotted times fall on both sides of zero). The test is not
    named; the paired t-test of Figure 3N is used. Reproduced when neither measure differs at p < 0.05.
  depends_on: [fig3n-activity-leads-termination]
- id: figs2b-iti-transitions
  statement: In the inter-trial intervals of cued extinction, RE calcium activity falls at freezing
    initiation and rises at termination, and the two differ.
  source: Figure S2A and S2B, legend; Results, RE calcium activity tracks defensive freezing behavior,
    paragraph 2
  quote: >-
    During cued extinction ITIs (A), freezing initiation was associated with significant decreases in RE
    activity (B, Start: t6 = 2.951, p = .0256) while freezing termination was associated with significant
    increases in RE activity (B, Stop: t6 = 3.006, p = .0238), with a significant difference between the
    two (Start vs Stop: t6 = 3.557, p = .012)
  statistics:
  - {about: Start, test: t-test, statistic: t(6) = 2.951, p: 0.0256, n: 7 rats}
  - {about: Stop, test: t-test, statistic: t(6) = 3.006, p: 0.0238, n: 7 rats}
  - {about: Start against Stop, test: t-test, statistic: t(6) = 3.557, p: 0.012, n: 7 rats}
  criterion: >-
    Method [PFT] with [DAY], for transitions that fall in the 30 s intervals between CSs. The paper does
    not say which 7 of 9 rats enter, nor how a window that crosses a CS edge is treated. All rats with
    transitions are used; the readings are (1) assignment by the time of the transition and (2) only
    windows wholly inside an interval. Reproduced when Start is below zero, Stop above zero and the two
    differ, each at p < 0.05; partially reproduced when they differ and only one test against zero holds.
- id: figs2d-cs-transitions
  statement: During the CSs of cued extinction, RE calcium activity falls at freezing initiation and
    rises at termination, and the two differ.
  source: Figure S2C and S2D, legend
  quote: >-
    During CSs (C), freezing initiation was associated with significant decreases in activity (D, Start:
    t6 = 3.053, p = .0224) while freezing termination was associated with significant increases in
    activity (D, Stop: t6 = 2.51, p = .0459), with a significant difference between the two (Start vs
    Stop: t6 = 3.106, p = .0209)
  statistics:
  - {about: Start, test: t-test, statistic: t(6) = 3.053, p: 0.0224, n: 7 rats}
  - {about: Stop, test: t-test, statistic: t(6) = 2.51, p: 0.0459, n: 7 rats}
  - {about: Start against Stop, test: t-test, statistic: t(6) = 3.106, p: 0.0209, n: 7 rats}
  criterion: >-
    As figs2b-iti-transitions, with its readings and outcomes, for transitions during the 10 s CSs.
E
cat > $TMPDIR/b.yaml <<'E'
- id: fig4c-units-habituation-freezing
  statement: The electrophysiology rats freeze little during habituation, with no change across trials
    and no sex difference.
  source: Results, Single-unit activity in the RE, paragraph 3; Figure 4C, Habituation
  quote: >-
    Animals showed low freezing levels during habituation (Fig. 4C, Habituation) (no main effect of
    Trials: F5,105 = 0.39, p = 0.85), with no sex difference(F1,21 = 2.06,p = 0.17)
  statistics:
  - {about: main effect of Trials, test: repeated-measures ANOVA, statistic: "F(5, 105) = 0.39", p: 0.85, n: 23 rats}
  - {about: main effect of Sex, test: repeated-measures ANOVA, statistic: "F(1, 21) = 2.06", p: 0.17, n: 13 male and 10 female rats}
  criterion: >-
    A claim of absence, on the paper's test. Freezing by [FRZ], BL and 5 CS trials, ANOVA with Trials
    within and Sex between rats ([STAT]). Reproduced when neither effect has p < 0.05; mean freezing is
    reported.
- id: fig4c-units-conditioning-freezing
  statement: The electrophysiology rats acquire freezing to the CS during conditioning.
  source: Results, Single-unit activity in the RE, paragraph 3; Figure 4C, Conditioning
  quote: >-
    Animals acquired freezing to the CSs during conditioning (Fig. 4C Conditioning) (main effect of
    Trials: F5,105 = 37.86, p < 0.0001)
  statistics:
  - {about: main effect of Trials, test: repeated-measures ANOVA, statistic: "F(5, 105) = 37.86", p: 0.0001, p_relation: "<", n: 23 rats}
  criterion: >-
    ANOVA as in fig4c-units-habituation-freezing, on the conditioning session. Reproduced when Trials
    has p < 0.05 and mean freezing in trial 5 is above BL.
- id: figs1b-units-conditioning-sex
  statement: In the electrophysiology rats, males freeze more than females during conditioning, with
    similar rates of learning.
  source: Results, Single-unit activity in the RE, paragraph 3; Figure S1B, Conditioning
  quote: >-
    males showing overall higher freezing compared to females (main effect of Sex: F1,21 = 14.20, p =
    0.0011) yet similar rates of learning (no Trials x Sex interaction: F5,105 = 1.74, p = 0.131
  statistics:
  - {about: main effect of Sex, test: repeated-measures ANOVA, statistic: "F(1, 21) = 14.20", p: 0.0011, n: 13 male and 10 female rats}
  - {about: Trials x Sex interaction, test: repeated-measures ANOVA, statistic: "F(5, 105) = 1.74", p: 0.131}
  criterion: >-
    The ANOVA of fig4c-units-conditioning-freezing. Reproduced when Sex has p < 0.05 with males higher
    and the interaction has p of 0.05 or more; partially reproduced when only the Sex effect holds.
  depends_on: [fig4c-units-conditioning-freezing]
- id: fig4c-units-extinction-freezing
  statement: The electrophysiology rats extinguish freezing to the CS across cued extinction, with no
    sex difference or interaction.
  source: Results, Single-unit activity in the RE, paragraph 4; Figure 4C, Cued Extinction
  quote: >-
    animals extinguished fear to the CS as evidenced by robust decrease in freezing across trials (main
    effect of Trial blocks: F9,189 = 23.60, p < 0.0001) (Fig. 4C Cued Extinction). There was no sex
    difference (F1,21 = 3.86, p = 0.063) or Trial blocks x Sex interaction (F9,189 = 1.135, p = 0.3397)
  statistics:
  - {about: main effect of Trial blocks, test: repeated-measures ANOVA, statistic: "F(9, 189) = 23.60", p: 0.0001, p_relation: "<", n: 23 rats}
  - {about: main effect of Sex, test: repeated-measures ANOVA, statistic: "F(1, 21) = 3.86", p: 0.063}
  - {about: Trial blocks x Sex interaction, test: repeated-measures ANOVA, statistic: "F(9, 189) = 1.135", p: 0.3397}
  criterion: >-
    Freezing by [FRZ] and [DAY], BL and 9 blocks of 5 trials, ANOVA with Trial blocks within and Sex
    between rats. Reproduced when the block effect has p < 0.05, mean freezing in block 9 is below block
    1, and Sex and the interaction have p of 0.05 or more; partially reproduced when only the first two
    hold.
- id: fig4c-units-retrieval-freezing
  statement: The electrophysiology rats freeze less at extinction retrieval than during extinction
    training, with no sex difference.
  source: Results, Single-unit activity in the RE, paragraph 6; Figure 4C, Extinction Retrieval
  quote: >-
    substantially lower freezing compared to extinction training (t22 = 4.454, p = 0.0002). There was no
    sex difference (F1,21 = 0.003, p = 0.9567) or Trials x Sex interaction (F5,105 = 0.3895, p = 0.855)
  statistics:
  - {about: extinction retrieval against extinction training, test: t-test, statistic: t(22) = 4.454, p: 0.0002, n: 23 rats}
  - {about: main effect of Sex at retrieval, test: repeated-measures ANOVA, statistic: "F(1, 21) = 0.003", p: 0.9567}
  - {about: Trials x Sex interaction at retrieval, test: repeated-measures ANOVA, statistic: "F(5, 105) = 0.3895", p: 0.855}
  criterion: >-
    Paired t-test over rats (22 degrees of freedom, 23 rats) of mean CS freezing at retrieval ([FRZ])
    against extinction training ([DAY]). The trials averaged for training are not stated. Readings: (1)
    all 45 trials; (2) the first block of 5. Reproduced when retrieval is lower at p < 0.05 and, in the
    ANOVA on BL and 5 retrieval trials, Sex and the interaction have p of 0.05 or more; partially
    reproduced when only the t-test holds.
- id: fig4d-habituation-units-unresponsive
  statement: Most RE neurons recorded in habituation do not respond to the CS (77 of 85).
  source: Results, Single-unit activity in the RE, paragraph 3; Figure 4D, Habituation
  quote: >-
    Single-unit recordings yielded 85 recorded neurons during habituation, most of which remained
    unresponsive to the CSs (77/85)
  expected:
  - {quantity: units recorded in habituation, value: 85, tolerance: 8.5, unit: units}
  - {quantity: fraction of habituation units not CS-responsive, value: 0.906, tolerance: 0.0906}
  criterion: >-
    CS responsiveness by [UCS] over the 5 habituation trials. Reproduced when both values are within
    tolerance under one reading; partially reproduced when the fraction is and the unit count is not.
- id: fig4e-conditioning-response-types
  statement: Of 110 RE neurons recorded in conditioning, 72 respond to the CS, the US or both; 8 to the
    CS only, 47 to the US only and 17 to both, and 38 do not respond.
  source: Results, Single-unit activity in the RE, paragraph 3; Figure 4E
  quote: >-
    A total of 110 neurons were recorded during conditioning. Of ... these neurons, 72 responded to
    either the CS, US, or both. Eight were exclusively responsive to the CS ( ≥3 z-score, see Methods), 47
    were responsive only to the US, 17 were responsive to both the CS and US, and 38 were unresponsive
  expected:
  - {quantity: units recorded in conditioning, value: 110, tolerance: 11, unit: units}
  - {quantity: CS-only units, value: 8, tolerance: 0.8, unit: units}
  - {quantity: US-only units, value: 47, tolerance: 4.7, unit: units}
  - {quantity: CS and US units, value: 17, tolerance: 1.7, unit: units}
  - {quantity: unresponsive units, value: 38, tolerance: 3.8, unit: units}
  criterion: >-
    CS and US responsiveness by [UCS] over the 5 conditioning trials. For the US, windows start at shock
    onset. Reproduced when all counts are within tolerance under one reading; partially reproduced when
    US-only units are the largest responsive class and CS-only the smallest, as in Figure 4E.
- id: fig4d-conditioning-cs-us-similar
  statement: The CS-responsive neurons of conditioning (25 of 110) raise their firing to both the CS and
    the US, with no significant difference between the two.
  source: Results, Single-unit activity in the RE, paragraph 3; Figure 4D, Conditioning
  quote: >-
    Average normalized firing of the CS-responsive neurons (25/110) revealed increased firing with the CS
    and US presentations, with no significant difference between the two (Wilcoxon signed rank test, p =
    0.1771)
  statistics:
  - {about: CS-evoked against US-evoked firing, test: Wilcoxon signed rank test, p: 0.1771, n: 25 units}
  criterion: >-
    A claim of absence, on the paper's test, a Wilcoxon signed-rank test over the CS-responsive units. The
    value compared is not stated. Readings: (1) peak z in the 250 ms after CS and after US onset; (2)
    mean z in the same windows; (3) the pairs are the five 50 ms bins of the population average, not
    units. Units are the pairs in the main result. Reproduced when the paper's test does not find a
    difference at p < 0.05 and mean firing is above baseline after both stimuli.
  depends_on: [fig4e-conditioning-response-types]
- id: fig4d-extinction-onset-decreases
  statement: Of 103 RE neurons recorded in cued extinction 40 are CS-responsive, and their response at CS
    onset is larger in early (first 10) than in late (last 10) trials.
  source: Results, Single-unit activity in the RE, paragraph 4; Figure 4D, Early Ext and Late Ext
  quote: >-
    Extinction recordings yielded 103 neurons, 40 of which were CS-responsive. Confirming fiber photometric
    recordings, CS responsiveness was greater at CS−onset during early extinction (first 10) compared to
    late extinction (last 10) trials (Wilcoxon signed rank test, p = 0.0006)
  statistics:
  - {about: "early against late extinction, CS onset", test: Wilcoxon signed rank test, p: 0.0006, n: 40 CS-responsive units}
  expected:
  - {quantity: units recorded in cued extinction, value: 103, tolerance: 10.3, unit: units}
  - {quantity: CS-responsive units in cued extinction, value: 40, tolerance: 4, unit: units}
  criterion: >-
    Responsiveness by [UCS] and [DAY], in the first 10 trials; the 40 units equal the 19 fear
    non-decrement and 21 fear cells of Figure 5, which are the units responsive in early extinction.
    Wilcoxon signed-rank test of early against late CS-onset firing over these units; the measure is (1)
    the peak or (2) the mean z in the 250 ms after onset. Reproduced when both counts are within tolerance
    under one reading and early exceeds late at p < 0.05; partially reproduced when only the test holds.
    Because the units are selected on early trials, a fall in late trials is expected in part from the
    selection; the same test on all units is shown as a variant.
- id: fig4d-extinction-offset-decreases
  statement: CS-responsive RE neurons raise their firing at CS offset in early extinction, and this
    diminishes across extinction.
  source: Results, Single-unit activity in the RE, paragraph 5; Figure 4D, Early Ext and Late Ext
  quote: >-
    CS responsive neurons also showed increased firing at CS offset during early extinction, which
    diminished across extinction training (Wilcoxon signed rank test, p < 0.0001, Fig. 4D, Early Ext vs
    Late Ext)
  statistics:
  - {about: "early against late extinction, CS offset", test: Wilcoxon signed rank test, p: 0.0001, p_relation: "<", n: 40 CS-responsive units}
  criterion: >-
    The units and readings of fig4d-extinction-onset-decreases, firing in the 250 ms after CS offset
    ([UCS]). Reproduced when the mean early response is above baseline and early exceeds late at p < 0.05.
  depends_on: [fig4d-extinction-onset-decreases]
- id: results-cs-latency
  statement: In early extinction, CS-responsive RE neurons increase their firing about 70 ms after CS
    onset, with firing significantly raised between 70 and 90 ms.
  source: Results, Single-unit activity in the RE, paragraph 4
  quote: >-
    CS-responsive neurons, on average, exhibited increases in activity roughly 70 ms after CS onset, with
    significantly higher firing rates between 70–90 ms (Wilcoxon signed rank test, ps < 0.0005)
  statistics:
  - {about: firing between 70 and 90 ms after CS onset, test: Wilcoxon signed rank test, p: 0.0005, p_relation: "<", n: 40 CS-responsive units}
  expected:
  - {quantity: mean latency of CS-responsive units, value: 70, tolerance: 10, unit: ms}
  criterion: >-
    Firing in 10 ms bins over the first 10 extinction trials, z-scored to the baseline ([UCS], [DAY]); a
    unit's latency is its earliest bin with z of 3 or more, averaged over CS-responsive units (Methods,
    Data analysis). Bins are searched within 250 ms of onset, the window for responses; units with no such
    bin have no latency. The tolerance is one bin, as the text says "roughly". What the Wilcoxon test
    compares is not stated. Readings: (1) each unit's z in the 70 to 80 and 80 to 90 ms bins against zero;
    (2) against its mean in the baseline bins just before onset. Reproduced when the mean latency is within
    tolerance and both bins are raised at p < 0.05; partially reproduced when one of the two holds.
  depends_on: [fig4d-extinction-onset-decreases]
- id: fig4h-unit-freezing-correlation
  statement: CS-evoked RE firing during early and late extinction correlates positively with CS-evoked
    freezing (r2 = 0.0981).
  source: Results, Single-unit activity in the RE, paragraph 5; Figure 4H
  quote: >-
    CS-evoked firing in the RE during early and late extinction was positively correlated with CS-evoked
    freezing (Fig. 4H, r2 = 0.0981, p = 0.0385)
  statistics:
  - {test: linear regression, statistic: r2 = 0.0981, p: 0.0385, n: "44 points, 22 rats in early and late extinction"}
  expected:
  - {quantity: r2 of CS-onset peak firing on freezing, value: 0.0981, tolerance: 0.00981}
  criterion: >-
    One point per rat for early and for late extinction, the values of fig4f-all-units-onset against mean
    freezing ([FRZ]) in the same 10 trials, ordinary least squares over all points. The reported p follows
    from this r2 with 44 points. Reproduced when the slope is positive at p < 0.05 and r2 is within
    tolerance under one reading; partially reproduced when only the slope holds.
  depends_on: [fig4f-all-units-onset]
- id: fig4d-retrieval-responsive-units
  statement: At extinction retrieval a small population of RE neurons is CS-responsive (14 of 80), and
    these fire strongly at CS onset.
  source: Results, Single-unit activity in the RE, paragraph 6; Figure 4D, Ext Retrieval
  quote: >-
    Of the 80 neurons recorded during extinction retrieval, a small population was CS-responsive (14/80).
    These neurons fired strongly at the CS onset
  expected:
  - {quantity: units recorded in extinction retrieval, value: 80, tolerance: 8, unit: units}
  - {quantity: CS-responsive units in extinction retrieval, value: 14, tolerance: 1.4, unit: units}
  criterion: >-
    Responsiveness by [UCS] over the 5 retrieval trials. No test is given for "strongly"; it is read from
    Figure 4D, where the peak of the population average is above that of early extinction. Reproduced when
    both counts are within tolerance under one reading and the peak of the responsive units' average in the
    250 ms after onset exceeds that of the CS-responsive units of early extinction; partially reproduced
    when one of the two parts holds.
  depends_on: [fig4d-extinction-onset-decreases]
- id: fig4i-retrieval-negative-slope
  statement: At extinction retrieval, CS-evoked firing has a negative but not significant slope with
    freezing.
  source: Results, Single-unit activity in the RE, paragraph 6; Figure 4I
  quote: >-
    CS-evoked firing during extinction revealed a negative slope with freezing behavior, although not
    significant (Fig. 4I, p > 0.05)
  statistics:
  - {about: "p as printed in Figure 4I", test: linear regression, statistic: R2 = .0245, p: 0.4937, n: 21 rats}
  - {about: "p as printed in the text", test: linear regression, p: 0.05, p_relation: ">", n: 21 rats}
  criterion: >-
    Regression as in fig4h-unit-freezing-correlation, one point per rat at extinction retrieval (legend and
    title of Figure 4I; the sentence says "extinction"). Reproduced when the slope is negative and its p is
    0.05 or more; not reproduced when the slope is positive or significant.
  depends_on: [fig4f-all-units-onset]
- id: fig4f-all-units-onset
  statement: Over all recorded neurons averaged within rats, CS-onset firing falls from early extinction to
    late extinction to extinction retrieval, and is higher in early extinction than at retrieval.
  source: Results, Single-unit activity in the RE, paragraph 7; Figure 4F
  quote: >-
    we observed decreased firing over time (main effect of Time: F2,40 = 8.76, p = 0.0007). CS onset firing
    was significantly higher during early extinction compared to extinction retrieval (Early Ext vs Ext Ret
    post-hoc: p = 0.004)
  statistics:
  - {about: main effect of Time, test: repeated-measures ANOVA, statistic: "F(2, 40) = 8.76", p: 0.0007, n: "22, 22 and 21 rats"}
  - {about: early extinction against extinction retrieval, test: post-hoc, p: 0.004}
  criterion: >-
    Peak CS-onset firing by [UCS] and [DAY] for every unit, responsive or not, averaged within rats, for
    the first 10 and last 10 extinction trials and the 5 retrieval trials. The order of peak and average is
    not stated. Readings: (1) the peak per unit, then the mean over units; (2) the mean trace over a rat's
    units, then its peak. Repeated-measures ANOVA on rats with all three (21, from the degrees of freedom),
    Tukey. Reproduced when Time has p < 0.05 and early exceeds retrieval at p < 0.05; partially reproduced
    when only the Time effect holds with that order of means.
- id: fig4g-all-units-offset
  statement: Over all recorded neurons averaged within rats, CS-offset firing does not differ significantly
    between early extinction, late extinction and extinction retrieval.
  source: Results, Single-unit activity in the RE, paragraph 7; Figure 4G
  quote: >-
    CS offset firing difference between early extinction, late extinction, and extinction retrieval just
    missed significance (main effect of Time: F2,40 = 2.875, p = 0.0681)
  statistics:
  - {about: main effect of Time, test: repeated-measures ANOVA, statistic: "F(2, 40) = 2.875", p: 0.0681, n: "22, 22 and 21 rats"}
  criterion: >-
    A claim of absence, on the paper's test, the ANOVA and readings of fig4f-all-units-onset applied to the
    250 ms after CS offset. Reproduced when Time has p of 0.05 or more; the means are reported.
  depends_on: [fig4f-all-units-onset]
- id: fig5-extinction-cell-types
  statement: By their early and late extinction responses, 103 RE neurons divide into 46 nonresponsive, 19
    fear non-decrement, 21 fear and 17 extinction cells, so distinct ensembles respond in early and in late
    extinction.
  source: Results, RE neurons display heterogeneous firing patterns during extinction, paragraph 1; Figure
    5A and 5B
  quote: >-
    This resulted in the following categories: nonresponsive cells (46/103), fear non-decrement cells
    (19/103), fear cells (21/103), and extinction cells (17/103)
  expected:
  - {quantity: nonresponsive cells, value: 46, tolerance: 4.6, unit: units}
  - {quantity: fear non-decrement cells, value: 19, tolerance: 1.9, unit: units}
  - {quantity: fear cells, value: 21, tolerance: 2.1, unit: units}
  - {quantity: extinction cells, value: 17, tolerance: 1.7, unit: units}
  criterion: >-
    Responsiveness (z of 3 or more, [UCS], [DAY]) in the first 10 and in the last 10 trials; both is fear
    non-decrement, early only is fear, late only is extinction, neither is nonresponsive (Results, same
    paragraph). Reproduced when all four counts are within tolerance under one reading; partially
    reproduced when all four classes occur and each of the three responsive classes holds at least 20% of
    the responsive units (the paper has 33, 37 and 30%, which it calls similar).
  depends_on: [fig4d-extinction-onset-decreases]
- id: figs3-cs-clusters
  statement: Hierarchical clustering of CS-aligned firing gives four clusters in early and six in late
    extinction, which show three patterns in both, an increase, a decrease and a change at CS offset only.
  source: Supplementary Results, paragraph 1; Figure S3; Results, RE neurons display heterogeneous firing
    patterns during extinction, paragraph 1
  quote: >-
    This yielded four different clusters for early extinction (Fig. S3A) and six different clusters for late
    extinction (Fig. S3D). For both early and late extinction clusters, there were three distinct CS-evoked
    firing patterns: increase, decrease, and offset change
  statistics:
  - {about: "early, offset change, CS v Non-CS", test: two-way repeated measures ANOVA, statistic: "F(1, 33) = 23.87", p: 0.0001, p_relation: "<", n: 34 units}
  - {about: "early, offset change, CS against post-CS at offset", test: post-hoc, p: 0.0153}
  - {about: "early, decrease, CS v Non-CS", test: two-way repeated measures ANOVA, statistic: "F(1, 19) = 50.55", p: 0.0001, p_relation: "<", n: 20 units}
  - {about: "early, increase, CS v Non-CS", test: two-way repeated measures ANOVA, statistic: "F(1, 44) = 90.56", p: 0.0001, p_relation: "<", n: 45 units}
  - {about: "late, offset change, CS v Non-CS", test: two-way repeated measures ANOVA, statistic: "F(1, 36) = 399.8", p: 0.0001, p_relation: "<", n: 37 units}
  - {about: "late, decrease, CS v Non-CS x Onset v Offset", test: two-way repeated measures ANOVA, statistic: "F(1, 15) = 152.6", p: 0.0001, p_relation: "<", n: 16 units}
  - {about: "late, increase, CS v Non-CS", test: two-way repeated measures ANOVA, statistic: "F(1, 43) = 277.8", p: 0.0001, p_relation: "<", n: 44 units}
  expected:
  - {quantity: clusters in early extinction, value: 4, tolerance: 0, unit: clusters}
  - {quantity: clusters in late extinction, value: 6, tolerance: 0, unit: clusters}
  criterion: >-
    For the first 10 and the last 10 extinction trials separately ([DAY]), each unit's firing from -1 to 1 s
    around CS onset and around CS offset, prepared as in [UFT] and clustered by [CLU]. Baseline readings at
    offset: (a) the second before CS onset (Methods); (b) the second before offset (notebook; Figure S3C,
    where pre-offset values are near zero). The notebook's stored run joins early and late onset windows
    instead; Figure S3A and D show onset joined to offset, which is followed. Each cluster is labelled
    from its mean z before and after onset and offset (legend of Figure S3C, F, "average normalized
    firing") by the paper's ANOVA and Tukey post-hocs, as an increase or a decrease (same sign, p < 0.05, at
    both) or an offset change (offset only). Reproduced when all three patterns occur in both phases and
    the numbers of clusters match; partially reproduced when the patterns occur and the numbers differ.
- id: figs3-matched-onset-offset
  statement: Most RE neurons change their firing in the same direction at CS onset and offset.
  source: Results, RE neurons display heterogeneous firing patterns during extinction, paragraph 1; Figure
    S3
  quote: >-
    The majority of the RE neurons show matched CS onset and offset responses (both decrease or both increase
    in firing), with a third population of neurons showing no change in firing during CS onset but offset
  criterion: >-
    From the clusters and labels of figs3-cs-clusters, the share of clustered units in increase or decrease
    clusters. The paper's cluster sizes give 65 of 99 in early and 60 of 97 in late extinction. Reproduced
    when the share is above one half in both phases; partially reproduced in one.
  depends_on: [figs3-cs-clusters]
- id: fig4c-units-context-freezing
  statement: The electrophysiology rats' freezing falls over time during context extinction and does not
    change across context retrieval.
  source: Results, Spontaneous firing of RE neurons, paragraph 2; Figure 4C, Context Extinction and Context
    Extinction Retrieval
  quote: >-
    Animals showed high freezing levels during context extinction which decreased over time (main effect of
    Trials: F4,84 = 16.14, p < 0.0001) and remained low during context retrieval (no main effect of Trials:
    F4,84 = 1.47, p = 0.2198)
  statistics:
  - {about: "context extinction, main effect of Trials", test: repeated-measures ANOVA, statistic: "F(4, 84) = 16.14", p: 0.0001, p_relation: "<", n: 23 rats}
  - {about: "context retrieval, main effect of Trials", test: repeated-measures ANOVA, statistic: "F(4, 84) = 1.47", p: 0.2198, n: 23 rats}
  criterion: >-
    Freezing by [FRZ] in five 4-min blocks, ANOVA with block within and Sex between rats, per session.
    Reproduced when the block effect has p < 0.05 with block 5 below block 1 in context extinction and p of
    0.05 or more in context retrieval; partially reproduced when one of the two holds.
- id: fig6a-initiation-decrease
  statement: During context retrieval, average RE firing decreases around freezing initiation, starting
    before the initiation.
  source: Results, Spontaneous firing of RE neurons, paragraph 2; Figure 6A, Initiation
  quote: >-
    Freezing initiation was associated with a decrease in firing (Fig. 6A, Initiation, Wilcoxon signed rank
    test, p < 0.0001), with the decrease in firing preceding the freezing initiation
  statistics:
  - {about: "initiation, -1 to 1 s", test: Wilcoxon signed rank test, p: 0.0001, p_relation: "<", n: 131 units averaged}
  criterion: >-
    Average trace over units by [UFT] on the context retrieval session. What the test compares is not stated.
    Readings: (1) the 40 bins of the average trace against zero, supported by the 39 degrees of freedom of
    the companion test at termination; (2) over units, mean z after against before initiation. Reproduced
    when firing is lower (below zero, or lower after initiation) at p < 0.05 and the average trace is below
    zero in the bins just before time 0, as in Figure 6A (it crosses zero near -0.5 s; the paper gives no
    test for this part, and smoothing spreads the change backward, so the unsmoothed trace is shown too);
    partially reproduced when only the test holds.
- id: fig6a-termination-not-significant
  statement: During context retrieval, average RE firing increases around freezing termination, but not
    significantly.
  source: Results, Spontaneous firing of RE neurons, paragraph 2; Figure 6A, Termination
  quote: >-
    We also observed an increase in firing with freezing termination, although not significant (Fig. 6A,
    Termination, t39 = 0.3323, p = 0.7414)
  statistics:
  - {about: "termination, -1 to 1 s", test: t-test, statistic: t(39) = 0.3323, p: 0.7414, n: 131 units averaged}
  criterion: >-
    Average trace and readings as in fig6a-initiation-decrease, with a one-sample t-test over the 40 bins as
    the paper's test (39 degrees of freedom) and the test over units as a variant. The significance is judged
    on the paper's test alone. Reproduced when it has p of 0.05 or more and the average trace rises from the
    start of the window to termination; not reproduced when it is significant.
- id: fig6b-firing-lower-in-freezing
  statement: Averaged within rats, RE firing in context retrieval is lower during freezing than non-freezing,
    at both initiation and termination.
  source: Results, Spontaneous firing of RE neurons, paragraph 2; Figure 6B
  quote: >-
    firing is significantly lower during Freezing compared to Non-freezing bouts (main effect of Non-freezing
    v Freezing, Fig. 6B, F1,21 = 143.9, p < 0.0001
  statistics:
  - {about: main effect of Non-freezing v Freezing, test: two-way repeated measures ANOVA, statistic: "F(1, 21) = 143.9", p: 0.0001, p_relation: "<", n: 22 rats}
  - {about: "Freezing against Non-freezing, at initiation and at termination", test: post-hoc, p: 0.0001, p_relation: "<"}
  criterion: >-
    Per unit the peak in each epoch by [UFT] and [PEAK], averaged over a rat's units; ANOVA with Non-freezing
    v Freezing and Initiation v Termination within rats, Tukey. Reproduced when the freezing effect has p <
    0.05 with freezing lower and both post-hocs have p < 0.05; partially reproduced when only the main
    effect holds.
- id: fig6c-six-clusters
  statement: Clustering of firing at freezing transitions in context retrieval gives six clusters; most neurons
    (clusters 3 to 6, 99 of 131) fire less during freezing.
  source: Results, Spontaneous firing of RE neurons, paragraph 3; Figure 6C and 6F to 6I
  quote: >-
    This yielded six distinct clusters (Fig. 6C–I) ... Cluster 3–6 neurons revealed decreased firing with
    freezing (Fig. 6F–I), the pattern observed with average normalized firing of all units
  statistics:
  - {about: "cluster 3, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 45) = 730.4", p: 0.0001, p_relation: "<", n: 46 units}
  - {about: "cluster 4, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 26) = 914.6", p: 0.0001, p_relation: "<", n: 27 units}
  - {about: "cluster 5, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 8) = 128.7", p: 0.0001, p_relation: "<", n: 9 units}
  - {about: "cluster 6, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 16) = 649.5", p: 0.0001, p_relation: "<", n: 17 units}
  expected:
  - {quantity: clusters in context retrieval, value: 6, tolerance: 0, unit: clusters}
  - {quantity: fraction of units in clusters with lower firing in freezing, value: 0.756, tolerance: 0.0756}
  criterion: >-
    Units of the context retrieval session prepared by [UFT] and clustered by [CLU]; per cluster the
    two-way repeated-measures ANOVA of fig6b-firing-lower-in-freezing over units, with [PEAK]. A cluster is
    lower or higher in freezing when that effect has p < 0.05 and that direction. For reading (a) of [PEAK]
    the direction is first taken from the mean z of the freezing epochs. Cluster numbers are not matched to
    the paper's. The fraction is 99 of 131, from the legend's cluster sizes. Reproduced when both values
    are within tolerance; partially reproduced when most units are in clusters lower in freezing and the
    number of clusters differs.
- id: fig6de-opposite-clusters
  statement: A smaller group of RE neurons (clusters 1 and 2, 32 of 131) fires more during freezing in
    context retrieval.
  source: Results, Spontaneous firing of RE neurons, paragraph 3; Figure 6D and 6E
  quote: >-
    Among these clusters, Cluster 1 and 2 neurons revealed increased firing with freezing as opposed to the
    dominant pattern
  statistics:
  - {about: "cluster 1, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 27) = 230", p: 0.0001, p_relation: "<", n: 28 units}
  - {about: "cluster 2, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 3) = 49.96", p: 0.0058, n: 4 units}
  - {about: "cluster 2, Freezing against Non-freezing, both transitions", test: post-hoc, p: 0.002, p_relation: "<"}
  expected:
  - {quantity: fraction of units in clusters with higher firing in freezing, value: 0.244, tolerance: 0.0244}
  criterion: >-
    From the clusters and labels of fig6c-six-clusters. Reproduced when at least one cluster fires more in
    freezing at p < 0.05 and the units in such clusters are a fraction within tolerance (32 of 131, from the
    legend); partially reproduced when such a cluster exists, holds fewer than half of the units and the
    fraction is outside.
  depends_on: [fig6c-six-clusters]
- id: figs4a-extinction-transitions
  statement: During context extinction, average RE firing decreases around freezing initiation and rises, not
    significantly, around termination.
  source: Supplementary Results, context extinction, paragraph 1; Figure S4A
  quote: >-
    As in the context retrieval day, freezing initiation was associated with a decrease in firing (Fig. S4A,
    Initiation, Wilcoxon signed rank test, p < .0001), with the decrease in firing preceding the freezing
    initiation. We also observed an increase in firing with freezing termination, although not significant
    (Fig. S4A, Termination, Wilcoxon signed rank test, p = .4437)
  statistics:
  - {about: "initiation, -1 to 1 s", test: Wilcoxon signed rank test, p: 0.0001, p_relation: "<", n: 115 units averaged}
  - {about: "termination, -1 to 1 s", test: Wilcoxon signed rank test, p: 0.4437, n: 115 units averaged}
  criterion: >-
    As fig6a-initiation-decrease and fig6a-termination-not-significant, with their readings, on the context
    extinction session and with the Wilcoxon signed-rank test for both. Reproduced when both parts hold,
    partially when one does.
- id: figs4b-extinction-firing-lower-in-freezing
  statement: Averaged within rats, RE firing in context extinction is lower during freezing than non-freezing.
  source: Supplementary Results, context extinction, paragraph 1; Figure S4B
  quote: >-
    firing is significantly lower during Freezing compared to Non-freezing bouts (main effect of Non-freezing
    v Freezing, Fig. S4B, F1,21 = 143.3, p < .0001
  statistics:
  - {about: main effect of Non-freezing v Freezing, test: two-way repeated measures ANOVA, statistic: "F(1, 21) = 143.3", p: 0.0001, p_relation: "<", n: 22 rats}
  - {about: "Freezing against Non-freezing, at initiation and at termination", test: post-hoc, p: 0.0001, p_relation: "<"}
  criterion: >-
    As fig6b-firing-lower-in-freezing, with its readings and outcomes, on the context extinction session.
- id: figs4c-extinction-clusters
  statement: Clustering of firing at freezing transitions in context extinction again gives six clusters, two
    that fire more in freezing (30 of 115 units) and four that fire less.
  source: Supplementary Results, context extinction, paragraph 2; Figure S4C to S4I
  quote: >-
    This again yielded six distinct clusters (Fig. S4C-I). Among these clusters, Cluster 4 and 5 neurons
    revealed increased firing with freezing as opposed to the dominant pattern
  statistics:
  - {about: "cluster 1, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 33) = 528.9", p: 0.0001, p_relation: "<", n: 34 units}
  - {about: "cluster 2, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 6) = 94.85", p: 0.0001, p_relation: "<", n: 7 units}
  - {about: "cluster 3, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 33) = 271.6", p: 0.0001, p_relation: "<", n: 34 units}
  - {about: "cluster 4, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 14) = 174.5", p: 0.0001, p_relation: "<", n: 15 units}
  - {about: "cluster 5, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 14) = 98.12", p: 0.0001, p_relation: "<", n: 15 units}
  - {about: "cluster 6, Non-freezing v Freezing", test: two-way repeated measures ANOVA, statistic: "F(1, 9) = 212.7", p: 0.0001, p_relation: "<", n: 10 units}
  expected:
  - {quantity: clusters in context extinction, value: 6, tolerance: 0, unit: clusters}
  - {quantity: fraction of units in clusters with higher firing in freezing, value: 0.261, tolerance: 0.0261}
  criterion: >-
    Method and labels of fig6c-six-clusters on the context extinction session. Reproduced when both values are
    within tolerance; partially reproduced when most units are in clusters lower in freezing, at least one
    cluster is higher, and a value is outside.
E
cat $TMPDIR/a.yaml $TMPDIR/b.yaml > claims/tuna-2025.yaml
python tools/claims_check.py claims/tuna-2025.yaml paper/10.1038-s42003-025-08580-0.txt
grep -niE "\brather\b|—" claims/tuna-2025.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/tuna-2025.yaml'))['claims']; ids=[c['id'] for c in d]
print(len(ids),len(set(ids)),*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

Two quotes trip on hyphens lost in the extracted text. The value 0.4937 is printed only inside Figure 4I, where I read it. The page image also shows two paragraph numbers I need to correct.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/tuna-2025.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("a small population was CS-responsive (14/80).\n    These neurons","a small population was ... (14/80).\n    These neurons")
r("""compared to Non-freezing bouts (main effect of Non-freezing
    v Freezing, Fig. 6B, F1,21""","""compared to Non-freezing bouts ... Fig. 6B, F1,21""")
r("""  - {about: "p as printed in Figure 4I", test: linear regression, statistic: R2 = .0245, p: 0.4937, n: 21 rats}
  - {about: "p as printed in the text", test: linear regression,""","""  - {test: linear regression, statistic: "R2 = .0245 (printed in Figure 4I)",""")
r("the sentence says \"extinction\"). Reproduced","the sentence says \"extinction\"). The\n    figure prints p = .4937, the text only p > 0.05. Reproduced")
u="Results, Single-unit activity in the RE, paragraph "
s=s.replace(u+"6",u+"5").replace(u+"7",u+"6")
open(p,'w').write(s)
E
python tools/claims_check.py claims/tuna-2025.yaml paper/10.1038-s42003-025-08580-0.txt; echo exit $?
grep -c "" claims/tuna-2025.yaml; grep -n "Single-unit activity in the RE, para" claims/tuna-2025.yaml; rm -rf $TMPDIR/code $TMPDIR/pylib $TMPDIR/fig; git status --short claims paper
python -c "
import yaml;d=yaml.safe_load(open('claims/tuna-2025.yaml'))['claims'];print(*[sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/tuna-2025.yaml` with 56 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- I read the version of record: main text, Methods, Supplementary Results with Figures S1 to S4, and the additional-files description. I opened Figures 1 to 6 and S1 to S4 for axes, blocks and markers.
- I read the paper's code (marenlab repository, commit 87cc6d2) and pMAT, which the Methods use for dF/F (commit 320c349).
- Of the dataset, I read only the archive title, description and summary.

**Counts**

| Item | Claims |
|---|---|
| Total | 56 (5 human fMRI, 22 rat photometry, 29 rat single-unit) |
| With a quote | 55 |
| Marked `inferred` (Figure 3O, P, read from "ns" markers) | 1 |
| With statistics | 48 |
| With a criterion | 56 |
| With expected values | 13 |

**Details the paper leaves open, with the readings named**
- **Cued extinction day:** the first day (best supported, by a variable name in the code), the second, or early trials from day 1 and late trials from day 2.
- **Freezing bouts, photometry rats:** stored bouts or scores, or the code's rule (5% movement, at least 1 s). Bouts are either all used or only those of 2 s or more.
- **CS- and US-evoked calcium:** the baseline is 2 s before the event, 5 s before the CS, or pMAT's median and MAD. The measure is the peak or the mean over 2 s.
- **Unit z-scores:** the baseline is 5 s before each CS, the first 180 s, or all CS-free time. The z-score is taken before or after averaging trials.
- **Firing around freezing termination:** the baseline is the second before freezing starts (Methods) or the window's own first second (code and Figure 6A).
- **"Peak" firing, freezing against non-freezing:** maximum against minimum, largest magnitude, or maximum in both. The figures imply the first, which favors the claimed direction by construction, so the file asks for epoch means as well.
- **Onset of calcium rise (Figure 3N):** three smoothing choices.
- **Smaller points:**
  - what several t and Wilcoxon tests compare
  - whether unit peaks are taken before or after averaging within rats
  - the maximum used to normalize CS and US responses
  - the trials averaged for extinction training freezing
  - the habituation period used in Figure 3A
  - how transitions near CS edges are assigned

**Missing or inconsistent in the paper**
- **Source data:** the Supplementary Data xlsx was not under `paper/`, and I did not read it. No claim needs it, but it could settle some readings.
- **Human fMRI:** available on request only, and the dandiset's description names only rat recordings.
- **Code gaps:** there is no code for unit z-scores, CS-evoked peaks, the third derivative, the fMRI analysis or the statistics.
- **Excluded rats:** the rats left out of the conditioning, Figure 3D, Figure 3N and Figure S2 analyses are not named.
- **Degrees of freedom that do not fit the stated design:** F10,40 (retrieval freezing), F4,59 (stimulus by trials) and t7 with n = 9 (Figure 3N). They are recorded as printed.
- **Signal power (Figure 3Q):** no result is stated for it, so it has no claim.

## End of run

32 turns, 6 minutes, $2.81 at API prices, result: success.
