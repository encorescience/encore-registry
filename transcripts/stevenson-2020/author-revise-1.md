# stevenson-2020 · author-revise-1 · run 51904628874

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls . entries/stevenson-2020 transcripts/stevenson-2020 paper questions; wc docs/protocol.md; cat transcripts/stevenson-2020/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd80e2c8-063b-4ef7-896d-b2bc3f51299b/tool-results/byai3j48o.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Sat Dec 26 05:55:27 UTC 2026
a3e5b203 Agent run on stevenson-2020: verifier-1 (success)
.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
[... 439 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 45,
 "limit": 420
}
```

```
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 465
}
```

```
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
475	     main one.
476	   - End with a short conclusion beginning "**Result: ...**". Every sentence
477	     in it must be backed by a number printed above it. Analyses run outside
478	     the notebook, while preparing, may be mentioned as not run here, but
479	     never decide an outcome or supply a number in the record.
480	4. **Summary.** A table of all claims and outcomes, how the analysis differs
481	   from the paper's, and what was found about the dataset.
482	
483	### 4. Lock, check and run
484	
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/stevenson-2020; cat README.md entry.yaml wsdiet.py; ls -la ../../attempts/stevenson-2020* ../../executed/stevenson-2020* ../../claims/stevenson-2020*; ls ../../questions/stevenson-2020*
```

```
Exit code 2
# Stevenson et al. (2020) from Figshare 11841708

