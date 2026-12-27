# kim-2020-mapping · claims · run 52003504563

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1} /^## .*(Author|author)/{f=0} f' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 20000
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0494-19.2020.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0494-19.2020.txt",
 "offset": 151
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers/datasets | grep -i kim; cat papers/datasets/kim-2020-mapping.yaml papers/kim-2020-mapping.yaml 2>/dev/null; grep -rl "SPARC:381\|sparc.*381" --include=*.yaml --include=*.json --include=*.md . | head; ls claims | grep -i kim; grep -il 'sparc' claims/*.yaml | head
```

```
total 104
drwxr-xr-x  2 runner runner  4096 Dec 26 20:32 .
drwxr-xr-x 20 runner runner  4096 Dec 26 20:33 ..
-rw-r--r--  1 runner runner 94875 Dec 26 20:32 10.1523-eneuro.0494-19.2020.txt
kim-2020-mapping.yaml
kim-2020.yaml
kim-2022.yaml
kim-2023.yaml
kim-2024-combinatorial.yaml
kim-2024.yaml
kim-2025-collateralization.yaml
kim-2025.yaml
kim-2026-learning.yaml
kim-2026.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1523/eneuro.0494-19.2020
title: Mapping of Sensory Nerve Subsets within the Vagal Ganglia and the Brainstem Using Reporter Mice
  for Pirt, TRPV1, 5-HT3, and Tac1 Expression
datasets:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/sparc-381.yaml; grep -n -A25 '381"' targets/sparc.json | head -60; grep -n -B3 -A20 'kim-2020-mapping' papers/manifest.yaml | head -60; head -60 claims/bardsley-2018.yaml; ls data* 2>/dev/null | head; grep -niE 'github|data availab|extended data|supplement' paper/*.txt | cut -c1-200; which pdftotext
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://api.pennsieve.io/discover/datasets/381" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('name','description','version','doi','tags','externalPublications','modelCount'): print(k,':',d.get(k))
u=d.get('readme'); print(u)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/kim-2020-mapping.yaml <<'EOF'
# Claims for Kim, Hadley, Patil and colleagues' paper of 2020 in eNeuro, "Mapping of Sensory Nerve
# Subsets within the Vagal Ganglia and the Brainstem Using Reporter Mice for Pirt, TRPV1, 5-HT3, and
# Tac1 Expression", doi:10.1523/eneuro.0494-19.2020, whose data are in SPARC:381.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
EOF
grep -n "Kim\|author" paper/*.txt | cut -c1-120 | head; curl -sS -m 60 "https://api.crossref.org/works/10.1523/eneuro.0494-19.2020" | python3 -I -c "
import json,sys
m=json.load(sys.stdin)['message']; print([a.get('family') for a in m['author']], m.get('relation'), m.get('update-to'))"
```

Result: the fetched text is not kept.

**Agent**

The full text is complete: main text, Methods, all legends and the published review synthesis. It mentions no supplement and links no code. I'm writing the claims now.

**Agent calls Bash**

```bash
cat > claims/kim-2020-mapping.yaml <<'EOF'
# Claims for Kim, Hadley, Maddison, Patil, Cha, Kollarik & Taylor-Clark (2020), eNeuro,
# doi:10.1523/eneuro.0494-19.2020, whose data are in SPARC:381.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC7294455, JATS flattened, in
# paper/10.1523-eneuro.0494-19.2020.txt): main text, Methods, all legends and the published review
# synthesis. The text mentions no supplement. No PDF and no figure images were supplied, so values
# printed or drawn only in a figure (the bars of Figs. 2 and 6, the mean diameters of Fig. 3, the
# curves of Figs. 14 and 15) were not read and no number is expected for them. The paper links no
# analysis code, so none was read.
#
# The dataset, by its archive title and description only: "Mapping of vagal sensory nerve
# populations and their brainstem projections in mice", confocal images of vagal ganglia and
# brainstem from TRPV1, Tac1, Pirt and 5HT3 Cre mice crossed with a reporter strain. The archive
# page also names two protocols.io protocols. The paper does not cite them, so they were not read
# and no method below comes from them. The archive's summary counts (36 animal subjects, 38 samples)
# were seen with the description. No file was opened.
#
# Data the paper used, as it reports them. Male and female mice, 6 to 8 weeks old.
# - Reporter strains: Pirt-Cre, 5-HT3-Cre, TRPV1-Cre and Tac1-Cre crossed with ROSA26-loxP-STOP-
#   loxP-tdTomato, giving Pirt-tdT, 5-HT3-tdT, TRPV1-tdT and Tac1-tdT ("tdT" is tdTomato).
# - Vagal ganglia: 20 um sections, immunostained for TRPV1, TRKA and TRKB, Olympus FV1200 confocal,
#   20x, z-stacks of "four to six different ganglia", n = 3 animals per strain (Figs. 1, 2, 4 to 6).
#   Diameters of tdT+ neurons: 1040 Pirt-tdT, 850 5-HT3-tdT, 501 TRPV1-tdT, 330 Tac1-tdT (Fig. 3).
# - Medulla: cleared whole mounts (Fig. 7); serial coronal sections of 30 or 40 um, Nikon Eclipse,
#   2x (Figs. 8 to 12; n = 8 Pirt-tdT, 6 5-HT3-tdT, 6 TRPV1-tdT, 5 Tac1-tdT); 40 um sections with
#   Nissl stain or anti-TRPV1, Andor Dragonfly (Figs. 13 to 15; n = 3 per strain in Fig. 15).
# - Left intraganglionic AAV9: AAV9-flex-GFP in 6 TRPV1-tdT and 8 Tac1-tdT mice (GFP seen in 4 and
#   5), AAV9-GFP with AAV9-flex-tdT in 2 TRPV1-Cre mice (seen in both) (Figs. 16 to 19).
# - Lungs: intratracheal rAAV-flex-tdT in 6 TRPV1-Cre and 3 Tac1-Cre mice (seen in 5 and 3)
#   (Fig. 20).
#
# Details the paper leaves open, named O1 to O8 and cited by the claims.
# O1 Pooling of counts. Percentages and ratios are given without a spread, from n = 3 animals per
#    strain. Readings (a) neurons pooled over all ganglia and animals of the strain; (b) the mean of
#    the animals' values. The AAV percentages of Fig. 16 are printed with pooled counts, so (a) is
#    the paper's own there.
# O2 What counts as a labelled neuron. The Methods say only that counts were made in Fiji on
#    projection images. No intensity threshold, minimum size, choice of sections or guard against
#    counting a neuron twice is given. The readings the text allows are (a) counting by eye on the
#    projection image and (b) an intensity threshold in Fiji. The paper's own counts, if deposited,
#    settle this and come first; an outcome from new counts rests on an assumption.
# O3 Nodose against jugular. The two ganglia are fused in mice. The paper assigned each neuron
#    "subjectively (although blinded to the marker being evaluated) based on the idiosyncratic gross
#    anatomy of each ganglion" (Discussion, paragraph 4). No boundary rule is given. The paper's own
#    labels, if deposited, come first; otherwise each neuron is assigned from the ganglion's gross
#    anatomy, blind to the marker, and the outcome rests on that assumption.
# O4 Form of the ANOVA. Methods and the Fig. 3 legend give "ANOVA with Sidak's multiple
#    comparisons", p < 0.05, in GraphPad Prism 7. Factors and the family of comparisons are not
#    stated. Readings (a) one-way ANOVA over all groups of the panel, Sidak over all pairs; (b) the
#    same, Sidak over only the pairs the claim names, for every strain of the panel; (c) for panels
#    with two factors (3C, 3E, 3F), two-way ANOVA with interaction, Sidak within each level of the
#    first factor. The unit is not stated in words; the n values of the Fig. 3A legend are neurons,
#    so the neuron is the unit, and a test on animal means is shown as a variant.
# O5 Intensity. Fig. 14 plots mean native tdT intensity per subnucleus along the rostral-caudal axis
#    (n = 5 to 8 mice) and Fig. 15 intensities along a drawn line. Background subtraction,
#    normalisation between sections and mice, and binning are not described. Readings (a) raw mean
#    intensity; (b) mean intensity less the background of an unlabelled area of the same section.
# O6 When a structure counts as innervated or labelled. The paper judges this by inspection, with
#    structures identified from Paxinos and Franklin (2012) (Methods, Sequential imaging), and gives
#    no threshold and no number of raters. Terms such as "limited" and "sporadic" are not defined.
#    Readings (a) presence by inspection of the section; (b) mean intensity of the structure (O5)
#    above that of an unlabelled area of the same section. An outcome rests on this assumption.
# O7 Animals behind the tracing figures. The legends of Figs. 7, 13, 17, 18, 19 and 20 give no
#    number of mice whose medulla was examined. Readings (a) every mouse of the group with labelled
#    vagal neurons, the finding holding in most of them; (b) the mouse or mice shown.
# O8 Position relative to obex. How obex was fixed in a series is not stated. Position is taken from
#    the paper's own labels if deposited, otherwise from section order and thickness (30 or 40 um)
#    and the atlas. Reported extents have a tolerance of 10% or one 40 um section, whichever is
#    larger, as a position cannot be known more finely than a section.
#
# Bounds and ranges. A printed range ("35 to 40%") holds inside the range widened by 10% of each
# bound. A one-sided bound (">95%", "<7%") is treated alike, widened by 10% of the bound.
#
# Inconsistencies in the paper. (1) In TRPV1-tdT with AAV9-flex-GFP, 1093 tdT+ neurons expressed GFP
# out of 1111 GFP+ neurons, which leaves 18 without tdT, while the text says 9 "lacked either
# tdTomato expression or a-TRPV1 immunoreactivity"; the 9 fit neurons lacking both. (2) The legend
# of Fig. 20 ends with a line on panel F that repeats Fig. 19 and has no counterpart in Fig. 20.
schema_version: 2
paper: doi:10.1523/eneuro.0494-19.2020
claims:
- id: fig1a-pirt-widespread
  statement: In Pirt-tdT mice tdTomato is expressed widely in both the nodose and the jugular
    ganglion, in neurons with and without TRPV1 immunoreactivity.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figures
    1A and 2
  quote: tdTomato expression was widespread throughout both the nodose and jugular ganglia, and this
    included both TRPV1-expressing neurons (determined by immunofluorescence) and TRPV1 − neurons
  criterion: In the Pirt-tdT ganglia stained for TRPV1 (Methods, Vagal ganglia imaging), tdT+ neurons
    are counted by ganglion and by TRPV1 immunoreactivity (O2, O3). Reproduced when all four groups
    (nodose or jugular, TRPV1+ or TRPV1-) contain tdT+ neurons in each animal. "Widespread" has no
    number in the paper; the counts are reported.
- id: fig2b-pirt-trpv1-fraction
  statement: In Pirt-tdT mice 35 to 40% of tdTomato-positive neurons have TRPV1 immunoreactivity, in
    both the nodose and the jugular ganglion.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figure 2B
  quote: Thirty-five to forty percent of tdTomato + neurons were labeled by α-TRPV1 immunoreactivity
    in both the nodose and jugular ganglia
  criterion: Per ganglion, TRPV1-immunoreactive tdT+ neurons over all tdT+ neurons (Fig. 2B legend),
    under each reading of O1, with O2 and O3. Reproduced when, under one reading, both ganglia lie
    between 31.5 and 44% (the range widened by 10% of each bound). Partially reproduced when one
    ganglion does.
- id: fig2c-pirt-covers-trpv1-neurons
  statement: In Pirt-tdT mice more than 95% of TRPV1-immunoreactive nodose and jugular neurons express
    tdTomato, so Pirt marks almost all of them.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figure 2C
  quote: More than 95% of nodose and jugular neurons with α-TRPV1 immunoreactivity expressed tdTomato
    in Pirt-tdTomato ganglia
  criterion: Per ganglion, tdT+ TRPV1-immunoreactive neurons over all TRPV1-immunoreactive neurons
    (Fig. 2C legend), under each reading of O1, with O2 and O3. Reproduced when, under one reading,
    both ganglia are above 85.5% (the bound widened by 10%); whether they pass 95% is reported.
    Partially reproduced when one ganglion does.
- id: fig2b-trpv1-tdt-immunoreactive-fraction
  statement: Not all tdTomato-positive neurons of TRPV1-tdT mice have TRPV1 immunoreactivity; 71% of
    nodose and 50% of jugular ones do.
  source: Discussion, paragraph 3 (numbers); Results, Characterization of reporter expression in the
    vagal ganglia, paragraph 2; Figures 1B and 2B
  quote: only 71% of nodose TRPV1-tdT + neurons and 50% of jugular TRPV1-tdT + neurons also had α-TRPV1
    immunoreactivity
  expected:
  - quantity: nodose TRPV1-tdT+ neurons with TRPV1 immunoreactivity
    value: 71
    tolerance: 7.1
    unit: '%'
  - quantity: jugular TRPV1-tdT+ neurons with TRPV1 immunoreactivity
    value: 50
    tolerance: 5
    unit: '%'
  criterion: Per ganglion, TRPV1-immunoreactive tdT+ neurons over all tdT+ neurons (Fig. 2B legend),
    under each reading of O1, with O2 and O3. Reproduced when both values are within tolerance under
    one reading. Partially reproduced when both fractions are below 100% and only one is within
    tolerance.
- id: fig2a-nodose-jugular-ratios
  statement: Reporter expression in 5-HT3-tdT mice is largely restricted to nodose neurons, with a
    nodose to jugular ratio of 5:1, against 2.3:1 in Pirt-tdT and 1:1 in TRPV1-tdT.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figures
    1C and 2A
  quote: >-
    In the 5-HT3-tdT mice, tdTomato expression was largely restricted to nodose neurons ( Figs. 1 C , 2
    A ): the ratio of nodose to jugular neurons expressing tdTomato was 5:1, compared with 2.3:1 and
    1:1 for Pirt-tdT and TRPV1-tdT, respectively
  expected:
  - quantity: nodose to jugular ratio of tdT+ neurons, 5-HT3-tdT
    value: 5
    tolerance: 0.5
  - quantity: nodose to jugular ratio of tdT+ neurons, Pirt-tdT
    value: 2.3
    tolerance: 0.23
  - quantity: nodose to jugular ratio of tdT+ neurons, TRPV1-tdT
    value: 1
    tolerance: 0.1
  criterion: Number of tdT+ nodose neurons over number of tdT+ jugular neurons in each strain, under
    each reading of O1 (for the animal mean, both the mean of ratios and the ratio of mean shares),
    with O2 and O3. Reproduced when all three are within tolerance under one reading. Partially
    reproduced when the order 5-HT3-tdT, Pirt-tdT, TRPV1-tdT holds but not all three are within
    tolerance.
- id: fig2b-5ht3-trpv1-fraction
  statement: Forty percent of tdTomato-positive neurons in 5-HT3-tdT mice have TRPV1 immunoreactivity.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figure 2B
  quote: Forty percent of 5-HT3-tdT + neurons were also labeled by α-TRPV1 immunoreactivity
  expected:
    quantity: 5-HT3-tdT+ neurons with TRPV1 immunoreactivity
    value: 40
    tolerance: 4
    unit: '%'
  criterion: TRPV1-immunoreactive tdT+ neurons over all tdT+ neurons (Fig. 2B legend), under each
    reading of O1, with O2. The sentence does not name the ganglion, while the figure splits by
    ganglion. Readings (i) all vagal neurons; (ii) nodose neurons alone, where most are; (iii) each
    ganglion. Reproduced when the value is within tolerance under one reading.
- id: fig2a-tac1-mostly-jugular
  statement: In Tac1-tdT mice tdTomato is expressed in many jugular neurons and only a few nodose
    neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figures
    1D and 2A
  quote: In Tac1-tdT ganglia, tdTomato expression was observed in many jugular neurons and in a few
    nodose neurons
  criterion: Share of tdT+ neurons that are jugular (Fig. 2A legend), under each reading of O1, with
    O2 and O3. Reproduced when more than half are jugular, as the Discussion has it ("The majority of
    Tac1-tdT + neurons were found in the jugular ganglia", paragraph 3). No number is given in the
    text.
- id: fig2-tac1-trpv1-overlap-jugular
  statement: In Tac1-tdT mice reporter expression often overlaps with TRPV1 immunoreactivity in jugular
    neurons and very rarely in nodose neurons; the nodose to jugular ratio of double-labelled neurons
    is 0.18:1.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 2; Figures
    1D, 2A, 2B and 2C
  quote: >-
    very few nodose tdTomato + neurons had α-TRPV1 immunoreactivity ( Figs. 1 D , 2 B , C ). As such,
    the nodose/jugular ratio for neurons coexpressing tdTomato and α-TRPV1 immunoreactivity was 0.18:1
  expected:
    quantity: nodose to jugular ratio of tdT+ TRPV1-immunoreactive neurons, Tac1-tdT
    value: 0.18
    tolerance: 0.018
  criterion: Count of nodose over count of jugular neurons with both labels, under each reading of O1,
    with O2 and O3. Reproduced when the ratio is within tolerance under one reading and the fraction
    of tdT+ neurons with TRPV1 immunoreactivity is lower in the nodose than in the jugular ganglion.
    Partially reproduced when only the second holds.
- id: fig3a-diameter-overlap
  statement: The somal diameters of tdTomato-positive vagal neurons range from about 7 to 30 um, with
    substantial overlap between the four strains.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figure 3A
  quote: there was substantial overlap between the labeled subsets, ranging from ∼7-30 μm
  criterion: Diameter is the mean of the longest and shortest distances across the soma in the z-stack
    projection (Methods, Vagal ganglia imaging). Reproduced when the smallest and largest diameters
    over the four strains lie within 10% of 7 and 30 um and the ranges of all four strains overlap.
    "Ranging from" allows (a) the minimum and maximum, or (b) the outer occupied bins of the
    histogram, whose bin width the text does not give (1 um is used as a standard choice). Partially
    reproduced when the ranges overlap but a limit is out of tolerance.
- id: fig3b-tac1-smaller
  statement: Tac1-tdT vagal neurons are smaller than the tdTomato-positive neurons of the other three
    strains.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figures
    3A and 3B
  quote: Tac1-tdT + vagal neurons were smaller than tdT + neurons from the other three strains
  statistics:
  - test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Sidak
    n: 1040 Pirt-tdT, 850 5-HT3-tdT, 501 TRPV1-tdT and 330 Tac1-tdT neurons
  criterion: Diameters as in the Methods, compared between strains by one-way ANOVA with Sidak's test,
    under readings (a) and (b) of O4 (all six pairs, or the three with Tac1-tdT). Reproduced when the
    Tac1-tdT mean is lower than each other mean with adjusted p < 0.05 for all three pairs. Partially
    reproduced when this holds for one or two.
- id: fig3c-nodose-larger
  statement: In Pirt-tdT, 5-HT3-tdT and TRPV1-tdT mice the labelled nodose neurons are larger than the
    labelled jugular neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figure 3C
  quote: The nodose populations of Pirt-tdT + , 5-HT3-tdT + , and TRPV1-tdT + neurons were larger than
    their jugular counterparts
  statistics:
  - test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Sidak
  criterion: Diameters of tdT+ neurons by strain and ganglion (O3), tested as in O4 with ganglion
    compared within strain, all four strains in the ANOVA. Reproduced when the nodose mean is larger
    with adjusted p < 0.05 in all three strains. Partially reproduced when in one or two.
- id: fig3c-tac1-no-ganglion-difference
  statement: In Tac1-tdT mice the labelled nodose neurons are not larger than the labelled jugular
    neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figure 3C
  quote: although this was not the case for Tac1-tdT + neurons
  criterion: A claim of absence, judged on the paper's test, the nodose against jugular comparison for
    Tac1-tdT in the ANOVA with Sidak's test of fig3c-nodose-larger (Methods; Fig. 3 legend; form of
    the ANOVA open, O4). Reproduced when the nodose mean is not larger with adjusted p < 0.05, not
    reproduced when it is. The difference in means is given either way.
- id: fig3de-trpv1-positive-smaller
  statement: Among tdTomato-positive neurons, those with TRPV1 immunoreactivity are smaller than those
    without it in Pirt-tdT and in TRPV1-tdT mice.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figures
    3D and 3E
  quote: we found that Pirt-tdT + neurons with α-TRPV1 immunoreactivity were smaller than Pirt-tdT +
    neurons lacking α-TRPV1 immunoreactivity ( p < 0.05; Fig. 3 D , E ). This was also true for
    TRPV1-tdT + neurons
  statistics:
  - about: Pirt-tdT, with against without TRPV1 immunoreactivity
    test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Sidak
  - about: TRPV1-tdT, with against without TRPV1 immunoreactivity
    test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Sidak
  criterion: Diameters of tdT+ neurons by strain and TRPV1 immunoreactivity (O2), tested as in O4 with
    immunoreactivity compared within strain, all four strains in the ANOVA. Reproduced when the
    TRPV1+ mean is smaller with adjusted p < 0.05 in both strains. Partially reproduced when in one.
- id: fig3e-tac1-no-size-difference
  statement: In Tac1-tdT mice neurons with and without TRPV1 immunoreactivity do not differ in size.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figure 3E
  quote: but not for Tac1-tdT + neurons ( p > 0.05; Fig. 3 E )
  statistics:
  - test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: ">"
    corrected: Sidak
  criterion: A claim of absence, judged on the paper's test, the Tac1-tdT comparison in the ANOVA with
    Sidak's test of fig3de-trpv1-positive-smaller (form of the ANOVA open, O4). Reproduced when
    adjusted p is 0.05 or more, not reproduced when below. The difference in means is given either
    way.
- id: fig3e-5ht3-trpv1-positive-larger
  statement: In 5-HT3-tdT mice, unlike the other strains, neurons with TRPV1 immunoreactivity are larger
    than those without it.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figure 3E
  quote: Surprisingly, 5-HT3-tdT + neurons with α-TRPV1 immunoreactivity were larger than 5-HT3-tdT +
    neurons lacking α-TRPV1 immunoreactivity
  statistics:
  - test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Sidak
  criterion: The 5-HT3-tdT comparison in the ANOVA with Sidak's test of fig3de-trpv1-positive-smaller
    (O4). Reproduced when the TRPV1+ mean is larger with adjusted p < 0.05.
- id: fig3f-trpv1-size-both-ganglia
  statement: In TRPV1-tdT mice neurons with TRPV1 immunoreactivity are smaller than those without it in
    both the nodose and the jugular ganglion.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 3; Figure 3F
  quote: The negative correlation of α-TRPV1 immunoreactivity on somal size was observed in both nodose
    and jugular TRPV1-tdT + neurons
  statistics:
  - test: ANOVA with Sidak's multiple comparisons
    p: 0.05
    p_relation: "<"
    corrected: Sidak
  criterion: Diameters of TRPV1-tdT+ neurons in four groups, ganglion (O3) by TRPV1 immunoreactivity,
    tested as in O4. The "negative correlation" is a comparison of group means, by the Fig. 3F
    legend. Reproduced when the TRPV1+ mean is smaller with adjusted p < 0.05 in both ganglia.
    Partially reproduced when in one.
- id: fig6a-trka-jugular-trkb-nodose
  statement: TRKA immunoreactivity is found in many jugular and very few nodose neurons, and TRKB
    immunoreactivity almost only in nodose neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figures 4,
    5 and 6A
  quote: α-TRKA immunoreactivity was observed in many jugular neurons and in very few nodose neurons (
    Figs. 4 , 5 , 6 A ). Whereas α-TRKB immunoreactivity was almost exclusively observed in nodose
    neurons
  criterion: Shares of TRKA+ and of TRKB+ neurons in the nodose and jugular ganglion (Fig. 6A legend),
    over the TRPV1-tdT and Tac1-tdT ganglia, under each reading of O1, with O2 and O3. "Very few" and
    "almost exclusively" have no number in the text. Reproduced when most TRKA+ neurons are jugular
    and most TRKB+ neurons nodose (more than half); the shares are reported. Partially reproduced
    when one holds.
- id: fig6bc-trka-trkb-little-overlap
  statement: TRKA and TRKB immunoreactivity overlap very little in vagal neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figures 4,
    6B and 6C
  quote: There was very little overlap between α-TRKA immunoreactivity and α-TRKB immunoreactivity
  criterion: Percentage of TRKA+ neurons with TRKB and of TRKB+ neurons with TRKA, by ganglion (Fig. 6B
    and 6C legends), under each reading of O1, with O2 and O3. The paper sets no limit for "very
    little". The nearest it gives are the percentages it treats as rare in the same paragraph (below
    8%). Readings (i) at most 8% pooled over the ganglia; (ii) at most 8% in each ganglion. Reproduced
    when both percentages meet one reading. The outcome rests on this limit as an assumption.
- id: fig6b-trka-in-trpv1-tdt
  statement: In TRPV1-tdT mice 61% of labelled jugular neurons have TRKA immunoreactivity, against less
    than 7% of labelled nodose neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figures 4,
    5 and 6B
  quote: Sixty-one percent of jugular TRPV1-tdT + neurons had α-TRKA immunoreactivity, whereas this was
    <7% in the nodose ganglia
  expected:
    quantity: jugular TRPV1-tdT+ neurons with TRKA immunoreactivity
    value: 61
    tolerance: 6.1
    unit: '%'
  criterion: Per ganglion, TRKA+ tdT+ neurons over all tdT+ neurons (Fig. 6B legend), under each reading
    of O1, with O2 and O3. Reproduced when, under one reading, the jugular value is within tolerance
    and the nodose value is below 7.7% (the bound widened by 10%). Partially reproduced when one of
    the two holds.
- id: fig6c-trkb-in-trpv1-tdt
  statement: In TRPV1-tdT mice 83% of labelled nodose neurons have TRKB immunoreactivity, against less
    than 1% of labelled jugular neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figures 4
    and 6C
  quote: Eighty-three percent of nodose TRPV1-tdT + neurons had α-TRKB immunoreactivity, whereas this
    was <1% in the jugular ganglia
  expected:
    quantity: nodose TRPV1-tdT+ neurons with TRKB immunoreactivity
    value: 83
    tolerance: 8.3
    unit: '%'
  criterion: Per ganglion, TRKB+ tdT+ neurons over all tdT+ neurons (Fig. 6C legend), under each reading
    of O1, with O2 and O3. Reproduced when, under one reading, the nodose value is within tolerance
    and the jugular value is below 1.1% (the bound widened by 10%). Partially reproduced when one of
    the two holds.
- id: fig6b-trka-in-tac1-tdt
  statement: In Tac1-tdT mice 39% of labelled jugular neurons have TRKA immunoreactivity, rising to 81%
    among those that also have TRPV1 immunoreactivity.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figures 4,
    5 and 6B
  quote: Although 39% of jugular Tac1-tdT + neurons had α-TRKA immunoreactivity, this correlation of
    Tac1 and TRKA expression was much higher in the jugular Tac1-tdT + neurons which also coexpressed
    α-TRPV1 immunoreactivity (81%
  expected:
  - quantity: jugular Tac1-tdT+ neurons with TRKA immunoreactivity
    value: 39
    tolerance: 3.9
    unit: '%'
  - quantity: jugular Tac1-tdT+ TRPV1-immunoreactive neurons with TRKA immunoreactivity
    value: 81
    tolerance: 8.1
    unit: '%'
  criterion: TRKA+ neurons over all jugular tdT+ neurons, and over jugular tdT+ neurons with TRPV1
    immunoreactivity (Fig. 6B legend), under each reading of O1, with O2 and O3. Reproduced when both
    are within tolerance under one reading. Partially reproduced when the second is higher than the
    first but not both are within tolerance.
- id: fig6c-trkb-in-tac1-tdt
  statement: Less than 8% of labelled neurons in Tac1-tdT mice have TRKB immunoreactivity.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figure 6C
  quote: Less than 8% of Tac1-tdT + neurons had α-TRKB immunoreactivity
  criterion: TRKB+ tdT+ neurons over all tdT+ neurons, under each reading of O1, with O2 and O3. The
    sentence names no ganglion, while the figure splits by ganglion. Readings (i) all vagal tdT+
    neurons; (ii) each ganglion below the bound. Reproduced when the value is below 8.8% (the bound
    widened by 10%) under one reading.
- id: fig6d-tac1-in-trka-jugular
  statement: In Tac1-tdT mice 59% of TRKA-immunoreactive jugular neurons express tdTomato.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figure 6D
  quote: 59% of jugular neurons with α-TRKA immunoreactivity were Tac1-tdT +
  expected:
    quantity: jugular TRKA+ neurons expressing tdT, Tac1-tdT
    value: 59
    tolerance: 5.9
    unit: '%'
  criterion: tdT+ TRKA+ jugular neurons over all TRKA+ jugular neurons (Fig. 6D legend), under each
    reading of O1, with O2 and O3. Reproduced when within tolerance under one reading.
- id: fig6e-trpv1-in-trka-trkb
  statement: In TRPV1-tdT mice tdTomato is expressed in more than 90% of TRKA-immunoreactive jugular
    neurons and in 80% of TRKB-immunoreactive nodose neurons.
  source: Results, Characterization of reporter expression in the vagal ganglia, paragraph 4; Figure 6E
  quote: TRPV1-tdT + expression was observed in >90% of jugular neurons with α-TRKA immunoreactivity and
    in 80% of nodose neurons with α-TRKB immunoreactivity
  expected:
    quantity: nodose TRKB+ neurons expressing tdT, TRPV1-tdT
    value: 80
    tolerance: 8
    unit: '%'
  criterion: tdT+ TRKA+ over all TRKA+ jugular neurons, and tdT+ TRKB+ over all TRKB+ nodose neurons
    (Fig. 6E legend), under each reading of O1, with O2 and O3. Reproduced when, under one reading,
    the nodose value is within tolerance and the jugular value is above 81% (the bound widened by
    10%). Partially reproduced when one of the two holds.
- id: fig7-whole-mount-targets
  statement: In cleared whole-mount medulla of the reporter mice tdTomato is widespread in the nucleus
    tractus solitarius (nTS) and spinal trigeminal nucleus (Sp5) and strong in the paratrigeminal
    complex (Pa5).
  source: Results, Characterization of reporter expression in the medulla, paragraph 1; Figure 7
  quote: Widespread tdTomato expression was observed in both the nTS ... and the spinal trigeminal
    nucleus (Sp5; central terminations of the trigeminal nerve). Strong tdTomato expression was also
    noted in the paratrigeminal complex (Pa5)
  criterion: In the 3D volumes of cleared medulla of each strain (Methods, Medulla tissue clearing),
    labelling of nTS, Sp5 and Pa5 is scored as in O6, with O7. Reproduced when all three are labelled
    in all four strains, except that nTS labelling in Tac1-tdT, which the paper calls difficult to
    resolve in the whole mount, is reported and not required. Partially reproduced when this holds in
    two or three strains.
- id: fig7bc-ts-rootlets
  statement: In 5-HT3-tdT and TRPV1-tdT mice three to five labelled branches enter the ventral part of
    the lateral wall of the medulla and merge into one bundle of the tractus solitarius (TS) that runs
    caudally and medially into the nTS.
  source: Results, Characterization of reporter expression in the medulla, paragraph 1; Figures 7B and 7C
  quote: with between three and five reporter-labeled branches entering the ventral aspect of the lateral
    wall and proceeding medially at a slight rostral angle, before grossly coalescing into a single
    bundle and heading caudally and medially into the nTS
  criterion: Labelled branches entering the lateral wall are counted in the 3D volumes of cleared medulla
    of the two strains. The paper does not say whether the count is per side or per medulla; both are
    readings, and O7 applies. Reproduced when, under one reading, the counts in both strains lie
    between three and five. Counts are whole numbers, so the range is not widened.
- id: fig8-pirt-medulla-distribution
  statement: In Pirt-tdT medulla reporter expression is largely restricted to sensory areas, the TS, nTS,
    Sp5, Pa5, area postrema and the external cuneate, cuneate and gracile nuclei.
  source: Results, Characterization of reporter expression in the medulla, paragraph 2; Figure 8
  quote: reporter expression in the medulla of Pirt-tdT mice was shown to be largely restricted to areas
    associated with sensory pathways, including the TS, nTS, Sp5, Pa5, area postrema, external cuneate,
    cuneate, and gracile nucleus
  criterion: In the 2x serial coronal sections of native tdT (Methods, Sequential imaging; n = 8 in the
    legend), structures are identified from the atlas and labelling scored as in O6. Reproduced when
    all eight named areas are labelled and the mean intensity (O5) of each exceeds that of the rest of
    the section in most mice. Partially reproduced when five to seven are. A few labelled neurons in
    the hypoglossal nucleus and nucleus ambiguus are expected by the paper and do not count against it.
- id: fig9-5ht3-medulla-distribution
  statement: In 5-HT3-tdT medulla expression is robust in the TS, nTS, Sp5, Pa5 and medial vestibular
    nucleus, and lower in the area postrema and the external cuneate, cuneate and gracile nuclei.
  source: Results, Characterization of reporter expression in the medulla, paragraph 2; Figure 9
  quote: In the 5-HT3-tdT medulla, robust tdTomato expression was observed in the TS, nTS, Sp5, and Pa5,
    and to a lesser extent in the area postrema, external cuneate, cuneate, and gracile nucleus ( Fig.
    9 ). In addition, there was robust tdTomato expression in the medial vestibular nucleus
  criterion: In the 2x serial coronal sections (n = 6 in the legend), mean native tdT intensity per
    structure (O5), structures from the atlas. Reproduced when the five robust areas are labelled (O6)
    and each of TS, nTS, Sp5 and Pa5 has a higher mean over mice than each of the four lesser areas.
    Partially reproduced when the five are labelled but the order fails for some pairs.
- id: fig10-trpv1-medulla-distribution
  statement: In TRPV1-tdT medulla expression is almost completely restricted to the TS, nTS, Sp5, Pa5 and
    area postrema, with a subpopulation of labelled intrinsic neurons in the dorsal motor nucleus of
    the vagus (DMX) and the hypoglossal nucleus (12N).
  source: Results, Characterization of reporter expression in the medulla, paragraph 2; Figure 10
  quote: In the TRPV1-tdT mouse, tdTomato expression was observed in the tractus solitarius, nTS, Sp5,
    Pa5, and area postrema ( Fig. 10 ). In addition, a subpopulation of intrinsic neurons within the
    dorsal motor nucleus of the vagus (DMX) and the hypoglossal nucleus (12N) were labeled with
    tdTomato. ... tdTomato expression in the TRPV1-tdT medulla as was almost completely restricted to
    these areas
  criterion: In the 2x serial coronal sections (n = 6 in the legend), labelling of the five areas and of
    neurons in DMX and 12N is scored as in O6. Reproduced when all seven are labelled in most mice and
    the mean intensity (O5) outside them is lower than in each of the five areas. The comparison with
    the background labelling of Pirt-tdT and 5-HT3-tdT is reported. Partially reproduced when the five
    areas are labelled but another part fails.
- id: fig11-tac1-medulla-widespread
  statement: In Tac1-tdT medulla reporter expression is widespread, with particularly high signal in the
    TS, Sp5, Pa5 and hypoglossal nucleus.
  source: Results, Characterization of reporter expression in the medulla, paragraph 2; Figure 11
  quote: Reporter expression in the Tac1-tdT medulla was widespread, although there were particularly high
    signals in the tractus solitarius, Sp5, Pa5, and the hypoglossal nucleus
  criterion: In the 2x serial coronal sections (n = 5 in the legend), mean native tdT intensity per
    structure (O5). Reproduced when the four named structures each exceed the mean of the whole section
    in most mice and labelling (O6) is also present outside the structures named for the other
    strains. Partially reproduced when two or three of the four do.
- id: fig12ab-pirt-5ht3-throughout-nts
  statement: In Pirt-tdT and 5-HT3-tdT mice the reporter labels the lateral and medial nTS subnuclei from
    500 um rostral to 1100 um caudal of obex, and Sp5 along the whole rostral-caudal axis.
  source: Results, Characterization of reporter expression in the medulla, paragraph 3; Figures 12A, 12B
    and 14
  quote: tdTomato labeling was observed in the Pirt-tdT and 5-HT3-tdT strains throughout the lateral and
    medial nTS subnuclei, from rostral areas (+500 μm, relative to obex) through to the furthermost
    caudal areas (−1100 μm). Similarly, there was robust tdTomato expression in the Sp5 along the
    entire rostral-caudal axis
  expected:
  - quantity: rostral position of nTS labelling relative to obex
    value: 500
    tolerance: 50
    unit: um
  - quantity: caudal position of nTS labelling relative to obex
    value: -1100
    tolerance: 110
    unit: um
  criterion: In serial sections of each strain, labelling of medial and lateral nTS subnuclei and of Sp5
    is scored by position (O5, O6, O8). The positions are the ends of the range the paper shows, so
    labelling beyond them does not count against it. Reproduced when, in both strains, medial and
    lateral subnuclei present at each level by the atlas are labelled at all levels between the two
    positions, within tolerance, and Sp5 at all levels. Partially reproduced when in one strain.
- id: fig12-5ht3-low-in-dorsal-column
  statement: The main difference between 5-HT3-tdT and Pirt-tdT medulla is lower expression in the area
    postrema and the external cuneate, cuneate and gracile nuclei in 5-HT3-tdT.
  source: Results, Characterization of reporter expression in the medulla, paragraph 3; Figures 8, 9 and 12
  quote: The major difference between the reporter expression in the Pirt-tdT and 5-HT3-tdT is the low
    expression in the area postrema, external cuneate, cuneate, and gracile nucleus in the 5-HT3-tdT
    compared with Pirt-tdT
  criterion: Mean native tdT intensity per structure and mouse (O5), 5-HT3-tdT against Pirt-tdT, at
    matched positions (O8). As the strains may differ in overall brightness, two readings are allowed,
    (i) intensity itself and (ii) intensity relative to the nTS of the same mouse. The paper gives no
    test, so the means over mice are compared. Reproduced when 5-HT3-tdT is lower in all four
    structures under one reading. Partially reproduced when in two or three.
- id: fig12-trpv1-medial-caudal
  statement: In TRPV1-tdT mice nTS labelling is largely restricted to medial subnuclei, at obex and more
    caudally, and Sp5 labelling is robust in the caudal medulla with little rostral to obex.
  source: Results, Characterization of reporter expression in the medulla, paragraph 3; Figures 12 and 14
  quote: In the TRPV1-tdT, reporter expression in the nTS is largely restricted to medial subnuclei, in
    particular in areas at the obex and more caudally. Similarly, the robust reporter labeling of the
    Sp5 occurs in caudal aspects of the medulla, with little in areas rostral to obex
  criterion: Mean native tdT intensity per subnucleus along the rostral-caudal axis (Fig. 14 legend; O5,
    O8). The commissural (SolC), gelatinous (SolG) and medial (SolM) subnuclei are taken as medial and
    the ventral (SolV) and ventrolateral (SolVL) as lateral, following the Discussion, paragraph 5.
    That paragraph puts the dorsal lateral subnucleus (SolDL) with the medial/dorsal ones, so SolDL
    is reported apart. Reproduced when, over mice, (1) the medial mean exceeds the lateral mean, (2)
    nTS intensity is higher at obex and caudal than rostral, and (3) so is Sp5. Partially reproduced
    when one or two hold.
- id: fig12c-tac1-trpv1-overlap
  statement: Reporter expression in Tac1-tdT and TRPV1-tdT mice overlaps little in the nTS but
    substantially in Pa5 and the caudal Sp5.
  source: Results, Characterization of reporter expression in the medulla, paragraph 3; Figure 12C
  quote: there is little obvious overlap of reporter expression in the Tac1-tdT and TRPV1-tdT strains in
    the nTS ( Fig. 12 C ). Nevertheless, there is substantial overlap of Tac1-tdT and TRPV1-tdT in the
    Pa5 and the caudal Sp5
  criterion: Sections of similar size at the same rostral-caudal position from the two strains are
    overlaid (Methods, Sequential imaging). The paper judges overlap by eye and gives no measure or
    threshold. Readings (i) by eye on the overlay; (ii) the share of the labelled area of TRPV1-tdT
    that is also labelled in Tac1-tdT, per structure. Reproduced when overlap is lower in the nTS than
    in both Pa5 and caudal Sp5 under both readings. The outcome rests on the choice of threshold for a
    labelled pixel, which is open.
- id: fig13a-pirt-nts-subnuclei
  statement: In Pirt-tdT mice the reporter is expressed throughout the nTS, with very strong fibre
    labelling in SolC, SolG, SolDL, SolM and the TS, strong labelling in the intermediate (SolIM),
    ventral and ventrolateral subnuclei, and fibres crossing into the area postrema and DMX.
  source: Results, Characterization of reporter expression in the medulla, paragraph 4; Figures 13A and 14
  quote: Reporter expression was observed throughout the entire of the nTS of the Pirt-tdT ( Fig. 13 A ),
    with very strong labeling of fibers within the commissural subnucleus (SolC), gelatinous
    subnucleus (SolG), dorsal lateral subnucleus (SolDL), medial subnucleus (SolM), and the tractus
    solitarius, and strong labeling of fibers in the intermediate subnucleus (SolIM), ventral
    subnucleus (SolV), and ventrolateral subnucleus (SolVL)
  criterion: In 40 um Nissl-stained sections near -330 um (Fig. 13 legend), mean native tdT intensity per
    subnucleus, subnuclei from the atlas (O5 to O8). Reproduced when every named structure is labelled
    and the mean of the "very strong" group exceeds that of the "strong" group. Partially reproduced
    when all are labelled but the order fails.
- id: fig13b-5ht3-nts-subnuclei
  statement: In 5-HT3-tdT mice the reporter is expressed throughout the nTS, very strongly in fibres of
    SolC, SolG and the TS and strongly in SolM, SolIM, SolDL, SolV and SolVL, while virtually no nTS
    neurons express it.
  source: Results, Characterization of reporter expression in the medulla, paragraph 4; Figures 13B and 14
  quote: reporter expression was observed throughout the entire 5-HT3-tdT nTS ( Fig. 13 B ), with very
    strong labeling of fibers in the SolC, SolG, and the tractus solitarius, and strong labeling of
    fibers in SolM, SolIM, SolDL, SolV, and SolVL. Virtually no nTS neurons expressed tdTomato
  criterion: As fig13a-pirt-nts-subnuclei, near -300 um, with the groups named here. tdT+ somata in the
    nTS are also counted against the Nissl stain (O2). "Virtually no" has no number; the count is
    reported and compared with that in TRPV1-tdT and Tac1-tdT, which the paper says have more.
    Reproduced when all structures are labelled, the order of the groups holds and 5-HT3-tdT has the
    fewest labelled nTS neurons of these three strains. Partially reproduced when one part fails.
- id: fig13c-trpv1-nts-subnuclei
  statement: In TRPV1-tdT mice labelling is very strong in SolC, SolG, TS and SolDL, less in SolM and the
    area postrema, and limited in SolIM, SolV, SolVL and DMX; sporadic intrinsic neurons are labelled
    in the nTS and DMX but not in the area postrema.
  source: Results, Characterization of reporter expression in the medulla, paragraph 4; Figures 13C and 14
  quote: tdTomato expression in the TRPV1-tdT was very strong in SolC, SolG, tractus solitarius, SolDL,
    and, to a lesser degree, in SolM and the area postrema ( Fig. 13 C ). Although limited, we also
    observed reporter expression in fibers within SolIM, SolV, SolVL, and DMX. There was sporadic
    tdTomato expression in intrinsic neurons throughout the nTS and DMX, but not in the area postrema
  criterion: As fig13a-pirt-nts-subnuclei, near -360 um, with the three groups named here. Reproduced when
    the group means fall in the stated order, the limited group is still labelled, and tdT+ somata
    (O2) are found in the nTS and DMX but not in the area postrema. Partially reproduced when the order
    holds but the part on neurons fails.
- id: fig13d-tac1-intrinsic-neurons
  statement: In Tac1-tdT mice both fibres and intrinsic neurons of the dorsal medulla are labelled, with
    numerous labelled neurons in SolM, SolDL, SolIM, SolV, SolVL and 12N and very few in SolC, SolG,
    the central subnucleus (SolCe) and DMX.
  source: Results, Characterization of reporter expression in the medulla, paragraph 4; Figure 13D
  quote: Numerous intrinsic neurons within SolM, SolDL, SolIM, SolV, SolVL, and the hypoglossal nucleus
    expressed tdTomato, with a small subset of intrinsic neurons in the area postrema also expressing
    the reporter. SolC, SolG, central subnucleus, (SolCe) and the DMX had very few tdTomato-expressing
    neurons
  criterion: In 40 um Nissl-stained sections near -330 um (Fig. 13 legend), tdT+ somata are counted per
    structure (O2, O6, O7). The paper does not say whether "numerous" is a count or a density.
    Readings (i) number per structure; (ii) number per area. Reproduced when, under one reading, every
    structure of the numerous group has more than every structure of the very few group. Partially
    reproduced when the group means are in that order but some pairs are not.
- id: fig15abc-trpv1-fibres-immunoreactive
  statement: In TRPV1-tdT mice tdTomato-expressing fibres in the medial nTS subnuclei and in Pa5 overlap
    with TRPV1 immunoreactivity.
  source: Results, Characterization of reporter expression in the medulla, paragraph 5; Figures 15A, 15B
    and 15C
  quote: We found significant overlap between tdTomato-expressing fibers in the medial nTS subnuclei of
    TRPV1-tdT and α-TRPV1 immunoreactivity ( Fig. 15 A , B ). Similarly, TRPV1-tdT + fibers in the Pa5
    also had α-TRPV1 immunoreactivity
  criterion: In 40 um sections stained for TRPV1 (Methods, Sequential imaging; n = 3, near -300 um),
    intensities of both channels along a line through area postrema, DMX, SolC, SolM and SolIM, as in
    Fig. 15B. No overlap statistic is given, and "significant" has no test. The line's exact course is
    open; lines through the named structures are used. Readings (i) by eye on the merged image; (ii)
    both channels above background (O5) in the same structures. Reproduced when, under both, the two
    labels coincide in the medial nTS and in Pa5. Partially reproduced when in one of them.
- id: fig15ac-intrinsic-neurons-not-immunoreactive
  statement: None of the tdTomato-expressing intrinsic medullary neurons of TRPV1-tdT mice has TRPV1
    immunoreactivity, so they do not express TRPV1 in the adult.
  source: Results, Characterization of reporter expression in the medulla, paragraph 5; Figures 15A and 15C
  quote: none of the tdTomato-expressing intrinsic neurons had α-TRPV1 immunoreactivity ( Fig. 15 A , C ),
    indicating that these neurons did not express TRPV1 in the adult mouse
  criterion: A claim of absence. The paper used no statistical test, only inspection of tdT+ somata in
    TRPV1-stained sections (n = 3). Each tdT+ soma in the sections is scored for TRPV1
    immunoreactivity (O2). Reproduced when none has it, not reproduced when any clearly does; the
    count and number are given either way.
- id: fig15d-tac1-trpv1-band
  statement: In Tac1-tdT mice a narrow band of tdTomato-expressing fibres at the border of SolC and SolM
    has TRPV1 immunoreactivity.
  source: Results, Characterization of reporter expression in the medulla, paragraph 6; Figures 15D and
    15E, dashed box
  quote: there was a narrow band at the border of SolC and SolM of tdTomato-expressing fibers in the
    Tac1-tdT that had substantial α-TRPV1 immunoreactivity
  criterion: In sections stained for TRPV1 (n = 3, near -240 um), intensities of both channels along a
    line through 12N, DMX, SolM, SolC and area postrema, as in Fig. 15E (line's course open, O5).
    Reproduced when both channels are above background together at the border of SolC and SolM in most
    mice.
- id: fig15f-tac1-pa5-immunoreactive
  statement: In Tac1-tdT mice reporter expression in Pa5 overlaps substantially with TRPV1
    immunoreactivity.
  source: Results, Characterization of reporter expression in the medulla, paragraph 6; Figure 15F
  quote: We also found substantial overlap between reporter expression in the Tac1-tdT within the Pa5 and
    α-TRPV1 immunoreactivity
  criterion: Pa5 in sections stained for TRPV1 (n = 3), judged with readings (i) and (ii) of
    fig15abc-trpv1-fibres-immunoreactive. Reproduced when the two labels coincide in Pa5 under both.
    "Substantial" has no number; the share of the tdT+ area with immunoreactivity is reported.
- id: fig16a-trpv1-tdt-aav-efficiency
  statement: After AAV9-flex-GFP in the left vagal ganglia of TRPV1-tdT mice, labelling was seen in four of
    six mice; 1093 of 1627 tdTomato-positive neurons (67%) expressed GFP, and fewer than 1% of
    GFP-positive neurons lacked the markers.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 1; Figure 16A
  quote: >-
    We observed GFP labeling in vagal neurons from four of six TRPV1-tdT mice injected with virus ( Fig.
    16 A ): 1093 of 1627 tdTomato + neurons (67%) expressed GFP, and only 9 of 1111 GFP + neurons (<1%)
    lacked either tdTomato expression or α-TRPV1 immunoreactivity
  expected:
    quantity: tdT+ neurons expressing GFP, TRPV1-tdT with AAV9-flex-GFP
    value: 67
    tolerance: 6.7
    unit: '%'
  criterion: Counts pooled over the mice with GFP labelling, as printed (O2). The 9 of 1111 can be read as
    GFP+ neurons (i) lacking both markers, which fits the other counts, or (ii) lacking at least one of
    them, or (iii) lacking tdT. Reproduced when the 67% is within tolerance and, under one reading, the
    second percentage is below 1.1%. Partially reproduced when one holds. The number of mice labelled
    of those injected is reported.
- id: fig16b-tac1-tdt-aav-efficiency
  statement: After AAV9-flex-GFP in the left vagal ganglia of Tac1-tdT mice, labelling was seen in five of
    eight mice; 448 of 746 tdTomato-positive neurons (60%) expressed GFP, and 11 of 459 GFP-positive
    neurons (2.4%) lacked tdTomato.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 1; Figure 16B
  quote: >-
    We observed GFP labeling in vagal neurons from five of eight Tac1-tdT mice injected with virus ( Fig.
    16 B ): 448 of 746 tdTomato + neurons (60%) expressed GFP, and only 11 of 459 GFP + neurons (2.4%)
    lacked tdTomato expression
  expected:
  - quantity: tdT+ neurons expressing GFP, Tac1-tdT with AAV9-flex-GFP
    value: 60
    tolerance: 6
    unit: '%'
  - quantity: GFP+ neurons lacking tdT, Tac1-tdT with AAV9-flex-GFP
    value: 2.4
    tolerance: 0.24
    unit: '%'
  criterion: Counts pooled over the mice with GFP labelling, as printed (O2). Reproduced when both are
    within tolerance. Partially reproduced when one is.
- id: fig16c-coinjection-coexpression
  statement: After coinjection of AAV9-GFP and AAV9-flex-tdT in TRPV1-Cre mice, 463 of 659 GFP-positive
    vagal neurons (70%) also expressed tdTomato, and 11 of 474 tdTomato-positive neurons (2.3%) lacked
    GFP.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 1; Figure 16C
  quote: we observed GFP labeling in 659 neurons, 463 of which (70%) also expressed tdTomato ( Fig. 16 C ).
    Only 11 of 474 tdTomato + neurons (2.3%) lacked GFP expression
  expected:
  - quantity: GFP+ neurons expressing tdT, TRPV1-Cre coinjected
    value: 70
    tolerance: 7
    unit: '%'
  - quantity: tdT+ neurons lacking GFP, TRPV1-Cre coinjected
    value: 2.3
    tolerance: 0.23
    unit: '%'
  criterion: Counts pooled over the two mice, as printed (O2). Reproduced when both are within tolerance.
    Partially reproduced when one is.
- id: fig16-aav-specific-to-injected-afferents
  statement: Intraganglionic AAV9 drives reporter expression only in afferent neurons and only on the
    injected left side, with none in the right vagal ganglia.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 1
  quote: In all AAV9 studies, no AAV-mediated reporter expression was noted in any cell types other than
    afferent neurons, and none was noted in the right vagal ganglia (no injection)
  criterion: A claim of absence that the paper judged by inspection, with no test. The vagal ganglia of the
    AAV9-injected mice are inspected for AAV-driven reporter (GFP in the tdT strains, GFP or tdT in
    TRPV1-Cre) in cells without neuronal shape and in the right ganglion (O2). Reproduced when none is
    found in either; not reproduced when any is.
- id: fig17-trpv1-afferents-targets
  statement: Vagal TRPV1-expressing afferents labelled from the left ganglia end bilaterally in the nTS,
    area postrema and, to a limited extent, the DMX, and only ipsilaterally in the TS and Pa5.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 2; Figure 17
  quote: vagal TRPV1-expressing (GFP + ) central terminations bilaterally innervated the nTS, area
    postrema, and, to a limited extent, the DMX ( Fig. 17 ), and unilaterally innervated the tractus
    solitarius and the Pa5
  criterion: In coronal sections of AAV9-flex-GFP-injected TRPV1-tdT mice, GFP (native with anti-GFP) is
    scored per structure and side (O6, O7), left being ipsilateral (Methods). Reproduced when GFP+
    fibres are present on both sides in nTS, area postrema and DMX and only on the left in TS and Pa5.
    Partially reproduced when this holds for the nTS and Pa5 but not for all five.
- id: fig17-trpv1-densest-dorsomedial
  statement: Vagal TRPV1-expressing fibres most densely innervate SolC, SolG and SolDL, from 40 um rostral
    to 1120 um caudal of obex, with fewer in SolM and the area postrema and only sporadic ones in
    SolIM, SolV, SolVL and DMX.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 2; Figures
    17D, 17E, 17G and 17H
  quote: GFP + fibers most densely innervated SolC, SolG, and SolDL (from +40 to −1120 μm, relative to
    obex), with fewer GFP + fibers in SolM and the area postrema, and only sporadic innervation of
    SolIM, SolV, SolVL, and the DMX
  expected:
  - quantity: rostral limit of dense innervation relative to obex
    value: 40
    tolerance: 40
    unit: um
  - quantity: caudal limit of dense innervation relative to obex
    value: -1120
    tolerance: 112
    unit: um
  criterion: Fibre density per structure, which the paper judged by eye. Readings (i) by eye; (ii) mean GFP
    intensity per structure (O5). Positions by O8, mice by O7. Reproduced when the three groups fall in
    the stated order under one reading and both limits are within tolerance. Partially reproduced when
    only the order holds. The tolerance of the rostral limit is one section.
- id: fig17-contralateral-weaker
  statement: Contralateral innervation by vagal TRPV1-expressing fibres is robust but less than ipsilateral
    innervation.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 2; Figure 17
  quote: Contralateral innervation by GFP + fibers was robust but clearly less than ipsilateral innervation
  criterion: Mean GFP intensity (O5) in the nTS on the right against the left of the same sections, per
    mouse (O7). The paper gives no measure or test. Reproduced when the right side is labelled (O6) and
    its mean is below that of the left in every mouse examined.
- id: fig17cf-pa5-minor-population
  statement: Vagal TRPV1-expressing fibres innervate the ipsilateral Pa5 but are a minor population there
    compared with other tdTomato-expressing fibres.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 2; Figures
    17C and 17F
  quote: There was significant innervation by GFP + fibers within the ipsilateral Pa5, although these
    fibers were a minor population compared with other tdTomato-expressing nerves
  criterion: In the left Pa5 of AAV9-flex-GFP-injected TRPV1-tdT mice, the area with tdT and GFP against
    the area with tdT alone. The paper judged this by eye and gives no threshold for a labelled pixel
    (O5, O6). Reproduced when GFP+ fibres are present and cover less than half of the tdT+ area.
- id: fig18-tac1-afferents-targets
  statement: Vagal Tac1-expressing afferents labelled from the left ganglia end bilaterally in the nTS and,
    to a limited extent, the DMX and area postrema, and only ipsilaterally in the TS and Pa5; they
    reach ipsilateral SolC, SolG, SolDL, SolCe, SolM, SolIM, SolV and SolVL.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 3; Figure 18
  quote: the GFP-expressing fibers were observed bilaterally in the nTS, area postrema, and DMX but were
    only noted unilaterally in the tractus solitarius and the Pa5. ... vagal Tac1-expressing afferents
    innervated ipsilateral SolC, SolG, SolDL, SolCe, SolM, SolIM, SolV, and SolVL
  criterion: In coronal sections of AAV9-flex-GFP-injected Tac1-tdT mice, GFP (native with anti-GFP) is
    scored per structure and side (O6, O7). Reproduced when the pattern of sides holds for all five
    structures and all eight ipsilateral subnuclei contain GFP+ fibres. Partially reproduced when the
    nTS and Pa5 follow the pattern and at least five subnuclei are labelled.
- id: fig18-tac1-rostrocaudal-extent
  statement: Vagal Tac1-expressing fibres are found from the rostral nTS (520 um rostral of obex) to the
    caudal nTS (900 um caudal), while contralateral fibres occur only caudal to obex (40 to 840 um
    caudal), mostly in SolG, SolC and SolDL.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 3; Figures
    18A, 18B and 18H
  quote: GFP + fibers were observed in the rostral nTS (+520 μm, relative to obex) through to the caudal nTS
    (−900 μm) ... Innervation of the contralateral nTS with GFP + fibers was observed only in areas
    caudal to obex (−40 to −840 μm, relative to obex), and this was mostly in the more dorsal and medial
    subnuclei (SolG, SolC, and SolDL
  expected:
  - quantity: rostral limit of nTS fibres relative to obex
    value: 520
    tolerance: 52
    unit: um
  - quantity: caudal limit of nTS fibres relative to obex
    value: -900
    tolerance: 90
    unit: um
  - quantity: rostral limit of contralateral nTS fibres relative to obex
    value: -40
    tolerance: 40
    unit: um
  - quantity: caudal limit of contralateral nTS fibres relative to obex
    value: -840
    tolerance: 84
    unit: um
  criterion: Positions of the first and last sections with GFP+ fibres in the nTS, overall and on the right
    side (O6, O8). The limits may be (i) the extremes over all mice or (ii) those of the reconstructed
    mouse of Fig. 18A and 18B (O7). Reproduced when all four are within tolerance under one reading and
    most contralateral label lies in SolG, SolC and SolDL. Partially reproduced when contralateral
    fibres are confined to levels caudal to obex but some limit is out of tolerance.
- id: fig18-no-transsynaptic-gfp
  statement: No intrinsic medullary neuron expresses GFP after intraganglionic AAV9-flex-GFP in Tac1-tdT
    mice, although many express tdTomato.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 3; Figure 18
  quote: there was no GFP expression in tdTomato-expressing intrinsic cells in the medulla
  criterion: A claim of absence that the paper judged by inspection, with no test. tdT+ somata in the medulla
    sections of the injected Tac1-tdT mice are scored for GFP (O2, O7). Reproduced when none has it, not
    reproduced when any clearly does; the number examined is given.
- id: fig19-trpv1-positive-negative-segregation
  statement: Vagal TRPV1-expressing afferents end mostly bilaterally in SolG, SolC and SolDL at obex and more
    caudally, whereas most afferents lacking TRPV1 end ipsilaterally in lateral and ventral areas (SolVL,
    SolV, SolM) along the whole rostral-caudal axis (480 um rostral to 960 um caudal).
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 4; Figures
    19A to 19F
  quote: tdTomato + TRPV1-expressing vagal afferents were mostly found terminating bilaterally in the medial
    and superficial nTS regions (SolG, SolC, and SolDL) at the level of obex and more caudally ( Fig. 19
    A - F ). Whereas, the majority of fibers expressing GFP alone (TRPV1 − afferents) terminated
    ipsilaterally in more lateral and ventral areas such as SolVL, SolV, and SolM (and to some extent
    the DMX) throughout the entire rostral-caudal axis (+480 to −960 μm
  expected:
  - quantity: rostral limit of GFP-only fibres relative to obex
    value: 480
    tolerance: 48
    unit: um
  - quantity: caudal limit of GFP-only fibres relative to obex
    value: -960
    tolerance: 96
    unit: um
  criterion: In sections of the two coinjected TRPV1-Cre mice, tdT+ label is TRPV1+ and GFP without tdT is
    TRPV1- (Results). The threshold for a labelled pixel is open (O5, O6). The share of each label in
    SolG, SolC and SolDL and in SolVL, SolV and SolM is found per side and level (O8). Reproduced when
    most tdT+ label is in the first group at obex and caudal, most GFP-only label is in the second group
    on the left, and both limits are within tolerance. Partially reproduced when the distribution over
    subnuclei holds but the limits do not.
- id: fig19g-pa5-trpv1-negative
  statement: Pa5 on the injected side receives both TRPV1-expressing vagal afferents and vagal afferents
    lacking TRPV1.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 4; Figure 19G
  quote: Along with the expected ipsilateral tdTomato + fibers of TRPV1-expressing afferents within the Pa5,
    we also noted Pa5 terminations that only expressed GFP
  criterion: In left Pa5 sections (near -120 um) of the coinjected TRPV1-Cre mice, fibres with tdT and
    fibres with GFP alone are scored (O6). Reproduced when both are present. Partially reproduced when
    one is.
- id: disc-contralateral-mostly-trpv1
  statement: Most contralateral nTS terminations are from TRPV1-expressing afferents, in dorsal and medial
    subnuclei; the few contralateral terminations lacking TRPV1 do not reach rostral, ventral or lateral
    areas.
  source: Discussion, paragraph 10; data of Figure 19
  quote: the majority of the contralateral terminations were TRPV1 + , which terminated in dorsal/medial
    subnuclei. There were only a few contralateral TRPV1 − terminations, and these did not project to
    rostral, ventral, or lateral areas
  criterion: In the sections of the coinjected TRPV1-Cre mice, the labelled area of the right nTS is split
    into tdT+ and GFP-only (threshold open, O5, O6). Reproduced when tdT+ is more than half and no
    GFP-only fibres are found on the right rostral of obex or in SolV and SolVL. Partially reproduced
    when only the first holds.
- id: disc-area-postrema-trpv1
  statement: The area postrema is most strongly labelled by TRPV1-expressing vagal afferents and only
    sparsely by those lacking TRPV1 or expressing Tac1.
  source: Discussion, paragraph 12; data of Figures 17, 18 and 19
  quote: The area postrema, which controls emesis, was most strongly labeled by TRPV1 + afferents, with only
    sparse labeling by either TRPV1 − or Tac1 + vagal afferents
  criterion: Labelling of the area postrema is compared (1) between tdT+ and GFP-only label in the coinjected
    TRPV1-Cre mice and (2) between GFP in AAV9-flex-GFP-injected TRPV1-tdT and Tac1-tdT mice. The paper
    judged it by eye. Readings (i) by eye; (ii) labelled area (O5, O6), for (2) relative to that of the
    nTS of the same mouse. Reproduced when TRPV1+ label is the stronger in both comparisons. Partially
    reproduced when in one.
- id: fig20a-lung-afferent-counts
  statement: Intratracheal rAAV-flex-tdT labels a limited number of nodose and jugular neurons on both sides,
    6 to 31 per mouse in five of six TRPV1-Cre mice and 2 to 12 per mouse in three of three Tac1-Cre
    mice.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 5; Figure 20A
  quote: TRPV1-Cre mice (five of six animals had tdTomato + vagal neurons; range, 6-31 neurons per mouse) and
    Tac1-Cre mice (three of three animals had tdTomato + vagal neurons; range, 2-12 neurons per mouse
  expected:
  - quantity: fewest tdT+ vagal neurons in a labelled TRPV1-Cre mouse
    value: 6
    tolerance: 0.6
    unit: neurons
  - quantity: most tdT+ vagal neurons in a labelled TRPV1-Cre mouse
    value: 31
    tolerance: 3.1
    unit: neurons
  - quantity: fewest tdT+ vagal neurons in a labelled Tac1-Cre mouse
    value: 2
    tolerance: 0.2
    unit: neurons
  - quantity: most tdT+ vagal neurons in a labelled Tac1-Cre mouse
    value: 12
    tolerance: 1.2
    unit: neurons
  criterion: tdT+ neurons per mouse summed over both vagal ganglia (O2); the range is taken over mice with
    at least one. Reproduced when the number of labelled mice and all four limits match. If fewer mice
    are held than the paper used, it is partially reproduced when every mouse lies inside its strain's
    range.
- id: fig20b-lung-trpv1-terminations
  statement: Lung-specific TRPV1-expressing afferents end in SolDL, SolG and SolC between 200 and 960 um
    caudal of obex, mostly from 400 to 840 um, with limited terminations in SolM and the area postrema
    and none in SolCe, SolV, SolVL or DMX.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 5; Figure 20B
  quote: rAAV-flex-tdT induced tdTomato expression in fibers within SolDL, SolG, and SolC between −200 and
    −960 μm (relative to obex), with the majority of terminations occurring from −400 to −840 μm ( Fig.
    20 B ). In addition, rAAV-flex-tdT induced limited tdTomato expression in terminations in SolM and
    the area postrema, but not in SolCe, SolV, SolVL, or the DMX
  expected:
  - quantity: rostral limit of nTS fibres relative to obex
    value: -200
    tolerance: 40
    unit: um
  - quantity: caudal limit of nTS fibres relative to obex
    value: -960
    tolerance: 96
    unit: um
  criterion: In sections of the lung-instilled TRPV1-Cre mice, tdT+ fibres (anti-DsRed) are scored per
    subnucleus and position (O6, O7, O8). How terminations were counted for "the majority" is not said.
    Readings (i) sections with fibres; (ii) labelled area. Reproduced when fibres are in SolDL, SolG and
    SolC, none in SolCe, SolV, SolVL and DMX, both limits are within tolerance, and more than half of
    the label lies between -400 and -840 um under one reading. Partially reproduced when the subnuclei
    match but the positions do not.
- id: fig20c-lung-tac1-terminations
  statement: Lung-specific Tac1-expressing afferents end in SolDL, SolG and SolC between 240 and 800 um caudal
    of obex, mostly from 440 to 680 um, with a limited number in SolM and SolVL and none in the area
    postrema or DMX.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 5; Figure 20C
  quote: rAAV-flex-tdT induced tdTomato expression in terminations within SolDL, SolG, and SolC between −240
    and −800 μm, with the majority of terminations occurring from −440 to −680 μm ( Fig. 20 C ).
    rAAV-flex-tdT induced reporter expression in a limited number of terminations within the Tac1-Cre
    SolM and SolVL, but there was no labeling of terminations in either the area postrema or the DMX
  expected:
  - quantity: rostral limit of nTS fibres relative to obex
    value: -240
    tolerance: 40
    unit: um
  - quantity: caudal limit of nTS fibres relative to obex
    value: -800
    tolerance: 80
    unit: um
  criterion: As fig20b-lung-trpv1-terminations, in the lung-instilled Tac1-Cre mice. Reproduced when fibres
    are in SolDL, SolG and SolC, none in the area postrema and DMX, both limits are within tolerance,
    and more than half of the label lies between -440 and -680 um under one reading. Partially
    reproduced when the subnuclei match but the positions do not.
- id: fig20-lung-ts-entry
  statement: Axons of lung-specific afferents run in the TS between 120 um rostral and 120 um caudal of obex
    in TRPV1-Cre mice, and between 240 um rostral and 200 um caudal in Tac1-Cre mice.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 5 (data not
    shown)
  quote: This was detected between +120 and −120 μm (relative to obex) for TRPV1-Cre, and between +240 and
    −200 μm for Tac1-Cre mice (data not shown)
  expected:
  - quantity: rostral limit in the TS, TRPV1-Cre
    value: 120
    tolerance: 40
    unit: um
  - quantity: caudal limit in the TS, TRPV1-Cre
    value: -120
    tolerance: 40
    unit: um
  - quantity: rostral limit in the TS, Tac1-Cre
    value: 240
    tolerance: 40
    unit: um
  - quantity: caudal limit in the TS, Tac1-Cre
    value: -200
    tolerance: 40
    unit: um
  criterion: Positions of the first and last sections with tdT+ axons in the TS as it enters from the ventral
    part of the lateral wall (O6, O7, O8), over the mice of each strain. Reproduced when all four are
    within tolerance, one 40 um section. Partially reproduced when both limits of one strain are.
- id: fig20-lung-no-pa5
  statement: Lung-specific TRPV1-expressing and Tac1-expressing afferents do not label Pa5, Sp5 or the
    hypoglossal nucleus.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 5 (data not
    shown)
  quote: No structures within the Pa5, Sp5, or hypoglossal nucleus were labeled by tdTomato in either
    TRPV1-Cre or Tac1-cre mice
  criterion: A claim of absence that the paper judged by inspection, with no test. Pa5, Sp5 and 12N are
    inspected for tdT+ fibres (anti-DsRed) in all medulla sections of the lung-instilled mice with
    labelled vagal neurons (O6). Reproduced when none is found in either strain, not reproduced when any
    clearly is; the sections examined are listed.
- id: fig20de-lung-tac1-branching
  statement: Lung-specific Tac1-expressing terminations in the nTS branch many times, and single fibres carry
    varicosities close to more than one intrinsic neuron.
  source: Results, AAV-mediated reporter expression in TRPV1-Cre and Tac1-Cre mice, paragraph 5; Figures
    20D and 20E
  quote: We noted numerous branching of lung-specific Tac1 + terminations ( Fig. 20 D ). Furthermore, we
    observed individual lung-specific Tac1 + fibers with varicosities in close proximity to multiple
    neurons
  criterion: In high-magnification z-stacks of SolC (near -520 um) with Nissl stain from lung-instilled
    Tac1-Cre mice, branch points and varicosities next to stained somata are looked for by eye, as the
    paper did. It gives no distance for "close proximity" and no count. Readings (i) apparent contact in
    the projection; (ii) apparent contact in a single optical plane. Reproduced when branching fibres are
    seen and at least one fibre has varicosities by two or more neurons under both readings. Partially
    reproduced when only one of the two features is seen, or the second only under reading (i).
EOF
python tools/claims_check.py claims/kim-2020-mapping.yaml paper/10.1523-eneuro.0494-19.2020.txt
grep -niw rather claims/kim-2020-mapping.yaml; grep -n '—' claims/kim-2020-mapping.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/kim-2020-mapping.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')], len({x['id'] for x in c}))
E
git status --short
```

**Agent calls Bash**

```bash
awk '/^## Discussion/{f=1;n=0;next} /^## References/{f=0} f&&NF{n++; print n": "substr($0,1,90)}' paper/*.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. One criterion needs a fix: I cited the Discussion for grouping SolM as medial, but the Discussion doesn't put SolM consistently in that group.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/kim-2020-mapping.yaml'; s=open(p).read()
a=s.index("The commissural (SolC), gelatinous (SolG) and medial (SolM)"); b=s.index("Reproduced when, over mice, (1) the medial mean")
s=s[:a]+"""The paper does not list the "medial subnuclei". Readings (i) the commissural (SolC),
    gelatinous (SolG) and dorsal lateral (SolDL) subnuclei, the medial/dorsal group of the Discussion,
    paragraph 5; (ii) SolC and SolG, its medial examples there; (iii) SolC, SolG and the medial
    subnucleus (SolM), by name. The lateral group is the ventral (SolV) and ventrolateral (SolVL)
    subnuclei, as in the same paragraph. """+s[b:]
s=s.replace("rostral, and (3) so is Sp5. Partially","rostral, and (3) so is Sp5, under one reading. Partially")
open(p,'w').write(s)
E
grep -n -A22 'id: fig12-trpv1-medial' claims/kim-2020-mapping.yaml
python tools/claims_check.py claims/kim-2020-mapping.yaml paper/10.1523-eneuro.0494-19.2020.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/kim-2020-mapping.yaml`, and the quote checker reports 0 problems. A second reader still has to check it.

**Text read**
- I read the Europe PMC full text (PMC7294455): main text, Methods, all legends and the published review synthesis.
- The text mentions no supplement and links no code, so I read neither.
- From the archive I read only SPARC:381's title and description. Its page also listed summary counts and two protocols.io links. The paper does not cite those protocols, so I did not use them.

**Claims**
- There are 63 claims, all with quotes and criteria.
- 20 have expected values.
- 6 have statistics (7 entries). All are the ANOVA with Sidak's test on neuron diameters in Fig. 3, the only statistical test the paper reports.

**Details the paper leaves open** (O1 to O8 in the file header)

| | Open detail | Readings named |
|---|---|---|
| O1 | How counts are pooled | All neurons pooled, or the mean of the animals |
| O2 | What counts as a labelled neuron | By eye, or an intensity threshold; the authors' own counts first if deposited |
| O3 | Nodose or jugular boundary | The authors' labels, otherwise blinded assignment by gross anatomy; assigned subjectively in the paper |
| O4 | ANOVA form | One-way with all pairs, one-way with the claimed pairs, or two-way |
| O5 | Intensity measure | Raw, or background-subtracted |
| O6 | When a structure counts as innervated | By inspection, or intensity above an unlabelled area |
| O7 | Which mice are behind the tracing figures | All labelled mice, or only those shown |
| O8 | How obex was located | The authors' labels, otherwise section order and the atlas; tolerance is at least one 40 µm section |

Some criteria name their own readings, such as which ganglion a percentage covers, which subnuclei are "medial", and what "limited overlap" means. The 8% limit for "very little" TRKA/TRKB overlap is an assumption, marked as one.

**Missing from the paper's text**
- No PDF or figure images were supplied. Values shown only in Figs. 2, 3, 6, 14 and 15 were not read, and I expect no numbers for them.
- Most anatomical findings were judged by eye, with no measure or threshold, so their outcomes will rest on assumptions.

**Inconsistencies in the paper** (also in the header)
- **AAV counts in TRPV1-tdT:** the printed numbers leave 18 GFP-positive neurons without tdTomato, but the text says 9 lacked "either" marker. The 9 fits neurons lacking both, and the criterion names the readings.
- **Fig. 20 legend:** it describes a panel F that seems to be carried over from Fig. 19.

## End of run

14 turns, 5 minutes, $1.73 at API prices, result: success.
