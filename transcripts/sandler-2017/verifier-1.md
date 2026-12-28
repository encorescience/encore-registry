# sandler-2017 · verifier-1 · run 51826301979

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./.claude' | xargs ls -la; cat docs/archives/* 2>/dev/null | head -150
```

```
-rw-r--r-- 1 runner runner   6281 Dec 25 18:08 ./filters.py
-rw-r--r-- 1 runner runner 135647 Dec 25 18:13 ./paper/10.1371-journal.pcbi.1005624.supp-pcbi.1005624.s001.pdf
-rw-r--r-- 1 runner runner  64721 Dec 25 18:13 ./paper/10.1371-journal.pcbi.1005624.txt
-rw-r--r-- 1 runner runner 385256 Dec 25 18:08 ./reproduce_sandler_2017.ipynb
-rw-r--r-- 1 runner runner  49831 Dec 25 18:08 ./sandler-2017.yaml
```

**Agent calls Read**

```json
{
 "file_path": "sandler-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Sandler et al. (2017), "Cannabinoids disrupt memory encoding by
2	# functionally isolating hippocampal CA1 from CA3", PLoS Comput Biol, doi:10.1371/journal.pcbi.1005624,
3	# on DRYAD:n410t (doi:10.5061/dryad.n410t).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The published article as served by Europe PMC (PMC5521875, open access JATS), with main
8	# text, Methods and legends of Figures 1 to 5 and S1 to S6, and the supplement "Supplementary
9	# methods" (pcbi.1005624.s001.pdf, 7 pages, called SM below). No PDF of the article was supplied, so
10	# the figures were not seen. No claim rests on a value read from a figure. The JATS text drops
11	# equation 1 of the main text; SM equation 3 gives the same model.
12	#
13	# Code. The paper links no code, so nothing below is settled by code.
14	#
15	# Data the paper used, as it reports them. 6 male Long-Evans rats, 4 to 6 months old, trained on a
16	# two-lever spatial delayed-nonmatch-to-sample (DNMS) task. Sample phase (left or right lever
17	# extended, 50% each, and pressed, the sample response), delay of 1 to 30 s with a nosepoke, then
18	# nonmatch phase (both levers, the opposite one is correct). 80 to 100 trials per daily 1 h session.
19	# 16 to 25 sessions per rat, "roughly evenly divided between control and THC sessions" (Methods,
20	# Experimental procedures). THC sessions follow 1 mg/kg i.p. THC by about 10 min; control sessions
[... 745 more lines not kept]
```

**Agent calls Bash**

```bash
cat filters.py; python3 - <<'E'
import json
nb=json.load(open('reproduce_sandler_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--\n'+''.join(o['text']))
        elif 'data' in o: print('--OUT--', list(o['data']), ''.join(o['data'].get('text/plain',''))[:5000])
        else: print('--ERR--',o.get('ename'),o.get('evalue'))
E
```

```
<persisted-output>
Output too large (47.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/8a2025b7-e616-45ee-8c1f-7e22717d68a1/tool-results/b03lbu5w6.txt

Preview (first 2KB):
"""Loading and measures for Dryad n410t (Sandler et al. 2017): estimated CA3 to CA1 filters and gPDMs.

Where each parameter comes from ("claims file" is claims/sandler-2017.yaml; SM is the paper's supplement):

- BIN_S, 4 ms, and 75 bins of memory: Methods, Experimental procedures; SM, Laguerre Expansion Technique;
  and the dataset's README.
- ALPHA, 0.6: SM, Laguerre Expansion Technique. N_LAGUERRE, 6, is not in the paper. It is read from the files,
  whose filters have rank 6 and lie in the span of six Laguerre functions with alpha 0.6 (notebook, data check).
- THETA (4 to 7 Hz) and THETA_WIDE (4 to 9 Hz): claims file, Block T, detail T2.
- Theta power divided by total power is the base, unnormalised a reading: claims file, Block T, detail T1.
- N_FFT, 1024 (zero-padded): ASSUMPTION. The paper does not say how a filter's spectrum was computed. The 75 bin
  filter alone gives a grid of 3.33 Hz, which cannot show the frequencies the paper reads from its filter spectra
  (a resonance of 3.5 Hz and peaks at 8 to 9 Hz, Results, Systems analysis, paragraph 3; a trough at 8 Hz,
  Results, PDM analysis, paragraph 3), so its spectra had a finer grid. The notebook runs other lengths, tapers
  and estimators.
- Excitatory index: positive filter area over total filter area, Results, Systems analysis, paragraph 5.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
fold -s -w 400 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat filters.py | tail -n +25; F=~/.claude/projects/-home-runner-work--temp-work/8a2025b7-e616-45ee-8c1f-7e22717d68a1/tool-results/b03lbu5w6.txt; head -c 30000 $F | tail -c 23800
```

```
from pathlib import Path

import numpy as np
from scipy import io, signal, stats

DATASET_ID = "n410t"
VERSION = "21633"
FOLDER = Path("/tmp/dryad") / DATASET_ID / VERSION
MD5 = {"THC_Data.mat": "72e35463ee02a9da0eeda7c097fc78ed",
       "README_for_THC_Data.txt": "7d5e2ba3c45a4f515a245bde489c9a84"}

BIN_S = 0.004
ALPHA, N_LAGUERRE = 0.6, 6
THETA, THETA_WIDE = (4, 7), (4, 9)
N_FFT = 1024
KINDS = ("feedforward", "feedback")
CONDITIONS = ("control", "THC")


def read_bytes(name):
[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
F=~/.claude/projects/-home-runner-work--temp-work/8a2025b7-e616-45ee-8c1f-7e22717d68a1/tool-results/b03lbu5w6.txt; tail -c +29900 $F
```

```
Hz)

Spectrum amplitude, normalised by total
  feedforward control  in 4-7: True   in 4-9: True   6.84 Hz (1.005 x trough, 0.60 x zero Hz)
  feedforward THC      in 4-7: False  in 4-9: False  0.24 Hz (first peak, no trough before it, 1.00 x zero Hz)
  feedback    control  in 4-7: False  in 4-9: True   8.30 Hz (1.466 x trough, 0.49 x zero Hz)
  feedback    THC      in 4-7: False  in 4-9: True   8.79 Hz (1.463 x trough, 0.44 x zero Hz)

Spectrum amplitude, normalised by none
  feedforward control  in 4-7: False  in 4-9: True   0.49 Hz (first peak, no trough before it, 1.00 x zero Hz); 8.06 Hz (1.066 x trough, 0.73 x zero Hz)
  feedforward THC      in 4-7: False  in 4-9: True   0.73 Hz (first peak, no trough before it, 1.01 x zero Hz); 8.30 Hz (1.077 x trough, 0.74 x zero Hz)
  feedback    control  in 4-7: False  in 4-9: True   8.06 Hz (1.238 x trough, 0.59 x zero Hz)
  feedback    THC      in 4-7: False  in 4-9: True   8.54 Hz (1.223 x trough, 0.54 x zero Hz)

Spectrum mean removed, normalised by total
  feedforward control  in 4-7: True   in 4-9: True   2.44 Hz (first peak, no trough before it); 5.86 Hz (1.037 x trough); 9.03 Hz (1.013 x trough)
  feedforward THC      in 4-7: True   in 4-9: True   2.69 Hz (first peak, no trough before it); 5.62 Hz (1.002 x trough)
  feedback    control  in 4-7: True   in 4-9: True   2.20 Hz (first peak, no trough before it); 5.86 Hz (1.390 x trough); 9.52 Hz (1.380 x trough); 13.18 Hz (1.086 x trough); 16.60 Hz (1.056 x trough); 19.78 Hz (1.042 x trough)
  feedback    THC      in 4-7: True   in 4-9: True   2.20 Hz (first peak, no trough before it); 6.10 Hz (1.321 x trough); 9.52 Hz (1.533 x trough); 13.18 Hz (1.124 x trough); 16.60 Hz (1.074 x trough)

[... 267 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/## Results/,/## Discussion/p' paper/*.txt | head -c 28000; pip list 2>/dev/null | grep -i -E "scipy|numpy|pdf"; which pdftotext
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/## Methods/,/## Support/p' paper/*.txt | head -c 18000; pdftotext -layout paper/*.pdf - | head -330
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sL "https://datadryad.org/api/v2/versions/21633/files"; echo; curl -sL "https://datadryad.org/api/v2/versions/21633"; echo; curl -sL "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.n410t/versions"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/## Systems analysis/,/## PDM analysis/p' paper/*.txt | head -c 9500; echo; grep -n -i -E "spectr|fourier|S5 Fig|S6 Fig|S4 Fig|S3 Fig|Data Avail|normaliz|theta" paper/*.txt | tail -25 | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; python3 -c "import pypdf" ; python3 -c "import fitz"; mkdir -p $TMPDIR/v; python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_sandler_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        if 'image/png' in o.get('data',{}):
            open(f"{os.environ['TMPDIR']}/v/c{i}.png",'wb').write(base64.b64decode(o['data']['image/png']))
print(os.environ['TMPDIR'])
print([ (i,c.get('execution_count')) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])
E
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy;print(numpy.__version__,scipy.__version__)
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
/tmp/claude-1001
[(1, 1), (3, 2), (5, 3), (8, 4), (10, 5), (12, 6), (14, 7), (17, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16)]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005624.supp-pcbi.1005624.s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv ve && ve/bin/pip -q install numpy scipy 2>&1 | tail -3; ve/bin/python -c "import numpy,scipy;print(numpy.__version__,scipy.__version__)"; ls -la v
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c22.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c28.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/c30.png"
}
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/ve/bin/python3 -m pip install --upgrade pip
2.5.5 1.18.1
total 252
drwxr-xr-x 2 runner runner  4096 Dec 25 18:13 .
drwx------ 8 runner runner  4096 Dec 25 18:13 ..
-rw-r--r-- 1 runner runner 48391 Dec 25 18:13 c22.png
-rw-r--r-- 1 runner runner 97358 Dec 25 18:13 c28.png
-rw-r--r-- 1 runner runner 98834 Dec 25 18:13 c30.png
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

The paper, code and archive checks are done. Next are synthetic tests of the helper functions.

**Agent calls Bash**

```bash
cp filters.py $TMPDIR/v/; cat > $TMPDIR/v/t.py <<'E'
import numpy as np, sys
from scipy import stats
import filters as fl
r=np.random.default_rng(0)
B=fl.laguerre(); print('orthonorm err',abs(B.T@B-np.eye(6)).max(), 'first bins',B[0].round(3))
# recurrence laguerre
a=.6;R=np.zeros((75,6));R[:,0]=np.sqrt(1-a)*a**(np.arange(75)/2)
for j in range(1,6):
    for t in range(75):
        R[t,j]=np.sqrt(a)*((R[t-1,j] if t else 0)+R[t,j-1])-(R[t-1,j-1] if t else 0)
print('recurrence diff up to sign',max(min(abs(R[:,j]-B[:,j]).max(),abs(R[:,j]+B[:,j]).max()) for j in range(6)))
t=np.arange(75)*.004
k=(np.exp(-t/.08)*np.cos(2*np.pi*8*t))[:,None]
for e in('plain','amplitude','mean removed','hamming'):
    f,p=fl.spectrum(k,estimator=e); print(e,'8Hz damped:',fl.extrema(f,p[:,0])[:5].round(2))
m=np.exp(-t/.03)[:,None]
for e in('plain','amplitude','mean removed','hamming'):
    f,p=fl.spectrum(m,estimator=e); print(e,'pure exponential (no oscillation):',fl.extrema(f,p[:,0])[:6].round(2))
print('EI',fl.excitatory_index(np.array([[3.,1],[-1,1]])), 'expect .75,1')
c=r.lognormal(0,1,389);h=r.lognormal(np.log(.8),1,318);print(fl.compare(c,h))
cov=0
for i in range(400):
    x=r.lognormal(0,1,60);y=r.lognormal(np.log(.8),1,50);q=fl.compare(x,y);cov+=q['ratio_lo']<=-20<=q['ratio_hi']
print('coverage',cov/400)
print('null P<.05',np.mean([fl.compare(r.normal(size=60),r.normal(size=50),False)['P']<.05 for _ in range(1000)]))
print('theta frac 5.5Hz',fl.theta_power(np.sin(2*np.pi*5.5*t)[:,None]))
print(fl.lobes(np.array([1,2,-1,-1,3.])))
for n in(75,128,256):print(n,np.fft.rfftfreq(n,.004)[:6].round(2))
for name,R2,P in(('S3A',.265,.052),('3C',.27,.063),('3D',.38,.007),('4C',.30,.032),('4D',.39,.005)):
    print(name,{n:round(2*stats.t.sf(np.sqrt(R2*(n-2)/(1-R2)),n-2),4) for n in range(13,20)})
E
cd $TMPDIR/v && ../ve/bin/python t.py; cd - >/dev/null; grep -c '^- id:' sandler-2017.yaml
```

```
orthonorm err 3.744080981027409e-06 first bins [0.632 0.49  0.379 0.294 0.228 0.176]
recurrence diff up to sign 1.0269562977782698e-15
plain 8Hz damped: [ 8.3  32.47 36.13 39.55 42.97]
amplitude 8Hz damped: [ 8.3  32.47 36.13 39.55 42.97]
mean removed 8Hz damped: [ 8.3  22.71 26.12 29.54 32.96]
hamming 8Hz damped: [ 8.06 20.02 22.95 26.12 29.3 ]
plain pure exponential (no oscillation): []
amplitude pure exponential (no oscillation): []
mean removed pure exponential (no oscillation): [ 2.2   5.86  9.52 12.94 16.36 19.78]
hamming pure exponential (no oscillation): []
EI [0.75 1.  ] expect .75,1
{'P': np.float64(0.052178630989344804), 'shift': np.float64(-0.10301724648885871), 'shift_lo': np.float64(-0.20926708423783857), 'shift_hi': np.float64(0.0008137695356711383), 'ratio_%': np.float64(-13.953559167515117), 'ratio_lo': np.float64(-25.939179011236945), 'ratio_hi': np.float64(0.10517655781456803)}
coverage 0.955
null P<.05 0.044
theta frac 5.5Hz [0.69823143]
[(np.int64(1), np.int64(2), np.float64(3.0)), (np.int64(3), np.int64(4), np.float64(-2.0)), (np.int64(5), np.int64(5), np.float64(3.0))]
75 [ 0.    3.33  6.67 10.   13.33 16.67]
128 [0.   1.95 3.91 5.86 7.81 9.77]
256 [0.   0.98 1.95 2.93 3.91 4.88]
S3A {13: np.float64(0.0718), 14: np.float64(0.0596), 15: np.float64(0.0496), 16: np.float64(0.0413), 17: np.float64(0.0345), 18: np.float64(0.0288), 19: np.float64(0.0241)}
[... 5 more lines not kept]
```

**Agent**

## A. Outcomes

The claims file has 31 claims. The notebook tests 7, runs 1 without a usable rule, and treats the other 23 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig3b-feedback-theta-reduced | partially_reproduced | Cell 17 base: -13.1%, P = .022. The direction and P < .05 hold, but the size is outside 20.8 ± 2.08. It depends on the reading (B1). |
| fig3a-feedforward-theta-unchanged | reproduced | Rule N. Cell 20 base gives P = .336 (+3.8%). Every variant gives P ≥ .288. |
| fig3ab-filter-theta-peaks | partially_reproduced | Cell 22 base: both feedback averages peak in 4 to 9 Hz (8.06 and 8.54 Hz), but in neither case in 4 to 7 Hz. Feedforward control has a 1.7% bump at 6.59 Hz, and feedforward THC has no peak. |
| feedforward-ei-unchanged | reproduced | Rule N. Cell 24 gives P = .236, and .253 and .237 under the two area checks. |
| feedback-ei-increased | partially_reproduced | Cell 26: increase with P = .043 (.032 and .020 in the checks). The size is 0.41 points or 0.43%, against 3.5 ± 0.35. The differences of means (0.83) and medians (1.35) also miss. |
| fig4a-feedforward-gpdm-shapes | reproduced | Cell 28 base: (a) 95.2% of the energy is in bin 1. (b) The highest local maximum is 7.81 Hz, inside 4 to 9 Hz only. (c) Bins 2 to 8 are negative. Part (c) needs a lenient reading (B3). |
| fig4b-feedback-gpdm-shapes | reproduced | Cell 30 base: mode 3 has its trough at 7.81 Hz (8 ± 0.8), and mode 1 has a local maximum at 7.32 Hz, inside 4 to 9 Hz only. The deposited modes agree (7.57 and 7.57 Hz). |
| three-gpdms-sufficient | blocked: methods_underspecified | Cell 32: three modes hold 97.1% (feedforward) and 91.9% (feedback) of the sum of squares. Common rules keep 1 to 6 modes, and the paper gives no rule. |
| mvar-significant-models | blocked: data_missing | The counts 2139 and 707 match exactly (cells 3 and 34). The 1068 models and the 66% cannot be tested, and the criterion turns on the percentage. |
| fig2-example-system | blocked: metadata_insufficient | No session, neuron or model labels. Four of 318 THC feedback filters fit the feedback description (cell 34), which does not identify the example. |
| fig1a-thc-impairs-performance | blocked: data_missing | No behaviour deposited. |
| fig1b-mfr-unchanged, mfr-unchanged-by-epoch-and-cell-type, fig1c-fewer-sample-cells, fig1c-equal-in-ca3-and-ca1, fig1d-cells-lose-sample-firing, theta-rhythmic-cells, fig1e-ca1-theta-reduced, figs2-ca3-theta-reduced, fig1e-reduction-at-5-6-hz | blocked: data_missing | No spike trains or event times deposited. |
| figs3a-sample-cells-behavior-trend, figs3b-ca1-theta-not-related-to-behavior | blocked: data_missing | No spikes or behaviour deposited. |
| thc-fewer-significant-models, thc-fewer-connected-pairs | blocked: data_missing | Only totals per condition exist: 389 against 318 models, and 1151 against 988 pairs. Sessions, insignificant models and recorded pairs are absent. |
| auc-unaltered | blocked: data_missing | No spikes, predictions or AUC values deposited. |
| fig3c-feedforward-ei-behavior-trend, fig3d-feedback-ei-behavior, fig4c-second-feedforward-gpdm-behavior, fig4d-third-feedback-gpdm-behavior | blocked: data_missing | The filters exist, but there are no session labels and no behaviour. |
| figs6-other-feedforward-gpdms, figs6-other-feedback-gpdms | blocked: data_missing | The criterion's correlation needs sessions and behaviour. The strength comparison named as a feedforward variant can be run (B4). |

**Archive check.** I queried the Dryad API. Version 21633 is the only version listed. It holds two files, `THC_Data.mat` (1,653,941 bytes) and `README_for_THC_Data.txt` (994 bytes), and their MD5s equal those in `filters.py`. The metadata's only related work is the article. The notebook is right that the deposit has no spikes, behaviour or labels.

## B. Problems

1. **[affects a conclusion] The fig3b outcome depends on an unspecified spectrum choice (cells 17 and 18, `N_FFT`).**
   - Two transform lengths match the paper's size: 75 points (-19.8%, P = .0003) and 128 points in 4 to 7 Hz (-19.6%, P = .0027). These would be "reproduced".
   - The unnormalised T1 reading gives P = .96, which would be "not reproduced".
   - Cell 18 gives a sound reason for rejecting 75 points: that grid puts the mode 3 trough at 6.67 Hz. It says nothing about 128 points, whose 1.95 Hz grid does show the 7.81 Hz trough but has no point within 3.5 ± 0.35 Hz.
   - I keep "partially reproduced" because Figure 2C supports normalisation and the finer grids converge near -13%. The conclusion must state this dependence.

2. **[affects a conclusion] The "mean removed" peaks in cell 22 are artefacts, and the notebook does not say so.**
   - I ran `spectrum(..., "mean removed")` on a pure decaying exponential with no oscillation. It gave peaks at 2.20, 5.86, 9.52, 12.94, 16.36 and 19.78 Hz.
   - These are nearly the frequencies reported for the feedback filters (2.20, 5.86, 9.52, 13.18, 16.60, 19.78). They come from removing the mean of a 300 ms window.
   - The "in 4-7: True" flags on those four rows are therefore not evidence for fig3ab, and that variant must not be used to call it reproduced.
   - The unnormalised amplitude spectrum also puts all four averages in 4 to 9 Hz (8.06 to 8.54 Hz). Amplitude is the author's addition, not a Block T reading. Under T1 "none" with power, the feedforward peaks are at 9.28 and 9.52 Hz, just outside the band. The conclusion should mention both.

3. **[affects a conclusion] fig4a part (c) depends on how "negative at its start" is read (cell 28).**
   - The first bin of mode 3 is slightly positive in the base (+0.0074) and in the deposited mode (+0.0102). The negative lobe starts at bin 2.
   - Read strictly, (c) fails and the claim is partially reproduced. I accept it because the first bin is tiny beside the lobe (summed area -0.69), and the paper speaks of an initial "phase".
   - The notebook prints the values but does not state which reading it uses.

4. **[does not affect a conclusion] A variant that can be run was left out.** The figs6-other-feedforward-gpdms criterion asks for a Mann-Whitney test of gPDM strength, control against THC. The Results attach P = .76 and .60 to exactly that. Per-filter strengths need only the deposited filters and modes, yet cell 0 lists the claim as data missing without qualification. The outcome stays blocked, but this partial test should be shown.

5. **[does not affect a conclusion] The deposited modes come from the THC filters alone (cell 14).** This contradicts the paper's "all (control and THC)". The notebook reports it correctly, and both sets give the same outcomes for fig4a and fig4b. The unit-norm reading would change both outcomes, but the numerical match to unscaled filters rules it out for the deposited modes.

6. **[does not affect a conclusion] Theta-band support is for 4 to 9 Hz only.** This applies to the feedback averages in fig3ab, to mode 2 in fig4a and to mode 1 in fig4b. In the last two, the spectrum is higher at zero frequency than at the theta peak (ratios 0.35 and about 0.55). The criteria allow this, but "strong theta peak" should be qualified.

7. **[does not affect a conclusion] Mode 1 is plotted upside down (cell 28, `signed`).** The feedforward mode 1 appears with a first bin near -1. Detail G2 in the claims file says the text fixes it as excitatory. The energy and spectrum are unaffected.

8. **[does not affect a conclusion] Filters are treated as independent.** Several filters share a model, and neurons recur across sessions, so the P values are probably too small. This follows the paper's test. Cell 11 says repeats cannot be recognised but does not draw the consequence for P. It matters most for feedback EI, at P = .043.

**Helper checks on synthetic inputs, all passed:**
- `laguerre` matches the standard recurrence to 1e-15.
- `excitatory_index` and `lobes` return the expected values.
- The `compare` ratio interval covered the true value in 95.5% of 400 runs, and its false positive rate was 4.4% in 1000 runs.
- The plain spectrum finds a damped 8 Hz oscillation at 8.30 Hz and no peak in a pure exponential.

Every reported result derives from the loaded files or is a quoted paper value. There is no train and test step, so leakage does not arise. No tested claim has a chance level.

**Claims file against the paper.** I found no misreading that changes a tested claim. Its reading of "Same format and analysis as Fig 1a" as Figure 1E is reasonable and is labelled as a reading.

## C. What I could not check

- **The protocol and the archive notes.** `docs/protocol.md`, `docs/archives/` and the attempt record were not among my files. I could not apply the protocol's rule for method readings that disagree, which bears on B1 and B2. I used the base reading.
- **The paper's figures.** They were not supplied, so I could not compare the spectra of Figures 3 and 4, or mode signs, with the notebook's plots.
- **The numbers on the real data.** I did not download the data or re-run the notebook, as instructed. I checked the code and the printed outputs only.
- **Whether column order carries structure.** The notebook says there are no labels but does not test whether neighbouring columns belong together. A comparison of adjacent-column similarity with a shuffled order would show this.
- **How close the fig3b match is on nearby grids.** A table for transform lengths between 75 and 256, with the grid frequencies inside the band, would show whether the match at 75 and 128 points is a grid effect.
- **gPDM strengths by condition.** Printing the Mann-Whitney results for all six modes would settle B4.

## End of run

18 turns, 2 minutes, $1.08 at API prices, result: success.
