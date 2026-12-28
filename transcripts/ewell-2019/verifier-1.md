# ewell-2019 · verifier-1 · run 51884382116

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; cat *.yaml *.yml 2>/dev/null; ls docs docs/archives
```

```
Exit code 2
-rw-r--r-- 1 runner runner 122707 Dec 26 02:40 ./paper/10.7554-elife.42148.txt
-rw-r--r-- 1 runner runner  18917 Dec 26 02:34 ./phfo.py
-rw-r--r-- 1 runner runner 246097 Dec 26 02:34 ./reproduce_ewell_2019.ipynb
ls: cannot access 'docs': No such file or directory
ls: cannot access 'docs/archives': No such file or directory
```

**Agent calls Bash**

```bash
ls -laR . | head -80; cat phfo.py
```

```
.:
total 288
drwxr-xr-x 6 runner runner    4096 Dec 26 02:40 .
drwxr-xr-x 8 runner runner    4096 Dec 26 02:40 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:32 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:32 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 26 02:40 .claude
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.development
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.local
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.production
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.test
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .env.test.local
drwx------ 2 runner runner    4096 Dec 26 02:40 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:32 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:32 .github
-rw-r--r-- 1 runner runner       0 Dec 26 02:40 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:32 .idea
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_ewell_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o:
            print('--OUT--',list(o['data'])); print(''.join(o['data'].get('text/plain',''))[:6000])
        else: print('--ERR--',o.get('ename'),o.get('evalue'))
