# broadway-2018 · verifier-2 · run 52966764808

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -80; wc -c *; cat round-1-report.md; cat README*
```

```
.:
total 360
drwxr-xr-x 6 runner runner    4096 Dec 31 13:00 .
drwxr-xr-x 8 runner runner    4096 Dec 31 13:00 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 31 12:43 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 31 12:43 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 31 13:00 .claude
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.development
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.local
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.production
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.test
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .env.test.local
drwx------ 2 runner runner    4096 Dec 31 13:00 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 31 12:43 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 31 12:43 .github
-rw-r--r-- 1 runner runner       0 Dec 31 13:00 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 31 12:43 .idea
[... 239 more lines not kept]
```

**Agent calls Bash**

```bash
cat broadway-2018-01.yaml | head -c 30000
```

```
schema_version: 3
id: broadway-2018-01
datasets:
- archive: openneuro
  id: ds003519
  version: 1.1.0
  doi: 10.18112/openneuro.ds003519.v1.1.0
  relation: primary
paper: doi:10.3758/s13415-018-0584-6
date: '2026-12-31'
entry: broadway-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 457 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +30001 broadway-2018-01.yaml
```

```
h N was used?'
  deviations:
  - Drug and placebo sessions are taken from Placebo_Sessions.mat, against participants.tsv and NSF_Metadata.xlsx,
    which give the opposite order for all 27 people. The outcome is the same under either order.
  - The probe's place is not in the events files. It is recovered from the task code's shuffle, exactly
    for 46 of the 50 sessions used and from the errors and the onset jitter for 3 more; one trial of sub-008
    stays open and is run both ways.
  - Run with N = 22, the people used here; N = 25 is shown.
- claim: table3-ospan-fa-in
  outcome: reproduced
  notebook: reproduce_broadway_2018.ipynb
  output: claim:table3-ospan-fa-in
  notes: r = -.117, p = .603 (cabergoline) and -.270, p = .225 (placebo) under (a); the smallest p over
    all readings is .225. The paper's .245 and -.214 are found on the 12 probes not on a distractor.
  deviations:
  - Drug and placebo sessions are taken from Placebo_Sessions.mat, against participants.tsv and NSF_Metadata.xlsx,
    which give the opposite order for all 27 people. The outcome is the same under either order.
  - The probe's place is not in the events files. It is recovered from the task code's shuffle, exactly
    for 46 of the 50 sessions used and from the errors and the onset jitter for 3 more; one trial of sub-008
    stays open and is run both ways.
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 broadway-2018.yaml; ls -la paper
```

```
# Claims for Broadway et al. (2018), "Dopamine D2 agonist affects visuospatial working
# memory distractor interference depending on individual differences in baseline working memory
# span", doi:10.3758/s13415-018-0584-6, on OpenNeuro dataset ds003519.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6686845, JATS XML flattened to text), with
# the Method, Results, figure legends and Tables 1 to 4. The text names no supplement of its own. Not
# supplied: the images of Figures 1 to 5 and the reference list. No value was read from a figure;
# every number below is printed in the text, a legend or a table.
# Code: the paper links no code and no data. It names E-Prime and Psychophysics Toolbox for the tasks
# and no statistics software, so no open detail is settled by code.
# Seen of the dataset: the registry's match record (papers/match/openneuro-ds003519.yaml) and its entry
# in targets/openneuro.json, which prints the title, 27 subjects, two sessions and a summary of file
# names. No file of the dataset was opened. No criterion was changed for what was seen.
#
# Data the paper used (Method; Results, Ospan).
# - 30 healthy people took part (12 female); 3 did not complete the study because of adverse reactions
#   to cabergoline; 2 of the other 27 were excluded as low Ospan outliers. Final N = 25 (age 18 to 26,
#   M = 20.56, SD = 2.256, 12 female).
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 broadway-2018.yaml
```

```
KΔ showed a significant effect of drug, F (1, 23) = 9.358, p = .006, η p 2
    =.289 ... The main effect of drug was a greater decrement in VSWM capacity (more negative KΔ
    scores) under cabergoline ( M = −.163, SE = .054) versus placebo ( M = −.125, SE = .060)
  statistics:
  - test: one-way repeated-measures ANCOVA with Ospan as covariate, effect of drug
    statistic: F(1, 23) = 9.358, partial eta squared = .289
    p: 0.006
    n: 25 participants
  depends_on:
  - ospan-final-sample
  expected:
  - quantity: mean KΔ, cabergoline
    value: -0.163
    tolerance: 0.054
  - quantity: mean KΔ, placebo
    value: -0.125
    tolerance: 0.06
  criterion: KΔ by M3; ANCOVA with drug within subjects and Ospan as covariate. The printed F fits only
    raw, uncentred Ospan, reading (a) of O2, by which drug is tested at an Ospan of zero; the outcome
    is judged on (a) and marked as resting on that assumption. Reproduced when both means are within