Tests the findings of [Stevenson et al. (2020)](https://doi.org/10.1098/rsos.191338) on the workbook
deposited with the paper, [Figshare 11841708, version 1](https://doi.org/10.6084/m9.figshare.11841708.v1).
It holds one row for each of 105 adults who ate a Western-style diet or their habitual diet for a week.

Of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked because the workbook lacks the data.
The analyses behind the paper's main findings give its printed statistics.

| Claim | Outcome |
|---|---|
| The WS-diet and control groups did not differ significantly on any baseline measure taken on Day 1 (gender, age, body mass index, waist, mood, WS-diet score, activity, eating attitudes, sleep quality and matrix reasoning). | Reproduced |
| Both groups' Western-style dietary intake scores fell around 0.7 s.d. below the normative mean for students, indicating a generally healthier diet than average. | Reproduced |
| Energy intake at the laboratory breakfast was higher in the WS-diet group than in controls on Days 1 and 8, and did not change between days or differently by group. | Reproduced |
| The volume eaten at breakfast did not differ by day, by group or by their interaction. | Reproduced |
| Blood glucose rose significantly across breakfast. | Reproduced |
| The change in blood glucose across breakfast did not differ by day, by group or by their interaction. | Reproduced |
| Hunger, fullness and thirst ratings changed across breakfast, hunger and thirst falling and fullness rising. | Reproduced |
| The changes in hunger, fullness and thirst across breakfast did not differ by day, by group or by their interaction. | Not reproduced |
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/stevenson-2020; python3 - <<'E'
import json
n=json.load(open('reproduce_stevenson_2020.ipynb'))
for i,c in enumerate(n['cells']): print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata']}\n{''.join(c['source'])}")
E
```

```
<persisted-output>
Output too large (58.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd80e2c8-063b-4ef7-896d-b2bc3f51299b/tool-results/brgzf35wm.txt

Preview (first 2KB):
=== 0 markdown c000 {}
# Reproducing Stevenson et al. (2020) from Figshare 11841708

**Paper.** Stevenson RJ, Francis HM, Attuquayefio T, Gupta D, Yeomans MR, Oaten MJ, Davidson T (2020).
Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet.
*Royal Society Open Science* 7: 191338. [doi:10.1098/rsos.191338](https://doi.org/10.1098/rsos.191338).
The claims file was written from the open-access full text (PMC7062097).

**Dataset.** [Figshare 11841708](https://doi.org/10.6084/m9.figshare.11841708.v1), version 1. It is the
only published version, and the paper cites none (its data statement points to the electronic
supplementary material, which is this file). One file is read, `rsos191338_si_001.xlsx` (file id 21697299,
MD5 4c287d1e431a070c4215573236d89652). It is streamed into memory and checked against that list's MD5.

**What it holds.** One row for each of 105 adults, 54 given a Western-style (WS) diet for a week and 51
controls, with derived scores for Days 1, 8 and 29. The group is `Treatment` for the WS diet.

[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E' > $TMPDIR/nb.txt
import json
n=json.load(open('executed/stevenson-2020/reproduce_stevenson_2020.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"=== {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}\n{''.join(c['source'])}")
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- OUT\n'+''.join(t))
E
wc $TMPDIR/nb.txt; cat executed/stevenson-2020/result.json; wc attempts/stevenson-2020-01.yaml entries/stevenson-2020/wsdiet.py
```

```
1573 13098 95547 /tmp/claude-1001/nb.txt
{
 "entry": "stevenson-2020",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_stevenson_2020.ipynb",
   "ok": true,
   "seconds": 31,
   "error": null
  }
 ]
}
  594  4243 29307 attempts/stevenson-2020-01.yaml
  259  1722 13417 entries/stevenson-2020/wsdiet.py
  853  5965 42724 total
```

**Agent calls Read**

```json
{
 "file_path": "attempts/stevenson-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: stevenson-2020-01
3	datasets:
4	- archive: figshare
5	  id: '11841708'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.11841708.v1
8	  relation: primary
9	paper: doi:10.1098/rsos.191338
10	date: '2026-12-26'
11	entry: stevenson-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 575 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/stevenson-2020/wsdiet.py"
}
```

```
1	"""Loading and tests for the Western-style diet data of Stevenson et al. (2020).
2	
3	Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten & Davidson (2020), Royal Society Open
4	Science 7: 191338, doi:10.1098/rsos.191338. Data: Figshare item 11841708, version 1
5	(doi:10.6084/m9.figshare.11841708.v1), one workbook with one sheet, one row per participant.
6	The workbook is read from Figshare into memory; nothing is written to disk.
7	
8	Where the parameters come from:
9	
10	- Difference scores (pre minus post breakfast) of ratings averaged over the six foods: Method,
11	  Analysis, paragraph 1. The workbook holds these scores already computed (`prepos1_want` and so
12	  on); it does not hold the ratings before and after breakfast.
13	- The tests (independent t-tests, univariate ANCOVAs, mixed-design ANOVAs): Method, Analysis,
14	  paragraph 2. No sphericity correction: the claims file, from the printed degrees of freedom.
15	- Type III and type II sums of squares are the two readings of the claims file. With one between
16	  factor and complete within-participant data they differ only for effects without Group: type III
17	  weighs the two group means equally, type II weighs participants equally.
18	- Cohen's d = 2 * sqrt(df1 * F / df2): the claims file.
19	- Column meanings are read from the column names and checked against Tables 1 to 3 in the notebook,
20	  because the workbook has no description of its columns.
[... 240 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 560
}
```

```
1	=== 0 markdown c000 None
2	# Reproducing Stevenson et al. (2020) from Figshare 11841708
3	
4	**Paper.** Stevenson RJ, Francis HM, Attuquayefio T, Gupta D, Yeomans MR, Oaten MJ, Davidson T (2020).
5	Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet.
6	*Royal Society Open Science* 7: 191338. [doi:10.1098/rsos.191338](https://doi.org/10.1098/rsos.191338).
7	The claims file was written from the open-access full text (PMC7062097).
8	
9	**Dataset.** [Figshare 11841708](https://doi.org/10.6084/m9.figshare.11841708.v1), version 1. It is the
10	only published version, and the paper cites none (its data statement points to the electronic
11	supplementary material, which is this file). One file is read, `rsos191338_si_001.xlsx` (file id 21697299,
12	MD5 4c287d1e431a070c4215573236d89652). It is streamed into memory and checked against that list's MD5.
13	
14	**What it holds.** One row for each of 105 adults, 54 given a Western-style (WS) diet for a week and 51
15	controls, with derived scores for Days 1, 8 and 29. The group is `Treatment` for the WS diet.
16	
17	Random numbers are used only for bootstrap intervals, seeded from the claim.
18	
19	| Claim | Status |
20	|---|---|
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 560,
 "limit": 480
}
```

```
560	=== 31 code c031 ['claim:table2-glucose-change-same']
561	print(wsdiet.against_paper(wsdiet.group_means(df, ["glucose_1", "glucose_8"]), [(1.9, 0.3), (1.7, 0.3), (1.9, 0.2), (1.9, 0.3)]).to_string(index=False))
562	for t in (3, 2):
563	    print(f"\nType {t} sums of squares\n", day_anova("glucose", t).to_string(index=False))
564	--- OUT
565	 variable   group  n  mean  ci_low  ci_high  paper  tolerance  within
566	glucose_1 WS-diet 54  1.87   1.644    2.097    1.9        0.3    True
567	glucose_1 control 50  1.66   1.379    1.941    1.7        0.3    True
568	glucose_8 WS-diet 54 1.906   1.672    2.139    1.9        0.2    True
569	glucose_8 control 51 1.929   1.683    2.176    1.9        0.3    True
570	
571	Type 3 sums of squares
572	      effect  df1  df2      F    MSE      p      d   n
573	      Group    1  102 0.5206  1.078 0.4722 0.1429 104
574	        Day    1  102  2.106 0.4944 0.1498 0.2874 104
575	Day x Group    1  102  1.189 0.4944 0.2781  0.216 104
576	
577	Type 2 sums of squares
578	      effect  df1  df2      F    MSE      p      d   n
579	      Group    1  102 0.5206  1.078 0.4722 0.1429 104
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1040
}
```

```
1040	=== 67 markdown c067 None
1041	### wl-other-pairs-no-interaction
1042	
1043	> The interaction of rating type, day and group was not significant when want more was contrasted with liking, or wanting with want more.
1044	
1045	Source: Results, Appetitive control, paragraph 2.
1046	=== 68 code c068 ['claim:wl-other-pairs-no-interaction']
1047	for pair in (["more", "liking"], ["want", "more"]):
1048	    print(pair, wl_anova(pair).set_index("effect").loc["Rating x Day x Group"].round(4).to_dict())
1049	--- OUT
1050	['more', 'liking'] {'df1': 1.0, 'df2': 103.0, 'F': 1.6908, 'MSE': 134.9866, 'p': 0.1964, 'd': 0.2562, 'n': 105.0}
1051	['want', 'more'] {'df1': 1.0, 'df2': 103.0, 'F': 2.3164, 'MSE': 140.5775, 'p': 0.1311, 'd': 0.2999, 'n': 105.0}
1052	
1053	=== 69 markdown c069 None
1054	**Result: reproduced.** The interaction has p = 0.196 for want more against liking (d = 0.26) and p = 0.131 for wanting against want more (d = 0.30), both above the printed 0.13.
1055	=== 70 markdown c070 None
1056	### fig1f-ws-group-day1-vs-day8
1057	
1058	> Within the WS-diet group, the difference between the changes in wanting and liking across breakfast was significantly smaller on Day 8 than on Day 1.
1059	
[... 515 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/stevenson-2020.yaml
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/dd80e2c8-063b-4ef7-896d-b2bc3f51299b/tool-results/bkyhf59is.txt

Preview (first 2KB):
# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
# the figures were not seen; no claim rests on a value read from a figure. The paper has two
# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
#
# What the reader knew of the data: the text file ends with a note on the Excel file giving its
# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
# reading. No values were seen, and no criterion below is drawn from that note.
#
# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md; ls schemas; python3 -c "
import json;s=json.load(open('schemas/'+[f for f in __import__('os').listdir('schemas') if 'attempt' in f][0]))
print(json.dumps(s['properties'].get('verifications'),indent=1)); print(json.dumps(s.get('\$defs',{}),indent=1)[:5000])"; grep -ln "round: 1" attempts/*.yaml | head -3; date -u
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{
 "type": "array",
 "items": {
  "type": "object",
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
md5sum paper/*.xlsx; ls attempts summaries papers papers/datasets targets | grep -v "^$" | grep -i -B1 -A1 steven; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/stevenson-2020.yaml'))
print(c.keys())
for x in c['claims']:
    if x['id'] in ('energy-covariate-enlarges-effects','table2-hunger-fullness-thirst-change-same','mood-arousal-no-group-differences','table3-hvlt-scores','compliance-with-intervention','table1-groups-matched-at-baseline','ws-diet-score-below-norm'):
        print(yaml.dump(x,sort_keys=False,width=200))
        print('N expected',len(x.get('expected',[])))
E
grep -n -i -E "energy intake|inclusion|exclu|body mass index|BMI|DASS|bootstrap|statement|general ratings" paper/10.1098-rsos.191338.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
git status --short; tail -30 claims/stevenson-2020.yaml; cat transcripts/stevenson-2020/author-report.md; cat entries/stevenson-2020/entry.yaml; sed -n 55,200p entries/stevenson-2020/README.md; python3 tools/entry.py --help | head -30; which python; ls executed/stevenson-2020/.venv/bin | head -20
```

```
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? scripts
    value: 2.35
    tolerance: 0.235
  criterion: The coefficients of fig2b-correlation-ws-group and fig2a-no-correlation-controls, compared
    with a Z test for two independent correlations. The paper does not name its form. The readings
    are standard forms supplied by the reader; from the printed coefficients (0.46 and 0.01, n = 54
    and 51) they give (a) 2.42 and (b) 2.35, so (b) agrees with the printed Z. Both use Fisher's transformation, with the variance of each coefficient as (a) 1/(n - 3), or (b)
    1.06/(n - 3), the usual form for Spearman coefficients; p is two-sided, which is what the printed
    Z and p imply. Reproduced when, under one reading, Z is within tolerance and p < 0.05 with the
    WS-diet correlation higher; partially reproduced when p < 0.05 in this direction but Z is out of
[... 190 more lines not kept]
```

**Agent**

All 38 outcomes match the verifier's, so this round is corrections and the outputs it asked for. I'll test the new analyses before I put them in the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/p.py <<'E'
import sys; sys.path.insert(0,'entries/stevenson-2020')
import numpy as np, pandas as pd, wsdiet
from scipy import stats
from wsdiet import WS, CONTROL
pd.set_option("display.width",200); pd.set_option("display.max_columns",40)
df=wsdiet.load(wsdiet.read_workbook()[0]); df["bmi"]=df.weight/(df.height/100)**2
df["energy_mean"]=(df.energy_1+df.energy_8)/2; df["ec"]=df.energy_8-df.energy_1
df["loss"]=(df.want_1-df.liking_1)-(df.want_8-df.liking_8); df["gap_8"]=df.want_8-df.liking_8
print(df.groupby("group")[["energy_1","energy_8","energy_mean"]].agg(["min","max"]).T)
for c in ["energy_1","energy_8","energy_mean"]:
    w,k=df[df.group==WS][c],df[df.group==CONTROL][c]
    print(c,"WS<=max control",(w<=k.max()).sum(),"control>=min WS",(k>=w.min()).sum(), "r with group",np.corrcoef(df.group==WS,df[c])[0,1])
for y,c in [("loss","energy_1"),("loss","energy_8"),("loss","energy_mean"),("loss","ec"),("gap_8","energy_8")]:
    r=wsdiet.ancova(df,y,c); print(y,c,{k:round(float(v),3) for k,v in r.items()})
    df["cc"]=df[c]-df.groupby("group")[c].transform("mean"); r=wsdiet.ancova(df,y,"cc"); print("  centred",{k:round(float(r[k]),4) for k in("F","p","d","coef")})
    for g in (WS,CONTROL):
        x=df[df.group==g]; l=stats.linregress(x[c],x[y]); print("  slope",g,l.slope,l.pvalue)
for sc in (["want","liking","more"],["want","liking"]):
    print(wsdiet.mixed_anova(df,[f"{s}_{k}" for s in sc for k in(1,8)],{"R":len(sc),"D":2},covariates=["ec"]).iloc[-1].to_dict())
out=(df.bmi<17)|(df.bmi>26)|(df.dass>=25)|(df.wsdiet>=61.5)
e=df[~out]; print(e.group.value_counts())
E
executed/stevenson-2020/.venv/bin/python $TMPDIR/p.py; date -u
```

```
group             Control  Treatment
energy_1    min  1831.960    2112.61
            max  3070.050    4090.21
energy_8    min  1683.510    2215.63
            max  2962.560    4054.94
energy_mean min  1828.725    2239.38
            max  2891.090    3997.37
energy_1 WS<=max control 9 control>=min WS 45 r with group 0.8191396260811629
energy_8 WS<=max control 7 control>=min WS 45 r with group 0.7898747009663347
energy_mean WS<=max control 5 control>=min WS 43 r with group 0.8297694747421818
loss energy_1 {'F': 12.363, 'df2': 102.0, 'MSE': 718.772, 'p': 0.001, 'd': 0.696, 'coef': 32.09, 'raw_WS': 9.455, 'raw_control': -3.492, 'adj_WS': 18.753, 'adj_control': -13.337, 'n': 105.0}
  centred {'F': 6.1166, 'p': 0.015, 'd': 0.4898, 'coef': 12.9468}
  slope Treatment -0.014104919723958281 0.11298579421588575
  slope Control -0.030732338109345798 0.030302328696658762
loss energy_8 {'F': 8.299, 'df2': 102.0, 'MSE': 742.482, 'p': 0.005, 'd': 0.57, 'coef': 24.993, 'raw_WS': 9.455, 'raw_control': -3.492, 'adj_WS': 15.306, 'adj_control': -9.687, 'n': 105.0}
  centred {'F': 5.9212, 'p': 0.0167, 'd': 0.4819, 'coef': 12.9468}
  slope Treatment -0.009871555285276586 0.2607524803335378
  slope Control -0.020364397083845426 0.14680000427055503
loss energy_mean {'F': 11.138, 'df2': 102.0, 'MSE': 725.177, 'p': 0.001, 'd': 0.661, 'coef': 31.443, 'raw_WS': 9.455, 'raw_control': -3.492, 'adj_WS': 18.439, 'adj_control': -13.005, 'n': 105.0}
  centred {'F': 6.0625, 'p': 0.0155, 'd': 0.4876, 'coef': 12.9468}
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cells.py <<'E'
SENS = '''outside = (df.bmi < 17) | (df.bmi > 26) | (df.dass >= 25) | (df.wsdiet >= 61.5)
print("Kept:", df[~outside].group.value_counts().to_dict(), "; left out:", df[outside].group.value_counts().to_dict())


def key_tests(d):
    """F, rho or Z, with p and effect size, of the main tests on the participants in d."""
    wl, three = ["want", "liking"], "Rating x Day x Group"
    ws, control = d[d.group == WS], d[d.group == CONTROL]
    rows = {}
    for label, res, effect in (
            ("wl-rating-type-main-effect", wl_anova(["want", "liking", "more"], data=d), "Rating"),
            ("wl-three-way-interaction", wl_anova(["want", "liking", "more"], data=d), three),
            ("fig1ef-wanting-liking-interaction", wl_anova(wl, data=d), three),
            ("wl-other-pairs-no-interaction (want more, liking)", wl_anova(["more", "liking"], data=d), three),
            ("wl-other-pairs-no-interaction (wanting, want more)", wl_anova(["want", "more"], data=d), three),
            ("fig1f-ws-group-day1-vs-day8", wl_anova(wl, data=ws, between=False), "Rating x Day"),
            ("fig1e-controls-unchanged", wl_anova(wl, data=control, between=False), "Rating x Day"),
            ("fig1ef-day8-group-difference", wl_anova(wl, days=(8,), data=d), "Rating x Group"),
            ("day1-no-group-difference", wl_anova(wl, days=(1,), data=d), "Rating x Group"),
            ("ws-group-day8-equivalent-decline", wl_anova(wl, days=(8,), data=ws, between=False), "Rating"),
            ("table2-hunger-fullness-thirst (fullness, Day)", day_anova("fullness", data=d), "Day"),
            ("mood-arousal (alertness change, Day x Group)", day_anova("alert", data=d.assign(
                alert_1=d.alert_1_post - d.alert_1_pre, alert_8=d.alert_8_post - d.alert_8_pre)), "Day x Group")):
        r = res.set_index("effect").loc[effect]
        rows[label] = ("F", r.F, r.p, r.d)
    for claim, outcome, covariate in (("table3-hvlt-day8-retention", "ret_8", "ret_1"), ("digit-span-day8-same", "span_8", "span_1"),
                                      ("table3-hvlt-day29-retention-same", "ret_29", "ret_1"), ("digit-span-day29-same", "span_29", "span_1")):
        r = wsdiet.ancova(d, outcome, covariate)
        rows[claim] = ("F", r["F"], r["p"], r["d"])
    fall = d.ret_1 - d.ret_8
    loss = (d.want_1 - d.liking_1) - (d.want_8 - d.liking_8)
    rho = {}
    for claim, who in (("hvlt-appetitive-correlation-all", d.group.notna()), ("fig2b-correlation-ws-group", d.group == WS),
                       ("fig2a-no-correlation-controls", d.group == CONTROL)):
        rho[claim] = stats.spearmanr(fall[who], loss[who])
        rows[claim] = ("rho", rho[claim].statistic, rho[claim].pvalue, np.nan)
    for label, numerator in (("(a)", 1.0), ("(b)", 1.06)):
        z, p = wsdiet.compare_correlations(rho["fig2b-correlation-ws-group"].statistic, len(ws),
                                           rho["fig2a-no-correlation-controls"].statistic, len(control), numerator)
        rows[f"correlations-differ-between-groups {label}"] = ("Z", z, p, np.nan)
    return pd.DataFrame(rows, index=["statistic", "value", "p", "d"]).T


both = key_tests(df).join(key_tests(df[~outside]).drop(columns="statistic"), lsuffix=" (all)", rsuffix=" (kept)")
both["p < 0.05 changes"] = (both["p (all)"].astype(float) < ALPHA) != (both["p (kept)"].astype(float) < ALPHA)
print(both.to_string())
kept = key_means = df[~outside]
print("\\nRetention, Day 8, participants kept:", kept.groupby("group").ret_8.mean().round(2).to_dict())
print("Wanting minus liking difference in the fall, participants kept, Day 1:", (kept.want_1 - kept.liking_1).groupby(kept.group).mean().round(2).to_dict(),
      ", Day 8:", (kept.want_8 - kept.liking_8).groupby(kept.group).mean().round(2).to_dict())
'''.replace("kept = key_means = ", "kept = ")
OVER = '''# How far the covariate separates the groups, and a covariate that varies by day.
print("Breakfast energy (KJ): range by group, and participants inside the other group's range")
for c in ("energy_1", "energy_8", "energy_mean"):
    w, k = data[data.group == WS][c], data[data.group == CONTROL][c]
    print(f"  {c}: WS-diet {w.min():.0f} to {w.max():.0f}, control {k.min():.0f} to {k.max():.0f}; "
          f"WS-diet at or below the highest control {int((w <= k.max()).sum())} of {len(w)}, control at or above the lowest WS-diet {int((k >= w.min()).sum())} of {len(k)}; "
          f"r with group {np.corrcoef(data.group == WS, data[c])[0, 1]:.2f}")
data["loss"] = (data.want_1 - data.liking_1) - (data.want_8 - data.liking_8)     # the wanting, liking interaction as one score
data["gap_8"] = data.want_8 - data.liking_8                                      # the Day 8 difference as one score
data["energy_change"] = data.energy_8 - data.energy_1
rows = []
for test, score in (("wanting, liking", "loss"), ("Day 8 difference", "gap_8")):
    x = data[score]
    rows.append({"test": test, "covariate": "none", "group difference": x[data.group == WS].mean() - x[data.group == CONTROL].mean(),
                 "d": base[test]})
    for c in (("energy_1", "energy_8", "energy_mean") if score == "loss" else ("energy_8",)):
        within = data.assign(within=data[c] - data.groupby("group")[c].transform("mean"))
        for label, r in ((c, wsdiet.ancova(data, score, c)), (f"{c}, centred within group", wsdiet.ancova(within, score, "within"))):
            rows.append({"test": test, "covariate": label, "group difference": r["coef"], "F": r["F"], "p": r["p"], "d": r["d"]})
print("\\nGroup difference (WS-diet minus control) with the covariate as entered, and with its group difference removed")
print(pd.DataFrame(rows).to_string(index=False))
# Each day's own intake as a covariate that varies by day: in the Day contrast it enters as Day 8 minus Day 1.
print("\\nVariant, each day's own intake (varies by day)")
for label in ("three ratings", "wanting, liking"):
    r = wl_anova(tests[label][0], covariates=["energy_change"], data=data).set_index("effect").loc["Rating x Day x Group"]
    print(f"  {label}: F({r.df1:.0f},{r.df2:.0f}) = {r.F:.3f}, p = {r.p:.4f}, d = {r.d:.4f} (without: {base[label]:.4f})")
'''
E
python3 - <<'E'
import json,re,os,sys
sys.path.insert(0,os.environ['TMPDIR'])
from cells import SENS,OVER
n=json.load(open('entries/stevenson-2020/reproduce_stevenson_2020.ipynb'))
# proto: stitch setup + covariate cell + new
C={c['id']:''.join(c['source']) for c in n['cells']}
open(os.environ['TMPDIR']+'/q.py','w').write("import sys; sys.path.insert(0,'entries/stevenson-2020')\n"+C['c001']+'\n'+C['c086']+'\n'+OVER+'\n'+SENS)
E
executed/stevenson-2020/.venv/bin/python $TMPDIR/q.py | tail -75
```

```
/tmp/claude-1001/q.py:125: Pandas4Warning: The 'lsuffix' and 'rsuffix' keywords in DataFrame.join are deprecated and will be removed in a future version. Use the 'suffixes' keyword instead.
  both = key_tests(df).join(key_tests(df[~outside]).drop(columns="statistic"), lsuffix=" (all)", rsuffix=" (kept)")
rsos191338_si_001.xlsx file id 21697299 MD5 4c287d1e431a070c4215573236d89652 size 52994
    covariate             test     F  df2         p      d  partial eta2
         none    three ratings 3.555  206   0.03034 0.3716       0.03336
         none  wanting, liking 5.803  103   0.01777 0.4747       0.05334
         none Day 8 difference 8.107  103  0.005322 0.5611       0.07297
    (a) Day 1    three ratings 7.741  204 0.0005748  0.551       0.07054
    (a) Day 1  wanting, liking 12.36  102  0.000655 0.6963        0.1081
    (a) Day 1 Day 8 difference 8.145  102  0.005231 0.5652       0.07395
    (b) Day 8    three ratings 5.281  204  0.005807 0.4551       0.04922
    (b) Day 8  wanting, liking 8.299  102  0.004835 0.5705       0.07524
    (b) Day 8 Day 8 difference 8.145  102  0.005231 0.5652       0.07395
     (c) mean    three ratings 7.057  204  0.001088 0.5261       0.06471
     (c) mean  wanting, liking 11.14  102  0.001181 0.6609       0.09845
     (c) mean Day 8 difference 8.145  102  0.005231 0.5652       0.07395
(d) both days    three ratings  7.35  202 0.0008291 0.5395       0.06784
(d) both days  wanting, liking 11.66  101 0.0009221 0.6795        0.1035
(d) both days Day 8 difference 8.145  102  0.005231 0.5652       0.07395

[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/cells.py <<'E'
SENS = SENS.replace('''both = key_tests(df).join(key_tests(df[~outside]).drop(columns="statistic"), lsuffix=" (all)", rsuffix=" (kept)")
''', '''all_rows, kept_rows = key_tests(df), key_tests(df[~outside])
both = pd.concat([all_rows.statistic, all_rows.drop(columns="statistic").add_suffix(" (all)"),
                  kept_rows.drop(columns="statistic").add_suffix(" (kept)")], axis=1)
''')
RAND = '''# Is a change from leaving out these 30 more than the loss of 30 participants? Leave out 16 WS-diet and 14 control at random.
N_DRAWS = 1000      # a standard choice
alert = df.assign(alert_1=df.alert_1_post - df.alert_1_pre, alert_8=df.alert_8_post - df.alert_8_pre)
checks = {
    "wl-three-way-interaction": lambda d: wl_anova(["want", "liking", "more"], data=d).set_index("effect").loc["Rating x Day x Group"],
    "fig1ef-wanting-liking-interaction": lambda d: wl_anova(["want", "liking"], data=d).set_index("effect").loc["Rating x Day x Group"],
    "table3-hvlt-day8-retention": lambda d: wsdiet.ancova(d, "ret_8", "ret_1"),
    "mood-arousal-no-group-differences": lambda d: day_anova("alert", data=d).set_index("effect").loc["Day x Group"]}
ws_rows, control_rows = np.flatnonzero(df.group == WS), np.flatnonzero(df.group == CONTROL)
rows = []
for claim, test in checks.items():
    observed = test(alert[~outside])
    for k in range(5):
        rng = np.random.default_rng(seed(claim, k))
        draws = [test(alert.iloc[np.concatenate([rng.choice(ws_rows, 38, replace=False), rng.choice(control_rows, 37, replace=False)])])
                 for _ in range(N_DRAWS)]
        p, d = np.array([r["p"] for r in draws]), np.array([r["d"] for r in draws])
        rows.append({"test": claim, "seed": seed(claim, k), "d without the 30": observed["d"], "median d, random": np.median(d),
                     "random with p >= 0.05": (p >= ALPHA).mean(), "random with d as small": (d <= observed["d"]).mean(),
                     "random with d as large": (d >= observed["d"]).mean()})
print(f"{N_DRAWS} random draws per seed, five seeds (the claim's own first)")
print(pd.DataFrame(rows).to_string(index=False))
'''
E
cat > $TMPDIR/build.py <<'E'
import json,os,sys
sys.path.insert(0,os.environ['TMPDIR'])
from cells import SENS,OVER,RAND
n=json.load(open('entries/stevenson-2020/reproduce_stevenson_2020.ipynb'))
C={c['id']:''.join(c['source']) for c in n['cells']}
open(os.environ['TMPDIR']+'/q.py','w').write("import sys; sys.path.insert(0,'entries/stevenson-2020')\n"+C['c001']+'\n'+C['c086']+'\n'+OVER+'\n'+SENS+'\n'+RAND)
E
python3 $TMPDIR/build.py; time executed/stevenson-2020/.venv/bin/python $TMPDIR/q.py | tail -50
```

```
three ratings: F(2,204) = 3.824, p = 0.0234, d = 0.3872 (without: 0.3716)
  wanting, liking: F(1,102) = 6.257, p = 0.0140, d = 0.4954 (without: 0.4747)
Kept: {'Treatment': 38, 'Control': 37} ; left out: {'Treatment': 16, 'Control': 14}
                                                   statistic value (all)   p (all) d (all) value (kept)  p (kept) d (kept)  p < 0.05 changes
wl-rating-type-main-effect                                 F       78.01 6.021e-26   1.741         45.2 5.251e-16    1.574             False
wl-three-way-interaction                                   F       3.555   0.03034  0.3716        1.719    0.1828   0.3069              True
fig1ef-wanting-liking-interaction                          F       5.803   0.01777  0.4747        2.517     0.117   0.3714              True
wl-other-pairs-no-interaction (want more, liking)          F       1.691    0.1964  0.2562       0.1642    0.6865  0.09486             False
wl-other-pairs-no-interaction (wanting, want more)         F       2.316    0.1311  0.2999        1.876     0.175   0.3206             False
fig1f-ws-group-day1-vs-day8                                F       6.588   0.01313  0.7051        4.211    0.0473   0.6747             False
fig1e-controls-unchanged                                   F      0.7935    0.3773  0.2519      0.07244    0.7893  0.08972             False
fig1ef-day8-group-difference                               F       8.107  0.005322  0.5611         6.47   0.01309   0.5954             False
day1-no-group-difference                                   F     0.09161    0.7627 0.05965      0.09129    0.7634  0.07073             False
ws-group-day8-equivalent-decline                           F       8.929  0.004247  0.8209        5.737   0.02178   0.7876             False
table2-hunger-fullness-thirst (fullness, Day)              F       5.613   0.01969  0.4669        4.565   0.03598   0.5001             False
mood-arousal (alertness change, Day x Group)               F        4.04
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "^verifications" attempts/*.yaml | wc -l; python3 - <<'E'
import yaml,glob
k=0
for f in sorted(glob.glob('attempts/*.yaml')):
    r=yaml.safe_load(open(f))
    if r.get('verifications') and r['provenance'].get('agent',{}).get('protocol') in('pilot-19','pilot-20'):
        v=r['verifications'][0]; print(f,{a:b for a,b in v.items() if a!='results'}); print(yaml.dump(v['results'][:3],width=150)); k+=1
    if k==3: break
t=open('attempts/stevenson-2020-01.yaml').read()
r=yaml.safe_load(t)
for w in (98,99,100,101,102,103,104,105,106):
    print(w, yaml.safe_dump(r,sort_keys=False,width=w,allow_unicode=True)==t)
E
sed -n 40,62p entries/stevenson-2020/README.md; sed -n 1,16p entries/stevenson-2020/README.md; head -40 transcripts/stevenson-2020/verifier-1.md | cut -c1-600
```

```
611
attempts/adams-2017-01.yaml {'date': '2026-12-03', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is transcripts/adams-2017/verifier-1-report.md."}
- agrees: true
  claim: table3-all-participants
  outcome: reproduced
  reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are within tolerance (Mild 64 against 68 +/- 6.8).
  response: No change.
- agrees: true
  claim: table3-analysis-subset
  outcome: reproduced
  reason: Cell 18 gives 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a and O6 b (after clean), with the stated assumption
    that an empty Impact field counts as Mild. Without that assumption "sided None" is 4 against 5 +/- 0.5, which fails. (Problem 10) The assumption is
    stated and fits Table 3 (68 = 64 + 4); the extra clean reading is stated, run both ways, and reasonable, since without it hold_R_mean reaches -5142
    ms.
  response: No change; the record already marks the outcome as assumed.
- agrees: true
  claim: table7-fig6-group-a
  outcome: not_reproduced
  reason: 0 of 192 combinations are within tolerance, for each of the 5 claim seeds and seeds 0 to 9. Best accuracy is 83 to 89% and best AUC 0.90 to 0.92,
    never with all four values >= 90. The honest out-of-sample scheme (O1 a) gives accuracy 50.9% and AUC 0.44. (Problem 2) Schemes b, c and e-b are biased
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json,os,sys,yaml,re
T=os.environ['TMPDIR']; sys.path.insert(0,T)
from cells import SENS,OVER,RAND
NB='entries/stevenson-2020/reproduce_stevenson_2020.ipynb'; AT='attempts/stevenson-2020-01.yaml'
raw=open(NB).read(); n=json.loads(raw)
idx={c['id']:c for c in n['cells']}
src=lambda i:''.join(idx[i]['source'])
def put(i,s): idx[i]['source']=s.splitlines(keepends=True)
def sub(i,a,b):
    assert src(i).count(a)==1,(i,a); put(i,src(i).replace(a,b))
def cell(kind,cid,s,tags=None):
    c={'cell_type':kind,'id':cid,'metadata':({'tags':tags} if tags else {}),'source':s.splitlines(keepends=True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    return c
def after(i,*new):
    k=[c['id'] for c in n['cells']].index(i)+1
    n['cells'][k:k]=list(new)
r=yaml.safe_load(open(AT)); O={o['claim']:o for o in r['outcomes']}; F=r['findings']
def rep(o,a,b,key='notes'):
    assert o[key].count(a)==1,(a,o[key]); o[key]=o[key].replace(a,b)

# supplement
same='and the copy in the paper\'s supplement is the same file.'
new='and the paper\'s supplementary file has the same MD5 as it.'
for o in r['outcomes']:
    if same in o['notes']: rep(o,same,new)
sub('c000','supplementary material, which is this file)','supplementary material, whose file has the same MD5; compared outside this notebook, not run here)')
sub('c118',same,'and the paper\'s\nsupplementary file has the same MD5 as it (compared outside this notebook, not run here).')
sub('c118','The cell `finding-missing-measures` above lists the columns that exist for each of these.','In the data check above, the cell tagged `finding-missing-measures` ("Which of the paper\'s measurements\nthe workbook does not hold") lists the columns that exist for each of these.')
sub('c118','Of the 22 expected values','Of the 26 expected values'); rep(O['table3-hvlt-scores'],'Of the 22 expected values','Of the 26 expected values')

# fullness
sub('c037','day_p = pd.Series(','effects = pd.concat([day_anova(m).assign(rating=m) for m in ("hunger", "fullness", "thirst")])\nprint(f"\\nEffects with p < 0.05 (type 3): {int((effects.p < ALPHA).sum())} of {len(effects)}; smallest p of the others {effects.p[effects.p >= ALPHA].min():.3f}")\nday_p = pd.Series(')
def both(claim,md,a,b): rep(O[claim],a,b); sub(md,a,b)
both('table2-hunger-fullness-thirst-change-same','c038','The change in fullness differs between days','One of the nine absences fails. The change in fullness differs between days')
both('table2-hunger-fullness-thirst-change-same','c038','It is larger on Day 8 in both groups, by 5.8 in the WS-diet group (p = 0.290) and 9.8 in controls (p = 0.009).','It is larger on Day 8 in both groups, and within a group the change is significant only in controls (9.8, p = 0.009; WS-diet 5.8, p = 0.290).')
both('table2-hunger-fullness-thirst-change-same','c038','does not hold for fullness.','does not hold for fullness. Without the 30 participants outside an inclusion criterion it is still absent for fullness (p = 0.036, section on the inclusion criteria).'.replace('it is still absent for fullness','the day effect on fullness remains'))
# mood
sub('c044','print("\\nVariant, Day 29','swapped = data.assign(alert_1=-data.alert_1, alert_8=-data.alert_8)      # if the first rating of a day were the one after breakfast\nprint("Alertness with the two ratings of each day exchanged: Day x Group p =", round(day_anova("alert", data=swapped).set_index("effect").p["Day x Group"], 5),\n      "; mean change", {f"{g}, Day {k}": round(swapped[swapped.group == g][f"alert_{k}"].mean(), 2) for k in (1, 8) for g in (WS, CONTROL)})\nprint("\\nVariant, Day 29')
m='mood-arousal-no-group-differences'
both(m,'c045','d = 0.396), the same effect in both readings.','d = 0.396). The Day by State by Group effect of reading (b) is the same test as the Day by Group effect of reading (a), so the two readings are not independent confirmation.')
both(m,'c045','The outcome follows the criterion\'s threshold and is weak evidence against the paper\'s statement.','Exchanging the two ratings of a day would turn the signs and leave p unchanged. Without the 30 participants outside an inclusion criterion the effect is larger (p = 0.0022, d = 0.74), more than in at least 99% of random omissions of 30 (section on the inclusion criteria); that subset was examined after the outcome. The outcome follows the criterion\'s threshold, and over all 105 participants it is weak evidence against the paper\'s statement.')
O[m]['deviations'][1]=O[m]['deviations'][1].replace('the columns are only numbered.','the columns are only numbered, and no table of the paper checks the order. It cannot change a p-value.')
assert 'no table of the paper' in O[m]['deviations'][1]
# diary
sub('c012','print({k: round(float(v), 4)','from scipy import stats\nn, m = (53, 51), (10127.4, 8548.8)\nfor label, halves in (("half the width of each printed interval", (788.7, 773.7)), ("the wider side of each printed interval", (788.9, 803.7))):\n    var = [(h / stats.t.ppf(0.975, k - 1)) ** 2 * k for h, k in zip(halves, n)]       # variance of one participant\n    pooled = ((n[0] - 1) * var[0] + (n[1] - 1) * var[1]) / (sum(n) - 2)\n    t = (m[0] - m[1]) / (pooled * (1 / n[0] + 1 / n[1])) ** 0.5\n    print(f"p implied by the printed means and {label}: {2 * stats.t.sf(t, sum(n) - 2):.4f}")\nprint({k: round(float(v), 4)')
d='table2-diary-intake'
both(d,'c049','The energy values are not the paper\'s. The means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and p is 0.019 where the paper prints 0.003.','The outcome carries a reservation, as the energy values do not give the paper\'s numbers. The means are 10244.7 and 8836.7 KJ against 10127.4 and 8548.8, and p is 0.019 where the paper prints 0.003 and its own printed means and intervals imply about 0.005. Either the workbook differs from the diary data analysed or the table has errors.')
# subject 7
F[8]['statement']=F[8]['statement'].replace('subject 7 is the only one that fits all four.','subject 7 is the only one that fits all four. It suggests an omission and does not show one.')
# energy
after('c086',cell('code','c086b',OVER,['claim:energy-covariate-enlarges-effects']))
extra=' Most of the rise for wanting against liking comes from extrapolation. Breakfast energy is nearly fixed by group (r = 0.79 to 0.83; 5 to 9 of the 54 WS-diet participants are at or below the highest control), and the adjusted group difference grows from 12.9 to between 25.0 and 31.4 or more. With the group difference taken out of the covariate it stays at 12.9 and d is 0.482 to 0.490, against 0.475 without the covariate. With each day\'s own intake as a covariate that varies by day, a variant the criterion does not list, d is 0.387 for the three ratings and 0.495 for wanting against liking, also a small rise.'
extra=extra.replace('between 25.0 and 31.4 or more','between 25.0 and 32.1').replace('12.9','12.95')
o=O['energy-covariate-enlarges-effects']; o['notes']+=extra; put('c087',src('c087').rstrip('\n')+extra)
both('energy-covariate-enlarges-effects','c087','The Day 8 group difference barely changes (0.561 to 0.565).','The rise in the Day 8 group difference is negligible (0.561 to 0.565).')
o['deviations'].insert(1,'A covariate that varies by day is run as a variant only, as the criterion enters the covariate between participants.')
# sensitivity
intro='''## Without the participants outside the inclusion criteria

The Day 1 values of 30 participants fall outside the body mass index, DASS or WS-diet score limits of the
Method, Participants (data check). The paper's n and degrees of freedom need all 105, so the claims above
keep everyone. The main tests are repeated here without the 30, as a variant that decides no outcome.'''
concl='''Leaving out the 30 takes three significant results above 0.05: the three-way interaction (p = 0.183, d 0.37 to
0.31), its wanting against liking form (p = 0.117, d 0.47 to 0.37) and retention on Day 8 (p = 0.075, d 0.43
in both). This is what a smaller sample gives. Leaving out 30 participants at random takes them above 0.05 in
60 to 63%, 44 to 49% and 60 to 64% of draws, and gives a d as small in 21 to 23%, 19 to 24% and 46 to 49%.
The other results stay on the same side of 0.05: the group difference on Day 8 (p = 0.013), the change within the
WS-diet group (p = 0.047), the three correlations and the difference between groups in correlation. The alertness
interaction of `mood-arousal-no-group-differences` becomes stronger (p = 0.0022, d 0.40 to 0.74), which at most
0.6% of random draws reach.'''
after('c117',cell('markdown','c117a',intro),cell('code','c117b',SENS.rstrip('\n'),['sensitivity-inclusion-criteria']),cell('code','c117c',RAND.rstrip('\n'),['sensitivity-random-omission']),cell('markdown','c117d',concl))
for c,cid,s in (('wl-three-way-interaction','c060',' Without the 30 participants outside an inclusion criterion p is 0.183 and d 0.31; leaving out 30 at random gives p of 0.05 or more in 60 to 63% of draws.'),
            ('fig1ef-wanting-liking-interaction','c066',' Without the 30 participants outside an inclusion criterion p is 0.117 and d 0.37 (0.47 with all); leaving out 30 at random gives p of 0.05 or more in 44 to 49% of draws.'),
            ('table3-hvlt-day8-retention','c091',' Without the 30 participants outside an inclusion criterion p is 0.075 and d is unchanged at 0.43; leaving out 30 at random gives p of 0.05 or more in 60 to 64% of draws.')):
    O[c]['notes']+=s; put(cid,src(cid).rstrip('\n')+s.replace('; leaving out',' (section on the inclusion criteria below); leaving out'))
# findings
F[6]['statement']=F[6]['statement'].replace('where the paper prints 0.003.','where the paper prints 0.003 (its printed means and intervals imply about 0.005).')
F[7]['statement']+=' Without the 30, the three-way interaction, its wanting against liking form and Day 8 retention are no longer significant (p = 0.183, 0.117 and 0.075), as happens in about half or more of random omissions of 30.'
F[7]['statement']=F[7]['statement'].replace('as happens in about half or more of random omissions of 30','as happens in 44 to 64% of random omissions of 30')
F[9]['statement']=F[9]['statement'].replace('larger on Day 8.','larger on Day 8. It is the only one of the nine effects tested on hunger, fullness and thirst with p below 0.05.')
F[10]['statement']+=' Without the 30 participants outside an inclusion criterion it is stronger (p = 0.0022).'
assert '(p = 0.0022)' in F[10]['statement'] and 'only one of the nine' in F[9]['statement'] and 'imply about' in F[6]['statement'] and 'does not show one' in F[8]['statement']
# summary
s=src('c120'); k=s.index('**What was found about the dataset and the paper.**')
head=s[:k]
a='None of them bears on the paper\'s main findings, which match its\nprinted statistics.'
assert a in head
head=head.replace(a,'''The paper's main findings
match its printed statistics. The Discussion (paragraph 3) also cites the absence of an effect of time on fullness when
it argues that the breakfasts do not explain the group difference; the group part of that argument holds.

**What limits the outcomes.** Three main results are significant with all 105 participants and not without the 30
outside an inclusion criterion, a loss that omitting 30 at random also gives in 44 to 64% of draws. The larger
effects with breakfast energy as a covariate rest mostly on extrapolation, as energy is nearly fixed by group.
The diary energy values do not give the paper's means or p-value.''')
put('c120',head+'**What was found about the dataset and the paper.**\n\n'+'\n'.join('- '+f['statement'] for f in F))
json.dump(n,open(NB,'w'),indent=1,ensure_ascii='\\u' in raw); open(NB,'a').write('\n' if raw.endswith('\n') else '')

# verification
R={
'table1-groups-matched-at-baseline':('reproduced','Cell 16: smallest t-test p = 0.2335, gender p = 0.81 and 0.97, and 22 of 22 means are within tolerance. Every p exceeds 0.23. (Problem 11) The suspicion of a misprint in the control activity interval is supported: cell 16 gives a lower bound of 3693.4 against 3963.4 printed, which looks like transposed digits. (Problem 9) 30 of 105 participants fall outside at least one stated criterion on Day 1 values. Keeping them is right, since the paper\'s n and F values need all 105. No sensitivity run is shown.','The misprint was already recorded as a finding. A section was added that repeats the main tests without the 30 participants, with random omissions of 30 for comparison. Three main results are then no longer significant (three-way interaction, wanting against liking, Day 8 retention) and the alertness effect is stronger; the notes of those claims, the summary and finding 8 say so. Outcome unchanged.'),
'ws-diet-score-below-norm':('reproduced','Cell 18: pooled distance is 0.723 s.d. The separate groups give 0.804 and 0.638, so both readings hold.','No change.'),
'table2-breakfast-energy-higher':('reproduced','Cell 20: Group F = 227.7, p = 7.7e-28, WS higher. Day p = 0.53 and Day x Group p = 0.17. All four means fit.','No change.'),
'table2-breakfast-volume-same':('reproduced','Cell 22: all p >= 0.227, and the means fit.','No change.'),
'glucose-rises-across-breakfast':('reproduced','Cell 24: mean rise 1.84, F about 650, p < 1e-45.','No change.'),
'table2-glucose-change-same':('reproduced','Cell 26: all p >= 0.149, and the means fit.','No change.'),
'hunger-fullness-thirst-change-across-breakfast':('reproduced','Cell 28: all three p <= 2.4e-6, in the stated directions. (Problem 10) The second D1chthir column as Day 8 thirst is confirmed by its means (cell 8).','No change.'),
'table2-hunger-fullness-thirst-change-same':('not_reproduced','Cell 30: Day effect on fullness has p = 0.0197 (type III) and 0.0205 (type II). It stays below 0.05 when any one participant is left out (maximum 0.034). The 12 means all match, so the data agree with the paper but its "no effect" statement does not. (Problem 1) The Day effect should be described as contradicting one of nine absences. Hunger, thirst and every effect involving Group are null. Within groups, the change is significant only in controls (p = 0.009; WS p = 0.29).','The result and notes now say that one of nine absences fails and that the change within a group is significant only in controls. The notebook prints the count of effects. Outcome unchanged.'),
'table2-breakfast-evaluations-same':('reproduced','Cell 32: all p >= 0.16. All eight means are within tolerance, though the WS means differ slightly from Table 2. (Problem 8) Dropping subject 7 reproduces the four WS breakfast evaluation means. The cell is honestly labelled as a search made after the fact, and it is suggestive only.','Finding 9 now says that the search suggests an omission and does not show one.'),
'mood-arousal-no-group-differences':('not_reproduced','Cell 35: alertness Day x Group p = 0.047 under (a), and the same test under (b). The criterion fails on any p < 0.05. The result is fragile. (Problem 2) The failure rests on p = 0.047, uncorrected, among 8 tests in reading (a). It rises above 0.05 in 44 of 105 leave-one-out runs. The two readings are not independent confirmation, because (b)\'s Day x State x Group is algebraically the same test as (a)\'s Day x Group. "Not reproduced" follows the criterion but is weak evidence against the paper. (Problem 10) happy1 and happy2 (and the other moods) are assumed to be before and after breakfast, with no table to check against. Swapping them would flip signs but leave every p-value unchanged.','The result and notes now say that the two readings are the same test and not independent confirmation. The notebook prints the test with the two ratings exchanged (same p), and the deviation says that no table checks their order. The added run without the 30 participants outside an inclusion criterion gives a stronger effect (p = 0.0022), which the notes report as examined after the outcome. Outcome unchanged.'),
'anthropometrics-stable-across-days':('blocked','Weight, height and waist appear once each in the header (cell 3). Figshare\'s API lists one version with one file.',None),
'compliance-with-intervention':('blocked','There is no column for target food eaten, receipts or photographs. (Problem 11) The claim has no criterion, so it could not be judged by a stated rule if data appeared.','SUPNo question was put to a reader, as the report finds no misreading of the paper here; the claim has expected values with tolerances. '),
'table2-diary-intake':('reproduced','Cell 38: energy p = 0.019, saturated fat p = 5e-8, sugar p = 0.004. Welch agrees, and all six means are within tolerance. The printed p = 0.003 for energy is not matched. (Problem 7) The deposited diary values do not exactly give Table 2. The printed means and intervals themselves imply about 0.005. The deposit therefore differs from the analysed diary data, or the table contains errors. A plain "reproduced" should carry this note.','The result and notes now carry this reservation. The cell finding-diary-energy prints the p implied by the printed means and intervals, and finding 7 and the summary mention it. Outcome unchanged.'),
'table2-diary-macronutrients':('reproduced','Cell 40: protein p = 0.009 (lower), fat p = 0.0002 (higher), carbohydrate p = 0.69. The means fit.','No change.'),
'wl-rating-type-main-effect':('reproduced','Cell 43: F = 78.01 (III) and 77.38 (II). Liking falls least in all four cells.','No change.'),
'wl-three-way-interaction':('reproduced','Cell 46: F(2,206) = 3.555, p = 0.030.','The notes now give the result without the 30 participants outside an inclusion criterion (p = 0.183, d = 0.31). Outcome unchanged.'),
'wl-no-other-effects':('reproduced','Cell 48: smallest p = 0.155 under both types.','No change.'),
'fig1ef-wanting-liking-interaction':('reproduced','Cell 50: F = 5.80, p = 0.018. The gap falls from 18.1 to 8.6 in WS and rises from 16.7 to 20.2 in controls.','The notes now give the result without the 30 participants outside an inclusion criterion (p = 0.117, d = 0.37). Outcome unchanged.'),
'wl-other-pairs-no-interaction':('reproduced','Cell 52: p = 0.196 and 0.131, both above 0.13.','No change.'),
'fig1f-ws-group-day1-vs-day8':('reproduced','Cell 54: F(1,53) = 6.588, p = 0.013, smaller on Day 8.','No change.'),
'fig1e-controls-unchanged':('reproduced','Cell 56: p = 0.377.','No change.'),
'fig1ef-day8-group-difference':('reproduced','Cell 58: F = 8.107, p = 0.0053, WS smaller.','No change.'),
'day1-no-group-difference':('reproduced','Cell 60: p = 0.763.','No change.'),
'ws-group-day8-equivalent-decline':('not_reproduced','Cell 62: wanting falls 27.5 and liking 18.9, F(1,53) = 8.93, p = 0.004. The literal Discussion sentence also conflicts with the paper\'s own Results.','No change.'),
'prebreakfast-lower-ratings-ws':('blocked','Only pre minus post differences are deposited, and pre-breakfast levels cannot be recovered from them.',None),
'prebreakfast-no-group-interactions':('blocked','Same reason (only pre minus post differences are deposited, and pre-breakfast levels cannot be recovered from them).',None),
'energy-covariate-enlarges-effects':('reproduced','Cell 64: d rises for all three effects under every covariate reading run. The Day 8 rise is only 0.004. (Problem 3) Breakfast energy is almost determined by group (cell 20, Group d = 2.97), so the adjusted group effects rely heavily on extrapolation. The notebook does not say this. The Day 8 increase (d 0.561 to 0.565) is negligible. A covariate that varies by day within the three-way ANOVA was not run. The claims file does not list it either.','Added a cell with the range of breakfast energy by group, the effects with the group difference taken out of the covariate, and a run with a covariate that varies by day. The result and notes now say that most of the rise comes from extrapolation and that the Day 8 rise is negligible. Outcome unchanged.'),
'table3-hvlt-day8-retention':('reproduced','Cell 67: F = 4.716, p = 0.032, means 92.0 and 97.0. All bootstrap intervals exclude zero. The text does not say what was bootstrapped; the F test and both bootstrap intervals agree, so the outcome does not depend on it.','The notes now give the result without the 30 participants outside an inclusion criterion (p = 0.075, d = 0.43). Outcome unchanged.'),
'digit-span-day8-same':('reproduced','Cell 69: p = 0.225. Raw means 14.15 and 14.73 and adjusted means are within tolerance.','No change.'),
'table3-hvlt-day29-retention-same':('reproduced','Cell 71: p = 0.363, n = 102, and the means fit.','No change.'),
'digit-span-day29-same':('reproduced','Cell 73: p = 0.409, and the means fit.','No change.'),
'table3-hvlt-scores':('blocked','No trial or delayed-recall scores exist. Two of the 26 expected values (Day 1 retention) can be tested, and both match (cell 87). (Problem 4) Cell 86 says "Of the 22 expected values"; the claims file lists 26. (Problem 11) The claim has no criterion, so it could not be judged by a stated rule if data appeared.','SUPThe count is corrected to 26 in the notebook and the notes. No question was put to a reader, as the report finds no misreading of the paper here; the claim has expected values with tolerances. '),
'memory-and-craving-questionnaires-same':('blocked','There is no such column.',None),
'appetitive-control-score':('reproduced','Cell 76, reading (b): 9.455 (2.07 to 16.84) and -3.492 (-11.37 to 4.38). Reading (a) has the opposite signs.','No change.'),
'hvlt-appetitive-correlation-all':('reproduced','Cell 78: rho = 0.249, p = 0.010.','No change.'),
'fig2b-correlation-ws-group':('reproduced','Cell 80: rho = 0.4585, p = 0.00049, which is also below 0.001.','No change.'),
'fig2a-no-correlation-controls':('reproduced','Cell 82: rho = 0.0095, p = 0.947.','No change.'),
'correlations-differ-between-groups':('reproduced','Cell 85: Z = 2.416 (a) and 2.347 (b), p = 0.016 and 0.019.','No change.'),
}
sup='The section on blocked claims now points to the cell by its tag and says that the match with the paper\'s supplement was checked by MD5 outside the notebook (problems 5 and 6). Outcome unchanged.'
assert list(R)==list(O)
res=[]
for c,(o,why,resp) in R.items():
    assert o==O[c]['outcome'],c
    resp=sup if resp is None else (resp[3:]+sup if resp.startswith('SUP') else resp)
    res.append({'claim':c,'agrees':True,'outcome':o,'reason':why,'response':resp})
r['verifications']=[{'date':'2026-12-26','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':'Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module wsdiet.py and the claims file, with the paper\'s full text. The verifier tested the helper on synthetic data and checked Figshare\'s file list. It recomputed nothing from the workbook. Its report is transcripts/stevenson-2020/verifier-1-report.md.',
 'results':res}]
open(AT,'w').write(yaml.safe_dump(r,sort_keys=False,width=100,allow_unicode=True))
P='entries/stevenson-2020/README.md'; t=open(P).read()
a="The analyses behind the paper's main findings give its printed statistics.\n"; assert a in t
t=t.replace(a,a+"Three of those results, the two wanting and liking interactions and memory retention on Day 8, are not significant\nwithout the 30 participants whose Day 1 values fall outside an inclusion criterion. Leaving out 30 participants at\nrandom has the same effect in 44 to 64% of draws.\n").replace('It takes under a minute.','It takes about two minutes.')
open(P,'w').write(t)
P='entries/stevenson-2020/entry.yaml'; t=open(P).read(); open(P,'w').write(t.replace('runtime_minutes: 1','runtime_minutes: 2'))
E
python3 $TMPDIR/edit.py && git diff --stat && (time python tools/entry.py all entries/stevenson-2020) 2>&1 | tail -30; date -u
```

```
attempts/stevenson-2020-01.yaml                    | 373 ++++++++++++++++++---
 entries/stevenson-2020/README.md                   |   5 +-
 entries/stevenson-2020/entry.yaml                  |   2 +-
 .../stevenson-2020/reproduce_stevenson_2020.ipynb  | 222 +++++++++++-
 4 files changed, 544 insertions(+), 58 deletions(-)
Installed kernelspec registry-stevenson-2020 in executed/stevenson-2020/.venv/share/jupyter/kernels/registry-stevenson-2020
0 error(s)
pass  reproduce_stevenson_2020.ipynb  (79 s)

real	1m35.297s
user	1m13.104s
sys	0m4.378s
Sat Dec 26 06:01:17 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/stevenson-2020/reproduce_stevenson_2020.ipynb'))
for c in n['cells']:
    if c['id'] in ('c012','c037','c038','c044','c045','c049','c060','c066','c086b','c087','c091','c117a','c117b','c117c','c117d','c118','c120'):
        print('===',c['id']); 
        if c['cell_type']=='markdown': print(''.join(c['source'])[:3800])
        for o in c.get('outputs',[]):
            if o.get('name')=='stderr' or o['output_type']=='error': print('!!',o)
            t=''.join(o.get('text',''))
            if c['id']=='c037': t=t[-900:]
            if c['id']=='c044': t=t[-1500:]
            print(t)
    for o in c.get('outputs',[]):
        if o.get('name')=='stderr': print('STDERR in',c['id'],o['text'][:300])
E
grep -nE "—|–|[Rr]ather" entries/stevenson-2020/* attempts/stevenson-2020-01.yaml | cut -c1-200; git status --short
```

```
=== c012
    variable   group  n    mean  ci_low  ci_high
diary_energy WS-diet 53 10244.7  9486.2  11003.3
diary_energy control 51  8836.7  7921.8   9751.5
Table 2: WS-diet 10127.4 (9338.9 to 10916.3), control 8548.8 (7745.1 to 9292.5); Results: p = 0.003
p implied by the printed means and half the width of each printed interval: 0.0050
p implied by the printed means and the wider side of each printed interval: 0.0059
{'t': 2.3865, 'p': 0.0189, 'd': 0.4681}

=== c037
6 0.2076 105
        Day    1  103  5.613    570 0.01969 0.4669 105
Day x Group    1  103 0.3732    570  0.5426 0.1204 105

fullness, type 2
      effect  df1  df2      F    MSE       p      d   n
      Group    1  103   1.11 1506.6  0.2946 0.2076 105
        Day    1  103  5.536    570 0.02053 0.4637 105
Day x Group    1  103 0.3732    570  0.5426 0.1204 105

[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 455,472p paper/10.1098-rsos.191338.txt | cut -c1-110
cat > $TMPDIR/edit2.py <<'E'
import json,yaml
NB='entries/stevenson-2020/reproduce_stevenson_2020.ipynb'; AT='attempts/stevenson-2020-01.yaml'
raw=open(NB).read(); at=open(AT).read(); n=json.loads(raw); r=yaml.safe_load(at)
C={c['id']:c for c in n['cells']}
def sub(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a); C[i]['source']=s.replace(a,b).splitlines(keepends=True)
def note(cl,a,b):
    o=next(o for o in r['outcomes'] if o['claim']==cl); assert o['notes'].count(a)==1,a; o['notes']=o['notes'].replace(a,b)
sub('c117c','''checks = {
    "wl-three-way-interaction": lambda d: wl_anova(["want", "liking", "more"], data=d).set_index("effect").loc["Rating x Day x Group"],
    "fig1ef-wanting-liking-interaction": lambda d: wl_anova(["want", "liking"], data=d).set_index("effect").loc["Rating x Day x Group"],
    "table3-hvlt-day8-retention": lambda d: wsdiet.ancova(d, "ret_8", "ret_1"),
    "mood-arousal-no-group-differences": lambda d: day_anova("alert", data=d).set_index("effect").loc["Day x Group"]}
''','''day_change = lambda name: (alert[f"{name}_8"] - alert[f"{name}_1"]).to_numpy()
ratings = np.column_stack([day_change(s) for s in ("want", "liking", "more")])
# An interaction with Group is a comparison of the groups on contrasts of the cells, one column per contrast.
contrasts = {"wl-three-way-interaction": ratings @ np.linalg.svd(np.eye(3) - 1 / 3)[0][:, :2],
             "fig1ef-wanting-liking-interaction": ratings[:, [0]] - ratings[:, [1]],
             "mood-arousal-no-group-differences": day_change("alert")[:, None]}


def group_test(v, picks):
    """p and d of the group comparison on contrasts v for each row of picks (38 WS-diet, then 37 control)."""
    x, q, n = v[picks], v.shape[1], picks.shape[1]
    a, b = x[:, :38], x[:, 38:]
    within = ((a - a.mean(1, keepdims=True)) ** 2).sum((1, 2)) + ((b - b.mean(1, keepdims=True)) ** 2).sum((1, 2))
    between = 38 * 37 / 75 * ((a.mean(1) - b.mean(1)) ** 2).sum(1)
    f = between / (within / (n - 2))
    return stats.f.sf(f, q, q * (n - 2)), 2 * np.sqrt(f / (n - 2))


def run(claim, picks):
    if claim in contrasts:
        return group_test(contrasts[claim], picks)
    res = [wsdiet.ancova(alert.iloc[i], "ret_8", "ret_1") for i in picks]
    return np.array([r["p"] for r in res]), np.array([r["d"] for r in res])


''')
sub('c117c','for claim, test in checks.items():\n    observed = test(alert[~outside])\n','''eligible = np.concatenate([np.flatnonzero((df.group == g) & ~outside) for g in (WS, CONTROL)])[None]
print("The vectorised tests give the p-values of the table above:", {c: round(float(run(c, eligible)[0][0]), 4) for c in
      ("wl-three-way-interaction", "fig1ef-wanting-liking-interaction", "table3-hvlt-day8-retention", "mood-arousal-no-group-differences")})
for claim in ("wl-three-way-interaction", "fig1ef-wanting-liking-interaction", "table3-hvlt-day8-retention", "mood-arousal-no-group-differences"):
    observed = run(claim, eligible)[1][0]
''')
sub('c117c','''        draws = [test(alert.iloc[np.concatenate([rng.choice(ws_rows, 38, replace=False), rng.choice(control_rows, 37, replace=False)])])
                 for _ in range(N_DRAWS)]
        p, d = np.array([r["p"] for r in draws]), np.array([r["d"] for r in draws])
''','''        p, d = run(claim, np.array([np.concatenate([rng.choice(ws_rows, 38, replace=False), rng.choice(control_rows, 37, replace=False)])
                                    for _ in range(N_DRAWS)]))
''')
sub('c117c','observed["d"], "median','observed, "median'); s=''.join(C['c117c']['source']).replace('observed["d"]','observed'); C['c117c']['source']=s.splitlines(keepends=True)
sub('c044','round(swapped[swapped.group == g][f"alert_{k}"].mean(), 2)','round(float(swapped[swapped.group == g][f"alert_{k}"].mean()), 2)')
sub('c117d','This is what a smaller sample gives. Leaving','The loss of 30 participants is enough to explain this. Leaving')
sub('c066','d 0.37 (0.47 with all) (section on the inclusion criteria below)','d 0.37, against 0.47 with all (section on the inclusion criteria below)')
note('fig1ef-wanting-liking-interaction','d 0.37 (0.47 with all)','d 0.37, against 0.47 with all')
e='energy-covariate-enlarges-effects'
for f in (lambda a,b:sub('c087',a,b),lambda a,b:note(e,a,b)): f('is nearly fixed by group','is strongly tied to group')
sub('c120','''The larger
effects with breakfast energy as a covariate rest mostly on extrapolation, as energy is nearly fixed by group.''','''The larger
wanting against liking effect with breakfast energy as a covariate rests mostly on extrapolation, as energy is strongly tied to group.''')
open(NB,'w').write(json.dumps(n,indent=1,ensure_ascii='\\u' in raw)+('\n' if raw.endswith('\n') else ''))
open(AT,'w').write(yaml.safe_dump(r,sort_keys=False,width=100,allow_unicode=True))
for p,a,b in (('entries/stevenson-2020/README.md','about two minutes','about a minute'),('entries/stevenson-2020/entry.yaml','runtime_minutes: 2','runtime_minutes: 1')):
    t=open(p).read(); assert a in t; open(p,'w').write(t.replace(a,b))
E
python3 $TMPDIR/edit2.py && python tools/entry.py all entries/stevenson-2020 2>&1 | tail -5
python3 - <<'E'
import json
n=json.load(open('executed/stevenson-2020/reproduce_stevenson_2020.ipynb'))
for c in n['cells']:
    for o in c.get('outputs',[]):
        if o.get('name')=='stderr': print('STDERR',c['id'],o['text'][:300])
        if c['id']=='c117c': print(o.get('text') if isinstance(o.get('text'),str) else ''.join(o.get('text',[])))
        if c['id']=='c044' and 'exchanged' in ''.join(o.get('text','')): print([l for l in ''.join(o['text']).splitlines() if 'exchanged' in l])
E
grep -nE "—|–|\b[Rr]ather\b" entries/stevenson-2020/*.{md,yaml,py,ipynb} attempts/stevenson-2020-01.yaml | cut -c1-200; grep -c "agrees: true" attempts/stevenson-2020-01.yaml; ls tests | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The round 1 revision of `stevenson-2020-01` is done, and **no outcome changed**. The verifier agreed with all 38: 29 reproduced, 3 not reproduced and 6 blocked. The entry passes its checks with 0 errors and runs in 40 s. Nothing is committed.

## Added
- **Ineligible participants:** I repeated the main tests without the 30 participants whose Day 1 values fall outside an inclusion criterion.
  - **Three results lose significance:** these are the three-way interaction (p = 0.183), wanting against liking (p = 0.117) and Day 8 retention (p = 0.075). Leaving out 30 participants at random does the same in 44 to 64% of draws, so the smaller sample is enough to explain it.
  - **The alertness effect gets stronger:** p goes from 0.047 to 0.0022, which at most 0.6% of random draws match. The notes say this was examined after the outcome was set.
- **Breakfast energy as a covariate:** I added the energy range by group, a run with the group difference removed from the covariate, and a run where it varies by day. Most of the larger wanting against liking effect comes from extrapolation, and the notes now say so.
- **Diary energy:** Table 2's own means and intervals imply p of about 0.005, against 0.003 printed and 0.019 in the workbook. The outcome stays reproduced, with this reservation stated.
- **Mood ratings:** exchanging the two ratings of each day flips the signs of the alertness changes but leaves p unchanged.

## Corrected
- **HVLT scores:** the count of expected values is now 26, not 22.
- **Cell reference:** the blocked-claims section now points to the right cell.
- **Paper's supplement:** the notebook now says the match with the deposited file was checked by MD5 outside the notebook.
- **Fullness:** described as one of nine absences failing, significant within a group only in controls.
- **Mood:** the two readings are described as the same test, not independent confirmation.
- **Subject 7:** the omission is described as suggested, not shown.

The attempt record now holds round 1, with the verifier's reason and my reply for each claim. The README, summary and findings match the new numbers, and the findings keep their order.

## Not done
- **No question to a reader:** the verifier found no misreading of the paper that changes a test. It noted that two blocked claims have no criterion, but both have expected values with tolerances.
- **Not checkable from the deposit:** how retention was computed, and the averaging over foods and diary days.
- **No `critical` findings or `proposed` changes:** there were none to record.

## End of run

24 turns, 8 minutes, $2.25 at API prices, result: success.
