# martinez-caballero-2024 · verifier-1 · run 52118275056

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -50; wc -c *.* paper/* 2>/dev/null; cat *.yaml *.yml *.json 2>/dev/null | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "martinez-caballero-2024.yaml"
}
```

```
1	# Claims for Martinez-Caballero et al. (2024), Pharmaceuticals 17, 1203, doi:10.3390/ph17091203.
2	#
3	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-27, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record as served by Europe PMC (PMC11435249, open access JATS, flattened
7	# to text): main text, Methods, figure legends and Tables 1 to 3. No PDF was supplied, so the figures
8	# were seen only through their legends, and group means drawn as bars (Figures 1 to 4) are not
9	# recorded here.
10	# NOT READ: the supplement, which is one figure (Figure S1, object recognition test), cited but not
11	# supplied. The one claim it illustrates (ort-no-effect) is stated in the Results and its test is in
12	# the Methods, so it is written from those. The paper links no code (analysis in SPSS 29.0.2.0).
13	# No dataset file was opened; only the archive's title and description were read.
14	#
15	# Data the paper used: 44 male C57BL/6 mice, defeated by 17 male OF1 residents, in four groups by
16	# treatment (Methods 4.4).
17	#   Control      vehicle, no stress (empty cage)
18	#   vehicle + SD vehicle 90 min before each defeat, n = 10 (Table 1)
19	#   7-NI7 + SD   7-nitroindazole 7.25 mg/kg 90 min before each defeat, n = 12 (Table 1, whose legend
20	#                prints the dose as 7.5)
[... 779 more lines not kept]
```

**Agent calls Bash**

```bash
cat isd.py
```

```
"""Loading and tests for the intermittent social defeat data of Zenodo record 23646193.

Martinez-Caballero et al. (2024), Pharmaceuticals 17, 1203, doi:10.3390/ph17091203.

The record holds one table, data.csv (one row per mouse, semicolon separated, decimal commas), and
readme.odt, which names its columns. Both are read into memory from the archive and checked against
the MD5 the record lists.

Where the methods come from:

- One-way ANOVA between four groups, mixed ANOVA of treatment by days, Welch's ANOVA in place of the
  classic one when variances are unequal by Levene's test, Bonferroni post-hoc comparisons, and
  Pearson correlations: Methods 4.5, as the claims' criteria give them.
- Type III sums of squares and post-hoc comparisons with the ANOVA's pooled error: SPSS's defaults,
  as the criteria say (the paper used SPSS 29.0.2.0, Methods 4.5).
- Families of the Bonferroni correction: the readings (a) and (b) each criterion names.
- The 33% to 66% rule of place preference: Methods 4.3.6. The session is 15 min (900 s) there. The
  record holds the time in the drug-paired compartment only, so the rule can be applied to that
  compartment alone.
"""
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
n=json.load(open('reproduce_martinez_caballero_2024.ipynb'))
for i,c in enumerate(n['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        print('--- OUT', o['output_type'], list(d)); 
        print(''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) or o.get('evalue',''))
E
wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1334  8780 67304 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Martinez-Caballero et al. (2024) from Zenodo record 23646193

**Paper.** Martinez-Caballero MA et al. (2024). Inhibition of Nitric Oxide Synthesis Prevents the
Effects of Intermittent Social Defeat on Cocaine-Induced Conditioned Place Preference in Male Mice.
*Pharmaceuticals* 17, 1203. [doi:10.3390/ph17091203](https://doi.org/10.3390/ph17091203). The claims
file was written from the version of record as served by Europe PMC (PMC11435249), without the
supplement (Figure S1).

**Dataset.** [Zenodo record 23646193](https://zenodo.org/records/23646193), DOI
10.5281/zenodo.23646193, published 2026-10-25. A Zenodo record id pins a version. This is the only
version of the deposit, and the paper, which offers its data on request, cites none.

| File read | MD5 |
|---|---|
| `data.csv` | 9fb8db7152b61ff2d6d557387121b02e |
| `readme.odt` | facae6b96cf435fbff7528253c4be78b |

[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
36 -2.381  0.02359 0.07077 0.04718
7-NI12+SD - Vehicle+SD -13.15 -2.758 0.009675 0.02902 0.01935
7-NI7+SD - 7-NI12+SD    1.796 0.3949   0.6956       1     NaN
Vehicle+SD, episode 1: 26.520 against 26.52 +/- 13.71: within
Vehicle+SD, episode 4: 5.150 against 5.15 +/- 1.53: within
7-NI12+SD, episode 1: 2.692 against 2.69 +/- 0.55: within
7-NI12+SD, episode 4: 2.675 against 2.67 +/- 0.91: within
Paper: treatment F(2,31) = 4.349, p < 0.05; post-hoc p < 0.05

Variant without the slowest mouse (Vehicle+SD, mouse 10, LAVOI1 = 134.3 s; next slowest 51.1 s):
                     F  df1  df2       p
days              2.74    1   30  0.1083
treatment        5.389    2   30 0.01001
days x treatment 2.228    2   30  0.1252
                         diff      t    p_unc      p_a      p_b
pair                                                           
7-NI7+SD - Vehicle+SD  -5.549  -2.42  0.02178  0.06535  0.04357
7-NI12+SD - Vehicle+SD -7.344 -3.203 0.003211 0.009632 0.006421
7-NI7+SD - 7-NI12+SD    1.796  0.846   0.4042        1      NaN

[... 601 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 18000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/23646193 | head -c 9000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n 'table3-open-arm-time-defeat-behaviour' $TMPDIR/nb.txt; awk '/^##### \[63\]/{p=1} p' $TMPDIR/nb.txt
```

```
34:| table3-open-arm-time-defeat-behaviour, table3-isi-defeat-behaviour, table3-defence-immobility-cpp, table3-immobility-isi, cpp-open-arm-latency, table3-open-arm-entries-isi, table3-open-arm-measures-intercorrelated, table2-defeat-behaviours-correlated | tested |
1119:### table3-open-arm-time-defeat-behaviour
##### [63] code
def compare(data, pairs):
    """Correlations beside the printed r (None when the paper prints none), within 10% or not."""
    out = isd.correlations(data, [(x, y) for x, y, _ in pairs])
    out.insert(3, "printed", [v if v is not None else np.nan for *_, v in pairs])
    out["within_10pct"] = [None if v is None else abs(r - v) <= 0.1 * abs(v) + 1e-12 for r, (*_, v) in zip(out.r, pairs)]
    return out

##### [64] markdown
### table3-open-arm-time-defeat-behaviour

> TOA and %TOA correlated positively with attack and avoidance/flee, but negatively with defence/submission (ps < 0.05)

##### [65] code
print(compare(sd, [("TOA", "ATTACK4", 0.401), ("PTOA", "ATTACK4", 0.363), ("TOA", "AVOI4", None), ("PTOA", "AVOI4", 0.366),
                   ("TOA", "SUMB4", -0.496), ("PTOA", "SUMB4", -0.431)]).to_string(index=False))
r = isd.correlate(sd, "TOA", "AVOI4")["r"]
print(f"Reading (a), 0.366 belongs to TOA: measured {r:.3f}, {'within' if abs(r - 0.366) <= 0.0366 else 'outside'} 0.366 +/- 0.0366")
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +46500 paper/*.txt | grep -v '^$' | paste -sd'|' | sed 's/|/ | /g'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy,pandas,fsspec;print('ok')"; python3 -c "import statsmodels, pingouin" ; python3 -I -c "
import json,base64,os
n=json.load(open('reproduce_martinez_caballero_2024.ipynb'))
print([c.get('execution_count') for c in n['cells'] if c['cell_type']=='code'])
for i,c in enumerate(n['cells']):
  for o in c.get('outputs',[]):
    p=o.get('data',{}).get('image/png')
    if p: open(os.environ['TMPDIR']+f'/f{i}.png','wb').write(base64.b64decode(p)); print(i)
"; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,pandas,fsspec;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import statsmodels, pingouin
ModuleNotFoundError: No module named 'statsmodels'
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42]
30
53
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v >/dev/null 2>&1; v/bin/pip install -q numpy scipy pandas fsspec statsmodels pingouin 2>&1 | tail -3; cp isd.py $TMPDIR/ ; cat > t.py <<'E'
import numpy as np, pandas as pd, isd, pingouin as pg, statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm
from scipy import stats
rng=np.random.default_rng(1)
g=np.repeat(isd.ORDER,[8,10,10,11]); n=len(g)
d=pd.DataFrame({"group":pd.Categorical(g,categories=isd.ORDER),"a":rng.normal(size=n)+(g=="Control")*1.})
d["b"]=d.a*.4+rng.normal(size=n)*np.where(g=="Control",3,1)
w=pg.welch_anova(data=d,dv="b",between="group"); print(w.to_string()); print(isd.welch(d,"b"))
t,m=isd.mixed(d,"a","b"); print(t)
# independent type III
s=d.assign(diff=d.b-d.a,mean=(d.a+d.b)/2)
for c in("diff","mean"): print(c,anova_lm(smf.ols(f"{c}~C(group,Sum)",s).fit(),typ=3))
print(pg.pairwise_gameshowell(data=d,dv="b",between="group").to_string()); print(isd.games_howell(d,"b","Control"))
print(isd.posthoc(d,"b","Control"))
f=smf.ols("b~C(group,Treatment('Control'))",d).fit(); print(f.pvalues)
print(isd.within_group_change(m)); print(smf.ols("diff~0+C(group)",s).fit().pvalues)
print(isd.in_33_66(pd.DataFrame({"PREC":[296,297,594,595,np.nan]})).tolist())
# Pure summary-stat check of attack: simple threshold counts
E
v/bin/python t.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f30.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f53.png"
}
```

**Agent calls Bash**

```bash
grep -c '^- id:' martinez-caballero-2024.yaml; curl -s "https://zenodo.org/api/records/23646193/versions" | python3 -c "import json,sys;h=json.load(sys.stdin)['hits'];print(h['total'],[x['id'] for x in h['hits']])"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
  Source  ddof1      ddof2         F     p_unc       np2
0  group      3  18.208192  1.321561  0.297953  0.095684
{'F': np.float64(1.3215607206297126), 'df1': 3, 'df2': np.float64(18.208192286135443), 'p': np.float64(0.29795305350711615)}
                         F  df1   df2         p
days              5.765820  1.0  35.0  0.021788
treatment         1.752319  3.0  35.0  0.174300
days x treatment  4.310168  3.0  35.0  0.010915
diff                   sum_sq    df         F    PR(>F)
Intercept       8.590292   1.0  5.765820  0.021788
C(group, Sum)  19.264700   3.0  4.310168  0.010915
Residual       52.145264  35.0       NaN       NaN
mean                   sum_sq    df         F    PR(>F)
Intercept       0.012813   1.0  0.020946  0.885757
C(group, Sum)   3.215714   3.0  1.752319  0.174300
Residual       21.409725  35.0       NaN       NaN
            A           B    mean_A    mean_B      diff        se         T         df      pval    hedges
0     Control  Vehicle+SD -0.565066  0.151268 -0.716335  0.576829 -1.241848  10.897832  0.615213 -0.593287
1     Control    7-NI7+SD -0.565066 -0.505820 -0.059246  0.568733 -0.104172  10.446214  0.999568 -0.050067
[... 33 more lines not kept]
```

Result: no output.

Result: no output.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && v/bin/python -c "
import numpy as np
from scipy import stats
n=np.array([10,10,12,12.]);m=np.array([18.7,16.2,20+7/12,18.25]);s=np.array([3.561,4.709,3.088,3.334])
def F(n,m,sse):
    g=(n*m).sum()/n.sum();f=((n*(m-g)**2).sum()/3)/(sse.sum()/40);return round(f,3),round(stats.f.sf(f,3,40),4)
sse=(n-1)*s**2; print('printed',F(n,m,sse))
def rep(i,o,w,m,sse):
    m=m.copy();sse=sse.copy();q=sse[i]+n[i]*m[i]**2-o*o+w*w;m[i]+=(w-o)/n[i];sse[i]=q-n[i]*m[i]**2;return m,sse
a=rep(1,16,7,m,sse);b=rep(2,21,30,m,sse);c=rep(2,21,30,*a)
print('veh7',F(n,*a),'ni7 30',F(n,*b),'both',F(n,*c))
v=(c[1]/(n-1));w=n/v;ce=(w*c[0]).sum()/w.sum();lam=((1-w/w.sum())**2/(n-1)).sum()
f=((w*(c[0]-ce)**2).sum()/3)/(1+4/15*lam);print('welch both',f,stats.f.sf(f,3,15/(3*lam)))
print(.4286*16,.40*21)"
```

```
printed (np.float64(2.616), np.float64(0.0643))
veh7 (np.float64(3.33), np.float64(0.029)) ni7 30 (np.float64(3.172), np.float64(0.0345)) both (np.float64(3.812), np.float64(0.0171))
welch both 2.7817523282410184 0.06575968386299527
6.8576 8.4
Shell cwd was reset to
```

**Agent**

**Verifier report, round 1.** I tested all 27 claims and none is blocked: 23 reproduced and 4 partially reproduced. The most important problem is B1, two inconsistent total-entry values that could reverse `epm-latency-total-entries-ns`.

## A. Outcomes

"(a)" and "(b)" are the claims file's Bonferroni families: all pairs, or comparisons with the reference group only.

| Claim | Outcome | Reason |
|---|---|---|
| defeat-threat-declines | reproduced | Days F(1,31) = 4.696, p = 0.038, and threat falls from 12.03 to 8.23 s. All six means are within tolerance; interaction p = 0.39 (cell 20). |
| defeat-threat-lower-7ni12 | reproduced | Treatment F = 4.694, p = 0.017. 7-NI12 is below vehicle at p = 0.018 (a) and 0.012 (b), with means within tolerance (cells 20, 22). |
| defeat-avoid-latency-shorter-7ni12 | reproduced | Treatment F = 4.349, p = 0.022; post-hoc p = 0.029 (a) and 0.019 (b). It holds without the slowest mouse (cell 24). |
| defeat-welch-latencies-ns | reproduced | Welch p = 0.17 and 0.52. The classic ANOVA for the first latency would give p = 0.038 (cell 26). |
| defeat-coping-times-no-difference | reproduced | Treatment p = 0.155 and 0.264 (cell 28). |
| fig1a-open-arm-entries | partially_reproduced | ANOVA p = 0.017. 7-NI7 against control is p = 0.88 (a) and 0.44 (b), and 0.15 uncorrected. One group passes under (a), two under (b) (cell 32). |
| fig1b-open-arm-entries-percent | partially_reproduced | In the deposited column, vehicle against control fails under (a) 0.160 and (b) 0.080; both 7-NI groups pass. F is 5.256 against the printed 5.526. A recomputed %EOA passes for all three groups under (b) only (cell 34; see B3). |
| fig1c-open-arm-time | reproduced | F = 5.521; all three groups pass under (a), p = 0.037, 0.043 and 0.002 (cell 36). |
| fig1d-open-arm-time-percent | reproduced | F = 5.452; all three groups pass under (a), p = 0.039, 0.022 and 0.003 (cell 38). |
| epm-latency-total-entries-ns | reproduced, insecure | LOA classic p = 0.315 (Levene not significant) and TotalE p = 0.064 (cell 40). The TotalE result depends on two suspect values (B1). |
| fig2-social-interaction | partially_reproduced | F = 4.802, p = 0.006, and both 7-NI groups pass. Vehicle is p = 0.097 (a) but 0.049 (b), so it is fully reproduced only under (b) (cell 43). |
| fig3a-tst-immobility | reproduced | F = 7.261; p = 0.005, 0.0008 and 0.006 under (a) (cell 45). |
| fig3b-tst-latency | reproduced | F = 5.714; vehicle exceeds all three other groups, p = 0.018, 0.007 and 0.005 under (a) (cell 47). |
| short-term-7ni-no-rescue | reproduced | All twelve corrected p = 1, and the smallest uncorrected p is 0.167 (cell 49). |
| ort-no-effect | reproduced | F = 0.160, p = 0.92 (cell 51). |
| fig4b-cpp-score | reproduced | F(3,35) = 4.157. Vehicle against control is p = 0.0084 (a), and neither 7-NI group differs. It also holds under the 33% to 66% rule (cell 55). |
| cpp-score-7ni-vs-vehicle-ns | reproduced | Corrected p = 0.62 and 0.20. The 7-NI12 difference is 57.7 s, uncorrected p = 0.033, so the absence depends on the correction (cell 57). |
| fig4a-cpp-time-anova | reproduced | Days F = 9.259, interaction F = 4.157, treatment p = 0.13. Both mouse samples agree (cell 59). |
| fig4a-cpp-only-vehicle-defeated | reproduced | Only vehicle changes, under all three readings and both samples. Reading (c) gives p = 0.0047, not the printed < 0.001 (cell 61). |
| table3-open-arm-time-defeat-behaviour | reproduced | All six signs hold with p < 0.05. The five printed r match when 0.366 is assigned to %TOA; TOA gives 0.426 (cell 65). |
| table3-isi-defeat-behaviour | partially_reproduced | Threat 1 matches, r = -0.356, p = 0.039. Attack 4 is r = +0.369, so Table 3 is right and the Results sentence has the wrong sign (cell 67). |
| table3-defence-immobility-cpp | reproduced | r = 0.345 (p = 0.046) and 0.371 (p = 0.040) (cell 69). |
| table3-immobility-isi | reproduced | r = 0.443, p = 0.009 in the 34 defeated mice (cell 71). |
| cpp-open-arm-latency | reproduced | r = 0.479, p = 0.006 in defeated mice; p < 0.01 under all four samples (cell 73). |
| table3-open-arm-entries-isi | reproduced | r = -0.381, p = 0.026 in defeated mice. It is absent in all 44 mice (r = -0.06) (cell 75). |
| table3-open-arm-measures-intercorrelated | reproduced | All six r are within 0.0005 of print in defeated mice (cell 77). |
| table2-defeat-behaviours-correlated | reproduced | All four r match. One mouse carries LThreat 1 with LAttack 1: r falls from 0.638 to 0.161 without it (cell 79). |

## B. Problems

1. **[affects a conclusion] Cells 8 and 40: the notebook finds inconsistent total entries but does not test their effect on TotalE.**
   - In two mice, `PEOA` disagrees with `EOA`/`TOTALE`. The implied totals are whole numbers, 7 and 30, where the table has 16 and 21.
   - The deposited `EOA` and `PEOA` reproduce the paper's Table 3 correlations. This points to `TOTALE` as the wrong column, though it does not prove it.
   - I recalculated the ANOVA from the printed group summaries with the implied totals. F(3,40) goes from 2.62 (p = 0.064) to about 3.81 (p = 0.017). Changing either mouse alone gives p = 0.029 or 0.035.
   - Welch on the changed values gives p = 0.066. The claim would therefore fail unless Levene's test called for Welch.
   - Against this, 7 and 30 both lie outside the deposited range of 10 to 26. The claim should carry this caveat and a variant.

2. **[affects a conclusion] Cell 16: reading (a) is adopted where the readings disagree, on evidence the cell itself calls not decisive.**
   - Reading (b) matches 16 of 22 printed levels and (a) matches 15. The TST latency favours (a); open arm entries and the interaction index favour (b).
   - `fig2-social-interaction` turns on this choice. Its outcome should be stated as dependent on the reading.

3. **[affects a conclusion] Cells 14 and 34: the text says the two families differ in outcome for the interaction index, but they also differ for the recomputed %EOA.**
   - The claims file defines %EOA from the entries. Computed that way, all three groups pass under (b), p = 0.038, 0.042 and 0.003, and only 7-NI12 passes under (a).
   - I prefer the deposited column because it gives the printed r = 0.342 with attack 4, against 0.308 recomputed. The dependence should still be stated.

4. **[does not affect a conclusion] Cells 34 and 81: F for %EOA is 5.256, not the printed 5.526.** Transposed digits in the paper are a likely explanation, but this is unproven. Both values give p < 0.01.

5. **[does not affect a conclusion] Cell 82: Welch applies to %EOA and the interaction index under Methods 4.5, but the pooled-error Bonferroni is kept.** This follows the criteria. Games-Howell would put all three groups below control on both measures, so the partial outcomes depend on the post-hoc test.

6. **[does not affect a conclusion] Cells 11, 12 and `in_33_66`: the exclusion rule is applied to one compartment, over an assumed 900 s.** Both are stated and reasonable. Every CPP claim has the same outcome with 39 or 37 mice.

7. **[does not affect a conclusion] Cell 40: Welch for LOA gives p = 0.045.** Levene's test does not call for Welch under either centre (p = 0.158 and 0.428), so the classic result stands.

8. **[does not affect a conclusion] Cells 4 and 5: small wording errors.** The code comment says 24 cells where there are 48. "Agree to its rounding" is slightly too strong, since one mean is 4.608 against a printed 4.6.

**Checks that passed**
- **Helper functions:** On synthetic unbalanced data, `welch`, `mixed`, `games_howell`, the uncorrected `posthoc` p values and the pooled-error `within_group_change` matched statsmodels or pingouin.
- **Provenance:** Statistics are computed from the loaded data, and the hard-coded numbers are the paper's values for comparison. Cells ran in order.
- **Archive:** Zenodo lists one version and two files, with the MD5 sums the module checks.
- **Claims file:** I found no misreading of the paper. Training and test leakage, and chance levels, do not apply.

## C. What I could not check

- **Which of `EOA`, `PEOA` or `TOTALE` is wrong in the two mice.** Useful output: the TotalE ANOVA, Levene and Welch with totals of 7 and 30, and with both mice left out.
- **Which pre-conditioning value `PREC` holds.** The third day and the three-day mean cannot be told apart. The record has one value and the readme is silent, so no notebook output would settle it.
- **The full 33% to 66% rule, and why five mice lack CPP values when the paper excludes three.** The other compartment's time is not deposited.
- **How the ISI, discrimination index and %TOA were computed.** Only final values are deposited. For %TOA, the notebook shows only that the implied open plus closed time is plausible.
- **Raw rows.** I did not download the data or rerun the notebook. My B1 figures come from rounded summaries, so the third decimal is approximate. Printing `EOA`, `TOTALE` and `PEOA` for all 44 mice would allow an exact check.
- **The typeset Table 3 and Figure S1.** Neither was supplied. The missing Av/Flee 4 cell and the attack 4 sign were judged from the extracted text and the data.

## End of run

17 turns, 2 minutes, $1.11 at API prices, result: success.
