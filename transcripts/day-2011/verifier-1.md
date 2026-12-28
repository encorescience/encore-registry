# day-2011 · verifier-1 · run 51188252284

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f | grep -v '^./.claude' | head -100; wc -c $(find . -name '*.ipynb' -o -name '*.py' -o -name '*.y*ml' | grep -v .claude); cat docs/protocol.md 2>/dev/null | head -300
```

```
./.bashrc
./.idea
./bunfig.toml
./.bash_profile
./day-2011.yaml
./package.json
./.yarnrc.yml
./.npmrc
./.env.test
./.env.production
./paper/am-1.data-description.txt
./paper/10.1152-jn.00468.2011.pdf
./paper/10.1152-jn.00468.2011.txt
./.env.test.local
./.github
./.vscode
./.env.production.local
./hvc.py
./package-lock.json
./.gitmodules
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat day-2011.yaml
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7b073e8f-db09-4e7e-96b8-34b5671e6348/tool-results/bpbwbjiyy.txt

Preview (first 2KB):
# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
# criterion comes from it.
#
# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
# supplement.
#
# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
#
# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat hvc.py; cat paper/am-1.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_day_2011.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--> OUT', o['output_type'], list(o.get('data',{}))); print(t[:6000])
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7b073e8f-db09-4e7e-96b8-34b5671e6348/tool-results/bjt2xoiwn.txt

Preview (first 2KB):
 1373 12898 91923 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Day et al. (2011) from CRCNS am-1

