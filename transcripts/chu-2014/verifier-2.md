# chu-2014 · verifier-2 · run 51007318889

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; cat round-1-report.md; wc -c *
```

```
Exit code 1
.:
total 584
drwxr-xr-x 6 runner runner    4096 Dec 22 08:31 .
drwxr-xr-x 8 runner runner    4096 Dec 22 08:31 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 08:08 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 08:08 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 22 08:31 .claude
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.development
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.local
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.production
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.test
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .env.test.local
drwx------ 2 runner runner    4096 Dec 22 08:31 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 08:08 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 08:08 .github
-rw-r--r-- 1 runner runner       0 Dec 22 08:31 .gitmodules
[... 124 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "round-1-report.md"
}
```

```
1	# Verifier report, round 1: Chu, Chien & Hung (2014) on CRCNS pvc-5
2	
3	The claims file holds 54 claims; the notebook tests 40 in M1 and blocks 14. Every outcome for a tested claim below is for M1 only. "Set a/b/c" are the O1 readings. "[n]" is a notebook cell index.
4	
5	## A. Outcomes
6	
7	| Claim | Outcome | Reason |
8	|---|---|---|
9	| sample-units-pairs | partially_reproduced | 68 units and 2278 pairs match, but are read from the authors' own files. 90 clusters have ≥500 spikes, against 107 ± 10.7 [18]. Only channels carrying a final unit are deposited, so 90 is a lower bound. |
10	| double-detections | blocked (data_missing) | The paper gives only a two-monkey total. |
11	| figs1-temporal-cutoff | blocked (data_missing) | No temporal-frequency block is deposited. |
12	| fig1de-od-depth | reproduced | The lowest median is at 1.2 mm and the overall median is below 0 under all three offsets [32]. The sign is assumed (B4). The minimum falls at 1.2 mm in 63% of bootstraps. |
13	| fig1f-od-similarity-skew | reproduced | Skewness is −0.80, the 0.2-wide mode is in the last bin, and 10% of pairs are below 0 [20]. With 0.1 bins the mode is the second-last bin (289 against 278). |
14	| fig2g-3g-4h-unimodal-similarities | reproduced | Each has a single peak. The second STRF "maximum" is one pair in one bin [22]. |
15	| strf-sta-stc-counts | blocked (data_missing) | No checkerboard-block spikes. |
16	| color-tuned-cells | blocked (data_missing) | No color-block responses. |
17	| fig4fg-hue-luminance-preference | blocked (data_missing) | Same as above. |
18	| fig5-similarity-declines-with-distance | reproduced | Slopes are −0.072, −0.237 and −0.029 for the tunings and −0.023 for OD [24]. The OD against color margin is very thin in set a. |
19	| firing-rates | partially_reproduced | Reading (b) gives 10.30, inside 9.9 ± 0.99. Readings (a) and (c) give 12.49, outside [40]. Reading (b) uses an incomplete unit set. |
20	| figs2-evoked-vs-spontaneous | blocked (data_missing) 
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; ls paper; wc paper/*; grep -n "^[a-z_]*:" chu-2014-01.yaml chu-2014.yaml; mkdir -p $TMPDIR; python3 -I - <<'E'
import json,os
nb=json.load(open('reproduce_chu_2014.ipynb'))
out=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n##### [{i}] {c['cell_type']}\n"+''.join(c['source'])+'\n')
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        out.write('--- OUT\n'+t+'\n')
E
wc $TMPDIR/nb.txt; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24500 $TMPDIR/nb.txt
```

```
##### [0] markdown
# Tuning similarity, distance and spontaneous spike correlation in macaque V1 (Chu et al. 2014)

Paper. Chu, Chien and Hung (2014), "Tuning dissimilarity explains short distance decline of spontaneous spike correlation in macaque V1", Vision Research 96, 113-132, [doi:10.1016/j.visres.2014.01.008](https://doi.org/10.1016/j.visres.2014.01.008).

Data set. [CRCNS pvc-5](https://crcns.org/data-sets/vc/pvc-5), doi:10.6080/K0J1012K, version `unversioned`. CRCNS does not version its data sets, so there is one published version to choose. The MD5 sum of the file read is that of `crcns-pvc5.zip` in the data set's `checksums.md5`, printed below. The zip is opened in place over range requests.

Claims. `claims/chu-2014.yaml`, written from the publisher's article in press proof (4 February 2014) of the paper. The supplement (Figures S1 to S3) was not available.

What can be tested. The paper has two monkeys, M1 and M2, and a third for one control. The data set holds M1 only: pairwise tuning similarities, distances and correlogram measures of 2278 pairs, and the spikes of the spontaneous block. 40 claims are tested in M1 and 14 are blocked.

| Claim | Tested |
|---|---|
| `sample-units-pairs` | yes, in M1 |
| `double-detections` | blocked, data missing |
| `figs1-temporal-cutoff` | blocked, data missing |
| `fig1de-od-depth` | yes, in M1 |
| `fig1f-od-similarity-skew` | yes, in M1 |
| `fig2g-3g-4h-unimodal-similarities` | yes, in M1 |
| `strf-sta-stc-counts` | blocked, data missing |
[... 327 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 49000 $TMPDIR/nb.txt | tail -c 24500
```

```
975;  corrected peak: median ratio 0.82, r 0.855


##### [18] code
y_, sig_ = Y[at], Z[at]
print("pairs marked significant:", int(Z.sum()), "; corrected height 0:", int((Z & (Y == 0)).sum()), ", under 0.0002:", int((Z & (Y < 2e-4)).sum()), ", under 0.0005:", int((Z & (Y < 5e-4)).sum()), "; median height of the pairs marked not significant:", round(float(np.median(Y[~Z])), 5))
for name, k in (("significant, under 0.0002", sig_ & (y_ < 2e-4)), ("significant, 0.0002 to 0.0005", sig_ & (y_ >= 2e-4) & (y_ < 5e-4)), ("significant, 0.0005 and over", sig_ & (y_ >= 5e-4)), ("not significant", ~sig_)):
    print(f"  {name:30s} {k.sum():4d} pairs with spikes; significant when recomputed, four jitter readings: {[int(g[k].sum()) for g, _, _ in JITTER.values()]}; median raw height in the file {np.median(raw[at][k]):.4f}")
s_ = Z & (Y > 0)
print("log10 strength of the significant pairs, bins of 0.25 from -4.25 to -2:", np.histogram(np.log10(Y[s_]), np.arange(-4.25, -1.9, .25))[0])
for t in (0, 1e-4, 2e-4, 5e-4):
    v = np.log(Y[Z & (Y > t)]); print(f"  strengths over {t:g}: {len(v)} pairs, skewness of the log {stats.skew(v):+.2f}, Kolmogorov-Smirnov test of a normal log p {stats.kstest((v - v.mean()) / v.std(), 'norm')[1]:.2g}")
--- OUT
pairs marked significant: 441 ; corrected height 0: 4 , under 0.0002: 14 , under 0.0005: 31 ; median height of the pairs marked not significant: 0.00076
  significant, under 0.0002        14 pairs with spikes; significant when recomputed, four jitter readings: [2, 1, 2, 2]; median raw height in the file 0.0026
  significant, 0.0002 to 0.0005    17 pairs with spikes; significant when recomputed, four jitter readings: [0, 0, 0, 0]; median raw height in the file 0.0039
  significant, 0.0005 and over    397 pairs with spikes; significant when recomputed, four jitter readings: [269, 269, 245, 262]; median raw height in the file 0.0214
  not significant                1783 pairs with spikes; significant when recomputed, four jitter readings: [239, 221, 
[... 298 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 73500 $TMPDIR/nb.txt | tail -c 24500
```

```
0.17 log CS -2.75 CS 2.09e-3; BB 96/528 CP 0.18 log CS -2.84 CS 1.80e-3; BI 98/495 CP 0.20 log CS -2.76 CS 2.04e-3; II 19/105 CP 0.18 log CS -2.85 CS 1.78e-3
set (a) offset highest  limits 0.4 CC most: False; CB above BB: True; CC 33, CB 143, BB 135
set (b) offset lowest   thirds     CC most: False; CB above BB: True; CC 114, CB 165, BB 70
set (b) offset lowest   limits 0.4 CC most: False; CB above BB: True; CC 62, CB 167, BB 159
set (b) offset middle   thirds     CC most: False; CB above BB: True; CC 62, CB 149, BB 110
set (b) offset middle   limits 0.4 CC most: False; CB above BB: True; CC 52, CB 151, BB 120
set (b) offset highest  thirds     CC most: False; CB above BB: True; CC 46, CB 127, BB 91
set (b) offset highest  limits 0.4 CC most: False; CB above BB: True; CC 33, CB 140, BB 130
set (c) offset lowest   thirds     CC most: False; CB above BB: True; CC 114, CB 163, BB 69
set (c) offset lowest   limits 0.4 CC most: False; CB above BB: True; CC 62, CB 166, BB 157
set (c) offset middle   thirds     CC most: False; CB above BB: True; CC 62, CB 148, BB 108
set (c) offset middle   limits 0.4 CC most: False; CB above BB: True; CC 52, CB 150, BB 118
set (c) offset highest  thirds     CC most: False; CB above BB: True; CC 46, CB 126, BB 90
set (c) offset highest  limits 0.4 CC most: False; CB above BB: True; CC 33, CB 139, BB 128
opposite sign, middle offset, thirds:
     CC 9/55 CP 0.16 log CS -2.90 CS 1.43e-3; CB 68/352 CP 0.19 log CS -2.80 CS 1.85e-3; CI 35/275 CP 0.13 log CS -2.79 CS 1.87e-3; BB 114/496 CP 0.23 log CS -2.79 CS 1.97e-3; BI 151/800 CP 0.19 log CS -2.73 CS 2.22e-3; II 64/300 CP 0.21 log CS -2.70 CS 2.22e-3
significant pairs in the 10 by 10 grid of Figure 8A (contralateral first):
[[ 1  4 12  8  4 12  4  2  0  1]
 [ 4  3 20 16  9 12  8  9  0  4]
 [12 20 13 40 13 18 10 11  0  7]
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 98000 $TMPDIR/nb.txt | tail -c 24500
```

```
ber is lower there (11 and 13, against 18.8).

##### [69] markdown
# Models

`cv` below runs the standard method for one claim: its seed, a pair set, and the factors of the model. Two hundred cell splits are used for explained variance, 20 where the paper's test has n = 20 (O2). For strength, the four significant pairs with height 0 are left out, since their log does not exist.

##### [70] code
ALL = [0, 1, 2, 3, 4]
def cv(claim, s="a", cols=ALL, offset=0, n=200, kind="cell", data=None):
    return cross_validate(data if data is not None else SETS[s], cols, rng_for(claim, offset), n, kind)
def ms(v): return f"{v.mean():6.2f} +- {v.std(ddof=1) / len(v)**.5:.2f} (median {np.median(v):.2f}, SD {v.std(ddof=1):.1f})"
def in_sample(s, cols=ALL):
    D = SETS[s]; b, _, _ = logit(D.X[:, cols], D.Z); c, _ = linear(D.X[D.s][:, cols], np.log(D.Y[D.s]))
    return ev(D.Z, 1 / (1 + np.exp(-(b[0] + D.X[:, cols] @ b[1:])))), ev(D.Y[D.s], np.exp(c[0] + D.X[D.s][:, cols] @ c[1:]))

##### [71] markdown
## Explained variance of correlation probability (Figure 9A)

Claim `fig9ac-cp-explained-variance`. The combined logistic GLM explains 13.6% of the variance in correlation probability in M1 and 8.6% in M2 (Efron's pseudo R2, cross-validated across cells).
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 122500 $TMPDIR/nb.txt | tail -c 24500
```

**Agent calls Bash**

```bash
head -c 147000 $TMPDIR/nb.txt | tail -c 24500
```

```
k], 'cs')}; pair cross-validation {cv('table1-cs-single-factor-variance', s, [k], kind='pair')['cs'].mean():.2f}; no cross-validation {in_sample(s, [k])[1]:.2f}")
print("other seeds, set (a), mean EV and p reading a:")
for o in SEEDS[1:]: r = singles("table1-cs-single-factor-variance", offset=o); print("   ", [(FACTORS[k], round(float(r[k]['cs'].mean()), 2), round(p_readings(r[k], 'cs')['a'], 4)) for k in (1, 2, 3)])
print("paper, M1: 4.4, 3.2, 8.0")
--- OUT
set (a)
   SF/phase/ori  -14.66 +- 1.93 (median -5.21, SD 27.4); p readings a/b/c 0.017/0.044/0.59; pair cross-validation -1.41; no cross-validation 0.26

--- OUT
   STRF          -14.48 +- 1.92 (median -4.63, SD 27.2); p readings a/b/c 0.0079/0.056/0.59; pair cross-validation -1.98; no cross-validation -0.36
   color          -8.14 +- 1.95 (median 2.54, SD 27.6); p readings a/b/c 0.00057/0.0022/0.77; pair cross-validation 5.92; no cross-validation 7.89

--- OUT
set (b)
   SF/phase/ori  -17.37 +- 2.11 (median -6.57, SD 29.9); p readings a/b/c 0.02/0.057/0.56; pair cross-validation -2.27; no cross-validation -0.64

--- OUT
   STRF          -16.11 +- 2.09 (median -6.00, SD 29.5); p readings a/b/c 0.0098/0.059/0.59; pair cross-validation -1.93; no cross-validation -0.90
   color         -10.42 +- 2.22 (median 0.24, SD 31.4); p readings a/b/c 0.00068/0.0028/0.74; pair cross-validation 6.26; no cross-validation 8.05

[... 329 more lines not kept]
```

```
0,):
        t, big, line = tree(s, o), tree(s, o, 200), []
        for m in ("cp", "cs"):
            up = [(c, big[tuple(sorted(c + (2,)))][m].mean() - big[c][m].mean()) for c in big if 2 not in c]
            gain = {k: [(c, t[tuple(sorted(c + (4,)))][m].mean() - t[c][m].mean(), stats.ttest_ind(t[tuple(sorted(c + (4,)))][m], t[c][m])[1]) for c in t if 4 not in c and len(c) >= k] for k in (2, 3)}
            line.append(f"{m.upper()} STRF raises EV in {sum(x[1] > 0 for x in up)} of {len(up)} (smallest {min(x[1] for x in up):+.2f}); distance raises it at p < 0.05 in {sum(g > 0 and p < .05 for _, g, p in gain[3])} of {len(gain[3])} (three or more factors), {sum(g > 0 and p < .05 for _, g, p in gain[2])} of {len(gain[2])} (two or more)")
        print(f"set ({s}) seed +{o}: " + "; ".join(line))
        if s == "a" and o == 0:
            for m in ("cp", "cs"): print("    EV by number of factors, 200 splits,", m.upper(), {n: (round(min(big[c][m].mean() for c in big if len(c) == n), 1), round(max(big[c][m].mean() for c in big if len(c) == n), 1)) for n in range(1, 6)})
--- OUT
set (a) seed +0: CP STRF raises EV in 15 of 15 (smallest +4.09); distance raises it at p < 0.05 in 0 of 5 (three or more factors), 0 of 11 (two or more); CS STRF raises EV in 9 of 15 (smallest -6.56); distance raises it at p < 0.05 in 0 of 5 (three or more factors), 0 of 11 (two or more)
    EV by number of factors, 200 splits, CP {1: (np.float64(-4.3), np.float64(4.2)), 2: (np.float64(-2.9), np.float64(6.9)), 3: (np.float64(-2.0), np.float64(7.6)), 4: (np.float64(1.7), np.float64(7.4)), 5: (np.float64(6.0), np.float64(6.0))}
    EV by number of factors, 200 splits, CS {1: (np.float64(-29.2), np.float64(-7.8)), 2: (np.float64(-26.3), np.float64(-4.0)), 3: (np.float64(-23.4), np.float64(-0.7)), 4: (np.float64(-16.4), np.float64(-5.1)), 5: (np.float64(-6.8), np.float64(-6.8))}

--- OUT
set (a) seed +1000: CP STRF raises EV in 15 of 15 (smallest +5.07); distance raises it at p < 0.05 in 0 of 5 (thre
[... 304 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 171500 $TMPDIR/nb.txt | tail -c 24500
```

```
6.1), CS  -6.22 +- 1.95 (median 0.69, SD 27.6); five factors on the same splits CP 6.91, CS -11.99
   pair cross-validation: CP 11.90, CS 15.09
paper, M1: CP 12.9 (tolerance 1.29), CS 14.2 (2.0)


##### [148] markdown
**Result: not reproduced in M1.** The three-factor model explains 8.7% of the variance in CP and -3.3% in CS across cells, against 12.9 and 14.2%. It does no worse than the five-factor model on the same splits (7.6 and -8.1%).

##### [149] markdown
## Coefficients of the reduced model (Table 3)

Claim `table3-reduced-betas`. The coefficients of the three-factor model do not differ from those of the five-factor model, except the STRF coefficient for correlation probability.

##### [150] code
paper, tol = np.array([.79, 3.18, 2.96, .48, .28, .73]), np.array([.079, .318, .296, .048, .028, .073])
print("order: SF/phase/ori, STRF, color; paper, M1:", paper)
for s in SETS: beta_table("table3-reduced-betas", s, [1, 2, 3], paper, tol)
for s in SETS:
    for n in (20, 200):
        for o in SEEDS if s == "a" else (0,):
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +171500 $TMPDIR/nb.txt
```

```
of singles and combined: CP -1.0 and 12.6 (p 0.076); CS -6.3 and 5.3 (p 0.013)

--- OUT
 seed +4000: CS model 6.6, shuffled -2.3, p 4.1e-05 | tunings add in 2 of 6, shared splits 3
      distance adds: CP change +0.70 p 0.64 (shared splits -0.20 p 0.41); CS change +2.16 p 0.21 (shared splits +1.56 p 3.6e-05)
      sum of singles and combined: CP -2.5 and 14.5 (p 0.097); CS 4.3 and 1.5 (p 0.57)
== recomputed, +-25 ms, one train

--- OUT
 seed +0: CS model 7.2, shuffled -0.6, p 0.00024 | tunings add in 1 of 6, shared splits 4
      distance adds: CP change +1.08 p 0.6 (shared splits -0.45 p 0.074); CS change +1.83 p 0.29 (shared splits +2.93 p 1.9e-05)
      sum of singles and combined: CP -0.2 and 11.2 (p 0.096); CS -1.5 and 8.6 (p 0.018)

--- OUT
 seed +1000: CS model 9.0, shuffled -3.5, p 1.1e-08 | tunings add in 1 of 6, shared splits 3
      distance adds: CP change -2.44 p 0.28 (shared splits -0.58 p 0.054); CS change +4.31 p 0.015 (shared splits +3.78 p 8.2e-08)
      sum of singles and combined: CP -16.4 and 9.5 (p 0.03); CS -4.1 and 5.9 (p 0.0091)

--- OUT
 seed +2000: CS model 8.2, shuffled -6.0, p 0.00056 | tunings add in 3 of 6, shared splits 4
[... 232 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,330p chu-2014-01.yaml
```

```
schema_version: 3
id: chu-2014-01
datasets:
- archive: crcns
  id: pvc-5
  version: unversioned
  doi: 10.6080/K0J1012K
  relation: primary
paper: doi:10.1016/j.visres.2014.01.008
date: 2026-12-22
entry: chu-2014
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 331,640p chu-2014-01.yaml
```

**Agent calls Bash**

```bash
sed -n 641,914p chu-2014-01.yaml
```

```
- Tested on M1 only. M2 is not in the data set, and the M1 part of the criterion decides.
  - The pair set is open (O1). It is run on all 2278 pairs, on the 2257 without same-channel pairs, and
    on the 2196 the file keeps with Tag = 1. That Tag stands for the paper's exclusions is an assumption,
    as it is not documented.
  - The measured values are those of M1, in the order of the expected values, without those of M2.
- claim: cp-goodness-of-fit
  outcome: not_reproduced
  notebook: reproduce_chu_2014.ipynb
  output: claim:cp-goodness-of-fit
  notes: 'The Hosmer-Lemeshow test rejects the fit in M1: median chi2 31.5 and p = 0.0001 on held-out
    pairs, and chi2 31.2, p = 0.0001 for the fit to all pairs. The paper has chi2 11.38, p = 0.18. In
    18% of splits p is above 0.05. The other pair sets agree, and over five seeds the median p is 2e-05
    to 3e-04. The misfit is at both ends: the lowest tenth of pairs has CP 0.11 where the model gives
    0.05, and the highest 0.57 where it gives 0.49. With significance recomputed under the four readings
    of O6 the fit is rejected as well (median p at most 1.3e-4).'
  deviations:
  - Tested on M1 only. M2 is not in the data set, and the M1 part of the criterion decides.
  - The pair set is open (O1). It is run on all 2278 pairs, on the 2257 without same-channel pairs, and
    on the 2196 the file keeps with Tag = 1. That Tag stands for the paper's exclusions is an assumption,
    as it is not documented.
[... 290 more lines not kept]
```

```
- The pair set is open (O1). It is run on all 2278 pairs, on the 2257 without same-channel pairs, and
    on the 2196 the file keeps with Tag = 1. That Tag stands for the paper's exclusions is an assumption,
    as it is not documented.
  - How a p-value is taken with cross-validation is not defined (O4). Assumed to be the coefficient's
    p-value in the training fits, median over splits. The data description names glmfit, which returns
    that p-value. The z-test of the explained variance is ruled out by Table 1, where 0.8 plus or minus
    0.1% over 200 splits would give p near 0.6 for a factor the paper calls significant (p = 0.02).
  - The four significant pairs with a deposited strength of 0 are left out of the strength models, as
    their log does not exist.
- claim: fig11ef-distance-adds-nothing
  outcome: reproduced
  notebook: reproduce_chu_2014.ipynb
  output: claim:fig11ef-distance-adds-nothing
  seed_sensitive: true
  notes: 'Adding distance to the four other factors changes explained variance by -0.2 points for CP (p
    = 0.91) and -18.2 points for CS (p = 0.078). OD does not raise it either (-0.3 and -19.8 points).
    Leaving distance out never lowers explained variance significantly, in any pair set or seed. With
    two of the other seeds the CP model without distance is significantly better (p = 0.002 and 0.03),
    so the criterion''s p > 0.05 is not met there, though the claim that distance adds nothing is. On
    shared splits the changes are -0.8 and -5.5 points. The test is weak: it would find a contribution
[... 254 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 915,1140p chu-2014-01.yaml
```

```
verifications:
- date: '2026-12-22'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper. The verifier read the archive's file listing and tested
    the helper functions on synthetic data, where it found no code errors. It did not download the data
    or re-run the notebook. Numbers in square brackets in its reasons are cells of that notebook. The
    report is transcripts/chu-2014/verifier-1-report.md.
  results:
  - claim: sample-units-pairs
    agrees: true
    outcome: partially_reproduced
    reason: 68 units and 2278 pairs match, but are read from the authors' own files. 90 clusters have
      ≥500 spikes, against 107 ± 10.7 [18]. Only channels carrying a final unit are deposited, so 90 is
      a lower bound.
    response: No change.
  - claim: double-detections
    agrees: true
    outcome: blocked
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1141,1315p chu-2014-01.yaml
```

```
agrees: true
    outcome: blocked
    reason: No third monkey is deposited.
    response: No change.
  - claim: table1-cp-single-factor-variance
    agrees: true
    outcome: not_reproduced
    reason: No EV is in tolerance (−2.4, 4.2, 0.4, −2.1). The partial clause fails because SF/phase/ori
      does not explain more than distance [73].
    response: No change of outcome. The notebook now repeats this on the recomputed correlations under
      all four readings of O6, and without strengths under 0.0002 and 0.0005 ("Other strengths and significance").
      One of the four readings would give partially reproduced, as the notes say.
  - claim: table1-cs-single-factor-variance
    agrees: true
    outcome: partially_reproduced
    reason: 'All EVs are negative. The three tunings have p = 0.017, 0.008 and 0.0006 under O4a. Under
      O4b, STRF is 0.056, and under O4c none passes [75]. Problem B8: (does not affect a conclusion) *O4a
      adopted, [4].* This is reasonable and stated. The argument against O4c is sound. `table1-cs-single-factor-variance`
      and `model-selection` do differ under O4b.'
    response: No change of outcome. The notebook now repeats this on the recomputed correlations under
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1316,1600p chu-2014-01.yaml
```

**Agent calls Bash**

```bash
sed -n 1,420p chu-2014.yaml
```

```
findings:
- kind: data_missing
  severity: major
  notebook: reproduce_chu_2014.ipynb
  output: finding-contents
  statement: The data set holds one of the paper's monkeys, M1, and one recording block, the 15 min of
    spontaneous activity. M2, the third monkey, and the spikes of every stimulus block (OD, Gabors, checkerboard,
    color patches, temporal frequency, color sensitivity) are absent. The tuning data exist only as pairwise
    similarities. Fourteen of the paper's 54 claims cannot be tested, and the other 40 only in M1.
- kind: other
  about: data
  severity: major
  notebook: reproduce_chu_2014.ipynb
  output: finding-zero-heights
  statement: In M1_CCG.mat 39 pairs have a raw and a corrected correlogram height of exactly 0 and are
    marked as not significant. The deposited spikes of these pairs have 13 to 685 coincidences in the
    peak bin, so the zeros are placeholders and not measurements. All 39 have Tag = 0. Nothing documents
    them, and an analysis of all 2278 pairs takes them as tested pairs without correlation.
- kind: metadata_error
  severity: major
[... 101 more lines not kept]
```

```
# Claims for Chu, Chien & Hung (2014), "Tuning dissimilarity explains short distance decline of
# spontaneous spike correlation in macaque V1", Vision Research 96, 113-132,
# doi:10.1016/j.visres.2014.01.008, on CRCNS data set pvc-5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1016-j.visres.2014.01.008.txt, main text, Methods, tables and legends. Its
# header calls it the version of record; its pages are the publisher's "article in press" proof
# (4 February 2014, 20 pages). The proof's line numbers fall inside the sentences and words broken
# at a line end have lost their hyphen, so quotes are cut with "..." at line ends.
# Not read: the supplementary material (Figs S1 to S3), which is cited but not supplied. The main
# text carries every number used here and the whole Methods; only figs1-temporal-cutoff,
# figs2-evoked-vs-spontaneous, od-third-monkey and part of fig8-layer4-od lean on it, and each says
# so. The first reader could not render the PDF and saw no figure. The check of 2026-12-22 rendered it
# (PyMuPDF) and read Figures 1 to 11; values read off a figure are approximate and are said to be so.
# The data description (paper/pvc-5.data-description.txt) was read only to know what the data set
# is meant to hold; no claim or criterion comes from it.
# Code: the paper links none. It names only the deposit at http://crcns.org/.
# p-values printed as powers of ten (10^-5, 10^-10, 10^-18, 10^-30, and 1.4*e-07 in Figure 6I) have
# a garbled or unusual form in the text, so the checker reports them; they were confirmed by reading.
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 421,860p chu-2014.yaml
```

**Agent calls Bash**

```bash
sed -n 861,1500p chu-2014.yaml
```

```
value: 3.3
    tolerance: 0.33
  - quantity: CP M2 b3 (STRF)
    value: 3.2
    tolerance: 0.32
  - quantity: CS M1 b3 (STRF)
    value: 0.45
    tolerance: 0.045
  - quantity: CS M2 b3 (STRF)
    value: 0.56
    tolerance: 0.056
  - quantity: CP M1 b4 (color)
    value: 3.7
    tolerance: 0.37
  - quantity: CP M2 b4 (color)
    value: 1.8
    tolerance: 0.18
  - quantity: CS M1 b4 (color)
    value: 0.84
    tolerance: 0.084
[... 504 more lines not kept]
```

```
- id: fig8-layer4-od
  statement: In layer 4, the number of significant pairs, CP and CS are dominated by contralateral
    input (contra-contra and contra-binocular pairs), so that OD matters for spike correlation there.
  source: Results 3.4; Figure 8B, 8G and 8L; Discussion 4.2, paragraph 2
  quote: When we analyzed only ... layer 4 (both cells within layer 4), OD was clearly a factor for
    the ... number of significant pairs (Fig. 8B), CP (Fig. 8G), and CS (Fig. 8L).
  criterion: As fig8-od-pair-types, for pairs with both cells at depths 1.0 and 1.2 mm, layer 4 in
    the Figure 8 legend. No test is given. Reproduced when contra-contra and contra-binocular are
    the two pairings with the highest count of significant pairs, the highest CP and the highest
    mean CS; partially reproduced for one or two of the three measures. The paper says that a third
    monkey confirms this (Figure S3, not supplied).
- id: fig8-color-pairs
  statement: Gray-gray pairs give the most significant pairs because color-insensitive cells are
    prevalent, but CP is higher for color-color pairs; the pattern is similar in layer 4.
  source: Results 3.4, paragraph 2; Figure 8C, 8D, 8H, 8I, 8M and 8N
  quote: The prevalence of color-insensitive ... cells explains the ... higher number of significant
    pairs for gray–gray interactions ... CP is higher for color–color pairs (Fig. 8H)
  criterion: Color sensitivity from the contrast ratio of responses to achromatic and
    isoluminant drifting gratings, a block tested in one monkey only (Figure 8 legend). The
    limit between color and gray cells is not given; Figure 8 plots a 10 by 10 grid of the ratio
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cat pvc5.py paper/pvc-5.data-description.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import yaml,json,re,collections
A=yaml.safe_load(open('chu-2014-01.yaml'));C=yaml.safe_load(open('chu-2014.yaml'))
nb=json.load(open('reproduce_chu_2014.ipynb'))
O=A['outcomes'];ids=[c['id'] for c in C['claims']]
print(len(ids),len(O),[o['claim'] for o in O]==ids,collections.Counter(o['outcome'] for o in O))
print('assumed',[o['claim'] for o in O if o.get('assumed')]);print('seed',[o['claim'] for o in O if o.get('seed_sensitive')])
lab={'reproduced':'Reproduced','partially_reproduced':'Partially reproduced','not_reproduced':'Not reproduced','blocked':'Blocked: data missing'}
S=''.join(nb['cells'][160]['source']);R=open('README.md').read()
txt={i:''.join(c['source']) for i,c in enumerate(nb['cells'])}
for o in O:
    t=lab[o['outcome']]+(', rests on an assumption' if o.get('assumed') else '')+(', changes with the seed' if o.get('seed_sensitive') else '')
    row=f"| `{o['claim']}` | {t} |"
    if row not in S or row not in R: print('ROW',row)
tags={}
for i,c in enumerate(nb['cells']):
    for t in [c.get('id')]+c['metadata'].get('tags',[])+[c['metadata'].get('name')]:
        if t: tags.setdefault(t,[]).append(i)
print({k:v for k,v in tags.items() if not re.fullmatch('[0-9a-f]{8}',k)})
for f in A['findings']: print(f.get('severity'),f['kind'],f.get('output'),tags.get(f.get('output')),f.get('versions'),f.get('fixed_in'), f['statement'][:50])
rep=open('round-1-report.md').read()
norm=lambda s:re.sub(r'\s+',' ',s)
rows={m[0]:m for m in re.findall(r'^\| ([\w-]+) \| ([\w ()]+) \| (.*) \|$',rep,re.M)}
V=A['verifications'][0]['results'];print(len(V),len(rows))
B=re.split(r'\n(?=\d+\. \*\*\[)',rep[rep.index('## B.'):rep.index('**Helper tests')])
Bt={int(b.split('.')[0]):norm(b) for b in B[1:]}
for v in V:
    m=rows[v['claim']];r=norm(v['reason']);k=r.find(' Problem B')
    base=r if k<0 else r[:k]
    if base!=norm(m[2]) or not m[1].startswith(v['outcome']): print('DIFF',v['claim'],m[1],v['outcome'],'\n ',base,'\n ',m[2])
    if k>=0:
        n=int(re.match(r' Problem B(\d+)',r[k:])[1]); body=re.sub(r'^ Problem B\d+: \([^)]*\) ','',r[k:])
        src=re.sub(r'^\d+\. \*\*\[[^\]]*\]\*\* ','',Bt[n]); src=re.sub(r' - ',' ',src)
        print(v['claim'],'B',n,re.sub(r' - ',' ',body).strip()==src.strip())
    o=[x for x in O if x['claim']==v['claim']][0]
    if o['outcome']!=v['outcome']: print('OUTCOME now differs',v['claim'],o['outcome'],v['outcome'],v['agrees'])
E
python3 -I $TMPDIR/c.py
```

```
54 54 True Counter({'reproduced': 15, 'blocked': 14, 'partially_reproduced': 13, 'not_reproduced': 12})
assumed ['fig1de-od-depth', 'fig6hi-raw-peak-declines', 'fig6lm-cs-weak-decline', 'fig8-od-pair-types', 'fig8-layer4-od', 'fig8-depth', 'table1-od-non-significant', 'table1-cs-single-factor-variance', 'cv-distance-single-factor', 'vertical-diagonal-distance', 'table3-reduced-betas']
seed ['table1-best-predictors', 'fig11ef-distance-adds-nothing', 'fig11ef-tunings-add', 'fig11ad-order-of-factors', 'table3-reduced-betas']
{'c000': [0], 'c001': [1], 'c002': [2], 'c003': [3], 'sanity': [3], 'rev1-01': [4], 'rev1-02': [5], 'check-unit-positions': [5], 'c004': [6], 'c005': [7], 'c006': [8], 'finding-contents': [8], 'c007': [9], 'finding-stimulus': [9], 'c008': [10], 'finding-isi': [10], 'c009': [11], 'finding-tag': [11], 'c010': [12], 'finding-zero-heights': [12], 'c011': [13], 'finding-missing-channel': [13], 'c012': [14], 'finding-values-differ': [14], 'c013': [15], 'c014': [16], 'c015': [17], 'finding-heights': [17], 'rev1-03': [18], 'finding-small-strengths': [18], 'c016': [19], 'c017': [20], 'c018': [21], 'claim:sample-units-pairs': [21], 'c019': [22], 'c020': [23], 'c021': [24], 'claim:fig1f-od-similarity-skew': [24], 'c022': [25], 'c023': [26], 'c024': [27], 'claim:fig2g-3g-4h-unimodal-similarities': [27], 'c025': [28], 'c026': [29], 'c027': [30], 'claim:fig5-similarity-declines-with-distance': [30], 'c028': [31], 'c029': [32], 'c030': [33], 'claim:table3-similarity-scores': [33], 'c031': [34], 'c032': [35], 'c033': [36], 'claim:fig10ab-factor-correlations': [36], 'c034': [37], 'c035': [38], 'c036': [39], 'c037': [40], 'c038': [41], 'claim:fig1de-od-depth': [41], 'c039': [42], 'c040': [43], 'c041': [44], 'c042': [45], 'claim:fig8-od-pair-types': [45], 'c043': [46], 'c044': [47], 'c045': [48], 'claim:fig8-layer4-od': [48], 'c046': [49], 'c047': [50], 'c048': [51], 'c049': [52], 'claim:firing-rates': [52], 'c050': [53], 'c051': [54], 'c052': [55], 'claim:fig7-signi
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; T=10.1016-j.visres.2014.01.008.txt; grep -n -i -E "contra.?.?binoc|many significant|non-signif|upon cross|p > 0.2|5%|2\.5 ms|natural log|log scale|log-trans|logarithm|log spike|double detec|multiple detec|same channel|same electrode|jitter|smooth" $T | head -90; grep -n -A14 "3.4\. " $T | head -80; python3 -c "import fitz;print(fitz.__doc__)"; which pdftoppm mutool gs
```

```
Exit code 1
435:manually resorted all spike clusters (‘units’) if over 5% of interspike
437:intervals were <2.5 ms. Manual sorting was done by adjusting the
447:the temperature until less than 5% of interspike intervals were
449:<2.5 ms.
479:Multiple detection of the same unit across different channels
485:were excluded as possible cases of multiple detection because they
854:collisions (missing spike correlation on the same channel because
860:the same channel.
923:50 ms by using the jitter method (Smith & Kohn, 2008). This jitter
939:times via the jitter method and defined the significance threshold
941:(‘95%ile jitter predictor’) as the maximum (per bin) of the 2020
961:relation strength’ as the height of the jitter-corrected correlogram
963:(i.e. CCH minus the 50%ile of the jitter predictor), also in the
1152:icant (exceeding the 95%ile of the explained variance of the
1335:smoothing window of 15 pairs (dotted lines) to the binary data.
1337:For correlation strength (the jitter-subtracted correlogram peak
1339:height of significantly correlated pairs), we used a logarithmic
1343:was normally distributed after logarithmic transformation (as ver
1436:The likelihood (L) for logarithmic regression is as follows:
[... 62 more lines not kept]
```

**Agent**

Every stated outcome and round-1 reason is mechanically consistent so far. Next I'm checking the paper passages that the revised assumptions rest on.

**Agent calls Bash**

```bash
cd paper; T=10.1016-j.visres.2014.01.008.txt; for r in 470,490 850,862 1335,1345 1925,1992 2008,2070 2590,2620 2800,2842 2915,2950 3035,3060 ; do echo "== $r"; sed -n ${r}p $T | grep -vE '^[0-9]+$|^$'; done
```

```
== 470,490
choosing the waveforms that had the highest correlation. Because
typically each channel only had 1 or 2 significant waveforms and
the match correlations were very high (r > 0.97, vs. �0.62 for
non-match), the matching was not difficult.
Multiple detection of the same unit across different channels
was tested via cross-correlation analysis with 1 ms histogram bins
(Hung, Ramsden, & Roe, 2007). Of 3503 pairs tested, 101 (2.8%)
were excluded as possible cases of multiple detection because they
had narrow 1 ms peaks, defined by B0 > (B1 + B�1) and B0 > 0.05,
where B0 is the height of the bin (in units of coincidences per spike
== 850,862
spontaneous activity were measured in a separate recording block
prior to measuring tuning properties. To avoid bias from spike
collisions (missing spike correlation on the same channel because
they occur too closely or are overlapping in time), we only ana
lyzed pairs recorded from different channels, not pairs sorted from
the same channel.
The ‘raw’ cross correlation histogram (CCH) was defined as
== 1335,1345
[... 173 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.visres.2014.01.008.pdf",
 "pages": "9-11"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verifier report, round 2: Chu, Chien & Hung (2014) on CRCNS pvc-5

"[n]" is a cell index of the current notebook. The claims file and the record both hold 54 claims, in the same order. The record has 15 reproduced, 13 partially reproduced, 12 not reproduced and 14 blocked. I did not download the data or re-run the notebook.

## 1. Outcomes and assumptions

**I agree with all 54 stated outcomes, for M1 only.** The five where I disagreed in round 1:

| Claim | Now | My view |
|---|---|---|
| `fig6hi-raw-peak-declines` | partially_reproduced | Agree. |
| `fig6lm-cs-weak-decline` | partially_reproduced | Agree. The log result turns on the smallest strengths (p = 0.17, or 0.034 without those under 0.0002) [64]. |
| `table1-od-non-significant` | reproduced | Agree. The 3.5.4 quote is in the paper and supports the cross-validated test. |
| `firing-rates` | reproduced | Agree, if the protocol rule is as the record quotes it. `docs/protocol.md` was not among my materials. Only reading (b) matches, and its unit set is incomplete. |
| `fig8-od-pair-types` | partially_reproduced | I withdraw my not_reproduced. One of the two parts holds in every configuration [45]. |

**Claims file.** `fig8-od-pair-types` still misreads the paper. The paper says "many significant pairs are contra–contra"; the criterion asks for "the most". The record reports this and does not correct it.

**Assumptions (`assumed: true`, 11 claims).** All are stated, and all are reasonable.
- *OD sign* (`fig1de-od-depth`, `fig8-od-pair-types`, `fig8-layer4-od`): now has independent support from Figure 1D, r = +0.86 against −0.86 [41].
- *O4(a) p-values* (`table1-cs-single-factor-variance`, `cv-distance-single-factor`, `vertical-diagonal-distance`): the argument against O4(c) is sound.
- *Cross-validated test* (`table1-od-non-significant`): sound.
- *All pairs as the pair set* (`fig8-depth`): sound, and shown to matter.
- *20 fits* (`table3-reduced-betas`): sound.
- *Mixed variants count as partial* (`fig6hi-raw-peak-declines`) and *log and raw strength equally supported* (`fig6lm-cs-weak-decline`): both are judgement calls, stated as such.

**Missing or uneven marking.**
- `model-selection-three-factors` is not marked, and its notes omit a reading. Under O4(b), CP ends with STRF and color only, and CS with color only [141]. No model then ends with the three tunings, so the outcome would be not_reproduced. The finding on undefined p-values also omits this claim from its list of affected outcomes.
- `firing-rates` and `color-strongest-predictor` depend on the reading chosen but are not marked.
- "One matching reading is enough" is applied to `firing-rates` but not to `fig6lm-cs-weak-decline`, where the untransformed reading alone would give reproduced. The record should say why.

## 2. Sentences against the outputs

The outcome tables in [160] and the README match the record in all 54 rows, and the totals are right. The printed numbers support the "**Result:" conclusions, except as listed here.

**Not supported, or overstated**

1. **[160], Summary:** "It stays below the paper's with recomputed correlations and without the smallest strengths, though it is then positive for strength."
   - Without strengths under 0.0002 it is −1.41% [153]. It is positive only with the 0.0005 cut or recomputed strengths.
2. **[160], Summary:** "an outcome that depends on the choice is marked as resting on an assumption."
   - Not true of `firing-rates` [52], `color-strongest-predictor` [108] or `model-selection-three-factors` [141].
3. **[160], Summary:** "The claims that rest on differences in that measure fail with it."
   - Too general. `fig11ef-distance-adds-nothing` rests on such a difference and is reproduced. `fig11ad-order-of-factors` is partial.
4. **[124]:** "This holds for the deposited correlations only."
   - The deposited values are not uniform either. Without strengths under 0.0005, the likelihood ratio test finds distance for CS (p = 0.031), and model selection keeps it [153]. The paper's own test still finds nothing at any of the five seeds [154]. The `fig11ef-distance-adds-nothing` notes, the Summary and the README omit this.
5. **[139] and notes of `vertical-diagonal-distance`:** "Neither predicts strength (p 0.18 or higher)."
   - True only of the training-fit p-values. The fit to all pairs gives p = 0.031 for diagonal distance alone and 0.051 to 0.058 for vertical [138].
   - "Four other seeds … agree" was checked only for vertical distance alone and CP.
6. **[157], row `table3-reduced-model-variance`:** "not reproduced", with no qualification.
   - With "window, both" the CP value is 12.3% [153], inside 12.9 ± 1.29. CS still fails (4.8%), so the outcome need not change. The table and the notes should say so.
7. **Notes of `fig6hi-raw-peak-declines`:** "The effect has the paper's sign and size throughout."
   - The sign holds. The size does not: r = −0.049 in set (c), and −0.039 for the file's raw peak over the 428 pairs [58]. Both are outside −0.1 ± 0.05.
8. **Notes of `fig7-significant-fraction`:** "only plus or minus 25 ms in one train on different channels (443) is within the tolerance."
   - The same reading restricted to Tag = 1 gives 442, also within [55].
9. **Notes of `table1-cp-single-factor-variance`:** "The order of SF/phase/orientation and distance is the same in all pair sets and over five seeds."
   - True in [99]. In [105], at another claim's seed, sets (b) and (c) put SF/phase/orientation above distance, which would meet the partial rule. The margin in set (b) is 0.03 points. Set (a) is stable over all seeds shown.
10. **README:** "correlogram peaks match each unit to a sorted cluster on its channel."
    - This holds for 67 of 68 units; the unit on channel 127 has none [3].
11. **[0]:** "The MD5 sum of the file read is that of `crcns-pvc5.zip`".
    - [1] prints the published checksums only. No MD5 of the file read is computed.

**My round-1 reasons.** All 54 are given in my own words. The table reasons match my report exactly, and problems B1 to B11 are each attached in full to one claim. The record does not carry my section C, "Could not check".

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, log strength | Resolved. Both transforms are judged. |
| B2, deposited against recomputed values | Resolved as a check. Most model claims are rerun under all four O6 readings [153, 154, 156]. |
| B3, very small strengths | Resolved. They do drive the negative CS values, and this is now a finding [18]. |
| B4, OD sign | Resolved [41]. |
| B5, criterion wording | Open. Referred to a reader. |
| B6, power | Resolved. The conclusion says the CS test says little. |
| B7, seed dependence | Resolved for `fig11ef-tunings-add`: 5 or more of 6 occurs in 0 of 100 redraws [156]. The other affected claims are flagged. |
| B8, O4(a) | Partly resolved. The effect of O4(b) on model selection is not stated. |
| B9, `Tag = 0` | Resolved. Stated as an assumption. |
| B10, unit match | Resolved. Stated as inferred. |
| B11, train jittered | Resolved. Now stated in [15] and as a deviation. |
| C, unit placement | Resolved. Of eight placements, only the one used fits the spike files [5]. |
| C, STRF similarity definition, supplement, M2 | Cannot be resolved from the deposit. |

**What remains that bears on a conclusion**

- **The main claim depends on whose correlations are used.** With recomputed values, distance adds to CS on shared splits at every seed. The paper's test finds it in 15 to 30 of 100 redraws, and the likelihood ratio test finds it for both CP and CS [153, 154, 156]. The record, Summary and README say this openly. The result without strengths under 0.0005 should be added (item 4).
- **Several outcomes would change with recomputed values:** `cs-shuffled-near-chance`, `table1-cs-single-factor-variance`, `table1-best-predictors`, `cv-distance-single-factor`, `model-selection-three-factors` and `table2-likelihood-ratio`. `table1-cp-single-factor-variance` would change under one reading. These are disclosed in [157] and the notes. Keeping the authors' values as primary is reasonable.
- **Six model claims were not repeated on recomputed values,** as [157] says. They include `vertical-diagonal-distance` and `distance-equal-sampling`, which bear on the role of distance.
- **The wording of the `fig8-od-pair-types` criterion** is still open.
- **The Figure 6L axis limit (about 0.0002)** motivates one cut-off. I could not render the PDF this round, so I did not check it.

## 4. Critical findings

**No finding is rated `critical`.** Of the 16 findings, six are major, four are minor and six carry no severity. None gives `versions` or `fixed_in`.

I would not raise any to critical. The two nearest candidates are correctly `major`:
- **Finding 2, 39 zero heights [12]:** the output shows what it states. The zeros are visible in the values, and all 39 pairs have Tag = 0.
- **Finding 16, 31 significant pairs with very small heights [18]:** the output shows what it states, including at most 2 of 31 significant when recomputed. The problem can be seen by comparing the file's own variables.

## End of run

26 turns, 2 minutes, $2.19 at API prices, result: success.
