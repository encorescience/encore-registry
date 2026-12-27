# camp-2013 · claims-check · run 51920683114

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims/camp-2013.yaml; cat claims/camp-2013.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/camp-2013.yaml "$f"; wc "$f"; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/12761696-4c9f-46a9-b69e-e2ef4f59dd1a/tool-results/bgw6y8x2a.txt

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

**Agent calls Read**

```json
{
 "file_path": "claims/camp-2013.yaml"
}
```

```
1	# Claims for de Camp (2013), F1000Research 2:127, doi:10.12688/f1000research.2-127.v1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
3	# protocol as stated in docs/protocol.md. The data were not looked at.
4	#
5	# Text read: the version of record, version 1 (PDF text, with pages 8, 9, 10, 12 and 13 viewed for
6	# Table 1 and Figures 5, 6, 7, 9, 10 and 11). The paper has no supplement and links no analysis code.
7	# It names two deposits: the Spike2 recordings (figshare 695021) and the confocal images (figshare
8	# 695020).
9	#
10	# Data the paper describes. Seven forager honeybees (Apis mellifera). Single-electrode intracellular
11	# recordings at the lateral margin of the alpha lobe, 20 000 Hz, Spike2 and CED Micro 1401, with
12	# Neurobiotin filling. Seven recordings of dye-coupled Protocerebro Calycal Tract (PCT) neurons are
13	# analysed, named by bee and hemisphere (ri right, le left). Units and total time from Figure 5:
14	#   A n90127ble 2 units, 238 s; B n90122bri 2 units, 381 s; C n90127le 2 units, 184 s;
15	#   D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;
16	#   F n90127ri 5 units, 136 s; G n80108 (N80108ri in Table 1) 5 units, 546 s.
17	# An eighth recording is of one singly stained PCT neuron without calycal arborizations (Figures 2
18	# and 11). Stimuli: odours and light for 4 s, touch and sugar water on the antennae; the order in each
19	# recording is in the legend of Figure 5.
20	#
[... 908 more lines not kept]
```

**Agent calls Bash**

