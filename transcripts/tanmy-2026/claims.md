# tanmy-2026 · claims · run 48150326651

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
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
cat claims/fouke-2025.yaml | head -150; wc -l paper/*.txt; cat papers/datasets/tanmy-2026.yaml 2>/dev/null; cat tools/claims_check.py | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10162-026-01066-8.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1007-s10162-026-01066-8.txt",
 "offset": 408
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rl "002058" --include=*.yaml --include=*.json . 2>/dev/null | grep -v transcripts | head; ls schemas/
```

```
./papers/manifest.yaml
./papers/match/002058.yaml
./papers/datasets/tanmy-2026.yaml
./targets/dandisets.json
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cat papers/match/002058.yaml | head -60; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    if '002058' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"; python -c "import json;print(json.dumps(json.load(open('schemas/claims.schema.json')),indent=1))" | head -250
```

```
# Whether each paper DANDI:002058 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: 002058
date: '2026-12-08'
papers:
- doi: 10.1007/s10162-026-01066-8
  relation: IsPublishedIn
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The dataset carries the paper's title and its authors (Lu, Tanmy, Wang) and holds one-photon GCaMP imaging of mouse brainstem slices with NMDA, AMPA, DHPG and GABA application, the recordings the paper's Methods describe. The paper names no repository, so the match rests on title, authors and content.
  evidence:
  - source: archive metadata
    quote: supporting the findings that calcium signaling mediated by various transmitter receptors downregulates during development in MNTB neurons
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;print(json.dumps(json.load(open('schemas/claims.schema.json'))['\$defs'],indent=1))"; head -20 claims/yang-2026.yaml
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 102 more lines not kept]
```

**Agent**

The paper is complete: Results, Methods, legends, and Tables 1 to 3. There is no supplement, no linked code, and no PDF. Now I'll write the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/tanmy-2026.yaml",
 "content": "# Claims for Tanmy, Wang & Lu (2026), \"Development of Calcium Signaling in Postsynaptic Neurons\n# of the Medial Nucleus of the Trapezoid Body in the Mouse\", J Assoc Res Otolaryngol,\n# doi:10.1007/s10162-026-01066-8, on DANDI 002058.\n#\n# Provenance. Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub\n# Actions\"), 2026-12-08, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record, open access JATS from Europe PMC (PMC13679670), in\n# paper/10.1007-s10162-026-01066-8.txt: structured abstract, Introduction, Materials and\n# Methods, Results, figure legends of Figures 1 to 7, Tables 1 to 3, Discussion, Data and Code\n# Availability. The paper has no supplement. No PDF was supplied, so no figure was read; values\n# shown only in a figure (Fig. 5B AP probabilities, Fig. 6B-C GABA/glycine amplitudes and areas,\n# the pairwise stars of every bar plot) are not available, and the claims rest on the numbers\n# the text and Tables 1 to 3 print.\n#\n# Code read. None. Code Availability says \"Not applicable\"; analyses were done in Micromanager,\n# ImageJ (Time Series Analyzer V2.0 plugin) and GraphPad Prism 10. No method detail below is\n# settled by code.\n#\n# Data the paper used. Acute coronal brainstem slices (200 to 250 um) from GlyT2-Cre x\n# ROSA26-tdTomato/GCaMP6f mice of both sexes (sexes pooled). Age groups: P7 (P7 and P8 mice),\n# P14 (P14 and P15), P21 (P21 and P22); for GABA/glycine, P1, P2, P3 and P7. Widefield GCaMP6f\n# imaging of the MNTB at 40x, 100 ms exposure; bath-drug experiments 200 frames at 3 s interval\n# (10 min; up to 30 min when an agonist and its antagonist were both applied); synaptic\n# stimulation experiments at 1 frame/s. Agonists: NMDA 200 uM (with glycine 200 uM), AMPA 100\n# uM, 3,5-DHPG 200 uM (3 min), GABA 100 uM with glycine 200 uM. Antagonists: AP5 50 uM, DNQX 50\n# uM, LY367385 50 uM with MPEP 1 uM. Afferent stimulation at the ventral midline, trains of 10,\n# 50 and 100 Hz for 5 s (50, 250, 500 pulses), 0.5 to 0.7 mA. Whole-cell current clamp of MNTB\n# neurons at resting potential (AxoClamp 2B, 50 kHz, AxoGraph X), APs detected at a -20 mV\n# threshold. Unit of analysis: one slice per animal per drug (N = animals); per slice an ROI of\n# 8 to 12 in-focus cells at one focal plane, the cells' mean fluorescence per frame averaged,\n# normalized so the initial value is 100%; the normalized peak amplitude (%) is the maximal\n# percent change and the area under the curve (AU) runs from response onset to return to\n# baseline, both taken on the averaged trace (Fig. 1G legend). The archive's description of\n# DANDI 002058 names GCaMP imaging of MNTB slices with NMDA, AMPA, DHPG and GABA application;\n# whether it also holds the synaptic stimulation imaging and the whole-cell recordings is the\n# author's to find.\n#\n# Statistics (Methods, Data Analyses). Mean +/- SEM over animals. Normality by Kolmogorov-Smirnov;\n# data passing it by parametric (one-way) ANOVA, data failing it by Kruskal-Wallis; Dunn's\n# multiple comparisons post hoc for pairs; alpha 0.05. The \"ANOVA p\" columns of Tables 2 and 3\n# are these omnibus tests.\n#\n# Details the paper leaves open, named here once and referred to by the criteria as \"the open\n# details\":\n#  (D1) Baseline for normalization. \"normalized by setting the initial response at 100%\".\n#       Readings: (a) the first frame; (b) the mean of the frames before drug or stimulus onset.\n#  (D2) Response onset and return to baseline for the area. Not defined. Readings: (a) onset at\n#       drug or stimulus arrival, end at the first frame back at or below 100% (or the end of\n#       the recording); (b) the same with onset and end defined as crossing the baseline plus\n#       2 SD of the pre-drug frames (a standard choice, not from the paper).\n#  (D3) Units of the area (AU). Not stated. Readings: (a) fractional change times seconds;\n#       (b) percent change times seconds; (c) percent change times frames. Table values (NMDA P7\n#       area 81.91 with amplitude 32.7%) are a check on which applies.\n#  (D4) Which slice or ROI stands for an animal when the dataset holds more than one. The paper\n#       says only one slice per animal was used per drug. Readings: (a) the first recorded; (b)\n#       the mean over the animal's slices or ROIs for that drug.\n#  (D5) Normality test and post hoc. K-S per age group, any group failing sends the measure to\n#       Kruskal-Wallis (the Prism per-group test; the paper does not say whether residuals or\n#       groups are tested). The Methods name only Dunn's as post hoc, and the legends say\n#       \"ANOVA post hoc test\". Readings for pairwise tests: (a) Dunn's after either omnibus test\n#       (the Methods as written); (b) Dunn's after Kruskal-Wallis and Tukey after parametric\n#       ANOVA (Prism's usual choice for all pairs, not from the paper). Both omnibus tests are\n#       shown whatever normality gives.\n#  (D6) The cells in an ROI. 8 to 12 in-focus cells chosen by the authors; when the dataset\n#       gives more segmented cells, readings: (a) all cells given; (b) the cells flagged as\n#       used, if flagged.\nschema_version: 2\npaper: doi:10.1007/s10162-026-01066-8\nclaims:\n- id: table1-percent-change-consistent\n  statement: In example ROIs, raw baseline fluorescence varies substantially across individual\n    MNTB neurons, but the percent change to the same agonist is similar across them (averages\n    61.3% for NMDA over 8 cells, 19.9% for AMPA over 11 cells, 10.4% for DHPG over 9 cells).\n  source: Methods, Data Analyses, paragraph 1; Table 1\n  quote: Although the raw fluorescence intensities varied substantially across neurons, the %\n    change in response to the same agonist did not (Table 1 )\n  expected:\n  - quantity: NMDA example ROI, % change of the mean (Fig. 1G)\n    value: 61.3\n    tolerance: 6.1\n    unit: \"%\"\n  - quantity: AMPA example ROI, % change of the mean (Fig. 2A)\n    value: 19.9\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: DHPG example ROI, % change of the mean (Fig. 3A)\n    value: 10.4\n    tolerance: 1.0\n    unit: \"%\"\n  criterion: Table 1 lists the cells of the example ROIs of Figs. 1G, 2A and 3A, which the paper\n    does not identify by animal or file. If the author can identify those recordings (cell\n    count, agonist, raw baseline near 34526, 9957 and 8877 AU), the expected values apply, with\n    % change computed as in Table 1 (mean peak over mean baseline, minus 1). Otherwise the\n    general claim is judged over all bath-agonist ROIs; the paper gives no test, so it is\n    reproduced when, in most ROIs, the coefficient of variation across cells of the % change is\n    no larger than that of the raw baseline (Table 1 has 0.15 against 0.10 for NMDA), and\n    partially reproduced when only the example values cannot be found. The baseline frame is\n    open (D1).\n- id: fig1h-ap5-blocks-nmda\n  statement: The NMDAR antagonist AP5 (50 uM) almost completely abolishes NMDA-evoked Ca2+\n    transients, so the response is mediated by NMDARs.\n  source: Results, NMDA-induced Ca2+ Signaling is Developmentally Downregulated, paragraph 1;\n    Figure 1H\n  quote: Under AP5 treatment, Ca 2 ⁺ transients were almost completely abolished, confirming that\n    the observed signals were indeed mediated by NMDAR activation\n  criterion: In the recordings where NMDA is applied with and without AP5 (the paper shows one\n    example and gives no N, and does not say whether AP5 was given before or with a second NMDA\n    application), the peak amplitude under AP5 is compared with that to NMDA alone, measured as\n    in the Methods (Data Analyses). The paper gives no threshold for \"almost completely\". Named\n    readings, all reported. (a) the AP5 amplitude is below half the NMDA amplitude (\"markedly\n    reduced\", Fig. 1H legend); (b) the AP5 amplitude is at most 20% of the NMDA amplitude\n    (a standard reading of \"almost completely\", not from the paper). Reproduced when every\n    such recording meets reading (a) and reading (b) is reported; partially reproduced when\n    the reduction is consistent but smaller.\n- id: fig1j-nmda-amplitude\n  statement: NMDA-evoked Ca2+ peak amplitude declines with age, 32.7 +/- 4.0% at P7 (N = 22),\n    19.0 +/- 2.0% at P14 (N = 23) and 2.7 +/- 1.0% at P21 (N = 16), with an overall ANOVA p <\n    0.0001.\n  source: Figure 1J; Table 2; Results, NMDA-induced Ca2+ Signaling is Developmentally\n    Downregulated, paragraph 1\n  quote: Population data analysis revealed that the peak amplitude of these responses was\n    highest at P7 ( N = 22), moderate at P14 ( N = 23), and lowest at P21 ( N = 16)\n  statistics:\n  - test: ANOVA across P7, P14 and P21 (parametric or Kruskal-Wallis by normality)\n    p: 0.0001\n    p_relation: \"<\"\n    n: 22, 23 and 16 animals\n  expected:\n  - quantity: NMDA amplitude P7, mean\n    value: 32.7\n    tolerance: 4.0\n    unit: \"%\"\n  - quantity: NMDA amplitude P14, mean\n    value: 19.0\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: NMDA amplitude P21, mean\n    value: 2.7\n    tolerance: 1.0\n    unit: \"%\"\n  criterion: Tolerances are the paper's SEMs. Per animal, the normalized peak amplitude of the\n    ROI-averaged trace (Methods, Data Analyses; Fig. 1G legend), with the open details D1, D4,\n    D6. Omnibus test as in D5. Reproduced when the three means are within tolerance and the\n    omnibus p < 0.05 with P7 > P14 > P21; partially reproduced when the order and significance\n    hold but a mean is outside tolerance. Animal counts different from 22, 23 and 16 are\n    reported.\n- id: fig1k-nmda-area\n  statement: The area of NMDA-evoked Ca2+ responses declines with age, 81.91 +/- 12.47 AU at P7,\n    36.68 +/- 6.23 at P14 and 2.08 +/- 0.39 at P21, with an overall ANOVA p < 0.0001.\n  source: Figure 1K; Table 2\n  quote: The total response area was large at P7, decreased significantly with age\n  statistics:\n  - test: ANOVA across P7, P14 and P21 (parametric or Kruskal-Wallis by normality)\n    p: 0.0001\n    p_relation: \"<\"\n    n: 22, 23 and 16 animals\n  expected:\n  - quantity: NMDA area P7, mean\n    value: 81.91\n    tolerance: 12.47\n    unit: AU\n  - quantity: NMDA area P14, mean\n    value: 36.68\n    tolerance: 6.23\n    unit: AU\n  - quantity: NMDA area P21, mean\n    value: 2.08\n    tolerance: 0.39\n    unit: AU\n  criterion: Tolerances are the paper's SEMs. Area under the ROI-averaged normalized trace from\n    response onset to return to baseline (Methods, Data Analyses), with the open details D1 to\n    D4 and D6; the units reading (D3) that brings the P7 mean within tolerance is reported, and\n    the same reading is used for every area claim. Omnibus test as in D5. Reproduced when the\n    three means are within tolerance under one reading and the omnibus p < 0.05 with P7 > P14 >\n    P21; partially reproduced when the order and significance hold under every reading but no\n    reading matches the values.\n- id: fig1-nmda-p7-p14-area-not-amplitude\n  statement: Between P7 and P14 the NMDA response area falls significantly, while the fall in\n    peak amplitude is not significant, so the decrease involves the kinetics of NMDAR Ca2+\n    entry as well as its size.\n  source: Results, NMDA-induced Ca2+ Signaling is Developmentally Downregulated, paragraph 2;\n    Figure 1J-K\n  quote: By P14, the total response area was significantly reduced compared with P7. This\n    reduction between P7 and P14 was not significant when only the amplitude was analyzed\n  depends_on:\n  - fig1j-nmda-amplitude\n  - fig1k-nmda-area\n  criterion: Pairwise post hoc P7 against P14, on the animals of the two claims above, with\n    the post hoc readings of D5. The area part is reproduced when the P7 to P14 area comparison\n    has p < 0.05 under a reading. The amplitude part is a claim of absence, judged on the\n    Methods' test, Dunn's at alpha 0.05 (D5 reading a); it is reproduced when that test finds\n    no significant P7 to P14 amplitude difference, with the effect size and the Tukey result\n    shown as a variant. The claim is reproduced when both parts hold, partially when one does.\n- id: fig2b-dnqx-blocks-ampa\n  statement: The AMPAR antagonist DNQX (50 uM) largely abolishes AMPA-evoked Ca2+ responses, so\n    they are mediated by AMPARs.\n  source: Results, AMPA-induced Ca2+ Signaling..., paragraph 1; Figure 2B\n  quote: These responses were largely abolished by the selective AMPAR antagonist DNQX (50 μM)\n    (Fig. 2 B), confirming that the signals were mediated by AMPAR activation\n  criterion: As fig1h-ap5-blocks-nmda, for AMPA with and without DNQX. The paper shows one\n    example and gives no N or threshold for \"largely\". Readings, all reported. (a) the DNQX\n    amplitude below half the AMPA amplitude; (b) at most 20% of it (a standard choice, not from\n    the paper). Reproduced when every such recording meets reading (a).\n- id: fig2d-ampa-amplitude\n  statement: AMPA-evoked Ca2+ peak amplitude declines with age, 23.0 +/- 4.0% at P7 (N = 19),\n    18.6 +/- 2.0% at P14 (N = 21) and 9.1 +/- 2.0% at P21 (N = 22), with an overall ANOVA p =\n    0.0003.\n  source: Figure 2D; Table 2\n  quote: The amplitude of Ca 2+ responses reduced progressively with age, although the Ca 2+\n    signaling remained relatively strong even at P21\n  statistics:\n  - test: ANOVA across P7, P14 and P21 (parametric or Kruskal-Wallis by normality)\n    p: 0.0003\n    n: 19, 21 and 22 animals\n  expected:\n  - quantity: AMPA amplitude P7, mean\n    value: 23.0\n    tolerance: 4.0\n    unit: \"%\"\n  - quantity: AMPA amplitude P14, mean\n    value: 18.6\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: AMPA amplitude P21, mean\n    value: 9.1\n    tolerance: 2.0\n    unit: \"%\"\n  criterion: Tolerances are the paper's SEMs. Measured and tested as in fig1j-nmda-amplitude.\n    Reproduced when the three means are within tolerance and the omnibus p < 0.05; partially\n    reproduced when the decline is significant but a mean is outside tolerance.\n- id: fig2e-ampa-area\n  statement: The area of AMPA-evoked Ca2+ responses declines with age, 42.68 +/- 9.89 AU at P7,\n    37.72 +/- 5.41 at P14 and 11.49 +/- 3.63 at P21, with an overall ANOVA p = 0.0002.\n  source: Figure 2E; Table 2\n  inferred: The values and p are only in Table 2; the Fig. 2E legend says only that the area is\n    quantified at each age.\n  statistics:\n  - test: ANOVA across P7, P14 and P21 (parametric or Kruskal-Wallis by normality)\n    p: 0.0002\n    n: 19, 21 and 22 animals\n  expected:\n  - quantity: AMPA area P7, mean\n    value: 42.68\n    tolerance: 9.89\n    unit: AU\n  - quantity: AMPA area P14, mean\n    value: 37.72\n    tolerance: 5.41\n    unit: AU\n  - quantity: AMPA area P21, mean\n    value: 11.49\n    tolerance: 3.63\n    unit: AU\n  criterion: Tolerances are the paper's SEMs. Measured and tested as in fig1k-nmda-area, with\n    the same units reading (D3). Reproduced when the three means are within tolerance and the\n    omnibus p < 0.05; partially reproduced when the decline is significant but a mean is\n    outside tolerance.\n- id: fig2-ampa-pairwise\n  statement: AMPA-evoked amplitude and area fall significantly from P7 to P21 and from P14 to\n    P21, while the decline from P7 to P14 is modest and not significant.\n  source: Results, AMPA-induced Ca2+ Signaling..., paragraph 1; Figure 2E legend\n  quote: Following the onset of hearing at P14, the magnitude of AMPA-induced Ca 2 ⁺ responses\n    showed a modest decline ( N = 21), but the difference compared with P7 was not statistically\n    significant\n  statistics:\n  - about: P7 against P21 and P14 against P21, amplitude and area\n    test: ANOVA post hoc test\n    p: 0.05\n    p_relation: \"<\"\n  depends_on:\n  - fig2d-ampa-amplitude\n  - fig2e-ampa-area\n  criterion: Pairwise post hoc tests on the animals of the two claims above, readings of D5.\n    The legend says \"Both response amplitude and area show consistently significant\n    downregulation from P7 ( N = 19) to P21 ( N = 22), and from P14 ( N = 21) to P21\". The four\n    significant comparisons (P7-P21 and P14-P21, amplitude and area) must each have p < 0.05\n    under a reading. The P7 to P14 part is a claim of absence judged on the Methods' test\n    (Dunn's, alpha 0.05, D5 reading a), for the amplitude (the text says \"magnitude\"; the area\n    is shown as a variant). Reproduced when all four significant comparisons and the absence\n    hold; partially reproduced when at least two of the four hold.\n- id: fig2-ampa-residual-p21\n  statement: At P21 a residual AMPA-evoked Ca2+ signal remains detectable, in contrast to the\n    near absence of NMDA-evoked signals at that age.\n  source: Results, AMPA-induced Ca2+ Signaling..., paragraph 1\n  quote: These persistent AMPA-induced responses contrast with the near absence of NMDA-evoked Ca\n    2 ⁺ signals at the same age\n  depends_on:\n  - fig1j-nmda-amplitude\n  - fig2d-ampa-amplitude\n  criterion: The paper gives no test. Reproduced when the P21 AMPA mean amplitude exceeds the\n    P21 NMDA mean amplitude and the P21 AMPA amplitudes are above zero by a one-sample test\n    (t-test or Wilcoxon signed-rank by K-S normality, a standard choice following the paper's\n    normality rule, not from the paper) at p < 0.05.\n- id: fig3b-mglur-antagonists-block-dhpg\n  statement: The DHPG-evoked Ca2+ response is largely abolished by the combination of the mGluR1\n    antagonist LY367385 (50 uM) and the mGluR5 antagonist MPEP (1 uM), so it is mediated by\n    group I mGluRs.\n  source: Results, Gp-I mGluR Activation-induced Ca2+ Signaling..., paragraph 1; Figure 3B\n  quote: The Ca 2+ response was largely abolished by the combination of LY367385 , antagonist\n    for mGluR1 (50 μM), and MPEP, antagonist for mGluR5 (1 μM)\n  criterion: As fig2b-dnqx-blocks-ampa, for DHPG with and without LY367385 plus MPEP. Readings\n    (a) below half and (b) at most 20% of the DHPG amplitude; reproduced when every such\n    recording meets reading (a).\n- id: fig3d-dhpg-amplitude\n  statement: DHPG-evoked Ca2+ peak amplitude declines with age, 9.3 +/- 2.0% at P7 (N = 16), 7.3\n    +/- 1.0% at P14 (N = 16) and 1.7 +/- 0.4% at P21 (N = 12), with an overall ANOVA p < 0.0001.\n  source: Figure 3D; Table 2\n  quote: 3,5-DHPG-evoked peak Ca 2+ response amplitudes showed a progressive developmental\n    decline, with robust responses observed before hearing onset (P7, N = 16) that reduced\n    thereafter (P14, N = 16) and were largely absent in near-mature neurons (P21, N = 12)\n  statistics:\n  - test: ANOVA across P7, P14 and P21 (parametric or Kruskal-Wallis by normality)\n    p: 0.0001\n    p_relation: \"<\"\n    n: 16, 16 and 12 animals\n  expected:\n  - quantity: DHPG amplitude P7, mean\n    value: 9.3\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: DHPG amplitude P14, mean\n    value: 7.3\n    tolerance: 1.0\n    unit: \"%\"\n  - quantity: DHPG amplitude P21, mean\n    value: 1.7\n    tolerance: 0.4\n    unit: \"%\"\n  criterion: Tolerances are the paper's SEMs. Measured and tested as in fig1j-nmda-amplitude.\n    Reproduced when the three means are within tolerance and the omnibus p < 0.05 with P7 > P14\n    > P21; partially reproduced when the decline is significant but a mean is outside\n    tolerance.\n- id: fig3e-dhpg-area\n  statement: The area of DHPG-evoked Ca2+ responses declines with age, 21.48 +/- 2.75 AU at P7,\n    15.90 +/- 2.40 at P14 and 1.30 +/- 0.26 at P21, with an overall ANOVA p < 0.0001.\n  source: Figure 3E; Table 2\n  quote: The overall Ca 2+ signal area shows consistently significant developmental\n    downregulation\n  statistics:\n  - test: ANOVA across P7, P14 and P21 (parametric or Kruskal-Wallis by normality)\n    p: 0.0001\n    p_relation: \"<\"\n    n: 16, 16 and 12 animals\n  expected:\n  - quantity: DHPG area P7, mean\n    value: 21.48\n    tolerance: 2.75\n    unit: AU\n  - quantity: DHPG area P14, mean\n    value: 15.90\n    tolerance: 2.40\n    unit: AU\n  - quantity: DHPG area P21, mean\n    value: 1.30\n    tolerance: 0.26\n    unit: AU\n  criterion: Tolerances are the paper's SEMs. Measured and tested as in fig1k-nmda-area, same\n    units reading (D3). Reproduced when the three means are within tolerance and the omnibus p\n    < 0.05; partially reproduced when the decline is significant but a mean is outside\n    tolerance.\n- id: fig3-dhpg-p7-to-p14\n  statement: Both DHPG amplitude and area decline from P7 to P14, and responses are nearly absent\n    at P21.\n  source: Results, Gp-I mGluR Activation-induced Ca2+ Signaling..., paragraph 1; Figure 3D-E\n  quote: Both the amplitude (Fig. 3 D) and the response area (Fig. 3 E) declined by P14 compared\n    with P7. At P21, Ca 2 ⁺ responses were nearly absent, evidenced in both peak amplitude and\n    area values\n  depends_on:\n  - fig3d-dhpg-amplitude\n  - fig3e-dhpg-area\n  criterion: The text does not say whether the P7 to P14 decline is significant (the stars of\n    Fig. 3D-E were not read). Reproduced when the P14 means of amplitude and area are below the\n    P7 means and the P21 means are each below 25% of the P7 means (Table 2 gives 18% and 6%;\n    the 25% bound is a standard reading of \"nearly absent\", not from the paper). The P7 to P14\n    post hoc p-values (D5 readings) are reported.\n- id: fig4-relative-contributions\n  statement: Across receptor types, NMDA gives the strongest Ca2+ response at P7, NMDA and AMPA\n    responses become comparable at P14, AMPA responses are the largest at P21, and DHPG gives\n    the smallest response at all three ages, for both amplitude and area.\n  source: Results, Relative Contributions to Ca2+ Signaling by Various Glutamate Receptors,\n    paragraph 1; Figure 4A-B\n  quote: Analyses of both Ca 2 ⁺ response amplitude and area revealed that at P7, the\n    NMDA-induced response was the strongest ... In all three age groups, the Ca 2 ⁺ response\n    elicited by 3,5-DHPG was the smallest among the three receptor types\n  depends_on:\n  - fig1j-nmda-amplitude\n  - fig1k-nmda-area\n  - fig2d-ampa-amplitude\n  - fig2e-ampa-area\n  - fig3d-dhpg-amplitude\n  - fig3e-dhpg-area\n  criterion: A re-analysis of the same per-animal values grouped by age (Results, same\n    paragraph); the paper reports no test for Fig. 4. Judged on group means of amplitude and of\n    area at each age. Holds when at P7 NMDA > AMPA > DHPG or NMDA > DHPG > AMPA with NMDA\n    largest; at P14 the NMDA and AMPA means within each other's SEM range (\"comparable\", Table\n    2 gives 19.0 and 18.6%); at P21 AMPA largest; DHPG smallest at every age. Reproduced when\n    all hold for amplitude and area; partially reproduced when they hold for one of them. A\n    within-age omnibus test (D5) is shown as a variant.\n- id: ampa-declines-less-than-nmda-dhpg\n  statement: After hearing onset NMDA- and DHPG-evoked Ca2+ signaling declines markedly, while\n    AMPA-evoked signaling declines much less and remains relatively strong at P21.\n  source: Discussion, Development of AMPA-induced Ca2+ Signaling, paragraph 1; Discussion,\n    paragraph 1\n  quote: AMPA-induced Ca 2 ⁺ signaling was also developmentally downregulated, though to a much\n    lesser extent than NMDA-induced responses\n  depends_on:\n  - fig1j-nmda-amplitude\n  - fig2d-ampa-amplitude\n  - fig3d-dhpg-amplitude\n  expected:\n  - quantity: P21 over P7 mean amplitude, NMDA (2.7/32.7, from Table 2)\n    value: 0.083\n    tolerance: 0.0083\n  - quantity: P21 over P7 mean amplitude, AMPA (9.1/23.0)\n    value: 0.40\n    tolerance: 0.040\n  - quantity: P21 over P7 mean amplitude, DHPG (1.7/9.3)\n    value: 0.18\n    tolerance: 0.018\n  criterion: The ratios are derived from Table 2, not printed; the paper gives no test of the\n    difference in decline. Reproduced when the AMPA ratio exceeds both the NMDA and DHPG ratios\n    for amplitude and for area (Table 2 area ratios 0.025, 0.27 and 0.061); the ratio values\n    with 10% tolerance are reported against the derived values.\n- id: fig5b-ap-probability-no-age-difference\n  statement: Afferent stimulation at 10, 50 and 100 Hz evokes APs in MNTB neurons with no\n    significant difference in AP probability among P7 (N = 29), P14 (N = 20) and P21 (N = 16),\n    the mean being about 50%.\n  source: Results, Synaptic Glutamatergic Activity-induced Ca2+ Signaling..., paragraph 1;\n    Figure 5B\n  quote: On average at the cell population level, there were no significant differences in AP\n    probability among the three age groups, with the mean at about 50% (Fig. 5 B; P7, N = 29;\n    P14, N = 20; P21, N = 16)\n  expected:\n  - quantity: mean AP probability\n    value: 50\n    tolerance: 5\n    unit: \"%\"\n  criterion: AP probability per cell and frequency is the number of APs (peaks crossing -20 mV,\n    Methods, Afferent Stimulation) over the number of pulses (50, 250, 500), which can exceed\n    100%. A claim of absence judged on the paper's test, the Methods' ANOVA (one-way across the\n    three ages, parametric or Kruskal-Wallis by K-S normality, alpha 0.05), run at each\n    frequency since the paper compares ages \"under various stimulation frequencies\".\n    Reproduced when no frequency gives p < 0.05; a two-way age by frequency ANOVA is shown as a\n    variant. The \"about 50%\" mean is read as the mean over cells, pooled over frequencies, or\n    at each frequency; reported under each. The unit is cells in the legend and N in the\n    Results; per-cell is used, per-animal shown if they differ. Needs the whole-cell recordings.\n- id: fig5-ap-probability-bimodal\n  statement: AP probability is bimodal; about half the cells fire with high probability while\n    the others mostly fail to fire (EPSPs only), and some cells fire more than one AP per\n    pulse.\n  source: Results, Synaptic Glutamatergic Activity-induced Ca2+ Signaling..., paragraph 1\n  quote: About half of the cells exhibited high AP probability, while the others exhibited high\n    failure rate (no AP generation but with EPSPs present)\n  depends_on:\n  - fig5b-ap-probability-no-age-difference\n  criterion: The paper gives no threshold. Per cell, AP probability averaged over the three\n    frequencies; \"high\" read as above 50% (a standard split, not from the paper). Reproduced\n    when the fraction of cells above 50% is between 0.35 and 0.65 and the distribution has two\n    modes (most cells below 20% or above 80%, a standard choice), and at least one cell exceeds\n    100% at some frequency.\n- id: fig5c-frequency-dependence\n  statement: Synaptically evoked Ca2+ responses increase with stimulation frequency, and in most\n    cases appear to saturate at 50 Hz.\n  source: Results, Synaptic Glutamatergic Activity-induced Ca2+ Signaling..., paragraph 2;\n    Figure 5C\n  quote: We observed stimulus frequency–dependent Ca 2 ⁺ increases in MNTB neurons, with response\n    amplitudes increasing as the stimulation frequency increased (Fig. 5 C). In most cases, the\n    Ca 2 ⁺ responses appeared to reach saturation at 50 Hz stimulation\n  criterion: Per animal, normalized peak amplitude at 10, 50 and 100 Hz (Methods, Data\n    Analyses). The frequency increase holds when the mean amplitude rises from 10 to 50 Hz and\n    from 10 to 100 Hz at P7 (the example of Fig. 5C; other ages reported). The paper gives no\n    test or threshold for saturation. Readings, all reported. (a) in more than half the animals\n    the 100 Hz amplitude is no larger than the 50 Hz amplitude; (b) in more than half the\n    animals the increase from 50 to 100 Hz is smaller than that from 10 to 50 Hz. Each over P7\n    alone and over all ages. Table 3 means (P7 2.7, 9.7, 14.6%) show the mean still rising at 100\n    Hz. Reproduced when the increase holds and one saturation reading holds; partially\n    reproduced when only the increase holds.\n- id: table3-synaptic-10hz\n  statement: At 10 Hz stimulation the Ca2+ amplitude is 2.7 +/- 0.4% at P7 (N = 20), 2.4 +/- 0.2%\n    at P14 (N = 18) and 8.0 +/- 0.2% at P21 (N = 15), ANOVA p < 0.0001; the area is 0.34 +/-\n    0.06, 0.25 +/- 0.03 and 0.25 +/- 0.05 AU, ANOVA p = 0.7346.\n  source: Table 3, rows 10 Hz; Figure 5D, 5G\n  inferred: The values and p-values are only in Table 3; the text says only that responses were\n    weakest at P21 at every frequency, which the printed 10 Hz P21 amplitude contradicts.\n  statistics:\n  - about: amplitude across ages\n    test: ANOVA\n    p: 0.0001\n    p_relation: \"<\"\n    n: 20, 18 and 15 animals\n  - about: area across ages\n    test: ANOVA\n    p: 0.7346\n    n: 20, 18 and 15 animals\n  expected:\n  - quantity: 10 Hz amplitude P7\n    value: 2.7\n    tolerance: 0.4\n    unit: \"%\"\n  - quantity: 10 Hz amplitude P14\n    value: 2.4\n    tolerance: 0.2\n    unit: \"%\"\n  - quantity: 10 Hz amplitude P21, as printed\n    value: 8.0\n    tolerance: 0.2\n    unit: \"%\"\n  - quantity: 10 Hz area P7\n    value: 0.34\n    tolerance: 0.06\n    unit: AU\n  - quantity: 10 Hz area P14\n    value: 0.25\n    tolerance: 0.03\n    unit: AU\n  - quantity: 10 Hz area P21\n    value: 0.25\n    tolerance: 0.05\n    unit: AU\n  criterion: Tolerances are the paper's SEMs. Measured per animal as in the Methods; omnibus test\n    as in D5; areas with the units reading (D3) fixed by the bath-agonist claims, or, if the\n    stimulation recordings need their own (they are at 1 frame/s), the reading that fits here\n    is reported. The printed P21 amplitude 8.0 +/- 0.2% contradicts the text (\"the weakest at\n    P21\") and has an SEM out of line with its mean; readings (a) 8.0 as printed and (b) 0.8, a\n    misplaced decimal, are both judged. Reproduced when the means are within tolerance under\n    one reading of the P21 value and the two omnibus tests agree in significance with the\n    table; partially reproduced when the significance pattern matches but some means do not.\n- id: table3-synaptic-50hz\n  statement: At 50 Hz stimulation the Ca2+ amplitude is 9.7 +/- 2.0% at P7 (N = 20), 6.5 +/- 1.0%\n    at P14 (N = 18) and 2.7 +/- 0.4% at P21 (N = 16), ANOVA p = 0.0023; the area is 1.99 +/-\n    0.42, 1.34 +/- 0.18 and 1.07 +/- 0.12 AU, ANOVA p = 0.3324.\n  source: Table 3, rows 50 Hz; Figure 5E, 5H\n  inferred: The values and p-values are only in Table 3.\n  statistics:\n  - about: amplitude across ages\n    test: ANOVA\n    p: 0.0023\n    n: 20, 18 and 16 animals\n  - about: area across ages\n    test: ANOVA\n    p: 0.3324\n    n: 20, 18 and 16 animals\n  expected:\n  - quantity: 50 Hz amplitude P7\n    value: 9.7\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: 50 Hz amplitude P14\n    value: 6.5\n    tolerance: 1.0\n    unit: \"%\"\n  - quantity: 50 Hz amplitude P21\n    value: 2.7\n    tolerance: 0.4\n    unit: \"%\"\n  - quantity: 50 Hz area P7\n    value: 1.99\n    tolerance: 0.42\n    unit: AU\n  - quantity: 50 Hz area P14\n    value: 1.34\n    tolerance: 0.18\n    unit: AU\n  - quantity: 50 Hz area P21\n    value: 1.07\n    tolerance: 0.12\n    unit: AU\n  criterion: As table3-synaptic-10hz. Reproduced when the means are within tolerance and the\n    omnibus tests agree in significance with the table (amplitude significant, area not);\n    partially reproduced when the significance pattern matches but some means do not.\n- id: table3-synaptic-100hz\n  statement: At 100 Hz stimulation the Ca2+ amplitude is 14.6 +/- 2.0% at P7 (N = 20), 12.6 +/-\n    2.0% at P14 (N = 18) and 10.7 +/- 2.0% at P21 (N = 16), ANOVA p = 0.3653; the area is 1.38\n    +/- 0.13, 1.07 +/- 0.10 and 0.44 +/- 0.07 AU, ANOVA p < 0.0001.\n  source: Table 3, rows 100 Hz; Figure 5F, 5I\n  inferred: The values and p-values are only in Table 3.\n  statistics:\n  - about: amplitude across ages\n    test: ANOVA\n    p: 0.3653\n    n: 20, 18 and 16 animals\n  - about: area across ages\n    test: ANOVA\n    p: 0.0001\n    p_relation: \"<\"\n    n: 20, 18 and 16 animals\n  expected:\n  - quantity: 100 Hz amplitude P7\n    value: 14.6\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: 100 Hz amplitude P14\n    value: 12.6\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: 100 Hz amplitude P21\n    value: 10.7\n    tolerance: 2.0\n    unit: \"%\"\n  - quantity: 100 Hz area P7\n    value: 1.38\n    tolerance: 0.13\n    unit: AU\n  - quantity: 100 Hz area P14\n    value: 1.07\n    tolerance: 0.10\n    unit: AU\n  - quantity: 100 Hz area P21\n    value: 0.44\n    tolerance: 0.07\n    unit: AU\n  criterion: As table3-synaptic-10hz. Reproduced when the means are within tolerance and the\n    omnibus tests agree in significance with the table (amplitude not significant, area\n    significant); partially reproduced when the significance pattern matches but some means do\n    not.\n- id: fig5-synaptic-developmental-decline\n  statement: Regardless of stimulation frequency, synaptically evoked Ca2+ responses are\n    strongest at P7, reduced at P14 and weakest at P21, in both amplitude and area.\n  source: Results, Synaptic Glutamatergic Activity-induced Ca2+ Signaling..., paragraph 2;\n    Figure 5D-I\n  quote: Regardless of the stimulus frequency, consistent with the results of bath application\n    of glutamatergic receptor agonists, the Ca 2 ⁺ responses were the strongest at P7, reduced\n    at P14 and the weakest at P21\n  depends_on:\n  - table3-synaptic-10hz\n  - table3-synaptic-50hz\n  - table3-synaptic-100hz\n  criterion: Judged on the per-age means for each frequency and measure (six series). The\n    legend adds that transients were \"significantly reduced by P21\", with the post hoc of D5.\n    Reproduced when all six series have P7 >= P14 >= P21 in mean with P21 below P7, and the P7\n    against P21 post hoc is significant (p < 0.05) in most of the six; partially reproduced when\n    at least four series follow the order. Table 3 as printed does not follow the order for\n    10 Hz amplitude, and its omnibus tests are not significant for 10 and 50 Hz area and 100 Hz\n    amplitude; both facts are reported beside the result.\n- id: fig6-gaba-glycine-neonatal\n  statement: Co-application of GABA (100 uM) and glycine (200 uM) evokes small Ca2+ transients\n    in MNTB neurons at P1, smaller and less frequent at P2, further reduced at P3 and absent at\n    P7, with significant differences between P1 and P3/P7 by one-way ANOVA (P1 N = 6, P2 N = 6,\n    P3 N = 8, P7 N = 5).\n  source: Results, GABA/Glycine-induced Ca2+ Signaling..., paragraph 1; Figure 6A-C\n  quote: One-way ANOVA revealed statistically significant differences in the response amplitude\n    or area between P1 and P3/P7 (Fig. 6 B, C; P1, N = 6; P2, N = 6; P3, N = 8; P7, N = 5)\n  statistics:\n  - about: P1 against P3 and P7, amplitude or area\n    test: one-way ANOVA, post hoc\n    p: 0.05\n    p_relation: \"<\"\n    n: 6, 6, 8 and 5 animals at P1, P2, P3 and P7\n  criterion: Per animal, normalized peak amplitude and area as in the Methods. The Fig. 6B-C\n    values are only in the figure, which was not read, so no means are expected. One-way\n    ANOVA over the four ages (or Kruskal-Wallis by normality, D5) with pairwise post hoc (D5\n    readings). \"Amplitude or area\" and \"P3/P7\" are read as (a) P1 against P3 and P1 against P7\n    both significant for at least one of amplitude or area; (b) both significant for each of\n    amplitude and area. Reproduced when the means fall P1 > P2 > P3 > P7 (or P3 and P7 tied\n    near zero) and reading (a) holds; reading (b) is reported.\n- id: fig6de-gaba-glycine-regression\n  statement: Ca2+ response to GABA/glycine correlates negatively with age over P1 to P7, R =\n    -0.616 (p = 0.001) for peak amplitude and R = -0.732 (p < 0.0001) for area.\n  source: Figure 6D-E; Results, GABA/Glycine-induced Ca2+ Signaling..., paragraph 1\n  quote: Linear regression analyses showing a significant negative relationship (downregulation)\n    between peak amplitude and age (R = −0.616, p = 0.001), and between response area and age\n    (R = −0.732, p < 0.0001)\n  statistics:\n  - about: peak amplitude against age\n    test: linear regression\n    statistic: R = -0.616\n    p: 0.001\n    n: 25 animals (P1 6, P2 6, P3 8, P7 5)\n  - about: response area against age\n    test: linear regression\n    statistic: R = -0.732\n    p: 0.0001\n    p_relation: \"<\"\n    n: 25 animals\n  expected:\n  - quantity: R, amplitude against age\n    value: -0.616\n    tolerance: 0.062\n  - quantity: R, area against age\n    value: -0.732\n    tolerance: 0.073\n  criterion: Least-squares regression of per-animal amplitude, and area, on age in postnatal\n    days (1, 2, 3, 7), R the Pearson correlation and p its test. Whether ages are taken as the\n    group day or each mouse's own day is not stated; both are reported. Reproduced when both R\n    are within tolerance and both p < 0.05; partially reproduced when both correlations are\n    significantly negative but an R is outside tolerance.\n- id: agonist-spike-probability\n  statement: In whole-cell recordings, bath agonists occasionally evoked spikes, with fewer cells\n    spiking at older ages; NMDA in 4/5, 3/6 and 0/8 cells and AMPA in 1/4, 0/4 and 0/5 cells at\n    P7, P14 and P21.\n  source: Discussion, Caveats of our Approaches, paragraph 1\n  quote: 'NMDA: 4/5, 3/6, and 0/8 cells at P7, P14, and P21, respectively; AMPA: 1/4, 0/4, and\n    0/5 cells at P7, P14, and P21, respectively'\n  criterion: The paper calls these data not shown; they are testable only if the dataset holds\n    whole-cell recordings during agonist application. A cell spikes when its membrane\n    potential crosses -20 mV (Methods, Afferent Stimulation) during the agonist. Reproduced when\n    the counts match exactly; partially reproduced when the decline with age holds but counts\n    differ.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/tanmy-2026.yaml paper/10.1007-s10162-026-01066-8.txt; grep -nP '\w: ' claims/tanmy-2026.yaml | grep -vP '^\d+:\s*(- )?[a-z_]+: ' | grep -v '^[0-9]*:#' | head; grep -n '—\|rather' claims/tanmy-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/tanmy-2026.yaml'))['claims']
print(len(d),sum('quote' in c for c in d),sum('inferred' in c for c in d),sum('statistics' in c for c in d),sum('criterion' in c for c in d),sum('expected' in c for c in d))"
```

```
26 22 4 12 26 13
```

**Agent**

I wrote `claims/tanmy-2026.yaml`, and the quote checker finds no problems: 26 claims, 22 quotes, 16 statistical values. Nothing is committed.

**Text read:** the version of record, open-access full text from Europe PMC (PMC13679670). It covers the Methods, Results, the legends of Figures 1 to 7, Tables 1 to 3 and the Discussion. The paper has no supplement. There was no PDF, so I read no figures. The paper links no code ("Code Availability: Not applicable"); the analysis was done in ImageJ and GraphPad Prism.

**Claims:** 26 in all, each with a criterion.
- 22 have quotes; 4 are marked inferred because their numbers appear only in tables (the Table 2 AMPA area and the three frequency rows of Table 3).
- 12 record statistics: the overall ANOVA p-values from Tables 2 and 3, the post hoc results the text states, and the Fig. 6D-E regressions (R = −0.616, p = 0.001 and R = −0.732, p < 0.0001).
- 13 have expected values. Tolerances are the paper's SEMs, or 10% where no spread is given.
- What they cover:
  - the antagonist blocks (AP5, DNQX, LY367385 with MPEP);
  - NMDA, AMPA and DHPG amplitude and area by age, with the pairwise results the text states;
  - the relative contribution of each receptor type at each age (Fig. 4);
  - AMPA declining less than NMDA and DHPG;
  - AP probability not differing with age, and its bimodal spread;
  - how the synaptic response depends on stimulation frequency, and its 10, 50 and 100 Hz values;
  - the GABA/glycine responses in newborn mice and their regression on age;
  - the cell variability in Table 1;
  - the spike counts during agonist application that the paper says are "not shown".

**Details the paper leaves open, with the readings named:**
- **D1, baseline for normalisation:** the first frame, or the mean of the frames before the drug.
- **D2, start and end of a response for the area:** from drug arrival back to baseline, or crossings of baseline plus 2 SD (a standard choice, not from the paper).
- **D3, units of the area:** fractional change × s, % × s, or % × frames. Table 2's values are the check on which one applies.
- **D4, which slice stands for an animal:** the first recorded, or the mean over its slices.
- **D5, normality test and post hoc:**
  - Normality is tested per age group with Kolmogorov–Smirnov, which decides between ANOVA and Kruskal–Wallis.
  - Post hoc is Dunn's throughout (as the Methods say), or Tukey after a parametric ANOVA. Tukey is Prism's usual choice and is not from the paper.
- **D6, which cells form an ROI:** all segmented cells, or only those flagged as used.
- **Per-claim thresholds:**
  - "almost completely abolished": below half, or at most 20%.
  - "saturation at 50 Hz": two readings.
  - "high" AP probability: above 50%.
  - "nearly absent": below 25% of the P7 value.
  - The regression's age: the group day, or each mouse's own day.

**Missing from or inconsistent in the paper:**
- No numbers are printed for Fig. 5B (AP probability) or Fig. 6B-C (GABA/glycine), and the pairwise significance stars could not be read without the PDF.
- Table 3 prints the P21 amplitude at 10 Hz as 8.0 ± 0.2%, which contradicts the text saying responses are weakest at P21. The claim names 8.0 and 0.8 as readings.
- Table 3's own ANOVAs are not significant for the 10 and 50 Hz areas or the 100 Hz amplitude. The text and legend still say the response declines at every frequency; the criterion reports this.
- The NMDA % change in Table 1 (61.3%, one example ROI) is far above the 32.7% P7 group mean in Table 2.
- The paper gives no N for the antagonist experiments, and does not say whether the dataset holds the whole-cell recordings.

## End of run

13 turns, 3 minutes, $1.31 at API prices, result: success.
