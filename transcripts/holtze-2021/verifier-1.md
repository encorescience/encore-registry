# holtze-2021 · verifier-1 · run 51943325734

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | head -50; wc -c $(find . -name '*.ipynb' -o -name '*.py' -o -name '*claims*'); cat *claims* docs/protocol.md 2>/dev/null | head -c 60000
```

```
./.bashrc
./.idea
./bunfig.toml
./.bash_profile
./package.json
./.yarnrc.yml
./.npmrc
./reproduce_holtze_2021.ipynb
./.env.test
./.env.production
./paper/10.3389-fnins.2021.643705.txt
./paper/10.3389-fnins.2021.643705.supp-Data_Sheet_1.pdf
./ownname.py
./.env.test.local
./.github
./.vscode
./.env.production.local
./package-lock.json
./.gitmodules
./.env.development.local
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat holtze-2021.yaml; cat ownname.py
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f83100be-a0b0-4532-9620-bcbaed045d87/tool-results/b5giijpv0.txt

Preview (first 2KB):
# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
# 15:643705, on OpenNeuro ds003516.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
# Supplementary Figures S1 and S2 with their legends).
#
# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
# 3B, the test of the attended against the ignored increase, any test of the change within one
# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -I - <<'E'
import json,os
nb=json.load(open('reproduce_holtze_2021.ipynb'))
out=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n=== [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) or str(o.get('evalue',''))
        out.write('--- OUT '+o['output_type']+(' [img]' if 'image/png' in d else '')+'\n'+t+'\n')
out.close()
E
wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 28000 $TMPDIR/nb.txt
```

```
940  8890 66904 /tmp/claude-1001/nb.txt
/tmp/claude-1001

=== [0] markdown
# One's own name in ignored speech: Holtze et al. (2021) on ds003516

