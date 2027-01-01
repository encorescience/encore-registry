# brennan-2016 · claims-check · run 52889588829

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims; wc paper/*.txt; cat claims/brennan-2016.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/brennan-2016.yaml "$f"; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bf5432d8-5dab-40d8-89db-cfa97a65e0a7/tool-results/bibz04kdn.txt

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
 "file_path": "claims/brennan-2016.yaml"
}
```

```
1	# Claims for Brennan, Stabler, Van Wagenen, Luh & Hale (2016), "Abstract linguistic structure
2	# correlates with temporal activity during naturalistic comprehension", Brain and Language.
3	#
4	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
5	# Actions"), 2026-12-31, protocol as stated in docs/protocol.md.
6	#
7	# TEXT READ. The accepted author manuscript in PubMed Central (PMC4893969, flattened from JATS),
8	# in full: main text, Methods, figure and table legends, Table 1, footnotes. It is not the
9	# version of record. No PDF was supplied, so no figure was seen. No dataset file was opened.
10	#
11	# NOT READ. The supplement (Section S.3, Figures S1 to S4, Tables S1 to S8, the audio) is cited
12	# but not supplied. The main text states every finding claimed here and its corrected p-value
13	# bound. The supplement would add the raw p-values and test statistics of each comparison (Table
14	# S2), the coordinates of each participant's regions (Table S1), the comparison with the
15	# complexity metrics in reverse order (Table S3), the sensitivity of the results to region size
16	# and inclusion (Section S.3) and the whole brain cluster tables (Table S8). The main text does not
17	# say how the reversed order or the sensitivity analysis came out, so there is no claim on either.
18	#
19	# CODE. The paper links no analysis code and names no deposit of its data or predictors.
20	#
[... 620 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for f in paper/*.txt; do python tools/claims_check.py claims/brennan-2016.yaml "$f"; done; grep -n "Reader\|^#" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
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
 "file_path": "paper/10.1016-j.bandl.2016.04.008.txt",
 "limit": 240,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/brennan-2016.yaml; grep -l "^checks" claims/*.yaml | head -3; f=$(grep -l "^checks" claims/*.yaml | head -1); grep -A25 "^checks" $f
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.bandl.2016.04.008
title: Abstract linguistic structure correlates with temporal activity during naturalistic comprehension
datasets:
- archive: openneuro
  id: ds002322
  relation: primary
claims/abadchi-2020.yaml
claims/abramson-2023.yaml
claims/adams-2017.yaml
checks:
- date: 2026-12-27
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text and the figure images on the publisher's site (version 3). The six
    p-values the checker does not find were in the file before and are in the text as powers of ten.
  - Opening comment, M8, the length of the peri-SWR trace and whether later ripples of a bundle count as
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 235,390p paper/*.txt | cut -c1-2500 | grep -v '^$' | grep -n -v 'doi.org' | head -170; ls docs; grep -n "table\|figure" tools/claims_check.py | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -B2 -A9 "with_inputs\|with_labels" docs/protocol.md | sed -n 1,120p; grep -rn "with_inputs\|with_labels" docs/paper-first.md docs/design.md tools/*.py | head -20; grep -h -B3 -A3 "data: with_inputs" claims/*.yaml | head -30
```

```
147-   - `data`: what the paper's test of the finding uses, from the paper:
148-     `dataset` (the default: the data the paper describes recording),
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
150-     4). Whether the dataset holds those data is the author's to find.
151-   - `depends_on`: the claims whose result this one uses, such as the cells
152-     another claim selects.
153-   - `datasets`: only when the paper is tested on more than one dataset (its
154-     `papers/datasets/<paper>.yaml` lists several): the folder names of the
155-     ones the claim rests on. With one dataset, leave it out; every claim
156-     rests on it. A claim on data in none of them is `data: elsewhere`, or
157-     rests on a dataset listed as not available.
158-   - A paper that reuses its datasets (`relation: reuses` in
--
244-   kept apart:
245-   - Each claim says what its test uses: `data: dataset` (the default),
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
248-     its own; the others count towards what is said about the dataset.
249:   - `with_labels` is for outside sources that only name or map codes the
250-     dataset already holds, such as stimulus names for its stimulus codes.
[... 71 more lines not kept]
```

**Agent**

I've read the whole paper against the file. Quotes, p-values, sources and the Table 1 column placement all hold up. The problems are a few criterion details, which I'm correcting now.

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/brennan-2016.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("""part of the left middle frontal gyrus (LPreM). Among several similar peaks, the anterior
    temporal regions prefer the more anterior one (temporal pole included) that is not contiguous
    with posterior temporal activity, and LIFG prefers the one nearest the pars opercularis.
""","""part of the left middle frontal gyrus (LPreM). Among several peaks with similar statistical
    values, the anterior temporal regions prefer the more anterior one (temporal pole included) that
    is not contiguous with posterior temporal activity. Among several peaks that fit, similar or not,
    LIFG prefers the one nearest the pars opercularis.
""")
r("""    along the y axis. Supplementary Table S1 lists""","""    along the y axis. Open, fourth, how the 50% rule applies where a region names several gyri, each
    split into parts in the atlas; the readings are (a) the probabilities of the named parts summed,
    and (b) one part alone above 50%. Open, fifth, whether the atlas's separate temporal pole label
    counts for LATL and RATL; the readings are (a) it does, as the text includes the temporal pole
    when it ranks peaks, and (b) it does not, as the text names only the three gyri. Open, sixth,
    where "anterior to" and "posterior to" Heschl's gyrus begin; the readings are (a) its centre along
    the y axis, and (b) its anterior edge for LATL and RATL and its posterior edge for LPTL.
    Supplementary Table S1 lists""")
r("""(4)
    Whether sound power was convolved with the HRF; the readings are (a) convolved, like the word
    predictors, and (b) not.""","""(4)
    How the control predictors were built. The paper describes convolution with the HRF only for the
    syntactic predictors and Word Rate. Word frequency and prosodic breaks are taken as events at
    word offsets, convolved in the same way, which is an assumption. For sound power the readings are
    (a) convolved, and (b) not.""")
r("""    Reproduced when, in RATL, the additions""","""    The absence half is judged on reading (a) alone, as in table1-lifg-no-hierarchical, with (b) shown
    as a variant. Reproduced when, in RATL, the additions""")
r("""    Reproduced when, in both regions, the addition""","""    The absence half is judged on reading (a) alone, as in table1-lifg-no-hierarchical, with (b) shown
    as a variant. Reproduced when, in both regions, the addition""")
r("""    corrected p-values are reported beside the paper's 0.423 and 0.277.
""","""    corrected p-values are reported beside the paper's 0.423 and 0.277. The text prints them only as
    "p corrected"; that they are cluster-level values by Random Field Theory is read from Methods 2.6,
    and Table S8, which would confirm it, was not supplied.
""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-31
  kind: agent
  model: "claude-opus-5-6"
  ready: true
  changes:
  - Read against the full text in PubMed Central. Statements, quotes, sources, expected values and
    p-values agree with it, and the cells of Table 1 have only the column placement given in the
    opening comment. No statement, quote, expected value or statistic was changed.
  - table1-roi-timecourse-counts, the preference for the pars opercularis was limited to similar peaks;
    Methods 2.4.3 applies it whenever several peaks fit, so the wording is corrected.
  - table1-roi-timecourse-counts, three details that can change the counts were not named as open and
    now have readings (the 50% rule over several gyri, the temporal pole label, and the boundary at
    Heschl's gyrus).
  - fig4-cfg-surprisal-all-rois, point (4) took it as given that all word predictors were convolved; the
    paper says so only for the syntactic predictors and Word Rate, so for word frequency and
    prosodic breaks it is now marked as an assumption.
  - table1-ratl-pos-bigram-cfg-surprisal and table1-lipl-lprem-cfg-surprisal-only, the absence half
    could be met under either order of comparison; the protocol judges absence on one test, so it now
    uses reading (a), as table1-lifg-no-hierarchical does.
  - fig5-cfg-surprisal-uncorrected-trends, the text does not say what kind of correction the two
    printed p-values have; the criterion now says this is read from Methods 2.6.
  - Not settled, the supplement was not supplied. Tables S1, S2, S3 and S8 and Section S.3 could settle
    the region centres, the comparison order, the kind of corrected p-value and the sign of the
    whole brain effects, and could add claims on the reversed order and the region size.
  - Not settled, no figure was seen, so the readings of fig4-cfg-node-counts-latl-lptl and
    fig4-mg-node-counts-four-rois (each predictor or at least one) could not be checked in Figure 4.
  - Not settled, whole-brain-mg-no-clusters-liberal rests on 50 voxels as the size of a coherent
    cluster, which the paper does not say; the criterion marks it as an assumption.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/brennan-2016.yaml paper/*.txt; python -c "
import yaml;d=yaml.safe_load(open('claims/brennan-2016.yaml'));print(len(d['checks'][0]['changes']),{type(x) for x in d['checks'][0]['changes']})"; grep -n "—\|rather" -i claims/brennan-2016.yaml; awk 'length>104' claims/brennan-2016.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/brennan-2016.yaml: 25 claims, 25 quotes, 24 statistical values, 0 problems` (run again after my edits)

The file is **ready** for an attempt (`ready: true`). I read it against the paper's full text. The statements, quotes, sources, expected values and p-values all agree with it. The flattened Table 1 allows only the column placement the file uses. Every main finding has a claim, and none comes from outside the paper.

**Changes, all to criteria**
- **`table1-roi-timecourse-counts`:**
  - The preference for peaks near the pars opercularis applies whenever several peaks fit, not only similar ones. I corrected the wording.
  - Three open details that could change the counts now have readings. They are how the 50% rule works across several gyri, whether the temporal pole label counts, and where the boundary at Heschl's gyrus lies.
- **`fig4-cfg-surprisal-all-rois`:** The paper describes HRF convolution only for the syntactic predictors and Word Rate. Convolving word frequency and prosodic breaks is now marked as an assumption.
- **`table1-ratl-pos-bigram-cfg-surprisal` and `table1-lipl-lprem-cfg-surprisal-only`:** The "no other predictor" half is now judged on one comparison order, reading (a), as the protocol requires for absence. Reading (b) is shown as a variant.
- **`fig5-cfg-surprisal-uncorrected-trends`:** The paper prints 0.423 and 0.277 only as "p corrected". The criterion now says that treating them as cluster-level values is read from Methods 2.6.
- **`checks`:** I added the entry with these changes and the open points below.

**Still open**
- **Supplement not supplied:** Tables S1, S2, S3 and S8 and Section S.3 could settle the region centres, the comparison order, the type of corrected p-value and the signs of the whole-brain effects. They could also add claims on the reversed order and on region size.
- **Figures not seen:** For the two Figure 4 node-count claims, I could not check whether "significant" means both predictors or at least one. Both readings stay in the file.
- **`whole-brain-mg-no-clusters-liberal`:** The paper does not define a "coherent cluster". The 50-voxel size is an assumption, and the criterion says so.

I did not look at the dataset's data, and nothing was committed or pushed.

## End of run

11 turns, 2 minutes, $0.82 at API prices, result: success.
