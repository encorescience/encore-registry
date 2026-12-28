# ihlefeld-2019 · verifier-1 · run 52258287502

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -50; wc -c $(find . -type f -name "*.md" -o -type f -name "*.py" -o -type f -name "*.y*ml" -o -name "*.ipynb"); cat claims* 2>/dev/null
```

```
Exit code 1
./ihlefeld-2019.yaml
./paper/10.7554-elife.47027.txt
./reproduce_ihlefeld_2019.ipynb
./laterality.py
 28719 ./ihlefeld-2019.yaml
     0 ./.yarnrc.yml
448692 ./reproduce_ihlefeld_2019.ipynb
     0 ./pnpm-lock.yaml
 17749 ./laterality.py
495160 total
```

**Agent calls Bash**

```bash
cat ihlefeld-2019.yaml
```

```
# Claims for Ihlefeld, Alamatsaz & Shapley (2019), "Population rate-coding predicts correctly
# that human sound localization depends on sound intensity", eLife 8, e47027, on Dryad t8c381f.
#
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
# Actions"), 2026-12-21, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the version of record, from Europe PMC (PMC6802950, open access JATS), as
# paper/10.7554-elife.47027.txt: the main text, the figure legends, Tables 1 and 2, and the
# Materials and methods. The paper has no supplement. No PDF was supplied. Equation 1 (the NLME
# model) is missing from the flattened text; it was read from the same JATS XML (Europe PMC
# fullTextXML, disp-formula equ1). It reads
#   response ~ (αy2 × PTA + αy1 × intensity + βy0,listener) /
#              (1 + exp(-[αx2 × intensity + αx1 × (ITD - αx0 - βx0,listener)])) - 0.5
#
# Code: the paper links no repository. Its Data availability says the Matlab model code and the
# R statistical model are deposited with the raw data in Dryad (doi:10.5061/dryad.t8c381f), the
# dataset under test. That deposit was not opened (readers do not open the dataset), so no code
# was read. Where a criterion below names a detail as open, the author follows the deposited R
# or Matlab code when it settles the detail, and says so; when the code and the Methods
# disagree, the Methods are the main reading and the code's choice a variant.
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cat laterality.py
```

```
"""Loading and models for Ihlefeld, Alamatsaz & Shapley (2019), Dryad t8c381f, version 41502.

Where the parameters come from
- NLME: Equation 1 of the paper and the deposited `lateralization-analysis.R`. The fit follows the
  algorithm of R's nlme (Lindstrom and Bates 1990; maximum likelihood, the package default, which the R
  script uses): penalized nonlinear least squares alternating with a linear mixed effects step, a
  general covariance of the two random effects, standard errors scaled by N / (N - p), and
  N - listeners - (p - 1) degrees of freedom.
- PTA: "averaged across ears, and across 500 and 1000 Hz" (Quantification and statistical analysis).
- Matched pointer ITD: "averaging the pointer ITDs of the final two reversals" (Training).
- Labelled-line model: the deposited `estimate_owlNL_responses_pena.m`; its published input values are
  read from that file. The readings of the correlation target are named in `owl_repetition`.
- Rate model: the deposited `estimate_monkeyIC_responses_zwiers.m` ("code") and the Methods, Models,
  paragraphs 5 and 6 ("methods"); see `rate_model`.
"""
import io
import re
import warnings
import zipfile
from pathlib import Path
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_ihlefeld_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--- out:',''.join(t), [k for k in o.get('data',{})])
E
wc -c $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
96195 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Ihlefeld, Alamatsaz & Shapley (2019) from Dryad t8c381f

