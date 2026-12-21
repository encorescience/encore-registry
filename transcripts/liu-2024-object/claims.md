# liu-2024-object · claims · run 50709314185

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l claims/fouke-2025.yaml; cat papers/datasets/liu-2024*.yaml; head -c 30000 paper/10.1038-s41598-024-51677-5.txt | head -5; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 150,321p claims/fouke-2025.yaml
```

```
data: with_labels
  depends_on:
  - stimulus-code-link
  criterion: For each fish, the mean of its median angular velocities for the rightward
    stimuli (right, forward right, backward right) minus the mean for the leftward stimuli
    (left, forward left, backward left). Reproduced when this difference is greater than zero
    in each species by a one-sided Wilcoxon signed-rank test at p < 0.05; partially reproduced
    when it holds in one species only. The per-stimulus species medians are reported as well.
- id: fig1h-zf-higher-angular-acceleration
  statement: Across directional stimuli ZF have higher angular acceleration than DC, and the
    distributions of the two species differ for every stimulus.
  source: Results, Optic flow induces angular matching and turns in DC, paragraph 2; Figure 1H
    (Kruskal-Wallis test with Bonferroni correction)
  quote: Across directional stimuli, ZF maintained higher angular acceleration than DC
  statistics:
  - test: Kruskal-Wallis test
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  data: with_labels
[... 152 more lines not kept]
```

**Agent**

Now the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-024-51677-5.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper && python -c "
import zipfile,re
z=zipfile.ZipFile('10.1038-s41598-024-51677-5.supp-41598_2024_51677_MOESM1_ESM.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x); x=re.sub(r'<[^>]+>','',x)
print(x)
" | head -300
```

```
Supplementary Information

Table 1. Formulas for calculating the centroid of each object and the resulting ground truth critical angle. See OSF (https://osf.io/q4yce/) for supplemental scripts.

Object
Centroid height
Critical Angle
Conical frustum




hcentroid = h(R12+2R1R2+3R22)4R12+R1R2+R22

R1: Larger radius
R2: Smaller radius




[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd .. ; ls; ls datasets 2>/dev/null | grep -i q4yce; grep -rl "q4yce" --include=*.yaml --include=*.md . | grep -v paper/ | head; ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/osf-q4yce.yaml; grep -n -B2 -A10 "q4yce" papers/triage.yaml | head -40
```

```
# Whether each paper OSF:q4yce names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: q4yce
date: '2026-12-21'
papers:
- doi: 10.1038/s41598-024-51677-5
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OSF:q4yce and no other dataset.
301-    not_papers:
302-      10.31234/osf.io/jzvx7_v1: The PsyArXiv preprint of 10.1038/s41467-026-76247-3, under an earlier title, which replaces it.
303:  osf-q4yce:
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 20 https://api.osf.io/v2/nodes/q4yce/ | python -c "import sys,json;d=json.load(sys.stdin)['data']['attributes'];print(d['title']);print(d['description'])"
```

Result: the fetched text is not kept.

**Agent calls Grep**

```json
{
 "pattern": "q4yce",
 "path": "targets",
 "output_mode": "content",
 "-C": 4
}
```

```
targets/osf.json-26820-   ],
targets/osf.json-26821-   "catalystneuro": []
targets/osf.json-26822-  },
targets/osf.json-26823-  {
targets/osf.json:26824:   "id": "q4yce",
targets/osf.json-26825-   "name": "Object geometry serves humans’ intuitive physics of stability",
targets/osf.json:26826:   "url": "https://osf.io/q4yce/",
targets/osf.json:26827:   "doi": "10.17605/osf.io/q4yce",
targets/osf.json-26828-   "api_type": "nodes",
targets/osf.json-26829-   "kind": "project",
targets/osf.json-26830-   "category": "project",
targets/osf.json-26831-   "published_version": "2026-02-15T05:11:40.599639",
```

**Agent calls Read**

```json
{
 "file_path": "targets/osf.json",
 "offset": 26831,
 "limit": 40
}
```

```
26831	   "published_version": "2026-02-15T05:11:40.599639",
26832	   "published": "2018-08-17",
26833	   "withdrawn": false,
26834	   "license": {
26835	    "name": "CC-By Attribution 4.0 International",
26836	    "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
26837	   },
26838	   "contributors": [
26839	    "Yaxin Liu",
26840	    "Vladislav Ayzenberg",
26841	    "Stella F. Lourenco"
26842	   ],
26843	   "description": "Published paper: https://www.nature.com/articles/s41598-024-51677-5",
26844	   "components": [],
26845	   "providers": [
26846	    "osfstorage"
26847	   ],
26848	   "asset_count": 304,
26849	   "size_gb": 0.1645,
26850	   "data_standards": [
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "with_inputs\|with_labels\|elsewhere" docs/protocol.md | head -20; sed -n 1,40p tools/claims_check.py
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 237,
 "limit": 65
}
```

