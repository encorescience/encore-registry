# bursley-2016 · claims-check · run 52817901579

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims docs tools; wc paper/*.txt claims/bursley-2016.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/bursley-2016.yaml $f; done; cat claims/bursley-2016.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 48000
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef30f65a-caa6-4422-bc28-fb4d29412989/tool-results/b66hqsait.txt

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +48001 | head -c 30000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/bursley-2016.yaml"
}
```

```
1	# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
2	# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
3	# ds000168.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
8	# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
9	# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
10	# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
11	# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
12	# MATLAB R2011b and "custom MATLAB scripts".
13	# Of the dataset, only the archive's title and readme were read. The readme says the data are
14	# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
15	# scores for the two distractor-condition memory tests, the immediate-recall test, the two
16	# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
17	#
18	# Data the paper used, as it reports them.
19	# - Subjects: 41 recruited (18 females, aged 18 to 35, right-handed); 5 excluded for head movement
20	#   and 1 for (un)familiarity with the animal stimuli; final sample 35.
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper; wc paper/*; grep -n -i "reader\|claims_check\|criterion\|tolerance" docs/protocol.md | cut -c1-160; for f in paper/*.txt; do python tools/claims_check.py claims/bursley-2016.yaml $f; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 28000 | tail -c +1000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +28001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 43,200p docs/protocol.md; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); [ -n "$f" ] && sed -n '/^checks:/,$p' $f; grep -n "checks\|ready" tools/claims_check.py | head -20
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
[... 187 more lines not kept]
```

**Agent**

The text agrees with the file so far. Several claims rest on values read from Figures 2 and 4, so I'm checking those against the publisher's images.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs; cd $TMPDIR/figs; for i in 2 4; do curl -sSL -m 60 -o g$i.png -w "%{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0127522.g00$i"; done; file *; pwd; cd - >/dev/null; grep -n -i "openfmri\|availab\|supplement\|support" paper/*.txt | cut -c1-150
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g2.png"
}
```

Result: no output.

## Prompt

[Image: original 2982x2313, displayed at 2000x1551. Multiply coordinates by 1.49 to map to original image.]

**Agent**

Figures 2 and 4 confirm every value the file reads from them. I'm now making the few corrections the text supports.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/bursley-2016.yaml'
s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""    Table 1 coordinate. Reproduced when all four are found, partially reproduced for two or three,
    not reproduced for fewer. Further""","""    Table 1 coordinate. The paper gives no rule for matching clusters; this distance and the counts
    that follow are this file's choice. Reproduced when all four are found, partially reproduced for
    two or three, not reproduced for fewer. Further""")
r("""    standard choice. Voxels are 3 mm after normalization, as "15-mm (5-voxel)" implies.
""","""    standard choice. The voxel size after normalization is not stated; 3 mm is used, as "15-mm
    (5-voxel)" implies and as the Table 1 peaks, which all lie on one 3 mm grid, support.
""")
r("""readings, each cluster matched to Table 1 by the 15 mm rule given there. Reproduced when, under
    one reading, all eight values are within tolerance; partially reproduced when the four
    t-values are but a cluster size is not; not reproduced otherwise.
""","""readings, each cluster matched to Table 1 by the 15 mm rule given there. Reproduced when all
    eight values are within tolerance; partially reproduced when the four t-values are but a
    cluster size is not; not reproduced otherwise. The readings are choices of method, so the
    outcome is the one they all give; where they differ, it is that of the reading adopted for
    fig3-encoding-clusters, marked as an assumption, with every reading shown.
""")
r("""    Reproduced when p < 0.05, not reproduced otherwise. Z and the mean d' (about 0.30 as read
    from""","""    Reproduced when p < 0.05, not reproduced otherwise. The paper states no alpha for its pattern
    analyses; 0.05 is inferred, as it calls P = 0.030 significant and P = 0.063 marginal. Z and the
    mean d' (about 0.30 as read from""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-30
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the publisher's images of Figures 2 and 4. Statements, quotes,
    sources, statistics and expected values agree with the paper, and the values read from the two
    figures are confirmed. No finding lacks a claim.
  - fig3-encoding-clusters, the 15 mm matching distance and the number of clusters needed read as if
    from the paper; now marked as this file's choice, as the paper gives no matching rule.
  - fig3-encoding-clusters, the voxel size after normalization was given as a fact; the paper does not
    state it, so it is now named as inferred, with the Table 1 coordinates as further support.
  - table1-encoding-peaks, a match under any one reading counted as reproduced; the readings are choices
    of method, for which the protocol takes the outcome they all give, so the rule was changed.
  - fig4-dlpfc-discriminates-vocabulary-tasks, the 0.05 level was not marked as inferred; the paper
    states no alpha for the pattern analyses. The other pattern claims share the level.
  - Not settled, no-temporal-proximity-effect, 33 degrees of freedom fit 35 points (the number of
    subjects), not the 44 or 48 volumes of an encoding period; the paper does not explain it.
  - Not settled, the pattern claims, the Methods name a signed-rank test and the Results a rank-sum
    test; the Methods are followed.
  - Not settled, the pattern claims, the centering, the folds, the SVM cost and software, and the
    training set and volumes of the encoding analysis are not given; the readings stand as named.
  - Not settled, hippocampus-no-discrimination, the source of the anatomical ROIs is not given.
  - Not checked, the opening comment's account of the archive's readme and of the publisher's JATS XML
    (no supplement, no code, the data availability statement); neither is in the text supplied.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/bursley-2016.yaml paper/*.txt; git status --short; git diff | grep -n "^+.*\(—\|rather\)"; awk 'length>104' claims/bursley-2016.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/bursley-2016.yaml'
s=open(p).read()
for a,b in [("Further clusters are reported, as Table 1 lists only these four.\n","Further clusters are reported, as Table 1\n    lists only these four.\n"),("beside the paper's. Open details that could change the outcome,\n","beside the paper's. Open\n    details that could change the outcome,\n")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/bursley-2016.yaml paper/*.txt; git diff | head -80
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/bursley-2016.yaml: 13 claims, 12 quotes, 8 statistical values, 0 problems`

The file is **ready for an attempt** (`ready: true`). Statements, quotes, sources, statistics and expected values agree with the paper. Each main finding has a claim, and none comes from elsewhere. I also viewed the publisher's images of Figures 2 and 4, and they confirm the values the file reads from them.

**Changes, by claim**
- `fig3-encoding-clusters`:
  - The 15 mm matching distance and the number of clusters needed are now marked as the file's own choice. The paper gives no matching rule.
  - The 3 mm voxel size after normalization is now marked as inferred, because the paper does not state it. The Table 1 peaks all lie on one 3 mm grid, which supports it.
- `table1-encoding-peaks`: a match under any single reading used to count as reproduced. These readings are method choices, so the outcome is now the one they all give. If they differ, it follows the reading adopted for `fig3-encoding-clusters`, marked as an assumption.
- `fig4-dlpfc-discriminates-vocabulary-tasks`: the 0.05 level is now marked as inferred, since the paper states no alpha for its pattern analyses.
- I added the `checks` entry. No claim ids, statements or expected values changed.

**What remains open** (all recorded in the file)
- **Temporal proximity:** r(33) implies 35 points, which matches the number of subjects but not the 44 or 48 encoding volumes. The paper does not explain this.
- **Pattern tests:** the Methods say signed-rank and the Results say rank-sum. The file follows the Methods.
- **Classifier details:** the paper does not fully specify the centering, folds, SVM cost and software, or the training set and volumes for the encoding analysis. The file names the readings to run.
- **Hippocampus:** the source of the anatomical regions is not given.
- **Not checked:** the opening comment's account of the archive's readme and of the publisher's XML (no supplement, no code, the data availability statement). Neither is in the text supplied.

Nothing was committed or pushed.

## End of run

16 turns, 1 minutes, $0.68 at API prices, result: success.