**Paper.** Ihlefeld A, Alamatsaz N, Shapley RM (2019). Population rate-coding predicts correctly that
human sound localization depends on sound intensity. *eLife* 8, e47027.
[doi:10.7554/eLife.47027](https://doi.org/10.7554/elife.47027). The claims file was written from the
version of record (Europe PMC, PMC6802950).

**Dataset.** [DRYAD:t8c381f](https://doi.org/10.5061/dryad.t8c381f), version id 41502. The paper cites
the DOI without a version; 41502 is the only version the archive lists. It has one file,
`ihlefeld_alldata.zip` (945234 bytes, MD5 `0e5a27150780e5138d20f7cbf0fc2269`, the only digest the file
list gives), read in place from the staged copy. It holds two zips: the Matlab models of Figure 1 with
their inputs, and the human data with the R script.

**Fitting.** The paper used R's `nlme`. The environment here is Python, so `laterality.py` holds an
implementation of the same algorithm. While preparing, it was compared with R (nlme 3.1.170), which is
not run here; the notebook compares it with the paper's printed tables.

[... 435 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
"nunique"), Reversals=("Reversals", "unique"), found=("reversals in tracks", lambda s: sorted({x for v in s for x in v}))).to_string())
print("\nThe final session's 25 dB SL run whose label is not train5:")
print(m[(m.Params == "itd-noise-train3") & m.SID.eq("TCV")].iloc[:, :6].to_string(index=False))
print("\nLargest difference (us) of Matched_IXD from the mean of the last two reversals and the end point:", round(m.iloc[:, 6].max(), 4),
      "; from the mean of the last two reversals:", round(m.iloc[:, 7].max(), 1))
sens = lat.mats(human_zip, "SENS")
print("\nnRev in the sensation threshold files:", pd.Series([int(d.nRev) for d in sens.values()]).value_counts().to_dict())
--- out:                   files  listeners Reversals   found
Params                                              
itd-noise-train1     10         10       [2]     [5]
itd-noise-train2     10         10       [2]  [1, 5]
itd-noise-train3     11         10       [2]     [5]
itd-noise-train4     10         10       [2]     [5]
itd-noise-train5      9          9       [6]     [9]
itd-noise-train6     10         10       [6]     [9]