```
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
250	     dataset already holds, such as stimulus names for its stimulus codes.
251	     They bring in no measurements. A link claim must confirm the names, and
252	     the missing names are recorded as a finding (`metadata_insufficient`).
253	   - When outside data has to be matched to the dataset's cells, sessions
254	     or subjects, a claim of its own (`kind: link`) tests the link. Link
255	     claims are the registry's checks, not findings of the paper, so the
256	     author adds them to the claims file; they are the only claims the
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:])"
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/liu-2024-object.yaml",
 "content": "# Claims for Liu, Ayzenberg & Lourenco (2024), \"Object geometry serves humans' intuitive physics\n# of stability\", Scientific Reports, doi:10.1038/s41598-024-51677-5, on OSF:q4yce.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC10799025, JATS\n# flattened to text), main text and Methods, and the Supplementary Information\n# (41598_2024_51677_MOESM1_ESM.docx, from the publisher's site), whose text is appended to the\n# same .txt file. No PDF was supplied; figures were not seen, only their legends.\n#\n# Code: the paper links no code repository. Its only code is the \"supplemental scripts\" for the\n# centroid and critical-angle calculations, and the stimuli and data, all on OSF:q4yce (Data\n# availability; SI Table 1). That project is the dataset, so its files were not opened by the\n# reader; its scripts may settle details named as open below, and the author should read them.\n# The archive record gives the title of the paper and the description \"Published paper\" with a\n# link to it, so the project is meant to hold all experiments of the paper.\n#\n# The data the paper used. A psychophysical task: a tilted 3D object (Blender renders) on the\n# edge of a table; on each trial the participant judged whether it would fall to the green mat\n# (response 1) or onto the red table (response 0); responses and RTs were recorded.\n#  - Experiment 1A: four solid objects (differing in height, base, T/B ratio, centroid), tilt\n#    5 to 105 degrees in steps of 10, 176 trials. 20 adults; 22 children tested, 19 kept.\n#  - Experiment 1B: three hollow objects (differing in height and centroid; same base and T/B\n#    ratio), tilt 20 to 80 degrees in steps of 5, 156 trials. 20 adults; 15 children, 14 kept.\n#  - Experiment 2A: two solid objects with the same centroid and critical angle (different\n#    height and T/B ratio), 156 trials, steps of 5 degrees. Children 23 tested, 20 kept; plus two\n#    'height check' trials for children (which of two objects is taller).\n#  - Experiment 2B: two solid objects with the same height and base, different T/B ratio and\n#    critical angles (8.5 degrees apart), 156 trials. Children 25 tested, 23 kept.\n#  - The same 18 adults did 2A and 2B in counterbalanced order.\n#  - Presentation side (left, right) counterbalanced. Children aged 5 to 7 (5- and 6-year-olds\n#    pooled); adults are undergraduates.\n#  - Eleven objects in all. The feature dataset (height, base, T/B ratio, centroid height, in\n#    Blender units, per object and tilt) and the 138 scene images used for the models are said\n#    to be on OSF (Stimuli; Scene image set; Feature dataset). Ground-truth critical angles come\n#    from the formulas of SI Table 1 (centroid height of a frustum, cone, cylinder or cuboid;\n#    critical angle as the arctangent printed as \"ArcTan hcentroid r\"); the paper prints no\n#    object dimensions and no critical-angle values except the 8.5 degree difference in 2B.\n#\n# Methods common to the claims, from the paper (Results, Analytical approach, paragraphs 1 to 3;\n# Participants, paragraph 3):\n#  - Sample. The final samples are 19, 14, 20 and 23 children (1A, 1B, 2A, 2B) and 20, 20, 18\n#    and 18 adults. The paper excludes children who \"failed to follow instructions\" and data\n#    \"unusable for model fitting\" without a rule. Open, with readings (a) any exclusion the\n#    dataset itself marks, and (b) children whose psychometric fit gives no PSE inside the tested\n#    tilt range. Either reading must give the final counts; the author reports which does.\n#  - PSE. Per participant and object, the proportion of \"green mat\" responses at each tilt\n#    angle, a psychometric function fitted with the R package quickpsy, the PSE at proportion\n#    0.50, bootstrapped with 1000 resamples. Side of presentation pooled, as the paper gathers\n#    responses \"for each angle, object, and individual participant\". Open: the shape of the\n#    function. Readings (a) quickpsy defaults (cumulative normal, guess and lapse 0), and (b) a\n#    logistic function, as the paper calls the functions GLMs. Also open: whether the PSE used is\n#    (i) the fit's point estimate or (ii) the mean of the 1000 bootstrap PSEs (\"Mean PSEs of each\n#    object and individual participants/models were outputted\"). These four combinations are the\n#    PSE readings that the criteria below refer to.\n#  - Model PSEs. Linear SVMs trained on 10 objects and tested on the one left out, with 1000\n#    stratified resamples of the training data; geometric models take one feature and the tilt\n#    angle, ResNet-50 takes the 2048 AvgPool features of a pretrained (ImageNet) network on the\n#    images (grey scaled, 224 by 224, cropped), reduced by PCA to 90% of variance; labels are the\n#    correct binary outcome; the binary predictions are aggregated over resamples and fitted as\n#    for humans (Model descriptions; Training and Testing SVM classification). The paper leaves\n#    open the value of C, how \"leave-one-out\" and \"k-fold = 5\" combine, what exactly is\n#    resampled, and whether the PCA also applies to the geometric features. The model claims\n#    therefore rest on the dataset's model outputs if it holds them, or on the paper's scripts;\n#    where the author must choose, the choice is an assumption.\nschema_version: 2\npaper: doi:10.1038/s41598-024-51677-5\nclaims:\n- id: fig2-humans-underestimate\n  statement: Across Experiments 1 and 2, both adults and children have PSEs significantly lower\n    than the ground-truth critical angles (a safe-side bias), by one-sample t-tests of PSE minus\n    ground truth against zero.\n  source: Results, How accurate are human observers and computational models at judging direction\n    of falling?, paragraph 2; Figure 2\n  quote: Across Experiments 1 and 2, both adults and children showed significantly lower PSEs\n    relative to the ground truth ( ps < 0.001; Fig. 2 )\n  statistics:\n  - test: one-sample t-test\n    p: 0.001\n    p_relation: \"<\"\n  criterion: Ground truth per object from the formulas of SI Table 1 with the object dimensions\n    of the feature dataset (or the paper's scripts on OSF). PSEs as in the opening comment, under\n    each PSE reading. Per age group, collapsed across experiments as in Figure 2, a one-sample\n    t-test of PSE minus ground truth against zero. The unit is open, with readings (a) every\n    participant-object difference, and (b) each participant's mean difference over objects (an\n    adult in 2A and 2B counted once per experiment). Reproduced when, under one reading, the mean\n    is negative and p < 0.001 for adults and for children.\n- id: fig2-adults-more-accurate-than-children\n  statement: Adults' PSEs are closer to the ground truth than children's.\n  source: Results, How accurate are human observers and computational models at judging direction\n    of falling?, paragraph 2; Figure 2\n  quote: though adults displayed better accuracy than children (see SI for results)\n  criterion: The SI gives no test for this comparison of PSEs; its only accuracy test is\n    Supplemental Figure 1 (claim sfig1-adults-more-accurate). Here, collapsed across experiments,\n    the absolute PSE minus ground-truth difference per participant and object, adults against\n    children by a two-sided Welch t-test (a standard choice, named as such). Reproduced when the\n    adult mean absolute difference is smaller with p < 0.05, under one PSE reading.\n- id: fig2-models-closer-and-above\n  statement: The models (base, centroid, height, T/B ratio, ResNet-50) show no safe-side bias;\n    their PSEs are closer to the ground truth than humans' and significantly higher than it.\n  source: Results, How accurate are human observers and computational models at judging direction\n    of falling?, paragraph 2; Figure 2\n  quote: In fact, the PSEs of all models were closer to the ground truth than the PSEs of humans\n    (all ps < 0.001). Additionally, all models showed significantly higher PSEs relative to the\n    ground truth ( ps < 0.001).\n  statistics:\n  - about: models against humans, distance to ground truth\n    p: 0.001\n    p_relation: \"<\"\n  - about: model PSE minus ground truth against zero\n    test: one-sample t-test\n    p: 0.001\n    p_relation: \"<\"\n  data: with_inputs\n  criterion: Model PSEs as in the opening comment; ResNet-50 needs the pretrained ImageNet\n    weights (PyTorch), an outside input. For the comparison with ground truth, a one-sample\n    t-test per model. The unit of a model's test is open, with readings (a) the per-object PSEs\n    and (b) the 1000 resample PSEs per object. For the comparison with humans the test is not\n    named; readings (a) Welch t-test of absolute differences, each model against the pooled\n    human participant-object values, and (b) the same against adults and children separately.\n    Reproduced when every model's mean difference is positive with p < 0.001 and every model's\n    absolute difference is smaller than the humans' with p < 0.001, under one reading of each.\n    Partially reproduced when this holds for at least three of the five models.\n- id: fig3b-exp1a-linear-trend\n  statement: In Experiment 1A, PSEs decrease linearly across the four objects in the order of\n    their critical angles, for adults (b = -31.40, partial eta squared 0.83) and children (b =\n    -17.19, partial eta squared 0.22).\n  source: Results, Experiment 1A, paragraph 1; Figure 3B\n  quote: Analyses revealed significant linear trends for both adults ( b = − 31.40, p < 0.001,\n  statistics:\n  - about: adults\n    test: linear trend analysis as regression\n    statistic: b = -31.40, partial eta squared = 0.83\n    p: 0.001\n    p_relation: \"<\"\n    n: 20 adults\n  - about: children\n    test: linear trend analysis as regression\n    statistic: b = -17.19, partial eta squared = 0.22\n    p: 0.001\n    p_relation: \"<\"\n    n: 19 children\n  expected:\n  - quantity: adults, linear trend coefficient\n    value: -31.40\n    tolerance: 3.14\n    unit: degrees per contrast unit\n  - quantity: children, linear trend coefficient\n    value: -17.19\n    tolerance: 1.72\n    unit: degrees per contrast unit\n  criterion: Per age group, participant-object PSEs regressed on object with a linear polynomial\n    contrast (\"Trend analyses (with polynomial contrasts) were performed as regressions\",\n    Models' estimates, Experiment 1). Open, with readings named before the analysis. The object\n    order is that of Figure 3A, which the reader could not see; readings (a) the order of the\n    dataset's object labels, (b) objects from largest to smallest ground-truth critical angle.\n    The contrast scale; readings (a) R's orthonormal contr.poly and (b) integer steps 1 to 4. The\n    model; readings (a) ordinary least squares on all participant-object PSEs and (b) a\n    repeated-measures model with participant as a factor. Reproduced when, under one combination\n    with any PSE reading, both coefficients are within tolerance with p < 0.001; partially\n    reproduced when both trends are negative with p < 0.001 but a coefficient is out of\n    tolerance.\n- id: fig3b-exp1b-linear-trend\n  statement: In Experiment 1B (hollow objects, same base and T/B ratio), PSEs also decrease\n    linearly across the three objects, for adults (b = -31.01, partial eta squared 0.81) and\n    children (b = -19.99, partial eta squared 0.29).\n  source: Results, Experiment 1B, paragraph 1; Figure 3B\n  quote: As in Experiment 1A, linear trend analyses of participants’ PSE estimates revealed\n    significant linear trends for both adults ( b = − 31.01, p < 0.001,\n  statistics:\n  - about: adults\n    test: linear trend analysis as regression\n    statistic: b = -31.01, partial eta squared = 0.81\n    p: 0.001\n    p_relation: \"<\"\n    n: 20 adults\n  - about: children\n    test: linear trend analysis as regression\n    statistic: b = -19.99, partial eta squared = 0.29\n    p: 0.001\n    p_relation: \"<\"\n    n: 14 children\n  expected:\n  - quantity: adults, linear trend coefficient\n    value: -31.01\n    tolerance: 3.10\n    unit: degrees per contrast unit\n  - quantity: children, linear trend coefficient\n    value: -19.99\n    tolerance: 2.00\n    unit: degrees per contrast unit\n  criterion: As for fig3b-exp1a-linear-trend, with three objects (integer steps 1 to 3 as the\n    second contrast reading), and the same readings for object order, contrast scale, model and\n    PSE.\n- id: fig3b-exp2a-no-object-difference\n  statement: In Experiment 2A (same centroid, different height and T/B ratio), neither adults\n    (mean difference -0.9 degrees) nor children (0.2 degrees) differ in PSE between the two\n    objects, and a mixed ANOVA shows no main effect of object or age group and no interaction.\n  source: Results, Experiment 2A, paragraph 1; Figure 3B\n  quote: We found that the PSE estimates of adults ( M difference = − 0.9°, t [36] = − 1.04, p\n    corrected = 0.611, d = 0.35, 95% CI [− 2.83, 1.09], BF 10 = 0.37) and children ( M difference\n    = 0.2°, t [36] = − 0.23, p corrected = 0.999, d = 0.06, 95% CI [− 2.05, 1.68], BF 10 = 0.23)\n    did not statistically differ for the two objects\n  statistics:\n  - about: adults, object difference\n    test: post hoc t-test\n    statistic: t(36) = -1.04, d = 0.35, BF10 = 0.37\n    p: 0.611\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -2.83\n      high: 1.09\n      unit: degrees\n    n: 18 adults\n  - about: children, object difference\n    test: post hoc t-test\n    statistic: t(36) = -0.23, d = 0.06, BF10 = 0.23\n    p: 0.999\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -2.05\n      high: 1.68\n      unit: degrees\n    n: 20 children\n  - about: object main effect\n    test: mixed-factor ANOVA\n    statistic: F(1, 36) = 0.83, partial eta squared = 0.023, BF10 = 0.36\n    p: 0.367\n  - about: age group main effect\n    test: mixed-factor ANOVA\n    statistic: F(1, 36) = 3.08, partial eta squared = 0.079, BF10 = 1.2\n    p: 0.088\n  - about: object by age group interaction\n    test: mixed-factor ANOVA\n    statistic: F(1, 36) = 0.35, partial eta squared = 0.010, BF10 = 0.38\n    p: 0.556\n  criterion: A claim of absence, judged on the paper's tests. A mixed ANOVA of participant-object\n    PSEs with object within and age group between subjects (18 adults, 20 children, error df 36),\n    and post hoc object contrasts per age group on the ANOVA's pooled error (df 36),\n    Bonferroni-corrected for the two contrasts. Reproduced when the object effect, the age\n    effect, the interaction and both corrected contrasts have p >= 0.05; not reproduced when any\n    of them has p < 0.05. The mean differences and F values are reported; the sign of a\n    difference depends on which object is first (Figure 3A order, unseen), so magnitudes are\n    compared. The SI prints F(1, 36) = .023 for the object effect where the main text has 0.83;\n    the main text is taken. Under every PSE reading.\n- id: fig3b-exp2b-object-by-age\n  statement: In Experiment 2B (same height, different centroid), a mixed ANOVA shows main effects\n    of object and age group and an object by age group interaction; adults' PSEs differ between\n    the objects (mean difference 3.80 degrees), children's do not (-1.13 degrees).\n  source: Results, Experiment 2B, paragraphs 2 and 3; Figure 3B\n  quote: Post hoc analyses of the interaction (Bonferroni corrected) revealed that adults’ PSE\n    estimates for the two objects were significantly different ( M difference = 3.80°; t [39] =\n    4.07, p corrected < 0.001, d = 1.3, 95% CI [1.62, 5.98], BF 10 = 35.61; Fig. 3 B)\n  statistics:\n  - about: object main effect\n    test: mixed-factor ANOVA\n    statistic: F(1, 39) = 4.58, partial eta squared = 0.11, BF10 = 1.26\n    p: 0.039\n  - about: age group main effect\n    test: mixed-factor ANOVA\n    statistic: F(1, 39) = 17.15, partial eta squared = 0.31, BF10 = 101.87\n    p: 0.001\n    p_relation: \"<\"\n  - about: object by age group interaction\n    test: mixed-factor ANOVA\n    statistic: F(1, 39) = 15.65, partial eta squared = 0.29\n    p: 0.001\n    p_relation: \"<\"\n  - about: adults, object difference\n    test: post hoc t-test\n    statistic: t(39) = 4.07, d = 1.3, BF10 = 35.61\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: 1.62\n      high: 5.98\n      unit: degrees\n    n: 18 adults\n  - about: children, object difference\n    test: post hoc t-test\n    statistic: t(39) = -1.37, d = 0.44, BF10 = 0.52\n    p: 0.357\n    corrected: Bonferroni\n    ci:\n      level: 0.95\n      low: -3.06\n      high: 0.80\n      unit: degrees\n    n: 23 children\n  expected:\n  - quantity: adults, PSE of the more stable object minus the less stable one\n    value: 3.80\n    tolerance: 2.18\n    unit: degrees\n  - quantity: children, the same difference\n    value: -1.13\n    tolerance: 1.93\n    unit: degrees\n  criterion: Tolerances are the half-widths of the paper's 95% CIs. A mixed ANOVA of\n    participant-object PSEs, object within and age group between subjects (18 adults, 23\n    children, error df 39), post hoc object contrasts per age group on the pooled error (df 39),\n    Bonferroni-corrected for two. The difference is taken as the more stable object (larger\n    ground-truth critical angle) minus the less stable, the sign the paper uses for the models\n    in 2B (\"a more stable object had a larger PSE estimate\", Experiment 2, paragraph 2).\n    Reproduced when, under one PSE reading, the object effect has p < 0.05, the age effect and\n    interaction p < 0.001, the adults' contrast p < 0.001 (corrected) and the children's p >=\n    0.05, and both differences are within tolerance. Partially reproduced when the interaction\n    and the adults' contrast hold but another part does not.\n- id: sfig1-adults-more-accurate\n  statement: In every experiment adults are more accurate than children at judging the falling\n    direction.\n  source: Supplementary Information, Supplemental Figure 1 legend\n  quote: In both experiments, adults performed better than children (ps < .001; Exp. 1A: ηp 2 =\n    .37; Exp. 1B: ηp 2 = .45; Exp. 2A: η 2= . 27; Exp. 2B: η 2= . 54).\n  statistics:\n  - about: Experiment 1A\n    statistic: partial eta squared = .37\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 1B\n    statistic: partial eta squared = .45\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2A\n    statistic: eta squared = .27\n    p: 0.001\n    p_relation: \"<\"\n  - about: Experiment 2B\n    statistic: eta squared = .54\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: Experiment 1A, partial eta squared of age group\n    value: 0.37\n    tolerance: 0.037\n  - quantity: Experiment 1B, partial eta squared of age group\n    value: 0.45\n    tolerance: 0.045\n  - quantity: Experiment 2A, eta squared of age group\n    value: 0.27\n    tolerance: 0.027\n  - quantity: Experiment 2B, eta squared of age group\n    value: 0.54\n    tolerance: 0.054\n  criterion: Accuracy is not defined in the paper; a trial is taken as correct when the response\n    matches the ground-truth side for its tilt (green mat when the tilt angle passes the critical\n    angle toward falling, as in Figure 1A), trials exactly at the critical angle left out. The\n    test is not named; the effect sizes suggest an ANOVA with age group as a factor. Readings\n    (a) a one-way ANOVA of per-participant accuracy on age group, and (b) a mixed ANOVA of\n    per-participant, per-object accuracy with object within and age group between subjects.\n    Reproduced when, under one reading, adults are more accurate in all four experiments with p\n    < 0.001; partially reproduced when that holds in two or three. The effect sizes are compared\n    with their expected values and reported.\n- id: si-exp1a-age-interaction\n  statement: In Experiment 1A the effect of object on PSE interacts with age group; children have\n    lower PSEs than adults for the object with the lowest aspect ratio (by 11.99 degrees) and for\n    no other object.\n  source: Supplementary Information, Age group analyses, paragraph 1\n  quote: a significant interaction between object and age group (p < .001, ηp2 = .245), such that\n    children had lower PSE estimates compared to adults for the object with the lowest aspect\n    ratio (Mchildren – adults = -11.99°, t[37] = - 2.85, p = .007, d = .94)\n  statistics:\n  - about: object main effect\n    test: mixed ANOVA, Greenhouse-Geisser corrected\n    statistic: F(2.64, 72.04) = 140.60, partial eta squared = .792\n    p: 0.792\n  - about: object by age group interaction\n    test: mixed ANOVA, Greenhouse-Geisser corrected\n    statistic: partial eta squared = .245\n    p: 0.001\n    p_relation: \"<\"\n  - about: children against adults, lowest aspect-ratio object\n    test: t-test\n    statistic: t(37) = -2.85, d = .94\n    p: 0.007\n    n: 19 children and 20 adults\n  expected:\n  - quantity: children minus adults, PSE for the lowest aspect-ratio object\n    value: -11.99\n    tolerance: 1.20\n    unit: degrees\n  criterion: A mixed ANOVA of participant-object PSEs, object within and age group between\n    subjects, Greenhouse-Geisser corrected, then per-object t-tests of children against adults\n    (df 37). The p = .792 printed for the object effect repeats its eta squared and is a typo; the\n    object effect is judged at p < 0.05. Whether the per-object t-tests are corrected is not\n    said; readings (a) uncorrected and (b) Bonferroni over four objects. Reproduced when, under\n    one PSE reading and one test reading, the interaction has p < 0.001, the difference for the\n    lowest aspect-ratio object (smallest height over base) is within tolerance with p < 0.05,\n    and no other object differs at p < 0.05.\n- id: si-exp1b-no-age-effect\n  statement: In Experiment 1B there is a main effect of object on PSE but no effect of age group\n    and no object by age group interaction.\n  source: Supplementary Information, Age group analyses, paragraph 2\n  quote: Experiment 1B similarly revealed a significant main effect of object, F(1.3, 41.68) =\n    72.68, p < .001, ηp2 = .694. There was no effect of age group (p = .686, ηp 2 = .005), nor an\n    interaction between object and age group (p = .059, ηp2 = .098).\n  statistics:\n  - about: object main effect\n    test: mixed ANOVA, Greenhouse-Geisser corrected\n    statistic: F(1.3, 41.68) = 72.68, partial eta squared = .694\n    p: 0.001\n    p_relation: \"<\"\n  - about: age group\n    test: mixed ANOVA\n    statistic: partial eta squared = .005\n    p: 0.686\n  - about: object by age group interaction\n    test: mixed ANOVA\n    statistic: partial eta squared = .098\n    p: 0.059\n  criterion: The absence parts are judged on the paper's test, a mixed ANOVA of\n    participant-object PSEs, object within and age group between subjects, Greenhouse-Geisser\n    corrected (as stated for 1A in the same section). Reproduced when the object effect has p <\n    0.001 and the age effect and interaction have p >= 0.05; not reproduced when either of the\n    latter has p < 0.05. Under every PSE reading; the effect sizes are reported.\n- id: si-exp2b-children-lower-both\n  statement: In Experiment 2B children's PSEs are lower than adults' for both objects (by 4.79\n    and 9.72 degrees).\n  source: Supplementary Information, Age group analyses, paragraph 4\n  quote: Post hoc analyses revealed that children’s PSE estimates were significantly lower than\n    those of adults’ for both objects\n  statistics:\n  - about: left object of Supplemental Figure 3-2B\n    test: post hoc t-test\n    statistic: t(39) = -2.99, d = .96\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: right object of Supplemental Figure 3-2B\n    test: post hoc t-test\n    statistic: t(39) = -4.66, d = 1.49\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  expected:\n  - quantity: children minus adults, one object\n    value: -4.79\n    tolerance: 0.48\n    unit: degrees\n  - quantity: children minus adults, other object\n    value: -9.72\n    tolerance: 0.97\n    unit: degrees\n  criterion: Per-object contrasts of children against adults on the pooled error of the 2B mixed\n    ANOVA (df 39), Bonferroni-corrected. Which object is \"left\" in Supplemental Figure 3-2B is not\n    stated in the text, so the two values are matched to the objects either way. A corrected p\n    below .001 for t(39) = -2.99 is not consistent with that t; the claim is judged on p < 0.05\n    corrected. Reproduced when both differences are negative with p < 0.05 and, under one PSE\n    reading, both are within tolerance.\n- id: si-children-age-no-difference\n  statement: Five- and six-year-old children do not differ in PSE in any experiment, so they are\n    pooled.\n  source: Supplementary Information, Child sample; Results, Analytical approach, paragraph 4\n  quote: The results revealed no significant differences in the two age groups in Experiment 1A,\n    F(1, 68.7) = .31, p = .581; Experiment 1B, F(1, 9.75) = 2.94, p = .12; Experiment 2A, F(1,\n    35.8) < 1, p = .683, and Experiment 2B, F(1, 43.5) = .02, p = .887.\n  statistics:\n  - about: Experiment 1A\n    test: one-way ANOVA\n    statistic: F(1, 68.7) = .31\n    p: 0.581\n  - about: Experiment 1B\n    test: one-way ANOVA\n    statistic: F(1, 9.75) = 2.94\n    p: 0.12\n  - about: Experiment 2A\n    test: one-way ANOVA\n    statistic: F(1, 35.8) < 1\n    p: 0.683\n  - about: Experiment 2B\n    test: one-way ANOVA\n    statistic: F(1, 43.5) = .02\n    p: 0.887\n  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA per experiment of PSE\n    on age (5 against 6 years). The fractional denominator df point to Welch's one-way ANOVA, and\n    the 1A df (68.7 with 19 children) to child-object PSEs as the unit; that is the test used.\n    Age in years from the dataset's ages (floor of age). Reproduced when p >= 0.05 in all four\n    experiments; not reproduced when any has p < 0.05. Under every PSE reading; the F values and\n    df are reported.\n- id: si-adults-no-order-effect\n  statement: For adults who did Experiments 2A and 2B, the order of the two experiments has no\n    effect.\n  source: Supplementary Information, Order effect; Results, Analytical approach, paragraph 4\n  quote: The results revealed no order effect, F(1, 16) = .034, p = .855\n  statistics:\n  - test: ANOVA\n    statistic: F(1, 16) = .034\n    p: 0.855\n    n: 18 adults\n  criterion: A claim of absence, judged on the paper's test, an ANOVA with order as a\n    between-subject factor (df 1, 16 for 18 adults). The dependent variable is not named; it is\n    taken as each adult's mean PSE over the four objects of 2A and 2B, with a mixed ANOVA\n    including experiment and object as within factors shown as a variant. Reproduced when the\n    order effect has p >= 0.05; not reproduced when p < 0.05.\n- id: exp2a-height-check\n  statement: In the height check of Experiment 2A, children discriminate the two objects by\n    height.\n  source: Methods, Experiment 2, paragraph 2\n  quote: Analyses of these trials confirmed that children discriminated the two objects according\n    to their height, t (21) = 3.17, p = 0.005, d = 0.68.\n  statistics:\n  - test: t-test\n    statistic: t(21) = 3.17, d = 0.68\n    p: 0.005\n    n: 22 children\n  criterion: The test is not named beyond a t-test with df 21 (22 children, more than the 20\n    kept). Read as a one-sample t-test of each child's proportion correct over the two height\n    trials against chance (0.5), over the children with height-check data, readings (a) all\n    children with such data, (b) the 20 kept. Reproduced when, under one reading, the mean is\n    above 0.5 with p < 0.05; the t value and n are reported.\n- id: fig3c-exp1a-model-trends\n  statement: In Experiment 1A the PSEs of the centroid, height, T/B ratio and ResNet-50 models\n    decrease across objects (b = -24.21, -25.31, -4.22, -38.33), like humans, and the base\n    model's do not (b = 0.19, p = 0.092).\n  source: Results, Models' estimates of falling direction, Experiment 1, paragraph 1; Figure 3C\n  quote: In Experiment 1A, these analyses revealed that all models, except the base model ( b =\n    0.19, p = 0.092), exhibited PSE estimates that decreased as a function of object type\n    (centroid [ b = − 24.21, p < 0.001]; height [ b = − 25.31, p < 0.001], T/B ratio [ b = −\n    4.22, p < 0.001]; ResNet-50 [ b = − 38.33, p < 0.001])\n  statistics:\n  - about: base\n    test: trend analysis with polynomial contrasts, as regression\n    statistic: b = 0.19\n    p: 0.092\n  - about: centroid\n    test: trend analysis with polynomial contrasts, as regression\n    statistic: b = -24.21\n    p: 0.001\n    p_relation: \"<\"\n  - about: height\n    test: trend analysis with polynomial contrasts, as regression\n    statistic: b = -25.31\n    p: 0.001\n    p_relation: \"<\"\n  - about: T/B ratio\n    test: trend analysis with polynomial contrasts, as regression\n    statistic: b = -4.22\n    p: 0.001\n    p_relation: \"<\"\n  - about: ResNet-50\n    test: trend analysis with polynomial contrasts, as regression\n    statistic: b = -38.33\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: centroid model, linear trend\n    value: -24.21\n    tolerance: 2.42\n  - quantity: height model, linear trend\n    value: -25.31\n    tolerance: 2.53\n  - quantity: T/B ratio model, linear trend\n    value: -4.22\n    tolerance: 0.42\n  - quantity: ResNet-50, linear trend\n    value: -38.33\n    tolerance: 3.83\n  - quantity: base model, linear trend\n    value: 0.19\n    tolerance: 0.019\n  data: with_inputs\n  criterion: Model PSEs as in the opening comment (ResNet-50 needs the pretrained ImageNet\n    weights). The regression's observations for a model are not stated; readings (a) the 1000\n    resample PSEs per object and (b) PSEs from bootstrap resamples of the aggregated predictions.\n    Object order and contrast scale as in fig3b-exp1a-linear-trend. Reproduced when, under one\n    combination, the signs and significance (p < 0.001 for the four, p >= 0.05 for base) match\n    the paper and the four negative coefficients are within tolerance; partially reproduced\n    when signs and significance match but coefficients do not. The base coefficient's 10%\n    tolerance is reported, not required, as it rests on a near-zero value.\n- id: fig3c-exp1b-model-trends\n  statement: In Experiment 1B the centroid, height and ResNet-50 models' PSEs decrease across\n    objects like humans (b = -23.86, -25.72, -12.42), while the base and T/B ratio models show\n    the opposite trend (b = 2.97, 2.18).\n  source: Results, Models' estimates of falling direction, Experiment 1, paragraph 1; Figure 3C\n  quote: In Experiment 1B, centroid [ b = − 23.86, p < 0.001], height [ b = − 25. 72, p < 0.001],\n    and ResNet-50 [ b = − 12.42, p < 0.001]) models similarly exhibited PSE estimates that\n    decreased as a function of object type, like humans. Base ( b = 2.97, p < 0.001) and T/B\n    ratio ( b = 2.18, p < 0.001) models, however, showed the opposite trends\n  statistics:\n  - about: centroid\n    statistic: b = -23.86\n    p: 0.001\n    p_relation: \"<\"\n  - about: height\n    statistic: b = -25.72\n    p: 0.001\n    p_relation: \"<\"\n  - about: ResNet-50\n    statistic: b = -12.42\n    p: 0.001\n    p_relation: \"<\"\n  - about: base\n    statistic: b = 2.97\n    p: 0.001\n    p_relation: \"<\"\n  - about: T/B ratio\n    statistic: b = 2.18\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: centroid model, linear trend\n    value: -23.86\n    tolerance: 2.39\n  - quantity: height model, linear trend\n    value: -25.72\n    tolerance: 2.57\n  - quantity: ResNet-50, linear trend\n    value: -12.42\n    tolerance: 1.24\n  - quantity: base model, linear trend\n    value: 2.97\n    tolerance: 0.30\n  - quantity: T/B ratio model, linear trend\n    value: 2.18\n    tolerance: 0.22\n  data: with_inputs\n  criterion: As for fig3c-exp1a-model-trends, with the three objects of 1B. Reproduced when all\n    five signs match with p < 0.001 and, under one reading, all five coefficients are within\n    tolerance; partially reproduced when the signs and significance match only.\n- id: fig3c-exp2a-models\n  statement: In Experiment 2A the centroid model does not distinguish the two objects (difference\n    -0.15 degrees), while the base (-8.20), height (-12.63), T/B ratio (25.85) and ResNet-50\n    (8.40) models give different PSEs to the two objects.\n  source: Results, Models' estimates of falling direction, Experiment 2, paragraph 1; Figure 3C\n  quote: Specifically, like humans, the PSEs for the two objects were not significantly different\n    for the centroid ( M difference = − 0.15°) model. Unlike humans, however, the models of base (\n    M difference = − 8.20°), height ( M difference = − 12.63°), and T/B ratio ( M difference =\n    25.85°) incorrectly discriminated between the two objects’ PSE estimates\n  expected:\n  - quantity: centroid model, PSE difference\n    value: -0.15\n    tolerance: 1.0\n    unit: degrees\n  - quantity: base model, PSE difference\n    value: -8.20\n    tolerance: 0.82\n    unit: degrees\n  - quantity: height model, PSE difference\n    value: -12.63\n    tolerance: 1.26\n    unit: degrees\n  - quantity: T/B ratio model, PSE difference\n    value: 25.85\n    tolerance: 2.59\n    unit: degrees\n  - quantity: ResNet-50, PSE difference\n    value: 8.40\n    tolerance: 0.84\n    unit: degrees\n  data: with_inputs\n  criterion: The centroid tolerance is 1 degree, not 10% of a near-zero value, as the claim is\n    that the difference is negligible (the angles are tested in 5-degree steps). Object order for\n    the sign is that of Figure 3A, unseen; the signs are taken as the paper prints them under a\n    single order shared by all models, either order allowed. The test of significance is not\n    named; readings (a) a t-test over the 1000 resample PSEs per object and (b) whether the 95%\n    bootstrap CI of the difference excludes zero. Reproduced when, under one reading, the\n    centroid difference is within tolerance and not significant, and the other four are within\n    tolerance and significant; partially reproduced when the centroid difference is the\n    smallest in magnitude and the others are significant.\n- id: fig3c-exp2b-models\n  statement: In Experiment 2B the centroid (3.84 degrees), T/B ratio (2.75) and ResNet-50 (8.8)\n    models give the more stable object a larger PSE, while the base (-1.18) and height (-1.40)\n    models show the opposite pattern.\n  source: Results, Models' estimates of falling direction, Experiment 2, paragraph 2; Figure 3C\n  quote: revealed that the centroid model ( M difference = 3.84°), T/B ratio model ( M difference\n    = 2.75°), and ResNet-50 ( M difference = 8.8°) correctly showed differences in PSE estimates\n    between the two objects, such that a more stable object had a larger PSE estimate than a less\n    stable object. By contrast, base ( M difference = − 1.18°) and height ( M difference = −\n    1.40°) models showed opposite patterns in PSE estimates\n  expected:\n  - quantity: centroid model, more minus less stable\n    value: 3.84\n    tolerance: 0.38\n    unit: degrees\n  - quantity: T/B ratio model, more minus less stable\n    value: 2.75\n    tolerance: 0.28\n    unit: degrees\n  - quantity: ResNet-50, more minus less stable\n    value: 8.8\n    tolerance: 0.88\n    unit: degrees\n  - quantity: base model, more minus less stable\n    value: -1.18\n    tolerance: 0.12\n    unit: degrees\n  - quantity: height model, more minus less stable\n    value: -1.40\n    tolerance: 0.14\n    unit: degrees\n  data: with_inputs\n  criterion: Differences are the more stable object's PSE minus the less stable one's (larger\n    ground-truth critical angle first), as the quote defines. Reproduced when all five signs\n    match and, under one model-PSE reading, all values are within tolerance; partially\n    reproduced when the signs match only.\n- id: geometric-regression\n  statement: Human proportions of falling responses are well fit by the four geometric models\n    together (adults R2 = 0.88, children 0.83); the centroid and height are significant\n    predictors in both age groups and base and T/B ratio are not.\n  source: Results, Geometric models, paragraph 1\n  quote: Regression analyses revealed that human performance was well fit by all the geometric\n    models altogether (base, centroid, height and T/B ratio; Adults: R 2 = 0.88; Children: R 2 =\n    0.83).\n  statistics:\n  - about: adults, centroid\n    test: multiple regression\n    statistic: b = 0.52\n    p: 0.001\n    p_relation: \"<\"\n  - about: children, centroid\n    test: multiple regression\n    statistic: b = 0.24\n    p: 0.004\n  - about: adults, height\n    test: multiple regression\n    statistic: b = 0.28\n    p: 0.002\n  - about: children, height\n    test: multiple regression\n    statistic: b = 0.22\n    p: 0.013\n  - about: adults, base\n    test: multiple regression\n    statistic: b = -0.02, BF01 = 16.7\n    p: 0.787\n  - about: children, base\n    test: multiple regression\n    statistic: b = 0.12, BF01 = 3.97\n    p: 0.122\n  - about: adults, T/B ratio\n    test: multiple regression\n    statistic: b = 0.07, BF01 = 9.90\n    p: 0.327\n  - about: children, T/B ratio\n    test: multiple regression\n    statistic: b = 0.10, BF01 = 4.26\n    p: 0.134\n  expected:\n  - quantity: adults, R2\n    value: 0.88\n    tolerance: 0.088\n  - quantity: children, R2\n    value: 0.83\n    tolerance: 0.083\n  - quantity: adults, centroid coefficient\n    value: 0.52\n    tolerance: 0.052\n  - quantity: children, centroid coefficient\n    value: 0.24\n    tolerance: 0.024\n  - quantity: adults, height coefficient\n    value: 0.28\n    tolerance: 0.028\n  - quantity: children, height coefficient\n    value: 0.22\n    tolerance: 0.022\n  data: dataset\n  criterion: Per age group, a multiple regression of the human proportion of green-mat responses\n    on the four geometric models' proportions, one row per object and tilt (\"the number of\n    responses to the green mat/the number of trials of each object at each tilt\", Using the\n    geometric models, paragraph 2). Open, with readings. The human proportion; (a) pooled over\n    all trials of the age group, (b) the mean over participants of their proportions. The rows;\n    (a) all object-tilt pairs of the four experiments (11 objects, about 138 as in the scene\n    image set), (b) per experiment, pooled. Tilts shown at both sides pooled. The model\n    proportions are the share of the 1000 resamples predicting the green mat, from the\n    geometric-model outputs (the dataset's, or retrained as in the opening comment). Reproduced\n    when, under one reading, both R2 values are within tolerance, centroid and height are\n    positive with p < 0.05 in both age groups and base and T/B ratio have p >= 0.05 in both;\n    partially reproduced when the pattern of significance holds but the values do not.\n- id: fig4ab-vpa-centroid-height\n  statement: Variance partitioning of centroid and height shows that their shared variance is\n    most of the explained variance (adults 93.60%, children 94.37%), and the centroid's unique\n    variance exceeds height's in adults (by 3.5%, p < 0.001) but not in children (1.0%, p =\n    0.159).\n  source: Results, Geometric models, paragraph 2; Figure 4A and 4B\n  quote: In adults, the shared variance for the two predictors explained most of the total\n    explainable variance (93.60%). In children, the shared variance for the two predictors was\n    also the majority of the total explainable variance (94.37%).\n  statistics:\n  - about: adults, unique variance of centroid against height\n    test: permutation test, 1000 permutations\n    p: 0.001\n    p_relation: \"<\"\n  - about: children, unique variance of centroid against height\n    test: permutation test, 1000 permutations\n    p: 0.159\n  expected:\n  - quantity: adults, shared share of explained variance\n    value: 93.60\n    tolerance: 9.36\n    unit: percent\n  - quantity: children, shared share of explained variance\n    value: 94.37\n    tolerance: 9.44\n    unit: percent\n  - quantity: adults, centroid minus height unique variance\n    value: 3.5\n    tolerance: 0.35\n    unit: percent\n  - quantity: children, centroid minus height unique variance\n    value: 1.0\n    tolerance: 0.1\n    unit: percent\n  depends_on:\n  - geometric-regression\n  criterion: Variance partitioning with two predictors, centroid and height model proportions,\n    on the rows and human proportions of geometric-regression; R2 of each alone and of both give\n    unique and shared parts, and the shared part over the full R2 is the share. The permutation\n    scheme is not described; readings (a) permuting the human proportions across rows 1000 times\n    and comparing the observed difference of unique variances with the null, and (b) permuting\n    the labels of the two predictors within rows. Whether the 3.5% and 1.0% are shares of the\n    explained or of the total variance is open; both are computed. A 10% tolerance on the shares\n    near 94% is loose; the values are reported. Reproduced when, under one reading, the shared\n    shares are within tolerance, the adult difference is positive with p < 0.05 and the\n    children's p >= 0.05.\n- id: resnet-regression-vpa\n  statement: ResNet-50 fits human responses relatively well (adults R2 = 0.80, b = 0.79; children\n    R2 = 0.69, b = 0.60); in a variance partitioning with the centroid and height models the\n    shared variance is most of the explained variance (83.13% and 83.21%), and the unique\n    variances of centroid, height and ResNet-50 do not differ.\n  source: Results, ResNet-50, paragraph 2; Figure 4C and 4D\n  quote: Regression analyses comparing the response patterns of humans and ResNet-50 revealed\n    relatively good fit to human performance in both age groups (adults: R 2 = 0.80, b = 0.79, p\n    < 0.001; children: R 2 = 0.69, b = 0.60, p < 0.001).\n  statistics:\n  - about: adults, ResNet-50 regression\n    test: regression\n    statistic: R2 = 0.80, b = 0.79\n    p: 0.001\n    p_relation: \"<\"\n  - about: children, ResNet-50 regression\n    test: regression\n    statistic: R2 = 0.69, b = 0.60\n    p: 0.001\n    p_relation: \"<\"\n  - about: unique variances of centroid, height and ResNet-50\n    test: permutation test\n    p: 0.05\n    p_relation: \">\"\n  expected:\n  - quantity: adults, R2\n    value: 0.80\n    tolerance: 0.08\n  - quantity: adults, b\n    value: 0.79\n    tolerance: 0.079\n  - quantity: children, R2\n    value: 0.69\n    tolerance: 0.069\n  - quantity: children, b\n    value: 0.60\n    tolerance: 0.06\n  - quantity: adults, shared share of explained variance\n    value: 83.13\n    tolerance: 8.31\n    unit: percent\n  - quantity: children, shared share of explained variance\n    value: 83.21\n    tolerance: 8.32\n    unit: percent\n  data: with_inputs\n  depends_on:\n  - geometric-regression\n  - fig4ab-vpa-centroid-height\n  criterion: Simple regression of human proportions on ResNet-50's proportions, rows and readings\n    as in geometric-regression; ResNet-50 outputs need the pretrained ImageNet weights. Then\n    variance partitioning with three predictors (centroid, height, ResNet-50), \"shared variation\n    between models\" read as (a) all variance shared by two or more predictors and (b) the part\n    shared by all three. The absence of differences among unique variances is judged on the\n    permutation test as read in fig4ab-vpa-centroid-height, pairwise for the three, at p >=\n    0.05 each. Reproduced when, under one reading, R2 and b are within tolerance with p < 0.001,\n    the shares within tolerance and no pairwise unique-variance difference has p < 0.05.\n- id: fig5-resnet-geometry-correlation\n  statement: The first 15 principal components of ResNet-50's features (90% of variance) are\n    correlated with every geometric feature (weighted correlations different from zero), and\n    most with the centroid; the model types differ (F(3, 3996) = 364.80).\n  source: Results, Correlations between ResNet-50 and the geometric models, paragraphs 1 and 2;\n    Figure 5\n  quote: Post hoc analyses showed that the centroid model had a higher correlation coefficient\n    than all other models ( ps < 0.001).\n  statistics:\n  - about: each weighted coefficient against zero\n    test: one-sample t-test\n    p: 0.001\n    p_relation: \"<\"\n  - about: model type\n    test: ANOVA\n    statistic: F(3, 3996) = 364.80, partial eta squared = 0.83\n    p: 0.001\n    p_relation: \"<\"\n  - about: centroid against each other model\n    test: post hoc\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: number of principal components retaining 90% of variance\n    value: 15\n    tolerance: 0\n  data: with_inputs\n  criterion: ResNet-50 AvgPool features of the 138 scene images (pretrained ImageNet weights),\n    PCA keeping 90% of variance; per bootstrap resample of images (1000), the correlation of\n    each component with each geometric feature over images, weighted by the component's\n    explained variance and averaged over the 15 components (Correlations, paragraph 1). Open,\n    with readings. Whether absolute correlations are used (a component's sign is arbitrary);\n    (a) absolute, (b) signed. The weighting; (a) weights summing to one, (b) raw explained\n    variance ratios. The ANOVA is one-way on the 4 by 1000 weighted coefficients (df 3, 3996, as\n    printed); the post hoc test is taken as Tukey's HSD. Reproduced when, under one reading, 15\n    components are kept, all four coefficients differ from zero at p < 0.001 and the centroid's\n    is the largest, higher than each other's at p < 0.001.\n- id: si-rt-no-simulation-effect\n  statement: Reaction times do not differ between judging a fall to the ground and onto the table\n    (2.24 against 2.29 s), with tilt angle as covariate, contrary to a simulation account; on\n    correct trials alone ground responses are faster (2.14 against 2.34 s).\n  source: Supplementary Information, Human observers' reaction times, paragraph 2; Supplemental\n    Figure 4A\n  quote: Importantly, however, there was no significant difference between falling to the ground\n    or onto the table (F[1, 2677] = 1.47, p = .224, BF01 = 10.87; Supplemental Figure 4A).\n  statistics:\n  - about: response type, all trials\n    test: ANCOVA\n    statistic: F(1, 2677) = 1.47, BF01 = 10.87\n    p: 0.224\n  - about: response type, correct trials\n    test: ANCOVA\n    statistic: F(1, 2071) = 15.19\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: mean RT, ground responses\n    value: 2.24\n    tolerance: 0.224\n    unit: s\n  - quantity: mean RT, table responses\n    value: 2.29\n    tolerance: 0.229\n    unit: s\n  - quantity: mean RT, ground responses, correct trials\n    value: 2.14\n    tolerance: 0.214\n    unit: s\n  - quantity: mean RT, table responses, correct trials\n    value: 2.34\n    tolerance: 0.234\n    unit: s\n  criterion: RTs above 10 s and beyond 2.5 SD of the participant's mean trimmed per participant;\n    an ANCOVA with response type and age group as fixed factors and tilt angle as covariate. The\n    absence part is judged on that test at p >= 0.05. Open, with readings. The unit, since df\n    2677 is far fewer than the trials; (a) per participant, object, angle and response mean RTs,\n    (b) per participant, angle and response mean RTs. The experiments included; (a) all four,\n    (b) those the dataset gives RTs for. A correct trial is one matching the ground-truth side\n    (15% of trials lost, a check). Reproduced when, under one reading, the all-trial response\n    effect has p >= 0.05 and the correct-trial effect p < 0.001 with ground faster, and the\n    means are within tolerance; the residual df are reported against 2677 and 2071. Not\n    reproduced when the all-trial effect has p < 0.05 under the reading whose df come closest.\n- id: si-rt-proportion-of-falling\n  statement: RTs do not differ between tilts with a low (below 50%) and a high (above 50%)\n    proportion of falling responses; RT rises with the proportion of falling in the low range (b\n    = .51) but not in the high range (b = -.12).\n  source: Supplementary Information, Human observers' reaction times, paragraphs 3 and 5;\n    Supplemental Figures 4B and 5\n  quote: Results revealed that proportion of falling responses was a significant predictor of RT\n    in the low proportion case (b = .51, p = .014; see Supplemental Figure 5A). This was not the\n    case, however, in the high proportion case (b = -.12, p = .545; see Supplemental Figure 5B)\n  statistics:\n  - about: low against high proportion of falling, all trials\n    test: ANCOVA\n    statistic: F(1, 2237) = .27, BF01 = 14.28\n    p: 0.602\n  - about: low against high proportion, correct trials\n    test: ANCOVA\n    statistic: F(1, 2303) = 14.98\n    p: 0.001\n    p_relation: \"<\"\n  - about: proportion of falling, low range\n    test: linear mixed model\n    statistic: b = .51\n    p: 0.014\n  - about: proportion of falling, high range\n    test: linear mixed model\n    statistic: b = -.12\n    p: 0.545\n  expected:\n  - quantity: low-range coefficient of proportion of falling\n    value: 0.51\n    tolerance: 0.051\n  - quantity: high-range coefficient of proportion of falling\n    value: -0.12\n    tolerance: 0.012\n  - quantity: mean RT, low proportion, correct trials\n    value: 2.30\n    tolerance: 0.23\n    unit: s\n  - quantity: mean RT, high proportion, correct trials\n    value: 2.11\n    tolerance: 0.211\n    unit: s\n  depends_on:\n  - si-rt-no-simulation-effect\n  criterion: Trimming, covariate and unit readings as in si-rt-no-simulation-effect. The\n    proportion of falling is the proportion of green-mat responses per object and tilt; open\n    whether it is (a) per participant or (b) per age group; cells at exactly 50% dropped. The\n    low-high comparison is an ANCOVA as before, judged for absence at p >= 0.05; the mixed models\n    have proportion, age group and angle as fixed effects and a random intercept per participant.\n    Reproduced when, under one reading, the all-trial low-high effect has p >= 0.05, the\n    correct-trial effect has p < 0.001 with low slower, the low-range coefficient is positive\n    with p < 0.05 and the high-range coefficient has p >= 0.05; the coefficients are compared\n    with their expected values and reported.\n"
}
```

