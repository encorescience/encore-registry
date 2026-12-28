# banjac-2025 · verifier-1 · run 52119141828

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | head -50; ls -la . paper; wc $(find . -name "*.py" -o -name "*.yaml" -o -name "*.yml" -o -name "*.md" -o -name "*.txt" | grep -v '^./\.')
```

```
./reproduce_banjac_2025.ipynb
./paper/10.1038-s41598-025-27298-x.txt
./paper/10.1038-s41598-025-27298-x.supp-41598_2025_27298_MOESM1_ESM.pdf
./banjac.py
./banjac-2025.yaml
.:
total 288
drwxr-xr-x 6 runner runner    4096 Dec 27 14:43 .
drwxr-xr-x 8 runner runner    4096 Dec 27 14:43 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:20 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 14:20 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 27 14:43 .claude
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.development
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.production
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.test
-rw-r--r-- 1 runner runner       0 Dec 27 14:43 .env.test.local
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat banjac-2025.yaml
```

```
<persisted-output>
Output too large (56.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/075eff30-7881-4fb8-a77c-03c5b8c9e225/tool-results/bil82z144.txt

Preview (first 2KB):
# Claims for Banjac et al. (2025), Scientific Reports, "Differential effects of amphetamine on
# ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression". Its
# data are in ZENODO:24302716 (doi:10.5281/zenodo.24302716).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access version of record in Europe PMC (PMC12686103, JATS flattened,
# paper/10.1038-s41598-025-27298-x.txt), with Methods, Results, Tables 1 and 2, Discussion and
# legends, and Supplementary file 1 (tables S1 to S4, two tables both numbered S5, legend of
# Fig. S1), extracted in the same text file. No PDF of the main text was supplied and Figures 1 to 6
# were not seen, so claims rest on the text, the tables and the legends. The image of Fig. S1, in the
# PDF of the supplement, was seen by the second reader.
#
# Code: the paper links none. Analyses were made in R 4.4.3. The OSF project it links (ekxm2) was
# listed by file type only on 2026-12-27: 13 xlsx files and no script. No data file was opened and
# no detail below comes from code.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat banjac.py; cat paper/*.txt | head -700
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -I - <<'E'
import json
nb=json.load(open('reproduce_banjac_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) or str(o.get('evalue'))
        print('--OUT', list(d), '\n'+t)
E
```

```
<persisted-output>
Output too large (75.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/075eff30-7881-4fb8-a77c-03c5b8c9e225/tool-results/bcb5c191i.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Banjac et al. (2025) from ZENODO:24302716

**Paper.** Banjac A, Elersič K, Živin M, Zorović M (2025). Differential effects of amphetamine on
ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression.
*Scientific Reports*. [doi:10.1038/s41598-025-27298-x](https://doi.org/10.1038/s41598-025-27298-x).
The claims file was written from the open access version of record (Europe PMC, PMC12686103) and
Supplementary file 1. Figures 1 to 6 were not seen.

**Dataset.** [ZENODO:24302716](https://zenodo.org/records/24302716), doi:10.5281/zenodo.24302716,
published 2025-05-22. The paper cites no Zenodo version. This record is pinned because it is the only
version of the deposit (concept record 24302715). A published record's files cannot change. MD5 of
the files read:

| File | MD5 |
|---|---|
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "banjac-2025.yaml",
 "limit": 520,
 "allow_large": true
}
```

```
1	# Claims for Banjac et al. (2025), Scientific Reports, "Differential effects of amphetamine on
2	# ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression". Its
3	# data are in ZENODO:24302716 (doi:10.5281/zenodo.24302716).
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
6	#
7	# Text read: the open access version of record in Europe PMC (PMC12686103, JATS flattened,
8	# paper/10.1038-s41598-025-27298-x.txt), with Methods, Results, Tables 1 and 2, Discussion and
9	# legends, and Supplementary file 1 (tables S1 to S4, two tables both numbered S5, legend of
10	# Fig. S1), extracted in the same text file. No PDF of the main text was supplied and Figures 1 to 6
11	# were not seen, so claims rest on the text, the tables and the legends. The image of Fig. S1, in the
12	# PDF of the supplement, was seen by the second reader.
13	#
14	# Code: the paper links none. Analyses were made in R 4.4.3. The OSF project it links (ekxm2) was
15	# listed by file type only on 2026-12-27: 13 xlsx files and no script. No data file was opened and
16	# no detail below comes from code.
17	#
18	# Data the paper used. Male Wistar (W, n = 36) and Wistar-Kyoto (WKY, n = 36) rats, 8 weeks old.
19	# Six groups of 12, by line and treatment: d-amphetamine (AMPH) 1 mg/kg, morphine (MORPH) 1 mg/kg,
20	# or saline (SAL), all subcutaneous.
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "banjac-2025.yaml",
 "offset": 520,
 "allow_large": true
}
```

```
520	    p: 0.0001
521	    p_relation: "<"
522	    corrected: Bonferroni
523	  - about: WKY, AMPH against SAL
524	    test: Welch's t-test
525	    p: 0.0001
526	    p_relation: "<"
527	    corrected: Bonferroni
528	  expected:
529	  - quantity: W, AMPH, mean distance
530	    value: 4638.15
531	    tolerance: 463.8
532	    unit: cm
533	  - quantity: W, SAL, mean distance
534	    value: 1738.27
535	    tolerance: 173.8
536	    unit: cm
537	  - quantity: WKY, AMPH, mean distance
538	    value: 3029.07
539	    tolerance: 302.9
[... 495 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "banjac.py"
}
```

```
1	"""Loading and tests for Banjac et al. (2025), Scientific Reports, doi:10.1038/s41598-025-27298-x.
2	
3	Data: ZENODO:24302716 (calls, locomotion, sucrose). The place preference (CPP) tables, and the FM
4	counts with the name of each annotation file, are read from the OSF project the paper's Data
5	availability section links (osf.io/ekxm2). Files are streamed into memory and checked against the
6	hashes the archives publish.
7	
8	Where the methods come from:
9	- the log transform of the counts, the ANOVAs, the Welch and paired t-tests and the logistic
10	  regressions: Methods, "Statistical analyses", as set out in claims/banjac-2025.yaml;
11	- the two readings of the log transform (LOGS) and of the Bonferroni family: header of the claims
12	  file, LOG and FAMILY;
13	- the interaction in the logistic models: Tables 1 and 2;
14	- time in a compartment is the cumulative duration of the centre point in the zone: the deposited
15	  EthoVision columns, the only measure of time they hold.
16	Nothing here draws random numbers.
17	"""
18	import hashlib
19	import io
20	
[... 245 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-025-27298-x.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/075eff30-7881-4fb8-a77c-03c5b8c9e225/tool-results/bcb5c191i.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Banjac et al. (2025) from ZENODO:24302716
4	
5	**Paper.** Banjac A, Elersič K, Živin M, Zorović M (2025). Differential effects of amphetamine on
6	ultrasonic vocalizations and locomotor activity in a rat model of endogenous depression.
7	*Scientific Reports*. [doi:10.1038/s41598-025-27298-x](https://doi.org/10.1038/s41598-025-27298-x).
8	The claims file was written from the open access version of record (Europe PMC, PMC12686103) and
9	Supplementary file 1. Figures 1 to 6 were not seen.
10	
11	**Dataset.** [ZENODO:24302716](https://zenodo.org/records/24302716), doi:10.5281/zenodo.24302716,
12	published 2025-05-22. The paper cites no Zenodo version. This record is pinned because it is the only
13	version of the deposit (concept record 24302715). A published record's files cannot change. MD5 of
14	the files read:
15	
16	| File | MD5 |
17	|---|---|
18	| USVs_FINAL.xlsx | 61b1dc596aeeb18070b3ba2bdbe5658d |
19	| USVs_2024_LOCOMOTION_FINAL_last10min.xlsx | 298c261eedeadf15fad41f1e4209d70b |
20	| SPT_rez_FINAL.xlsx | d751a9022a1d1ab28ec59a1199be8635 |
[... 1654 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c '^- id:' banjac-2025.yaml
python3 -c "import scipy,statsmodels,pandas,fsspec;print('ok')" || pip install -q --target $TMPDIR/l scipy statsmodels pandas fsspec 2>&1 | tail -2
export PYTHONPATH=$TMPDIR/l:.
cat > $TMPDIR/c.py <<'E'
import numpy as np, pandas as pd
from scipy import stats
from scipy.optimize import brentq
def tp(m1,v1,m2,v2,n=24):
    t=(m1-m2)/np.sqrt((v1+v2)/n); d=(v1+v2)**2/((v1**2+v2**2)/(n-1))
    return t,2*stats.t.sf(abs(t),2*n-2),2*stats.t.sf(abs(t),d)
for n,t in (('SAL b',2.319),('MORPH b',4.052),('SAL a',2.488),('MORPH a',3.956)): print(n,'student p',2*stats.t.sf(t,46))
def var(diff,t,df,n=24):
    S=n*(diff/t)**2  # v1+v2
    r=(n-1)*S*S/df   # v1^2+v2^2
    d=np.sqrt(max(0,2*r-S*S)); return (S+d)/2,(S-d)/2
# WKY8 SAL fourth total 4 -> 27
for nm,m,mw,t,df,f in (('b',1.034,1.835,2.319,45.23,np.log),('a',1.27,2.046,2.488,45.76,np.log1p)):
    hi,lo=var(mw-m,t,df); print(nm,'SDs',hi**.5,lo**.5)
    vW,vK=hi,lo; o,nw=f(4),f(27); m2=m+(nw-o)/24
    ss=23*vK+24*m*m-o*o+nw*nw; vK2=(ss-24*m2*m2)/23
    r=tp(m2,vK2,mw,vW); print(' WKY SAL mean',m2,'t,student,welch',r,'x3',3*r[2])
    if nm=='b':
        s=var(1.034-.5358,1.821,40.01); vM=s[1] if abs(s[0]-vK)<abs(s[1]-vK) else s[0]
        print(' MORPH-SAL WKY',tp(.5358,vM,m2,vK2))
# CPP W 5min from table S4
M=np.array([[4.44,4.12],[4.33,4.37],[4.15,4.42]]);S=np.array([[.23,.64],[.25,.29],[.34,.35]])
r=M-M.mean(0)-M.mean(1,keepdims=True)+M.mean(); F=(12*(r**2).sum()/2)/((S**2).mean()); print('S4 W5 F',F,stats.f.sf(F,2,66))
M=np.array([[4.15,4.18],[4.26,4.32],[4.27,4.23]]);
# Fisher first admin trill W 12/12 v 0/12
print('fisher W first trill',stats.fisher_exact([[12,0],[0,12]])[1])
import banjac as bj, statsmodels.formula.api as smf, statsmodels.api as sm
rng=np.random.default_rng(0)
g=np.repeat(list('ab'),[9,12]); X=rng.normal(size=(21,3))+rng.normal(size=(21,1)); X[g=='a',2]+=1
i=bj.within_interaction(X,g)
l=pd.DataFrame(X).assign(s=range(21),g=g).melt(id_vars=['s','g'])
f=sm.stats.anova_lm(smf.ols('value~C(s)+C(variable)',l).fit(),smf.ols('value~C(s)+C(variable)+C(variable):C(g)',l).fit())
print(i,f.F.iloc[1],f['Pr(>F)'].iloc[1])
R=X-np.array([X[g==k].mean(0) for k in g]);C=R.T@R/19;P=np.eye(3)-1/3;D=P@C@P;print('gg',np.trace(D)**2/(2*(D*D).sum()))
print(bj.ln_zero_kept([0,1,5,np.nan]))
# logistic from printed counts
def mk(c,n):
    return pd.DataFrame([(ln,t,int(k<e)) for (ln,t),e in c.items() for k in range(n)],columns=['line','treatment','x'])
K=[(a,b) for a in('W','WKY') for b in('AMPH','MORPH','SAL')]
import warnings;warnings.filterwarnings('ignore')
for nm,c,n in(('trill',[23,2,1,14,0,0],24),('FM',[24,19,18,22,6,11],24),('trill4',[11,1,1,12,0,0],12)):
    t,inf=bj.emission_model(mk(dict(zip(K,c)),n),'x');print(nm,t.round(4).T.to_string(),inf)
E
python3 $TMPDIR/c.py
curl -s https://zenodo.org/api/records/24302716 | python3 -c "
import json,sys,re;r=json.load(sys.stdin);print(r.get('conceptrecid'),r['metadata'].get('title'),r['metadata'].get('publication_date'),r['metadata'].get('version'),r['metadata'].get('relations'));print([(f['key'],f['size'],f['checksum']) for f in r['files']]);print(re.sub('<[^>]+>','',r['metadata'].get('description',''))[:2500])"
```

Result: the fetched text is not kept.

**Agent**

**Scope.** I read the notebook's code and outputs, `banjac.py`, the claims file, the paper and the Zenodo record's metadata. I did not download data or re-run the notebook. I tested helper functions on synthetic data and on tables rebuilt from printed counts and statistics. The claims file has 35 claims. My outcomes are 33 reproduced and 2 not reproduced, with none partial and none blocked. I had no copy of `docs/protocol.md` or the attempt record. Where the readings of a criterion disagree, I say which one I used.

## A. Outcomes

"LOG b" is ln(N) with a zero count set to 0, the reading the claims file prefers.

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-basal-calls-fewer-in-wky | reproduced | LOG b gives t = 7.776, df = 69.94, as printed. The means are 4.917 and 2.960 (cell 19). |
| fig2b-basal-line-by-type-interaction | reproduced | p = 0.0008 (LOG b) and 0.0022 (LOG a), and it survives Greenhouse-Geisser. The F does not match: 7.51 or 6.41 against 3.71 printed (B5). |
| fig2b-basal-type-order | reproduced | The order FM > flat > trill holds in both lines, and all six means are within tolerance under LOG b (cell 23). |
| fig3a-calls-line-effect | reproduced | LOG b gives F(1,138) = 65.19, as printed, and both means are within tolerance. |
| fig3a-calls-line-by-treatment-interaction | reproduced | LOG b gives F(2,138) = 10.70, as printed, p = 4.8e-5. |
| fig3a-amph-increases-calls-both-lines | reproduced | Corrected p is 2e-17 (W) and 6.7e-5 (WKY). All four means are within tolerance under LOG b. |
| fig3a-wky-fewer-calls-each-treatment | reproduced | This holds on uncorrected p: 0.0250, 0.00028 and 1.7e-7 (LOG b). Corrected over three treatments, SAL is 0.075 and the outcome would be partial (B2, B3). |
| fig3a-wky-fewer-calls-first-and-fourth-amph | reproduced | Both corrected p are below 1e-7, and the four means are within tolerance under LOG b. |
| calls-wky-first-to-fourth-amph | reproduced | The interaction is significant under both error-df readings and the paired p_bonf is 4.7e-6. The means match under LOG b. F is 31.28 or 24.89 against 8.52 printed (B5). |
| calls-w-no-change-first-to-fourth-amph | **not_reproduced** | The paired test gives t = 4.89, p = 0.00048, or 0.0029 corrected over six groups. All 12 rats rise (cell 37). |
| calls-w-raised-by-first-amph | reproduced | p_bonf is at most 1.2e-10 under both LOG readings. |
| calls-wky-not-raised-by-first-amph | reproduced | First administration p = 0.30 uncorrected (LOG b). Fourth administration p_bonf = 1.9e-9. |
| calls-morph-no-effect | reproduced | None of the four tests is significant, corrected or not. The closest is WKY MORPH against SAL, uncorrected p = 0.051 (LOG a) and 0.076 (LOG b). |
| fig3b-locomotion-line-effect | reproduced | F(1,138) = 95.95, as printed. The means match, and WKY is lower in every treatment. |
| fig3b-locomotion-treatment-effect | reproduced | F(2,138) = 184.65, as printed. Both AMPH comparisons have p_bonf below 1e-17. |
| fig3b-locomotion-interaction-trend | reproduced | F = 3.170, p = 0.0451, as printed. |
| fig3b-amph-increases-locomotion-both-lines | reproduced | p_bonf is below 1e-10 in both lines, and the four means match. |
| locomotion-first-to-fourth-amph-both-lines | reproduced | F = 12.94 and 13.04, as printed. Corrected paired p is 0.019 and 0.0024, and the means match. |
| locomotion-morph-no-effect | reproduced | This follows the criterion's Bonferroni rule. W MORPH first against fourth is p = 0.048 uncorrected and 0.143 corrected, so the outcome depends on the correction (B2). |
| locomotion-wky-raised-by-first-amph | reproduced | p_bonf = 0.00086, or 0.0012 on velocity × 600 s. |
| tables3-call-types-under-amph | reproduced | All six means are within tolerance. On Zenodo, W FM is 546.4 against 602.54, close to the limit. The OSF counts match exactly. |
| table1-trill-overall-treatment-only | reproduced | Odds ratio 529, R² 0.63, AIC 75.0, with the printed pattern of Wald p. "Only treatment" depends on separation (B1). |
| table1-fm-overall-line-only | reproduced | Odds ratio 0.282, p = 0.0427, R² 0.29, AIC 137.4. "Not treatment" depends on separation (B1). |
| flat-overall-no-predictor | reproduced | The smallest Wald p is 0.225. This holds only for the criterion's test (B1). |
| table2-trill-fourth-treatment | reproduced | Odds ratio 121, p = 0.00117, R² 0.78, AIC 32.65. |
| trill-first-no-treatment-association | reproduced | Wald p is about 0.999. This holds only for the criterion's test, since W has 12/12 emitting with AMPH and 0/12 with SAL (B1). |
| fm-flat-no-predictor-by-administration | reproduced | The smallest Wald p in the four models is 0.0957. This holds only for the criterion's test (B1). |
| cpp-morph-wky-15min | reproduced | F(2,64) = 3.34, p = 0.0415, as printed. Welch p_bonf is 0.019 and both means match. The corrected paired reading (0.069) would make it partial (B4). |
| cpp-no-other-preference | **not_reproduced** | W at 5 min gives F(2,66) = 3.72, p = 0.029, and the criterion decides on the uncorrected p (cell 76). |
| fig6-spt1-wky-less-sucrose | reproduced | p = 0.0004 with all 72 rats. Without W8 the printed t = 3.67, df = 45.80 is recovered. The means match. |
| fig6-spt2-wky-less-sucrose | reproduced | Type III p is 0.0098 (sum contrasts) and 0.0145 (treatment contrasts). The means match. |
| spt2-no-drug-effect | reproduced | Treatment p is 0.92 (sum contrasts) and 0.47 (treatment contrasts). Interaction p is 0.15. |
| supp-anticipatory-calls-line-only | reproduced | LOG b Type III gives F(1,65) = 32.97. Treatment and interaction p are about 0.65, and the means match. |
| supp-anticipatory-locomotion-line-effect | reproduced | F(1,66) = 111.50, as printed, and the means match. |
| supp-anticipatory-trill-flat-no-predictor | reproduced | No Wald p is below 0.05 under reading (a) or (b). The smallest is 0.21. |

## B. Problems

1. **[affects a conclusion] Wald tests under complete separation** (cells 62, 64, 66, 70, 72). The criteria require these tests, so the outcomes above stand. Five of them should not be read as evidence that an effect is absent:
   - Flat overall: likelihood-ratio p is 3.5e-5 for line and 1.1e-11 for treatment. The model without the interaction gives Wald p of 0.0002 and 9e-8.
   - FM overall: likelihood-ratio p for treatment is 6.1e-8.
   - Trills overall: line has likelihood-ratio p = 0.00013, and Wald p = 0.005 without the interaction.
   - Trills, first administration: likelihood-ratio p for treatment is 1.8e-10. Fisher's test on W, AMPH against SAL, gives 7e-7.
   - FM and flat by administration: every likelihood-ratio p for line and for treatment is below 0.05.

   The conclusions must say that the reported test is reproduced and that the data contradict the plain statement.

2. **[affects a conclusion] The Bonferroni assumption is not carried through** (cell 30, against cells 53 and 55). Cell 30 assumes the printed p-values are uncorrected. That is reasonable, and the locomotion paired p support it: 0.0063 and 0.00081 uncorrected, against 0.006 and 0.00081 printed. Applied to locomotion-morph-no-effect, the same assumption gives W MORPH p = 0.048 and reverses the outcome. The criterion for that claim fixes the correction, so I keep "reproduced". The conflict must be stated. The W change is a fall, and W SAL falls more, so it looks like habituation and not a morphine effect.

3. **[does not affect a conclusion] The paper's post hoc test was probably Student's t, not Welch's** (cell 31; claims file header, FAMILY). From the notebook's LOG b t values with 46 df, Student's test gives p = 0.02489 (SAL) and 0.000194 (MORPH). The paper prints 0.0249 and 0.00019. Welch gives 0.02499 and 0.00028. The notebook does not remark on the MORPH mismatch. The claims file credits 0.0249 to an uncorrected Welch test, which is not the best match. This strengthens the "uncorrected" reading.

4. **[affects a conclusion] No reading is adopted for the CPP post hoc test** (cells 73 and 74). Three of the four variants are significant, and the corrected paired test is not (0.069). I adopted Welch, which the claims file lists first and which matches the independent-samples ANOVA. The notebook needs to state this. With compartment as a repeated factor the interaction is also not significant (p = 0.085).

5. **[does not affect a conclusion] Two printed F values are not recovered, and the notebook only prints them side by side** (cells 21 and 35). They are 3.71 against 7.51, and F(2,60) = 8.52 against 31.28 or 24.89. The criteria judge p only, but the conclusions should not imply that these statistics match.

6. **[does not affect a conclusion, but close] One inconsistent call total is flagged and never tested** (cell 8). WKY8, SAL, fourth administration, has USV = 4 while trill + flat + other = 27. I rebuilt the SAL comparison from the summary statistics with 27 in place of 4. The uncorrected LOG b p moves from 0.0250 to about 0.0497, just under 0.05. The printed means match the value 4, so the paper used it.

7. **[does not affect a conclusion] The W 5 min CPP result is not a loading error** (cell 76). The means and SDs printed in table S4 alone give F of about 3.76, p of about 0.028. The paper's own table therefore contradicts "only when first 15 min. were tested". The result is fragile: p = 0.053 with a repeated factor and 0.088 corrected over three times. No single post hoc test in W at 5 min is significant.

8. **[does not affect a conclusion] A missing value in the 5 min CPP file is not discussed** (cells 3 and 76). One WKY rat is dropped, while the paper reports a missing value only at 15 min. The WKY AMPH drug-paired mean is 4.198 against 4.15 in table S4. With F = 0.18, the outcome is safe.

9. **[does not affect a conclusion] The CPP side assignment is unbalanced and gets no comment** (cell 76). AMPH rats are 11 L and 1 R in both lines, and SAL rats are 8 and 4. The Methods say pairing was counterbalanced, so drug and side are confounded for AMPH.

10. **[does not affect a conclusion] The SPT2 sum-of-squares type differs from the Methods** (cell 12). Without W8, the printed F = 6.91 is matched by Type I (6.912). Type II gives 6.918 and the stated Type III gives 6.61. Excluding W8 is an inference, and the notebook correctly labels it as one.

11. **[does not affect a conclusion] FM counts are wrong on Zenodo in 15 of 216 sessions** (cell 6). The notebook handles this well. The binary FM models are unchanged because the two sessions that flip are in the same group. W23, fourth administration, still has more FM calls than total calls in both deposits.

12. **[does not affect a conclusion] Points on the claims file:**
    - It explains the 63 error df of SPT2 by three rats missing from one line. The data suggest W8, W33 and WKY32, which gives 34 W and 35 WKY.
    - It does not note that Table 2 prints an intercept p of 0.002, where the model gives 0.0217 (cell 68).
    - I found no misreading that changes an outcome.

**Checks that passed**
- `within_interaction` matches a statsmodels model comparison and an independent Greenhouse-Geisser epsilon on synthetic data.
- `ln_zero_kept` handles zeros and missing values correctly.
- `emission_model` gives the notebook's values for the overall trill, overall FM and fourth-administration trill models when run on the printed group counts.
- No result value is hard-coded, and there is no train/test step that could leak.
- The Zenodo checksums and the single-version statement agree with the live record.

**Blocked claims.** The notebook blocks none, so there was nothing to check in the archive. The Zenodo file list has no CPP table, which supports using the OSF project the paper links.

## C. What I could not check

- **Source of F = 3.71 and F(2,60) = 8.52.** A short output trying plausible variants would help, for example untransformed counts, six rows dropped, or zero counts removed.
- **The correct total for WKY8, SAL, fourth administration.** Cell 15 loads the OSF call table but never compares its totals with Zenodo. That comparison, plus a rerun of the SAL and MORPH tests with 27, would settle B6.
- **The recording window of the call counts.** Tracked time supports a 10 min window for locomotion. Nothing shows that the counts cover minutes 10 to 20. Printing the README's column descriptions would help.
- **CPP zone and side mapping in `load_cpp`.** I could not see the raw rows. Printing a few rows per file, and all WKY and W means beside table S4, would confirm it. The 15 min WKY MORPH means and the 5 min W values do match.
- **The rat missing from the 5 min CPP file.** Printing that row, as cell 74 does for 15 min, would identify it.
- **Student's t as the paper's post hoc test.** Adding an equal-variance column in cell 31 would confirm B3 from the data.
- **Significance marks in Figures 1 to 6.** The figures were not supplied.

## End of run

11 turns, 2 minutes, $1.30 at API prices, result: success.
