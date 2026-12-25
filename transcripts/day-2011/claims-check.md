# day-2011 · claims-check · run 51172499372

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*; python tools/claims_check.py claims/day-2011.yaml paper/*.txt; cat claims/day-2011.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f5102dca-36b7-44a0-8ecd-62196dbbaf5e/tool-results/b67nhdl3q.txt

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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; python tools/claims_check.py claims/day-2011.yaml paper/*.txt; grep -n '^#' docs/protocol.md; wc claims/day-2011.yaml
```

**Agent calls Read**

```json
{
 "file_path": "claims/day-2011.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
4	# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
5	# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
6	# criterion comes from it.
7	#
8	# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
9	# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
10	# read from rendered PDF pages 3 to 9, and quotes are cut around them. The paper refers to no
11	# supplement.
12	#
13	# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
14	# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
15	#
16	# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
17	# hemisphere recorded with a 4-tetrode NeuroNexus array (a4x1, shanks 150 um apart, rostrocaudal),
18	# 15 channels (one site of one tetrode was given up to record sound), 22.05 kHz, 300 to 10,000 Hz,
19	# in 10- to 15-min sessions. Bipolar electrodes in Area X and RA, one stimulated at a time, single
20	# 200-us monophasic pulses at 0.5 Hz, 20 to 400 uA, at the beginning and end of each session, with
[... 622 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1} /^#+ .*Author/{p=0} p' docs/protocol.md
```

```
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
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00468.2011.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool; python -c "import fitz" ; grep -n -A12 '^checks' claims/a*.yaml | head -60; ls papers/datasets | grep -i day; sed -n 1,80p tools/claims_check.py
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
claims/adams-2017.yaml:423:checks:
claims/adams-2017.yaml-424-- date: 2026-12-03
claims/adams-2017.yaml-425-  kind: agent
claims/adams-2017.yaml-426-  model: claude-opus-5-5
claims/adams-2017.yaml-427-  ready: true
claims/adams-2017.yaml-428-  changes:
claims/adams-2017.yaml-429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
claims/adams-2017.yaml-430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
claims/adams-2017.yaml-431-  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
claims/adams-2017.yaml-432-  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
claims/adams-2017.yaml-433-  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
claims/adams-2017.yaml-434-  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
claims/adams-2017.yaml-435-  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
--
claims/ai
[... 126 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00468.2011.pdf",
 "pages": "2-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/day-2011.yaml; python -c "
import importlib
for m in ['pypdf','pdfplumber','pypdfium2','PIL','matplotlib','pdfminer']:
  try: importlib.import_module(m); print(m)
  except Exception as e: print('no',m)"; which gs pdftotext convert qpdf; head -60 schemas/claims.schema.json; grep -n -i -A25 '"checks"' schemas/claims.schema.json
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1152/jn.00468.2011
title: Identification of single neurons in a forebrain network
datasets:
- archive: crcns
  id: am-1
  relation: primary
no pypdf
no pdfplumber
no pypdfium2
no PIL
no matplotlib
no pdfminer
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
[... 80 more lines not kept]
```

**Agent**

The checks on garbled symbols and figures need the PDF, and no renderer is installed. I'll try to put one in the temp directory.

**Agent calls Bash**

```bash
python -m venv $TMPDIR/v 2>&1 | tail -2; timeout 120 $TMPDIR/v/bin/pip install -q pymupdf 2>&1 | tail -4; $TMPDIR/v/bin/python -c "import pymupdf;print(pymupdf.__doc__)"; which chromium google-chrome firefox node
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python -m pip install --upgrade pip
PyMuPDF 2.3: Python bindings for the MuPDF 1.28.7 library.
Python 3.13 running on linux (64-bit).

/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > r.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for i in range(2,9): d[i].get_pixmap(dpi=130).save(f"p{i+1}.png")
p=d[8]
out=[]
for g in p.get_drawings():
    r=g['rect']
    out.append((round(r.x0,2),round(r.y0,2),round(r.x1,2),round(r.y1,2),g.get('fill'),g.get('color'),g.get('width'),len(g['items'])))
print(len(out)); 
for w in p.get_text('words'):
    if w[1]<350: print([round(x,1) for x in w[:4]],w[4])
open('draw.txt','w').write('\n'.join(map(str,out)))
E
v/bin/python -I r.py paper/10.1152-jn.00468.2011.pdf > o.txt; head -90 o.txt; wc -l draw.txt; ls; pwd
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "/tmp/claude-1001/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat /tmp/claude-1001/draw.txt | tail -80; awk -F'[][, ]+' '$3>450' /tmp/claude-1001/o.txt | head -150 | grep -E '\] [0-9.CDRS]'
```

```
(147.48, 653.78, 177.1, 703.38, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.5049999952316284, 6)
(176.79, 691.45, 176.79, 691.45, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 2.0190000534057617, 1)
(312.06, 655.31, 312.06, 708.51, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.8169999718666077, 1)
(339.69, 707.71, 367.41, 708.51, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.4909999966621399, 2)
(312.06, 661.11, 313.17, 708.51, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.8169999718666077, 3)
(328.64, 705.51, 350.84, 708.51, (1.0, 1.0, 1.0), None, None, 1)
(328.64, 705.51, 350.84, 708.51, (0.6552987098693848, 0.6636301279067993, 0.6734569072723389), (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.800000011920929, 1)
(356.37, 695.78, 378.46, 708.51, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.9819999933242798, 1)
(356.37, 695.78, 378.46, 708.51, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.4909999966621399, 1)
(313.22, 708.38, 386.08, 708.51, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.8169999718666077, 1)
(339.69, 655.31, 367.71, 705.51, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 0.4909999966621399, 6)
(367.41, 695.78, 367.41, 695.78, None, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), 1.9639999866485596, 1)
(158.24, 652.19, 161.87, 655.12, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), None, None, 15)
(352.25, 654.12, 355.48, 657.05, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), None, None, 15)
(80.09, 698.51, 86.01, 703.57, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), None, None, 22)
(81.67, 694.04, 86.0, 697.93, (0.13669031858444214, 0.12195010483264923, 0.1252918243408203), None, 
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > r2.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
d[1].get_pixmap(dpi=130).save("p2.png")
def near(p,box):
    for g in d[p].get_drawings():
        r=g['rect']
        if r.x0>=box[0] and r.x1<=box[2] and r.y0>=box[1] and r.y1<=box[3]:
            for it in g['items']:
                if it[0]=='l': print(p+1,'l',[round(v,2) for v in (*it[1],*it[2])])
                elif it[0]=='re': print(p+1,'re',[round(v,2) for v in it[1]])
print('fig9 bars'); near(8,(110,650,200,712)); near(8,(305,650,390,712))
print('fig4B'); near(3,(370,610,560,690))
print('fig3 B'); near(3,(230,205,560,255))
print('fig5 shade/scale'); near(4,(170,60,205,580)); near(4,(225,540,270,560))
E
v/bin/python -I r2.py paper/10.1152-jn.00468.2011.pdf
cd - >/dev/null; grep -n -i -E 'deriv|princip|energy|feature|L-ratio|isolation|burst|shuffl' paper/am-1.data-description.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; v/bin/python -I -c "
import pymupdf
p=pymupdf.open('paper/10.1152-jn.00468.2011.pdf')[1]
r=p.search_for('predetermined threshold')[0]; print(r)
p.get_pixmap(dpi=200,clip=pymupdf.Rect(300,r.y0-40,612,r.y1+40)).save('c.png')
q=pymupdf.open('paper/10.1152-jn.00468.2011.pdf')[7]
q.get_pixmap(dpi=250,clip=pymupdf.Rect(110,440,330,600)).save('f8.png')"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f8.png"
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

**Agent calls Bash**

```bash
grep -n -A40 'Clusters\|quality\|session' paper/am-1.data-description.txt | sed -n 1,60p; grep -n "rather\|—" claims/day-2011.yaml; sed -n 230,260p schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
import re
f='claims/day-2011.yaml'; s=open(f).read()
def r(a,b):
    global s
    pat=r'\s+(?:# +)?'.join(map(re.escape,a.split()))
    m=re.findall(pat,s); assert len(m)==1,(len(m),a)
    s=re.sub(pat,lambda _:b,s)
r("Threshold mean +/- 4 SD, per channel and session; 22-point","Threshold mean + 4 SD (printed with a plus sign,\n#   PDF page 2), per channel and session; 22-point")
r("read from rendered PDF pages 3 to 9,","read from rendered PDF pages 2 to 9,")
r("threshold crossings (mean +/- 4 SD, Methods, Spike sorting) with the unit's waveform that are not assigned to it.",
"""threshold crossings (mean + 4 SD, Methods, Spike sorting) with the unit's waveform that are
    not assigned to it. The paper does not say whether the threshold is applied to the trace as
    drawn or inverted, and the spikes drawn have a larger negative peak, so crossings of either
    sign are examined.""")
r("the only guides are the examples, four spikes about 4 to 5 ms apart in Fig. 4, and the HVCRA spikes of Fig. 3A. The readings run are a burst of at least two spikes with every interval at most (a) 5 ms, as in Fig. 4, or (b) 10 ms, a common choice that is not the paper's.",
"""the only guides are
    the examples, four spikes 3.9 to 4.9 ms apart in Fig. 4, which the legend calls a burst, and
    the last four HVCRA spikes of Fig. 3A, 7 to 9 ms apart, which it does not. The readings run
    are a burst of at least two spikes with every interval at most (a) 5 ms, which holds the burst
    of Fig. 4, or (b) 10 ms, which also holds the spikes of Fig. 3A. Both limits are choices of
    this file guided by those figures. Under (a) no rate can be below 200 Hz, which sits poorly
    with a spread of 121 Hz around 248 Hz.""")
r("The width of the latency window is not given; the readings are the mean latency (a) +/- 3 SD of the unit's latencies and (b) +/- the shaded band of Fig. 5, about 1.6 ms.",
"""The width of the latency window is not
    given; the windows are the mean latency (a) +/- 1.6 ms, half the width of the shaded band of
    Fig. 5, and (b) +/- 3 SD of the unit's latencies, a standard choice of this file that is not
    in the paper.""")
r("Reproduced when, under both windows, antidromic spikes are present in most non-collision trials (\"reliably\", Fig. 5 legend) and absent in every collision trial;",
"""\"Most\" is this file's reading of \"reliably\" (Fig. 5 legend). Reproduced
    when, under both windows, antidromic spikes are present in most non-collision trials and
    absent in every collision trial; if the windows disagree, (a) is the one the paper supports;""")
r("the Methods cite (Schmitzer-Torbert et al. 2005; Harris et al. 2001),","the Methods cite (Harris et al. 2001; Jackson et al. 2006; Schmitzer-Torbert et al. 2005),")
r("""but do not say which enter the two measures. The readings are (a) all 12, and (b) the energy and first principal component of each channel, without the derivative. Whether the principal component is taken on energy-normalised waveforms, as MClust offers, is also not said; both are run. Reproduced when both values match under one reading. Partially reproduced when they do not but the cluster passes the paper's cut-offs (L-ratio < 0.1, isolation distance > 16) under every reading.""",
"""and
    the Fig. 6 legend speaks of "the 12 parameters used to sort spikes", so both measures are
    computed on all 12 (nine on the tetrode with three recorded channels). The paper does not say
    outright that all of them enter the measures, nor how the waveforms are scaled before the
    principal component is taken. The readings are the component of the waveforms (a) as recorded
    and (b) normalised by their energy. A smaller feature set may be shown as a variant, which
    does not decide the outcome, as the paper names none. Reproduced when both values match under
    one reading. Partially reproduced when they do not but the cluster passes the paper's cut-offs
    (L-ratio < 0.1, isolation distance > 16) under every reading.""")
r("the trial readings of fig5a-example-latency. The colours of Fig. 7A","the trial readings of\n    fig5a-example-latency. The three units pass the cluster criteria (Results, Simultaneous\n    recording of multiple projection neurons). The colours of Fig. 7A")
r("The paper does not say how the unit is numbered, so the unit is found by its raster.",
"""The paper does not say how the unit is
    numbered. It is a unit not identified as a projection neuron, in the session of the HVCX, and
    its waveform is drawn on four channels (Fig. 8E) where that of the HVCX is drawn on three
    (Fig. 8F). Among the units that fit, it is found by its raster (Fig. 8, A2 to D2). This picks
    the unit partly by the response under test, so the number of candidate units and how many of
    them prefer BOS are reported.""")
r("The threshold of half the trials is read from A5, where the highest peak is about 0.6 on an axis labelled probability of firing.",
"""The paper gives no threshold. Half of the
    trials is this file's choice, guided by A5, where the highest peak is about 0.6 on an axis
    labelled probability of firing, so the outcome rests on an assumption.""")
r("No threshold can be taken from the paper.","No threshold can be taken from the paper, so the\n    window and the number of tetrodes below are read from the two panels and the outcome rests on\n    an assumption.")
r("""Reproduced when, under every reading, P < 0.05 and the median recorded probability exceeds the shuffled one.""",
"""Reproduced when P < 0.05 and the median
    recorded probability exceeds the shuffled one under every reading. When the readings give
    different outcomes, the author adopts the one the paper best supports, as an assumption, or
    blocks the claim as methods_underspecified, with every result shown (protocol, Reader,
    step 3).""")
r("or 0.001 for the shuffled bars, which is about the width of the line they are drawn with.","or 0.001 for the\n    shuffled bars, since their outline is 0.8 points wide, about 0.0017 on the axis, and the\n    height cannot be read more finely than about half of that.")
s=s.rstrip('\n')+'''
checks:
- date: "2026-12-22"
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header and fig4-hvcra-burst-captured. The spike threshold was given as mean +/- 4 SD; the PDF (page 2, Methods, Spike sorting) prints mean + 4 SD. Corrected, and the polarity of the trace, which the paper leaves open, is named. The header now says page 2 was also read as rendered.
  - results-hvcra-burst-rate. The 10 ms limit was called a common choice with no basis in the paper. The spike marks of Fig. 4B (3.9 to 4.9 ms apart) and Fig. 3B (last four 7 to 9 ms apart) were measured in the PDF and both limits are now tied to them and marked as choices of this file. Noted that a 5 ms limit allows no rate below 200 Hz.
  - fig5b-collision. The window of 3 SD is not in the paper and is now marked as a choice of this file; the shaded band of Fig. 5 is put first and decides if the two disagree. "Most" is marked as a reading of "reliably".
  - fig6ab-hvcra-cluster-isolated. Removed the reading without the derivative of energy, which nothing in the paper suggests; the Fig. 6 legend says 12 parameters were used to sort spikes. It may be shown only as a variant. Added the third paper the Methods cite for the measures (Jackson et al. 2006) and the nine features of the three-channel tetrode.
  - fig7-three-hvcx-simultaneous. Added that the three units passed the cluster criteria, as the Results state.
  - fig8-unit-prefers-bos. The unit was to be found by its raster alone, which selects on the response under test. Added what Fig. 8, E and F, shows of the units' channels, and a report of the number of candidates.
  - fig8-hvcx-precise-to-bos and fig9ab-active-in-population-bursts. The thresholds are read from figures and not stated in the paper; the criteria now say that the outcome rests on an assumption.
  - fig9c-hvcx-conditional-probability (and fig9d-hvcra-conditional-probability, which uses its rule). The criterion did not say what happens when readings disagree; the protocol's rule was added.
  - fig9cd-probability-values. The reason for the 0.001 tolerance was wrong, as the outline of the bars is about 0.0017 wide on the axis, not 0.001. Reason corrected, value kept. The four bar heights were measured again in the PDF (0.0345, 0.0080, 0.0269, 0.0063) and agree with the expected values.
  - Checked by reading, no change. The checker does not find P < 1.5e-6 and P < 2.1e-7 because the text extraction loses the signs; the PDF (page 9, Results) prints both as recorded.
  - Not settled. The paper defines neither a burst of a single unit nor a population burst, and does not say which form of the conditional probability, which shuffled train or how many shuffles were used. The readings are named in the criteria.
  - Not settled. The paper does not list the 12 units and 12 sessions of the final sample, and gives two stimulation currents for the unit of Fig. 5A (110 uA in the Results, 42 uA in the legend).
  - Not given a claim. The Methods remark that units identified with collisions had variabilities of up to 119 us serves to set the 125 us cut-off, and its value is tested in fig5a-example-latency. The subclusters seen in some dimensions are "data not shown".
'''
open(f,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/day-2011.yaml paper/10.1152-jn.00468.2011.txt; git status --short; git diff | grep '^+' | awk 'length>104' | grep -v '^+  - ' ; grep -nw rather claims/day-2011.yaml; git diff claims | sed -n 1,260p | grep '^[+-]'; python -c "
import yaml;d=yaml.safe_load(open('claims/day-2011.yaml'));print(len(d['claims']),[type(c) for c in d['checks'][0]['changes'] if not isinstance(c,str)])"
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `day-2011` is **ready for an attempt**. I corrected 10 criteria and the header. No statement, quote, expected value, statistic or claim id changed.

**Checker:** `claims/day-2011.yaml: 22 claims, 21 quotes, 2 statistical values, 2 problems`

The two problems are P < 1.5e-6 (fig9c) and P < 2.1e-7 (fig9d). The text extraction loses their signs, but PDF page 9 prints both as recorded. To read the garbled symbols and the figures I installed PyMuPDF in the temp directory, outside the repository.

**Changes**
- **Header, `fig4-hvcra-burst-captured`:** the spike threshold is mean + 4 SD in the PDF, not +/- 4 SD. The trace polarity is now named as open.
- **`results-hvcra-burst-rate`:** the 5 and 10 ms burst limits are now tied to intervals measured in Figs. 3 and 4 and marked as the file's choices. A 5 ms limit allows no rate below 200 Hz, which fits poorly with 248 +/- 121 Hz.
- **`fig5b-collision`:** the 3 SD window is marked as not from the paper, and the shaded band of Fig. 5 decides if the two disagree.
- **`fig6ab-hvcra-cluster-isolated`:** I removed a reading that left out the derivative of energy, which the paper does not support. I also added the missing citation, Jackson et al. 2006.
- **`fig7-three-hvcx-simultaneous`:** added that the three units passed the cluster criteria.
- **`fig8-unit-prefers-bos`:** the unit was picked by its response alone. I added channel information from Fig. 8E and F, and the number of candidate units must now be reported.
- **`fig8-hvcx-precise-to-bos`, `fig9ab-active-in-population-bursts`:** the thresholds are marked as assumptions.
- **`fig9c-hvcx-conditional-probability`, applied by fig9d:** added the protocol's rule for readings that disagree.
- **`fig9cd-probability-values`:** corrected the reason for the 0.001 tolerance. I remeasured the bar heights and they agree with the expected values.

**Still open, because the paper does not say**
- What counts as a single-unit burst or a population burst.
- The exact form of the conditional probability, which train was shuffled, and how many times.
- Which 12 units and 12 sessions make up the final sample.
- The stimulation current for the Fig. 5A unit, given as 110 uA in the Results and 42 uA in the legend.

**Coverage:** every main finding has a claim, and I found none that comes from outside the paper. The remark that collision-tested units had variabilities of up to 119 us has no claim of its own, but `fig5a-example-latency` tests that value.

## End of run

27 turns, 3 minutes, $1.30 at API prices, result: success.