```
File created successfully at: claims/liu-2024-object.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/liu-2024-object.yaml paper/10.1038-s41598-024-51677-5.txt; grep -n "—\|rather" claims/liu-2024-object.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

The YAML breaks on quotes that contain a colon and a space. I'll put those three quotes in single quotes.

**Agent calls Bash**

```bash
python - <<'EOF'
import re
p='claims/liu-2024-object.yaml'
s=open(p).read()
lines=s.split('\n')
out=[];i=0
while i<len(lines):
    l=lines[i]
    m=re.match(r'^(\s*)(- )?(quote|statement|criterion|source|inferred): (.*)$',l)
    if m and not m.group(4).startswith(("'",'"')):
        ind=len(m.group(1))+(2 if m.group(2) else 0)
        block=[m.group(4)];j=i+1
        while j<len(lines) and lines[j].startswith(' '*(ind+2)) and not re.match(r'^\s*(- )?\w+:( |$)',lines[j][ind:]) :
            block.append(lines[j]);j+=1
        text=' '.join(b.strip() for b in block)
        if ': ' in text or text.endswith(':') or ' #' in text:
            print('fix',lines[i][:60])
            first=block[0].replace("'","''")
            rest=[b.replace("'","''") for b in block[1:]]
            out.append(l[:l.index(m.group(4))]+"'"+first+("" if rest else "'"))
            for k,b in enumerate(rest):
                out.append(b+("'" if k==len(rest)-1 else ""))
            i=j;continue
    out.append(l);i+=1
