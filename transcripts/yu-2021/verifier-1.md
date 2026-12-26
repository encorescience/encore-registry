# yu-2021 · verifier-1 · run 51905307831

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c $(find . -name "*.y*ml" -o -name "*.py" -o -name "*.ipynb" -o -name "*.md" -type f)
```

```
./paper/10.1038-s41467-021-22743-7.txt
./reproduce_yu_2021.ipynb
./tfus.py
./yu-2021.yaml
     0 ./.yarnrc.yml
206790 ./reproduce_yu_2021.ipynb
  9397 ./tfus.py
 58850 ./yu-2021.yaml
     0 ./pnpm-lock.yaml
275037 total
```

**Agent calls Bash**

```bash
cat yu-2021.yaml
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f38fbc73-984b-458b-b8f3-45496569d2e7/tool-results/b7xgbwceu.txt

Preview (first 2KB):
# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
# no figure was seen, and values shown only in panels are not recorded.
# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
# Code: the paper's Code availability places its code for the normalized spike rate in the same
# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
# data, which a reader may not open, so the code was NOT read. Other code is on request only.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat tfus.py; python3 - <<'E'
import json
n=json.load(open('reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells']):
    print(f'\n=== [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT\n'+''.join(o['text']))
        elif 'data' in o:
            print('--- DATA',list(o['data'])); print(''.join(o['data'].get('text/plain','')))
        else: print('---',o.get('ename'),o.get('evalue'))
