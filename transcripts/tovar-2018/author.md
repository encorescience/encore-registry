# tovar-2018 · author · run 51107180564

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims attempts | head -80; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/tovar-2018.yaml; cat paper/hc-15.data-description.txt; cat docs/archives/crcns.md
```

```
<persisted-output>
Output too large (50.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b27b9ef0-8d09-486c-aadc-b4635cd4df54/tool-results/bqd0eglpq.txt

Preview (first 2KB):
Tue Dec 22 16:28:42 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 96 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
wc docs/protocol.md claims/tovar-2018.yaml paper/*; head -c 28000 docs/protocol.md
```

**Agent calls Bash**

```bash
tail -c +28001 docs/protocol.md
```

```
s, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
   by subject, session and condition, and the ranges and units of every
   variable used. State each check of the metadata against the data.
3. **One section per tested claim.** Quote the claim. The cells that show the
   result carry the tag `claim:<id>`.
   - Print the numbers the conclusion rests on; a figure alone is not enough.
   - Give the range of every plotted quantity, or say how many points fall
[... 354 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29000 claims/tovar-2018.yaml
```

```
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
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 claims/tovar-2018.yaml | head -c 29000
```

```
cy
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
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 claims/tovar-2018.yaml; cat paper/hc-15.data-description.txt; cat docs/archives/crcns.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; head -c 14000 attempts/fouke-2025-01.yaml; cat papers/datasets/tovar-2018.yaml; ls questions papers | head; ls papers/author-notes; ls attempts | grep -i tovar; free -g; nproc
```

```
Tue Dec 22 16:28:50 UTC 2026
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=hc-15/" | sed 's/<Contents>/\n/g' | sed 's/<[^>]*>/ /g'; for p in hc-15 hc-15/live; do curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/$p/checksums.md5 | head -40; done; python tools/entry.py -h; grep -c "id:" claims/tovar-2018.yaml; grep "^- id" claims/tovar-2018.yaml | wc -l
```

**Agent calls Bash**

```bash
head -c 30000 paper/10.1152-jn.00659.2017.txt
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +30001 paper/10.1152-jn.00659.2017.txt | head -c 29000
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -c 16000; ls schemas; wc -c docs/design.md README.md; head -c 9000 docs/design.md
```

Result: not kept, because it reads the paper's text.

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 693 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 paper/10.1152-jn.00659.2017.txt | head -c 12500; sed -n '/"findings"/,$p' schemas/attempt.schema.json | tail -150; which uv; git clone -q https://github.com/dbridges/mea-tools $TMPDIR/mea-tools && cd $TMPDIR/mea-tools && git log -1 --format=%H && git checkout -q 047958363df9d02ac5c33d28d8f2835a001c27cb; ls -R . | head -60; wc -l pymea/*.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/look.py <<'E'
import fsspec,h5py,time,sys
base="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-15/live/data/"
f=h5py.File(fsspec.open(base+"demonstration/2016_02_26_11316_0002.h5",block_size=2**20).open(),"r")
def v(n,o):
    print(n,o, dict(o.attrs) if len(o.attrs)<12 else len(o.attrs), (o.chunks,o.compression) if hasattr(o,'shape') else '')
f.visititems(v); print(dict(f.attrs))
i=f['Data/Recording_0/AnalogStream/Stream_0/InfoChannel']
print(i.dtype); print(i[:4]); 
E
python -c "import h5py,fsspec,scipy,aiohttp" ; uv run --no-project --with h5py --with fsspec --with aiohttp --with requests --with scipy python $TMPDIR/look.py
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py,fsspec,scipy,aiohttp
ModuleNotFoundError: No module named 'h5py'
Downloading numpy (15.0MiB)
Downloading scipy (33.7MiB)
Downloading h5py (5.2MiB)
Downloading aiohttp (1.8MiB)
 Downloaded aiohttp
 Downloaded h5py
 Downloaded numpy
 Downloaded scipy
Installed 17 packages in 30ms
Data <HDF5 group "/Data" (1 members)> {'Comment': np.bytes_(b''), 'Date': np.bytes_(b'Friday, February 26, 2016'), 'DateInTicks': np.int64(635921261583345016), 'FileGUID': np.bytes_(b'00000000-0000-0000-0000-000000000000'), 'MeaLayout': np.bytes_(b'120MEA200_30_iR'), 'MeaName': np.bytes_(b'120MEA200/30iR'), 'MeaSN': np.bytes_(b''), 'ProgramName': np.bytes_(b'MC_Rack'), 'ProgramVersion': np.bytes_(b'4.5.10.0')} 
Data/Recording_0 <HDF5 group "/Data/Recording_0" (1 members)> {'Comment': np.bytes_(b''), 'Duration': np.int64(180000000), 'Label': np.bytes_(b''), 'RecordingID': np.int32(0), 'RecordingType': np.bytes_(b''), 'TimeStamp': np.int64(635921261583345016)} 
Data/Recording_0/AnalogStream <HDF5 group "/Data/Recording_0/AnalogStream" (1 members)> {} 
Data/Recording_0/AnalogStream/Stream_0 <HDF5 group "/Data/Recording_0/AnalogStream/Stream_0" (3 members)> {'DataSubType': np.bytes_(b'Electrode'), 'Label': np.bytes_(b'elec0001'), 'SourceStreamGUID': np.bytes_(b'00000000-0000-0000-0000-000000000000'), 'StreamGUID': np.bytes_(b'534f75f1-02f9-4b09-bdd8-4c723f68d8df'), 'StreamInfoVersion': np.int32(1), 'StreamType': np.bytes_(b'Analog')} 
Data/Recording_0/AnalogStream/Stream_0/ChannelData <HDF5 dataset "ChannelData": shape (120, 3600000), type "<i4"> {} ((120, 1092), 'gzip')
Data/Recording_0/AnalogStream/Stream_0/ChannelDataTimeStamps <HDF5 dataset "ChannelDataTimeStamps": shape (1, 3), type "<i8"> {'Column-0': np.bytes_(b'FirstTimeStamp'), 'Column-1': np.bytes_(b'FirstIndex'), 'Column-2': np.bytes_(b'LastIndex')} ((2730, 3), 'gzip')
Data/Recording_0/AnalogStream/Stream_0/InfoChannel <HDF5 dataset "InfoChannel":
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/mea-tools/pymea/pymea.py $TMPDIR/mea-tools/pymea/util.py; sed -n 1,304p $TMPDIR/mea-tools/pymea/optics.py; grep -n -i "conduct\|cofir\|0\.7" $TMPDIR/mea-tools/README.md $TMPDIR/mea-tools/*.py | head -40
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b27b9ef0-8d09-486c-aadc-b4635cd4df54/tool-results/bofqo4uap.txt

Preview (first 2KB):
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
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "averag\|200\|0\.7\|thresh" $TMPDIR/mea-tools/mea-runner.py $TMPDIR/mea-tools/viewer-runner.py $TMPDIR/mea-tools/mea_tools_runner.py | head -20; ls $TMPDIR/mea-tools/mathematica; cat > $TMPDIR/meta.py <<'E'
import fsspec,h5py,time,sys,re,requests
import numpy as np
base="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-15/live/"
keys=re.findall(r'data/\S+\.h5',requests.get(base+"checksums.md5").text)
from concurrent.futures import ThreadPoolExecutor
def g(k):
    f=h5py.File(fsspec.open(base+k,block_size=2**20).open(),"r")
    a=f['Data'].attrs; r=f['Data/Recording_0']; s=r['AnalogStream/Stream_0']; i=s['InfoChannel'][:]
    ts=s['ChannelDataTimeStamps'][:]
    x=s['ChannelData'][:, :1092]
    fields=[n for n in i.dtype.names if n not in('ChannelID','RowIndex','Label')]
    return k,a['Date'],a['DateInTicks'],a['MeaName'],a['ProgramName'],r.attrs['Duration'],list(f['Data']),list(r),list(r['AnalogStream']),s['ChannelData'].shape,s['ChannelData'].chunks,s['ChannelData'].dtype,ts.shape,ts[:2].tolist(),len(set(i['Label'])),[sorted(set(map(str,i[n]))) for n in fields],x.min(),x.max(),x.std(), hash(tuple(i['Label']))
with ThreadPoolExecutor(8) as p:
    for r in p.map(g,keys): print(*r)
E
uv run --no-project --with h5py --with fsspec --with aiohttp --with requests --with scipy python $TMPDIR/meta.py; date -u
```

```
/tmp/claude-1001/mea-tools/mea-runner.py:167:                                      help='Amplitude threshold in std devs.')
MEA_Analysis_Library.nb
MEA_Examples.nb
data/averaging/2016_08_26_11397_0001.h5 b'Saturday, August 27, 2016' 636078592087911118 b'120MEA200/30iR' b'MC_Rack' 180000000 ['Recording_0'] ['AnalogStream'] ['Stream_0'] (120, 3600000) (120, 1092) int32 (1, 3) [[0, 0, 3599999]] 120 [['0'], ["b'Int'"], ["b'V'"], ['-12'], ['0'], ['50'], ['61035'], ['16'], ["b''"], ["b'-1'"], ['-1'], ["b''"], ["b'-1'"], ['-1']] -1721 1010 74.42535799404038 1228416515176006751
data/averaging/2016_08_26_11397_0002.h5 b'Saturday, August 27, 2016' 636078594338508691 b'120MEA200/30iR' b'MC_Rack' 180000000 ['Recording_0'] ['AnalogStream'] ['Stream_0'] (120, 3600000) (120, 1092) int32 (1, 3) [[0, 0, 3599999]] 120 [['0'], ["b'Int'"], ["b'V'"], ['-12'], ['0'], ['50'], ['61035'], ['16'], ["b''"], ["b'-1'"], ['-1'], ["b''"], ["b'-1'"], ['-1']] -1452 980 72.51014253430463 1228416515176006751
data/demonstration/2016_02_26_11316_0002.h5 b'Friday, February 26, 2016' 635921261583345016 b'120MEA200/30iR' b'MC_Rack' 180000000 ['Recording_0'] ['AnalogStream'] ['Stream_0'] (120, 3600000) (120, 1092) int32 (1, 3) [[0, 0, 3599999]] 120 [['0'], ["b'Int'"], ["b'V'"], ['-12'], ['0'], ['50'], ['61035'], ['16'], ["b''"], ["b'-1'"], ['-1'], ["b''"], ["b'-1'"], ['-1']] -2016 1758 277.04191671945483 1228416515176006751
data/demonstration/2016_02_26_11316_0003.h5 b'Friday, February 26, 2016' 635921263446129075 b'120MEA200/30iR' b'MC_Rack' 180000000 ['Recording_0'] ['AnalogStream'] ['Stream_0'] (120, 3600000) (120, 1092) int32 (1, 3) [[0, 0, 3599999]] 120 [['0'], ["b'Int'"], ["b'V'"], ['-12'], ['0'], ['50'], ['61035'], ['16'], ["b''"], ["b'-1'"], ['-1'], ["b''"], ["b'-1'"], ['-1']] -633 1012 105.02171484180784 1228416515176006751
data/demonstration/2016_02_26_11316_0004.h5 b'Friday, February 26, 2016' 635921267103856859 b'120MEA200/30iR' b'MC_Rack' 180000000 ['Recording_0'] ['AnalogStream'] ['Stream_0']
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p $TMPDIR/mea-tools/pymea/pymea.py
```

```
info = self.store[
            '/Data/Recording_0/AnalogStream/Stream_0/InfoChannel']
        self.sample_rate = 1e6/info['Tick'][0]
        self.conv = info['ConversionFactor'][0] * 10**np.float(info['Exponent'][0] + 6)
        self.lookup = {}
        for i, l in enumerate([r[3].decode('ascii').lower() for r in info]):
            self.lookup[l] = i
        self.start_time = time.strftime(
            '%a, %d %b %Y %I:%M:%S %p',
            time.localtime(
                self.store['Data'].attrs['DateInTicks']/1e7 - 62135596800))
        self.mea = self.store['Data'].attrs['MeaName']
        self.electrode_data = self.store[
            'Data/Recording_0/AnalogStream/Stream_0/ChannelData']
        self.data_len = self.electrode_data.shape[1]
        self.duration = self.data_len / self.sample_rate
        self.spikes = []
        # Get 1st channel analog data if it exists:
        if 'Data/Recording_0/AnalogStream/Stream_1' in self.store:
            info = self.store[
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,680p $TMPDIR/mea-tools/pymea/pymea.py; cat $TMPDIR/mea-tools/pymea/util.py
```

```
splits = np.where(np.diff(peaks) > min_dist)[0] + 1
        peak_vals = [np.max(x) for x in np.split(reach[peaks], splits)
                     if len(x) > 0]
        try:
            eps = 0.90*np.min(peak_vals)
        except:
            eps = 0.5*reach[-1]

        opt.extract(eps)

        dataframe.loc[sdf.index, 'electrode'] = \
            sdf.electrode.str.cat(opt.labels_.astype(str), sep='.')


def condense_spikes(srcdir, fname):
    """
    Condenses spikes generated with MC_Rack spike detection, 1
    channel per file, to be in the same format as detect_spikes
    gives.
    """
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/mea-tools/pymea/optics.py; ls $TMPDIR/mea-tools/pymea; grep -n -i "conduct\|cofir\|0\.7" $TMPDIR/mea-tools/README.md
```

```
# -*- coding: utf-8 -*-

#
# Author:   Shane Grigsby         #
# Email:    [removed: an e-mail address]  #
# Date:     May 2013              #
# Updated:  Nov 2014              #


# Imports #

import sys
import copy
import scipy
import numpy as np
from sklearn.neighbors import BallTree
from sklearn.base import BaseEstimator, ClusterMixin


import warnings
[... 297 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/stream.py <<'E'
import h5py,time,zlib,requests,resource,fsspec
import numpy as np
from concurrent.futures import ThreadPoolExecutor
url="https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-15/live/data/demonstration/2016_02_26_11316_0002.h5"
t=time.time()
f=h5py.File(fsspec.open(url,block_size=2**20).open(),"r")
d=f['Data/Recording_0/AnalogStream/Stream_0/ChannelData']
n=d.id.get_num_chunks(); print(n, d.id.get_create_plist().get_filter(0), d.id.get_create_plist().get_nfilters())
t=time.time()
c=[d.id.get_chunk_info(i) for i in range(n)]
print("index",time.time()-t); 
off=np.array([x.byte_offset for x in c]); sz=np.array([x.size for x in c]); print(np.sum(np.diff(off)<0), sz.sum()/1e6, (off.max()-off.min())/1e6)
s=requests.Session()
def get(a):
    r=s.get(url,headers={"Range":f"bytes={a}-{a+8*2**20-1}"}); return len(r.content)
for w in (8,16):
    t=time.time()
    with ThreadPoolExecutor(w) as p: tot=sum(p.map(get,range(0,160*2**20,8*2**20)))
    print(w,tot/1e6/(time.time()-t),"MB/s")
E
uv run --no-project --with h5py --with fsspec --with aiohttp --with requests python $TMPDIR/stream.py; df -h /tmp . | cat
```

```
Installed 16 packages in 21ms
3297 (2, 1, (4,), b'shuffle') 2
index 0.2622652053833008
0 582.979777 583.005546
8 152.31735428814233 MB/s
16 235.98784718923633 MB/s
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       145G   61G   85G  42% /tmp
/dev/root       145G   61G   85G  42%
```

**Agent calls Bash**

```bash
cat $TMPDIR/mea-tools/pymea/mea_cython.pyx; sed -n 1,223p $TMPDIR/mea-tools/pymea/skimage_sub.py | grep -v '^ *#' | head -230; grep -n -i "burst" $TMPDIR/mea-tools/mathematica/MEA_Analysis_Library.nb | head
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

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

[... 359 more lines not kept]
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "Kumbhare Baron 2015 \"burstiness index\" tri-component scheme classifying neuronal discharge patterns formula interspike interval definition"
}
```

**Agent calls WebSearch**

```json
{
 "query": "\"burstiness index\" \"Kumbhare and Baron\" computed as ISI spike train methods"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://www.biorxiv.org/content/10.1101/806653v1.full",
 "prompt": "Quote verbatim every passage and equation defining burstiness, burst percentage, burst tendency, burst entropy, their weights, and the burst detection criteria (interval method parameters)."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://pubmed.ncbi.nlm.nih.gov/25256642/",
 "prompt": "Quote the abstract verbatim, and say whether there is a PMC free full text link."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.sciencedirect.com/science/article/abs/pii/S0165027014003409",
 "prompt": "Quote verbatim any definition or formula of burstiness, burst percentage, burst tendency, burst entropy, and their weights."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.jneumeth.2014.09.015&format=json&resultType=core" | python3 -c "import json,sys; r=json.load(sys.stdin)['resultList']['result'][0]; print(r.get('pmcid'),r.get('isOpenAccess'),r.get('abstractText')); print(r.get('fullTextUrlList'))"
curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22burst%20tendency%22%20%22burst%20entropy%22&format=json" | head -c 3000; curl -s "https://api.unpaywall.org/v2/10.1016/j.jneumeth.2014.09.015?email=[removed: an e-mail address]" | head -c 800
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p entries/tovar-2018; cat > entries/tovar-2018/requirements.in <<'E'
fsspec
aiohttp
h5py
matplotlib
numba
numpy
pandas
requests
scipy
statsmodels
E
cat > entries/tovar-2018/mea.py <<'E'
"""Loading and measures for CRCNS hc-15 (unversioned), the recordings of Tovar et al. (2018).

Every recording is one HDF5 file (120 electrodes, 20 kHz, 180 to 300 s). `load` streams it from the
public bucket into memory; nothing is written to disk. `process` reduces one recording to its spikes,
the noise level of each electrode, the table of co-firing pairs and the averages the claims need.

Where the parameters come from (names as in the opening comment of claims/tovar-2018.yaml):

- DETECT: Methods, "Spike detection and analysis" (second-order Butterworth, 0.2 to 4 kHz, six times
  the noise level, five samples fitted with a parabola), and the linked code for what the Methods do
  not say (github.com/dbridges/mea-tools at 047958363df9d02ac5c33d28d8f2835a001c27cb,
  mea_cython.find_series_peaks: filtfilt, median(|x|)/0.6745, 1 ms skipped after a spike).
- PAIR: 0.7 ms (extract_conduction_windows). GROUP: gap of 0.7 ms.
- AVERAGE: 5-ms window (Results, "Action potential propagation in single neurons at multiple sites",
  paragraph 1), the first 200 co-occurrences (Figure 1C; the code's limit).
- FIND: tag_conductance_spikes (15 spikes, 12 events, gap 1.2 ms, SD 0.25 ms, or 0.5 ms with 60%).
- sorting: sort_spikes and optics.py of the same code, ported to numpy.

Choices of this module (not in the paper), each an assumption stated in the attempt record:
- an electrode's latency within a signal of reading (a) is its mean spike time over the events of the
  signal's top pair, using its spike nearest the reference spike within the 5-ms averaging window;
- an electrode enters a fit of latency change only if it passes CONSTITUENTS in both recordings.
Standard choice that cannot change a result: windows are centred on the sample nearest the spike.
"""

import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import h5py
import numba
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, signal, stats

DATASET = "crcns:hc-15/unversioned"
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/hc-15/live/"
FS = 20000.0
HALF = 50  # samples: half of the 5-ms averaging window
WIN = 0.0007  # s, PAIR and GROUP
TAG = 0.0012  # s, FIND
STREAM = "Data/Recording_0/AnalogStream/Stream_0/"

# name: (file, experiment, condition, days in vitro), conditions as in the archive's data description
RECORDINGS = {
    "demo2": ("demonstration/2016_02_26_11316_0002", "demo", "control", 12),
    "demo3": ("demonstration/2016_02_26_11316_0003", "demo", "control", 12),
    "demo4": ("demonstration/2016_02_26_11316_0004", "demo", "control", 12),
    "avg1": ("averaging/2016_08_26_11397_0001", "avg", "control", 23),
    "avg2": ("averaging/2016_08_26_11397_0002", "avg", "control", 23),
    "T30": ("temperature/2016_10_25_13856_0003", "temp", "30 C", 13),
    "T33": ("temperature/2016_10_25_13856_0005", "temp", "33 C", 13),
    "T36": ("temperature/2016_10_25_13856_0007", "temp", "36 C", 13),
    "ttx0": ("TTX/2016_06_17_13459_0003", "ttx", "control", 24),
    "ttx0b": ("TTX/2016_06_17_13459_0004", "ttx", "control", 24),
    "ttx3": ("TTX/2016_06_17_13459_0006", "ttx", "3 nM TTX", 24),
    "ttx5": ("TTX/2016_06_17_13459_0008", "ttx", "5 nM TTX", 24),
    "ttx10": ("TTX/2016_06_17_13459_0010", "ttx", "10 nM TTX", 24),
    "h0": ("time_intervals_short/2015_10_07_11299_0001", "short", "hour 0", 29),
    "h6": ("time_intervals_short/2015_10_07_11299_0007", "short", "hour 6", 29),
    "h25": ("time_intervals_short/2015_10_07_11299_0012", "short", "hour 25", 30),
    "d11": ("time_intervals_long/2014_12_01_8963_0001", "long", "11 DIV", 11),
    "d13": ("time_intervals_long/2014_12_03_8963_0002", "long", "13 DIV", 13),
    "d15": ("time_intervals_long/2014_12_05_8963_0003", "long", "15 DIV", 15),
    "d17": ("time_intervals_long/2014_12_07_8963_0004", "long", "17 DIV", 17),
    "d20": ("time_intervals_long/2014_12_10_8963_0005", "long", "20 DIV", 20),
    "d21": ("time_intervals_long/2014_12_11_8963_0006", "long", "21 DIV", 21),
    "d26": ("time_intervals_long/2014_12_16_8963_0007", "long", "26 DIV", 26),
}


def url(name):
    return BASE + "data/" + RECORDINGS[name][0] + ".h5"


def checksums():
    """MD5 sums the archive publishes, by file path."""
    text = requests.get(BASE + "checksums.md5", timeout=60).text
    return {k: m for m, k in re.findall(r"(\w{32})\s+(\S+)", text)}


def metadata(name):
    """The file's own metadata, without its samples."""
    with h5py.File(fsspec.open(url(name), block_size=2**20).open(), "r") as f:
        a, info = f["Data"].attrs, f[STREAM + "InfoChannel"][:]
        d = f[STREAM + "ChannelData"]
        return dict(name=name, file=RECORDINGS[name][0], start=int(a["DateInTicks"]),
                    array=a["MeaName"].decode(), shape=d.shape, tick_us=int(info["Tick"][0]),
                    uv_per_count=info["ConversionFactor"][0] * 10.0 ** (int(info["Exponent"][0]) + 6),
                    labels=len(set(info["Label"])), streams=len(f["Data/Recording_0/AnalogStream"]))


def load(name):
    """Stream one recording: electrode labels, int16 counts (electrodes x samples), uV per count."""
    u = url(name)
    with h5py.File(fsspec.open(u, block_size=2**20).open(), "r") as f:
        info = f[STREAM + "InfoChannel"][:]
        d = f[STREAM + "ChannelData"]
        n_el, n = d.shape
        width = d.chunks[1]
        chunks = [d.id.get_chunk_info(i) for i in range(d.id.get_num_chunks())]
        chunks = [(c.chunk_offset[1], c.byte_offset, c.size) for c in chunks]
        labels = np.array([x.decode() for x in info["Label"]])
        conv = info["ConversionFactor"][0] * 10.0 ** (int(info["Exponent"][0]) + 6)
    chunks.sort(key=lambda c: c[1])
    groups, size = [[]], 0
    for c in chunks:
        if size > 8e6:
            groups.append([])
            size = 0
        groups[-1].append(c)
        size += c[2]
    out = np.zeros((n_el, n), np.int16)
    peak = np.zeros(len(groups), np.int64)
    session = requests.Session()

    def fetch(k):
        g = groups[k]
        a, b = g[0][1], g[-1][1] + g[-1][2]
        for attempt in range(5):
            try:
                r = session.get(u, headers={"Range": f"bytes={a}-{b - 1}"}, timeout=120)
                r.raise_for_status()
                buf = r.content
                if len(buf) == b - a:
                    break
            except requests.RequestException:
                if attempt == 4:
                    raise
        for start, off, sz in g:
            raw = np.frombuffer(zlib.decompress(buf[off - a:off - a + sz]), np.uint8)
            x = raw.reshape(4, -1).T.copy().view("<i4").reshape(n_el, width)  # undo HDF5's shuffle
            stop = min(start + width, n)
            x = x[:, :stop - start]
            peak[k] = max(peak[k], np.abs(x).max())
            out[:, start:stop] = x

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(fetch, range(len(groups))))
    assert peak.max() < 32768, "samples do not fit 16 bits"
    order = np.argsort([(x[0], int(x[1:])) for x in labels], axis=0)[:, 0] if False else \
        np.array(sorted(range(n_el), key=lambda i: (labels[i][0], int(labels[i][1:]))))
    if not np.array_equal(order, np.arange(n_el)):
        out = out[order]
    return labels[order], out, float(conv)


def bandpass(raw, conv):
    b, a = signal.butter(2, (200 / (FS / 2), 4000 / (FS / 2)), btype="bandpass")
    out = np.empty(raw.shape, np.float32)

    def one(i):
        out[i] = signal.filtfilt(b, a, raw[i] * conv)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, range(len(raw))))
    return out


@numba.njit(nogil=True)
def _peaks(x, thr, both):
    """find_series_peaks of the code: samples of the peaks. With `both`, positive peaks too."""
    out = []
    look, sep = 30, 20
    n, last_neg, last_choice = 1, 0, 0.0
    end = len(x) - look - 4
    while n < end:
        if x[n] < -thr and x[n] < x[n - 1] and x[n] < x[n + 1]:
            out.append(n)
            last_neg = n
            n += sep
        elif both and x[n] > thr and x[n] > x[n - 1] and x[n] > x[n + 1] and n > last_neg + look:
            found = -1
            for j in range(n, n + look):
                if x[j] < -0.7 * thr and x[j] < x[j - 1] and x[j] < x[j + 1]:
                    found = j
                    break
            if found < 0:
                out.append(n)
                n += sep
                continue
            j = found
            if x[n] > 2.1 * abs(x[j]):
                positive = True
            elif abs(x[j]) > x[n]:
                positive = False
            else:
                positive = last_choice >= 0
            if positive:
                out.append(n)
                last_choice = x[n]
                n += sep
            else:
                out.append(j)
                last_choice = x[j]
                last_neg = j
                n = j + sep
        else:
            n += 1
    return np.array(out, dtype=np.int64)


def parabola(x, i, half):
    """Position (samples) of the extremum of a parabola fitted to 2*half+1 samples around i."""
    k = np.arange(-half, half + 1)
    y = x[np.asarray(i)[..., None] + k]
    coef = np.linalg.pinv(np.vander(k, 3).astype(float))
    c2, c1 = y @ coef[0], y @ coef[1]
    with np.errstate(all="ignore"):
        shift = -c1 / (2 * c2)
    return i + np.where(np.isfinite(shift) & (np.abs(shift) <= half), shift, 0.0)


def detect(filt, half=2, both=False):
    """DETECT. Returns the noise level, and for each electrode spike times (s) and amplitudes (uV)."""
    n = len(filt)
    noise = np.zeros(n)
    times, amps = [None] * n, [None] * n

    def one(e):
        x = filt[e]
        noise[e] = np.median(np.abs(x)) / 0.6745
        i = _peaks(x, 6 * noise[e], both) if noise[e] > 0 else np.zeros(0, np.int64)
        t = parabola(x, i, half) / FS if len(i) else np.zeros(0)
        o = np.argsort(t, kind="stable")
        times[e], amps[e] = t[o], x[i][o]

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, range(n)))
    return noise, times, amps


@numba.njit(nogil=True)
def _two_spike_events(a, b, gap):
    """Isolated events (every gap to the next pooled spike above `gap`) of one spike of each."""
    na, nb = len(a), len(b)
    ia, ib = np.empty(min(na, nb), np.int64), np.empty(min(na, nb), np.int64)
    k = i = j = 0
    while i < na or j < nb:
        # start a piece at the earliest unread spike and extend it
        ca = cb = 0
        last = 0.0
        first = True
        while i < na or j < nb:
            take_a = j >= nb or (i < na and a[i] <= b[j])
            t = a[i] if take_a else b[j]
            if not first and t - last > gap:
                break
            first = False
            last = t
            if take_a:
                i += 1
                ca += 1
            else:
                j += 1
                cb += 1
        if ca == 1 and cb == 1:
            ia[k], ib[k] = i - 1, j - 1
            k += 1
    return ia[:k], ib[:k]


def pair_table(times):
    """FIND, first part: every pair of electrodes that the code's tagger accepts."""
    use = [e for e in range(len(times)) if len(times[e]) >= 15]
    jobs = [(a, b) for n, a in enumerate(use) for b in use[n + 1:]]

    def one(job):
        a, b = job
        ia, ib = _two_spike_events(times[a], times[b], TAG)
        if len(ia) < 12:
            return None
        d = times[b][ib] - times[a][ia]
        sd = 1000 * d.std(ddof=1)
        rate = len(ia) / min(len(times[a]), len(times[b]))
        if sd < 0.25 or (sd < 0.5 and rate > 0.6):
            return a, b, len(ia), 1000 * d.mean(), sd, rate
        return None

    with ThreadPoolExecutor(4) as pool:
        rows = [r for r in pool.map(one, jobs, chunksize=64) if r]
    return pd.DataFrame(rows, columns=["a", "b", "n", "lat", "sd", "rate"])


def paired_times(times, ref, test):
    """PAIR: times of the spikes of `ref` with a spike of `test` within 0.7 ms."""
    t, o = times[ref], times[test]
    if len(o) == 0:
        return t[:0]
    k = np.searchsorted(o, t)
    near = np.minimum(np.abs(t - o[np.clip(k - 1, 0, len(o) - 1)]), np.abs(t - o[np.clip(k, 0, len(o) - 1)]))
    return t[near < WIN]


def signals(pairs, times, reading):
    """FIND, second part. A signal is a dict: electrodes in order of latency, top pair, latencies."""
    out = []
    if len(pairs) == 0:
        return out
    if reading == "a":
        parent = {e: e for e in set(pairs.a) | set(pairs.b)}

        def root(e):
            while parent[e] != e:
                e = parent[e]
            return e
        for a, b in zip(pairs.a, pairs.b):
            parent[root(a)] = root(b)
        sets = {}
        for e in parent:
            sets.setdefault(root(e), []).append(e)
        for members in sets.values():
            p = pairs[pairs.a.isin(members)]
            top = p.loc[p.n.idxmax()]
            ref, test = (int(top.a), int(top.b)) if top.lat >= 0 else (int(top.b), int(top.a))
            ev = paired_times(times, ref, test)
            lat = {}
            for e in members:
                d = nearest(times[e], ev)
                d = d[np.abs(d) < HALF / FS]
                lat[e] = 1000 * d.mean() if len(d) else np.nan
            keep = sorted((e for e in members if np.isfinite(lat[e])), key=lambda e: lat[e])
            missing = [e for e in members if not np.isfinite(lat[e])]
            t0 = lat[keep[0]]
            out.append(dict(electrodes=keep + missing, lat=np.array([lat[e] - t0 for e in keep + missing]),
                            top=(ref, test), n=int(top.n), pairs=p[["a", "b"]].values))
        return out
    # reading (b): from the electrode with most co-occurring spikes down
    count = {}
    for e in set(pairs.a) | set(pairs.b):
        hit = np.zeros(len(times[e]), bool)
        for a, b in pairs.loc[(pairs.a == e) | (pairs.b == e), ["a", "b"]].values:
            ia, ib = _two_spike_events(times[a], times[b], TAG)
            hit[ia if a == e else ib] = True
        count[e] = hit.sum()
    used = set()
    for e in sorted(count, key=lambda e: (-count[e], e)):
        if e in used:
            continue
        fwd = pairs[(pairs.a == e) & (pairs.lat > 0)].rename(columns={"b": "o"})[["o", "lat", "n"]]
        rev = pairs[(pairs.b == e) & (pairs.lat < 0)].rename(columns={"a": "o"})[["o", "lat", "n"]]
        led = pd.concat([fwd, rev.assign(lat=-rev.lat)])
        led = led[~led.o.isin(used)].sort_values("lat")
        if len(led) == 0:
            continue
        o = led.o.astype(int).tolist()
        used.update([e] + o)
        top = int(led.loc[led.n == led.n.max(), "o"].iloc[0])
        out.append(dict(electrodes=[e] + o, lat=np.r_[0.0, led.lat.values], top=(e, top), n=int(led.n.max()),
                        pairs=np.array([[min(e, x), max(e, x)] for x in o])))
    return out


def nearest(times, ref):
    """For each reference time, the nearest time minus the reference (s)."""
    if len(times) == 0:
        return np.full(len(ref), np.nan)
    k = np.searchsorted(times, ref)
    lo, hi = times[np.clip(k - 1, 0, len(times) - 1)], times[np.clip(k, 0, len(times) - 1)]
    return np.where(np.abs(lo - ref) <= np.abs(hi - ref), lo, hi) - ref


def group_events(times, electrodes, gap=WIN):
    """GROUP: spike times (events x electrodes) of the pieces with as many spikes as electrodes.

    As in the code a piece is kept on its number of spikes; pieces in which an electrode is missing
    and another doubled are dropped here.
    """
    t = np.concatenate([times[e] for e in electrodes])
    w = np.concatenate([np.full(len(times[e]), k) for k, e in enumerate(electrodes)])
    o = np.argsort(t, kind="stable")
    t, w = t[o], w[o]
    if len(t) == 0:
        return np.zeros((0, len(electrodes)))
    cut = np.r_[0, np.where(np.diff(t) > gap)[0] + 1, len(t)]
    m = len(electrodes)
    s = cut[:-1][np.diff(cut) == m]
    tt, ww = t[s[:, None] + np.arange(m)], w[s[:, None] + np.arange(m)]
    ok = (np.sort(ww, axis=1) == np.arange(m)).all(axis=1)
    out = np.zeros((ok.sum(), m))
    np.put_along_axis(out, ww[ok], tt[ok], axis=1)
    return out


def average(volt, conv, events, limit=200):
    """AVERAGE: mean voltage (electrodes x 101 samples) around the first `limit` events."""
    i = np.rint(events * FS).astype(np.int64)
    i = i[(i >= HALF) & (i < volt.shape[1] - HALF - 1)][:limit]
    acc = np.zeros((volt.shape[0], 2 * HALF + 1))
    for k in i:
        acc += volt[:, k - HALF:k + HALF + 1]
    return acc * conv / max(len(i), 1), len(i)


def read_average(avg, noise, n):
    """Per electrode of an average: negative peak (uV), its time by both readings (ms from the
    reference spike), the positive peaks before and after it, and CONSTITUENTS (b)."""
    i = avg[:, 2:-2].argmin(axis=1) + 2
    amp = avg[np.arange(len(avg)), i]
    fit = np.array([float(parabola(a, np.array(k), 2)) for a, k in zip(avg, i)])
    pre = np.array([max(a[:k].max(), 0) for a, k in zip(avg, i)])
    post_i = np.array([k + a[k:].argmax() for a, k in zip(avg, i)])
    return pd.DataFrame(dict(amp=-amp, t_fit=(fit - HALF) / FS * 1e3, t_sample=(i - HALF) / FS * 1e3,
                             pre=pre, post=avg[np.arange(len(avg)), post_i],
                             t_post=(post_i - HALF) / FS * 1e3, thr=6 * noise,
                             spike=-amp > 6 * noise / np.sqrt(max(n, 1)), above=-amp > 6 * noise))


def pair_average(rec, ref, test, limit=200, raw=False):
    """PAIR then AVERAGE on a loaded recording."""
    ev = paired_times(rec["times"], ref, test)
    volt, conv = (rec["raw"], rec["conv"]) if raw else (rec["filt"], 1.0)
    avg, n = average(volt, conv, ev, limit)
    return dict(ref=ref, test=test, avg=avg.astype(np.float32), n=n, n_events=len(ev))


def process(name, named=(), follow=(), waveforms=False):
    """Everything the claims need from one recording. `named` and `follow` are (ref, test, limit)."""
    labels, raw, conv = load(name)
    filt = bandpass(raw, conv)
    noise, times, amps = detect(filt)
    r = dict(name=name, labels=labels, conv=conv, duration=raw.shape[1] / FS, noise=noise, times=times,
             amps=amps, raw=raw, filt=filt)
    r["check"] = dict(count_min=int(raw.min()), count_max=int(raw.max()),
                      flat=int((raw[:, ::100].std(axis=1) == 0).sum()), start=raw[:, :2000].copy())
    ix = {x: i for i, x in enumerate(labels)}
    r["pairs"] = pair_table(times)
    r["signals"] = {k: signals(r["pairs"], times, k) for k in "ab"}
    for k in "ab":
        for s in r["signals"][k]:
            s["avg"] = pair_average(r, *s["top"])
    r["named"] = {}
    for a, b, limit in named:
        r["named"][a, b, limit, "filtered"] = pair_average(r, ix[a], ix[b], limit)
        r["named"][a, b, limit, "stored"] = pair_average(r, ix[a], ix[b], limit, raw=True)
    r["follow"] = {(a, b): pair_average(r, a, b) for a, b in follow}
    # variants of DETECT, where the code differs from the Methods
    r["variant"] = {}
    for label, kw in (("three samples", dict(half=1)), ("both polarities", dict(half=1, both=True))):
        _, t, _ = detect(filt, **kw)
        r["variant"][label] = t
    if waveforms:
        want = sorted({e for k in "ab" for s in r["signals"][k] for e in s["top"]})
        r["waves"] = {}
        for e in want:
            i = (times[e] * FS).astype(np.int64)  # the code truncates
            ok = (i >= 30) & (i < filt.shape[1] - 30)
            w = np.zeros((len(i), 60), np.float32)
            w[ok] = filt[e][i[ok][:, None] + np.arange(-30, 30)]
            r["waves"][e] = w
    del r["raw"], r["filt"], raw, filt
    return r


# Spike sorting, ported from sort_spikes, optics.py and skimage_sub.py of the code

def _upsample_matrix():
    from scipy import interpolate
    x, xnew = np.arange(60), np.linspace(0, 60, 300)
    return np.array([interpolate.splev(xnew, interpolate.splrep(x, row, s=0)) for row in np.eye(60)])


@numba.njit
def _optics(p, eps, m):
    """The code's OPTICS: always continue at the nearest-by-reachability unprocessed neighbour."""
    n = len(p)
    core = np.full(n, np.nan)
    reach = np.full(n, np.inf)
    done = np.zeros(n, np.bool_)
    order = np.empty(n, np.int64)
    for i in range(n):
        best = np.full(m, np.inf)
        inside = 0
        for j in range(n):
            d = np.sqrt((p[i, 0] - p[j, 0]) ** 2 + (p[i, 1] - p[j, 1]) ** 2)
            if d <= eps:
                inside += 1
            if d < best[m - 1]:
                k = m - 1
                while k > 0 and best[k - 1] > d:
                    best[k] = best[k - 1]
                    k -= 1
                best[k] = d
        if inside >= m:
            core[i] = best[m - 1]
    c = 0
    for start in range(n):
        if done[start]:
            continue
        if not core[start] <= eps:
            done[start] = True
            continue
        point = start
        while not done[point]:
            done[point] = True
            order[c] = point
            c += 1
            best, nxt = np.inf, point
            for j in range(n):
                if done[j]:
                    continue
                d = np.sqrt((p[point, 0] - p[j, 0]) ** 2 + (p[point, 1] - p[j, 1]) ** 2)
                if d > eps:
                    continue
                v = max(d, core[point])
                if v < reach[j]:
                    reach[j] = v
                if reach[j] < best:
                    best, nxt = reach[j], j
            point = nxt
    return order[:c], reach, core


def sort_units(waves):
    """Unit label of each spike of one electrode (sort_spikes of the code; -1 is noise)."""
    n = len(waves)
    if n < 5:
        return np.zeros(n, int)
    w = waves @ _upsample_matrix()
    w = w - w.mean(axis=0)
    _, vec = np.linalg.eigh(w.T @ w)
    p = w @ vec[:, ::-1][:, :2]
    order, reach, core = _optics(p, 3000.0, 5)

    def extract(eps):
        lab, c = -np.ones(n, int), -1
        for e in order:
            if reach[e] > eps:
                if core[e] <= eps:
                    c += 1
                    lab[e] = c
            else:
                lab[e] = c
        return lab
    r = reach[order]
    fin = r[np.isfinite(r)]
    if len(fin) < 2:
        return extract(300.0)
    lo, hi = np.percentile(fin, 15), np.percentile(fin, 85)
    try:
        thr = 8.5 * stats.tstd(fin, (lo, hi)) + np.median(fin)
    except ValueError:
        return extract(300.0)
    # peak_local_max(reach, min_distance=4, threshold_abs=thr, threshold_rel=0)
    im = np.where(r == ndimage.maximum_filter(r, size=9, mode="constant"), r, 0.0)
    im[:4] = im[-4:] = 0
    peaks = np.where(im > thr)[0]
    split = np.where(np.diff(peaks) > 0.05 * len(r))[0] + 1
    vals = [x.max() for x in np.split(r[peaks], split) if len(x)]
    return extract(min(0.9 * min(vals) if vals else 0.5 * r[-1], 3000.0))
E
cat > $TMPDIR/dev1.py <<'E'
import sys,time,resource,pickle,os
sys.path.insert(0,"entries/tovar-2018"); import mea, numpy as np
t=time.time(); l,raw,c=mea.load("demo2"); print("load",time.time()-t,raw.shape,c,l[:14]); t=time.time()
f=mea.bandpass(raw,c); print("filt",time.time()-t); t=time.time()
n,ts,am=mea.detect(f); print("det",time.time()-t, sum(map(len,ts)), n.round(1)[:20]); t=time.time()
p=mea.pair_table(ts); print("pairs",time.time()-t,len(p)); t=time.time()
for k in "ab":
    s=mea.signals(p,ts,k); print(k,len(s),time.time()-t)
    for x in s: print([str(l[e]) for e in x["electrodes"]],x["lat"].round(2),[str(l[e]) for e in x["top"]],x["n"])
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
ix={x:i for i,x in enumerate(l)}
for h in range(1): 
    g=[ix[x] for x in "F9 F10 F8 G8 E7 D4".split()]
    ev=mea.group_events(ts,g); print("group",len(ev), len(mea.paired_times(ts,g[0],g[1])),[len(ts[e]) for e in g])
    d=(ev-ev[:,:1])[:,1:]*1e3; print(d.mean(0),np.median(d,0),d.std(0)/d.mean(0))
E
uv venv -q $TMPDIR/v && uv pip install -q -p $TMPDIR/v -r entries/tovar-2018/requirements.in && $TMPDIR/v/bin/python -V && time $TMPDIR/v/bin/python $TMPDIR/dev1.py
```

```
Python 3.13.18
load 12.078028678894043 (120, 3600000) 0.061035 ['A4' 'A5' 'A6' 'A7' 'A8' 'A9' 'B3' 'B4' 'B5' 'B6' 'B7' 'B8' 'B9' 'B10']
filt 1.9973502159118652
det 1.8592252731323242 44522 [3.6 3.8 3.3 3.2 3.2 3.4 3.  2.8 3.2 3.5 3.2 3.7 3.6 3.1 3.9 3.1 3.7 3.1
 3.9 3.6]
pairs 0.29576611518859863 294
a 2 0.005593776702880859
['B3', 'C3', 'A4'] [0.   0.04 0.41] ['B3', 'A4'] 31
['D10', 'A9', 'C6', 'F9', 'E12', 'G8', 'F8', 'H9', 'G7', 'B7', 'F12', 'D3', 'F11', 'J1', 'B6', 'E3', 'J12', 'L8', 'C9', 'D2', 'F7', 'E7', 'F10', 'D9', 'A8', 'H11', 'B10', 'G9', 'H10', 'C4', 'G6', 'G11', 'K2', 'D4', 'A7', 'C11', 'D5', 'J3', 'M8', 'D12', 'B9', 'L6', 'F1', 'E2', 'K6', 'E6', 'D7', 'K4', 'G3', 'E1', 'H4', 'H1', 'G1', 'K7', 'F3', 'B8', 'J4', 'D8', 'B5', 'L9', 'G4', 'F6', 'L4', 'H3', 'J10', 'D6', 'M4', 'G2', 'G5', 'D1', 'C8', 'J9', 'C7', 'L5', 'H5', 'E5', 'C5', 'M9', 'K3', 'G12', 'J2', 'H12', 'L10', 'K8', 'D11', 'E8', 'E4', 'J8'] [0.   0.37 0.46 0.47 0.47 0.51 0.62 0.64 0.67 0.67 0.67 0.68 0.69 0.7
 0.71 0.74 0.75 0.75 0.79 0.8  0.81 0.83 0.84 0.84 0.86 0.86 0.86 0.86
 0.87 0.89 0.9  0.9  0.91 0.91 0.92 0.92 0.92 0.93 0.93 0.94 0.95 0.96
 0.98 0.99 0.99 1.01 1.01 1.02 1.04 1.05 1.06 1.06 1.06 1.06 1.06 1.07
 1.07 1.08 1.08 1.08 1.09 1.09 1.09 1.09 1.1  1.1  1.1  1.12 1.13 1.15
 1.19 1.19 1.19 1.19 1.2  1.21 1.22 1.24 1.26 1.28 1.31 1.32 1.33 1.41
 1.44 1.47 1.81  nan] ['F1', 'K6'] 1618
b 25 0.09161615371704102
['K6', 'K4', 'K7', 'K3', 'J8', 'J9'] [0.   0.08 0.19 0.2  0.41 0.5 ] ['K6', 'K7'] 283
['D6', 'C4', 'E7', 'F6'] [0.   0.03 0.29 0.35] ['D6', 'E7'] 568
['H3', 'G3', 'D1', 'J3', 'K2', 'E5', 'J4'] [0.   0.09 0.15 0.19 0.26 0.29 0.35] ['H3', 'G3'] 638
['G1', 'G2'] [0.   0.09] ['G1', 'G2'] 673
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p="entries/tovar-2018/mea.py"; s=open(p).read()
a=s.index("    order = np.argsort([(x[0]"); b=s.index("    if not np.array_equal(order")
s=s[:a]+"    order = np.array(sorted(range(n_el), key=lambda i: (labels[i][0], int(labels[i][1:]))))\n"+s[b:]
s=s.replace('def process(name, named=(), follow=(), waveforms=False):\n    """Everything the claims need from one recording. `named` and `follow` are (ref, test, limit)."""',
'''def process(name, named=(), follow=(), maps=None, waveforms=False):
    """Everything the claims need from one recording.

    named: (reference, test, number averaged), by label. follow: (ref, test) indices of a control's
    signals. maps: {index electrode: filled electrodes of its map, or one partner chosen in the
    control}, for the PAIR variant from the paper alone."""''')
s=s.replace('''    r["follow"] =''','''    r["map_partner"] = {}
    for a, members in (maps or {}).items():
        best = max(members, key=lambda b: len(paired_times(times, ix[a], ix[b])))
        r["map_partner"][a] = best
        r["named"][a, "map", 200, "filtered"] = pair_average(r, ix[a], ix[best], 200)
    r["follow"] =''')
s=s.replace("# Spike sorting, ported",'''# Filled circles of the maps, from the opening comment of the claims file (index electrode first)
MAPS = {
    "1A": "F9 F10 F8 G8 E7 D4",
    "3A": "D9 C9 C10 D10 E9 E10 F8 F9 F10 G6 G7 G8 G9 H7 H8 J6",
    "4A": "B7 C9 D6 D7 D8 E3 E5 E6 E8 F6 F7 G6 G8 G9 H4 H5 H7 H9 J6 J7",
    "6D": "G5 D4 F1 F2 F3 F4 F8 G7 G8 H1 H2 H3 H4 H5 H8 H9 J3 J5",
    "7A": "K5 E2 E3 E4 F2 F3 F4 G3 G4 H3 H4 J2 J3 K4 L4",
    "7C 11": "D6 B3 B5 C4 C5 C7 C8 D5 E6 E10 G8",
    "7C 17": "D6 B3 B5 B6 B7 B8 C4 C5 C7 C8 C9 D2 D4 D5 D7 D8 D9 D10 E4 E5 E6 E7 E9 E10 F6 F8 F9 F10 F11 "
             "G6 G8",
    "7C 26": "D6 B3 B5 C3 C4 C5 C7 C8 C9 D4 D5 D8 D9 D10 E4 E6 E7 F6 F8 F9 F11 G10 G11",
}
MAPS = {k: v.split() for k, v in MAPS.items()}

# The pair of each figure (claims file, PAIR) and the further pairs of the archive's data description
FIGURE_PAIR = {"demo": ("F9", "F10"), "avg": ("D9", "F9"), "temp": ("B7", "F6"), "ttx": ("G5", "H4"),
               "short": ("K5", "H3"), "long": ("D6", "D5")}
LISTED = {
    "avg": "A6,B5 B7,D8 C4,B4 E2,E6 E5,D5 G2,H2 J7,K9 L10,H8",
    "temp": "B9,B10 C7,D8 D2,D3 E2,G2 E8,E10 F4,G4 F6,D6 K11,L10 L4,L3 M8,L9",
    "ttx": "C4,C5 D7,C8 D7,C9 D8,F8 E7,G8 F2,F4 G11,G10 H3,G3 K10,H9 K10,L10 M8,M9",
}
LISTED = {k: [tuple(p.split(",")) for p in v.split()] for k, v in LISTED.items()}
EXPERIMENT_MAP = {"avg": "3A", "temp": "4A", "ttx": "6D", "short": "7A", "long": "7C 11"}


def run_experiment(experiment):
    """Process the recordings of one experiment in order; the first is the control of the others."""
    out, follow = {}, []
    a, b = FIGURE_PAIR[experiment]
    named = [(a, b, n) for n in ((200, 800) if experiment == "avg" else (50, 100, 200))]
    named += [(x, y, 200) for x, y in LISTED.get(experiment, [])]
    m = MAPS.get(EXPERIMENT_MAP.get(experiment))
    maps = {m[0]: m[1:]} if m else None
    for name in [k for k, v in RECORDINGS.items() if v[1] == experiment]:
        control = RECORDINGS[name][2] in ("control", "30 C", "hour 0") or experiment == "long"
        r = process(name, named, follow, maps, waveforms=control)
        if not out and experiment in ("temp", "ttx"):
            follow = sorted({s["top"] for k in "ab" for s in r["signals"][k]})
        if not out and maps:
            maps = {m[0]: [r["map_partner"][m[0]]]}
        out[name] = r
    return out


def run_all(workers=2):
    """All recordings, two experiments at a time (each holds one recording, up to 5 GB)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    todo = ["long", "ttx", "demo", "temp", "short", "avg"]
    out = {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as pool:
        for part in pool.map(run_experiment, todo):
            out.update(part)
    return {k: out[k] for k in RECORDINGS}


# Spike sorting, ported''')
open(p,"w").write(s)
E
python3 $TMPDIR/patch.py
cat > $TMPDIR/runall.py <<'E'
import sys,time,resource,pickle,os
sys.path.insert(0,"entries/tovar-2018"); import mea
if __name__=="__main__":
    t=time.time(); R=mea.run_all(); print(time.time()-t, resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1e6)
    pickle.dump(R,open(os.environ["TMPDIR"]+"/R.pkl","wb"))
    for k,r in R.items():
        l=r["labels"]; print(k,r["duration"],"spikes",sum(map(len,r["times"])),"active",sum(len(t)>=15 for t in r["times"]),"noise",r["noise"].min().round(2),__import__("numpy").median(r["noise"]).round(2),r["noise"].max().round(1),"pairs",len(r["pairs"]),"sig",{q:(len(r["signals"][q]),[len(s["electrodes"]) for s in r["signals"][q]]) for q in "ab"},r["check"]["count_min"],r["check"]["count_max"],r["check"]["flat"])
        for q,v in r["named"].items():
            if q[3]=="filtered" and q[2] in(200,): print("   ",q[:2],v["n_events"],end="")
        print(r["map_partner"])
E
time $TMPDIR/v/bin/python $TMPDIR/runall.py; ls -la $TMPDIR/R.pkl
```

```
Exit code 2
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "entries/tovar-2018/mea.py", line 501, in run_experiment
    r = process(name, named, follow, maps, waveforms=control)
  File "entries/tovar-2018/mea.py", line 424, in process
    labels, raw, conv = load(name)
                        ~~~~^^^^^^
  File "entries/tovar-2018/mea.py", line 142, in load
    assert peak.max() < 32768, "samples do not fit 16 bits"
           ^^^^^^^^^^^^^^^^^^
AssertionError: samples do not fit 16 bits
"""

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p="entries/tovar-2018/mea.py"; s=open(p).read()
s=s.replace("peak = np.zeros(len(groups), np.int64)","bounds = np.zeros((len(groups), 2), np.int64)")
s=s.replace("            peak[k] = max(peak[k], np.abs(x).max())\n","            bounds[k] = min(bounds[k, 0], x.min()), max(bounds[k, 1], x.max())\n")
s=s.replace("assert peak.max() < 32768, ","assert bounds.min() >= -32768 and bounds.max() <= 32767, ")
s=s.replace("start=raw[:, :2000].copy())","start=raw[:, :2000].copy(),\n                      railed=((raw == -32768) | (raw == 32767)).sum(axis=1))")
open(p,"w").write(s)
E
python3 $TMPDIR/patch.py
cat > $TMPDIR/runexp.py <<'E'
import sys,time,resource,pickle,os
sys.path.insert(0,"entries/tovar-2018"); import mea
for e in sys.argv[1:]:
    t=time.time(); R=mea.run_experiment(e); pickle.dump(R,open(os.environ["TMPDIR"]+f"/R_{e}.pkl","wb"))
    print(e,round(time.time()-t),round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,1),flush=True)
E
P=$TMPDIR/v/bin/python
time ( $P $TMPDIR/runexp.py long & $P $TMPDIR/runexp.py ttx demo & wait ); time ( $P $TMPDIR/runexp.py temp avg & $P $TMPDIR/runexp.py short & wait )
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sum.py <<'E'
import sys,pickle,os,numpy as np
sys.path.insert(0,"entries/tovar-2018"); import mea
T=os.environ["TMPDIR"]; R={}
for e in "demo avg temp ttx short long".split(): R.update(pickle.load(open(f"{T}/R_{e}.pkl","rb")))
for k,r in R.items():
    print(k,r["duration"],"spikes",sum(map(len,r["times"])),"act",sum(len(t)>=15 for t in r["times"]),"noise",r["noise"].min().round(2),np.median(r["noise"]).round(2),r["noise"].max().round(1),"pairs",len(r["pairs"]),"sig",{q:(len(r["signals"][q]),[len(s["electrodes"]) for s in r["signals"][q]]) for q in "ab"},r["check"]["count_min"],r["check"]["count_max"],"flat",r["check"]["flat"],"railed",r["check"]["railed"].sum(),r["labels"][r["check"]["railed"]>0].tolist())
    print("   ",[(q[:2],v["n_events"]) for q,v in r["named"].items() if q[3]=="filtered" and q[2]==200],r["map_partner"])
E
$TMPDIR/v/bin/python $TMPDIR/sum.py; date -u
```

```
ttx 112 4.1
demo 59 4.2
long 182 6.1

real	3m3.310s
user	7m51.756s
sys	0m42.507s
temp 66 4.1
short 84 5.1
avg 39 4.2

real	1m46.180s
user	4m28.278s
sys	0m24.651s
```

```
demo2 180.0 spikes 44522 act 102 noise 2.7 3.26 12.7 pairs 294 sig {'a': (2, [3, 88]), 'b': (25, [6, 4, 7, 2, 2, 8, 3, 2, 4, 3, 2, 2, 3, 4, 3, 2, 3, 2, 3, 2, 2, 2, 2, 3, 3])} -8513 6503 flat 0 railed 0 []
    [(('F9', 'F10'), 192)] {}
demo3 180.0 spikes 179067 act 103 noise 2.74 3.56 12.7 pairs 162 sig {'a': (4, [2, 71, 2, 2]), 'b': (22, [2, 7, 2, 2, 4, 3, 4, 2, 3, 2, 3, 2, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2])} -8127 2844 flat 0 railed 0 []
    [(('F9', 'F10'), 1232)] {}
demo4 180.0 spikes 191495 act 115 noise 3.01 3.71 6.9 pairs 235 sig {'a': (4, [2, 87, 2, 2]), 'b': (26, [4, 2, 5, 2, 3, 4, 5, 2, 5, 3, 2, 3, 4, 3, 2, 2, 3, 3, 2, 2, 2, 2, 2, 2, 3, 2])} -32768 32767 flat 0 railed 1612 ['H7']
    [(('F9', 'F10'), 1526)] {}
avg1 180.0 spikes 159036 act 56 noise 1.85 2.7 14.1 pairs 194 sig {'a': (1, [55]), 'b': (9, [9, 9, 8, 9, 3, 2, 2, 4, 3])} -4724 3438 flat 0 railed 0 []
    [(('D9', 'F9'), 2014), (('A6', 'B5'), 4206), (('B7', 'D8'), 1648), (('C4', 'B4'), 9), (('E2', 'E6'), 3276), (('E5', 'D5'), 4336), (('G2', 'H2'), 3763), (('J7', 'K9'), 3757), (('L10', 'H8'), 3323), (('D9', 'map'), 2119)] {'D9': 'E9'}
avg2 180.0 spikes 143044 act 53 noise 1.86 2.69 14.0 pairs 162 sig {'a': (1, [52]), 'b': (10, [9, 7, 8, 2, 9, 4, 2, 2, 2, 3])} -4737 4004 flat 0 railed 0 []
    [(('D9', 'F9'), 1561), (('A6', 'B5'), 3551), (('B7', 'D8'), 1500), (('C4', 'B4'), 3), (('E2', 'E6'), 3696), (('E5', 'D5'), 4381), (('G2', 'H2'), 3006), (('J7', 'K9'), 2976), (('L10', 'H8'), 2932), (('D9', 'map'), 1428)] {'D9': 'E9'}
T30 180.0 spikes 56010 act 83 noise 1.75 2.73 9.2 pairs 95 sig {'a': (9, [28, 14, 8, 3, 2, 2, 6, 3, 2]), 'b': (22, [2, 3, 3, 5, 2, 2, 2, 2, 3, 4, 3, 3, 3, 2, 2, 3, 2, 3, 2, 2, 2, 2])} -2627 1810 flat 0 railed 0 []
    [(('B7', 'F6'), 1018), (('B9', 'B10'), 866), (('C7', 'D8'), 689), (('D2', 'D3'), 539), (('E2', 'G2'), 520), (('E8', 'E10'), 229), (('F4', 'G4'), 396), (('F6', 'D6'), 1047), (('K11', 'L10'), 622), (('L4', 'L3'), 942), (('M8', 'L9'), 139), (('B7', 'map'), 1018)] {'B7': 'F6'}

[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/tovar-2018/mea.py <<'E'


# Measures shared by several claims

def index_of(rec):
    return {x: i for i, x in enumerate(rec["labels"])}


def table(rec, average_record):
    """read_average of a stored average, with the electrodes' labels as index."""
    a = average_record
    return read_average(a["avg"].astype(float), rec["noise"], a["n"]).set_index(pd.Index(rec["labels"]))


def distance(a, b):
    """Straight-line distance (um) at the 100-um pitch of the Methods. Columns A to M without I."""
    col = "ABCDEFGHJKLM"
    return 100 * np.hypot(col.index(a[0]) - col.index(b[0]), int(a[1:]) - int(b[1:]))


def latency_change(control, condition, index, electrodes, t="t_fit", origin=False):
    """SLOPE: fit of (control latency - latency in the condition) on the control latency."""
    e = [index] + [x for x in electrodes if x != index]
    x = (control.loc[e, t] - control.loc[index, t]).values
    y = x - (condition.loc[e, t] - condition.loc[index, t]).values
    if len(e) < 3 or np.ptp(x) == 0:
        return dict(m=np.nan, r2=np.nan, n=len(e), se=np.nan, x=x, y=y)
    if origin:
        m = (x * y).sum() / (x * x).sum()
        return dict(m=m, r2=np.nan, n=len(e), se=np.nan, x=x, y=y)
    f = stats.linregress(x, y)
    return dict(m=f.slope, r2=f.rvalue**2, n=len(e), se=f.stderr, x=x, y=y)


def speed_change(m):
    """Methods: percent change in propagation velocity from a slope m."""
    return 100 / (1 - m) - 100


def pair_spikes(rec, a, b):
    """Spike numbers of a and b in the isolated two-spike events of FIND."""
    return _two_spike_events(rec["times"][a], rec["times"][b], TAG)
E
cat > $TMPDIR/base.py <<'E'
import sys,pickle,os,warnings,numpy as np,pandas as pd
sys.path.insert(0,"entries/tovar-2018"); import mea
from scipy import stats
T=os.environ["TMPDIR"]; R={}
for e in "demo avg temp ttx short long".split(): R.update(pickle.load(open(f"{T}/R_{e}.pkl","rb")))
R={k:R[k] for k in mea.RECORDINGS}
pd.set_option("display.width",200); pd.set_option("display.max_rows",200); pd.set_option("display.max_columns",30)
E
cat > $TMPDIR/f1.py <<'E'
from base import *
six=mea.MAPS["1A"]
for name in("demo2","demo3","demo4"):
    r=R[name]; ix=mea.index_of(r); g=[ix[x] for x in six]
    ev=mea.group_events(r["times"],g); d=(ev[:,1:]-ev[:,:1])*1e3
    print(name,"GROUP",len(ev),"PAIR",len(mea.paired_times(r["times"],g[0],g[1])),"spikes",[len(r["times"][e]) for e in g],"amp",[np.median(-r["amps"][e]).round(1) for e in g],"thr",(6*r["noise"][g]).round(1))
    for v,t in r["variant"].items(): print("  ",v,len(mea.group_events(t,g)),len(mea.paired_times(t,g[0],g[1])))
    print("  other pairs",{(a,b):len(mea.paired_times(r["times"],ix[a],ix[b])) for i,a in enumerate(six) for b in six[i+1:]})
    o=np.argsort(ev,axis=1); u,c=np.unique(o,axis=0,return_counts=True); k=np.argsort(-c)[:4]
    print("  orders",[("".join(map(str,u[j])),int(c[j])) for j in k],"full",(o==np.arange(6)).all(1).mean(),"first F9",(o[:,0]==0).mean(),"last D4",(o[:,-1]==5).mean(), "both",((o[:,0]==0)&(o[:,-1]==5)).mean())
    print("  mean",d.mean(0).round(3),"med",np.median(d,0).round(3),"CV",(d.std(0,ddof=1)/d.mean(0)).round(3))
    p=mea.paired_times(r["times"],g[0],g[1])
    cv=[];mm=[]
    for e in g[1:]:
        t=r["times"][e]; k=np.searchsorted(t,p); ok=k<len(t); q=(t[k[ok]]-p[ok])*1e3; q=q[q<2.5]; cv.append(q.std(ddof=1)/q.mean()); mm.append((len(q),q.mean().round(3)))
    print("  2nd",mm,np.round(cv,3))
    t9=r["times"][g[0]]; 
    for j,e in enumerate(g[1:],1):
        k=np.searchsorted(t9,ev[:,j],side="right"); ok=k<len(t9); nx=(t9[k[ok]]-ev[ok,j])*1e3
        print("  next",six[j],"median ratio",np.median(nx)/np.median(d[:,j-1]),"min ratio",nx.min()/np.median(d[:,j-1]))
    for v in("filtered","stored"):
        a=mea.table(r,r["named"]["F9","F10",200,v]).loc[six]; a["rel"]=a.pre/a.amp; print(v,r["named"]["F9","F10",200,v]["n"]); print(a[["amp","t_fit","t_sample","pre","rel","spike","above"]].round(3).T)
E
cd $TMPDIR && cd - >/dev/null; PYTHONPATH=$TMPDIR $TMPDIR/v/bin/python $TMPDIR/f1.py
```

```
demo2 GROUP 153 PAIR 192 spikes [203, 431, 483, 317, 942, 590] amp [np.float32(45.6), np.float32(29.8), np.float32(34.8), np.float32(40.5), np.float32(28.2), np.float32(32.3)] thr [19.  19.3 27.4 20.4 18.7 18.1]
   three samples 153 192
   both polarities 153 200
  other pairs {('F9', 'F10'): 192, ('F9', 'F8'): 177, ('F9', 'G8'): 188, ('F9', 'E7'): 189, ('F9', 'D4'): 8, ('F10', 'F8'): 181, ('F10', 'G8'): 189, ('F10', 'E7'): 216, ('F10', 'D4'): 15, ('F8', 'G8'): 244, ('F8', 'E7'): 198, ('F8', 'D4'): 22, ('G8', 'E7'): 211, ('G8', 'D4'): 130, ('E7', 'D4'): 238}
  orders [('012345', 141), ('201345', 4), ('401235', 2), ('013245', 1)] full 0.9215686274509803 first F9 0.954248366013072 last D4 0.9803921568627451 both 0.934640522875817
  mean [0.29  0.355 0.443 0.532 1.123] med [0.293 0.369 0.441 0.533 1.125] CV [0.188 0.31  0.054 0.167 0.112]
  2nd [(187, np.float64(0.297)), (172, np.float64(0.373)), (185, np.float64(0.445)), (185, np.float64(0.546)), (188, np.float64(1.137))] [0.114 0.07  0.058 0.169 0.132]
  next F10 median ratio 1883.5083108507097 min ratio 1.1077047745684514
  next F8 median ratio 1494.680411765205 min ratio 0.28819937840531684
  next G8 median ratio 1256.7058084354346 min ratio 54.203205552396334
  next E7 median ratio 1035.3645877339131 min ratio 0.18390491927008806
  next D4 median ratio 491.3551953967124 min ratio 20.612282350921653
filtered 192
              F9     F10      F8      G8      E7      D4
amp       45.387  40.616  33.299  42.597  50.894  43.369
t_fit      0.004   0.299   0.374    0.45   0.547   1.142
t_sample     0.0     0.3    0.35    0.45    0.55    1.15
pre        1.925  26.078  11.467  17.539  24.074  12.847
rel        0.042   0.642   0.344   0.412   0.473   0.296
spike       True    True    True    True    True    True
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/f4.py <<'E'
from base import *
def run(cname,conds,exp,mapk,other):
    a,b=mea.FIGURE_PAIR[exp]; key=(a,b,200,"filtered"); r0=R[cname]; c0=mea.table(r0,r0["named"][key])
    print(exp,"control constituents(b)",c0.index[c0.spike].tolist(),"map",mea.MAPS[mapk])
    print(c0.loc[mea.MAPS[mapk],["amp","t_fit","spike","above"]].round(2).T.to_string())
    for v in("filtered","stored"):
      key=(a,b,200,v); c0=mea.table(r0,r0["named"][key])
      for c in conds:
        t=mea.table(R[c],R[c]["named"][key]); 
        sets={"map":mea.MAPS[mapk][1:],"rule":[e for e in c0.index[c0.spike&t.spike]]}
        for sn,s in sets.items():
            for tt in("t_fit","t_sample"):
                f=mea.latency_change(c0,t,a,s,tt); o=mea.latency_change(c0,t,a,s,tt,True)
                print(v,c,R[c]["named"][key]["n"],sn,tt,"m",round(f["m"],3),"se",round(f["se"],3),"r2",round(f["r2"],3),"n",f["n"],"dv",round(mea.speed_change(f["m"]),1),"origin",round(o["m"],3))
        if other in t.index: print("   ",other,(c0.loc[other]-c0.loc[a])[["t_fit","t_sample"]].tolist(),(t.loc[other]-t.loc[a])[["t_fit","t_sample"]].tolist())
run("T30",["T33","T36"],"temp","4A","F6"); run("ttx0",["ttx0b","ttx3","ttx5","ttx10"],"ttx","6D","F8")
# population
for ctrl,conds in(("T30",["T33","T36"]),("ttx0",["ttx0b","ttx3","ttx5","ttx10"])):
  for q in "ab":
    r0=R[ctrl]
    for c in conds:
      for tt in("t_fit","t_sample"):
        ms=[]
        for s in r0["signals"][q]:
            c0=mea.table(r0,s["avg"]); con=c0.index[c0.spike]
            if len(con)<3: continue
            i=c0.loc[con,"t_fit"].idxmin(); t=mea.table(R[c],R[c]["follow"][s["top"]]) 
            if R[c]["follow"][s["top"]]["n"]<12 or not t.spike[i]: ms.append(np.nan); continue
            f=mea.latency_change(c0,t,i,[e for e in con if t.spike[e]],tt); ms.append(f["m"])
        ms=np.array(ms); g=ms[np.isfinite(ms)]; print(q,c,tt,"n",len(g),"/",len(r0["signals"][q]),"mean m",g.mean().round(3),"sd",g.std(ddof=1).round(3),"median",np.median(g).round(3), "dv mean",mea.speed_change(g).mean().round(1),"dv of mean m",round(mea.speed_change(g.mean()),1))
    
E
PYTHONPATH=$TMPDIR $TMPDIR/v/bin/python $TMPDIR/f4.py
```

```
Exit code 1
temp control constituents(b) ['A5', 'A6', 'A7', 'A8', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C10', 'D2', 'D3', 'D5', 'D6', 'D7', 'D8', 'D9', 'E3', 'E5', 'E6', 'E7', 'E8', 'E9', 'F6', 'F7', 'G5', 'G6', 'G7', 'G8', 'G9', 'G12', 'H3', 'H4', 'H5', 'H7', 'H8', 'H9', 'H10', 'J6', 'J7', 'J10', 'K7', 'L6'] map ['B7', 'C9', 'D6', 'D7', 'D8', 'E3', 'E5', 'E6', 'E8', 'F6', 'F7', 'G6', 'G8', 'G9', 'H4', 'H5', 'H7', 'H9', 'J6', 'J7']
          B7     C9     D6     D7     D8     E3     E5     E6     E8     F6     F7     G6     G8     G9     H4     H5     H7     H9     J6     J7
amp    23.77   4.98   5.42   5.46   6.23   9.75   5.05    4.4   1.96  66.18  21.76   5.21   1.89   1.83   2.56   5.18   2.96   3.75  12.27   5.82
t_fit    0.0   0.44   0.57   0.07   0.37   1.26   0.58   0.26   0.52   0.39   0.76    0.6   0.95   1.28   1.16   0.92   0.71   1.68   1.01   1.04
spike   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True
above   True  False  False  False  False  False  False  False  False   True   True  False  False  False  False  False  False  False  False  False
filtered T33 200 map t_fit m 0.145 se 0.004 r2 0.985 n 20 dv 17.0 origin 0.138
filtered T33 200 map t_sample m 0.14 se 0.011 r2 0.906 n 20 dv 16.3 origin 0.132
filtered T33 200 rule t_fit m 0.184 se 0.027 r2 0.481 n 51 dv 22.5 origin 0.164
filtered T33 200 rule t_sample m 0.184 se 0.029 r2 0.453 n 51 dv 22.5 origin 0.162
Traceback (most recent call last):
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/ops/array_ops.py", line 223, in _na_arithmetic_op
    result = func(left, right)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/computation/expressions.py", line 286, in evaluate
    return _evaluate(op, op_str, left_op, right_op)  # type: ignore[misc]
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/computation/e
[... 30 more lines not kept]
```

**Agent**

The pipeline checks out against the paper: the Figure 4B slope at 33 °C comes out at 0.145, against a published 0.147. I'm fixing the script and running the remaining claim groups in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/(c0.loc\[other\]-c0.loc\[a\])\[\["t_fit","t_sample"\]\].tolist(),(t.loc\[other\]-t.loc\[a\])\[\["t_fit","t_sample"\]\].tolist()/[(z.loc[other,q]-z.loc[a,q]).round(3) for z in(c0,t) for q in("t_fit","t_sample")]/' f4.py
cat > f2.py <<'E'
from base import *
one={}  # one recording per culture and condition
for k,(f,e,c,d) in mea.RECORDINGS.items(): one.setdefault((e,c),k)
main=list(one.values()); print(len(main),main)
ctrl=[k for k in main if mea.RECORDINGS[k][2] in("control","30 C","hour 0","hour 6","hour 25") or mea.RECORDINGS[k][1]=="long"]; print(ctrl)
def keep_electrode(r,els,pairs):
    amp={}
    for e in els:
        hit=set()
        for a,b in pairs:
            if e in(a,b):
                ia,ib=mea.pair_spikes(r,a,b); hit.update(ia if a==e else ib)
        amp[e]=abs(np.mean(r["amps"][e][sorted(hit)]))
    mx=max(amp.values()); return sorted((e for e in els if amp[e]>.7*mx),key=lambda e:r["labels"][e])[0]
for q in "ab":
    n=np.array([len(R[k]["signals"][q]) for k in main]); al=np.array([len(r["signals"][q]) for r in R.values()])
    ne=np.concatenate([[len(s["electrodes"]) for s in R[k]["signals"][q]] for k in main])
    print("READ",q,"all recs min",al.min(),"<2:",(al<2).sum(),"mean",n.mean().round(2),n.std(ddof=1).round(2),"elec",ne.mean().round(2),ne.std(ddof=1).round(2),np.median(ne),"N",len(ne),"share",100*n.mean()*ne.mean()/120, "distinct",100*np.mean([len({e for s in R[k]["signals"][q] for e in s["electrodes"]})/120 for k in main]))
    for lab in next(iter(R.values()))["variant"]:
        nn=[];ee=[]
        for k in main:
            t=R[k]["variant"][lab]; s=mea.signals(mea.pair_table(t),t,q); nn.append(len(s)); ee+=[len(x["electrodes"]) for x in s]
        print("   variant",lab,np.mean(nn),np.mean(ee))
    # interval
    iv=np.concatenate([np.diff(np.sort(s["lat"][np.isfinite(s["lat"])])) for k in main for s in R[k]["signals"][q]]); print(" interval",iv.mean(),iv.std(ddof=1),len(iv))
    # fives
    rows=[]
    for k in main:
        for s in R[k]["signals"][q]:
            if len(s["electrodes"])==5:
                a=mea.table(R[k],s["avg"]).amp.values[s["electrodes"]]; rows.append((k,*(a/a.max())))
    if rows:
        A=np.array([x[1:] for x in rows]); m=A.mean(0); print(" five",len(A),"first largest",100*(A.argmax(1)==0).mean(),np.bincount(A.argmax(1),minlength=5),"mean",m.round(3),A.std(0,ddof=1).round(3),stats.f_oneway(*A.T) if len(A)>1 else"", [min(1,4*stats.ttest_ind(A[:,0],A[:,j]).pvalue) for j in range(1,5)] if len(A)>1 else"")
        print("  falls %",100*(1-m[4]/m[0]),100*(1-m[1:].mean()/m[0]),100*(1-m[3:].mean()/m[0]),100*(m[0]-m[4]),100*(m[0]-m[1:].mean()),100*(m[0]-m[3:].mean()), "recs",pd.Series([x[0] for x in rows]).value_counts().to_dict())
    # reduction
    red=[];var=[]
    for k in main:
        r=R[k]; rem=[set() for _ in r["times"]]
        for s in r["signals"][q]:
            kp=keep_electrode(r,s["electrodes"],s["pairs"])
            for a,b in s["pairs"]:
                ia,ib=mea.pair_spikes(r,a,b)
                if a!=kp: rem[a].update(ia)
                if b!=kp: rem[b].update(ib)
        red.append(100*sum(map(len,rem))/sum(map(len,r["times"])))
        rem=[set() for _ in r["times"]]
        for a,b in r["pairs"][["a","b"]].values:
            ia,ib=mea.pair_spikes(r,a,b); xa,xb=abs(r["amps"][a][ia].mean()),abs(r["amps"][b][ib].mean()); mx=max(xa,xb)
            if xa>.7*mx: rem[b].update(ib)
            else: rem[a].update(ia)
        var.append(100*sum(map(len,rem))/sum(map(len,r["times"])))
    print(" reduction",np.mean(red),np.std(red,ddof=1),np.round(red,1),"variant",np.mean(var),np.std(var,ddof=1))
    # spacing
    fo=[(k,[R[k]["labels"][e] for e in s["electrodes"]]) for k in main for s in R[k]["signals"][q] if len(s["electrodes"])==4]
    col="ABCDEFGHJKLM"
    if fo: print(" four",len(fo),[100*np.mean([sum(col.index(x[0])%2==i and int(x[1:])%2==j for x in g)>=2 for _,g in fo]) for i in(0,1) for j in(0,1)])
    fa=[];fb=[]
    for k in ctrl:
        r=R[k]
        for s in r["signals"][q]:
            fa.append(len(mea.paired_times(r["times"],*s["top"]))/r["duration"]); fb.append(len(mea.group_events(r["times"],s["electrodes"]))/r["duration"])
    print(" freq",np.mean(fa),np.std(fa,ddof=1),np.median(fa),np.mean(fb),np.std(fb,ddof=1),len(fa))
    # fig 2C
    for k,r in R.items():
        ix=mea.index_of(r); sh=[]
        for e in("H1","D6","D3","A6","J1","F9"):
            h=set()
            for s in r["signals"][q]:
                for a,b in s["pairs"]:
                    if ix[e] in(a,b): ia,ib=mea.pair_spikes(r,a,b); h.update(ia if a==ix[e] else ib)
            sh.append(round(100*len(h)/max(1,len(r["times"][ix[e]])),1))
        print("  2C",k,sh)
E
cat > f3.py <<'E'
from base import *
ctrl30=["demo2","avg1","T30","ttx0","h0","h6","h25"]+["d11","d13","d15","d17","d20","d21","d26"]
main=[];seen=set()
for k,(f,e,c,d) in mea.RECORDINGS.items():
    if (e,c) not in seen: seen.add((e,c)); main.append(k)
for k in("avg1","avg2"):
    r=R[k]; ix=mea.index_of(r)
    for lim in(800,200):
        v=r["named"]["D9","F9",lim,"filtered"]; a=mea.table(r,v); print(k,v["n"],"above",a.index[a.above].tolist(),"rule",a.spike.sum(),"others",(a.spike&~a.above).sum(),"map overlap",a.loc[mea.MAPS["3A"],"spike"].sum(), a.loc[mea.MAPS["3A"],["amp","t_fit"]].round(2).T.to_string())
        v=r["named"]["D9","F9",lim,"stored"]; a=mea.table(r,v); print("  stored above",a.index[a.above].tolist(),a.spike.sum())
for q in "ab":
    A=[];B=[];pos=[];vel=[];pool=[];corr=[]
    for k in main:
        r=R[k]
        for s in r["signals"][q]:
            t=mea.table(r,s["avg"]); A.append(t.above.sum()); B.append(t.spike.sum())
            if k in ctrl30:
                for tt in ["t_fit"]:
                    con=t.index[t.spike]
                    if len(con)<4: pos.append(np.nan);continue
                    i=t.loc[con,tt].idxmin(); o=[e for e in con if e!=i]; x=np.array([mea.distance(i,e) for e in o]); y=(t.loc[o,tt]-t.loc[i,tt]).values
                    f=stats.linregress(x,y); pos.append(f.slope); corr.append(f.rvalue); pool.append(np.c_[x,y])
    A=np.array(A);B=np.array(B);print(q,"above",A.mean(),A.std(ddof=1),"rule",B.mean(),B.std(ddof=1),"larger",(B>A).mean(),len(A))
    pos=np.array(pos);pos=pos[np.isfinite(pos)];P=np.vstack(pool);v=1e-3/pos
    print("  slopes>0",(pos>0).mean(),len(pos),"pooled",stats.linregress(P[:,0],P[:,1]),"v all",v.mean(),v.std(ddof=1),"v pos",v[pos>0].mean(),v[pos>0].std(ddof=1),"median",np.median(v[pos>0]),np.sort(v).round(2)[:5],np.sort(v).round(2)[-5:],"corr",np.median(corr))
    # detection
    rows=[]
    for k in main:
        r=R[k]
        for n,s in enumerate(r["signals"][q]):
            t=mea.table(r,s["avg"]); ref,test=s["top"]
            for e in np.where(t.spike)[0]:
                if e in(ref,test):
                    c=[(len(mea.pair_spikes(r,a,b)[0]),a,b) for a,b in s["pairs"] if e not in(a,b)]
                    if not c: continue
                    _,a,b=max(c)
                    ev=mea.paired_times(r["times"],a,b); exp=0 if False else (t.t_fit.iloc[e]-t.t_fit.iloc[a])/1e3
                else: ev=mea.paired_times(r["times"],ref,test); exp=(t.t_fit.iloc[e]-t.t_fit.iloc[ref])/1e3
                p=np.mean(np.abs(mea.nearest(r["times"][e],ev+exp))<mea.WIN) if len(r["times"][e]) else 0
                rows.append((k,n,t.amp.iloc[e]/t.thr.iloc[e],p,s["avg"]["n"]))
    D=pd.DataFrame(rows,columns="k n ratio p N".split()); print("  detect",len(D),stats.spearmanr(D.ratio,D.p),D.groupby(pd.cut(D.ratio,[0,.25,.5,.75,1,1.25,1.5,2,4,99])).p.agg(["median","count"]).round(3).T.to_string(),"below",D.p[D.ratio<1].median(),"above",D.p[D.ratio>=1].median())
E
cat > f6.py <<'E'
from base import *
C=["ttx0","ttx5","ttx10"]
for q in "ab":
    rows=[]
    for n,s in enumerate(R["ttx0"]["signals"][q]):
        c=mea.table(R["ttx0"],s["avg"])
        for name in("ttx0b","ttx5","ttx10"):
            t=mea.table(R[name],R[name]["follow"][s["top"]]); N=R[name]["follow"][s["top"]]["n"]
            for e in c.index[c.spike]: rows.append((n,e,bool(c.above[e]),name,c.amp[e],t.amp[e],N))
    D=pd.DataFrame(rows,columns="s e above cond c x N".split()); D["ratio"]=D.x/D.c; print(D.groupby("cond").N.agg(["min","median"]))
    for ab in(True,False):
        d=D[(D.above==ab)&(D.N>=12)]; w=d.pivot_table(index=["s","e"],columns="cond",values=["x","ratio"]).dropna(); c=d.drop_duplicates(["s","e"]).set_index(["s","e"]).c.loc[w.index]
        F=stats.f_oneway(c,w.x.ttx5,w.x.ttx10); print(q,"above" if ab else"below",len(w),"ratio",w.ratio.mean().round(3).to_dict(),w.ratio.std().round(2).to_dict(),"uV",c.mean().round(1),w.x.mean().round(1).to_dict(),"ANOVA",F, "ratioANOVA",stats.f_oneway(np.ones(len(w)),w.ratio.ttx5,w.ratio.ttx10).pvalue)
        import statsmodels.stats.anova as sa
        L=pd.concat([pd.DataFrame(dict(u=range(len(w)),c=i,y=np.asarray(y))) for i,y in enumerate((c,w.x.ttx5,w.x.ttx10))]); print("   RM",sa.AnovaRM(L,"y","u",["c"]).fit().anova_table.values)
    for name in("ttx0","ttx0b","ttx3","ttx5","ttx10"):
        r=R[name]; m=[np.median(np.diff(p))*1e3 for s in R["ttx0"]["signals"][q] if len(p:=mea.paired_times(r["times"],*s["top"]))>=3]; print("  isi",name,np.mean(m).round(1),np.std(m,ddof=1).round(1),np.median(m).round(1),len(m))
for name in("ttx0","ttx0b","ttx3","ttx5","ttx10"):
    r=R[name]; i=[np.diff(t)*1e3 for t in r["times"] if len(t)>1]; al=np.concatenate(i); mg=np.diff(np.sort(np.concatenate(r["times"])))
    print(name,"array pooled",np.median(al).round(1),"med of med",np.median([np.median(x) for x in i]).round(1),"n",len(al),"CV merged",(mg.std()/mg.mean()).round(2))
E
export PYTHONPATH=$TMPDIR; cd - >/dev/null
for f in f4 f2 f3 f6; do $TMPDIR/v/bin/python $TMPDIR/$f.py > $TMPDIR/$f.out 2>&1 & done; wait; cat $TMPDIR/f4.out; cat $TMPDIR/f6.out
```

**Agent calls Bash**

```bash
cat $TMPDIR/f2.out; cat $TMPDIR/f3.out
```

```
temp control constituents(b) ['A5', 'A6', 'A7', 'A8', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7', 'C8', 'C9', 'C10', 'D2', 'D3', 'D5', 'D6', 'D7', 'D8', 'D9', 'E3', 'E5', 'E6', 'E7', 'E8', 'E9', 'F6', 'F7', 'G5', 'G6', 'G7', 'G8', 'G9', 'G12', 'H3', 'H4', 'H5', 'H7', 'H8', 'H9', 'H10', 'J6', 'J7', 'J10', 'K7', 'L6'] map ['B7', 'C9', 'D6', 'D7', 'D8', 'E3', 'E5', 'E6', 'E8', 'F6', 'F7', 'G6', 'G8', 'G9', 'H4', 'H5', 'H7', 'H9', 'J6', 'J7']
          B7     C9     D6     D7     D8     E3     E5     E6     E8     F6     F7     G6     G8     G9     H4     H5     H7     H9     J6     J7
amp    23.77   4.98   5.42   5.46   6.23   9.75   5.05    4.4   1.96  66.18  21.76   5.21   1.89   1.83   2.56   5.18   2.96   3.75  12.27   5.82
t_fit    0.0   0.44   0.57   0.07   0.37   1.26   0.58   0.26   0.52   0.39   0.76    0.6   0.95   1.28   1.16   0.92   0.71   1.68   1.01   1.04
spike   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True   True
above   True  False  False  False  False  False  False  False  False   True   True  False  False  False  False  False  False  False  False  False
filtered T33 200 map t_fit m 0.145 se 0.004 r2 0.985 n 20 dv 17.0 origin 0.138
filtered T33 200 map t_sample m 0.14 se 0.011 r2 0.906 n 20 dv 16.3 origin 0.132
filtered T33 200 rule t_fit m 0.184 se 0.027 r2 0.481 n 51 dv 22.5 origin 0.164
filtered T33 200 rule t_sample m 0.184 se 0.029 r2 0.453 n 51 dv 22.5 origin 0.162
    F6 [np.float64(0.389), np.float64(0.4), np.float64(0.336), np.float64(0.35)]
filtered T36 200 map t_fit m 0.246 se 0.009 r2 0.977 n 20 dv 32.6 origin 0.24
filtered T36 200 map t_sample m 0.244 se 0.011 r2 0.967 n 20 dv 32.3 origin 0.236
filtered T36 200 rule t_fit m 0.206 se 0.046 r2 0.294 n 51 dv 26.0 origin 0.223
filtered T36 200 rule t_sample m 0.208 se 0.047 r2 0.287 n 51 dv 26.2 origin 0.224
    F6 [np.float64(0.389), np.float64(0.4), np.float64(0.294), np.
[... 113 more lines not kept]
```

```
/tmp/claude-1001/v/lib/python3.13/site-packages/scipy/stats/_axis_nan_policy.py:601: RuntimeWarning: Precision loss occurred in moment calculation due to catastrophic cancellation. This occurs when the data are nearly identical. Results may be unreliable.
  res = hypotest_fun_out(*samples, **kwds)
19 ['demo2', 'avg1', 'T30', 'T33', 'T36', 'ttx0', 'ttx3', 'ttx5', 'ttx10', 'h0', 'h6', 'h25', 'd11', 'd13', 'd15', 'd17', 'd20', 'd21', 'd26']
['demo2', 'avg1', 'T30', 'ttx0', 'h0', 'h6', 'h25', 'd11', 'd13', 'd15', 'd17', 'd20', 'd21', 'd26']
READ a all recs min 1 <2: 3 mean 4.11 2.56 elec 12.6 18.53 5.0 N 78 share 43.1140350877193 distinct 43.1140350877193
   variant three samples 4.052631578947368 12.766233766233766
   variant both polarities 4.0 14.302631578947368
 interval 0.06670922147212796 0.10813931245171232 904
 five 8 first largest 37.5 [3 3 0 2 0] mean [0.564 0.637 0.555 0.556 0.501] [0.389 0.359 0.244 0.295 0.29 ] F_onewayResult(statistic=np.float64(0.18472115392209482), pvalue=np.float64(0.94479603869815)) [1, 1, 1, 1]
  falls % 11.1103949004826 0.21543035284636858 6.195074377663645 6.262998535492093 0.12143942645267414 3.4922018615995976 recs {'ttx10': 3, 'T36': 1, 'ttx5': 1, 'd13': 1, 'd17': 1, 'd21': 1}
 reduction 58.36751000175788 14.452821654016613 [59.5 87.  50.1 54.9 65.5 57.8 54.  51.4 41.5 77.2 76.3 80.  24.4 60.3
 54.4 49.4 59.6 52.  53.9] variant 46.58388028819254 13.315886618031753
 four 6 [np.float64(33.33333333333333), np.float64(16.666666666666664), np.float64(16.666666666666664), np.float64(16.666666666666664)]
 freq 4.835010131712258 6.640689346323679 2.2 0.5328402566700441 1.1569764251103067 47
  2C demo2 [82.6, 91.6, 98.3, 0.0, 66.7, 99.5]
  2C demo3 [52.6, 76.9, 92.0, 0.0, 67.4, 70.3]
  2C demo4 [79.0, 84.1, 93.8, 0.0, 77.8, 94.7]
  2C avg1 [85.0, 0.0, 81.5, 94.4, 0.0, 98.6]
  2C avg2 [0.0, 0.0, 90.9, 94.6, 0.0, 96.2]
  2C T30 [93.1, 99.7, 81.1, 100.0, 5.4, 69.4]
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p="entries/tovar-2018/mea.py"; s=open(p).read()
s=s.replace('''    volt, conv = (rec["raw"], rec["conv"]) if raw else (rec["filt"], 1.0)
    avg, n = average(volt, conv, ev, limit)
    return dict(ref=ref, test=test, avg=avg.astype(np.float32), n=n, n_events=len(ev))
''','''    volt, conv = (rec["raw"], rec["conv"]) if raw else (rec["filt"], 1.0)
    avg, n = average(volt, conv, ev, limit)
    out = dict(ref=ref, test=test, avg=avg.astype(np.float32), n=n, n_events=len(ev))
    if not raw:  # peak times (ms) of the averages of the odd and the even events, a check of `table`
        half = [read_average(average(volt, conv, ev[:limit][k::2], limit)[0], rec["noise"], 1).t_fit.values
                for k in (0, 1)]
        out["split"] = np.abs(half[0] - half[1])
    return out
''')
s=s.replace('''    return read_average(a["avg"].astype(float), rec["noise"], a["n"]).set_index(pd.Index(rec["labels"]))
''','''    t = read_average(a["avg"].astype(float), rec["noise"], a["n"]).set_index(pd.Index(rec["labels"]))
    if "split" in a:  # variant of CONSTITUENTS (b): peak time equal to 0.1 ms in both halves of the events
        t["stable"] = t.spike & (a["split"] < 0.1)
    return t
''')
open(p,"w").write(s)
E
python3 $TMPDIR/patch.py
P=$TMPDIR/v/bin/python; ( $P $TMPDIR/runexp.py long & $P $TMPDIR/runexp.py ttx demo & wait ); ( $P $TMPDIR/runexp.py temp avg & $P $TMPDIR/runexp.py short & wait ); date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/g4.py <<'E'
from base import *
main=[];seen=set()
for k,(f,e,c,d) in mea.RECORDINGS.items():
    if (e,c) not in seen: seen.add((e,c)); main.append(k)
def slopes(ctrl,c,q,con="spike",idx="find",tt="t_fit",pairs=None):
    r0,r=R[ctrl],R[c]; out=[]
    if pairs is None: items=[(s["avg"],r["follow"][s["top"]] if c!=ctrl else s["avg"],r0["labels"][s["electrodes"][0]],[r0["labels"][e] for e in s["electrodes"]]) for s in r0["signals"][q]]
    else: items=[(r0["named"][a,b,200,"filtered"],r["named"][a,b,200,"filtered"],None,[a,b]) for a,b in pairs]
    for a0,a1,i,mem in items:
        if a1["n"]<12: out.append(np.nan); continue
        c0,t=mea.table(r0,a0),mea.table(r,a1)
        if con=="find": ok=[e for e in mem if c0.spike[e] and t.spike[e]]
        else: ok=c0.index[c0[con]&t[con]].tolist()
        if i is None: i=c0.loc[mem,tt].idxmin()
        if idx=="earliest": 
            if not ok: out.append(np.nan); continue
            i=c0.loc[ok,tt].idxmin()
        out.append(mea.latency_change(c0,t,i,ok,tt)["m"])
    return np.array(out)
P={"T30":("temp",["T33","T36"]),"ttx0":("ttx",["ttx0b","ttx3","ttx5","ttx10"])}
for ctrl,(e,cs) in P.items():
    allp=[mea.FIGURE_PAIR[e]]+mea.LISTED[e]
    for q,con,idx,pr in[("a","spike","find",None),("b","spike","find",None),("b","spike","earliest",None),("b","stable","find",None),("a","stable","find",None),("b","above","find",None),("b","find","find",None),("-","spike","x",allp),("-","stable","x",allp)]:
        o=[]
        for c in cs:
            m=slopes(ctrl,c,q,con,idx,pairs=pr); g=m[np.isfinite(m)]; o.append(f"{c}: {g.mean():.3f}±{g.std(ddof=1):.3f} med {np.median(g):.3f} n{len(g)}/{len(m)} dv{np.median(mea.speed_change(g)):.0f}/{mea.speed_change(g).mean():.0f}")
        print(e,q,con,idx,"listed" if pr else""," | ".join(o))
c30=["demo2","avg1","T30","ttx0","h0","h6","h25","d11","d13","d15","d17","d20","d21","d26"]
for q in "ab":
  for con in("spike","stable","above"):
    sl=[];pool=[];cor=[]
    for k in c30:
        r=R[k]
        for s in r["signals"][q]:
            t=mea.table(r,s["avg"]); i=r["labels"][s["electrodes"][0]]; o=[e for e in t.index[t[con]] if e!=i]
            if len(o)<3: continue
            x=np.array([mea.distance(i,e) for e in o]); y=(t.t_fit[o]-t.t_fit[i]).values
            if np.ptp(x)==0: continue
            f=stats.linregress(x,y); sl.append(f.slope); cor.append(f.rvalue); pool.append(np.c_[x,y])
    sl=np.array(sl);v=1e-3/sl;P_=np.vstack(pool); f=stats.linregress(P_); print(q,con,"n",len(sl),"pos",(sl>0).mean().round(3),"pool slope",f.slope,"r",f.rvalue.round(2),"v all",v.mean().round(2),"v pos",v[sl>0].mean().round(2),v[sl>0].std(ddof=1).round(2),"med",np.median(v[sl>0]).round(2),"cor",np.median(cor).round(2), "1/mean slope",1e-3/sl.mean())
for k in("ttx0","ttx0b","ttx3","ttx5","ttx10"):
    r=R[k]; ix=mea.index_of(r); m=[np.median(np.diff(mea.paired_times(r["times"],ix[a],ix[b])))*1e3 for a,b in [mea.FIGURE_PAIR["ttx"]]+mea.LISTED["ttx"]]; print("listed isi",k,np.mean(m).round(1),np.std(m,ddof=1).round(1),np.median(m).round(1))
E
cat > $TMPDIR/g7.py <<'E'
from base import *
H=["h0","h6","h25"]; key=("K5","H3",200,"filtered")
for v in("filtered","stored"):
    T_={k:mea.table(R[k],R[k]["named"]["K5","H3",200,v]) for k in H}
    m=mea.MAPS["7A"]; A=pd.DataFrame({k:T_[k].amp[m] for k in H}); A["chg"]=(A.h25-A.h0)/A.h0
    for k in H: A["pre_"+k]=T_[k].pre[m]; A["t_"+k]=T_[k].t_fit[m]; A["sp_"+k]=T_[k].spike[m]
    print(v,A.round(2).to_string())
    k5=max(abs(A.chg["K5"]),abs(A.chg["F3"])); print("stable",(A.chg.abs()<=k5).sum(),len(A))
    tn=T_["h25"].t_sample["H4"]-T_["h25"].t_sample["K5"]
    for k in H:
        r=R[k]; e=mea.index_of(r)["H4"]; a=R[k]["named"]["K5","H3",200,v]["avg"][e]; i=int(round((T_[k].t_sample["K5"]+tn)*20))+50; print(k,"H4 at neg time",a[i].round(2),"wave",a[40:75:1].round(1).tolist())
D=["d11","d13","d15","d17","d20","d21","d26"]
Td={k:mea.table(R[k],R[k]["named"]["D6","D5",200,"filtered"]) for k in D}
sets={k:set(Td[k].index[Td[k].spike]) for k in D}; st={k:set(Td[k].index[Td[k].stable]) for k in D}
print("count",{k:len(v) for k,v in sets.items()},"stable",{k:len(v) for k,v in st.items()})
for a,b in zip(D,D[1:]): print(a,b,"gain",len(sets[b]-sets[a]),"lost",len(sets[a]-sets[b]))
for k,mk in(("d11","7C 11"),("d17","7C 17"),("d26","7C 26")): print(k,"map overlap",len(sets[k]&set(mea.MAPS[mk])),len(mea.MAPS[mk]),"D6 first in map",Td[k].t_fit[mea.MAPS[mk]].sort_values().round(2).head(4).to_dict())
for k in D: t=Td[k]; s=t[t.spike].t_fit.sort_values(); print(k,"earliest",s.round(2).head(6).to_dict(),"stable earliest",t[t.stable].t_fit.sort_values().round(2).head(4).to_dict())
for k in D:
    t=Td[k]; rel=t.pre/t.amp; o=[e for e in t.index[t.spike] if e!="D6"]
    print(k,"D6 amp",t.amp["D6"].round(1),"rel pre",rel["D6"].round(3),"G8",rel["G8"].round(3),"med",rel[o].median().round(3),"trough-peak",(t.t_post["D6"]-t.t_sample["D6"]).round(3),"lat",{e:((t.t_fit[e]-t.t_fit["D6"]).round(3),bool(t.spike[e]),t.amp[e].round(1)) for e in("C8","D5","G8","F11")})
# lifetimes
S={}
for q in "ab":
    # reading b: same top pair
    seen={}
    for d,k in enumerate(D):
        for s in R[k]["signals"][q]: seen.setdefault(tuple(sorted(s["top"])),set()).add(d)
    nodes=[(d,n,s) for d,k in enumerate(D) for n,s in enumerate(R[k]["signals"][q])]
    par=list(range(len(nodes)))
    def root(i):
        while par[i]!=i: i=par[i]
        return i
    for i in range(len(nodes)):
        for j in range(i):
            if nodes[i][0]!=nodes[j][0] and nodes[i][2]["electrodes"][0]==nodes[j][2]["electrodes"][0] and set(nodes[i][2]["electrodes"][1:])&set(nodes[j][2]["electrodes"][1:]): par[root(i)]=root(j)
    comp={}
    for i,n in enumerate(nodes): comp.setdefault(root(i),set()).add(n[0])
    for nm,c in(("(a)",list(comp.values())),("(b)",list(seen.values()))):
        n=np.array([len(x) for x in c]); gap=[x for x in c if max(x)-min(x)+1!=len(x)]
        print("FIND",q,"match",nm,"N",len(n),"all",(n==7).sum(),(n==7).mean()*100,"one",(n==1).sum(),(n==1).mean()*100,"hist",np.bincount(n,minlength=8)[1:],"returns",len(gap))
E
cat > $TMPDIR/g5.py <<'E'
from base import *
import time; from concurrent.futures import ProcessPoolExecutor
def job(a):
    k,e=a; return a,mea.sort_units(R[k]["waves"][e])
if __name__=="__main__":
    ctrl=["demo2","avg1","T30","ttx0","h0","h6","h25","d11","d13","d15","d17","d20","d21","d26"]
    todo=[(k,e) for k in ctrl for e in R[k]["waves"]]; todo.sort(key=lambda a:-len(R[a[0]]["waves"][a[1]])); print(len(todo),[len(R[k]["waves"][e]) for k,e in todo[:8]]); t=time.time()
    with ProcessPoolExecutor(4) as p: U=dict(p.map(job,todo))
    print(time.time()-t); pickle.dump(U,open(T+"/U.pkl","wb"))
    for q in "ab":
        ra=[];rb=[]
        for k in ctrl:
            r=R[k]
            for s in r["signals"][q]:
                a,b=s["top"]; n=len(mea.paired_times(r["times"],a,b)); ua,ub=U[k,a],U[k,b]
                if n==0: continue
                best=0; ta,tb=r["times"][a],r["times"][b]
                for x in np.unique(ua[ua>=0]):
                    for y in np.unique(ub[ub>=0]): best=max(best,len(mea.paired_times([ta[ua==x],tb[ub==y]],0,1)))
                ra.append(best/n); rb.append(max([len(mea.paired_times([ta[ua==x],tb],0,1)) for x in np.unique(ua[ua>=0])]+[0])/n)
        ra=np.array(ra); rb=np.array(rb); print(q,len(ra),"both sorted >=.9:",100*(ra>=.9).mean(),"median",np.median(ra),"one sorted",100*(rb>=.9).mean())
E
P=$TMPDIR/v/bin/python; for f in g4 g7 g5; do $P $TMPDIR/$f.py > $TMPDIR/$f.out 2>&1 & done; wait; cat $TMPDIR/g4.out $TMPDIR/g5.out; cat $TMPDIR/g7.out
```

```
ttx 113 4.1
demo 63 4.1
long 184 6.1
temp 65 4.1
short 86 5.1
avg 41 4.1
Tue Dec 22 16:51:19 UTC 2026
```

```
temp a spike find  T33: 0.602±0.381 med 0.537 n9/9 dv102/133 | T36: 0.526±0.292 med 0.540 n9/9 dv105/-398
temp b spike find  T33: 0.472±0.320 med 0.452 n22/22 dv73/141 | T36: 0.477±0.240 med 0.441 n22/22 dv74/10
temp b spike earliest  T33: 0.472±0.320 med 0.452 n22/22 dv73/141 | T36: 0.477±0.240 med 0.441 n22/22 dv74/10
temp b stable find  T33: 0.163±0.074 med 0.138 n22/22 dv16/21 | T36: 0.296±0.118 med 0.245 n22/22 dv33/47
temp a stable find  T33: 0.271±0.256 med 0.150 n9/9 dv18/84 | T36: 0.465±0.321 med 0.396 n9/9 dv38/-4
temp b above find  T33: 0.141±0.019 med 0.141 n5/22 dv16/16 | T36: 0.289±0.060 med 0.253 n5/22 dv34/41
temp b find find  T33: 0.134±0.041 med 0.122 n10/22 dv14/16 | T36: 0.167±0.234 med 0.242 n10/22 dv32/25
temp - spike x listed T33: 0.530±0.445 med 0.440 n11/11 dv38/-15 | T36: 0.421±0.252 med 0.407 n11/11 dv37/-2406
temp - stable x listed T33: 0.144±0.015 med 0.141 n11/11 dv16/17 | T36: 0.319±0.123 med 0.253 n11/11 dv34/53
ttx a spike find  ttx0b: 0.010±0.015 med 0.006 n3/3 dv1/1 | ttx3: 1.171±1.512 med 0.918 n3/3 dv-17/316 | ttx5: 0.248±0.448 med 0.161 n3/3 dv19/94 | ttx10: 0.258±0.713 med 0.258 n2/3 dv151/151
ttx b spike find  ttx0b: 0.231±0.264 med 0.209 n15/15 dv26/127 | ttx3: 0.525±0.720 med 0.330 n15/15 dv32/134 | ttx5: 0.391±0.456 med 0.233 n15/15 dv29/174 | ttx10: 0.590±0.742 med 0.654 n14/15 dv90/1444
ttx b spike earliest  ttx0b: 0.231±0.264 med 0.209 n15/15 dv26/127 | ttx3: 0.525±0.720 med 0.330 n15/15 dv32/134 | ttx5: 0.391±0.456 med 0.233 n15/15 dv29/174 | ttx10: 0.590±0.742 med 0.654 n14/15 dv90/1444
ttx b stable find  ttx0b: 0.064±0.161 med 0.007 n15/15 dv1/12 | ttx3: 0.112±0.344 med -0.056 n15/15 dv-5/97 | ttx5: 0.020±0.380 med -0.156 n15/15 dv-13/39 | ttx10: -0.010±0.749 med -0.123 n14/15 dv-25/84
ttx a stable find  ttx0b: 0.016±0.010 med 0.016 n3/3 dv2/2 | ttx3: 0.515±1.156 med -0.102 n3/3 dv-17/-81 | ttx5: 0.304±0.897 med -0.154 n3/3 dv-21/-144 | ttx10: -0.303±0.041 med -0.303 n2/3 dv-23/-23
ttx b above find  ttx0b: -0.008±0.02
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/patch.py <<'E'
p="entries/tovar-2018/mea.py"; s=open(p).read()
s=s.replace('or experiment == "long"\n','or experiment in ("long", "short")\n')
s=s.replace('''def pair_average(rec, ref, test, limit=200, raw=False):
    """PAIR then AVERAGE on a loaded recording."""
    ev = paired_times(rec["times"], ref, test)
''','''def pair_average(rec, ref, test, limit=200, raw=False, last=False):
    """PAIR then AVERAGE on a loaded recording: the first `limit` events, or the last ones."""
    ev = paired_times(rec["times"], ref, test)
    if last:
        ev = ev[(ev > HALF / FS) & (ev < rec["duration"] - 2 * HALF / FS)][-limit:]
''')
s=s.replace('''    r["map_partner"] = {}
''','''    a, b = named[0][:2]
    r["named"][a, b, 200, "last"] = pair_average(r, ix[a], ix[b], 200, last=True)
    r["map_partner"] = {}
''')
open(p,"w").write(s)
g=open("/tmp/claude-1001/g4.py").read().replace("stats.linregress(P_)","stats.linregress(P_[:,0],P_[:,1])")
g=g.replace('out.append(mea.latency_change(c0,t,i,ok,tt)["m"])','''f=mea.latency_change(c0,t,i,ok,tt); out.append(stats.theilslopes(f["y"],f["x"])[0] if TS and len(ok)>2 else f["m"])''').replace('for ctrl,(e,cs) in P.items():','for TS in(False,True):\n for ctrl,(e,cs) in P.items():\n    print("Theil-Sen",TS)')
g=g.replace('for ctrl,(e,cs)','for ctrl,(e,cs)')
open("/tmp/claude-1001/g4.py","w").write(g)
E
python3 $TMPDIR/patch.py
P=$TMPDIR/v/bin/python; ( $P $TMPDIR/runexp.py short & $P $TMPDIR/runexp.py temp & wait )
for f in g4 g5; do $P $TMPDIR/$f.py > $TMPDIR/$f.out 2>&1 & done; wait; cat $TMPDIR/g4.out $TMPDIR/g5.out
cat > $TMPDIR/g8.py <<'E'
from base import *
D=["d11","d13","d15","d17","d20","d21","d26"]
r=R["T30"]; c=mea.table(r,r["named"]["B7","F6",200,"filtered"]); t=mea.table(r,r["named"]["B7","F6",200,"last"]); print("halves",{k:mea.latency_change(c,t,"B7",mea.MAPS["4A"][1:],k)["m"] for k in("t_fit","t_sample")})
for q in "ab":
    tops={tuple(sorted(s["top"])) for k in D for s in R[k]["signals"][q]}
    pres=np.array([[((R[k]["pairs"].a==a)&(R[k]["pairs"].b==b)).any() for k in D] for a,b in tops]); n=pres.sum(1)
    gap=[(''.join('1' if x else '0' for x in p)) for p in pres]; ret=sum('10' in g and '1' in g[g.index('10')+1:] for g in gap); print(q,len(n),np.bincount(n,minlength=8)[1:],"returns",ret)
import hashlib
st={k:x["check"]["start"] for k,x in R.items()}; print("dup starts",[(a,b) for a in st for b in st if a<b and np.array_equal(st[a],st[b])])
E
$P $TMPDIR/g8.py; date -u
```

```
temp 66 4.0
short 79 5.1
Theil-Sen False
temp a spike find  T33: 0.602±0.381 med 0.537 n9/9 dv102/133 | T36: 0.526±0.292 med 0.540 n9/9 dv105/-398
temp b spike find  T33: 0.472±0.320 med 0.452 n22/22 dv73/141 | T36: 0.477±0.240 med 0.441 n22/22 dv74/10
temp b spike earliest  T33: 0.472±0.320 med 0.452 n22/22 dv73/141 | T36: 0.477±0.240 med 0.441 n22/22 dv74/10
temp b stable find  T33: 0.163±0.074 med 0.138 n22/22 dv16/21 | T36: 0.296±0.118 med 0.245 n22/22 dv33/47
temp a stable find  T33: 0.271±0.256 med 0.150 n9/9 dv18/84 | T36: 0.465±0.321 med 0.396 n9/9 dv38/-4
temp b above find  T33: 0.141±0.019 med 0.141 n5/22 dv16/16 | T36: 0.289±0.060 med 0.253 n5/22 dv34/41
temp b find find  T33: 0.134±0.041 med 0.122 n10/22 dv14/16 | T36: 0.167±0.234 med 0.242 n10/22 dv32/25
temp - spike x listed T33: 0.530±0.445 med 0.440 n11/11 dv38/-15 | T36: 0.421±0.252 med 0.407 n11/11 dv37/-2406
temp - stable x listed T33: 0.144±0.015 med 0.141 n11/11 dv16/17 | T36: 0.319±0.123 med 0.253 n11/11 dv34/53
Theil-Sen False
ttx a spike find  ttx0b: 0.010±0.015 med 0.006 n3/3 dv1/1 | ttx3: 1.171±1.512 med 0.918 n3/3 dv-17/316 | ttx5: 0.248±0.448 med 0.161 n3/3 dv19/94 | ttx10: 0.258±0.713 med 0.258 n2/3 dv151/151
ttx b spike find  ttx0b: 0.231±0.264 med 0.209 n15/15 dv26/127 | ttx3: 0.525±0.720 med 0.330 n15/15 dv32/134 | ttx5: 0.391±0.456 med 0.233 n15/15 dv29/174 | ttx10: 0.590±0.742 med 0.654 n14/15 dv90/1444
ttx b spike earliest  ttx0b: 0.231±0.264 med 0.209 n15/15 dv26/127 | ttx3: 0.525±0.720 med 0.330 n15/15 dv32/134 | ttx5: 0.391±0.456 med 0.233 n15/15 dv29/174 | ttx10: 0.590±0.742 med 0.654 n14/15 dv90/1444
ttx b stable find  ttx0b: 0.064±0.161 med 0.007 n15/15 dv1/12 | ttx3: 0.112±0.344 med -0.056 n15/15 dv-5/97 | ttx5: 0.020±0.380 med -0.156 n15/15 dv-13/39 | ttx10: -0.010±0.749 med -0.123 n14/15 dv-25/84
ttx a stable find  ttx0b: 0.016±0.010 med 0.016 n3/3 dv2/2 | ttx3: 0.515±1.156 med -0.102 n3/3 dv-17/-81 | ttx5: 0.304±0.897 med -0.154 n3/3 dv-21/-144 | ttx10: -0.303±0.041 med -
[... 44 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz",
 "args": "three small static matplotlib figures in a notebook: averaged waveforms, latency-change scatter with fits, latency vs day lines"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/fadcb687c7bf6fae384943ba6afc4df0/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |


## User Request

three small static matplotlib figures in a notebook: averaged waveforms, latency-change scatter with fits, latency vs day lines

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(json.dumps(nb["metadata"])[:400])
for c in nb["cells"][:7]: print(c["cell_type"],c["metadata"],"".join(c["source"])[:1500]); print("---")
E
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; python3 - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json")); print(json.dumps(s["properties"]["findings"]["items"],indent=0)[:5000])
E
```

```
{"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}
markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

**Outside inputs.** The stimulus codes in the files have no names. The names come from the paper's
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/claude-1001/bundled-skills/2.1.354/fadcb687c7bf6fae384943ba6afc4df0/dataviz; grep -n -i -E "\| *(slot|[1-8]) *\||blue|text|grid|surface" $D/references/palette.md | head -40; cat > $TMPDIR/chk.py <<'E'
from base import *
prev=None
import datetime
r=R["avg1"]; ix=mea.index_of(r); print("C4,B4 spikes",len(r["times"][ix["C4"]]),len(r["times"][ix["B4"]]))
r=R["ttx0"]; ix=mea.index_of(r); print("G11,G10",len(r["times"][ix["G11"]]),len(r["times"][ix["G10"]]))
# which partner within range does C4 fire with
r=R["avg1"]; ix=mea.index_of(r)
print([(l,len(mea.paired_times(r["times"],ix["C4"],i))) for l,i in ix.items() if len(mea.paired_times(r["times"],ix["C4"],i))>100][:10])
E
$TMPDIR/v/bin/python $TMPDIR/chk.py; sed -n 1,45p papers/keys.yaml | head -5; grep -n "tests\|validate" README.md | head
```

```
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
50:dark surface, not a separate palette:
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
77:aqua, yellow, magenta) sit below 3:1 contrast on the light surface: the
[... 30 more lines not kept]
```

**Agent**

Now I'm writing the notebook. Code first, then conclusions from the executed outputs.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'PYEOF'
import nbformat, sys, os, yaml
from nbformat.v4 import new_notebook, new_markdown_cell as M, new_code_cell
exec(open(os.path.join(os.path.dirname(__file__), "results.py")).read())
claims = {c["id"]: c for c in yaml.safe_load(open("claims/tovar-2018.yaml"))["claims"]}
cells = []
def md(t): cells.append(M(t.strip("\n")))
def code(t, *tags):
    c = new_code_cell(t.strip("\n"))
    if tags: c.metadata["tags"] = list(tags)
    cells.append(c)
def claim(i, src, note=""):
    c = claims[i]
    md(f"### {i}\n\n> {c['statement']}\n\nSource: {c['source']}.\n\n{note}".strip())
    code(src, "claim:" + i)
    md("**Result: " + RESULT[i][0] + ".** " + RESULT[i][1])

rows = "\n".join(f"| {i} | {'blocked, ' + BLOCK[i][0] if i in BLOCK else 'tested'} |" for i in claims)
md(f"""
# Reproducing Tovar et al. (2018) from CRCNS hc-15

**Paper.** Tovar KR, Bridges DC, Wu B, Randall C, Audouard M, Jang J, Hansma PK, Kosik KS (2018). Action
potential propagation recorded from single axonal arbors using multielectrode arrays. *J Neurophysiol*
120:306-320. [doi:10.1152/jn.00659.2017](https://doi.org/10.1152/jn.00659.2017). The claims file was written
from the version of record.

**Dataset.** [CRCNS:hc-15](https://doi.org/10.6080/K0VT1Q8N), version `unversioned`. CRCNS data sets have no
versions and the paper cites none, so the files now in the public bucket (`hc-15/live/`) are the only
choice. Their MD5 sums, as the archive publishes them, are printed in the data check, so that a later
change can be seen.

**What it holds.** 23 recordings of 180 to 300 s from six arrays of cultured mouse hippocampal neurons, 120
electrodes at 20 kHz: the paper's example recordings. The other recordings behind its population numbers (up
to 75) are not in it.

**Method.** Names in capitals (DETECT, PAIR, GROUP, AVERAGE, CONSTITUENTS, FIND, SLOPE) are the shared steps
of the claims file; `mea.py` implements them and says where each parameter comes from. The paper found its
signals and judged averaged spikes by eye. The claims file gives readings for both (FIND a and b,
CONSTITUENTS a and b), and every one is run. Where the readings disagree and the criterion does not say that
either suffices, FIND (b) is adopted. Its signals have a mean of 3.3 electrodes, near the paper's 4.1 (Figure 2B),
while FIND (a) chains up to 88 electrodes into one signal, which no single neuron of the paper's Figure 2B
shows. For signals without a printed map CONSTITUENTS can only be (b). These are assumptions.

Nothing here draws random numbers.

| Claim | Status |
|---|---|
{rows}
""")
code('''
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.anova import AnovaRM

import mea

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
warnings.filterwarnings("ignore", category=RuntimeWarning)
BLUE, ORANGE, AQUA, YELLOW, INK, GRID = "#257de0", "#f47230", "#00b894", "#f2a600", "#191919", "#e7e7e7"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666",
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True})

started = time.time()
R = mea.run_all()
print(f"{len(R)} recordings of {mea.DATASET} reduced in {time.time() - started:.0f} s")

# One recording per culture and condition (criterion of fig2a-signals-per-recording): the first of each
UNIQUE = list(pd.DataFrame([(k, v[1], v[2]) for k, v in mea.RECORDINGS.items()],
                           columns=["name", "exp", "cond"]).groupby(["exp", "cond"], sort=False).name.first())
# without TTX and at 30 C
CONTROL = [k for k in UNIQUE if not ("TTX" in mea.RECORDINGS[k][2] or mea.RECORDINGS[k][2] in ("33 C", "36 C"))]
print("one per culture and condition:", len(UNIQUE), UNIQUE)
print("of these at 30 C without TTX: ", len(CONTROL), CONTROL)
''')
md("## Data check\n\nEach check of the files against their description is stated under its output.")
code('''
meta = {k: mea.metadata(k) for k in mea.RECORDINGS}
md5 = mea.checksums()
rows = []
for k, r in R.items():
    m = meta[k]
    rows.append(dict(name=k, file=m["file"].split("/")[1], culture=mea.RECORDINGS[k][1], cond=mea.RECORDINGS[k][2],
                     div=mea.RECORDINGS[k][3], electrodes=m["labels"], seconds=r["duration"], tick_us=m["tick_us"],
                     uV_per_count=round(m["uv_per_count"], 5), min_uV=round(r["check"]["count_min"] * r["conv"]),
                     max_uV=round(r["check"]["count_max"] * r["conv"]), railed=int(r["check"]["railed"].sum()),
                     flat=r["check"]["flat"], noise_uV=round(np.median(r["noise"]), 2),
                     active=sum(len(t) >= 15 for t in r["times"]), spikes=sum(map(len, r["times"]))))
print(pd.DataFrame(rows).to_string(index=False))
print("\\nMD5 sums published by the archive:")
for k in R:
    print(" ", md5["data/" + meta[k]["file"] + ".h5"], meta[k]["file"])
same = [(a, b) for a in R for b in R if a < b and R[a]["check"]["start"].tobytes() == R[b]["check"]["start"].tobytes()]
print("\\nPairs of recordings with the same first 0.1 s:", same)
''', "sanity")
md("""
All 23 files hold 120 labelled electrodes sampled every 50 us, last at least the 180 s of the description, and
have no flat electrode. Noise levels (median 2.7 to 5.4 uV) and voltages are of the size expected of such
arrays, so the conversion factor is consistent with microvolts. No two recordings share their first samples.
All electrodes of a file are rows of one array with one clock, so latencies need no alignment. The files carry
no temperature or TTX concentration; those come from the archive's description, and the slopes below are
consistent with them (faster at 33 and 36 C, slower in 3, 5 and 10 nM TTX).
""")
code('''
from collections import Counter
print("Array type named in the files:", Counter(m["array"] for m in meta.values()))
print("Data description and paper: 120MEA100/30iR-ITO, 100 um between electrodes")
print("Paper: F9 to D4 is 539 um; at 100 um pitch", round(mea.distance("F9", "D4"), 1), "um, at 200 um", round(2 * mea.distance("F9", "D4"), 1))
''', "finding-array-type")
md("""
Every file names a 200-um array, where the paper and the description state 100 um. The paper's own distances use
100 um, and so does this notebook. The voltages cannot settle the pitch; if it were 200 um, all distances and
velocities would double.
""")
code('''
for group in ("short", "long", "demo", "avg", "temp", "ttx"):
    k0 = next(k for k in R if mea.RECORDINGS[k][1] == group)
    for k in R:
        if mea.RECORDINGS[k][1] == group:
            h = (meta[k]["start"] - meta[k0]["start"]) / 1e7 / 3600
            print(f"{group:6s} {meta[k]['file'].split('/')[1]:26s} described as {mea.RECORDINGS[k][2]:9s} starts {h:7.2f} h ({h / 24:5.2f} d) after the first")
''', "finding-hour-25")
md("""
The recording described as hour 25 starts 15.0 h after the one described as hour 0, by the files' own start
times. The hour 6 file starts 6.05 h after it, as described. The long series has the described days. The paper
gives both numbers (a "25-h window", and H4 developing "over the course of 14 h"). Elapsed time is not used in
any test here, only order.
""")
code('''
r = R["demo4"]
rail = r["check"]["railed"]
print("Samples at the 16-bit limits, by electrode, in 2016_02_26_11316_0004:", {r["labels"][i]: int(rail[i]) for i in np.where(rail)[0]})
print("Such samples in the 22 other files:", sum(int(R[k]["check"]["railed"].sum()) for k in R if k != "demo4"))
''', "finding-railed")
code('''
for k in ("avg1", "avg2", "ttx0", "ttx0b"):
    ix = mea.index_of(R[k])
    for a, b in mea.LISTED[mea.RECORDINGS[k][1]]:
        n = R[k]["named"][a, b, 200, "filtered"]["n_events"]
        if n < 50:
            print(k, f"pair {a}, {b}: {n} co-occurrences;", {e: len(R[k]["times"][ix[e]]) for e in (a, b)}, "spikes")
print("\\nFile names of the long series in the archive:", [meta[k]["file"].split("/")[1] for k in R if k[0] == "d" and k[1:].isdigit()])
print("In the data description each of these ends in _0001")
''', "finding-description")
md("""
Two of the pairs the description lists as showing propagation signals have few co-occurring spikes here (C4 and
B4, G11 and G10), and it gives six files of the long series names they do not have.
""")
code('''
at30 = [k for k in R if mea.RECORDINGS[k][1] == "temp" and mea.RECORDINGS[k][2] == "30 C"]
print("Recordings of the temperature example at 30 C:", at30, "; the paper's Figure 4B compares two")
print("Temperatures present:", [mea.RECORDINGS[k][2] for k in R if mea.RECORDINGS[k][1] == "temp"], "; the paper: 30, 32, 34, 36, 38 C over several arrays")
print("TTX present:", [mea.RECORDINGS[k][2] for k in R if mea.RECORDINGS[k][1] == "ttx"], "; the paper adds 20 nM, and 6 nM with temperature")
print("Hours present for Figure 7B:", [mea.RECORDINGS[k][2] for k in R if mea.RECORDINGS[k][1] == "short"], "; the figure plots hourly values")
''', "finding-missing-recordings")

md("## The example of Figure 1\n\nThree consecutive recordings hold it. The paper does not say which one it used, so each is a reading.")
claim("fig1b-cooccurrence-count", '''
six = mea.MAPS["1A"]
DEMO = ("demo2", "demo3", "demo4")
G = {}
for k in DEMO:
    r, ix = R[k], mea.index_of(R[k])
    g = [ix[x] for x in six]
    G[k] = mea.group_events(r["times"], g)
    print(k, "(a) all six electrodes:", len(G[k]), " (b) F9 with F10:", len(mea.paired_times(r["times"], g[0], g[1])),
          " spikes per electrode:", dict(zip(six, [len(r["times"][e]) for e in g])))
    for label, t in r["variant"].items():
        print("     variant,", label + ":", "(a)", len(mea.group_events(t, g)), "(b)", len(mea.paired_times(t, g[0], g[1])))
print("needed: above 1700, or within 1530 to 1870; all records last 180 s")
''')
claim("fig1c-invariant-order", '''
for k in DEMO:
    o = np.argsort(G[k], axis=1)
    u, c = np.unique(o, axis=0, return_counts=True)
    top = np.argsort(-c)[:3]
    print(f"{k}: {len(o)} events; (a) full order {100 * (o == np.arange(6)).all(axis=1).mean():.1f}%; "
          f"(b) F9 first and D4 last {100 * ((o[:, 0] == 0) & (o[:, -1] == 5)).mean():.1f}%; "
          f"F9 first {100 * (o[:, 0] == 0).mean():.1f}%, D4 last {100 * (o[:, -1] == 5).mean():.1f}%")
    for j in top:
        print("     ", int(c[j]), " ".join(six[i] for i in u[j]))
''')
claim("fig1c-first-electrode-waveform", '''
for kind in ("filtered", "stored"):
    for k in DEMO:
        a = R[k]["named"]["F9", "F10", 200, kind]
        t = mea.table(R[k], a).loc[six]
        print(f"{k}, {kind} voltage, {a['n']} averaged")
        print(pd.DataFrame({"negative peak uV": t.amp, "positive before uV": t.pre, "relative": t.pre / t.amp}).round(3).T.to_string())
fig, ax = plt.subplots(1, 6, figsize=(11, 2.2), sharey=True)
a = R["demo4"]["named"]["F9", "F10", 200, "filtered"]["avg"]
x = np.arange(-50, 51) / 20
for p, e in zip(ax, six):
    p.plot(x, a[mea.index_of(R["demo4"])[e]], color=BLUE, lw=2)
    p.set_title(e, fontsize=9, color=INK)
    p.set_xlabel("ms from F9")
ax[0].set_ylabel("uV")
fig.suptitle("Average of 200 co-occurrences, third recording", fontsize=10)
fig.tight_layout()
plt.show()
print("plotted range (uV):", a[[mea.index_of(R["demo4"])[e] for e in six]].min().round(1), "to", a[[mea.index_of(R["demo4"])[e] for e in six]].max().round(1))
''')
claim("fig1c-f9-f10-offset", '''
for k in DEMO:
    r, ix = R[k], mea.index_of(R[k])
    ev = mea.paired_times(r["times"], ix["F9"], ix["F10"])
    d = 1000 * mea.nearest(r["times"][ix["F10"]], ev)
    t = mea.table(r, r["named"]["F9", "F10", 200, "filtered"])
    print(f"{k}: mean spike time difference {d.mean():.3f} ms (SD {d.std(ddof=1):.3f}, n {len(d)}); "
          f"averaged peaks {t.t_fit['F10'] - t.t_fit['F9']:.3f} (parabola), {t.t_sample['F10'] - t.t_sample['F9']:.2f} (sample)")
''')
claim("fig1d-latency-range", '''
LAT = {}
for k in DEMO:
    d = 1000 * (G[k][:, 1:] - G[k][:, :1])
    t = mea.table(R[k], R[k]["named"]["F9", "F10", 200, "filtered"])
    LAT[k] = d
    print(pd.DataFrame({"mean": d.mean(axis=0), "median": np.median(d, axis=0), "average": [t.t_fit[e] - t.t_fit["F9"] for e in six[1:]]},
                       index=six[1:]).round(3).T.rename_axis(k).to_string())
    print("   means rise in the paper's order:", bool((np.diff(d.mean(axis=0)) > 0).all()), "; medians:", bool((np.diff(np.median(d, axis=0)) > 0).all()))
''')
claim("fig1d-latency-cv", '''
for k in DEMO:
    r, ix = R[k], mea.index_of(R[k])
    cv = LAT[k].std(axis=0, ddof=1) / LAT[k].mean(axis=0)
    ev = mea.paired_times(r["times"], ix["F9"], ix["F10"])
    second = []
    for e in six[1:]:
        t = r["times"][ix[e]]
        j = np.searchsorted(t, ev)
        q = t[j[j < len(t)]] - ev[j < len(t)]
        q = q[q < 0.0025]
        second.append(q.std(ddof=1) / q.mean())
    inside = lambda v: int(((np.array(v) >= 0.0423) & (np.array(v) <= 0.088)).sum())
    print(k, "GROUP", dict(zip(six[1:], cv.round(3).tolist())), "inside:", inside(cv), "| PAIR", dict(zip(six[1:], np.round(second, 3).tolist())), "inside:", inside(second))
    iqr = (np.percentile(LAT[k], 75, axis=0) - np.percentile(LAT[k], 25, axis=0)) / 1.349 / np.median(LAT[k], axis=0)
    print("      variant, robust (interquartile range over 1.349, over the median):", iqr.round(3).tolist())
''')
claim("fig1d-next-occurrence-longer", '''
for k in DEMO:
    f9 = R[k]["times"][mea.index_of(R[k])["F9"]]
    a, b = [], []
    for j in range(1, 6):
        n = np.searchsorted(f9, G[k][:, j], side="right")
        gap = 1000 * (f9[n[n < len(f9)]] - G[k][n < len(f9), j])
        a.append(np.median(gap) / np.median(LAT[k][:, j - 1]))
        b.append(gap.min() / np.median(LAT[k][:, j - 1]))
    print(k, "(a) ratio of medians", dict(zip(six[1:], np.round(a, 1).tolist())), "| (b) shortest interval over median latency", np.round(b, 2).tolist())
''')
claim("fig1-example-velocity", '''
for k in DEMO:
    t = mea.table(R[k], R[k]["named"]["F9", "F10", 200, "filtered"])
    v = [LAT[k][:, 4].mean(), np.median(LAT[k][:, 4]), t.t_fit["D4"] - t.t_fit["F9"]]
    print(k, "velocity (m/s) from the mean, median and averaged latency:", [round(mea.distance("F9", "D4") / x / 1000, 3) for x in v])
''')

md("## Propagation signals in all recordings")
claim("propagation-signals-in-every-recording", '''
tab = pd.DataFrame({f"FIND {q}": {k: len(r["signals"][q]) for k, r in R.items()} for q in "ab"})
tab["pairs"] = [len(r["pairs"]) for r in R.values()]
tab["largest (a)"] = [max(len(s["electrodes"]) for s in r["signals"]["a"]) for r in R.values()]
tab["largest (b)"] = [max(len(s["electrodes"]) for s in r["signals"]["b"]) for r in R.values()]
print(tab.T.to_string())
for q in "ab":
    n = tab[f"FIND {q}"]
    print(f"FIND ({q}): fewest {n.min()}; recordings with fewer than two: {(n < 2).sum()}; with exactly one: {(n == 1).sum()}")
''')
claim("fig2a-signals-per-recording", '''
for q in "ab":
    n = np.array([len(R[k]["signals"][q]) for k in UNIQUE])
    print(f"FIND ({q}): mean {n.mean():.3f} (SD {n.std(ddof=1):.2f}) over {len(n)} recordings; allowed 4.1 to 10.9")
    by = pd.Series(n, index=[mea.RECORDINGS[k][1] for k in UNIQUE]).groupby(level=0).mean()
    print("     mean by array:", by.round(2).to_dict(), "; mean of arrays", round(by.mean(), 2), "; all 23 recordings", round(np.mean([len(r["signals"][q]) for r in R.values()]), 2))
    for label in R["demo2"]["variant"]:
        v = [len(mea.signals(mea.pair_table(R[k]["variant"][label]), R[k]["variant"][label], q)) for k in UNIQUE]
        print(f"     variant, {label}: {np.mean(v):.2f}")
''')
claim("fig2b-electrodes-per-signal", '''
for q in "ab":
    n = np.array([len(s["electrodes"]) for k in UNIQUE for s in R[k]["signals"][q]])
    print(f"FIND ({q}): mean {n.mean():.2f} (SD {n.std(ddof=1):.2f}), median {np.median(n):.0f}, {len(n)} signals, largest {n.max()}; counts of 2, 3, 4, 5, more:",
          [int((n == i).sum()) for i in (2, 3, 4, 5)] + [int((n > 5).sum())])
''')
claim("electrodes-affected-share", '''
for q in "ab":
    s = [[x["electrodes"] for x in R[k]["signals"][q]] for k in UNIQUE]
    share = 100 * np.mean([len(x) for x in s]) * np.mean([len(e) for x in s for e in x]) / 120
    distinct = [100 * len({e for y in x for e in y}) / 120 for x in s]
    print(f"FIND ({q}): signals times electrodes over 120 = {share:.1f}%; variant, distinct electrodes {np.mean(distinct):.1f}% (range {min(distinct):.1f} to {max(distinct):.1f})")
''')
claim("consecutive-electrode-interval", '''
for q in "ab":
    d = np.concatenate([np.diff(np.sort(s["lat"][np.isfinite(s["lat"])])) for k in UNIQUE for s in R[k]["signals"][q]])
    print(f"FIND ({q}): mean {d.mean():.3f} ms (SD {d.std(ddof=1):.3f}, n {len(d)} intervals), median {np.median(d):.3f}, largest {d.max():.2f}")
''')
FIVE = '''
def five(q):
    rows = []
    for k in UNIQUE:
        for s in R[k]["signals"][q]:
            if len(s["electrodes"]) == 5:
                a = mea.table(R[k], s["avg"]).amp.values[s["electrodes"]]
                rows.append([k, *(a / a.max())])
    return pd.DataFrame(rows, columns=["recording", 1, 2, 3, 4, 5])


FIVES = {q: five(q) for q in "ab"}
for q, f in FIVES.items():
    first = f[[1, 2, 3, 4, 5]].values.argmax(axis=1)
    print(f"FIND ({q}): {len(f)} groups; first electrode largest in {100 * (first == 0).mean():.1f}%; largest at position 1 to 5: {np.bincount(first, minlength=5).tolist()}; groups by recording {f.recording.value_counts().to_dict()}")
'''
claim("fig1e-first-electrode-largest", FIVE)
claim("fig1f-first-electrode-peak-scaled", '''
for q, f in FIVES.items():
    a = f[[1, 2, 3, 4, 5]].values
    F = stats.f_oneway(*a.T)
    p = [min(1, 4 * stats.ttest_ind(a[:, 0], a[:, j]).pvalue) for j in range(1, 5)]
    long = pd.DataFrame([(i, j, a[i, j]) for i in range(len(a)) for j in range(5)], columns=["g", "pos", "y"])
    rm = AnovaRM(long, "y", "g", within=["pos"]).fit().anova_table
    print(f"FIND ({q}): means {a.mean(axis=0).round(2).tolist()}, SDs {a.std(axis=0, ddof=1).round(2).tolist()}; ANOVA F {F.statistic:.2f}, p {F.pvalue:.2g}; "
          f"first against the others, corrected p {[float(f'{x:.2g}') for x in p]}; variant, repeated measures p {rm['Pr > F'].iloc[0]:.2g}")
''')
claim("fig1f-shallow-amplitude-decline", '''
for q, f in FIVES.items():
    m = f[[1, 2, 3, 4, 5]].mean().values
    d = np.array([m[4], m[1:].mean(), m[3:].mean()])
    print(f"FIND ({q}): fall to (a) fifth, (b) second to fifth, (c) fourth and fifth: relative {(100 * (1 - d / m[0])).round(1).tolist()}%, peak-scaled units {(100 * (m[0] - d)).round(1).tolist()}")
''')
claim("spike-count-reduction", '''
def removed(r, q):
    """Percent of spikes removed when each signal keeps its co-occurring spikes on one electrode."""
    gone = [set() for _ in r["times"]]
    for s in r["signals"][q]:
        ev = [(a, b, *mea.pair_spikes(r, a, b)) for a, b in s["pairs"]]
        hit = {e: sorted({i for a, b, ia, ib in ev for i in (ia if a == e else ib if b == e else ())}) for e in s["electrodes"]}
        amp = {e: abs(r["amps"][e][h].mean()) for e, h in hit.items() if h}
        keep = min((e for e in amp if amp[e] > 0.7 * max(amp.values())), key=lambda e: r["labels"][e])
        for e, h in hit.items():
            if e != keep:
                gone[e].update(h)
    return 100 * sum(map(len, gone)) / sum(map(len, r["times"]))


def removed_code(r):
    """The code's own pairwise tagging."""
    gone = [set() for _ in r["times"]]
    for a, b in r["pairs"][["a", "b"]].values:
        ia, ib = mea.pair_spikes(r, a, b)
        x, y = abs(r["amps"][a][ia].mean()), abs(r["amps"][b][ib].mean())
        if x > 0.7 * max(x, y):
            gone[b].update(ib)
        else:
            gone[a].update(ia)
    return 100 * sum(map(len, gone)) / sum(map(len, r["times"]))


red = pd.DataFrame({"FIND a": [removed(R[k], "a") for k in UNIQUE], "FIND b": [removed(R[k], "b") for k in UNIQUE],
                    "code, pairwise": [removed_code(R[k]) for k in UNIQUE]}, index=UNIQUE)
print(red.round(1).T.to_string())
print("mean", red.mean().round(1).to_dict(), "SD", red.std().round(1).to_dict(), "; allowed 22.0 to 60.4")
''')
claim("doubled-spacing", '''
col = "ABCDEFGHJKLM"
for q in "ab":
    four = [[R[k]["labels"][e] for e in s["electrodes"]] for k in UNIQUE for s in R[k]["signals"][q] if len(s["electrodes"]) == 4]
    off = {(i, j): 100 * np.mean([sum(col.index(e[0]) % 2 == i and int(e[1:]) % 2 == j for e in g) >= 2 for g in four]) for i in (0, 1) for j in (0, 1)}
    print(f"FIND ({q}): {len(four)} signals; (a) mean of offsets {np.mean(list(off.values())):.1f}%; (b) each offset {[round(v, 1) for v in off.values()]}; allowed 27.7 to 33.9")
''')
claim("fig2d-firing-frequency", '''
for q in "ab":
    f = pd.DataFrame([(k, len(mea.paired_times(R[k]["times"], *s["top"])) / R[k]["duration"], len(mea.group_events(R[k]["times"], s["electrodes"])) / R[k]["duration"])
                      for k in CONTROL for s in R[k]["signals"][q]], columns=["rec", "pair", "group"])
    for w in ("pair", "group"):
        print(f"FIND ({q}), {w}: mean {f[w].mean():.2f} Hz (SD {f[w].std():.2f}), median {f[w].median():.2f}, quartiles {f[w].quantile([.25, .75]).round(2).tolist()}, largest {f[w].max():.1f}, n {len(f)}")
''')
claim("fig2e-sorting-efficiency", '''
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

jobs = sorted(((k, e) for k in CONTROL for e in R[k]["waves"]), key=lambda j: -len(R[j[0]]["waves"][j[1]]))
t0 = time.time()
with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as pool:
    UNITS = dict(zip(jobs, pool.map(mea.sort_units, [R[k]["waves"][e] for k, e in jobs])))
print(f"{len(jobs)} electrodes sorted in {time.time() - t0:.0f} s; units per electrode, median {np.median([len(set(u[u >= 0])) for u in UNITS.values()]):.0f}")
for q in "ab":
    both, one = [], []
    for k in CONTROL:
        for s in R[k]["signals"][q]:
            a, b = s["top"]
            ta, tb, ua, ub = R[k]["times"][a], R[k]["times"][b], UNITS[k, a], UNITS[k, b]
            n = len(mea.paired_times([ta, tb], 0, 1))
            if n == 0:
                continue
            A = [ta[ua == u] for u in np.unique(ua[ua >= 0])]
            B = [tb[ub == u] for u in np.unique(ub[ub >= 0])]
            both.append(max([len(mea.paired_times([x, y], 0, 1)) for x in A for y in B] + [0]) / n)
            one.append(max([len(mea.paired_times([x, tb], 0, 1)) for x in A] + [0]) / n)
    print(f"FIND ({q}): {100 * (np.array(both) >= 0.9).mean():.1f}% of {len(both)} signals at 0.9 or more (median ratio {np.median(both):.2f}); variant, one electrode sorted {100 * (np.array(one) >= 0.9).mean():.1f}%")
''')

md("## Averaging")
claim("fig3a-cooccurrence-count", '''
for k in ("avg1", "avg2"):
    a = R[k]["named"]["D9", "F9", 800, "filtered"]
    print(k, "D9 with F9:", a["n_events"], "in", R[k]["duration"], "s")
''')
claim("fig3a-averaging-reveals-electrodes", '''
for k in ("avg1", "avg2"):
    for kind in ("filtered", "stored"):
        a = R[k]["named"]["D9", "F9", 800, kind]
        t = mea.table(R[k], a)
        print(f"{k}, {kind}, {a['n']} averaged: above threshold {t.index[t.above].tolist()}; others by rule (b) {int((t.spike & ~t.above).sum())}; of the 16 in the map {int(t.spike[mea.MAPS['3A']].sum())} pass")
        if kind == "filtered":
            print("     above threshold, peak over threshold:", (t.amp / t.thr)[t.above].round(2).to_dict())
            o = t[t.spike & ~t.index.isin(mea.MAPS["3A"])]
            print(f"     passing but not in the map: {len(o)}, median {o.amp.median():.2f} uV (map electrodes {t.amp[mea.MAPS['3A']].median():.2f}), {int((~o.stable).sum()) if 'stable' in o else '-'} with a peak time that differs by 0.1 ms or more between halves of the events")
''')
claim("averaging-expands-signals", '''
for q in "ab":
    n = pd.DataFrame([(k, t.above.sum(), t.spike.sum(), t.stable.sum()) for k in UNIQUE for s in R[k]["signals"][q] for t in [mea.table(R[k], s["avg"])]],
                     columns=["rec", "above", "rule", "stable"])
    print(f"FIND ({q}), {len(n)} signals: above threshold {n.above.mean():.2f} (SD {n.above.std():.2f}); after averaging {n.rule.mean():.1f} (SD {n.rule.std():.1f}), larger in {100 * (n.rule > n.above).mean():.1f}%; "
          f"variant, same peak time in both halves {n.stable.mean():.1f} (SD {n.stable.std():.1f})")
print("allowed: 1.8 to 5.0 and 9.2 to 27.6")
''')
claim("fig3c-latency-grows-with-distance", '''
def distance_fits(q, con="spike", index="signal"):
    rows, pool = [], []
    for k in CONTROL:
        for s in R[k]["signals"][q]:
            t = mea.table(R[k], s["avg"])
            e = t.index[t[con]]
            i = R[k]["labels"][s["electrodes"][0]] if index == "signal" or len(e) == 0 else t.t_fit[e].idxmin()
            e = [x for x in e if x != i]
            x = np.array([mea.distance(i, y) for y in e])
            if len(e) < 3 or np.ptp(x) == 0:
                continue
            y = (t.t_fit[e] - t.t_fit[i]).values
            f = stats.linregress(x, y)
            rows.append((k, f.slope, f.rvalue))
            pool.append(np.c_[x, y])
    return pd.DataFrame(rows, columns=["rec", "slope", "r"]), np.vstack(pool)


FITS = {}
for q in "ab":
    for con, index in (("spike", "signal"), ("spike", "earliest"), ("stable", "signal"), ("above", "signal")):
        f, p = FITS[q, con, index] = distance_fits(q, con, index)
        g = stats.linregress(p[:, 0], p[:, 1])
        print(f"FIND ({q}), {'main' if (con, index) == ('spike', 'signal') else 'variant'}: electrodes '{con}', index '{index}': slope positive in {100 * (f.slope > 0).mean():.1f}% of {len(f)} signals (median r {f.r.median():.2f}); "
              f"pooled slope {1000 * g.slope:.3f} ms/mm, r {g.rvalue:.2f}, n {len(p)}, p {g.pvalue:.2g}")
''', "`spike` is CONSTITUENTS (b). `stable` adds that the peak time agrees to 0.1 ms between the averages of odd and even events; `above` keeps superthreshold electrodes. The index is the signal's first electrode in FIND, or as a variant the earliest peak of all constituents.")
claim("fig3c-mean-velocity", '''
for key, (f, _) in FITS.items():
    v = 1e-3 / f.slope
    w = v[f.slope > 0]
    print(f"FIND ({key[0]}), '{key[1]}', index '{key[2]}': (a) all {v.mean():.2f} m/s (SD {v.std():.2f}, n {len(v)}); (b) positive slopes {w.mean():.2f} (SD {w.std():.2f}, n {len(w)}), median {w.median():.2f}")
print("allowed: 0.31 to 0.87")
''')
claim("detection-falls-with-amplitude", '''
def detection(q):
    rows = []
    for k in UNIQUE:
        r = R[k]
        for s in r["signals"][q]:
            t = mea.table(r, s["avg"])
            for e in np.where(t.spike)[0]:
                a, b = s["top"]
                if e in (a, b):  # the two other electrodes with most co-occurrences
                    c = [(len(mea.pair_spikes(r, x, y)[0]), x, y) for x, y in s["pairs"] if e not in (x, y)]
                    if not c:
                        continue
                    _, a, b = max(c)
                ev = mea.paired_times(r["times"], a, b)
                if len(ev) < 12:
                    continue
                late = (t.t_fit.iloc[e] - t.t_fit.iloc[a]) / 1000
                hit = np.abs(mea.nearest(r["times"][e], ev + late)) < mea.WIN
                rows.append((k, t.amp.iloc[e] / t.thr.iloc[e], hit.mean()))
    return pd.DataFrame(rows, columns=["rec", "ratio", "p"])


for q in "ab":
    d = detection(q)
    rho = stats.spearmanr(d.ratio, d.p)
    print(f"FIND ({q}): {len(d)} electrodes, Spearman rho {rho.statistic:.2f}, p {rho.pvalue:.2g}; median probability below threshold {d.p[d.ratio < 1].median():.3f}, above {d.p[d.ratio >= 1].median():.3f}")
    print(d.groupby(pd.cut(d.ratio, [0, .25, .5, .75, 1, 1.25, 1.5, 2, 100]), observed=True).p.agg(["median", "count"]).round(3).T.to_string())
    print("     rho by recording:", d.groupby("rec")[["ratio", "p"]].apply(lambda g: stats.spearmanr(g.ratio, g.p).statistic).round(2).to_dict())
''', "An electrode counts as detected when it has a spike within 0.7 ms (PAIR) of its averaged peak time. Pairs with fewer than 12 events (the code's minimum) are left out.")

md("## Temperature")
claim("fig4b-temperature-example", '''
def example(control, conditions, exp, mapkey, kinds=("filtered", "stored")):
    a, b = mea.FIGURE_PAIR[exp]
    rows = []
    for kind in kinds:
        key = (a, b, 200, kind)
        c0 = mea.table(R[control], R[control]["named"][key])
        for c in conditions:
            t = mea.table(R[c], R[c]["named"][key])
            for reading, e in (("a, map", mea.MAPS[mapkey][1:]), ("b, rule", c0.index[c0.spike & t.spike].tolist())):
                for peak in ("t_fit", "t_sample"):
                    f = mea.latency_change(c0, t, a, e, peak)
                    o = mea.latency_change(c0, t, a, e, peak, origin=True)
                    rows.append((kind, c, reading, peak[2:], R[c]["named"][key]["n"], f["n"], f["m"], f["se"], f["r2"], mea.speed_change(f["m"]), o["m"]))
    return pd.DataFrame(rows, columns=["voltage", "cond", "constituents", "peak", "averaged", "electrodes", "m", "se", "r2", "velocity %", "m, origin"]).round(3)


EX_T = example("T30", ["T33", "T36"], "temp", "4A")
print(EX_T.to_string(index=False))
print("most co-occurring map electrode with B7:", R["T30"]["map_partner"]["B7"], "(the same pair)")
c0 = mea.table(R["T30"], R["T30"]["named"]["B7", "F6", 200, "filtered"])
fig, ax = plt.subplots(figsize=(5, 3.4))
for c, color, name in (("T33", BLUE, "33 C"), ("T36", ORANGE, "36 C")):
    f = mea.latency_change(c0, mea.table(R[c], R[c]["named"]["B7", "F6", 200, "filtered"]), "B7", mea.MAPS["4A"][1:])
    xx = np.array([0, f["x"].max()])
    b0 = f["y"].mean() - f["m"] * f["x"].mean()
    ax.plot(xx, b0 + f["m"] * xx, color=color, lw=2)
    ax.plot(f["x"], f["y"], "o", ms=7, color=color, mec="white", mew=1, label=f"{name}, m = {f['m']:.3f}")
    print(name, "plotted ranges (ms): x", f["x"].min().round(2), "to", f["x"].max().round(2), ", y", f["y"].min().round(3), "to", f["y"].max().round(3))
ax.set(xlabel="latency from B7 at 30 C (ms)", ylabel="latency change (ms)", title="Figure 4B from the deposited recordings")
ax.legend(frameon=False)
plt.show()
''')
claim("fig4b-linear-fits", '''
print(EX_T[["voltage", "cond", "constituents", "peak", "electrodes", "r2"]].to_string(index=False))
''')
POP = '''
def population(control, conditions, source, con="spike", robust=False):
    """Slopes (SLOPE) of every signal of the control in each condition. source: FIND 'a', 'b', or 'listed'
    (the figure's pair and those of the archive's description)."""
    r0, exp = R[control], mea.RECORDINGS[control][1]
    out = {}
    for c in conditions:
        r, ms = R[c], []
        if source == "listed":
            items = [((a, b), r0["named"][a, b, 200, "filtered"], r["named"][a, b, 200, "filtered"]) for a, b in [mea.FIGURE_PAIR[exp]] + mea.LISTED[exp]]
        else:
            items = [([r0["labels"][e] for e in s["electrodes"]], s["avg"], r["follow"][s["top"]]) for s in r0["signals"][source]]
        for members, a0, a1 in items:
            if a1["n"] < 12:
                ms.append(np.nan)
                continue
            c0, t = mea.table(r0, a0), mea.table(r, a1)
            f = mea.latency_change(c0, t, members[0], c0.index[c0[con] & t[con]].tolist())
            ms.append(stats.theilslopes(f["y"], f["x"])[0] if robust and np.isfinite(f["m"]) else f["m"])
        out[c] = np.array(ms, float)
    return pd.DataFrame(out)


VARIANTS = [("a", "spike", False), ("b", "spike", False), ("b", "stable", False), ("b", "above", False), ("b", "spike", True), ("listed", "stable", False), ("listed", "stable", True)]
'''
claim("fig4c-five-percent-per-degree", POP + '''
for v in VARIANTS:
    m = population("T30", ["T33", "T36"], *v).dropna()
    line = f"signals {v[0]}, electrodes '{v[1]}'{', Theil-Sen' if v[2] else ''}: n {len(m)}, slopes {m.mean().round(3).tolist()} (SD {m.std().round(3).tolist()}, median {m.median().round(3).tolist()})"
    for how, pct in (("mean of percents", mea.speed_change(m).mean()), ("percent of mean slope", mea.speed_change(m.mean()))):
        y = np.r_[0, pct.values]
        f = stats.linregress([30, 33, 36], y)
        g = np.polyfit([33, 36], pct.values, 1)[0]
        line += f"\\n      {how}: {pct.round(1).tolist()}%, {f.slope:.2f}% per C (r2 {f.rvalue**2:.3f}); without the 30 C point {g:.2f}"
    print(line)
print("allowed: 4.68 to 5.72, r2 at least 0.98; the first two lines are the readings of the criterion")
''', "The main result uses FIND (a) or (b) with CONSTITUENTS (b), as the criterion says. The other lines are variants. A signal is left out of a condition when its pair co-occurs fewer than 12 times there.")

md("## TTX")
claim("fig6de-ttx-example", '''
EX_X = example("ttx0", ["ttx0b", "ttx3", "ttx5", "ttx10"], "ttx", "6D")
print(EX_X.to_string(index=False))
for c in ("ttx0", "ttx0b", "ttx3", "ttx5", "ttx10"):
    a = R[c]["named"]["G5", "H4", 200, "filtered"]
    t = mea.table(R[c], a)
    print(f"{c}: G5 to F8 {t.t_fit['F8'] - t.t_fit['G5']:.3f} ms (sample {t.t_sample['F8'] - t.t_sample['G5']:.2f}); {a['n']} averaged of {a['n_events']} events")
''')
claim("fig6f-ttx-slows-propagation", '''
TTX = ["ttx0b", "ttx3", "ttx5", "ttx10"]
for v in VARIANTS:
    m = population("ttx0", TTX, *v)
    print(f"signals {v[0]}, electrodes '{v[1]}'{', Theil-Sen' if v[2] else ''}: n {m.notna().sum().tolist()} of {len(m)}; mean {m.mean().round(3).tolist()}, SD {m.std().round(3).tolist()}, median {m.median().round(3).tolist()}")
    if v[:2] == ("b", "spike") and not v[2]:
        w = m.dropna()
        p = [min(1, 3 * stats.ttest_ind(w.ttx0b, w[c]).pvalue) for c in TTX[1:]]
        print("      percent from the mean slopes:", mea.speed_change(m.mean()).round(1).tolist(), f"; ANOVA p {stats.f_oneway(*w.values.T).pvalue:.2g}; each against control, corrected p", np.round(p, 3).tolist())
print("paper: 0.01, -0.14, -0.21, -0.39; the first two lines are the readings of the criterion")
''')
claim("fig6c-ttx-amplitude-unchanged", '''
for q in "ab":
    rows = []
    for n, s in enumerate(R["ttx0"]["signals"][q]):
        c = mea.table(R["ttx0"], s["avg"])
        got = {k: R[k]["follow"][s["top"]] for k in ("ttx5", "ttx10")}
        if min(g["n"] for g in got.values()) < 12:
            continue
        t = {k: mea.table(R[k], g) for k, g in got.items()}
        rows += [(n, e, bool(c.above[e]), c.amp[e], t["ttx5"].amp[e], t["ttx10"].amp[e]) for e in c.index[c.spike]]
    d = pd.DataFrame(rows, columns=["signal", "electrode", "above", "control", "nM5", "nM10"])
    print(f"FIND ({q}): {d.signal.nunique()} of {len(R['ttx0']['signals'][q])} signals with 12 or more events in both")
    for above, g in d.groupby("above"):
        u = g[["control", "nM5", "nM10"]].reset_index(drop=True)
        ratio = u.div(u.control, axis=0)
        long = u.reset_index().melt(id_vars="index", var_name="cond", value_name="y")
        rm = AnovaRM(long, "y", "index", within=["cond"]).fit().anova_table["Pr > F"].iloc[0]
        print(f"   {'super' if above else 'sub'}threshold, n {len(u)}: ratio in 5 nM {ratio.nM5.mean():.3f} (SD {ratio.nM5.std():.2f}), in 10 nM {ratio.nM10.mean():.3f} (SD {ratio.nM10.std():.2f}); "
              f"uV {u.mean().round(1).tolist()}; ANOVA p {stats.f_oneway(*u.values.T).pvalue:.2f}; variants: repeated p {rm:.2f}, on ratios p {stats.f_oneway(*ratio.values.T).pvalue:.3f}")
''')
claim("ttx-array-isi", '''
for k in ("ttx0", "ttx0b", "ttx3", "ttx5", "ttx10"):
    isi = [1000 * np.diff(t) for t in R[k]["times"] if len(t) > 1]
    print(f"{k} ({mea.RECORDINGS[k][2]}): (a) pooled {np.median(np.concatenate(isi)):.1f} ms (n {sum(map(len, isi))}); (b) median of the electrodes' medians {np.median([np.median(i) for i in isi]):.1f} ms ({len(isi)} electrodes)")
''')
claim("ttx-single-neuron-isi", '''
ISI = {}
for source in ("a", "b", "listed"):
    ix = mea.index_of(R["ttx0"])
    tops = [s["top"] for s in R["ttx0"]["signals"][source]] if source != "listed" else [(ix[a], ix[b]) for a, b in [mea.FIGURE_PAIR["ttx"]] + mea.LISTED["ttx"]]
    for k in ("ttx0", "ttx0b", "ttx3", "ttx5", "ttx10"):
        m = [1000 * np.median(np.diff(e)) for a, b in tops for e in [mea.paired_times(R[k]["times"], a, b)] if len(e) > 2]
        print(f"signals {source}, {k}: average median interval {np.mean(m):.1f} ms (SD {np.std(m, ddof=1):.1f}), median {np.median(m):.1f}, n {len(m)}")
''')

md("## Hours to weeks")
claim("fig7b-stable-electrodes", '''
HOURS = ["h0", "h6", "h25"]
S7 = {kind: {k: mea.table(R[k], R[k]["named"]["K5", "H3", 200, kind]) for k in HOURS} for kind in ("filtered", "stored")}
for kind, t in S7.items():
    a = pd.DataFrame({k: t[k].amp[mea.MAPS["7A"]] for k in HOURS})
    a["change %"] = 100 * (a.h25 / a.h0 - 1)
    bound = a["change %"][["K5", "F3"]].abs().max()
    print(kind, "voltage, amplitude (uV)")
    print(a.round(2).T.to_string())
    print(f"largest change of K5 and F3 {bound:.1f}%; electrodes within it {int((a['change %'].abs() <= bound).sum())} of {len(a)}; within 20% {int((a['change %'].abs() <= 20).sum())}, within 35% {int((a['change %'].abs() <= 35).sum())}")
print("events averaged:", {k: R[k]["named"]["K5", "H3", 200, "filtered"]["n"] for k in HOURS})
''')
claim("fig7b-emergence-and-elimination", '''
for kind, t in S7.items():
    late = t["h25"].t_sample["H4"] - t["h25"].t_sample["K5"]
    at = [float(R[k]["named"]["K5", "H3", 200, kind]["avg"][mea.index_of(R[k])["H4"], 50 + int(round(20 * (t[k].t_sample["K5"] + late)))]) for k in HOURS]
    print(f"{kind}: H4 voltage {late:.2f} ms after K5 at hours 0, 6, 25: {np.round(at, 2).tolist()} uV; E2 negative peak {[round(t[k].amp['E2'], 2) for k in HOURS]}; second reading, H4's own negative peak {[round(t[k].amp['H4'], 2) for k in HOURS]} at {[round(t[k].t_sample['H4'], 2) for k in HOURS]} ms")
''')
claim("fig7b-components-differ", '''
for kind, t in S7.items():
    for e in ("E2", "H4"):
        p, n = t["h25"].pre[e] / t["h0"].pre[e] - 1, t["h25"].amp[e] / t["h0"].amp[e] - 1
        print(f"{kind} {e}: positive {t['h0'].pre[e]:.2f} to {t['h25'].pre[e]:.2f} uV ({100 * p:+.1f}%), negative {t['h0'].amp[e]:.2f} to {t['h25'].amp[e]:.2f} ({100 * n:+.1f}%), difference {100 * abs(p - n):.1f} points")
''')
claim("fig7e-expansion-contraction", '''
DAYS = ["d11", "d13", "d15", "d17", "d20", "d21", "d26"]
S15 = {k: mea.table(R[k], R[k]["named"]["D6", "D5", 200, "filtered"]) for k in DAYS}
sets = {k: set(t.index[t.spike]) for k, t in S15.items()}
print("events averaged:", {k: R[k]["named"]["D6", "D5", 200, "filtered"]["n"] for k in DAYS})
print("electrodes:", {k: len(v) for k, v in sets.items()}, "; paper's plot, about 12, 22, 27, 31, 37, 38, 27")
print("variants: same peak time in both halves", {k: int(t.stable.sum()) for k, t in S15.items()})
print("          100 averaged", {k: int(mea.table(R[k], R[k]["named"]["D6", "D5", 100, "filtered"]).spike.sum()) for k in DAYS})
for floor in (2, 3, 5):
    print(f"          passing and at least {floor} uV", {k: int((t.spike & (t.amp >= floor)).sum()) for k, t in S15.items()})
for a, b in zip(DAYS, DAYS[1:]):
    print(f"{a} to {b}: gained {len(sets[b] - sets[a])}, lost {len(sets[a] - sets[b])}")
for k, m in (("d11", "7C 11"), ("d17", "7C 17"), ("d26", "7C 26")):
    print(k, "of the", len(mea.MAPS[m]), "electrodes in the paper's map", len(sets[k] & set(mea.MAPS[m])), "pass")
''')
claim("fig7c-d6-always-first", '''
for k, m in (("d11", "7C 11"), ("d17", "7C 17"), ("d26", "7C 26")):
    print(k, "(a) map electrodes, earliest:", S15[k].t_fit[mea.MAPS[m]].nsmallest(3).round(3).to_dict())
for k in DAYS:
    t = S15[k][S15[k].spike]
    before = t[t.t_fit < t.t_fit["D6"]]
    print(k, "(b) rule, before D6:", {e: (round(before.t_fit[e], 2), round(before.amp[e], 1)) for e in before.index}, "(ms, uV)")
''')
claim("fig7d-d6-amplitude-increase", '''
rows = []
for k in DAYS:
    t = S15[k]
    rel = t.pre / t.amp
    rows.append((k, t.amp["D6"], rel["D6"], rel["G8"], rel[t.spike & (t.index != "D6")].median()))
print(pd.DataFrame(rows, columns=["day", "D6 negative peak uV", "positive before, relative: D6", "G8", "median of the others"]).round(3).to_string(index=False))
''')
claim("fig7g-d6-spike-narrows", '''
print("D6, negative to following positive peak (ms):", {k: round(t.t_post["D6"] - t.t_sample["D6"], 2) for k, t in S15.items()})
''')
claim("fig7h-latency-falls-then-rises", '''
L = pd.DataFrame({e: {k: t.t_fit[e] - t.t_fit["D6"] for k, t in S15.items()} for e in ("C8", "D5", "G8", "F11")})
P = pd.DataFrame({e: {k: bool(t.spike[e]) for k, t in S15.items()} for e in L})
print(L.round(3).T.to_string())
print("with a spike in the average:", {e: P.index[P[e]].tolist() for e in P if not P[e].all()} or "all")
for e in ("C8", "D5", "G8"):
    print(e, f"17 below 11 DIV: {L[e].d17 < L[e].d11}; 26 above 17 DIV: {L[e].d26 > L[e].d17}; highest after 17 DIV {L[e][['d20', 'd21', 'd26']].max():.3f}; 26 minus 11 DIV {L[e].d26 - L[e].d11:+.3f}")
fig, ax = plt.subplots(figsize=(5.4, 3.4))
x = [mea.RECORDINGS[k][3] for k in DAYS]
for e, color in zip(L, (BLUE, ORANGE, AQUA, YELLOW)):
    y = L[e].where(P[e])
    ax.plot(x, y, "-o", color=color, lw=2, ms=6, label=e)
    ax.annotate(e, (x[-1], y.iloc[-1]), xytext=(6, -3), textcoords="offset points", fontsize=9, color=INK)
ax.set(xlabel="days in vitro", ylabel="latency from D6 (ms)", ylim=(0, 1), title="Figure 7H from the deposited recordings")
ax.legend(frameon=False, fontsize=8, ncol=4, loc="upper center")
plt.show()
''')
claim("fig7h-f11-stable", '''
for name, days in (("days with a spike at F11", [k for k in DAYS if P.F11[k]]), ("after 17 DIV", ["d20", "d21", "d26"]), ("17 DIV on", ["d17", "d20", "d21", "d26"])):
    x = L.loc[days]
    print(name, days, "relative range:", ((x.max() - x.min()) / x.mean()).round(3).to_dict())
print("C8, D5 and G8 over all seven days:", ((L.max() - L.min()) / L.mean())[["C8", "D5", "G8"]].round(3).to_dict())
''')
claim("fig7f-signal-lifetimes", '''
def lifetimes(q, match):
    """Sets of day numbers on which each distinct signal is found."""
    nodes = [(d, s) for d, k in enumerate(DAYS) for s in R[k]["signals"][q]]
    group = list(range(len(nodes)))
    for i in range(len(nodes)):
        for j in range(i):
            (di, a), (dj, b) = nodes[i], nodes[j]
            if match == "a":  # same index electrode and at least one other
                same = a["electrodes"][0] == b["electrodes"][0] and set(a["electrodes"][1:]) & set(b["electrodes"][1:])
            else:  # same two electrodes with most co-occurrences
                same = set(a["top"]) == set(b["top"])
            if di != dj and same:
                old, new = group[i], group[j]
                group = [new if g == old else g for g in group]
    out = {}
    for (d, _), g in zip(nodes, group):
        out.setdefault(g, set()).add(d)
    return list(out.values())


LIFE = {(q, m): lifetimes(q, m) for q in "ab" for m in "ab"}
for (q, m), life in LIFE.items():
    n = np.array([len(x) for x in life])
    print(f"FIND ({q}), match ({m}): {len(n)} signals; on 1 to 7 days {np.bincount(n, minlength=8)[1:].tolist()}; all seven {100 * (n == 7).mean():.1f}%, one day {100 * (n == 1).mean():.1f}%")
TOPS = {q: sorted({tuple(sorted(s["top"])) for k in DAYS for s in R[k]["signals"][q]}) for q in "ab"}
SEEN = {q: np.array([[bool(((R[k]["pairs"].a == a) & (R[k]["pairs"].b == b)).any()) for k in DAYS] for a, b in TOPS[q]]) for q in "ab"}
for q in "ab":
    n = SEEN[q].sum(axis=1)
    print(f"variant, is the top pair a FIND pair on each day ({q}): on 1 to 7 days {np.bincount(n, minlength=8)[1:].tolist()} of {len(n)}")
print("D6 with D5, co-occurrences by day:", [R[k]["named"]["D6", "D5", 200, "filtered"]["n_events"] for k in DAYS])
''')
claim("lost-signals-do-not-return", '''
for (q, m), life in LIFE.items():
    back = [x for x in life if max(x) - min(x) + 1 != len(x)]
    print(f"FIND ({q}), match ({m}): {len(back)} of {len(life)} signals return after a missing day;", ["".join("1" if d in x else "0" for d in range(7)) for x in back])
for q in "ab":
    back = ["".join(map(str, x.astype(int))) for x in SEEN[q] if len(np.trim_zeros(x.astype(int))) != x.sum()]
    print(f"variant, top pairs followed as FIND pairs ({q}): {len(back)} of {len(SEEN[q])};", back)
''')

md("## Blocked claims\n\nThe cell shows what the files could give for three of them; none of it decides an outcome.")
code('''
c0, c1 = (mea.table(R["T30"], R["T30"]["named"]["B7", "F6", 200, w]) for w in ("filtered", "last"))
print("fig4b-control-slope-flat, first against last 200 events of the one 30 C recording: slope",
      {p[2:]: round(mea.latency_change(c0, c1, "B7", mea.MAPS["4A"][1:], p)["m"], 4) for p in ("t_fit", "t_sample")})
print("\\nfig2c-share-per-electrode, percent of spikes in signals at H1 and J1 (paper: 18.9 and 87.0), recordings with spikes at both:")
for q in "ab":
    for k, r in R.items():
        ix, share = mea.index_of(r), []
        for e in ("H1", "J1"):
            hit = {i for s in r["signals"][q] for a, b in s["pairs"] if ix[e] in (a, b) for i in mea.pair_spikes(r, a, b)[0 if a == ix[e] else 1]}
            share.append(100 * len(hit) / max(len(r["times"][ix[e]]), 1))
        if min(share) > 0:
            print(f"   FIND ({q}) {k}: H1 {share[0]:.1f}, J1 {share[1]:.1f}")
''', "blocked-checks")
md("\n".join(f"- `{i}`: {BLOCK[i][0]}. {BLOCK[i][1]}" for i in BLOCK))
summ = "\n".join(f"| {i} | {('blocked: ' + BLOCK[i][0].replace('_', ' ')) if i in BLOCK else RESULT[i][0].lower()} |" for i in claims)
md(f"""
## Summary

| Claim | Outcome |
|---|---|
{summ}

{SUMMARY}
""")
nb = new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}})
for i, c in enumerate(nb.cells): c["id"] = f"cell-{i:03d}"
nbformat.write(nb, "entries/tovar-2018/reproduce_tovar_2018.ipynb")
PYEOF
cat > $TMPDIR/results.py <<'E'
from collections import defaultdict
RESULT=defaultdict(lambda:("x","y"))
BLOCK={"fig2c-share-per-electrode":("data_missing",""),"ipsc-neurons":("data_missing",""),"fig4b-control-slope-flat":("data_missing",""),"fig4c-temperature-resolved":("data_missing",""),"fig5-axon-morphology":("data_missing",""),"ttx-burstiness-index":("methods_underspecified",""),"ttx-20nm-silences":("data_missing",""),"ttx-temperature-sensitivity-unchanged":("data_missing","")}
SUMMARY=""
E
cat > entries/tovar-2018/entry.yaml <<'E'
schema_version: 1
name: tovar-2018
type: reproduction
title: Action potential propagation in single axonal arbors on multielectrode arrays (Tovar et al. 2018)
description: Tests the findings of Tovar et al. (2018) on CRCNS hc-15, which holds the paper's example
  recordings of cultured mouse hippocampal neurons on 120-electrode arrays. It detects spikes, finds
  groups of electrodes that fire in fixed sequence, averages their voltage, and measures how
  propagation changes with temperature, TTX and days in culture. The recordings behind most of the
  paper's population numbers are not in the data set.
license: Apache-2.0
notebooks:
- path: reproduce_tovar_2018.ipynb
  title: Reproducing Tovar et al. (2018) from CRCNS hc-15
  runtime_minutes: 10
helpers:
- mea.py
related:
- id: crcns:hc-15/unversioned
  relation: uses_data
- id: doi:10.1152/jn.00659.2017
  relation: reproduces
E
cp -n docs/protocol.md /dev/null; python -c "import nbformat,yaml" && python $TMPDIR/build.py && echo "test" > /dev/null
python tools/entry.py lock entries/tovar-2018 && time python tools/entry.py all entries/tovar-2018 2>&1 | tail -30; date -u
```

```
cp: warning: behavior of -n is non-portable and may change in future; use --update=none instead
wrote tovar-2018/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-tovar-2018 in executed/tovar-2018/.venv/share/jupyter/kernels/registry-tovar-2018
0 error(s)
pass  reproduce_tovar_2018.ipynb  (472 s)

real	8m3.728s
user	22m13.412s
sys	1m14.111s
Tue Dec 22 17:07:39 UTC 2026
```

**Agent**

The whole notebook runs clean in under 8 minutes. Now I'll read its outputs and write the conclusions from them.

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open("executed/tovar-2018/reproduce_tovar_2018.ipynb"))
a,b=int(sys.argv[1]),int(sys.argv[2])
n=0
for c in nb["cells"]:
    if c["cell_type"]!="code": continue
    n+=1
    if not a<=n<b: continue
    print("##",n,c["metadata"].get("tags"))
    for o in c["outputs"]:
        if o["output_type"]=="stream": print("".join(o["text"]))
        elif o["output_type"]=="error": print("ERR",o["evalue"])
E
python $TMPDIR/dump.py 1 28
```

```
## 1 None
23 recordings of crcns:hc-15/unversioned reduced in 293 s
one per culture and condition: 19 ['demo2', 'avg1', 'T30', 'T33', 'T36', 'ttx0', 'ttx3', 'ttx5', 'ttx10', 'h0', 'h6', 'h25', 'd11', 'd13', 'd15', 'd17', 'd20', 'd21', 'd26']
of these at 30 C without TTX:  14 ['demo2', 'avg1', 'T30', 'ttx0', 'h0', 'h6', 'h25', 'd11', 'd13', 'd15', 'd17', 'd20', 'd21', 'd26']

## 2 ['sanity']
 name                  file culture      cond  div  electrodes  seconds  tick_us  uV_per_count  min_uV  max_uV  railed  flat  noise_uV  active  spikes
demo2 2016_02_26_11316_0002    demo   control   12         120    180.0       50       0.06104    -520     397       0     0      3.26     102   44522
demo3 2016_02_26_11316_0003    demo   control   12         120    180.0       50       0.06104    -496     174       0     0      3.56     103  179067
demo4 2016_02_26_11316_0004    demo   control   12         120    180.0       50       0.06104   -2000    2000    1612     0      3.71     115  191495
 avg1 2016_08_26_11397_0001     avg   control   23         120    180.0       50       0.06104    -288     210       0     0      2.70      56  159036
 avg2 2016_08_26_11397_0002     avg   control   23         120    180.0       50       0.06104    -289     244       0     0      2.69      53  143044
  T30 2016_10_25_13856_0003    temp      30 C   13         120    180.0       50       0.06104    -160     110       0     0      2.73      83   56010
  T33 2016_10_25_13856_0005    temp      33 C   13         120    180.0       50       0.06104    -210     110       0     0      2.73      85   71940
  T36 2016_10_25_13856_0007    temp      36 C   13         120    180.0       50       0.06104    -139     106       0     0      2.71      86   78510
 ttx0 2016_06_17_13459_0003     ttx   control   24         120    180.0       50       0.06104    -432     135       0     0      3.91      73   28680
ttx0b 2016_06_17_13459_0004     ttx   control   24         120    180.0       50       0.06104  
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dump.py 28 42
```

```
## 28 ['claim:fig3a-cooccurrence-count']
avg1 D9 with F9: 2014 in 180.0 s
avg2 D9 with F9: 1561 in 180.0 s

## 29 ['claim:fig3a-averaging-reveals-electrodes']
avg1, filtered, 800 averaged: above threshold ['D9', 'E7', 'E9', 'F9']; others by rule (b) 54; of the 16 in the map 16 pass
     above threshold, peak over threshold: {'D9': 2.73, 'E7': 1.06, 'E9': 1.13, 'F9': 1.18}
     passing but not in the map: 42, median 1.22 uV (map electrodes 6.48), 11 with a peak time that differs by 0.1 ms or more between halves of the events
avg1, stored, 800 averaged: above threshold ['D9', 'E7', 'E9', 'F9']; others by rule (b) 56; of the 16 in the map 16 pass
avg2, filtered, 800 averaged: above threshold ['D9', 'E7', 'E9', 'F9']; others by rule (b) 48; of the 16 in the map 16 pass
     above threshold, peak over threshold: {'D9': 2.6, 'E7': 1.05, 'E9': 1.13, 'F9': 1.19}
     passing but not in the map: 36, median 1.12 uV (map electrodes 6.33), 9 with a peak time that differs by 0.1 ms or more between halves of the events
avg2, stored, 800 averaged: above threshold ['D9', 'E7', 'E9', 'F9']; others by rule (b) 43; of the 16 in the map 16 pass

## 30 ['claim:averaging-expands-signals']
FIND (a), 78 signals: above threshold 2.51 (SD 1.35); after averaging 26.7 (SD 12.3), larger in 98.7%; variant, same peak time in both halves 21.3 (SD 11.7)

FIND (b), 250 signals: above threshold 3.30 (SD 1.96); after averaging 32.3 (SD 12.1), larger in 99.6%; variant, same peak time in both halves 25.2 (SD 11.2)
allowed: 1.8 to 5.0 and 9.2 to 27.6

[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dump.py 42 90; python - <<'E'
import json,base64,os
nb=json.load(open("executed/tovar-2018/reproduce_tovar_2018.ipynb")); i=0
for c in nb["cells"]:
    for o in c.get("outputs",[]):
        d=o.get("data",{}).get("image/png")
        if d: open(os.environ["TMPDIR"]+f"/fig{i}.png","wb").write(base64.b64decode(d)); i+=1
print(i)
E
echo $TMPDIR
```

```
## 42 ['claim:fig7b-stable-electrodes']
filtered voltage, amplitude (uV)
              K5     E2     E3    E4     F2     F3     F4     G3     G4     H3     H4     J2     J3     K4     L4
h0        122.26   8.29  12.29  3.05  18.59  20.16  10.32   4.10  12.87  38.97   4.15   6.38  10.80   8.28   4.48
h6        107.55   6.03  10.94  4.12  19.28  16.11   9.64   4.00  16.14  30.34   2.07   4.98   7.23   8.75   4.73
h25       122.24   3.62  10.03  2.93  12.58  20.26   9.66   4.92  18.23  28.41   5.45   4.49   3.68  10.30   5.26
change %   -0.02 -56.30 -18.39 -3.90 -32.34   0.51  -6.38  19.89  41.66 -27.09  31.47 -29.62 -65.90  24.42  17.40
largest change of K5 and F3 0.5%; electrodes within it 2 of 15; within 20% 7, within 35% 12
stored voltage, amplitude (uV)
              K5     E2     E3     E4     F2     F3     F4     G3     G4     H3      H4     J2     J3     K4     L4
h0        133.89   7.89  12.61   2.33  24.28  23.81  14.78   3.58  12.05  48.24    2.43   7.97  13.57   7.69   2.13
h6        117.76   4.80  11.63   3.97  24.38  18.36  12.92   3.67  14.91  36.13    0.07   6.82   7.76   8.29   2.86
h25       135.39   3.24  10.75   2.68  14.98  22.25  10.98   4.52  18.12  34.89    5.40   5.99   4.01  10.39   4.06
change %    1.12 -58.95 -14.80  14.96 -38.30  -6.53 -25.69  26.43  50.36 -27.66  121.98 -24.85 -70.46  35.12  90.96
largest change of K5 and F3 6.5%; electrodes within it 2 of 15; within 20% 4, within 35% 8
events averaged: {'h0': 200, 'h6': 200, 'h25': 200}

## 43 ['claim:fig7b-emergence-and-elimination']
filtered: H4 voltage 0.35 ms after K5 at hours 0, 6, 25: [3.76, 0.18, -5.45] uV; E2 negative peak [np.float64(8.29), np.float64(6.03), np.float64(3.62)]; second reading, H4's own negative peak [np.float64(4.15), np.float64(2.07), np.float64(5.45)] at [np.float64(0.7), np.float64(0.75), np.float64(0.35)] ms
stored: H4 voltage 0.35 ms after K5 at hours 0, 6, 25: [5.34, 1.34, -5.4] uV; E2 negative peak [np.float64(7.89), np.float64(4.8), np.float64(3.24)]; seco
[... 105 more lines not kept]
```

**Agent**

Every output is consistent with the exploratory runs. A quick look at the three figures, then I'll write the conclusions and the record from one source.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/results.py <<'E'
FA="Assumed: signals are found by the rule adapted from the code's tagger (FIND), since the paper found them by eye in a viewer. FIND (b), an index electrode with the electrodes it leads, is adopted where the readings disagree, because its mean of 3.3 electrodes per signal is near the 4.1 of Figure 2B, while FIND (a) chains up to 88 electrodes into one signal."
FE="Signals are found by FIND, adapted from the code's tagger, since the paper found them by eye. The criterion lets either reading of FIND decide. Resting on this rule is an assumption."
CO="Assumed: an electrode carries a spike in an average when its negative peak passes six times the expected noise of the average (CONSTITUENTS b). The paper judged this by eye and prints no map for these signals."
FEW="Uses 19 recordings (the first per culture and condition) from six arrays, where the paper's number comes from a larger set that is not deposited."
DEMO="The paper does not say which of the three consecutive recordings its example is; each was tested."
IDX="The index electrode is the signal's first electrode in FIND; taking the earliest averaged peak of all constituents (Figures 3B and 4B, top) is shown as a variant."
MIN12="A signal is left out of a condition when its pair co-occurs fewer than 12 times there, the code's minimum for a pair."
MAPR="CONSTITUENTS reading (a), the electrodes filled in the paper's map, decides, as the criterion allows either reading. Reading (b) is shown."
R_,P_,N_="reproduced","partially_reproduced","not_reproduced"
O={
"propagation-signals-in-every-recording":(R_,"Under FIND (b) every one of the 23 recordings has at least 5 signals (5 to 26). Under FIND (a) three recordings have exactly one (avg1, avg2 and h0), because its chaining joins 52 to 69 electrodes into one set there. The criterion asks for one reading.",None,True,[FE,"23 recordings from six arrays; the paper speaks of every recording it made."]),
"fig1b-cooccurrence-count":(N_,"The most co-occurrences found in 180 s are 1,526 (F9 with F10, third recording), 10.2% below the 1,700 and 4 events short of the tolerance. With all six electrodes the most is 1,044. The other two recordings give 1,232 and 192. The shortfall is small and depends on detection. With positive peaks also detected, as the code does by default and the Methods do not describe, the third recording has 1,898 co-occurrences of F9 and F10, above 1,700.",1044,False,[DEMO,"`measured` is reading (a) in the third recording; reading (b) gives 1,526."]),
"fig1c-invariant-order":(P_,"The paper's order F9, F10, F8, G8, E7, D4 is the most frequent in all three recordings, in 92.2%, 47.6% and 80.8% of events (153, 21 and 1,044 events). F9 is first and D4 last in 93.5%, 71.4% and 87.1%. Exceptions occur under both readings, so the order is not invariant event by event.",None,False,[DEMO,"The paper gives no tolerance for detection noise or for spikes of other neurons on these electrodes, which may cause some of the exceptions."]),
"fig1c-first-electrode-waveform":(P_,"F9 has the smallest positive peak before its negative peak, 0.04 to 0.06 of it against 0.27 to 0.75 at the other five. It does not have the largest spikes; E7 is larger in all three recordings (50.9 against 45.4, 50.8 against 41.2 and 61.1 against 54.5 uV). The stored, unfiltered voltage gives the same, with E7 ahead by only 0.1 uV in the first recording.",None,False,[DEMO,"The first recording has 192 co-occurrences, so 192 are averaged there in place of 200."]),
"fig1c-f9-f10-offset":(R_,"The F10 peak follows the F9 peak by 0.283, 0.264 and 0.284 ms on average over events, and by 0.295, 0.301 and 0.325 ms in the averaged waveforms. All lie within 0.25 to 0.35 ms.",0.284,False,[DEMO]),
"fig1d-latency-range":(R_,"In the third recording the mean latencies from F9 rise in the paper's order, 0.309, 0.364, 0.452, 0.508 and 1.098 ms, and F9 to D4 is the longest and within 0.9 to 1.1 ms. This is close to the edge. Its median (1.143) and the averaged waveform (1.186) are just outside, as are the first recording's mean (1.123) and median (1.125). In the second recording the mean is 1.006 ms but the means are out of order at G8 and E7. Medians are in order in all three.",1.098,False,[DEMO,"The third recording decides; it has by far the most six-electrode events (1,044)."]),
"fig1d-latency-cv":(N_,"At most two of the five coefficients of variation lie in 0.0423 to 0.088 (first recording, PAIR reading). By GROUP they run from 0.054 to 0.310 in the first recording and 0.170 to 0.380 in the third. The paper's range returns only when the tails are removed. A robust coefficient (interquartile range over median) is 0.041 to 0.063 in the first and 0.045 to 0.084 in the third recording, so the bulk of the latencies is as tight as the paper says and outlying events widen the SD. The paper does not mention removing any.",[0.054,0.310],False,[DEMO,"`measured` is the first recording by GROUP.","The robust coefficient is a variant that the paper does not describe and does not decide the outcome."]),
"fig1d-next-occurrence-longer":(R_,"The median interval to the next F9 spike is at least 15.6 times the median latency at every electrode in every recording (15.6 to 58.3 in the third, 18.5 to 56.6 in the second, 491 to 1,884 in the first). By the second reading, the shortest interval, the ratio falls below 1 at some electrodes in every recording. The criterion asks for one reading.",None,False,[DEMO]),
"consecutive-electrode-interval":(R_,"The mean interval between consecutive electrodes is 0.134 ms (SD 0.136, 576 intervals) under FIND (b) and 0.067 ms (SD 0.108, 904 intervals) under FIND (a). Both are within 0.03 to 0.33 ms and far below 3 ms. FIND only accepts pairs within 1.2 ms, so a synaptic delay of 3 to 5 ms could not have appeared.",0.134,True,[FE,FEW]),
"fig1-example-velocity":(R_,"539 um over the mean F9 to D4 latency gives 0.491 m/s in the third recording, 0.479 in the first and 0.535 in the second. Medians and averaged waveforms give 0.454 to 0.479. All are within 0.45 to 0.55 m/s.",0.491,False,[DEMO,"Distances use the 100-um pitch of the paper; the files name a 200-um array."]),
"fig1e-first-electrode-largest":(P_,"Under FIND (b) the first electrode is the largest in all 14 five-electrode groups (100%), above the paper's 70.4%. Under FIND (a) it is in 3 of 8 (37.5%), tied with the second position. The first electrode is the most frequent largest one in the adopted reading, but neither percentage is within tolerance. FIND (b) starts from the electrode with most co-occurring spikes, and electrodes with large spikes miss fewest, so it may favour this result.",100.0,True,[FA,"14 groups (FIND b) from ten recordings, some of the same culture in several conditions, where the paper has 28."]),
"fig1f-first-electrode-peak-scaled":(R_,"Under FIND (b) the first position has the highest mean peak-scaled amplitude, 1.00 (SD 0.00, 14 groups), against 0.32 to 0.39 later; one-way ANOVA p = 1.1e-09, and all four corrected comparisons have p below 4e-07. Under FIND (a), with 8 groups, there is no such effect (0.56 at the first position, 0.64 at the second, p = 0.94), so the outcome rests on the adopted reading, which may favour it (see fig1e-first-electrode-largest).",1.0,True,[FA,"14 groups where the paper has 28."]),
"fig1f-shallow-amplitude-decline":(N_,"Under FIND (b) the amplitude falls by 67.8%, 63.4% or 64.9% by the three readings of distal, more than the 36 to 44% allowed. Under FIND (a) it falls by 0.2 to 11.1%. No reading is within tolerance.",67.8,True,[FA,"14 groups where the paper has 28."]),
"fig2a-signals-per-recording":(R_,"FIND (a) gives 4.105 signals per recording (SD 2.56, 19 recordings), just inside the lower edge of 4.1 to 10.9; FIND (b) gives 13.16 (SD 6.07), outside. The outcome is fragile. Over all 23 recordings FIND (a) gives 3.91, and with either variant of spike detection 4.05 or 4.00, all outside. The two readings lie on either side of the paper's 7.5.",4.105,True,[FE,FEW]),
"fig2b-electrodes-per-signal":(R_,"FIND (b) gives 3.30 electrodes per signal (SD 1.89, 250 signals), within 1.7 to 6.5. FIND (a) gives 12.6 (SD 18.5, median 5), outside, because single sets hold up to 88 electrodes.",3.30,True,[FE,FEW]),
"electrodes-affected-share":(N_,"Signals per recording times electrodes per signal is 36.2% of the array under FIND (b) and 43.1% under FIND (a), above the 22.5 to 27.5% allowed. Counting distinct electrodes gives the same, as no electrode is in two signals.",36.2,True,[FA,FEW]),
"spike-count-reduction":(R_,"Keeping each signal's co-occurring spikes on one electrode removes 30.6% of spikes (SD 9.1) under FIND (b) and 58.4% (SD 14.5) under FIND (a), both within 22.0 to 60.4%. The code's own pairwise tagging removes 46.6% (SD 13.3).",30.6,True,[FE,FEW,"The electrode kept is chosen by the code's rule (choose_keep_electrode), as the criterion says."]),
"doubled-spacing":(P_,"Under FIND (b), 28 signals have four electrodes. At twice the spacing 23.2% are still detected, averaged over the four offsets, and 42.9%, 7.1%, 21.4% and 21.4% at each. Some but not most remain, and none of these is within 27.7 to 33.9%. Under FIND (a) one offset gives 2 of 6 (33.3%).",23.2,True,[FA,"28 signals where the paper has 39."]),
"fig2d-firing-frequency":(R_,"Signals fire at 3.73 Hz on average (SD 5.04, median 1.78, 164 signals) counting the top pair under FIND (b), and at 4.84 Hz (SD 6.64) under FIND (a). Counting all electrodes gives 1.34 and 0.53 Hz. All are within 0.01 to 10.05 Hz, a bound that almost any rate would meet.",3.73,True,[FE,"14 control recordings from six arrays, seven of them one array on different days, where the paper has 39 cultures."]),
"fig2e-sorting-efficiency":(P_,"With both electrodes sorted, 61.6% of 164 signals keep at least 90% of their co-occurrences under FIND (b), just below the 63 to 77% allowed, and 66.0% of 47 under FIND (a), inside it. More than half do in both. With one electrode sorted it is 85.4% and 93.6%.",61.6,True,[FA,"The code's sorting (OPTICS, peak finding and automatic cut) was ported to current Python, as the original does not run on it."]),
"fig3a-cooccurrence-count":(R_,"D9 and F9 co-occur 2,014 times in 180 s in the first of the two recordings, above 1,900. The second has 1,561.",2014,False,["The paper does not say which of the two consecutive recordings its example is; each was tested."]),
"fig3a-averaging-reveals-electrodes":(P_,"All 16 electrodes of the paper's map pass the rule in both recordings, so the paper's signal is there. The rule also passes 42 (first recording) and 36 (second) electrodes that are not in the map, mostly tiny peaks (median 1.2 and 1.1 uV against 6.5 and 6.3 in the map), so averaging adds 54 and 48 electrodes where the paper counts 14. E7 and E9 are also above threshold, by 5 to 13%, where the paper has only D9 and F9.",54,True,[CO]),
"averaging-expands-signals":(P_,"Averaging raises the number of electrodes per signal from 3.30 (SD 1.96) to 32.3 (SD 12.1) under FIND (b), in 99.6% of 250 signals. The first mean is within 1.8 to 5.0, the second above 9.2 to 27.6. Under FIND (a) both are inside (2.51 and 26.7). Requiring the same peak time in both halves of the events gives 25.2 under FIND (b), which would be inside.",[3.30,32.3],True,[FA,CO,FEW]),
"fig3c-latency-grows-with-distance":(R_,"Latency rises with distance in 66.3% of 163 signals under FIND (b) and 63.0% of 46 under FIND (a), and in the pooled data (0.26 and 0.70 ms per mm). The trend is weak, with a pooled r of 0.07 and 0.17 and a median r per signal of 0.21 and 0.17. Restricted to superthreshold electrodes it is clearer under FIND (b) (84.3% of 70 signals, median r 0.77).",None,True,[FE,CO,IDX,"14 control recordings from six arrays."]),
"fig3c-mean-velocity":(R_,"By the criterion's first reading (all signals) the mean of the inverse slopes is 0.80 m/s under FIND (b), within 0.31 to 0.87. This should not be read as a precise match. Its SD is 4.42 against the paper's 0.28, because fits that are nearly flat or negative give large velocities of both signs that partly cancel. With positive slopes only it is 2.02 m/s (median 0.85), and with the earliest peak as index -0.02. FIND (a) gives 0.24 and 2.31, both outside.",0.80,True,[FA,CO,IDX,"14 control recordings from six arrays."]),
"detection-falls-with-amplitude":(R_,"Detection probability rises with the ratio of amplitude to threshold (Spearman rho 0.46 over 7,684 electrodes under FIND (b), 0.45 over 2,027 under FIND (a), both p below 1e-99, and positive in every recording). The median probability is 0.054 below threshold and 0.917 above under FIND (b). It climbs from 0.15 at ratios of 0.5 to 0.75 to 0.95 at 1.25 to 1.5.",None,True,[FE,CO,"An electrode counts as detected when it has a spike within 0.7 ms (the pair window) of its averaged peak time; the paper gives no window.","Electrodes of one signal are treated as independent in the test."]),
"fig4b-temperature-example":(R_,"With the electrodes of the paper's map the slopes are 0.145 at 33 C and 0.246 at 36 C, against 0.147 and 0.246 in the paper, and velocity rises by 17.0% and 32.6%, against 17.2% and 32.6%. The sample of the minimum gives 0.140 and 0.244, and the stored voltage the same within 0.006. By rule (b), with 51 electrodes, the slopes are 0.184 and 0.206 with r2 below 0.5, outside tolerance.",[0.145,0.246,17.0,32.6],False,[MAPR,"The second electrode of the pair, F6, comes from the archive's description; it is also the map electrode with most co-occurrences with B7."]),
"fig4b-linear-fits":(R_,"With the electrodes of the paper's map r2 is 0.985 at 33 C and 0.977 at 36 C (0.906 and 0.967 with the sample of the minimum). By rule (b) it is 0.48 and 0.29.",None,False,[MAPR]),
"fig4c-five-percent-per-degree":(N_,"By the criterion's readings the fits fail. The mean change is 140.6% at 33 C and 10.2% at 36 C under FIND (b), 1.70% per degree with r2 0.004, and FIND (a) gives -66.3. The rule for constituents lets in small dips that jump between recordings, and a few slopes near or above 1 dominate the mean. Variants that resist this come close to the paper. The 11 signals that the archive's description lists, with peaks stable between halves of the events and an outlier-resistant slope, give 5.59% per degree (16.9% and 33.6%, r2 above 0.999), and FIND (b) with the outlier-resistant slope alone 6.12. So the failure says more about the rule than about the effect of temperature.",1.70,True,[FA,CO,MIN12,"One array at 30, 33 and 36 C, where the paper has several at 30 to 38 C in steps of 2.","The only 30 C recording is the control, so its point is zero by construction. The fit without it is shown."]),
"fig6de-ttx-example":(R_,"With the electrodes of the paper's map the slopes are -0.141 in 3 nM, -0.230 in 5 nM and -0.403 in 10 nM TTX, against -0.012 between the two controls. G5 to F8 lengthens from 0.643 ms to 0.724, 0.788 and 0.899 ms. By rule (b) the slopes are positive and scattered (r2 at most 0.40 in TTX), so the outcome rests on the map.",None,False,[MAPR,"In 10 nM TTX the pair co-occurs 97 times, so 97 events are averaged in place of 200. With the stored voltage that average is too noisy to fit (r2 0.009)."]),
"fig6f-ttx-slows-propagation":(N_,"By the criterion's readings the mean slopes are 0.231, 0.525, 0.391 and 0.590 (second control, 3, 5 and 10 nM) under FIND (b), positive and not ordered by dose, and no concentration differs from control (ANOVA p = 0.32). As in fig4c-five-percent-per-degree, the rule for constituents fails here even between two controls. In variants that resist outliers the paper's effect is visible in the medians. The 12 signals of the archive's description, with stable peaks and an outlier-resistant slope, have medians of -0.008, -0.127, -0.201 and -0.346, against the paper's means of 0.01, -0.14, -0.21 and -0.39.",[0.231,0.525,0.391,0.590],True,[FA,CO,MIN12,"One array, where the paper's signals may come from two."]),
"fig6c-ttx-amplitude-unchanged":(R_,"No effect of TTX on amplitude is found. Under FIND (b), 32 superthreshold electrodes have 0.965 of control in 10 nM (ANOVA over control, 5 and 10 nM, p = 0.84) and 379 subthreshold ones 1.071 (p = 0.85); in 5 nM the ratios are 1.002 and 0.979. FIND (a) gives 1.064 and 1.010 (p = 0.94 and 0.89). All means are within tolerance. The subthreshold ratios vary widely (SD 0.82), so a small change would not be seen.",[0.965,1.071],True,[FA,CO,MIN12,"One array, where the paper has eight signals on two."]),
"ttx-array-isi":(R_,"The median interval pooled over all electrodes is 79.5 ms in the second control recording, 21.7 ms in 5 nM and 19.0 ms in 10 nM TTX, against the paper's 78.6, 21.9 and 19.0. The first control recording gives 104.9 ms, which matches neither of the paper's cultures. The culture with 211.1 ms is not in the data set. The median of the electrodes' medians is far longer (952 ms in control), so the paper pooled the intervals.",None,False,["One of the paper's two cultures. `measured` is left out because the first expected value belongs to the other.","The paper does not say which control recording it used; both were tested and the second matches."]),
"ttx-single-neuron-isi":(P_,"Under FIND (b) the average median interval falls from 1,642.7 ms in control to 94.7 ms in 5 nM and 80.7 ms in 10 nM TTX (15, 15 and 14 signals). The direction is the paper's, but the TTX values are outside 16.0 to 39.0 and 12.5 to 58.7 ms. A few slow signals raise the averages; the medians over signals are 37.6 and 46.2 ms. FIND (a) gives 3,306, 271 and 44.7 ms, and the 12 listed signals 1,110.7, 87.2 and 61.0 ms.",[1642.7,94.7,80.7],True,[FA,"One array; the paper has 19 neurons."]),
"fig7b-stable-electrodes":(P_,"K5 and F3 are stable from the first to the last recording (-0.02% and +0.5%), while E2 falls by 56% and H4 changes by 31%, as the paper's examples have it. By the rule taken from those examples only 2 of 15 electrodes are stable, not most. A wider bound changes this; 7 of 15 change by less than 20% and 12 of 15 by less than 35%. The criterion has two conditions and one of them holds.",None,False,["The recording described as hour 25 starts 15.0 h after the first by the files' own times."]),
"fig7b-emergence-and-elimination":(R_,"At H4 the voltage 0.35 ms after K5, the time of its later negative peak, goes from +3.76 uV to +0.18 and then -5.45 uV over the three recordings, while the negative peak at E2 shrinks from 8.29 to 6.03 and 3.62 uV. The stored voltage gives the same.",None,False,["Three of the paper's time points are deposited. The last, described as hour 25, starts 15.0 h after the first by the files' own times."]),
"fig7b-components-differ":(R_,"At E2 the positive and negative components shrink alike, by 55.5% and 56.3%. At H4 the negative peak grows by 31.5% while the positive one shrinks by 42.8%, less than either component at E2. The comparison the criterion sets holds, also in the stored voltage, but the positive component at H4 did not stay unchanged as the statement says.",None,False,["The negative peak at H4 in the first recording comes at 0.7 ms and in the last at 0.35 ms, so they are not the same peak."]),
"fig7e-expansion-contraction":(P_,"The electrodes with a spike rise from 27 at 11 DIV to 41, 43 and 44 at 17, 20 and 21 DIV, but stay at 44 at 26 DIV, so the count does not fall again. Electrodes are gained and lost between all successive days (4 lost and 4 gained in the last step), so parts of the arbor do contract. The late fall appears weakly with 100 events averaged (38 to 35) and more clearly when small peaks are left out (at least 5 uV, 28 to 23). 63 of the 65 electrodes in the paper's three maps pass.",None,True,[CO,"The criterion's conditions hold in part: the rise and the gains and losses, not the fall."]),
"fig7c-d6-always-first":(R_,"Among the electrodes of the paper's maps D6 has the earliest peak at 11, 17 and 26 DIV, ahead of E6 by 0.01 to 0.03 ms. By rule (b), which covers all seven days, it is first on 11, 13, 15 and 26 DIV; on 17, 20 and 21 DIV one to three electrodes with peaks of 2 to 5 uV come before it.",None,False,[MAPR,"Maps exist for three of the seven days, so the outcome rests on those."]),
"fig7d-d6-amplitude-increase":(R_,"The spike at D6 grows from 57.1 uV at 11 DIV to 168.7 at 15 DIV and is 97.1 at 26 DIV, larger on every later day than on the first. Its positive peak before the spike is 0.013 to 0.065 of the negative one, against 0.31 to 1.16 at G8 and 0.37 to 0.73 at the median of the others, on each day.",None,True,[CO]),
"fig7g-d6-spike-narrows":(R_,"The interval from the negative to the following positive peak at D6 is 0.60 ms at 11 DIV, 0.30 at 17 and 0.20 at 26, and never lengthens between recordings (0.60, 0.45, 0.45, 0.30, 0.25, 0.25, 0.20).",None,False,["Read to the sample (0.05 ms)."]),
"fig7h-latency-falls-then-rises":(R_,"From 11 to 17 DIV the latency from D6 falls at C8 (0.304 to 0.214 ms), D5 (0.157 to 0.063) and G8 (0.750 to 0.491), and at 26 DIV it is above the 17 DIV value at all three (0.219, 0.110 and 0.906). The rise at C8 to 26 DIV is only 0.005 ms, though its latency is 0.254 at 21 DIV. G8 ends 0.156 ms above its first value, as the legend says.",None,False,["The averaged peak time is read from the parabola; 0.005 ms is a tenth of a sample."]),
"fig7h-f11-stable":(R_,"After 17 DIV the latency to F11 varies by 0.082 of its mean, against 0.143 at C8, 0.158 at D5 and 0.485 at G8. Over the six days on which F11 has a spike it varies by 0.304, less than D5 (0.687) and G8 (0.652) but slightly more than C8 (0.289). The criterion accepts either period.",None,True,[CO,"F11 has no spike in the average at 11 DIV, so that day is left out."]),
"fig7f-signal-lifetimes":(N_,"No signal is found on all seven days, and 75.0 to 80.0% are found on one day only, under every combination of the readings; the paper has 26.5% and 25.0%. The matching rule is the likely cause. D6 with D5, the paper's own example, co-occurs 687 to 3,863 times on every day, yet no signal is matched across all seven. When each top pair is only asked to be a propagation pair on each day, 2 of 37 last throughout and 21 of 37 (57%) one day.",[0.0,75.0],True,[FA,"One of the paper's four arrays, with 32 signals under FIND (b) and match (a)."]),
"lost-signals-do-not-return":(N_,"Signals return after a missing day under every combination of the readings, 4 of 32 and 5 of 37 under FIND (b) and 3 of 20 and 4 of 19 under FIND (a). Following top pairs as propagation pairs also shows returns (9 of 37). A signal missed by the detection rule on one day counts as a return here, so this does not show that signals come back after being lost.",None,True,[FA,"One of the paper's four arrays."]),
}
BLOCK={
"fig2c-share-per-electrode":("data_missing","The paper does not name the recording of Figure 2C and the archive does not list it among its examples. None of the 23 recordings has shares near 18.9% at H1 and 87.0% at J1 under either reading of FIND, so it is probably not deposited."),
"ipsc-neurons":("data_missing","The data set has no recording of human iPSC-derived neurons, and the paper shows none (data not shown)."),
"fig4b-control-slope-flat":("data_missing","It needs two recordings at 30 C, and the data set has one of this array. The first and last 200 events of that recording give a slope of 0.009, which is flat but does not settle the claim, as the criterion says."),
"fig4c-temperature-resolved":("data_missing","It needs recordings 2 C apart. The data set has 30, 33 and 36 C on one array, and steps larger than 2 C do not test the claim as stated."),
"fig5-axon-morphology":("data_missing","The immunostaining image is not in the data set, which holds recordings only."),
"ttx-burstiness-index":("methods_underspecified","The index is defined only by its citation (Kumbhare and Baron 2015, doi:10.1016/j.jneumeth.2014.09.015), which is not open access. Its abstract says that burstiness combines burst percentage, burst tendency and burst entropy with weights found by optimisation; the definitions and weights were not found in the abstract, in a later preprint that uses the metric (doi:10.1101/806653, whose readable text was not complete) or in the paper's code. No formula can be chosen without guessing. The recordings of one of the two cultures (control and 10 nM TTX) are there, so the claim could be tested with the formula. Question for the paper's authors: what formula and weights were used, and was the index computed on the merged spikes of all electrodes or averaged over electrodes?"),
"ttx-20nm-silences":("data_missing","The data set has no recording in 20 nM TTX; its TTX series ends at 10 nM."),
"ttx-temperature-sensitivity-unchanged":("data_missing","The data set has no recording in 6 nM TTX and no temperature series in TTX."),
}
Q=" Question for the paper's authors: by what rule were signals enumerated, and which averaged electrodes counted as carrying a spike?"
LAB={R_:"Reproduced",P_:"Partially reproduced",N_:"Not reproduced"}
RESULT={k:(LAB[v[0]],v[1]) for k,v in O.items()}
from collections import Counter
cnt=Counter(v[0] for v in O.values())
SUMMARY=f"""{len(O)} claims were tested: {cnt[R_]} reproduced, {cnt[P_]} partially reproduced and {cnt[N_]} not reproduced. {len(BLOCK)} are blocked.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The paper found signals, and the electrodes that carry an averaged
spike, by eye. Here both follow rules adapted from the paper's code. Where the paper prints a map of electrodes, its
numbers return closely: slopes of 0.145 and 0.246 with temperature, and -0.141, -0.230 and -0.403 with TTX.
Where it prints none, the rule admits small dips from other activity, and the fits over many signals fail even
between two control recordings. Those claims (fig4c-five-percent-per-degree, fig6f-ttx-slows-propagation) test the rule more than the
paper. The population numbers come from six arrays, where the paper had up to 75 recordings.

**What was found about the dataset.** The files name an array with 200 um between electrodes, where the paper
states 100. The recording described as hour 25 starts 15 h after hour 0. The second 30 C recording of Figure 4B
is not there. One electrode of one recording reaches the converter's limits. The description lists two pairs with
few co-occurrences and gives six file names that do not exist.
"""
E
cat > $TMPDIR/patch.py <<'E'
import re
T="/tmp/claude-1001/"
b=open(T+"build.py").read()
b=b.replace('pd.set_option("display.width", 220)','np.set_printoptions(legacy="1.25")  # plain numbers in printed lists\npd.set_option("display.width", 220)')
open(T+"build.py","w").write(b)
p="entries/tovar-2018/entry.yaml"; s=open(p).read().replace("runtime_minutes: 10","runtime_minutes: 8"); open(p,"w").write(s)
E
python $TMPDIR/patch.py
cat > $TMPDIR/record.py <<'E'
import yaml,os,sys
T=os.environ["TMPDIR"]; exec(open(T+"/results.py").read())
NB="reproduce_tovar_2018.ipynb"
order=[c["id"] for c in yaml.safe_load(open("claims/tovar-2018.yaml"))["claims"]]
assert set(order)==set(O)|set(BLOCK), set(order)^(set(O)|set(BLOCK))
out=[]
for i in order:
    if i in BLOCK: out.append(dict(claim=i,outcome="blocked",blocked_by=BLOCK[i][0],notes=BLOCK[i][1])); continue
    o,t,m,a,d=O[i]; e=dict(claim=i,outcome=o,notebook=NB,output="claim:"+i)
    if m is not None: e["measured"]=m
    e["notes"]=t+(Q if a else "")
    if a: e["assumed"]=True
    e["deviations"]=d; out.append(e)
def F(kind,about,st,sev=None,tag=None):
    f=dict(kind=kind,about=about,statement=st)
    if sev: f["severity"]=sev
    if tag: f["notebook"]=NB; f["output"]=tag
    return f
findings=[
F("metadata_error","data","Every one of the 23 files names its array 120MEA200/30iR, an array with 200 um between electrodes. The paper and the data description state 120MEA100/30iR-ITO with 100 um, and the paper's distances use 100 um. The voltages cannot settle which is right. If the files were right, every distance and velocity would double.","major","finding-array-type"),
F("metadata_error","data","The data description calls 2015_10_07_11299_0012 hour 25, but by the files' own start times it begins 15.0 h after 2015_10_07_11299_0001 (hour 0). The hour 6 file begins 6.05 h after it, as described. The paper gives a 25-h window and also says a change took place over the course of 14 h.","major","finding-hour-25"),
F("data_missing","data","The data set holds the paper's example recordings only, and not all of those. The second 30 C recording that Figure 4B compares, the hourly recordings of Figure 7B between hours 6 and 25, the second TTX array, the 20 nM TTX recording, the temperature series in steps of 2 C (also in 6 nM TTX), the iPSC recordings and three of the four arrays followed for 15 days are not there. The archive's description presents the deposit as examples, so this limits what can be tested and is not an error in the files.","major","finding-missing-recordings"),
F("other","data","Electrode H7 of 2016_02_26_11316_0004 reaches the limits of the 16-bit converter in 1,612 samples (about 2 mV either way), an artefact. No other electrode or recording does.","minor","finding-railed"),
F("metadata_error","data","The data description names six files of the long series with the ending _0001 that in the archive end in _0002 to _0007. It also lists two pairs of electrodes as showing propagation signals that have few co-occurring spikes, C4 and B4 in the 2016_08_26 recordings (9 and 3 events) and G11 and G10 in the TTX controls (14 and 12).","minor","finding-description"),
F("methods_unavailable","paper","Propagation signals were found by eye in a viewer, and the paper gives no rule that says when a group of electrodes is one signal. Two readings of the code's pairwise tagger give 4.1 and 13.2 signals per recording. Question for the authors: by what rule, or with what settings of the viewer, were signals enumerated and separated from each other?"),
F("methods_unavailable","paper","The paper does not say how an electrode was judged to carry a spike in an averaged signal. A rule of six times the expected noise finds all or nearly all of the electrodes in the paper's maps, but also 36 to 42 others in the example of Figure 3A, and fits over them fail. Question for the authors: which electrodes were counted and fitted (an amplitude, a shape, a limit on latency), and were outlying points left out of the fits of Figures 4C and 6F?"),
F("methods_unavailable","paper","The burstiness index is given by citation only (Kumbhare and Baron 2015), and the paper's code does not compute it. Question for the authors: what formula and weights were used, and was it computed on the merged spikes of all electrodes or averaged over electrodes?"),
F("methods_unavailable","paper","The paper does not say how a co-occurrence at several electrodes was counted, or whether outlying events were removed before the coefficients of variation of Figure 1D. All events give 0.05 to 0.38 in the first and third recordings, and a measure that ignores the tails gives 0.04 to 0.08, near the paper's 0.047 to 0.080. Question for the authors: which recording is Figure 1, and were events excluded?"),
F("code_mismatch","paper","The linked code detects positive as well as negative peaks by default and fits a parabola to three samples. The Methods describe five samples around the minimum. In the Figure 1 example this changes the co-occurrences of F9 and F10 in the third recording from 1,526 to 1,898, on either side of the paper's 1,700."),
F("paper_inconsistency","paper","Several numbers disagree within the paper. The P value of Figure 1F is below 0.00001 in the Results and below 0.0005 in the legend; 70.4% is not a whole number of 28 groups; the r2 of Figure 4C is 0.98 in the Results and 0.998 in the legend; Figure 7F shows 19 signals at 15 days where the Results give 18; the Results cite a Figure 3E that does not exist."),
]
rec=dict(schema_version=3,id="tovar-2018-01",datasets=[dict(archive="crcns",id="hc-15",version="unversioned",doi="10.6080/K0VT1Q8N",relation="primary")],
 paper="doi:10.1152/jn.00659.2017",date="2026-12-22",entry="tovar-2018",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51107180564")),
 inputs=[dict(what="The paper's software, read for method details the Methods leave out (filter direction, noise estimate, coincidence windows, the rule that tags propagation pairs, the sorting parameters), which mea.py implements anew. No data were taken from it.",source="https://github.com/dbridges/mea-tools at commit 047958363df9d02ac5c33d28d8f2835a001c27cb")],
 outcomes=out,findings=findings)
open("attempts/tovar-2018-01.yaml","w").write(yaml.safe_dump(rec,sort_keys=False,width=100,allow_unicode=True))
rows="\n".join(f"| `{i}` | {'Blocked: '+BLOCK[i][0].replace('_',' ') if i in BLOCK else LAB[O[i][0]]} |" for i in order)
open("entries/tovar-2018/README.md","w").write(f"""# Tovar et al. (2018) from CRCNS hc-15

Tests the findings of [Tovar et al. (2018)](https://doi.org/10.1152/jn.00659.2017) on
[CRCNS:hc-15](https://doi.org/10.6080/K0VT1Q8N), 23 recordings of cultured mouse hippocampal neurons on
120-electrode arrays. They are the paper's example recordings; most recordings behind its population
numbers are not deposited.

| Claim | Outcome |
|---|---|
{rows}

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper found its signals, and the electrodes that carry an averaged spike, by eye. This entry uses rules
adapted from the paper's code, so most outcomes over many signals rest on an assumption. The examples with a
printed electrode map do not.

Checks made on the files: electrode labels, sampling interval, duration, conversion factor and noise level,
flat or saturated electrodes, recordings deposited twice, start times against the described hours and days,
the array type, and the pairs the archive's description lists. All electrodes of a file share one clock.
The temperatures and TTX concentrations are only in the archive's description.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/tovar-2018-01.yaml`](../../attempts/tovar-2018-01.yaml).

- `reproduce_tovar_2018.ipynb`: the analysis. It takes about eight minutes, most of it streaming and
  filtering the recordings (14 GB) and sorting spikes.
- `mea.py`: streaming a recording, spike detection, the pair tagger and spike sorting of the paper's code,
  and averaging. Other notebooks on this data set can import it.
""")
E
python $TMPDIR/build.py && python $TMPDIR/record.py && python tools/entry.py check entries/tovar-2018
grep -nP "—|–|\brather\b" entries/tovar-2018/README.md entries/tovar-2018/mea.py entries/tovar-2018/*.ipynb attempts/tovar-2018-01.yaml | head; date -u
```

```
0 error(s)
Tue Dec 22 17:10:04 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/ was ported to current Python, as the original does not run on it\./ was ported, as the original uses calls that current NumPy and pandas have removed./' $TMPDIR/results.py; sed -i 's/recordings (14 GB)/recordings (15 GB)/' $TMPDIR/record.py
python $TMPDIR/build.py && python $TMPDIR/record.py && time python tools/entry.py all entries/tovar-2018 2>&1 | tail -5
python tools/entry.py handover entries/tovar-2018; for n in 1 8 23 27 32 34 45 ; do python $TMPDIR/dump.py $n $((n+1)) | head -14; done; date -u; git status --short
```

```
Installed kernelspec registry-tovar-2018 in executed/tovar-2018/.venv/share/jupyter/kernels/registry-tovar-2018
0 error(s)
pass  reproduce_tovar_2018.ipynb  (545 s)

real	9m19.426s
user	22m27.806s
sys	1m17.781s
wrote executed/tovar-2018/handover
## 1 None
23 recordings of crcns:hc-15/unversioned reduced in 369 s
one per culture and condition: 19 ['demo2', 'avg1', 'T30', 'T33', 'T36', 'ttx0', 'ttx3', 'ttx5', 'ttx10', 'h0', 'h6', 'h25', 'd11', 'd13', 'd15', 'd17', 'd20', 'd21', 'd26']
of these at 30 C without TTX:  14 ['demo2', 'avg1', 'T30', 'ttx0', 'h0', 'h6', 'h25', 'd11', 'd13', 'd15', 'd17', 'd20', 'd21', 'd26']

## 8 ['claim:fig1b-cooccurrence-count']
demo2 (a) all six electrodes: 153  (b) F9 with F10: 192  spikes per electrode: {'F9': 203, 'F10': 431, 'F8': 483, 'G8': 317, 'E7': 942, 'D4': 590}
     variant, three samples: (a) 153 (b) 192
     variant, both polarities: (a) 153 (b) 200
demo3 (a) all six electrodes: 21  (b) F9 with F10: 1232  spikes per electrode: {'F9': 7132, 'F10': 3054, 'F8': 100, 'G8': 2448, 'E7': 5804, 'D4': 4087}
     variant, three samples: (a) 20 (b) 1232
     variant, both polarities: (a) 23 (b) 1486
[... 67 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml,collections
r=yaml.safe_load(open("attempts/tovar-2018-01.yaml"));print(collections.Counter(o["outcome"] for o in r["outcomes"]),len(r["outcomes"]),sum(bool(o.get("assumed")) for o in r["outcomes"]))
for o in r["outcomes"]: print(o["outcome"],o["claim"],"*" if o.get("assumed") else "")
E
ls executed/tovar-2018/handover entries/tovar-2018; git status --short --ignored | grep -v node_modules | head -20; ls -la scripts | head -3
```

```
Counter({'reproduced': 27, 'partially_reproduced': 10, 'not_reproduced': 8, 'blocked': 8}) 53 26
reproduced propagation-signals-in-every-recording *
not_reproduced fig1b-cooccurrence-count 
partially_reproduced fig1c-invariant-order 
partially_reproduced fig1c-first-electrode-waveform 
reproduced fig1c-f9-f10-offset 
reproduced fig1d-latency-range 
not_reproduced fig1d-latency-cv 
reproduced fig1d-next-occurrence-longer 
reproduced consecutive-electrode-interval *
reproduced fig1-example-velocity 
partially_reproduced fig1e-first-electrode-largest *
reproduced fig1f-first-electrode-peak-scaled *
not_reproduced fig1f-shallow-amplitude-decline *
reproduced fig2a-signals-per-recording *
reproduced fig2b-electrodes-per-signal *
not_reproduced electrodes-affected-share *
blocked fig2c-share-per-electrode 
reproduced spike-count-reduction *
partially_reproduced doubled-spacing *
[... 68 more lines not kept]
```

**Agent**

The attempt on Tovar et al. (2018) is written, passes the entry checks and runs from a clean environment. The verifier's handover package is built. Of 53 claims, 27 are reproduced, 10 partially reproduced, 8 not reproduced and 8 blocked. The examples with a printed electrode map match closely, but most outcomes over many signals rest on an assumption.

## 1. Outcomes

`*` marks the 26 outcomes that rest on an assumption.

| Outcome | Claims |
|---|---|
| Reproduced (27) | propagation-signals-in-every-recording\*, fig1c-f9-f10-offset, fig1d-latency-range, fig1d-next-occurrence-longer, consecutive-electrode-interval\*, fig1-example-velocity, fig1f-first-electrode-peak-scaled\*, fig2a-signals-per-recording\*, fig2b-electrodes-per-signal\*, spike-count-reduction\*, fig2d-firing-frequency\*, fig3a-cooccurrence-count, fig3c-latency-grows-with-distance\*, fig3c-mean-velocity\*, fig4b-temperature-example, fig4b-linear-fits, fig6c-ttx-amplitude-unchanged\*, ttx-array-isi, fig6de-ttx-example, detection-falls-with-amplitude\*, fig7b-emergence-and-elimination, fig7b-components-differ, fig7c-d6-always-first, fig7d-d6-amplitude-increase\*, fig7g-d6-spike-narrows, fig7h-latency-falls-then-rises, fig7h-f11-stable\* |
| Partially reproduced (10) | fig1c-invariant-order, fig1c-first-electrode-waveform, fig1e-first-electrode-largest\*, doubled-spacing\*, fig2e-sorting-efficiency\*, fig3a-averaging-reveals-electrodes\*, averaging-expands-signals\*, ttx-single-neuron-isi\*, fig7b-stable-electrodes, fig7e-expansion-contraction\* |
| Not reproduced (8) | fig1b-cooccurrence-count, fig1d-latency-cv, fig1f-shallow-amplitude-decline\*, electrodes-affected-share\*, fig4c-five-percent-per-degree\*, fig6f-ttx-slows-propagation\*, fig7f-signal-lifetimes\*, lost-signals-do-not-return\* |
| Blocked, `data_missing` (7) | fig2c-share-per-electrode, ipsc-neurons, fig4b-control-slope-flat, fig4c-temperature-resolved, fig5-axon-morphology, ttx-20nm-silences, ttx-temperature-sensitivity-unchanged |
| Blocked, `methods_underspecified` (1) | ttx-burstiness-index |

- **Closest matches:** the Figure 4B slopes are 0.145 and 0.246, against 0.147 and 0.246 in the paper. The pooled spike intervals are 79.5, 21.7 and 19.0 ms, against 78.6, 21.9 and 19.0.
- **Fragile passes:** `fig2a-signals-per-recording` passes by 0.005 of a signal. `fig3c-mean-velocity` passes only because large positive and negative velocities partly cancel.
- **Failures that say little about the paper:** `fig4c-five-percent-per-degree` and `fig6f-ttx-slows-propagation` fail because the rule for which electrodes carry a spike also lets in small unrelated dips. Outlier-resistant variants give 5.6% per degree (paper 5.2), and TTX slopes with medians of -0.13, -0.20 and -0.35.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Array type:** all 23 files name an array with 200 µm between electrodes, where the paper states 100 µm (major).
- **"Hour 25":** this recording starts 15.0 h after hour 0 by the files' own start times (major).
- **Missing recordings:** several recordings behind the examples are not deposited, including the second one at 30 °C (major).
- **Minor:** one electrode saturates in one recording, and the data description has six wrong file names and two listed pairs with few co-occurrences.

**Assumptions**
- Signals are found by a rule adapted from the paper's code, because the authors found them by eye.
- Where its two readings disagree, I adopted the one whose signal size is closest to the paper's.
- Electrodes count as carrying a spike above six times the expected noise of the average.

**Questions for the paper's authors**
1. How were signals enumerated?
2. Which averaged electrodes were counted and fitted, and were outliers removed?
3. What is the burstiness formula, and how was it applied across electrodes?
4. Which recording is Figure 1, and were events excluded?

I asked the readers nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **Partial outcomes:** some criteria give no rule for a partial result. I used "partially reproduced" when one of several conditions held, and "not reproduced" when a single condition failed.
2. **Conflicting readings:** the claims file says "either reading" for some claims and nothing for others. Where it is silent I adopted one reading for all of them.
3. **A named reading that fails its own control:** the protocol does not cover this. The electrode rule fails even between two control recordings. I kept the outcome it gives and showed the variants beside it.
4. **Index electrode:** the claims file defines it in two ways. I used the signal-finding definition and showed the other as a variant.
5. **`measured` field:** it cannot leave out one expected value. For `ttx-array-isi`, where only one of the two cultures is deposited, I omitted the field and put the values in the notes.
6. **Method defined only in a paywalled citation:** the protocol does not say how far to search. I checked the abstract, a later preprint (its text was not complete) and the code, then blocked the claim.
7. **Undeposited examples:** it is unclear whether data the archive never promised counts as `data_missing`. I recorded it as major and said that the archive presents the deposit as examples.

## 4. Runtime and failures

The two clean runs took 8 and 9 minutes, using about 6 GB in the largest process. One early development run stopped on my own range check, because a saturated electrode reached the converter's limit. I fixed the check, and nothing failed in the final run.

The working tree also shows untracked sandbox placeholders such as `.bashrc`, `.mcp.json` and `scripts`. Only `attempts/tovar-2018-01.yaml` and `entries/tovar-2018/` should be committed.

Sources for the burstiness search:
- [Kumbhare and Baron 2015, PubMed](https://pubmed.ncbi.nlm.nih.gov/25256642/)
- [Kumbhare and Baron 2015, ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0165027014003409)
- [bioRxiv 806653](https://www.biorxiv.org/content/10.1101/806653v1.full)
- [Probabilistic characterisation of firing patterns](https://www.sciencedirect.com/science/article/abs/pii/S0165027018301365)

## End of run

54 turns, 52 minutes, $5.71 at API prices, result: success.
