# bush-2022 · claims · run 52446712268

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; head -c 1500 paper/*.txt; ls claims | head -50; wc docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 7,140p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 141,410p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 10,60p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 61,141p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/bush-2022.yaml; sed -n 1,200p tools/claims_check.py; grep -n "Figure . *— *\|source data\|github\|supplement" paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 66,82p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 83,98p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 99,125p paper/10.7554-elife.80206.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; curl -s -m 30 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.x0k6djhn4" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
print({k:d.get(k) for k in ('title','abstract','methods','usageNotes','relatedWorks','versionNumber')})"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd "$TMPDIR" && mkdir -p figs && curl -s -m 60 https://api.elifesciences.org/articles/80206 -o figs/a.json; python3 -I - figs/a.json <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
print(d.get('status'),d.get('version'),d.get('pdf'),d.get('figuresPdf'))
def w(o):
    if isinstance(o,dict):
        if o.get('type')=='image' and 'image' in o: print(o.get('label'),o.get('id'),o['image'].get('uri'),o['image'].get('size'))
        if 'label' in o and 'mediaType' in o: print('FILE',o['label'],o.get('title'),o['mediaType'])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -c "
from scipy.stats import t,f
for n,a,df in [('1C rep',1.54,7),('1C sr',4.02,6),('1E',.74,14),('2D',1.82,11),('2E',2.157,11),('2E df13',2.157,13),('3D tot',5.09,5),('3D tot4',5.09,4),('light4',14.62,4),('dark4',8.15,4),('dark5',8.15,5),('3s tot',2.65,9),('3s light',.493,9),('3s light4',.493,4),('3s dark',1.86,9),('4 nrem',.99,7),('4rem',.92,7),('4s pre',1.87,10),('4s post',2.52,10)]:
  p=2*t.sf(a,df);print(n,round(p,4),'one',round(p/2,4))
for n,a,b,c in [('1D',1.12,4,19),('3C day',11.71,1,8),('3Crem',.95,1,8),('sus',2.925,1,8),('sus int',1.429,11,88),('4D mes',3.96,1,7),('4D ist',1.86,8,56),('4C ist',5.14,8,80),('4C rem',3.32,8,80),('pct',3.27,8,80),('4E',4.21,1,95),('4F',2.13,11,75),('4F2',2.13,8,63),('4F3',2.84,8,63),('6A',19.81,1,10),('6Ap',.188,1,10),('6b',8.87,1,10),('6b',10.99,1,10),('6b',9.83,1,10),('5eeg',.9175,144,1450),('s4',14.43,1,17),('2C',12.82,1,8),('3E',2.84,1,8),('3Et',5.04,1,89),('3Etime',1.97,11,89),('sus',1.31,11,83)]:
  print(n,round(f.sf(a,b,c),5), 'R2',round(a/(a+c),3) if b==1 else '')
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import t,f
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
cd "$TMPDIR/figs" && for f in fig1 fig2 fig3 fig3-figsupp1 fig4 fig4-figsupp1 fig5 fig5-figsupp1 fig6; do curl -s -m 60 "https://iiif.elifesciences.org/lax:80206%2Felife-80206-$f-v3.tif/full/1600,/0/default.jpg" -o $f.jpg; done; ls -la; pwd
```

**Agent calls Bash**

```bash
python3 -c "
from math import lgamma,exp,log
def I(x,a,b):
  # regularised incomplete beta by Lentz
  if x>(a+1)/(a+b+2): return 1-I(1-x,b,a)
  bt=exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*log(x)+b*log(1-x))
  c=1.;d=1-(a+b)*x/(a+1);d=1/d;h=d
  for m in range(1,500):
    aa=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1/(1+aa*d);c=1+aa/c;h*=d*c
    aa=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1/(1+aa*d);c=1+aa/c;h*=d*c
  return bt*h/a
F=lambda f,a,b:I(b/(b+a*f),b/2,a/2)
T=lambda t,d:F(t*t,1,d)
for n,a,df in [('1C rep',1.54,7),('1C sr',4.02,6),('1E',.74,14),('2D',1.82,11),('2E',2.157,11),('2E df13',2.157,13),('3D tot',5.09,5),('3D tot4',5.09,4),('light4',14.62,4),('dark4',8.15,4),('dark5',8.15,5),('3s tot',2.65,9),('3s light',.493,9),('3s light4',.493,4),('3s dark',1.86,9),('4 nrem',.99,7),('4rem',.92,7),('4s pre',1.87,10),('4s post',2.52,10)]:
  p=T(a,df);print(n,round(p,4),'one',round(p/2,4))
for n,a,b,c in [('1D',1.12,4,19),('3C day',11.71,1,8),('3Crem',.95,1,8),('sus',2.925,1,8),('sus int',1.429,11,88),('4D mes',3.96,1,7),('4D ist',1.86,8,56),('4C ist',5.14,8,80),('4C rem',3.32,8,80),('pct',3.27,8,80),('4E',4.21,1,95),('4F',2.13,11,75),('4F2',2.13,8,63),('4F3',2.84,8,63),('6A',19.81,1,10),('6A8',19.81,1,8),('6Ap',.188,1,10),('6b',8.87,1,10),('6b',10.99,1,10),('6b',9.83,1,10),('5eeg',.9175,144,1450),('s4',14.43,1,17),('s4 7',14.43,1,7),('2C',12.82,1,8),('3E',2.84,1,8),('3Et',5.04,1,89),('3Etime',1.97,11,89),('sus',1.31,11,83)]:
  print(n,round(F(a,b,c),5), 'R2',round(a/(a+c),3) if b==1 else '')
"
```

Result: the fetched text is not kept.

```
1C rep 0.1675 one 0.0837
1C sr 0.007 one 0.0035
1E 0.4715 one 0.2358
2D 0.0961 one 0.048
2E 0.054 one 0.027
2E df13 0.0503 one 0.0252
3D tot 0.0038 one 0.0019
3D tot4 0.007 one 0.0035
light4 0.0001 one 0.0001
dark4 0.0012 one 0.0006
dark5 0.0005 one 0.0002
3s tot 0.0265 one 0.0132
3s light 0.6338 one 0.3169
3s light4 0.6479 one 0.3239
3s dark 0.0958 one 0.0479
4 nrem 0.3552 one 0.1776
4rem 0.3882 one 0.1941
4s pre 0.091 one 0.0455
4s post 0.0304 one 0.0152
1D 0.37639 R2 
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig3-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig4.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig4-figsupp1.jpg"
}
```

Result: no output.

## Prompt

[Image: original 1600x2213, displayed at 1446x2000. Multiply coordinates by 1.11 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig5.jpg"
}
```

Result: no output.

**Message**

[Image: original 1600x2019, displayed at 1585x2000. Multiply coordinates by 1.01 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig5-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/fig6.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -rn "claims_check" .github docs | cut -c1-220 | head; ls -t claims | head -3; f=claims/bender-2026.yaml; sed -n 1,40p $f; grep -rln "in the figure" claims | head -3; ls -a . | head -40; rm "$TMPDIR/figs/a.json"
```

```
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with 
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values 
docs/pilot-notes/agarwal-2018-01.md:51:failed on a second image layout, both fixed, and `tools/claims_check.py`
docs/pilot-notes/bardsley-2018-01.md:100:`claims_check.py` reports seven p-values as not found that the claims file's
zhuang-2025.yaml
zynudheen-2026.yaml
zhu-2026.yaml
# Claims for Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore & Vrabec (2026), IEEE Trans Neural
# Syst Rehabil Eng, "Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve
# Modulation in Rat Model". Its data are in SPARC dataset 655 (doi:10.26275/5cwo-mkpz).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access full text in Europe PMC (PMC13021142, JATS flattened,
# paper/10.1109-tnsre.2026.3663907.txt), with Methods, Results, Discussion and figure legends.
# The paper cites no supplement. No PDF was supplied, so the figures were not seen; claims rest
# on the text and the legends. The displayed equations (heart rate error, controller output) are
# missing from the text; no criterion needs them.
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cat > "$TMPDIR/gen.py" <<'E'
import yaml,sys
C=[]
def S(p,test=None,stat=None,about=None,rel=None,n=None,corr=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if n:d['n']=n
    return d
def X(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
def c(id,statement,source,quote,criterion,stats=None,exp=None,dep=None):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    if dep:d['depends_on']=dep
    d['criterion']=criterion
    C.append({k:(" ".join(v.split()) if isinstance(v,str) else v) for k,v in d.items()})

IR="""The interaction ratio is the time within 15 cm of the cage holding the novel CD1 mouse (second
session) over the time within 15 cm of the empty cage (first session), resilient above 1.1 and susceptible
below 0.9 (Methods, Social defeat and social avoidance test; the axis of the panel agrees, the legend of
Figure 1C prints the inverse)."""
PH="""Phenotypes from the interaction ratio after defeat, resilient above 1.1 and susceptible below 0.9,
with mice from 0.9 to 1.1 excluded (Methods, Social defeat and social avoidance test)."""
RMA="repeated measures ANOVA"
OPEN="""When the readings give different outcomes, the first is the one the paper best supports and the
outcome rests on it as an assumption."""
PREPOST="""The paper does not say how day enters the ANOVA. The readings are (a) time as the repeated factor
and day as a factor between two sets of mice, which the reported degrees of freedom (1 and 8, 11 and 88) imply
for the five mice the panel plots; (b) time and day both repeated within mouse. """
SWA="""NREM slow-wave activity is EEG power at 0.5 to 4 Hz in NREM epochs, artifact epochs excluded, from an
FFT at 0.1 Hz resolution (Methods, Data analysis), averaged in 2 h bins and normalized to each animal's 24 h
baseline value. The FFT window is not stated; a standard choice is used and named."""

c('fig1c-sleep-replete-half-resilient',
 """Without sleep restriction, half of the mice are resilient after ten days of social defeat (4 of 8, with 2
 susceptible and 2 undefined), and the group's interaction ratio does not change significantly.""",
 "Results, paragraph 1; Figure 1C and its legend",
 """half of these mice were resilient (interaction ratio >1.1) to the effects of social-defeat stress (4 of 8
 mice were resilient; Figure 1B and C ; two susceptible""",
 IR+""" Reproduced when the three counts match and Student's paired t test of the ratio before against after
 defeat (Figure 1C legend) has p of 0.05 or more. Partially reproduced when only the counts or only the test
 agree. The Results give the susceptible cutoff here as below 1, with 0.9 to 1.1 undefined; the Methods
 cutoff is used.""",
 [S(.17,"Student's paired t","t(7)=1.54",n="8 mice")],
 [X("resilient mice, sleep replete",4,0,"mice"),X("susceptible mice, sleep replete",2,0,"mice"),X("undefined mice, sleep replete",2,0,"mice")])
c('fig1c-sleep-restriction-no-resilience',
 """With 8 h of sleep restriction on each day of social defeat, no mouse is resilient (5 susceptible and 2
 undefined of 7), every mouse's social interaction decreases, and the group's interaction ratio falls
 significantly.""",
 "Results, paragraph 1; Figure 1C and its legend",
 """no sleep-restricted mice were resilient; furthermore, all sleep-restricted mice showed decreased social
 interaction after social-defeat stress ( Figure 1B and C ; five susceptible, two undefined""",
 IR+""" Reproduced when the three counts match, the ratio is lower after defeat than before in all 7 mice, and
 Student's paired t test (Figure 1C legend) has p < 0.05 with the lower mean after defeat. Partially
 reproduced when no mouse is resilient and the paired test holds but another part does not.""",
 [S(.007,"Student's paired t","t(6) =4.02",n="7 mice")],
 [X("resilient mice, sleep restriction",0,0,"mice"),X("susceptible mice, sleep restriction",5,0,"mice"),X("undefined mice, sleep restriction",2,0,"mice")])
c('fig1d-corticosterone-unchanged',
 "Fecal corticosterone is not significantly altered by sleep restriction, with or without social defeat.",
 "Figure 1D and its legend; Results, paragraph 1",
 """Neither the stress response (D; indicated by fecal corticosterone) nor the distance moved during behavioral
 testing ( E ) was significantly altered by sleep deprivation""",
 """A claim of absence, judged on the paper's ANOVA (Figure 1D legend). One-way over the five groups the panel
 shows (sleep replete without stress; resilient and susceptible mice, each with sleep restriction alone and
 with sleep restriction and stress), which the 4 and 19 degrees of freedom fit; duplicates averaged (Methods,
 Corticosterone). Reproduced when p is 0.05 or more, not reproduced when below. Group means are reported.""",
 [S(.37,"ANOVA","F(4,19)=1.12",n="n=8 in the legend; the degrees of freedom imply 24 samples")])
c('fig1e-distance-unchanged',
 "The distance moved in the social interaction test does not differ between sleep-replete and sleep-restricted mice.",
 "Figure 1E and its legend; Results, paragraph 1",
 """Differences in social interaction were not due to changes in ambulatory activity, as all treatment-groups
 showed similar levels of activity during the social-interaction testing""",
 """A claim of absence, judged on the paper's unpaired Student's t test (Figure 1E legend), two-sided, as the
 printed p fits. Reproduced when p is 0.05 or more, not reproduced when below; the difference of the means is
 reported. The paper does not say which test session the distance is from. The readings are (a) the test after
 defeat, session with the CD1 mouse present; (b) both sessions after defeat; the first is taken as the main
 one. The reported 14 degrees of freedom imply 16 mice, against 15 in Figure 1C.""",
 [S(.47,"Student's t","t(14)=0.74")])
c('fig2b-sleep-amount-change',
 """Daily CNO in mice expressing the excitatory DREADD raises total sleep by 79.3 min and NREM sleep by 114.6
 min per day over control mice, and lowers REM sleep by 31.6 min per day.""",
 "Results, paragraph 2 (on Figure 2); Figure 2B",
 """enhanced total sleep by 79.3±12.5 (mean ± SEM) min per day over control mice, ( Figure 2B ) including
 114.6±14.2 min per day of NREM sleep. Part of this NREM increase occurred at the expense of rapid eye movement
 (REM) sleep; REM sleep was reduced by 31.6±4.7 min per day""",
 """Minutes per 24 h of each state, DREADD+ against DREADD- (EGFP) mice given CNO, on the CNO days the panel
 shows (days 1, 5 and 10). The paper does not say how days are combined. The readings are (a) the group
 difference of each mouse's mean over the three days; (b) the same after subtracting each mouse's baseline day;
 (c) the difference on day 10. Tolerances are the paper's SEMs. Reproduced when all three values are within
 tolerance under one reading. Partially reproduced when NREM and total sleep are higher and REM lower in
 DREADD+ mice but no reading gives all three values.""",
 None,[X("increase in total sleep",79.3,12.5,"min per day"),X("increase in NREM sleep",114.6,14.2,"min per day"),X("change in REM sleep",-31.6,4.7,"min per day")])
c('fig2b-cno-dreadd-sleep-anova',
 """During social defeat, daily CNO increases NREM sleep and decreases REM sleep in mice expressing the
 excitatory DREADD but not in control mice; the groups do not differ at baseline.""",
 "Figure 2B and its legend",
 """NREM sleep was significantly increased by daily injections of CNO in mice expressing the excitatory DREADD,
 but not in mice expressing the control DREADD""",
 """For NREM and REM minutes per day, a two-way repeated measures ANOVA with group (DREADD+ or DREADD-) and day
 (the panel's baseline and days 1, 5 and 10, which the 3 degrees of freedom fit), then Holm-Sidak comparisons of
 the groups on each day (Figure 2B legend; Methods, Data analysis). The legend calls the one degree of freedom
 factor CNO; the panel compares the groups, so it is read as group. Reproduced when, for both states, the group
 effect and the interaction have p < 0.05, NREM is higher and REM lower in DREADD+ mice on all three CNO days
 after correction, and baseline does not differ. Partially reproduced when this holds for NREM only. The change
 of the control mice from their own baseline is reported, as the legend's sentence speaks of it.""",
 [S(.0001,RMA,"F(1, 35)=83.37","NREM, main effect of CNO","<","6 DREADD- and 9 DREADD+ mice"),
  S(.0001,RMA,"F(3, 35)=13.43","NREM, interaction","<"),
  S(.0001,RMA,"F(1, 29)=72.92","REM, main effect of CNO","<"),
  S(.0001,RMA,"F(3, 29)=10.5","REM, interaction","<")])
c('fig2c-cno-nrem-six-hours',
 "In a validation cohort, one CNO injection at ZT 10 increases NREM sleep for about 6 h over the previous undisturbed day.",
 "Figure 2C and its legend; Results, paragraph 2",
 """chemogenetic activation of the POA significantly increased NREM sleep for six hours (compared to undisturbed
 sleep on the previous day) following a single injection of the agonist CNO at zeitgeber time 10""",
 """NREM minutes in the panel's six 2 h bins labelled ZT 10 to 20, CNO day against the previous day; two-way
 repeated measures ANOVA and Holm-Sidak comparisons per bin (Figure 2C legend). The paper does not say how day
 enters. The readings are (a) time repeated and day between sets of mice; (b) both repeated within mouse; the
 1 and 8, 5 and 40 degrees of freedom fit five mice under (a) or nine under (b). Reproduced when the day effect
 and the interaction have p < 0.05, NREM is higher after CNO, and the bins that differ after correction span
 about 6 h (the three starred in the panel, at ZT 12, 14 and 16, give or take one bin). Partially reproduced
 when the ANOVA holds but the span does not. """+OPEN,
 [S(.008,RMA,"F(1, 8)=12.82","main effect of CNO"),S(.0001,RMA,"F(5, 40)=8.04","interaction","<")])
c('fig2d-distance-unchanged',
 "Activating the preoptic area does not significantly change the distance moved in the behavioral test.",
 "Figure 2D and its legend",
 "The distance moved during behavioral testing was not significantly affected by POA activation",
 """A claim of absence, judged on the paper's unpaired Student's t test, DREADD+ against DREADD- (Figure 2D
 legend). Whether it was one- or two-sided is not stated, and the printed p (0.087) fits neither for t(11)=1.82
 (0.096 two-sided, 0.048 one-sided). The two-sided test, closer to the print, decides; the one-sided p is
 reported. Reproduced when p is 0.05 or more, not reproduced when below.""",
 [S(.087,"Student's t","t(11)=1.82")])
c('fig2e-increased-sleep-resilience',
 """After social defeat, mice with increased sleep (active DREADD) have higher interaction ratios than CNO-treated
 EGFP controls; all of them are resilient, against half of the controls.""",
 "Results, paragraph 2 (on Figure 2); Figure 2E and its legend",
 """Mice expressing the active DREADD (increased sleep) had significantly increased interaction ratios (increased
 resilience) after social-defeat stress, when compared to CNO-treated control mice expressing EGFP ( Figure 2E ).
 Notably, all mice expressing active-DREADD (increased sleep) were resilient (interaction ratio >1.1), whereas
 only half of DREADD-control mice were resilient""",
 IR+""" Unpaired Student's t test of the ratios (Figure 2E legend). Whether it was one- or two-sided is not
 stated; the printed p of 0.027 for t(11)=2.157 is the one-sided value (two-sided 0.054). The readings are (a)
 one-sided, DREADD+ higher, as the print implies; (b) two-sided. Reproduced when the fractions match and p < 0.05
 under both; when only (a) is significant the outcome rests on the one-sided reading as an assumption. Partially
 reproduced when only the fractions or only the test agree.""",
 [S(.027,"Student's t","t(11)=2.157",n="6 DREADD- and 9 DREADD+ mice in the legend of B; the degrees of freedom imply 13")],
 [X("fraction of DREADD+ mice resilient",1.0,0),X("fraction of control mice resilient",.5,.05)])
c('fig3c-resilient-sleep-reorganized',
 """In resilient mice, NREM and REM sleep are redistributed over the day after social defeat, with more of both
 in the dark period than at baseline.""",
 "Results, paragraph 3 (on Figure 3); Figure 3C, top row",
 """Both the REM and NREM sleep of resilient mice were increased throughout the active/dark period following
 defeat, when compared to baseline sleep""",
 PH+""" Percent of each 2 h interval in NREM and in REM over 24 h (panel axis), before against after defeat;
 two-way repeated measures ANOVA on time and day (Figure 3C legend). """+PREPOST+"""Reproduced when the
 time by day interaction has p < 0.05 for both NREM and REM and the mean over the dark period (ZT 12 to 24) is
 higher after defeat for both. Partially reproduced when this holds for one state. """+OPEN,
 [S(.009,RMA,"F (1, 8)=11.71","NREM, main effect of day"),S(.0001,RMA,"F (11,88)=8.02","NREM, interaction"),
  S(.358,RMA,"F (1, 8)=0.95","REM, main effect of day"),S(.0001,RMA,"F (11,88)=6.7","REM, interaction")])
c('fig3c-susceptible-sleep-unchanged',
 "In susceptible mice, NREM sleep amount and its distribution over the day change little after social defeat.",
 "Figure 3C, bottom row, and its legend",
 "Animals identified as susceptible ( B ) showed little change in sleep architecture or amount",
 PH+""" A claim of absence, judged on the paper's two-way repeated measures ANOVA of NREM sleep in 2 h
 intervals on time and day, day entering as the degrees of freedom imply (time repeated, day between sets of
 mice). Reproduced when neither the day effect nor the interaction has p < 0.05, not reproduced when either has.
 The ANOVA with both factors within mouse, and the same test on REM sleep (no statistics printed, and one bin
 starred in the panel for each state), are shown as variants.""",
 [S(.1256,RMA,"F (1, 8)=2.925","NREM, main effect of day"),S(.1742,RMA,"F (11, 88)=1.429","NREM, interaction")])
c('fig3d-resilient-total-sleep',
 """In resilient mice, total sleep over 24 h increases after social defeat, through a decrease in the light
 period and a larger increase in the dark period.""",
 "Figure 3D, top row, and its legend",
 """This change in resilient mice included a significant decrease in total sleep during the light period and
 increased total sleep during the dark period""",
 PH+""" Total sleep (NREM and REM minutes) over 24 h, the light period (ZT 0 to 12) and the dark period (ZT 12
 to 24), before against after defeat, by Student's paired t test (Figure 3D legend). The legend prints t(5), but
 its p-values fit 4 degrees of freedom, the five mice of the panel. Reproduced when all three tests have
 p < 0.05 with total sleep up, light down and dark up. Partially reproduced when two of the three hold.""",
 [S(.007,"Student's paired t","t(5) =5.09","total sleep"),S(.0001,"Student's paired t","t(5) =14.62","light period"),S(.0012,"Student's paired t","t(5) =8.15","dark period")])
c('fig3d-susceptible-total-sleep-unchanged',
 "In susceptible mice, total sleep does not change significantly after social defeat, over 24 h or in the light or dark period.",
 "Figure 3D, bottom row (marked n.s.); Results, paragraph 3",
 "Analysis of sleep before and after social-defeat stress revealed dramatic changes in post-defeat sleep, but only in resilient mice",
 PH+""" A claim of absence, judged on the test the legend gives for the resilient mice in the same panel,
 Student's paired t, on total sleep over 24 h, light and dark. Reproduced when none of the three has p < 0.05,
 not reproduced when any has. The mean changes are reported. The paper prints no statistics for these mice.""",
 dep=None)
c('fig3e-resilient-swa-theta',
 """In resilient mice, the daily curve of NREM slow-wave activity flattens after social defeat, and NREM theta
 activity rises in the day and falls in the night.""",
 "Figure 3E, left, and its legend",
 """Sleep changes in resilient animals included a flattening of the normal curve in sleep intensity ... theta
 activity was increased during the day and decreased during the night""",
 PH+" "+SWA+""" Theta activity is the same at 6 to 10 Hz (Results, paragraph 3). Which EEG lead was used is not
 stated; the readings are (a) frontal and (b) parietal. Two-way repeated measures ANOVA on time and day (Figure
 3E legend, where the day factor is printed as susceptibility). """+PREPOST+"""Reproduced when the
 interaction has p < 0.05 for both bands, the range of the mean SWA curve over the 12 bins is smaller after
 defeat, and mean theta is higher in the light and lower in the dark after defeat. Partially reproduced when the
 interaction holds for one band. """+OPEN,
 [S(.0001,RMA,"F (11, 84)=6.47","SWA, interaction"),S(.14,RMA,"F(1, 8)=2.84","SWA, main effect printed as susceptibility"),
  S(.027,RMA,"F(1, 89)=5.04","theta, main effect printed as susceptibility"),S(.0001,RMA,"F (11, 89)=4.39","theta, interaction","<")])
c('fig3e-susceptible-swa-theta-unchanged',
 "In susceptible mice, neither NREM slow-wave activity nor NREM theta activity changes after social defeat.",
 "Figure 3E, right, and its legend",
 "no significant change in either NREM slow-wave or theta activity was observed in susceptible animals",
 PH+" "+SWA+""" Theta is the same at 6 to 10 Hz. A claim of absence, judged on the two-way repeated measures
 ANOVA on time and day of Figure 3E, day entering as the 1 and 8 degrees of freedom imply (time repeated, day
 between sets of mice), on the lead adopted in fig3e-resilient-swa-theta. Reproduced when neither the day effect
 nor the interaction has p < 0.05 in either band, not reproduced when any has. The legend prints one set of
 statistics without naming the band; its degrees of freedom match those of SWA.""",
 [S(.45,RMA,"F(1, 8)=0.64","main effect printed as susceptibility, band not named"),S(.23,RMA,"F (11, 83)=1.31","interaction, band not named")],
 dep=['fig3e-resilient-swa-theta'])
c('fig3s1-novel-cage-control',
 "Ten daily exposures to a novel cage slightly increase total sleep, with no significant change in the light or dark period taken separately.",
 "Figure 3-figure supplement 1B and its legend",
 """Total sleep was slightly increased after 10 daily exposures to a novel cage ( B ); however, no significant
 differences were detected in the light period or dark period separately""",
 """Total sleep minutes over 24 h, light and dark, before against after the exposures. The legend says Student's t
 with 9 degrees of freedom and n=10, without saying paired. The readings are (a) paired, as n=10 with 9 degrees
 of freedom and the joined points of the panel imply; (b) unpaired. Reproduced when total sleep is higher after
 exposure with p < 0.05 and neither the light nor the dark test has p < 0.05 under (a); (b) is shown. Partially
 reproduced when only the total or only the light and dark parts hold. The Results describe a modest increase in
 the dark period, which the legend's test does not support.""",
 [S(.026,"Student's t","t(9) = 2.65","total sleep",n="n=10"),S(.643,"Student's t","t(9) = 0.493","light period"),S(.1,"Student's t","t(9) = 1.86","dark period")])
REC="""Sleep recovered is plotted in the panel as a cumulative curve in minutes at 2 h steps from ZT 8 to 24
 (nine points, as the 8 degrees of freedom fit), after restriction from ZT 0 to 6. The paper does not define it;
 its size (about 60 to 130 min over 18 h) allows only sleep gained over the same clock hours of the baseline day,
 summed from ZT 6, which is used."""
c('fig4c-susceptible-more-recovery-before-defeat',
 """Before any social defeat, mice later found susceptible recover more NREM, REM and total sleep after 6 h of
 sleep restriction than mice later found resilient.""",
 "Results, paragraph 4 (on Figure 4); Figure 4C, top row",
 """Prior to social-defeat stress exposure, mice later identified as susceptible showed increased sleep-recovery
 to six-hours of sleep restriction (B; C, top row) when compared to mice identified as resilient (B; C, top row).
 This pattern was present for both NREM and REM sleep""",
 PH+" "+REC+""" Two-way repeated measures ANOVA, phenotype between and time within mice (Figure 4C legend).
 Reproduced when the interaction has p < 0.05 for total, NREM and REM sleep and the susceptible mean at ZT 24 is
 the higher in each. Partially reproduced when this holds for NREM but not all three.""",
 [S(.0001,RMA,"F (8, 80)=5.14","total sleep, interaction","<","13 mice; the degrees of freedom imply 12"),
  S(.0001,RMA,"F (8, 80)=4.77","NREM, interaction","<"),S(.0025,RMA,"F (8, 80)=3.32","REM, interaction","<"),
  S(.18,RMA,"F(1, 10)=2.05","total sleep, main effect of susceptibility"),S(.19,RMA,"F(1, 10)=1.92","NREM, main effect of susceptibility"),S(.13,RMA,"F(1, 10)=2.73","REM, main effect of susceptibility")])
c('fig4c-similar-sleep-lost',
 "Susceptible and resilient mice lose similar amounts of NREM and REM sleep during the 6 h restriction before defeat.",
 "Figure 4C, bottom left, and its legend",
 "Susceptible and resilient mice lost similar amounts of NREM and REM sleep during sleep-restriction",
 PH+""" Sleep lost is taken as baseline minutes in ZT 0 to 6 minus minutes in ZT 0 to 6 of the restriction day;
 the paper gives no formula, and this is the plain sense of its words. A claim of absence. The legend names
 Student's paired t, which cannot compare two groups of different mice, so the unpaired test is used, two-sided
 as the printed p for NREM fits. Reproduced when neither NREM nor REM has p < 0.05, not reproduced when either
 has. The group means are reported.""",
 [S(.36,"Student's paired t","t(7) =0.99","NREM"),S(.37,"Student's paired t","t(7) =0.92","REM")])
c('fig4c-percent-recovered',
 "The larger recovery of susceptible mice persists when the NREM sleep recovered is expressed as a percentage of the NREM sleep lost.",
 "Figure 4C, bottom middle, and its legend; Results, paragraph 4",
 """the increased recovery response for susceptible mice persisted when NREM sleep recovered was normalized to the
 amount of sleep lost""",
 """NREM recovered divided by NREM lost for each mouse, both as in fig4c-susceptible-more-recovery-before-defeat
 and fig4c-similar-sleep-lost. Two-way repeated measures ANOVA on phenotype and time. The readings of the time
 factor are (a) the nine 2 h points, as the 8 and 80 degrees of freedom imply; (b) the 6 h and 18 h points the
 panel plots. Reproduced when the interaction has p < 0.05 and the susceptible mean at 18 h is the higher. """+OPEN,
 [S(.0029,RMA,"F (8, 80)=3.27","interaction"),S(.24,RMA,"F(1, 10)=1.58","main effect of susceptibility")],
 dep=['fig4c-susceptible-more-recovery-before-defeat','fig4c-similar-sleep-lost'])
c('fig4d-recovery-after-defeat',
 "After social defeat, susceptible mice still recover more NREM sleep than resilient mice, but not more REM sleep.",
 "Figure 4D, top row, and its legend",
 "After social-defeat stress, susceptible animals continued to show increased NREM-sleep recovery, but not REM-sleep recovery",
 PH+" "+REC+""" Two-way repeated measures ANOVA, phenotype between and time within mice (Figure 4D legend).
 Reproduced when the phenotype effect on NREM has p < 0.05 with the susceptible higher and, for REM, neither the
 phenotype effect nor the interaction has p < 0.05. Partially reproduced when only one part holds. The printed p
 of 0.049 does not follow from F(1, 7)=3.96, which gives 0.087; the test's own p decides, and the F and p found
 are reported beside the printed ones.""",
 [S(.049,RMA,"F(1, 7)=3.96","NREM, main effect of susceptibility"),S(.23,RMA,"F (8, 56)=1.86","NREM, interaction"),
  S(.87,RMA,"F(1, 7)=0.02","REM, main effect of susceptibility"),S(.86,RMA,"F (8, 56)=0.48","REM, interaction")])
c('fig4e-swa-baseline-before-defeat',
 "Before social defeat, NREM slow-wave activity over the undisturbed baseline day is higher in mice later found susceptible, in the parietal EEG.",
 "Figure 4E, top row, and its legend",
 """Sleep intensity (NREM slow-wave activity, SWA) was higher in susceptible animals prior to social-defeat stress
 during both baseline and following sleep restriction""",
 PH+" "+SWA+""" Two-way ANOVA on phenotype and time for the parietal lead (Figure 4E legend). The readings are
 (a) an ordinary two-way ANOVA, which the 1 and 95 degrees of freedom imply; (b) time repeated within mouse.
 Reproduced when the phenotype effect has p < 0.05 with the susceptible higher. The frontal lead (n.s. in the
 panel) and the curves after sleep restriction (n.s. in both leads) are reported beside it. """+OPEN,
 [S(.043,RMA,"F(1, 95)=4.21","parietal baseline, main effect of susceptibility")])
c('fig4g-swa-after-restriction-before-defeat',
 "Before social defeat, relative NREM slow-wave activity after 6 h of sleep restriction is higher in mice later found susceptible, in the frontal EEG.",
 "Figure 4G, right; Results, paragraph 4 (which cites it as Figure 3G)",
 """mice later identified as susceptible showed increased sleep-recovery ( Figure 4B, C , top row), and increased
 NREM SWA ( Figure 3G ), after 6-hr of sleep restriction""",
 PH+""" Power at 0.5 to 4 Hz as a percentage of total power (0.5 to 30 Hz) in NREM (Methods, Data analysis; panel
 axis), over the 18 h after restriction (Methods, Sleep restriction). The panel stars the frontal lead and marks
 the parietal n.s., and the paper names no test for it. The readings are (a) an unpaired two-sided Student's t
 test per lead; (b) a two-way ANOVA on phenotype and lead with Holm-Sidak comparisons per lead, the paper's post
 hoc method. Reproduced when the frontal value is higher in susceptible mice with p < 0.05. """+OPEN)
c('fig4f-swa-after-defeat',
 "After social defeat, the daily course of NREM slow-wave activity differs between phenotypes, higher in susceptible mice, at baseline and after sleep restriction.",
 "Figure 4F and its legend",
 "This increased sleep intensity in susceptible mice persisted and was more prominent after social-defeat stress",
 PH+" "+SWA+""" Which baseline day normalizes the recordings after defeat is not stated; the readings are (a) the
 baseline day after defeat and (b) the one before. Two-way repeated measures ANOVA on phenotype and time (Figure
 4F legend) for the frontal baseline, and for the frontal and parietal leads in the 18 h after restriction.
 Reproduced when the interaction has p < 0.05 in all three and the susceptible mean over the dark period is the
 higher in each. Partially reproduced when one or two hold. The parietal baseline (n.s. in the panel) is
 reported. """+OPEN,
 [S(.028,RMA,"F(11, 75)=2.13","frontal baseline, interaction"),S(.028,RMA,"F(8, 63)=2.13","frontal after sleep restriction, interaction"),S(.009,RMA,"F(8, 63)=2.84","parietal after sleep restriction, interaction")])
BOUT="""The paper gives no rule for a NREM bout. The readings, on its 10 s epochs, are (a) any run of consecutive
 NREM epochs; (b) runs of at least two."""
c('fig4s1a-longer-nrem-bouts-resilient',
 "On undisturbed days, NREM bouts in the light period are slightly longer in resilient than in susceptible mice, both before and after social defeat.",
 "Figure 4-figure supplement 1A and its legend",
 """slightly longer NREM-bout duration in resilient animals both before and after social-defeat stress, but only in
 the 12 hr light period""",
 PH+" "+BOUT+""" Mean NREM bout duration per mouse in the light period, resilient against susceptible, by unpaired
 Student's t test (legend). Sidedness is not stated; the p before defeat (0.046) is the one-sided value for
 t(10)=1.87 (two-sided 0.091) and the p after defeat (0.03) the two-sided value for t(10)=2.52. Each comparison
 is therefore judged on the sidedness its printed p implies, and both p-values are shown. Reproduced when
 resilient bouts are longer with p < 0.05 at both times; partially reproduced when at one. The dark period and
 the 24 h means, which the paper finds not different, are reported. """+OPEN,
 [S(.046,"Student's t","t(10) =1.87","before social defeat",n="13 mice"),S(.03,"Student's t","t(10) =2.52","after social defeat")])
c('fig4s1b-more-fragmentation-after-defeat',
 """In the recovery from 6 h of sleep restriction, NREM bout number, stage shifts and brief arousals are higher
 after social defeat than before, in both phenotypes and mainly in the dark period.""",
 "Figure 4-figure supplement 1B and its legend",
 """An overall increase in NREM bout number, stage shifts and brief arousals occurred in both resilient and
 susceptible animals after social-defeat stress""",
 PH+" "+BOUT+""" A stage shift is a change of scored state between epochs. A brief arousal is not defined; the
 readings are a wake run of (a) one epoch or (b) one or two epochs between sleep epochs. Two-way ANOVA on stress
 (before, after) and phenotype over the 18 h recovery (legend; panel title). Reproduced when the stress effect
 has p < 0.05, higher after defeat, for bout number over the whole period and in the dark, and for stage shifts
 and brief arousals in the dark. Partially reproduced when two or three of the four hold. """+OPEN,
 [S(.0001,"ANOVA","F(1, 18)=39.99","bout number, 24 h, main effect of stress","<"),S(.0047,"ANOVA","F(1, 17)=14.43","bout number, dark, main effect of stress"),
  S(.0001,"ANOVA","F(1, 17)=32.65","stage shifts, dark, main effect of stress","<"),S(.0001,"ANOVA","F(1, 7)=30.82","brief arousals, dark, main effect of stress","<")])
PSD="""Power spectra at 0.1 Hz resolution, artifact epochs excluded, as a percentage of total power from 0.5 to
 30 Hz per animal (Methods, Data analysis; panel axis), over the 24 h recording."""
c('fig5a-lfp-slow-wave-power',
 """Before social defeat, NREM power density in the slow-wave range is higher in mice later found resilient than in
 those later found susceptible, in the prelimbic and the infralimbic LFP, most clearly in the prelimbic.""",
 "Results, paragraph 5 (on Figure 5); Figure 5A, bottom row",
 """a significant increase in baseline LFP power density in the slow-wave range (≤5 Hz) before social-defeat stress
 ( Figure 5A ). This SWA in baseline NREM sleep was found at both major vmPFC subregions targeted by our
 LFP-electrodes. The difference was most prominent in the PrL cortex and also detected in the IL cortex""",
 PH+" "+PSD+""" Two-way ANOVA on phenotype and frequency (0.5 to 30 Hz) per site, with Holm-Sidak comparisons per
 frequency (Figure 5A legend). The readings are (a) an ordinary two-way ANOVA, which the 2950 error degrees of
 freedom imply; (b) frequency repeated within mouse. Reproduced when the phenotype by frequency interaction has
 p < 0.05 at both sites, the resilient mean over 0.5 to 5 Hz is the higher at both, and the difference is larger
 in the prelimbic. Partially reproduced when this holds for one site. The legend calls the infralimbic
 result a main effect but prints the degrees of freedom of an interaction, and gives the range as above 4 Hz where the Results and
 the panel show 5 Hz and below; the Results are followed. """+OPEN,
 [S(.0001,"ANOVA","F (294, 2950)=4.55","prelimbic, interaction","<","12 mice"),S(.0001,"ANOVA","F (294, 2950)=4.22","infralimbic, printed as main effect of susceptibility","<")])
c('fig5a-eeg-power-no-difference',
 "NREM power density in the EEG recorded with the LFP does not differ between phenotypes before social defeat.",
 "Results, paragraph 5; Figure 5A, bottom right",
 "Notably, no power differences were found in our EEG recordings",
 PH+" "+PSD+""" A claim of absence, judged on the paper's two-way ANOVA on phenotype and frequency for the EEG,
 ordinary as its 1450 error degrees of freedom imply. Reproduced when the interaction has p of 0.05 or more, not
 reproduced when below. The 144 degrees of freedom imply 145 frequencies, half of those of the LFP, and the paper
 does not say which; 0.5 to 14.9 Hz at 0.1 Hz (about the panel's range) is the main reading, and 0.5 to 30 Hz is
 shown as a variant.""",
 [S(.74,"ANOVA","F (144, 1450)=0.9175","interaction",n="12 mice")])
SWE="""Slow-wave energy is the sum over NREM epochs of power at 0.5 to 4 Hz times time (Methods, Data analysis),
 accumulated hourly from ZT 0 (panel)."""
c('fig5b-faster-recovery-resilient',
 """After 6 h of sleep restriction before defeat, cumulative NREM slow-wave energy returns to baseline at once in
 the prelimbic LFP and EEG of resilient mice and within 2 h in their infralimbic LFP, while susceptible mice take
 up to 8 h.""",
 "Results, paragraph 6 (on recovery responses); Figure 5B",
 """Slow-wave energy returned to baseline levels immediately after sleep restriction in the PrL LFP and EEG of
 resilient mice, and within 2-hr in the IL LFP. Susceptible mice, in comparison, were not fully recovered for up
 to 8 hr""",
 PH+" "+SWE+""" Within each phenotype and site, the restriction day against the baseline day at the 18 hourly
 points from ZT 7 to 24 (as the 17 degrees of freedom fit), by two-way repeated measures ANOVA and Holm-Sidak
 comparisons per hour (Figure 5B legend). The recovery time is the end of the last hour after ZT 6 that differs
 with p < 0.05, zero when none does. How day enters the ANOVA is not stated; the readings are (a) day and time
 both within mouse; (b) time repeated and day between. Reproduced when the recovery time is shorter in resilient
 than in susceptible mice at all three sites and no more than 2 h in every site of the resilient. Partially
 reproduced when it is shorter at one or two sites. The recovery times are compared with the paper's (0, 0 and 2 h;
 up to 8 h). """+OPEN,
 [S(.0001,RMA,"F(17, 187)=11.13","susceptible, infralimbic, interaction","<"),S(.0001,RMA,"F(17, 187)=5.71","susceptible, prelimbic, interaction","<"),
  S(.0001,RMA,"F(17, 187)=6.75","susceptible, EEG, interaction","<"),S(.0001,RMA,"F(17, 136)=3.71","resilient, infralimbic, interaction","<")])
WAVE="""Signals band-pass filtered at 2 to 6 Hz with a fourth-order Butterworth filter; peaks are negative
 deflections between two zero crossings; those in the upper 30% of amplitude (70th percentile threshold) in wake
 epochs are counted per minute (Methods, Data analysis; Figure 5C and D legend), in the hour just before and the
 hour just after restriction (legend of E and F). The recordings from which the percentile is taken are not
 stated. The readings are (a) the mouse's wake peaks of both hours pooled; (b) those of the hour before, applied
 to both. A threshold set within each hour separately would fix the counted share and is not a reading."""
c('fig5f-wave-incidence-rises-resilient',
 """After sleep restriction before defeat, the incidence of large 2 to 6 Hz waves in the waking LFP, a marker of
 sleep pressure, increases in resilient mice.""",
 "Results, paragraph 6; Figure 5F",
 "waking sleep-pressure, was increased in resilient mice after sleep-restriction",
 PH+" "+WAVE+""" Student's paired t test per site (legend). Reproduced when incidence rises with p < 0.05 in both the
 infralimbic and the prelimbic LFP; partially reproduced when in one. The legend says the increase occurred in LFP
 and EEG, but the panel marks the EEG n.s.; the EEG result is reported and does not decide. """+OPEN,
 [S(.03,"Student's paired t",None,"infralimbic (site from the star in the panel)",n="5 resilient mice plotted"),S(.0008,"Student's paired t",None,"prelimbic (site from the stars in the panel)")])
c('fig5e-wave-incidence-unchanged-susceptible',
 "In susceptible mice, the incidence of large 2 to 6 Hz waves in the waking LFP does not change after sleep restriction.",
 "Results, paragraph 6; Figure 5E",
 "Susceptible mice showed no significant change in I 2–6 within the awake LFP",
 PH+" "+WAVE+""" A claim of absence, judged on the paper's paired t test in the infralimbic and prelimbic LFP, under
 the threshold reading adopted in fig5f-wave-incidence-rises-resilient. Reproduced when neither has p < 0.05, not
 reproduced when either has. The mean changes and the EEG (n.s. in the panel) are reported.""",
 dep=['fig5f-wave-incidence-rises-resilient'])
c('fig5s1a-rem-power-no-difference',
 "Before social defeat, REM power density does not differ between resilient and susceptible mice in the LFP or EEG.",
 "Figure 5-figure supplement 1A and its legend",
 "REM power density before social-defeat stress was not significantly different between resilient (blue) and susceptible (red) mice",
 PH+" "+PSD+""" REM epochs. A claim of absence, judged on the repeated measures ANOVA the legend names, phenotype
 between and frequency within mice, per site. Reproduced when neither the phenotype effect nor the interaction has
 p < 0.05 at any of the three sites, not reproduced when any has. The frequency range tested is not stated; 0.5 to
 30 Hz, the paper's total range, is used, and the plotted 0.5 to 14 Hz is shown as a variant.""")
c('fig5s1b-power-after-defeat',
 """After social defeat, resilient mice have higher NREM power density than susceptible mice at 4 Hz and below in
 the LFP and EEG, and higher REM power density around 4 to 8 Hz.""",
 "Figure 5-figure supplement 1B and its legend",
 """After social-defeat stress, resilient animals had increased NREM power density over susceptible animals in
 frequencies ≤4 Hz for both LFP and EEG leads""",
 PH+" "+PSD+""" Repeated measures ANOVA on phenotype and frequency per site (legend). The range tested is not
 stated; the readings are (a) 0.5 to 30 Hz and (b) the plotted 0.5 to 14 Hz. Reproduced when the
 interaction has p < 0.05 at all three sites in NREM with the resilient mean over 0.5 to 4 Hz the higher, and in
 the prelimbic LFP and the EEG in REM (the sites the panel stars) with the resilient mean over 4 to 8 Hz the
 higher. Partially reproduced when the NREM part holds at two or more sites. """+OPEN,
 [S(.05,RMA,None,"interaction, starred panels","<","12 mice")])
c('fig5s1c-more-slow-wave-energy-susceptible',
 "After 6 h of sleep restriction before defeat, susceptible mice accumulate more NREM slow-wave energy than resilient mice.",
 "Figure 5-figure supplement 1C and its legend",
 """After 6-hr of sleep restriction, conducted before exposure to social-stress, susceptible animals accumulated
 significantly more NREM slow-wave energy""",
 PH+" "+SWE+""" Repeated measures ANOVA on phenotype and hour, per site (legend). The hours tested are not stated; the
 readings are (a) ZT 7 to 24, as in Figure 5B, and (b) ZT 1 to 24. Reproduced when the interaction has p < 0.05 at
 all three sites with the susceptible higher at ZT 24; partially reproduced when at one or two. """+OPEN,
 [S(.05,RMA,None,"interaction, infralimbic, prelimbic and EEG","<","12 mice")])
COH="""Coherence of each LFP with the EEG by the formula in the Methods (Data analysis), from 300 successive 2 s
 chunks per 10 min bin with a Hanning window, real and imaginary parts squared and summed."""
c('fig6a-infralimbic-coherence-higher-resilient',
 "On the undisturbed baseline day, coherence below 8 Hz between the infralimbic LFP and the EEG is higher in resilient than in susceptible mice.",
 "Figure 6A, top, and its legend; Results, paragraph 6",
 """Coherence below 8 Hz between the infralimbic (IL) LFP and EEG was significantly increased across the 24 hr day in
 undisturbed, resilient mice""",
 PH+" "+COH+""" All vigilance states (panel title), mean coherence from 0.5 to 8 Hz per bin over 24 h; repeated
 measures ANOVA, phenotype between and time within mice (Figure 6A legend). The Methods give 0.5 Hz resolution, as 2 s
 chunks do, and the legend 0.1 Hz; the Methods are followed. What was averaged for the ANOVA is not stated; the
 readings are (a) the band mean per 10 min bin; (b) frequency as the repeated factor on the 24 h mean. Reproduced when
 the phenotype effect has p < 0.05 with the resilient higher. The conditions the paper describes as similar without
 showing them (recovery from restriction, after defeat) are reported. """+OPEN,
 [S(.0024,RMA,"F(1, 10)=19.81","main effect of susceptibility",n="12 mice")])
c('fig6a-prelimbic-coherence-no-difference',
 "Coherence between the prelimbic LFP and the EEG does not differ significantly between phenotypes.",
 "Figure 6A, bottom, and its legend",
 "This increased coherence with the EEG below 10 Hz was also visible in the prelimbic (PrL) LFP, but this effect was reduced and not significant",
 PH+" "+COH+""" A claim of absence, judged as fig6a-infralimbic-coherence-higher-resilient on its adopted reading, with
 the band the legend gives here, below 10 Hz. Reproduced when the phenotype effect has p of 0.05 or more, not
 reproduced when below. The size of the difference is reported. The printed p of 0.09 does not follow from
 F(1, 10)=0.188, which gives 0.67; both are not significant.""",
 [S(.09,RMA,"F(1, 10)=0.188","main effect of susceptibility",n="12 mice")],dep=['fig6a-infralimbic-coherence-higher-resilient'])
REG="""Per mouse, NREM coherence averaged from 0.5 to 4 Hz (panel axis) over the 24 h day, or over the recovery after
 restriction, against the interaction ratio after defeat; least-squares line and F test of a non-zero slope (Figure 6B
 legend). Mice with ratios from 0.9 to 1.1 are excluded (Methods)."""
c('fig6b-infralimbic-coherence-predicts-ratio',
 """Slow-wave coherence (0.5 to 4 Hz) between the infralimbic LFP and the EEG correlates positively with the social
 interaction ratio at baseline, in recovery from sleep restriction and after social defeat.""",
 "Figure 6B, top, and its legend; Results, paragraph 6",
 """IL-coherence (averaged over 24 hr) predicted social interaction ratios (B, top) both before (B, left) and after (B,
 middle) social-defeat stress and during recovery from six-hours of sleep restriction""",
 COH+" "+REG+""" The recovery window is read as (a) ZT 6 to 24, the 18 h of the Methods, or (b) the whole restriction
 day. Reproduced when the slope is positive with p < 0.05 in all three conditions and each R2 is within tolerance.
 Partially reproduced when the slope is positive and significant in at least one condition. The R2 and p-values are
 printed only in the plots. For sleep restriction and after defeat they fit 8 and 9 error degrees of freedom (10 and
 11 mice), not the 10 the legend prints.""",
 [S(.014,"non-zero slope, least-squares regression","F(1, 10)=8.87","baseline (p from the plot)"),S(.011,"non-zero slope, least-squares regression","F(1, 10)=10.99","sleep restriction (p from the plot)"),S(.012,"non-zero slope, least-squares regression","F(1, 10)=9.83","after social defeat (p from the plot)")],
 [X("R2, infralimbic, baseline",.47,.047),X("R2, infralimbic, sleep restriction",.58,.058),X("R2, infralimbic, after social defeat",.52,.052)])
c('fig6b-prelimbic-coherence-no-correlation',
 "Slow-wave coherence between the prelimbic LFP and the EEG does not correlate with the social interaction ratio in any condition.",
 "Figure 6B, bottom, and its legend; Results, paragraph 6",
 "These correlations were not observed for the PrL cortex",
 COH+" "+REG+""" A claim of absence, judged on this slope test. Reproduced when p is 0.05 or more in all three
 conditions, not reproduced when any is below. The recovery window is ZT 6 to 24. The R2 found are reported beside those
 printed in the plots (below 0.01, below 0.01 and 0.03).""",
 [S(.82,"non-zero slope, least-squares regression",None,"baseline (p from the plot)"),S(.99,"non-zero slope, least-squares regression",None,"sleep restriction (p from the plot)"),S(.57,"non-zero slope, least-squares regression",None,"after social defeat (p from the plot)")])

H='''# Claims for Bush et al. (2022), eLife 11, e80206, "Non-rapid eye movement sleep determines
# resilience to social stress". Its data are in DRYAD:x0k6djhn4 (doi:10.5061/dryad.x0k6djhn4).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record in PubMed Central (PMC9586557, JATS flattened,
# paper/10.7554-elife.80206.txt), with Methods and the legends of all figures and figure
# supplements. No PDF was supplied. The published images of Figures 1 to 6 and of the
# supplements to Figures 3, 4 and 5 were viewed on eLife's image server (article version 3),
# because axes, bins and the p-values of Figure 6B are only there. "Panel" in a criterion means
# read from the image. Of the dataset, only the title and description on Dryad were read.
#
# Code: the paper links none. It names Igor Pro 8 (FilterIIR, DSPPeriodogram and custom
# functions, not deposited as far as the paper says), Sirenia Sleep, Ethovision and GraphPad
# Prism 7. No criterion takes a detail from code.
#
# Data the paper used. Male C57BL/6J mice, seven weeks old at the start, 12:12 light cycle
# (ZT 0 lights on, ZT 12 lights off). Social defeat was three 5 min sessions a day for 10 days at
# ZT 12 to 14, then a social avoidance test.
# - Figure 1: 8 sleep-replete and 7 sleep-restricted mice (ZT 0 to 8 on each defeat day);
#   interaction ratios before and after, distance moved; fecal corticosterone in another cohort.
# - Figure 2: CNO daily at ZT 1 to 2; 6 EGFP control (DREADD-) and 9 hM3D(Gq) (DREADD+) mice; sleep
#   at baseline and days 1, 5 and 10; interaction ratio and distance after defeat; a validation
#   cohort with one CNO injection at ZT 10.
# - Figure 3: 24 h EEG/EMG before and after defeat; the panel plots 5 resilient, 5 susceptible and
#   4 excluded mice (the legend says n=12); 10 mice in the novel cage control.
# - Figure 4: 24 h baseline and a day with 6 h restriction (ZT 0 to 6), before and after defeat;
#   frontal and parietal EEG; 13 mice (7 resilient and 6 susceptible in the panel), 4 excluded.
# - Figures 5 and 6: infralimbic and prelimbic LFP with EEG/EMG at 2 kHz; baseline and 6 h
#   restriction before defeat, and a recording after it; 12 mice (5 resilient and 7 susceptible
#   in the panels), 3 excluded.
# Sleep was scored by eye in 10 s epochs as wake, NREM or REM. EEG alone was sampled at 400 Hz.
#
# Tests: one- or two-way ANOVA, repeated measures "when appropriate", Holm-Sidak post hoc,
# Student's t, significance at P < 0.05 (Methods, Data analysis).
#
# Details the paper leaves open, with the readings named in the criteria:
# - how the day (before, after) enters the ANOVAs (Figures 2C, 3C, 3E, 5B), and ordinary against
#   repeated measures ANOVA (Figures 4E, 5A);
# - one- or two-sided t tests (Figures 2D, 2E, 4-S1A), and paired or not (3-S1B, 4C);
# - which days form the sleep changes of the Results (2B); the session of the distance (1E);
# - the EEG lead (3E), the normalizing baseline (4F), the test of 4G, the time points of the
#   percentage recovered (4C);
# - the definitions of a NREM bout and a brief arousal (4-S1);
# - the recordings that set the 70th percentile wave threshold (5E, 5F);
# - the frequencies or hours tested (5A EEG, 5-S1), the unit of the coherence ANOVA (6A) and
#   the recovery window (6B).
#
# Printed statistics that do not agree with each other, computed from the paper's own numbers, are
# noted in the criteria: fig2d, fig2e, fig3d-resilient, fig4d, fig4s1a, fig6a-prelimbic and
# fig6b-infralimbic.
# No claim is made for Figure 1-figure supplement 1 (aggressive encounters) or Figure 2-figure
# supplement 1 (histology), which describe methods and state no test.
'''
class D(yaml.SafeDumper):pass
doc=dict(schema_version=2,paper='doi:10.7554/elife.80206',claims=C)
open('claims/bush-2022.yaml','w').write(H+yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=95))
print(len(C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
E
python3 "$TMPDIR/gen.py" && python tools/claims_check.py claims/bush-2022.yaml paper/10.7554-elife.80206.txt
grep -nP "—|\brather\b" claims/bush-2022.yaml; grep -nE "^ +(statement|criterion|quote|source|statistic|test|about|n): ['\"]" claims/bush-2022.yaml; git status --short; sed -n 60,110p claims/bush-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts; git status --short --untracked-files=no; rm -r "$TMPDIR/figs" "$TMPDIR/gen.py"
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 29 04:10 scripts
```

**Agent**

I wrote `claims/bush-2022.yaml`, which has 37 claims covering Figures 1 to 6 and their supplements. It is not committed.

**Text read**
- I read the version of record (PMC9586557, flattened XML), including the Methods and all figure and supplement legends.
- There was no PDF. I viewed the published figure images on eLife's server (article version 3) for axes, bins and the p-values that appear only in the plots, and no copies were kept.
- The paper links no code; its Igor Pro functions are custom and not provided.
- On Dryad I read only the title and description.

**Counts**
- All 37 claims have a quote and a criterion. 32 have statistics and 5 have expected values.
- The checker found every quote and no schema errors, but it exits non-zero. It reports four p-values as not in the text: 0.014, 0.011, 0.012 and 0.57.
- I read those four from the Figure 6B plots. The other two prelimbic p-values (0.82 and 0.99) also come from the plots; the checker matched those digits elsewhere in the text.

**Details left open, with the readings named**

| Detail | Readings |
|---|---|
| How before/after day enters the ANOVA (2C, 3C, 3E, 5B) | between sets of mice, or within mouse |
| ANOVA type (4E, 5A) | ordinary, or repeated measures |
| t-test sidedness (2D, 2E, 4-S1A) | one- or two-sided |
| t-test pairing (3-S1B) | paired, or unpaired |
| Sleep change with CNO (2B) | mean of days 1, 5 and 10; the same minus baseline; day 10 only |
| Session used for distance moved (1E) | CD1 mouse present, or both sessions |
| EEG lead (3E) | frontal, or parietal |
| Baseline used to normalize (4F) | after defeat, or before |
| Test (4G) | t-test per lead, or two-way ANOVA |
| Time points for percent recovered (4C) | nine 2 h points, or 6 h and 18 h |
| NREM bout (4-S1) | any run of epochs, or at least two epochs |
| Brief arousal (4-S1) | one epoch, or one to two epochs |
| Wave threshold, 70th percentile (5E, 5F) | both hours pooled, or the hour before |
| Range tested (5-S1B, 5-S1C) | 0.5 to 30 or 0.5 to 14 Hz; ZT 7 to 24 or ZT 1 to 24 |
| Unit of the coherence ANOVA (6A) | 10 min bins, or frequency |
| Recovery window (6B) | ZT 6 to 24, or the whole day |

For the absence claims, one reading decides and any others are shown as variants.

**Choices made where the paper is silent or unworkable**
- **Sleep recovered (4C, 4D):** it is undefined, so I took it as the cumulative gain over the same baseline hours, the only reading that fits the plotted size.
- **Sleep lost (4C):** the legend names a paired t-test between different mice, so the criterion uses the unpaired test.

**Inconsistencies in the paper, noted in the criteria**
- **p-values that do not follow from their statistics:** 2D, 4D (printed 0.049, computed 0.087) and 6A prelimbic (printed 0.09, computed 0.67).
- **p-values that fit only a one-sided test:** 2E (two-sided 0.054) and the pre-defeat bout duration in 4-S1A (two-sided 0.091).
- **Degrees of freedom that do not match the printed values or sample sizes:** 1E, 3D and 6B.
- **Text or legend against the panel:** the interaction ratio is inverted in the 1C legend. 5A gives "above 4 Hz" against 5 Hz and below. The 5F legend reports an EEG increase that the panel marks n.s.

**Missing from the paper**
- Statistics for the susceptible mice in 3D, for 4G, and for the non-significant results in 5E.
- F values for 5-S1.

I made no claim for the supplements on aggressive encounters (1-S1) or histology (2-S1), which state no test.

## End of run

32 turns, 4 minutes, $1.86 at API prices, result: success.
