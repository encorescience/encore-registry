# li-2015 · claims-check · run 52328220890

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims; for f in paper/*.txt; do echo $f; wc $f; python tools/claims_check.py claims/li-2015.yaml $f; done; grep -n -i "reader" docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/li-2015.yaml",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Li, Chen, Guo, Gerfen & Svoboda (2015), "A motor cortex circuit for motor planning and
2	# movement", Nature 519, 51-56, doi:10.1038/nature14178, across its three datasets, DANDI 000010,
3	# CRCNS alm-1 and CRCNS alm-2.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record, as text extracted from the PDF under paper/ (main text, Methods,
8	# legends of Figures 1 to 5 and of Extended Data Figures 1 to 7). The paper has no other supplement.
9	# The figures were read from the PDF, except Extended Data Fig. 4 (images of ChR2 expression). Values said to be "measured" are bar heights and curves of the PDF's
10	# drawings, scaled by their axes. The extraction prints "=" as "5", "<" as ",", ">" as ".", "+/-" as
11	# "6" and a minus sign as "2"; quotes keep these glyphs. The r and P values of
12	# ed2c-error-trials-predict-choice are printed only inside Extended Data Fig. 2c and were read from the
13	# PDF, so tools/claims_check.py reports P = 0.004 as not found in the text.
14	#
15	# Code. The paper links none. The descriptions of alm-1 and alm-2 mention MATLAB scripts that
16	# reproduce the figures. They are files of the datasets, so they were not opened and no method below
17	# comes from them; an author may use them to settle a detail named as open.
18	#
19	# Earlier claims files. The three files under claims/li-2015/ were read, and ids are reused where a
20	# finding is the same. Where one of them joined findings that are separate here, the ids are
[... 1081 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,260p docs/protocol.md; which pdftotext pdftoppm; python -c "import fitz; print(fitz.__doc__)"; grep -ln "^checks:" claims/*.yaml | head -3; grep -n -A25 "^checks:" $(grep -ln "^checks:" claims/*.yaml | head -1)
```

```
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
head -120 paper/alm-1.data-description.txt; echo =======; head -100 paper/alm-2.data-description.txt; grep -n -i "photostim\|photoinhib\|behavio" paper/alm-*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import importlib
for m in 'pymupdf pypdf PyPDF2 pdfplumber pypdfium2 pdfminer matplotlib PIL numpy scipy yaml'.split():
    try: importlib.import_module(m); print('ok',m)
    except Exception as e: print('no',m)"; which mutool gs qpdf convert inkscape; sed -n 158,300p paper/alm-1.data-description.txt; sed -n 100,205p paper/alm-2.data-description.txt; ls claims/li-2015 papers/datasets/li-2015.yaml; cat papers/datasets/li-2015.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.pdf",
 "pages": "1-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature14178.pdf",
 "pages": "10-16"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -rn -i "pymupdf\|poppler" --include=* .github tools requirements*.txt docs 2>/dev/null | head; python -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q pymupdf 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import pymupdf; print(pymupdf.__doc__)"
```

```
docs/pilot-notes/ray-2022-01.md:22:written from the PyMuPDF text of the version of record, without the Extended
docs/pilot-notes/tian-2025-01.md:64:rendered (no poppler) and was read as text with pypdf. The author's run took
docs/pilot-notes/tian-2025-01.md:117:and the supplement PDF could not be rendered without poppler.
docs/pilot-notes/gu-2011-01.md:23:claims were written from the PyMuPDF text of the version of record and the
docs/pilot-notes/rodgers-2014-01.md:18:PyMuPDF text of the version of record and its Supplemental Information, without
docs/pilot-notes/schuck-2016-01.md:18:the PyMuPDF text of the version of record with its Supplemental Information;
docs/pilot-notes/peyrache-2009-01.md:20:were written from the PyMuPDF text of the version of record and its
docs/pilot-notes/moaddab-2021-01.md:19:written from the PyMuPDF text of the version of record and its supplemental
docs/pilot-notes/semenov-2026-07.md:79:verifier could render the PDF (no poppler). The notebook ran in 747 s at first,
docs/pilot-notes/nair-2018-01.md:18:from the PyMuPDF text of the version of record and its supplement, without

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python -m pip install --upgrade pip
PyMuPDF 2.3: Python bindings for the MuPDF 1.28.7 library.
Python 3.13 running on linux (64-bit).
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > r.py <<'E'
import pymupdf,sys
d=pymupdf.open('paper/10.1038-nature14178.pdf')
print(len(d))
for i in range(len(d)):
    if i in (0,1,2,3,4,9,10,11,13,14,15):
        d[i].get_pixmap(dpi=130).save(f'p{i+1}.png')
def clip(i,r,n,dpi=300):
    p=d[i];R=p.rect;c=pymupdf.Rect(R.width*r[0],R.height*r[1],R.width*r[2],R.height*r[3])
    p.get_pixmap(dpi=dpi,clip=c).save(n)
clip(10,(0,.5,1,1),'ed2c.png',200)
for i in (10,):
    print(d[i].get_text()[-1500:])
E
v/bin/python r.py; pwd; ls *.png
```

Result: not kept, because it reads the paper's text.

**Agent**

The text check passes, apart from one p-value that is printed only inside a figure. I've rendered the PDF and am now checking the values that were read from figures.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ed2c.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p16.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/pip install -q scipy numpy 2>&1 | grep -v notice; cat > m.py <<'E'
import pymupdf,numpy as np
from scipy import stats as s
d=pymupdf.open('paper/10.1038-nature14178.pdf')
p=d[0]
for t in ('78.4%',):
    for r in p.search_for(t): p.get_pixmap(dpi=300,clip=pymupdf.Rect(300,r.y0-14,560,r.y1+4)).save('z1.png'); print(r)
for i in (2,8,6):
    for b in d[i].get_text('rawdict')['blocks']:
        for l in b.get('lines',[]):
            for sp in l['spans']:
                t=''.join(c['c'] for c in sp['chars'])
                if t.strip() in(',','<','~','∼'): pass
print('binom',s.binom.cdf(11,23,10/23),s.binom.cdf(18,38,24/38),s.binomtest(122,182).pvalue,s.binomtest(83,174).pvalue,s.binomtest(427,912).pvalue)
T=[[122,60],[83,91]]
print('chi',s.chi2_contingency(T,correction=False)[1],s.chi2_contingency(T)[1])
def pr(r,n): return 2*s.t.sf(abs(r)*np.sqrt((n-2)/(1-r*r)),n-2)
for n in (450,500,570,912): print(n,[pr(r,n) for r in(.12,.47,.43)])
n=570
for r in(.12,.47,.43): print(r,np.tanh(np.arctanh(r)+np.array([-1.96,1.96])/np.sqrt(n-3)))
def dump(i,rect):
    for g in d[i].get_drawings():
        r=g['rect']
        if rect.contains(r) and (len(g['items'])>40 or (g['type'] in('f','fs') and r.width>3 and r.height>8)):
            print(i+1,g['type'],len(g['items']),[round(x,1) for x in r],g.get('color'),g.get('fill'),g['width'])
W=d[1].rect; print(W)
dump(1,pymupdf.Rect(100,500,480,690))
dump(2,pymupdf.Rect(100,460,480,660))
E
v/bin/python m.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > c.py <<'E'
import pymupdf,numpy as np
d=pymupdf.open('paper/10.1038-nature14178.pdf')
def lab(i,ts,rect):
    for w in d[i].get_text('words'):
        if pymupdf.Rect(w[:4]).intersects(rect): print(i+1,w[4],[round(x,1) for x in w[:4]])
lab(1,0,pymupdf.Rect(285,610,470,680)); lab(2,0,pymupdf.Rect(130,545,475,650))
def lines(i,rect):
    for g in d[i].get_drawings():
        r=g['rect']
        if g['type']=='s' and rect.intersects(r) and len(g['items'])<12 and (r.width<6 or r.height<1): print(i+1,[round(x,1) for x in r],len(g['items']))
lines(1,pymupdf.Rect(295,615,440,670)); lines(2,pymupdf.Rect(145,550,300,640)); lines(2,pymupdf.Rect(318,550,460,640))
def curve(i,rects):
    P=[]
    for g in d[i].get_drawings():
        r=g['rect']
        if g['type']=='s' and any(abs(r.x0-a)<.2 and abs(r.x1-b)<.2 and len(g['items'])>1000 and abs(r.y0-c)<.2 for a,b,c in rects):
            for it in g['items']:
                for q in it[1:]:
                    if hasattr(q,'x'): P.append((q.x,q.y))
    P=np.array(sorted(P)); return P
np.save('corr.npy',curve(1,[(309.7,389.5,629.8),(389.5,419.7,656.3)]))
np.save('pt.npy',curve(2,[(159.8,241.8,567.5),(241.8,269.5,593.4)]))
np.save('it.npy',curve(2,[(332.2,441.9,593.0)]))
np.save('sel.npy',curve(1,[(309.7,355.2,640.7),(355.2,419.7,625.4)]))
E
v/bin/python c.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z1.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > e.py <<'E'
import numpy as np
def m(f,x0,sx,y0,sy,wins):
    P=np.load(f);t=(P[:,0]-x0)/sx;v=(y0-P[:,1])/sy
    for a,b in wins:
        g=np.linspace(a,b,400);u,i=np.unique(t,return_index=True);print(f,a,b,round(np.interp(g,u,v[i]).mean(),3))
    print('range',t.min(),t.max(),'peak',t[v.argmax()],v.max())
W=[(-.57,0),(-.57,1.3),(-.57,1.8)]
m('pt.npy',228.8,23,604.1,.742,W); m('it.npy',400.7,23,604.0,.516,W)
S=[(-2.6,-1.3),(-1.3,-.65),(-.65,0),(-.1,.1)]
m('corr.npy',378.8,23.1,653.6,24.2,S); m('sel.npy',378.8,23.1,653.6,8.6,S+[(-3,-2.6)])
E
v/bin/python e.py; cd  grep -nP "—|–|rather" claims/li-2015.yaml; sed -n 1,80p tools/claims_check.py; grep -n -A25 '"checks"' schemas/claims.schema.json
```

```
pt.npy -0.57 0 31.387
pt.npy -0.57 1.3 19.776
pt.npy -0.57 1.8 12.477
range -3.001171476944634 1.7713936183763581 peak 0.1758722719938854 49.28189095139828
it.npy -0.57 0 -14.491
it.npy -0.57 1.3 -17.477
it.npy -0.57 1.8 -16.766
range -2.9794757345448364 1.7931762695312505 peak -2.7999103048573364 21.288967871850776
corr.npy -2.6 -1.3 -0.105
corr.npy -1.3 -0.65 0.063
corr.npy -0.65 0 0.404
corr.npy -0.1 0.1 0.79
range -2.992683707893669 1.7696107806581434 peak -0.01692655489042257 0.9819381335550112
sel.npy -2.6 -1.3 0.718
sel.npy -1.3 -0.65 1.56
sel.npy -0.65 0 2.166
sel.npy -0.1 0.1 2.584
sel.npy -3 -2.6 0.095
range -2.992712772253788 1.769580395190746 peak 0.19014379988501032 3.280677972837939
"""Check a claims file against the full text of its paper.
[... 105 more lines not kept]
```

**Agent**

The measured bar heights, curve averages and recomputed P values in the file all hold. Now applying the corrections.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='claims/li-2015.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''The extraction prints "=" as "5", "<" as ",", ">" as ".", "+/-" as
# "6" and a minus sign as "2"; quotes keep these glyphs.''','''The extraction prints "=" as "5", both "<" and "~" as ",", ">" as ".",
# "+/-" as "6" and a minus sign as "2"; quotes keep these glyphs.''')
r('''(doi:10.6080/K0RF5RZT) and does not say which experiments it holds, and gives no other archive. Those
''','''(doi:10.6080/K0RF5RZT) and does not say which experiments it holds, and gives no other archive. The
# descriptions of alm-1 and alm-2 give other DOIs (10.6080/K0MS3QNT and 10.6080/K04M92GX). Those
''')
r('''# (Extended Data Fig. 5f) and the axonal projections (Extended Data Figs 3a to c, 4).
''','''# (Extended Data Fig. 5f), the axonal projections (Extended Data Figs 3a to c, 4), and what is shown by
# example cells only, mixed selectivity (Fig. 2b, bottom row) and imaged neurons active at different
# times in the task (Fig. 4e).
''')
r('''and fewer than 13% of responses came before the go cue.''','''and about 13% of responses came before the go cue.''')
r('''    tolerance: 7.84
    unit: '%'
''','''    tolerance: 7.84
    unit: '%'
  - quantity: responses before the go cue
    value: 13
    tolerance: 1.3
    unit: '%'
''')
r('''    (y) left out as not being reports. Reproduced when, under one combination, the per cent correct
    is within tolerance and the lick early fraction is below 14.3% (the bound of 13% widened by 10%).
    If a dataset does not mark lick early trials, the second part is reported as untested there.
''','''    (y) left out as not being reports. The PDF prints the early responses as "~13%" (the text file has
    ",13%"). Their denominator is not given; it is read as all trials that enter, lick early ones included.
    Reproduced when both values are within tolerance under one combination; partially reproduced when
    one is. If a dataset does not mark lick early trials, the second part is reported as untested there.
''')
r('''    Reproduced when, under one reading, r is negative with P < 0.05 in all three epochs and within tolerance,
''','''    Extended Data Fig. 2c draws values beyond 15 spikes per s at the edge of its axes, and the paper
    does not say whether r was computed before or after that; r is computed on the values as they are,
    and with values limited to 15 as a variant.
    Reproduced when, under one reading, r is negative with P < 0.05 in all three epochs and within tolerance,
''')
r('''    of fig3f-pt-contra-selectivity. Reproduced when the test is not significant under any reading, not
    reproduced when it is under all. Where they differ, (i) decides, as it is the "overall spike count".
    The mean difference is given either way.
''','''    of fig3f-pt-contra-selectivity. Reproduced when the test is not significant under every reading,
    not reproduced when it is significant under every reading. Where they differ, window (i) decides,
    as it is the "overall spike count"; if (a) and (b) differ within (i), the reader's rule for open
    details applies. The mean difference is given either way.
''')
r('''    preceded by a spontaneous spike (collisions) are left out. Jitters''','''    preceded by a spontaneous spike within the neuron's antidromic latency (collisions) are left out,
    a choice made here, as the paper does not say how they were treated; keeping them is a variant. Jitters''')
r('''    Data Fig. 7d), by a paired t-test across neurons, a choice made here. Reproduced when (1) holds
''','''    Data Fig. 7d), by a paired t-test across neurons, a choice made here. The delay epoch covers only
    the first 1.3 s after the light, so the same measures in the response epoch are reported beside
    it, for "seconds". Reproduced when (1) holds
''')
if not s.endswith('\n'): s+='\n'
s+='''checks:
- date: 2026-12-28
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - behaviour-performance. The statement said fewer than 13% of responses came before the go cue. The PDF prints "~13%"; the text extraction turns both "~" and "<" into a comma. The statement now says about 13%, 13% is an expected value with the default 10% tolerance, and the criterion tests it on both sides and not as an upper bound. The denominator, which the paper does not give, is named.
  - Header. Added "~" to the glyphs the extraction garbles. The other "<" readings (0.25 mW, 4% doubly labelled, the P values) were checked against the PDF and are right.
  - Header. Added that the DOI in the paper's data statement is not the DOI either CRCNS description gives for its data set.
  - Header. Named two more observations as not claimed, mixed selectivity (Fig. 2b) and imaged neurons active at different times (Fig. 4e), as the paper shows them by example cells only.
  - ed2c-error-trials-predict-choice. Extended Data Fig. 2c draws values beyond 15 spikes per s at its edge and the paper does not say whether r includes that limit. Named, with limited values as a variant.
  - ed1-no-population-contra-bias. "Not significant under any reading" could be read two ways, and nothing decided when readings (a) and (b) differ within window (i). Both are now stated.
  - antidromic-latencies. Leaving out pulses preceded by a spontaneous spike was stated as if it were the paper's method. The paper does not say this; it is now marked as a choice made here, with its window, and keeping them is a variant.
  - ed7-pt-activation-persistent. The paper says the changes lasted for seconds, but the test covered only the 1.3 s delay epoch. The response epoch is now reported beside it.
  - Checked without change. The printed r and P values of Extended Data Fig. 2c (P = 0.004 is there, so the checker's one report is not an error), the stars of Figs 1d and 5b, the bar heights of Figs 2d, 2e, 3e, 3i and the insets of 3f and 3j, the curve averages of Figs 2c, 3f and 3j, and the bootstrap, binomial and chi-squared P values quoted in criteria were read or computed again from the PDF and agree.
  - Open. The text and Fig. 2d disagree on which group has 389 and which 304 neurons (fig2d-preparatory-perimovement); both readings stand.
  - Open. The number of neurons behind the correlations of Extended Data Fig. 2c is not 912 by the printed P = 0.004, and the paper gives no rule for leaving neurons out.
  - Open. The paper calls 0.12 to 0.8 mW subthreshold in the Fig. 5 legend and under 0.25 mW in the Results (fig5b claims); both readings stand.
  - Open. The length of the response epoch, the window and denominator of the spike rate modulation, the rule for the 570 ms onset and the rule for reaction time are nowhere in the paper; the criteria name readings.
  - Open. Several criteria use decision rules of this file where the paper gives no test (fig2c-selectivity-time-course, fig2c-population-dynamics, contra-ipsi-selectivity-forms, ed1-fast-spiking-properties, ed6d-it-activation-inconsistent, ed7-pt-activation-persistent).
  - Open. No dataset description names the photoinhibition, photoactivation or anatomy data. Those claims name 000010 and crcns-alm-1 for the author to check.
'''
open(p,'w').write(s)
E
python $TMPDIR/ed.py; python tools/claims_check.py claims/li-2015.yaml paper/10.1038-nature14178.txt; grep -nP "—|–|\brather\b" claims/li-2015.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/li-2015.yaml'));print(len(d['claims']),all(isinstance(c,str) for c in d['checks'][0]['changes']),d['checks'][0]['ready'])"; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/li-2015.yaml` is ready for an attempt: I set `ready: true` in the new `checks` entry.

**Checker result:** `38 claims, 38 quotes, 21 statistical values, 1 problems`. The one problem is P = 0.004 in `ed2c-error-trials-predict-choice`. It is printed only inside Extended Data Fig. 2c, and I confirmed it in the PDF.

**Changes, by claim**
- **`behaviour-performance`:** this was a misreading. The PDF says "~13%" of responses came before the go cue, not "<13%", because the text extraction prints both symbols as a comma. I corrected the statement and added 13 ± 1.3% as an expected value. The criterion now tests it on both sides and names the denominator as open.
- **`ed2c-error-trials-predict-choice`:** the figure draws values beyond ±15 spikes per s at its edge, and the paper doesn't say whether r was computed with that limit. Limited values are now a variant.
- **`ed1-no-population-contra-bias`:** the decision rule was ambiguous and had a gap when the readings disagree. Both are fixed.
- **`antidromic-latencies`:** leaving out collision pulses read as the paper's method. It is now marked as this file's choice, with keeping them as a variant.
- **`ed7-pt-activation-persistent`:** the paper says the changes last "for seconds", but only the 1.3 s delay was covered. The response epoch is now reported as well.
- **Header:**
  - It now lists the "~" extraction problem.
  - It notes that the paper's data DOI matches neither CRCNS description.
  - It names two minor observations as not claimed.

No main finding lacks a claim, and none comes from outside the paper. The figure readings and recomputed P values I checked agree with the file.

**Still open** (recorded in the file)
- The text and Fig. 2d swap the 389 and 304 neuron groups.
- The number of neurons behind the Extended Data Fig. 2c correlations is not given, and P = 0.004 does not fit 912.
- "Subthreshold" power is under 0.25 mW in the Results but 0.12 to 0.8 mW in the Fig. 5 legend.
- The paper does not define the response epoch length, the spike rate modulation window and denominator, the 570 ms onset rule or the reaction time rule.
- Several criteria use this file's own decision rules, because the paper reports no test.
- No dataset description mentions the photoinhibition, photoactivation or anatomy data, so the author must check whether they are there.

I installed PyMuPDF, NumPy and SciPy in a temporary environment to read the figures. In the repository I edited only the claims file, and nothing was committed.

## End of run

27 turns, 3 minutes, $1.83 at API prices, result: success.
