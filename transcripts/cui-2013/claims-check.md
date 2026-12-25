# cui-2013 · claims-check · run 51076219661

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools docs; wc paper/*; cat claims/cui-2013.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/cui-2013.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/369cd252-7ce2-471e-a5c4-4ca9a3e8b8df/tool-results/bloczuep9.txt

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
ls paper; wc paper/*; wc claims/cui-2013.yaml; grep -n -i 'reader' docs/protocol.md | head -40; for f in paper/*.txt; do python tools/claims_check.py claims/cui-2013.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/cui-2013.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
4	# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
5	#
6	# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
7	# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
8	# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
9	# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
10	# Code read: none. The paper links no code and gives no data location. The dataset's description
11	# lists Matlab demonstration functions; they are files of the dataset and were not opened.
12	#
13	# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
14	# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
15	#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
16	#   21 (M1) on a multisite linear array. 94 units kept.
17	# - Continuous optic flow, a random-dot field whose velocity field is a random combination of six
18	#   components (horizontal and vertical translation, expansion, rotation, two shears), each
19	#   low-pass filtered Gaussian noise (cutoff 2 or 5 Hz). For 84 units (M1), shown in an aperture of
20	#   8 to 20 degrees moving slowly around the receptive field; for 18 units (M2), full screen or a
[... 871 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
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
[... 140 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0203-13.2013.txt",
 "limit": 640
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0203-13.2013.txt",
 "offset": 641,
 "limit": 460
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/mt-1.data-description.txt; which pdftoppm; python -c "import fitz; print(fitz.__doc__)"; grep -ln "^checks:" claims/*.yaml | head -3; f=$(grep -ln "^checks:" claims/*.yaml | head -1); grep -n -A25 "^checks:" $f
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.0203-13.2013.pdf",
 "pages": "6-12"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs qpdf convert magick chromium google-chrome firefox; python -c "import pypdf" ; python -c "import pdfplumber"; python -c "import pypdfium2"; pip list 2>/dev/null | head -50; cat tools/claims_check.py | head -80
```

```
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Package                   Version
------------------------- --------
attrs                     26.1.0
fastjsonschema            2.22.3
jsonschema                4.26.0
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p r && uv venv -q r/v 2>&1 | tail -2; uv pip install -q --python r/v/bin/python pymupdf 2>&1 | tail -3
cat > r/render.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for p in range(5,12):
    d[p].get_pixmap(dpi=110).save(f"{sys.argv[2]}/p{p+1}.png")
    for i in d[p].get_image_info(): print(p+1,[round(x) for x in i['bbox']])
E
r/v/bin/python -I r/render.py paper/*.pdf $TMPDIR/r; ls $TMPDIR/r; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes every quote; its 3 flags are garbled exponents in the extraction. I'm now rendering the figure panels to check the values read from them.

**Agent calls Bash**

```bash
cat > $TMPDIR/r/crop.py <<'E'
import pymupdf as f,sys
d=f.open(sys.argv[1]); o=sys.argv[2]
B={6:(46,65,282,560),7:(45,63,541,472),8:(233,64,521,311),9:(70,68,346,614),11:(46,71,282,624),12:(213,64,541,366)}
for p,b in B.items():
    d[p-1].get_pixmap(dpi=230,clip=f.Rect(*b)).save(f"{o}/c{p}.png")
d[8].get_pixmap(dpi=330,clip=f.Rect(70,68,346,340)).save(f"{o}/c9a.png")
d[8].get_pixmap(dpi=330,clip=f.Rect(70,340,346,614)).save(f"{o}/c9b.png")
E
cd $TMPDIR/r && v/bin/python -I crop.py paper/*.pdf $TMPDIR/r; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c9a.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c9b.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c12.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c8.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c7.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/c6.png"
}
```

Result: no output.

**Agent**

Figure values mostly hold. Now I'm checking the symbols the extraction lost and the paragraph breaks behind the source citations.

**Agent calls Bash**

```bash
cat > $TMPDIR/r/g.py <<'E'
import pymupdf as f,sys
d=f.open(sys.argv[1]); o=sys.argv[2]
q=[(2,"when the animal"),(2,"longer continuous stimulus"),(2,"receptive field did not align"),(2,"compared with the typical speed"),(5,"between models of each type"),(8,"extent of size tuning"),(8,"demonstrate significant improvement"),(9,"almost completely non-selective"),(9,"further delayed relative to"),(11,"nontranslational optic flow components (black)"),(11,"optic flow is not 0"),(12,"right). Significant"),(6,"2H,"),(4,"when detectable"),(2,"multisite electrode experiment")]
out=f.open(); pg=out.new_page(width=560,height=len(q)*52); y=0
for p,s in q:
    r=d[p-1].search_for(s)
    if not r: print("miss",p,s); continue
    r=r[0]; mid=d[p-1].rect.width/2
    x0=40 if r.x0<mid-15 else 290
    if p==9: x0=60
    c=f.Rect(x0,r.y0-10,x0+270,r.y1+22)
    pg.show_pdf_page(f.Rect(0,y,540,y+50) if 0 else f.Rect(0,y,c.width*50/c.height,y+50),d,p-1,clip=c); y+=52
pg.get_pixmap(dpi=190).save(o+"/g.png")
d[4].get_pixmap(dpi=120).save(o+"/p5.png")
E
cd $TMPDIR/r && v/bin/python -I g.py paper/*.pdf .
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/g.png"
}
```

Result: no output.

## Prompt

[Image: original 1478x2059, displayed at 1436x2000. Multiply coordinates by 1.03 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/r/p5.png"
}
```

Result: no output.

**Agent**

The symbols and paragraph citations all hold. Now I'm applying the corrections.

**Agent calls Bash**

```bash
cat > $TMPDIR/r/edit.py <<'E'
import sys
P=sys.argv[1]; s=open(P).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# header
r("""#     Figure 4 other values (22.0%, 21.7%) for the same data. Where the paper does not say which is
#     meant, mean and median over cells are both run.
""","""#     Figure 4 other values (22.0%, 21.7%) for the same data, without naming them; they are taken as
#     means, since the medians are given apart. Where the paper does not say which is meant, mean
#     and median over cells are both run.
""")
r("""# Statements left without a claim, as the paper gives neither a number nor a measure: the
# reliability""","""# Statements left without a claim, as the paper gives no number, or no measure to judge them by: the
# reliability""")
r("""# positions (data not shown), the effect of eye movements on responses (data not shown), and
# orthogonal DS-Sup being usually confined to one side of the receptive field (Fig. 6B).
""","""# positions (data not shown), the effect of eye movements on responses (data not shown),
# orthogonal DS-Sup being usually confined to one side of the receptive field (Fig. 6B), the
# parametric spiking nonlinearity describing the measured one well (Methods, Modeling of MT
# neurons), and the decoding not being sensitive to the size of the object (no data shown). The
# Discussion says that the gain in decoding is "most significant" with orthogonal suppression (Fig.
# 8D); the panel shows this for vz only, so it is reported under fig8d-gain-depends-on-type and does
# not decide.
""")
r("repeats of a 5-s segment, for a median of about 18 min per unit.","repeats of a 5-s segment. The refresh rate was 60 Hz for 73 units, and the median stimulus\n    length was about 18 min per unit.")
r("""between the two sets. Reproduced when p > 0.05, not reproduced otherwise; the median difference
    is given""","""between the two sets. Reproduced when p > 0.05, not reproduced otherwise. The paper prints p >
    0.1 as the result and names no threshold for this test; 0.05 is the level it uses elsewhere
    (Figures 4, 5, 7 and 8). "Models of each type" does not say which model was refitted; the MO model is
    taken, as the paragraph is about it. The median difference is given""")
r("""fig5f-group-counts and later peaks of both suppressive kernels. Otherwise it is
    blocked,""","""fig5f-group-counts, later peaks of both suppressive kernels, and a higher cross-validated
    likelihood than the MO model. The paper gives no measure for the footprints ("essentially
    non-overlapping", "two areas"), so the weight maps and the Overlap of Eq. 12 are shown and do
    not decide. Otherwise it is blocked,""")
r("""adding suppression improves explained variance significantly, by 22.0% on average and 25.3% in
    the median.""","""adding suppression improves explained variance significantly, by 22.0% (legend, taken as the
    average) and by 25.3% in the median.""")
r("significantly, by 21.7% on average and 26.2% in the median.","significantly, by 21.7% (legend, taken as the average) and by 26.2% in the median.")
r("quote: Cross-validated likelihood (LLx) for the MO","quote: 26.2% of LLx ... Cross-validated likelihood (LLx) for the MO")
r("""(the outer 30-degree bins of the marginal histogram in Figure 5F hold more neurons
    than any inner bin but the second)""","""(each of the two outer 30-degree bins of the marginal histogram in Figure 5F holds more
    neurons than any of the four inner bins, as drawn there)""")
r("about 0.33. Which neuron is kept per\n    multisite experiment is not said;","about 0.34. The Methods keep 5 of the\n    21 multisite neurons, one per experiment. Which one is kept, and whether it is picked before or\n    after selecting neurons with DS-Sup, is not said;")
r("""For strength, the quantities it computes""","""That size tuning
    "is not limited to" antagonistic neurons has no count or measure; the extent in each group of
    fig5f-group-counts is shown and does not decide. For strength, the quantities it computes""")
r("""amplitude of the components is not given; it follows the recorded stimulus. The""","""amplitude of the components is not given; that of the recorded stimulus is used, an assumption.
    The""")
r("Samples are constant in time.","Whether a sample varies in time is not said; it is\n    held constant, an assumption.")
r("the comparison with the ES model holds. Open","the comparison with the ES model holds. The paper gives no test that the difference is largest at\n    10 to 40%; the difference at each level is reported and does not decide. Open")
r("dimensions pooled; both are run.\n","dimensions pooled; both are run. The reduction in each group is reported, for the Discussion's\n    remark that it is most significant with orthogonal suppression.\n")
s=s.rstrip("\n")+"""

checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O10. Said that the legend of Figure 4 does not name its 22.0% and 21.7%; reading them as means is an inference from the medians given in the Results.
  - Header, statements without a claim. Added the parametric spiking nonlinearity, the insensitivity to object size, and the Discussion's remark on orthogonal suppression and decoding, with the reason each has no claim.
  - methods-recordings. The statement now gives the 73 units at 60 Hz, which expected already tested.
  - subunit-formulation-equivalent. The criterion used p > 0.05 against a printed p > 0.1 without a reason, and fitted the MO model as if the paper named it; both are now stated as choices with their basis.
  - fig3-example-neuron. The statement says the ES model predicts better than the MO model but the criterion did not test it; added. The footprints have no measure in the paper, so they are shown and do not decide.
  - fig4a-explained-variance, fig4b-likelihood-improvement. The statements said "on average", which the legend does not print; now marked as a reading.
  - fig4b-likelihood-improvement. The quote lacked the median of 26.2%; added from Results, Extension, paragraph 4.
  - fig5f-group-counts. The partial rule let the second inner bin exceed the outer ones; Figure 5F shows both outer bins (about 18 and 13) above every inner bin (at most about 10), so the exception is removed.
  - fig5f-group-counts. The lowest overlap drawn for the opponent group is about 0.34, not 0.33. Added the "5 of 21" multisite neurons of Data analyses, paragraph 3, and the open order of selection.
  - size-tuning-nssup-strength. The first half of the statement had no criterion; the paper gives no measure, so it is reported and does not decide.
  - fig7b-mo-es-diverge. The amplitude of the components and samples constant in time were stated as facts; the paper gives neither, so both are now named as assumptions.
  - fig7c-mo-follows-translation. Said that the 10 to 40% part of the statement has no test in the paper and is reported only.
  - fig8d-gain-depends-on-type. The reduction per group is reported, for the Discussion's remark.
  - Checked without change. The checker does not find 1e-6 (Figure 5B) and 1e-11 (Figure 7B, twice) because the extraction splits the exponents; the rendered PDF pages print p < 10^-6 and p < 10^-11. The symbols lost in the other values checked there, and the values read from Figures 2 to 5, 7 and 8, agree with the PDF apart from the 0.34 above.
  - Open. The zero of LLx (O1), the reference model (O2) and the penalty strengths (O3) are not settled by the paper and bear on most claims; the readings stand.
  - Open. The paper gives 0.91 (Results) and 0.92 (legend of Figure 7B) for translation only, and 0.67 (Results) against about 0.70 drawn for no translation; the Results are followed and the tolerances cover both.
  - Open. What keeps the decoder of Figure 8 from fitting its training data exactly is not said; the three readings in fig8c-es-decodes-better stand.
  - Open. The strength of NS-Sup and the extent of size tuning are not defined, and the off-center decoding has no displacement or test; those two criteria rest on assumptions.
"""
open(P,"w").write(s)
E
python $TMPDIR/r/edit.py claims/cui-2013.yaml && python tools/claims_check.py claims/cui-2013.yaml paper/10.1523-jneurosci.0203-13.2013.txt; git status --short; grep -n -i "rather\|—" claims/cui-2013.yaml; git diff | grep '^+' | awk 'length>108' | cut -c1-60; rm -rf $TMPDIR/r
```

Result: not kept, because it reads the paper's text.

**Agent**

**`claims/cui-2013.yaml` is ready for an attempt** (`ready: true`).

**Checker result, after the edits:** `29 claims, 29 quotes, 23 statistical values, 3 problems`. All quotes match word for word. The 3 problems are p-values the checker could not find because the text extraction splits the exponents. The PDF prints them as recorded: p < 10^-6 in Figure 5B, and p < 10^-11 twice in the legend of Figure 7B.

**Changes, by claim** (no ids or expected values changed)
- **Header:**
  - The 22.0% and 21.7% in the Figure 4 legend are now marked as means by inference.
  - Three more paper statements are listed as having no claim, with reasons.
- **methods-recordings:** the statement now includes the 73 units at 60 Hz, which `expected` already tested.
- **subunit-formulation-equivalent:** the 0.05 threshold (the paper prints p > 0.1) and the use of the MO model are now stated as choices.
- **fig3-example-neuron:** the criterion now tests that the ES model beats the MO model. The spatial footprints are shown only, as the paper gives no measure for them.
- **fig4a-explained-variance, fig4b-likelihood-improvement:** "on average" is now marked as a reading. The 4B quote now includes the 26.2% median.
- **fig5f-group-counts:**
  - I removed a wrong exception in the rule for a partial reproduction; both outer bins exceed every inner bin in the figure.
  - The lowest opponent overlap is 0.34, not 0.33.
  - I added the "5 of 21" multisite detail and the open order of selection.
- **size-tuning-nssup-strength, fig7c-mo-follows-translation:** parts of the statements that the paper gives no test for are now reported only.
- **fig7b-mo-es-diverge:** component amplitude and constant samples are now named as assumptions.
- **fig8d-gain-depends-on-type:** the gain per group is now reported, because the Discussion remarks on it.

**Still open, because the paper does not settle it**
- The zero of the likelihood, the reference model and the penalty strengths are not given. These affect most claims.
- For Figure 7B, the text and the figure differ slightly (0.91 against 0.92, and 0.67 against about 0.70). The tolerances cover both.
- The paper does not say what stops the Figure 8 decoder from fitting its training data exactly.
- NS-Sup strength, the extent of size tuning and the off-center decoding test are undefined, so those criteria rest on assumptions.

I did not open the dataset, and nothing was committed.

## End of run

25 turns, 2 minutes, $1.28 at API prices, result: success.