E
```

```
<persisted-output>
Output too large (89.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bxr7willx.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Ewell et al. (2019) from DRYAD:c89124p

**Paper.** Ewell LA, Fischer KB, Leibold C, Leutgeb S, Leutgeb JK (2019). The impact of pathological high-frequency
oscillations on hippocampal network activity in rats with chronic epilepsy. *eLife* 8, e42148.
[doi:10.7554/eLife.42148](https://doi.org/10.7554/eLife.42148). The claims file was written from the version of record
(PubMed Central, PMC6386518).

**Dataset.** [doi:10.5061/dryad.c89124p](https://doi.org/10.5061/dryad.c89124p), version id 23836. The paper cites the DOI
without a version, and Dryad lists this version only (published 2019-02-25), so it is the one pinned. Files need a Dryad
token, so the registry stages them before a run. The helper `phfo.py` checks the zip against the MD5 in Dryad's file list.

| File | MD5 |
|---|---|
| Ewell et al 2019.zip | 4460e58246fbb39f928e45293f1ee5ce |
| README_for_Ewell et al 2019.txt (read while preparing, not here) | d8cc8ad5e0c61c2a40d13221c8998778 |
[... 16 more lines not kept]
```

**Agent**

The claims file and `docs/` aren't in the directory. I'll read the notebook in full, then see what can still be checked.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bxr7willx.txt; head -c 30000 $f | tail -c +2000
```

```
F |
| Figure 6C to 6G, six claims | Figure 6 exploration time per bin |
| Figure 7D, two claims | Figure 7C, 7F, 7G, 7H |

M1 to M6 and O1 to O14 are the method notes in the header of `claims/ewell-2019.yaml`.

##### [1] code
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import phfo
from phfo import PHFO, RIPPLE_LIKE, ONSET, quartiles

np.set_printoptions(legacy="1.25")
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
pd.set_option("display.float_format", lambda v: f"{v:.4g}")
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bxr7willx.txt; head -c 60000 $f | tail -c +30001
```

```
/40       19/40        18/40       18/40                     988.3                    2055
15  488    56/129     55/129    55/129      32/129       31/129      30/129                     478.1                    3161
17  524      2/57       2/57      2/57        4/57         4/57        4/57                     683.2                    1310
18  524      0/49       0/49      0/49        0/49         0/49        0/49                      3017                    3519
pHFOs in periods without a recovered threshold, left out: 0


##### [18] markdown
### fig1s2cd-simulated-artifacts

> Simulated step (4000 μV) and biphasic (-3000 to 3000 μV) artifacts added to a cell layer recording cause oscillations after filtering, but are not detected as high-frequency oscillations.

The artifact is added to the 230 ms before an event, where no RMS value crosses the period's threshold. The filter is linear, so the filtered artifact is added to the
filtered trace. For statistics from (a) the trace with the artifact, the trace's length matters and the paper does not give it, so longer traces are made by
joining stretches of the same period. For (b) the recording without it, the recovered threshold is used, with the three peak thresholds of the section above.

##### [19] code
LO, HI = 20, 480
stretches = []
for x in periods:
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bxr7willx.txt; tail -c +60001 $f
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bmo1wzpeb.txt

Preview (first 2KB):
 224 used; change before 0.42 [-1.78, 2.79], after -0.04 [-3.62, 2.69] cm/s
   Wilcoxon p, not in the paper: before 0.099, after 0.350
   by rat (before, after, n): {'443': (1.74, 0.65, 44), '485': (-0.69, -3.25, 50), '488': (0.02, 0.11, 106), '524': (0.18, -1.27, 24)}
Paper: before 0 [-2, 3], after 0 [-3, 3]


##### [34] markdown
## Figures 4 and 5: modulation of neurons

The authors' 177 epileptic and 35 control neurons are used (O10). M3 is run on the deposited rates around each event, with the stored p-values as a check (they agree to rounding, above). Readings: "during" as (a) bins 23 to 27, which the README names, or (b) the six
bins centred from -50 to 50 ms; modulated in either direction or with a rise only (O8). The 100 ms cannot be counted directly, as only bins are deposited. The rates are pooled over a session, so the period reading of O9 is run by keeping only sessions with a period of 10 events or more.

##### [35] code
cells = phfo.neuron_table(neurons)
table = kept.assign(kind2=np.where(kept.type == "pHFO", "phfo", "ripple")).groupby(["session", "period", "kind2"]).size().unstack(fill_value=0).groupby("session").max()
READINGS = [(d, r, u) for d in ("p", "p6") for r in ("either", "rise") for u in ("session", "period")]
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bmo1wzpeb.txt; tail -c +1900 $f | head -c 29500
```

```
percent=100 * (m & group).sum() / (enough & group).sum()))
    return pd.DataFrame(rows)


def by_rat(kind, group):
    enough, m = modulated(kind)
    r = cells.session.map(sessions.animal)
    return {k: f"{int((m & group & (r == k)).sum())}/{int((enough & group & (r == k)).sum())}" for k in sorted(set(r[enough & group]))}


print(shares("ripple", cells.control).to_string(index=False))
print("\nfirst reading by rat:", by_rat("ripple", cells.control), " paper 32/35, 91%")
--OUT--
    during direction ten_events_in  modulated  neurons  percent
(a) 5 bins    either       session         32       35    91.43
(a) 5 bins    either        period         32       35    91.43
(a) 5 bins      rise       session         32       35    91.43
(a) 5 bins      rise        period         32       35    91.43
(b) 6 bins    either       session         32       35    91.43
(b) 6 bins    either        period         32       35    91.43
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 paper/*.txt | tail -c +1700
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 59000 paper/*.txt | tail -c +29501
```

**Agent calls Bash**

```bash
head -c 88000 paper/*.txt | tail -c +59001
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 -H 'Accept: application/json' https://datadryad.org/api/v2/versions/23836/files; echo; curl -sS -m 60 https://datadryad.org/api/v2/versions/23836 | head -c 6000; echo; curl -sS -m 60 https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.c89124p/versions | head -c 3000; python3 -c "import scipy,sklearn,numpy,pandas;print(scipy.__version__,numpy.__version__)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work--temp-work/792237e9-6984-4a26-a0ca-68c1dedea924/tool-results/bmo1wzpeb.txt; tail -c 2200 $f; echo; echo =======METHODS; python3 - <<'E'
import glob
t=open(glob.glob('paper/*.txt')[0]).read()
i=t.find('## Materials and methods'); print(i); j=t.find('## Data availability'); 
print(t[i:i+29000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v >/dev/null 2>&1; (v/bin/pip install -q scipy pandas numpy scikit-learn || pip install --target=$TMPDIR/lib scipy pandas numpy) 2>&1 | tail -3; python3 --version; ls
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_ewell_2019.ipynb')); d=os.environ['TMPDIR']
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}): 
            p=f'{d}/fig{i}_{k}.png'; open(p,'wb').write(base64.b64decode(o['data']['image/png'])); print(p)
E
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
Python 3.13.18
-home-runner-work--temp
-home-runner-work--temp-work
bash-edit-diff
plugin-tool-staging
v
Shell cwd was reset to
```

```
/tmp/claude-1001/fig15_1.png
/tmp/claude-1001/fig21_17.png
/tmp/claude-1001/fig39_1.png
/tmp/claude-1001/fig49_1.png
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, phfo, itertools, warnings
from scipy import stats
rng=np.random.default_rng(0)
# signed rank vs scipy
for n in (8,12,15,40):
    d=rng.normal(.3,1,n); print('signrank',n,phfo.signed_rank(d), stats.wilcoxon(d,method='exact' if n<=15 else 'asymptotic',correction=False).pvalue)
d=rng.integers(-3,5,60); print('ties/zeros',phfo.signed_rank(d),stats.wilcoxon(d,correction=False,method='asymptotic').pvalue)
# null calibration of tukey
s=np.mean([min(phfo.kruskal_tukey({k:rng.normal(size=n) for k,n in (('a',90),('b',36),('c',46))})[2].p)<.05 for _ in range(1000)]); print('KW-Tukey FWER',s)
print('chi2',phfo.chi2_shares(59,127,32,35),phfo.chi2_shares(73,177,30,35),phfo.chi2_shares(34,153,59,127))
print('auc',phfo.auc([2,3],[0,1]),phfo.auc([1,2],[1,2]))
r=np.zeros((20,50)); r[:,22:27]=50; print('mod',phfo.modulation(r))
# filter
for fs in (2000.,2034.):
    from scipy import signal
    b=phfo.bandpass(fs); w,h=signal.freqz(b,fs=fs,worN=[50,125,140,150,200,400,800,810,900]); print(fs,len(b),np.round(abs(h),4))
# detection: burst in noise, spike w/out HFO
fs=2000.; t=np.arange(8000)/fs
x=rng.normal(0,10,8000); y=x.copy(); y[4000:4100]+=200*np.sin(2*np.pi*200*t[4000:4100])
for nm,z in (('noise',x),('burst',y)):
    f=phfo.bandpass_segments(z[None],fs)[0]; rr=phfo.moving_rms(f)[0]; print(nm,phfo.detect(f,rr.mean()+3.5*rr.std(),3*abs(f).std(),fs))
for k in ('step',0,5,25,100,np.inf):
    a=phfo.artifact(k,fs,460); aa=abs(a); pk=aa[signal.find_peaks(aa)[0]]; print('artifact',k,'max',round(aa.max()),'peaks>50uV',(pk>50).sum())
E
cat > $TMPDIR/b.py <<'E'
# "Bound" of cell 31: synthetic speeds built to the printed binned counts and quartiles
import sys; sys.path.insert(0,'
import numpy as np, phfo
rng=np.random.default_rng(1)
def q(n,ps,vs): return np.interp((np.arange(n)+.5)/n,ps,vs)
C=q(691,[0,.25,.5,392/691,.75,(392+130)/691,(691-34)/691,(691-2)/691,1],[0,.4,.84,1,1.9,2,5,10,11.2])
R=q(239,[0,.25,.5,168/239,.75,187/239,212/239,233/239,1],[0,.2,.34,1,1.5,2,5,10,18.6])
P=q(462,[0,72/462,.25,117/462,.5,240/462,.75,413/462,1],[0,1,2,2.02,4.79,5,7.5,10,28.6])
def go(n):
    r=phfo.kruskal_tukey(dict(c=C,r=np.r_[R,n],p=P))[2].iloc[0]; return round(r.rank_difference,1),round(r.p,4)
print('none missing-filled',go(np.zeros(0)))
print('all 54 fastest (notebook)',go(np.full(54,30.)))
for v in (.1,.5,1,2,3,5,8,12): print('all 54 at',v,go(np.full(54,float(v))))
for k in (10,20,28,35,45): print(k,'of 54 at 6 cm/s, rest at .5:',go(np.r_[np.full(k,6.),np.full(54-k,.5)]), 'quartiles',np.round(np.percentile(np.r_[R,np.full(k,6.),np.full(54-k,.5)],[25,50,75]),2))
E
cd $TMPDIR; (time timeout 300 v/bin/python a.py) & (timeout 120 v/bin/python b.py > b.out 2>&1) & wait; cat b.out
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_ewell_2019.ipynb'))
print(''.join(nb['cells'][0]['source'])[-1500:]); print(''.join(nb['cells'][34]['source']))
print([ (i,c.get('execution_count')) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig21_17.png"
}
```

```
signrank 8 0.0234375 0.0234375
signrank 12 0.33935546875 0.33935546875
signrank 15 0.207763671875 0.207763671875
signrank 40 0.0013159886566684275 0.0013159886566684275
ties/zeros 0.0019412006286136988 0.0019412006286136988
KW-Tukey FWER 0.052
chi2 (np.float64(22.540788104938365), np.float64(2.057286799904465e-06)) (np.float64(23.135241321635196), np.float64(1.5099771020105361e-06)) (np.float64(18.373661259107024), np.float64(1.8155031191487024e-05))
auc 1.0 0.5
mod (7.74421643104407e-06, np.float64(50.0))
2000.0 497 [4.0000e-04 5.0000e-04 5.0000e-04 9.7600e-01 1.0202e+00 9.9260e-01
 9.7600e-01 5.0000e-04 4.0000e-04]
2034.0 507 [2.0000e-04 5.0000e-04 5.0000e-04 9.7650e-01 1.0213e+00 9.9380e-01
 9.7650e-01 5.0000e-04 3.0000e-04]
noise []
burst [(3997, 4099, 21)]
artifact step max 1482 peaks>50uV 30
artifact 0 max 1837 peaks>50uV 19
artifact 5 max 1972 peaks>50uV 30
artifact 25 max 2180 peaks>50uV 58
artifact 100 max 2216 peaks>50uV 100
[... 21 more lines not kept]
```

```
them before a run. The helper `phfo.py` checks the zip against the MD5 in Dryad's file list.

| File | MD5 |
|---|---|
| Ewell et al 2019.zip | 4460e58246fbb39f928e45293f1ee5ce |
| README_for_Ewell et al 2019.txt (read while preparing, not here) | d8cc8ad5e0c61c2a40d13221c8998778 |

**What the dataset holds.** Data processed by the authors: 500 ms of LFP around each candidate high-frequency oscillation
(HFO) with its features, class and running speed; for each neuron its rate maps, the measures taken from them, and its
spikes around each HFO. It has no continuous LFP, no positions and no spike waveforms. The events are the authors' own
detections and the map measures (information, sparsity) are the authors' own values. A match on those shows that the
deposited values support the paper's statistics, not that they follow from the recordings.

**Claims.** Of 38 claims, 24 are tested and 14 are blocked for missing data.

| Tested | Blocked (data missing) |
|---|---|
| Figure 1D; Figure 1 supplement 2B, 2C and 2D | Figure 3 foraging speed; 3B (time per state) |
| Figure 2A to 2F; Figure 2 supplement 1D | Figure 3D theta power, two claims |
| Figure 3A, two claims; Figure 3D speed | Figure 3 supplement 1C and 1E |
[... 10 more lines not kept]
```

Result: no output.

**Agent**

The claims file is not in the directory. Neither are `docs/protocol.md`, the page in `docs/archives/`, or the attempt record. I therefore checked the analysis against the paper's text and against the claim quotes, criteria and tolerances the notebook prints. I could not check the M1 to M6 and O1 to O14 notes, or whether the claims file misreads the paper. Outcomes that depend on an unseen criterion are marked †.

## A. Outcomes

The 24 tested claims are counted from the notebook, because the claims file is missing.

| Claim | Outcome | Reason |
|---|---|---|
| fig1d-amplitude-variability † | partially_reproduced | The CVs match (0.31 and 0.51; paper 0.3 and 0.5). The paper's unpaired t-test gives p = 0.065 (paper 0.04) with 11 epileptic sessions instead of 12. It is below 0.05 in one of five windows, and the rank-sum test in four of five (cell 15). If the criterion covers only the CVs, this is reproduced. |
| fig1s2b-no-hfo-in-radiatum † | partially_reproduced | Radiatum detections are near zero in 9 of 12 sessions but frequent in session 6 (80/86), 14 (17/40) and 15 (55/129). Overall that is 159/813, or 20% (same threshold, fraction 0.88, cell 17). The threshold is borrowed from the cell layer. |
| fig1s2cd-simulated-artifacts † | partially_reproduced | Oscillations do appear after filtering. No artifact is detected with 0.23 to 2 s traces, but most are at 10 s, and 76 to 100% are when the recording's own threshold is used (cell 19). The result depends on a trace length the paper does not give. |
| fig2ab-two-event-clusters | reproduced | The default kernel gives one control peak and two epileptic peaks, each epileptic peak inside one of the paper's interquartile ranges (cell 21). Lighter smoothing gives 3 or 4 epileptic peaks. |
| fig2ce-ripple-like-overlap † | partially_reproduced | Frequency (182.9 Hz) and the control values pass. The envelope is 279.4 μV against a printed upper limit of 279.2 μV (cell 23). 350 of 1616 events are missing. |
| fig2ce-phfo-values | reproduced | 243.8 Hz and 533.8 μV are both within tolerance (cell 23). |
| fig2df-roc-phfo | reproduced | AUC is 0.965 for frequency and 0.853 for envelope. Both exceed the paper's 0.8 level, and the network agrees (cell 26). |
| fig2df-roc-ripple-like | reproduced | AUC is 0.443 and 0.491, and 0.57 to 0.65 with the network, all below 0.8 (cell 27). Single rats range from 0.23 to 0.74. |
| fig2s1d-both-types-each-rat | reproduced | Every epileptic rat has at least two sessions with both types (cell 29). |
| fig3a-phfo-all-speeds | reproduced | Median 4.8 against 0.84 cm/s, Tukey p ≈ 0, with events in every speed bin (cells 31, 55). |
| fig3a-ripple-like-immobility | partially_reproduced | Ripple-like events occur mostly at low speed (median 0.34 cm/s; paper 0.5). The stated lack of a difference from controls fails: p = 0.0006, and 0.0001 to 0.04 across variants (cell 31). See problem 2. |
| fig3d-speed-unchanged-around-phfo † | reproduced | Changes are 0.42 and -0.04 cm/s, which round to the paper's 0 and 0. n = 222 against 231 (cell 33). |
| Figure 4C (id not shown) | reproduced | 32/35, 91.4%, under all readings (cell 35). |
| fig4d-fewer-ripple-like-modulated | reproduced | 59/127, chi2 = 22.54, p = 2.06e-6. My recomputation agrees (cell 37). |
| fig4e-sparser-in-phfo | reproduced | 34/153 = 22.2%, within 18.9 to 23.1% and below 46% (cell 39). |
| fig5d-distinct-subnetworks | reproduced | 59.7, 11.9 and 28.4% (cell 41). |
| fig6c-fewer-active-neurons | reproduced | 73/177 against 30/35, chi2 = 23.1, p = 1.5e-6 (cell 43). |
| fig6d-lower-spatial-information † | partially_reproduced | The direction and test hold (p = 1.4e-7), and the epileptic median of 0.54 passes. The control median is 1.91, outside 1.53 to 1.87, under the printed criterion. Three of the four other ways of choosing a map pass (cell 45). |
| fig6e-information-by-modulation | reproduced | H = 59.7 (paper 59.1). Both epileptic groups are below control, also with one value per neuron (cell 47). |
| fig6f-stability-by-modulation | reproduced | Both groups are lower. H = 80.2 against 66.2 in the paper, unexplained (cell 48). |
| fig6g-dispersion-by-modulation | reproduced | Both groups are more dispersed. H = 50.0 against 53.0 (cell 49). |
| fig6efg-similar-across-event-types | reproduced | The smallest p is 0.695 and the medians are close (cell 51). |
| fig7d-no-difference-with-phfos | reproduced | Medians 0.53 and 0.49, p = 0.99 (cell 53). |
| fig7d-epileptic-below-control | reproduced | H = 87.4, p = 1.1e-19 and n = 93, 83, 59 match the paper (cell 53). |

**Blocked claims (14, by the notebook's table).** I agree with `data_missing` for all of them. Dryad's API lists one version with two files: the 187 MB zip, whose MD5 matches the helper's, and a 6 KB README. For the zip's contents I rely on the field lists in cell 10.

| Blocked claims | Could any part be tested? |
|---|---|
| Foraging speed; 3B rates; Figure 6 time per bin | No. Speeds exist only around events, so they are a biased sample. Event counts by speed exist, but not the time spent at each speed. |
| 3D theta power (two); 3 supplement 1C and 1E | No. Only 250 ms of LFP exists on each side of an event, and the theta windows reach 2 s. |
| 4 supplement 1C, 1D, 1F | No. No waveforms or cluster quality fields are listed. |
| 7C | Only the number of qualifying periods: 10 in CA1 plus 1 in the CA3 session, against 11. |
| 7F, 7G, 7H | Only the selection: 21 maps, 14 [8, 20] spikes, an exact match to the paper. The information change cannot be computed without positions. |

## B. Problems

1. **[affects a conclusion]** Claims file absent. Every criterion, tolerance and M/O citation is taken from the notebook or `phfo.py` and is unverified.
2. **[affects a conclusion]** Cell 31, "Bound". This is not a bound.
   - Placing all 54 missing events at the top reverses the rank difference. From the printed ranks it goes from +112 to about -63, so p = 0.081 describes ripple-like events being faster than controls.
   - p is not monotone in the missing speeds. On synthetic data built from the printed quartiles and bin counts, all 54 events at 3 to 5 cm/s gave p ≈ 0.75 to 0.81.
   - A mix that gave quartiles of 0.23, 0.50 and 2.8 (paper 0.2, 0.5 and 3.1) gave p ≈ 0.18.
   - The missing CA3 session could therefore fully explain the paper's "n.s.". Any conclusion that it could only barely do so is wrong. The failure on the deposited data stands.
3. **[affects a conclusion]** Cells 9, 13 and 23. The paper's event totals include session 13, which the README excludes as CA3, and the true session 6 sleep2, which is overwritten by a copy of sleep1.
   - This removes 350 ripple-like and 61 pHFO events.
   - The ripple-like envelope misses tolerance by 0.2 μV, so that outcome depends on the gap. No run with the copied period kept is shown.
4. **[affects a conclusion]** Cell 17. The radiatum threshold comes from the cell layer. This is stated and varied, but not validated.
   - Events are not restricted to large radiatum spikes, which the claim is about. In sessions 5 and 12 the radiatum spike is smaller than the cell layer spike.
   - The cell does not separate filter ringing from real radiatum oscillations in sessions 6, 14 and 15.
5. **[affects a conclusion]** Cell 19. In short traces the artifact inflates the mean and SD used to detect it, so zero detections there is weak evidence. A statistic from a full 10 min recording would be close to reading (b), where artifacts are detected.
6. **[affects a conclusion]** Cell 45. The criterion's way of choosing a map is an inference from the legend of Figure 6C. "Mean over maps" (1.77, p = 2.9e-8) and "highest mean rate" (1.65, p = 2.6e-8) are closer to the paper's 1.7 and 3.0e-8.
7. **[does not affect a conclusion]** `detect` uses the deposited code's 10 ms merge and 6 ms minimum duration. The Methods' 5-point window and 6 ms merge were not run for the two Figure 1 supplement 2 claims. In cell 4, the 5-sample window was tried at one onset offset only.
8. **[does not affect a conclusion]** Cell 23. k-means depends on its start: two of ten random starts gave 41 pHFOs instead of 815. The authors' hand-picked centroids are not deposited. Readings (a) and (b) of O5 are identical here because the maxima are the same.
9. **[does not affect a conclusion]** Cell 26. Features are standardized over training and test events together. The leakage is trivial for one unlabelled feature.
10. **[does not affect a conclusion]** Cells 15, 31 and 37 to 53. Events, maps and neurons are pooled over few rats, as in the paper. Control neurons come from three rats, not four. Cells 47 to 49 give a per-neuron check, but no test accounts for rat.
11. **[does not affect a conclusion]** Cell 4. The inclusion rule disagrees with the stored flag in 3.3% of events, unexplained.
12. **[does not affect a conclusion]** Cell 41. The paper says 59 neurons were modulated by at least one type; the notebook finds 67 (40 + 8 + 19). The percentages match only with 67, and the notebook does not mention this.
13. **[does not affect a conclusion]** Cell 34. The Figure 4C claim has no id or quoted text, unlike the others.

**Helper checks that passed on synthetic inputs:**
- `signed_rank` equals SciPy, exact and with ties.
- `kruskal_tukey` has a 5.2% family-wise error rate under the null.
- `chi2_shares` returns the paper's values.
- `modulation` and `auc` behave as expected.
- `bandpass` meets its stated bands.
- `detect` finds an inserted 200 Hz burst and nothing in noise.

## C. Not checked

- **Claims file and protocol:** criteria, tolerances, ids, M/O notes and any misreading of the paper. This needs `claims/ewell-2019.yaml` and `docs/protocol.md`.
- **Deposited code and README:** the parameters attributed to `detectHFO.m`, `bp.m` and the README. Printing those files in the notebook would settle this.
- **Zip contents:** cell 10 lists only `.mat` base names. A full file listing would confirm the blocked claims.
- **Session 6 sensitivity:** cell 23 medians with the copied period kept.
- **Missing speeds:** cell 31 p-values over a range of speeds for the 54 missing events, including sets that match the paper's quartiles.
- **Radiatum detections:** example raw and filtered radiatum traces from sessions 6, 14 and 15, and rates by radiatum spike size.
- **Figure 6F:** group medians and n beside the paper's Figure 6 source data, to locate the gap between H = 80.2 and 66.2.
- **Origin of deposited values:** event detection, information and sparsity cannot be rederived without continuous LFP and occupancy. Matches on those show agreement with the authors' processed values only.

## End of run

19 turns, 3 minutes, $1.34 at API prices, result: success.
