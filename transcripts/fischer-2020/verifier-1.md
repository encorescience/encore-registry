# fischer-2020 · verifier-1 · run 51869149364

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100; wc -c $(find . -name '*.py' -o -name '*.y*ml' -o -name '*.ipynb' -o -name '*.md' | grep -v .claude) ; for f in $(find . -name '*.y*ml' | grep -v .claude); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (82.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/26900ea9-1def-417d-9b8d-4c514cad593d/tool-results/bspndjqiy.txt

Preview (first 2KB):
./.bashrc
./.idea
./bunfig.toml
./.bash_profile
./package.json
./.yarnrc.yml
./.npmrc
./rsc.py
./.env.test
./.env.production
./fischer-2020.yaml
./paper/10.7554-elife.51458.txt
./.env.test.local
./.github
./.vscode
./.env.production.local
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat rsc.py
```

```
"""Loading and measures for Fischer et al. (2020), DRYAD:8gtht76k8, version 49922.

The deposit is one zip file, staged by the registry at ZIP_PATH (docs/archives/dryad.md) and read
in place, in memory. It holds six sessions: three mice, each imaged naive and expert.

Where the parameters come from
- "criterion": the claim's criterion in claims/fischer-2020.yaml, which cites the paper or MTH3.m.
- "Methods": a passage of the paper's Materials and methods.
- "standard": a choice that the paper leaves open and that is said to be one here or in the notebook.

Behaviour columns (claims file header, from the program MTH3.m): time (s), position (cm), frame
interval (s), velocity (cm/s), world, valve (1 lick-triggered reward, 2 default reward), trial
counter, licks in the frame, wheel velocity in open loop (-1 in closed loop). Worlds 3 and 4 are
the short and the long track, by their reward positions; world 5 is the black box.
"""
import hashlib
import io
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor
[... 433 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 fischer-2020.yaml
```

**Agent calls Bash**

```bash
tail -c +29001 fischer-2020.yaml | head -c 28500
```

```
# Claims for Fischer, Mojica Soto-Albors, Buck & Harnett (2020), "Representation of visual
# landmarks in retrosplenial cortex", eLife 9:e51458, tested on DRYAD:8gtht76k8.
# Text read: the version of record (PubMed Central PMC7064342, JATS XML flattened, stored
# 2026-12-20), with Results, all figure legends, the figure supplements' legends, and Materials
# and methods. The figures were read at eLife (version 1, 2020-03-10) for axes, units and panel
# values the text does not give. The paper has no supplementary text or tables.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-25, protocol as stated in docs/protocol.md. The dataset's files were not looked at, only
# its title and description on Dryad.
#
# Code read: the paper's only code is eLife "Source code 1. Analysis code."
# (elife-51458-code1-v1.zip, sha256 658a447e4b55f0a158d9e432907de8bb390c103dcde44b36675ea6431157139f).
# There is no repository or commit. Despite its title it holds no analysis: MTH3.m and MTH3.mat are
# the ViRMEn program that ran the task. It fixes the track's geometry and the behaviour columns,
# and nothing about neurons, transients, alignment or statistics. The program is called "MTH3.m"
# in the criteria.
#
# Data the paper used
# - RSC imaging: GCaMP6f neurons in dysgranular RSC (A30) of expert mice, n = 7 mice, 966 neurons
#   with more than 0.5 transients/min, 491 task engaged; 15.5 or 31 Hz (one session of six planes
[... 447 more lines not kept]
```

```
or a value fails. A leave-one-out template is shown
    as a variant.'
  depends_on:
  - fig2cd-landmark-aligned-majority
- id: layer5-fewer-landmark-neurons
  statement: Trial onset, landmark and reward neurons occur in layer 2/3 and layer 5, but layer 5 has
    significantly fewer landmark neurons.
  source: Results, Trial onset, landmark, and reward encoding neurons in RSC, paragraph 3; Figure 2,
    figure supplement 1B and 1C
  quote: However, L5 contained substantially fewer landmark neurons
  statistics:
  - test: one-way ANOVA
    p: 1.0e-08
    p_relation: <
    corrected: Tukey HSD post-hoc test with Bonferroni correction
  expected:
  - quantity: landmark neurons, layer 2/3, short trials
    value: 0.298
    tolerance: 0.0298
    unit: fraction
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57501 fischer-2020.yaml
```

```
orrelated
  statement: The fraction of neurons aligned to trial onset, landmark or reward does not correlate with
    the session’s task score.
  source: Figure 4, figure supplement 1E
  quote: Correlation between task score and fraction of neurons aligned to trial onset, landmark and
    reward (Pearson correlation, p = 0.836)
  statistics:
  - test: Pearson correlation
    p: 0.836
  criterion: A claim of absence, judged on the paper's Pearson correlation. The panel fits one line
    and prints one p-value over all points, so the correlation is taken over the fractions of all three
    categories and both trial types together (fig2cd-landmark-aligned-majority) against the task score
    of their recording (task-score-expert). Reproduced when p >= 0.05, not reproduced otherwise. The
    correlation within each category is shown as a variant.
  depends_on:
  - fig2cd-landmark-aligned-majority
  - task-score-expert
- id: running-speed-modulation-rare
  statement: Few neurons have transient amplitudes that vary with running speed (29 on short trials
    and 51 on long trials); of these, 22 correlate positively and 58 negatively.
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json,sys
nb=json.load(open('reproduce_fischer_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if 'image/png' in o.get('data',{}): t+=' <IMG>'
        if o['output_type']=='error': t+='ERR '+o['evalue']
        print('--- OUT:',t)
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
826  7790 64334 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Fischer et al. (2020) from DRYAD:8gtht76k8

Paper: Fischer LF, Mojica Soto-Albors R, Buck F, Harnett MT (2020). Representation of visual landmarks in retrosplenial cortex. *eLife* 9:e51458. [doi:10.7554/eLife.51458](https://doi.org/10.7554/eLife.51458). The claims file was written from the version of record (PMC7064342).

Dataset: [doi:10.5061/dryad.8gtht76k8](https://doi.org/10.5061/dryad.8gtht76k8), version 49922, published 2020-02-05. It is the only published version, so it is the one pinned. It is one file, `Fischer_RSC_revision_data.zip` (SHA-256 `ae0004f7b0593a30de8f3a62925139c49b56786300c770995f5ec30c7f84e2eb`), staged by the registry and read in place. The paper's second deposit, doi:10.5061/dryad.6vd388v, was not found by Dryad's API or by doi.org on 2026-12-25.

What it holds: Three mice, each imaged once naive and once expert (Figure 6). The 7 mice of the main imaging results, the behaviour and inactivation groups, the V1 axons and every decoupled ("open loop") recording are not in it. Five claims are tested and the others are blocked.

Random numbers: Generators are seeded from the claim (`rsc.seed_of`). The rotations that select neurons use the seed of `task-engaged-neurons`, the claim that fixes the selection. Results are repeated under four more seeds.

| Claim | Status |
|---|---|
| default-reward-fraction | blocked: data missing |
| licking-spatially-modulated | blocked: data missing |
| task-score-expert | blocked: data missing |
| training-sessions | blocked: data missing |
| first-lick-independent-of-start | blocked: data missing |
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
-11.14      0.82     -0.48                       5.01
   LF191024_1 expert     206              46                   51         53.18               51.94     53.55     57.48                      53.18

Expert sessions, mean and SEM over the 3 mice; the paper has 47.21 +- 2.6 cm, so the range is 44.61 to 49.81
  (a) any lick                  44.45 +- 4.39   within tolerance: False
  (b) after landmark            45.96 +- 3.38   within tolerance: True
  (a) mean                      38.01 +- 8.02   within tolerance: False
  (b) mean                      47.10 +- 6.32   within tolerance: True
  (a) with incomplete trial     44.45 +- 4.39   within tolerance: False


##### [20] markdown
## Neurons that gain or amplify tuning

**Claim.** With training, some neurons without discernible spatial tuning gain a spatial receptive field, and others amplify the response they already had.

**Paper** (Results, Changes in spatial encoding after task acquisition, paragraph 1; Figure 6A and 6B): "We found some neurons that previously had not expressed discernible spatially tuned activity, establishing spatial receptive fields, while showed amplified responses ( Figure 6A and B )"

Neurons are matched by ROI id. A neuron gains tuning when it is engaged only in the expert session, on either trial type. It is amplified when it is engaged in both on a trial type and its landmark-aligned mean trace peaks higher in the expert session.

[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 $TMPDIR/nb.txt | head -c 29000
```

```
zero:", int(bright["within 0.01"].sum()), "of", len(bright))
fig, axes = plt.subplots(1, 3, figsize=(9, 2.6), sharey=True)
low, high = [], []
for ax, (mouse, pair) in zip(axes, rsc.MICE.items()):
    for s, color in zip(pair, (ORANGE, BLUE)):
        y = data[s]["brightness"]
        y = y[:len(y) // 500 * 500].reshape(-1, 500).mean(1)
        ax.plot((np.arange(len(y)) + 0.5) * 500, y / y[0], color=color, lw=2, label=rsc.STAGE[s])
        low.append((y / y[0]).min()); high.append((y / y[0]).max())
    ax.set(title=mouse, xlabel="imaging frame")
axes[0].set_ylabel("frame brightness / first 500 frames")
axes[0].legend(frameon=False)
fig.tight_layout(); plt.show()
print(f"plotted values (means of 500 frames) range from {min(low):.2f} to {max(high):.2f}")
--- OUT:                session  stage  frames  mean  slope per frame  within 0.01  without first and last 100  per behaviour frame (bri_aligned)  fitted change over session %  slope / mean
   LF191022_3/20191119  naive   29498  5474         0.008795         True                    0.009356                           0.004465                         4.855     1.607e-06
   LF191022_3/20191204 expert   30974  4773         -0.02744        False                    -0.02709                           -0.02037                        -16.35    -5.749e-06
LF191023_blue/20191119  naive   28627  4613        -0.002324         True                   -0.001858                          -0.001197                        -1.432    -5.037e-07
LF191023_blue/20191204 expert   39753  4723         -0.02237        False                    -0.02226                           -0.01376                        -17.21    -4.737e-06
   LF191024_1/20191115  naive   26445  2873       -0.0004227         True                  -4.468e-05                         -0.0002202                       -0.3883    -1.471e-07
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
F=paper/10.7554-elife.51458.txt; wc $F; grep -n -i -E "population vector|na[iï]ve|0\.5 transients|six standard|shuffl|25% of trials|task score|brightness|transients/min|half of|z-score|landmark selectivity index|Data avail|dryad|separate group" $F | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8/versions" "https://datadryad.org/api/v2/versions/49922/files" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.6vd388v"; do echo "== $u"; curl -sS -m 60 "$u" | head -c 5000; echo; done; ls docs 2>&1
```

```
Exit code 2
== https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8
{"_links":{"self":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8"},"stash:versions":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8/versions"},"stash:version":{"href":"/api/v2/versions/49922"},"stash:download":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.8gtht76k8/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"identifier":"doi:10.5061/dryad.8gtht76k8","id":40689,"storageSize":520609491,"relatedPublicationISSN":"2050-084X","title":"Representation of visual landmarks in retrosplenial cortex","authors":[{"firstName":"Lukas","lastName":"Fischer","email":"[removed: an e-mail address]","affiliation":"Massachusetts Institute of Technology","affiliationROR":"https://ror.org/042nb2s44","affiliations":[{"organization":"Massachusetts Institute of Technology","identifier":"https://ror.org/042nb2s44"}],"orcid":"0000-0001-9422-3798"},{"firstName":"Raul","lastName":"Mojica Soto-Albors","email":"[removed: an e-mail address]","affiliation":"Massachusetts Institute of Technology","affiliationROR":"https://ror.org/042nb2s44","affiliations":[{"organization":"Massachusetts Institute of Technology","identifier":"https://ror.org/042nb2s44"}],"orcid":"0000-0002-6987-5417"},{"firstName":"Friederike","lastName":"Buck","email":"[removed: an e-mail address]","affiliation":"Massachusetts Institute of Technology","affiliationROR":"https://ror.org/042nb2s44","affiliations":[{"organization":"Massachusetts Institute of Technology","identifier":"https://ror.org/042nb2s44"}]},{"firstName":"Mark Thomas","lastName":"Harnett","email":"[removed: an e-mail address]","affiliation":"Massachusetts Institute of Technology","affiliationROR":"https://ror.org/042nb2s44","affiliations":[{"organization":"Massachusetts Institute of Technology","identifier":"https://ror.org/042nb2s44"}]}],"abstract":"\u003cp\u003eThe process by which visual informat
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, rsc, json, base64
print(rsc.seed_of("task-engaged-neurons"))
rng=np.random.default_rng(0)
# transient_rate
dt=np.full(6000,.05); x=rng.normal(0,.1,(6000,2)); x[1000:1020,0]+=3; x[3000:3005,0]+=3
print('rate a',rsc.transient_rate(x,dt,'a')*5, 'b',rsc.transient_rate(x,dt,'b')*5)
# correlation map vs numpy
a=rng.random((5,30)); b=rng.random((6,30)); m,_=rsc.correlation_map(a,b)
print('cm',np.abs(m-np.array([[np.corrcoef(p,q)[0,1] for q in b] for p in a])).max())
# population recovery + trial number effect
def mk(nt,N,noise,seed=0):
    r=np.random.default_rng(seed); c=r.uniform(0,47,N); bb=np.arange(47)
    tun=np.exp(-(bb[:,None]-c)**2/2/3**2)
    return (tun[None]+r.normal(0,noise,(nt,47,N))).astype(np.float32),np.ones((nt,47),np.float32)
for nt in (13,40,120):
    S=[mk(nt,45,1.5)]; r=rsc.population(S,S,47,1); print(nt,r['error'].mean().round(2),r['diagonal'].mean().round(2))
# mean vs null: unrelated activity diag
r=rsc.population([mk(20,45,.5)],[mk(20,45,.5,1)],47,1);print('unrel',r['error'].mean())
# _average check
dF=rng.normal(size=(500,3)).astype(np.float32); anc=np.array([50,150,260]);st=np.array([20,120,220]);en=np.array([100,200,330])
runs,n,l=rsc._average_runs(anc,st,en); M=rsc._average(np.concatenate([dF,dF]),runs,n,7)
R=np.roll(dF,-7,0); ref=[]
for k in l:
    fr=anc+k; ok=(fr>=st)&(fr<en); ref.append(R[fr[ok]].mean(0))
print('avg',np.abs(M-np.array(ref)).max(), n.min(), l[0],l[-1])
nb=json.load(open('reproduce_fischer_2020.ipynb'));k=0
import os
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        if 'image/png' in d:
            open(os.environ['TMPDIR']+f'/f{i}.png','wb').write(base64.b64decode(d['image/png']))
E
python3 $TMPDIR/t.py; ls $TMPDIR/*.png; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, rsc, json, base64
ModuleNotFoundError: No module named 'numpy'
ls: cannot access '/tmp/claude-1001/*.png': No such file or directory
/tmp/claude-1001
```

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy pandas 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py; ls $TMPDIR/*.png
```

**Agent calls Bash**

```bash
F=paper/10.7554-elife.51458.txt; grep -n -i -E "Changes in spatial encoding|naïve|Population plot|classification|0\.5 transients|six standard|Regression line slopes|brightness|Data avail" $F | cut -c1-120; echo; grep -n -A6 -i -E "^#* ?(Neuron and axonal bouton classification|Population plot and population vector analysis|Image processing, segmentation|Changes in spatial encoding after)" $F | cut -c1-6000
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1251933947
rate a [1. 0.] b [1. 0.]
cm 1.7763568394002505e-15
13 31.12 0.21
40 9.31 0.37
120 3.76 0.67
unrel 90.47872340425532
avg 0.0 3 -30 49
/tmp/claude-1001/f24.png
/tmp/claude-1001/f29.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
F=paper/10.7554-elife.51458.txt; sed -n 113,119p $F | cut -c1-2500; grep -n -o -i -E ".{250}(first lick|task score).{300}" $F | head -12; grep -c '^- id:' fischer-2020.yaml; grep -n -o -i -E ".{200}(separate group|77 unique|7 mice|seven mice|depth of).{200}" $F | head; grep -n -o -i -E ".{100}(\.ini|depth).{100}" $F | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f24.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, rsc
# identical tuning/noise, differing only in trials: naive 13/22/16, expert 123/112/114
def mk(nt,N,noise,seed):
    r=np.random.default_rng(seed); c=r.uniform(0,47,N); bb=np.arange(47)
    return (np.exp(-(bb[:,None]-c)**2/2/3**2)[None]+r.normal(0,noise,(nt,47,N))).astype(np.float32),np.ones((nt,47),np.float32)
for nz in (.6,.9):
    A=[mk(n,15,nz,i) for i,n in enumerate((13,22,16))]; B=[mk(n,15,nz,i) for i,n in enumerate((123,112,114))]
    a=rsc.population(A,A,47,1); b=rsc.population(B,B,47,1); c=rsc.population(B,B,47,1,limit=[13,22,16])
    print(nz,[ (round(x['error'].mean(),2),round(x['diagonal'].mean(),2)) for x in (a,b,c)], rsc.t_test(a['error'],b['error']))
# trials()/task_score synthetic
rows=[]
def tr(w,n,lick,rew,v):
    for p in np.arange(60,rew+1,2.):
        rows.append([0,p,.05,40,w,v if p>=rew else 0,n,1 if p>=lick else 0,-1])
    for _ in range(20): rows.append([0,0,.05,0,5,0,n+1,0,-1])
k=1
for i in range(6):
    tr(3,k,300+2*i,330,1);k+=2; tr(4,k,350+2*i,390,2);k+=2
t=rsc.trials(np.array(rows)); print(t[['kind','complete','valve','first_lick','start_pos','end_pos']].head(4)); print(rsc.task_score(t))
E
$TMPDIR/v/bin/python $TMPDIR/t2.py
```

```
0.6 [(np.float64(4.7), np.float64(0.64)), (np.float64(1.0), np.float64(0.92)), (np.float64(4.14), np.float64(0.64))] 8.209677060346315e-18
0.9 [(np.float64(6.91), np.float64(0.44)), (np.float64(2.41), np.float64(0.84)), (np.float64(6.36), np.float64(0.45))] 2.4996400670745373e-14
    kind  complete  valve  first_lick  start_pos  end_pos
0  short      True    1.0       300.0       60.0    330.0
1   long      True    2.0       350.0       60.0    390.0
2  short      True    1.0       302.0       60.0    330.0
3   long      True    2.0       352.0       60.0    390.0
50.0
```

**Agent**

## A. Outcomes

The claims file has 55 claims. The notebook tests 5 and blocks 50.

| Claim | My outcome | Reason |
|---|---|---|
| learning-cohort-task-score | partially_reproduced | The range is 44.61 to 49.81 cm. Reading (a), any first lick, gives 44.45 ± 4.39 and misses by 0.16 cm. Reading (b), first lick after the landmark, gives 45.96 ± 3.38 and passes (cell 19). The outcome depends on a detail the paper leaves open. All three expert scores are well above zero. |
| fig6b-neurons-gain-tuning | reproduced | Both kinds occur: 24 neurons gain tuning, and 4 (short) and 5 (long) are amplified. This holds under every seed and reading except activity (b), where nothing is engaged (cell 21). The support is weak, because the opposite changes are more common: 40 lose tuning, and 10 and 12 weaken. |
| fig6cd-naive-code-degraded | reproduced, with a serious caveat | The expert-halves diagonal is 0.94 (short) and 0.90 (long). Naive with expert gives 0.38 and 0.33, and naive halves give 0.59 and 0.61. The order holds under every reading that was run (cell 23). With expert trials cut to the naive number, the expert diagonal falls to 0.71 and 0.66, so most of the gap to the naive halves is trial count. |
| fig6f-naive-higher-error | partially_reproduced | The naive error is higher at p < 0.001 on both trial types in every row of cell 26. On short trials the base passes both values (2.16 and 5.36 cm). On long trials it fails both (3.48 against 2.67 ± 0.46, and 7.74 against 5.7 ± 0.62). No variant matches all four means. With equal trial numbers the difference disappears in the base (p = 0.11 and 0.95). |
| imaging-stable | not_reproduced | Only 4 of 6 slopes are within 0.01. Two expert sessions have slopes of −0.027 and −0.022, a fall of 16 to 17% over the session. They also fail per behaviour frame and with the ends trimmed (cell 29). This covers only the six deposited sessions, not all those in the paper's panel. |
| 18 claims on the main expert imaging (task-engaged-neurons, fig2*, fig3*, single-peak-neurons, trial-outcome-*, accuracy-modulated-subset, onset-reward-no-trial-type-selectivity, task-score-fractions-uncorrelated, running-speed-modulation-rare) | blocked: data_missing | They need the 7 main mice. The deposit holds the "separate group of 3 mice". |
| 13 claims on decoupled presentation (fig4c, 4d, 4g, 4h, 4j, 4k, 4l; fig5*) | blocked: data_missing | Wheel velocity is −1 in at least 99.98% of frames in all six sessions, so no open-loop recording is present (cell 10). |
| 6 behaviour claims (default-reward-fraction, licking-spatially-modulated, task-score-expert, training-sessions, first-lick-independent-of-start, running-speed-short-long) | blocked: data_missing | The 12 or 13 expert sessions and the training record are absent. |
| 4 inactivation claims | blocked: data_missing | There are no VGAT-Cre sessions. |
| 4 layer claims | blocked: data_missing | The main recordings are absent. The notebook's extra reason, that no depth is given, is not shown (problem 8). |
| 4 V1 axon claims | blocked: data_missing | The 4 axon mice are absent. |
| pupil-unchanged | blocked: data_missing | Pupil traces exist, but only in virtual navigation. |

**Archive check.**
- Dryad's API lists one version (49922) with one file, `Fischer_RSC_revision_data.zip`. Its SHA-256 is the one in the notebook.
- The paper's second deposit, 6vd388v, returns "not-found".
- The API does not list the zip's contents, so the inventory rests on cells 10 and 11.
- Several blocked measures could be computed on the three expert mice, such as alignment categories, landmark against onset error, default rewards and speed. They would be a test in other animals, not of the claims as written. Cell 31 does some of this and rightly assigns no outcome.

**Helper tests on synthetic data.** These behaved correctly:
- `transient_rate`
- `correlation_map`, which matches `np.corrcoef` to 1e-15
- `_average_runs` and `_average`, against a direct calculation
- `trials` and `task_score`
- `population`

## B. Problems

1. **[affects a conclusion]** Trial number is confounded with training (cells 23, 26, 27).
   - Naive sessions have 12 to 27 trials per type and expert sessions have 88 to 123.
   - I simulated two populations with the same tuning and noise, using the notebook's short-trial numbers. `population` alone gave errors of 4.7 against 1.0 cm (p ≈ 1e-17) and diagonals of 0.64 against 0.92.
   - The formal outcomes follow the criteria, but the data do not show that the naive code itself is worse for fig6f. For fig6cd reading (b), only a small gap remains. The conclusions must say this.
   - The control is a good addition. It tests nothing across mice, and non-significance is not proof of equality.

2. **[affects a conclusion]** The task score outcome turns on the reading of "first lick" (cell 19). Both readings must be reported. Quoting only (b), or only the 0.16 cm miss of (a), would mislead.

3. **[affects a conclusion]** The gain and amplification counts have no chance level (cell 21).
   - Losses exceed gains, and weakening exceeds amplification, in every usable reading.
   - Changes in threshold crossing between two noisy sessions could produce both kinds. "Reproduced" means only that such neurons exist.

4. **[does not affect a conclusion]** Cell 6 says the clock offset "moves all trials of a session alike". Cell 5 contradicts this.
   - The lag drifts within a session, for example from 0 to 0.28 s in LF191022_3/20191204 and from 0 to 0.30 s in two naive sessions.
   - At about 52 cm/s, 0.28 s is roughly 15 cm of smear between early and late trials.
   - Offsets also differ between sessions, so fig6cd reading (a), naive with expert, can be lowered by misalignment alone. Reading (b) does not compare sessions and has the same direction.

5. **[does not affect a conclusion]** The base activity rule looks wrong for this deposit (cell 16).
   - It keeps 110 of 438 expert ROIs, though the Methods say ROIs below 0.5 transients/min were already excluded.
   - The added "no activity rule" variant gives 70 and 81 neurons, close to the paper's 81 and 80. The base gives 46 and 57.
   - The variant is labelled as outside the criterion and gives the same outcomes.

6. **[does not affect a conclusion]** Activity reading (b) is named by the criterion and engages no neurons. The notebook drops it from cells 23 and 26 and says so. Under it, fig6b would fail and fig6cd and fig6f could not be computed. The conclusions should mention this.

7. **[does not affect a conclusion]** Bin averaging (`_mean`).
   - The Methods say "all data points falling within a bin were averaged", which is the pooled version. The notebook calls that a "variant" and uses per-trial means as the base without stating the choice as an assumption.
   - Pooling gives fig6f errors of 4.49 and 9.43 cm (short) and 5.10 and 15.06 cm (long), so all four values fail. The outcome stays partial, but the short-trial match depends on this choice.

8. **[does not affect a conclusion]** Cell 32 says no depth is given for any session. No cell prints the `.ini` files, so this is asserted and not shown.

9. **[does not affect a conclusion]** The end-of-map reading (b), 110 and 170 cm, was run for fig6f but not for fig6cd. It changes the maps by only 1 to 2 bins.

10. **[does not affect a conclusion]** Scaling reading (b) in `scale` divides by the peak and is unstable when a naive neuron's peak is near zero or negative. This probably explains the drop of the naive short diagonal from 0.59 to 0.21 (cell 23). It should not be read as stronger degradation.

11. **[does not affect a conclusion]** Expert default rewards fall near 360 and 440 cm, not 340 and 400 (cell 12).
    - The expert reward zones were therefore about 40 and 60 cm long. This conflicts with the paper's 20 cm zone and its "same … reward contingencies" in both conditions.
    - The cell shows it, but no text explains it or says that expert trials could run farther.

12. **[does not affect a conclusion]** The fig6f test treats 5 cm bins as independent samples. This is the paper's method, but the real n is 3 mice. Naive error is higher in all five mouse and trial-type combinations computed (cell 27).

13. **[does not affect a conclusion]** fig6cd selects neurons on the expert session and then scores that same session, which favours the expert. This is inherent in the paper's design and is not mentioned.

**Claims file.** I found no misreading of the paper that changes an outcome. Two notes:
- The 0.01 limit for imaging-stable is read from a figure and is not the paper's. The two failing slopes exceed it by more than a factor of two.
- Figure 6E, the diagonal with each session's own neurons, has no claim, and the notebook does not report it.

## C. What I could not check

- **Naive and expert labels.** They are inferred from dates and behaviour, which is reasonable. Printing the `.ini` files would help, and would also settle the depth question.
- **Full zip inventory.** Cell 10 prints only folders. A listing of all file names and sizes would confirm that no open-loop or other-mouse file is present.
- **Chance level for fig6b.** Gain, loss and amplification counts between random halves of one session, at naive trial numbers, would show it.
- **Effect of clock drift.** Rerunning fig6cd and fig6f with the measured lag removed would show it.
- **Trial-matched comparison for naive with expert.** Reading (a) with expert trials also cut to the naive number, and a spread over random draws for the control, are not shown.
- **Brightness units.** I could not confirm that the paper's panel uses raw units per imaging frame. The notebook's assumption is reasonable.
- **Protocol and archive page.** `docs/protocol.md` and `docs/archives/` are not in my directory. I followed the instructions as given to me.
- **Author's code and figures.** I relied on the claims file for what it says about MTH3.m and values read from the figures.

## End of run

17 turns, 2 minutes, $1.09 at API prices, result: success.