```bash
for f in paper/*.txt; do python tools/claims_check.py claims/camp-2013.yaml "$f"; done; grep -n "Reader\|^## \|^### \|^5\. " docs/protocol.md
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

**Agent calls Bash**

```bash
tail -c +29001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 43,198p docs/protocol.md; ls tools docs claims | head -60; grep -ln "^checks" claims/*.yaml | head; python -c "import scipy,fitz" ; which pdftoppm
```

```
Exit code 1
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 paper/*.txt | head -c 4000
cat > $TMPDIR/t.py <<'E'
import yaml,re,sys
t=open(sys.argv[1]).read()
t=t.replace('10×10-7','1.0×10-6')
rows=re.findall(r'^(N\d+\w*)( u\du\d)? SR s: (-?[\d.]+) \(Pval: ([^)]*)\)(?: NS)?, l: (-?[\d.]+) \(Pval: ([^)]*)\)',t,re.M)
def p(s): 
    m=re.match(r'([\d.]+)[x×]10-(\d+)$',s); return float(m[1])*10**-int(m[2]) if m else float(s)
P={(a+(b or ' u1u2')):(float(c),p(d),float(e),p(f)) for a,b,c,d,e,f in rows}
print(len(rows),len(P))
D=yaml.safe_load(open('claims/camp-2013.yaml'))
C={c['id']:c for c in D['claims']}
for id,k in(('table1-short-timescale-rho',0),('table1-long-timescale-rho',2)):
    c=C[id]; seen=set()
    for s in c['statistics']:
        v=P[s['about']];seen.add(s['about'])
        r=float(s['statistic'].split('=')[1]);q=float(s['p'])
        if r!=v[k] or abs(q-v[k+1])>1e-3*max(q,v[k+1]): print('BAD',id,s,v)
    for e in c['expected']:
        n=e['quantity'].split(',')[0]
        if e['value']!=P[n][k] or abs(e['tolerance']-max(.01,round(abs(e['value'])/10,4)))>1e-9: print('BADE',e,P[n])
    print(id,len(seen),len(c['expected']), min(v[k] for v in P.values()),max(v[k] for v in P.values()),sum(v[k]<0 for v in P.values()))
import numpy as np
from scipy.stats import spearmanr,t as T
from scipy.optimize import differential_evolution
def rho(a,b,N):
    x=np.zeros(N);y=np.zeros(N);x[:a]=np.arange(1,a+1);y[:b]=np.arange(1,b+1);return spearmanr(x,y)[0]
print('min', min((rho(a,b,200),a,b) for a in range(5,201,5) for b in range(5,201,5)))
from scipy.optimize import brentq
for k in(0,2):
  for n,v in sorted(P.items()):
    r,q=abs(v[k]),v[k+1]
    if q<=1e-305 or q<=0: continue
    f=lambda N,r=r:T.logsf(r*np.sqrt((N-2)/(1-r*r)),N-2)+np.log(2)-np.log(q)
    def s(r):
        try:return round(brentq(lambda N:f(N,r),4,1e5))
        except Exception:return None
    print('sl'[k//2],n,v[k],q,s(r+.005),s(r),s(r-.005))
for rec,m in(('N90127ri',5),('N90120ri',4),('N80108ri',5),('N90122ri',3)):
    N=200;pairs=[(int(k[-3])-1,int(k[-1])-1,v[0]) for k,v in P.items() if k.startswith(rec+' ')]
    best=None
    for j in range(m):
        def g(z):
            n=[max(1,int(round(a*N))) for a in z];n[j]=N
            return max(abs(rho(n[a],n[b],N)-r) for a,b,r in pairs)
        o=differential_evolution(g,[(0.01,1)]*m,maxiter=60,popsize=10,seed=1,polish=False)
        z=list(o.x);z[j]=1
        if best is None or o.fun<best[0]: best=(o.fun,[round(a,3) for a in z])
    print(rec,len(pairs),best)
E
python $TMPDIR/t.py paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pg; pdftoppm -r 110 -png paper/*.pdf $TMPDIR/pg/p || python -c "
import fitz,glob,os
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i,p in enumerate(d): p.get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/pg/p-{i+1:02d}.png')"; ls $TMPDIR/pg; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

All table values and tolerances match the paper. I still need numeric tools and the figures, so I'm checking what is available.

**Agent calls Bash**

```bash
sed -n 128,146p docs/protocol.md; python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy pymupdf pyyaml 2>&1 | tail -3; for f in $(ls -t claims/*.yaml | head -3000 | xargs grep -l "^checks" | head -2); do echo "== $f"; sed -n '/^checks/,$p' $f; done
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.12688-f1000research.2-127.v1.pdf",
 "pages": "8-13"
}
```

```
standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
     the one they all give; when they give different outcomes, the author
     adopts the reading the paper best supports, as an assumption, or blocks
     the claim as `methods_underspecified` when no choice is defensible
     (author, step 1.6), with every result shown. An outcome that rests on a
     choice the paper does not make is marked as resting on an assumption.
   - For a claim of absence ("no difference", "did not change"), the
     criterion names the test and threshold the paper used. The claim is
     reproduced when that test does not find the effect and not reproduced
     when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.

[... 43 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=$TMPDIR/v/bin/python; $P $TMPDIR/t.py paper/*.txt; $P -c "
import fitz,glob,os
d=fitz.open(glob.glob('paper/*.pdf')[0])
for i in (7,8,9,11,12): 
  p=d[i]; p.get_pixmap(dpi=140).save(os.environ['TMPDIR']+f'/pg/p-{i+1:02d}.png')
  print(i+1,[(b['bbox'],b['width'],b['height']) for b in p.get_image_info()])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import re,numpy as np
from scipy.stats import rankdata
N=400
R=np.array([rankdata(np.r_[np.arange(1,a+1),np.zeros(N-a)]) for a in range(1,N+1)])
R=np.corrcoef(R)
import sys
t=open(sys.argv[1]).read()
rows=re.findall(r'^(N80108ri) u(\d)u(\d) SR s: (-?[\d.]+)',t,re.M)
pr=[(int(a)-1,int(b)-1,float(r)) for _,a,b,r in rows]
rng=np.random.default_rng(0);best=(9,)
for j in range(5):
  for _ in range(60):
    n=rng.integers(0,N,5);n[j]=N-1
    err=lambda n:max(abs(R[n[a],n[b]]-r) for a,b,r in pr)
    sse=lambda n:sum((R[n[a],n[b]]-r)**2 for a,b,r in pr)
    for it in range(15):
      for i in range(5):
        if i!=j:
          c=sum((R[:,n[b if a==i else a]]-r)**2 for a,b,r in pr if i in(a,b)); n[i]=int(np.argmin(c))
    if err(n)<best[0]: best=(err(n),(n+1)/N,[(a+1,b+1,r,round(R[n[a],n[b]],3)) for a,b,r in pr])
print(best)
E
timeout 60 $TMPDIR/v/bin/python $TMPDIR/u.py paper/*.txt
$TMPDIR/v/bin/python -W ignore -c "
import pymupdf,glob,os
d=pymupdf.open(glob.glob('paper/*.pdf')[0])
for pg,n,r in ((8,'5',(50,80,300,465)),(8,'6',(305,75,560,340)),(10,'7',(105,80,490,510)),(12,'9',(85,80,530,260)),(12,'10',(85,400,530,570)),(13,'11',(155,80,440,365))):
  d[pg-1].get_pixmap(clip=pymupdf.Rect(*r),dpi=230 if n!='7' else 200).save(os.environ['TMPDIR']+f'/pg/f{n}.png')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f9.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f11.png"
}
```

Result: no output.

**Agent**

The figures show a few points to correct, so I'm applying the edits now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
f='claims/camp-2013.yaml'; t=open(f).read()
def r(a,b):
    global t
    pat=r'\s+(?:# +)?'.join(map(re.escape,a.split()))
    m=re.findall(pat,t); assert len(m)==1,(len(m),a)
    t=re.sub(pat,lambda _:b,t)
# header
r('''window or threshold is given. The figures show 2 s before to 6 s after onset in 0.1 s bins, and
stimuli last 4 s (Methods), so the rate before is taken from -2 to 0 s. Readings of the rate during:
(r1) 0 to 4 s, the whole stimulus; (r2) the first 0.5 s, the phasic period the Introduction cites
from earlier work on these neurons.''',
'''window or threshold is given. The figures show 2 s before to 6 s after onset in 0.1 s bins, and
#   odours and light last 4 s (Methods), so the rate before is taken from -2 to 0 s. Readings of the
#   rate during: (r1) 0 to 4 s, the whole stimulus; (r2) 0.1 to 0.6 s, the 500 ms phasic period after
#   a latency of 75 to 128 ms that the Introduction cites from earlier work on these neurons, with the
#   latency rounded to the 0.1 s bins of the figures. Sugar water and touch were one short touch
#   (Methods, for sugar), so for them r1 is a span after the contact and not the stimulus itself.''')
r('''D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;''',
'''D n90122ri 3 units, time not printed; E n90120ri 4 units, time not printed;
#   (rho and p of the 1 s bins in Table 1 imply about 450 bins for D and 212 for E);''')
r('''number of 1 ms bins. This is an inference''',
'''number of 1 ms bins. The counts that fit also rank the units as the rates in Figure 5E, 5F and
#   5G do (for N80108ri u4, u1, u3, u2, u5). This is an inference''')
i=t.index('schema_version: 2'); h,b=t[:i],t[i:]
b,n=re.subn(r'(?<![\d.])0(\s+)to(\s+)0\.5(\s+)s',r'0.1\1to\g<2>0.6\3s',b); print('r2 windows',n)
t=h+b
r('start of the recording is used. Reproduced when all 32 values','''start of the recording is used. The
    printed rho and p of N90127le (-0.1, 0.3) imply about 110 bins, at most about 150 with rounding,
    and not the 184 s of Figure 5C, so that value may come from part of the recording; which part
    is not said, and the whole recording is used. Reproduced when all 32 values''')
r('is confined to its beginning. The end of','''is confined to its beginning. The likeness of the spikes is shown by overlaying
    them and is not judged, as the paper gives no measure of "uniformly shaped". The end of''')
r('not reproduced when either unit falls outside under both.','''not reproduced when
    either unit falls outside under both; partially reproduced in every other case.''')
r('Figure 7D shows spikes only before onset, in one trial.','''Figure 7D shows spikes only
    before onset, a group in trial 1 and a single spike in trial 4.''')
r('has no spikes from -2 to 6 s, hexanol cannot be judged and the claim rests on heptanal.',
'''has no spikes from -2 to 6 s, hexanol cannot be judged and the claim rests on heptanal. Figure
    9B does not fit the text. In the order of the legend its traces 7 and 8 are heptanal, and there
    unit 2 fires more after onset, while trace 9 (hexanol) shows a decrease. The stimulus of each
    trial is taken from the recording's own markers where they exist, and the text is what is
    judged.''')
r('''PCT units show oscillatory spiking after sensory stimulation, as in the second
linalool trial of unit 2 of bee n90127b and in bee n90122b.''','''PCT units show oscillatory spiking after sensory stimulation, as in the second
    linalool trial of unit 2 of bee n90127b, in bee n90122b, and in unit 2 of the right hemisphere
    of bee n90127.''')
r('source: Legends of Figures 9 and 10 quote: Oscillatory','''source: Legends of Figures 7, 9 and 10
  quote: Unit2 phasic-tonic activity is oscillating, but almost constant over trials ... Oscillatory''')
r('The raster of the named trial and those of Figure 10 are','''The raster of the named trial and those of
    Figures 7B and 10 are''')
new='''- id: fig7-phasic-tonic
  statement: In the right hemisphere of bee n90127 the linalool responses of units 1 and 2 have a
    phasic and a tonic component, unit 2 with an additional peak at stimulus offset, while that of
    unit 5 is purely phasic.
  source: Results, paragraph 5; Figure 7A, 7B and 7E and legend
  quote: The unit1 response, with a phasic and a tonic component, decreases from trial 1–5 (Figure
    7A). Unit2 also had a phasic and tonic component but the response strength was more or less
    constant along trials with an additional peak in spike rate for the offset of stimulation
    (Figure 7B). Unit5’s response increased in strength from trial 1-5 and is purely phasic
  criterion: The paper names no test and does not define the components. As an assumption, from the
    histograms over the five trials, the phasic part is the rate from 0.1 to 0.6 s (r2) and the
    tonic part the rate from 0.6 to 4 s, each minus the rate from -2 to 0 s. The conditions are (1)
    both parts are positive for units 1 and 2; (2) the phasic part of unit 5 is positive and its
    tonic part, as a share of its phasic part, is smaller than in units 1 and 2 (the legend says
    "almost pure phasic"); (3) unit 2 fires more from 4 to 5 s, where Figure 7B shows the peak, than
    from 3 to 4 s. Reproduced when all three hold; partially reproduced when one or two do.
  depends_on:
  - fig7-units-respond-differently
- id: fig7d-unit4-when-others-quiet
  statement: Unit 4 in the right hemisphere of bee n90127 is active only in periods where the other
    units show decreased spiking.
  source: Results, paragraph 5; Figure 7D
  quote: Unit4 activity decreases after the onset of odor presentations and is restricted to periods
    where the other units show decreased spiking activity
  criterion: The paper names no test and does not define "decreased". As an assumption, in the 1 s
    bins of the Methods over the whole recording, the summed rate of units 1, 2, 3 and 5 is
    compared between the bins where unit 4 fires and those where it does not. Reproduced when its
    mean is lower where unit 4 fires and no bin with unit 4 spikes has a summed rate above the mean
    of the other bins ("restricted"); partially reproduced when only the mean is lower. The rho of
    unit 4 with each other unit is shown beside it; Table 1 has it negative with units 1, 2 and 5
    and without tendency with unit 3.
  depends_on:
  - fig5-multiple-units
'''
a='- id: fig9-antagonistic-linalool\n'; assert t.count(a)==1
t=t.replace(a,new+a)
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Opening comment and all response claims. Reading r2 was 0 to 0.5 s, but the Introduction gives the 500 ms phasic period after a latency of 75 to 128 ms. It is now 0.1 to 0.6 s in every criterion that uses it.
  - Opening comment. It said all stimuli last 4 s. The Methods say so for odours and light only, and sugar was one short touch. For sugar and touch r1 is now called a span after the contact.
  - Opening comment. Added the number of 1 s bins that Table 1 implies for the two recordings with no printed duration (about 450 for n90122ri, 212 for n90120ri).
  - Opening comment, reading s1. Recomputed from the printed values and confirmed (29 values within about 0.01, lowest possible rho -0.75, one sample size per recording). Added that the fitted counts rank the units as Figure 5 does.
  - table1-long-timescale-rho. Added that rho and p of N90127le imply about 110 bins, not the 184 s of Figure 5C.
  - fig11-single-neuron-one-unit. The statement says the spikes are uniform but the criterion was silent on it. It now says this is shown and not judged, as the paper gives no measure.
  - fig6-no-odour-response. The criterion had no outcome when a unit falls outside the range under one reading only. That is now partially reproduced.
  - fig7-units-respond-differently. The criterion said Figure 7D has spikes in one trial. It shows a group in trial 1 and a single spike in trial 4.
  - fig9-other-odours. Added that Figure 9B, in the order of the legend, shows unit 2 rising in the heptanal trials, against the text.
  - fig9-10-oscillatory-activity. Added unit 2 of n90127ri, which the legend of Figure 7 calls oscillating.
  - Added fig7-phasic-tonic, a finding of Results paragraph 5 (phasic and tonic components, offset peak) that no claim tested.
  - Added fig7d-unit4-when-others-quiet, a finding of Results paragraph 5 with no claim.
  - Checked without change. All 64 rho and p values and the 64 expected values and tolerances agree with Table 1, and so do the class counts and the 0.15 limit.
  - Open. The paper does not say how unbinned spike lists of different length were paired. s1 is an inference from Table 1, and an outcome under it rests on an assumption.
  - Open. The paper gives no test, window or threshold for any response to a stimulus, so the rules in the claims on Figures 6, 7, 9 and 10 are this file's assumptions.
  - Open. The paper contradicts itself on which unit of n90122b rises, on octanone in n90127b, on the response of unit 4 of n90127ri, and on five or seven dye-coupled recordings. The criteria name each.
  - Open. The legend of Figure 10 announces 18 traces and names 17 stimuli, so the stimulus of one trace is unknown.
'''
open(f,'w').write(t)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/camp-2013.yaml paper/*.txt; git diff | grep '^[+-]' | head -210; grep -n "—\|rather" claims/camp-2013.yaml; grep -nE "0 to 0\.5|0\.1 to|to 0\.6|0\.6 s" claims/camp-2013.yaml; awk 'length>101 && !/^  - /' claims/camp-2013.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import re,textwrap,yaml
f='claims/camp-2013.yaml';t=open(f).read();D=yaml.safe_load(t)
i=t.index('\nchecks:');body,tail=t[:i],t[i:]
def w(m):
    s=m[0]
    if max(map(len,s.split('\n')))<=101: return s
    return '\n'.join(textwrap.wrap(' '.join(s.split()),100,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))
body=re.sub(r'^  (?:quote|criterion|statement): .*(?:\n    .*)*',w,body,flags=re.M)
a='#   5G do (for N80108ri u4, u1, u3, u2, u5). This is an inference of the reader, not a statement of the paper. s1 is\n#   the reading the paper best supports; s2'
assert a in body
body=body.replace(a,'#   5G do (for N80108ri u4, u1, u3, u2, u5). This is an inference of the reader, not a statement of\n#   the paper. s1 is the reading the paper best supports; s2')
assert yaml.safe_load(body+tail)==D
open(f,'w').write(body+tail)
E
$TMPDIR/v/bin/python $TMPDIR/w.py; python tools/claims_check.py claims/camp-2013.yaml paper/*.txt; git diff --stat; ls -ld scripts; sed -n 10,64p claims/camp-2013.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file is ready for an attempt, with `ready: true` in its new `checks` entry.

**Checker:** `claims/camp-2013.yaml: 27 claims, 25 quotes, 64 statistical values, 0 problems`

A separate script compared every rho, p-value, expected value and tolerance with Table 1, and all of them match. I also viewed Figures 5, 6, 7, 9, 10 and 11.

**Changes, by claim**
- **Stimulus-response claims (Figures 6, 7, 9, 10):** the short response window was 0 to 0.5 s. It is now 0.1 to 0.6 s, because the Introduction places the 500 ms phasic period after a latency of 75 to 128 ms.
- **Opening comment:**
  - The 4 s duration now applies only to odours and light, since sugar was one short touch.
  - I recomputed the inference that short-timescale rho comes from zero-padded spike lists (reading s1). It holds, and the fitted spike counts also rank the units as Figure 5 does.
  - I added the bin counts implied for the two recordings with no printed duration.
- **`table1-long-timescale-rho`:** the printed rho and p for N90127le imply about 110 bins, not the 184 s of Figure 5C. This is now noted.
- **`fig6-no-odour-response`:** the criterion gave no outcome when only one window failed. That case is now partially reproduced.
- **`fig7-units-respond-differently`:** unit 4 spikes in two trials of Figure 7D, not one.
- **`fig9-other-odours`:** Figure 9B shows unit 2 rising in the heptanal trials, against the text. This is now noted.
- **`fig9-10-oscillatory-activity`:** added unit 2 of n90127ri, from the Figure 7 legend.
- **`fig11-single-neuron-one-unit`:** spike uniformity is shown but not judged, because the paper gives no measure.
- **New claims:** `fig7-phasic-tonic` and `fig7d-unit4-when-others-quiet`, both findings in Results paragraph 5 that had no test.

**Still open**
- The paper does not say how unbinned spike lists of different lengths were paired. Reading s1 is an inference from Table 1, so any outcome under it rests on an assumption.
- The paper gives no test, window or threshold for stimulus responses. The decision rules in those claims, including the two new ones, are marked as assumptions.
- The paper contradicts itself on these points, and the criteria name each one:
  - which unit of n90122b rises
  - the octanone responses in n90127b
  - the response of unit 4 in n90127ri
  - whether there are five or seven dye-coupled recordings
- The Figure 10 legend announces 18 traces but names 17 stimuli.
- It is not known why N90127le has too few implied bins.

Nothing was committed, and I did not look at the dataset's data.

## End of run

23 turns, 3 minutes, $1.21 at API prices, result: success.
