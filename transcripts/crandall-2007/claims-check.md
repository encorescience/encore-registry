# crandall-2007 · claims-check · run 51160981779

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; cat claims/crandall-2007.yaml; python tools/claims_check.py claims/crandall-2007.yaml paper/*.txt
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a6e6aafe-0791-4792-a562-537f13213497/tool-results/bacrarrlk.txt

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
 "file_path": "claims/crandall-2007.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00907.2006.txt"
}
```

```
1	# Claims for Crandall, Aoki & Nick (2007), J Neurophysiol 97:806-816, "Developmental Modulation of
2	# the Temporal Relationship Between Brain and Behavior", doi:10.1152/jn.00907.2006.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-22, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the version of record, paper/10.1152-jn.00907.2006.txt (main text, Methods, legends,
8	# Table 1). PDF pages 2 to 7, 9 and 10 were rendered to read the figure axes, Table 1 and the
9	# symbols the text garbles ("<", ">", "+/-", "=" all print as one unknown character).
10	# Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
11	# The main results rest on the main text. Four claims lean on the supplement and say so:
12	# burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and
13	# prepostmotor-phasic-all-stimuli.
14	# Code: the paper links none ("custom-written Matlab functions (by TA Nick)"), so none was read.
15	# The data set's own description says that a ToolBox of the laboratory's Matlab analysis code
16	# comes with the data. It is part of the data set's files, so this reader did not open it. Where it
17	# settles a detail named open below, the order of docs/protocol.md (Reader, step 2) applies.
18	# The data description (paper/am-2.data-description.txt) was read only to know what the data set
19	# is meant to hold; no claim comes from it.
20	#
[... 531 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; python tools/claims_check.py claims/crandall-2007.yaml paper/10.1152-jn.00907.2006.txt; grep -n "Reader" docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; tail -30 claims/bech-2026.yaml; grep -l "^checks" claims/* | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1152-jn.00907.2006.pdf')
print(len(d))
for p in (2,3,4,5,6,7,9,10):
    d[p-1].get_pixmap(dpi=170).save(f'p{p}.png')
M=lambda n,r,f:d[n-1].get_pixmap(dpi=330,clip=fitz.Rect(*[r[i]*[d[n-1].rect.width,d[n-1].rect.height][i%2] for i in range(4)])).save(f)
M(4,(0,.5,1,1),'f2.png');M(5,(0,.05,1,.6),'f3.png');M(9,(0,.05,1,.75),'f6.png')
"; pwd; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool gs convert magick; python -c "import pypdfium2" ; python -c "import pypdf"; python -c "import PIL"; which uv pip; pip download pymupdf --no-deps -d $TMPDIR/x 2>&1 | tail -2
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL
ModuleNotFoundError: No module named 'PIL'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
Saved /tmp/claude-1001/x/pymupdf-2.3-cp311-abi3-manylinux_2_28_x86_64.whl
Successfully downloaded pymupdf
```

**Agent**

Pip works; I'll use the Read tool for the PDF pages first, and unpack this library to a temp folder for zooms.

**Agent calls Bash**

```bash
P=$PWD/paper/10.1152-jn.00907.2006.pdf; cd $TMPDIR; pip install -q --target $TMPDIR/pylib x/*.whl 2>&1 | tail -1; mkdir -p img; PYTHONPATH=$TMPDIR/pylib python - $P $TMPDIR/img <<'E'
import sys,fitz
d=fitz.open(sys.argv[1]);o=sys.argv[2]
def M(n,r,f,dpi=200):
    p=d[n-1];w,h=p.rect.width,p.rect.height
    p.get_pixmap(dpi=dpi,clip=fitz.Rect(r[0]*w,r[1]*h,r[2]*w,r[3]*h)).save(f'{o}/{f}.png')
M(2,(0,0,.5,.5),'p2a');M(2,(0.5,.3,1,1),'p2b')
M(3,(0,.0,1,1),'p3',150)
M(4,(0,0,1,1),'p4',170);M(5,(0,0,1,.65),'p5',170)
M(6,(0,0,1,1),'p6',170);M(7,(0,0,1,1),'p7',170);M(9,(0,0,1,1),'p9',170);M(10,(0,.5,1,1),'p10',170)
E
ls img
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/p2b.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
P=$PWD/paper/10.1152-jn.00907.2006.pdf; cd $TMPDIR; PYTHONPATH=$TMPDIR/pylib python -W ignore - $P $TMPDIR/img <<'E'
import sys,pymupdf as fitz
d=fitz.open(sys.argv[1]);p=d[4];w,h=p.rect.width,p.rect.height
p.get_pixmap(dpi=330,clip=fitz.Rect(.15*w,.52*h,.85*w,.76*h)).save(sys.argv[2]+'/f3de.png')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/am-2.data-description.txt; grep -n "SE\b.*toleran\|toleran.*\bSEM\?\b" claims/*.yaml | head -15; grep -n "one reading\|all readings\|every reading\|readings agree\|any reading" claims/*.yaml | head -20; sed -n 1,60p tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/f3de.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import re
F='claims/crandall-2007.yaml'
s=open(F).read()
def r(a,b):
    global s
    pat=r'\s+'.join(re.escape(w) for w in a.split())
    assert len(re.findall(pat,s))==1,(len(re.findall(pat,s)),a)
    s=re.sub(pat,lambda m:b,s)
def rl(a,b):  # exact, comment lines
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# header
rl('''# analysis, paragraphs 3 to 5, unless another place is given).
#   Preliminary songs: sounds lasting at least 500 ms with gaps of no more than 20 ms.
''','''# analysis, paragraphs 3 to 5, unless another place is given).
#   Preliminary songs: sounds lasting at least 500 ms with gaps of no more than 20 ms, after most
#   movement noise is removed by its high variability at intervals under 20 ms (paragraph 1).
''')
rl('''#       of the duration ANOVA imply (267,353).
#
''','''#       of the duration ANOVA imply (267,353).
#   O8. How movement noise was removed. The paper gives the property used and no measure or cut. The
#       reading used is no separate step, since only sounds that match the canonical motif are kept.
# How the readings decide, here and in every claim (docs/protocol.md, Reader, step 3). These are
# details of method, so the outcome is the one all readings give. When they differ, the author adopts
# the reading the paper best supports, as an assumption, or blocks the claim as
# methods_underspecified. Every result is shown. A reading is not picked because it gives the
# paper's numbers. A claim that sets its own rule for a reading (which bird is meant) says so.
#
''')
rl('''# Tolerances are 10% of the reported value. The paper's SEs are not used as tolerances, since they
# cover the spread over motifs or days and not the observer's choice of motif (O1) or the draw of
# silent periods, which the paper does not let anyone repeat.
''','''# Tolerances are 10% of the reported value, except the two RMS means of near-vocalization-rms, which
# take the SE the paper prints (over days). The SEs of the burst values of single birds (0.2 to 1.2)
# are not used, since they cover the spread over motifs and not the observer's choice of motif (O1),
# which the paper does not let anyone repeat.
''')
rl("analysis, paragraphs 3 to 5","analysis, paragraphs 3 to 5") 
# fig1
r("In juveniles HVC population activity begins hundreds of milliseconds to seconds before a vocalization and continues for up to seconds after it,",
"In juveniles HVC population activity can begin hundreds of milliseconds to seconds before\n    a vocalization and continue for seconds after it,")
r("Lead and lag are the time the envelope, averaged over vocalizations, stays above baseline without a break before onset and after offset. Reproduced when, under one reading, both lead",
"Lead and lag are the time the envelope, averaged over\n    vocalizations, stays above baseline without a break before onset and after offset (this file's\n    measure; the paper shows single stretches of recording, not averages). Reproduced when both lead")
# rms
r("value: 26.31 tolerance: 2.63","value: 26.31\n    tolerance: 2.25")
r("value: 15.38 tolerance: 1.54","value: 15.38\n    tolerance: 1.72")
r("one mean per day, and a two-tailed Student's t-test of juvenile against adult days.",
"one mean per day\n    (implied by n = 18 days), and a two-tailed Student's t-test of juvenile against adult days. The\n    tolerances are the printed SEs.")
r("Open, the band of the RMS;","Open, how silence is\n    detected, and whether the whole 2 s or only its start lies within 5 s of a vocalization; the\n    whole period is used and the other shown. Open, the band of the RMS;")
# implant
r("and all four means are within tolerance under one combination of the readings O2 to O6;","and all four means are within tolerance (readings O2 to O6 as the opening comment\n    says);")
r("Days implanted are counted as recording date minus surgery date; counting the surgery day as day 1 is a variant.",
"Days implanted are counted as\n    recording date minus surgery date; counting the surgery day as day 1 is a variant. For Bu70,\n    Figure 3, D and E, plots about 24.7 ms and 20.3 Hz at 74 days of age, the values printed here, so\n    the paper's day 6 is most likely that day.")
# fig3de
r("which is 80 to 85 widened by 2 days (this file's margin for \"about\").",
"which is 80 to 85 widened by 2 days (this file's margin for \"about\"). The points of Figure 3 read\n    as a split between 78 and 79 days for duration, at the edge of that range, and near 80 for rate.")
r("computed as in fig2c-burst-duration and fig2d-burst-rate. Reproduced",
"computed as in\n    fig2c-burst-duration and fig2d-burst-rate and with the same definition of rate, since the rates\n    printed in Figure 2D (16 to 18.9 Hz) and Figure 3E (about 23 to 28 Hz from 90 days) are not on\n    one scale. Reproduced")
r("2.0 to 2.3 after 95 days","2.0 to 2.4 after 95 days")
# supfig4
r("source: Results, Transitions in HVC activity correlate with behavioral changes, paragraph 1 (Supplementary Fig. 4)",
"source: Results, Transitions in HVC activity correlate with behavioral changes, paragraph 1\n    (Supplementary Fig. 4); Abstract (the sign)")
r("with p < 0.05 under one reading. Open, the program's","with p < 0.05 for one of these birds, since the\n    paper does not say which is meant; both are reported. Open, the program's")
# table1
r("Single HVC neurons in singing juveniles fire","Single HVC neurons in vocalizing juveniles fire")
r("From the Methods (Chronic single-unit analysis), units sorted with KlustaKwik on energy, derivative of energy and first principal component of each wire, kept when L-ratio < 0.05 and isolation distance > 16;",
"From the Methods (Chronic single-unit analysis), signal band-passed 300 to 5,000 Hz, spikes\n    above the mean plus 2 SD of each channel outside movement artifacts, units sorted with KlustaKwik\n    on energy, derivative of energy and first principal component of each wire, kept when L-ratio <\n    0.05 and isolation distance > 16 and when no more than roughly half of the cluster's area\n    overlaps noise in the energy and first-component plots;")
r("Reproduced when the three counts match under one reading;","Reproduced when the three counts match;")
r("do not raise their firing immediately before vocalization. source: Table 1; Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative subclass of interneurons, paragraph 2",
"do not raise their firing immediately before vocalization. All\n    pre/postmotor neurons are therefore putative interneurons.\n  source: Table 1; Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative\n    subclass of interneurons, paragraphs 2 and 3")
r("did not increase their firing rate immediately before vocalization depends_on:","did not increase their firing rate immediately\n    before vocalization ... All pre/postmotor neurons were putative interneurons\n  depends_on:")
r("no wide-spike unit is; partially","no wide-spike unit is, which also makes every\n    pre/postmotor unit narrow-spiked; partially")
# auditory
r("Pre/postmotor neurons were also auditory depends_on:",
"Pre/postmotor neurons were also\n    auditory\n  statistics:\n  - about: noise, conspecific songs 1 and 2 and tutor song, each against silence, the unit of Figure 6J\n    test: ANOVA with post hoc Tukey-Kramer\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:")
r("significantly above baseline. The baseline is read as","significantly above baseline. The Table 1\n    legend counts a response above or below baseline; that rule is a variant, and a unit that is\n    auditory only by a decrease is named. The baseline is read as")
r("Reproduced when both counts match under one reading;","Reproduced when both\n    counts match;")
r("its mean rate in 0 to 250 ms is above that in the later window;","its mean rate in 0 to 250 ms is above that in 250 to 700 ms (this file's measure of\n    \"phasically\");")
# 6j
r("The window is (a) 250 to 700 ms after stimulus start (Results) or (b) 250 to 750 ms (Methods). Judged on the unit of Figure 6J, the others reported.",
"The window is 250 to 700 ms after stimulus\n    start, which the Results give for this comparison; the 250 to 750 ms of the Methods, given there\n    for calling a unit auditory, is a variant. Judged on the unit of Figure 6J, the only one the main\n    text shows, the others reported. The units of Figure 6 come from the one stereotrode recording\n    (legend, C to E), and this one is the putative slower-spiking interneuron.")
r("on this test alone, in the window of the Results, which describe it.","on this test alone.")
r("Same rates and windows as fig6j","Same rates and window as fig6j")
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-22
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Opening comment, and fig1-activity-outlasts-vocalization, implant-day6-comparison, implant-day7-comparison (through day 6), table1-pre-and-postmotor-neurons, prepostmotor-neurons-auditory. These let any one reading of an open method detail give "reproduced". The protocol wants the outcome all readings give, or an assumption or a block when they differ. The rule is now stated once in the opening comment and the "under one reading" wording is removed.
  - Opening comment. Added the removal of movement noise (Methods, Chronic population analysis, paragraph 1), which the burst method left out, and named it as open (O8).
  - fig1-activity-outlasts-vocalization. The statement said activity "begins" early; the legend says it "can begin". The averaging over vocalizations is now marked as this file's, since the paper shows single stretches.
  - near-vocalization-rms. Tolerances changed from 10% (2.63 and 1.54) to the SEs the paper prints (2.25 and 1.72), as the protocol asks when the paper gives its own uncertainty. Named as open how silence is detected and what lies within 5 s.
  - implant-day6-comparison. Added that Figure 3, D and E, shows the printed Bu70 values at 74 days of age, which identifies the day.
  - fig3de-transition-and-plateau. Added how the points of Figure 3 read on this file's split measure, and that the plateau needs one definition of rate for Blue-70 and the adults, since Figures 2D and 3E are on different scales.
  - fig4a-entropy-variance-falls. The values read from Figure 4A after 95 days reach about 2.4, not 2.3.
  - supfig4-similarity-correlation. The source now names the Abstract, the only place that gives the sign. The rule that either bird may decide is kept and its reason stated, since the open point is which bird is meant.
  - table1-pre-and-postmotor-neurons. "Singing" changed to "vocalizing", the word of Table 1 (Figure 6 uses calls). Added the spike band, the spike threshold and the noise-overlap rule of the Methods.
  - table1-interneurons-premotor-projection-not. Added the finding that all pre/postmotor neurons are putative interneurons, which was quoted under another claim but stated in none, with its quote and source paragraph.
  - prepostmotor-neurons-auditory. Added the Tukey-Kramer results marked in Figure 6J, and the disagreement between the Methods (above baseline) and the Table 1 legend (above or below) on what "auditory" means.
  - prepostmotor-phasic-all-stimuli. The later window is now given (250 to 700 ms, Results) and the measure marked as this file's.
  - fig6j-tutor-song-strongest, fig6j-conspecific-similarity-trend. The window was open between two readings. The Results give 250 to 700 ms for this very comparison, so it decides and 250 to 750 ms is a variant. Added how the legend identifies the unit.
  - Open. The supplement was not supplied, so burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and prepostmotor-phasic-all-stimuli cannot be checked against their figures; bird, r and p are unknown for the two correlations.
  - Open. The canonical motifs (O1) and the correlation cut (O2) are not given, and every burst claim rests on them. Reading (a) of O2 sets the cut from the paper's motif counts, not from its burst values.
  - Open. The rates of Figure 2D (11.8 to 18.9 Hz) do not agree with those of the text and Figure 3E (17.3 to 28 Hz), and the paper does not explain it.
  - Open. The 200 ms floor of fig1-activity-outlasts-vocalization, the split measure and 2-day margin of fig3de-transition-and-plateau, the before 80 and after 85 days comparison of the Blue-70 claims and the correlation test of fig4a-entropy-variance-falls are the reader's, since the paper gives no measure.
  - Open. The Results also say that spike width gives three subtypes (projection neurons, fast-spiking and slower-spiking interneurons). It has no claim of its own, since the paper prints no cutoffs and Table 1 does not label the two interneuron types.
'''
open(F,'w').write(s)
E
python $TMPDIR/ed.py && python tools/claims_check.py claims/crandall-2007.yaml paper/10.1152-jn.00907.2006.txt; git status --short; git diff | head -420; grep -nP "\brather\b|—" claims/crandall-2007.yaml; awk 'length>104 && !/^  - /' claims/crandall-2007.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w.py <<'E'
import re,textwrap,yaml
F='claims/crandall-2007.yaml'
s=open(F).read(); old=yaml.safe_load(s)
head,rest=s.split('\nclaims:\n'); body,chk=rest.split('\nchecks:\n')
def f(m):
    return '\n'.join(textwrap.wrap(' '.join(m[0].split()),100,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False))
body=re.sub(r'(?m)^  (?:criterion|statement): .*(?:\n    \S.*)*',lambda m:f(m) if any(len(l)>100 for l in m[0].split('\n')) or re.search(r'\n.{1,60}\n',m[0]) else m[0],body)
new=head+'\nclaims:\n'+body+'\nchecks:\n'+chk
assert yaml.safe_load(new)==old
open(F,'w').write(new)
D=dict(zip([72,73,74,75,76,77,78,79,80,81,82,83,84,85,87,88,90,91,92,93,94,95,96,97,98,99,100,101,102,104,105,106,107,108,109,110,111],
[24.5,25.6,24.75,23.7,26.45,22.15,26.65,21.75,20.6,21.6,20.2,20.9,19.8,19.8,17.9,19.1,18.7,19.55,18.6,19.85,17.6,20.3,20,20.6,20.9,22,20.8,19.15,20.35,20.6,20.05,19.9,19.15,20.7,20.6,19.6,18.8]))
R=dict(zip(D,[21,19.7,20.35,21.25,20.3,23.05,19.5,21.3,22.15,24.4,24.1,25.5,25.25,26.2,27,24.9,25.35,25.1,25,24.8,27.75,23.3,22.95,23.8,23.65,23.2,23.5,24.9,24.3,24.05,24.65,24.85,23.65,23.2,24.5,25.1,26.6]))
for X in(D,R):
    k=list(X);v=list(X.values());ss=lambda a:sum((x-sum(a)/len(a))**2 for x in a)
    i=min(range(1,len(v)),key=lambda i:ss(v[:i])+ss(v[i:]));print(len(k),k[i-1],k[i])
E
python $TMPDIR/w.py; python tools/claims_check.py claims/crandall-2007.yaml paper/10.1152-jn.00907.2006.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/crandall-2007.yaml: 23 claims, 23 quotes, 14 statistical values, 0 problems`. I also read the garbled symbols, Table 1 and Figures 1 to 4 and 6 from the PDF.

**The file is ready for an attempt (`ready: true`).** No claim id changed, and nothing was committed. The `checks` entry is in the file.

**Changes, by claim**
- **Opening comment:**
  - It now states one rule for open method details: the outcome is the one all readings give; otherwise it is an assumption or a block.
  - "Under one reading" is removed from the criteria of `fig1`, `implant-day6` (and so `implant-day7`), `table1-pre-and-postmotor-neurons` and `prepostmotor-neurons-auditory`.
  - The movement-noise removal step, which was missing, is added as open point O8.
- **`fig1-activity-outlasts-vocalization`:** the statement now says activity "can begin" early, as the paper does. Averaging over vocalizations is marked as the file's own measure.
- **`near-vocalization-rms`:** the tolerances are now the printed SEs (2.25 and 1.72 uV) in place of 10%. How silence is detected and how the 5 s limit applies are named as open.
- **`implant-day6-comparison`:** Figure 3 shows the printed Bu70 values at 74 days of age, so that is most likely the day used.
- **`fig3de-transition-and-plateau`:**
  - By my reading of the plotted points, the split falls at 78/79 days for duration, the edge of the accepted range, and at 80/81 for rate.
  - The plateau test now needs one definition of rate for Blue-70 and the adults.
- **`fig4a-entropy-variance-falls`:** the late values read from the figure reach about 2.4, not 2.3.
- **`supfig4-similarity-correlation`:** the abstract is now cited for the sign. Either bird may still decide, and the reason is given.
- **`table1-pre-and-postmotor-neurons`:** "singing" is now "vocalizing". The spike filter, spike threshold and noise-overlap rule from the Methods are added.
- **`table1-interneurons-premotor-projection-not`:** it now states that all pre/postmotor neurons are putative interneurons, which no claim stated before.
- **`prepostmotor-neurons-auditory`:** the Figure 6J test results are added. The Methods and the Table 1 legend define "auditory" differently, and this is now noted.
- **`prepostmotor-phasic-all-stimuli`:** the later comparison window is now given (250 to 700 ms).
- **`fig6j` claims (both):** the 250 to 700 ms window from the Results decides, and 250 to 750 ms is a variant.

**Still open**
- The supplement was not supplied, so four claims cannot be checked against their figures.
- The canonical motifs and the correlation cut are not given, and every burst claim rests on them.
- The rates in Figure 2D do not agree with those in the text and Figure 3E, and the paper does not explain why.
- Several thresholds are the reader's own, because the paper gives no measure:
  - the 200 ms floor
  - the split and its 2-day margin
  - the before-80 and after-85-days comparison
  - the entropy variance trend test
- The three spike-width subtypes have no claim, because the paper prints no cutoffs for them.

## End of run

22 turns, 3 minutes, $1.37 at API prices, result: success.
