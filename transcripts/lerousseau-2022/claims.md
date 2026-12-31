# lerousseau-2022 · claims · run 53054378435

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper/ claims | head -50; wc paper/*.txt; head -c 1500 paper/*.txt; grep -n '^#' docs/protocol.md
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
ls -la paper papers/datasets/lerousseau-2022.yaml papers/author-notes 2>&1 | head -30; cat papers/datasets/lerousseau-2022.yaml; sed -n '8,130p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '131,342p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -60; ls tools docs/agents schema* 2>/dev/null | head -80; grep -l 'OPENNEURO\|openneuro' claims/*.yaml | head -5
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

[... 125 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.txt",
 "offset": 8,
 "limit": 52
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext pdftoppm; cd paper; for i in 1 2 3; do pdftotext -layout *MOESM${i}_ESM.pdf $TMPDIR/s$i.txt; wc $TMPDIR/s$i.txt; done; cat $TMPDIR/s1.txt
```

```
Exit code 1
/bin/bash: line 1: pdftotext: command not found
wc: /tmp/claude-1001/s1.txt: No such file or directory
/bin/bash: line 1: pdftotext: command not found
wc: /tmp/claude-1001/s2.txt: No such file or directory
/bin/bash: line 1: pdftotext: command not found
wc: /tmp/claude-1001/s3.txt: No such file or directory
cat: /tmp/claude-1001/s1.txt: No such file or directory
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cat docs/agents/claims.md | head -60; head -60 claims/alatorre-cruz-2022.yaml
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
[... 408 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.txt",
 "offset": 59,
 "limit": 42
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.txt",
 "offset": 100,
 "limit": 31
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import fitz" ; python -c "import pypdf"; python -c "import pdfminer"; python -c "import pypdfium2"; which mutool gs qpdf node; file paper/*.pdf; pip --version
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM1_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM3_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM2_ESM.pdf",
 "pages": "1-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il 'code.*\(inside\|within\|deposited in\|part of\) the dataset\|dataset.s code' claims/*.yaml | head; grep -ihE 'code (was|is|sits|lives|lies).*(dataset|openneuro|dandiset)' claims/*.yaml | head -20; grep -n -i 'code' docs/archives.md | head -20
```

```
claims/gaucher-2020.yaml
claims/gerken-2025.yaml
claims/hernandez-perez-2020.yaml
claims/liebherr-2021.yaml
claims/morea-2025.yaml
  - Open. The deposited code was not read, as readers may not open the dataset. It may settle the readings left open (the standard deviation in UNITS and SUBSETS, the ranking of TOP7, the rate and amplitudes in SPARSENESS, the laser-alone and click windows, the STRF settings).
# #ds003638". It names no other repository. The code is thus among the dataset's own files, which a
# links no code and no data availability statement; no analysis code was read. The dandiset's
# The paper links no analysis code, so no code was read. The dataset's title and description on
    code is not public and the dataset holds no such samples.
# Code: the paper's MATLAB code is deposited inside the same EBRAINS dataset (Data and code
  - Not settled. The deposited MATLAB code was not read (it sits in the dataset); the author should check it
  - Open, the paper's code is said to be in the Dryad dataset, which readers do not open; it may settle the sphericity correction, the sums of squares type, the neighbourhood, filters, the co-occurrence window, outlier rules and covariates named open here.
# which is infe-1 itself. The code sits among the dataset's files, which a reader does not open,
  - Open. The deposited code was not read (it sits in the dataset); decoder learning rate, initialization and stopping details are left to it.
    The model code is not published and the dataset holds no simulations, so it is tested only by
# code is inside the dataset, whose files a reader does not open, so it was NOT read. Every
  - Not settled. The authors' code is inside the dataset and was not read, so the details called open
# dataset's files, so no code was read here; where the dataset holds the paper's code, the
  - Open. The deposited R code was not read (it is in the dataset's Figshare item); it may settle the rows behind Table 2, the parallel analysis settings, the
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 -I - <<'E'
import re,zlib,glob
for f in sorted(glob.glob('*.pdf')):
    b=open(f,'rb').read()
    parts=[b]
    for m in re.finditer(rb'stream\r?\n',b):
        e=b.find(b'endstream',m.end())
        try: parts.append(zlib.decompressobj().decompress(b[m.end():e]))
        except Exception: pass
    a=b'\n'.join(parts)
    print(f,len(re.findall(rb'/Type\s*/Page\b',a)),re.findall(rb'/Count \d+',a)[:5])
E
```

```
10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM1_ESM.pdf 14 [b'/Count 8', b'/Count 6', b'/Count 14']
10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM2_ESM.pdf 29 [b'/Count 29', b'/Count 5', b'/Count 5', b'/Count 5', b'/Count 5']
10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM3_ESM.pdf 3 [b'/Count 3']
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-022-29687-6.supp-41467_2022_29687_MOESM2_ESM.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "import numpy,scipy;print(numpy.__version__)" ; cat > $TMPDIR/m.py <<'E'
import numpy as np
S=[([53,194,372,511,800],[288,494,601,731,834]),([118,214,693,752,807],[163,364,524,614,940]),([338,397,534,734,844],[104,188,262,442,807]),([65,184,238,646,883],[117,184,322,413,469]),([108,298,489,739,900],[128,278,505,783,879]),([64,165,491,587,645],[58,130,363,624,788])]
T=np.array([[130,137,120,152,142,141,122,123,114,109,103,119,122],[84,80,58,110,92,73,50,53,52,52,54,64,74],[519,490,562,1147,882,1087,748,372,764,779,799,779,770]]).T
def f(t,tau): return t*np.exp(-t/tau)
def run(a,v,tv,ta,tav,norm,w,L=3000,first=True):
    n=4000;t=np.arange(n)/1.0
    def sig(x):
        s=np.zeros(n)
        o=min(min(a),min(v)) if first else 0
        for k in x: s[k-o:k-o+w]=1
        return s
    def F(tau):
        y=f(t,tau); return y/y.sum() if norm else y
    c=lambda x,y:np.fft.irfft(np.fft.rfft(x,2*n)*np.fft.rfft(y,2*n))[:n]
    A=c(sig(a),F(ta));V=c(sig(v),F(tv))
    s1=c(A,F(tav))*V;s2=c(V,F(tav))*A
    return (s1*s2)[:L].mean(),(s2-s1)[:L].mean()
z=lambda x:(x-x.mean(0))/x.std(0)
pars=[('P&E',(87,68,786))]+[('meanfit',tuple(T.mean(0)))]
for swap in (0,1):
  for name,p in pars:
    r=np.array([run(*((s[1],s[0]) if swap else s),*p,True,10) for s in S])
    print('rows sound,flash' if not swap else 'rows flash,sound',name)
    print(' corr z',z(r[:,0]).round(2),' sqrt z',z(np.sqrt(r[:,0])).round(2),'log',z(np.log(r[:,0])).round(2),'\n lag z',z(r[:,1]).round(2), 'r',np.corrcoef(r.T)[0,1].round(2))
t2=np.array([[15.9,-.41],[15,.37],[15.4,.96],[14.7,.42],[15.4,.2],[16.2,.36]])
print('T2 z',z(t2).T.round(2),np.corrcoef(t2.T)[0,1])
r=np.array([[run(*s,*p,True,10) for s in S] for p in T]);print('group mean z corr',np.array([z(x[:,0]) for x in r]).mean(0).round(2),'lag',np.array([z(x[:,1]) for x in r]).mean(0).round(2))
r=np.array([run(*s,*pars[1][1],False,10) for s in S]);print('raw unnormalised',r, np.log10(r[:,0]))
E
python3 -I $TMPDIR/m.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy;print(numpy.__version__)
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/m.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  pip install -q --target $TMPDIR/np numpy 2>&1 | tail -3; PYTHONPATH=$TMPDIR/np python3 $TMPDIR/m.py
```

```
rows sound,flash P&E
 corr z [-0.05 -0.05  0.04 -1.87  1.54  0.39]  sqrt z [ 0.02  0.02  0.1  -1.96  1.4   0.42] log [ 0.08  0.09  0.16 -2.04  1.26  0.45] 
 lag z [-1.76 -0.06  1.62  0.49 -0.17 -0.11] r -0.18