Paper: Day NF, Kerrigan SJ, Aoki N, Nick TA (2011). Identification of single neurons in a forebrain network.
*J Neurophysiol* 106:3205-3215. [doi:10.1152/jn.00468.2011](https://doi.org/10.1152/jn.00468.2011). The claims file was
written from the version of record; the paper has no supplement and links no analysis code.

Data set: [CRCNS am-1](http://crcns.org/data-sets/aa/am-1), doi:10.6080/K0SF2T3M, version `unversioned`. CRCNS does not
version its data sets and the paper cites none, so there is one version to use. The MD5 sums of its files, printed in the data
check, make a later change detectable. The files are read in place from the public bucket.

What it holds: tetrode recordings of HVC in anesthetized zebra finches, 29 sessions from 21 birds, with the raw traces, the
authors' sorted clusters and features, stimulus times and per-trial antidromic latencies. It holds adults and juveniles; this
paper's quantitative sample is of adults over 130 days.
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "day-2011.yaml"
}
```

```
1	# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
4	# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
5	# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
6	# criterion comes from it.
7	#
8	# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
9	# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
10	# read from rendered PDF pages 2 to 9, and quotes are cut around them. The paper refers to no
11	# supplement.
12	#
13	# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
14	# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
15	#
16	# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
17	# hemisphere recorded with a 4-tetrode NeuroNexus array (a4x1, shanks 150 um apart, rostrocaudal),
18	# 15 channels (one site of one tetrode was given up to record sound), 22.05 kHz, 300 to 10,000 Hz,
19	# in 10- to 15-min sessions. Bipolar electrodes in Area X and RA, one stimulated at a time, single
20	# 200-us monophasic pulses at 0.5 Hz, 20 to 400 uA, at the beginning and end of each session, with
[... 662 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "hvc.py"
}
```

```
1	"""Loading and measures for the zebra finch HVC tetrode data of CRCNS am-1.
2	
3	Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, doi:10.1152/jn.00468.2011.
4	Data set crcns:am-1/unversioned (doi:10.6080/K0SF2T3M).
5	
6	Each zip holds one session of one bird: the raw recording (a MATLAB Data Acquisition file named
7	data*.txt), and one folder per tetrode with the detected events, their features, and the authors'
8	sorted clusters. The zips are opened in place on the public S3 bucket; nothing is written to disk.
9	
10	What the files hold (the archive describes them in one line each; the rest was found here):
11	
12	- `<t-file>_<k>.t`: every spike of cluster k, in samples from the start of the recording, big-endian
13	  uint32 after an MClust text header. The header says tenths of milliseconds; they are samples.
14	- `cluster<k>.mat`: `spktimesWithStim`, the same spikes, and `spktimes`, the authors' spontaneous
15	  subset. In some folders the subset covers another period (see `spontaneous`).
16	- `*_energy.fd`, `*_energyD1.fd`, `*_wavePC1.fd`: the features of every event on 4 channels.
17	- `stimtimes.mat`: stimulus times in samples, found by the authors in each tetrode's recording.
18	- `latency<k>.mat`: `lat`, the authors' latency (ms) and stimulus time (s) for each driven spike.
19	- `twv.mat`, `twvlong.mat`: 22- and 64-point waveforms of every event, in volts, sign inverted
20	  (Toolbox/prep4Clust.m: `dat=-dat`, "biggest spikes are usually downward deflecting").
[... 411 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/am-1.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/nb.txt | head -c 29000
```

```
##### [0] markdown
# Reproducing Day et al. (2011) from CRCNS am-1

Paper: Day NF, Kerrigan SJ, Aoki N, Nick TA (2011). Identification of single neurons in a forebrain network.
*J Neurophysiol* 106:3205-3215. [doi:10.1152/jn.00468.2011](https://doi.org/10.1152/jn.00468.2011). The claims file was
written from the version of record; the paper has no supplement and links no analysis code.

Data set: [CRCNS am-1](http://crcns.org/data-sets/aa/am-1), doi:10.6080/K0SF2T3M, version `unversioned`. CRCNS does not
version its data sets and the paper cites none, so there is one version to use. The MD5 sums of its files, printed in the data
check, make a later change detectable. The files are read in place from the public bucket.

What it holds: tetrode recordings of HVC in anesthetized zebra finches, 29 sessions from 21 birds, with the raw traces, the
authors' sorted clusters and features, stimulus times and per-trial antidromic latencies. It holds adults and juveniles; this
paper's quantitative sample is of adults over 130 days.

Random draws (interval shuffles, a bootstrap) use the seed of each claim, `zlib.crc32(b"day-2011/<claim id>")`, and four more.

| Claim | Status |
|---|---|
| results-antidromic-yield | blocked: needs all 41 implanted birds |
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/nb.txt').read()
i=t.index('##### [13]')
open(os.environ['TMPDIR']+'/a.txt','w').write(t[i:i+27000]);open(os.environ['TMPDIR']+'/b.txt','w').write(t[i+27000:])
print(len(t)-i)
E
wc -c $TMPDIR/[ab].txt
```

```
65899
27000 /tmp/claude-1001/a.txt
38899 /tmp/claude-1001/b.txt
65899 total
```

**Agent calls Bash**

```bash
cat $TMPDIR/a.txt
```

```
##### [13] code
def pick(features, kinds):
    m = features.shape[1] // 3
    return features[:, np.concatenate([np.arange(k * m, (k + 1) * m) for k in kinds])]


rows = []
for s in adult + [FIG7]:
    for tet, t in data[s]["tets"].items():
        for k, x in t["clusters"].items():
            m = np.isin(t["event_times"], x)
            assert m.sum() == x.size
            l12, i12 = hvc.quality(t["features"], m)
            l8, i8 = hvc.quality(pick(t["features"], (0, 2)), m)
            target = next((r["target"] for r in table if (r["session"], r["tet"], r["clu"]) == (s, tet, k)), "")
            rows.append(dict(session=s, bird=bird[s], tet=tet, clu=k, target=target, spikes=x.size, L12=l12, ID12=i12,
                             L8=l8, ID8=i8, viol=hvc.violations(x), half=m.mean() > 0.5))
q = pd.DataFrame(rows)


[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/b.txt
```

```
<persisted-output>
Output too large (38KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7b073e8f-db09-4e7e-96b8-34b5671e6348/tool-results/b1z5ow4tj.txt

Preview (first 2KB):
53 spikes, 4 of them at [5.44 5.76 6.17 6.3 ] ms, all in collision trials; with them the mean is 7.93 ms and the SD 598 us


##### [23] code
d, t = data["7327"], data["7327"]["tets"][3]
x, stim = t["clusters"][2], t["stim"].astype(float)
ref = onsets["7327"][[np.abs(d["stim"] - v).argmin() for v in stim]]
before = np.array([(v - x[x < v].max(initial=-10**9)) / FS * 1000 for v in ref])
print("Spike to artefact, trials with a spike in the 3 ms before it (ms: trials):",
      dict(zip(*(a.tolist() for a in np.unique(before[before < 3].round(2), return_counts=True)))))
m, s = summary([FIG5], "listed")[0]
after = (x[None] - stim[:, None]) / FS * 1000
for name, col in (("spike at most 1.5 ms before the artefact", before <= 1.5 + 0.5 / FS * 1000),
                  ("at most 1.5 ms before the deposited stimulus time", hvc.collided(x, stim, 1.5)),
                  ("all trials with a triggering spike (up to 2 ms)", before <= 2.0)):
    print(f"\ncollision trials = {name}: {col.sum()}; other trials without a spike in the 2 ms before: {(before > 2).sum()}")
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 $TMPDIR/b.txt
```

```
53 spikes, 4 of them at [5.44 5.76 6.17 6.3 ] ms, all in collision trials; with them the mean is 7.93 ms and the SD 598 us


##### [23] code
d, t = data["7327"], data["7327"]["tets"][3]
x, stim = t["clusters"][2], t["stim"].astype(float)
ref = onsets["7327"][[np.abs(d["stim"] - v).argmin() for v in stim]]
before = np.array([(v - x[x < v].max(initial=-10**9)) / FS * 1000 for v in ref])
print("Spike to artefact, trials with a spike in the 3 ms before it (ms: trials):",
      dict(zip(*(a.tolist() for a in np.unique(before[before < 3].round(2), return_counts=True)))))
m, s = summary([FIG5], "listed")[0]
after = (x[None] - stim[:, None]) / FS * 1000
for name, col in (("spike at most 1.5 ms before the artefact", before <= 1.5 + 0.5 / FS * 1000),
                  ("at most 1.5 ms before the deposited stimulus time", hvc.collided(x, stim, 1.5)),
                  ("all trials with a triggering spike (up to 2 ms)", before <= 2.0)):
    print(f"\ncollision trials = {name}: {col.sum()}; other trials without a spike in the 2 ms before: {(before > 2).sum()}")
    for w, half in (("(a) +/- 1.6 ms", 1.6), ("(b) +/- 3 SD", 3 * s)):
        in_window = (np.abs(after - m) <= half).any(1)
        print(f"   {w:14s} ({m - half:.2f} to {m + half:.2f} ms): antidromic spike in {in_window[col].sum()} of {col.sum()} collision trials,",
              f"{in_window[before > 2].sum()} of {(before > 2).sum()} others")
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20001 $TMPDIR/b.txt
```

```
) 12 features, component of the waveforms as recorded L-ratio 0.00006, isolation distance 57.6
    (b) 12 features, waveforms divided by their energy L-ratio 0.00004, isolation distance 176.2
    12 features as deposited (*.fd) L-ratio 0.00010, isolation distance 141.6

Mahalanobis distance from the spontaneous spikes in the three dimensions of Fig. 6D (their own maximum 4.8):
   antidromic   n    49, median  3.99, 5th to 95th percentile 2.46 to 6.70, within the spontaneous maximum 34 (69.4%)
   collided     n    30, median  1.65, 5th to 95th percentile 0.49 to 4.31, within the spontaneous maximum 29 (96.7%)
   spontaneous  n   274, median  1.48, 5th to 95th percentile 0.61 to 2.91, within the spontaneous maximum 274 (100.0%)
   other events n 20124, median  7.21, 5th to 95th percentile 6.26 to 8.34, within the spontaneous maximum 8 (0.0%)
   median distance from the centre of the other events (in their own SDs): {'antidromic': 17.4, 'collided': 14.8, 'spontaneous': 13.4}
   within the range of the spontaneous spikes on each axis: {'antidromic': '49%', 'collided': '80%'}

Stimuli outside collisions with a spike of the cluster at the antidromic latency: 49 of 52
In the others, the tetrode's events within 1.6 ms of that latency, by cluster: [['unsorted', 'unsorted'], ['unsorted', 'unsorted'], ['unsorted']]

--> OUT display_data ['image/png', 'text/plain']
<Figure size 650x500 with 1 Axes>
--> OUT stream []
one in four of the other events is drawn; 174 of 20124 other events and 0 of the cluster's lie beyond the axes

[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/im.py <<'E'
import json,sys,base64,os
nb=json.load(open('reproduce_day_2011.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        p=o.get('data',{}).get('image/png')
        if p:
            f=f"{os.environ['TMPDIR']}/c{i}_{j}.png"; open(f,'wb').write(base64.b64decode(p if isinstance(p,str) else ''.join(p))); print(f)
        if o['output_type']=='error': print('ERR',i)
print([c.get('execution_count') for c in nb['cells']])
E
python3 -I $TMPDIR/im.py
curl -s 'https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=am-1/' | grep -o '<Key>[^<]*</Key><LastM[^>]*>[^<]*\|<Size>[0-9]*' | head -100
curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/CONDITIONS.txt | head -40; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/am-1/filelist.txt | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i 'burst\|distance\|L-ratio\|conditional\|shuffl\|parameters\|dimension\|simultaneous' paper/10.1152-jn.00468.2011.txt | head -120
```

Result: not kept, because it reads the paper's text.

**Agent**

The notebook, the helper module and the claims file are read, and the archive listing confirms that R-493 has no file. Next I'm checking the figures, the key paper passages and the helper functions.

**Agent calls Bash**

```bash
sed -n 1,30p paper/10.1152-jn.00468.2011.txt; sed -n 195,350p paper/10.1152-jn.00468.2011.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 350,620p paper/10.1152-jn.00468.2011.txt; grep -n -i 'submitted\|accepted' paper/10.1152-jn.00468.2011.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c20_1.png"
}
```

Result: no output.

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c23_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c27_1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c28_1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np
try:
    import hvc
except Exception as e:
    print('import',e); import types
    sys.modules['fsspec']=types.ModuleType('fsspec'); import hvc
from itertools import combinations
sd=dict(zip("6091 6293 6399 6741 6838 9306".split(),[38,124,80,51,104,89]))
rd=dict(zip("6091 6293 6399 6741 6838 9306".split(),[37.1,124,80,37,104,89]))
for nm,D in(('listed',sd),('README',rd)):
    for k in D:
        v=np.array([D[j] for j in D if j!=k])/1000; print(nm,'no',k,v.mean().round(4),v.std(ddof=1).round(4),abs(v.mean()-.078)<=.035,abs(v.std(ddof=1)-.035)<=.0035)
rng=np.random.default_rng(0)
# conditional + shuffle under independence
st=[(0,600.)]
p=np.sort(rng.uniform(0,600,1200));o=np.sort(rng.uniform(0,600,1500))
print('cond',hvc.conditional(p,o),'expect',1-np.exp(-2*.01),.02)
s=hvc.shuffle_isi(p,st,rng);print(np.allclose(np.sort(np.diff(s)),np.sort(np.diff(p))),s.size)
print(hvc.conditional(np.array([1.,1.004,2.]),np.array([1.002,3.])))
# quality
x=rng.normal(size=(500,12));y=rng.normal(size=(5000,12))+8
F=np.vstack([x,y]);m=np.r_[np.ones(500,bool),np.zeros(5000,bool)];print('q',hvc.quality(F,m), 'half',hvc.quality(np.vstack([x,y[:100]]),m[:600]))
print('viol',hvc.violations(np.array([0,10,1000,2000])))
print('bursts',hvc.bursts(np.array([0,.004,.008,.1,.2,.204]),5))
stim=np.arange(1,21)*44100; sp=stim+int(.005*22050)+rng.integers(-2,3,20)
l,c=hvc.latencies(np.sort(np.r_[sp,rng.integers(0,9e5,300)]),stim);print('lat',np.nanmean(l),c)
print('coll',hvc.collided(np.array([100-33]),np.array([100]),1.5),hvc.collided(np.array([100-34]),np.array([100]),1.5))
tr={(1,1):np.array([1.0]),(1,2):np.array([1.03]),(2,1):np.array([1.05]),(3,1):np.array([1.09]),(4,1):np.array([1.2])}
print('pop',hvc.population_windows(tr[(1,1)],(1,1),tr),hvc.population_windows(tr[(1,1)],(1,1),{k:v for k,v in tr.items() if k!=(3,1)}))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /opt /usr/bin/python3* ; which -a python python3 uv; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy fsspec 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config

/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipelinesagent-cache
pipx
pipx_bin
post-generation
primer
runner-cache
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, hvc
rng=np.random.default_rng(1)
r=[hvc.conditional(np.sort(rng.uniform(0,600,1200)),np.sort(rng.uniform(0,600,1500))) for _ in range(200)]
print(np.mean(r,0),'expect .0198 .02')
# stim_free, spontaneous
F=hvc.FS
s=dict(stim=(np.r_[np.arange(10,60,2),np.arange(500,560,2)]*F),clustered_end=600)
print(hvc.stim_free(s)); s['stim']=np.arange(10,60,2)*F; print(hvc.stim_free(s))
# false-positive rate of wilcoxon: single & mean of 100 shuffles, independent low-rate poisson pairs
from scipy.stats import wilcoxon
P=[];Q=[]
for k in range(60):
    a=[];b=[];c=[]
    for j in range(83):
        p=np.sort(rng.uniform(0,600,int(rng.choice([30,65,120,210,390]))));o=np.sort(rng.uniform(0,600,int(rng.integers(50,1500))))
        sh=[hvc.conditional(hvc.shuffle_isi(p,[(0,600)],rng),o)[0] for _ in range(20)]
        a.append(hvc.conditional(p,o)[0]);b.append(sh[0]);c.append(np.mean(sh))
    P.append((wilcoxon(a,b).pvalue<.05,wilcoxon(a,c).pvalue<.05));Q.append(np.median(a)>np.median(c))
print('null rejection single/mean',np.mean(P,0))
E
$TMPDIR/v/bin/python $TMPDIR/u.py; grep -n 'TRIODE\|channels' $TMPDIR/nb.txt | head -20
curl -s -H 'Accept: text/html' http://crcns.org/data-sets/aa/am-1/about-am-1 | sed 's/<[^>]*>//g' | grep -v '^\s*$' | grep -i -n 'version\|audit\|song\|playback\|session' | head
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| results-antidromic-yield | blocked (data_missing) | The archive listing has 29 session zips from 21 birds, 12 of them adults. All have an identified unit, so the 41 and 35 denominators cannot be obtained. Only a lower bound on the "11 animals" could be counted. |
| results-final-sample | partially_reproduced | On the paper's 12 features: 13 units, 6 HVCX, 7 HVCRA, 9 animals (cell 17). HVCRA and animals match; the total and HVCX do not, at zero tolerance. The exact 12/5/7/9 needs the notebook's 8-feature variant, which drops 6293 T3C1 at L-ratio 0.1026. |
| results-units-and-sessions | partially_reproduced | 127 units, 12 sessions and a maximum of 21 match. The minimum is 4 against 5 ± 0.5, on both feature sets (cell 18). All four values match only for the clusters as deposited (132; 5 to 21), which is not the criterion's count. |
| fig2-hvcx-ensemble | not_reproduced | O-365 has an identified HVCX, but 21 units pass, not 15 (tolerance 0, cell 19). |
| fig3-hvcra-ensemble | not_reproduced | O-236 has an identified HVCRA, but 17 units pass (16 on 8 features), not 15 (cell 19). |
| fig4-hvcra-burst-captured | reproduced | All 4 bursts of at least four spikes are complete at both thresholds (1 of 1 under the 5 ms limit). The burst at 554.65 s has intervals of 3.85, 4.04 and 4.90 ms, like those of Fig. 4 (cell 20). |
| results-hvcra-burst-rate | blocked (methods_underspecified) | None of the 8 named combinations matches (cell 21). Without sub-1-ms intervals, some pooled readings match at limits of 7 to 9 ms but none at 5 or 10 ms. The outcome therefore depends on a burst limit the paper never gives. |
| fig5a-example-latency | reproduced | 8.09 ms and 120 us over 49 trials. Each epoch alone gives 109 to 111 us, also within tolerance (cell 22). |
| fig5b-collision | reproduced | Antidromic spike in 0 of 31 collision trials and 49 of 52 others, under both windows (cell 23). |
| results-latency-hvcx | reproduced | Six units: 3.38 to 9.92 ms, mean 5.34, SD 2.32, under readings (a) and (b) (cell 24). This is reading (ii). A five-unit sample also matches unless 6293 or 6091 is the unit dropped. |
| results-latency-hvcra | reproduced | 3.52 to 8.09 ms, mean 5.40, SD 1.80; all within tolerance, and the mean is within 10% (cell 24). |
| results-latency-variability | reproduced, resting on an assumption | The `listed` reading, both epochs, gives 0.0810 ± 0.0323 and 0.0730 ± 0.0271 ms; all four match (cell 25). The HVCX SD fails under `band`, `3 SD`, `artefact` and each epoch alone. |
| fig6ab-hvcra-cluster-isolated | partially_reproduced | On 12 features: (a) L-ratio 0.00006, isolation distance 57.6; (b) 0.00004 and 176.2. Neither matches, but both pass the cut-offs (cell 26). The 8-feature variant gives 0.00097 and 120.87, but the claims file says a variant does not decide. |
| fig6c-waveforms-similar | reproduced | The medians have the same shape and channel order (1, 3, 2, 4). The antidromic median has a pre-trough deflection, clearest on channels 3 and 4 (about −11 to −12 mV against −2 to 0) (cell 27). |
| fig6d-coclustering | partially_reproduced (borderline) | The cluster passes all quantitative criteria and lies far from the noise. However, only 34 of 49 antidromic spikes are within the spontaneous maximum distance, and 49% are within its range on all three axes (cell 28). They sit at the edge of the cloud, not inside it. |
| fig7-three-hvcx-simultaneous | reproduced | Latencies are 9.47, 10.85 and 6.68 ms. Nine 1.2-s windows have all three units active with at least 12 units in total (cell 29). T3C4 has 1.16% violations, above the paper's own limit. |
| fig8-unit-prefers-bos | blocked (data_missing) | No R-493 file is in the archive listing, and the README says no auditory stimuli were presented in these sessions. No part is testable. |
| fig8-hvcx-precise-to-bos | blocked (data_missing) | Same reason. |
| fig9ab-active-in-population-bursts | reproduced, resting on an assumption | Such windows exist for HVCX in 5 birds and HVCRA in 4 (cell 30). For several units the count barely exceeds the shuffle (6399: 29 against 29; 9306: 189 against 171 to 190). |
| fig9c-hvcx-conditional-probability | reproduced | P < 0.05 with the recorded median higher in all 8 readings and all 5 seeds. 83 pairs is within tolerance (cell 32). P is usually above the paper's 1.5e-6, and recorded is higher in only 46 to 51 of 83 pairs. |
| fig9d-hvcra-conditional-probability | reproduced | All 8 readings hold for all 5 seeds (cell 33). 53 pairs against 43 ± 4.3 is a sample deviation, which by the criterion does not decide. |
| fig9cd-probability-values | not_reproduced | Recorded medians are 0.0069 and 0.0172 against 0.034 and 0.027 (cell 34). As means, HVCX matches under reading (b) (0.0340 and about 0.0076), but HVCRA does not (0.0337 and about 0.011). |

## B. Problems

1. **[affects a conclusion]** Cells 13, 17: the paper lists 12 features, and the 8-feature set is the author's variant.
   - Only that variant yields 12 units with 5 HVCX, so it cannot carry a "reproduced" for results-final-sample.
   - It also contradicts the paper elsewhere. Dropping 6293 T3C1 leaves a longest HVCX latency of 4.89 ms, not 9.9 ms (cell 24).
   - Its near-exact match to Fig. 6 (0.00097 and 120.87) suggests the authors may have used it, but that is an inference.

2. **[affects a conclusion]** Cells 14, 15, 25: `listed` is an assumption, and results-latency-variability depends on it.
   - It is reasonable, because it uses the authors' own trials and equals `band` for nearly every unit.
   - 6741 T4C4 has no list and silently takes the 3 SD window. It gives 4.19 ms and 51 us against the README's 3.67 ms and 37 us, so this unit is not recovered.

3. **[affects a conclusion]** Cell 28: the "within the cloud" test for fig6d has no stated threshold. The notebook's own numbers (69% and 49% of antidromic spikes) do not support an unqualified "reproduced".

4. **[does not affect a conclusion]** Cell 25: no five-unit HVCX variability is shown, although the criterion names the five-unit final sample as a reading.
   - From the printed per-unit values, I find the match holds when 6399, 6741, 6838 or 9306 is dropped.
   - It fails on the SD (0.0273 ms) when 6293 or 6091 is dropped.

5. **[does not affect a conclusion]** Cells 30 to 34 use six HVCX, not the paper's five. Only "without 6293" is run as a leave-one-out for fig9c, and it holds in 8 of 8 readings. Any five of these units give 63 to 73 pairs, outside 86 ± 8.6, so the paper's 5 units and 86 pairs do not fit this data together.

6. **[does not affect a conclusion]** Cell 32: the HVCX effect is uneven across sessions.
   - 6741 has a recorded median of 0.168, while 6399 and 9306 show recorded below shuffled.
   - Pairs sharing one projection neuron are treated as independent. This follows the paper, but it overstates the evidence.

7. **[does not affect a conclusion]** Cell 4: "final sample" is restricted to sessions recorded before acceptance. This is sound, but the claims file does not state it. The 12-session and 9-animal matches rest on it, and without it the count is 19 units from 12 animals (cell 17).

8. **[does not affect a conclusion]** Cell 17 says reading (b), the collision test, "changes nothing". That was not tested. Under `band`, 6741 T4C4 is excluded for variability yet has one collision trial, so reading (b) could restore it.

9. **[does not affect a conclusion]** Cell 23: only 1 trial is within 1.5 ms of the deposited stimulus time, and the 31 come from measuring to the artefact onset. That choice is justified by cell 6. Four collision trials have a spike of the unit at 5.44 to 6.30 ms, just below the window's lower edge of 6.49 ms. They are printed but not explained.

10. **[does not affect a conclusion]** Cell 21: intervals of 0.05 ms (one sample) are double detections. They inflate the named readings (for example 469 ± 1670 Hz) and are removed only in the variant. They also stay in the trains used for Fig. 9.

11. **[does not affect a conclusion]** Cell 20: a missed spike counts only if r ≥ 0.73 and size ≥ 0.65 of the median. A strongly attenuated burst spike would not be flagged. The other R-757 session (7626) was not examined.

12. **[does not affect a conclusion]** `summary`: in reading (b), an epoch with fewer than ten trials falls back on all trials. This is the author's rule. It is in the docstring but not in the printed output, so several "epoch" values are really pooled values.

13. **[does not affect a conclusion]** `hvc.py` docstring: the `listed`, `three_sd` entry appears four times. It also says the stored waveforms are "sign inverted", which cell 7 contradicts.

14. **[does not affect a conclusion]** Claims file: I found no misreading that changes a test. Its reading of the Fig. 9C and D bars as medians is an inference. The HVCX values fit mean and mean + SD better (0.0340 to 0.115 against 0.034 to 0.118), but the HVCRA values fit neither.

**Helper checks.** On synthetic inputs, `conditional`, `shuffle_isi`, `quality`, `violations`, `bursts`, `latencies`, `collided`, `stim_free` and `population_windows` behaved as documented. With independent trains, the single-shuffle Wilcoxon test rejected in about 7% of 60 simulations. With the mean of 20 shuffles it rejected in about 13%. That excess is too small to explain the P values in cells 32 and 33. There is no train/test split, so leakage does not arise.

## C. What I could not check

- **Fig. 9C without 6741.** Whether it holds without this most influential session. A leave-one-session-out table of P and medians in cell 32 would show it.
- **Five-unit variability in the notebook itself.** I recomputed it from rounded values. Leave-one-out lines in cell 25 would settle it.
- **Feature set used by the authors.** I did not open `Toolbox.zip`, as it is part of the dataset. Printing the lines of its cluster-quality code that choose the features would show whether 8 or 12 were used.
- **Fig. 4 channel choice.** `TRIODE = [15, 14, 11]` is hard-coded. Printing tetrode 4's `channels` beside it would confirm the mapping, though the template matches imply it is right.
- **Rejected crossings in Fig. 4.** Printing r and size for crossings judged unlike the unit would show whether any was a near miss.
- **The four early spikes in collision trials.** Overlaying their waveforms on the unit's median would show whether they belong to it.
- **The raw-data steps.** I did not re-run the notebook, so file parsing and artefact onsets rest on its printed checks (sample counts equal, r = 1.0).

## End of run

25 turns, 3 minutes, $1.39 at API prices, result: success.
