# mackevicius-2020 · author-revise-2 · run 49468964455

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/mackevicius-2020/verifier-2-report.md; ls entries/mackevicius-2020 entries/mackevicius-2020/*; wc -l docs/protocol.md
```

```
Tue Dec 15 05:22:50 UTC 2026
**Verifier report, round 2: mackevicius-2020-01**

The claims file has 23 claims and the attempt record has 23 outcomes, one per claim. My round-1 header said "21 claims; tests 16, blocks 5". That was my miscount: it should have said 23 claims, 18 tested and 5 blocked.

### 1. Outcomes

I agree with all 23 stated outcomes. Where an outcome rests on something that needs comment, it is listed below.

- **figs4-no-offset-response (partially_reproduced).** I gave this as reproduced in round 1; I now agree with partially reproduced.
  - Under the claim's own seed the count is 1 (row 54), and the tolerance of 0.2 admits only 2.
  - The other four seeds give 2 (cell 76), and the record marks the outcome as `seed_sensitive`.
  - The criterion names no partial outcome. The author applies the protocol's "holds in part", as for methods-isolate-vs-raised, and that is consistent.
- **overlap-singing-and-tutoring** and **fig5-tutor-dips** are also seed-sensitive, and are marked so.
  - In overlap, the code's reading at 3 of the 4 other seeds meets every count and mean (cell 73).
  - In the dips, the other seeds give 7 dips (cell 70), which would fail the counts.
- **fig3cd-nif-earlier-tighter-than-hvc (reproduced, assumed: true).** The outcome follows the criterion's mechanical rule: 16 of 16 combinations for sets (a) and (b) (cell 49). The assumption is stated, but it is only partly reasonable:
  - **Protosyllable margin.** In the protosyllable stage, "earlier" rests on medians of −11 against −10 ms, with 9 NIf units. That is 1 ms, inside one smoothing-induced bin, which is weak support for "much earlier".
  - **Choice of spike event.** HVC spikes are "the first event of each dbase". Cell 48 shows that this event is often a `(Raw)` or `HanningHighPass` detector, and nothing checks that it is the sorted unit and not a threshold crossing. Multi-unit events would widen the HVC interquartile ranges, which favours the claim.
  - **Neuron set.** The HVC se
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80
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
ls attempts 2>/dev/null | head; ls; git log --oneline | head -5; find . -path ./node_modules -prune -o -name "*mackevicius*" -print | grep -v "^./data" | head -30
```

```
adams-2017-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 483,
 "limit": 200
}
```

````
483	### 4. Lock, check and run
484	
485	```bash
486	python tools/entry.py lock entries/<name>
487	python tools/entry.py all  entries/<name>    # check, then run from a clean environment
488	```
489	
490	`lock` pins every package, with its hashes, for the entry's Python version, and records that version as
491	`python` in entry.yaml (the registry's current one for a new entry). Commit notebooks without outputs. Read the executed copy in
492	`executed/<name>/` and confirm the conclusions still match the numbers: counts
493	near a threshold can move when a random split changes.
494	
495	`run` keeps a stamp of what it ran from beside the executed copies in
496	`executed/<name>/`. When nothing it reads has changed since (the entry's files,
497	which name its Python and its datasets' versions), `run` and `all` reuse those
498	copies, say so, and execute nothing; `--fresh` executes all the same. A run of
499	yours starts with the executed copies of the entry as it is, when a run of it
500	was kept, so a session that changes nothing in the entry need not run it
501	again. Any edit to the entry makes the next `run` a real one.
502	
[... 180 more lines not kept]
````

**Agent calls Bash**

```bash
wc -l attempts/mackevicius-2020-01.yaml; grep -n "^[a-z_]*:\|^  - id:\|^  - claim\|^  - round" attempts/mackevicius-2020-01.yaml | head -120
```

```
850 attempts/mackevicius-2020-01.yaml
1:schema_version: 3
2:id: mackevicius-2020-01
3:datasets:
9:paper: doi:10.1038/s41467-020-18732-x
10:date: 2026-12-14
11:entry: mackevicius-2020
12:provenance:
23:inputs:
38:outcomes:
487:findings:
572:verifications:
581:  - claim: fig2e-projector-population-peak
596:  - claim: fig2e-projectors-song-locked
614:  - claim: fig2e-projector-latencies
622:  - claim: figs2-nonidentified-population-peak
628:  - claim: figs2-nonidentified-song-locked
648:  - claim: fig3-subsong-onset-bursts
664:  - claim: fig3c-latencies-before-onset
697:  - claim: fig3cd-nif-earlier-tighter-than-hvc
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mackevicius-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: mackevicius-2020-01
3	datasets:
4	- archive: crcns
5	  id: am-4
6	  version: unversioned
7	  doi: 10.6080/K0GQ6W0K
8	  relation: primary
9	paper: doi:10.1038/s41467-020-18732-x
10	date: 2026-12-14
11	entry: mackevicius-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 831 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat README.md; python - <<'E'
import json
for f in ['reproduce_mackevicius_2020.ipynb','models_mackevicius_2020.ipynb']:
    nb=json.load(open(f))
    print('=====',f,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        print(i,c['cell_type'],c.get('metadata',{}).get('tags'),repr(s[:100]))
E
```

```
# Mackevicius, Happ & Fee (2020) from CRCNS am-4

Tests the findings of [Mackevicius et al. (2020)](https://doi.org/10.1038/s41467-020-18732-x) that
can be tested on [CRCNS am-4](https://doi.org/10.6080/K0GQ6W0K), which holds 310 sorted units from
Nucleus Interface of juvenile zebra finches with syllable annotations and the unit spreadsheet: 89
single units recorded during singing and 103 during tutoring, 29 HVC projectors in each, as the paper
reports. The HVC side of Fig. 3d is taken from [CRCNS am-3](https://doi.org/10.6080/K01N7Z2Z), the data
set of Okubo et al. 2015, and the model claims (Figs. 7 to 9) are rerun from a Python port of the
paper's Supplementary Code 1.

| Claim | Outcome |
|---|---|
| Projector population peak 19 ms before onset, above all controls (Fig. 2e) | Partially reproduced |
| 19 of 29 projectors song-locked (Fig. 2e) | Reproduced |
| Projector latencies -41 to +25 ms, median -16 ms (Fig. 2e) | Reproduced |
| Non-identified population peak at +15 ms (Supp. Fig. 2) | Reproduced |
| 35 of 60 non-identified neurons locked, 19 after and 16 before onset (Supp. Fig. 2) | Reproduced |
| Six neurons, four projectors, recorded in subsong, bursting at onset (Fig. 3a-c) | Reproduced |
| 80%, 79% and 83% of latencies before onset by stage (Fig. 3c) | Partially reproduced |
| NIf latencies earlier and tighter than HVC (Fig. 3c,d) | Reproduced, resting on an assumption |
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb'))
for i in [12,13,19,21]:
    c=nb['cells'][i]
    print('#### CELL',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT'); print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
E
```

```
#### CELL 12
Duplicates. Rows that share bird, day, recording site and electrode could be the same unit
deposited twice. Each unit's selected spike train is hashed and compared.
#### CELL 13
import hashlib
h = {}
for r in S.index.union(T.index):
    sp = np.concatenate([np.round(f["spikes"] * 40000).astype(np.int64) + 10**10 * i for i, f in enumerate(units[r]["files"])])
    h[r] = hashlib.md5(sp.tobytes()).hexdigest()
hs = pd.Series(h)
dup = hs[hs.duplicated(keep=False)]
print("units analysed:", len(hs), "; identical spike trains:", dup.groupby(dup).apply(lambda s: list(s.index)).tolist())
key = tab.loc[hs.index, ["bird", "day", "folder", "electrode #"]].astype(str).agg("|".join, axis=1)
same_site = key[key.duplicated(keep=False)]
print("analysed rows sharing bird, day, folder and electrode:", same_site.groupby(same_site).apply(lambda s: list(s.index)).tolist())
--- OUT
units analysed: 168 ; identical spike trains: []
analysed rows sharing bird, day, folder and electrode: [[52, 53], [296, 297]]

#### CELL 19
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; grep -n "p_dn\|p_up\|\"p\"\|def run_tests\|def _test\|return pd.DataFrame" nif.py | head -30; grep -n "^def \|^    def " nif.py
```

```
369:    p_up = max(1.0 / n, np.mean(ctrl >= real - TIE * abs(real)))
370:    p_dn = max(1.0 / n, np.mean(ctrl <= real + TIE * abs(real)))
371:    return p_up, p_dn, float(real), float(np.mean(ctrl))
396:        out.update(p_up=pu, p_dn=pd_, value=st, ctrl_mean=cm)
400:def run_tests(kind, rasters, configs, seed_, n=10000, workers=3):
410:    return pd.DataFrame(res)
67:def stream_dataset(url=URL + "data.tar.gz", block_size=2**24, progress=None):
84:def parse_names(s):
93:def load_table(xlsx_bytes):
110:def _s(v):
117:    def __init__(self, d):
122:def _h5(f, o):
144:def read_dbase(mat_bytes):
153:def parse_unit(mat_bytes, event_num):
178:def build(members, keep):
196:def syllables(unit, names, mode="code", align="onset"):
222:def raster(unit, syls, extent=0.5):
237:def bin_index(t, extent):
244:def psth(t, nsyl, extent):
249:def centres(extent):
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; sed -n 140,200p nif.py; sed -n 375,412p nif.py
```

```
v = v.T
    return v.squeeze() if v.size != 1 else v.reshape(-1)[0]


def read_dbase(mat_bytes):
    """dbase from analysis.mat, MATLAB 5 (scipy) or 7.3 (HDF5) format."""
    if b"MATLAB 7.3" in mat_bytes[:128]:
        import h5py
        f = h5py.File(io.BytesIO(mat_bytes), "r")
        return _h5(f, f["dbase"])
    return sio.loadmat(io.BytesIO(mat_bytes), squeeze_me=True, struct_as_record=False)["dbase"]


def parse_unit(mat_bytes, event_num):
    """Reduce one analysis.mat to the per-file segments and the unit's selected spikes (s)."""
    d = read_dbase(mat_bytes)
    fs = float(d.Fs)
    st = np.atleast_1d(d.SegmentTimes)
    nfiles = len(np.atleast_1d(d.FileLength))
    ev = np.atleast_1d(d.EventTimes)[event_num - 1]
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb'))
for i in [47,48,49,50]:
    c=nb['cells'][i]
    print('#### CELL',i); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT'); print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
E
```

```
#### CELL 47
## fig3cd-nif-earlier-tighter-than-hvc

> The distribution of NIf latencies is much earlier and tighter than that of HVC projection
> neurons at the same stages.

HVC side from CRCNS am-3 (Okubo et al. 2015, ref. 40; its data description cites that paper,
Nature 528:352), the analysis archive `Analysis_files.tar.gz` (7.9 MB; one `dbase` per neuron with
syllable segments, selection flags and spike times, the same format as am-4) and
`docs/List_of_HVC_neurons.xls` (bird, date, age, song stage, cell name and isolation quality per
neuron, tabs HVC-RA, HVC-X and HVCp). The raw per-bird archives (about 50 GB) are not needed. Both
are read into memory. The stage is the spreadsheet's (defined from syllable durations, Fig. 3d
legend); the NIf stage is the age bin of Fig. 3c.

Latency is the same measure for both: the time of the peak of the onset-aligned PSTH (1 ms bins,
selected spikes, 19-bin boxcar, +-500 ms raster) within -100 to +100 ms (Fig. 3c legend, "Latency
is defined as time of the peak in the syllable-onset-aligned PSTH"; Methods window). The HVC paper's
own latency definition is not in the paper under test, so this is an assumption; a wider window,
-100 to +300 ms, is shown as a variant since HVC neurons burst throughout the syllable. HVC
syllables are every selected segment (am-3 labels few of them); spikes are the first event of
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && time curl -s -o am3.tgz https://crcnsarchive.s3-us-west-2.amazonaws.com/am-3/live/Analysis_files.tar.gz && curl -s -o hvc.xls https://crcnsarchive.s3-us-west-2.amazonaws.com/am-3/live/docs/List_of_HVC_neurons.xls && ls -la am3.tgz hvc.xls && md5sum am3.tgz; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && ls executed/mackevicius-2020/.venv/bin/python && executed/mackevicius-2020/.venv/bin/python - <<'E'
import tarfile, io, sys, numpy as np
sys.path.insert(0,'entries/mackevicius-2020')
import nif
mats={}
with tarfile.open('am3.tgz') as t:
    for m in t:
        if m.isfile() and m.name.endswith('.mat'): mats[m.name]=t.extractfile(m).read()
ks=sorted(mats)
d=nif.read_dbase(mats[ks[0]])
print([a for a in dir(d) if not a.startswith('_')])
import collections
cnt=0
for k in ks[:400]:
    d=nif.read_dbase(mats[k])
    ne=len(np.atleast_1d(d.EventFunctions))
    if ne>1 and cnt<8:
        cnt+=1
        print(k, 'funcs',d.EventFunctions,'src',getattr(d,'EventSources',None),'det',getattr(d,'EventDetectors',None),'thr',getattr(d,'EventThresholds',None))
        ev=np.atleast_1d(d.EventTimes); evs=np.atleast_1d(d.EventIsSelected)
        for j in range(ne):
            e=ev[j]; s=evs[j]
            e=e.ravel() if e.dtype==object else e
            tot=sum(np.size(x) for x in np.atleast_1d(e).ravel()); 
            sel=sum(int(np.sum(np.asarray(x))) for x in np.atleast_1d(s).ravel())
            print('  event',j+1,'spikes',tot,'selected',sel)
E
```

```
Exit code 1
executed/mackevicius-2020/.venv/bin/python
['ChannelFiles', 'EventFunctions', 'EventIsSelected', 'EventTimes', 'FileLength', 'Fs', 'PathName', 'SegmentIsSelected', 'SegmentTimes', 'SegmentTitles', 'SoundFiles', 'Times']
Analysis_files/HVC-RA/to2309_2011-04-19_HVC-RA-1.mat funcs ['(Raw)' '(Raw)'] src None det None thr None
  event 1 spikes 159 selected 159
  event 2 spikes 159 selected 158
Analysis_files/HVC-RA/to2309_2011-04-20_HVC-RA-1.mat funcs ['(Raw)' '(Raw)'] src None det None thr None
  event 1 spikes 440 selected 423
  event 2 spikes 440 selected 422
Analysis_files/HVC-RA/to2383_2011-05-26_HVC-RA-2.mat funcs ['(Raw)' 'HanningHighPass' '(Raw)'] src None det None thr None
  event 1 spikes 671 selected 620
  event 2 spikes 671 selected 622
Traceback (most recent call last):
  File "<stdin>", line 21, in <module>
IndexError: index 2 is out of bounds for axis 0 with size 2
```

**Agent calls Bash**

```bash
cd $TMPDIR && executed/mackevicius-2020/.venv/bin/python - <<'E'
import tarfile, io, sys, numpy as np, scipy.io as sio
mats={}
with tarfile.open('am3.tgz') as t:
    for m in t:
        if m.isfile() and m.name.endswith('.mat'): mats[m.name]=t.extractfile(m).read()
for k in ['Analysis_files/HVC-RA/to2309_2011-04-19_HVC-RA-1.mat','Analysis_files/HVC-RA/to2383_2011-05-26_HVC-RA-2.mat']:
    d=sio.loadmat(io.BytesIO(mats[k]),squeeze_me=False,struct_as_record=False)['dbase'][0,0]
    print(k, d.EventFunctions, d.EventTimes.shape, [e.shape for e in d.EventTimes.ravel()], d.ChannelFiles.shape if hasattr(d,'ChannelFiles') else None)
    print(' FileLength',d.FileLength.shape,'Times',d.Times.shape, 'PathName', d.PathName)
    for j,e in enumerate(d.EventTimes.ravel()):
        s=d.EventIsSelected.ravel()[j]
        for p in range(e.shape[0]):
            x=[np.asarray(e[p,i]).ravel() for i in range(e.shape[1])]
            ss=[np.asarray(s[p,i]).ravel() for i in range(s.shape[1])]
            print('  ev',j,'part',p,'n',sum(len(a) for a in x),'sel',sum(int(a.sum()) for a in ss), 'first', x[0][:5])
    print(' ChannelFiles', [np.asarray(c).ravel()[:2] for c in d.ChannelFiles.ravel()][:3])
E
```

```
Analysis_files/HVC-RA/to2309_2011-04-19_HVC-RA-1.mat [[array(['(Raw)'], dtype='<U5') array(['(Raw)'], dtype='<U5')]] (1, 1) [(2, 3)] (3, 1)
 FileLength (1, 3) Times (1, 3) PathName ['Data\\to2309\\2011-04-19\\HVC-RA-1']
  ev 0 part 0 n 159 sel 159 first [127060 127496 127776 128057 142105]
  ev 0 part 1 n 159 sel 158 first [127055 127490 127771 128052 142100]
 ChannelFiles [array([<scipy.io.matlab._mio5_params.mat_struct object at 0x751147f73790>],
      dtype=object), array([<scipy.io.matlab._mio5_params.mat_struct object at 0x751147d90750>],
      dtype=object), array([<scipy.io.matlab._mio5_params.mat_struct object at 0x751147d90150>],
      dtype=object)]
Analysis_files/HVC-RA/to2383_2011-05-26_HVC-RA-2.mat [[array(['(Raw)'], dtype='<U5') array(['HanningHighPass'], dtype='<U15')
  array(['(Raw)'], dtype='<U5')]] (1, 1) [(2, 18)] (18, 1)
 FileLength (1, 18) Times (1, 18) PathName ['Data\\to2383\\2011-05-26\\HVC-RA-2']
  ev 0 part 0 n 671 sel 620 first [28843 28938 29075 29148 29411]
  ev 0 part 1 n 671 sel 622 first [28853 28949 29085 29164 29420]
 ChannelFiles [array([<scipy.io.matlab._mio5_params.mat_struct object at 0x751147d675c0>],
      dtype=object), array([<scipy.io.matlab._mio5_params.mat_struct object at 0x751147d676b0>],
      dtype=object), array([<scipy.io.matlab._mio5_params.mat_struct object at 0x751147d677a0>],
      dtype=object)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && executed/mackevicius-2020/.venv/bin/python - <<'E'
import tarfile, io, sys, numpy as np, scipy.io as sio, collections
mats={}
with tarfile.open('am3.tgz') as t:
    for m in t:
        if m.isfile() and m.name.endswith('.mat'): mats[m.name]=t.extractfile(m).read()
nev=collections.Counter(); fr=[]; isi=[]; nparts=collections.Counter(); fields=collections.Counter()
for k,b in mats.items():
    if b"MATLAB 7.3" in b[:128]: nev['v73']+=1; continue
    d=sio.loadmat(io.BytesIO(b),squeeze_me=False,struct_as_record=False)['dbase'][0,0]
    fields[tuple(sorted(d._fieldnames))]+=1
    nev[d.EventTimes.size]+=1
    e=d.EventTimes.ravel()[0]; s=d.EventIsSelected.ravel()[0]; nparts[e.shape[0]]+=1
    fs=float(np.asarray(d.Fs).ravel()[0])
    n=0;ns=0;viol=0;nsp=0
    for i in range(e.shape[1]):
        x=np.asarray(e[0,i]).ravel().astype(float); ss=np.asarray(s[0,i]).ravel().astype(bool)
        n+=len(x); ns+=ss.sum()
        y=np.sort(x[ss])/fs
        if len(y)>1: viol+=np.sum(np.diff(y)<0.001); nsp+=len(y)-1
    fr.append(ns/max(n,1)); isi.append(viol/max(nsp,1))
print(nev, nparts, fields.most_common(3))
fr=np.array(fr); isi=np.array(isi)
print('selected fraction: median',np.median(fr),'share of dbases with all selected',np.mean(fr==1), 'quantiles',np.quantile(fr,[.05,.25,.5,.75]))
print('ISI<1ms among selected: median',np.median(isi),'q95',np.quantile(isi,.95),'max',isi.max(),'share >1%',np.mean(isi>0.01))
E
```

```
Counter({1: 1125}) Counter({2: 1125}) [(('ChannelFiles', 'EventFunctions', 'EventIsSelected', 'EventTimes', 'FileLength', 'Fs', 'PathName', 'SegmentIsSelected', 'SegmentTimes', 'SegmentTitles', 'SoundFiles', 'Times'), 1125)]
selected fraction: median 0.7631578947368421 share of dbases with all selected 0.013333333333333334 quantiles [0.29330099 0.56979405 0.76315789 0.89285714]
ISI<1ms among selected: median 0.0 q95 0.007494692341210604 max 0.12238805970149254 share >1% 0.041777777777777775
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n "fig3cd-nif-earlier" -A40 claims/mackevicius-2020.yaml | head -60; cat questions/mackevicius-2020.yaml | head -80; wc -l questions/mackevicius-2020.yaml
```

```
281:- id: fig3cd-nif-earlier-tighter-than-hvc
282-  statement: The distribution of NIf latencies is much earlier and tighter than that of HVC
283-    projection neurons at the same stages.
284-  source: Results, Singing-related activity of NIf neurons in juvenile birds, paragraph 4; Figure
285-    3c,d
286-  quote: we found that the distribution of latencies of NIf neurons is much earlier and tighter
287-    than that of HVC neurons
288-  data: with_inputs
289-  depends_on:
290-  - fig3c-latencies-before-onset
291-  criterion: HVC latencies are those of Okubo et al. 2015 (ref. 40), CRCNS am-3, with stages as
292-    defined there (Fig. 3d legend; 19, 104 and 814 neurons); NIf latencies as in
293-    fig3c-latencies-before-onset. The paper reports no test. Reproduced when, in each of the three
294-    stages, the NIf median latency is earlier than the HVC median and the NIf interquartile range
295-    is narrower than the HVC one; partially reproduced when this holds in two stages. The HVC
296-    latencies may be taken from the HVC paper's own definition, which the author takes from that
297-    paper and records.
298-- id: figs3-no-latency-position-correlation
299-  statement: Recordings sampled the whole extent of NIf, and response latency is not
300-    significantly correlated with the recording site's position along NIf's long axis (R2 = 0.15,
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls paper/ | head; grep -rl "" paper | head; grep -n -i "HVC projection neurons\|ref. 40\|Okubo\|19, 104\|814" paper/*.md 2>/dev/null | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -i "814\|much earlier\|HVC neurons (\|Fig. 3d\|Okubo" paper/10.1038-s41467-020-18732-x.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; sed -n 1,95p nif.py
```

```
"""Loading and measures for CRCNS am-4 (Mackevicius, Happ & Fee 2020, NIf recordings).

The data set is one 16.7 GB tar.gz (``am-4/live/data.tar.gz``) on the public S3 bucket
crcnsarchive. A tar.gz cannot be read at random, so ``stream_dataset`` reads it once, in
order, over HTTP, keeps only the annotation files (``analysis.mat``, one per unit), the unit
spreadsheet ``NIfUnits1.xlsx`` and the posting script, and counts the raw ``Audio_*``/``Neural_*``
files of each unit folder without reading them. Nothing is written to disk.

Where each parameter comes from (the analysis code is the dataset's ``code.zip``; its files are
cited by name):

- Units. Singing units are rows with ``singing? == 1``, ``hash? > 0`` and quality >= 3; tutoring
  units the same with ``tutoring? == 1`` (CalculatingSignificanceNeuronByNeuron.m, ``TestMe``).
  Projectors are ``Put Proj? == 1``. Spikes are ``EventTimes{spikeEventNum}`` (first row of the
  cell), selected spikes only (PSTH_elm.m).
- Syllables. Reading "code": selected segments whose label is in the row's ``song syl names``
  (singing) or ``T syl names`` (tutoring), ``[]`` matching an unlabelled segment (PSTH_elm.m).
  Reading "all": every segment of the file. Reading "selected": every selected segment. The
  claims file's header names "selected" and "all"; "code" is what the paper's code does.
- Raster and PSTH. 1 ms bins centred on whole ms; a spike belongs to a syllable's raster when it
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
df -h $TMPDIR | tail -1; nproc; free -g | head -2; date -u
```

```
/dev/root       145G   60G   86G  42% /tmp/claude-1001
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          11           0           2          14
Tue Dec 15 05:24:32 UTC 2026
```

**Agent calls Bash**

```bash
time ../../executed/mackevicius-2020/.venv/bin/python -c "
import nif, pickle, time
t=time.time()
members, keep = nif.stream_dataset(progress=lambda n, name: print(n, round(time.time()-t), name, flush=True) if n%20000==0 else None)
pickle.dump((members, keep), open('$TMPDIR/am4keep.pkl','wb'))
print(len(members), len(keep), sum(len(v) for v in keep.values())/1e6, 'MB')
" 2>&1 | tail -15; date -u
```

```
0 1 data
18816 317 16.614116 MB

real	10m38.641s
user	1m45.680s
sys	0m45.665s
Tue Dec 15 05:35:14 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import json
nb=json.load(open('reproduce_mackevicius_2020.ipynb'))
for i in [1,3,15,17]:
    print('#### CELL',i); print(''.join(nb['cells'][i]['source']))
E
```

```
#### CELL 1
import time, zlib, re, resource
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import nif

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
KEY = "mackevicius-2020"
def seed(claim):
    return zlib.crc32(f"{KEY}/{claim}".encode())
T0 = time.time()
N_UNIT = 10000            # controls per unit (claims header, standard choice)
N_POP_MAIN, N_POP = 5_000_000, 1_000_000   # population controls: code's reading, other readings
#### CELL 3
t0 = time.time()
members, keep = nif.stream_dataset(progress=lambda n, name: print(n, round(time.time() - t0), name[:60]) if n % 6000 == 0 else None)
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import json
nb=json.load(open('reproduce_mackevicius_2020.ipynb'))
for i in [5]:
    print('#### CELL',i); print(''.join(nb['cells'][i]['source']))
E
```

```
#### CELL 5
# files per unit folder
fold = {}
for name, size, isfile in members:
    p = name.split("/")
    if len(p) == 3 and isfile:
        kind = p[2].split("_")[0].replace(".mat", "")
        fold.setdefault(p[1], {}).setdefault(kind, [0, 0])
        fold[p[1]][kind][0] += 1
        fold[p[1]][kind][1] += size
ff = pd.DataFrame({f: {k: v[0] for k, v in d.items()} for f, d in fold.items()}).T.fillna(0).astype(int)
ff["row"] = [int(re.match(r"row(\d+)_", f).group(1)) for f in ff.index]
ff["dbase_files"] = [units[r]["nfiles"] for r in ff.row]
print("top-level files:", sorted(m[0] for m in members if m[0].count("/") == 1 and m[2]), "; unit folders:", len(ff))
print("file kinds per folder (totals):", ff.drop(columns=["row", "dbase_files"]).sum().to_dict())
print("folders where Audio, Neural and dbase file counts differ:")
print(ff[(ff.Audio != ff.Neural) | (ff.Audio != ff.dbase_files)])
print("total size of raw traces (GB):", round(sum(s for n, s, i in members if "/Audio_" in n or "/Neural_" in n) / 1e9, 2))
v73 = [r for r in units if b"MATLAB 7.3" in keep[f"data/{folders[r]}/analysis.mat"][:128]]
print("analysis.mat files in MATLAB 7.3 (HDF5) format, rows:", v73,
[... 35 more lines not kept]
```

**Agent**

Now a dev harness to examine the two row pairs on the real data.

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat > $TMPDIR/dev.py <<'E'
import pickle, sys, os
sys.path.insert(0, '.')
import numpy as np, pandas as pd, nif
members, keep = pickle.load(open(os.environ['TMPDIR'] + '/am4keep.pkl', 'rb'))
tab, folders, units = nif.build(members, keep)
S = tab[tab.SING].copy(); T = tab[tab.TUT].copy()
E
../../executed/mackevicius-2020/.venv/bin/python -i - <<'E'
exec(open(os.environ['TMPDIR']+'/dev.py').read()) if False else None
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read())
for a,b in [(52,53),(296,297)]:
    print(tab.loc[[a,b],["bird","age","folder","electrode #","spikeEventNum","SING","TUT","PROJ","Put Proj?","singing?","tutoring?","SONGSIG","TUTONSIG","quality" if "quality" in tab.columns else "bird"]].to_string())
    ua,ub=units[a],units[b]
    print(' event functions', ua['event_functions'], 'nfiles', ua['nfiles'], ub['nfiles'])
    tot_a=tot_b=coinc=0
    for fa,fb in zip(ua['files'],ub['files']):
        x,y=fa['spikes'],fb['spikes']
        tot_a+=len(x); tot_b+=len(y)
        if len(x) and len(y):
            j=np.searchsorted(y,x); 
            d=np.minimum(np.abs(x-y[np.clip(j,0,len(y)-1)]),np.abs(x-y[np.clip(j-1,0,len(y)-1)]))
            coinc+=np.sum(d<=0.0005)
    print(' spikes',tot_a,tot_b,'coincident within 0.5 ms',coinc)
E
```

```
Python 3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> >>> >>> >>> ... ... ... ... ... ... ... ... ... ... ... ... ... 
     bird  age folder  electrode #  spikeEventNum   SING   TUT   PROJ  Put Proj?  singing?  tutoring?  SONGSIG  TUTONSIG  bird
row                                                                                                                           
52   4202   42   s830            3              2  False  True   True        1.0         0          1        0         0  4202
53   4202   42   s830            3              1  False  True  False        0.0         0          1        0         0  4202
 event functions ['(Raw)', 'Unfiltered', '(Raw)', 'Unfiltered'] nfiles 19 19
 spikes 1575 334 coincident within 0.5 ms 1
     bird  age folder  electrode #  spikeEventNum   SING   TUT   PROJ  Put Proj?  singing?  tutoring?  SONGSIG  TUTONSIG  bird
row                                                                                                                           
296  6540   46   s893            1              2  False  True  False        NaN         0          1        0         1  6540
297  6540   46   s893            1              3  False  True  False        NaN         0          1        0         1  6540
 event functions ['(Raw)', 'HanningHighPass', '(Raw)'] nfiles 10 10
 spikes 3954 503 coincident within 0.5 ms 13
>>>
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat > $TMPDIR/dupcell.py <<'E'
# the rows that share a site: separate spike events of one dbase? coincident spikes against chance
def ccg(x, y, lag=0.01, b=0.0005):
    """Counts of y spikes at lags from -lag to +lag around each x spike, bins of b s."""
    edges = np.arange(-lag, lag + b / 2, b)
    h = np.zeros(len(edges) - 1)
    for t in x:
        lo, hi = np.searchsorted(y, [t - lag, t + lag])
        h += np.histogram(y[lo:hi] - t, edges)[0]
    return h
for grp in same_site.groupby(same_site).apply(lambda s: list(s.index)).tolist():
    a, b = grp
    ua, ub = units[a], units[b]
    na = sum(len(f["spikes"]) for f in ua["files"]); nb_ = sum(len(f["spikes"]) for f in ub["files"])
    dur = sum(f["length"] for f in ua["files"])
    co = 0; h = 0
    for fa, fb in zip(ua["files"], ub["files"]):
        x, y = fa["spikes"], fb["spikes"]
        if len(x) and len(y):
            j = np.clip(np.searchsorted(y, x), 1, len(y)) 
            d = np.minimum(np.abs(x - y[j - 1]), np.abs(x - y[np.minimum(j, len(y) - 1)]))
            co += int(np.sum(d <= 0.0005))
            h = h + ccg(x, y)
    print(f"rows {a} and {b}: same analysis.mat {folders[a] == folders[b]}, spike events {tab.loc[a, 'spikeEventNum']} and {tab.loc[b, 'spikeEventNum']},"
          f" {na} and {nb_} selected spikes over {dur:.0f} s; spikes of row {b} within 0.5 ms of one of row {a}: {co}"
          f" (chance about {nb_ * na / dur * 0.001:.1f})")
    print("   cross-correlogram, -10 to +10 ms in 0.5 ms bins (central 4 bins, then mean of the rest):",
          h[18:22].astype(int).tolist(), round(float(np.r_[h[:18], h[22:]].mean()), 1))
    print("   in the analyses:", {r: dict(singing=bool(tab.loc[r, "SING"]), tutoring=bool(tab.loc[r, "TUT"]), projector=bool(tab.loc[r, "PROJ"]),
                                       SONGSIG=tab.loc[r, "SONGSIG"], TUTONSIG=tab.loc[r, "TUTONSIG"]) for r in grp})
E
../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read())
hs = pd.Series({r:0 for r in S.index.union(T.index)})
key = tab.loc[hs.index, ["bird", "day", "folder", "electrode #"]].astype(str).agg("|".join, axis=1)
same_site = key[key.duplicated(keep=False)]
exec(open(os.environ['TMPDIR']+'/dupcell.py').read())
E
```

```
rows 52 and 53: same analysis.mat False, spike events 2 and 1, 1575 and 334 selected spikes over 163 s; spikes of row 53 within 0.5 ms of one of row 52: 1 (chance about 3.2)
   cross-correlogram, -10 to +10 ms in 0.5 ms bins (central 4 bins, then mean of the rest): [5, 1, 0, 5] 5.9
   in the analyses: {52: {'singing': False, 'tutoring': True, 'projector': True, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(0)}, 53: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(0)}}
rows 296 and 297: same analysis.mat False, spike events 2 and 3, 3954 and 503 selected spikes over 250 s; spikes of row 297 within 0.5 ms of one of row 296: 13 (chance about 7.9)
   cross-correlogram, -10 to +10 ms in 0.5 ms bins (central 4 bins, then mean of the rest): [11, 13, 0, 20] 18.6
   in the analyses: {296: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(1)}, 297: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(1)}}
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; sed -i 's/same analysis.mat {folders\[a\] == folders\[b\]}/same analysis.mat bytes {keep[f"data\/{folders[a]}\/analysis.mat"] == keep[f"data\/{folders[b]}\/analysis.mat"]}/' $TMPDIR/dupcell.py; sed -i 's/ (central 4 bins, then mean of the rest)/ (the 4 bins from -1 to +1 ms, then the mean of the other bins)/' $TMPDIR/dupcell.py
../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os
exec(open(os.environ['TMPDIR']+'/dev.py').read())
hs = pd.Series({r:0 for r in S.index.union(T.index)})
key = tab.loc[hs.index, ["bird", "day", "folder", "electrode #"]].astype(str).agg("|".join, axis=1)
same_site = key[key.duplicated(keep=False)]
exec(open(os.environ['TMPDIR']+'/dupcell.py').read())
E
```

```
rows 52 and 53: same analysis.mat bytes False, spike events 2 and 1, 1575 and 334 selected spikes over 163 s; spikes of row 53 within 0.5 ms of one of row 52: 1 (chance about 3.2)
   cross-correlogram, -10 to +10 ms in 0.5 ms bins (the 4 bins from -1 to +1 ms, then the mean of the other bins): [5, 1, 0, 5] 5.9
   in the analyses: {52: {'singing': False, 'tutoring': True, 'projector': True, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(0)}, 53: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(0)}}
rows 296 and 297: same analysis.mat bytes False, spike events 2 and 3, 3954 and 503 selected spikes over 250 s; spikes of row 297 within 0.5 ms of one of row 296: 13 (chance about 7.9)
   cross-correlogram, -10 to +10 ms in 0.5 ms bins (the 4 bins from -1 to +1 ms, then the mean of the other bins): [11, 13, 0, 20] 18.6
   in the analyses: {296: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(1)}, 297: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': np.int64(0), 'TUTONSIG': np.int64(1)}}
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; sed -i 's/SONGSIG=tab.loc\[r, "SONGSIG"\], TUTONSIG=tab.loc\[r, "TUTONSIG"\]/SONGSIG=int(tab.loc[r, "SONGSIG"]), TUTONSIG=int(tab.loc[r, "TUTONSIG"])/' $TMPDIR/dupcell.py
../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os, zlib
exec(open(os.environ['TMPDIR']+'/dev.py').read())
def seed(claim): return zlib.crc32(f"mackevicius-2020/{claim}".encode())
cfg=dict(how="code", extent=0.5, stat="count", index=0, win=(0.0,0.025), name="code/500/count")
R={23: nif.raster(units[23], nif.syllables(units[23], tab.loc[23,"tutor_names"], "code"), 0.5)}
for k in (0,1000,2000,3000,4000):
    d=nif.run_tests("tut", R, [cfg], seed("fig5-tutor-locked-neurons")+k, n=10000, workers=1)
    print(k, d[["row","nsyl","p_up","p_dn","latency"]].to_dict('records'), 0.05/103)
E
```

```
0 [{'row': 23, 'nsyl': 52, 'p_up': 0.0005, 'p_dn': 0.9996, 'latency': 0.013}] 0.00048543689320388353
1000 [{'row': 23, 'nsyl': 52, 'p_up': 0.0001, 'p_dn': 1.0, 'latency': 0.013}] 0.00048543689320388353
2000 [{'row': 23, 'nsyl': 52, 'p_up': 0.0002, 'p_dn': 0.9998, 'latency': 0.013}] 0.00048543689320388353
3000 [{'row': 23, 'nsyl': 52, 'p_up': 0.0006, 'p_dn': 0.9996, 'latency': 0.013}] 0.00048543689320388353
4000 [{'row': 23, 'nsyl': 52, 'p_up': 0.0002, 'p_dn': 0.9998, 'latency': 0.013}] 0.00048543689320388353
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat > $TMPDIR/am3dev.py <<'E'
import io, tarfile, os, sys, hashlib
sys.path.insert(0,'.')
import numpy as np, pandas as pd, nif, scipy.io as sio
b3=open(os.environ['TMPDIR']+'/am3.tgz','rb').read(); x3=open(os.environ['TMPDIR']+'/hvc.xls','rb').read()
mats3 = {}
with tarfile.open(fileobj=io.BytesIO(b3), mode="r:gz") as t:
    for m in t:
        if m.isfile() and m.name.endswith(".mat"):
            mats3[m.name] = t.extractfile(m).read()
rows3 = []
for tab_, d in pd.read_excel(io.BytesIO(x3), sheet_name=None).items():
    d = d.iloc[1:, :8].dropna(subset=["Bird"])
    for _, r in d.iterrows():
        fn = f"Analysis_files/{tab_}/{r.Bird}_{pd.Timestamp(r.Date).date()}_{r.Name}.mat"
        rows3.append(dict(type=tab_, bird=r.Bird, age=r.Age, stage=r.Stage, name=r.Name, iso=r.Iso, file=fn))
H = pd.DataFrame(rows3)
c5 = nif.centres(0.5)
w_wide = np.where((c5 > -0.1) & (c5 < 0.3))[0]
E
cat > $TMPDIR/am3loop.py <<'E'
out = []
for r in H.itertuples():
    u = nif.parse_unit(mats3[r.file], 1)
    t, ids, n = nif.raster(u, nif.syllables(u, [], "selected"), 0.5)
    sm = nif.smooth(nif.psth(t, n, 0.5), "box19")
    isi = np.concatenate([np.diff(f["spikes"]) for f in u["files"]])
    out.append(dict(nsyl=n, nspk=len(t), lat=float(nif.latency(sm, 0.5)) * 1000 if n else np.nan,
                    lat_wide=c5[w_wide[np.argmax(sm[w_wide])]] * 1000 if n else np.nan,
                    event_fn=u["event_functions"],
                    n_events=sio.loadmat(io.BytesIO(mats3[r.file]), squeeze_me=False, struct_as_record=False)["dbase"][0, 0].EventTimes.size,
                    sel_frac=sum(len(f["spikes"]) for f in u["files"]) / max(1, sum(f["nspk_all"] for f in u["files"])),
                    isi_viol=float(np.mean(isi < 0.001)) if len(isi) else 0.0))
H = pd.concat([H, pd.DataFrame(out)], axis=1)
E
cat > $TMPDIR/am3print.py <<'E'
print("spike events per dbase:", H.n_events.value_counts().to_dict(),
      "; the event functions are one per channel of the dbase, not per event")
print("share of detected events kept as the unit's spikes (selected): median", round(H.sel_frac.median(), 2),
      "quartiles", H.sel_frac.quantile([.25, .75]).round(2).tolist(), "; dbases with every event selected:", int((H.sel_frac == 1).sum()))
print("share of the unit's interspike intervals under 1 ms: median", H.isi_viol.median(), "95th percentile", round(H.isi_viol.quantile(.95), 4),
      "; neurons above 1%:", int((H.isi_viol > 0.01).sum()), "of", len(H))
E
time ../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os
for f in ('am3dev','am3loop','am3print'): exec(open(os.environ['TMPDIR']+f'/{f}.py').read())
H.to_pickle(os.environ['TMPDIR']+'/H.pkl')
Hv=H[H.nsyl>0]
for lab,m in (("all",Hv.nsyl>0),("RA+X",Hv.type.isin(["HVC-RA","HVC-X"])),("isi<=1%",Hv.isi_viol<=0.01)):
    for st in ("subsong","protosyll","multi syll"):
        x=Hv[m & (Hv.stage==st)].lat
        print(lab,st,len(x),np.median(x),np.subtract(*np.percentile(x,[75,25])))
E
```

```
spike events per dbase: {1: 1126} ; the event functions are one per channel of the dbase, not per event
share of detected events kept as the unit's spikes (selected): median 0.76 quartiles [0.56, 0.89] ; dbases with every event selected: 26
share of the unit's interspike intervals under 1 ms: median 0.0 95th percentile 0.0075 ; neurons above 1%: 47 of 1126
all subsong 38 -17.5 51.75
all protosyll 135 -10.0 67.5
all multi syll 558 -7.0 77.75
RA+X subsong 35 -16.0 56.0
RA+X protosyll 113 -10.0 71.0
RA+X multi syll 456 -8.5 78.0
isi<=1% subsong 38 -17.5 51.75
isi<=1% protosyll 129 -10.0 67.0
isi<=1% multi syll 540 -6.5 78.0

real	0m5.502s
user	0m6.014s
sys	0m0.103s
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; ../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os, collections
exec(open(os.environ['TMPDIR']+'/am3dev.py').read())
c=collections.Counter()
for k,b in list(mats3.items()):
    d=sio.loadmat(io.BytesIO(b),squeeze_me=False,struct_as_record=False)['dbase'][0,0]
    c[(d.EventFunctions.size, d.ChannelFiles.size, d.FileLength.size==d.ChannelFiles.size)]+=1
print(c.most_common(10))
d=sio.loadmat(io.BytesIO(mats3['Analysis_files/HVC-RA/to2309_2011-04-19_HVC-RA-1.mat']),squeeze_me=False,struct_as_record=False)['dbase'][0,0]
print(d.ChannelFiles.ravel()[0].ravel()[0]._fieldnames if hasattr(d.ChannelFiles.ravel()[0].ravel()[0],'_fieldnames') else d.ChannelFiles.ravel()[0])
E
```

```
Exit code 1
[((1, 4, True), 131), ((1, 5, True), 108), ((1, 6, True), 93), ((1, 7, True), 78), ((1, 3, True), 74), ((1, 8, True), 59), ((1, 9, True), 56), ((1, 10, True), 35), ((2, 9, True), 30), ((2, 6, True), 29)]
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
AttributeError: 'mat_struct' object has no attribute 'ravel'
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import json
nb=json.load(open('reproduce_mackevicius_2020.ipynb'))
for i in [0,14,20,68,71,74,83,84]:
    print('#### CELL',i); print(''.join(nb['cells'][i]['source']))
nb=json.load(open('models_mackevicius_2020.ipynb'))
for i in [0,16,17]:
    print('#### MCELL',i); print(''.join(nb['cells'][i]['source']))
E
```

```
#### CELL 0
# Mackevicius, Happ & Fee (2020) on CRCNS am-4

Paper: Mackevicius EL, Happ MTL, Fee MS. "An avian cortical circuit for chunking tutor song
syllables into simple vocal-motor units." Nature Communications 11, 5029 (2020),
doi:10.1038/s41467-020-18732-x. Claims: `claims/mackevicius-2020.yaml`, written from the version
of record (PMC7538968) with its Supplementary Information.

Dataset: CRCNS am-4, "Single unit electrophysiological recordings in Nucleus Interface in juvenile
birds singing and listening to a tutor, including HVC-projectors", doi:10.6080/K0GQ6W0K, read from
the public bucket at `https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/`.

Version. CRCNS data sets are not versioned (docs/archives/crcns.md), so the version is
`unversioned`: the only one published, which is what the paper names (its Data availability
points to CRCNS). Its data descriptor is version 0.6 (Aug 20, 2020), "Initial version", with no
later change listed. The files read and their MD5 sums from the data set's `checksums.md5`:

| file | MD5 |
|---|---|
| data.tar.gz | c3b518f1afbf380800b607ca35ba0726 |
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "stamp\|fresh\|def run\|parallel\|ipynb" tools/entry.py | head -60
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
33:so, without executing anything; --fresh executes all the same.
192:    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
742:    parser.add_argument("--fresh", action="store_true",
791:    return run(entry_dir, output_dir, args.timeout, args.max_minutes, args.fresh)
```

**Agent calls Bash**

```bash
cd  sed -n 20,40p tools/entry.py; sed -n 595,720p tools/entry.py
```

```
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
- each notebook has a cell tagged `sanity` that prints what was loaded;
- no notebook or helper embeds a large literal array or an encoded image, or
  reads a figure from somewhere else.

`run` builds a fresh virtual environment from the lock file and executes each
notebook through a Jupyter kernel installed in that environment, in the entry
directory. The executed copies
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; time ../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os, zlib, time
exec(open(os.environ['TMPDIR']+'/dev.py').read())
def seed(claim): return zlib.crc32(f"mackevicius-2020/{claim}".encode())
RS={r: nif.raster(units[r], nif.syllables(units[r], tab.loc[r,"song_names"]), 0.5) for r in S.index}
cfg=dict(how="code", extent=0.5, window="a", win=(-0.05, 0.025), index=0, name="code/500/a-50")
d=nif.run_tests("sing", RS, [cfg], seed("fig2e-projectors-song-locked"), n=10000, workers=4)
d["proj"]=S.loc[d.row,"PROJ"].values; d["age"]=S.loc[d.row,"age"].values
d.to_pickle(os.environ['TMPDIR']+'/sing_code.pkl')
print((d.p<=0.05/89).sum())
E
```

```
52

real	0m35.969s
user	1m44.938s
sys	0m11.763s
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat > $TMPDIR/cell49.py <<'E'
def iqr(x):
    if len(x) == 0:
        return np.nan
    q = np.percentile(x, [25, 75]); return q[1] - q[0]
def med(x):
    return np.median(x) if len(x) else np.nan
Hv = H[H.nsyl > 0]
gcode = by_name[sing_cfgs[0]["name"]]
nif_sets = {"a": gcode.lock89 & gcode.proj, "b": gcode.lock89 & (gcode.proj | (gcode.latency < 0)), "c": gcode.lock89}
stages = (("subsong", ["subsong"], ["subsong"]), ("protosyllable", ["protosyll"], ["protosyll"]),
          ("multi-syllable", ["multi syll"], ["multi syll", "motif"]))
hvc_sets = {"all": Hv.nsyl > 0, "iso>=2": pd.to_numeric(Hv.iso, errors="coerce") >= 2,
            "RA+X": Hv.type.isin(["HVC-RA", "HVC-X"]), "isi<1ms<=1%": Hv.isi_viol <= 0.01}
def nif_lat(nset, st):
    nm = nif_sets[nset]
    return gcode.loc[nm[nm].index][stage.loc[nm[nm].index] == st].latency * 1000
def hvc_lat(hset, mlab, latcol, st):
    s0, s1 = [(a, b) for s, a, b in stages if s == st][0]
    return Hv[hvc_sets[hset] & Hv.stage.isin(s0 if mlab == 0 else s1)][latcol]
rowsH = []
for hset in hvc_sets:
    for mlab in (0, 1):
        for latcol in ("lat", "lat_wide"):
            for nset in nif_sets:
                row = dict(hvc_set=hset, multi="multi syll" if mlab == 0 else "multi syll+motif", hvc_window=latcol, nif_set=nset)
                n_ok = 0
                for st, s0, s1 in stages:
                    hl = hvc_lat(hset, mlab, latcol, st); nl = nif_lat(nset, st)
                    ok = bool((med(nl) < med(hl)) and (iqr(nl) < iqr(hl)))
                    n_ok += ok
                    row[st] = f"NIf {med(nl):.0f} [{iqr(nl):.0f}] n{len(nl)} | HVC {med(hl):.0f} [{iqr(hl):.0f}] n{len(hl)}"
                row["stages_holding"] = n_ok
                rowsH.append(row)
dH = pd.DataFrame(rowsH)
print("median [IQR] latency (ms) and n per stage; a stage holds when the NIf median is earlier and its IQR narrower")
print("HVC sets: every neuron with a selected syllable; isolation quality 2 or more; the identified types HVC-RA and HVC-X")
print("only (HVCp left out); neurons with at most 1% of interspike intervals under 1 ms")
print(dH.to_string(index=False))
print("stages holding, over the", len(dH), "reading combinations:", dH.stages_holding.value_counts().sort_index().to_dict(),
      "; sets (a) and (b):", dH[dH.nif_set != "c"].stages_holding.value_counts().sort_index().to_dict())
print("main reading (all HVC neurons, multi syll, -100 to +100 ms):"); print(dH[(dH.hvc_set == "all") & (dH.multi == "multi syll") & (dH.hvc_window == "lat")].to_string(index=False))

# how firm each stage's comparison is under the main reading: NIf and HVC resampled with replacement,
# each on its own, 10,000 times; the share of resamples in which the NIf median is earlier (IQR narrower),
# and a Mann-Whitney test of NIf against HVC latencies
rng3 = np.random.default_rng(seed("fig3cd-nif-earlier-tighter-than-hvc"))
rowsB = []
for nset in ("a", "b"):
    for st, s0, s1 in stages:
        nl = nif_lat(nset, st).to_numpy(); hl = hvc_lat("all", 0, "lat", st).to_numpy()
        bn = rng3.choice(nl, (10000, len(nl))); bh = rng3.choice(hl, (10000, len(hl)))
        q_n = np.percentile(bn, [25, 50, 75], axis=1); q_h = np.percentile(bh, [25, 50, 75], axis=1)
        rowsB.append(dict(nif_set=nset, stage=st, n_nif=len(nl), n_hvc=len(hl), median_diff_ms=med(nl) - med(hl),
                          share_median_earlier=np.mean(q_n[1] < q_h[1]), share_iqr_narrower=np.mean(q_n[2] - q_n[0] < q_h[2] - q_h[0]),
                          mann_whitney_p_nif_earlier=stats.mannwhitneyu(nl, hl, alternative="less").pvalue))
print(pd.DataFrame(rowsB).round(4).to_string(index=False))
E
../../executed/mackevicius-2020/.venv/bin/python - <<'E'
import os, zlib
import numpy as np, pandas as pd
from scipy import stats
def seed(claim): return zlib.crc32(f"mackevicius-2020/{claim}".encode())
H=pd.read_pickle(os.environ['TMPDIR']+'/H.pkl')
d=pd.read_pickle(os.environ['TMPDIR']+'/sing_code.pkl').set_index('row')
d['lock89']=d.p<=0.05/89
sing_cfgs=[dict(name='x')]; by_name={'x':d}
stage = pd.cut(d.age, [0, 50, 59, 1000], labels=["subsong", "protosyllable", "multi-syllable"])
exec(open(os.environ['TMPDIR']+'/cell49.py').read())
E
```

```
median [IQR] latency (ms) and n per stage; a stage holds when the NIf median is earlier and its IQR narrower
HVC sets: every neuron with a selected syllable; isolation quality 2 or more; the identified types HVC-RA and HVC-X
only (HVCp left out); neurons with at most 1% of interspike intervals under 1 ms
    hvc_set            multi hvc_window nif_set                             subsong                        protosyllable                       multi-syllable  stages_holding
        all       multi syll        lat       a  NIf -30 [18] n4 | HVC -18 [52] n38  NIf -11 [23] n9 | HVC -10 [68] n135   NIf -27 [26] n5 | HVC -7 [78] n558               3
        all       multi syll        lat       b   NIf -31 [8] n7 | HVC -18 [52] n38 NIf -12 [24] n14 | HVC -10 [68] n135  NIf -31 [18] n12 | HVC -7 [78] n558               3
        all       multi syll        lat       c NIf -24 [44] n10 | HVC -18 [52] n38  NIf 14 [27] n30 | HVC -10 [68] n135  NIf -31 [18] n12 | HVC -7 [78] n558               2
        all       multi syll   lat_wide       a  NIf -30 [18] n4 | HVC -11 [78] n38   NIf -11 [23] n9 | HVC -5 [63] n135   NIf -27 [26] n5 | HVC 8 [100] n558               3
        all       multi syll   lat_wide       b   NIf -31 [8] n7 | HVC -11 [78] n38  NIf -12 [24] n14 | HVC -5 [63] n135  NIf -31 [18] n12 | HVC 8 [100] n558               3
        all       multi syll   lat_wide       c NIf -24 [44] n10 | HVC -11 [78] n38   NIf 14 [27] n30 | HVC -5 [63] n135  NIf -31 [18] n12 | HVC 8 [100] n558               2
        all multi syll+motif        lat       a  NIf -30 [18] n4 | HVC -18 [52] n38  NIf -11 [23] n9 | HVC -10 [68] n135   NIf -27 [26] n5 | HVC -7 [80] n869               3
        all multi syll+motif        lat       b   NIf -31 [8] n7 | HVC -18 [52] n38 NIf -12 [24] n14 | HVC -10 [68] n135  NIf -31 [18] n12 | HVC -7 [80] n869               3
        all multi syll+motif        lat       c NIf -24 [44] n10 | HVC -18 [52] n38  NIf 14 [27] n30 | HVC -10 [68] n135  NIf -3
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import json
nb=json.load(open('reproduce_mackevicius_2020.ipynb'))
for i in [42,45,67,70,73,82]:
    print('#### CELL',i); print(''.join(nb['cells'][i]['source']))
E
```

```
#### CELL 42
cs_all = SING[SING.name == sing_cfgs[0]["name"]].set_index("row")
cs_100 = SING[SING.name == sing_cfgs[1]["name"]].set_index("row")
def claim_lock(r):
    return bool(cs_all.loc[r, "p"] <= 0.05 / 29) if tab.loc[r, "PROJ"] else bool(cs_100.loc[r, "p"] <= 0.05 / 60)
for lab, rows in (("(a) 50 dph or younger", S.index[S.age <= 50]), ("(b) song stage 'subsong'", S.index[S["song stage"] == "subsong"])):
    sub = pd.DataFrame({"bird": S.loc[rows, "bird"], "age": S.loc[rows, "age"], "stage": S.loc[rows, "song stage"],
                        "proj": S.loc[rows, "PROJ"], "latency_ms": (cs_all.loc[rows, "latency"] * 1000).round(),
                        "locked_code": cs_all.loc[rows, "sig89"], "locked_claims": [claim_lock(r) for r in rows]})
    print(f"{lab}: {len(sub)} units, {int(sub.proj.sum())} projectors; locked (code) {int(sub.locked_code.sum())}, locked (claims' readings) {int(sub.locked_claims.sum())}")
    print(sub.to_string())
best = []
for name, g in SING[SING.name.str.match(r".*(a-50|/b)$")].groupby("name", sort=False):
    g = g.set_index("row"); r50 = S.index[S.age <= 50]
    best.append((name, int(g.loc[r50, "lock89"].sum())))
print("locked units of the 17 (50 dph or younger), Bonferroni 89, by reading:", best)
r_sub = S.index[S["song stage"] == "subsong"]
print("reading (b): units", len(r_sub), "projectors", int(S.loc[r_sub, "PROJ"].sum()),
      "| six units, four projectors:", len(r_sub) == 6 and int(S.loc[r_sub, "PROJ"].sum()) == 4)
bl = []
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat > $TMPDIR/edit.py <<'PYEOF'
import json, os
T = os.environ['TMPDIR']
fn = 'reproduce_mackevicius_2020.ipynb'
nb = json.load(open(fn))
C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i, s):
    C[i]['source'] = s.splitlines(keepends=True)
def rep(i, a, b):
    s = src(i); assert s.count(a) == 1, (i, a[:60]); put(i, s.replace(a, b))

# cell 0: round 2 note
rep(0, "every singing and smoothed tutoring test was rerun.\n",
    "every singing and smoothed tutoring test was rerun.\n\nRevision after verification round 2: the rows that share a recording site are checked for shared\nspikes, the spreadsheet comparison counts latency differences on whole milliseconds and prints\nthe tutoring p of row 23, and fig3cd checks the HVC spike event and adds two HVC neuron sets and\na resampling of each stage's comparison. No outcome changed.\n")

# cells 12-13: duplicates
put(12, "Duplicates. Rows that share bird, day, recording site and electrode could be the same unit\n"
        "deposited twice. Each unit's selected spike train is hashed and compared. For the rows that share\n"
        "a site, the spikes of one within 0.5 ms of a spike of the other are counted against chance (the\n"
        "product of the two spike counts over the recording time, times 1 ms) and their cross-correlogram\n"
        "is printed: one unit deposited twice would share most of its spikes, with a peak at zero lag.")
put(13, src(13).rstrip("\n") + "\n" + open(T + '/dupcell.py').read())

# cell 21: latency differences on whole ms; tutoring p of the rows that differ
rep(21, 'dl = (code_s.latency - tab.loc[code_s.index, "SONGLAT"]).abs() * 1000\n',
        'dl = ((code_s.latency - tab.loc[code_s.index, "SONGLAT"]) * 1000).round().abs()   # both on whole ms\n')
rep(21, 'dl = (code_t.latency - tab.loc[code_t.index, "TUTONLAT"]).abs() * 1000\n',
        'dl = ((code_t.latency - tab.loc[code_t.index, "TUTONLAT"]) * 1000).round().abs()\n')
rep(21, 'print(code_t.loc[code_t.dip != (tab.loc[code_t.index, "TUTONDIPSIG"] == 1), ["p_dn", "latency"]], "threshold", 0.05 / 103)\n',
        'print(code_t.loc[code_t.dip != (tab.loc[code_t.index, "TUTONDIPSIG"] == 1), ["p_dn", "latency"]], "threshold", 0.05 / 103)\n'
        'up_diff = code_t.index[code_t.up != (tab.loc[code_t.index, "TUTONSIG"] == 1)]\n'
        'print("tutoring increase, rows where it differs from TUTONSIG:"); print(code_t.loc[up_diff, ["p_up", "latency"]], "threshold", 0.05 / 103)\n'
        'for k, d in seeds_t.items():\n'
        '    print(f"  seed +{k}: p_up", d.set_index("row").loc[up_diff, "p_up"].to_dict())\n')
rep(21, '    dd["diff_ms"] = dd.mine_ms - dd.sheet_ms\n', '    dd["diff_ms"] = (dd.mine_ms - dd.sheet_ms).round()\n')

# cell 47 markdown
rep(47, "HVC\nsyllables are every selected segment (am-3 labels few of them); spikes are the first event of\neach dbase (am-3 names no event per neuron, unlike am-4's `spikeEventNum`). HVC neuron sets:\nevery neuron with at least one selected syllable, or isolation quality 2 or more; the\nmulti-syllable stage is the spreadsheet's \"multi syll\", or \"multi syll\" with \"motif\".",
    "HVC\nsyllables are every selected segment (am-3 labels few of them); spikes are the selected spikes of\nthe spike event of each dbase (am-3 names no event per neuron, unlike am-4's `spikeEventNum`; the\ncell below checks that every dbase holds a single event, how many detected events its selection\nkeeps, and the share of interspike intervals under 1 ms). HVC neuron sets: every neuron with at\nleast one selected syllable; isolation quality 2 or more; the identified projection types HVC-RA and\nHVC-X only, leaving out the list's HVCp; neurons with at most 1% of interspike intervals under 1 ms.\nThe multi-syllable stage is the spreadsheet's \"multi syll\", or \"multi syll\" with \"motif\". How firm\neach stage's comparison is, is shown by resampling NIf and HVC latencies, each on its own, and by a\nMann-Whitney test; the criterion does not use these.")

# cell 48: event, selection and ISI per HVC neuron
rep(48, "                    event_fn=u[\"event_functions\"]))\n",
        "                    event_fn=u[\"event_functions\"],\n"
        "                    n_events=sio.loadmat(io.BytesIO(mats3[r.file]), squeeze_me=False, struct_as_record=False)[\"dbase\"][0, 0].EventTimes.size,\n"
        "                    sel_frac=sum(len(f[\"spikes\"]) for f in u[\"files\"]) / max(1, sum(f[\"nspk_all\"] for f in u[\"files\"])),\n"
        "                    isi_viol=float(np.mean(isi < 0.001)) if len(isi) else 0.0))\n")
rep(48, "    sm = nif.smooth(nif.psth(t, n, 0.5), \"box19\")\n    out.append(",
        "    sm = nif.smooth(nif.psth(t, n, 0.5), \"box19\")\n    isi = np.concatenate([np.diff(f[\"spikes\"]) for f in u[\"files\"]])\n    out.append(")
rep(48, "import tarfile\n", "import tarfile\nimport scipy.io as sio\n")
pr = open(T + '/am3print.py').read().replace('"; the event functions are one per channel of the dbase, not per event"',
     '"; the event function lists are of the channels, and hold 1 to 4 entries whatever the number of events"')
put(48, src(48).rstrip("\n") + "\n" + pr)

# cell 49: new sets and resampling
put(49, open(T + '/cell49.py').read())
json.dump(nb, open(fn, 'w'), indent=1, ensure_ascii=False); open(fn, 'a').write('\n')
PYEOF
git diff --stat; tail -c 200 reproduce_mackevicius_2020.ipynb | od -c | tail -3; git show HEAD:entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb | head -c 300
```

```
0000260  \n       "   n   b   f   o   r   m   a   t   _   m   i   n   o
0000300   r   "   :       5  \n   }  \n
0000310
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "560341d3",
   "metadata": {},
   "source": [
    "# Mackevicius, Happ & Fee (2020) on CRCNS am-4\n",
    "\n",
    "Paper: Mackevicius EL, Happ MTL, Fee MS. \"An avian cortical circuit for chunking tutor song\n",
    "syllables into simple voca
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import os
p=os.environ['TMPDIR']+'/edit.py'
s=open(p).read()
s=s.replace("""'"; the event function lists are of the channels, and hold 1 to 4 entries whatever the number of events"'""",
 """'"; entries in its list of event functions:", sorted(set(len(e) for e in H.event_fn))'""")
open(p,'w').write(s)
E
grep -n "entries in its list" $TMPDIR/edit.py; python $TMPDIR/edit.py && git diff --stat
```

```
51:     '"; entries in its list of event functions:", sorted(set(len(e) for e in H.event_fn))')
 .../reproduce_mackevicius_2020.ipynb               | 116 ++++++++++++++++++---
 1 file changed, 99 insertions(+), 17 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; ../../executed/mackevicius-2020/.venv/bin/python - <<'E' 2>&1 | grep -v "^ *\(all\|iso\|RA+X\|isi\)" 
import os, zlib, json, io, hashlib, time, fsspec
import numpy as np, pandas as pd, nif
from scipy import stats
def seed(claim): return zlib.crc32(f"mackevicius-2020/{claim}".encode())
nb=json.load(open('reproduce_mackevicius_2020.ipynb'))
d=pd.read_pickle(os.environ['TMPDIR']+'/sing_code.pkl').set_index('row')
d['lock89']=d.p<=0.05/89
sing_cfgs=[dict(name='x')]; by_name={'x':d}
stage = pd.cut(d.age, [0, 50, 59, 1000], labels=["subsong", "protosyllable", "multi-syllable"])
for i in (48,49):
    print(''.join(nb['cells'][i]['source'])[-700:] if i==48 else '')
    exec(''.join(nb['cells'][i]['source']))
E
```

```
").to_dict(),
      "; Fig. 3d legend: 48 +- 4, 58 +- 10, 62 +- 12")
print("spike events per dbase:", H.n_events.value_counts().to_dict(),
      "; entries in its list of event functions:", sorted(set(len(e) for e in H.event_fn)))
print("share of detected events kept as the unit's spikes (selected): median", round(H.sel_frac.median(), 2),
      "quartiles", H.sel_frac.quantile([.25, .75]).round(2).tolist(), "; dbases with every event selected:", int((H.sel_frac == 1).sum()))
print("share of the unit's interspike intervals under 1 ms: median", H.isi_viol.median(), "95th percentile", round(H.isi_viol.quantile(.95), 4),
      "; neurons above 1%:", int((H.isi_viol > 0.01).sum()), "of", len(H))

Analysis_files.tar.gz MD5 28140604395ded3f8141c9850ba2ca25 | checksums.md5: ['28140604395ded3f8141c9850ba2ca25']
docs/List_of_HVC_neurons.xls MD5 717d2dd90504d027256a6c986ba71b7b | checksums.md5: ['717d2dd90504d027256a6c986ba71b7b']
1125 dbase files; 1126 neurons listed; 1126 listed with a file; 0 files not listed
neurons listed more than once:
     type    bird  age       stage    name iso
947  HVCp  to3563   51  multi syll  HVCp-1   2
948  HVCp  to3563   51  multi syll  HVCp-1   3
(5 s)
neurons by type and stage:
stage   motif  multi syll  protosyll  subsong  young adult   All
type                                                            
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; time ../../executed/mackevicius-2020/.venv/bin/python - <<'E' 2>&1 | tail -60
import os, zlib, json, hashlib
exec(open(os.environ['TMPDIR']+'/dev.py').read())
def seed(claim): return zlib.crc32(f"mackevicius-2020/{claim}".encode())
nb=json.load(open('reproduce_mackevicius_2020.ipynb'))
exec(''.join(nb['cells'][13]['source']))
SING=pd.read_pickle(os.environ['TMPDIR']+'/sing_code.pkl'); SING["sig89"]=SING.p<=0.05/89
sing_cfgs=[dict(name=SING.name.iloc[0])]
RT={r: nif.raster(units[r], nif.syllables(units[r], tab.loc[r,"tutor_names"]), 0.5) for r in T.index}
tut_cfgs=[dict(how="code", extent=0.5, stat="count", index=0, win=(0.0,0.025), name="code/500/count")]
TUT=nif.run_tests("tut", RT, tut_cfgs, seed("fig5-tutor-locked-neurons"), n=10000, workers=4)
TUT["up"] = TUT.p_up <= 0.05 / 103; TUT["dip"] = TUT.p_dn <= 0.05 / 103
seeds_t={k: nif.run_tests("tut", RT, tut_cfgs[:1], seed("fig5-tutor-locked-neurons") + k, n=10000, workers=4) for k in (1000,2000,3000,4000)}
exec(''.join(nb['cells'][21]['source']))
E
```

```
cross-correlogram, -10 to +10 ms in 0.5 ms bins (the 4 bins from -1 to +1 ms, then the mean of the other bins): [11, 13, 0, 20] 18.6
   in the analyses: {296: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': 0, 'TUTONSIG': 1}, 297: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': 0, 'TUTONSIG': 1}}
singing, mine x SONGSIG:
SONGSIG   0   1
sig89          
False    35   2
True      0  52
singing latency |mine - SONGLAT| (ms): median 0.0 max 6.0 ; units differing by > 1 ms: 11
tutoring, mine x TUTONSIG:
TUTONSIG   0   1
up              
False     52   1
True       0  50
tutoring dips, mine x TUTONDIPSIG:
TUTONDIPSIG   0  1
dip               
False        97  0
True          0  6
tutoring latency |mine - TUTONLAT| (ms): median 0.0 max 131.0 ; units differing by > 1 ms: 8
rows where the significance differs: [23, 113, 175]
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Tue Dec 15 05:40:07 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; cat > $TMPDIR/edit2.py <<'PYEOF'
import json
fn = 'reproduce_mackevicius_2020.ipynb'
nb = json.load(open(fn)); C = nb['cells']
def src(i): return ''.join(C[i]['source'])
def put(i, s): C[i]['source'] = s.splitlines(keepends=True)
def rep(i, a, b):
    s = src(i); assert s.count(a) == 1, (i, a[:60]); put(i, s.replace(a, b))
assert src(50).startswith("**Result: reproduced")
put(50, "**Result: reproduced, resting on the HVC latency measure and neuron set assumed here.** With the locked projectors (set a) or those plus the locked non-identified units that peak before onset (set b), the NIf median latency is earlier and the interquartile range narrower than for HVC in all three stages, under every HVC reading (32 of 32 combinations, over four HVC neuron sets, two multi-syllable stages and two windows). Under the main reading, set (a) gives NIf -30 [IQR 18], -11 [23] and -27 [26] ms against HVC -18 [52], -10 [68] and -7 [78] ms, over 38, 135 and 558 HVC neurons. Set (c), all locked NIf units, holds in two stages: its protosyllable median is +14 ms, later than HVC.\n\n"
        "How firm it is. The narrower NIf spread holds in nearly every resample (85% to 100% of 10,000, per stage and set). The earlier median is weak: in the protosyllable stage the medians differ by 1 ms (set a) or 1.5 ms (set b), and the NIf median is the earlier in only 51% or 58% of resamples; no stage but the multi-syllable one of set (b) (Mann-Whitney p = 0.023) has NIf latencies significantly earlier. The statement's \"much earlier\" is therefore supported in the subsong and multi-syllable stages, by 12 to 24 ms, and not in the protosyllable stage; the criterion asks only for an earlier median.\n\n"
        "The HVC spikes. Every am-3 dbase holds a single spike event, so there is no other event to choose; its selection flags keep a median 76% of the detected events (all of them in 26 of 1126 dbases), and the kept spikes have a median of 0 interspike intervals under 1 ms (47 neurons above 1%). These are sorted units, not threshold crossings. Leaving out the 47 neurons, or the list's HVCp neurons, changes no stage.\n\n"
        "The HVC counts by stage (39, 137 and 570 neurons, 884 with \"motif\") are not the Fig. 3d legend's 19, 104 and 814, so the HVC neurons of Fig. 3d were a selection this attempt could not repeat; their stage ages match the legend's (48, 58 and 62 dph medians). One neuron (to3563, HVCp-1, 51 dph) is listed twice in the neuron list.\n")
assert src(71).startswith("**Result: partially reproduced")
rep(71, "The rate changes do not match under any baseline: the dips average -6.0, -6.4 or -9.3 Hz (against -7 +- 0.7) and the increases +33.8 to +34.3 Hz (against +22 +- 2.2).",
        "The dip change matches under one baseline: the dips average -6.0, -6.4 or -9.3 Hz under baselines (a), (b) and (c), and -6.4 Hz is within -7 +- 0.7. The increase matches under none: the increases average +33.8 to +34.3 Hz against +22 +- 2.2.")
rep(74, "(row 23 misses the tutoring threshold)", "(row 23 misses the tutoring threshold: 5 of 10,000 controls reach it, p = 0.0005 against 0.05/103 = 0.000485)")
assert src(83).startswith("**Result: partially reproduced")
rep(83, "The criterion picks row 60, the unit the paper's code plots for Fig. 6b-d:",
        "The criterion's rule, the selective projector with n nearest 351 and F nearest 8.5, picks row 60 by a narrow margin (distance 0.690 against 0.693 for row 7); row 60 is also the unit the paper's code plots for Fig. 6b-d. It has")
rep(84, "| fig3cd-nif-earlier-tighter-than-hvc | reproduced, resting on the HVC latency measure and set: NIf earlier and tighter in all three stages (sets a and b) |",
        "| fig3cd-nif-earlier-tighter-than-hvc | reproduced, resting on the HVC latency measure and set: NIf earlier and tighter in all three stages (sets a and b, 32 of 32 HVC readings); earlier by only 1 to 1.5 ms in the protosyllable stage |")
rep(84, "| fig5-tutor-dips | partially reproduced: 6 dips, 1 projector; rate changes differ |",
        "| fig5-tutor-dips | partially reproduced: 6 dips, 1 projector; the dip change matches under one baseline (-6.4 Hz), the increase under none (+34 Hz) |")
rep(84, "putative projector in the spreadsheet, while the paper calls it an NIfHVC neuron.",
        "putative projector in the spreadsheet, while the paper calls it an NIfHVC neuron. The two pairs of\nanalysed rows that share a recording site and electrode (52 and 53, 296 and 297) are separate\nspike events of their recordings and share no more spikes than chance, so they are two units each.")
rep(84, "Its neuron counts by stage are not those of Fig. 3d, and one neuron is\nlisted twice.",
        "Every dbase holds one spike event of sorted spikes. Its neuron counts by stage are not those of\nFig. 3d, and one neuron is listed twice.")
json.dump(nb, open(fn, 'w'), indent=1, ensure_ascii=False); open(fn, 'a').write('\n')
PYEOF
python $TMPDIR/edit2.py && git diff --stat
```

```
.../reproduce_mackevicius_2020.ipynb               | 142 +++++++++++++++++----
 1 file changed, 116 insertions(+), 26 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import json
fn='reproduce_mackevicius_2020.ipynb'
nb=json.load(open(fn)); C=nb['cells']
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
rep(50,"and the kept spikes have a median of 0 interspike intervals under 1 ms (47 neurons above 1%)","and the share of the kept spikes' interspike intervals under 1 ms has a median of 0 (above 1% in 47 neurons)")
rep(84,"spike events of their recordings and share no more spikes than chance, so they are two units each.","spike events of their recordings, with no peak of shared spikes at zero lag, so they are two units each.")
json.dump(nb, open(fn,'w'), indent=1, ensure_ascii=False); open(fn,'a').write('\n')
E
git diff reproduce_mackevicius_2020.ipynb | grep "^[-+]" | grep -v '^+   "' | head -20
```

```
--- a/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb
+++ b/entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb
+    "Revision after verification round 2: the rows that share a recording site are checked for shared\n",
+    "spikes, the spreadsheet comparison counts latency differences on whole milliseconds and prints\n",
+    "the tutoring p of row 23, and fig3cd checks the HVC spike event and adds two HVC neuron sets and\n",
+    "a resampling of each stage's comparison. No outcome changed.\n",
+    "\n",
-    "deposited twice. Each unit's selected spike train is hashed and compared."
+    "deposited twice. Each unit's selected spike train is hashed and compared. For the rows that share\n",
+    "a site, the spikes of one within 0.5 ms of a spike of the other are counted against chance (the\n",
+    "product of the two spike counts over the recording time, times 1 ms) and their cross-correlogram\n",
+    "is printed: one unit deposited twice would share most of its spikes, with a peak at zero lag."
-    "print(\"analysed rows sharing bird, day, folder and electrode:\", same_site.groupby(same_site).apply(lambda s: list(s.index)).tolist())"
+    "print(\"analysed rows sharing bird, day, folder and electrode:\", same_site.groupby(same_site).apply(lambda s: list(s.index)).tolist())\n",
+    "# the rows that share a site: separate spike events of one dbase? coincident spikes against chance\n",
+    "def ccg(x, y, lag=0.01, b=0.0005):\n",
+    "    \"\"\"Counts of y spikes at lags from -lag to +lag around each x spike, bins of b s.\"\"\"\n",
+    "    edges = np.arange(-lag, lag + b / 2, b)\n",
+    "    h = np.zeros(len(edges) - 1)\n",
+    "    for t in x:\n",
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
import json
fn='reproduce_mackevicius_2020.ipynb'
nb=json.load(open(fn)); C=nb['cells']
def rep(C,i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
rep(C,13,"# the rows that share a site: separate spike events of one dbase? coincident spikes against chance","# the rows that share a site: spikes within 0.5 ms of each other, against chance")
json.dump(nb, open(fn,'w'), indent=1, ensure_ascii=False); open(fn,'a').write('\n')
fn='models_mackevicius_2020.ipynb'
raw=open(fn).read()
nb=json.loads(raw); C=nb['cells']
rep(C,16,"**Result: reproduced.** From the saved outputs, with the code's own ensemble rule:","**Result: reproduced, resting on the definitions of the three kinds made here.** From the saved\noutputs, with the code's own ensemble rule:")
rep(C,17,"| fig9-model-failure-modes | reproduced | delOutput.mat","| fig9-model-failure-modes | reproduced, resting on the kinds defined here | delOutput.mat")
json.dump(nb, open(fn,'w'), indent=1, ensure_ascii=False); open(fn,'a').write('\n')
E
git diff --stat
```

```
.../mackevicius-2020/models_mackevicius_2020.ipynb |   5 +-
 .../reproduce_mackevicius_2020.ipynb               | 142 +++++++++++++++++----
 2 files changed, 119 insertions(+), 28 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
fn='README.md'; s=open(fn).read()
for a,b in [("syllable locking with true and displaced onsets (54 against 4 units)","syllable locking with true and displaced onsets (52 units against 2 of 89); rows that share a\nrecording site, for shared spikes (two pairs, two units each); the HVC spike events of am-3 (one\nsorted event per neuron)"),
            ("against the saved runs the code ships. It takes about 15 minutes.","against the saved runs the code ships. It takes about 25 minutes."),
            ("bear on were re-run under the amended criteria. Round 1 of verification is recorded in the attempt\nrecord, with what changed in reply.","bear on were re-run under the amended criteria. Rounds 1 and 2 of verification are recorded in the\nattempt record, with what changed in reply; round 2 changed no outcome.")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(fn,'w').write(s)
E
git diff README.md | head -40
```

```
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
AssertionError: syllable locking with true and displaced onsets (54 against 4 units)
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; python - <<'E'
fn='README.md'; s=open(fn).read()
for a,b in [("syllable\nlocking with true and displaced onsets (54 against 4 units)","syllable\nlocking with true and displaced onsets (52 units against 2 of 89); rows that share a recording\nsite, for shared spikes (two pairs, two units each); the HVC spike events of am-3 (one sorted\nevent per neuron)"),
            ("locking with true and displaced onsets (54 against 4 units)","locking with true and displaced onsets (52 units against 2 of 89); rows that share a recording\nsite, for shared spikes (two pairs, two units each); the HVC spike events of am-3 (one sorted\nevent per neuron)"),
            ("against the saved runs the code ships. It takes about 15 minutes.","against the saved runs the code ships. It takes about 25 minutes."),
            ]:
    if s.count(a)==1: s=s.replace(a,b)
    else: print('miss',a[:40])
import re
a="Round 1 of verification is recorded in the attempt\nrecord, with what changed in reply."
print(s.count(a))
s=s.replace(a,"Rounds 1 and 2 of verification are recorded in the\nattempt record, with what changed in reply; round 2 changed no outcome.")
open(fn,'w').write(s)
E
git diff README.md
```

```
miss locking with true and displaced onsets (
1
diff --git a/entries/mackevicius-2020/README.md b/entries/mackevicius-2020/README.md
index f4a8f5a1..f83000e2 100644
--- a/entries/mackevicius-2020/README.md
+++ b/entries/mackevicius-2020/README.md
@@ -45,13 +45,15 @@ record, with the reasons and the differences from the paper's method, is
 [`attempts/mackevicius-2020-01.yaml`](../../attempts/mackevicius-2020-01.yaml). Three questions
 this attempt asked of a reader were answered and the claims file amended
 ([`questions/mackevicius-2020.yaml`](../../questions/mackevicius-2020.yaml)); the four claims they
-bear on were re-run under the amended criteria. Round 1 of verification is recorded in the attempt
-record, with what changed in reply.
+bear on were re-run under the amended criteria. Rounds 1 and 2 of verification are recorded in the
+attempt record, with what changed in reply; round 2 changed no outcome.
 
 Checks made on the data: counts of units, projectors, birds and units in both contexts against the
 paper; folder names against the spreadsheet; audio, neural and annotation file counts per folder;
 sampling rates; spikes and segments inside their files; duplicate spike trains (none); syllable
-locking with true and displaced onsets (54 against 4 units); the authors' per-unit results.
+locking with true and displaced onsets (52 units against 2 of 89); rows that share a recording
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat executed/mackevicius-2020/.clean-run.json executed/mackevicius-2020/result.json 2>/dev/null | head -30; cat entries/mackevicius-2020/entry.yaml | head -30
```

```
{
 "entry": "mackevicius-2020",
 "hash": "09465279400484ad8d8d6b59f2f5d7acf2a3e7c697ac1036536cb0965d5ffac7",
 "finished": 1797310732,
 "results": [
  {
   "notebook": "reproduce_mackevicius_2020.ipynb",
   "ok": true,
   "seconds": 3464,
   "sha256": "ab91e2b4f52f40d95d25437602bab69a2a02dbb94f0fc6ecdf5719f5832eee47"
  },
  {
   "notebook": "models_mackevicius_2020.ipynb",
   "ok": true,
   "seconds": 1385,
   "sha256": "031c8181bac789f35accb4917bceaa5d6b6d372db05b8ae60d651d87e7038a0b"
  }
 ]
}
{
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/  runtime_minutes: 14/  runtime_minutes: 23/' entries/mackevicius-2020/entry.yaml; python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -15; date -u
```

```
0 error(s)
Tue Dec 15 05:41:00 UTC 2026
```

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/mackevicius-2020 2>&1 | tail -30; date -u
```

```
Installed kernelspec registry-mackevicius-2020 in executed/mackevicius-2020/.venv/share/jupyter/kernels/registry-mackevicius-2020
0 error(s)
pass  reproduce_mackevicius_2020.ipynb  (2628 s)
pass  models_mackevicius_2020.ipynb  (1053 s)

real	61m34.384s
user	156m20.140s
sys	9m57.904s
Tue Dec 15 06:42:38 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb'))
for i in [13,19,21,48]:
    c=nb['cells'][i]
    print('#### CELL',i)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) or o.get('data',{}).get('text/plain',''))
c=nb['cells'][49]
txt=''.join(''.join(o.get('text','')) for o in c['outputs'])
print('\n'.join(l for l in txt.splitlines() if not l.strip().startswith(('all ','iso','RA+X','isi'))))
print(''.join(''.join(o.get('text','')) for o in nb['cells'][85]['outputs']))
E
```

```
#### CELL 13
units analysed: 168 ; identical spike trains: []
analysed rows sharing bird, day, folder and electrode: [[52, 53], [296, 297]]
rows 52 and 53: same analysis.mat bytes False, spike events 2 and 1, 1575 and 334 selected spikes over 163 s; spikes of row 53 within 0.5 ms of one of row 52: 1 (chance about 3.2)
   cross-correlogram, -10 to +10 ms in 0.5 ms bins (the 4 bins from -1 to +1 ms, then the mean of the other bins): [5, 1, 0, 5] 5.9
   in the analyses: {52: {'singing': False, 'tutoring': True, 'projector': True, 'SONGSIG': 0, 'TUTONSIG': 0}, 53: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': 0, 'TUTONSIG': 0}}

rows 296 and 297: same analysis.mat bytes False, spike events 2 and 3, 3954 and 503 selected spikes over 250 s; spikes of row 297 within 0.5 ms of one of row 296: 13 (chance about 7.9)
   cross-correlogram, -10 to +10 ms in 0.5 ms bins (the 4 bins from -1 to +1 ms, then the mean of the other bins): [11, 13, 0, 20] 18.6
   in the analyses: {296: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': 0, 'TUTONSIG': 1}, 297: {'singing': False, 'tutoring': True, 'projector': False, 'SONGSIG': 0, 'TUTONSIG': 1}}

#### CELL 19
song-locked units with true onsets: 52 ; with onsets displaced by +300 ms: 2 of 89

#### CELL 21
singing, mine x SONGSIG:
SONGSIG   0   1
sig89          
False    35   2
True      0  52
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,re
nb=json.load(open('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb'))
def out(i): return ''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
checks={27:['610','3640'],30:['19'],55:['0.0221','0.0070','35'],70:['-6.4','-6.0','-9.3'],73:['18.4','17.8','21.0'],76:['TUTLOFF','54'],82:['0.690','0.693','14.4'],52:['0.152']}
for i,ks in checks.items():
    o=out(i); print(i,[(k,k in o) for k in ks])
print(out(55)[-1500:])
E
```

```
27 [('610', True), ('3640', True)]
30 [('19', True)]
55 [('0.0221', True), ('0.0070', True), ('35', True)]
70 [('-6.4', True), ('-6.0', True), ('-9.3', True)]
73 [('18.4', True), ('17.8', True), ('21.0', True)]
76 [('TUTLOFF', True), ('54', True)]
82 [('0.690', False), ('0.693', True), ('14.4', False)]
52 [('0.152', True)]
      group song_locked  song_lat_mean  song_lat_sd  song_lat_median tutor_locked  tut_lat_mean  tut_lat_sd  tut_lat_median
    isolate       17/21          -21.2         18.1            -29.0        26/48          14.3         7.0            14.5
non-isolate       35/68           -0.0         28.2             14.0        24/55          10.3        29.3             9.5
Fisher, song-locked fraction: odds ratio 4.01, p = 0.0221
Fisher, tutor-locked fraction: odds ratio 1.53, p = 0.3266
song latency: t = -2.81, p = 0.0070; Mann-Whitney U = 148, p = 0.0035
tutor latency: t = 0.67, p = 0.5043; Mann-Whitney U = 395, p = 0.1086
isolate birds: [np.int64(4032), np.int64(4108), np.int64(4202), np.int64(4238), np.int64(4327), np.int64(4358), np.int64(4484), np.int64(4503), np.int64(4620), np.int64(4636), np.int64(5182), np.int64(5183), np.int64(5476), np.int64(5530), np.int64(6006)] ; raised by both parents: [np.int64(5223), np.int64(5564), np.int64(5614), np.int64(5709), np.int64(5739), np.int64(6293), np.int64(6330), np.int64(6443), np.int64(6540)]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb'))
print(''.join(''.join(o.get('text','')) for o in nb['cells'][82].get('outputs',[]))[:1500])
E
```

```
row  bird   window  types   n         F        p     dist
  60  4238 -50..+20      5 351 14.364083 0.000000 0.689892
   7  4108 -50..+20      6 498  6.168943 0.000015 0.693045
  94  4503 -50..+20      5 188 15.349309 0.000000 1.270189
 288  6540 -50..+20      6 370 19.734599 0.000000 1.375849
 309  6540 -50..+20      9 792 11.972335 0.000000 1.664920
  47  4202 -50..+20      5 698 16.002393 0.000000 1.871238
the criterion's choice is row 60 (Figure6_revised.m plots row 60 for Fig. 6b-d) ; mean count per type: {'R': np.float64(0.92), 'S': np.float64(0.51), 'C': np.float64(0.22), 'M': np.float64(0.33), 'P': np.float64(1.4)} ; n per type: {'R': 117, 'S': 65, 'C': 65, 'M': 39, 'P': 65}
pairs (more, less, p): [('P', 'C', '6.31e-09'), ('R', 'C', '5.37e-07'), ('P', 'M', '3.38e-05'), ('P', 'S', '9.48e-05'), ('R', 'M', '9.91e-04')]
P against S: 1.4 0.51 p = 9.477147343371319e-05
tutoring projectors with tutor types P and S (row, n, F, p, mean P, mean S, t-test p): [(4, 942, 43.43, 3.6138662429359448e-65, np.float64(0.68), np.float64(0.03), np.float64(2.141790975712163e-12)), (17, 95, 1.95, 0.10881472435811322, np.float64(0.18), np.float64(0.18), np.float64(1.0)), (33, 253, 3.1, 0.016347300002422252, np.float64(0.09), np.float64(0.22), np.float64(0.13878185215607727)), (47, 698, 16.0, 1.5376697140055451e-12, np.float64(1.02), np.float64(1.07), np.float64(0.7300194903240079)), (52, 512, 8.72, 8.252064962003211e-07, np.float64(0.92), np.float64(0.45), np.float64(0.0020975276465521903)),
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/mackevicius-2020/models_mackevicius_2020.ipynb'))
def out(i): return ''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
for i in (4,7,11,15,18): print(i, out(i)[-1200:]); print('----')
E
```

```
4 100
4000   3        84   85   83   83                85          0        15                 83
       4        96  100  100  100               100          0         0                100
       5        80   87   86   87                97          3         0                 99

reading (a), claim seed: 3 syll 82 (paper 81), 4 syll 94 (98), 5 syll 77 (79); within tolerance {3: np.True_, 4: np.True_, 5: np.True_}; all three within at 3 of 5 seeds; ranges over seeds {3: (82, 88), 4: (92, 97), 5: (69, 80)}
reading (b), claim seed: 3 syll 81 (paper 81), 4 syll 99 (98), 5 syll 77 (79); within tolerance {3: np.True_, 4: np.True_, 5: np.True_}; all three within at 4 of 5 seeds; ranges over seeds {3: (81, 86), 4: (97, 100), 5: (77, 87)}
reading (c), claim seed: 3 syll 78 (paper 81), 4 syll 98 (98), 5 syll 77 (79); within tolerance {3: np.True_, 4: np.True_, 5: np.True_}; all three within at 5 of 5 seeds; ranges over seeds {3: (78, 84), 4: (94, 100), 5: (77, 86)}
reading (d), claim seed: 3 syll 78 (paper 81), 4 syll 98 (98), 5 syll 77 (79); within tolerance {3: np.True_, 4: np.True_, 5: np.True_}; all three within at 4 of 5 seeds; ranges over seeds {3: (78, 84), 4: (95, 100), 5: (77, 87)}

----
7 , 0, 0]      78
new NIf run, seed 1061419493 (2 NIf ensembles) 1061419493       2500            3    [34, 3, 0]       0
new NIf run, seed 1061420493 (2 NIf ensembles) 1061420493        500            3     [0, 0, 0]      90
new NIf run, seed 1061420493 (2 NIf ensembles) 1061420493        992            3     [0, 0, 0]      76
new NIf run, seed 1061420493 (2 NIf ensembles) 1061420493       2500            3    [29, 2, 0]      37
new NIf run, seed 1061421493 (2 NIf ensembles) 1061421493        500            4  [0, 0, 0, 0]      90
new NIf run, seed 1061421493 (2 NIf ensembles) 1061421493        992            4  [0, 0, 0, 0]      78
new NIf run, seed 1061421493 (2 NIf ensembles) 1061421493       2500            4 [34, 0, 0, 0]       0

[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/datasets/mackevicius-2020.yaml; grep -n "datasets\b\|datasets:" -A6 schemas/attempt*.json 2>/dev/null | head -40; ls schemas
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-020-18732-x
title: An avian cortical circuit for chunking tutor song syllables into simple vocal-motor units
datasets:
- archive: crcns
  id: am-4
  relation: primary
10:    "datasets",
11-    "paper",
12-    "date",
13-    "provenance",
14-    "outcomes"
15-  ],
16-  "properties": {
--
24:    "datasets": {
25-      "description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").",
26-      "type": "array",
27-      "minItems": 1,
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 165,172p docs/protocol.md; grep -n "verifications" -A60 schemas/attempt.schema.json | grep -n '"[a-z_]*": {' | head -30
```

```
### 4. Data from outside the paper's own recordings

Say, for each claim, what data the paper's test uses (`data`, above). When the
paper relies on outside data (a model, a reference dataset, measurements of
the same cells made by another method), or deposited part of its data in
another archive, name it and where it is, as the paper gives it. The author
pins it and decides whether it can be used (author, step 4).

1:400:    "verifications": {
3:402-      "items": {
12:411-        "properties": {
13:412-          "date": {
17:416-          "kind": {
24:423-          "by": {
27:426-          "results": {
29:428-            "items": {
36:435-              "properties": {
37:436-                "claim": {
40:439-                "agrees": {
43:442-                "reason": {
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 400,520p schemas/attempt.schema.json; grep -n '"proposed"' -A40 schemas/attempt.schema.json | head -50
```

```
"verifications": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": [
          "date",
          "kind",
          "by",
          "results"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person",
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/mackevicius-2020; sed -i 's/against the saved runs the code ships. It takes about 25 minutes./against the saved runs the code ships. It takes 15 to 25 minutes./; s/from CRCNS am-3. It takes 45 to 60 minutes, of which 15 to 30/from CRCNS am-3. It takes 40 to 60 minutes, of which 10 to 30/' README.md; sed -i 's/  runtime_minutes: 23/  runtime_minutes: 20/; s/  runtime_minutes: 60/  runtime_minutes: 45/' entry.yaml; git diff entry.yaml README.md | grep "^[-+]"
```

```
--- a/entries/mackevicius-2020/README.md
+++ b/entries/mackevicius-2020/README.md
-bear on were re-run under the amended criteria. Round 1 of verification is recorded in the attempt
-record, with what changed in reply.
+bear on were re-run under the amended criteria. Rounds 1 and 2 of verification are recorded in the
+attempt record, with what changed in reply; round 2 changed no outcome.
-locking with true and displaced onsets (54 against 4 units); the authors' per-unit results.
+locking with true and displaced onsets (52 units against 2 of 89); rows that share a recording
+site, for shared spikes (two pairs, two units each); the HVC spike events of am-3 (one sorted
+event per neuron); the authors' per-unit results.
-  from CRCNS am-3. It takes 45 to 60 minutes, of which 15 to 30
+  from CRCNS am-3. It takes 40 to 60 minutes, of which 10 to 30
-  against the saved runs the code ships. It takes about 15 minutes.
+  against the saved runs the code ships. It takes 15 to 25 minutes.
--- a/entries/mackevicius-2020/entry.yaml
+++ b/entries/mackevicius-2020/entry.yaml
-  runtime_minutes: 60
+  runtime_minutes: 45
-  runtime_minutes: 14
+  runtime_minutes: 20
```

**Agent calls Bash**

```bash
cd  grep -n "runtime_minutes\|max.minutes\|max_minutes =" tools/entry.py | head
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
740:    parser.add_argument("--max-minutes", type=float, default=60,
```

**Agent calls Bash**

```bash
cd  grep -rn "runtime_minutes" tools/*.py docs/*.md | head -5
```

```
(Bash completed with no output)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    to +22 ms, median -17). Other readings give medians of -18 to -27 ms. The spreadsheet's SONGLAT\n    differs from this attempt's latency by more than 1 ms for 4 locked units, none a projector.",
 "new_string": "    to +22 ms, median -17). Other readings give medians of -18 to -27 ms. The spreadsheet's SONGLAT\n    differs from this attempt's latency by more than 1 ms for 11 singing units, 3 of them locked here\n    (rows 36, 103 and 158, by 2 to 4 ms), none a projector. Since round 2 the differences are\n    counted on whole milliseconds; the earlier count of 18 included differences of exactly 1 ms that\n    rounding pushed above 1."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    needed. With the locked projectors (set a) or those plus the locked non-identified units that\n    peak before onset (set b), the NIf median latency is earlier and the interquartile range\n    narrower than HVC's in all three stages under every HVC reading (16 of 16 combinations). Main\n    reading, set (a), median [IQR] NIf -30 [18], -11 [23] and -27 [26] ms against HVC -18 [52], -10\n    [68] and -7 [78] ms over 38, 135 and 558 HVC neurons. The protosyllable medians are close (-11\n    or -12 against -10 ms). Set (c), all locked NIf units, holds in two stages (protosyllable median\n    +14 ms). Which side a difference comes from.",
 "new_string": "    needed. With the locked projectors (set a) or those plus the locked non-identified units that\n    peak before onset (set b), the NIf median latency is earlier and the interquartile range\n    narrower than HVC's in all three stages under every HVC reading (32 of 32 combinations, over\n    four HVC neuron sets, two multi-syllable stages and two windows). Main reading, set (a), median\n    [IQR] NIf -30 [18], -11 [23] and -27 [26] ms against HVC -18 [52], -10 [68] and -7 [78] ms over\n    38, 135 and 558 HVC neurons. Set (c), all locked NIf units, holds in two stages (protosyllable\n    median +14 ms). How firm it is. Resampling NIf and HVC latencies, each on its own, 10,000\n    times, the NIf spread is the narrower in 85% to 100% of resamples per stage and set, but the\n    NIf median is the earlier in only 51% (set a) and 58% (set b) of resamples in the protosyllable\n    stage, where the medians differ by 1 and 1.5 ms; a Mann-Whitney test finds NIf significantly\n    earlier only in the multi-syllable stage of set (b) (p = 0.023; 0.21 to 0.42 elsewhere). The\n    criterion asks for an earlier median, which holds; the statement's \"much earlier\" holds in the\n    subsong and multi-syllable stages (12 to 24 ms) and not in the protosyllable stage. The HVC\n    spikes. Every am-3 dbase holds a single spike event, whose selection flags keep a median 76% of\n    the detected events (all of them in 26 of 1126 dbases); among the kept spikes the share of\n    interspike intervals under 1 ms has a median of 0 and is above 1% in 47 neurons. The spikes are\n    sorted units, not threshold crossings; leaving out those 47 neurons, or the list's HVCp neurons,\n    changes no stage. Which side a difference comes from."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "  - HVC neurons are every listed neuron with a selected syllable, or isolation quality 2 or more;\n    the multi-syllable stage is the list's \"multi syll\", or \"multi syll\" with \"motif\". All readings\n    are shown and give the same result for sets (a) and (b).",
 "new_string": "  - HVC neurons are every listed neuron with a selected syllable; isolation quality 2 or more; the\n    identified projection types HVC-RA and HVC-X only; or neurons with at most 1% of interspike\n    intervals under 1 ms. The multi-syllable stage is the list's \"multi syll\", or \"multi syll\" with\n    \"motif\". All readings are shown and give the same result for sets (a) and (b). The list pools\n    HVC-RA, HVC-X and HVCp neurons, and the Fig. 3d legend does not say which entered it."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    applied to every\n    selected segment and the first spike event of each am-3 dbase.",
 "new_string": "    applied to every\n    selected segment and the selected spikes of the one spike event each am-3 dbase holds."
}
```

```
<tool_use_error>String to replace not found in file.
String:     applied to every
    selected segment and the first spike event of each am-3 dbase.</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    selected segment and the first spike event of each am-3 dbase.",
 "new_string": "    selected segment and the selected spikes of the one spike event each am-3 dbase holds."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    has 51; the one unit that differs (row 23) is near the threshold.",
 "new_string": "    has 51; the one unit that differs (row 23) is at the threshold, 5 of 10,000 controls reaching\n    it (p = 0.0005 against 0.05/103 = 0.000485), and locked under three of the four other seeds (p\n    = 0.0001, 0.0002, 0.0006 and 0.0002)."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    under the four other seeds 6, 7, 7 and 6. No baseline reading gives the rate changes; the dips\n    average -6.0, -6.4 or -9.3 Hz (readings a, b, c) and the increases +33.8 to +34.3 Hz. The\n    header's readings give 1 to 9 dips.",
 "new_string": "    under the four other seeds 6, 7, 7 and 6. The dips average -6.0, -6.4 or -9.3 Hz (baselines a,\n    b, c), so the dip change is within -7 +- 0.7 under baseline (b) only; the increases average\n    +33.8 to +34.3 Hz, outside +22 +- 2.2 under every baseline. The header's readings give 1 to 9\n    dips."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "  notes: The criterion picks row 60, the unit Figure6_revised.m plots for Fig. 6b-d. It has 351",
 "new_string": "  notes: The criterion's rule, the selective projector with n nearest 351 and F nearest 8.5, picks\n    row 60 by a narrow margin (distance 0.690 against 0.693 for row 7); row 60 is also the unit\n    Figure6_revised.m plots for Fig. 6b-d. It has 351"
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "- claim: fig9-model-failure-modes\n  outcome: reproduced\n  notebook: models_mackevicius_2020.ipynb",
 "new_string": "- claim: fig9-model-failure-modes\n  outcome: reproduced\n  assumed: true\n  notebook: models_mackevicius_2020.ipynb"
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "  statement: The Results do not say how isolate and parent-raised birds were compared. Fisher's\n    test on the song-locked fractions (17/21 against 37/68) gives p = 0.040 and a t-test on their\n    latencies p = 0.006. Could the authors say which test found no difference?",
 "new_string": "  statement: The Results do not say how isolate and parent-raised birds were compared. Fisher's\n    test on the song-locked fractions (17/21 against 35/68) gives p = 0.022 and a t-test on their\n    latencies p = 0.0070. Could the authors say which test found no difference?"
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/mackevicius-2020-01.yaml",
 "old_string": "    with the claim's own seed, 13 are singing-only and 7 locked in both, because row 23 misses the\n    tutoring threshold.",
 "new_string": "    with the claim's own seed, 13 are singing-only and 7 locked in both, because row 23 misses the\n    tutoring threshold (p = 0.0005 against 0.000485; 5 of 10,000 controls reach it)."
}
```

```
The file attempts/mackevicius-2020-01.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> attempts/mackevicius-2020-01.yaml <<'E'
- date: '2026-12-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 2. The full executed notebooks with the conclusion cells and summaries, the helper
    modules, the claims file, the attempt record with its round-1 responses and the paper's full
    text. Its report is transcripts/mackevicius-2020/verifier-2-report.md. None of the record's
    findings is rated critical, so no finding was put to it for review.
  results:
  - claim: fig2e-projector-population-peak
    agrees: true
    outcome: partially_reproduced
    reason: Agrees with all 23 stated outcomes. Round-1 point resolved, the lines of
        Figure2_revised.m and Figure5_revised.m are quoted (cell 25).
    response: No change.
  - claim: fig2e-projectors-song-locked
    agrees: true
    outcome: reproduced
    reason: Agrees. Round-1 point 1 resolved, nif.py:292 now stores float64, with ties counted (l.
        332, 369-370); every test was rerun. The README's "syllable locking with true and displaced
        onsets (54 against 4 units)" is not supported, cell 19 prints "52 ; with onsets displaced by
        +300 ms 2 of 89", a stale pre-fix number. Cell 21 contradicts itself, it first prints "units
        differing by > 1 ms 18" (singing) and "15" (tutoring), then lists only 12 and 8 such units.
    response: The README now gives 52 units against 2 of 89. Cell 21 now counts latency differences
        on whole milliseconds, as both latencies are on 1 ms bins; the count and the list now agree,
        11 singing and 8 tutoring units. The extra units of the first count differed by exactly 1 ms,
        which floating-point rounding put above 1.
  - claim: fig2e-projector-latencies
    agrees: true
    outcome: reproduced
    reason: Agrees. The record's "SONGLAT differs ... for 4 locked units, none a projector" comes
        from the shorter list of cell 21, so it cannot be confirmed to be complete.
    response: With the corrected cell 21 the list is complete, 11 singing units, 3 of them locked here
        (rows 36, 103 and 158), none a projector; row 23, which differs by exactly 1 ms, is no longer
        in it. The notes say so. Outcome unchanged.
  - claim: figs2-nonidentified-population-peak
    agrees: true
    outcome: reproduced
    reason: Agrees with all 23 stated outcomes.
    response: No change.
  - claim: figs2-nonidentified-song-locked
    agrees: true
    outcome: reproduced
    reason: Agrees. Round-1 point 5 resolved, the a-50 rows are marked as the code's window (cell 39).
    response: No change.
  - claim: fig3-subsong-onset-bursts
    agrees: true
    outcome: reproduced
    reason: Agrees with all 23 stated outcomes.
    response: No change.
  - claim: fig3c-latencies-before-onset
    agrees: true
    outcome: partially_reproduced
    reason: Agrees. Round-1 points 2 and 6 resolved, it is now judged under box19, so partially
        reproduced, and each group is now locked from its own window (cells 42 and 45). Point 7 (the
        half-bin offset of the even-length kernels) is unchanged in nif.py 269-274; it still does
        not affect a conclusion, because box19 decides.
    response: No change. Point 7 is left as it is, since box19, an odd-length kernel, decides every
        outcome.
  - claim: fig3cd-nif-earlier-tighter-than-hvc
    agrees: true
    outcome: reproduced
    reason: The outcome follows the criterion's mechanical rule, 16 of 16 combinations for sets (a)
        and (b) (cell 49). The assumption is stated, but it is only partly reasonable. In the
        protosyllable stage "earlier" rests on medians of -11 against -10 ms, with 9 NIf units, 1 ms,
        inside one smoothing-induced bin, which is weak support for "much earlier". HVC spikes are
        "the first event of each dbase"; cell 48 shows that this event is often a (Raw) or
        HanningHighPass detector, and nothing checks that it is the sorted unit and not a threshold
        crossing; multi-unit events would widen the HVC interquartile ranges, which favours the
        claim. The HVC set (39/137/570) is not Fig. 3d's (19/104/814), and all three am-3 types
        (HVC-RA, HVC-X and HVCp) are pooled. NIf stage is by age, while HVC stage is by song; the
        record states this mismatch.
    response: Checked and the assumption revised. Every am-3 dbase holds a single spike event (cell
        48); the (Raw) and HanningHighPass names are its list of event functions, with 1 to 4
        entries, not a choice of event. Its selection flags keep a median 76% of detected events,
        and the kept spikes have a median share of 0 interspike intervals under 1 ms (above 1% in 47
        of 1126 neurons), so they are sorted units. Two HVC sets were added, the identified types
        HVC-RA and HVC-X without HVCp, and neurons with at most 1% of intervals under 1 ms; sets (a)
        and (b) now hold in 32 of 32 combinations. A resampling of each stage (cell 49) shows the
        narrower NIf spread is firm (85% to 100% of resamples), while the earlier median in the
        protosyllable stage is not (51% and 58% of resamples; Mann-Whitney p = 0.42 and 0.33). The
        outcome stays reproduced, as the criterion asks only for an earlier median; the notes say
        that "much earlier" does not hold in the protosyllable stage.
  - claim: figs3-no-latency-position-correlation
    agrees: true
    outcome: partially_reproduced
    reason: Agrees with all 23 stated outcomes.
    response: No change.
  - claim: methods-isolate-vs-raised
    agrees: true
    outcome: partially_reproduced
    reason: Agrees. Finding 10 says "Fisher's test on the song-locked fractions (17/21 against 37/68)
        gives p = 0.040 and a t-test on their latencies p = 0.006"; cell 55 prints 35/68, Fisher p =
        0.0221 and t-test p = 0.0070. These are pre-float64 numbers.
    response: Finding 10 now gives 35/68, Fisher p = 0.022 and t-test p = 0.0070.
  - claim: fig4-singing-syllable-selectivity
    agrees: true
    outcome: reproduced
    reason: The code's set is a third reading beside the criterion's (a) and (b), neither of which
        gives 8 units. It is the only selection that gives 8 units from 2 birds, so the assumption is
        stated and reasonable.
    response: No change.
  - claim: fig4e-example-neuron-singing
    agrees: true
    outcome: reproduced
    reason: Agrees with all 23 stated outcomes. Round-1 point 8 put to a reader.
    response: No change.
  - claim: fig5g-tutoring-population-peak
    agrees: true
    outcome: partially_reproduced
    reason: Agrees with all 23 stated outcomes.
    response: No change.
  - claim: fig5-tutor-locked-neurons
    agrees: true
    outcome: reproduced
    reason: Agrees. The record's "the one unit that differs (row 23) is near the threshold" is not
        supported; cell 21 prints the p-values only for the dip mismatches (an empty frame), and row
        23's p for an increase is never printed. Where its tutoring p lies bears on overlap and on
        the 50-against-51 count.
    response: Cell 21 now prints the tutoring p of the rows that differ from TUTONSIG under each seed.
        Row 23 has p = 0.0005 against 0.000485 (5 of 10,000 controls reach it) and 0.0001, 0.0002,
        0.0006 and 0.0002 under the four other seeds. The notes say so. Outcome unchanged.
  - claim: fig5-tutor-dips
    agrees: true
    outcome: partially_reproduced
    reason: Seed-sensitive and marked so; the other seeds give 7 dips (cell 70), which would fail the
        counts. Cell 71 and the record's notes say "The rate changes do not match under any baseline
        the dips average -6.0, -6.4 or -9.3 Hz (against -7 +- 0.7)"; the -6.4 Hz of baseline (b) is
        inside -7 +- 0.7 (cell 70). Only the increase fails under every baseline. The outcome is
        unaffected.
    response: Cell 71, the summary and the notes now say the dip change is within tolerance under
        baseline (b) and the increase under none. Outcome unchanged.
  - claim: overlap-singing-and-tutoring
    agrees: true
    outcome: partially_reproduced
    reason: Seed-sensitive and marked so; the code's reading at 3 of the 4 other seeds meets every
        count and mean (cell 73).
    response: Row 23's tutoring p is now printed (cell 21) and given in cell 74 and the notes. Outcome
        unchanged.
  - claim: figs4-no-offset-response
    agrees: true
    outcome: partially_reproduced
    reason: Gave this as reproduced in round 1; now agrees with partially reproduced. Under the
        claim's own seed the count is 1 (row 54), and the tolerance of 0.2 admits only 2. The other
        four seeds give 2 (cell 76), and the record marks the outcome as seed_sensitive. The
        criterion names no partial outcome; the author applies the protocol's "holds in part", as
        for methods-isolate-vs-raised, and that is consistent.
    response: No change.
  - claim: fig6-tutoring-syllable-selectivity
    agrees: true
    outcome: reproduced
    reason: Agrees with all 23 stated outcomes.
    response: No change.
  - claim: fig6d-example-neuron-tutoring
    agrees: true
    outcome: partially_reproduced
    reason: The record's "The criterion picks row 60, the unit Figure6_revised.m plots" is not
        supported as worded; the criterion picks the selective neuron with n nearest 351 and F nearest
        8.5 and does not name the code's unit. Row 60 is still the nearest by cell 82's distance
        (0.690 against row 7's 0.693), so the outcome stands.
    response: Cell 83 and the notes now say the criterion's rule picks row 60 by a narrow margin
        (0.690 against 0.693 for row 7), and that row 60 is also the code's unit.
  - claim: model-ensemble-formation-success
    agrees: true
    outcome: reproduced
    reason: Agrees with both this and fig8bc. The README says the models notebook "takes about 15
        minutes"; models cell 18 prints 1383 s, about 23 minutes.
    response: The README now says 15 to 25 minutes; this run took 1051 s.
  - claim: fig8a-combined-model-chain-splitting
    agrees: true
    outcome: partially_reproduced
    reason: The split rule is set by the author and stated. The claim holds on the shipped NIf output
        in 6 of 6 seeds, and on the README path in 2 of 5 runs (cell 7, models notebook). Partially
        reproduced is fair.
    response: No change.
  - claim: fig8bc-model-syllable-durations
    agrees: true
    outcome: partially_reproduced
    reason: Agrees. The Fig. 8c part holds only when readouts that never fall silent are counted as
        lasting the window, and the Fig. 8b part fails at 50 ms with the code's seed (cell 11).
    response: No change.
  - claim: fig9-model-failure-modes
    agrees: true
    outcome: reproduced
    reason: The record does not mark this assumed, but the three kinds are defined by the author on
        the code's rule (cell 13). It should arguably carry assumed true. The outcome holds
        regardless.
    response: Marked assumed, and the result cell and summary of the models notebook say the outcome
        rests on the kinds defined here.
E
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/mackevicius-2020-01.yaml'))
print(len(d['verifications']), len(d['verifications'][1]['results']), [o['claim'] for o in d['outcomes']]==[r['claim'] for r in d['verifications'][1]['results']])
E
```

```
2 23 True
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='attempts/mackevicius-2020-01.yaml'; s=open(p).read()
a="""        23's p for an increase is never printed. Where its tutoring p lies bears on overlap and on
        the 50-against-51 count.
    response: Cell 21 now prints the tutoring p of the rows that differ from TUTONSIG under each seed.
        Row 23 has p = 0.0005 against 0.000485 (5 of 10,000 controls reach it) and 0.0001, 0.0002,
        0.0006 and 0.0002 under the four other seeds. The notes say so. Outcome unchanged."""
b="""        23's p for an increase is never printed. Where its tutoring p lies bears on overlap and on
        the 50-against-51 count. Possible duplicate units, cell 13 prints the analysed row pairs [52,
        53] and [296, 297], which share bird, day, folder and electrode. Only exact spike-train
        identity was tested; nothing checks spike-time overlap or whether both members enter the
        same count, so a double-counted unit cannot be excluded. If either pair turned out to be one
        unit deposited twice, that would be a critical finding.
    response: Cell 21 now prints the tutoring p of the rows that differ from TUTONSIG under each seed.
        Row 23 has p = 0.0005 against 0.000485 (5 of 10,000 controls reach it) and 0.0001, 0.0002,
        0.0006 and 0.0002 under the four other seeds. The notes say so. Cell 13 now checks the two
        pairs, all four of them tutoring units, with 296 and 297 both locked (TUTONSIG). Each pair is
        two spike events of its recording (events 2 and 1; 2 and 3) in different dbase files, with
        1575 against 334 and 3954 against 503 spikes; 1 and 13 spikes of the smaller fall within 0.5
        ms of the larger's, against about 3 and 8 by chance, and their cross-correlograms have no peak
        at zero lag (the bins from -1 to +1 ms hold 5, 1, 0, 5 and 11, 13, 0, 20 against means of 5.9
        and 18.6 in the other bins). Each pair is two units, so there is no finding. Outcome
        unchanged."""
assert s.count(a)==1; s=s.replace(a,b)
a="""        record states this mismatch.
    response: Checked and the assumption revised."""
b="""        record states this mismatch. One neuron of the am-3 list (to3563 HVCp-1) is listed twice,
        with one file; this is minor and appears only in the notes, with no finding.
    response: Checked and the assumption revised."""
assert s.count(a)==1; s=s.replace(a,b)
a="""        outcome stays reproduced, as the criterion asks only for an earlier median; the notes say
        that "much earlier" does not hold in the protosyllable stage."""
b="""        outcome stays reproduced, as the criterion asks only for an earlier median; the notes say
        that "much earlier" does not hold in the protosyllable stage. The doubly listed am-3 neuron
        is left in the notes and not made a finding: am-3 enters this attempt as an input, not as one
        of its datasets, and a finding about the data is shown on the page of the attempt's dataset,
        am-4. Both entries are counted in the HVC multi-syllable set (558 of 1126), which cannot move
        a median or quartile by more than a fraction of a millisecond."""
assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -5; ls tools
```

```
error: attempts/mackevicius-2020-01.yaml: not valid YAML: mapping values are not allowed in this context
  in "<unicode string>", line 956, column 52
1 error(s)
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 954,957p attempts/mackevicius-2020-01.yaml; grep -n ": [^ ]" attempts/mackevicius-2020-01.yaml | awk -F: '$1>870' | grep -v "^[0-9]*:  *[a-z_-]*: \|^[0-9]*:  *- [a-z_]*: " | head
```

```
outcome stays reproduced, as the criterion asks only for an earlier median; the notes say
        that "much earlier" does not hold in the protosyllable stage. The doubly listed am-3 neuron
        is left in the notes and not made a finding: am-3 enters this attempt as an input, not as one
        of its datasets, and a finding about the data is shown on the page of the attempt's dataset,
873:- date: '2026-12-15'
956:        is left in the notes and not made a finding: am-3 enters this attempt as an input, not as one
```

**Agent calls Bash**

```bash
cd  sed -i '956s/not made a finding: am-3 enters/not made a finding, since am-3 enters/' attempts/mackevicius-2020-01.yaml; grep -n -- "—\|rather" attempts/mackevicius-2020-01.yaml entries/mackevicius-2020/README.md | head; python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  grep -c "26 of 1126 dbases" attempts/mackevicius-2020-01.yaml entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb; sed -i 's/26 of 1126 dbases/26 of the 1126 listed neurons/' attempts/mackevicius-2020-01.yaml entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb; grep -n "(all of them in 26" -A1 attempts/mackevicius-2020-01.yaml; grep -c -- "—\| rather" entries/mackevicius-2020/*.ipynb; git diff --stat; date -u
```

```
attempts/mackevicius-2020-01.yaml:1
entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb:1
208:    the detected events (all of them in 26 of the 1126 listed neurons); among the kept spikes the share of
209-    interspike intervals under 1 ms has a median of 0 and is above 1% in 47 neurons. The spikes are
entries/mackevicius-2020/models_mackevicius_2020.ipynb:0
entries/mackevicius-2020/reproduce_mackevicius_2020.ipynb:0
 attempts/mackevicius-2020-01.yaml                  | 262 +++++++++++++++++++--
 entries/mackevicius-2020/README.md                 |  12 +-
 entries/mackevicius-2020/entry.yaml                |   4 +-
 .../mackevicius-2020/models_mackevicius_2020.ipynb |   5 +-
 .../reproduce_mackevicius_2020.ipynb               | 142 +++++++++--
 5 files changed, 372 insertions(+), 53 deletions(-)
Tue Dec 15 06:44:59 UTC 2026
```

**Agent**

Record and notebook text are done. Starting the final full run so the executed copies match the committed entry.

**Agent calls Bash**

```bash
cd  time python tools/entry.py all entries/mackevicius-2020 2>&1 | tail -6; date -u
```

```
Installed kernelspec registry-mackevicius-2020 in executed/mackevicius-2020/.venv/share/jupyter/kernels/registry-mackevicius-2020
0 error(s)
pass  reproduce_mackevicius_2020.ipynb  (2619 s)
pass  models_mackevicius_2020.ipynb  (1179 s)

real	63m31.264s
user	156m30.084s
sys	10m5.900s
Tue Dec 15 07:48:33 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/mackevicius-2020/reproduce_mackevicius_2020.ipynb'))
def out(i): return ''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
for i,ks in {13:['1575 and 334','3954 and 503','[5, 1, 0, 5]','[11, 13, 0, 20]'],19:['52 ;','2 of 89'],21:['> 1 ms: 11','> 1 ms: 8','0.0005','3 of them locked'],27:['610','3640'],
             48:['{1: 1126}','median 0.76','26','47 of 1126'],49:['{3: 32}','0.5077','0.5809','0.0225','0.4247','0.3279'],55:['0.0221','0.0070','35/68'],70:['-6.4','-6.0','-9.3'],73:['18.4','17.8','21.0'],82:['0.6899','0.693'],52:['0.152']}.items():
    o=out(i); print(i,[(k,k in o) for k in ks])
m=json.load(open('executed/mackevicius-2020/models_mackevicius_2020.ipynb'))
print(''.join(''.join(o.get('text','')) for o in m['cells'][18]['outputs']))
print(''.join(''.join(o.get('text','')) for o in m['cells'][15]['outputs'])[-300:])
E
python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -2; git status --short
```

```
13 [('1575 and 334', True), ('3954 and 503', True), ('[5, 1, 0, 5]', True), ('[11, 13, 0, 20]', True)]
19 [('52 ;', True), ('2 of 89', True)]
21 [('> 1 ms: 11', True), ('> 1 ms: 8', True), ('0.0005', True), ('3 of them locked', True)]
27 [('610', True), ('3640', True)]
48 [('{1: 1126}', True), ('median 0.76', True), ('26', True), ('47 of 1126', True)]
49 [('{3: 32}', True), ('0.5077', True), ('0.5809', True), ('0.0225', True), ('0.4247', True), ('0.3279', True)]
55 [('0.0221', True), ('0.0070', True), ('35/68', True)]
70 [('-6.4', True), ('-6.0', True), ('-9.3', True)]
73 [('18.4', True), ('17.8', True), ('21.0', True)]
82 [('0.6899', False), ('0.693', True)]
52 [('0.152', True)]
total run time 1177 s; peak memory: this process 0.53 GB, largest worker 0.60 GB

east one of each kind: True ; seeds with at least one of each: 5 of 5
ranges over the 5 seeds: {'kind_deletion': (10, 21), 'kind_improvisation': (1, 4), 'kind_duplication': (12, 18)}
sizes of improvised sets (neurons), claim seed: [3, 4]
runs at the claim seed with more ensembles than syllables: 19

0 error(s)
 M attempts/mackevicius-2020-01.yaml
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/    response: The README now says 15 to 25 minutes; this run took 1051 s./    response: The README now says 15 to 25 minutes; the final run took 1177 s./' attempts/mackevicius-2020-01.yaml; grep -n "1177 s" attempts/mackevicius-2020-01.yaml; python tools/entry.py check entries/mackevicius-2020 2>&1 | tail -1; python tools/entry.py run entries/mackevicius-2020 2>&1 | tail -2; date -u
```

```
1055:    response: The README now says 15 to 25 minutes; the final run took 1177 s.
0 error(s)
pass  models_mackevicius_2020.ipynb  (1179 s, reused)
reused the executed copies of 2026-12-15 07:48 UTC: nothing the run reads has changed since (hash 668251aee7ad). Nothing was executed and no environment was built; --fresh runs it again.
Tue Dec 15 07:48:57 UTC 2026
```

**Agent**

I've worked through the round-2 report, re-run the entry and recorded the round. The final `python tools/entry.py all entries/mackevicius-2020` passed: the analysis notebook took 2619 s and the models notebook 1179 s. The checks report 0 errors. Nothing is committed.

**Outcomes:** none changed and none is proposed. The verifier agreed with all 23, and round 2 is recorded under `verifications` with its reasons and my response for each claim. No finding is rated critical, so the round has no `findings` entries.

**Points that bore on a conclusion:**
- **Possible duplicate units (rows 52/53 and 296/297):** each pair is two units, so there is no critical finding.
  - Each pair is two different spike events of its recording, stored in different files.
  - Few spikes coincide: 1 and 13, against about 3 and 8 expected by chance.
  - The cross-correlograms show no peak at zero lag.
  - The check is now in notebook cell 13.
- **fig3cd, which HVC spikes are used:**
  - Every am-3 file holds a single spike event, and its selection flags keep a median 76% of the detected events. Very few of the kept intervals are under 1 ms (above 1% in only 47 of 1126 neurons), so these are sorted units, not threshold crossings.
  - I added two HVC neuron sets: HVC-RA and HVC-X without HVCp, and neurons with clean intervals. The claim still holds in 32 of 32 combinations.
- **fig3cd, the 1 ms protosyllable margin:**
  - A resampling test shows the narrower NIf spread is firm, but the earlier NIf median holds in only 51% and 58% of resamples in the protosyllable stage.
  - I kept "reproduced" because the criterion asks only for an earlier median. The notes now say "much earlier" does not hold in that stage.
- **Row 23:** its tutoring p is now printed: 0.0005 against a threshold of 0.000485. It is locked under 3 of the 4 other seeds, and the record gives these values.

**Text corrected:**
- **README:** the locking check now says 52 units against 2 of 89, and the models notebook time says 15 to 25 minutes. The runtimes in `entry.yaml` are updated to match.
- **Finding 10:** now 35/68, Fisher p = 0.022 and t-test p = 0.0070.
- **Dip result (cell 71, summary, notes):** the dip change is within tolerance under baseline (b); only the increase fails under every baseline.
- **fig6d:** the criterion's rule picks row 60 by a narrow margin (0.690 against 0.693 for row 7), and row 60 is also the unit the paper's code plots.
- **Cell 21:** the two counts disagreed (18 against 12) because floating-point rounding pushed exact 1 ms differences above 1. Counting on whole milliseconds makes them agree at 11 singing and 8 tutoring units. As a result, the fig2e latency notes now say 3 locked units differ from the spreadsheet, not 4, none a projector.
- **fig9:** now marked `assumed: true`, with the models notebook's result and summary saying so.

**Not done:**
- The neuron listed twice in the am-3 list is not a finding, only a note. am-3 enters this attempt as an input, not one of its datasets, so a finding would appear on am-4's page. I recorded this in the response.
- The half-bin offset of the even-length kernels (round-1 point 7) is left as it is, because the 19-bin boxcar decides every outcome.
- No new question went to a reader, since the report names no new place where the claims file misreads the paper.

## End of run

78 turns, 146 minutes, $6.62 at API prices, result: success.
