# hjortkjr-2018 · verifier-1 · run 52072324145

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat docs/protocol.md | grep -n -A60 -i "verifier" | head -200
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.github
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 07:08 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 27 07:30 ./.yarnrc
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat hjortkjr-2018.yaml
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/2c49badc-b0c9-41b5-a982-e185a79b0533/tool-results/bwuylwp7u.txt

Preview (first 2KB):
# Claims for Hjortkjaer, Marcher-Rorsted, Fuglsang & Dau (2018), Eur. J. Neurosci.,
# "Cortical oscillations and entrainment in speech processing during working memory load",
# doi:10.1111/ejn.13855.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read. The full text from Europe PMC (PMC7155003, open access JATS), in
# paper/10.1111-ejn.13855.txt (abstract, Introduction, Methods, Results, legends of Figures 1 to
# 4, Discussion, Limitations, data statement), and its one supplied supplement,
# EJN-51-1279-s001.pdf, which is the journal's peer review file (reviews and the authors'
# responses). The responses describe methods and are cited below as "Response". The text lists
# a second supporting file with no name or description; it was not supplied, and no result or
# method in the text cites it. No PDF of the article was supplied, so the figures were not seen.
# Values shown only in figures (condition means of d', pupil size, power, TRF peaks and
# prediction accuracies, and the noise floor) are not known here.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat nback.py
```

```
"""Loading, cleaning and measures for Zenodo record 1158410 (Hjortkjaer et al. 2018).

DATA.zip holds one MATLAB file per subject: 40 trials of 70 channels at 128 Hz (64 scalp, two
mastoids, three EOG, one speech envelope), raw except for the resampling. `load_all` streams the
zip once, checks its MD5, and reduces each subject in a worker process to what the claims need:
band power in 5 s windows, and the sums of products from which any TRF is fitted and scored.

Where each parameter comes from. "M" and "O" numbers are those of claims/hjortkjr-2018.yaml.

From the paper (EEG data pre-processing, and M1 to M9 of the claims file)
- HP_HZ, ICA_HP_HZ, BANDS, the 5 s windows with 0.5 s steps, LAGS (0 to 51 samples), LAMBDA, the
  electrodes FRONTAL, the 100 to 300 ms peak window, the 40 mm neighbourhood, P < 0.01.
- One subject re-referenced to the mean of the scalp electrodes for noisy mastoids.
- PENALTY: FindTRF.m of the toolbox the Methods link (telluride-decoding-toolbox, commit
  4d64f96b), 'Ridge' with its default order 1: tridiagonal 2, -1 with 1 at the two corners.

Assumptions (O1a: automatic rules in place of cleaning by eye, set to give the paper's counts,
before any claim was tested)
- BAD_*: a channel is bad when its log SD (1-45 Hz) is more than 4 robust SD above the median
  channel, or its log SD at 30-55 Hz more than 5, or its best correlation with a neighbour is under
[... 592 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_hjortkjr_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- out:',o['output_type'],[k for k in o.get('data',{})]); print(''.join(t)[:9000])
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1474 13904 96302 /tmp/claude-1001/nb.txt

=== [0] markdown
# Reproducing Hjortkjaer et al. (2018) from Zenodo record 1158410

**Paper.** Hjortkjaer J, Marcher-Rorsted J, Fuglsang SA, Dau T (2018). Cortical oscillations and entrainment in speech
processing during working memory load. *European Journal of Neuroscience*.
[doi:10.1111/ejn.13855](https://doi.org/10.1111/ejn.13855). The claims file was written from the full text in Europe PMC
(PMC7155003) and the published peer review file, whose author responses give details of the methods ("Response" below).

**Dataset.** [Zenodo 1158410](https://zenodo.org/records/1158410), doi:10.5281/zenodo.1158410, record 1158410. It is the
record the paper names and the only version of the deposit. It holds one file, `DATA.zip` (3.2 GB, MD5
0cef9e94fb5f6deec8ee5fec8ca54187), with one MATLAB file per subject. The zip is streamed in full and its MD5 checked.

**What it holds.** For 22 subjects, 40 trials each of raw EEG (64 scalp channels, mastoids, EOG) and the envelope of the
clean speech, at 128 Hz, with a condition code. There are no button presses, pupil sizes, noise or noisy speech.

**Readings.** The claims file lists the details the paper leaves open as O1 to O7, with the readings it allows. Every
reading is run. The main reading is (a) of each. Under O1 that is automatic cleaning in place of the cleaning by eye.
Where the readings give different outcomes, the outcome is the main reading's and is marked as resting on an assumption.
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 $TMPDIR/nb.txt | head -c 29500
```

```
e 16 of 19; Shapiro-Wilk p of the differences 0.64
                  reading  n    diff     F       p    dz  holds
             O1a O2a O3ai 19 -0.1151 11.11  0.0037 -0.76   True
            O1a O2a O3aii 19 -0.1144 11.36  0.0034 -0.77   True
             O1a O2a O3bi 19 -0.1165  5.68   0.028 -0.55   True
            O1a O2a O3bii 19 -0.1175  5.76   0.027 -0.55   True
             O1a O2b O3ai 19 -0.1189 12.19  0.0026 -0.80   True
            O1a O2b O3aii 19 -0.1178 12.24  0.0026 -0.80   True
             O1a O2b O3bi 19 -0.1237  6.65   0.019 -0.59   True
            O1a O2b O3bii 19 -0.1239  6.64   0.019 -0.59   True
             O1b O2a O3ai 22 -0.1190 14.57   0.001 -0.81   True
            O1b O2a O3aii 22 -0.1183 14.61 0.00099 -0.82   True
             O1b O2a O3bi 22 -0.1290  8.62  0.0079 -0.63   True
            O1b O2a O3bii 22 -0.1267  8.06  0.0098 -0.61   True
             O1b O2b O3ai 22 -0.1213 15.63 0.00073 -0.84   True
            O1b O2b O3aii 22 -0.1202 15.56 0.00074 -0.84   True
             O1b O2b O3bi 22 -0.1310  9.48  0.0057 -0.66   True
            O1b O2b O3bii 22 -0.1281  8.85  0.0072 -0.63   True
O1a O2a O3ai files' clock 19 -0.1197 12.02  0.0028 -0.80   True
 O1a O2a O3ai reject>80uV 14 -0.1348 10.63  0.0062 -0.87   True
[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57500 $TMPDIR/nb.txt | head -c 29500
```

```
, 0.0079, 0.0065]           True          156.2                   167.3   (True, True)
             O1b O4a O5b [156.0, 156.0, 180.0, 172.0]  [0.012, 0.0114, 0.0082, 0.0067]           True          164.1                   168.6   (True, True)
             O1b O4b O5a [156.0, 156.0, 188.0, 164.0] [0.0121, 0.0115, 0.0078, 0.0063]           True          156.2                   167.8   (True, True)
             O1b O4b O5b [164.0, 156.0, 180.0, 180.0] [0.0092, 0.0085, 0.0067, 0.0055]           True          164.1                   171.3   (True, True)
O1a O4a O5a files' clock [156.0, 148.0, 172.0, 156.0]  [0.0145, 0.0134, 0.0088, 0.008]           True          156.2                   165.2   (True, True)
 O1a O4a O5a reject>80uV [156.0, 148.0, 172.0, 156.0]   [0.015, 0.014, 0.0102, 0.0095]           True          156.2                   165.7   (True, True)
O1a O4a O5a reject>100uV [148.0, 148.0, 188.0, 156.0] [0.0139, 0.0134, 0.0085, 0.0073]           True          156.2                   167.3   (True, True)
main reading: individual latencies from 109.4 to 257.8 ms; at the window's edge: 0 of 76 ; peaks not above zero: 0


=== [35] markdown
### trf-peak-latency-noise

Claim: The latency of the late TRF peak is longer at the higher noise level.

Paper (Results, Influence of WM load on speech envelope entrainment, paragraph 1; Figure 4C): "For the higher noise level, the peak latency increased ... and the peak amplitude decreased"

=== [36] code
_ = report(ptrf(1), "noise", 1, 1, N_TRF)
--- out: stream []
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87000 $TMPDIR/nb.txt; head -c 21000 hjortkjr-2018.yaml
```

```
<persisted-output>
Output too large (29.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/2c49badc-b0c9-41b5-a982-e185a79b0533/tool-results/bazckhtnb.txt

Preview (first 2KB):
 0.01   0.0094] above [4, 4, 4] partially
   O7b pooled subjects mean of 4 floor [0.0246 0.021  0.0191] above [True, True, False] reproduced
   O7b pooled subjects each floor [0.0496 0.0429 0.0391] above [4, 4, 0] reproduced


=== [53] markdown
### delta-entrainment-decreases-noise

Claim: Delta-band speech envelope entrainment is lower at the higher noise level.

Paper (Results, Influence of WM load on speech envelope entrainment, paragraph 3; Figure 4E): "Increasing the background noise level reduced prediction correlations in the delta band ... and in the theta band"

=== [54] code
_ = report(etab("delta"), "noise", -1, 4, N_ENT)
--- out: stream []
Main reading: O1a O4a O5a O6a | means (SEM): 1-back low 0.0910 (0.0080); 2-back low 0.0822 (0.0072); 1-back high 0.0767 (0.0086); 2-back high 0.0605 (0.0057)
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21000 hjortkjr-2018.yaml
```

```
ure 3B
    quote: Frontal theta power increased at the start of the trial and increased additionally during
      the 2-back task compared to the 1-back task
    statistics:
      - test: repeated measures ANOVA, main effect of n-back
        statistic: F(1, 18) = 10.88
        p: 0.004
        n: 19 subjects
    criterion: M1 to M3, readings O1 to O3. Theta power at AFz, test M9 on 19 subjects. Reproduced
      when the main effect of n-back has p < 0.05 with higher theta for 2-back; not reproduced otherwise.
      The group means of the conditions and the effect size are reported either way. Reviewer
      2 (point 3 of the first review) names Fz for the first submission; the published analysis uses
      AFz.
  - id: theta-rises-at-trial-start
    statement: Frontal theta power rises at the start of the trial and stays high for the rest of
      it.
    source: Results, Influence of WM load on alpha and theta power, paragraph 1; Figure 3A; Discussion,
      Dynamics of alpha and theta power and pupil dilations during WM load, paragraph 2
    quote: An initial increase in theta power was observed in the beginning of the trials ... In the
      remaining parts of the trial, theta power remained high
[... 281 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL https://zenodo.org/api/records/1158410 | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/../nope 2>/dev/null; tail -c +2000 hjortkjr-2018.yaml | head -c 19500
```

```
of noise alone, then 45 to 55 s of speech, a list of 30 spoken Danish numbers, in noise.
# There are 20 lists, and the same lists serve both n-back levels. EEG: 64 scalp electrodes
# (BioSemi, 10/20), two mastoids and EOG, recorded at 512 Hz, analysed at 128 Hz. Button presses
# to targets. Speech envelopes. Subjects analysed: 22 for behaviour (df 1,21), 12 for pupil (df
# 1,11), 19 for all EEG measures (df 1,18). The excluded subjects are not named.
# The archive's description of Zenodo 1158410 says that it holds, per subject (N = 22), the aligned
# EEG, mastoid and EOG channels and the clean speech envelope for 40 trials at 128 Hz, with a
# condition code (1 low noise 1-back, 2 low noise 2-back, 3 high noise 1-back, 4 high noise
# 2-back). It names no pupil data, button presses, noise or noisy mixture. Whether they are there
# is for the author to find.
#
# Method fixed by the paper. Criteria refer to these by number.
# M1 Epochs. From 5 s before to 45 s after speech onset, high-pass 0.5 Hz, re-referenced to the
#    mean of the two mastoids (one subject with noisy mastoids to the mean of the 64 scalp
#    electrodes), 128 Hz (EEG data pre-processing, paragraph 1).
# M2 Cleaning. Bad channels found by eye (2.4 +/- 1.9 per subject) and interpolated from nearest
#    neighbours. Infomax ICA on the data high-passed at 1 Hz; components judged ocular (most, and
#    highly correlated with the EOG), muscle or cardiac removed (6.9 +/- 2.6%, 2 to 7 components)
#    and the filter applied to the 0.5 Hz data. Remaining bad trials found by eye and removed, as
#    were trials with under 25% of targets detected (7.6 +/- 4.2 trials per subject). Three
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88800 $TMPDIR/nb.txt | cut -c1-600
```

```
O6b 22 -0.0130 10.32  0.0042 -0.68   True
             O1b O4b O5a O6a 22 -0.0119  9.98  0.0047 -0.67   True
             O1b O4b O5a O6b 22 -0.0125  8.72  0.0076 -0.63   True
             O1b O4b O5b O6a 22 -0.0123 11.54  0.0027 -0.72   True
             O1b O4b O5b O6b 22 -0.0129 10.39  0.0041 -0.69   True
O1a O4a O5a O6a files' clock 19 -0.0167 12.56  0.0023 -0.81   True
 O1a O4a O5a O6a reject>80uV 14 -0.0249 30.70 9.5e-05 -1.48   True
O1a O4a O5a O6a reject>100uV 21 -0.0181 14.42  0.0011 -0.83   True
readings where the claimed effect is found: 16 of 16


=== [55] markdown
### delta-entrainment-decreases-nback

Claim: Delta-band speech envelope entrainment is lower in the 2-back than in the 1-back task.

Paper (Results, Influence of WM load on speech envelope entrainment, paragraph 3; Figure 4E): "Increased WM load in the n-back task also decreased entrainment in both the theta band ... and the delta band"

=== [56] code
_ = report(etab("delta"), "nback", -1, 4, N_ENT)
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "EEG data pre|epoch|noise floor|97.5|40 ?mm|Bonferroni|lambda|ridge|leave-one|cross-valid|mastoid|normaliz|5 ?s |cluster|fieldtrip|excluded|filter" paper/*.txt | cut -c1-1800 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '71,77p;107,125p' paper/*.txt | cut -c1-2500; sed -n '985,1010p;640,675p' paper/*.txt; grep -n -i -E "same lists|each list|lists were|10 s\b|first ~" paper/*.txt | cut -c1-700 | head -20
echo ==== ; curl -s https://zenodo.org/api/records/1158410/files/DATA.zip/container | head -c 5000
echo; curl -s "https://zenodo.org/api/records?q=creators.name:Hjortkj*&size=25" | python3 -I -c "
import json,sys
for h in json.load(sys.stdin)['hits']['hits']: print(h['id'],h['metadata']['title'],[f['key'] for f in h.get('files',[])][:8])"
python3 -c "import numpy,scipy,sys;print(numpy.__version__,scipy.__version__)"; python3 -c "import statsmodels,fsspec,picard,mne"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy fsspec statsmodels pandas 2>&1 | tail -3
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, nback as nb, pandas as pd
from scipy import stats
from scipy.signal import freqz, firwin
from statsmodels.stats.anova import AnovaRM
g=np.random.default_rng(0)
# TRF: direct vs moments
T=2000; w0=np.zeros(52); w0[20]=1; tr=[];raw=[]
for i in range(8):
    e=np.convolve(g.normal(size=T+600),np.ones(10)/10,'same')+3
    X=nb.lagged(e,449,T); y=np.c_[X@w0+g.normal(size=T)*.5+2, g.normal(size=T)]
    assert np.allclose(X[100,7],e[449+100-7])
    raw.append((X,y)); tr.append(nb.moments(X,y))
m=nb.stack(tr); 
for o4 in 'ab':
  W=nb.loo_weights(m,o4)
  XX=np.concatenate([r[0] for r in raw[1:]]);YY=np.concatenate([r[1] for r in raw[1:]])
  mx,sx=XX[:,0].mean(),XX[:,0].std(); Z=(XX-mx)/sx; V=(YY-YY.mean(0))/YY.std(0)
  d=np.linalg.solve(Z.T@Z+4096*nb.penalty(o4),Z.T@V)
  r=[[np.corrcoef(raw[t][0]@W[t][:,c],raw[t][1][:,c])[0,1] for c in range(2)] for t in range(8)]
  print(o4,'w maxdiff',abs(d-W[0]).max(),'r diff',abs(np.mean(r,0)-nb.pearson(W,m)).max(), 'peak lag',W[0][:,0].argmax())
  j=[]
  for c in range(2):
    P=np.concatenate([(raw[t][0]-raw[t][0][:,0].mean())/raw[t][0][:,0].std()@W[t][:,c] for t in range(8)]); Q=np.concatenate([stats.zscore(raw[t][1][:,c]) for t in range(8)])
    j.append((P@Q)/np.sqrt((P@P)*(Q@Q)))
  P2=nb.pearson(W,m,'a','b') if False else nb.pearson(W,m,'b'); print('joined',j,P2)
# anova
v=g.normal(size=(19,4))+[0,.5,.2,1]
df=pd.DataFrame([dict(s=i,n=c%2,z=c//2,y=v[i,c]) for i in range(19) for c in range(4)])
print(AnovaRM(df,'y','s',['n','z']).fit().anova_table['F Value'].values,[nb.anova2x2(v)[k]['F'] for k in('nback','noise','inter')])
# filters
for b,(l,h) in nb.BANDS.items():
    x=np.arange(0,40,1/128); print(b,{f:round(float(np.sqrt(2)*nb.fir(np.sin(2*np.pi*f*x)[None],l,h)[0,1000:-1000].std()),3) for f in (.5,l,(l+h)/2,h,h+1)})
# cluster FWER
adj=np.zeros((64,64),bool)
for i in range(63): adj[i,i+1]=adj[i+1,i]=1
p=[]
for k in range(300):
    d=g.normal(size=(19,64)); d=d+np.roll(d,1,1)
    c=nb.cluster_test(d,adj,g,500); p.append(c[0]['p'] if c else 1)
p=np.array(p); print('null rate p<.05,<.01',(p<.05).mean(),(p<.01).mean())
d=g.normal(size=(19,64)); d[:,10:20]+=1.5; print(nb.cluster_test(d,adj,g,1000)[0])
W=nb.window_mask('a');print(nb.STARTS[W][[0,-1]],nb.STARTS[nb.window_mask('b')][[0,-1]],nb.LAG_MS[nb.PEAK[[0,-1]]])
E
$TMPDIR/v/bin/python -I $TMPDIR/t.py
sed -n '532,560p' paper/*.txt; sed -n '115,115p;111,113p' paper/*.txt | cut -c1-3000; grep -n "nonmatching\|noise floor" paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verification report, round 1: doi:10.1111/ejn.13855, Zenodo 1158410**

`docs/protocol.md`, `docs/archives/` and the attempt record were not among my files. I followed the instructions in the request and the claims file. Where readings disagree, I took the outcome from the main reading (O1a and reading (a) of the rest).

The claims file has 28 claims. My outcomes are 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked.

## A. Outcomes

| Claim id | Outcome | Reason |
|---|---|---|
| behaviour-dprime-lower-2back | blocked (data_missing) | The files have 70 channels and a condition code, with no button presses (cells 3, 8; Zenodo description). |
| behaviour-dprime-no-noise-effect | blocked (data_missing) | Same. |
| behaviour-2back-declines-over-trial | blocked (data_missing) | Same. |
| pupil-dilation-time-course | blocked (data_missing) | No pupil channel or file. |
| pupil-larger-2back | blocked (data_missing) | Same. |
| pupil-no-noise-effect | blocked (data_missing) | Same. |
| alpha-oz-decreases-2back | reproduced | F(1,18) = 11.11, p = 0.0037, lower in 2-back; holds in 16 of 16 readings (cell 16). The paper's F is 30.15. |
| alpha-nback-cluster | reproduced | One negative cluster of 39 electrodes, P = 0.0016, with 16 posterior and 14 central. P < 0.01 in every reading and seed (cell 24). |
| theta-afz-increases-2back | reproduced | F = 10.88, p = 0.0040, higher in 2-back; 16 of 16 readings (cell 20). |
| theta-rises-at-trial-start | reproduced | The first window (0.856 / 0.870) is below every comparison window for both levels, under all O1a readings (cell 28). It fails under O1b with the window centred on onset. See B4. |
| theta-no-clusters | reproduced | Smallest n-back cluster P is 0.021 to 0.026 over seeds, and there is no noise cluster (cell 26). Under O1b a noise cluster appears in every reading (P = 0.0014 to 0.0058). Rests on O1a. |
| alpha-no-noise-effect | reproduced | F = 0.69, p = 0.42; 16 of 16 readings (cell 18). |
| theta-no-noise-effect | reproduced | F = 0.00, p = 0.96. All 8 O1b readings show a significant noise effect (p = 0.001 to 0.005) (cell 22). Rests on O1a. |
| no-2back-specific-decline-in-power-or-pupil | reproduced, EEG part only | No measure falls more in 2-back; smallest p of 32 is 0.137 (cell 30). The pupil part is blocked, and the test rests on an assumption, as the criterion says. |
| trf-late-positive-peak | reproduced | A positive local maximum in all four conditions; 156.2 ms (a) and 168.7 ms (b), both within 153 to 187 (cell 34). |
| trf-peak-latency-noise | reproduced | +18.3 ms, F = 7.17, p = 0.015; 8 of 8 readings (cell 36). |
| trf-peak-amplitude-noise | reproduced | F = 19.08, p = 0.0004, smaller in high noise; 8 of 8 readings (cell 38). |
| trf-peak-no-nback-effect | reproduced | Amplitude p = 0.27, latency p = 0.59 (cell 40). Amplitude becomes significant (p = 0.026, 0.028) with the identity penalty plus averaged TRFs, which would make it partial. |
| entrainment-topography | reproduced | Mean r is 0.0727 at the 12 electrodes and 0.0487 at the other 52, higher in 19 of 19 subjects (cell 42). |
| broadband-entrainment-decreases-nback | reproduced | F = 16.06, p = 0.0008; 16 of 16 readings (cell 44). |
| broadband-entrainment-decreases-noise | reproduced | F = 12.26, p = 0.0025; 16 of 16 readings (cell 48). See B5. |
| broadband-entrainment-interaction | not_reproduced | F = 0.23, p = 0.64; 0 of 16 readings. The difference has the claimed sign, but its 95% CI is -0.0078 to 0.0124 (cell 50). |
| band-entrainment-above-noise-floor | partially_reproduced | Under the group-mean floor (O7a), alpha (0.0143) is above it (0.0031), as are delta and theta, in all 16 readings (cell 52). The pooled floor compared per condition gives "reproduced" in all 16. Rests on O7. |
| delta-entrainment-decreases-noise | reproduced | F = 14.81, p = 0.0012; 16 of 16 readings (cell 54). |
| delta-entrainment-decreases-nback | reproduced, fragile | F = 4.94, p = 0.039, but only 4 of 16 readings hold. It fails for joined r (O6b, p = 0.052 to 0.061) and for all of O1b (cell 56). |
| theta-entrainment-decreases-noise | reproduced, fragile | F = 4.67, p = 0.0445; 10 of 16 readings hold. Six of the 8 O1a readings fail, as does the 80 uV threshold (p = 0.18) (cell 58). |
| theta-entrainment-decreases-nback | reproduced | F = 7.02, p = 0.016; 16 of 16 readings (cell 60). |
| clean-envelope-predicts-better-than-noisy | blocked (data_missing) | Only the clean envelope is deposited. The noise differed on every trial and is absent. |

**Blocked claims, archive check.** The API lists one file, `DATA.zip` (3,233,215,648 bytes, same MD5 as the notebook). The description names only EEG, mastoids, EOG, clean envelopes and condition codes. I found no part of the seven blocked claims that could be tested. A Zenodo author search returned five other records, and none has a title or file name suggesting this study's behaviour, pupil or noise data.

## B. Problems

1. **[affects a conclusion]** Cleaning rules, `nback.py` (`BAD_*`, `EOG_R`, `MUSCLE_RATIO`, `REJECT_UV`) and cell 12.
   - The thresholds are the author's own, tuned to the paper's counts. This is stated, allowed by O1a and reasonable.
   - The outcomes of theta-no-noise-effect, theta-no-clusters and delta-entrainment-decreases-nback depend on O1a against O1b. They must be marked as resting on an assumption.
2. **[affects a conclusion]** Noise-floor level, cell 52. The paper does not define it, and O7a and O7b give different outcomes. Under O7b with the mean of four conditions, alpha sits on the boundary: 0.0143 against 0.0140 to 0.0143. The verdict there flips between the 5000-draw and 1000-draw runs of the same reading.
3. **[affects a conclusion]** Averaging and joining of trials (O5, O6), cells 56 and 58. The delta n-back and theta noise effects cross p = 0.05 with these choices. Neither should be reported as robust.
4. **[does not affect a conclusion]** Cell 28 labels the first value "window before the noise". That window spans -3.5 to +1.5 s, so it includes the noise onset at -1.5 s. Its theta (1.16 / 1.12) is higher than the 5 to 45 s mean, so theta falls sharply before it "rises". The criterion is met, but this should be stated beside the outcome.
5. **[does not affect a conclusion]** Speech list and noise level are fully confounded (cells 10, 46). The notebook discloses this. Its list-level test (p = 0.00011) shows consistency across lists but cannot separate noise from list content.
6. **[does not affect a conclusion]** Fewer trials are rejected in 2-back than in 1-back (p = 0.02, cell 12), unlike the paper. The notebook discloses this. More 2-back training trials should, if anything, work against the entrainment decrease.
7. **[does not affect a conclusion]** Cell 52 compares joined r (O6b) with a floor built from trial-averaged r. The cell says so, but those rows are not like for like. The main reading is unaffected.
8. **[does not affect a conclusion]** Cell 30 omits the whole-epoch divisor (O3 ii), although cell 0 says every reading is run. It only rescales each subject's values, and the smallest p is 0.137.
9. **[does not affect a conclusion]** At 40 mm the template gives 3.8 neighbours, where the paper reports 7.6 (cell 24). The 60 mm variant (8.1) gives the same decisions.
10. **[does not affect a conclusion]** The latency differences are clearly non-normal (Shapiro-Wilk p = 0.00025, cell 36), and no rank test is given. The effect holds in all 8 readings, and only 3 of 19 subjects go the other way.
11. **[does not affect a conclusion]** Cell 3 finds a correlation of 0.821 between two trials and only notes that a duplicate would give 1. The pair is not identified or explained.
12. **[does not affect a conclusion]** Cell 61 states that a Zenodo search was made, but shows no output for it. My own search agrees with it.

**Code checks that passed**
- On synthetic data, `lagged`, `moments`, `fit`, `loo_weights` and `pearson` (O6a) match a direct fit to about 1e-13. O6b agrees to about 3e-5.
- `anova2x2` matches statsmodels.
- The filters have the stated passbands, with half amplitude at the band edges.
- `cluster_test` finds a planted cluster. Its false-positive rate on null data is about 2% at P < 0.01, as expected when each sign is tested separately.
- I found no leakage by reading the code. The held-out trial is excluded from fitting, and each list occurs once per condition.
- The numbers I traced derive from the loaded data.

**Claims file.** The EEG statistics and method quotes I compared with the paper match, and I found no misreading. The entrainment-topography criterion is lenient, since the 12 electrodes include no temporal site.

## C. What I could not check

- **Real-data preprocessing** (ICA components, bad channels, rejected trials). Component maps and spectra, plus before-and-after traces for a few subjects, would allow it. Subjects 4, 9, 13 and 19, with 6 to 8 muscle components each, matter most.
- **Which three subjects the paper excluded.** The deposit does not say. A leave-one-subject-out or alternative-exclusion table for the delta n-back and theta noise effects would show how much this matters.
- **Whether the n-back codes are right.** Nothing in the files confirms them independently, as the notebook says.
- **Whether lambda = 2^12 is on the accuracy plateau here**, as the paper reports. A short lambda sweep would show this and help choose between the O4 penalties.
- **The 0.821 trial pair.** Printing the subject and trial numbers would settle it.
- **The paper's figures**, including the noise floor drawn in Figure 4E. Only the text was supplied, so O7 cannot be resolved from it.
- **The linked toolbox code** (default penalty, trial averaging). I relied on the claims file's description of it.

## End of run

15 turns, 2 minutes, $1.17 at API prices, result: success.