[... 432 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'\n=== [{i}] {c["cell_type"]} ec={c.get("execution_count")}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- out',o['output_type'])
        d=o.get('data',{})
        print(''.join(o.get('text',d.get('text/plain',''))), 'IMG' if 'image/png' in d else '', o.get('evalue',''))
E
python3 -I $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
2246  19122 146630 /tmp/claude-1001/nb.txt

=== [0] markdown ec=None
# Reproducing Broadway et al. (2018) from ds003519

Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interference depending on individual differences in baseline working memory span. *Cognitive, Affective, & Behavioral Neuroscience*. [doi:10.3758/s13415-018-0584-6](https://doi.org/10.3758/s13415-018-0584-6). The claims file was written from the full text in PubMed Central (PMC6686845).

Dataset: [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003519.v1.1.0. The paper cites no version. 1.1.0 is the newest, and it differs from the only other one, 1.0.0, in `CHANGES` and `dataset_description.json` alone (shown below).

What it holds: EEG and trigger codes of the visuospatial working memory task for 27 people in two sessions, the task code with its trial list, and spreadsheets with Ospan. The paper reports behaviour only, so the EEG is not read. Nothing comes from outside the dataset.

How K is scored here: from the trigger codes, by the claims file's methods M1 to M8 and its readings O1 to O5. Two things are not in the events files and are worked out below: which negative probes lay on a distractor, and which session was the drug, on which the dataset's files disagree.

No random numbers are drawn for any result. The random numbers in the search for each session's trial order repeat those of the task code.

All 33 claims of `claims/broadway-2018.yaml` are tested and none is blocked. They are the headings of the sections below.

| Claim | Status |
|---|---|
| ospan-final-sample | tested |
[... 405 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
th ways.

### Which session was the drug

Three files give the order of drug and placebo.

=== [14] code ec=8
ps = pd.Series(np.where(placebo_sessions > 400, 2, 1), index=placebo_sessions % 100 + 300).reindex(people.Original_ID)
people["placebo_mat"] = ps.to_numpy()                                             # Placebo_Sessions.mat: 300s first, 400s second session (README)
people["placebo_tsv"] = np.where(people.sess1_Drug == "Placebo", 1, 2)            # participants.tsv
people["placebo_nsf"] = 3 - nsf["DRUG SESSION"].reindex(people.Original_ID).to_numpy().astype(int)   # NSF_Metadata.xlsx
print("Placebo session by each file (first five people):\n" + people[["Original_ID", "placebo_tsv", "placebo_nsf", "placebo_mat"]].head().to_string())
print("\nparticipants.tsv agrees with NSF_Metadata.xlsx in", int((people.placebo_tsv == people.placebo_nsf).sum()), "of 27; with Placebo_Sessions.mat in", int((people.placebo_tsv == people.placebo_mat).sum()), "of 27")
readme = v.read(files, "README").decode(errors="replace")
print("\nREADME, signed by an author:", readme[readme.index("Subjects had IDs"):readme.index("Task included")].strip())
print("\nBP_AFFECT.m, the authors' script:\n" + "\n".join(v.read(files, RES + "BP_AFFECT.m").decode(errors="replace").splitlines()[10:19]))
final = people[people.ospan >= people.ospan.mean() - 2 * people.ospan.std()]
def by_drug(col):
    return {(s, "P" if ses == final.loc[s, col] else "C"): t for (s, ses), t in trials.items() if s in final.index}
paper_K = pd.DataFrame({"paper mean": [2.410, 2.554, 2.285, 2.390, 3.256, 3.456], "paper SE": [.092, .073, .127, .071, .214, .141]}, index=pd.MultiIndex.from_tuples(v.CELLS))
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

```
2  0.038                    0.102
       mat    b     1.335 0.259  0.053                    0.132
       mat    c     0.494 0.489  0.020                    0.066
       mat task     1.453 0.240  0.057                    0.150
       tsv    a     0.941 0.342  0.038                   -0.102
       tsv    b     1.335 0.259  0.053                   -0.132
       tsv    c     0.494 0.489  0.020                   -0.066
       tsv task     1.453 0.240  0.057                   -0.150
paper: F(1, 24) = 1.453, p = .240, eta2p .057
  

=== [35] markdown ec=None
**Result: reproduced.** There is no main effect of drug: F(1, 24) = 0.94, p = .342 under (a), and p of .259 and .489 under (b) and (c). K differs by 0.102 between drugs.

=== [36] markdown ec=None
### k-no-condition-by-drug

> Without regard to WM span, the effect of drug on K does not differ between conditions.

(Results, VSWM capacity, paragraph 1)
[... 471 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | head -c 29500; cat vswm.py | head -c 16000
```

```
<persisted-output>
Output too large (44.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b1494a30-2e76-42d0-bb5a-0bf02e820503/tool-results/bogbvz17y.txt

Preview (first 2KB):
    mat task    -0.222     -0.046   -0.100    -0.210
       tsv    a     0.000     -0.222   -0.220    -0.100
       tsv    b     0.009     -0.231   -0.260    -0.060
       tsv    c     0.044     -0.222   -0.240    -0.094
       tsv task    -0.046     -0.222   -0.210    -0.100

high = 68 or more (shown only):
drug order   O1  high cab  high plac  low cab  low plac
       mat    a    -0.200     -0.008   -0.108    -0.252
       mat    b    -0.208      0.000   -0.060    -0.300
       mat    c    -0.200      0.030   -0.101    -0.276
       mat task    -0.200     -0.048   -0.108    -0.240
       tsv    a    -0.008     -0.200   -0.252    -0.108
       tsv    b     0.000     -0.208   -0.300    -0.060
       tsv    c     0.030     -0.200   -0.276    -0.101
       tsv task    -0.048     -0.200   -0.240    -0.108
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt | head -c 28500 | tail -c 26500
```

```
), "SE high": r.D.DD[hi].sem(), "t low v high": b.statistic, "p low v high": b.pvalue, "t high": h.statistic, "p high": h.pvalue, "t low": l.statistic, "p low": l.pvalue}
for s in SPLITS:
    print(f"\nhigh = {s} ({'decides' if s == SPLIT else 'shown only'}):")
    show("fig2b-group-tests-not-significant", lambda r: fig2bt(r, s), "all", variant=SPLIT_LABEL[s])
m = T.D.index != "sub-009"
hi = SPLITS[SPLIT](T.os)
b = stats.ttest_rel(T.D.P[hi & m], T.D.C[hi & m])
print(f"\nTask code's score without sub-009 (19 unanswered trials under placebo): high group t({int((hi & m).sum()) - 1}) = {b.statistic:.3f}, p = {b.pvalue:.3f}")
print("paper: KDD .110 (.140) low, -.175 (.131) high; t = 1.485, p = .151; high t = 1.334, p = .207; low t = -.783, p = .450")
--- out stream

high = above 68 (decides):
drug order   O1  KDD low  SE low  KDD high  SE high  t low v high  p low v high  t high  p high  t low  p low
       mat    a    0.120   0.144    -0.222    0.093         2.024         0.055   2.382   0.035 -0.834  0.422
       mat    b    0.200   0.159    -0.240    0.094         2.430         0.023   2.550   0.025 -1.261  0.233
       mat    c    0.146   0.151    -0.266    0.082         2.447         0.022   3.228   0.007 -0.966  0.355
       mat task    0.110   0.140    -0.175    0.131         1.485         0.151   1.334   0.207 -0.783  0.450
       tsv    a   -0.120   0.144     0.222    0.093        -2.024         0.055  -2.382   0.035  0.834  0.422
       tsv    b   -0.200   0.159     0.240    0.094        -2.430         0.023  -2.550   0.025  1.261  0.233
       tsv    c   -0.146   0.151     0.266    0.082        -2.447         0.022  -3.228   0.007  0.966  0.355
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116400 $TMPDIR/nb.txt | head -c 29000
```

```
r(18) = -.535, p = .015 (tolerance .0535)
  

=== [108] markdown ec=None
**Result: not reproduced.** r = -.347, p = .113 in 22 people under (a), and -.293 to -.347 over all readings, none significant. The probes that were not on a distractor give the paper's -.535.

=== [109] markdown ec=None
### fig5b-fa-in-placebo-kdeltadd

> The FA-in error rate under placebo is not significantly correlated with KΔDD (r = .363).

(Figure 5B legend; Table 3)

=== [110] code ec=42
def f5b(q):
    x, p = v.pearson(q.r.P, q.DD)
    return absent(p), {"N": len(q.r), "r": x, "p": p}
show("fig5b-fa-in-placebo-kdeltadd", f5b, "all", fa)
print("paper: r(18) = .363, p = .116")
--- out stream
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +145300 $TMPDIR/nb.txt; cat vswm.py
```

```
le                                      all        not                   not     not, reproduced                    not
             fa-in-no-drug-effect                                      all reproduced            reproduced          reproduced             reproduced
 fig5a-fa-in-cabergoline-kdeltadd                                      any        not                   not          reproduced                    not
     fig5b-fa-in-placebo-kdeltadd                                      all reproduced            reproduced          reproduced             reproduced
       fig5ab-correlations-differ                                      all        not                   not          reproduced                    not
               table3-ospan-fa-in                                      all reproduced            reproduced          reproduced             reproduced
  table3-ospan-kdeltadd-subsample                                      any    partial               partial partial, reproduced                    not
  table4-fa-in-cabergoline-unique                                      any reproduced   partial, reproduced partial, reproduced                    not
  table4-fa-in-placebo-not-unique                                      all reproduced            reproduced          reproduced                    not
  
"""Loading and measures for the visuospatial working memory task of OPENNEURO:ds003519.

Reads snapshot 1.1.0 from OpenNeuro into memory (nothing is written to disk). Methods are those of
Broadway et al. (2018), cited through the letters M1 to M8 and O1 to O5 of the claims file
(claims/broadway-2018.yaml).

What the task's own code (stimuli/McNabb WM/WM.m, in the dataset) fixes and is used here:
- `lptwrite(888, type)`: trigger 1 = Condition 3, 2 = Condition 3+2, 3 = Condition 5.
- `lptwrite(888, 100+in)`: 101 = probe on a target, 100 = probe elsewhere.
- `201` is sent for a correct answer and `200` for an error; nothing is sent without an answer.
[... 376 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import json,re
import numpy as np
from scipy import stats
nb=json.load(open('reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    md=c['metadata']
    if c['cell_type']=='code': print(i,c.get('id'),{k:v for k,v in md.items() if k in('tags','name','label','encore')} )
t=''.join(''.join(o.get('text','')) for o in nb['cells'][19]['outputs'])
A=[];T=[]
for l in t.split('K by the task')[0].splitlines():
    if l.startswith('sub-'): A.append([l[:7]]+[float(x) for x in l.split()[1:]])
for l in t.split("K by the task code's score:")[1].split('Unanswered')[0].splitlines():
    if l.startswith('sub-'): T.append([float(x) for x in l.split()[1:]])
n=np.array([a[0] for a in A]);A=np.array([a[1:] for a in A]);T=np.array(T);os_=A[:,0]
for nm,K in(('a',A[:,1:7]),('task',T)):
    P=K[:,2]-K[:,0];C=K[:,3]-K[:,1];D=C-P;hi=os_>68
    f=lambda y,m=slice(None):tuple(round(x,3) for x in stats.pearsonr(os_[m],y[m]))
    print(nm,K.mean(0).round(3),'P',f(P),'C',f(C),'DD',f(D),'3C',f(K[:,1]))
    print(' hi',stats.ttest_rel(P[hi],C[hi]),'lo',stats.ttest_rel(P[~hi],C[~hi]).pvalue,'btw',stats.ttest_ind(D[~hi],D[hi]).pvalue)
    print(' no009',f(P,n!='sub-009'), 'LOO sig',[ (s,f(P,n!=s)) for s in n if f(P,n!=s)[1]<.05][:4])
    print(' hi LOO',[(s,round(stats.ttest_rel(P[hi&(n!=s)],C[hi&(n!=s)]).pvalue,3)) for s in n[hi]])
E
python3 -I $TMPDIR/c.py; grep -n -i -E "encod|median|Mdn|normaliz|z-scor|p = .019|FA-in" paper/*.txt | cut -c1-1500 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re,html
s=' '.join(open('paper/10.3758-s13415-018-0584-6.txt').read().split())
n=lambda x:re.sub(r'[\s,;.()]+','',x).replace('−','-').lower()
S=n(s)
import yaml
c=yaml.safe_load(open('broadway-2018.yaml'))
for k in c['claims']:
    q=k.get('quote')
    if q:
        for p in q.split(' ... '):
            if n(p) not in S: print(k['id'],'|',p[:200])
a=yaml.safe_load(open('broadway-2018-01.yaml'))
from collections import Counter
print(len(c['claims']),len(a['outcomes']),Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')])
print([k['id'] for k in c['claims']]==[o['claim'] for o in a['outcomes']])
print([(i+1,f['kind'],f.get('severity'),f.get('output')) for i,f in enumerate(a['findings'])])
i=s.find('Distractor-filtering versus load'); print(s[i:i+6500])
j=s.find('Five individuals'); print('=====',s[j-2500:j+5500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import numpy" ; which -a python3 uv; cat > $TMPDIR/e.py <<'E'
import json,math
nb=json.load(open('reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': print(i,c.get('id'),{k:v for k,v in c['metadata'].items() if k!='execution'},[o.get('metadata') for o in c['outputs']][:1])
t=''.join(''.join(o.get('text','')) for o in nb['cells'][19]['outputs'])
def r(x,y):
    mx,my=sum(x)/len(x),sum(y)/len(y)
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
def tt(d):
    m=sum(d)/len(d);return m/math.sqrt(sum((x-m)**2 for x in d)/(len(d)-1)/len(d))
R=lambda s:[(l[:7],[float(x) for x in l.split()[1:]]) for l in s.splitlines() if l.startswith('sub-')]
A=R(t.split('K by the task')[0]);T=R(t.split("K by the task code's score:")[1].split('Unanswered')[0])
O={s:v[0] for s,v in A}
for nm,rows in(('a',[(s,v[1:7]) for s,v in A]),('task',T)):
    P={s:v[2]-v[0] for s,v in rows};C={s:v[3]-v[1] for s,v in rows};S=list(P)
    f=lambda D,S:round(r([O[s] for s in S],[D[s] for s in S]),3)
    D={s:C[s]-P[s] for s in S};H=[s for s in S if O[s]>68];L=[s for s in S if O[s]<=68]
    print(nm,'means',[round(sum(v[k] for _,v in rows)/25,3) for k in range(6)],'rP',f(P,S),'rC',f(C,S),'rDD',f(D,S),'t hi',round(tt([-D[s] for s in H]),3),'t lo',round(tt([-D[s] for s in L]),3))
    # r crit df22 .4044 ; t crit df11 2.201
    print('  LOO rP',{s:f(P,[x for x in S if x!=s]) for s in S if (f(P,[x for x in S if x!=s])>.4044)==(nm=='task')})
    print('  LOO t hi',{s:round(tt([-D[x] for x in H if x!=s]),2) for s in H})
E
python3 $TMPDIR/e.py
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
1 cell-001 {} [None]
3 cell-003 {'tags': ['sanity']} [None]
4 cell-004 {} [None]
6 cell-006 {'tags': ['finding-response-labels']} [None]
8 cell-008 {'tags': ['finding-missing-triggers']} [None]
10 cell-010 {'tags': ['finding-distractor-location']} [None]
12 cell-012 {} [None]
14 cell-014 {'tags': ['finding-drug-labels']} [None]
15 cell-014b {} [None]
17 cell-016 {} []
19 cell-016c {} [None]
22 cell-019 {'tags': ['claim:ospan-final-sample']} [None]
[... 43 more lines not kept]
```

**Agent**

# Verifier report, round 2: broadway-2018-01

Cell indices are 0-based positions in the re-executed notebook. My round-1 numbers referred to the stripped copy.

I did not re-run the notebook or download the data. I recomputed the K means, the three Ospan correlations with KΔ and KΔDD, and the within-group t tests from the per-person table in cell 19. They match cells 31, 79, 82, 85 and 91.

## 1. Outcomes and assumptions

**I agree with all 33 outcomes.** The attempt record has 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked, for the same 33 claims in the same order as the claims file.

- **Partially reproduced:** dprime-same-results, fig3c-ospan-kdeltadd, table3-ospan-kdeltadd-subsample.
- **Not reproduced:** fig2b-group-tests-not-significant, fig3a-ospan-kdelta-placebo, fig4-partial-correlations, fa-in-subsample, fig5a-fa-in-cabergoline-kdeltadd, fig5ab-correlations-differ.
- **Reproduced:** all the others.

**Assumptions.** Twelve outcomes have `assumed: true`. Each assumption is stated and reasonable.

| Assumption | Claims | Judgement |
|---|---|---|
| Drug order of `Placebo_Sessions.mat` | table1, fig4-ospan-k3, table2-other-cells, kdelta-drug-effect, fig2b-crossover, fig3b, fig3ab, fig3c, table3-subsample, both table4 claims | Reasonable for testing the paper's own analysis. The record says the true direction is unresolved. |
| Raw Ospan | omnibus-ancova, kdelta-drug-effect | Set by the criterion. The z-scored result is shown. |
| Reading (a) decides when readings differ | table2-other-cells | Now stated as the attempt's own rule (cells 18, 65, 128). |

The unflagged outcomes are correctly unflagged. Their criteria give the same outcome under either drug order (cell 129).

**fig2b-group-tests-not-significant is the most fragile outcome.** It is right under the criterion, but two things are not said:
- With high as 68 or more, reading (a) gives "reproduced" (cell 129, smallest p .051). The notes give the p-values but not that the outcome would flip.
- From cell 19, under reading (a), leaving out any one of 8 of the 13 high-span people takes p = .035 above .05 (for example sub-007, t(11) = 1.99). I did not check readings (b) and (c) this way.

**Claims file.** I found no misreading of the paper.
- Every quoted passage is in the paper's text.
- The amended M4 is sound. It uses only the printed group sizes, and cell 55 shows that only "above 68" gives 13 and 12.
- The readings of O1 still omit the task code's score, which also has a denominator of 25.

## 2. Sentences checked against the outputs

The "**Result:" conclusions and the README table match the outputs. These sentences are wrong, overstated or incomplete:

1. **Attempt record, fig3a notes. This is an error.**
   - Quote: "With the order of participants.tsv r is -.490 and also significant. The claim would then be reproduced."
   - Cells 82 and 129 show it is *not* reproduced with that order. The second sentence belongs after the one on the task code's score.
2. **Attempt record, finding 6.**
   - Quote: "The paper's two non-significant results … depend on one person, sub-009".
   - For the correlation this is too strong. Cell 19 prints "p < .05 in 3 of 25" for the task score, and my recomputation gives sub-009, sub-010 and sub-013.
   - sub-009 has the largest effect but is not the only such person. For the high-span t test, sub-009 is the only one.
   - The fig3a response ("the paper's p of .080 depends on sub-009") has the same problem.
3. **Missing condition on the FA-in match.** The printed values need sub-008's open error to be placed on a distractor. Otherwise N = 21 and the rates are .167 and .147 (cell 98). Cells 99 and 102 say this. These do not:
   - finding 5: "are matched by the other 12 negative probes";
   - the fa-in-no-drug-effect notes: "give .171 (.032), .154 (.027) … N = 20, the printed values";
   - the README and the Summary.
4. **Cell 7.**
   - Quote: "accuracy would otherwise be far below chance in every condition".
   - Cell 6 prints only the overall value (.117). The per-condition statement is plausible from the positive K values but is not printed.
5. **Cell 6 and finding 2.**
   - Quote: "WM.m sends 201 for a correct answer and 200 for an error".
   - In the printed excerpt both trigger lines are commented out (`% lptwrite(888, 201)`). The mapping is still well supported by the 88.3% share, but the text should say the lines are commented out.
6. **Cell 129, column "task code score".** For the FA-in claims this column also switches to the probes *not* on a distractor. "reproduced" for fig5a and fig5ab there is not the effect of the score alone. The table needs a note.

**My round-1 reasons.** They are stated faithfully, close to my wording, with the right outcomes. There are two omissions:
- I marked dprime-same-results, table2-ospan-other-cells, kdelta-drug-effect, fig3c, table3-subsample and both table4 claims as dependent on the drug order. Their `reason` fields leave this out, though the notes or responses cover it.
- The fa-in-subsample response says an excerpt was printed "as asked", but the reason does not record that request.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Drug order | Resolved as far as the files allow. The README sentence, the raw NSF column and the contents of the other files are printed (cells 14, 15). The direction is called unresolved throughout. |
| 2. Score for unanswered trials | Resolved. The four affected claims are named in the results, Summary and README. |
| 3. FA-in probes | Resolved. The match is called inferred. The sub-008 condition is missing in places (section 2, item 3). |
| 4. Rule for disagreeing readings | Resolved. |
| 5. sub-008 | Resolved. Both placements are shown. |
| 6. 22 people, not 20 | Resolved. |
| 7. fig2a p > .319 | Resolved. |
| 8. Claims file | O1 list and fig4-partial grading unchanged. No outcome is wrong because of it. |
| Per-person values, raw trigger excerpt | Resolved (cells 19, 8). |

**What remains that bears on a conclusion:**
- The true drug order. Only the authors can settle it.
- The false sentence in the fig3a notes, which must be corrected.
- The fragility of fig2b-group-tests-not-significant, which should be stated. The text reports that the paper's null result depends on one person, but not that its own p = .035 is as sensitive.

No outcome needs to change.

## 4. Findings rated `critical`

**Finding 1 (drug order, `finding-drug-labels`, cell 14): shown, and `critical` is right.**
- Cell 14 shows:
  - `participants.tsv` agrees with `NSF_Metadata.xlsx` in 27 of 27 people and with `Placebo_Sessions.mat` in 0 of 27;
  - Table 1 is exchanged between the drugs under the other order;
  - the README sentence, and no difference in blood pressure, heart rate or symptoms.
- Parts of the statement are shown elsewhere:
  - the guess of the drug (p = .136) and the raw NSF column are in cell 15, which has no tag;
  - the reversal of the main result is in cells 73 and 91.
- That the NSF file has no legend is stated in cell 16, not printed.
- Versions: cell 4 shows that 1.0.0 and 1.1.0 differ only in `CHANGES` and `dataset_description.json`, so the problem is in both. No `fixed_in` is given.
- Rating: at least one file is wrong for every person, and a user who opens only one gets no sign of it. Which file is wrong is unknown, and the finding says so.

**Finding 2 (response labels, `finding-response-labels`, cell 6): shown, but `critical` is too high. I rate it `major`.**
- Cell 6 shows all 938 S200 codes labelled "Correct", all 7,089 S201 codes labelled "Inorrect", and accuracy of .117 with the labels as given.
- Versions: both, by cell 4. No `fixed_in` is given.
- Rating: the files do show the problem. Accuracy of 11.7% against a chance level of 50% is evident at once, and the task code gives the mapping. An analysis using the labels would be inverted, but the user would notice. Since swapping the labels fixes it, `minor` could also be defended.

No other finding is rated `critical`.

## End of run

16 turns, 2 minutes, $1.60 at API prices, result: success.
