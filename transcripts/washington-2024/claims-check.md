# washington-2024 · claims-check · run 51952287945

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper; cat claims/washington-2024.yaml; for f in paper/*.txt; do wc $f; python tools/claims_check.py claims/washington-2024.yaml $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls claims | head -30; ls
```

```
<persisted-output>
Output too large (49.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/08f522c3-03b0-4f98-8164-91bf2894c4ad/tool-results/bmtdpz11y.txt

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
 "file_path": "claims/washington-2024.yaml"
}
```

```
1	# Claims for Washington, ... & Keliris (2024), "Auditory cortical
2	# regions show resting-state functional connectivity with the default mode-like network in
3	# echolocating bats", PNAS, doi:10.1073/pnas.2306029121, tested on OpenNeuro ds005233.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record, open access JATS from Europe PMC (PMC11228507), in
8	# paper/10.1073-pnas.2306029121.txt (Results, Discussion, Materials and Methods, legends of Figures 1
9	# to 4), and its supplement, SI Appendix (39 pages, Figures S1 to S33, Tables S1 to S3), in the same
10	# file. The figures S1, S2, S6 to S10, S12 to S14, S20, S23 to S26 and S29 to S31 were read as images
11	# from the supplement's PDF. No PDF of the main text was supplied, so main Figures 1 to 4 were read
12	# from their legends only; the values of Figure 3 are in the table of Figure S19. The reference list
13	# is empty in the text supplied, so methods given only by citation (refs. 26, 27, 45, 49, 50) were
14	# not followed to the papers cited.
15	#
16	# Code. The paper links no analysis code. It names the software: SPM12, the Geodesic Shooting
17	# Toolbox in SPM, and GIFT (https://icatb.sourceforge.net/) under MATLAB R2022b with default
18	# parameters. The GIFT version is not given.
19	#
20	# The dataset. OpenNeuro ds005233, "Bat rsfMRI", by its archive description holds resting-state and
[... 993 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/washington-2024.yaml paper/*.txt; wc paper/*.txt; which pdftotext pdftoppm; python -c "import fitz"
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#+ |Reader|claims file",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
13:- The **reader** reads the paper and writes the claims file: every finding,
15:  it against the paper. Readers never see the dataset's data.
17:  understand the claims, but the claims file binds it: it cannot change a
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
30:write the claims file. The other runs are made with the
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
175:A second reader, in a separate run, checks the claims file against the paper:
183:the end of the file. A claims file is ready for an attempt when its last check
186:### 6. Answer questions
188:A reader is asked only when the author or a verifier believes the claims file
191:verification"). A method detail the claims file lacks is not asked: the author
193:question against the paper and decides whether the claims file is to change.
199:## Author
202:understand the claims, their data and their figures. The claims file still
[... 31 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p paper/10.1073-pnas.2306029121.txt | cut -c1-6000 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 56000 paper/10.1073-pnas.2306029121.txt | tail -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 84000 paper/10.1073-pnas.2306029121.txt | tail -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +84001 paper/10.1073-pnas.2306029121.txt | head -c 29000; which pdftoppm mutool convert gs; python -c "import pypdf, PIL; print('pypdf')"; python -c "import pypdfium2"; pip list 2>/dev/null | grep -i -E "pdf|yaml|scipy|pillow"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +113001 paper/10.1073-pnas.2306029121.txt; python tools/claims_check.py --help | head -30; python - <<'E'
import math
# t two-sided p for df 8 via numeric integration
def p(t,df=8):
    c=math.gamma((df+1)/2)/math.sqrt(df*math.pi)/math.gamma(df/2)
    n=20000;U=200.0;s=0;t=abs(t)
    f=lambda x:c*(1+x*x/df)**(-(df+1)/2)
    # substitution x=t+u/(1-u)
    for i in range(n):
        u=(i+.5)/n; x=t+u/(1-u); s+=f(x)/(1-u)**2
    return 2*s/n
rows="""0.4838 .0008 .078
.4086 .0004 .043
.3029 .0103 .074
.2803 .0008 .026
.2789 .0028 .039
.2782 .0044 .045
.2765 .0067 .052
.2631 .0052 .043
.2602 .0161 .066
.255 .0094 .051
.2336 .0191 .057
.2305 .0012 .020
.2207 .0183 .050
.2122 .0118 .038
.1897 .0334 .049
.1881 .0028 .018
.1823 .0019 .014
.1458 .0205 .023
.1451 .0275 .026
.1296 .0388 .025
.1284 .0119 .014
.1185 .0377 .020
.0988 .0183 .010
.0854 .0202 .008
-.2089 .0048 .026
-.1908 .0292 .047
-.1882 .0208 .039
-.1857 .0258 .042
-.1856 .0018 .015
-.1844 .0287 .043
-.1769 .0033 .016
-.158 .0128 .022
-.145 .0016 .009
-.1413 .0158 .019
-.1376 .0007 .006
-.1276 .0023 .008
-.1179 .0373 .020"""
for r in rows.split("\n"):
    z,pp,v=map(float,r.split())
    print(z,pp,"calc",round(p(z/math.sqrt(v/9)),4),"hw",round(2.306*math.sqrt(v/9),3))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1073-pnas.2306029121.supp-pnas.2306029121.sapp.pdf",
 "pages": "26-34"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Everything in the table recomputes. The PDF renderer is missing, so I'll try a temporary PyMuPDF install to read the figures.

**Agent calls Bash**

```bash
pip install --target "$TMPDIR/pylib" pymupdf 2>&1 | tail -2; mkdir -p "$TMPDIR/fig"; cat > "$TMPDIR/r.py" <<'E'
import sys,os
sys.path.insert(0,os.environ["TMPDIR"]+"/pylib")
import fitz
d=fitz.open(sys.argv[1])
for p in list(range(1,16))+[20,21,23,25,26,28,30,31,32,33,34,35,36,37,39]:
    d[p-1].get_pixmap(dpi=130).save(f"{os.environ['TMPDIR']}/fig/p{p}.png")
E
python "$TMPDIR/r.py" paper/*.pdf; ls -la $TMPDIR/fig; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p26.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p28.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p30.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p31.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p34.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p36.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p37.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p39.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p33.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p9.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p13.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p12.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > "$TMPDIR/z.py" <<'E'
import sys,os
T=os.environ["TMPDIR"]; sys.path.insert(0,T+"/pylib")
import pymupdf as f
d=f.open(sys.argv[1])
def crop(p,box,dpi,name):
    r=d[p-1].rect; b=f.Rect(r.width*box[0],r.height*box[1],r.width*box[2],r.height*box[3])
    d[p-1].get_pixmap(dpi=dpi,clip=b).save(f"{T}/fig/{name}.png")
crop(6,(.42,.16,1,.36),220,"z6")
crop(37,(.05,.06,.6,.32),260,"z37")
for p in (3,4,5,8,10,11,14,15): crop(p,(.4,.1,1,.7),110,f"z{p}")
E
python "$TMPDIR/z.py" paper/*.pdf; python - <<'E'
import json
s=json.load(open('schemas/claims.schema.json')); print(json.dumps(s,indent=1)[:7000])
E
grep -n -A25 "^checks" claims/*.yaml | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z37.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/z15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p20.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat >> "$TMPDIR/z.py" <<'E'
crop(9,(.42,.36,1,.6),170,"y9"); crop(11,(.42,.34,1,.62),170,"y11"); crop(4,(.42,.13,1,.36),170,"y4"); crop(8,(.42,.13,1,.36),170,"y8")
E
python "$TMPDIR/z.py" paper/*.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/y8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > "$TMPDIR/e.py" <<'E'
p='claims/washington-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
# header
r("""#   planes of the Figure 4 legend put it. Labels are assigned""","""#   planes of the Figure 4 legend put it. For I-a the left non-cortical bars of Figures S9 (LAPC) and
#   S11 (L-Hpc-MGB) are left out, since the two panels are identical and one must be a copy. Labels are assigned""")
r("""#   control. No vascular or ventricle signal regression. How""","""#   control. No vascular or ventricle signal regression. Both legends say that the procedures follow
#   Grandjean et al. (2020) but for that regression and the control region; that paper was not supplied. How""")
r("""# - The bats needed for Far-Left-AC are 1, 3, 4 and 9 in the Results; the Figure S28 legend repeats
#   the list of Quasi-Left-AC.
""","""# - The bats listed for Far-Left-AC are 1, 3, 4 and 9 in the Results; the Figure S28 legend repeats
#   the list of Quasi-Left-AC. For the three added networks the Results call the listed bats a
#   "required inclusion", but the counts (five bats listed, 5 of 9 runs) and the legend's "exclusion of
#   Bats 1 and 3" and "exclusion of Bat 4" show that they are the bats left out of the runs in which
#   the network appears.
# - The Results list LAPC, L-Hpc-MGB and CG-CN-LL among the ten networks with more than 5% of the
#   cingulate cortex on both sides. The bars of Figures S9, S11 and S15 put the right side at about 4%,
#   0% and 0%, and those of Figures S10 and S14 put Te-OC-IC and MGB-Dien, which are not listed, above
#   20% on both sides.
# - The left non-cortical panels of Figures S9 and S11 are identical, bar for bar.
""")
# fig2a
r("""of its own under reading I-a or I-b, with the peak in the region and hemisphere that names it.
""","""of its own under reading I-a or I-b, with a map that reaches the regions, on the side, that name it
    (labels are "based on the anatomical regions and/or combinations of regions intersected", Figure 2
    legend).
""")
r("""    cingulate cortices, so that together they sit where a default mode-like network would.
""","""    cingulate cortices, which with their midline position suggests to the authors that the two together
    are the bat's equivalent of a default mode-like network.
""")
r("""1). Reproduced when, under T-a or T-b, the count for the hippocampus is within tolerance and no
    other non-cortical structure has a higher one.""","""1). Reproduced when, under T-a or T-b, the count for the hippocampus is within tolerance and higher
    than that of every other non-cortical structure. The paper mostly keeps "structure" for non-cortical
    delineations and "region" for cortical ones (Results, paragraph 1); the counts of the cortical
    regions, whose highest is 10 in the paper, are shown beside it.""")
r("""    cingulate cortex has the highest count but a count is outside tolerance.
- id: fig2b""","""    cingulate cortex has the highest count but a count is outside tolerance. Which networks are counted is
    shown and does not decide, as the paper's list and its bars disagree for cingulate cortex (header,
    inconsistencies).
- id: fig2b""")
# S24
r("""  - figs23cd-seed-below-threshold
  criterion""","""  - figs23cd-seed-below-threshold
  - figs23e-seed-overlap
  criterion""")
r("""    PCC-RSC-IC-Hpc and for MidCC-Amy (the legend's 9 of 18 for the first and 13 of 18 for the second), and
    fewer than 9 are for PCC-PPC-RAC and Te-OC-IC. Partially reproduced when that holds for three of the
    four networks.""","""    PCC-RSC-IC-Hpc, for MidCC-Amy and for the overlap of the two (the legend's 9, 13 and 13 of 18), and
    fewer than 9 are for PCC-PPC-RAC and Te-OC-IC. Partially reproduced when that holds for at least three
    of these five ROIs. The other three overlap ROIs (9, 9 and 13 of 18 in the legend) are shown.""")
# S29
r("""    mode-like nodes with one another and with left auditory and parietal networks; only MidCC-Amy with
    LAPC and""","""    mode-like nodes with one another, with left auditory and parietal networks and, for PCC-RSC-IC-Hpc, with
    the subcortical network SC-CG-Hpc; only MidCC-Amy with LAPC and""")
r("The eight are the pairs with mean P < 0.05 in Figure S29.","The eight are the pairs with mean P < 0.05 in Figure S29, listed in Table S3.")
r("""    pair does, and at most two of the eight reach P of 0.05 or more in more than one run. Partially
    reproduced when at least four of the eight have mean P < 0.05.""","""    pair does, and at most two of the eight reach P of 0.05 or more in more than one run. Partially
    reproduced when at least four of the eight have mean P < 0.05. The allowance of one pair is 10% of
    eight, rounded up; the bound of four is this file's choice.""")
# S31
r("""which the choice is circular and is said to be. The baseline is not given either; the mean of the run
    is a standard choice and the time point before onset is shown. Reproduced""","""which the choice is circular and is said to be. The baseline is not written out, but Figure S31 shows
    it. The bars equal the mean of the curve from 6 to 12 s less its value at 0 s (Bat 2, noise, about
    -0.09 less -0.015, bar -0.07; echolocation, 0.025 less -0.05, bar 0.07; Bats 1 and 3 agree), so the
    time point at onset is the baseline. Reproduced""")
# S33
r("""sequence, against a recording with no sequence running (Figure S33 legend). Reproduced when the highest
    peaks of the difference lie below 3 kHz.""","""sequence, beside a recording with no sequence running (Figure S33 legend). Reproduced when the highest
    peak present during the sequence and not without it lies below 3 kHz (2.6 kHz in Figure S33, where
    weaker peaks lie above 3 kHz).""")
# new claims
r("""- id: fig3-cgcn-mgb-negative
""","""- id: fig3-icsc-bghpclac-connectivity
  statement: >-
    The left-lateralized networks IC-SC and BG-Hpc-LAC are positively correlated with each other (Z =
    0.2305, P = 0.0012), and the correlation survives FDR correction.
  source: Results, paragraph 7; Figure 3; Figure S19, entry +12
  quote: >-
    The left-lateralized IC-SC and BG-Hpc-LAC networks are highly and positively correlated
    (IC-SC↔BG-Hpc-LAC Z = 0.2305; P = 0.0012*).
  statistics:
  - test: test of the mean Fisher Z over bats against zero (not named)
    p: 0.0012
    corrected: survives FDR at Q < 0.05; the P-value is uncorrected
    n: 9 bats
  expected:
    quantity: mean Fisher Z, IC-SC with BG-Hpc-LAC
    value: 0.2305
    tolerance: 0.11
  depends_on:
  - fig2a-fifteen-networks
  criterion: >-
    Correlations F. Reproduced when the mean Z is within tolerance and the pair survives FDR over the 105
    pairs. Partially reproduced when the mean is positive with P < 0.05 uncorrected but either
    condition fails.
- id: fig3-cgcn-mgb-negative
""")
r("""- id: figs29-jackknife-eight-connections
""","""- id: tables3-acc-lapc-survives-fdr
  statement: >-
    ACC with LAPC is the only connection that survives FDR correction in every jack-knife run.
  source: Table S3 legend
  quote: >-
    LAPC alone survived FDR correction (Q<0.05, FDR) across all jack-knife iteration
  depends_on:
  - figs27-jackknife-eleven-networks
  criterion: >-
    Correlations F in each of the nine jack-knife runs, with FDR at 0.05 within each run. The pairs that
    enter the correction are not stated. Open, with two readings: the 55 pairs of the 11 stable networks
    (the matrix of Figure S29), or all 105 pairs of the run's 15 components. Reproduced when, under one
    reading, ACC with LAPC survives in all nine runs and no other of the eight connections of Table S3
    does. Partially reproduced when ACC with LAPC survives in all nine but another of the eight does too.
- id: figs29-jackknife-eight-connections
""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header I. Reading I-a now leaves out the left non-cortical bars of Figures S9 and S11. The two panels are identical, so one is a copy and cannot identify its network.
  - Header S. Added that the legends of Figures S23 and S24 say the procedures follow Grandjean et al. (2020), with two stated differences. The file did not name this source of the method.
  - Header, inconsistencies. The bats listed for the three added jack-knife networks were described as needed for them. The counts and the Figure S28 legend show they are the bats left out. Corrected.
  - Header, inconsistencies. Added that the list of networks covering cingulate cortex in the Results disagrees with the bars of Figures S9 to S11, S14 and S15, and that a panel is duplicated in Figures S9 and S11.
  - fig2a-fifteen-networks, criterion. It required each peak to lie in the region that names the network, which the paper does not say. Labels rest on the regions a map intersects (Figure 2 legend), and the criterion now says so.
  - fig2b-dmln-node-overlap, statement. The last clause now gives the authors' inference as they word it (Results, paragraph 5).
  - results-hippocampus-most-networks, criterion. It allowed a tie, while the paper says more networks than any other structure. The hippocampus must now have the highest count alone, and cortical counts are shown.
  - results-cingulate-most-cortical, criterion. Added that which networks are counted is shown and does not decide, since the paper's text and bars disagree.
  - figs24-seed-occipital-control, criterion and depends_on. The paper's sentence covers all the ROIs, overlaps included, but only four networks were judged. Added the overlap of MidCC-Amy and PCC-RSC-IC-Hpc (13 of 18, Figure S24 legend).
  - figs29-jackknife-eight-connections. The statement left out the subcortical network SC-CG-Hpc as a partner, which Results, paragraph 11, names. The criterion now points to Table S3 for the eight pairs and says which bounds are this file's.
  - figs31-noise-deactivates-auditory-cortex, criterion (also used by figs31-echolocation-activates-auditory-cortex). The baseline was called open with the run mean as standard choice. The bars of Figure S31 match the curve from 6 to 12 s less its value at 0 s in Bats 1 to 3, so the baseline is the onset time point.
  - figs33-epi-noise-below-hearing, criterion. It asked for the highest peaks below 3 kHz, but Figure S33 shows weaker ones above. It now asks for the highest peak (2.6 kHz).
  - fig3-icsc-bghpclac-connectivity. Added. Results, paragraph 7, reports this FDR-surviving correlation in the text and it had no claim.
  - tables3-acc-lapc-survives-fdr. Added. The Table S3 legend reports it, and the Discussion (paragraph 4) rests on this connection being the most consistent one.
  - Checked without change. A two-sided one-sample t test on the means and variances of the Figure S19 table gives its 37 P-values to within rounding, and Benjamini-Hochberg over 105 pairs keeps the 16 starred ones. The tolerances of the correlation claims follow from the same variances.
  - Open. Main Figures 1 to 4 were not supplied as images, so fig4d-networks-overlap-deactivation rests on the text and legend alone.
  - Open. The map threshold behind Figures S1 to S15, the penetrance threshold, the rule for a network emerging, the individual seed Z, the block-design group model and the cluster-forming threshold are not in the paper. The criteria give readings.
  - Open. Grandjean et al. (2020) was not supplied, so its seed procedure (any filtering or nuisance regression) could not be checked against readings S-a and S-b.
  - Open. The measure in results-top-three-midline-bilateral and the bounds for partial reproduction are this file's own, not the paper's.
  - Open. Results, paragraph 12, says the peaks of "these two components" lie in parietal regions that respond to sound, after naming three networks. Which two is unclear, so no claim was added.
"""
open(p,'w').write(s)
E
python "$TMPDIR/e.py" && python tools/claims_check.py claims/washington-2024.yaml paper/*.txt; grep -n -i -E "rather|—" claims/washington-2024.yaml; git status --short; git diff --stat
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/washington-2024.yaml')); ids=[c['id'] for c in d['claims']]
print(len(ids),len(set(ids)),[x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids], all(isinstance(x,str) for x in d['checks'][0]['changes']))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/washington-2024.yaml: 40 claims, 39 quotes, 24 statistical values, 0 problems`. The file had 38 claims and I added two.

**Ready:** yes, `ready: true` is recorded in the check entry. Nothing was committed, and I did not look at the dataset.

I rendered the supplement's figures with PyMuPDF, installed in the temp directory only.

## Changes by claim
- **Header:**
  - Figures S9 and S11 share an identical left non-cortical panel, so label reading I-a no longer uses it.
  - The seed procedure's source, Grandjean et al. (2020), is now named.
  - The bats listed for the three extra jack-knife networks are the ones left out of those runs, not the ones needed.
  - The text's list of networks covering cingulate cortex disagrees with the supplement's bars, and this is now noted.
- **`fig2a-fifteen-networks`:** removed a rule the paper does not give, that each peak must lie in the region naming its network.
- **`fig2b-dmln-node-overlap`:** the last clause of the statement now gives the authors' inference as they word it.
- **`results-hippocampus-most-networks`:** a tie no longer counts, because the paper says "more".
- **`results-cingulate-most-cortical`:** which networks are counted is shown but does not decide.
- **`figs24-seed-occipital-control`:** added the overlap ROI, which the paper's sentence covers.
- **`figs29-jackknife-eight-connections`:** the statement now includes SC-CG-Hpc, and the criterion says where the eight pairs are listed.
- **`figs31-noise-deactivates-auditory-cortex`:** the baseline was called open. The bars for Bats 1 to 3 show it is the time point at onset. The echolocation claim uses the same measure.
- **`figs33-epi-noise-below-hearing`:** now tests the highest peak (2.6 kHz), since weaker peaks lie above 3 kHz.
- **Added `fig3-icsc-bghpclac-connectivity`:** Z = 0.2305, P = 0.0012, survives FDR.
- **Added `tables3-acc-lapc-survives-fdr`:** ACC with LAPC alone survives FDR in every jack-knife run.

The inferred t test and FDR procedure hold up: they reproduce all 37 P-values in the Figure S19 table to within rounding, and the 16 starred pairs.

## Still open
- Main Figures 1 to 4 were not supplied as images, so `fig4d-networks-overlap-deactivation` rests on the text and legend.
- The paper does not give several method details, so the criteria list readings for them:
  - the map and penetrance thresholds
  - the rule for a network "emerging"
  - the individual seed Z
  - the block-design group model and cluster-forming threshold
- Grandjean et al. (2020) was not supplied, so the seed readings could not be checked against it.
- The bilaterality measure and the bounds for partial reproduction are the file's own choices.
- Results, paragraph 12, says the peaks of "these two components" lie in sound-responsive parietal regions, after naming three networks. Which two is unclear, so I added no claim.

## End of run

48 turns, 4 minutes, $2.01 at API prices, result: success.
