# tovar-2018 · claims · run 51096865525

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{f=1} f' docs/protocol.md | head -c 28000; ls -laR paper | head -40; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls claims; grep -rn "hc-15" --include=* . -l | head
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
[... 880 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00659.2017.txt",
 "limit": 640
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00659.2017.txt",
 "offset": 641
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/hc-15.data-description.txt papers/datasets/tovar-2018.yaml papers/match/crcns-hc-15.yaml; head -30 claims/henze-2000.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The paper is complete, and it cites no supplement. Next I'll read the linked code and the figures.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/dbridges/mea-tools.git; cd mea-tools && git log -5 --format='%H %ad %s' && git ls-files | grep -v -i -E 'png|svg|ico' | head -100; wc -l $(git ls-files | grep -E '\.py$|\.go$|\.m$|\.nb$|\.wl$'); cat README*
```

**Agent calls Bash**

```bash
which pdftoppm mutool; python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdfium2"
```

```
047958363df9d02ac5c33d28d8f2835a001c27cb Tue May 1 15:00:48 2018 -0700 Merge pull request #1 from dbridges/pyqt5
c9d2cee3b6896e0d146f54ef06e624aa8a195412 Thu Jan 4 22:48:50 2018 -0800 Merge pull request #2 from dbridges/upgrade-to-vispy-0.5.1
7f91a0e961c633b3f9461732c437a2ef04e3015a Thu Jan 4 22:48:00 2018 -0800 Upgrade to vispy latest
f170a0cdc552db4669f6ad4a138c0cb77320954c Sat Dec 2 21:41:09 2017 -0800 Upgrade to PyQt5
cc2831c97d9a9d09f9546c1f61d12dc7a5da3af2 Tue Jun 14 16:14:48 2016 -0700 Update README and add comments.
.gitignore
.idea/.name
.idea/codeStyleSettings.xml
.idea/inspectionProfiles/Project_Default.xml
.idea/inspectionProfiles/profiles_settings.xml
.idea/mea-tools.iml
.idea/misc.xml
.idea/modules.xml
.idea/vcs.xml
LICENSE.md
Makefile
README.md
extras/mac/MEA Tools.app/Contents/Info.plist
extras/mac/MEA Tools.app/Contents/MacOS/Application Stub
extras/mac/MEA Tools.app/Contents/Resources/AutomatorApplet.icns
[... 328 more lines not kept]
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz; print(fitz.__doc__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/mea-tools && cat pymea/pymea.py; cat mea-runner.py | head -150
```

```
#!/usr/bin/env python3

import os
import time
import itertools
import warnings

import numpy as np
import pandas as pd
import h5py

from scipy import signal
from scipy import stats
from scipy import interpolate

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

from . import util
from . import optics
[... 811 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/mea-tools && cat pymea/ui/visualizations/conduction_vis.py | head -200; grep -n '::usage\|\[RuleDelayed\]\|:=' mathematica/MEA_Analysis_Library.nb | head -150
```

```
# -*- coding: utf-8 -*-
# Copyright (c) 2015, UC Santa Barbara
# Hansma Lab, Kosik Lab
# Originally written by Daniel Bridges


import math

import numpy as np
from vispy import visuals, gloo

from .base import LineCollection, Visualization, Theme
import pymea as mea
import pymea.util as util


class MEAConductionVisualization(Visualization):
    VERTEX_SHADER = """
    attribute vec4 a_position;
    attribute vec4 a_color;
[... 233 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00659.2017.pdf",
 "pages": "4-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The page reader needs a renderer that isn't installed, so I'll try a throwaway one in the temp directory. I'll also read the remaining code.

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv pdfenv && pdfenv/bin/pip -q install pypdfium2 pillow 2>&1 | tail -3; cat > r.py <<'E'
import sys,pypdfium2 as p
d=p.PdfDocument(sys.argv[1]); print(len(d))
for i in range(len(d)): d[i].render(scale=2.2).to_pil().save(f"{sys.argv[2]}/p{i+1}.png")
E
mkdir -p pages && pdfenv/bin/python r.py paper/10.1152-jn.00659.2017.pdf pages; echo $TMPDIR; ls pages
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/mea-tools && cat pymea/mea_cython.pyx; python3 - <<'E'
import re
s=open('mathematica/MEA_Analysis_Library.nb').read()
for m in re.finditer(r'RowBox\[\{"([A-Za-z0-9]+)", "\["',s): pass
print(sorted(set(re.findall(r'"((?:MEA|Prop|Cond|Spike|Burst|Bandpass|Coact|Laten|Remove|Cofir|Average|Extract)[A-Za-z0-9]*)"',s))))
print(re.findall(r'(?i).{0,120}(?:conduct|propagat|burstiness|latenc|coincid).{0,160}',s)[:60])
E
```

Result: not kept, because it reads the paper's text.

```
import sys

import numpy as np
import pandas as pd
cimport numpy as np
cimport cython
from scipy import signal

import pymea as mea

__all__ = ['find_series_peaks', 'min_max_bin']

def find_series_peaks(series, double amp=6.0, neg_only=False):
    cdef np.ndarray[float] input_data
    cdef np.ndarray[double] bf, af, data
    cdef double pos_thresh, neg_thresh, fs, dt, t0, a, b, c, x, last_choice
    cdef int n, maxn, min_sep, lookaround, last_neg_peak
    cdef list peaks = []
    input_data = series.values

[... 137 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p10.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p9.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p5.png"
}
```

Result: no output.

**Agent**

The figures are legible. A few method details remain to settle: the burst statistics in the Mathematica library, filtering in the viewer, and the cited burstiness index.

**Agent calls Bash**

```bash
cd $TMPDIR/code/mea-tools && grep -n 'filter\|extract_conduction\|condens' -r pymea/ui | head -40; cat > $TMPDIR/nb.py <<'E'
import re,sys
s=open(sys.argv[1]).read()
s=re.sub(r'\\\n','',s)
toks=re.findall(r'"((?:[^"\\]|\\.)*)"|(\bCell\[)',s)
out=[]
for a,b in toks:
    out.append('\n###\n' if b else a.replace('\\n','\n'))
t=' '.join(out)
print(re.sub(r'[ \t]+',' ',t))
E
python3 -I $TMPDIR/nb.py mathematica/MEA_Analysis_Library.nb > $TMPDIR/lib.txt; python3 -I $TMPDIR/nb.py mathematica/MEA_Examples.nb > $TMPDIR/ex.txt; wc $TMPDIR/lib.txt $TMPDIR/ex.txt; grep -n -i 'burst\|MEA120Distance\|velocity\|0\.0007\|propagat\|conduct' $TMPDIR/lib.txt | cut -c1-400 | head -50; grep -n -i 'burst\|velocity\|propagat\|conduct\|latency' $TMPDIR/ex.txt | cut -c1-300 | head -30
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

```
pymea/ui/viewer.py:117:            self.analog_vis.filtered = \
pymea/ui/viewer.py:118:                self.controller.filterCheckBox.isChecked()
pymea/ui/viewer.py:281:            self.filterCheckBox.setChecked(
pymea/ui/viewer.py:282:                settings.value('filterCheckBox', False, type=bool)
pymea/ui/viewer.py:299:        settings.setValue('filterCheckBox', self.filterCheckBox.isChecked())
pymea/ui/viewer.py:407:    def on_filterCheckBox_toggled(self, checked):
pymea/ui/viewer.py:410:        self.canvas.analog_vis.filtered = checked
pymea/ui/viewer.py:443:    def on_filterLowSpinBox_valueChanged(self, val):
pymea/ui/viewer.py:446:        self.canvas.analog_vis.filter_cutoff = [
pymea/ui/viewer.py:447:            self.filterLowSpinBox.value(),
pymea/ui/viewer.py:448:            self.filterHighSpinBox.value()
pymea/ui/viewer.py:452:    def on_filterHighSpinBox_valueChanged(self, val):
pymea/ui/viewer.py:455:        self.canvas.analog_vis.filter_cutoff = [
pymea/ui/viewer.py:456:            self.filterLowSpinBox.value(),
pymea/ui/viewer.py:457:            self.filterHighSpinBox.value()
pymea/ui/main_window.py:142:        self.filterCheckBox = QtWidgets.QCheckBox(self.analogPage)
pymea/ui/main_window.py:143:        self.filterCheckBox.setObjectName("filterCheckBox")
pymea/ui/main_window.py:144:        self.horizontalLayout_7.addWidget(self.filterCheckBox)
pymea/ui/main_window.py:145:        self.filterLowSpinBox = QtWidgets.QDoubleSpinBox(self.analogPage)
pymea/ui/main_window.py:146:        self.filterLowSpinBox.setKeyboardTracking(False)
[... 29 more lines not kept]
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "Kumbhare Baron 2015 \"A novel tri-component scheme for classifying neuronal discharge patterns\" burstiness index definition interspike interval formula"
}
```

**Agent calls Bash**

```bash
sed -n 200,344p $TMPDIR/code/mea-tools/pymea/ui/visualizations/conduction_vis.py; grep -n "conduction_vis\|analog_data\|bandpass" $TMPDIR/code/mea-tools/pymea/ui/viewer.py | head -30; python3 - <<'E'
import json
d=json.load(open('targets/crcns.json'))
print([json.dumps(x)[:1500] for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'hc-15' in json.dumps(x)][:1])
E
grep -n "$(printf '\xef\xbf\xbd')" paper/10.1152-jn.00659.2017.txt | wc -l
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent**

The preprint of this paper may settle details that the published version leaves open, so I'll check its Methods.

**Agent calls WebFetch**

```json
{
 "url": "https://www.biorxiv.org/node/37121.full",
 "prompt": "Quote verbatim every passage about: burstiness index and how computed; how propagation signals are identified; the coincidence window in ms; how subthreshold eAPs on averaged electrodes are identified/criteria; number of events averaged; filtering before averaging; how firing frequency is computed; TTX amplitude statistics test; how latency measured."
}
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://pubmed.ncbi.nlm.nih.gov/25256642/",
 "prompt": "Quote the abstract verbatim."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sleep 40
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.biorxiv.org/node/37121.full",
 "prompt": "Quote verbatim every passage about: burstiness index and how computed; how propagation signals are identified; the coincidence window in ms; how subthreshold eAPs on averaged electrodes are identified/criteria; number of events averaged; filtering before averaging; how firing frequency is computed; TTX amplitude statistics test; how latency measured."
}
```

Result: the fetched text is not kept.

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > maps.py <<'E'
import sys,numpy as np,pypdfium2 as p
from PIL import Image
from collections import deque
d=p.PdfDocument(sys.argv[1]); S=8; k=S/2.2
cols="ABCDEFGHJKLM"
# rough boxes in 2.2-scale px: page, box
M={'1A':(4,(222,205,480,463)),'3A':(7,(150,218,285,352)),'4A':(8,(116,212,240,335)),'6Btop':(10,(634,241,768,375)),'6Bbot':(10,(634,393,768,527)),'6D':(10,(526,591,662,725)),'7A':(11,(291,504,416,627)),
'7C11':(11,(608,504,733,627)),'7C17':(11,(756,504,881,627)),'7C26':(11,(901,504,1026,627))}
im={}
for n,(pg,b) in M.items():
    if pg not in im: im[pg]=np.array(d[pg-1].render(scale=S).to_pil().convert('RGB')).astype(int)
    a=im[pg][int(b[1]*k):int(b[3]*k),int(b[0]*k):int(b[2]*k)]
    g=a.max(2); red=(a[:,:,0]>180)&(a[:,:,1]<110)
    dark=(g<190); H,W=g.shape
    lab=np.zeros((H,W),int); comps=[]
    for y in range(H):
        for x in np.flatnonzero(dark[y]&(lab[y]==0)):
            if lab[y,x]: continue
            q=deque([(y,x)]); lab[y,x]=1; pts=[]
            while q:
                v,u=q.popleft(); pts.append((v,u))
                for dv,du in((1,0),(-1,0),(0,1),(0,-1)):
                    r,c=v+dv,u+du
                    if 0<=r<H and 0<=c<W and dark[r,c] and not lab[r,c]: lab[r,c]=1; q.append((r,c))
            if len(pts)>25:
                P=np.array(pts); comps.append((*P.mean(0),len(pts),np.median(g[P[:,0],P[:,1]])))
    C=np.array(comps); med=np.median(C[:,2]); C=C[(C[:,2]>.5*med)&(C[:,2]<1.7*med)]
    x0,x1=C[:,1].min(),C[:,1].max(); y0,y1=C[:,0].min(),C[:,0].max()
    f=lambda c:cols[int(round((c[1]-x0)/(x1-x0)*11))]+str(int(round((c[0]-y0)/(y1-y0)*11))+1)
    bl=[f(c) for c in C if c[3]<80]
    ry,rx=np.nonzero(red); r=f((ry.mean(),rx.mean())) if len(ry) else None
    print(n,'dots',len(C),'index',r,'black',len(bl),sorted(bl,key=lambda e:(e[0],int(e[1:]))))
E
time pdfenv/bin/python maps.py paper/10.1152-jn.00659.2017.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && pdfenv/bin/pip -q install numpy 2>&1 | grep -v notice; time timeout 120 pdfenv/bin/python maps.py paper/10.1152-jn.00659.2017.pdf
```

Result: not kept, because it reads the paper's text.

**Agent**

The maps pass the checks the paper allows: 16 electrodes in Fig 3A (2 + 14 in the text), 31 at 17 DIV (Fig 7E), and the stated index electrodes throughout. Now I'll write the claims file.

**Agent calls Bash**

```bash
cat > claims/tovar-2018.yaml <<'E'
# Claims for Tovar, Bridges, Wu, Randall, Audouard, Jang, Hansma & Kosik (2018), J Neurophysiol
# 120:306-320, "Action potential propagation recorded from single axonal arbors using
# multielectrode arrays", doi:10.1152/jn.00659.2017. Its data are in CRCNS hc-15
# (doi:10.6080/K0VT1Q8N).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PyMuPDF text of the journal PDF, supplied under paper/), whole.
# The paper cites no supplement. The PDF's pages 3 to 11 were rendered to read the figures and the
# signs that the text prints as a replacement character (plus/minus, minus, =, <, >). The quotes are
# cut with "..." at those signs. The dataset's files were not looked at; the archive's title and
# data description were read to know which experiments it is meant to hold.
#
# Code read: https://github.com/dbridges/mea-tools (linked in the Methods), commit
# 047958363df9d02ac5c33d28d8f2835a001c27cb. It holds spike detection, OPTICS spike sorting, a
# tagger of co-firing electrode pairs, averaging around co-occurring spikes and a viewer (Python,
# pymea/), and a Mathematica library of imports, plots and burst statistics. It holds no script for
# a figure of the paper, no routine that decides which electrodes of an average carry a spike, no
# latency fits, no burstiness index and no statistical test. Those were done by eye, in Igor or in
# scripts that are not public.
#
# Data the paper used: spontaneous activity of hippocampal neurons from P0 to P1 male C57BL/6 mice,
# cultured on confluent glia on 120-electrode planar arrays (100 um pitch, 30 um electrodes; columns
# A to M without I, rows 1 to 12), recorded with a MultiChannel Systems MEA 2100 at 20 kHz on 120
# channels, usually 3 to 5 min at 30 C, 5 to 30 days in vitro (DIV). Experiments:
#   - single recordings, for the counts of Figures 1 and 2 (up to 75 recordings);
#   - temperature series (30, 32, 34, 36, 38 C; the example at 30, 33, 36 C), one with 6 nM TTX;
#   - TTX series (control, 3, 5, 10, 20 nM) on two arrays for the amplitudes;
#   - one array followed over 25 h, and 4 arrays followed over 15 days (11 to 26 DIV);
#   - immunostained low-density cultures, and human iPSC-derived neurons (data not shown).
# The archive describes the deposit as the example recordings of Figures 1A-D, 3A, 4A-B, 6D-E, 7A-B
# and 7C-E, G, H, so the population claims rest on recordings beyond those examples.
#
# SHARED STEPS, cited by name in the criteria.
# DETECT. Each electrode's record is bandpass filtered with a second-order Butterworth filter, 0.2 to
#   4 kHz; a spike is a negative peak beyond six times the noise level; its time is the minimum of a
#   parabola fitted to the five samples centred on the peak (Methods, Spike detection and analysis).
#   From the code (detect_spikes, find_series_peaks): the filter runs forward and backward, the noise
#   level is median(|x|)/0.6745 over the whole record of that electrode, and after a spike the
#   search skips 1 ms. Variants, where the code differs from the Methods: a parabola through three
#   samples, and positive peaks also detected (the code's default).
# PAIR. The paper gives no coincidence window. The code (extract_conduction_windows, README) takes
#   every spike of a reference electrode with a spike on the test electrode within 0.7 ms before or
#   after. Unsorted spikes are used (Methods).
# GROUP. For a named list of electrodes, the code (tag_cond, cofiring_events) pools their spikes in
#   time order, cuts them wherever two successive spikes are more than 0.7 ms apart, and
#   keeps the pieces that hold as many spikes as there are electrodes.
# AVERAGE. The voltage of all electrodes in a 5-ms window centred on the reference electrode's spike,
#   averaged over co-occurrences (Results, Action potential propagation in single neurons at multiple
#   sites, paragraph 1). The number averaged is 200 in Figure 1C and in the code, 800 in Figure 3A;
#   200 is used unless a criterion says otherwise, or all when there are fewer. The Methods filter the
#   signals before analysis, so filtered voltage is averaged; the code averages the voltage as
#   stored, which is a variant. The index electrode is the one with the earliest negative
#   peak, and a latency is the time of an electrode's negative peak minus that of the index electrode
#   (Figures 3B, 4B top). OPEN: how a peak time is read from an average. Readings: the parabola of
#   DETECT applied to the average, or the sample of the minimum.
# CONSTITUENTS. OPEN: how an electrode is judged to carry a spike in the average. The paper says
#   only that signals were detected by eye and validated by averaging. Readings: (a) the
#   electrodes filled in the figure's map, where the signal has one; (b) the paper's own detection
#   rule carried over to the average, a negative peak beyond six times the noise of the average, the
#   noise being the electrode's DETECT noise level divided by the square root of the number averaged.
#   The scaling in (b) is the standard expectation for an average and is not in the paper.
# FIND. OPEN: how the propagation signals of a recording are enumerated. The paper did it by eye with
#   the viewer. The nearest rule it links is the code's tagger (tag_conductance_spikes): two
#   electrodes with at least 15 spikes each are a propagation pair when they have at least 12
#   isolated two-spike events (gap up to 1.2 ms), and either the SD of the spike time difference is
#   below 0.25 ms, or it is below 0.5 ms and the events are over 60% of the spikes of the
#   less active electrode. The code does not join pairs into signals. Readings: (a) a signal is a
#   connected set of pairs; (b) a signal is an index electrode with every electrode paired to it
#   that it leads, taken from the electrode with most co-occurring spikes down, each electrode used
#   once. The code sorts spikes before tagging; the paper used unsorted spikes, which come first.
# SLOPE. y is the control latency minus the latency in the condition, x the control latency, one
#   point per constituent electrode, with a straight-line fit (Figure 4B and legend; Figure 6E). A
#   shorter latency gives a positive slope m. The change in velocity is 100/(1 - m) - 100 percent
#   (Methods). The fit has a free intercept, the usual linear fit; a fit through the origin is a
#   variant. Whether the index electrode's own point (0, 0) enters is not said; it is drawn in
#   Figures 4B and 6E, so it is included.
#
# Electrode maps read from the rendered figures (filled circles; index electrode first):
#   Fig 1A  F9 F10 F8 G8 E7 D4
#   Fig 3A  D9 C9 C10 D10 E9 E10 F8 F9 F10 G6 G7 G8 G9 H7 H8 J6
#   Fig 4A  B7 C9 D6 D7 D8 E3 E5 E6 E8 F6 F7 G6 G8 G9 H4 H5 H7 H9 J6 J7
#   Fig 6B  top L9 K8 K9 K11 L7 L8 L10 M8 M9
#   Fig 6B  bottom F3 E2 E3 F2 G1 G2 G3 G4 G6 G7 H1 H2 H3 H4 J2 J3 J4 K2 K3 K4
#   Fig 6D  G5 D4 F1 F2 F3 F4 F8 G7 G8 H1 H2 H3 H4 H5 H8 H9 J3 J5
#   Fig 7A  K5 E2 E3 E4 F2 F3 F4 G3 G4 H3 H4 J2 J3 K4 L4
#   Fig 7C  11 DIV D6 B3 B5 C4 C5 C7 C8 D5 E6 E10 G8
#   Fig 7C  17 DIV D6 B3 B5 B6 B7 B8 C4 C5 C7 C8 C9 D2 D4 D5 D7 D8 D9 D10 E4 E5 E6 E7 E9 E10 F6 F8
#           F9 F10 F11 G6 G8
#   Fig 7C  26 DIV D6 B3 B5 C3 C4 C5 C7 C8 C9 D4 D5 D8 D9 D10 E4 E6 E7 F6 F8 F9 F11 G10 G11
#
# Inconsistencies inside the paper: Figure 1F's P is < 0.00001 in the Results and < 0.0005 in the
# legend; 70.4% is not a whole number of 28 groups (19 of 27 is 70.4%); the r2 of Figure 4C is 0.98 in
# the Results and 0.998 in the legend; Figure 7E plots about 12 and 27 electrodes at 11 and 26 DIV
# where the maps of 7C fill 11 and 23.
#
# Tolerances: the stated SD for a mean given with one, otherwise 10%; other choices are explained.
# When the paper does not say which of several consecutive recordings an example comes from, each is
# a reading.
schema_version: 2
paper: doi:10.1152/jn.00659.2017
claims:
- id: propagation-signals-in-every-recording
  statement: Every recording from cultured mouse hippocampal neurons contains several distinct groups
    of electrodes with repeatedly co-occurring spikes (propagation signals).
  source: Results, Propagation signals are widespread, paragraph 1; also Results, Identifying action
    potential propagation, paragraph 1
  quote: Every recording from cultured mouse neurons contained multiple unique examples of propagation
    signals.
  criterion: Spikes by DETECT and signals by FIND (opening comment). Reproduced when every recording
    of mouse neurons has at least two propagation signals, under either reading of FIND;
    not reproduced when any recording has fewer under both. "Multiple" is read as two or more. The
    count per recording is reported.
- id: fig1b-cooccurrence-count
  statement: In the example recording, spikes co-occurred at the six electrodes F9, F10, F8, G8, E7 and
    D4 more than 1,700 times in 180 s.
  source: Results, Identifying action potential propagation, paragraph 1; Figure 1A and 1B
  quote: In this example, during a 180-s-long data record, spikes repeatedly co-occurred at these electrodes
    more than 1,700 times.
  expected:
  - quantity: co-occurrences at the six electrodes in 180 s (reported as more than 1,700)
    value: 1700
    tolerance: 170
    unit: events
  criterion: Spikes by DETECT. The paper does not say how a co-occurrence is counted when an electrode
    misses a spike. Readings, (a) events of GROUP with a spike at all six electrodes; (b) F9 spikes
    with a spike at F10 within 0.7 ms (PAIR). Reproduced when, under one reading and for one
    180-s recording of the example, the count is above 1,700 or within the tolerance of it.
    Counts for longer or shorter records are scaled to 180 s.
- id: fig1c-invariant-order
  statement: In each co-occurrence of the example signal, the order of the spikes across the coactive
    electrodes was the same, from F9 first to D4 last.
  source: Results, Identifying action potential propagation, paragraph 1; Figure 1B and 1C
  quote: During each co-occurrence event, the order of spikes at coactive electrodes was invariant.
  criterion: Spikes by DETECT, events by GROUP on the six electrodes of Figure 1A. For each event the
    electrodes are ordered by spike time and compared with the paper's order F9, F10, F8, G8, E7, D4
    (Figure 1B to 1D). The paper gives no tolerance for detection noise. Readings, (a) the full order
    is the same in every event; (b) F9 is first and D4 last in every event, as the legend of Figure
    1A says ("always"). Reproduced when (a) or (b) holds in all events; partially reproduced when
    the paper's full order is the most frequent one but exceptions occur under both readings. The
    percentage of events that follow the order is reported.
- id: fig1c-first-electrode-waveform
  statement: In the example signal the earliest electrode, F9, has the largest spikes and its averaged
    waveform lacks an initial positive (capacitive) component.
  source: Results, Identifying action potential propagation, paragraph 1; Figure 1C
  quote: Note that spikes at F9 had the highest amplitude in this group of coactive electrodes. This,
    in addition to the absence of an initial upward capacitive component of the spike waveform at F9,
    is consistent with these eAPs originating at or near the axon initial segment
  criterion: AVERAGE over 200 co-occurrences indexed to F9 (Figure 1C). Amplitude is the size of the
    negative peak. The paper gives no threshold for "absence", so the comparison it draws is used, the
    positive peak before the negative peak relative to the size of the negative peak. Reproduced when F9 has the
    largest negative peak of the six and its relative initial positive peak is the smallest of the
    six; partially reproduced when only one of these holds.
- id: fig1c-f9-f10-offset
  statement: The negative peaks at the neighbouring electrodes F9 and F10 are consistently offset by about
    0.3 ms.
  source: Results, Identifying action potential propagation, paragraph 2; Figure 1C
  quote: The negative peaks of the eAPs at F9 and F10 are consistently offset by roughly 0.3 ms, and the
    waveforms are quite distinct from each other.
  expected:
  - quantity: latency of the F10 negative peak after the F9 negative peak
    value: 0.3
    tolerance: 0.05
    unit: ms
  criterion: Mean over co-occurrences of the F10 spike time minus the F9 spike time (DETECT, PAIR), or
    the latency between the averaged peaks (AVERAGE); reproduced when either is within tolerance. The
    tolerance is one sample at 20 kHz, since the paper says "roughly" and 10% is finer than the
    sampling.
- id: fig1d-latency-range
  statement: Latencies from F9 to each other coactive electrode are about a millisecond or less and grow
    along the sequence; the longest, F9 to D4, is about 1 ms.
  source: Results, Identifying action potential propagation, paragraph 3; Figure 1D
  quote: The latencies between F9 and each coactive electrode were all in the millisecond-to-submillisecond
    time domain and highlight the repeated sequence of eAP timing.
  expected:
  - quantity: latency from F9 to D4
    value: 1.0
    tolerance: 0.1
    unit: ms
  criterion: Spikes by DETECT, events by GROUP on the six electrodes; per electrode the mean and median
    of its spike time minus that of F9. Reproduced when the F9 to D4 latency is the longest and within
    tolerance and the latencies rise in the order F10, F8, G8, E7, D4. Partially reproduced
    when the order holds and the value does not. The latency in the average (AVERAGE) is a second
    reading of the value.
- id: fig1d-latency-cv
  statement: The latencies from F9 vary little from event to event, with coefficients of variation from
    0.047 to 0.080.
  source: Results, Identifying action potential propagation, paragraph 3; Figure 1D
  quote: the low variability of these latency distributions was mirrored by coefficients of variation
    (CV) ranging from 0.047 to 0.080
  expected:
  - quantity: smallest coefficient of variation over the five latencies
    value: 0.047
    tolerance: 0.0047
  - quantity: largest coefficient of variation over the five latencies
    value: 0.08
    tolerance: 0.008
  criterion: Per electrode (F10, F8, G8, E7, D4), SD over mean of the latency from F9 over the events of
    GROUP. A reported range, so the claim holds when all five lie inside it widened by 10% of
    each bound (0.0423 to 0.088); partially reproduced when at least three do. Second reading of the
    events, F9 spikes with an F10 spike within 0.7 ms (PAIR) and the first spike of the other
    electrode in the 2.5 ms after F9 (half the averaging window).
- id: fig1d-next-occurrence-longer
  statement: The intervals from a spike at each other electrode to the next spike at F9 are at least ten
    times longer than the latencies from F9 to that electrode.
  source: Results, Identifying action potential propagation, paragraph 3; Figure 1D
  quote: the comparatively broad latency distributions between eAPs at other electrodes and the next occurrence
    at F9 are at least an order of magnitude longer than the other latencies
  criterion: Events by GROUP on the six electrodes. For each other electrode, the time from its spike
    to the next F9 spike, against the latency from F9 to that electrode in the same events. The paper
    does not name the summary compared. Readings, (a) the medians; (b) the ranges, the shortest
    interval to the next F9 spike against the median latency. Reproduced when the ratio is at
    least 10 for all five electrodes under one reading.
- id: consecutive-electrode-interval
  statement: Across 62 groups of coactive electrodes, the mean interval between consecutive spikes of
    a sequence was 0.18 ms (SD 0.15, n = 139 intervals).
  source: Results, Identifying action potential propagation, paragraph 3
  quote: In 62 unique groups of coactive electrodes, the mean interelectrode interval between consecutive
    spikes was 0.18 ... 0.15 ms (n ... 139).
  expected:
  - quantity: mean interval between consecutive electrodes of a sequence
    value: 0.18
    tolerance: 0.15
    unit: ms
  criterion: Signals by FIND, each electrode's mean latency from the index electrode, and the differences
    between electrodes consecutive in time, pooled over signals. Tolerance is the stated SD. As that
    is wide, reproduced also requires the mean to be below the 3 to 5 ms the paper gives for synaptic
    coupling, which the tolerance ensures. How the 62 groups were chosen is not stated; all signals
    found are used.
- id: fig1-example-velocity
  statement: In the example signal the action potential travelled from F9 to D4, 539 um apart in a straight
    line, at about 0.5 m/s.
  source: Results, Identifying action potential propagation, paragraph 4
  quote: For the coactive electrodes in this example (Fig. 1), the signal at F9 propagated to D4 (539
    ... m distant) at ~0.5 m/s
  expected:
  - quantity: straight-line velocity from F9 to D4
    value: 0.5
    tolerance: 0.05
    unit: m/s
  depends_on:
  - fig1d-latency-range
  criterion: 539 um (two columns and five rows at 100 um) divided by the F9 to D4 latency of
    fig1d-latency-range.
- id: fig1e-first-electrode-largest
  statement: In groups of five coactive electrodes, the first electrode of the sequence had the largest
    spikes 70.4% of the time (28 groups).
  source: Results, Identifying action potential propagation, paragraph 5; Figure 1E
  quote: The eAPs at the first electrode in each sequence had the highest amplitude 70.4% of the time
  expected:
  - quantity: groups in which the first electrode has the largest mean spike
    value: 70.4
    tolerance: 7.04
    unit: percent
  criterion: Signals by FIND with exactly five electrodes; order from the mean spike times, amplitude
    from the average spike of each electrode (Results, same paragraph, "largest average spikes within
    that group"). Reproduced within tolerance; partially reproduced when the first
    electrode is the most frequent largest one but the percentage is outside it.
- id: fig1f-first-electrode-peak-scaled
  statement: Averaged over groups, the first spike of the sequence had the highest peak-scaled amplitude,
    0.91 (SD 0.14), higher than at the later positions.
  source: Results, Identifying action potential propagation, paragraph 5; Figure 1F
  quote: showed the first spike in these sequences, on average, had the highest peak-scaled amplitude
    (0.91 ... 0.14; P ... 0.00001, ANOVA and post hoc Bonferroni correction)
  statistics:
  - about: first position against the later positions, as given in the Results (the legend of Figure 1F
      gives P < 0.0005)
    test: ANOVA with post hoc Bonferroni correction
    p: 0.00001
    p_relation: "<"
    corrected: Bonferroni
    n: 28 groups of five coactive electrodes
  expected:
  - quantity: mean peak-scaled amplitude at the first electrode
    value: 0.91
    tolerance: 0.14
  depends_on:
  - fig1e-first-electrode-largest
  criterion: The five-electrode groups of fig1e-first-electrode-largest; each group's mean amplitudes
    divided by its largest one, averaged by position. A one-way ANOVA over the five positions, then
    the first against each later position with Bonferroni correction (Figure 1F). Reproduced when the
    first mean is the highest and within tolerance, and every comparison has corrected p < 0.0005, the
    weaker of the paper's two bounds. Partially reproduced when the first mean is the highest and the
    tests do not all pass. Whether the ANOVA treated positions as repeated measures is not stated; the
    ordinary one-way ANOVA is the reading of "ANOVA", the repeated one a variant.
- id: fig1f-shallow-amplitude-decline
  statement: Spike amplitude fell by only about 40% at the electrodes distal from the initiating one.
  source: Results, Identifying action potential propagation, paragraph 5; Figure 1F
  quote: The eAP amplitude decreased by only ~40% at sites distal from the initiating electrode (Fig.
    1F)
  expected:
  - quantity: fall in mean peak-scaled amplitude from the first electrode to distal electrodes
    value: 40
    tolerance: 4
    unit: percent
  depends_on:
  - fig1f-first-electrode-peak-scaled
  criterion: From the means by position of fig1f-first-electrode-peak-scaled. "Distal" can be read as
    (a) the fifth electrode; (b) the mean of positions two to five; (c) the mean of positions four
    and five. The fall can be relative to the first mean or in peak-scaled units. Reproduced when any
    of these is within tolerance.
- id: fig2a-signals-per-recording
  statement: There were on average 7.5 (SD 3.4) propagation signals per culture in 75 randomly chosen
    recordings.
  source: Results, Propagation signals are widespread, paragraph 1; Figure 2A
  quote: there were, on average, 7.5 ... 3.4 propagation signals per culture (n ... 75 recordings; Fig.
    2A)
  expected:
  - quantity: mean number of propagation signals per recording
    value: 7.5
    tolerance: 3.4
    unit: signals
  criterion: Signals by FIND, one recording per culture and condition (the paper's 75 are "unique
    recordings"). Reproduced when the mean over recordings is within the stated SD under either reading of
    FIND.
- id: fig2b-electrodes-per-signal
  statement: Propagation signals had on average 4.1 (SD 2.4) constituent electrodes with detected spikes
    (544 signals).
  source: Results, Propagation signals are widespread, paragraph 1; Figure 2B and legend
  quote: For 544 propagation signals, the average number of electrodes per propagation signal was 4.1
    ... 2.4.
  expected:
  - quantity: mean number of electrodes per propagation signal
    value: 4.1
    tolerance: 2.4
    unit: electrodes
  depends_on:
  - fig2a-signals-per-recording
  criterion: The signals of fig2a-signals-per-recording, counting the electrodes with detected
    (superthreshold) spikes. Reproduced when the mean is within the stated SD under either reading of FIND.
- id: electrodes-affected-share
  statement: Redundant spikes from propagation signals affected roughly 25% of the electrodes, assuming
    signals do not share electrodes.
  source: Results, Propagation signals are widespread, paragraph 1
  quote: spike redundancy due to propagation signals affected roughly 25% of the MEA electrodes in these
    recordings (assuming no overlap between electrodes of each propagation signal)
  expected:
  - quantity: share of the 120 electrodes that belong to a propagation signal
    value: 25
    tolerance: 2.5
    unit: percent
  depends_on:
  - fig2a-signals-per-recording
  - fig2b-electrodes-per-signal
  criterion: Mean signals per recording times mean electrodes per signal, over 120 electrodes, the
    arithmetic the sentence implies (7.5 times 4.1 is 31, or 26%). The share of distinct electrodes in
    any signal is a variant.
- id: fig2c-share-per-electrode
  statement: In one recording, propagation signals made up between 18.9% (H1) and 87.0% (J1) of the spikes
    on six sample electrodes.
  source: Results, Propagation signals are widespread, paragraph 1; Figure 2C
  quote: In this recording, propagation signals constituted anywhere from 18.9% (H1) to 87.0% (J1) of
    the total number of spikes from these electrodes.
  expected:
  - quantity: share of spikes on H1 that belong to propagation signals
    value: 18.9
    tolerance: 1.89
    unit: percent
  - quantity: share of spikes on J1 that belong to propagation signals
    value: 87.0
    tolerance: 8.7
    unit: percent
  criterion: The recording of Figure 2C, which the paper does not identify (electrodes H1, D6, D3, A6,
    J1 and F9). Signals by FIND; per electrode, the spikes that co-occur in a signal over all its
    spikes. A test needs the recording to be identified; another recording cannot stand in for it.
- id: spike-count-reduction
  statement: Removing propagation signal spikes from all but one electrode of each signal lowered the total
    number of detected spikes by 41.2% (SD 19.2, 25 recordings).
  source: Results, Propagation signals are widespread, paragraph 1
  quote: We removed propagation signal eAPs from all but one constituent electrode and decreased the total
    number of spikes detected in these records by 41.2 ... 19.2% (n ... 25 recordings).
  expected:
  - quantity: mean fall in the number of spikes per recording
    value: 41.2
    tolerance: 19.2
    unit: percent
  depends_on:
  - fig2a-signals-per-recording
  criterion: Signals by FIND. In each signal the co-occurring spikes are kept on one electrode and removed
    from the others. Which electrode is kept is not in the paper; the code (choose_keep_electrode)
    keeps, among those with mean amplitude above 70% of the largest, the first in alphabetical order,
    and removes the spikes of the co-firing events on the other. Reproduced when the mean percentage
    removed over recordings is within the stated SD. The code's own pairwise tagging, run as it
    is, is a variant.
- id: doubled-spacing
  statement: After every other electrode was dropped, doubling the spacing, propagation signals were still
    detected in 12 of 39 four-electrode cases.
  source: Results, Propagation signals are widespread, paragraph 1
  quote: Even after doubling the interelectrode distance, we still detected propagation signals in 12
    of 39 cases, illustrating that larger interelectrode spacing did not eliminate eAP redundancy
  expected:
  - quantity: share of four-electrode signals still detected at twice the spacing (12 of 39)
    value: 30.8
    tolerance: 3.08
    unit: percent
  depends_on:
  - fig2b-electrodes-per-signal
  criterion: Signals by FIND with four electrodes. A signal is still detected when at least two of its
    electrodes remain. The paper does not say which electrodes are dropped. Readings, (a) keep every
    other column and every other row (200 um pitch), averaged over the four possible offsets; (b) the
    same with one offset, any of the four. Reproduced when the percentage is within tolerance under
    one reading; partially reproduced when some but not most signals remain and it is outside.
- id: ipsc-neurons
  statement: Propagation signals were also present in recordings from human iPSC-derived neurons.
  source: Results, Propagation signals are widespread, paragraph 1 (data not shown)
  quote: Propagation signals were also present in recordings from human iPSC-derived neurons (data not
    shown).
  criterion: Signals by FIND in recordings of human iPSC-derived neurons (Methods, Human induced pluripotent
    stem cell-derived neurons). Reproduced when at least one propagation signal is found.
- id: fig2d-firing-frequency
  statement: Neurons isolated as propagation signals fired at 5.03 Hz on average (SD 5.02, 192 signals from
    39 cultures).
  source: Figure 2D and legend; Results, Propagation signals are widespread, paragraph 2
  quote: the distribution of neuronal firing frequency (mean ... 5.03 ... 5.02 Hz, n ... 192 propagation
    signals)
  expected:
  - quantity: mean firing frequency of propagation signal neurons
    value: 5.03
    tolerance: 5.02
    unit: Hz
  depends_on:
  - fig2a-signals-per-recording
  criterion: Signals by FIND; a neuron's frequency is its number of co-occurrences over the length of the
    recording. The paper does not say on which electrodes a co-occurrence is counted. Readings,
    (a) the electrode pair with most co-occurrences (PAIR); (b) all electrodes of the signal (GROUP).
    Only control recordings enter, since TTX changes firing. Reproduced when the mean is within the
    stated SD, a wide bound, so the distribution is reported as well.
- id: fig2e-sorting-efficiency
  statement: For 140 of 200 propagation signals (70%), the OPTICS spike sorting routine kept at least 90%
    of the co-occurring spikes found in unsorted data.
  source: Results, Propagation signals are widespread, paragraph 3; Figure 2E
  quote: In the majority of cases (140/200), our spike sorting routine efficiently sorted at least 90%
    of the spikes that we detected from unsorted propagation signals
  expected:
  - quantity: share of propagation signals with sorted to unsorted ratio of at least 0.9
    value: 70
    tolerance: 7
    unit: percent
  depends_on:
  - fig2a-signals-per-recording
  criterion: The measure is the number of co-occurrences between two electrodes in sorted over unsorted
    spike trains (legend of Figure 2E). Sorting as in the code (sort_spikes), on 3-ms filtered
    waveforms, two principal components, OPTICS with the code's parameters and its automatic
    cut. Which sorted units of the two electrodes are counted is not stated. Reading, the pair of units
    with most co-occurrences, one per electrode; variant, one electrode sorted and the other unsorted.
    Reproduced within tolerance; partially reproduced when more than half of the signals reach 0.9.
- id: fig3a-cooccurrence-count
  statement: In the example of Figure 3A, D9 and F9 had more than 1,900 co-occurring spikes in 180 s.
  source: Results, Action potential propagation in single neurons at multiple sites, paragraph 1; Figure
    3A
  quote: This electrode pair had more than 1,900 co-occurring spikes in 180 s of recording.
  expected:
  - quantity: co-occurrences of D9 and F9 in 180 s (reported as more than 1,900)
    value: 1900
    tolerance: 190
    unit: events
  criterion: DETECT, then PAIR with D9 as the reference and F9 as the test electrode. Reproduced when the
    count in one recording of the example, scaled to 180 s, is above 1,900 or within tolerance of it.
- id: fig3a-averaging-reveals-electrodes
  statement: Before averaging, only D9 and F9 had spikes above threshold in the example; averaging 800 events
    revealed spikes at 14 more electrodes.
  source: Results, Action potential propagation in single neurons at multiple sites, paragraph 1; Figure
    3A
  quote: Before signal averaging, D9 and F9 were the only electrodes with superthreshold eAPs (Fig. 3A);
    averaging revealed eAPs at 14 additional electrodes
  expected:
  - quantity: electrodes with spikes only after averaging
    value: 14
    tolerance: 1.4
    unit: electrodes
  depends_on:
  - fig3a-cooccurrence-count
  criterion: AVERAGE over 800 co-occurrences of D9 and F9, 5-ms window centred on the D9 spike.
    Superthreshold electrodes are those whose averaged negative peak passes the electrode's own
    detection threshold, as the figure's grey band and the code's viewer have it. The others are
    counted by CONSTITUENTS (b), since the paper's own rule is open; the overlap with the 14 electrodes
    filled in the map is reported. Reproduced when D9 and F9 alone are superthreshold and the count of
    others is within tolerance; partially reproduced when averaging adds electrodes but the count
    is outside, or another electrode is superthreshold.
- id: averaging-expands-signals
  statement: Over 47 propagation signals, averaging raised the number of electrodes with spikes from 3.4
    (SD 1.6) to 18.4 (SD 9.2), about 15% of the array.
  source: Results, Action potential propagation in single neurons at multiple sites, paragraph 1
  quote: the average number of electrodes with superthreshold spikes was 3.4 ... 1.6 per propagation signal.
    Signal averaging each of these propagation signals increased the number of electrodes with eAPs to
    18.4 ... 9.2, roughly 15% of the total number of MEA electrodes.
  expected:
  - quantity: mean number of superthreshold electrodes per signal
    value: 3.4
    tolerance: 1.6
    unit: electrodes
  - quantity: mean number of electrodes per signal after averaging
    value: 18.4
    tolerance: 9.2
    unit: electrodes
  criterion: Signals by FIND, each averaged by AVERAGE over the pair with most co-occurrences.
    Superthreshold electrodes as in fig3a-averaging-reveals-electrodes; all electrodes by
    CONSTITUENTS (b). Reproduced when both means are within the stated SDs and the second is
    larger in a majority of signals; partially reproduced when averaging adds electrodes but one mean
    is outside. How the 47 signals were chosen is not stated; all signals found are used.
- id: fig3c-latency-grows-with-distance
  statement: Within propagation signals, the latency from the initial electrode tends to increase with the
    straight-line distance from it.
  source: Results, Action potential propagation in single neurons at multiple sites, paragraph 2; Figure
    3C
  quote: The plot of latency from the initial eAP to all other propagation signal eAPs (Fig. 3C) shows
    that, as expected, latency tends to increase as a function of distance.
  criterion: Signals recorded at 30 C, latencies by AVERAGE, electrodes by CONSTITUENTS, distances from
    the grid at 100 um pitch. Each signal is fitted with a line of latency against distance (Results,
    same paragraph). The paper gives no test for "tends to", so the sign of its own fits is
    used. Reproduced when the slope is positive in more than half of the signals and in the pooled
    data. The fraction of positive slopes and the correlation are reported.
- id: fig3c-mean-velocity
  statement: The mean propagation velocity, from the inverse slope of latency against distance, was 0.59
    m/s (SD 0.28) in 50 signals at 30 C.
  source: Results, Action potential propagation in single neurons at multiple sites, paragraph 2; Figure
    3C
  quote: the inverse of the slope of the fits of each of these propagation signals gives a mean propagation
    velocity of 0.59 ... 0.28 m/s for these neurons
  expected:
  - quantity: mean propagation velocity over signals
    value: 0.59
    tolerance: 0.28
    unit: m/s
  depends_on:
  - fig3c-latency-grows-with-distance
  criterion: The fits of fig3c-latency-grows-with-distance; velocity is the inverse of each slope, averaged
    over signals. The paper does not say how a flat or negative slope was treated. Readings, (a) all
    signals; (b) signals with a positive slope. The fit has a free intercept, as the fitted lines of
    Figure 3C do not pass through the origin, and leaves out the initial electrode, which is not
    plotted there. Reproduced when the mean is within the stated SD under one reading.
- id: fig4b-control-slope-flat
  statement: In the temperature example, two back-to-back recordings at 30 C gave a flat latency-change
    slope (0.004, stated uncertainty 0.004).
  source: Results, Assessing changes in propagation velocity, paragraph 2; Figure 4B
  quote: the slope of the fitted line from the comparison of two back-to-back recordings done at 30°C
    was flat (m ... 0.004 ... 0.004
  expected:
  - quantity: slope of latency change against latency, 30 C against 30 C
    value: 0.004
    tolerance: 0.0147
  criterion: The signal of Figure 4A (index electrode B7, second electrode F6), by PAIR, AVERAGE,
    CONSTITUENTS and SLOPE, with one 30 C recording as control and the other as condition. The
    tolerance is 10% of the 33 C slope (0.147), because 10% of a value near zero has no meaning and a
    flat line is one that is small against the effect. It needs two recordings at 30 C; two
    halves of one recording are a variant and do not settle the claim.
- id: fig4b-temperature-example
  statement: In the example signal, warming from 30 to 33 C gave a slope of 0.147, a 17.2% rise in propagation
    velocity, and warming to 36 C gave 0.246, a 32.6% rise.
  source: Results, Assessing changes in propagation velocity, paragraph 2; Figure 4A and 4B
  quote: raising the temperature from 30°C to 33°C increased the slope to 0.147 ... 0.005, reflecting
    a 17.2% increase in propagation velocity. Increasing the temperature from 30°C to 36°C decreased the
    interelectrode latency further and increased the slope of the fitted data (0.246 ... 0.007), consistent
    with the action potential propagation velocity increase of 32.6% at 36°C compared with 30°C.
  expected:
  - quantity: slope, 33 C against 30 C
    value: 0.147
    tolerance: 0.0147
  - quantity: slope, 36 C against 30 C
    value: 0.246
    tolerance: 0.0246
  - quantity: rise in propagation velocity at 33 C
    value: 17.2
    tolerance: 1.72
    unit: percent
  - quantity: rise in propagation velocity at 36 C
    value: 32.6
    tolerance: 3.26
    unit: percent
  criterion: The signal of Figure 4A (index electrode B7, second electrode F6), by PAIR, AVERAGE,
    CONSTITUENTS and SLOPE. The percentages follow from the slopes by the paper's formula, so the
    slopes and percentages of one reading are judged together. Reproduced when both temperatures match
    under one reading of CONSTITUENTS and of the peak time; partially reproduced when both slopes are
    positive and larger at 36 C but a value is outside. The tolerance is 10%, not the stated
    0.005 and 0.007, which are not explained and are of the size of a fit's error in one
    recording.
- id: fig4b-linear-fits
  statement: In the example, the change in latency was well fitted by a straight line at each temperature
    (r2 above 0.9).
  source: Figure 4B, legend
  quote: In this example, the data were well fitted with straight lines at each temperature
  depends_on:
  - fig4b-temperature-example
  criterion: r2 of the fits of fig4b-temperature-example at 33 C and 36 C. The legend's bound is r2 > 0.9
    (sign read from the PDF). Reproduced when both exceed 0.9 under one reading; partially reproduced
    when one does. The control comparison is left out, since a flat line explains no variance.
- id: fig4c-temperature-resolved
  statement: Over 17 propagation signals from several arrays, steps of 2 C changed propagation velocity
    significantly at each comparison.
  source: Results, Assessing changes in propagation velocity, paragraph 3; Figure 4C
  quote: The temperature-induced changes in latency from 17 propagation signals from several different
    MEAs shows that this method easily resolves the effect of 2 degrees of temperature difference on
    action potential propagation velocity
  statistics:
  - about: each temperature comparison
    p: 0.005
    p_relation: "<"
    n: 17 propagation signals
  criterion: Per signal and temperature, the percent change in velocity by SLOPE against 30 C. The test is
    not named beside the result; the Methods give analysis of variance followed by the Bonferroni
    correction for multiple comparisons. Reproduced when each pair of temperatures 2 C apart (30, 32,
    34, 36, 38 C) differs at corrected p < 0.005 with the warmer one faster. "Each temperature
    comparison" can also be read as each temperature against 30 C; either reading suffices. Steps
    larger than 2 C do not test the claim as stated.
- id: fig4c-five-percent-per-degree
  statement: Propagation velocity rose linearly by about 5% per degree (slope 5.2, stated uncertainty
    0.14).
  source: Results, Assessing changes in propagation velocity, paragraph 3; Figure 4C
  quote: Fitting the mean percent change at each temperature shows that in cultured mouse hippocampal
    neurons, propagation velocity increased 5% for every degree increase in temperature
  expected:
  - quantity: slope of percent change in velocity against temperature
    value: 5.2
    tolerance: 0.52
    unit: percent per degree C
  criterion: A line fitted to the mean percent change over signals at each temperature (Results). Percent
    change by SLOPE against 30 C, for all signals found by FIND at every temperature. Reproduced when
    the slope is within tolerance and the r2 of the line is at least 0.98, the lower of the two
    values the paper prints; partially reproduced when only the slope is. The tolerance is 10%, as the
    paper also says "5%" and "~5%"; 0.14 is taken to be the fit's error.
- id: fig5-axon-morphology
  statement: Axons in low-density cultures branch, meander and span hundreds of micrometers; the process
    marked in Figure 5 was 1,692 um long.
  source: Figure 5 and legend; Results, Cultured mouse hippocampal neuron axons are extensive and contain
    multiple branches, paragraph 1
  quote: Axons from cultured neurons can span hundreds of micrometers and have meandering paths and several
    branches. ... The total length of the process shown between the asterisks was 1,692
  expected:
  - quantity: length of the process between the asterisks
    value: 1692
    tolerance: 169.2
    unit: um
  criterion: Length of the traced Tuj1-stained process in the image of Figure 5, from its scale. It needs
    the image as data; the recordings cannot test it.
- id: fig6c-ttx-amplitude-unchanged
  statement: TTX at 5 and 10 nM did not reduce the mean amplitude of superthreshold or subthreshold spikes
    of propagation signals (in 10 nM, 1.06 and 1.04 of control).
  source: Figure 6C and legend; Results, Propagation signals are from axons, paragraphs 2 and 3
  quote: TTX (10 nM) had no effect on spike amplitude in either superthreshold spike amplitude (1.06 ...
    0.25 compared with control; n ... 29 electrodes) or subthreshold spike amplitude (1.04 ... 0.28 compared
    with control; n ... 67 electrodes).
  expected:
  - quantity: superthreshold amplitude in 10 nM TTX relative to control
    value: 1.06
    tolerance: 0.25
  - quantity: subthreshold amplitude in 10 nM TTX relative to control
    value: 1.04
    tolerance: 0.28
  criterion: A claim of absence. Per electrode of each signal (FIND, AVERAGE, CONSTITUENTS chosen in
    control), the averaged negative peak in 5 and 10 nM TTX over that in control, for electrodes
    above and below the detection threshold in control separately. The paper names no test for this
    panel; the Methods' general one is ANOVA followed by Bonferroni correction. Reproduced when that
    ANOVA over control, 5 and 10 nM finds no effect at p < 0.05 in either class and the means are
    within tolerance; not reproduced when it finds a lower amplitude in TTX. The
    threshold 0.05 is the standard one, as the paper states none. Amplitudes are compared
    in microvolts, since the control ratio is 1 by construction; the ratios are reported.
    A second reading of the paper's data is all signals of the two arrays (8 signals).
- id: ttx-array-isi
  statement: TTX shortened the median interspike interval across all electrodes, from 211.1 and 78.6 ms
    in two control cultures to 21.9 and 19.0 ms in 5 and 10 nM TTX.
  source: Results, Propagation signals are from axons, paragraph 3
  quote: In these two cultures, the median interspike intervals (ISI) across all MEA electrodes were 211.1
    and 78.6 ms before addition of TTX. These numbers decreased to 21.9 and 19.0 ms in 5 and 10 nM TTX,
    respectively.
  expected:
  - quantity: median interspike interval in control, first culture
    value: 211.1
    tolerance: 21.11
    unit: ms
  - quantity: median interspike interval in control, second culture
    value: 78.6
    tolerance: 7.86
    unit: ms
  - quantity: median interspike interval in 5 nM TTX
    value: 21.9
    tolerance: 2.19
    unit: ms
  - quantity: median interspike interval in 10 nM TTX
    value: 19.0
    tolerance: 1.9
    unit: ms
  criterion: Spikes by DETECT. Open points and readings. The median is (a) over the intervals of every electrode
    pooled, or (b) over the electrodes' own medians. The TTX values are (i) the two concentrations with
    the cultures combined, or (ii) one culture in 5 nM and the other in 10 nM. Propagation signal
    spikes are not said to be removed, so all spikes are kept. Reproduced when the values of
    each culture tested match those the reading assigns to it; partially reproduced when the median
    falls in both 5 and 10 nM but values are outside. With one culture, its control has to match either
    211.1 or 78.6 ms.
- id: ttx-burstiness-index
  statement: The burstiness index across all electrodes was higher in 10 nM TTX (0.929 and 0.976) than
    in control (0.456 and 0.602) in two cultures.
  source: Results, Propagation signals are from axons, paragraph 3
  quote: The burstiness index (Kumbhare and Baron 2015), a measure of spike distribution across all electrodes,
    was lower in the control recordings (0.456 and 0.602) than in 10 nM TTX (0.929 and 0.976)
  expected:
  - quantity: burstiness index in control, first culture
    value: 0.456
    tolerance: 0.0456
  - quantity: burstiness index in control, second culture
    value: 0.602
    tolerance: 0.0602
  - quantity: burstiness index in 10 nM TTX, first culture
    value: 0.929
    tolerance: 0.0929
  - quantity: burstiness index in 10 nM TTX, second culture
    value: 0.976
    tolerance: 0.0976
  criterion: The index is defined only by its citation (Kumbhare and Baron 2015, J Neurosci Methods
    239:148-161, doi:10.1016/j.jneumeth.2014.09.015), whose text was not available to this reader, and
    the linked code does not compute it. The formula is to be taken from that paper. How it is
    applied "across all electrodes" is open. Readings, (a) the spikes of all electrodes merged into
    one train; (b) the mean of the electrodes' indices. Reproduced when a culture's control and 10
    nM values match one of the paper's pairs; partially reproduced when the index is higher in 10 nM
    but the values are outside. The order of the values within each parenthesis is taken to be the
    order of the cultures.
- id: ttx-single-neuron-isi
  statement: In single neurons isolated as propagation signals, the average median interspike interval fell
    from 383.0 ms in control to 27.5 ms in 5 nM and 35.6 ms in 10 nM TTX (19 neurons).
  source: Results, Propagation signals are from axons, paragraph 3
  quote: In single neurons isolated as propagation signals, the average median ISI was 383.0 ... 611.2
    ms in control conditions (n ... 19). TTX application decreased the average median ISI to 27.5 ...
    11.5 ms (5 nM; n ... 19 neurons) and 35.6 ... 23.1 ms (10 nM; n ... 19 neurons).
  expected:
  - quantity: average median interspike interval in control
    value: 383.0
    tolerance: 611.2
    unit: ms
  - quantity: average median interspike interval in 5 nM TTX
    value: 27.5
    tolerance: 11.5
    unit: ms
  - quantity: average median interspike interval in 10 nM TTX
    value: 35.6
    tolerance: 23.1
    unit: ms
  criterion: Signals by FIND in control, followed in TTX by the same electrode pair (PAIR); per neuron the
    median interval between successive co-occurrences, averaged over neurons. Tolerances are the
    stated SDs. Because the control one is wider than its mean, reproduced also requires the average
    to be lower in both 5 and 10 nM than in control. Partially reproduced when it is lower in both but
    a TTX value is outside.
- id: ttx-20nm-silences
  statement: In 20 nM TTX the number of spikes was below 1% of control.
  source: Results, Propagation signals are from axons, paragraph 3
  quote: The number of spikes in 20 nM TTX (fewer than 1% of control) was insufficient for comparative
    statistical analysis.
  criterion: Spikes by DETECT on all electrodes, count per unit time in 20 nM TTX over that in control.
    Reproduced when the ratio is below 0.01.
- id: fig6de-ttx-example
  statement: In the example signal with index electrode G5, TTX lengthened the interelectrode latencies in
    a dose-dependent way at 3, 5 and 10 nM.
  source: Results, Propagation signals are from axons, paragraph 4; Figure 6D and 6E
  quote: As expected, TTX increased the latency between constituent propagation signal electrodes in a
    dose-dependent manner in our experiments (Fig. 6D). For example, application of TTX (10 nM) increased
    the latency between the index electrode (G5) and F8, compared with control
  criterion: The signal of Figure 6D (index electrode G5, second electrode H4) in control, 3, 5 and 10 nM
    TTX, by PAIR, AVERAGE, CONSTITUENTS and SLOPE. Reproduced when the slope is negative at every
    concentration and more negative at each higher one, and the G5 to F8 latency is longer in 10 nM
    than in control; partially reproduced when the slope is negative at every concentration but the
    order of doses, or F8, fails. The paper prints no slopes for this signal; Figure 6E shows them.
- id: fig6f-ttx-slows-propagation
  statement: Across signals, TTX slowed propagation by 12.2% in 3 nM, 17.1% in 5 nM and 28.1% in 10 nM (mean
    slopes -0.14, -0.21 and -0.39, against 0.01 without TTX).
  source: Results, Propagation signals are from axons, paragraph 4; Figure 6F
  quote: the mean slopes from fits to the data were 0.01 ... 0.01 in the absence of TTX, ... 0.14 ...
    0.02 in 3 nM (n ... 12), ... 0.21 ... 0.04 in 5 nM (n ... 15), and ... 0.39 ... 0.06 in 10 nM TTX
    (n ... 15). These slopes reflect decreases in action potential propagation velocity of 12.2%, 17.1%,
    and 28.1% in 3, 5, and 10 nM TTX, respectively
  expected:
  - quantity: mean slope without TTX
    value: 0.01
    tolerance: 0.01
  - quantity: mean slope in 3 nM TTX
    value: -0.14
    tolerance: 0.02
  - quantity: mean slope in 5 nM TTX
    value: -0.21
    tolerance: 0.04
  - quantity: mean slope in 10 nM TTX
    value: -0.39
    tolerance: 0.06
  criterion: Signals by FIND in control, each fitted by SLOPE at each concentration against control, the
    slopes averaged over signals; the condition without TTX is a second control recording. Tolerances
    are the stated SDs. The percentages follow from the mean slopes by the paper's formula and are
    reported, not judged again. Reproduced when the three TTX slopes are within tolerance; partially
    reproduced when they are negative and ordered by dose but a value is outside. The paper calls the increase
    in 3 and 5 nM significant without a test or p; the Methods' ANOVA with Bonferroni correction
    is reported.
- id: ttx-temperature-sensitivity-unchanged
  statement: In 6 nM TTX the temperature sensitivity of propagation velocity was unaffected (slope 4.85,
    stated uncertainty 0.11, percent per degree).
  source: Results, Propagation signals are from axons, paragraph 4
  quote: indicates that the temperature sensitivity of action potential propagation was unaffected by
    reducing the sodium channel density by 50%
  expected:
  - quantity: slope of percent change in velocity against temperature in 6 nM TTX
    value: 4.85
    tolerance: 0.485
    unit: percent per degree C
  depends_on:
  - fig4c-five-percent-per-degree
  criterion: The temperature analysis of fig4c-five-percent-per-degree on recordings made in 6 nM TTX from
    30 to 38 C. The paper reports no test of the difference from 5.2, so absence is judged on the
    value. Reproduced when the slope is within tolerance.
- id: detection-falls-with-amplitude
  statement: The probability of detecting a spike at a constituent electrode falls sharply as its amplitude
    approaches the detection threshold, so missed spikes likely reflect detection failures and not failures
    of propagation.
  source: Methods, Spike detection and analysis, paragraph 4
  quote: Plotting the probability of eAP detection at constituent propagation signal electrodes as a function
    of the ratio of eAP amplitude to the spike detection threshold showed that spike detection probability
    decreased sharply with the spike amplitude-to-threshold ratio.
  criterion: For each constituent electrode of each signal, the fraction of the signal's co-occurrences in
    which that electrode has a detected spike, against its averaged amplitude (AVERAGE) over its
    detection threshold. The paper does not say how the co-occurrences are defined without the
    electrode in question; they are taken from PAIR on the two other electrodes with most
    co-occurrences. "Decreased sharply" has no number. Reproduced when the detection probability
    rises with the ratio (Spearman correlation positive at p < 0.05, a standard choice) and the median
    probability is above 0.5 for ratios above 1 and below 0.5 for ratios below 1.
- id: fig7b-stable-electrodes
  statement: Over 25 h, spike amplitudes at most constituent electrodes of the monitored signal stayed stable,
    for example at K5 and F3.
  source: Results, Time-dependent changes in axonal excitability, paragraph 1; Figure 7A and 7B
  quote: During the 25-h recording interval, the eAP amplitudes at the majority of constituent electrodes
    from this signal remained stable (eAPs at K5 and F3, for example).
  criterion: The signal of Figure 7A (index electrode K5, second electrode H3) by PAIR and AVERAGE at each
    time point; amplitude is the averaged negative peak at each electrode filled in the map. "Stable"
    has no number in the paper. The reading it allows is by its own examples. An electrode is stable when
    its relative change from the first to the last recording is no larger than the larger of those of
    K5 and F3. Reproduced when more than half of the electrodes are stable by that rule and K5 and F3
    each change less than H4 and E2 do in relative terms. The changes of all electrodes are
    reported.
- id: fig7b-emergence-and-elimination
  statement: In the same arbor over the same 25 h, a negative spike component emerged at H4, where there
    had been only a positive one, while the spike at E2 progressively shrank.
  source: Results, Time-dependent changes in axonal excitability, paragraph 1; Figure 7B
  quote: within the same axonal arbor during the same monitoring period, we simultaneously recorded the
    de novo emergence of an eAP waveform at one electrode (H4) and the progressive amplitude decrease
    of eAPs at another electrode (E2) over the same time period.
  depends_on:
  - fig7b-stable-electrodes
  criterion: Averages of fig7b-stable-electrodes. At H4, the voltage at the time of the negative peak
    of the last recording, relative to the K5 peak, followed through the recordings (the plotted
    amplitude goes from positive to negative, Figure 7B right); at E2, the averaged negative peak. Reproduced
    when the H4 value goes from zero or above at hour 0 to negative at hour 25 and the E2 amplitude
    is smaller at each later time; partially reproduced when only one electrode does so. The size of
    the H4 peak in its own window is a second reading of its amplitude.
- id: fig7b-components-differ
  statement: At H4 the initial positive component stayed otherwise unchanged while the negative one developed,
    whereas at E2 the positive and negative components shrank comparably.
  source: Results, Time-dependent changes in axonal excitability, paragraph 1; Figure 7B
  quote: the resistive (negative) component of the eAP waveforms at H4 developed from the preexisting
    initial capacitive (positive) component, which remained otherwise unchanged ... In the case of eAP
    elimination at the E2 electrode, the time-dependent amplitude decrease in capacitive and resistive
    eAP components were comparable.
  depends_on:
  - fig7b-emergence-and-elimination
  criterion: From the averages of fig7b-stable-electrodes, the positive peak before the negative peak and
    the negative peak, first against last recording. The paper gives no measure of "unchanged" or "comparable". The reading
    is by contrast. Reproduced when both components at E2 shrink and their fractional losses differ
    by less than 0.25, and the initial positive peak at H4 changes by a smaller fraction than either component
    at E2. The bound 0.25 is this reader's assumption; the values are reported so that another can be
    applied.
- id: fig7e-expansion-contraction
  statement: Over 15 days, the set of electrodes with spikes from one axonal arbor expanded and then contracted,
    in different parts of the arbor.
  source: Results, Time-dependent changes in axonal excitability, paragraph 2; Figure 7C and 7E
  quote: The electrode maps of this propagation signal at different days in vitro illustrate expansion
    and contraction of excitability of different portions of a single axonal arbor over time in culture.
  criterion: The signal of Figure 7C (index electrode D6, second electrode D5) by PAIR and AVERAGE at each
    day from 11 to 26 DIV, counting electrodes by CONSTITUENTS (b), since maps are printed for 11, 17
    and 26 DIV only. Reproduced when the count at 17 to 21 DIV exceeds that at 11 DIV and falls again
    by 26 DIV, with at least one electrode gained and one lost along the way. Figure 7E
    plots about 12, 22, 27, 31, 37, 38 and 27 electrodes at 11, 13, 15, 17, 20, 21 and 26 DIV; these
    readings from a plot are for comparison only. The number averaged is held equal across days, as the
    count depends on it.
- id: fig7f-signal-lifetimes
  statement: Of 68 propagation signals found on 4 arrays over 15 days, 18 were detected throughout and 17
    on a single day only.
  source: Results, Time-dependent changes in axonal excitability, paragraph 2; Figure 7F
  quote: with many signals being detected throughout the 15-day time window (18 signals), and almost as
    many being detected only on a single day (17 signals)
  expected:
  - quantity: share of signals detected throughout the 15 days (18 of 68)
    value: 26.5
    tolerance: 2.65
    unit: percent
  - quantity: share of signals detected on one day only (17 of 68)
    value: 25.0
    tolerance: 2.5
    unit: percent
  criterion: Signals by FIND on each day; signals on different days are the same when they share the sequence
    of electrodes, which the paper calls the signal's fingerprint. How much of a sequence has to
    recur is open. Readings, (a) the same index electrode and at least one other electrode in the same
    order; (b) the same two electrodes with most co-occurrences. Reproduced when both shares are
    within tolerance under one reading; partially reproduced when the lifetimes have their two largest
    counts at one day and at the full period but a share is outside.
- id: lost-signals-do-not-return
  statement: Once a propagation signal was no longer detected, it never reappeared at a later time.
  source: Results, Time-dependent changes in axonal excitability, paragraph 2
  quote: once a propagation signal was no longer detected, we never saw instances where the same signal
    reappeared at a later time
  depends_on:
  - fig7f-signal-lifetimes
  criterion: The signals of fig7f-signal-lifetimes, matched across days in the same two ways. A claim of
    absence without a test. Reproduced when no signal is detected, then missing on a recorded day, then
    detected again; not reproduced when any is, under both readings. The number is given either way.
- id: fig7c-d6-always-first
  statement: In the signal followed for 15 days, spikes at D6 came before those at all other electrodes on
    every recording day.
  source: Results, Time-dependent changes in axonal excitability, paragraph 3; Figure 7C
  quote: For this propagation signal, eAPs at D6 preceded eAPs at all other electrodes throughout the
    15-day recording period
  criterion: Averages of fig7e-expansion-contraction. Reproduced when on every day D6 has the earliest negative peak
    among the constituent electrodes, under one reading of CONSTITUENTS (the maps
    exist for 11, 17 and 26 DIV only).
  depends_on:
  - fig7e-expansion-contraction
- id: fig7d-d6-amplitude-increase
  statement: Spike amplitude at D6 increased over the recording period, with a waveform that lacks an initial
    positive peak.
  source: Results, Time-dependent changes in axonal excitability, paragraph 3; Figure 7D and 7G
  quote: The timedependent increase in spike amplitude at D6 (Fig. 7D), coupled with an eAP waveform lacking
    an initial upward capacitive peak (Fig. 7G), are consistent with large increases in transmembrane
    current at or near the AIS.
  criterion: Averages of fig7e-expansion-contraction, negative peak at D6 on each day. Figure 7D shows a rise to a maximum at
    15 DIV and then a partial fall, so "increase" is read as (a) larger at 26 than at 11 DIV, or (b)
    larger on every later day than at 11 DIV. Reproduced when (a) or (b) holds and, on each day, any positive peak
    before the negative one is smaller relative to it at D6 than at G8 or at the median of the
    other constituents (the paper gives no threshold for "lacking"). Partially reproduced when only
    the amplitude part holds.
  depends_on:
  - fig7e-expansion-contraction
- id: fig7g-d6-spike-narrows
  statement: The interval from the negative peak to the following positive peak of the D6 spike shortened
    gradually between 11 and 26 DIV.
  source: Results, Time-dependent changes in axonal excitability, paragraph 3; Figure 7G, top
  quote: The peak-to-peak interval of the spike waveform at D6 gradually shortened (Fig. 7G, top).
  criterion: Averages of fig7e-expansion-contraction at D6, time from the negative peak to the largest positive
    peak after it (arrowhead and arrows of Figure 7G). Reproduced when the interval at 11 DIV exceeds
    that at 17 DIV and that at 17 DIV exceeds that at 26 DIV, the three days shown; partially reproduced
    when only 11 DIV exceeds 26 DIV. All days are reported.
  depends_on:
  - fig7e-expansion-contraction
- id: fig7h-latency-falls-then-rises
  statement: Latencies from D6 to C8, D5 and G8 decreased between 11 and 17 DIV and increased afterwards.
  source: Results, Time-dependent changes in axonal excitability, paragraph 3; Figure 7G, bottom, and 7H
  quote: the latency between spikes at D6 and eAPs at a subset of electrodes (C8, D5, and G8) initially
    showed a decrease in the interelectrode latency between day 11 and day 17, followed thereafter by
    an increase in the latency
  criterion: Averages of fig7e-expansion-contraction, latency from D6 (AVERAGE). Reproduced when for each of
    C8, D5 and G8 the latency at 17 DIV is below that at 11 DIV and the latency at 26 DIV is above
    that at 17 DIV; partially reproduced when two of the three do so. "Thereafter" can also be read as
    the highest latency after 17 DIV, since C8 and D5 level off in Figure 7H; either reading suffices.
    The legend adds that G8 ends above its first value, which is reported.
  depends_on:
  - fig7e-expansion-contraction
- id: fig7h-f11-stable
  statement: The latency from D6 to F11 stayed relatively stable over the same period, unlike those to C8,
    D5 and G8.
  source: Results, Time-dependent changes in axonal excitability, paragraph 3; Figure 7H
  quote: In contrast, the latency between spikes at D6 and F11 remained relatively stable over this time
    period (Fig. 7H).
  depends_on:
  - fig7h-latency-falls-then-rises
  criterion: Latencies of fig7h-latency-falls-then-rises, with F11. No test or bound is given, so the
    comparison the sentence draws is used. Reproduced when the relative range of the F11 latency over
    the recorded days (largest minus smallest, over the mean) is smaller than that of each of C8, D5
    and G8; partially reproduced when it is smaller than two of them. Days on which F11 has no
    spike in the average are left out and named. "Over this time period" can be the whole 11 to 26 DIV
    or the days after 17 DIV; either reading suffices.
E
python tools/claims_check.py claims/tovar-2018.yaml paper/10.1152-jn.00659.2017.txt
grep -n -i 'rather\|—' claims/tovar-2018.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/tovar-2018.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(ids),len(set(ids)),[ (x['id'],d) for x in c for d in x.get('depends_on',[]) if d not in ids])
for k in('quote','statistics','expected','criterion','inferred'):print(k,sum(k in x for x in c))
print([x['id'] for x in c if 'criterion' not in x])
E
git status --short | head; awk 'length>112' claims/tovar-2018.yaml | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent**

One quote runs over a page break. I'll also remove two numeric bounds that were mine and not the paper's, and one muddled sentence.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import re
p='claims/tovar-2018.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("quote: During the 25-h recording interval,","quote: the 25-h recording interval,")
r('''The reading
    is by contrast. Reproduced when both components at E2 shrink and their fractional losses differ
    by less than 0.25, and the initial positive peak at H4 changes by a smaller fraction than either component
    at E2. The bound 0.25 is this reader's assumption; the values are reported so that another can be
    applied.''','''The reading
    is by the contrast it draws between the two electrodes. Reproduced when both components at E2
    shrink, their fractional changes differ by less than those of the two components at H4 do,
    and the initial positive peak at H4 changes by a smaller fraction than either component at E2;
    partially reproduced when only the E2 or only the H4 part holds. The fractional changes are
    reported.''')
r('''Reproduced when the detection probability
    rises with the ratio (Spearman correlation positive at p < 0.05, a standard choice) and the median
    probability is above 0.5 for ratios above 1 and below 0.5 for ratios below 1.''','''Reproduced when the detection probability
    rises with the ratio over electrodes (Spearman correlation positive at p < 0.05, a standard choice,
    as the paper names no test). The median probability for ratios below and above 1 is reported, to
    show how sharp the fall is.''')
r('''    in microvolts, since the control ratio is 1 by construction; the ratios are reported.
    A second reading of the paper's data is all signals of the two arrays (8 signals).
''','''    in microvolts, since the control ratio is 1 by construction; the ratios are reported.
''')
open(p,'w').write(s)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/tovar-2018.yaml paper/10.1152-jn.00659.2017.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/tovar-2018.yaml` with 53 claims. The checker finds every quote and reports 0 problems. Nothing is committed.

**Text read**
- I read the whole version of record. The paper cites no supplement.
- The text garbles signs such as ± and <, so I read those, the figures and the electrode maps from rendered PDF pages.
- I read the linked code, `dbridges/mea-tools`, at commit 0479583. It covers spike detection, sorting, tagging of co-firing electrode pairs and averaging. It has no figure scripts, latency fits, burstiness index or tests.
- I did not open the dataset's files, only its archive description.

**Counts**

| Claims with | Number |
|---|---|
| Quotes | 53 |
| Criteria | 53 |
| Expected values | 32 |
| Statistics | 2 (Figures 1F and 4C, the only p-values the paper prints for a finding) |

**Details the paper leaves open, with the readings named**
- **Finding propagation signals:** this was done by eye. The code's pair tagger is used, with pairs joined either as connected sets or around an index electrode.
- **Which electrodes carry a spike after averaging:** either the electrodes filled in the figure's map, or the paper's six-times-noise rule applied to the average. The noise scaling in the second is my addition and is marked so.
- **Co-occurrence window:** not in the paper. The code's 0.7 ms is used, either for one pair or chained along the sequence.
- **Peak time in an average:** a fitted parabola or the lowest sample.
- **Doubled electrode spacing:** which electrodes were dropped, averaged over offsets or any single offset.
- **Array-wide interspike intervals in TTX:** pooled or per-electrode medians, and whether "respectively" refers to concentrations or cultures.
- **Mean velocity:** with or without signals whose slope is flat or negative.
- **Matching signals across days:** same index electrode plus one other in order, or same strongest pair.
- **"Stable", "comparable" and "lacking":** no thresholds are given, so these are judged by the comparisons the paper itself draws.
- **TTX amplitude (Figure 6C):** no test is named, so the Methods' general ANOVA with Bonferroni is used. The 0.05 level is a standard choice.

**Missing from the paper**
- **Burstiness index:** defined only by citing Kumbhare and Baron 2015, which I could not obtain. The author will need its formula.
- **Figure 2C:** the recording is not identified.
- **Subsets of signals:** how the groups of 62, 47 and 50 were chosen is not stated.

**Inconsistencies in the paper**, all noted in the file's opening comment:
- Figure 1F's p-value and Figure 4C's r² differ between text and legend.
- 70.4% is not a whole number of 28 groups.
- Figure 7E's electrode counts differ from the 7C maps at 11 and 26 days.

By the archive's description, the deposit holds the example recordings. The population claims (for example 75 recordings, or 17 temperature signals) rest on more data than that.

## End of run

36 turns, 7 minutes, $2.67 at API prices, result: success.
