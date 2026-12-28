# farrokhi-2020 · claims-check · run 51080405864

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims; wc paper/*.txt; cat claims/farrokhi-2020.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/farrokhi-2020.yaml "$f"; done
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
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/36c6ceee-8c2b-4ff1-bab9-a0662a777911/tool-results/bk2d8671f.txt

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
ls paper; wc paper/*.txt claims/farrokhi-2020.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/farrokhi-2020.yaml "$f"; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/farrokhi-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Farrokhi & Erfanian (2020), J. Neural Eng. 17 026042, on CRCNS mc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; its
4	# published description was read only to know which experiments it holds.
5	#
6	# TEXT READ. The full text under paper/ (main text, Methods, all 15 figures). Its header calls it the
7	# version of record, but every page is stamped "AUTHOR SUBMITTED MANUSCRIPT - JNE-103206.R2", so it is
8	# the revised manuscript and page numbers below are its own. The paper cites no supplement and links no
9	# code ("customized algorithms written in MATLAB", Results, paragraph 1). Figures 1 to 15 were
10	# read from the PDF where the text loses their content.
11	#
12	# DATA THE PAPER USED (sections 2.1 to 2.3). One adult male rhesus macaque. A 64-channel subdural ECoG
13	# array over the RIGHT hemisphere, primary motor to frontal cortex, sampled at 1 kHz. Wrist position
14	# (X backward-forward, Y right-left, Z down-up) by motion capture at 50 Hz, z-scored within each session.
15	# Food retrieval from an experimenter at random locations, no cues.
16	#   ipsilateral     right hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
17	#   contralateral   left hand, 10 sessions of 15 min; first 10 min training, last 5 min testing
18	#   bilateral       hands alternate every 2 min, 6 sessions of 12 min; first 8 min training, last 4 testing
19	#
20	# COMMON METHOD, cited in the criteria as D1 to D8. All from the paper.
[... 655 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "### |Reader|claims file",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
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
202:understand the claims, their data and their figures. The claims file still
204:criterion. A method detail the claims file lacks is taken from the paper
215:### 1. Establish what can be tested
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 160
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
[... 140 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ab848b.txt",
 "limit": 900,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ab848b.txt",
 "offset": 900,
 "limit": 1500,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/mc-1.data-description.txt; which pdftoppm; python -c "import fitz; print(fitz.__doc__)"; grep -n -A14 "^  checks:\|^checks:" claims/adams-2017.yaml claims/tanmy-2026.yaml claims/teng-2026.yaml | cut -c1-400
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ab848b.txt",
 "offset": 2391,
 "limit": 420
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ab848b.pdf",
 "pages": "5-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftoppm mutool gs convert; python -c "import pypdf" ; python -c "import pypdfium2"; pip list 2>/dev/null | grep -i -E "pdf|pillow|numpy"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdfium2
ModuleNotFoundError: No module named 'pypdfium2'
```

**Agent**

The PDF can't be rendered with what is installed. I'll try a renderer in the temp directory, because several criteria rest on readings of the figures.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/lib $TMPDIR/out; pip install --quiet --target $TMPDIR/lib pymupdf 2>&1 | tail -3; cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf
d=pymupdf.open(sys.argv[2])
for p in (5,13,14,15,16,17,18,19,20,21,22,23,24): d[p-1].get_pixmap(dpi=130).save(f"{sys.argv[3]}/p{p}.png")
E
python -I $TMPDIR/r.py $TMPDIR/lib paper/10.1088-1741-2552-ab848b.pdf $TMPDIR/out; ls $TMPDIR/out; echo $TMPDIR; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p14.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p15.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p17.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p18.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p21.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p22.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p23.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p24.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p19.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pymupdf
d=pymupdf.open(sys.argv[2]); o=sys.argv[3]
R=pymupdf.Rect
s=72/130
d[4].get_pixmap(dpi=500,clip=R(410*s,150*s,610*s,470*s)).save(o+"/z1.png")
d[5].get_pixmap(dpi=130).save(o+"/p6.png")
d[8].get_pixmap(dpi=180).save(o+"/p9.png")
d[11].get_pixmap(dpi=110).save(o+"/p12.png")
E
python -I $TMPDIR/r2.py $TMPDIR/lib paper/10.1088-1741-2552-ab848b.pdf $TMPDIR/out; grep -n -A3 "^\[7[1567]\]" paper/10*.txt; grep -n "rather\|—" claims/farrokhi-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/z1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/p12.png"
}
```

Result: no output.

**Agent**

The figure readings hold up: electrode regions, median bands, bar heights and reach times. I'm now applying the corrections I can show from the paper.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/farrokhi-2020.yaml'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
r('("customized algorithms written in MATLAB", Results, paragraph 1)','("customized algorithms written in MATLAB", Results, paragraph 2)')
r('# D8 Tests (Results, paragraph 1).','# D8 Tests (Results, paragraph 2).')
r('0.14 (4.2), of its NRMS 0.04 and 0.03.\n','''0.14 (4.2), of its NRMS 0.04 and 0.03.
# LDA+PLS against PLS and PCA is given p < 0.001 overall in 4.2, but p < 0.01 for the left hand's r in 3.5.2
# and p < 0.01 in the Abstract. The state-based method against both others in bilateral movement is given
# p < 0.01 in 4.1, but p < 0.05 for NRMS in 3.5.2. The bounds of 3.5.2 are the ones recorded. Section 3.1
# calls the ipsilateral and contralateral information maps different in theta-alpha and gamma1; 4.4 says
# the informative sites differ between states of movement in delta, theta-alpha, beta and gamma1.
''')
r('hand trajectory is highest above the\n    principal sulcus','hand trajectory is higher than elsewhere above the\n    principal sulcus')
r('''measure is given. "Different" is read against the delta and beta bands, whose maps the paper does not
    call different, as (a) in shape,''','''measure is given, so one is fixed here. "Different" is read against other bands, which are (i) delta and
    beta, as 3.1 names only theta-alpha and gamma1, or (ii) gamma2, gamma3 and hfECoG, as 4.4 says the
    informative sites differ between states of movement in all four lower bands while in these three the
    information is spread over all electrodes. The measure is (a) in shape,''')
r('or (b) in level, the mean absolute','or (b) in level, a larger mean absolute')
r('''the band's mean is larger. Under a reading the claim holds when both theta-alpha and gamma1 differ
    more than both delta and beta.''','''the band's mean. Under a reading the claim holds when both theta-alpha and gamma1 differ
    more than every band they are read against. Both measures are reported for all seven bands.''')
r('''  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4
  quote: the spatial distributions''','''  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4; Discussion, 4.4
  quote: the spatial distributions''')
r('''are not given; readings are (a) training and (b) testing samples, in all 6 sessions. The paper judges by''','''are not given; readings are (a) training and (b) testing samples, in all 6 sessions. Whether u is
    normalised here is open too, as the points of Figure 6(a) centre near 3.4 and 3.1, not zero; readings
    are (i) z-scored as in D1 and (ii) log power before the z-score. The paper judges by''')
r('''No test is given, so the session values are
    compared with zero by a Wilcoxon signed-rank test at p < 0.05 (a standard choice). Reproduced when''','''No test is given for
    this finding, so the sessions' movement means are compared with their idle means by the paper's
    two-sample test, the Wilcoxon rank-sum test at p < 0.05 (D8); a signed-rank test on the differences,
    which the paper does not name, is shown as a variant only. "Strong" is judged in fig7-weak-ers-delta,
    where the sizes are compared. Reproduced when''')
r('''significant (signed-rank over sessions, p < 0.05) for''','''significant (rank-sum test as in fig7-erd-theta-alpha-beta, p < 0.05) for''')
r('''reproduced when for at least four of the eight.''','''reproduced when for at least four of the eight. "Strong" has no measure in the paper; the notes give each
    change beside the "weak" one of the delta band.''')
r('''    in some of the bands only. The notes say whether p < 0.001 is reached.''','''    in some of the bands only. The paper prints p < 0.001 once, at the end of the sentence on high and low
    bands, and it is read as covering both. The notes say whether it is reached.''')
# fig 9a
r('''and 0.20 in X, Y and Z, and lowers NRMS by 0.02, 0.03 and 0.03.
  source''','''and 0.20 in X, Y and Z (to 0.71, 0.72 and 0.75), and lowers NRMS by 0.02, 0.03 and 0.03 (to 0.10, 0.12
    and 0.12).
  source''')
def q(l): return ''.join(f'  - {{quantity: "{n}", value: {v:.2f}, tolerance: {max(.01,round(v*.1,4)):g}}}\n' for n,v in l)
D='XYZ'
def s(pre,v): return [(f'{pre}, {d}',x) for d,x in zip(D,v)]
r('''value: 0.03, tolerance: 0.01}
  criterion: The session is not named. It is to be''','''value: 0.03, tolerance: 0.01}
'''+q(s('state-based r',(.71,.72,.75))+s('PLSR r',(.52,.53,.55))+s('state-based NRMS',(.10,.12,.12))+s('PLSR NRMS',(.12,.15,.15)))+'''  criterion: The gains are in the text and the values they come from are printed over the traces of Figure
    9(a). The session is not named. It is to be''')
r('Reproduced when all six values are within tolerance;\n    partially reproduced when the state-based method is better on all six but sizes differ.','Reproduced when all 18 values are within tolerance;\n    partially reproduced when the state-based method is better on all six comparisons but sizes differ.')
r('''value: 0.06, tolerance: 0.01}
  criterion: As fig9a''','''value: 0.06, tolerance: 0.01}
'''+q(s('state-based NRMS',(.09,.09,.10))+s('PLSR NRMS',(.12,.12,.16)))+'''  criterion: The NRMS values are printed over the traces of Figure 9(b). As fig9a''')
r('Reproduced when all nine values','Reproduced when all 15 values')
r('and lowers NRMS by 0.03, 0.03 and 0.06.','and lowers NRMS by 0.03, 0.03 and 0.06 (to 0.09,\n    0.09 and 0.10).')
# fig 13
r('0.12 and 0.10 in X, Y and Z, and the left hand with 0.16, 0.12 and 0.11.','0.12 and 0.10 and r of 0.66, 0.73 and 0.78 in X, Y and Z, and the left hand with NRMS of 0.16, 0.12 and\n    0.11 and r of 0.58, 0.78 and 0.85.')
r('''"NRMS, left hand, Z", value: 0.11, tolerance: 0.011}
  criterion: The session''','''"NRMS, left hand, Z", value: 0.11, tolerance: 0.011}
'''+q(s('r, right hand',(.66,.73,.78))+s('r, left hand',(.58,.78,.85)))+'''  criterion: The r values are printed over the traces of Figure 13. The session''')
r('Decoder D3 and D4, NRMS of D7, O1 to O4\n','Decoder D3 and D4, r and NRMS of D7, O1 to O4\n')
r('''Reproduced when all six values are within
    tolerance; partially reproduced when at least three are.
- id: fig11c''','''Reproduced when all twelve values are
    within tolerance; partially reproduced when at least six are.
- id: fig11c''')
r('''The state-based method performs significantly better than PLSR and Kalman filtering during
    unilateral movements, in NRMS error as in r.''','''The state-based method decodes significantly better than PLSR and Kalman filtering during
    unilateral movements.''')
r('The sentence follows both the r and the NRMS averages;','The paper does not name the measure. The sentence follows both the r and the NRMS averages;')
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, TEXT READ and D8. The MATLAB sentence and the statistical tests were cited to Results, paragraph 1; they are in paragraph 2 (page 12).
  - Header, inconsistencies. Added the differing p bounds for LDA+PLS against PLS and PCA (Abstract, 3.5.2, 4.2) and for the bilateral comparison of methods (3.5.2, 4.1), and the difference between 3.1 and 4.4 on which information maps differ.
  - fig4-informative-sites-low-bands, statement. "Highest" said more than the paper's "more informative regions", and more than the criterion tests; now "higher than elsewhere".
  - fig4-ipsi-contra-maps-differ, criterion and source. It said the paper does not call the delta and beta maps different, but Discussion 4.4 says the informative sites in delta, theta-alpha, beta and gamma1 differ for different states of movement. That sentence is removed, the contrast with delta and beta is kept as the reading of 3.1, and a contrast with gamma2, gamma3 and hfECoG is added as the reading of 4.4.
  - fig6-lda-separates-states, criterion. Whether the low-level features are normalised was not named as open; the points of Figure 6(a) are not centred on zero as z-scored features would be. Both readings are named.
  - fig7-erd-theta-alpha-beta, fig7-weak-ers-delta, fig7-ers-gamma-after-movement, criteria. The deciding test was a signed-rank test, which the paper never names; it is now the rank-sum test of Results, paragraph 2, with the signed-rank test as a variant.
  - fig7-erd-theta-alpha-beta, fig7-ers-gamma-after-movement, criteria. "Strong" is in the statements but was not addressed; the criteria now say where sizes are compared, and that the paper gives no measure.
  - fig8-contra-better-high-bands, criterion. The p < 0.001 is printed once, after the clause on low bands; the criterion now says it is read as covering both clauses.
  - fig9a-ipsi-example, statement, expected and criterion. Added the r and NRMS of both methods printed in Figure 9(a), from which the gains come (10%, at least 0.01).
  - fig9b-contra-example, statement, expected and criterion. Added the NRMS of both methods printed in Figure 9(b).
  - fig13-bilateral-example, statement, expected and criterion. Added the six r values printed in Figure 13; the partial threshold is still half of the values.
  - fig12-unilateral-nrms-improvement, statement. "In NRMS error as in r" is not in the paper, which says "decoding performance"; removed, and the criterion says the measure is not named.
  - Open, not settled. Movement labels, interval place, folds, the Kalman state, the mutual information estimator and the test behind most p-values are not in the paper and no code is linked (O1 to O8); outcomes that depend on them rest on assumptions.
  - Open, not settled. The measures and cut-offs for findings the paper judges by eye (Figures 4 to 7) are fixed in the file, not taken from the paper, and the criteria say so for Figures 4 to 6; outcomes there rest on those choices.
  - Open, not settled. The sessions of Figures 9, 10 and 13 are not named, so these claims can be judged only if the measured trajectory identifies the session.
  - Open, no claim written. Discussion 4.4 says the LDA maps separate right and left hand more distinctly than the mutual information maps; it is a remark on figures with no measure or test.
'''
open(p,'w').write(t)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/farrokhi-2020.yaml paper/10.1088-1741-2552-ab848b.txt; git diff --stat; git diff | grep '^[+-]' | head -150; grep -nw rather claims/farrokhi-2020.yaml; rm -rf $TMPDIR/lib $TMPDIR/out $TMPDIR/*.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The call was blocked because of the temp-file cleanup (`rm`) at the end, so none of it ran. I'll make the edits without any deletion and leave the temp files where they are.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/farrokhi-2020.yaml'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
r('("customized algorithms written in MATLAB", Results, paragraph 1)','("customized algorithms written in MATLAB", Results, paragraph 2)')
r('# D8 Tests (Results, paragraph 1).','# D8 Tests (Results, paragraph 2).')
r('0.14 (4.2), of its NRMS 0.04 and 0.03.\n','''0.14 (4.2), of its NRMS 0.04 and 0.03.
# LDA+PLS against PLS and PCA is given p < 0.001 overall in 4.2, but p < 0.01 for the left hand's r in 3.5.2
# and p < 0.01 in the Abstract. The state-based method against both others in bilateral movement is given
# p < 0.01 in 4.1, but p < 0.05 for NRMS in 3.5.2. The bounds of 3.5.2 are the ones recorded. Section 3.1
# calls the ipsilateral and contralateral information maps different in theta-alpha and gamma1; 4.4 says
# the informative sites differ between states of movement in delta, theta-alpha, beta and gamma1.
''')
r('hand trajectory is highest above the\n    principal sulcus','hand trajectory is higher than elsewhere above the\n    principal sulcus')
r('''measure is given. "Different" is read against the delta and beta bands, whose maps the paper does not
    call different, as (a) in shape,''','''measure is given, so one is fixed here. "Different" is read against other bands, which are (i) delta and
    beta, as 3.1 names only theta-alpha and gamma1, or (ii) gamma2, gamma3 and hfECoG, as 4.4 says the
    informative sites differ between states of movement in all four lower bands while in these three the
    information is spread over all electrodes. The measure is (a) in shape,''')
r('or (b) in level, the mean absolute','or (b) in level, a larger mean absolute')
r('''the band's mean is larger. Under a reading the claim holds when both theta-alpha and gamma1 differ
    more than both delta and beta.''','''the band's mean. Under a reading the claim holds when both theta-alpha and gamma1 differ
    more than every band they are read against. Both measures are reported for all seven bands.''')
r('''  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4
  quote: the spatial distributions''','''  source: Results, 3.1 Spatial mutual information analysis, paragraph 1; Figure 4; Discussion, 4.4
  quote: the spatial distributions''')
r('''are not given; readings are (a) training and (b) testing samples, in all 6 sessions. The paper judges by''','''are not given; readings are (a) training and (b) testing samples, in all 6 sessions. Whether u is
    normalised here is open too, as the points of Figure 6(a) centre near 3.4 and 3.1, not zero; readings
    are (i) z-scored as in D1 and (ii) log power before the z-score. The paper judges by''')
r('''No test is given, so the session values are
    compared with zero by a Wilcoxon signed-rank test at p < 0.05 (a standard choice). Reproduced when''','''No test is given for
    this finding, so the sessions' movement means are compared with their idle means by the paper's
    two-sample test, the Wilcoxon rank-sum test at p < 0.05 (D8); a signed-rank test on the differences,
    which the paper does not name, is shown as a variant only. "Strong" is judged in fig7-weak-ers-delta,
    where the sizes are compared. Reproduced when''')
r('''significant (signed-rank over sessions, p < 0.05) for''','''significant (rank-sum test as in fig7-erd-theta-alpha-beta, p < 0.05) for''')
r('''reproduced when for at least four of the eight.''','''reproduced when for at least four of the eight. "Strong" has no measure in the paper; the notes give each
    change beside the "weak" one of the delta band.''')
r('''    in some of the bands only. The notes say whether p < 0.001 is reached.''','''    in some of the bands only. The paper prints p < 0.001 once, at the end of the sentence on high and low
    bands, and it is read as covering both. The notes say whether it is reached.''')
r('''and 0.20 in X, Y and Z, and lowers NRMS by 0.02, 0.03 and 0.03.
  source''','''and 0.20 in X, Y and Z (to 0.71, 0.72 and 0.75), and lowers NRMS by 0.02, 0.03 and 0.03 (to 0.10, 0.12
    and 0.12).
  source''')
def q(l): return ''.join(f'  - {{quantity: "{n}", value: {v:.2f}, tolerance: {max(.01,round(v*.1,4)):g}}}\n' for n,v in l)
def s(pre,v): return [(f'{pre}, {d}',x) for d,x in zip('XYZ',v)]
r('''value: 0.03, tolerance: 0.01}
  criterion: The session is not named. It is to be''','''value: 0.03, tolerance: 0.01}
'''+q(s('state-based r',(.71,.72,.75))+s('PLSR r',(.52,.53,.55))+s('state-based NRMS',(.10,.12,.12))+s('PLSR NRMS',(.12,.15,.15)))+'''  criterion: The gains are in the text and the values they come from are printed over the traces of Figure
    9(a). The session is not named. It is to be''')
r('Reproduced when all six values are within tolerance;\n    partially reproduced when the state-based method is better on all six but sizes differ.','Reproduced when all 18 values are within tolerance;\n    partially reproduced when the state-based method is better on all six comparisons but sizes differ.')
r('''value: 0.06, tolerance: 0.01}
  criterion: As fig9a''','''value: 0.06, tolerance: 0.01}
'''+q(s('state-based NRMS',(.09,.09,.10))+s('PLSR NRMS',(.12,.12,.16)))+'''  criterion: The NRMS values are printed over the traces of Figure 9(b). As fig9a''')
r('Reproduced when all nine values','Reproduced when all 15 values')
r('and lowers NRMS by 0.03, 0.03 and 0.06.','and lowers NRMS by 0.03, 0.03 and 0.06 (to 0.09,\n    0.09 and 0.10).')
r('0.12 and 0.10 in X, Y and Z, and the left hand with 0.16, 0.12 and 0.11.','0.12 and 0.10 and r of 0.66, 0.73 and 0.78 in X, Y and Z, and the left hand with NRMS of 0.16, 0.12 and\n    0.11 and r of 0.58, 0.78 and 0.85.')
r('''"NRMS, left hand, Z", value: 0.11, tolerance: 0.011}
  criterion: The session''','''"NRMS, left hand, Z", value: 0.11, tolerance: 0.011}
'''+q(s('r, right hand',(.66,.73,.78))+s('r, left hand',(.58,.78,.85)))+'''  criterion: The r values are printed over the traces of Figure 13. The session''')
r('Decoder D3 and D4, NRMS of D7, O1 to O4\n','Decoder D3 and D4, r and NRMS of D7, O1 to O4\n')
r('''Reproduced when all six values are within
    tolerance; partially reproduced when at least three are.
- id: fig11c''','''Reproduced when all twelve values are
    within tolerance; partially reproduced when at least six are.
- id: fig11c''')
r('''The state-based method performs significantly better than PLSR and Kalman filtering during
    unilateral movements, in NRMS error as in r.''','''The state-based method decodes significantly better than PLSR and Kalman filtering during
    unilateral movements.''')
r('The sentence follows both the r and the NRMS averages;','The paper does not name the measure. The sentence follows both the r and the NRMS averages;')
t=t.rstrip('\n')+'''
checks:
- date: 2026-12-22
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, TEXT READ and D8. The MATLAB sentence and the statistical tests were cited to Results, paragraph 1; they are in paragraph 2 (page 12).
  - Header, inconsistencies. Added the differing p bounds for LDA+PLS against PLS and PCA (Abstract, 3.5.2, 4.2) and for the bilateral comparison of methods (3.5.2, 4.1), and the difference between 3.1 and 4.4 on which information maps differ.
  - fig4-informative-sites-low-bands, statement. "Highest" said more than the paper's "more informative regions", and more than the criterion tests; now "higher than elsewhere".
  - fig4-ipsi-contra-maps-differ, criterion and source. It said the paper does not call the delta and beta maps different, but Discussion 4.4 says the informative sites in delta, theta-alpha, beta and gamma1 differ for different states of movement. That sentence is removed, the contrast with delta and beta is kept as the reading of 3.1, and a contrast with gamma2, gamma3 and hfECoG is added as the reading of 4.4.
  - fig6-lda-separates-states, criterion. Whether the low-level features are normalised was not named as open; the points of Figure 6(a) are not centred on zero as z-scored features would be. Both readings are named.
  - fig7-erd-theta-alpha-beta, fig7-weak-ers-delta, fig7-ers-gamma-after-movement, criteria. The deciding test was a signed-rank test, which the paper never names; it is now the rank-sum test of Results, paragraph 2, with the signed-rank test as a variant.
  - fig7-erd-theta-alpha-beta, fig7-ers-gamma-after-movement, criteria. "Strong" is in the statements but was not addressed; the criteria now say where sizes are compared, and that the paper gives no measure.
  - fig8-contra-better-high-bands, criterion. The p < 0.001 is printed once, after the clause on low bands; the criterion now says it is read as covering both clauses.
  - fig9a-ipsi-example, statement, expected and criterion. Added the r and NRMS of both methods printed in Figure 9(a), from which the gains come (10%, at least 0.01).
  - fig9b-contra-example, statement, expected and criterion. Added the NRMS of both methods printed in Figure 9(b).
  - fig13-bilateral-example, statement, expected and criterion. Added the six r values printed in Figure 13; the partial threshold is still half of the values.
  - fig12-unilateral-nrms-improvement, statement. "In NRMS error as in r" is not in the paper, which says "decoding performance"; removed, and the criterion says the measure is not named.
  - Open, not settled. Movement labels, interval place, folds, the Kalman state, the mutual information estimator and the test behind most p-values are not in the paper and no code is linked (O1 to O8); outcomes that depend on them rest on assumptions.
  - Open, not settled. The measures and cut-offs for findings the paper judges by eye (Figures 4 to 7) are fixed in the file, not taken from the paper; outcomes there rest on those choices.
  - Open, not settled. The sessions of Figures 9, 10 and 13 are not named, so these claims can be judged only if the measured trajectory identifies the session.
  - Open, no claim written. Discussion 4.4 says the LDA maps separate right and left hand more distinctly than the mutual information maps; it is a remark on figures with no measure or test.
'''
open(p,'w').write(t)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/farrokhi-2020.yaml paper/10.1088-1741-2552-ab848b.txt; git diff --stat; git diff -U0 | cut -c1-170 | head -190; grep -nw rather claims/farrokhi-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Line break differs ("six values are within / tolerance" wraps after "within"). Fixing that anchor.

**Agent calls Bash**

```bash
sed -n 480,483p claims/farrokhi-2020.yaml
python - $TMPDIR/e.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
a='''all six values are within
    tolerance; partially reproduced when at least three are.
- id: fig11c'''
assert t.count(a)==1
t=t.replace(a,'''all six values are
    within tolerance; partially reproduced when at least three are.
- id: fig11c''')
open(p,'w').write(t)
E
python $TMPDIR/e.py; python tools/claims_check.py claims/farrokhi-2020.yaml paper/10.1088-1741-2552-ab848b.txt; git diff --stat; git diff -U0 | cut -c1-170 | head -190; grep -nw rather claims/farrokhi-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/farrokhi-2020.yaml: 36 claims, 36 quotes, 20 statistical values, 0 problems`, both before and after my edits.

**Ready:** yes (`ready: true`). I checked each claim against the text, and the figure-based details against rendered PDF pages. Every recorded number, statistic and electrode region agreed with the paper. No claim comes from another source, and no claim ids changed.

## Changes by claim
- **Header:** the statistical tests and the MATLAB sentence are in Results paragraph 2, not 1. I also listed the paper's conflicting p bounds and the disagreement between 3.1 and 4.4 on which information maps differ.
- **`fig4-informative-sites-low-bands`:** "highest" is now "higher than elsewhere", because the paper says only "more informative".
- **`fig4-ipsi-contra-maps-differ`:** the criterion wrongly said the paper does not call the delta and beta maps different. Discussion 4.4 says the informative sites differ in all four low bands. I removed the sentence and added a second reading.
- **`fig6-lda-separates-states`:** whether the low-level features are normalised is now named as open, since the points in Figure 6(a) are not centred on zero.
- **Three `fig7` claims:** the deciding test was a signed-rank test, which the paper never names. It is now the paper's rank-sum test, with signed-rank as a variant. The two "strong" claims now say how that word is handled.
- **`fig8-contra-better-high-bands`:** the criterion now says the single printed p < 0.001 is read as covering both the high and low bands.
- **`fig9a-ipsi-example`, `fig9b-contra-example`, `fig13-bilateral-example`:** added r and NRMS values that are printed in the figures but were missing from the file.
- **`fig12-unilateral-nrms-improvement`:** removed "in NRMS error as in r", which the paper does not say.

## Still open
- **Methods the paper leaves out, with no code linked:** movement labels, interval placement, fold formation, the Kalman state, the mutual information estimator, and the test behind most p-values. Readings are listed, and outcomes will rest on assumptions.
- **Findings judged by eye (Figures 4 to 7):** the measures and cut-offs are set in the file, not by the paper.
- **Example sessions (Figures 9, 10 and 13):** they are not named, so those claims can be judged only if the measured trajectory identifies the session.
- **No claim written:** the 4.4 remark that LDA maps separate the hands more distinctly than the information maps, because it has no measure or test.

To view the figures I installed PyMuPDF into the temp directory. Cleaning up there was blocked, so `lib`, `out` and three small scripts remain in `/tmp/claude-1001`. In the repository I edited only the claims file, and nothing was committed or pushed.

## End of run

37 turns, 3 minutes, $1.81 at API prices, result: success.
