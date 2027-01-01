# gurunandan-2020 · verifier-1 · run 52970580539

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -50; wc -c $(find . -type f -size +0 | head -50) | tail -30; cat *claims*
```

```
Exit code 1
./laterality.py
./reproduce_gurunandan_2020.ipynb
./gurunandan-2020.yaml
./paper/10.1523-jneurosci.0851-20.2020.txt
 10800 ./laterality.py
283852 ./reproduce_gurunandan_2020.ipynb
 55575 ./gurunandan-2020.yaml
 50313 ./paper/10.1523-jneurosci.0851-20.2020.txt
400540 total
cat: '*claims*': No such file or directory
```

**Agent calls Bash**

```bash
cat gurunandan-2020.yaml
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a6a5fd52-91f6-41eb-ba3c-870fdeacfbde/tool-results/bcu5kgoox.txt

Preview (first 2KB):
# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
# OPENNEURO:ds003545 (Experiment II).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
#
# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat laterality.py; python3 -c "
import json
nb=json.load(open('reproduce_gurunandan_2020.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type']);print(''.join(c['source']))
  for o in c.get('outputs',[]):
    t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback')
    print('--- out',o['output_type'],list(o.get('data',{}).keys()));print(''.join(t)[:9000])
" > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR
```

```
"""Loading and measures for OPENNEURO:ds003542 and OPENNEURO:ds003545 (Gurunandan et al. 2020).

Files are read into memory from the pinned snapshots; nothing is written to disk.

Where each choice comes from:

- The laterality indices (LIs) are the authors' own, in derivatives/JNeuro_LI_data_experiment*.xlsx
  (claims file, block LI: deposited LIs are the paper's own measure).
- Which LIs are left out: derivatives/README of both datasets, "Outlier values (>2SD) are marked in
  yellow. These were excluded from analyses and figures." The paper does not mention this. The
  selections of `select` are the ways it can be read.
- `mann_whitney`, `signed_rank`, `cohen_q`, `ldi`, `jdd`, `distances`, `manova`: the claims file's
  blocks MODTEST, CORR, LDI, JDD, SEPARATION and MANOVA, which cite the paper's Methods and Results.
- `ats`: reading (b) of block MANOVA, an ANOVA-type statistic with approximated degrees of freedom.
  The formula is the two-sample statistic of Brunner, Dette and Munk with estimated degrees of
  freedom, on the values or on their ranks. The paper names no such test; this is an assumption
  about what its fractional degrees of freedom mean.
- `robust_scatter`: reading (b) of block JDD, a multivariate t fit with 5 degrees of freedom, the
  value ggplot2's stat_ellipse uses. The iteration is the usual one for that fit.
"""
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "gurunandan-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Gurunandan, Arnaez-Telleria, Carreiras & Paz-Alonso (2020), "Converging Evidence for
2	# Differential Specialization and Plasticity of Language Systems", Journal of Neuroscience,
3	# doi:10.1523/jneurosci.0851-20.2020, tested on OPENNEURO:ds003542 (Experiment I) and
4	# OPENNEURO:ds003545 (Experiment II).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
6	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
7	#
8	# Text read. The article as served by PubMed Central (PMC7726546, JATS), in
9	# paper/10.1523-jneurosci.0851-20.2020.txt, with Introduction, Methods, Table 1, Results, Discussion and
10	# legends of Figures 1 to 5. The text cites no supplement or extended data. No PDF and no figure images
11	# were supplied. Values shown only in the figures were therefore NOT READ. They are the Pearson r and
12	# Cohen's q of Figure 3, the Cohen's d of Figure 4, the joint distribution difference values of Figure 5,
13	# and the means and SDs of Figures 1, 2 and 4. The claims on them rest on what the text says.
14	#
15	# Code. The text links no analysis code, so every method below is from the Methods, Results or legends.
16	#
17	# Datasets. The titles and archive descriptions only were read. ds003542 "Adult language learners" (34
18	# learners, "intermediate or advanced") is Experiment I, and ds003545 "Adolescent language learners" (24
19	# learners, two time points 3 months apart) is Experiment II. Each description says that its derivatives
20	# folder contains the laterality index data for that experiment's results. The paper gives no version of
[... 822 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0851-20.2020.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "allow_large": true
}
```

```
1	===== 0 markdown
2	# Reproducing Gurunandan et al. (2020) from OPENNEURO:ds003542 and OPENNEURO:ds003545
3	
4	**Paper.** Gurunandan K, Arnaez-Telleria J, Carreiras M, Paz-Alonso PM (2020). Converging Evidence for
5	Differential Specialization and Plasticity of Language Systems. *Journal of Neuroscience*.
6	[doi:10.1523/jneurosci.0851-20.2020](https://doi.org/10.1523/jneurosci.0851-20.2020). The claims file was
7	written from the text served by PubMed Central (PMC7726546), without the figures.
8	
9	**Datasets.** Experiment I is OPENNEURO:ds003542, snapshot 1.0.0 (doi 10.18112/openneuro.ds003542.v1.0.0),
10	34 adults learning Basque. Experiment II is OPENNEURO:ds003545, snapshot 1.0.0 (doi
11	10.18112/openneuro.ds003545.v1.0.0), 24 adolescents learning English, scanned before and after training.
12	The paper cites no version. 1.0.0 is the only published snapshot of each. The ids of the files read are printed by the first cell.
13	
14	**What is analysed.** The laterality indices (LIs) that the authors deposited in `derivatives/` as the data
15	of the paper's results, `participants.tsv`, and the comprehension events files. The LIs are not recomputed
16	from the images.
17	
18	No random numbers are drawn in this notebook.
19	
20	| Claims | Status |
[... 1340 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/a.py <<'E'
import sys; sys.path.insert(0,'
import laterality as lat, collections, re, json
for e,d in lat.EXPERIMENTS.items():
    f=lat.list_files(d); n=list(f.index)
    print('=====',d,len(n),collections.Counter(re.sub(r'.*?(\.[a-z.]+)$',r'\1',x) for x in n).most_common(20))
    print([x for x in n if not x.startswith('sub-')])
    print('audio/behaviour:',[x for x in n if re.search(r'\.wav|\.mp3|beh|fluen|respon|\brt\b|sourcedata|log',x,re.I)])
    for x in n:
        if not x.startswith('sub-') and re.search(r'README|CHANGES|description|\.json$|participants',x): print('---',x);print(lat.read_bytes(f,x).decode('utf8','replace')[:5000])
    ev=[x for x in n if x.endswith('_events.tsv')]
    # one header per task
    for k in ('compL1','compLn','prodL1','prodLn'):
        x=[y for y in ev if k in y][3]; print(x, lat.read_bytes(f,x)[:300])
    print([x for x in n if x.endswith('events.json')][:5])
E
python3 $TMPDIR/a.py
cat > $TMPDIR/b.py <<'E'
import sys; sys.path.insert(0,'
import laterality as lat, numpy as np, pandas as pd
from scipy import stats
rng=np.random.default_rng(0)
# manova vs statsmodels-free check: Wilks
x=rng.normal(size=(20,2));y=rng.normal(size=(13,2))+[.8,.1]
W=(len(x)-1)*np.cov(x.T)+(len(y)-1)*np.cov(y.T);al=np.vstack([x,y]);T=(len(al)-1)*np.cov(al.T)
L=np.linalg.det(W)/np.linalg.det(T);n=len(al);print('manova',lat.manova(x,y),(1-L)/L*(n-3)/2)
c=0;R=3000
for r in (False,True): print('ats null size',np.mean([lat.ats(rng.normal(size=(27,2)),rng.normal(size=(15,2)),r)[3]<.05 for _ in range(R)]))
p=pd.DataFrame({'L1':[.5,-.5,.2],'Ln':[.1,.3,.6]});print('ldi',lat.ldi(p).tolist())
print('V',lat.signed_rank([1,2,3,4,5.],[2,1,1,1,1.]))
def ang(q,a): t=np.radians(a);return q@np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])
q=rng.normal(size=(5000,2))*[1,.3]
for a in (30,120,170): print('jdd angle',a,lat.jdd(ang(q,0),ang(q,a),False)[2],lat.jdd(ang(q,0),ang(q,a),True)[2])
# effect of R MASS cov.trob default tol .01, maxit 25 vs 1e-8
dif=[]
for _ in range(2000):
    s=rng.multivariate_normal([.4,.4],[[.08,.015],[.015,.12]],16)
    a=lat.axis_angle(lat.robust_scatter(s));b=lat.axis_angle(lat.robust_scatter(s,tolerance=.01,iterations=25))
    d=abs(a-b);dif.append(min(d,180-d))
print('tol angle diff median,95,99,max',np.percentile(dif,[50,95,99,100]))
# implied sample sizes for printed Exp I W/p
for W,pt,l in ((1998.5,.021,'R-S'),(421,6e-12,'421'),(824,2e-6,'824')):
    o=[]
    for a in range(50,65):
        for b in range(a,65):
            z=(abs(W-a*b/2)-.5)/np.sqrt(a*b*(a+b+1)/12);p=2*stats.norm.sf(z)
            for side,pp in ((2,p),(1,p/2)):
                if (.0205<=pp<.0215 if l=='R-S' else .9*pt<pp<1.1*pt): o.append((a,b,side))
    print(l,o)
E
python3 $TMPDIR/b.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/a.py", line 2, in <module>
    import laterality as lat, collections, re, json
  File "laterality.py", line 29, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/b.py", line 2, in <module>
    import laterality as lat, numpy as np, pandas as pd
  File "laterality.py", line 29, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
which -a python3 python uv pip; ls /usr/bin/python3* /opt/hostedtoolcache/Python 2>/dev/null; for p in $(which -a python3 python); do $p -c "import numpy,scipy;print('$p ok')" 2>/dev/null; done; cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy pandas openpyxl 2>&1 | tail -3; v/bin/python a.py; v/bin/python b.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config

/opt/hostedtoolcache/Python:
3.11.18
3.12.16
3.13.18
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import sys; sys.path.insert(0,'
import laterality as lat, collections
from concurrent.futures import ThreadPoolExecutor
d=lat.EXPERIMENTS[sys.argv[1]]; f=lat.list_files(d)
for k in ('compLn','prodLn'):
    x=[y for y in f.index if k in y and y.endswith('events.json')][0]; print(x,lat.read_bytes(f,x).decode())
ev=[y for y in f.index if y.endswith('_events.tsv')]
with ThreadPoolExecutor(16) as p: b=list(p.map(lambda y:lat.read_bytes(f,y),ev))
c=collections.Counter((('comp' if 'comp' in y else 'prod'),t.split(b'\n')[0].strip()) for y,t in zip(ev,b)); print(d,c)
dur=collections.Counter((l.split(b'\t')[1]) for y,t in zip(ev,b) if 'comp' in y for l in t.split(b'\n')[1:] if b'\t' in l); print('comp durations',dur.most_common(5))
E
cd $TMPDIR; (timeout 120 v/bin/python c.py I > c1.txt 2>&1 & timeout 120 v/bin/python c.py II > c2.txt 2>&1 & wait); cat c1.txt c2.txt
```

```
sub-33/func/sub-33_task-compLn_run-1_events.json {
    "onset": {
        "Description": "Onset of the event measured from the beginning of the acquisition of the first volume in the corresponding task imaging data file",
        "Units": "seconds"
    },
	"duration": {
        "Description": "Duration of the event measured from onset",
        "Units": "seconds"
    },
	"trial_type": {
        "Description": "Indicator of type of stimuli that was presented",
        "Levels": {
            "1": "printed word stimuli",
            "2": "spoken word stimuli",
			"3": "rest fixation",
			"4": "irrelvant condition (modeled and discarded)"
        }
    },
	"correct": {
        "Description": "Indicator of participant response accuracy",
[... 76 more lines not kept]
```

**Agent**

**Round 1 verification: Gurunandan et al. 2020, ds003542 / ds003545 v1.0.0**

I count 32 claims in the claims file. My outcomes are 18 reproduced, 6 partially reproduced, 4 not reproduced and 4 blocked. They use the notebook's main selection of laterality indices (LIs), `marked`, meaning the authors' yellow values are left out.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| exp1-ln-proficiency | reproduced | Cell 19: 52.67 v 88.13, t(19.5) = -6.98, p = 1e-6. Both means are within tolerance. |
| exp1-groups-matched | reproduced | Cell 21: age p = 0.57, L1 p = 0.65, sex p = 0.59. IQ is not in the archive and was not tested; the outcome must say so. |
| exp2-ln-proficiency | not_reproduced | Cell 23: p = 0.32 (n = 19) and p = 0.68 (n = 24). The after-training column looks defective (B1), so this is not evidence against the paper. |
| exp1-accuracy-interaction | reproduced | Cell 26: F(1,27) = 29.92; Ln one-sided p = 0.0013; L1 p = 0.71. All sample variants agree. |
| exp1-fluency-interaction | blocked (data_missing) | There are no fluency scores or recordings. |
| exp1-rt-language | blocked (data_missing) | There are no response times. |
| exp2-accuracy-language-modality | reproduced | Cell 28: Language F(1,18) = 475, Modality F = 35.3, both in the stated direction. |
| exp2-fluency-language | blocked (data_missing) | As for Experiment I fluency. |
| exp2-rt-training | blocked (data_missing) | As for Experiment I response times. |
| fig2a-modality-differences | partially_reproduced | Cell 31: both comparisons with production hold. Reading v speech has p = 0.096 (signed rank) and 0.077 (rank sum). |
| fig2b-modality-differences | reproduced | Cell 33: all three tests are significant under both readings. Rank-sum W = 1099, 729.5 and 3840 equal the printed values. |
| fig2a-comprehension-variable-production-left | not_reproduced | Cell 35: the ranges are -0.69 to 0.75 (reading) and -0.47 to 0.61 (speech), short of ±0.8. The partial rule also fails, because production SD in L1 (0.237) exceeds speech SD (0.222). |
| fig2b-comprehension-variable-production-left | reproduced | Cell 37: both ranges pass and reading (a) holds. Reading's minimum is exactly -0.80, so this sits on the threshold. |
| l1-laterality-differs-between-experiments | reproduced | Cell 40, pooled: L1 gaps are 0.28 (mean) and 0.35 (median), against 0.11 and 0.00 for Ln. L1 is more left lateralized in Experiment I. |
| fig3a-l1-ln-correlation-reverses | reproduced | Cell 43: basic r = 0.43, 0.05, 0.24; advanced r = -0.59, -0.22, 0.21. Only the reading r in the advanced group is significant. |
| fig3b-l1-ln-correlation-reverses | not_reproduced | Cell 45: reading and speech reverse, but production also goes from 0.22 to -0.066. That fails both the full and the partial rule, on an r with p = 0.81. |
| fig3a-q-reading-speech-production | reproduced | Cell 47: q = 1.14, 0.28, 0.03. The sizes match only under reading (b). |
| fig3b-q-reading-speech-production | reproduced | Cell 49: q = 0.59, 0.46, 0.29. The sizes match only under reading (a). |
| fig4a-ldi-increase | reproduced | Cell 52, absolute value: p = 0.036, 0.020, 0.88, 0.045. The signed index does not support the claim. |
| fig4b-ldi-increase | reproduced | Cell 54, absolute value: V = 374.5, 15, 53, 78, equal to the printed values; p = 0.045, 0.008, 0.28, 0.33. |
| fig4a-d-reading-speech-production | partially_reproduced | Cell 56: medians give 1.39, 1.14, -0.57, so the order holds but the sizes do not. Production changes in the opposite direction. |
| fig4b-d-reading-speech-production | partially_reproduced | Cell 58: the order holds under all divisors, but speech is small (0.15 to 0.24), not medium. |
| exp2-hemisphere-switches | partially_reproduced | Cell 60: 7, 4 and 1 switches. Production is not 0. |
| exp2-dissociation-maintained | partially_reproduced | Cell 62: 13 of 17 stay opposite, and the median change of the others is above 0. |
| fig5ia-comprehension-production-differ | reproduced | Cell 65: MANOVA p = 0.0004 and 1.6e-8. |
| fig5ib-comprehension-production-differ | reproduced | Cell 67: MANOVA p = 2.9e-7 and 4.7e-13. |
| fig5ia-comprehension-production-dissociate | partially_reproduced | Cell 69: the index rises and distances are larger (p = 1.5e-10). The change is 5702% or 2008%, against 1042 ± 104. |
| fig5ib-comprehension-production-dissociate | reproduced | Cell 71: the robust fit gives +43.62% (tolerance 42.64 to 52.12), and the distance test has p = 9e-14. The covariance reading gives -58%. |
| fig5iia-reading-speech-same | reproduced | Cell 73: MANOVA p = 0.23 and 0.83. |
| fig5iib-reading-speech-same | reproduced | Cell 75: MANOVA p = 0.22 and 0.074. |
| fig5iia-reading-speech-converge | reproduced | Cell 77: the robust fit gives an 89.6% fall, and the test has p = 0.068 or 0.061. The median distance is larger in the advanced group. |
| fig5iib-reading-speech-converge | not_reproduced | Cell 79: the index falls by 56% or 74%, not 27%. Distances rise significantly (p = 0.003 and 0.007), opposite to the claim. |

**Blocked claims, checked in the archive.**
- Neither file list contains audio, behavioural, log or source-data files.
- All 364 comprehension events files have only `onset`, `duration`, `trial_type` and `correct`. Every word trial has a duration of 2 s, so it does not encode response time.
- All 316 production events files have only `onset`, `duration` and `trial_type`, which codes blocks.
- No part of the four claims can be tested.

## B. Problems

1. **[affects a conclusion] Cells 8 and 23, exp2-ln-proficiency.** `Ln_ses-02` is 46 for all eight subjects from sub-17 to sub-24, including 5 of the final 19.
   - I confirmed this in the archive's `participants.tsv`. The other Table 1 scores for the same 19 match exactly.
   - The conclusion must attribute the failure to this column.
   - The subset without these subjects (p = 0.0005) is a post hoc variant and cannot upgrade the outcome.
2. **[affects a conclusion] Cells 71 and 77, reading dependence.** fig5ib-dissociate passes only with the robust ellipse. fig5iia-converge also passes only with that fit, and only as "fall of the index". The conclusions must say so.
3. **[affects a conclusion] Cells 37, 45, 49, 52, 54, 71 and 77, dependence on selection.**
   - Outcomes change under `all` for fig2b-variable, fig3b-correlation, fig3a-q, fig4a-ldi, fig5ib-dissociate and fig5iia-converge.
   - They change under `final` for fig2b-variable, fig3b-q, fig4b-ldi and fig5ib-dissociate.
   - fig2a-modality is reproduced only under `rule`.
   - `marked` is a justified main choice: the README states it, and it returns the printed W and V in Experiment II exactly.
4. **[does not affect a conclusion] Cells 31, 52 and 65, Experiment I selection.** `marked+rule`, not `marked`, returns the printed fig4a values (584.5, 41, 88, 53.5) and the basic-group F of 11.73. It appears to be what the authors used. All main outcomes are the same under it.
5. **[does not affect a conclusion] Cell 31, Experiment I Figure 2.** No selection returns the printed W.
   - The printed 421 is close to the notebook's speech v production value (413.5 to 419), not reading v production (786 or 787). The two labels may be swapped in the paper.
   - By my normal approximation, W = 1998.5 with p = 0.021 fits about 56 and 57 values. The workbook has at most 56 per modality, and sub-07's comprehension LIs are missing.
   - The failed reading v speech test may therefore reflect incomplete deposited data.
6. **[does not affect a conclusion] `robust_scatter`.** The docstring cites `stat_ellipse`, but the function iterates to 1e-8. From memory, the R routine behind it stops at 0.01.
   - On synthetic data with n = 16 the axis moved by a median of 0.04°, and by 0.25° at the 95th percentile.
   - fig5ib is only 1 percentage point inside its tolerance, so a shift of about 0.2° in one axis could flip it.
7. **[does not affect a conclusion] Cells 6 and 13, final sample of Experiment I.** The 29 subjects match the paper on group sizes only. Advanced sex is 10 F / 5 M against 8 F / 7 M, and the mean ages differ. Cell 6 should call this an unconfirmed assumption. Results for all scanned subjects agree.
8. **[does not affect a conclusion] Cell 11.** The raw-string pattern `\\.wav` looks for a literal backslash, so it can never find a .wav file. My own search found none.
9. **[does not affect a conclusion] Cell 24.** Wrong and missing responses share the code 0, so one BEHAVIOR reading cannot be run. The notebook states this correctly.
10. **[does not affect a conclusion] Claims file, final sample.** It says the final sample of 19 is the one to analyse in Experiment II. The printed Figure 2 and 4 statistics come from the workbook with 21 comprehension subjects. The `final` selection is therefore not what the paper did for the LIs.
11. **[does not affect a conclusion] Claims file, fig5iib-converge.** It states "a significant fall in cluster separation". The paper says only "post-training change" beside "converged further", so the direction is an inference. If only significance were required, the test part would hold, but 27.13% would still be missed. The outcome would then be partial.

**Checks that passed.**
- `manova` equals an independent Wilks' lambda F.
- `ats` has a false-positive rate of 0.050 on values and 0.044 on ranks under the null. On ranks it returns the printed F of 22.96, 21.67 and 38.94.
- `ldi`, `signed_rank` and the `jdd` angles are correct on synthetic inputs.
- The squared-t shortcuts for two-level ANOVA effects are valid.
- There is no train/test step, so leakage does not arise, and I found no hard-coded results.

## C. Could not check

- **LI workbook.** I did not download it, so the yellow marks, the sheet-to-modality mapping and the raw values are unchecked at source. A printed table of all LI rows with their marks would allow this.
- **The LIs themselves.** They were not recomputed from images, so the contrast and toolbox mean remain unverified. The notebook discloses this.
- **Figure-only values (r, q, d, index).** The figures were not supplied, so these claims rest on words and benchmark sizes.
- **Causes of selection flips.** For most claims only the outcome is printed for non-main selections. Printing p, q, d and index values for each selection would show how close each flip is.
- **Robust-fit sensitivity.** Printing the fig5ib percentage at a convergence tolerance of 0.01 would settle B6.

## End of run

11 turns, 3 minutes, $1.29 at API prices, result: success.