**Paper.** Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), "Are They Calling My Name? Attention Capture Is Reflected in the Neural Tracking of Attended and Ignored Speech", Frontiers in Neuroscience 15:643705, [doi:10.3389/fnins.2021.643705](https://doi.org/10.3389/fnins.2021.643705).

**Dataset.** [openneuro:ds003516/1.1.3](https://openneuro.org/datasets/ds003516/versions/1.1.3), doi:10.18112/openneuro.ds003516.v1.1.3. The paper cites version 1.1.0. Version 1.1.3 is the newest and the one this attempt was asked to use; the first cell shows that every file the analysis reads has the same checksum in both, and that 1.1.3 lacks only the five audio files. One check, of how the envelopes were made, reads the first of those audio files from 1.1.0.

**Claims.** `claims/holtze-2021.yaml`, written from the published article (full text), its supplement and its code (github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction at commit 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447). "Header" below is that file's opening comment.

| Claims | Tested here |
|---|---|
| `content-questionnaire` | Blocked: the answers are not in the dataset |
| `name-noticed-by-all-but-one`, `fig7a-fewer-names-detected` | Tested, on the deposited name reports |
| `fig3a-*` (3), `fig3b-detected-names-p3-amplitude`, `fig7b-p3-amplitude-condition`, `fig7c-p3-latency-condition` | Tested, on the EEG |
| `fig4-*` (6), `fig5*` (4), `fig6-*` (3), `figs2-*` (3) | Tested, on the EEG and the deposited envelopes |

The analysis has no random step, so no seed is used.
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
eam
print(f"median detected: higher {10 * q.omni.median():.0f}%, lower {10 * q.beam.median():.0f}%")
print(f"more in higher {(d > 0).sum()}, equal {(d == 0).sum()}, fewer {(d < 0).sum()}")
show("one-sided signed-rank, higher above lower", o.signrank(d, "right"), "paper Z = 2.58, p = 0.005")
--- OUT stream
median detected: higher 40%, lower 30%
more in higher 13, equal 6, fewer 2
one-sided signed-rank, higher above lower: Z = 2.58, p = 0.00498, n = 15 (other continuity form Z = 2.61, p = 0.00458) paper Z = 2.58, p = 0.005


=== [20] markdown
## The P3 to the name

The main analysis follows the Methods' rejection rule (more than two bad channels reject an epoch). "code" is the rule the code applies (two or more), and "none" keeps every epoch. ERPs are at Pz (E04), smoothed over 100 ms.

=== [21] code
def pz(kind, rule="methods", shift="none"):
    return o.movmean(np.stack([r["erp"][shift, rule][kind][PZ] for r in R]).astype(float))
def p3s(kind, rule="methods", shift="none"):
    return np.array([o.p3(x) for x in pz(kind, rule, shift)])       # latency, amplitude
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc paper/*.txt; head -c 29500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tail -c +29501 paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  head -c 26000 holtze-2021.yaml
```

**Agent calls Bash**

```bash
cd  tail -c +26001 holtze-2021.yaml
```

```
# Claims for Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Frontiers in Neuroscience
# 15:643705, on OpenNeuro ds003516.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md.
#
# Text read: the published article, full text from Europe PMC (PMC8019946, open access JATS):
# main text, figure legends and Materials and Methods, with the supplement (Data_Sheet_1.pdf:
# Supplementary Figures S1 and S2 with their legends).
#
# Code read: https://github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction, v1.2, commit
# 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447, as archived on Zenodo (the DOI the paper gives,
# 10.5281/zenodo.4541039, resolves to record 4626512, v1.2). MATLAB scripts bjh_00 to bjh_09 from
# the BIDS dataset to Figures 3 to 7 and S2, and extract_envelope.m. It is written for version
# 1.1.0 of the dataset, which the paper also cites. It does not hold: the Spearman test of Figure
# 3B, the test of the attended against the ignored increase, any test of the change within one
# condition, the 760 ms grand-average latency, or the scoring of the content questionnaire.
# Also read, for what its functions do: the TBT plugin at v2.5.0 (the version the Methods name;
# github.com/mattansb/TBT) and pop_eegfiltnew (github.com/widmann/firfilt, current master).
#
# Data the paper used: 25 native German speakers, 4 excluded (2 for hearing thresholds, 1 for
[... 363 more lines not kept]
```

```
ions revealed a statistically significant positive relation between the
    individual P3 amplitude and the individual change in cross-correlation magnitude of the
    to-be-attended speech envelope ( Figure 6B , r = 0.48, p = 0.03)
  statistics:
  - test: Pearson correlation
    statistic: r = 0.48
    p: 0.03
    n: 21 participants
  expected:
    quantity: Pearson r, P3 amplitude against attended change
    value: 0.48
    tolerance: 0.048
  criterion: Pearson correlation over the 21 participants, two-sided (code
    bjh_09_plot_xcorr_name_att_diff_unatt_diff_p3_amp_cond_pool_3d.m), between the P3 amplitude to
    the name with conditions pooled (P3 method, header) and the change of the attended envelope
    over all 40 names (tracking method, header). Reproduced when r is within tolerance and
    p < 0.05, partially reproduced when r is positive and only one of these holds.
- id: fig6-p3-ignored-change
  statement: Participants with a larger P3 to their name show a larger increase in the tracking of
    the ignored envelope (r = 0.54, p = 0.01), a relation numerically stronger than for the
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat ownname.py
```

```
"""Loading and measures for the own-name competing-speaker EEG of OpenNeuro ds003516.

Holtze, Jaeger, Debener, Adiloglu & Mirkovic (2021), Front. Neurosci. 15:643705,
doi:10.3389/fnins.2021.643705.

Every file is read from the pinned snapshot into memory; nothing is written to disk. One
participant's recording (49 channels, 500 Hz, about 54 min) is reduced to averages as it loads.

Where the parameters come from. "Header" is the opening comment of claims/holtze-2021.yaml, which
cites the Methods and the paper's code (github.com/BjoernHoltze/EEGCompetingSpeakerNameDistraction
at commit 6f8f897ce1989ac1465deb5d3c63f2d8d5c32447; "code" below).

- Artifact correction: the deposited ICA weights and rejected components, applied to the
  unfiltered data (header; code bjh_03_iclabel.m).
- Filters: Hamming windowed sinc FIR, zero phase, low-pass then high-pass, with the orders of the
  Methods ("P3 Component": 660 and 16,500; "Speech Envelope Tracking": 440 and 1,650) and the
  -6 dB cut-offs of the header. As the EEGLAB filter plugin the code calls does (firfilt.m), each
  stretch between two `boundary` events is filtered on its own, padded with its first and last
  sample.
- P3: epochs, baseline, 150 uV minimum-to-maximum threshold, the limits of 2 channels and 30% of
[... 371 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +56800 $TMPDIR/nb.txt; python3 -c "import scipy,numpy;print(scipy.__version__,numpy.__version__)"; which pdftotext; python3 -c "import pypdf"
```

```
Exit code 1
 change 0.00379, up in 18 of 21: Z = 3.25, p = 0.00115, n = 21 (other continuity form Z = 3.23, p = 0.00123) 
events -102 ms: ignored before 0.01082, after 0.01546, median change 0.00363, up in 19 of 21: Z = 3.67, p = 0.000245, n = 21 (other continuity form Z = 3.65, p = 0.000263) 

--- OUT display_data [img]
<Figure size 650x300 with 2 Axes>

=== [43] code
increase("attended", "paper Z = 2.69, p = 0.007")
--- OUT stream
main: attended before 0.01206, after 0.01481, median change 0.00311, up in 14 of 21: Z = 2.73, p = 0.00636, n = 21 (other continuity form Z = 2.71, p = 0.00671) paper Z = 2.69, p = 0.007

--- OUT stream
envelope +2 ms: attended before 0.01206, after 0.01482, median change 0.00316, up in 14 of 21: Z = 2.73, p = 0.00636, n = 21 (other continuity form Z = 2.71, p = 0.00671) 
events +102 ms: attended before 0.01167, after 0.01405, median change 0.00263, up in 14 of 21: Z = 2.55, p = 0.0106, n = 21 (other continuity form Z = 2.54, p = 0.0112) 
events -102 ms: attended before 0.01211, after 0.01450, median change 0.00163, up in 17 of 21: Z = 2.83, p = 0.00461, n = 21 (other continuity form Z = 2.82, p = 0.00487) 


=== [44] code
for v in NAMEV:
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd  mkdir -p $TMPDIR/v; cat > $TMPDIR/v/q.py <<'E'
import json,urllib.request
def q(s):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":s}).encode(),{"content-type":"application/json","user-agent":"python-client"})
    return json.load(urllib.request.urlopen(r,timeout=120))
fs={}
for v in ("1.1.0","1.1.3"):
    d=q('{ snapshot(datasetId:"ds003516",tag:"%s"){ files(recursive:true){ filename size urls } } }'%v)
    fs[v]=d["data"]["snapshot"]["files"]
    print(v,len(fs[v]))
print(set(f["filename"] for f in fs["1.1.0"])-set(f["filename"] for f in fs["1.1.3"]))
for f in fs["1.1.3"]:
    n=f["filename"]
    if "sub-" not in n or "sub-001" in n: print(n,f["size"])
for n in ("README","CHANGES","sub-001/eeg/sub-001_electrodes.tsv","sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_electrodes.tsv"):
    for f in fs["1.1.3"]:
        if f["filename"]==n: print("##",n);print(urllib.request.urlopen(f["urls"][0],timeout=60).read().decode())
print(q('{ dataset(id:"ds003516"){ snapshots{ tag } } }'))
E
python3 -I $TMPDIR/v/q.py
ls /usr/bin/python3* ; which -a python python3 uv pip pdftotext pdftoppm mutool gs; python3 -m venv $TMPDIR/venv && $TMPDIR/venv/bin/pip install -q numpy scipy pandas requests pymupdf 2>&1 | tail -3
```

```
1.1.0 290
1.1.3 285
{'stimuli/Block_5_32k.wav', 'stimuli/Block_3_32k.wav', 'stimuli/Block_4_32k.wav', 'stimuli/Block_2_32k.wav', 'stimuli/Block_1_32k.wav'}
CHANGES 498
README 1003
dataset_description.json 426
.gitattributes 284
participants.json 1188
participants.tsv 766
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_channels.tsv 745
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_coordsystem.json 99
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_eeg.fdt 318501372
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_eeg.json 683
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_eeg.set 6637528
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_electrodes.tsv 1012
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_events.json 691
sub-001/eeg/sub-001_task-AttendedSpeakerParadigmOwnName_events.tsv 3771
stimuli/control_envelope_order.mat 11195
stimuli/control_time.mat 827
stimuli/name_quest.mat 549
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/v/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, ownname as o
from scipy import signal,stats
rng=np.random.default_rng(0)
# xcorr sign, scale
v=np.abs(rng.normal(size=(3,2500))); e=np.zeros((3,2,2500)); e[:,0,40:]=v[:,:-40]; e[:,1]=rng.normal(size=(3,2500))
cc=o.xcorr_mean(e,{'a':v},{'all':slice(None)})['a']['all']; print('xcorr peak lag ms',o.LAGS[cc[0].argmax()],cc[0].max())
r=[np.dot(e[0,1,k:],v[0,:2500-k])/np.sqrt((e[0,1]**2).sum()*(v[0]**2).sum()) for k in (0,500)]
c1=o.xcorr_mean(e[:1],{'a':v[:1]},{'all':slice(None)})['a']['all'][1]; print('direct',np.allclose(r,[c1[500],c1[1000]]))
# filters
for n,c,h,f in ((660,11.25,0,[10,11.25,12.5]),(16500,.05,1,[.01,.05,.1]),(440,16.875,0,[15,16.875,18.75]),(1650,.5,1,[.0,.5,1])):
    print(n,np.abs(signal.freqz(o.windowed_sinc(n,c,bool(h)),worN=f,fs=500)[1]).round(3))
x=np.sin(2*np.pi*5*np.arange(6000)/500)[None]; y=o.filt(x,o.windowed_sinc(660,11.25),[(0,2500),(2500,6000)]); print('zero phase err',np.abs(y-x)[0,700:1800].max())
xx=rng.normal(size=300); k=o.movmean(xx); print('movmean',np.isclose(k[100],xx[75:125].mean()))
# signrank vs scipy
d=rng.normal(.4,1,21)
for t,a in(('right','greater'),('left','less'),('both','two-sided')):
    print(t,o.signrank(d,t),stats.wilcoxon(d,alternative=a,method='approx',correction=(t!='both')).pvalue)
omni=[3,7,4,3,2,4,6,7,0,3,6,5,1,2,3,5,4,6,3,5,4];beam=[2,5,4,1,1,2,6,3,0,4,2,4,0,4,3,5,3,3,3,4,3]
D=np.array(omni)-beam; print('7a',o.signrank(D,'right'))
f=lambda s:np.array([[float(b) for b in a.split('/')] for a in (q.split()[1] for q in s.split(', '))])
c=f("001 6.9/17.1, 002 3.8/4.5, 003 3.1/8.8, 005 6.6/7.2, 006 3.2/2.5, 008 -1.9/-2.0, 009 1.1/5.6, 011 5.5/2.2, 012 -0.3/-2.5, 013 6.2/5.3, 014 6.0/5.8, 015 4.1/5.1, 017 -0.6/1.5, 018 7.8/7.5, 019 -0.2/2.8, 020 9.4/6.2, 021 -3.1/2.2, 022 -0.7/8.5, 023 2.1/1.9, 024 2.1/2.1, 025 -3.1/9.2")
print('changes r',stats.pearsonr(c[:,0],c[:,1]),[o.signrank(c[:,i])['z'] for i in(0,1)])
l=f("001 702/716, 002 894/1048, 003 648/710, 005 624/1200, 006 936/766, 008 1006/614, 009 590/714, 011 712/1142, 012 872/968, 013 542/666, 014 842/722, 015 822/1052, 017 560/1200, 018 636/996, 019 642/712, 020 526/822, 021 1034/974, 022 618/822, 023 758/1030, 024 586/816, 025 952/1044")
print('7c',o.signrank(l[:,0]-l[:,1],'left'))
p=f("001 19.7/17.1, 002 16.2/13.3, 003 15.3/5.9, 005 11.3/8.9, 006 5.9/0.5, 008 4.9/2.3, 009 9.4/10.5, 011 3.7/5.4, 012 3.5/1.1, 013 28.2/19.1, 014 5.9/4.5, 015 15.3/5.9, 017 -0.6/4.6, 018 14.0/6.8, 019 7.7/4.2, 020 24.7/10.2, 021 1.1/3.2, 022 7.9/2.0, 023 16.8/10.6, 024 25.3/10.3, 025 22.6/3.3")
print('7b',o.signrank(p[:,0]-p[:,1],'right')['z'])
# spline, electrodes
import json,urllib.request,io,pandas as pd
F=o.files(); E=pd.read_csv(io.BytesIO(o.read("sub-001/eeg/sub-001_"+o.TASK+"_electrodes.tsv")),sep='\t',index_col=0)
X=E.to_numpy(float); X/=np.linalg.norm(X,axis=1,keepdims=True)
val=X@[1,.5,-.3]+.2; b=np.array([3,10]); g=np.setdiff1d(np.arange(49),b); print('spline',o.spline_matrix(X,g,b)@val[g],val[b])
L=np.array(E.index)
for side in(1,-1):
    for eog in(0,1):
        h=np.flatnonzero((side*X[:,1]>.01)&(eog|~np.isin(L,['E19','E20']))); h=h[np.argsort(abs(X[h,1]))]
        print('side',side,'eog',eog,len(h),'inner:',[(L[i],round(abs(X[i,1]),2)) for i in h[:len(h)//2]],'| next',L[h[len(h)//2]],round(abs(X[h[len(h)//2],1]),2))
# erps
ep=rng.normal(size=(80,49,1000)); ep[0,:2,5]=500; ep[1,:3,5]=500; ep[2,4,5]=500
ty=np.repeat(['omni','beam','c_omni','c_beam'],20)
for r in('methods','code'): print(r,o.erps(ep,ty,X,r)[1])
E
cat > $TMPDIR/v/p.py <<'E'
import fitz,os
d=fitz.open('paper/10.3389-fnins.2021.643705.supp-Data_Sheet_1.pdf')
for i,p in enumerate(d): print(p.get_text()[:3000]); p.get_pixmap(dpi=80).save(os.environ['TMPDIR']+f'/v/p{i}.png')
E
$TMPDIR/venv/bin/python $TMPDIR/v/t.py & $TMPDIR/venv/bin/python -I $TMPDIR/v/p.py > $TMPDIR/v/p.txt & wait; cat $TMPDIR/v/p.txt; ls $TMPDIR/v
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  python3 -I -c "
import json,base64,os
nb=json.load(open('reproduce_holtze_2021.ipynb'))
for i in (23,33):
  for o in nb['cells'][i]['outputs']:
    d=o.get('data',{})
    if 'image/png' in d: open(os.environ['TMPDIR']+f'/v/c{i}.png','wb').write(base64.b64decode(d['image/png']))
"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c33.png"
}
```

```
(Bash completed with no output)
```

Result: no output.

**Agent**

## A. Outcomes

The claims file lists 25 claims: 24 tested, 1 blocked. My outcomes are 24 reproduced and 1 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| content-questionnaire | blocked (data_missing) | I queried the 1.1.3 and 1.1.0 file lists. Neither has answers or scores, and `participants.tsv` and `name_quest.mat` have no such field (cell 10). No part is testable. |
| name-noticed-by-all-but-one | reproduced | 20 of 21 have a value above zero; the exception is sub-012 (cell 17). |
| fig3a-name-p3 | reproduced | Name 4.92 against control 0.22 uV, Z = 3.68, p = 0.0001. The code's rejection rule gives the paper's Z = 3.79 (cell 23). |
| fig3a-no-p3-to-control | reproduced | Decided by the same test, as the criterion says. The control-against-zero variant gives p = 0.33 (cell 24), so no P3 is detected; this does not prove absence. |
| fig3a-p3-latency-topography | reproduced | Latency is 760 ms. The largest channel, E39, is posterior, and the mean is 4.33 uV behind Cz against 0.61 in front (cell 26). |
| fig3b-detected-names-p3-amplitude | reproduced, with a caveat | rho = 0.404 is inside 0.333 to 0.407, but only just. One-sided p = 0.035 is significant, unlike the paper's 0.0516. The code's rule gives 0.361, p = 0.054 (cell 28). |
| fig4-attended-above-control | reproduced | Z = 4.00, larger in 21 of 21 (cell 33). |
| fig4-ignored-above-control | reproduced | Z = 3.96, larger in 20 of 21 (cell 34). |
| fig4-attended-above-ignored | reproduced | Z = 1.91, p = 0.028, larger in only 13 of 21 (cell 35). |
| fig4-attended-peak | reproduced | The peak is at 158 ms, and both topography readings hold under every split (cell 37). |
| fig4-ignored-peak | reproduced, fragile | The peak is at 50 ms. Both readings hold in the main split, but reading (a) fails under one of the three channel splits (cell 38; B1). |
| fig4-control-no-profile | reproduced | Range is 0.00076 against 0.00465 and 0.00255. The maximum, 0.0033, is below both peaks (cell 40). |
| fig5-ignored-increase | reproduced | Z = 3.67, p = 0.0002, up in 19 of 21 (cell 42). |
| fig5-attended-increase | reproduced | Z = 2.73, p = 0.006, up in 14 of 21 (cell 43). |
| fig5-increase-not-different | reproduced | Z = 1.55, p = 0.122 (cell 44). |
| fig5b-most-participants-increase | reproduced | 14 and 19 of 21 are above zero; 7 and 2 are at or below it (cell 45). |
| fig6-p3-attended-change | reproduced | r = 0.465, p = 0.034, inside 0.432 to 0.528 (cell 47). |
| fig6-p3-ignored-change | reproduced | r = 0.538, p = 0.012, and larger than the attended r (cell 48). |
| fig6-changes-correlation | reproduced | r = 0.416, p = 0.061, inside 0.369 to 0.451 (cell 49). |
| fig7a-fewer-names-detected | reproduced | Medians are 40% and 30%, Z = 2.58, p = 0.005 (cell 19). I recomputed the test from the printed reports. |
| fig7b-p3-amplitude-condition | reproduced | Z = 3.34, p = 0.0004. The code's rule gives the paper's 3.27 (cell 30). |
| fig7c-p3-latency-condition | reproduced | Z = -2.68, p = 0.004, with 2 of 42 latencies at a window edge (cell 31). |
| figs2-attended-change-no-condition-effect | reproduced | Z = 0.92, p = 0.357 (cell 51). |
| figs2-ignored-change-no-condition-effect | reproduced | Z = 0.30, p = 0.768 (cell 52). |
| figs2-increase-in-both-conditions | reproduced, on reading (a) only | All four medians are above zero and look like those drawn in Figure S2. Reading (b) fails for attended, lower intelligibility: p = 0.159, up in 12 of 21 (cell 53). The criterion prefers (a). |

The paper states no chance level for any selection.

## B. Problems

1. **[affects a conclusion]** Cell 38, fig4-ignored-peak: the outcome depends on leaving out the two EOG channels, which the criterion does not say to do.
   - The largest channel, E02, is the last "inner" one of 20 right-hemisphere channels. With EOG included it is the middle one of 21.
   - If it is then put in the outer half, (a) fails and the claim becomes partially reproduced.
   - Excluding EOG is stated and reasonable, and all splits are shown. The conclusion should state this dependence.
   - E02 lies well to the side (y = -0.54 in `electrodes.tsv`). Four of the five largest channels are lateral to it or at the front, all on the right.
2. **[affects a conclusion]** Cell 28, fig3b: the criterion passes on rho alone, but the claim's statement says "non-significant". Under the main rule p = 0.035, so that part does not hold. The conclusion must say so.
3. **[affects a conclusion]** Cell 53, figs2-increase-in-both-conditions: the two readings disagree, and this must be reported. This cell also omits the event-shift and envelope-offset variants run for the other name-locked claims.
4. **[does not affect a conclusion]** Cell 8, the 102 ms delay: "no shift" is supported by agreement with the paper's own peak lags and P3 latency. That is circular for the three latency claims.
   - The choice was fixed beforehand by the claims file, from the code.
   - It matters to several results. With events moved by -102 ms, fig5-increase-not-different (p = 0.033) and figs2-attended (p = 0.046) flip, and fig6-attended loses significance. With +102 ms, fig6-attended and fig3b leave tolerance.
5. **[does not affect a conclusion]** Cells 12 and 13, envelopes: the deposited envelopes are not 15 Hz low-passed as the Methods say. The claims-file header repeats the Methods' description as though it fits the deposited files.
   - The criterion uses the deposited files, so outcomes stand. They support the paper's actual pipeline, not the envelope it describes.
   - "Match" is slightly strong: r = 0.972 and 0.949, with 0.15 and 0.25 of power above 50 Hz against 0.10 and 0.21. Only the first 120 s of block 1 were checked.
6. **[does not affect a conclusion]** Cell 21, rejection rule: the paper's counts (16 rejected, 15 interpolated) match the code's rule, not the Methods' rule. The main analysis follows the claims file and shows both; no outcome changes.
7. **[does not affect a conclusion]** Cell 38: the ignored function's maximum is at 400 ms (0.0068), above the 50 ms peak (0.0063). "Prominent" holds only as a local peak in the 0 to 100 ms window.
8. **[does not affect a conclusion]** Cell 6: the largest correlation between two participants' EEG excerpts is 0.60, unexplained. Distinct checksums do not rule out shared content.
9. **[does not affect a conclusion]** `signrank`: the continuity form for one-sided tests is inferred from the paper's printed Z values, not documented. Both forms are printed and no p-value crosses 0.05.
10. **[does not affect a conclusion]** Cell 15: five name or control gaps are under the 30 s the Methods state. This is a discrepancy between data and paper.

**Code checks that passed**
- On synthetic input: cross-correlation sign and scaling, filter cut-offs and zero phase, moving average, rejection counts and spline interpolation (approximate, as expected with 7 terms). `signrank` matched SciPy.
- From printed per-participant values, I recomputed Figures 7B and 7C and the correlation of changes; all agree within rounding.
- I found no hard-coded results. There is no model training, so no leakage.
- I found no misquotation of the paper in the claims file. The 6.82-point tolerance on the questionnaire mean is generous but unused.

## C. What I could not check

- **Statements about the authors' code** (rejection rule, one-sample envelope offset, `xcorr` scaling, five-block maps). The code was not in my materials. Quoting the relevant lines in the notebook would help.
- **The protocol and archive page.** `docs/` was not in the directory, so I followed your instructions and the claims file.
- **Tracking with a true 15 Hz envelope.** The audio is still in 1.1.0, so rerunning the Figure 4 and 5 tests with it would show whether the described method gives the same results.
- **The 102 ms correction, independently.** An onset response to block starts or word onsets, judged without the paper's values, would help.
- **The 0.60 correlation.** Naming the pair and repeating the check after high-pass filtering would settle it.
- **Main-text figure panels.** They are not under `paper/`, so I could not compare topographies or curves by eye. The notebook also plots no scalp maps; adding them at 50, 158 and 760 ms would help with B1.
- **Raw-data steps** (ICA back-projection, event reading). I checked these from code and printed diagnostics only, since I did not rerun the notebook.

## End of run

16 turns, 2 minutes, $1.17 at API prices, result: success.