E
```

```
<persisted-output>
Output too large (74.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f38fbc73-984b-458b-b8f3-45496569d2e7/tool-results/bihqn5ymt.txt

Preview (first 2KB):
"""Loading and measures for the sorted spikes of FIGSHARE:14150336, version 2.

Yu, Niu, Krook-Magnuson & He (2021), Nature Communications 12, 2519,
doi:10.1038/s41467-021-22743-7.

The deposit is one zip file. It holds one MATLAB file per condition (tFUS, SSHK_100, SSHK_43), animal
(1 to 10) and pulse repetition frequency (PRF), each a list of sorted units with the initial phase
(IP) and afterhyperpolarization (AHP) durations in seconds, a class label (RSU or FSU), and the spike
times of every trial from -67 to 67 ms around ultrasound onset. The zip is read into memory.

Where the parameters come from:

- WINDOW, 67 ms before and after onset, and the normalized rate, the mean rate after onset divided by
  the mean rate before it, each over all trials: Determine_Normalized_Spike_Rate.m in the deposit, which
  the paper's Code availability names, and steps 1 to 3 of its closing comment. The claims file (M2)
  makes that code the main reading.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; cat paper/*.txt | head -c 100000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 29500 yu-2021.yaml
```

```
# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
# no figure was seen, and values shown only in panels are not recorded.
# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
# Code: the paper's Code availability places its code for the normalized spike rate in the same
# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
# data, which a reader may not open, so the code was NOT read. Other code is on request only.
# The quote checker does not find p = 9.3e-05 (Figure 6b, PRF 1500 against 3000 Hz), as the paper
# prints it "9.30 x 10-5"; confirmed by reading.
# The title and description of the record on Figshare (version 2) were read. They describe
# sorted units of 10 rats under isoflurane, five PRFs, in three conditions, tFUS at S1, SSHK 100%
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 yu-2021.yaml
```

```
M2), one value per unit and PRF (M5), Kruskal-Wallis over the five PRFs
    (M6). Reproduced when p < 0.05. The chi-squared is reported beside the printed one for each reading of
    M2 to M4.
- id: fig5a-rsu-posthoc
  statement: Under isoflurane regular-spiking units respond more at every higher PRF than at 30 Hz, and more at 4500
    Hz than at 300 and 1500 Hz.
  source: Figure 5a legend; direction from Discussion, The selectivity between functional neuronal populations by
    tuning PRF, paragraph 2
  quote: post hoc one-tail two-sample Wilcoxon tests with Bonferroni correction for multiple comparisons (PRF 30 Hz
    vs. PRF 300 Hz ... The RSUs (presumably excitatory neurons) exhibited higher spike rates when stimulated
    with high PRF, thus high duty cycle
  statistics:
  - about: RSU normalized rate, PRF 30 Hz against 300 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.000842
    corrected: Bonferroni
  - about: RSU normalized rate, PRF 30 Hz against 1500 Hz
    test: one-tail two-sample Wilcoxon
    p: 0.00176
    corrected: Bonferroni
[... 453 more lines not kept]
```

**Agent calls Bash**

```bash
cat tfus.py
```

```
"""Loading and measures for the sorted spikes of FIGSHARE:14150336, version 2.

Yu, Niu, Krook-Magnuson & He (2021), Nature Communications 12, 2519,
doi:10.1038/s41467-021-22743-7.

The deposit is one zip file. It holds one MATLAB file per condition (tFUS, SSHK_100, SSHK_43), animal
(1 to 10) and pulse repetition frequency (PRF), each a list of sorted units with the initial phase
(IP) and afterhyperpolarization (AHP) durations in seconds, a class label (RSU or FSU), and the spike
times of every trial from -67 to 67 ms around ultrasound onset. The zip is read into memory.

Where the parameters come from:

- WINDOW, 67 ms before and after onset, and the normalized rate, the mean rate after onset divided by
  the mean rate before it, each over all trials: Determine_Normalized_Spike_Rate.m in the deposit, which
  the paper's Code availability names, and steps 1 to 3 of its closing comment. The claims file (M2)
  makes that code the main reading.
- `code_as_written` repeats what that script computes. It fills np_rate and SD_rate trial by trial and
  never clears them, so a unit with fewer trials than an earlier one keeps the earlier unit's last
  trials in its averages. Files are taken in name order, the order of the deposited tFUS.csv.
- The other windows and formulas (50 ms, ratio per trial) are the readings M2 of the claims file names.
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
n=json.load(open('reproduce_yu_2021.ipynb'))
for i,c in enumerate(n['cells']):
    print(f'\n=== [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- OUT\n'+''.join(o['text']))
        elif 'data' in o:
            print('--- DATA',list(o['data'])); print(''.join(o['data'].get('text/plain','')))
        else: print('---',o.get('ename'),o.get('evalue'))
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1177  8848 66601 /tmp/claude-1001/nb.txt

=== [0] markdown
# Reproducing Yu et al. (2021) from FIGSHARE:14150336

Paper: Yu K, Niu X, Krook-Magnuson E, He B (2021). Intrinsic functional neuron-type selectivity of
transcranial focused ultrasound neuromodulation. Nature Communications 12, 2519.
[doi:10.1038/s41467-021-22743-7](https://doi.org/10.1038/s41467-021-22743-7). The claims file was
written from the version of record (main text and Methods). The supplement was not supplied.

Dataset: [FIGSHARE:14150336](https://doi.org/10.6084/m9.figshare.14150336.v2), version 2, the newest.
The paper cites the record without a version. Versions 1 and 2 hold the same single file (id 26670974,
MD5 9273355423001a311e2d605ac5e9899d), so the choice does not change any result.

The deposit holds the sorted spikes of ten rats under isoflurane, for ultrasound at S1 (tFUS) and at the
electrode shank at 100% and 43% (SSHK_100, SSHK_43), at five pulse repetition frequencies (PRF). That is the
experiment of Figure 5. It also holds the paper's script for the normalized spike rate and the script's
output for tFUS. RSU is a regular-spiking unit and FSU a fast-spiking unit.

| Claim | Status |
[... 476 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
)) for k in (0, 1000, 2000, 3000, 4000)]


def class_table(cond):
    g = units[units.cond == cond]
    for c, name in CLASSES.items():
        n = (g[c] == "RSU").sum()
        print(f"  {cond:8s} {name:24s} RSU {n:3d} FSU {len(g) - n:3d}; same class as the label {(g[c] == g.type).mean():.3f}"
              + ("" if c == "type" else f"; RSU over five seeds {seed_counts(cond, c == 'scaled')}"))


kept = units.groupby("cond")[["kept_67", "kept_50"]].median().round(3)
print("Ratio per trial: median fraction of a unit's trials with a spike before onset, the only ones it can use")
print(kept.to_string())
--- OUT
Ratio per trial: median fraction of a unit's trials with a spike before onset, the only ones it can use
          kept_67  kept_50
cond                      
SSHK_100    0.984    0.956
SSHK_43     0.974    0.948
[... 516 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

```
iloc[:, :9].to_string(index=False))
print()
print(psth[["condition", "class", "first bin / before", "67 ms", "67 ms rises", "67 ms / before"]].to_string(index=False))
print("\nRSUs, first bin / before, median over units by animal:")
q = units[units.type == "RSU"].copy()
q["first"] = [tfus.bin_counts(ts, 0, tfus.BIN).mean() / tfus.BIN / b for ts, b in zip(q.trials, q.rate_pre)]
print(q.pivot_table(index="cond", columns="animal", values="first", aggfunc="median").round(2).to_string())
--- OUT
condition class                    (a) unit  (a) first bin  (a) before  (a) rises (b) first bin  (b) before  (b) rises
     tFUS   RSU     tFUS_Animal6_PRF4500 #8   19.7 +/- 3.1        14.8       True  60.7 +/- 6.4        64.2      False
     tFUS   FSU       tFUS_Animal9_PRF30 #5   93.4 +/- 5.3        58.0       True  87.1 +/- 5.4        86.4      False
 SSHK_100   RSU SSHK100_Animal10_PRF1500 #9   56.6 +/- 6.0        29.8       True 108.4 +/- 9.4        88.1       True
 SSHK_100   FSU SSHK100_Animal9_PRF4500 #20   78.5 +/- 5.4        43.5       True  97.1 +/- 7.6        84.1       True
  SSHK_43   RSU   SSHK43_Animal9_PRF300 #35  172.5 +/- 6.9       116.3       True  93.6 +/- 8.0        96.3      False
  SSHK_43   FSU   SSHK43_Animal5_PRF4500 #9 239.3 +/- 10.1       139.0       True  92.7 +/- 7.2        88.3      False

condition class first bin / before         67 ms  67 ms rises  67 ms / before
     tFUS   RSU    0.924 +/- 0.021  86.9 +/- 7.6         True 1.494 +/- 0.046
     tFUS   FSU    1.002 +/- 0.018  90.6 +/- 5.5        False 1.041 +/- 0.018
 SSHK_100   RSU    1.246 +/- 0.044 101.9 +/- 8.6         True 1.172 +/- 0.035
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "acoustic radiation force|ISPTA|temperature rise|thermal|mechanical index|Kruskal|PSTH|confidence interval|bin |normaliz|baseline|conducted in R|Code avail|figshare|cluster|k-means|0\.244|244 Hz|SSHK|1\.606|3\.45|offline sorter" paper/*.txt | cut -c1-3500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://api.figshare.com/v2/articles/14150336/versions/2 | python3 -m json.tool | head -150; curl -s https://api.figshare.com/v2/articles/14150336/versions; ls docs 2>&1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd
import tfus
from scipy import stats
rng=np.random.default_rng(0)
# interaction vs statsmodels
n=300
t=rng.choice(['RSU','FSU'],n); p=rng.choice(tfus.PRFS,n); v=rng.normal(size=n)+(t=='RSU')*(p>1000)*.5
print(tfus.interaction(v,t,p))
try:
    import statsmodels.formula.api as smf, statsmodels.api as sm
    print(sm.stats.anova_lm(smf.ols('v~C(t)*C(p)',data=pd.DataFrame(dict(v=v,t=t,p=p))).fit(),typ=1))
except Exception as e: print(e)
a=rng.normal(0,1,30);b=rng.normal(.8,1,35)
print(tfus.wilcoxon_two_sample(a,b), stats.ranksums(b,a,alternative='greater'))
df=pd.DataFrame(dict(ip=np.r_[rng.normal(.3e-3,3e-5,50),rng.normal(.9e-3,3e-5,40)],ahp=np.r_[rng.normal(.6e-3,3e-5,50),rng.normal(1.8e-3,3e-5,40)]))
for s in (0,1): print(pd.Series(tfus.kmeans_types(df,s,1)).value_counts().to_dict())
# code_as_written: unit with 3 trials after unit with 5
u=pd.DataFrame(dict(n_trials=[5,3],pre=[np.ones(5),np.full(3,2.)],post=[np.full(5,2.),np.full(3,2.)]))
print(tfus.code_as_written(u),'expect 2, 10/8')
print(tfus.mean_ci(rng.normal(size=100)), tfus.kruskal_prf(v,p))
# family-wise: printed p's
print([ (c,stats.chi2.sf(c,4)) for c in (42.02,6.16,1.99,8.39)])
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, pandas as pd
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy pandas scipy scikit-learn fsspec statsmodels 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py
```

**Agent calls Bash**

```bash
grep -n -E "Eq\. ?[456]|3 Np|0\.03 Np|<100 kPa|105\.48|Mechanical|heat capacity|Table [123] |Wilcoxon|95%|Offline Sorter|28%|peer" paper/*.txt | cut -c1-6000 | head -c 28000
```

**Agent calls Bash**

```bash
P=paper/10.1038-s41467-021-22743-7.txt; grep -n "ISPTA\|I SPTA\|absorption\|radiation" $P | cut -c1-2500 | tail -n +1 | head -c 25000; echo; echo ====; grep -n -A14 "Data avail\|Code avail" $P | cut -c1-900
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
(np.float64(2.245026188758217), np.float64(0.0643209688201166))
              df      sum_sq   mean_sq         F    PR(>F)
C(t)         1.0    1.899107  1.899107  2.048298  0.153453
C(p)         4.0    5.692971  1.423243  1.535050  0.192022
C(t):C(p)    4.0    8.326026  2.081506  2.245026  0.064321
Residual   290.0  268.877427  0.927164       NaN       NaN
0.0002527137089159478 RanksumsResult(statistic=np.float64(3.408189779891603), pvalue=np.float64(0.00032697697893941774))
{'FSU': 50, 'RSU': 40}
{'FSU': 50, 'RSU': 40}
[2.   1.25] expect 2, 10/8
(np.float64(-0.05962330982816536), np.float64(0.16540618937397003)) KruskalResult(statistic=np.float64(5.387074580464855), pvalue=np.float64(0.24983547541066356))
[(42.02, np.float64(1.652315503299486e-08)), (6.16, np.float64(0.18751376712810036)), (1.99, np.float64(0.7375982718653977)), (8.39, np.float64(0.07829250709055287))]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=paper/10.1038-s41467-021-22743-7.txt; grep -o -i -E ".{120}(1028|2200 ?kg|2,200|1\.606|specific heat|trail-specific).{200}" $P | head; echo ---; grep -o -i -E ".{200}(43%|28%).{250}" $P | tail -4; echo ---; grep -o -E ".{150}(100 kPa|Statistical analys|conducted in R| R \(|k -means|Offline Sorter).{200}" $P | head -12; python3 -c "
import math;print(20*math.log10(79/148))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, tfus
rng=np.random.default_rng(1); W=.067
def mk(n): return [np.sort(rng.uniform(-W,W,rng.poisson(8))) for _ in range(n)]
a=mk(100)
b=[np.r_[t[t<0],t[t>0]*1.125] for t in a]; b=[t[t<=W] for t in b]
u=pd.DataFrame({'animal':[1,1,1],'trials':[a,b,mk(100)]})
print(tfus.shared_spikes(u)); print(tfus.shared_spikes(u,1))
s,r,m=tfus.compare_trains(u.loc[0],u.loc[1]); print(s,r.min(),r.max(),m)
print(tfus.bin_counts([np.array([-.01,.01,.049,.051])],0,.05))
# exact versus asymptotic, sizes as in 30 vs 3000 Hz
from scipy import stats
x,y=rng.normal(0,1,40),rng.normal(1.1,1,22)
print([stats.mannwhitneyu(y,x,alternative='greater',method=k).pvalue for k in('exact','asymptotic')])
E
$TMPDIR/v/bin/python $TMPDIR/s.py
```

```
a  b    shared
0  0  1  0.528646
1  0  2  0.000000
2  1  2  0.000000
   a  b  shared
0  0  1     0.0
1  0  2     0.0
2  1  2     0.0
True 1.1249999999999998 1.1250000000000002 0
[2]
[np.float64(7.423922362866469e-05), np.float64(0.00012094087566962628)]
```

**Agent calls Bash**

```bash
P=paper/10.1038-s41467-021-22743-7.txt; sed -n 341p $P | tail -c 900; grep -n -o -E ".{80}(1028|2200|1,028|2,200).{80}" $P; grep -n -E "^(1028|2200)" $P; sed -n 185,212p $P | cut -c1-300; grep -c "" $P; grep -n -i "density" $P | cut -c1-80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -c "^- id:" yu-2021.yaml; diff <(grep "^- id:" yu-2021.yaml|sed 's/- id: //') <(grep -oE "^\| [a-z0-9-]+ \| (tested|blocked)" $TMPDIR/nb.txt|awk '{print $2}') && echo same; grep -cE "^\| .* \| tested" $TMPDIR/nb.txt; grep -cE "^\| .* \| blocked" $TMPDIR/nb.txt
```

```
48
same
13
35
```

**Agent**

# Verifier report, round 1: Yu et al. 2021, FIGSHARE:14150336 v2

The claims file has 48 claims. The notebook lists the same 48, with 13 tested and 35 blocked. `docs/protocol.md` and `docs/archives/` are not in my materials, so I worked from the task brief and the claims file.

## A. Outcomes

### Tested claims

| Claim | My outcome | Reason |
|---|---|---|
| fig5ab-unit-classes | reproduced | Deposited labels give 245/347. Unscaled k-means gives 244/348 and z-scored gives 255/337, all within tolerance (cell 19). |
| fig5a-rsu-prf-effect | reproduced | χ² = 42.00, p = 1.67e-08, against 42.02 and 1.65e-08 printed. p < 0.05 in all 15 readings and with any one animal left out (cell 21). |
| fig5a-rsu-posthoc | reproduced | All six listed pairs have p < 0.005 in the stated direction (cell 23). The uncorrected p-values nearly match the printed ones (0.000835 against 0.000842), so the printed values are uncorrected and reading p1 applies. Ratio-per-trial readings give only 1 of 6 pairs, but the deposited code rules them out (M2). |
| fig5b-fsu-no-prf-effect | reproduced | χ² = 6.01, p = 0.199. No reading falls below 0.05 (cell 25). With one animal left out, p goes as low as 0.034. |
| fig5c-interaction | reproduced | F = 9.37, p = 2.4e-07 (cell 27). The ratio-per-trial readings give p = 0.084 to 0.17, but they are not the code's formula. |
| fig5eg-sshk-unit-classes | reproduced | Labels give 192/194 and 225/300. Unscaled k-means gives 191/195 and 228/297 (cell 29). Z-scored k-means fails: 83/442 at 43%, and 212/174 at 100%, just outside tolerance. M4 makes the labels decisive. 76 of the 525 units at 43% are not independent recordings. |
| fig5e-sshk100-rsu-no-effect | reproduced | χ² = 2.01, p = 0.733, and every reading is ≥ 0.05 (cell 31). With one animal left out, p goes as low as 0.0026. |
| fig5f-sshk100-fsu-no-effect | reproduced | χ² = 8.41, p = 0.078, against 8.39 and 0.078 printed (cell 33). This is borderline: with one animal left out, p goes as low as 0.040. |
| fig5gh-sshk43-no-effect | partially_reproduced | On each unit's own trials, RSUs give p = 0.0215 and FSUs p = 0.731 (cell 35). The outcome depends on problem 1: the script as written gives RSU p = 0.382, which would be "reproduced". Without the 76 copies, p is 0.14 and 0.119. |
| supp6ad-firing-only-with-tfus | not_reproduced | Under deciding reading (b), tFUS RSUs do not rise in the first 50 ms (60.7 ± 6.4 against 64.2), while SSHK_100 RSUs do (108.4 ± 9.4 against 88.1). Over 67 ms tFUS rises, but so does SSHK_100, so the claim fails there too (cell 37). |
| fig3a-mua-time-locked | not_reproduced (SSHK part only) | In the criterion's bin no tFUS recording rises at 1500 Hz and only animal 2 does at 3000 Hz. SSHK_100 rises in several animals (cell 39). This depends on the bin: over 67 ms, animal 2 shows the pattern at both PRFs. SFLP and SSKF are untestable. |
| arf-range | not_reproduced | Eq. 6 gives 1.12 nN and 169 nN, against 10.9 nN and 1.65 µN, about 9.7 times lower (cell 41). The ratio of highest to lowest agrees (150.7 against 151.4), which suggests a scale error. Supplementary Table 1 was not available. |
| safety-low-mi-and-heating | reproduced | The temperature rise is 1.7e-4 °C in brain and 2.4e-3 °C in skull. The mechanical index is 0.112 at 79 kPa and 0.141 at the paper's 100 kPa bound (cell 43). |

### Blocked claims

I queried the Figshare API. Version 2 has one file, the zip (id 26670974), with the MD5 the notebook read. The description covers 10 rats under isoflurane in three conditions: tFUS, SSHK 100% and SSHK 43%.

| Claims | My outcome | Can any part be tested? |
|---|---|---|
| fig2-pressure-field, fig2de-simulated-field | blocked, data_missing | There are no hydrophone scans or simulations. 20·log10(79/148) = −5.45 dB agrees with the printed −5.5 dB, but that only checks the paper against itself. |
| fig3cd-example-rsu, fig3fg-example-fsu, supp4-rsu-bursting-peak, supp5-fsu-spiking-pattern | blocked, data_missing | No. The Figure 3 units are from ketamine rats, and no deposited unit has 478 trials (cell 3). For supp4, the SFLP and SSKF shams are absent. |
| fig4a-unit-classes, fig4b-rsu-prf-effect, fig4b-rsu-posthoc, fig4b-rsu-rate-rises-with-prf, fig4c-fsu-no-prf-effect, fig4c-fsu-higher-rate, fsu-no-decrease-30-to-300, ketamine-two-way-anova, fig4de-sflp-no-prf-effect, fig4fg-sskf-no-prf-effect, fig4h-tfus-above-sham | blocked, data_missing | No. There are no ketamine/xylazine recordings. |
| three-way-anova-anesthesia, supp6i-rsu-prf-and-anesthesia | blocked, data_missing | No. Only the isoflurane half exists, and the test needs both. |
| supp6eh-sshk28-13-no-effect | blocked, data_missing | No. The 28% and 13% levels are absent. |
| fig6b-rsu-prf-effect-constant-dc, fig6b-rsu-posthoc-constant-dc, fig6c-fsu-no-prf-effect-constant-dc, fig6d-interaction-constant-dc, fig6ef-sskf-no-effect-constant-dc | blocked, data_missing | No. There are no constant duty cycle recordings. |
| tbd-comparison-rsu, tbd-comparison-fsu | blocked, data_missing | No. Only the Figure 5 half exists. |
| fig7c-pv-camkii-waveforms, fig7d-pv-prefer-30hz, fig7e-camkii-prefer-300hz | blocked, data_missing | No. There are no mouse data. |
| supp2-a1-not-activated, supp2d-supp3-lfp-is-neural, supp8-faster-recovery, supp9-10-deafened-animals, supp12-no-tissue-damage | blocked, data_missing | No. There are no A1, LFP, recovery, deafened-animal or histology data. |

The paper also has a journal Source Data file, which is outside this archive and was not supplied. It might allow partial tests of some blocked figure claims.

## B. Problems

1. **[affects a conclusion]** Cells 13, 14 and 35; `load_units`, `code_as_written`. M2 makes the deposited code the main reading, but the notebook uses the script's closing comment instead.
   - The two differ only because the script carries over trials from earlier units. Using each unit's own trials is the sounder measure, and the choice is disclosed.
   - It is still the author's choice, and it alone moves fig5gh from reproduced to partially reproduced.
   - The paper probably used the script as written: SSHK_100 FSU gives 8.39 as printed, and `tFUS.csv` gives FSU 6.16 as printed. The conclusion should state both results.

2. **[affects a conclusion]** Cells 9, 12 and 35. 76 SSHK_43 units have the same pre-onset spikes, IP and AHP as SSHK_100 units, with post-onset times multiplied by exactly 1.125.
   - The finding is well supported, and `compare_trains` recovered a synthetic 1.125 rescaling correctly.
   - Dropping the copies moves RSU p from 0.0215 to 0.14. Fig5gh should therefore not be read as good evidence for or against a PRF effect at 43%.

3. **[affects a conclusion]** Cells 5, 37 and 39. The fig3a outcome depends on the 50 ms bin.
   - The tFUS response starts at about 45 ms, so the 0–50 ms bin misses most of it.
   - The criterion fixes this bin and the notebook shows the 67 ms variant, so the test is valid. The conclusion must state the dependence.
   - The late onset under tFUS (45 ms, against 5–15 ms under SSHK) is reported but not explained.

4. **[does not affect a conclusion]** Cell 3. The deposit contains `Stat_for_Normalized_Spike_Rate.R`, which the notebook lists but never prints, cites or compares with its own tests.
   - It is the likeliest source for the open points in M6 and M7: tail, correction and ANOVA type.
   - The close match to the printed statistics makes a changed outcome unlikely.

5. **[does not affect a conclusion]** Cells 37 and 39. The supp6ad and fig3a results are not repeated without the 76 copies. SSHK_43 rises occur only in animals 1, 5, 9 and 10, all of which contain copies. SSHK_100 and tFUS already decide both outcomes.

6. **[does not affect a conclusion]** Cells 19 and 29. Matching counts from the deposited labels is circular, because the labels are the authors' own result. The independent evidence is the unscaled k-means, which agrees. The z-scored failure at 43% should be stated.

7. **[does not affect a conclusion]** Cells 21 to 35. Units are treated as independent, though they are nested in 10 animals that contribute unevenly across PRFs. This follows the paper and M5. The leave-one-animal-out ranges show that the absence results for fig5b, fig5e and fig5f are fragile, and the conclusions should say so.

8. **[does not affect a conclusion]** Cell 11. In 1502 of 1503 units more than 1% of intervals are below 1 ms, and the median baseline rate is 73 spikes/s. The "single units" are doubtful, which limits what the RSU/FSU results mean even where the numbers reproduce.

9. **[does not affect a conclusion]** Cell 8; `shared_spikes`. The duplicate search covers only units of the same animal, so copies filed under another animal would be missed. Six within-recording pairs sharing more than 20% of spikes are counted but not discussed.

10. **[does not affect a conclusion]** Claims file, M6 and fig5gh. The Figure 5 legend says the Kruskal-Wallis tests for panels e–h were "with Bonferroni correction", which the claims file does not mention.
    - Correcting RSU p = 0.0215 for two tests gives 0.043, and for four gives 0.086.
    - The printed p-values for 5e and 5f are uncorrected (χ² of 1.99 and 8.39 with 4 df give 0.74 and 0.078), so I kept the uncorrected reading.

**Checks that passed:**
- `interaction` matches statsmodels.
- `kmeans_types`, `code_as_written`, `bin_counts`, `shared_spikes` and `compare_trains` behave as described on synthetic data.
- The ARF and temperature constants and units match the Methods.
- There is no train/test step, so leakage does not apply. The paper states no chance level for a selection.

## C. What I could not check

- **The deposited script and README.** The notebook relies on both but prints neither. Printing `Determine_Normalized_Spike_Rate.m`, `README.txt` and the R script would let me confirm the formula, the 67 ms window, the uncleared arrays and the test settings. The match to `tFUS.csv` (median 0.08%) supports the first three only indirectly.
- **Whether other spike times were rescaled.** Printing, per condition, the fraction of pre- and post-onset times that fall on the 24,414 Hz sample grid would test this. It would show whether the late tFUS response, or more SSHK_43 units, come from altered times.
- **Which animal drives each leave-one-out extreme.** Only the minimum and maximum p are printed. One p per omitted animal would show it.
- **The 30 against 3000 Hz post hoc p** (2.25e-05 against 4.84e-05 printed). Printing both the exact and the asymptotic value would show whether the test method explains the gap.
- **Supplementary Information and figures.** They were not supplied, so I could not check the ARF table, the supp6a–d panels or the Figure 3a traces.

## End of run

21 turns, 2 minutes, $1.21 at API prices, result: success.
