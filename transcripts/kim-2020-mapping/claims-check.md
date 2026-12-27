# kim-2020-mapping · claims-check · run 52005786435

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; cat claims/kim-2020-mapping.yaml; for f in paper/*.txt; do python tools/claims_check.py claims/kim-2020-mapping.yaml $f; done
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/644d763f-75ce-4362-a502-1b8599d0291b/tool-results/bfqp5ohtr.txt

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
 "file_path": "claims/kim-2020-mapping.yaml",
 "allow_large": true
}
```

```
1	# Claims for Kim, Hadley, Maddison, Patil, Cha, Kollarik & Taylor-Clark (2020), eNeuro,
2	# doi:10.1523/eneuro.0494-19.2020, whose data are in SPARC:381.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read. The open access full text from Europe PMC (PMC7294455, JATS flattened, in
7	# paper/10.1523-eneuro.0494-19.2020.txt): main text, Methods, all legends and the published review
8	# synthesis. The text mentions no supplement. No PDF and no figure images were supplied, so values
9	# printed or drawn only in a figure (the bars of Figs. 2 and 6, the mean diameters of Fig. 3, the
10	# curves of Figs. 14 and 15) were not read and no number is expected for them. The paper links no
11	# analysis code, so none was read.
12	#
13	# The dataset, by its archive title and description only: "Mapping of vagal sensory nerve
14	# populations and their brainstem projections in mice", confocal images of vagal ganglia and
15	# brainstem from TRPV1, Tac1, Pirt and 5HT3 Cre mice crossed with a reporter strain. The archive
16	# page also names two protocols.io protocols. The paper does not cite them, so they were not read
17	# and no method below comes from them. The archive's summary counts (36 animal subjects, 38 samples)
18	# were seen with the description. No file was opened.
19	#
20	# Data the paper used, as it reports them. Male and female mice, 6 to 8 weeks old.
[... 990 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0494-19.2020.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A140 -i "^## .*Reader" docs/protocol.md; python tools/claims_check.py claims/kim-2020-mapping.yaml paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 182,215p docs/protocol.md; grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -40; grep -n -i "rather\|—" claims/kim-2020-mapping.yaml; grep -n "checks\|inferred" tools/claims_check.py | head -30
```

```
show is wrong, and records each change, with its reason, under `checks` at
the end of the file. A claims file is ready for an attempt when its last check
says so.

### 6. Answer questions

A reader is asked only when the author or a verifier believes the claims file
misreads the paper: a wrong expected value, the wrong panel, a claim that does
not say what the paper says (author, step 1.6, and "Hand over for
verification"). A method detail the claims file lacks is not asked: the author
takes it from the paper. The reader, who has not seen the data, checks each
question against the paper and decides whether the claims file is to change.
Where it is, the reader amends the claim, and the question's `answer` says
what changed and why, citing the passage; where it is not, the answer says why
the claim stands. The reader marks each question answered in
`questions/<paper>.yaml`.

## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/kim-2020-mapping.yaml'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
r("""#    normalisation between sections and mice, and binning are not described. Readings (a) raw mean
#    intensity; (b) mean intensity less the background of an unlabelled area of the same section.
""","""#    normalisation between sections and mice, and binning are not described. Readings (a) raw mean
#    intensity; (b) mean intensity less the background of an unlabelled area of the same section.
#    Fig. 14 covers SolC, SolG, SolM, SolDL, SolV, SolVL, area postrema, DMX and 12N only. For every
#    other structure (SolIM, SolCe, TS, Sp5, Pa5, the cuneate and gracile nuclei, the medial
#    vestibular nucleus) and for GFP the paper describes labelling by eye. Where a criterion uses mean
#    intensity there, it extends the Fig. 14 measure, and the outcome rests on that assumption.
""")
r("""    "almost exclusively" have no number in the text. Reproduced when most TRKA+ neurons are jugular
    and most TRKB+ neurons nodose (more than half); the shares are reported. Partially reproduced
    when one holds.
""","""    "almost exclusively" have no number in the text. Reproduced when most TRKA+ neurons are jugular
    and most TRKB+ neurons nodose (more than half); the shares are reported. More than half is the
    least the wording requires and is not the paper's limit, so the outcome rests on it as an
    assumption. Partially reproduced when one holds.
""")
r("""  criterion: Mean native tdT intensity per subnucleus along the rostral-caudal axis (Fig. 14 legend; O5,
    O8). The paper""","""  criterion: Mean native tdT intensity per subnucleus along the rostral-caudal axis (Fig. 14 legend; O5,
    O8). Fig. 14 does not include Sp5, which the paper judged on the overlays of Fig. 12; the same
    measure is extended to it (O5). The paper""")
r("""    ventral and ventrolateral subnuclei, and fibres crossing into the area postrema and DMX.
""","""    ventral and ventrolateral subnuclei, and fibres crossing into the area postrema and DMX.
""")
r("""    solitarius, and strong labeling of fibers in the intermediate subnucleus (SolIM), ventral
    subnucleus (SolV), and ventrolateral subnucleus (SolVL)
""","""    solitarius, and strong labeling of fibers in the intermediate subnucleus (SolIM), ventral
    subnucleus (SolV), and ventrolateral subnucleus (SolVL). There were also tdTomato + fibers
    crossing into the area postrema and the DMX
""")
r("""- id: fig13b-5ht3-nts-subnuclei
""","""- id: fig13a-pirt-intrinsic-neurons
  statement: In Pirt-tdT mice numerous intrinsic neurons throughout the area postrema and lining the
    central canal express tdTomato, and a few in the nTS and DMX do.
  source: Results, Characterization of reporter expression in the medulla, paragraph 4; Figure 13A
  quote: numerous intrinsic neurons expressing tdTomato were found throughout the area postrema and
    lining the central canal. A few tdTomato-expressing neurons were also found in the nTS and DMX
  criterion: In 40 um Nissl-stained sections near -330 um (Fig. 13 legend), tdT+ somata are counted in
    the area postrema, along the central canal, in the nTS and in the DMX (O2, O6, O7). "Numerous"
    and "a few" have no number, and the paper does not say whether they are counts or densities.
    Readings (i) number per structure; (ii) number per area, the canal border, which has no area in
    the atlas, being reported as a number only. Reproduced when tdT+ somata are found in all four
    places and, under one reading, the area postrema has more than the nTS and more than the DMX.
    Partially reproduced when they are found in all four but the order fails.
- id: fig13b-5ht3-nts-subnuclei
""")
r("""    reported and compared with that in TRPV1-tdT and Tac1-tdT, which the paper says have more.
""","""    reported and compared with that in TRPV1-tdT ("sporadic") and Tac1-tdT ("numerous"), as the same
    paragraph describes them; the paper itself makes no such count.
""")
r("""  quote: Numerous intrinsic neurons within SolM,""","""  quote: Reporter expression in the dorsal medulla of Tac1-tdT mice was widespread in both fibers and
    intrinsic neurons ( Fig. 13 D ). Numerous intrinsic neurons within SolM,""")
r("""    Readings (i) number per structure; (ii) number per area. Reproduced when, under one reading, every
    structure of the numerous group has more than every structure of the very few group. Partially
""","""    Readings (i) number per structure; (ii) number per area. Reproduced when labelled fibres are
    present (O6) and, under one reading, every structure of the numerous group has more labelled
    neurons than every structure of the very few group. Partially
""")
r("""- id: fig17-contralateral-weaker
""","""- id: fig17-no-area-of-gfp-negative-fibres
  statement: Apart from an occasional bundle of axons in the ipsilateral TS, no area of the ipsilateral
    nTS of TRPV1-tdT mice has an abundance of tdTomato-expressing fibres without GFP, which suggests
    that vagal neurons lacking adult TRPV1 expression do not favour a particular part of the nTS.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 2; Figure
    17; restated in Discussion, paragraph 5
  quote: With the exception of an occasional bundle of axons within the ipsilateral tractus solitarius,
    there were no areas within the ipsilateral nTS that had an abundance of tdTomato-expressing
    GFP-negative fibers
  criterion: A claim of absence that the paper judged by inspection, with no test. In coronal sections of
    AAV9-flex-GFP-injected TRPV1-tdT mice, the left nTS subnuclei are inspected for fibres with tdT and
    without GFP (O6, O7). "Abundance" has no number and the threshold for a labelled pixel is open.
    Reproduced when in no subnucleus do such fibres make up most of the tdT+ fibres, not reproduced
    when in any they do; the share per subnucleus is given either way. "Most" is this file's reading of
    "abundance", so the outcome rests on it as an assumption. Label in the TS is reported apart.
- id: fig17-contralateral-weaker
""")
r("""  quote: the GFP-expressing fibers were observed bilaterally""","""  quote: AAV9-flex-GFP treatment of Tac1-tdT mice induced GFP expression in central terminations
    innervating the nTS, Pa5, and, to a limited extent, the DMX and area postrema ( Fig. 18 ). Again,
    the GFP-expressing fibers were observed bilaterally""")
r("""    at least one. Reproduced when the number of labelled mice and all four limits match. If fewer mice
""","""    at least one. Reproduced when the number of labelled mice and all four limits match and each strain
    has labelled neurons in both ganglia types (O3) and on both sides, over its mice. If fewer mice
""")
s=s.rstrip('\n')+"""
checks:
- date: 2026-12-26
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header O5. Said only that Fig. 14 plots intensity per subnucleus. Its legend lists nine structures, without SolIM, SolCe, TS, Sp5, Pa5, the dorsal column nuclei or the medial vestibular nucleus. O5 now lists them and says that using mean intensity elsewhere, or for GFP, extends the measure and is an assumption.
  - fig12-trpv1-medial-caudal. The criterion cited the Fig. 14 legend for a measure that includes Sp5, which Fig. 14 does not show; now said.
  - fig6a-trka-jugular-trkb-nodose. The limit of more than half is not in the paper; now marked as an assumption.
  - fig13a-pirt-nts-subnuclei. The quote did not cover the fibres crossing into the area postrema and DMX that the statement names; the next sentence was added.
  - fig13b-5ht3-nts-subnuclei. The criterion said the paper states that TRPV1-tdT and Tac1-tdT have more labelled nTS neurons. The paper only describes them as sporadic and numerous; reworded.
  - fig13d-tac1-intrinsic-neurons. The statement says fibres are labelled too, but neither the quote nor the criterion covered it; both now do.
  - fig18-tac1-afferents-targets. The quote did not cover "to a limited extent"; the preceding sentence was added.
  - fig20a-lung-afferent-counts. The statement says nodose and jugular neurons on both sides, but the criterion did not test it; added.
  - fig13a-pirt-intrinsic-neurons. Added. The labelled intrinsic neurons of Pirt-tdT (Results, medulla, paragraph 4) had no claim, while those of the other three strains did.
  - fig17-no-area-of-gfp-negative-fibres. Added. The finding that no part of the ipsilateral nTS is rich in tdT+ GFP-negative fibres (Results, AAV, paragraph 2; Discussion, paragraph 5) had no claim.
  - Open. No PDF or figure image was supplied, so values shown only in figures (Figs. 2, 3, 6, 14, 15) could not be read or checked.
  - Open. The Discussion (paragraph 2) says 5-HT3-tdT labelled virtually all nodose neurons. The Results give no count of all nodose neurons in that strain, so no claim was made.
  - Open. Side observations without a claim are the TS axons of TRPV1-tdT without TRPV1 immunoreactivity (Results, medulla, paragraph 5), the thicker GFP-only axons in the ganglia (AAV, paragraph 1), GFP+ fibres directly innervating Tac1-tdT+ intrinsic neurons (AAV, paragraph 3) and the brighter lung fibres of Tac1-Cre mice (AAV, paragraph 5).
  - Open. Counting rule, nodose and jugular boundary, form of the ANOVA, intensity processing and the threshold for a labelled structure or pixel (O2 to O6) are not fixed by the paper; many outcomes will rest on assumptions.
"""
open(p,'w',encoding='utf-8').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/kim-2020-mapping.yaml paper/*.txt; git status --short; grep -n "rather\|—" claims/kim-2020-mapping.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/kim-2020-mapping.yaml'));print([type(x).__name__ for x in d['checks'][0]['changes']],d['checks'][0]['date'])"
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/kim-2020-mapping.yaml: 65 claims, 65 quotes, 7 statistical values, 0 problems` (63 claims before my changes, also 0 problems).

I read every claim against the full text. The expected values, tolerances and statistics match the paper and needed no correction. No claim comes from outside the paper.

**Changes**
- **Header O5:** it now lists the nine structures Fig. 14 covers. Using mean intensity for anything else (Sp5, Pa5, TS, dorsal column nuclei and others), or for GFP, is marked as an assumption.
- **`fig12-trpv1-medial-caudal`:** the criterion cited Fig. 14 for a measure that includes Sp5, which that figure does not show. It now says so.
- **`fig6a-trka-jugular-trkb-nodose`:** the "more than half" limit is not in the paper, so it is marked as an assumption.
- **`fig13a-pirt-nts-subnuclei` and `fig18-tac1-afferents-targets`:** quotes extended to cover the whole statement.
- **`fig13b-5ht3-nts-subnuclei`:** removed a comparison of labelled neuron numbers that the criterion wrongly attributed to the paper.
- **`fig13d-tac1-intrinsic-neurons`:** the quote and criterion now cover the labelled fibres in the statement.
- **`fig20a-lung-afferent-counts`:** the criterion now tests that nodose and jugular neurons are labelled on both sides.
- **Added `fig13a-pirt-intrinsic-neurons`:** labelled intrinsic neurons in Pirt-tdT had no claim.
- **Added `fig17-no-area-of-gfp-negative-fibres`:** the finding that no part of the ipsilateral nTS is rich in tdT+ GFP-negative fibres had no claim.

**Still open**
- No PDF or figure images were supplied, so values shown only in Figs. 2, 3, 6, 14 and 15 could not be checked.
- The Discussion says 5-HT3-tdT labels virtually all nodose neurons, but the Results give no count of all nodose neurons in that strain. I made no claim for it.
- Four side observations have no claim and are listed under `checks`.
- The paper does not fix the counting rule, the nodose and jugular boundary, the ANOVA form, the intensity processing or the labelling thresholds. The file names the readings, but many outcomes will rest on assumptions.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.

## End of run

8 turns, 2 minutes, $1.06 at API prices, result: success.
