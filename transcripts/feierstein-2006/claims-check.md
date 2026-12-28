# feierstein-2006 · claims-check · run 51055519977

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; for f in paper/*.txt; do wc $f; python tools/claims_check.py claims/feierstein-2006.yaml $f; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/feierstein-2006.yaml"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Claims for Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, on CRCNS ofc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
4	# only its description on crcns.org (paper/ofc-1.data-description.txt) was read.
5	#
6	# Text read: the version of record with its Supplemental Data (16 pages, Figures S1 to S5), as a
7	# text extraction of the PDFs. The extraction garbles some symbols ("+/-" prints as "6", a minus
8	# sign as "2", chi as "c", micrometres as "mm"); they were read from the PDF or from context, and
9	# quotes are cut around them. Figures 1, 3 to 9, S1 and S4 were also read from the rendered PDF.
10	# A value read off a figure is said to be so where it is used.
11	#
12	# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
13	#
14	# Data the paper used. Five male Long-Evans rats, tetrode drives (six tetrodes) in left
15	# orbitofrontal cortex (VLO, LO and AI), 7 to 22 recording sessions per rat, 62 to 452 trials per
16	# session. 598 well isolated single units (at least 100 spikes, less than 0.5% refractory
17	# violations, isolation distance of 20 or more), of which 544 wide-spiking units (spike width of
18	# 260 microseconds or more) are analysed.
19	# Task: the rat pokes into a central odor port, an odor comes on after 0.2 to 0.5 s, the rat
20	# leaves the port and goes to the left or right goal port, 57 mm away. Water comes 0.2 to 0.5 s
[... 813 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "Reader",
 "path": "docs/protocol.md",
 "output_mode": "content",
 "-A": 90
}
```

```
15:  it against the paper. Readers never see the dataset's data.
16-- The **author** tests the claims on the dataset. It reads the paper to
17-  understand the claims, but the claims file binds it: it cannot change a
18-  claim's statement, expected values or criterion. A method detail the file
19-  lacks it takes from the paper, citing the passage, and it asks a reader
20-  only when it believes the file misreads the paper.
21-- The **verifier** checks the author's work and must not be the author.
22-
23-So every claim, the values it must match and how it is judged are fixed from
24-the paper before anyone analyses the data, and every method the analysis uses
25-comes from the paper. Where the paper leaves a method open, the choice made is
26-stated as an assumption, and the outcome is marked as resting on it.
27-
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29-workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30-write the claims file. The other runs are made with the
31-[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32-`author`, `author-answers` when a reader answered a question on the claims
33-file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34-when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 160,235p docs/protocol.md; ls paper; cat paper/ofc-1.data-description.txt; grep -l "checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,700p paper/10.1016-j.neuron.2006.06.032.txt
```

**Agent calls Bash**

```bash
sed -n 700,1130p paper/10.1016-j.neuron.2006.06.032.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1130,1871p paper/10.1016-j.neuron.2006.06.032.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 38,330p paper/10.1016-j.neuron.2006.06.032.txt
```

**Agent calls Bash**

```bash
sed -n 330,700p paper/10.1016-j.neuron.2006.06.032.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 133,162p docs/protocol.md; cd $TMPDIR; python -c "
import fitz
d=fitz.open('$OLDPWD/paper/10.1016-j.neuron.2006.06.032.pdf')
for i in range(1,8): d[i].get_pixmap(dpi=130).save(f'p{i+1}.png')
s=fitz.open('$OLDPWD/paper/10.1016-j.neuron.2006.06.032.supp.pdf')
for i in (10,13): s[i].get_pixmap(dpi=110).save(f's{i+1}.png')
"; which pdftoppm; pwd; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2006.06.032.pdf",
 "pages": "2-8"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2006.06.032.supp.pdf",
 "pages": "11-15"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs convert magick pdftocairo; python -c "import pypdfium2" ; python -c "import pdfplumber"; python -c "import pypdf"; ls papers/datasets/feierstein* ; cat papers/datasets/feierstein-2006.yaml
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
papers/datasets/feierstein-2006.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuron.2006.06.032
title: Representation of Spatial Goals in Rat Orbitofrontal Cortex
datasets:
- archive: crcns
  id: ofc-1
[... 1 more lines not kept]
```

**Agent**

No PDF renderer is installed, so I'll try to install one in the temp directory to read the figures.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v && pip install --target $TMPDIR/v pymupdf 2>&1 | tail -2; R=$PWD; PYTHONPATH=$TMPDIR/v python -c "
import fitz,os
t=os.environ['TMPDIR']
d=fitz.open('$R/paper/10.1016-j.neuron.2006.06.032.pdf')
for i in range(1,8): d[i].get_pixmap(dpi=150).save(f'{t}/p{i+1}.png')
s=fitz.open('$R/paper/10.1016-j.neuron.2006.06.032.supp.pdf')
for i in (10,13): s[i].get_pixmap(dpi=120).save(f'{t}/s{i+1}.png')
"; ls $TMPDIR/*.png; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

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

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s14.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
R=$PWD; PYTHONPATH=$TMPDIR/v python -W ignore -c "
import pymupdf as f,os
t=os.environ['TMPDIR']
d=f.open('$R/paper/10.1016-j.neuron.2006.06.032.pdf')
def c(p,r,n):
    k=72/150; d[p].get_pixmap(dpi=600,clip=f.Rect(*[x*k for x in r])).save(f'{t}/{n}.png')
c(4,(595,480,770,700),'c4'); c(5,(840,590,1020,800),'c6'); c(6,(390,170,580,385),'c7')
s=f.open('$R/paper/10.1016-j.neuron.2006.06.032.supp.pdf')
s[11].get_pixmap(dpi=120).save(f'{t}/s12.png')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s12.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/feierstein-2006.yaml'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""# - The narrow-spiking units can be""","""# - BLOCKS. Multiple-odor sessions began with a block of only two odors. The paper does not say
#   whether tests over left and right odors, or among the odors of one side, use the whole session or
#   only the trials after that block. The trial counts of Figures S2 and 9A, larger for the first pair
#   of odors, fit the whole session. Readings: (a) the whole session; (b) only the trials after it.
# - The narrow-spiking units can be""")
r("""  criterion: Units counted per tetrode and session. The paper does not say whether tetrodes with no
    unit enter the mean,""","""  criterion: Units counted per tetrode and session, as electrodes were moved each recording day to
    sample new cells (Surgery and Recordings). The paper does not say whether tetrodes with no unit
    enter the mean,""")
r("""0.5 and 0.6 s; Figure S3 legend). The paper does not name the test. Reproduced when left and
    right volumes do not differ at any opening time; the size of the difference is given.""","""0.5 and 0.6 s; Figure S3 legend). The paper does not name the test, so the test used is a
    deviation to record; the figure shows means with bars of 1 SD over the three repeats. Reproduced
    when left and right volumes do not differ at any opening time; the size of the difference is
    given.""")
r("""both are run. Trial types with fewer than ten trials are
    left out. Reproduced""","""both are run. The minimum of ten trials is
    stated for selectivity (Selectivity Analysis) and not for modulation, so trial types with fewer
    are (i) left out or (ii) kept; both are run. Reproduced""")
r("In Figure S1B each histogram peaks at a ratio of 1. The","In Figure S1B each histogram peaks at or next to a ratio of 1. The")
r("only is open, as are TRIALS and a continuity","only is open, as are TRIALS, BLOCKS and a continuity")
r("Open details are TRIALS, and whether a unit counts","Open details are TRIALS, BLOCKS, and whether a unit counts")
r("epoch; (b) all units of those sessions with ten trials per odor. Also open are whether either","epoch; (b) all units of those sessions with ten trials per odor. Also open are BLOCKS, whether either")
a="source: Results, Encoding of Choice Direction and Goal Location, paragraph "
r(a+"6; Figure 6D",a+"5; Figure 6D")
r(a+"7; Figure 7A",a+"6; Figure 7A")
r(a+"7; Figure 7B",a+"6; Figure 7B")
r("""R2 is one less the squared prediction error over the variance of the held-out
    rates.""","""R2 is one less the squared prediction error over the variance of the held-out
    rates, a standard choice, as the paper says only that it is computed from the prediction error.""")
r("The units are those named above the panels of Figure S4, a rat, a date and a tetrode and\n    cluster number.","The units are those named above the panels of Figure S4. The paper does not explain the\n    names; they are read as a rat, a date, and a tetrode and cluster number.")
r("""at least ten correct and ten error trials, the paper's general rule; (b) of these, the
    units modulated in the outcome epoch (epoch-modulation), since the sentence speaks of "responsive
    cells".""","""at least ten correct and ten error trials, the paper's general rule; (b) of these, the
    units modulated in one or more epochs (epoch-modulation), since the sentence speaks of "responsive
    cells". Units modulated in the outcome epoch alone cannot be meant, as 75% of 544 is about 408,
    fewer than 463, while 87% is about 473.""")
r("""  depends_on:
  - fig8b-outcome-selective
  expected:
    quantity: mean outcome""","""  depends_on:
  - fig8b-outcome-selective
  expected:
    quantity: mean outcome""")
r("""  source: Results, Outcome Representations, paragraph 1; Figure 8B
  quote: many responsive cells were selective for the type of outcome (29%, or 133/463 cells during a 500
    ms epoch following water delivery or its expected delivery)
""","""  source: Results, Outcome Representations, paragraph 1; Figure 8B
  quote: many responsive cells were selective for the type of outcome (29%, or 133/463 cells during a 500
    ms epoch following water delivery or its expected delivery)
  depends_on:
  - epoch-modulation
""")
# example cells
r("""    on correct and error trials (4A), the direction of movement in both phases (4D), the goal port
    (5A), the omission of reward (8A), and the port and outcome together (9A).
  source: Figures 3A, 4A, 4D, 5A, 8A and 9A
  inferred: One statement for six example""","""    on correct and error trials (4A), the direction of movement in both phases (4D), the direction
    whichever of a side's odors was given (S2), the goal port (5A), the omission of reward (8A), and
    the port and outcome together (9A).
  source: Figures 3A, 4A, 4D, 5A, 8A, 9A and S2
  inferred: One statement for seven example""")
r("""4D (95 right and 86 left
    choices), 5A""","""4D (95 right and 86 left
    choices; 61 right and 57 left return movements), S2 (69, 17, 79 and 16 correct and 3, 20, 6 and 17
    error for odors 1 to 4), 5A""")
r("""for six odors). In a session""","""for six odors). The legend of 4D says correct and error trials are included, but its 95 right and 86
    left are also the correct trials of 5A, so for 4D the counts are sought (a) over all choices and (b)
    over correct choices. In a session""")
r("right for 4A and left for 4D,\n    with","right for 4A, left for 4D and S2, 4D\n    with")
r("Reproduced when all six are found;\n    partially reproduced when one to five are.","For S2 the odors of a side must also not\n    differ in the response epoch (multiodor-within-category-left-right), tested where both have ten\n    trials. Reproduced when all seven are found; partially reproduced when one to six are.")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, multiodor-category-selective, multiodor-within-category-stimulus, multiodor-within-category-left-right. Added the open detail BLOCKS. The paper does not say whether the opening two-odor block of a multiple-odor session enters these tests; the trial counts in Figures S2 and 9A fit the whole session.
  - tetrode-yield. The count per tetrode and session was given without a source; the daily electrode moves (Surgery and Recordings) are now cited for it.
  - figs3-equal-water. The criterion now says that the choice of test is a deviation, as the paper names none, and what Figure S3 shows (bars of 1 SD).
  - epoch-modulation. The minimum of ten trials was applied as if the paper stated it for modulation; it is stated only for selectivity (Selectivity Analysis). Leaving out and keeping smaller trial types are now two readings.
  - figs1-balanced-rate-changes. "Peaks at a ratio of 1" is now "at or next to", as the outcome histogram of Figure S1B has two equal top bins at and just below 1.
  - fig6d-same-sign-both-directions, fig7a-no-correlation-with-bias, fig7bc-current-choice-only. Paragraph numbers corrected to 5, 6 and 6. The sentence on Figure 6D continues paragraph 5 across the page break (no indent in the PDF).
  - fig7bc-current-choice-only. The formula for R2 is now marked as a standard choice; the supplement says only that R2 is computed from the prediction error.
  - figs4ab-example-cells. The reading of the unit names as rat, date, tetrode and cluster is now marked as a reading; the paper does not explain them.
  - fig8b-outcome-selective. Reading (b) of the denominator was units modulated in the outcome epoch, at most about 408 of 544 (75%), which cannot give the paper's 463. Replaced by units modulated in one or more epochs (87%, about 473). Added depends_on epoch-modulation, which this reading uses.
  - example-cells. Added the example of Figure S2, which the Results cite and no claim covered, and the return-movement counts of Figure 4D. The 95 and 86 trials of Figure 4D equal the correct trials of Figure 5A although its legend says error trials are included, so both ways of counting are named.
  - Open. The denominator of 463 (fig8b-outcome-selective), the 39 and 36 units (multiodor-within-category-left-right) and the 40 against 36 jointly selective units (Figure 9B) are not explained in the paper; the criteria name readings.
  - Open. The text gives 8 of 221 units whose best model includes past choices, but Figure 7B shows about 18; the claim keeps the number of the text.
  - Open. The window of the return movement (fig4d-direction-during-return), the 250 ms windows of epoch-modulation and the SEM of the cross-validated R2 are not defined in the paper; the criteria name readings.
  - Open. The expected values of fig4c-direction-not-odor and fig6d-same-sign-both-directions are counts of points read off the figures, where points overlap; the check read the same one exception in each panel.
  - Open. The bounds of figs1-balanced-rate-changes (40% to 60%) and choice-history-no-drift (white-noise band, half of the sessions) are the file's own, as the paper gives none; both criteria say so.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/feierstein-2006.yaml paper/10.1016-j.neuron.2006.06.032.txt
grep -n -i "rather\|—" claims/feierstein-2006.yaml; awk 'length>112 && !/^  - /' claims/feierstein-2006.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/feierstein-2006.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),d['checks'][0]['date'],len(d['claims']))
print(d['claims'][-1]['criterion'])"; ls tools; git status --short | grep claims; git diff --stat -- claims; rm -rf $TMPDIR/v $TMPDIR/*.png $TMPDIR/e.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The cleanup `rm` got the whole command blocked, so nothing ran. I'll run the edit without it; the temp files can stay.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/feierstein-2006.yaml'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""# - The narrow-spiking units can be""","""# - BLOCKS. Multiple-odor sessions began with a block of only two odors. The paper does not say
#   whether tests over left and right odors, or among the odors of one side, use the whole session or
#   only the trials after that block. The trial counts of Figures S2 and 9A, larger for the first pair
#   of odors, fit the whole session. Readings: (a) the whole session; (b) only the trials after it.
# - The narrow-spiking units can be""")
r("""  criterion: Units counted per tetrode and session. The paper does not say whether tetrodes with no
    unit enter the mean,""","""  criterion: Units counted per tetrode and session, as electrodes were moved each recording day to
    sample new cells (Surgery and Recordings). The paper does not say whether tetrodes with no unit
    enter the mean,""")
r("""0.5 and 0.6 s; Figure S3 legend). The paper does not name the test. Reproduced when left and
    right volumes do not differ at any opening time; the size of the difference is given.""","""0.5 and 0.6 s; Figure S3 legend). The paper does not name the test, so the test used is a
    deviation to record; the figure shows means with bars of 1 SD over the three repeats. Reproduced
    when left and right volumes do not differ at any opening time; the size of the difference is
    given.""")
r("""both are run. Trial types with fewer than ten trials are
    left out. Reproduced""","""both are run. The minimum of ten trials is
    stated for selectivity (Selectivity Analysis) and not for modulation, so trial types with fewer
    are (i) left out or (ii) kept; both are run. Reproduced""")
r("In Figure S1B each histogram peaks at a ratio of 1. The","In Figure S1B each histogram peaks at or next to a ratio of 1. The")
r("only is open, as are TRIALS and a continuity","only is open, as are TRIALS, BLOCKS and a continuity")
r("Open details are TRIALS, and whether a unit counts","Open details are TRIALS, BLOCKS, and whether a unit counts")
r("epoch; (b) all units of those sessions with ten trials per odor. Also open are whether either","epoch; (b) all units of those sessions with ten trials per odor. Also open are BLOCKS, whether either")
a="source: Results, Encoding of Choice Direction and Goal Location, paragraph "
r(a+"6; Figure 6D",a+"5; Figure 6D")
r(a+"7; Figure 7A",a+"6; Figure 7A")
r(a+"7; Figure 7B",a+"6; Figure 7B")
r("""R2 is one less the squared prediction error over the variance of the held-out
    rates.""","""R2 is one less the squared prediction error over the variance of the held-out
    rates, a standard choice, as the paper says only that it is computed from the prediction error.""")
r("The units are those named above the panels of Figure S4, a rat, a date and a tetrode and\n    cluster number.","The units are those named above the panels of Figure S4. The paper does not explain the\n    names; they are read as a rat, a date, and a tetrode and cluster number.")
r("""at least ten correct and ten error trials, the paper's general rule; (b) of these, the
    units modulated in the outcome epoch (epoch-modulation), since the sentence speaks of "responsive
    cells".""","""at least ten correct and ten error trials, the paper's general rule; (b) of these, the
    units modulated in one or more epochs (epoch-modulation), since the sentence speaks of "responsive
    cells". Units modulated in the outcome epoch alone cannot be meant, as 75% of 544 is about 408,
    fewer than 463, while 87% is about 473.""")
r("""    ms epoch following water delivery or its expected delivery)
""","""    ms epoch following water delivery or its expected delivery)
  depends_on:
  - epoch-modulation
""")
r("""    on correct and error trials (4A), the direction of movement in both phases (4D), the goal port
    (5A), the omission of reward (8A), and the port and outcome together (9A).
  source: Figures 3A, 4A, 4D, 5A, 8A and 9A
  inferred: One statement for six example""","""    on correct and error trials (4A), the direction of movement in both phases (4D), the direction
    whichever of a side's odors was given (S2), the goal port (5A), the omission of reward (8A), and
    the port and outcome together (9A).
  source: Figures 3A, 4A, 4D, 5A, 8A, 9A and S2
  inferred: One statement for seven example""")
r("""4D (95 right and 86 left
    choices), 5A""","""4D (95 right and 86 left
    choices; 61 right and 57 left return movements), S2 (69, 17, 79 and 16 correct and 3, 20, 6 and 17
    error for odors 1 to 4), 5A""")
r("""for six odors). In a session""","""for six odors). The legend of 4D says correct and error trials are included, but its 95 right and 86
    left are also the correct trials of 5A, so for 4D the counts are sought (a) over all choices and (b)
    over correct choices. In a session""")
r("right for 4A and left for 4D,\n    with","right for 4A, left for 4D and S2, 4D\n    with")
r("Reproduced when all six are found;\n    partially reproduced when one to five are.","For S2 the odors of a side must also not\n    differ in the response epoch (multiodor-within-category-left-right), tested where both have ten\n    trials. Reproduced when all seven are found; partially reproduced when one to six are.")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, multiodor-category-selective, multiodor-within-category-stimulus, multiodor-within-category-left-right. Added the open detail BLOCKS. The paper does not say whether the opening two-odor block of a multiple-odor session enters these tests; the trial counts in Figures S2 and 9A fit the whole session.
  - tetrode-yield. The count per tetrode and session was given without a source; the daily electrode moves (Surgery and Recordings) are now cited for it.
  - figs3-equal-water. The criterion now says that the choice of test is a deviation, as the paper names none, and what Figure S3 shows (bars of 1 SD).
  - epoch-modulation. The minimum of ten trials was applied as if the paper stated it for modulation; it is stated only for selectivity (Selectivity Analysis). Leaving out and keeping smaller trial types are now two readings.
  - figs1-balanced-rate-changes. "Peaks at a ratio of 1" is now "at or next to", as the outcome histogram of Figure S1B has two about equal top bins at and just below 1.
  - fig6d-same-sign-both-directions, fig7a-no-correlation-with-bias, fig7bc-current-choice-only. Paragraph numbers corrected to 5, 6 and 6. The sentence on Figure 6D continues paragraph 5 across the page break (no indent in the PDF).
  - fig7bc-current-choice-only. The formula for R2 is now marked as a standard choice; the supplement says only that R2 is computed from the prediction error.
  - figs4ab-example-cells. The reading of the unit names as rat, date, tetrode and cluster is now marked as a reading; the paper does not explain them.
  - fig8b-outcome-selective. Reading (b) of the denominator was units modulated in the outcome epoch, at most about 408 of 544 (75%), which cannot give the paper's 463. Replaced by units modulated in one or more epochs (87%, about 473). Added depends_on epoch-modulation, which this reading uses.
  - example-cells. Added the example of Figure S2, which the Results cite and no claim covered, and the return-movement counts of Figure 4D. The 95 and 86 trials of Figure 4D equal the correct trials of Figure 5A although its legend says error trials are included, so both ways of counting are named.
  - Open. The denominator of 463 (fig8b-outcome-selective), the 39 and 36 units (multiodor-within-category-left-right) and the 40 against 36 jointly selective units (Figure 9B) are not explained in the paper; the criteria name readings.
  - Open. The text gives 8 of 221 units whose best model includes past choices, but Figure 7B shows about 18; the claim keeps the number of the text.
  - Open. The window of the return movement (fig4d-direction-during-return), the 250 ms windows of epoch-modulation and the SEM of the cross-validated R2 are not defined in the paper; the criteria name readings.
  - Open. The expected values of fig4c-direction-not-odor and fig6d-same-sign-both-directions are counts of points read off the figures, where points overlap; the check read the same one exception in each panel.
  - Open. The bounds of figs1-balanced-rate-changes (40% to 60%) and choice-history-no-drift (white-noise band, half of the sessions) are the file's own, as the paper gives none; both criteria say so.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/feierstein-2006.yaml paper/10.1016-j.neuron.2006.06.032.txt
grep -n -i "rather\|—" claims/feierstein-2006.yaml; awk 'length>112 && !/^  - /' claims/feierstein-2006.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/feierstein-2006.yaml'));print(all(isinstance(c,str) for c in d['checks'][0]['changes']),d['checks'][0]['date'],len(d['claims']))
print(d['claims'][-1]['criterion'])"; git diff --stat -- claims
```

Result: not kept, because it reads the paper's text.

**Agent**

The claims file for `feierstein-2006` is ready for an attempt (`ready: true`), after corrections to 13 of its 39 claims.

**Checker:** `claims/feierstein-2006.yaml: 39 claims, 38 quotes, 1 statistical values, 0 problems`, both before and after my edits. I also read Figures 1, 3 to 9, S1, S2 and S4 from the rendered PDF.

**Changes**
- **`fig8b-outcome-selective`**: one reading of the denominator was impossible. Units modulated in the outcome epoch number at most about 408, fewer than the paper's 463. It is now units modulated in any epoch (about 473). I added the dependency on `epoch-modulation`.
- **`epoch-modulation`**: the ten-trial minimum was applied as if the paper stated it here, but the paper states it only for selectivity. Leaving out or keeping smaller trial types are now two readings.
- **Three multiple-odor claims (`multiodor-*`) and the header**: added an open detail, BLOCKS. The paper does not say whether the opening two-odor block enters these tests.
- **`fig6d-same-sign-both-directions`, `fig7a-no-correlation-with-bias`, `fig7bc-current-choice-only`**: paragraph numbers corrected to 5, 6 and 6.
- **`example-cells`**: added the Figure S2 neuron, which no claim covered, and the return-movement counts of Figure 4D. Figure 4D's 95 and 86 trials match Figure 5A's correct trials, although its legend says errors are included, so both counts are named.
- **`fig7bc-current-choice-only`, `figs4ab-example-cells`, `figs3-equal-water`**: the R2 formula, the reading of the unit names and the choice of test are now marked as not given by the paper.
- **`tetrode-yield`, `figs1-balanced-rate-changes`**: a source added for counting per session, and the description of the Figure S1B peaks corrected.

No expected value, tolerance, quote or claim id changed. The main findings all have claims, and none comes from outside the paper.

**Still open (recorded under `checks`)**
- The paper does not explain the 463 denominator, the 39 and 36 multiple-odor units, or why 40 units are jointly selective in one sentence and 36 in the next.
- The text gives 8 of 221 units whose best model includes past choices, but Figure 7B shows about 18. The claim keeps the text's number.
- The return-movement window, the position of the 250 ms windows and the SEM of the cross-validated R2 are undefined. The criteria name readings.
- The expected values for Figures 4C and 6D are counts of overlapping points read off the plots.
- The bounds for "roughly balanced" and "very little drift" are the file's own, and are marked so.

The temporary files (page images, a PDF library and my edit script) are still in `$TMPDIR`, because the cleanup command was blocked. Nothing was committed or pushed.

## End of run

30 turns, 3 minutes, $1.51 at API prices, result: success.