open(p,'w').write('\n'.join(out))
EOF
python tools/claims_check.py claims/liu-2024-object.yaml paper/10.1038-s41598-024-51677-5.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/liu-2024-object.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/liu-2024-object.yaml'))['claims']
print(len(d),sum('criterion' in c for c in d),sum('statistics' in c for c in d),sum('expected' in c for c in d))"
```

```
24 24 21 16
```

**Agent**

I wrote `claims/liu-2024-object.yaml`. The quote checker reports 24 claims, 24 quotes, 75 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC10799025): main text and Methods, plus the publisher's Supplementary Information (MOESM1 docx). There was no PDF, so I saw the figure legends but not the figures. The paper links no code repository. Its only code is the "supplemental scripts" on OSF:q4yce, which is the dataset itself, so under the rules I did not open them. They may settle several of the open details below, and the author should read them.

**Claims:** 24 in all, each with a quote and a criterion; 21 have statistics and 16 have expected values. They cover:
- **Humans against ground truth:** the safe-side bias; adults more accurate than children.
- **Models against ground truth:** models score above the ground truth and closer to it than humans.
- **Human trends and object tests:** linear trends in 1A and 1B; no object effect in 2A; the object by age interaction in 2B; the age-group analyses from the supplement; no difference between 5- and 6-year-olds; no order effect in adults; the height check.
- **Model results:** model trends in 1A and 1B and model differences in 2A and 2B; the regression of human responses on the geometric models; variance partitioning; the ResNet-50 regression and variance partitioning; the ResNet-50 principal-component correlations.
- **Reaction times (supplement):** two claims.

The six ResNet-50 and all-model claims are `data: with_inputs`, because they need the pretrained ImageNet weights.

**Details the paper leaves open, and the readings named:**
- **Exclusions:** the dataset's own exclusion marks, or children with no PSE inside the tested tilt range.
- **PSE:**
  - Function shape: quickpsy defaults (cumulative normal), or logistic, since the paper calls the functions GLMs.
  - Value used: the fit's point estimate, or the mean of the 1000 bootstrap PSEs.
- **Trend analyses:**
  - Object order: the order of Figure 3A, which I could not see, so the dataset's object labels or descending critical angle.
  - Contrast scale: R's contr.poly or integer steps.
  - Model: ordinary least squares or repeated measures.
- **Ground-truth tests:** the unit is either each participant-object difference or each participant's mean. The test for "models closer than humans" is not named.
- **Model PSEs:**
  - The SVM settings are not fixed: C, how "leave-one-out" and "k-fold = 5" combine, what is resampled, and whether the PCA applies to the geometric features too.
  - The significance test for model differences: a t-test over resamples, or whether the bootstrap CI excludes zero.
- **Regressions:** human proportions pooled over trials or averaged over participants; rows taken over all 138 object-tilt pairs or per experiment.
- **Variance partitioning:** the permutation scheme; whether the unique-variance differences are shares of explained or of total variance; what counts as "shared" with three predictors.
- **ResNet-50 correlations:** absolute or signed correlations; how the weights are normalised; post hoc test taken as Tukey (a standard choice).
- **Accuracy (Supplemental Figure 1):** not defined; tested by a one-way ANOVA or a mixed ANOVA.
- **Order effect:** the dependent variable is not named.
- **Height check:** test against chance over 22 children or the 20 kept.
- **Reaction times:** the unit of analysis (df of 2677 is far below the trial count) and which experiments are included.

**Missing or inconsistent in the paper:**
- No object dimensions or ground-truth critical angles are printed, apart from the 8.5° difference in 2B; they are said to be on OSF.
- The supplement gives p = .792 for the 1A object effect; this is a typo repeating its effect size.
- The 2A object F is 0.83 in the main text and .023 in the supplement; I used the main text.
- In 2B, a corrected p below .001 does not fit t(39) = -2.99.
- The 2A children's difference is +0.2° but t = -0.23.
- The sign convention for the object differences depends on Figure 3A, which I could not see.

These are noted in the criteria.

## End of run

21 turns, 5 minutes, $1.56 at API prices, result: success.