The final session's 25 dB SL run whose label is not train5:
SID                    file           Params  target dB SL  Reversals reversals in tracks
TCV MATCH-TCV-170210-140911 itd-noise-train3            25          2                 [5]
TCV MATCH-TCV-170215-180417 itd-noise-train3            25          2                 [5]
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; grep -n -i -E "NLME|mixed|sensation level|percent correct|arcsin|normaliz|z-scor|exclu|RMS|bootstrap|dryad" paper/*.txt | cut -c1-900
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "##### \[40\]" $TMPDIR/nb.txt; awk '/##### \[40\]/{p=1} p' $TMPDIR/nb.txt | head -c 29000
```

```
895:##### [40] markdown
##### [40] markdown
## exp2-itd-slope

ITD affects perceived laterality (αx1 = 2.57, t = 46.26).

> All NLME coefficients are significant (p<0.001 for α x 1 ; α x 2 ; α y 1 and α y 2 ).

Table 2.

##### [41] code
show(2, ["ax1"])
judge(2, "ax1", 2.57, 0.06, 46.26, 4.63)
--- out:    kind                         model             ax1 t ax1 p ax1    df
reading  outside, trials, dB SL, O3 a 2.5670 (0.0555) 46.22     0 10986
reading  outside, trials, dB SL, O3 b 2.5655 (0.0555) 46.21     0 10985
reading outside, trials, dB SPL, O3 a 2.5651 (0.0554) 46.27     0 10986
reading outside, trials, dB SPL, O3 b 2.5636 (0.0554) 46.26     0 10985
reading  outside, values, dB SL, O3 a 2.6921 (0.0582) 46.22     0 10986
reading  outside, values, dB SL, O3 b 2.6906 (0.0582) 46.21     0 10985
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/##### \[40\]/{p=1} p' $TMPDIR/nb.txt | tail -c +29001
```

```
) SD of RMS"]
verdicts = pd.DataFrame([r for v in ("methods", "code") for k in range(5) for r in rate_judge(v, k)], columns=cols)
print(verdicts.to_string(index=False))
for v in ("methods", "code"):
    levels, mean, sem, rms, ribbon, boot, slope = rate_summary(v, 0)
    j = [i for i, l in enumerate(levels) if l % 10 == 0]
    print(f"\n{v}, claim's seed"); print(pd.DataFrame({"level": levels[j], "slope (deg/us)": slope[j], "RMS diff (deg)": rms[j], "SEM": ribbon[j]}).round(3).to_string(index=False))
levels, mean, sem, rms, ribbon, boot, slope = rate_summary("methods", 0)
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.8))
for l, col in zip((10, 30, 50, 70), plt.cm.Blues(np.linspace(0.35, 1, 4))):
    i = int(np.flatnonzero(levels == l)[0])
    axes[0].fill_between(lat.RATE_ITD, mean[i] - sem[i], mean[i] + sem[i], color=col, alpha=0.3, lw=0)
    axes[0].plot(lat.RATE_ITD, mean[i], color=col, lw=2, label=f"{l} dB SPL")
axes[0].set(xlabel="Source ITD (us)", ylabel="Predicted angle (deg)", title="Rate model (Methods), mean +/-1 SEM"); axes[0].legend(frameon=False)
axes[1].plot(levels, rms, color=plt.cm.Blues(0.8), lw=2)
axes[1].set(xlabel="Level (dB SPL)", ylabel="RMS difference from 80 dB (deg)", title="RMS difference")
plt.tight_layout(); plt.show()
print("Plotted: angle", (mean - sem).min().round(1), "to", (mean + sem).max().round(1), "deg over all levels; RMS", rms.min().round(2), "to", rms.max().round(2))
--- out: Units: 81 ; intensity weights -1.54 to 5.93 ; azimuth weights -1.52 to 0.4
 []
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '15,35p;49p;135p;253,290p' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://datadryad.org/api/v2/versions/41502/files"; echo; curl -sS -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.t8c381f" | head -c 5000; which Rscript; python3 -c "import statsmodels,scipy,numpy,pandas;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, laterality as lat
itd0=np.arange(-375,376,75.); lev0=np.arange(5,26,5.)
PTA=np.array([5,3.75,3.75,18.75,6.25,1.25,8.75,8.75,15,3.75])
I,L,B=[a.ravel() for a in np.meshgrid(itd0,lev0,np.arange(20),indexing='ij')]
def sim(seed,ay2=0,inter=0,corr=.4):
    r=np.random.default_rng(seed); y=[];g=[];i=[];l=[];p=[]
    zi=lat.scaled(np.tile(I,10),"trials")[:1100]; zl=lat.scaled(np.tile(L,10),"trials")[:1100]
    for s in range(10):
        u,v=r.multivariate_normal([0,0],[[.2**2,corr*.2*.11],[corr*.2*.11,.11**2]])
        m=1.28+u+.045*zl+ay2*PTA[s]+inter*PTA[s]*zl
        y.append(m*(1/(1+np.exp(-(2.5*(zi-.1-v)+.05*zl)))-.5)+r.normal(0,.23,1100))
        g+= [s]*1100; i.append(zi); l.append(zl); p+=[PTA[s]]*1100
    return np.concatenate(y),np.concatenate(i),np.concatenate(l),np.array(p),np.array(g)
print("recovery, O3b (true ay0 1.28 ax0 .1 ax1 2.5 ax2 .05 ay1 .045 ay2 0)")
R=[lat.nlme(*sim(s),fixed_y0=True)['table'] for s in range(30)]
print(pd.DataFrame({'mean':sum(t.value for t in R)/30,'sd':pd.concat([t.value for t in R],axis=1).std(axis=1),'meanSE':sum(t.se for t in R)/30}).round(4))
print("multi-start, Eq1 O3a")
for s in range(6):
    d=sim(s)
    for cen in (0,1):
        dd=list(d); 
        if cen: dd[3]=dd[3]-PTA.mean()
        out=[]
        for x0 in (-1,-.6,0,.6,1):
            try:
                f=lat.nlme(*dd,start_x0=x0); out.append((x0,round(f['table'].value.ax0,3),round(f['table'].t.ax0,1),round(f['loglik'],2),round(f['corr'],3),f['converged']))
            except Exception as e: out.append((x0,repr(e)[:40]))
        print(s,'centred' if cen else 'raw',out)
# rate model with synthetic weights
rng=np.random.default_rng(0); W=np.array([rng.normal(1.5,1.2,81),rng.normal(-.3,.3,81)])
print("rate model synthetic: RMS vs 80")
for v in("methods","code"):
    lv,c,sem,res=lat.rate_model(W,1,v); i=list(lv).index(80)
    rm=np.sqrt(((c-c[i])**2).mean(1)); bs=np.array([np.sqrt(((q-q[i])**2).mean(1)) for q in res]).std(0)
    k=[list(lv).index(q) for q in (10,20,40,60,70,79)]; print(v,rm[k].round(2),'2SD',(2*bs[k]).round(2),'2SEM',(2*np.sqrt((sem**2).mean(1))[k]).round(2))
# track
class D: pass
d=D(); d.track_pointer_ixd=np.array([np.array([0,100,200,150,100,125,150,125,100.]),np.array([0,-100,-50,-75,-50.])],dtype=object); print(lat.track_estimates(d))
E
python3 $TMPDIR/t.py; ls laterality.py; rm -rf __pycache__
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, pandas as pd, laterality as lat
ModuleNotFoundError: No module named 'numpy'
laterality.py
```

**Agent calls Bash**

```bash
cd  ls /usr/bin/python3* ; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas 2>&1 | tail -3; PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
laterality.py:157: RuntimeWarning: overflow encountered in exp
  s = 1 / (1 + np.exp(-(c["ax1"] * x + c["ax2"] * lev)))
recovery, O3b (true ay0 1.28 ax0 .1 ax1 2.5 ax2 .05 ay1 .045 ay2 0)
       mean      sd  meanSE
ay0  1.3065  0.1265  0.0872
ax0  0.1018  0.0322  0.0316
ax1  2.4931  0.0552  0.0529
ax2  0.0496  0.0123  0.0124
ay1  0.0458  0.0046  0.0059
ay2 -0.0039  0.0128  0.0089
multi-start, Eq1 O3a
0 raw [(-1, np.float64(0.131), np.float64(3.9), np.float64(518.86), np.float64(0.22), True), (-0.6, np.float64(0.131), np.float64(3.9), np.float64(518.86), np.float64(0.22), True), (0, np.float64(0.131), np.float64(3.9), np.float64(518.86), np.float64(0.22), True), (0.6, np.float64(0.131), np.float64(3.9), np.float64(518.86), np.float64(0.22), True), (1, np.float64(0.131), np.float64(3.9), np.float64(518.86), np.float64(0.22), True)]
0 centred [(-1, np.float64(0.084), np.float64(2.5), np.float64(513.35), np.float64(0.503), True), (-0.6, np.float64(0.084), np.float64(2.5), np.float64(513.35), np.float64(0.503), True), (0, np.float64(0.083), np.float64(2.5), np.float64(513.35), np.float64(0.504), True), (0.6, np.float64(0.084), np.float64(2.5), np.float64(513.35), np.float64(0.503), True), (1, np.float64(0.084), np.float64(2.5), np.float64(513.35), np.float64(0.504), True)]
[... 14 more lines not kept]
```

**Agent**

## A. Outcomes

The claims file has 18 claims: 17 tested and 1 blocked. My outcomes are 12 reproduced, 1 partially reproduced, 4 not reproduced and 1 blocked. No attempt record was supplied to compare against.

"Main reading" means the -0.5 inside the product, SD over trials, dB SL, and no fixed asymptote.

| Claim | Outcome | Reason |
|---|---|---|
| fig1c-labelled-line-invariant | reproduced (weak test) | Reading (a) holds at the claims file's reference of 70 dB: rho -0.77, p = 0.103 over 10 to 70 dB with the code's token rule (cell 50). SEM at 10 dB exceeds the reference (15.9 vs 5.0 us). See B3. |
| fig1d-rate-medial-bias | partially_reproduced | (1) and (2) hold for every seed over all simulated levels (cell 54). (3) fails in all 30 rows with the bootstrap SE of the RMS difference (about 2 deg against 2 SE of about 1.1). It passes only with the SEM of the curve. See B2. |
| training-criterion | blocked (data_missing) | All 10 deposited listeners have r >= 0.9 under every reading (cell 18). There are no matching files for the two failed listeners. |
| design-trial-count | reproduced | 10 listeners, 1100 trials each, 20 per cell, in both experiments. df is 10986 under O3 a and 10985 under O3 b (cell 16). |
| fig2c-exp1-medial-bias | reproduced | Score rises with ITD at every level. Folded score rises from 0.446 to 0.503, Spearman 1, for raw means and fits and for both ITD sets (cell 21). |
| exp1-nlme-variance | reproduced | 80.58% over trials against 80.6% (cell 25). |
| exp1-itd-slope | reproduced | 2.446, t 46.08 (cell 27). |
| exp1-intensity-laterality | reproduced | 0.0458, t 7.58, p = 3.7e-14 (cell 29). |
| exp1-audibility | not_reproduced | Equation 1 gives 0.116, t 4.60; 0 of 16 readings pass (cell 31). With a fixed asymptote or centred PTA the effect is not significant (p = 0.63 and 0.85). Only the PTA x intensity model gives the printed values. |
| exp1-no-intensity-slope | reproduced | 0.018, t 1.46, p = 0.14; p >= 0.05 in 16 of 16 readings (cell 33). |
| exp1-no-response-bias | not_reproduced (split) | p <= 0.0043 in all 16 readings, main 0.102, t 2.86 (cell 35). Centred or z-scored PTA, which O1 names as variants, gives p = 0.44. PTA x intensity gives p = 0.11. |
| fig2d-exp2-medial-bias | reproduced | Folded score rises from 0.460 to 0.515, Spearman 1, under all readings. The lowest ITD Spearman is 0.991 (cell 23). |
| exp2-nlme-variance | reproduced | 80.37% against 80.4% (cell 37). |
| exp2-response-bias | not_reproduced | Equation 1 gives +0.084, the opposite sign; 0 of 16 readings pass (cell 39). Centred PTA gives -0.667, t -21.8, outside both tolerances. PTA x intensity gives -0.594, t -19.28, but see B1. |
| exp2-itd-slope | reproduced | 2.567, t 46.22 (cell 41). |
| exp2-intensity-slope | reproduced (form-dependent) | 0.065, t 5.00, p = 5.9e-07 (cell 43). With Equation 1 to the letter, p = 0.31 to 0.33. |
| exp2-intensity-laterality | reproduced | 0.0433, t 7.09 (cell 45). |
| exp2-audibility | not_reproduced | Equation 1 gives 0.117, t 4.65; 0 of 16 readings pass (cell 47). It is not significant with centred PTA (p = 0.56). PTA x intensity gives 0.0056, t 3.30. |

For the four not-reproduced claims, the printed numbers do come out of the deposited data. They come from a model the paper does not describe, so any conclusion should state both facts.

## B. Problems

1. **[affects a conclusion]** Cells 8, 12–14, 35, 39: αx0 is not a stable measure of bias in models without a fixed asymptote.
   - βy0 is assumed to have zero mean but averages about 1.3. When its correlation with βx0 nears 1, αx0 shifts and the mean of βx0 compensates.
   - Cell 14 shows this for experiment 2: correlation 0.991, mean βx0 +0.685, and αx0 plus that mean is +0.091. Listeners cross zero at +22 us on average.
   - I simulated data with a true αx0 of +0.1. The centred-PTA fit gave values down to -0.66 with t = -21, in 5 of 6 simulated sets.
   - The printed -0.60 is therefore best read as a model artefact, not a leftward bias of 142 us. The positive midpoint does itself mean slightly leftward responses at 0 us (mean -0.085).

2. **[affects a conclusion]** Cells 53–54, `rate_summary`: part (3) of fig1d depends on which standard error is used.
   - The notebook's primary choice is the SEM of the curve over units. That includes between-unit spread common to both levels, so it is lenient for a difference between levels.
   - The criterion's "two bootstrap standard errors" of the RMS difference fits the notebook's "variant" better, and that fails everywhere.
   - The failure does not show real level dependence. In the Methods version every unit is saturated by 40 dB, so the remaining 1.5 to 3 deg is the random spontaneous rate. A noise-only expected RMS, as in cell 50, is missing.

3. **[affects a conclusion]** Cells 50–51, `owl_summary`: the "no trend" test for fig1c has little power.
   - With the code's levels only four points remain, so the smallest possible two-sided p is 0.083. Reading (a) cannot fail there, including in the five-seed table.
   - With six points, one matching rule does fail (rho -0.94, p = 0.017).
   - The RMS difference roughly doubles from high levels to 10 dB. The better evidence for equal means is that it tracks the RMS expected from sampling (19.1 against 17.3) and that slopes stay at 1.01 to 1.03.
   - Reading (b) also depends on the choice of standard error.

4. **[affects a conclusion]** Cells 7–11: placing the -0.5 inside the product is the author's assumption, not the printed equation.
   - It is stated and reasonable. The deposited script uses it, the printed form cannot go below -0.5 while 28 to 30% of responses do, and its log-likelihood is about 400 to 440 lower.
   - Under the printed form, every coefficient claim with a tolerance on its value fails.

5. **[affects a conclusion]** Cells 8, 35, 39: PTA scaling is part of O1, but centred and z-scored PTA are run only with the main reading.
   - They are left out of the "x of 16" counts. The "0 of 16" line in cell 35 therefore hides the split for exp1-no-response-bias.

6. **[does not affect a conclusion]** Cells 12–13: the PTA x intensity model is assembled by the author from commented-out code plus an added fixed αx0.
   - The match is very strong evidence of the tables' origin, but "matched to rounding" is slightly overstated. αy1 in experiment 2 has t = 7.092 against a printed 7.10.
   - The notebook does not print the script's model lines, so the reader cannot see what was added.

7. **[does not affect a conclusion]** Cell 0: the comparison with R's nlme is asserted without output. The near-exact match to the tables is good indirect support.
   - On synthetic data, `nlme` recovered the slope and intensity parameters with sensible standard errors. Five starting values of αx0 gave the same optimum each time.

8. **[does not affect a conclusion]** Cell 54: for the 10 dB grid, part (2) of fig1d fails for some seeds (3 of 5 with the Methods version, 1 of 5 with the code version). The very small p values over 1 dB steps come from many non-independent levels.

9. **[does not affect a conclusion]** Cell 18: one sensation file named TCW has the ID "TCY" inside. The notebook prints this without explaining it. It could be a mislabel or an eleventh listener, but it holds no matching data either way.

I found no place where the claims file misreads the supplied text. No leakage or unit errors were found, and the trial data were checked against the raw runs (200 of 200 blocks in each experiment). The Dryad API confirms a single file with the size and MD5 the notebook states, so no other deposited file could hold the failed listeners.

## C. What I could not check

- **Equation 1 as printed.** It is missing from the supplied text, so I relied on the claims file's transcription.
- **The deposited R and Matlab code.** Only a few lines are shown. Printing the full R script and the decoder and token-selection parts of the Matlab files would allow a check of the script's form, the PTA normalization and the model ports.
- **Contents of the inner zips.** The API lists only the outer file. A full file listing would confirm that no matching file from an excluded listener exists; cell 18 shows only counts and IDs.
- **Agreement with R.** An R nlme table for the main and PTA x intensity models would settle it.
- **Whether the real-data fits are global optima.** I tested this only on synthetic data. Log-likelihoods from several `start_x0` values would settle it, as would random-effect correlations for every reading.
- **The noise floor of the rate model.** The RMS difference with the spontaneous rate removed, or between two noise draws at the same level, would settle part (3) of fig1d.
- **Protocol and archive pages.** `docs/protocol.md` and `docs/archives/` were not among the supplied files, so I followed the task text.

## End of run

13 turns, 2 minutes, $1.09 at API prices, result: success.