rows sound,flash meanfit
 corr z [-1.09  0.37  0.29 -1.22  1.76 -0.11]  sqrt z [-1.11  0.4   0.33 -1.25  1.71 -0.08] log [-1.13  0.44  0.36 -1.28  1.66 -0.04] 
 lag z [-1.77 -0.05  1.62  0.47 -0.15 -0.12] r 0.26
rows flash,sound P&E
 corr z [ 0.19 -0.03 -0.23 -1.95  1.19  0.83]  sqrt z [ 0.25  0.06 -0.13 -2.04  1.07  0.79] log [ 0.31  0.14 -0.03 -2.11  0.95  0.74] 
 lag z [ 1.76  0.07 -1.6  -0.52  0.19  0.09] r 0.34
rows flash,sound meanfit
 corr z [ 0.38  0.22 -0.61 -1.9   0.88  1.02]  sqrt z [ 0.42  0.28 -0.5  -1.98  0.83  0.95] log [ 0.44  0.33 -0.39 -2.04  0.78  0.87] 
 lag z [ 1.76  0.09 -1.59 -0.56  0.21  0.08] r 0.5
T2 z [[ 0.92 -0.86 -0.07 -1.45 -0.07  1.52]
 [-1.81  0.13  1.6   0.26 -0.29  0.11]] -0.3461324895832571
