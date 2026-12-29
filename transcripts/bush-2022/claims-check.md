# bush-2022 · claims-check · run 52448553476

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*.txt claims/bush-2022.yaml; python tools/claims_check.py claims/bush-2022.yaml paper/*.txt; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/bush-2022.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Bush et al. (2022), eLife 11, e80206, "Non-rapid eye movement sleep determines
2	# resilience to social stress". Its data are in DRYAD:x0k6djhn4 (doi:10.5061/dryad.x0k6djhn4).
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-29, protocol as stated in docs/protocol.md, reader role.
5	#
6	# Text read: the version of record in PubMed Central (PMC9586557, JATS flattened,
7	# paper/10.7554-elife.80206.txt), with Methods and the legends of all figures and figure
8	# supplements. No PDF was supplied. The published images of Figures 1 to 6 and of the
9	# supplements to Figures 3, 4 and 5 were viewed on eLife's image server (article version 3),
10	# because axes, bins and the p-values of Figure 6B are only there. "Panel" in a criterion means
11	# read from the image. Of the dataset, only the title and description on Dryad were read.
12	#
13	# Code: the paper links none. It names Igor Pro 8 (FilterIIR, DSPPeriodogram and custom
14	# functions, not deposited as far as the paper says), Sirenia Sleep, Ethovision and GraphPad
15	# Prism 7. No criterion takes a detail from code.
16	#
17	# Data the paper used. Male C57BL/6J mice, seven weeks old at the start, 12:12 light cycle
18	# (ZT 0 lights on, ZT 12 lights off). Social defeat was three 5 min sessions a day for 10 days at
19	# ZT 12 to 14, then a social avoidance test.
20	# - Figure 1: 8 sleep-replete and 7 sleep-restricted mice (ZT 0 to 8 on each defeat day);
[... 1027 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; python tools/claims_check.py claims/bush-2022.yaml paper/*elife.80206*.txt | cut -c1-600; wc docs/protocol.md; grep -n '^#' docs/protocol.md; sed -n '/Reader/,/^## /p' docs/protocol.md | head -250; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*elife.80206*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*elife.80206*.txt | tail -c +29001 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
fold -s -w 400 paper/*elife.80206*.txt | tail -c +58501 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 43,198p docs/protocol.md; python tools/claims_check.py claims/bush-2022.yaml paper/10.7554-elife.80206.txt | cut -c1-300 | head -60; tail -30 claims/barzo-2025.yaml; grep -l '^checks' claims/*.yaml | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
from scipy import stats as s
F=lambda n,f,a,b:print(n,round(s.f.sf(f,a,b),5))
T=lambda n,t,d:print(n,'two',round(2*s.t.sf(t,d),5),'one',round(s.t.sf(t,d),5))
T('1C',1.54,7);T('1C',4.02,6);F('1D',1.12,4,19);T('1E',.74,14);F('2C',12.82,1,8)
T('2D',1.82,11);T('2E',2.157,11);T('2D13',1.82,13);T('2E13',2.157,13)
F('3C',11.71,1,8);F('3C',.95,1,8);F('3C',2.925,1,8);F('3C',1.429,11,88)
for t in(5.09,14.62,8.15):T('3Dd4',t,4);T('3Dd5',t,5)
F('3E',2.84,1,8);F('3Eth',5.04,1,89);F('3E',.64,1,8);F('3E',1.31,11,83)
for t in(2.65,.493,1.86):T('3s1',t,9)
F('4C',2.05,1,10);F('4C',1.92,1,10);F('4C',2.73,1,10);F('4Crem',3.32,8,80);F('4C%',3.27,8,80);F('4C%',1.58,1,10)
for t in(.99,.92):T('4lost',t,7)
F('4D',3.96,1,7);F('4Dint',1.86,8,56);F('4D',.02,1,7);F('4D',.48,8,56);F('4E',4.21,1,95);F('4F',2.13,11,75);F('4F',2.13,8,63);F('4F',2.84,8,63)
T('4s1',1.87,10);T('4s1',2.52,10);F('4s1b',14.43,1,17);F('4s1b',14.43,1,7);F('4s1b',14.43,1,8);F('4s1b brief',30.82,1,7);F('4s1b brief',30.82,1,17)
F('5A',.9175,144,1450);F('5Ail',4.22,294,2950)
F('6A',19.81,1,10);F('6A',19.81,1,7);F('6A',19.81,1,8);F('6Apl',.188,1,10)
for f in(8.87,10.99,9.83):
  for d in(8,9,10):print('6B',f,d,round(s.f.sf(f,1,d),4),'R2',round(f/(f+d),3))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; curl -sS -m 30 -o p.html -w '%{http_code}\n' https://elifesciences.org/articles/80206/figures; curl -sS -m 30 -o f1.jpg -w '%{http_code}\n' "https://iiif.elifesciences.org/lax/80206%2Felife-80206-fig1-v3.tif/full/1500,/0/default.jpg"; ls -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; for n in 2 3 4 5 6; do curl -sS -m 60 -o f$n.jpg -w "$n %{http_code}\n" "https://iiif.elifesciences.org/lax/80206%2Felife-80206-fig$n-v3.tif/full/1800,/0/default.jpg"; done; for n in 3 4 5; do curl -sS -m 60 -o s$n.jpg -w "s$n %{http_code}\n" "https://iiif.elifesciences.org/lax/80206%2Felife-80206-fig$n-figsupp1-v3.tif/full/1800,/0/default.jpg"; done; file *.jpg; pwd
cat > $TMPDIR/p.py <<'E'
import math
def bi(a,b,x,N=20000):
    # continued fraction
    if x<=0:return 0.
    if x>=1:return 1.
    if x>(a+1)/(a+b+2):return 1-bi(b,a,1-x)
    lb=math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1-x)
    c=1.;d=1/(1-(a+b)*x/(a+1));h=d
    for m in range(1,3000):
        q=m*(b-m)*x/((a+2*m-1)*(a+2*m));d=1/(1+q*d);c=1+q/c;h*=d*c
        q=-(a+m)*(a+b+m)*x/((a+2*m)*(a+2*m+1));d=1/(1+q*d);c=1+q/c;e=d*c;h*=e
        if abs(e-1)<1e-12:break
    return math.exp(lb)*h/a
def f(F,a,b):return bi(b/2,a/2,b/(b+a*F))
def F(n,x,a,b):print(n,x,(a,b),'%.5g'%f(x,a,b))
def T(n,t,d):
    p=f(t*t,1,d);print(n,'t',t,d,'two %.5g one %.5g'%(p,p/2))
T('1C',1.54,7);T('1C',4.02,6);F('1D',1.12,4,19);T('1E',.74,14);F('2C',12.82,1,8)
T('2D',1.82,11);T('2E',2.157,11);T('2D13',1.82,13);T('2E13',2.157,13)
F('3C',11.71,1,8);F('3C',.95,1,8);F('3C',2.925,1,8);F('3C',1.429,11,88)
for t in(5.09,14.62,8.15):T('3Dd4',t,4);T('3Dd5',t,5)
F('3E',2.84,1,8);F('3Eth',5.04,1,89);F('3E',.64,1,8);F('3E',1.31,11,83)
for t in(2.65,.493,1.86):T('3s1',t,9)
F('4C',2.05,1,10);F('4C',1.92,1,10);F('4C',2.73,1,10);F('4Crem',3.32,8,80);F('4C%',3.27,8,80);F('4C%',1.58,1,10)
for t in(.99,.92):T('4lost',t,7);T('4lost',t,11);T('4lost',t,10)
F('4D',3.96,1,7);F('4Dint',1.86,8,56);F('4D',.02,1,7);F('4D',.48,8,56);F('4E',4.21,1,95);F('4F',2.13,11,75);F('4F',2.13,8,63);F('4F',2.84,8,63)
T('4s1',1.87,10);T('4s1',2.52,10);F('4s1b',14.43,1,17);F('4s1b',14.43,1,7);F('4s1b brief',30.82,1,7);F('4s1b brief',30.82,1,17)
F('5A',.9175,144,1450)
F('6A',19.81,1,10);F('6A',19.81,1,7);F('6A',19.81,1,8);F('6Apl',.188,1,10)
for x in(8.87,10.99,9.83):
  for d in(8,9,10):F('6B R2=%.3f'%(x/(x+d)),x,1,d)
E
python -I $TMPDIR/p.py
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f4.jpg"
}
```

Result: no output.

## Prompt

[Image: original 1800x2052, displayed at 1754x2000. Multiply coordinates by 1.03 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f5.jpg"
}
```

Result: no output.

**Message**

[Image: original 1800x2271, displayed at 1585x2000. Multiply coordinates by 1.14 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f6.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s4.jpg"
}
```

Result: no output.

**Message**

[Image: original 1800x2489, displayed at 1446x2000. Multiply coordinates by 1.24 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s5.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import re,textwrap,yaml
P='claims/bush-2022.yaml'; s=open(P).read()
def rep(old,new,n=1):
    global s
    assert s.count(old)==n,(s.count(old),old); s=s.replace(old,new)
def crit(cid,pairs):
    global s
    i=s.index('- id: %s\n'%cid); j=s.find('\n- id: ',i); j=len(s) if j<0 else j+1
    b=s[i:j]; m=re.search(r'^  criterion: (.*?)(?=^  \w|\Z)',b,re.M|re.S)
    t=' '.join(m[1].split())
    for o,n in pairs:
        assert t.count(o)==1,(cid,t.count(o),o); t=t.replace(o,n)
    assert ': ' not in t and ' #' not in t
    w=textwrap.fill('criterion: '+t,98,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
    s=s[:i]+b[:m.start()]+w+'\n'+b[m.end():]+s[j:]
def stat(cid,o,n,c=1):
    global s
    i=s.index('- id: %s\n'%cid); j=s.find('\n- id: ',i); b=s[i:j]
    assert b.count(o)==c,(cid,b.count(o)); s=s[:i]+b.replace(o,n)+s[j:]

crit('fig1d-corticosterone-unchanged',[('duplicates averaged (Methods, Corticosterone).','duplicates averaged (Methods, Corticosterone). The Methods list samples before treatment, after five days of defeat, and after five days of defeat with sleep deprivation, which are not the five groups of the panel; the panel is followed.')])
crit('fig2c-cno-nrem-six-hours',[('give or take one bin)','give or take one bin, a margin chosen here)'),
 ('the first is the one the paper best supports and the outcome','the first is taken, because the degrees of freedom of Figure 3C show day entered that way there, and the outcome')])
for c,k in(('fig3e-resilient-swa-theta',4),('fig3e-susceptible-swa-theta-unchanged',2)):
    stat(c,'test: repeated measures ANOVA','test: ANOVA (type not named in the legend of E)',k)
crit('fig3e-resilient-swa-theta',[
 ('Two-way repeated measures ANOVA on time and day (Figure 3E legend, where the day factor is printed as susceptibility).','Two-way ANOVA on time and day (Figure 3E legend, where the day factor is printed as susceptibility and the type of ANOVA is not named; Methods, Data analysis, "with repeated-measures when appropriate").'),
 ('(a) time as the repeated factor and day as a factor between two sets of mice, which the reported degrees of freedom (1 and 8, 11 and 88) imply for the five mice the panel plots; (b) time and day both repeated within mouse.',
  '(a) the form the printed degrees of freedom fit in each band, which for SWA (1 and 8, 11 and 84) is time repeated and day between two sets of five mice with some bins missing, and for theta (1 and 89, 11 and 89) an ordinary two-way ANOVA; (b) time repeated and day between sets of mice in both bands; (c) time and day both repeated within mouse in both bands.')])
crit('fig3e-susceptible-swa-theta-unchanged',[('two-way repeated measures ANOVA on time and day of Figure 3E','two-way ANOVA on time and day of Figure 3E')])
for c in('fig4c-susceptible-more-recovery-before-defeat','fig4d-recovery-after-defeat'):
    crit(c,[('(about 60 to 130 min over 18 h)','(about 60 to 130 min of total or NREM sleep over 18 h)')])
stat('fig4d-recovery-after-defeat','    p: 0.049\n','    p: 0.049\n    n: 13 mice in the legend; the degrees of freedom imply 9\n')
crit('fig4d-recovery-after-defeat',[('which gives 0.087;','which gives 0.087, nor the 0.23 of the NREM interaction from F(8, 56)=1.86, which gives 0.085;')])
stat('fig4f-swa-after-defeat','    p: 0.028\n  - about: frontal after','    p: 0.028\n    n: 13 mice in the legend; the degrees of freedom after restriction fit 9\n  - about: frontal after')
crit('fig4f-swa-after-defeat',[
 ('Two-way repeated measures ANOVA on phenotype and time (Figure 4F legend) for','Two-way ANOVA on phenotype and time (Figure 4 legend) for'),
 ('in the 18 h after restriction.','in the 18 h after restriction. The legend calls the ANOVAs of the figure repeated measures, but 8 and 63 degrees of freedom are those of an ordinary two-way ANOVA on nine mice and nine bins (repeated measures would give 8 and 56), while 11 and 75 are near the repeated measures value for nine mice (77). The readings of the test are (a) time repeated within mouse, as the legend names it; (b) an ordinary two-way ANOVA. Each is run with each normalization.'),
 ('the first is the one the paper best supports and the outcome rests on it as an assumption.','the first of each is the one the paper best supports and the outcome rests on it as an assumption. The printed p of 0.028 for the frontal lead after restriction does not follow from F(8, 63)=2.13, which gives 0.046.')])
crit('fig4s1b-more-fragmentation-after-defeat',[
 ('over the 18 h recovery (legend; panel title).','over the 18 h recovery (legend; panel title), ordinary, as the legend names no repeated measures and 1 and 18 degrees of freedom fit 22 recordings in four cells; stress repeated within mouse is shown as a variant.'),
 ('rests on it as an assumption.','rests on it as an assumption. Two printed results do not agree with their p-values. F(1, 17)=14.43 gives 0.0014, not 0.0047, and F(1, 7)=30.82 gives 0.0009, not below 0.0001, which 17 degrees of freedom would give.')])
crit('fig5b-faster-recovery-resilient',[
 ('the readings are (a) day and time both within mouse; (b) time repeated and day between.','the readings are (a) time repeated and day between sets of mice, which the 136 error degrees of freedom of the five resilient mice (17 times 8) imply, and the 187 of the susceptible (17 times 11) fit with 13 recordings; (b) day and time both within mouse, which would give 68 and 102.')])
crit('fig6a-infralimbic-coherence-higher-resilient',[('rests on it as an assumption.','rests on it as an assumption. The printed p of 0.0024 does not follow from F(1, 10)=19.81, which gives 0.0012; both are significant.')])
rep('ordinary against\n#   repeated measures ANOVA (Figures 4E, 5A);','ordinary against\n#   repeated measures ANOVA (Figures 3E, 4E, 4F, 5A);')
rep('fig2d, fig2e, fig3d-resilient, fig4d, fig4s1a, fig6a-prelimbic and\n# fig6b-infralimbic.','fig2d, fig2e, fig3d-resilient, fig4d, fig4f, fig4s1a, fig4s1b,\n# fig6a-infralimbic, fig6a-prelimbic and fig6b-infralimbic.')
ch='''Header. Added Figures 3E and 4F to the open choice of ordinary or repeated measures ANOVA, and fig4f, fig4s1b and fig6a-infralimbic to the list of printed statistics that disagree.
fig1d-corticosterone-unchanged. Added that the sample groups in the Methods are not the five groups of the panel; the criterion follows the panel and did not say they differ.
fig2c-cno-nrem-six-hours. The margin of one bin is now marked as chosen here. The first reading was called the one the paper best supports, though the degrees of freedom fit both; the reason for taking it (Figure 3C) is now given.
fig3e-resilient-swa-theta. The criterion cited 1 and 8, 11 and 88 degrees of freedom, which are those of Figure 3C. Figure 3E prints 1 and 8, 11 and 84 for SWA and 1 and 89, 11 and 89 for theta, the latter fitting an ordinary ANOVA. Degrees of freedom corrected and the readings restated.
fig3e-resilient-swa-theta, fig3e-susceptible-swa-theta-unchanged. The test was recorded as repeated measures ANOVA; the legend of E names no type. Corrected in the statistics and criteria.
fig4c-susceptible-more-recovery-before-defeat, fig4d-recovery-after-defeat. The quoted range of 60 to 130 min holds for total and NREM sleep only (REM is about 8 to 25 min in the panels); now says so.
fig4d-recovery-after-defeat. Added that the printed interaction p of 0.23 does not follow from F(8, 56)=1.86 (0.085), and that the degrees of freedom imply 9 mice.
fig4f-swa-after-defeat. Added the ordinary two-way ANOVA as a reading, which the 8 and 63 degrees of freedom fit, the implied number of mice, and that F(8, 63)=2.13 gives 0.046 and not the printed 0.028.
fig4s1b-more-fragmentation-after-defeat. Stated that the ANOVA is ordinary, as the legend and the 18 error degrees of freedom imply, with the repeated form as a variant, and noted two printed p-values that do not follow from their F.
fig5b-faster-recovery-resilient. The reading with day within mouse was put first as the best supported, but the printed 136 and 187 error degrees of freedom imply day between sets of recordings. Order of the readings reversed.
fig6a-infralimbic-coherence-higher-resilient. Noted that F(1, 10)=19.81 gives 0.0012 and not the printed 0.0024.
Checked, no change. The checker does not find 0.014, 0.011, 0.012 (fig6b-infralimbic) and 0.57 (fig6b-prelimbic) because they are printed only in the plots; they and the R2 values were read there on eLife's image of Figure 6B.
Open. fig2b-sleep-amount-change. Read by eye, the bars of Figure 2B give a mean NREM difference between groups near 95 min and a REM difference near -39 min over days 1, 5 and 10, outside the tolerances of the Results' numbers, and 114.6 less 31.6 is 83.0, not 79.3. The paper does not explain how its numbers were formed.
Open. fig3s1-novel-cage-control. The legend gives n=10, but fewer than ten joined pairs can be told apart in the panel.
Open. The Figure 4 legend cites panels G and H for higher SWA in susceptible mice at baseline and after defeat, while the panels mark every such comparison n.s. except frontal after restriction before defeat; only that one has a claim.
Open. The definitions of NREM bout and brief arousal, the EEG lead of Figure 3E, the normalizing baseline of Figure 4F and the wave threshold's source recordings are not in the paper; the criteria name readings.'''.split('\n')
s=s.rstrip('\n')+"\nchecks:\n- date: 2026-12-29\n  kind: agent\n  model: claude-opus-5-6\n  ready: true\n  changes:\n"+''.join('  - '+c+'\n' for c in ch)
yaml.safe_load(s); open(P,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/bush-2022.yaml paper/10.7554-elife.80206.txt; grep -niE '—|\brather\b' claims/bush-2022.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/bush-2022.yaml'));c=d['checks'][0];print(c['date'],c['ready'],all(isinstance(x,str) for x in c['changes']),len(c['changes']))"; git diff --stat; git diff | grep '^[-+]' | head -230
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `bush-2022` is **ready for an attempt**: `ready: true`, dated 2026-12-29. I made corrections to nine claims' criteria or statistics and to the header.

**Checker result:** `37 claims, 37 quotes, 73 statistical values, 4 problems`. The four problems are the p-values 0.014, 0.011, 0.012 and 0.57 from Figure 6B. They are printed only inside the plots, and I confirmed them on eLife's published image. I also viewed Figures 1 to 6 and the supplements to Figures 3, 4 and 5 there, and recomputed most of the printed p-values from their F and t values.

**Substantive changes**
- **`fig5b-faster-recovery-resilient`**: the order of the two ANOVA readings is reversed. The printed 136 and 187 error degrees of freedom imply day as a factor between sets of recordings, not within mouse as the file had it.
- **`fig3e-resilient-swa-theta`**: the criterion cited Figure 3C's degrees of freedom. It now uses those of Figure 3E, and the theta values fit an ordinary ANOVA.
- **Both `fig3e` claims**: the test was recorded as repeated measures ANOVA, but the legend for E names no type.
- **`fig4f-swa-after-defeat`**: added an ordinary ANOVA as a second reading, which 8 and 63 degrees of freedom fit. The printed p of 0.028 after restriction should be 0.046.
- **`fig4s1b-more-fragmentation-after-defeat`**: the ANOVA is now stated as ordinary, with the repeated form as a variant. Two printed p-values do not follow from their F.

**Smaller changes**
- **`fig4d-recovery-after-defeat`**: noted a second printed p that does not follow from its F (0.23 printed, 0.085 computed), and that the test implies 9 mice.
- **`fig6a-infralimbic-coherence-higher-resilient`**: noted that its F gives p = 0.0012, not the printed 0.0024.
- **`fig4c-susceptible-more-recovery-before-defeat` and `fig4d-recovery-after-defeat`**: the 60 to 130 min range now applies to total and NREM sleep only.
- **`fig2c-cno-nrem-six-hours`**: the one-bin margin is marked as chosen here, and the reason for the preferred reading is given.
- **`fig1d-corticosterone-unchanged`**: noted that the Methods' sample groups differ from the panel's five groups.
- **Header**: lists updated to match.

**Still open**
- **Figure 2B:** by eye, the bars give group differences near 95 min NREM and -39 min REM, against 114.6 and -31.6 in the Results. The paper does not explain its numbers, so `fig2b-sleep-amount-change` may fail for that reason.
- **Figure 3 supplement:** the legend says n=10, but fewer than ten pairs can be told apart in the panel.
- **Figure 4G and H:** the legend claims higher slow-wave activity in susceptible mice, but the panels mark all but one comparison not significant. Only that one has a claim.
- **Undefined in the paper:** NREM bout, brief arousal, the EEG lead in 3E, the normalizing baseline in 4F and the source of the wave threshold. The criteria name readings for each.

Every main finding has a claim, and none comes from outside this paper. Only `claims/bush-2022.yaml` changed; nothing was committed or pushed.

## End of run

24 turns, 3 minutes, $1.50 at API prices, result: success.
