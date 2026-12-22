# rioult-pedotti-2015 · verifier-2 · run 51077019700

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | xargs ls -la; cat round-1-report.md
```

```
-rw-r--r-- 1 runner runner   2694 Dec 22 14:06 ./README.md
-rw-r--r-- 1 runner runner  14056 Dec 22 14:06 ./m1plc.py
-rw-r--r-- 1 runner runner  36949 Dec 22 14:21 ./paper/10.1371-journal.pone.0124986.txt
-rw-r--r-- 1 runner runner 487761 Dec 22 14:06 ./reproduce_rioult_pedotti_2015.ipynb
-rw-r--r-- 1 runner runner  44620 Dec 22 14:06 ./rioult-pedotti-2015-01.yaml
-rw-r--r-- 1 runner runner  42866 Dec 22 14:06 ./rioult-pedotti-2015.yaml
-rw-r--r-- 1 runner runner  11770 Dec 22 14:06 ./round-1-report.md
# Verifier report, round 1: Rioult-Pedotti et al. 2015, DRYAD:mp5s3 v2823

The claims file has 26 claims. I find 21 reproduced and 5 blocked. The 21 outcomes follow the claims file's criteria, and several carry caveats listed in B.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-plc-inhibitor-impairs-learning | reproduced | Interaction F(16,168) = 2.557, p = 0.0015. The four differences equal the printed ones, and Dunnett (pooled) is significant in exactly sessions 5, 6, 7 and 9 (cell 18). This depends on the control group in B1. |
| fig2a-pka-inhibitor-no-effect-on-learning | reproduced | Pooled error decides, and its smallest p is 0.215. Residual error gives p = 0.042 in session 6, but does not match the printed intervals (cells 15, 20). |
| fig2a-plc-inhibitor-longer-latency | reproduced | Group F(2,20) = 7.398, p = 0.0039. The differences match, the PLC inhibitor mean is above control in all 9 columns, and sessions 3, 4 and 6 are significant, so readings (a) and (b) both hold (cell 22). |
| fig2a-pka-inhibitor-latency-unaffected | reproduced | No session is significant under either error term; the smallest p is 0.77 (cell 24). |
| fig2b-acute-plc-inhibitor-impairs-learning | reproduced | Interaction F(12,150) = 1.980, p = 0.0297. The PLC inhibitor mean is below control over days 2-3 (-3.18) and days 2-7 (-2.63). Post hoc p > 0.8 holds only for the test on session means (0.958, 0.973); per session, p goes down to 0.24 (cell 26). |
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md rioult-pedotti-2015-01.yaml
```

```
<persisted-output>
Output too large (46.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a5c2ed0e-6e97-4def-8d05-e1b24eb1e747/tool-results/bu167wj5v.txt

Preview (first 2KB):
# Rioult-Pedotti et al. (2015) from Dryad mp5s3

Tests the findings of [Rioult-Pedotti et al. (2015)](https://doi.org/10.1371/journal.pone.0124986) on
[DRYAD:mp5s3](https://doi.org/10.5061/dryad.mp5s3) (version id 2823), which holds reaching success and latency per rat and
session and field potential amplitudes per slice recording.

Of 26 claims, 21 are reproduced and 5 are blocked because their data are not in the files. The statistics the paper prints for
the behaviour experiments are recovered almost exactly. Two outcomes rest on an assumption: LTP with the PLC
agonist alone on its baseline, and LTP with raclopride + agonist on taking all 11 unlabelled columns of its workbook as that
group.

| Blocked claim | What is missing |
|---|---|
| fig2b-latency-no-group-difference | latencies of the cannula experiment |
| text-pka-inhibitor-baseline-transmission-unchanged | amplitudes with the PKA inhibitor |
| fig5a-d2-antagonist-reduces-ltp | slices with raclopride alone |
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_rioult_pedotti_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--OUT--\n'+''.join(t))
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR; cat m1plc.py
```

```
1880  18512 128864 /tmp/claude-1001/nb.txt
/tmp/claude-1001
"""Loading and measures for Dryad mp5s3 (Rioult-Pedotti et al. 2015), version 2823.

The files are read in place from the directory where the registry stages them (docs/archives/dryad.md).

Where each choice comes from:
- Repeated measures ANOVA, Dunnett's tests against control, 5% two-tailed: Statistical Analysis, and the criteria.
- Dunnett error term: the claims file's DUNNETT note names two readings, "pooled" (subject and residual sums of
  squares together) and "residual". Both are computed; the printed intervals show which one the paper used.
- LTP window: the claims file's LTP note. Reading (a), the value deposited per recording, is a formula in each
  workbook, the mean of the last 20 responses. Reading (b) is the mean of the last 10.
- Before and after a drug: the value deposited per recording, a formula in each workbook (the 60 responses before and
  the first 60 after for the PLC inhibitor, 60 and 59 for raclopride + agonist, 55 and 55 for the PLC agonist).
- LTP baseline of the PLC agonist alone (no percentages are deposited): the 42 responses before LTP induction, as in
  the control, PLC inhibitor and raclopride + agonist workbooks. This is an assumption; the notebook shows others.
- Groups of the slice recordings: "PLCag&Raclo(Fig5).xlsx" does not label its columns. All 11 are taken as raclopride +
  agonist. This is an assumption; the notebook shows what supports it and the result under the other reading.
- Copied responses: a run of 5 or more consecutive values that repeats an earlier stretch of the same recording. The
  notebook shows that no such run occurs between different recordings, apart from two entered in two workbooks.
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cat rioult-pedotti-2015.yaml
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/a5c2ed0e-6e97-4def-8d05-e1b24eb1e747/tool-results/bsfswkfbd.txt

Preview (first 2KB):
# Claims for Rioult-Pedotti et al. (2015), "Dopamine Promotes Motor Cortex Plasticity and
# Motor Skill Learning via PLC Activation", PLoS ONE, doi:10.1371/journal.pone.0124986.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the open access JATS text of the version of record from Europe PMC
# (PMC4418826), flattened, with main text, Material and Methods, Results, figure legends and
# Discussion. No PDF or figure image was supplied, so nothing here was read from a plot. The
# text cites no supplement and links no analysis code. Of the dataset (Dryad mp5s3) only
# the title and the descriptions quoted in papers/match/dryad-mp5s3.yaml were read.
#
# Data the paper used
# Subjects: adult male Long-Evans rats, 8 to 10 weeks old.
# Behaviour: single pellet reaching task. Success rate is successful trials over all trials in
# a session (100 trials; the first session, 50 trials, set the preferred forelimb). Latency is
# the time between pellet removal and the next door opening, an index of motivation.
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "rioult-pedotti-2015-01.yaml"
}
```

```
1	schema_version: 3
2	id: rioult-pedotti-2015-01
3	datasets:
4	- archive: dryad
5	  id: mp5s3
6	  version: '2823'
7	  doi: 10.5061/dryad.mp5s3
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0124986
10	date: '2026-12-22'
11	entry: rioult-pedotti-2015
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 676 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Rioult-Pedotti et al. (2015) from Dryad mp5s3
2	
3	Tests the findings of [Rioult-Pedotti et al. (2015)](https://doi.org/10.1371/journal.pone.0124986) on
4	[DRYAD:mp5s3](https://doi.org/10.5061/dryad.mp5s3) (version id 2823), which holds reaching success and latency per rat and
5	session and field potential amplitudes per slice recording.
6	
7	Of 26 claims, 21 are reproduced and 5 are blocked because their data are not in the files. The statistics the paper prints for
8	the behaviour experiments are recovered almost exactly. Two outcomes rest on an assumption: LTP with the PLC
9	agonist alone on its baseline, and LTP with raclopride + agonist on taking all 11 unlabelled columns of its workbook as that
10	group.
11	
12	| Blocked claim | What is missing |
13	|---|---|
14	| fig2b-latency-no-group-difference | latencies of the cannula experiment |
15	| text-pka-inhibitor-baseline-transmission-unchanged | amplitudes with the PKA inhibitor |
16	| fig5a-d2-antagonist-reduces-ltp | slices with raclopride alone |
17	| fig5a-plc-agonist-rescues-ltp-d1 | slices with SCH23390 and the PLC agonist |
18	| fig5b-baseline-transmission-unchanged | two of its five conditions |
19	
20	A reproduced claim here means that the deposited values give the paper's result. Four problems in the files bear on what they
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 620
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Rioult-Pedotti et al. (2015) from Dryad mp5s3
4	
5	**Paper.** Rioult-Pedotti MS, Pekanovic A, Atiemo CO, Marshall J, Luft AR (2015). Dopamine Promotes Motor Cortex
6	Plasticity and Motor Skill Learning via PLC Activation. *PLoS ONE*.
7	[doi:10.1371/journal.pone.0124986](https://doi.org/10.1371/journal.pone.0124986). The claims file was written from the
8	open access text of the version of record (Europe PMC, PMC4418826), without figure images.
9	
10	**Dataset.** [DRYAD:mp5s3](https://doi.org/10.5061/dryad.mp5s3), version id 2823. The paper cites no version. This is the
11	only version Dryad lists, so it is the one pinned. It has 12 files and no README. Dryad lists an MD5 for each
12	file and no SHA-256; the digests are in `m1plc.py` and are checked in the first cell. Dryad needs a token for downloads, so the files are read from
13	the place where the registry stages them (docs/archives/dryad.md).
14	
15	**What it holds.** Four GraphPad Prism files and one Excel file with a value per rat and session (Figures 2A, 2B, 3A,
16	4A, 4B), and seven Excel workbooks with slice field potentials per recording (Figures 2C to 2E, 3B, 5). No random
17	numbers are drawn in this notebook.
18	
19	| Claim | Status |
20	|---|---|
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 621,
 "limit": 640
}
```

```
621	co-treated ones. The workbook itself says otherwise. Its chart is captioned "PLCagonist & Raclopride" and "N =11", and its deposited mean and SEM are over all 11, the N, mean and SEM the paper
622	prints for raclopride + agonist. None of the 11 matches a recording of the PLC agonist workbook, while 9 of them trace to the amplitude workbook captioned "3m3fbs+raclo" (above), 4 of those from the first block. The first block has a mean of 143.98 and an SEM of 5.70,
623	not the paper's 150.3 and 9.81 for the agonist. Captions in these files can be left over from another workbook (the PLC agonist workbook has charts captioned
624	"3m3fbs+raclo"), so the caption alone would not settle it. All 11 are therefore taken as co-treated, as an assumption, because no column is labelled. The result under the other reading is shown with the claim.
625	
626	##### [19] code
627	for name in (*[v[0] for v in m.LTP.values()], *[v[0] for v in m.AMPLITUDE.values()]):
628	    title = next(v[1] for v in [*m.LTP.values(), *m.AMPLITUDE.values()] if v[0] == name)
629	    f, v = m.sheet(name, title, formulas=True), m.sheet(name, title)
630	    letters = next(x[2] for x in [*m.LTP.values(), *m.AMPLITUDE.values()] if x[0] == name)
631	    typed = [c for c in m.columns_with_numbers(f)[-20:] if c != "A"]
632	    heads = {c: [str(f[f"{c}{r}"].value) for r in range(2, 9) if isinstance(f[f"{c}{r}"].value, str) and not f[f"{c}{r}"].value.startswith("=")] for c in typed}
633	    print(f"\n{name}\n  recordings used: {letters}; other filled columns: {[c for c in typed if c not in letters]}; labels: {heads}")
634	    if f["C11"].value and str(f["C11"].value).startswith("="):
635	        last = max(r for r in m.column(v, letters[0]) if str(f[f"C{r}"].value).startswith("="))
636	        print("  average column, formulas:", f["C11"].value, "and", f[f"C{last}"].value, "; SEM column:", f["D11"].value, "and", f[f"D{last}"].value)
637	extra = m.sheet("PLCinh Ctrl(Fig2).xlsx", "Tabelle1")
638	two = [m.last_mean(
[... 622 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1261
}
```

```
1261	> Once the task has been learned, continuous infusion of the PLC inhibitor does not change reaching success.
1262	
1263	##### [56] code
1264	def before_after(sheet):
1265	    headers, ids, x = over[sheet]
1266	    pre = x[:, [i for i, h in enumerate(headers) if h in ("6_pre", "7_pre", "8_pre")]].mean(1)
1267	    post = x[:, [i for i, h in enumerate(headers) if h.endswith("_post")]].mean(1)
1268	    print("columns averaged after:", [h for h in headers if h.endswith("_post")])
1269	    print("equal to the file's own 'pre' and 'post' columns:", bool(np.allclose(pre, x[:, headers.index("pre")]) and np.allclose(post, x[:, headers.index("post")])))
1270	    print(pd.DataFrame({"rat": ids, "sessions 6-8": pre, "sessions 9-13": post, "change": post - pre}).round(2).to_string(index=False))
1271	    r = stats.ttest_rel(pre, post)
1272	    ci = stats.ttest_rel(post, pre).confidence_interval()
1273	    print(f"mean {pre.mean():.2f} before, {post.mean():.2f} after, change {np.mean(post - pre):.2f} (95% CI {ci.low:.2f} to {ci.high:.2f}); paired t({len(pre) - 1}) = {r.statistic:.4f}, p = {r.pvalue:.3f}")
1274	before_after("rep meas")
1275	print("printed: t(4) = 0.2820, p = 0.79")
1276	--OUT--
1277	columns averaged after: ['9_post', '10_post', '11_post', '12_post', '13_post']
1278	equal to the file's own 'pre' and 'post' columns: True
1279	 rat  sessions 6-8  sessions 9-13  change
1280	2666         35.83          28.80   -7.03
[... 601 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "rioult-pedotti-2015.yaml"
}
```

```
1	# Claims for Rioult-Pedotti et al. (2015), "Dopamine Promotes Motor Cortex Plasticity and
2	# Motor Skill Learning via PLC Activation", PLoS ONE, doi:10.1371/journal.pone.0124986.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-22, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the open access JATS text of the version of record from Europe PMC
7	# (PMC4418826), flattened, with main text, Material and Methods, Results, figure legends and
8	# Discussion. No PDF or figure image was supplied, so nothing here was read from a plot. The
9	# text cites no supplement and links no analysis code. Of the dataset (Dryad mp5s3) only
10	# the title and the descriptions quoted in papers/match/dryad-mp5s3.yaml were read.
11	#
12	# Data the paper used
13	# Subjects: adult male Long-Evans rats, 8 to 10 weeks old.
14	# Behaviour: single pellet reaching task. Success rate is successful trials over all trials in
15	# a session (100 trials; the first session, 50 trials, set the preferred forelimb). Latency is
16	# the time between pellet removal and the next door opening, an index of motivation.
17	# - Fig 2A, minipump infusion during learning: PLC inhibitor U-73122 (N = 6), PKA inhibitor
18	#   H-89 (N = 6), controls (N = 12). The Results call the controls vehicle-treated; the legend
19	#   calls the black curve inactive PLC inhibitor U-73343.
20	# - Fig 2B, cannula injection on training days 2 and 3: PLC inhibitor, PKA inhibitor, control.
[... 603 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,re,numpy as np
from scipy import stats,optimize
nb=json.load(open('reproduce_rioult_pedotti_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    md={k:v for k,v in c['metadata'].items()}
    if md or 'finding-' in ''.join(c['source']): print(i,c.get('id'),md)
print([(i,c.get('id')) for i,c in enumerate(nb['cells'])][:22])
src=open('m1plc.py').read()
a=src.index('_Z, _W'); b=src.index('def dunnett(groups')
ns={'np':np,'stats':stats}; exec(src[a:b],ns); dp=ns['dunnett_p']
def run(lbl,pka,plc,nc,Fi,dfr,dfp):
    M=np.array([[0]*9,pka,plc],float); n=np.array([nc,6,6])
    gm=M.mean(1,keepdims=True); sm=(n[:,None]*M).sum(0)/n.sum(); g=sm.mean()
    ssi=(n[:,None]*(M-gm-sm+g)**2).sum(); mse=ssi/16/Fi
    crit=optimize.brentq(lambda t:dp(t,[6,6],nc,dfr)-.05,1,6)
    se=np.sqrt(mse*(1/nc+1/6))
    print(lbl,'resid mse',round(mse,1),'half',round(crit*se,2)); 
    for nm,x in(('PLC',plc),('PKA',pka)): print(nm,[round(dp(d/se,[6,6],nc,dfr),3) for d in x])
full_pka=[-4.221,-4.221,.3,-.889,-2.762,-8.651,.819,1.582,-3.958]
full_plc=[2.112,2.112,-6.225,-10.223,-14.262,-19.3,-13.352,-11.594,-13.426]
run('full, check 8.40',full_pka,full_plc,12,2.557,168,189)
pka4=[.2,.2,6.7,9.4,5.2,2.6,3.7,8.7,.9]; plc4=[6.5,6.5,.2,.1,-6.3,-8,-10.4,-4.4,-8.5]
run('no 8',pka4,plc4,4,2.238,104,117)
# no 5: PKA diffs = plc diffs(n7) + (pka-plc)
plc7=[.6,.6,-3.3,-8.3,-11.8,-17.9,-14.8,-10.5,-11.0]
pka7=[p+(a-b) for p,a,b in zip(plc7,full_pka,full_plc)]
run('no 5',pka7,plc7,7,2.309,128,144)
E
python3 -c "import scipy" || pip install -q numpy scipy; python3 $TMPDIR/c.py
grep -n -i -E "vehicle|U-?73343|successive|preference|green|N = 1[13]" paper/*.txt | cut -c1-900 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent**

The default install location is read-only, so I'm installing into the temp directory for one check: the shared-rat variants under the residual error.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy 2>&1 | tail -2; $TMPDIR/v/bin/python $TMPDIR/c.py; $TMPDIR/v/bin/python - <<'E'
from openpyxl.utils import get_column_letter
E
python3 -c "
l='JKLMNOPRSTUVW';print([c for c in l if c<='S'],len([c for c in l if c<='S']))"
grep -n -i "supplement\|5B" paper/*.txt | cut -c1-200 | head; grep -n "Values are calculated\|N = 13" paper/*.txt | grep -o ".\{200\}N = 13.\{60\}" | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -c '^- id: ' rioult-pedotti-2015.yaml; sed -n '/^outcomes:/,/^findings:/p' rioult-pedotti-2015-01.yaml | grep -E '^  outcome:' | sort | uniq -c; grep -c 'assumed: true' rioult-pedotti-2015-01.yaml; diff <(grep '^- id: ' rioult-pedotti-2015.yaml|cut -c7-|sort) <(sed -n '/^outcomes:/,/^findings:/p' rioult-pedotti-2015-01.yaml|grep '^- claim: '|cut -c10-|sort) && echo same; grep -n 'fixed_in\|versions:' rioult-pedotti-2015-01.yaml
```

```
26
      5   outcome: blocked
     21   outcome: reproduced
2
same
```

**Agent**

# Verifier report, round 2: Rioult-Pedotti et al. 2015, DRYAD:mp5s3 v2823

The claims file has 26 claims. The attempt record has 26 outcomes with matching ids: 21 reproduced and 5 blocked. Cell indices count from 0 in the current notebook.

## 1. Outcomes and assumptions

**I agree with all 26 outcomes.** The 21 reproduced outcomes meet the claims file's criteria on the deposited data. The 5 blocked ones lack data the criteria need: fig2b-latency, text-pka-inhibitor-baseline, fig5a-d2-antagonist, fig5a-…-ltp-d1 and fig5b. Cell 7 now lists every sheet, table and cached link, which supports the blocks. I found no misreading of the paper in the claims file that changes a criterion.

Two outcomes carry `assumed: true`:

- **fig5a-plc-agonist-rescues-ltp-d2 (all 11 columns co-treated).** This is stated, and it is reasonable because the deposited mean, SEM and N equal the paper's. The alternative is run and gives partially reproduced (cell 89).
  - One argument for it is weak. The record and cell 18 say 9 of the 11 columns trace to the workbook captioned "3m3fbs+raclo". Dryad describes that workbook as holding two groups too (my round-1 B6), and neither text says so.
  - In cell 13 the first LTP block (H to K) traces only to that workbook's first block (J to M). The second block (O to S) traces only to its second (S to W). The same split in both files fits two groups as well as one.
- **fig5a-plc-agonist-alone-ltp-unchanged (42 responses before induction).** This is stated and reasonable. One of 8 variants falls outside tolerance and is disclosed. The outcome also holds for the rival group of columns (cell 92).

The Fig 2A and Fig 4B agonist outcomes depend on the file's group labels. This is stated in the conclusions and notes, which is sufficient.

## 2. Sentences the outputs do not support

**Affecting how a conclusion reads**

1. **Fig 2A variants without the shared rats.**
   - Cell 27: "sessions 6 and 7 are significant, which would be partially reproduced" and "no session is significant, which would be not reproduced".
   - The record's note says the same "By the criterion", and so does the README ("would be partially reproduced without the 5 shared PLC agonist rats, and not reproduced without all 8").
   - The criterion accepts Dunnett's test "under one of the named readings", and cell 26 prints these variants with the pooled error only. I rebuilt the residual-error tests from the printed differences and F values. The method returns the printed half width of 8.40 and the printed p-values for the full data.

   | Controls dropped | Residual-error p, sessions 5, 6, 7, 9 | Outcome by the criterion's wording |
   |---|---|---|
   | 5 agonist rats | 0.008, <0.001, 0.001, 0.014 | reproduced |
   | All 8 shared rats | 0.27, 0.13, 0.040, 0.105 | partially reproduced |

   - The stated results hold only if the pooled error alone decides. My round-1 report made the same omission for the 5-rat case. The text should say "with the pooled error" and print the residual variant.

2. **Fig 2B, smallest p.** Cell 39: "the tests by session, where the smallest p is 0.253". The record has "smallest p 0.253". Cell 38 prints 0.240 for the PLC inhibitor in session 1.

3. **Fig 2B, largest difference.** Cell 39: "the largest daily difference is -8.77 points on day 3". Day 1 is +8.94 (cell 38). It is the largest deficit, not the largest difference.

**Smaller errors**

4. **Averaging formula, record finding 9.** "the average is over columns J to S, 8 of 13 recordings". The recordings in J to S are J, K, L, M, N, O, P, R and S, which is 9 of 13 (cell 19). The 8 is the number under the square root in the SEM formula.
5. **Shared rats across experiments.** Cell 9 says "No other pair of experiments", and the record's response says a cell "compares the rows of every pair of experiments". Cell 8 compares Figs 2A, 2B, 4A and 4B. Fig 3A is not included.
6. **Finding 1.** "With only the 4 other controls, no session of Fig 2A differs from control" holds for success with the pooled error. For latency, sessions 3 and 4 still differ (p = 0.002 and 0.007, cell 32).
7. **Copied runs between recordings.** Cell 16 and finding 14 say no such run occurs between different recordings. Cell 15 skips every pair of a deposited amplitude and a cached amplitude, so those are untested.
8. **Marking of copied rows.** Cell 16 says "The files do not mark these rows", and finding 14 says "nothing in the files marks it". No output checks cell formulas in those rows, fill colours or comments.
9. **Shared-rat latencies.** Cell 97: "Their latencies are close too". Cell 11 shows this for six of the seven rats with latencies. Control 7 ranks 6th (r = 0.53), and control 1 is only loosely close (1.57).
10. **Fig 2B rate of learning.** Cell 42: "smaller than its changes between the other days". Cell 41 shows changes only up to day 5.
11. **Finding 13.** "printed and recomputed, are significant in sessions 3, 4 and 6 only" holds for the pooled error. The residual error adds sessions 1 and 2 (cell 32).

All other numbers I checked in the "**Result:**" conclusions, the Summary, the README and the record's notes match the outputs.

**Round-1 reasons.** The record states them faithfully, with agreement and outcomes correct for all 26. It leaves out two points:
- the rebuilt latency tests without the repeated session (B5), which cell 32 now covers;
- the remark that the claims file does not flag Dryad's two-group description (B8).

## 3. Status of round-1 points

| Point | Status |
|---|---|
| B1, shared Fig 2A controls | Resolved as disclosure; the outcome stated for each variant needs item 1 above |
| B2, two groups in the raclopride + agonist LTP file | Disclosed, run and marked as assumed; still open in the data |
| B3, agonist-alone group and baseline | Resolved; time courses and the rival group are shown (cells 86, 92) |
| B4, window for baseline transmission | Resolved (cells 61, 63, 96) |
| B5, repeated first session | Resolved (cells 26, 29, 32, 35) |
| B6, two recordings in two workbooks | Resolved for the duplicates; the two-group description of the amplitude file is not mentioned in the notebook or the findings |
| B7, search for missing data | Resolved (cell 7) |
| B8, claims file remarks | No action needed |
| C1, column treatments | No labels in rows 1 to 9 (cell 17); only the authors can settle it |
| C2, C3, C5, C6 | Resolved (cells 7, 86, 11 and 32, 5) |
| C4, rats reused elsewhere | Resolved except for Fig 3A |
| C7, raw data | Unchanged; I did not open the files |

**What remains that bears on a conclusion**
- The residual-error variants for fig2a-plc-inhibitor-impairs-learning (item 1).
- The smallest p and largest difference in fig2b-acute-plc-inhibitor-impairs-learning (items 2 and 3).
- The column grouping behind fig5a-plc-agonist-rescues-ltp-d2. The two-block match between the workbooks should be stated.

None of these changes a recorded outcome.

## 4. Findings rated critical

Four findings are rated `critical`. Each names a cell that exists. None gives `versions` or `fixed_in`, so there is nothing to check there.

| No. | Shown by the named cell? | Rating |
|---|---|---|
| 1, Fig 2A controls in Fig 4B | Yes, cell 11: 8 of 12 identical, 5 agonist and 3 control, and the closest latency row for six of seven. The sentence on the 4 other controls rests on cell 26 and needs "success rate, pooled error" (item 6). | `critical` is right. The same rats are filed under two experiments and, for five, two treatments, with no note. |
| 2, first session entered twice | Yes, cell 10: 24 of 24 and 23 of 23 rats, and 5 of 5 in both overtraining sheets. Both ANOVAs match. | `critical` is right. One session is deposited as two, and the interaction p moves from 0.0015 to 0.0192. |
| 3, two recordings in two drug groups | Yes, cell 13: D = N and E = O in 143 of 143 responses, and LTP column J follows E. The name PLCinh003 for column J is in cell 19. | `critical` is right. At least one recording is under the wrong group. The effect here is small (ratio 0.995 with or without them, cell 95). |
| 14, copied responses | Yes for the counts, cell 15: 14 of 31, 12 of 29 and 3 of 7 recordings; 12 LTP values with at least 16 of 20 copied; 5 and 22 pre-drug responses in columns G and H. Not shown: that nothing marks the rows, and the claim for all pairs of recordings (items 7 and 8). | `critical` is right, provided the rows are unmarked. Deposited LTP values change by at most 1.98 points (cell 45), but the last-10 PLC inhibitor test moves from p = 0.034 to 0.062 (cell 62). |

## End of run

14 turns, 2 minutes, $1.59 at API prices, result: success.