group mean z corr [-1.06  0.32  0.39 -1.18  1.65 -0.12] lag [-1.76 -0.04  1.63  0.45 -0.15 -0.12]
raw unnormalised [[ 7.89705477e+19 -8.53921898e+09]
 [ 9.82471051e+19 -2.55808198e+09]
 [ 9.72023819e+19  3.25658117e+09]
 [ 7.73706871e+19 -7.48625270e+08]
 [ 1.16481008e+20 -2.92521467e+09]
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/lerousseau-2022.yaml <<'E'
# Claims for Pesnot Lerousseau, Parise, Ernst & van Wassenhove (2022), "Multisensory correlation
# computations in the human brain identified by a time-resolved encoding model", Nature
# Communications, doi:10.1038/s41467-022-29687-6, on OPENNEURO:ds003922.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# TEXT READ. The version of record as served by PubMed Central (PMC9072402, JATS), in
# paper/10.1038-s41467-022-29687-6.txt (main text, legends, Methods, Table 1), and three PDFs, the
# Supplementary Information (14 pages, Supplementary Figures 1 to 9, Supplementary Tables 1 and 2),
# the Peer Review File (29 pages) and the Reporting Summary. No PDF of the article was supplied, so
# main Figures 2 to 4 were read from their legends only; the authors' replies in the Peer Review
# File show Figure 3A and the bar plots of Figure 4B. "Peer Review File" below cites those replies.
# Not in the supplement: Supplementary Table 3, which the Results cite for individual values of the
# clusters. No claim rests on it.
#
# CODE. The paper says its custom codes are deposited in the OpenNeuro dataset itself (Data
# availability) and names no other repository. They are among the dataset's files, which a reader
# does not open, so NO CODE WAS READ. They may settle details called open below. The author should
# read them first and say what they fix; where they disagree with the Methods, the Methods come
# first and the code's choice is a variant (protocol, reader step 2).
#
# DATA THE PAPER USED. 13 participants (10 female, mean age 25.8, range 22 to 34, right-handed).
# 306-channel Neuromag Elekta MEG at 1 kHz (102 magnetometers, 204 planar gradiometers), EOG, ECG,
# 2 minutes of empty room, a T1 MRI each. Ten blocks, each 25 repetitions of 6 sequences (150
# trials). 3 causality judgment (CJ) blocks, 3 temporal order judgment (TOJ) blocks, 2 auditory and
# 2 visual passive localizer blocks. Per participant 75 trials per sequence and task, 50 per
# sequence and localizer; 1500 trials each, 19,500 in all. Responses with the right hand, CJ index
# "same cause", middle "different cause"; TOJ index "sound leading", middle "vision leading".
# Response time (RT) from an auditory cue 800 to 1200 ms after the sequence ends.
#
# STIMULI. Six 1 s sequences of 5 sounds and 5 flashes (10 ms each), timings in ms from
# Supplementary Table 1, whose two rows per sequence are not labelled:
#   1  53 194 372 511 800 / 288 494 601 731 834     2  118 214 693 752 807 / 163 364 524 614 940
#   3  338 397 534 734 844 / 104 188 262 442 807    4  65 184 238 646 883 / 117 184 322 413 469
#   5  108 298 489 739 900 / 128 278 505 783 879    6  64 165 491 587 645 / 58 130 363 624 788
# Read here as upper row sound, lower row flash. Reason, computed by the reader from the printed
# equations and Table 1: only this gives the printed signs of MCD_LAG (negative for sequence 1,
# most positive for sequence 3; Supplementary Table 2). The same computation (z-scores averaged over
# participants) gives the x positions of the points in Supplementary Figure 2 to within about 0.25,
# which identifies the colours: purple 1, orange 2, brown 3, red 4, green 5, blue 6.
# The paper disagrees with itself here: the MCD_CORR column of Supplementary Table 2 (15.9, 15.0,
# 15.4, 14.7, 15.4, 16.2) has another order (sequence 6 highest) than the equations and
# Supplementary Figure 2 (sequence 5 highest). The equations are followed, not that column.
#
# SHARED METHOD "MCD" (Methods, Multisensory correlation detector model, equations 1 to 7).
# f(t) = t exp(-t/tau). A = fA*SA, V = fV*SV (convolution). S1 = (A*fAV) x V, S2 = (V*fAV) x A.
# MCD_CORR(t) = S1 x S2, MCD_LAG(t) = S2 - S1 (positive when vision leads). Time average over 3 s
# from the first impulse, z-scored across the 6 stimuli (Methods, model fitting), separately per
# participant (Figure 2 legend, values differ between participants because of the fit).
# Time constants, Table 1, participants 1 to 13 (ms):
#   tau_V  130 137 120 152 142 141 122 123 114 109 103 119 122
#   tau_A   84  80  58 110  92  73  50  53  52  52  54  64  74
#   tau_AV 519 490 562 1147 882 1087 748 372 764 779 799 779 770
# Open. (T1) Table 1's values, taking its ID order as the order of the dataset's participants, a
# match the paper does not state; (T2) values refitted on the dataset's behavior (claim
# table1-time-constants). Both are run. The amplitude and filter scale of the inputs drop out of
# the z-scored averages.
#
# SHARED METHOD "PREPROCESSING" (Methods, MEG data preprocessing; MEG data processing). Maxwell
# filtering (SSS, MaxFilter); ICA removal of eye blink and cardiac components; band-pass 1 to 40 Hz;
# down-sampling to 250 Hz; MNE-Python. Epochs -200 to 1800 ms around the first event of the
# sequence. Peak-to-peak rejection at 2e-11 T (magnetometers) and 9e-9 (gradiometers, printed as
# T cm^-2). Sensors mapped to 102 virtual magnetometers with EvokedArray.as_type. Epochs averaged
# per participant, task (or localizer) and sequence.
# Open. Whether a baseline was subtracted (B1 none, as none is described, the reading the text best
# supports; B2 -200 to 0 ms). The gradiometer unit (9e-9 T/m, MNE's own unit, is the reading that
# makes a usable limit; T/cm as printed would reject nothing). The number and choice of ICA
# components (a standard automatic choice from EOG and ECG). If the files are already Maxwell
# filtered, that step is not repeated.
#
# SHARED METHOD "UNISENSORY REMOVAL" (Methods, equations 8 and 9). For each participant, sensor and
# task, the AV evoked responses are regressed on the A and V localizer evoked responses of the same
# sequences across all time points and all 6 stimuli; the fitted beta_A A + beta_V V is subtracted.
# "per block" is read as per task, as the equations give one CJ and one TOJ response (variant: each
# of the three runs). An intercept is not mentioned (none, as in the equations).
#
# SHARED METHOD "CLUSTER TEST" (Methods, MEG spatio-temporal clusters). Paired t-test CJ against TOJ
# at each sensor and time over 78 observations (13 participants x 6 sequences); samples with
# |t| > 2.6 clustered over time and neighbouring sensors, each sign apart; cluster statistic the sum
# of t; 10,000 permutations, two-tailed, corrected. The Methods report clusters with corrected
# p <= 0.01, the legends give p < 0.05. The Methods' threshold is used and 0.05 is a variant.
# Open. Permutation: (P1) sign flips of the 78 paired differences, the form that fits the "pairwise"
# test and its 77 degrees of freedom; (P2) task labels shuffled over single trials before averaging,
# the words of the Methods. Sensor neighbours: "covariance matrix" is not explained; MNE's
# magnetometer adjacency is a standard choice. Time range: the whole epoch, as Supplementary Figure
# 4 speaks of "the end of the considered epochs".
#
# SHARED METHOD "TRF" (Methods, Model-based temporal response functions; Results, The dynamics,
# paragraphs 3 to 7). Ridge regression per sensor of the MEG on lagged MCD signals (equation 10);
# A alone in auditory localizer blocks, V alone in visual ones, and A, V, MCD_CORR and MCD_LAG
# together in CJ and in TOJ blocks, each block type fitted apart. 78-fold cross-validation, leaving
# out one stimulus of one participant and training on all the others. In AV blocks the prediction of
# one unit is made with the other three set to zero. Score, Pearson correlation of predicted with
# recorded MEG in the left-out fold. Scores against 0, two-tailed t-test, spatial cluster
# permutation, threshold T = 2.6, 10,000 permutations. MCD signals from the per-participant time
# constants, untouched. MEG at 250 Hz.
# Open, each could change the outcome.
#   (R1) Lags tmin to tmax: not given. No reading can be drawn from the text. 0 to 500 ms is a
#        usual choice for sensory TRFs, shown beside -100 to 400 ms and 0 to 1000 ms.
#   (R2) Ridge penalty: not given. Fixed at one value, or chosen by nested cross-validation inside
#        each training set; show the scores over a range of penalties.
#   (R3) MEG used: evoked responses with no unisensory removal (best supported, since MCD_A and
#        MCD_V are reported to predict auditory and visual topographies in AV blocks), or the
#        unisensory-free ones.
#   (R4) Unit of data: evoked averages per participant and sequence (best supported by the 78 folds
#        and by "evoked response" in the split analysis), or single trials ("single trial component
#        activity", Figure 4A legend).
#   (R5) Time span: 0 to 1000 ms (best supported, since the split analysis calls 0 to 500 and 500 to
#        1000 ms its "two halves"), or the whole epoch.
#   (R6) Test: over the 78 folds (best supported, as 2.6 is the threshold given for 77 degrees of
#        freedom), or over 13 participant means.
#   (R7) The single rho reported: mean over the sensors of the significant cluster, mean over all
#        102 sensors, or the best sensor. The paper does not say.
#   (R8) Scaling of MCD signals before the ridge: none, or z-scored per unit.
# The full grid is not asked for. The best supported readings are the base, and each other reading is
# varied alone from it. In R1, R2, R7 and R8 no reading is best supported, and the author states the
# base as an assumption.
# Reported correlations have no printed spread, so their tolerance is 10%.
#
# TOPOGRAPHY WORDS ("bilateral", "central", "posterior", "left frontal") are defined only by the
# maps. Here bilateral means significant sensors in both the left and the right half of the helmet;
# posterior, that their mean position is behind the helmet's centre; left frontal, that it is left
# of and in front of the centre. For "central" the sensor map is shown and only bilaterality is
# required. These are the reader's working definitions, not the paper's.
#
# "+-" in the Results is not defined for the coefficients. It is read as the standard error (it fits
# the printed p-values of the behavioral and the amplitude regressions).
schema_version: 2
paper: doi:10.1038/s41467-022-29687-6
claims:
- id: judgments-weakly-correlated
  statement: Average causality and temporal order judgments are only weakly, though significantly,
    correlated across participants and sequences (beta = 0.267).
  source: Results, first section (The Multisensory Correlation Detector explains the behavioral responses),
    paragraph 1; Methods, Stimuli, paragraph 2
  quote: average causality and temporal order judgments were only weakly correlated across participants
    and sequences (β = 0.267 ± 0.08, p < 0.05)
  statistics:
  - test: regression of one judgment on the other (type not named)
    statistic: β = 0.267 ± 0.08
    p: 0.05
    p_relation: "<"
    n: 13 participants x 6 sequences
  expected:
    quantity: beta relating causality and temporal order judgments
    value: 0.267
    tolerance: 0.08
  criterion: For each participant and sequence, the proportion of "same cause" responses in CJ blocks and
    of "visual first" responses in TOJ blocks (Results, paragraph 1), 78 pairs. The model is open. Readings
    (a) linear mixed model with a random intercept per participant, the form of the paper's other behavioral
    models, (b) ordinary regression over the 78 pairs, each on raw proportions and on z-scored values,
    and with either judgment as the outcome. Reproduced when under one reading beta is within tolerance
    (the printed uncertainty) and p < 0.05. Partially reproduced when beta is positive with p < 0.05 but
    outside tolerance under all.
- id: fig2b-mcdcorr-predicts-causality
  statement: The time-averaged MCD_CORR output predicts causality judgments. The probability of answering
    "same cause" rises with MCD_CORR (beta = 1.80, R2 = 0.92).
  source: Results, first section, paragraph 1; Figure 2B
  quote: MCD CORR activity was a good predictor of the causality judgments (β = 1.80 ± 0.05, p < 10 −15
    , R 2 = 0.92)
  statistics:
  - test: mixed-effect logistic regression
    statistic: β = 1.80 ± 0.05
    p: 1.0e-15
    p_relation: "<"
    n: 13 participants
  expected:
  - quantity: beta of z-scored MCD_CORR on the log odds of "same cause"
    value: 1.80
    tolerance: 0.18
  - quantity: R2 of the MCD_CORR fit to causality judgments
    value: 0.92
    tolerance: 0.092
  criterion: Mixed-effect logistic regression of the single-trial CJ responses on z-scored MCD_CORR with
    a random intercept per participant (Methods, model fitting; shared method MCD, readings T1 and T2). The
    Methods also speak of random slopes per participant; a random slope is a variant. The tolerance on beta
    is 10%, wider than the printed 0.05, because that standard error leaves out the uncertainty of the
    time constants, which are fitted by a stochastic search. R2 is not defined. Readings (a) per participant,
    R2 between the observed and predicted proportions of the 6 sequences, averaged over participants,
    best supported because the paper compares R2 across participants and the difference it reports (0.108)
    is that of the two printed R2, and (b) R2 over all 78 proportions. Reproduced when beta is positive with
    p < 0.001 and both values are within tolerance under one combination of readings. Partially reproduced
    when beta is positive with p < 0.001 but a value is outside tolerance under all. The bound 1e-15 is
    reported, not required.
- id: fig2c-mcdlag-predicts-order
  statement: The time-averaged MCD_LAG output predicts temporal order judgments. The probability of answering
    "visual first" rises with MCD_LAG (beta = 1.02, R2 = 0.81).
  source: Results, first section, paragraph 1; Figure 2C
  quote: MCD LAG significantly predicted the temporal order judgments (β = 1.02 ± 0.04, p < 10 −15 , R
    2 = 0.81)
  statistics:
  - test: mixed-effect logistic regression
    statistic: β = 1.02 ± 0.04
    p: 1.0e-15
    p_relation: "<"
    n: 13 participants
  expected:
  - quantity: beta of z-scored MCD_LAG on the log odds of "visual first"
    value: 1.02
    tolerance: 0.102
  - quantity: R2 of the MCD_LAG fit to temporal order judgments
    value: 0.81
    tolerance: 0.081
  criterion: As fig2b-mcdcorr-predicts-causality, with the TOJ responses ("visual first") and z-scored MCD_LAG,
    the same readings, the same reason for the 10% tolerance and the same rule for reproduced and partially
    reproduced.
- id: corr-better-predictor-than-lag
  statement: MCD_CORR predicts causality judgments better than MCD_LAG predicts temporal order judgments
    (difference in R2 across participants 0.108).
  source: Results, first section, paragraph 1; Supplementary Figure 3
  quote: MCD CORR was a better predictor for the behavioural causality judgments than MCD LAG for the behavioural
    temporal order judgments (linear model comparing R 2 in both tasks, β = 0.108 ± 0.05, p < 0.05
  statistics:
  - test: linear model comparing R2 in both tasks (Methods, paired t-test on R2 across participants)
    statistic: β = 0.108 ± 0.05
    p: 0.05
    p_relation: "<"
    n: 13 participants
  expected:
    quantity: mean difference in R2, causality minus temporal order
    value: 0.108
    tolerance: 0.05
  criterion: Per-participant R2 of each task (reading a of fig2b-mcdcorr-predicts-causality), compared with a
    paired t-test across the 13 participants (Methods, model fitting); the linear model of the Results is
    a variant. Reproduced when the difference is within tolerance (the printed uncertainty), CORR higher,
    and p < 0.05. Partially reproduced when CORR is higher with p < 0.05 but the difference is outside
    tolerance, or within tolerance without p < 0.05.
  depends_on:
  - fig2b-mcdcorr-predicts-causality
  - fig2c-mcdlag-predicts-order
- id: table1-time-constants
  statement: Fitted to each participant's judgments in both tasks, the model's visual time constant is longer
    than the auditory one in all 13 participants (means 126 and 69 ms), and the audiovisual one is the longest
    (mean 746 ms).
  source: Methods, Multisensory Correlation Detector model fitting, Table 1
  inferred: Read from Table 1; no sentence of the article states it. The means are the table's and are printed
    in the authors' reply in the Peer Review File (Reviewer 1, minor point 2).
  expected:
  - quantity: mean fitted tau_V
    value: 126
    tolerance: 12.6
    unit: ms
  - quantity: mean fitted tau_A
    value: 69
    tolerance: 6.9
    unit: ms
  - quantity: mean fitted tau_AV
    value: 746
    tolerance: 74.6
    unit: ms
  criterion: Methods, model fitting. The three time constants are fitted on both tasks together, with an intercept
    and a slope for each task, by maximum likelihood of the responses, using a particle swarm search followed
    by a simplex search (fminsearch), repeated 10 times with the best fit kept. The Methods count 7 parameters
    and call the regression parameters both task dependent and task independent; 3 plus 2 per task gives
    7 and is used. The link is open, (a) logistic, (b) cumulative Gaussian, as both are named. Whether each
    participant is fitted alone or within a joint mixed model is open; fitting each alone is the base, as Table
    1 has a value for each. Search bounds are not given and are stated by the author. Reproduced when
    tau_V > tau_A in all 13 and the three means are within tolerance under one link. Partially reproduced when
    tau_V > tau_A in at least 10 of 13 but a mean is outside tolerance.
- id: suppfig2-rt-faster-causality
  statement: Although the stimuli are the same, reaction times are shorter in causality judgment blocks than
    in temporal order judgment blocks.
  source: Supplementary Figure 2 and its legend; Supplementary Figure 4 legend
  inferred: Stated in the legend of Supplementary Figure 2 ("Reaction times in the A. Causality judgment blocks
    were systematically lower than reaction times in the B. Temporal order judgment blocks"), a PDF outside the
    text the quote checker reads. The main text only mentions differences in RTs.
  statistics:
  - test: mixed-model linear regression
    p: 1.0e-15
    p_relation: "<"
    n: 13 participants
  criterion: Linear mixed model of single-trial RT, measured from the response cue (Supplementary Figure
    2), on task with a random intercept per participant (legend; Methods for the random effect), Satterthwaite
    p-value (Methods, model fitting). RT exclusions and transforms are not mentioned, so none is applied;
    log RT is a variant. Reproduced when RT is lower in CJ with p < 0.001. Partially reproduced when lower with
    p between 0.001 and 0.05. The test on 13 participant means is shown beside it.
- id: epochs-kept
  statement: After peak-to-peak artifact rejection an average of 98.9% of epochs are kept.
  source: Methods, MEG data processing and evoked activity, paragraph 1
  quote: Across participants, an average of 98.9% of epochs were kept in the analyses
  expected:
    quantity: mean percentage of epochs kept across participants
    value: 98.9
    tolerance: 1.1
    unit: percent
  criterion: Shared method PREPROCESSING, all ten blocks. The tolerance is 1.1 points, up to 100%, as 10%
    of the value would accept almost any rejection rate. The gradiometer limit is run in both readings of its
    unit. Reproduced when the mean is within tolerance under one of them.
- id: fig3a-task-cluster
  statement: Unisensory-free evoked responses to the same sequences are larger in amplitude in causality than
    in temporal order judgment blocks, in a bilateral cluster peaking around 700 ms (260 to 1250 ms over left
    sensors, 540 to 1025 ms over right sensors).
  source: Results, second section (Evoked responses elicited by causal judgments), paragraph 3; Figure 3A
  quote: The first bilateral cluster peaked around 700 ms following the onset of the audiovisual sequence
    ([260–1250 ms] in the left sensors; [540–1025 ms] in the right sensors, Fig. 3A ). During this time window,
    the amplitude of the evoked response was significantly higher for causality than for temporal order judgments
  statistics:
  - test: spatio-temporal cluster permutation test on paired t-tests
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation
    n: 13 participants x 6 sequences
  expected:
  - quantity: left cluster onset
    value: 260
    tolerance: 100
    unit: ms
  - quantity: left cluster offset
    value: 1250
    tolerance: 125
    unit: ms
  - quantity: right cluster onset
    value: 540
    tolerance: 100
    unit: ms
  - quantity: right cluster offset
    value: 1025
    tolerance: 102.5
    unit: ms
  criterion: Shared methods PREPROCESSING, UNISENSORY REMOVAL and CLUSTER TEST with their readings. Onsets have
    a tolerance of 100 ms, as 10% would be 26 and 54 ms and the paper's own control analysis moves them by
    60 and 165 ms (Supplementary Figure 5). The two polarities (t positive over left sensors, negative over
    right) are two clusters of one source (Figure 3A legend). Reproduced when there is a significant cluster of
    positive t with mainly left sensors and one of negative t with mainly right sensors, each covering 700
    ms, the absolute response being larger in CJ, and at least three of the four limits are within tolerance.
    Partially reproduced when only one side is significant, or both are but fewer limits match. Clusters that
    merge with the later one (suppfig4-late-cluster) are reported as merged and judged on their onsets.
- id: suppfig5-cluster-without-removal
  statement: The first task cluster persists when unisensory activity is not removed (200 to 1250 ms over left
    sensors, 375 to 1200 ms over right sensors).
  source: Results, second section, paragraph 3; Supplementary Figure 5
  quote: We demonstrate the persistence of this significant cluster of activity without removing the unisensory-specific
    activity (see Supplementary Fig. 5 )
  statistics:
  - test: spatio-temporal cluster permutation test, two-sided t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation
    n: 13 participants
  expected:
  - quantity: left cluster onset
    value: 200
    tolerance: 100
    unit: ms
  - quantity: left cluster offset
    value: 1250
    tolerance: 125
    unit: ms
  - quantity: right cluster onset
    value: 375
    tolerance: 100
    unit: ms
  - quantity: right cluster offset
    value: 1200
    tolerance: 120
    unit: ms
  criterion: As fig3a-task-cluster, with the same rule and tolerances, on the evoked responses without the
    unisensory removal step (Supplementary Figure 5; limits from its panels and the Peer Review File).
- id: suppfig6-no-finger-effect
  statement: The first task cluster is not explained by the responding finger. In a task by finger analysis
    neither finger identity nor its interaction with task gives a significant cluster.
  source: Supplementary Figure 6 legend; Results, second section, paragraph 3
  quote: We demonstrate the persistence of this significant cluster of activity ... when decomposing the task
    contrast analysis by response choice (see Supplementary Fig. 6 )
  statistics:
  - about: main effect of finger identity, all clusters
    test: spatio-temporal clustering on a 2 by 2 ANOVA
    p: 0.05
    p_relation: ">"
    corrected: cluster permutation
    n: 13 participants
  - about: interaction of task and finger identity, all clusters
    test: spatio-temporal clustering on a 2 by 2 ANOVA
    p: 0.05
    p_relation: ">"
    corrected: cluster permutation
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test. Evoked responses per participant for task (CJ,
    TOJ) by finger (index, middle, from the response of each trial), a repeated-measures 2 by 2 ANOVA at each
    sensor and time, clusters on the F-values with permutation correction (Supplementary Figure 6 legend). Reproduced
    when no cluster has corrected p < 0.05 for finger or for the interaction; not reproduced when
    either has one. Open. The F threshold (6.76, the square of the 2.6 used elsewhere, is the base); the
    observations (13 participants, the base, since sequences do not each have both responses in every participant,
    or participant by sequence where all cells exist); and whether unisensory activity is removed first (removed,
    as the figure is said to replicate Figure 3A, is the base). Whether the task effect itself keeps a
    significant cluster is reported and must hold for "reproduced"; without it the claim is partially reproduced
    at most.
  depends_on:
  - fig3a-task-cluster
- id: fig3b-cluster-tracks-mcdcorr-causality
  statement: In causality judgment blocks, activity in the first cluster increases with the MCD_CORR value
    of the sequence (beta = 9.66 fT).
  source: Results, second section, paragraph 4; Figure 3B left
  quote: this evoked response was significantly correlated with MCD CORR (β = 9.66 ± 4.03 fT, p < 0.05) in
    causality
  statistics:
  - test: linear regression
    statistic: β = 9.66 ± 4.03 fT
    p: 0.05
    p_relation: "<"
    n: 13 participants
  expected:
    quantity: beta of cluster activity on z-scored MCD_CORR, causality blocks
    value: 9.66
    tolerance: 4.03
    unit: fT
  criterion: For each participant and sequence, the activity in the cluster of fig3a-task-cluster as root
    mean square (RMS) of the unisensory-free evoked response (Figure 3B legend), regressed on z-scored MCD_CORR.
    Open. Sensors, (a) both sides, as the cluster is called bilateral, (b) left only, (c) right only. Measure,
    (a) RMS over the cluster's sensors at each time, then mean over its times, (b) RMS over all its samples,
    (c) signed mean with the right side's sign flipped, since the same plot for the later cluster shows negative
    values (Supplementary Figure 4B). Model, (a) linear mixed model with a random intercept per participant
    (as in Methods, MEG x behavior correlation), (b) ordinary regression. Reproduced when, under one combination,
    beta is within tolerance (the printed uncertainty) and p < 0.05. Partially reproduced when beta is positive
    with p < 0.05 but outside tolerance under all. The number of combinations that match is reported.
  depends_on:
  - fig3a-task-cluster
- id: fig3b-no-mcdcorr-effect-order
  statement: In temporal order judgment blocks, activity in the first cluster is not related to MCD_CORR (beta
    = 2.37 fT, p = 0.53).
  source: Results, second section, paragraph 4; Figure 3B right
  quote: but not in temporal order judgments (β = 2.37 ± 3.76 fT, p = 0.53, interaction p < 0.05)
  statistics:
  - test: linear regression
    statistic: β = 2.37 ± 3.76 fT
    p: 0.53
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test, the regression of fig3b-cluster-tracks-mcdcorr-causality
    on the TOJ blocks, with the sensors, measure and model adopted there. Reproduced when p >= 0.05, not
    reproduced when p < 0.05. Beta is reported against the printed 2.37 fT with its uncertainty of 3.76.
  depends_on:
  - fig3a-task-cluster
- id: fig3b-mcdcorr-by-task-interaction
  statement: The relation between activity in the first cluster and MCD_CORR differs between the tasks, being
    stronger in causality judgments.
  source: Results, second section, paragraph 4; Figure 3B
  quote: significantly correlated with MCD CORR (β = 9.66 ± 4.03 fT, p < 0.05) in causality but not in temporal
    order judgments (β = 2.37 ± 3.76 fT, p = 0.53, interaction p < 0.05)
  statistics:
  - about: interaction of MCD_CORR and task
    test: linear regression
    p: 0.05
    p_relation: "<"
    n: 13 participants
  criterion: The model of fig3b-cluster-tracks-mcdcorr-causality on both tasks together, with task and its interaction
    with z-scored MCD_CORR, under the readings named there. Reproduced when the interaction has p < 0.05
    with the larger slope in CJ under the combination adopted there. Partially reproduced when the slope is larger
    in CJ and p < 0.05 only under other combinations.
  depends_on:
  - fig3a-task-cluster
- id: cluster-no-mcdlag-effect
  statement: Activity in the first cluster is not related to MCD_LAG.
  source: Results, second section, paragraph 4
  quote: The regression with MCD LAG was not significant (p > 0.05)
  statistics:
  - test: linear regression
    p: 0.05
    p_relation: ">"
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test, the regression of fig3b-cluster-tracks-mcdcorr-causality
    with z-scored MCD_LAG as predictor and the choices adopted there. The sentence does not say which task;
    it is tested in each task, and in both together as a variant. Reproduced when p >= 0.05 in both tasks,
    partially reproduced when p < 0.05 in one, not reproduced when p < 0.05 in both.
  depends_on:
  - fig3a-task-cluster
- id: fig3c-activity-predicts-causal-report
  statement: Single-trial activity in the first cluster predicts the participant's response in the causality
    task, and this relation differs between tasks (significant interaction of activity and task).
  source: Results, second section, paragraph 5; Figure 3C
  quote: Given the significant interaction (β = −0.32 ± 0.159 pT, p < 0.05), we looked at the main effect of
    evoked activity in both tasks. We found that the evoked activity in this cluster could predict single-trial
    responses in the causal inference task (β = 195 ± 128 fT, p < 0.05)
  statistics:
  - about: interaction of evoked activity and task
    test: single-trial logistic regression (mixed model)
    statistic: β = −0.32 ± 0.159 pT
    p: 0.05
    p_relation: "<"
    n: 13 participants
  - about: evoked activity, causality judgment blocks
    test: single-trial logistic regression (mixed model)
    statistic: β = 195 ± 128 fT
    p: 0.05
    p_relation: "<"
    n: 13 participants
  criterion: Generalized linear mixed model, logistic link, of the single-trial response ("same cause" in
    CJ, "visual first" in TOJ) on the RMS activity of the trial in the cluster of fig3a-task-cluster, task and
    their interaction, participant as random effect (Methods, MEG x behavior correlation); then activity alone
    within CJ. The full model is compared with the simpler ones (Results; likelihood ratio, the comparison
    is not named). The printed coefficients are not targets, because a logistic coefficient has no unit
    of field, the two are given in different units, and 195 with an uncertainty of 128 does not give p <
    0.05. Reproduced when the interaction has p < 0.05 and activity in CJ has a positive coefficient with p
    < 0.05. Partially reproduced when only one of the two holds. Open. Sensors and measure, as in fig3b-cluster-tracks-mcdcorr-causality;
    whether the unisensory part, fitted on averages, is subtracted from each trial (base, as the text calls
    it multisensory evoked activity) or not; random intercept only (base) or with a random slope.
  depends_on:
  - fig3a-task-cluster
- id: fig3c-activity-not-predict-order-report
  statement: Single-trial activity in the first cluster does not predict the participant's response in the temporal
    order task (p = 0.90).
  source: Results, second section, paragraph 5; Figure 3C
  quote: could not predict participants’ temporal order in the temporal order judgment task (β = 19.0 ± 15.2
    fT, p = 0.90)
  statistics:
  - test: single-trial logistic regression (mixed model)
    statistic: β = 19.0 ± 15.2 fT
    p: 0.9
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test, the within-task model of fig3c-activity-predicts-causal-report
    on TOJ trials with the choices adopted there. Reproduced when p >= 0.05, not reproduced when p < 0.05. The
    printed beta and uncertainty do not agree with p = 0.90, so neither is a target.
  depends_on:
  - fig3a-task-cluster
- id: fig3d-cluster-sources
  statement: The first task effect is source localized to the right posterior superior temporal sulcus, the
    right supramarginal gyrus and the bilateral superior parietal gyrus.
  source: Results, second section, paragraph 6 (cited there as Fig. 3E); Figure 3D in the legend
  quote: located this effect in the right posterior superior temporal sulcus, right supramarginal gyrus, and
    bilateral superior parietal gyrus
  criterion: Methods, MRI-MEG co-registration and source reconstruction. Per participant, FreeSurfer surfaces,
    3-layer BEM, about 4.9 mm source spacing, dSPM with depth weighting 0.8 and loose orientation 0.4, orientations
    pooled by the norm, noise covariance from the empty room; the inverse operator is applied to the participant's
    t-values (Results), morphed to the FreeSurfer average and averaged. Open. The time
    window (the cluster's, base), how a participant's t-values are formed (over the 6 sequences, base, or over
    trials), the display threshold, and the atlas. The paper judges by eye. Working rule, the reader's own.
    With the Destrieux atlas (Desikan-Killiany as a variant), a region counts as found when it holds vertices
    among the top 5% of the group map. Reproduced when all four regions (right pSTS, right SMG, left
    and right SPG) are found, partially when two or three are. The outcome rests on that assumption, and the
    result at the top 1% and 10% is shown.
  depends_on:
  - fig3a-task-cluster
- id: suppfig4-late-cluster
  statement: A second, later bilateral cluster over central to frontal sensors also shows larger amplitude in
    causality than in temporal order judgment blocks, from about 1450 ms to the end of the epoch.
  source: Results, second section, paragraph 3; Supplementary Figure 4A
  quote: This analysis revealed two bilateral significant clusters (the first is reported in Fig. 3 ; the second
    in Supplementary Fig. 4
  statistics:
  - test: spatio-temporal cluster permutation test, two-sided t-test
    p: 0.05
    p_relation: "<"
    corrected: cluster permutation
    n: 13 participants
  expected:
  - quantity: left cluster onset
    value: 1445
    tolerance: 144.5
    unit: ms
  - quantity: right cluster onset
    value: 1475
    tolerance: 147.5
    unit: ms
  criterion: The test of fig3a-task-cluster, same readings. Reproduced when, apart from the first cluster, there
    is a significant cluster on each side (positive t left, negative t right) that starts within tolerance
    and lasts to the end of the epoch (1800 ms). Partially reproduced when one side only meets this, or when
    the late effect is significant but joined to the first cluster.
- id: suppfig4-late-cluster-no-behavior-link
  statement: Activity in the second cluster is not related to participants' responses (all p > 0.9).
  source: Results, second section, paragraph 6; Supplementary Figure 4B
  quote: The second significant cluster of task-related differences of activity showed no link with the overt
    reports (all p > 0.9)
  statistics:
  - test: logistic regression on the probability of a response
    p: 0.9
    p_relation: ">"
    n: 13 participants
  criterion: A claim of absence, judged on the paper's test, the models of fig3c-activity-predicts-causal-report
    with the activity of the second cluster and the choices adopted there. Reproduced when activity has p >=
    0.05 in CJ and in TOJ, not reproduced when it has p < 0.05 in either. The p-values are reported against
    the printed bound of 0.9.
  depends_on:
  - suppfig4-late-cluster
- id: suppfig4-late-cluster-reaction-time
  statement: Activity in the second cluster is related to the reaction time difference between the tasks.
  source: Results, second section, paragraph 6; Supplementary Figure 4 legend
  quote: but did reveal differences in RTs linked to the motor responses (details are provided in Supplementary
    Fig. 4 )
  statistics:
  - test: not named
    p: 0.05
    p_relation: "<"
    n: 13 participants
  criterion: The legend says only that the cluster "captures this difference (p < 0.05)" and names no test.
    Readings (a) linear mixed model of single-trial RT on cluster activity over both tasks, random intercept
    per participant, the paper's RT model with activity in place of task; (b) the same with task as
    a covariate; (c) across participants, the correlation of the CJ minus TOJ difference in activity with that
    in RT. Reproduced when all three give p < 0.05 with higher activity going with shorter RT. When they differ,
    the author adopts (a) as an assumption, the closest to a test the paper describes, or blocks the claim
    as methods_underspecified.
  depends_on:
  - suppfig4-late-cluster
  - suppfig2-rt-faster-causality
- id: suppfig4-late-cluster-sources
  statement: The second cluster is source localized to the left motor and premotor cortices and the bilateral
    superior parietal gyrus.
  source: Supplementary Figure 4C and its legend
  inferred: Stated in the legend of Supplementary Figure 4 ("this cluster was located in the left motor and left
    premotor cortices as well as in bilateral Superior Parietal Gyrus (SPG)"), a PDF outside the text the
    quote checker reads.
  criterion: As fig3d-cluster-sources, in the window of the second cluster, with the same open points and working
    rule. Regions, left precentral gyrus and central sulcus (motor), left superior and middle frontal
    areas next to it (premotor), left and right superior parietal gyrus. Reproduced when all four are found,
    partially when two or three are.
  depends_on:
  - suppfig4-late-cluster
- id: fig4b-audio-localizer-mcda
  statement: In auditory localizer blocks a temporal response function on the model's auditory input (MCD_A) predicts
    MEG activity in a bilateral central cluster (rho = 0.15).
  source: Results, third section (The dynamics of the MCD CORR and the MCD LAG units), paragraph 4; Figure 4B
  quote: Cluster-based permutations revealed that the sensors best explained by the MCD A form a bilateral central
    cluster (Pearson’s ⍴ = 0.15, p < 0.001, Fig. 4B )
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.15
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_A, auditory blocks
    value: 0.15
    tolerance: 0.015
  criterion: Shared method TRF with its readings R1 to R8. Reproduced when a cluster of positive scores with
    sensors on both sides has corrected p < 0.05 and rho is within tolerance under one reading of R7. Partially
    reproduced when the cluster is significant but rho is outside tolerance under all, or the cluster is on
    one side only. The printed R2 of about 2.2% is the square of rho and is no second test.
- id: fig4b-visual-localizer-mcdv
  statement: In visual localizer blocks a temporal response function on the model's visual input (MCD_V) predicts
    MEG activity in a bilateral posterior cluster (rho = 0.11).
  source: Results, third section, paragraph 4; Figure 4B
  quote: was able to predict the observed MEG activity (⍴ = 0.11, p < 0.001). Cluster-based permutations revealed
    a significant bilateral posterior cluster of predicted sensors
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.11
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_V, visual blocks
    value: 0.11
    tolerance: 0.011
  criterion: As fig4b-audio-localizer-mcda with MCD_V in visual blocks. The cluster must be bilateral and posterior
    (Topography words, opening comment).
- id: fig4b-causality-mcda
  statement: In causality judgment blocks the MCD_A unit predicts MEG activity in a bilateral central cluster
    (rho = 0.14 in the text).
  source: Results, third section, paragraph 6; Figure 4B
  quote: a bilateral central cluster (⍴ = 0.14, p < 0.001), consistent with an auditory evoked response topography
    for MCD A
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.14
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_A, causality blocks
    value: 0.14
    tolerance: 0.014
  criterion: As fig4b-audio-localizer-mcda, with all four units fitted together and the other three set to
    zero for the prediction (Results, third section, paragraph 5). The Figure 4 legend prints 0.16 for this
    same value, so rho matches when it is within 10% of 0.14 or of 0.16.
- id: fig4b-causality-mcdv
  statement: In causality judgment blocks the MCD_V unit predicts MEG activity in a bilateral posterior cluster
    (rho = 0.18).
  source: Results, third section, paragraph 6; Figure 4B
  quote: a bilateral posterior component consistent with a visual evoked response topography for MCD V (⍴ =
    0.18, p < 0.001)
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.18
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_V, causality blocks
    value: 0.18
    tolerance: 0.018
  criterion: As fig4b-causality-mcda (one printed value here), for MCD_V. The cluster must be bilateral and
    posterior.
- id: fig4b-causality-mcdcorr
  statement: In causality judgment blocks the MCD_CORR unit predicts MEG activity in a bilateral central cluster
    (rho = 0.18).
  source: Results, third section, paragraph 6; Figure 4B
  quote: MCD CORR significantly predicted the MEG response in a bilateral central cluster (⍴ = 0.18, p < 0.001)
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.18
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_CORR, causality blocks
    value: 0.18
    tolerance: 0.018
  criterion: As fig4b-causality-mcda (one printed value here), for MCD_CORR.
- id: fig4b-causality-no-mcdlag
  statement: In causality judgment blocks the MCD_LAG unit has no significant predictive power on MEG activity
    (rho = 0.01, p = 0.1).
  source: Results, third section, paragraph 6; Figure 4B
  quote: MCD LAG had no significant predictive power (⍴ = 0.01, p = 0.1) on the MEG activity
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.01
    p: 0.1
    corrected: cluster permutation
    n: 78 folds, 13 participants
  criterion: A claim of absence, judged on the paper's test (shared method TRF, the base adopted by the author).
    Reproduced when no cluster of positive scores has corrected p < 0.05, not reproduced when one has. Rho
    is reported in each reading of R7. The other readings of R1 to R6 and R8 are shown. The paper's own split
    and reduced analyses show significant MCD_LAG sensors in causality blocks (white sensors in Supplementary
    Figures 7A, 7B and 8), so the notes say how the result depends on the time span.
- id: fig4b-order-mcda
  statement: In temporal order judgment blocks the MCD_A unit predicts MEG activity in a bilateral central cluster
    (rho = 0.13).
  source: Results, third section, paragraph 7; Figure 4B
  quote: the MCD A component predicted the activity in a bilateral central cluster (⍴ = 0.13, p < 0.001)
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.13
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_A, temporal order blocks
    value: 0.13
    tolerance: 0.013
  criterion: As fig4b-causality-mcda (one printed value here), in TOJ blocks.
- id: fig4b-order-mcdv
  statement: In temporal order judgment blocks the MCD_V unit predicts MEG activity in a bilateral posterior
    cluster (rho = 0.16).
  source: Results, third section, paragraph 7; Figure 4B
  quote: the MCD V component in a bilateral posterior component (⍴ = 0.16, p < 0.001)
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.16
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_V, temporal order blocks
    value: 0.16
    tolerance: 0.016
  criterion: As fig4b-causality-mcdv, in TOJ blocks.
- id: fig4b-order-mcdlag
  statement: In temporal order judgment blocks the MCD_LAG unit predicts MEG activity in a left frontal cluster
    (rho = 0.12).
  source: Results, third section, paragraph 7; Figure 4B
  quote: MCD LAG significantly predicted the MEG response in a left frontal cluster (⍴ = 0.12, p < 0.005)
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.12
    p: 0.005
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_LAG, temporal order blocks
    value: 0.12
    tolerance: 0.012
  criterion: As fig4b-causality-mcda (one printed value here), for MCD_LAG in TOJ blocks. The side is open, as
    this passage says left frontal and the section's last paragraph says a frontal right cluster. Reproduced when
    a cluster of positive scores has corrected p < 0.05, lies in front of the helmet's centre on either side,
    and rho is within tolerance under one reading of R7. Partially reproduced when a cluster is significant
    but not frontal, or rho does not match. The number of participants with a positive score is reported
    (10 of 13 in the Peer Review File).
- id: fig4b-order-mcdcorr
  statement: In temporal order judgment blocks, although correlation is not the task, the MCD_CORR unit predicts
    MEG activity in a bilateral central cluster (rho = 0.17).
  source: Results, third section, paragraph 7; Figure 4B
  quote: despite participants engaging in a temporal order task, the MCD CORR showed a significant bilateral
    central cluster (⍴ = 0.17, p < 0.001)
  statistics:
  - test: two-tailed t-test against 0 with spatial cluster permutations
    statistic: ρ = 0.17
    p: 0.001
    p_relation: "<"
    corrected: cluster permutation
    n: 78 folds, 13 participants
  expected:
    quantity: cross-validated Pearson correlation, MCD_CORR, temporal order blocks
    value: 0.17
    tolerance: 0.017
  criterion: As fig4b-causality-mcda (one printed value here), for MCD_CORR in TOJ blocks.
- id: fig4c-unit-sources
  statement: Model fits are source localized to bilateral posterior superior temporal gyrus for MCD_A, bilateral
    occipital cortex for MCD_V, and bilateral superior temporal gyrus, posterior superior temporal sulcus and
    supramarginal gyrus for MCD_CORR.
  source: Figure 4C legend; Results, third section, paragraphs 4 and 9
  quote: Source estimations (inflated brain) locate MCD A in bilateral posterior superior temporal gyrus, MCD V
    in bilateral occipital cortices, MCD CORR in bilateral superior temporal gyrus, bilateral posterior superior
    temporal sulcus and bilateral supramarginal gyrus
  criterion: The inverse operator of fig3d-cluster-sources applied to each participant's sensor map of correlation
    values, morphed to the average brain (Results, third section, paragraph 4) and averaged. Open. Which
    blocks feed each map (the localizers for MCD_A and MCD_V, as paragraph 4 says; CJ, TOJ or their mean for
    MCD_CORR), the display threshold and the atlas. The working rule of fig3d-cluster-sources applies, region
    by region and side by side. Reproduced when every named region is found on both sides, partially when each
    unit has at least one of its regions on one side. The outcome rests on that assumption.
  depends_on:
  - fig4b-audio-localizer-mcda
  - fig4b-visual-localizer-mcdv
  - fig4b-causality-mcdcorr
  - fig4b-order-mcdcorr
- id: fig4c-mcdlag-no-source
  statement: No consistent cortical source is found for the MCD_LAG fit.
  source: Results, third section, paragraph 7; Figure 4C legend
  quote: Source reconstruction could not reveal any consistent source
  criterion: A claim of absence for which the paper names no test or threshold. The MCD_LAG correlation map of
    TOJ blocks is projected as in fig4c-unit-sources. The one test the paper describes for maps of scores
    (against 0, threshold T = 2.6, cluster permutation) can be applied to the source maps of the 13 participants,
    but the norm makes them positive, so it cannot show absence. Unless the paper's code gives a test,
    the claim is blocked as methods_underspecified, with the map shown.
  depends_on:
  - fig4b-order-mcdlag
- id: suppfig7-stable-across-halves
  statement: The temporal response function results are stable when the evoked response is split into an early
    (0 to 500 ms) and a late (500 to 1000 ms) half, which the paper takes to rule out decisional processes.
  source: Results, third section, paragraph 8; Supplementary Figure 7
  quote: we replicated the analysis by splitting the evoked response in two halves ... The results show that
    the temporal response functions are stable across the two halves
  criterion: Shared method TRF run on each half (Supplementary Figure 7). "Stable" is not tested in the paper.
    It is read as the same units being significant (a cluster of positive scores with corrected p < 0.05) in
    both halves, in CJ and in TOJ blocks. Whether the fit is made anew in each half (base, as the analysis
    is replicated) or only scored there is open. Reproduced when MCD_CORR, the unit the argument is about,
    and MCD_V are significant in both halves in both tasks, as the figure shows. Partially reproduced when
    MCD_CORR is significant in both halves in one task only. The other units are reported and do not decide,
    because the paper's own figure and the Peer Review File show them changing (MCD_A absent in the late half
    of CJ, MCD_LAG present in CJ and absent in the late half of TOJ).
  depends_on:
  - fig4b-causality-mcdcorr
  - fig4b-order-mcdcorr
- id: suppfig8-stable-ambiguous-stimuli
  statement: The temporal response function results are unchanged when only the four sequences that are ambiguous
    in the temporal order task are used.
  source: Results, third section, paragraph 8; Supplementary Figure 8
  quote: The results show that the temporal response functions remain stable in this reduced dataset and that
    the results remain unchanged compared to the complete dataset
  criterion: Shared method TRF on four sequences (52 folds). The legend gives them by colour (blue, green, orange,
    red), which are sequences 6, 5, 2 and 4 (opening comment, Stimuli); they should also be the four with "visual
    first" proportions closest to 0.5. "Unchanged" is read as the pattern of significant units (cluster of
    positive scores, corrected p < 0.05) of the complete data, that is MCD_A, MCD_V and MCD_CORR in both
    tasks, MCD_LAG in TOJ and not in CJ. Reproduced when all eight agree. Partially reproduced when MCD_A,
    MCD_V and MCD_CORR hold in both tasks but MCD_LAG does not follow. The paper's own figure shows the latter
    (MCD_LAG near 0.16 in CJ and slightly below 0 in TOJ), at odds with its sentence, and the notes say so.
  depends_on:
  - fig4b-causality-mcdcorr
  - fig4b-causality-no-mcdlag
  - fig4b-order-mcdlag
  - fig4b-order-mcdcorr
- id: suppfig9-sensitivity
  statement: The first task effect would be detected with far fewer data. Any combination of participants and repetitions
    above about 10,500 trials in total is sufficient, against the 19,500 recorded.
  source: Supplementary Figure 9 and its legend; Methods, Participant details
  inferred: Stated in the legend of Supplementary Figure 9 ("Any combination of number of participants and number
    of repetitions per participant above the red line (which corresponds to a total of 10,500 trials) would
    be sufficient to show an effect"), a PDF outside the text the quote checker reads. The main text only
    says that a sensitivity analysis is available.
  statistics:
  - test: one sample two-sided t-test on the average in the cluster
    p: 0.05
    p_relation: "<"
    corrected: for multiple comparisons (method not named)
  criterion: Supplementary Figure 9 legend and Peer Review File (Reviewer 2, point 3). For 4 to 13 participants
    and 30 to 150 repetitions of each sequence in steps of 15 (both tasks together, 150 being the full data),
    draw participants and trials at random, compute the average t of the task contrast in the cluster of fig3a-task-cluster,
    repeat 100 times and average. Reproduced when every combination above the line in the figure (from
    13 participants with about 65 repetitions to 7 with 150) has an average t with two-sided p < 0.05. Partially
    reproduced when at least 80% of them have, a share chosen by the reader. Open. The degrees of freedom
    (6 per participant minus 1, base, as in the cluster test) and the correction (none, base, as the cluster is
    already chosen). The cluster is defined on the full data, so the analysis is circular, and the notes say so.
    In the figure one combination above the line (9 participants, about 135 repetitions) seems to carry no
    mark of significance.
  depends_on:
  - fig3a-task-cluster
E
python tools/claims_check.py claims/lerousseau-2022.yaml paper/*.txt; grep -niE '—|–|rather' claims/lerousseau-2022.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;c=yaml.safe_load(open('claims/lerousseau-2022.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),{k:sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')},[d for x in c for d in x.get('depends_on',[]) if d not in ids])"
```

```
36 {'quote': 32, 'inferred': 4, 'statistics': 28, 'expected': 19, 'criterion': 36} []
```

**Agent**

I've written `claims/lerousseau-2022.yaml` with 36 claims. The quote checker passes with 0 problems.

**Text read**
- I read the version of record from PubMed Central (PMC9072402), including the Methods and Table 1.
- I also read the Supplementary Information (Figures 1 to 9, Tables 1 and 2), the Peer Review File and the Reporting Summary.
- There was no PDF of the article itself, so main Figures 2 to 4 were read from their legends. Parts of Figures 3A and 4B also appear in the Peer Review File.
- **No code was read.** The paper's code is deposited inside ds003922, whose files I may not open. The author should read it first, as it may settle several open points below.

**Counts**

| Field | Claims |
|---|---|
| Quote | 32 |
| `inferred` note instead of a quote | 4 (3 are stated only in the supplement PDF, 1 is read from Table 1) |
| Statistics | 28 |
| Expected values | 19 |
| Criterion | 36 |

**Details the paper leaves open, with the readings named**
- **Encoding model (temporal response functions):**
  - No basis in the text for a choice: the lag range, the ridge penalty, input scaling, and which sensors the reported correlation covers.
  - Best-supported reading given: evoked or single-trial data, unisensory removal or not, time span, and test over folds or participants.
- **Time constants:** Table 1 values by participant ID, or refitted. The link function and how R² is defined are also open.
- **Preprocessing:** baseline correction, the unit of the gradiometer rejection limit, and ICA component selection.
- **Cluster test:** sign flips or shuffled trial labels, the sensor neighbours, and p ≤ 0.01 (Methods) or p < 0.05 (legends).
- **Cluster activity:** which sensors, how the RMS is computed, and the regression model.
- **Source claims:** no threshold or atlas is given. The working rule in the file is mine and is marked as an assumption.
- **Absence of a source for MCD_LAG:** no test is named, so this claim is probably blocked.
- **Reader's definitions:** the words for sensor location ("central", "posterior") and a few partial-reproduction cut-offs are also mine, and are labelled where they could be mistaken for the paper's.

**Contradictions in the paper, recorded in the file**
- The MCD_CORR column of Supplementary Table 2 does not match the paper's own equations or Supplementary Figure 2. I checked this by computing the model from the printed values.
- Supplementary Figures 7 and 8 show the MCD_LAG result changing, while the text calls the results stable and unchanged.
- The MCD_LAG cluster is called left frontal in one place and right frontal in another.
- The MCD_A correlation in causality blocks is 0.14 in the text and 0.16 in the Figure 4 legend.
- The single-trial coefficients do not fit their printed p-values, so they are not used as targets.

**Missing from the paper**
- Supplementary Table 3 is cited but is not in the supplement. No claim depends on it.
- The rows of Supplementary Table 1 are not labelled as sound or flash. I inferred upper row sound, lower row flash, because only that gives the printed MCD_LAG signs.

## End of run

23 turns, 5 minutes, $2.55 at API prices, result: success.
