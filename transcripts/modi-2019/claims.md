# modi-2019 · claims · run 49626908706

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/ tools/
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/modi-2019.yaml 2>/dev/null; ls papers/ | head; cat paper/10.3389-fpsyt.2019.00513.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fpsyt.2019.00513.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fpsyt.2019.00513.txt",
 "offset": 205
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -ril "9wbs-pk4\|by0j-9p9" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v "^./claims" | head -20
```

```
./targets/ebrains_choices.yaml
./targets/ebrains.json
./transcripts/match/ebrains-by0j-9p9/paper-match.md
./transcripts/match/ebrains-9wbs-pk4/paper-match-report.md
./transcripts/match/ebrains-9wbs-pk4/paper-match.md
./transcripts/moscato-2019/claims.md
./papers/match/ebrains-9wbs-pk4.yaml
./papers/match/ebrains-by0j-9p9.yaml
./papers/manifest.yaml
./papers/datasets/modi-2019.yaml
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-9wbs-pk4.yaml papers/match/ebrains-by0j-9p9.yaml; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
  s=json.dumps(t)
  if '9wbs' in s.lower() or 'by0j' in s.lower(): print(json.dumps(t,indent=1)[:3000])
"
```

```
# Whether each paper EBRAINS:9wbs-pk4 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 9wbs-pk4
date: '2026-12-15'
papers:
- doi: 10.3389/fpsyt.2019.00513
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset holds only the three-chamber test videos (sociability trials 1 and 2, social novelty trial 3) of control and NLG3 KO mice, so only the paper's three-chamber findings can be tested on it. Its in vivo and slice electrophysiology, western blots, immunohistochemistry and open field results rest on data not in this dataset; the in vivo recordings appear to be in the sister EBRAINS dataset by0j-9p9, which names the same paper.
  evidence:
  - source: Methods, Three Chamber
    quote: The test phase consisted of three consecutive trials. In the first two trials, sociability was assessed.
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "^datasets:" claims/*.yaml | head -3; f=$(grep -l "^datasets:" claims/*.yaml | head -1); sed -n 1,80p $f; head -40 claims/moscato-2019.yaml; sed -n 1,60p tools/claims_check.py
```

```
# Claims for Moscato, Montagna, De Propris, Tritto, Mapelli & D'Angelo (2019), Frontiers in
# Cellular Neuroscience 13:84, "Long-Lasting Response Changes in Deep Cerebellar Nuclei in vivo
# Correlate With Low-Frequency Oscillations", doi:10.3389/fncel.2019.00084, on EBRAINS dataset
# yfq9-mcp (doi:10.25493/YFQ9-MCP).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by Europe PMC (PMC6414422, open access JATS XML
# flattened to text), in paper/10.3389-fncel.2019.00084.txt, with its Methods, Results, the
# legends of Figures 1 to 7 and the legend of Supplementary Figure S1 (the only supplementary
# item; its image was not supplied, and no result rests on it beyond the ChR2 expression check).
# No PDF was supplied. The equation of the Lorentzian function (Methods, Data Analysis and
# Statistics, paragraph 3) is lost in the extracted text; only its parameter names remain (y0, A,
# w, fc). The paper links no code: its analysis used custom MATLAB and Excel routines, SpikeTrain
# (Neurasmus) for spike sorting, MATLAB xcorr for autocorrelation and OriginPro8 for fits. Its data
# are stated as "available on request to the corresponding author".
#
# Data the paper used, as it reports them: single units recorded extracellularly from the
# fastigial nucleus of urethane-anesthetized C57BL/6 mice of either sex (40.2 +/- 1.8 days old,
# n = 51 units), with a 4 x 4 quartz-coated Pt/W electrode array (Eckhorn matrix, 100 um spacing,
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"; grep -l "  datasets:" claims/*.yaml | head -3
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
[... 184 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)[:4000])"; grep -n -B2 -A3 "  datasets:" claims/arbabi-2023.yaml | head -30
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
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "^- id:" claims/costabile-2023.yaml claims/carrier-2026.yaml; grep -c "  datasets:" claims/costabile-2023.yaml claims/carrier-2026.yaml; grep -n -i "not in either\|none of the\|in neither\|not available" claims/costabile-2023.yaml claims/carrier-2026.yaml | head
```

```
claims/costabile-2023.yaml:35
claims/carrier-2026.yaml:29
claims/costabile-2023.yaml:21
claims/carrier-2026.yaml:29
claims/carrier-2026.yaml:21:# with MATLAB scripts by Ekaterina Morozova (ref. 56). The paper gives none of these scripts.
```

**Agent calls Bash**

```bash
sed -n 1,40p claims/costabile-2023.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/costabile-2023.yaml'))
for c in d['claims']:
    if 'datasets' not in c: print(c['id'], c.get('data'), (c.get('criterion') or '')[:200])
E
```

```
# Claims for Costabile, Balakrishnan, Schwinn & Haesemeyer (2023), "Model discovery to link neural
# activity to behavioral tasks", eLife 12:e83289, tested on DANDI:000235, 000236, 000237 and 000238.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-25,
# protocol as stated in docs/protocol.md (version pilot-19, Reader).
#
# Text read. The version of record (eLife, published 6 June 2023), paper/10.7554-elife.83289.txt,
# extracted from the publisher PDF (also under paper/): main text, the legends of Figures 1 to 7,
# Table 1, Methods, Data availability. The PDF was opened only to read Figure 6 (panels F and G)
# and Figure 7 (panel E), whose values the text does not give. eLife's figure supplements
# (Figure 1, 2, 3, 4, 5, 6 and 7, figure supplement 1) are online only: neither their panels nor
# their legends are in the PDF or the text. The Results state what each of them shows, and the
# claims that rest on them (region enrichments, Figure 6, figure supplement 1D, E, G to I;
# Figure 7, figure supplement 1A to E) are written from those Results sentences and from the
# code that draws them. Supplementary file 1 (Z-Brain region abbreviations) and the MDAR checklist
# are not under paper/; neither holds results.
#
# Code read. github.com/haesemeyer/mine_pub at commit 368d75650a1de92d9dd6c7dd1aadff24be6ba379,
# the revision the paper archives (Software Heritage, Haesemeyer 2023). It holds the CNN
# (model.py), the Taylor routines (taylorDecomp.py), the MINE interface (mine.py), the simulation
# scripts for Figures 1 to 4 (cnn_fit_test.py, cnn_nonlin_test.py, cnn_sta_test.py, mine_edf.py,
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "sem\b\|s\.e\.m\|tolerance is\|tolerance" claims/moscato-2019.yaml | head -20; sed -n 40,80p claims/moscato-2019.yaml
```

```
73:    tolerance: 0.99
79:    within tolerance and all units fire spontaneously; the range is reported. The dataset may
90:    tolerance: 2.6
93:    tolerance: 2.5
117:    tolerance: 4.07
121:    tolerance: 2.51
125:    tolerance: 1.99
129:    tolerance: 3.7
133:    tolerance: 1.31
137:    tolerance: 3.27
141:    tolerance: 1.8
144:    tolerance: 0.8
152:    means are within tolerance over the burst-first units the dataset holds.
173:    tolerance: 12.8
177:    tolerance: 10.2
186:    tolerance under one reading; the pause part, a claim of absence, is reproduced when the paired
199:    tolerance: 5.2
203:    tolerance: 3.8
207:    Reproduced when both means over the pause-first units the dataset holds are within tolerance.
221:    tolerance: 0.6
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "datasets" tools/claims_check.py tools/entry.py | head -20
```

```
tools/entry.py:90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
tools/entry.py:91:    if record.get("datasets"):
tools/entry.py:92:        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
tools/entry.py:99:    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]
tools/entry.py:279:        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
tools/entry.py:329:        # except for these two kinds, which must say; and in an attempt on several datasets a finding about the data
tools/entry.py:330:        # names the datasets it is about (docs/protocol.md, the attempt record).
tools/entry.py:331:        import datasets as archive_datasets
tools/entry.py:332:        used = [archive_datasets.folder(archive_datasets.key_of(d["archive"], str(d["id"])))
tools/entry.py:333:                for d in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else [])]
tools/entry.py:360:            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
tools/entry.py:361:                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
tools/entry.py:362:                                    f"(`datasets:`, from {', '.join(used)})")
tools/entry.py:368:            for d in f.get("datasets") or []:
tools/entry.py:381:                elif len(f.get("datasets") or used) > 1:
tools/entry.py:383:                                        f"the finding the one dataset they are of (`datasets:`)")
tools/entry.py:441:            if outcome.get("blocked_by") == "dataset_missing" and not attempt.get("missing_datasets"):
tools/entry.py:443:                                    "dataset under `missing_datasets`, with why it could not be used")
```

**Agent calls Bash**

```bash
python3 -c "
import sys;sys.path.insert(0,'tools');import datasets as d
print(d.folder(d.key_of('ebrains','9wbs-pk4')), d.folder(d.key_of('ebrains','by0j-9p9')))"
```

```
ebrains-9wbs-pk4 ebrains-by0j-9p9
```

**Agent**

The paper is complete in `paper/` (Europe PMC JATS, Methods, and legends of all four supplementary figures). It links no code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/modi-2019.yaml",
 "content": "# Claims for Modi, Pimpinella, Pazienti, Zacchi, Cherubini & Griguoli (2019), Frontiers in\n# Psychiatry 10:513, \"Possible Implication of the CA2 Hippocampal Circuit in Social Cognition\n# Deficits Observed in the Neuroligin 3 Knock-Out Mouse, a Non-Syndromic Animal Model of Autism\",\n# doi:10.3389/fpsyt.2019.00513, tested on EBRAINS 9wbs-pk4 (doi:10.25493/9WBS-PK4) and by0j-9p9\n# (doi:10.25493/BY0J-9P9).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read. The version of record as served by Europe PMC (PMC6659102, open access JATS XML\n# flattened to text), paper/10.3389-fpsyt.2019.00513.txt: main text, Methods, the legends of\n# Figures 1 to 8 and of the four supplementary figures (S1 western blot, S2 open field, S3 band\n# occurrence frequency, S4 short-term plasticity). The supplementary files are figures only; their\n# legends are in the text and their numbers are in the Results. No PDF was supplied, so no figure\n# was read; values shown only in figures (the sociability and social novelty scores of Figure 1B\n# and 1D, the CA3 firing frequencies of Figure 5F, the pre-spike STA values of Figure 2D and 2E)\n# have no numbers here. The equation of the IPSC decay fit is lost in the extracted text. The\n# paper links no code; its analyses used Clampfit and pClamp 10.4, GraphPad Prism 8, custom MATLAB\n# scripts (not published), wave_clus (Chaure et al.), chronux and MATLAB pwelch.\n#\n# Data the paper used, as it reports them. Male NLG3 knock-out mice and wild-type littermates\n# (controls), from heterozygous mating after 10 backcrosses on C57BL6/J, analyzed blind to genotype.\n# Behavior: three-chamber test (chambers 20 x 40 x 21 cm, 6 lux, ANY-maze video tracking), 10 min\n# habituation, then two 10 min sociability trials (stranger 1 under a wire cup against an empty\n# cup, its side alternated between trials 1 and 2) and, 1 h later, one 10 min social novelty trial\n# (stranger 1 familiar, stranger 2 novel), 9 controls and 9 KO. Open field (60 x 60 cm, 10 min,\n# 12 x 12 cm zones, 9 inner and 12 outer blocks), 10 controls and 9 KO. In vivo, anesthetized mice\n# (P50 to 70, tiletamine/zolazepam and xylazine), glass electrodes in the CA2 or CA3 pyramidal\n# layer, signals digitized at 10 kHz and filtered at 3 kHz (Multiclamp 700B, Digidata 1550,\n# pClamp 10): field potentials (LFP, with multi-unit activity in the same signal; CA2 17 controls\n# and 14 KO, CA3 15 and 11 for the power analysis; CA2 12 and 12, CA3 14 and 8 for the\n# spike-triggered average) and juxtacellular recordings of single bursting neurons (CA2 8 and 8,\n# CA3 6 and 6) monitored for 5 to 10 min. Ex vivo slices (P30 to 40), whole-cell voltage clamp of\n# CA2 principal cells: sEPSCs (with picrotoxin) and sIPSCs (with CNQX and DL-APV), 6 controls and 5\n# KO cells; evoked IPSCs at -50 mV with stratum pyramidale stimulation at 0.1 Hz, with\n# omega-conotoxin GVIA (CCK component, 11 and 7 cells) or omega-agatoxin IVA (PV component, 4 and\n# 5 cells), and 5-pulse 20 Hz trains (5 and 4 cells). Immunohistochemistry of CCK8 and PV puncta\n# in CA2 (PCP4-identified), 3 mice per genotype. Western blot of hippocampal NLG3.\n#\n# Datasets. ebrains-9wbs-pk4 (\"NLG3KO mice exhibit deficits in social behavior\") is described by\n# its archive as the three-chamber data, sociability trials 1 and 2 and social novelty trial 3,\n# of control and NLG3 KO mice, as video tracking files. ebrains-by0j-9p9 (\"Trans-synaptic\n# signaling and rhythmogenesis in the hippocampus\") is described as in vivo CA2 and CA3\n# recordings from anesthetized NLG3 KO mice, NLG3 R451C knock-in mice and littermate controls;\n# only its NLG3 KO and NLG3 KO control recordings belong to this paper. Whether it holds the\n# juxtacellular recordings of Figure 5 as well as the field recordings is the author's to find.\n# The open field, slice, immunohistochemistry and western blot data are in neither dataset (the\n# paper's Data Availability says the data are in the manuscript and supplementary files); those\n# claims carry no `datasets` and no public data are known for them.\n#\n# Method details the paper leaves open, named in the criteria with the readings it allows: how\n# three-chamber interaction time is measured (time in the compartment or time investigating the\n# cup) and how the two sociability trials are combined; the unit of n for the in vivo analyses\n# (recording file or animal); the filters (type and order) of the STA analysis and the sign of the\n# MUA threshold; the STA window (1 s in the Methods, -1 to +1 s in the Results; it does not affect\n# the 0 to 250 ms mean); the CEEMDAN settings and the rule for assigning IMFs to bands; the\n# normalization of relative power (centering, and length in samples or seconds) and whether the\n# Results' Welch method is meant instead; the length of LFP analyzed; the amplitude used for band\n# occurrence counts; which region the printed band occurrence values are from; which pre-spike\n# bins form the \"power before spikes\"; the burst-detection interval (20 to 50 ms) and spike\n# detection for juxtacellular recordings; how bursting principal cells were selected.\n#\n# Inconsistencies in the text, kept as printed. The KO and control exploration times of Figure 1B\n# are given as \"111 +/- 10.2 s vs 84 +/- 6.6 s ... and 155 +/- 8.4 s vs 85.4 +/- 5.3 s ... in NLG3\n# KO and control mice, respectively\", read here as animal against object within each genotype.\n# CA2 and CA3 half widths are printed with the same values and p (0.33 +/- 0.3 and 0.3 +/- 0.02 ms,\n# p = 0.59), and the CA2 sentence labels the control value \"NLG3 KO\". The theta occurrence\n# frequency is printed as 2.5 +/- 0.16 against 0.3 +/- 0.12 Hz with p = 0.17. The Figure 2 legend\n# prints the STA intervals as \"250-0 s\" and \"0-250 s\" (ms in the Results). The Abstract and\n# Discussion say theta power is reduced in CA2 and CA3; the Results give p = 0.1 for CA2 theta.\n# The Results call the CA2 pre-spike reduction one \"in theta and fast gamma bands\" but report low\n# gamma at p = 0.019 as well. The Figure 1 legend gives stars (p < 0.02, 0.001, 0.0001) not tied to\n# the comparisons. Tolerances are the SEM the paper prints with each mean.\nschema_version: 2\npaper: doi:10.3389/fpsyt.2019.00513\nclaims:\n- id: fig1b-control-sociability\n  statement: In the three-chamber sociability test, control mice spend more time exploring the\n    cage holding a stranger mouse than the empty cage (155 +/- 8.4 s against 85.4 +/- 5.3 s, p <\n    0.0001, Mann-Whitney test, n = 9).\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 1; Figure 1B\n  quote: while control mice exhibited normal levels of sociability, spending more time in exploring\n    the mouse cage with respect to the empty one (object) ... 155 ± 8.4 s vs 85.4 ± 5.3 s, p <\n    0.0001, Mann–Whitney test\n  datasets:\n  - ebrains-9wbs-pk4\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 9 control mice\n  expected:\n  - quantity: control exploration time, mouse cage\n    value: 155\n    tolerance: 8.4\n    unit: s\n  - quantity: control exploration time, object (empty cage)\n    value: 85.4\n    tolerance: 5.3\n    unit: s\n  criterion: Interaction time per mouse from the ANY-maze tracking of the sociability trials\n    (Methods, Three Chamber), compared between the mouse cage and the object cage with a\n    Mann-Whitney test (Methods, Statistical Analysis; Figure 1 legend), p < 0.05. The paper does\n    not fix how interaction time is measured or how the two 10 min trials are combined. Readings,\n    measure (a) time in the compartment holding each cup (the score definition, Methods) or (b)\n    time investigating the cup (the tracking zone around it); trials (i) the mean of trials 1 and\n    2, (ii) their sum, (iii) each trial separately. Reproduced when, under one reading, the mouse\n    cage time exceeds the object time with p < 0.05 and both means are within tolerance;\n    partially reproduced when the difference holds but the means are not within tolerance. A\n    Wilcoxon signed-rank test, suited to the paired design, is shown as a variant.\n- id: fig1b-ko-no-sociability\n  statement: NLG3 KO mice show no preference for the mouse cage over the empty cage (111 +/- 10.2\n    s against 84 +/- 6.6 s, p = 0.08, Mann-Whitney test, n = 9).\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 1; Figure 1B\n  quote: NLG3 KO mice did not show any preference for the mouse cage ( Figures 1A, B ) ... (111 ±\n    10.2 s vs 84 ± 6.6 s, p = 0.08 Mann–Whitney test\n  datasets:\n  - ebrains-9wbs-pk4\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.08\n    n: 9 NLG3 KO mice\n  expected:\n  - quantity: KO exploration time, mouse cage\n    value: 111\n    tolerance: 10.2\n    unit: s\n  - quantity: KO exploration time, object (empty cage)\n    value: 84\n    tolerance: 6.6\n    unit: s\n  criterion: A claim of absence, judged on the paper's test, a Mann-Whitney test of KO mouse cage\n    against object times at p < 0.05 (Methods, Statistical Analysis), measured as in\n    fig1b-control-sociability under the reading that claim matches (or, if none matches, under\n    each reading). Reproduced when the test finds no difference; not reproduced when it does.\n    The difference and the means are reported either way.\n- id: fig1b-ko-less-mouse-exploration\n  statement: NLG3 KO mice spend less time exploring the stranger mouse's cage than controls (111\n    against 155 s), suggesting reduced interest in a conspecific.\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 1; Figure 1B\n  quote: The exploration time of mouse cage was significantly lower in NLG3 KO mice as compared to\n    controls\n  datasets:\n  - ebrains-9wbs-pk4\n  expected:\n  - quantity: KO exploration time, mouse cage\n    value: 111\n    tolerance: 10.2\n    unit: s\n  - quantity: control exploration time, mouse cage\n    value: 155\n    tolerance: 8.4\n    unit: s\n  criterion: Mouse cage time per animal measured as in fig1b-control-sociability, KO against\n    control with a Mann-Whitney test (Methods, Statistical Analysis). The paper prints no p for\n    this comparison; the parenthesis after the sentence gives within-genotype tests. Reproduced\n    when KO time is lower with p < 0.05 under one reading of that claim.\n- id: fig1d-control-social-novelty\n  statement: In the social novelty test, control mice spend more time exploring the novel than\n    the familiar mouse (84.2 +/- 15 s against 50.2 +/- 5.6 s, p = 0.02, Mann-Whitney test, n = 9).\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 2; Figure 1D\n  quote: while control mice spent more time exploring the “novel” than the “familiar” mouse ... The\n    interaction time was 84.2 ± 15 s vs 50.2 ± 5.6 s ( p = 0.02, Mann–Whitney test)\n  datasets:\n  - ebrains-9wbs-pk4\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.02\n    n: 9 control mice\n  expected:\n  - quantity: control interaction time, novel mouse\n    value: 84.2\n    tolerance: 15\n    unit: s\n  - quantity: control interaction time, familiar mouse\n    value: 50.2\n    tolerance: 5.6\n    unit: s\n  criterion: Interaction time with each cup in the 10 min social novelty trial (trial 3, Methods,\n    Three Chamber), as (a) time in the compartment or (b) time investigating the cup, novel\n    against familiar with a Mann-Whitney test. Reproduced when, under one reading, novel exceeds\n    familiar with p < 0.05 and both means are within tolerance; partially reproduced when the\n    difference holds but the means are not within tolerance. A Wilcoxon signed-rank test is\n    shown as a variant.\n- id: fig1d-ko-no-social-novelty\n  statement: NLG3 KO mice show no preference for the novel over the familiar mouse (61.2 +/- 8.4\n    s against 63.7 +/- 10 s, p = 0.1, Mann-Whitney test, n = 9).\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 2; Figure 1D\n  quote: NLG3 KO mice showed, as in Radyushkin et al., ( 17 ), no preference for the novel animal\n    ... 61.2 ± 8.4 s vs 63.7 ± 10 s ( p = 0.1, Mann–Whitney test) in control and KO mice,\n    respectively\n  datasets:\n  - ebrains-9wbs-pk4\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.1\n    n: 9 NLG3 KO mice\n  expected:\n  - quantity: KO interaction time, novel mouse\n    value: 61.2\n    tolerance: 8.4\n    unit: s\n  - quantity: KO interaction time, familiar mouse\n    value: 63.7\n    tolerance: 10\n    unit: s\n  criterion: A claim of absence, judged on the paper's test, a Mann-Whitney test of KO novel\n    against familiar times at p < 0.05, measured as in fig1d-control-social-novelty under the\n    reading that claim matches (or under each reading if none does). Reproduced when the test\n    finds no difference; not reproduced when it does. The means are reported either way.\n- id: figs2-open-field-locomotion\n  statement: NLG3 KO mice tend to travel a greater total distance (51.7 +/- 5.2 m against 39.4 +/-\n    3.2 m) at a higher velocity (86.2 +/- 8.7 against 65.8 +/- 5.3 mm/s) than controls in the\n    open field, p = 0.057 for each (unpaired t test).\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 2; Figure S2B and\n    S2C\n  quote: NLG3 KO mice showed a strong tendency for an increased total ambulatory distance (\n    Figures S2A, B ; controls: 39.4 ± 3.2 m, n = 10; NLG3 KO: 51.7 ± 5.2 m, n = 9; p = 0.057,\n    unpaired t test) and velocity ( Figure S2C; controls: 65.8 ± 5.3 mm/s; NLG3 KO: 86.2 ± 8.7\n    mm/s, n = 9; unpaired t test, p = 0.057)\n  statistics:\n  - about: total distance\n    test: unpaired t test\n    p: 0.057\n    n: 10 controls and 9 NLG3 KO mice\n  - about: velocity\n    test: unpaired t test\n    p: 0.057\n    n: 10 controls and 9 NLG3 KO mice\n  expected:\n  - quantity: control total distance\n    value: 39.4\n    tolerance: 3.2\n    unit: m\n  - quantity: KO total distance\n    value: 51.7\n    tolerance: 5.2\n    unit: m\n  - quantity: control velocity\n    value: 65.8\n    tolerance: 5.3\n    unit: mm/s\n  - quantity: KO velocity\n    value: 86.2\n    tolerance: 8.7\n    unit: mm/s\n- id: figs2-open-field-no-anxiety\n  statement: Controls and NLG3 KO mice spend similar time in the center (58.7 +/- 5.8 against 61.8\n    +/- 7.8 s) and periphery (541 +/- 5.8 against 538 +/- 7.8 s) of the open field (p = 0.75,\n    unpaired t test), indicating no change in anxiety.\n  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 2; Figure S2D\n  quote: No differences in the time spent in the center ( Figure S2D ; controls: 58.7 ± 5.8 s; NLG3\n    KO: 61.8 ± 7.8 s; p = 0.75, unpaired t test) or peripheral ( Figure S2D ; controls: 541 ± 5.8\n    s; NLG3 KO: 538 ± 7.8 s; p = 0.75, unpaired t test) zones were detected\n  statistics:\n  - about: time in center\n    test: unpaired t test\n    p: 0.75\n    n: 10 controls and 9 NLG3 KO mice\n  - about: time in periphery\n    test: unpaired t test\n    p: 0.75\n    n: 10 controls and 9 NLG3 KO mice\n  expected:\n  - quantity: control time in center\n    value: 58.7\n    tolerance: 5.8\n    unit: s\n  - quantity: KO time in center\n    value: 61.8\n    tolerance: 7.8\n    unit: s\n  - quantity: control time in periphery\n    value: 541\n    tolerance: 5.8\n    unit: s\n  - quantity: KO time in periphery\n    value: 538\n    tolerance: 7.8\n    unit: s\n  criterion: A claim of absence, judged on the paper's test, an unpaired t test at p < 0.05 for\n    center and for periphery time. Reproduced when neither differs.\n- id: fig2d-ca2-sta-reduced\n  statement: In anesthetized mice, the mean spike-triggered average LFP in the 250 ms after a\n    multi-unit spike in CA2 is strongly reduced in NLG3 KO mice (-0.034 +/- 0.001 mV in controls,\n    -0.006 +/- 0.006 mV in KO, p = 0.02, two-sided Wilcoxon rank sum test, n = 12 each).\n  source: Results, Impairment of Spike-Related Slow Wave Activity in the CA2 Region, paragraph 1;\n    Figure 2D\n  quote: When calculating the average value of the LFP in the first 250 ms following a MUA, we\n    observed a strong reduction for NLG3KO as compared to control mice for data recorded in the\n    CA2 region ( Figure 2D , right; −0.034 ± 0.001 mV and −0.006 ± 0.006 mV in control and NLG3\n    KO, respectively; p = 0.02, two-sided Wilcoxon rank sum test)\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - test: two-sided Wilcoxon rank sum test\n    p: 0.02\n    n: 12 control and 12 NLG3 KO CA2 recordings\n  expected:\n  - quantity: control mean STA LFP, 0 to 250 ms after spike, CA2\n    value: -0.034\n    tolerance: 0.001\n    unit: mV\n  - quantity: KO mean STA LFP, 0 to 250 ms after spike, CA2\n    value: -0.006\n    tolerance: 0.006\n    unit: mV\n  criterion: Method from the Methods (Spike-Triggered Average LFP Analysis). Spikes are threshold\n    crossings of the field signal high-passed at 500 Hz, threshold 5 times its standard\n    deviation; the LFP is the signal band-passed at 0.2 to 50 Hz; segments around each spike are\n    averaged per recording; recordings with MUA absent or below 1 Hz are excluded. The value per\n    recording is the mean of its STA from 0 to 250 ms after the spike (Results). Open, filter type\n    and order (a zero-phase Butterworth is used as a standard choice); the threshold sign, read as\n    (a) negative-going crossings or (b) crossings of the absolute value; the unit of n, (i) one\n    value per CA2 recording file or (ii) per animal, averaging its files. Reproduced when, under\n    one reading, KO values are less negative than controls with p < 0.05 by a two-sided Wilcoxon\n    rank sum test and both means are within tolerance; partially reproduced when the test holds\n    but the means are not within tolerance.\n- id: fig2e-ca3-sta-no-difference\n  statement: In CA3, the post-spike STA LFP shows only a non-significant tendency to weaker\n    oscillations in NLG3 KO mice (-0.014 +/- 0.013 mV in controls, 0.02 +/- 0.007 mV in KO, p =\n    0.4, two-sided Wilcoxon rank sum test).\n  source: Results, Impairment of Spike-Related Slow Wave Activity in the CA2 Region, paragraph 1;\n    Figure 2E\n  quote: In CA3 recordings, we observed a tendency to weaker oscillations (although not\n    significant) around the MUA, ( Figure 2E ; −0.014 ± 0.013 mV and 0.02 ± 0.007 mV in control\n    and NLG3 KO mice, respectively; p = 0.4, two-sided Wilcoxon rank sum test)\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - test: two-sided Wilcoxon rank sum test\n    p: 0.4\n    n: 14 control and 8 NLG3 KO CA3 recordings\n  expected:\n  - quantity: control mean STA LFP, 0 to 250 ms after spike, CA3\n    value: -0.014\n    tolerance: 0.013\n    unit: mV\n  - quantity: KO mean STA LFP, 0 to 250 ms after spike, CA3\n    value: 0.02\n    tolerance: 0.007\n    unit: mV\n  depends_on:\n  - fig2d-ca2-sta-reduced\n  criterion: A claim of absence, judged on the paper's test, a two-sided Wilcoxon rank sum test at\n    p < 0.05 of the CA3 post-spike means, computed as in fig2d-ca2-sta-reduced under the reading\n    that claim matches (or each reading if none does). Reproduced when the test finds no\n    difference; not reproduced when it does. The means are reported either way.\n- id: fig3b-ca2-gamma-power-reduced\n  statement: In CA2, the average relative power of low gamma (0.08 +/- 0.003 against 0.06 +/-\n    0.001 mV2) and high gamma (0.005 +/- 0.0003 against 0.002 +/- 0.0002 mV2) is reduced in NLG3\n    KO mice (p < 0.0001, Mann-Whitney test, 17 controls and 14 KO).\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 3B\n  quote: We found a significant reduction in the average relative power of both low gamma and high\n    gamma bands in the CA2 region of NLG3 KO mice as compared to controls ... low gamma: 0.08 ±\n    0.003 mV 2 and 0.06 ± 0.001 mV 2 , p < 0.0001; high gamma: 0.005 ± 0.0003 mV 2 and 0.002 ±\n    0.0002 mV 2 , p < 0.0001 in controls and in NLG3 KO, respectively; Mann–Whitney test)\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: low gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 17 control and 14 NLG3 KO CA2 recordings\n  - about: high gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 17 control and 14 NLG3 KO CA2 recordings\n  expected:\n  - quantity: control relative power, low gamma, CA2\n    value: 0.08\n    tolerance: 0.003\n    unit: mV2\n  - quantity: KO relative power, low gamma, CA2\n    value: 0.06\n    tolerance: 0.001\n    unit: mV2\n  - quantity: control relative power, high gamma, CA2\n    value: 0.005\n    tolerance: 0.0003\n    unit: mV2\n  - quantity: KO relative power, high gamma, CA2\n    value: 0.002\n    tolerance: 0.0002\n    unit: mV2\n  criterion: Method from the Methods (Unsupervised Decomposition of LFPs; Average Relative Power\n    of Individual Bands). The raw LFP, sampled at 10 kHz, is decomposed by CEEMDAN; theta (5 to\n    14 Hz), low gamma (25 to 55 Hz) and high gamma (56 to 120 Hz) are the sums of the IMFs whose\n    mean instantaneous frequency lies in each band. Relative amplitude is the band signal divided\n    by the standard deviation of the raw LFP; relative power is the sum of its squares divided by\n    the signal length. Open, CEEMDAN settings (ensemble size, noise amplitude; standard values\n    used, 100 realizations and noise 0.2 SD, a choice that may move band edges); the length\n    analyzed (whole file); normalization, read as (a) band centered and divided by raw SD, length\n    in samples (a variance ratio), (b) as (a) with length in seconds, (c) unnormalized mean square\n    of the band in mV2 (the unit the paper prints); and the Results' mention of Welch's method,\n    read as (d) band power of the Welch spectrum (Hanning window of 2048 points, 50% overlap,\n    Methods) divided by total power. n is one value per CA2 recording file, with per-animal\n    averaging as a second reading. Reproduced when, under one reading, both bands are lower in KO\n    with p < 0.05 by Mann-Whitney test and the four means are within tolerance; partially\n    reproduced when the tests hold but the means are not within tolerance.\n- id: fig3b-ca2-theta-power-no-difference\n  statement: In CA2, theta relative power does not differ significantly between controls and NLG3\n    KO mice (0.045 +/- 0.002 against 0.033 +/- 0.001 mV2, p = 0.1, Mann-Whitney test).\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 3B\n  quote: ( Figures 3A, B ; theta: 0.045 ± 0.002 mV 2 and 0.033 ± 0.001 mV 2 , p = 0.1\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.1\n    n: 17 control and 14 NLG3 KO CA2 recordings\n  expected:\n  - quantity: control relative power, theta, CA2\n    value: 0.045\n    tolerance: 0.002\n    unit: mV2\n  - quantity: KO relative power, theta, CA2\n    value: 0.033\n    tolerance: 0.001\n    unit: mV2\n  depends_on:\n  - fig3b-ca2-gamma-power-reduced\n  criterion: A claim of absence, judged on the paper's test, a Mann-Whitney test at p < 0.05 of\n    CA2 theta relative power computed as in fig3b-ca2-gamma-power-reduced under the reading that\n    claim matches (or each reading if none does). Reproduced when the test finds no difference;\n    not reproduced when it does. The Abstract and Discussion say theta power is reduced in CA2;\n    this claim follows the Results.\n- id: fig3d-ca3-power-reduced\n  statement: In CA3, NLG3 KO mice have reduced relative power in theta (0.057 against 0.038 mV2),\n    low gamma (0.11 against 0.068 mV2) and high gamma (0.008 against 0.003 mV2), each p < 0.0001\n    (Mann-Whitney test, 15 controls and 11 KO).\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 3D\n  quote: also the CA3 region of NLG3 KO mice showed a reduced power in gamma as well as in theta\n    bands ( Figures 3C, D ; theta: 0.057 ± 0.002 mV 2 and 0.038 ± 0.002 mV 2 , p < 0.0001; low\n    gamma: 0.11 ± 0.005 mV 2 and 0.068 ± 0.003 mV 2 , p < 0.0001; high gamma: 0.008 ± 0.0006 mV\n    2 and 0.003 ± 0.0002 mV 2 , p < 0.0001\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: theta\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 15 control and 11 NLG3 KO CA3 recordings\n  - about: low gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 15 control and 11 NLG3 KO CA3 recordings\n  - about: high gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 15 control and 11 NLG3 KO CA3 recordings\n  expected:\n  - quantity: control relative power, theta, CA3\n    value: 0.057\n    tolerance: 0.002\n    unit: mV2\n  - quantity: KO relative power, theta, CA3\n    value: 0.038\n    tolerance: 0.002\n    unit: mV2\n  - quantity: control relative power, low gamma, CA3\n    value: 0.11\n    tolerance: 0.005\n    unit: mV2\n  - quantity: KO relative power, low gamma, CA3\n    value: 0.068\n    tolerance: 0.003\n    unit: mV2\n  - quantity: control relative power, high gamma, CA3\n    value: 0.008\n    tolerance: 0.0006\n    unit: mV2\n  - quantity: KO relative power, high gamma, CA3\n    value: 0.003\n    tolerance: 0.0002\n    unit: mV2\n  depends_on:\n  - fig3b-ca2-gamma-power-reduced\n  criterion: Relative power of CA3 recordings computed as in fig3b-ca2-gamma-power-reduced, under\n    each reading named there. Reproduced when, under one reading, all three bands are lower in KO\n    with p < 0.05 by Mann-Whitney test and the six means are within tolerance; partially\n    reproduced when one or two bands hold, or all three tests hold but the means are not within\n    tolerance.\n- id: figs3-high-gamma-occurrence-increased\n  statement: The occurrence frequency of high gamma events is increased in NLG3 KO mice in both\n    CA2 and CA3 (22.0 +/- 1.1 Hz against 25.4 +/- 0.7 Hz, p = 0.01, Mann-Whitney test).\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure S3A and S3B\n  quote: We found a significant increase in band occurrence frequency of high gamma band in both CA2\n    and CA3 regions of NLG3 KO mice as compared to controls ... high gamma: 22.0 ± 1.1 Hz and 25.4\n    ± 0.7 Hz, p = 0.01 in controls and in NLG3 KO mice, respectively; Mann–Whitney test)\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.01\n    n: CA2 17 controls and 14 KO; CA3 15 controls and 11 KO (Figure S3 legend)\n  expected:\n  - quantity: control high gamma occurrence frequency\n    value: 22.0\n    tolerance: 1.1\n    unit: Hz\n  - quantity: KO high gamma occurrence frequency\n    value: 25.4\n    tolerance: 0.7\n    unit: Hz\n  depends_on:\n  - fig3b-ca2-gamma-power-reduced\n  criterion: Method from the Methods (Band Occurrence Frequency). Each band signal, extracted as in\n    fig3b-ca2-gamma-power-reduced, is z-scored; cycles whose amplitude exceeds 2 standard\n    deviations are counted, and the count is divided by the recording duration. Open, the\n    amplitude counted, read as (a) the peaks of the z-scored band signal (one per cycle above 2)\n    or (b) the Hilbert envelope, counting cycles within its excursions above 2; and which region\n    the printed values are from, read as CA2 or CA3. Reproduced when high gamma occurrence is\n    higher in KO with p < 0.05 by Mann-Whitney test in both regions and, in one region, both means\n    are within tolerance; partially reproduced when it holds in one region only.\n- id: figs3-theta-low-gamma-occurrence-unchanged\n  statement: The occurrence frequencies of theta (2.5 +/- 0.16 against 0.3 +/- 0.12 Hz, p = 0.17)\n    and low gamma (11.01 +/- 0.17 against 10.5 +/- 0.2 Hz, p = 0.06) do not differ between controls\n    and NLG3 KO mice in either region.\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure S3A and S3B\n  quote: No significant alterations in band occurrence frequency of theta and low gamma rhythms of\n    either regions were observed ( Figures S3A and B ; theta: 2.5 ± 0.16 Hz and 0.3 ± 0.12 Hz, p =\n    0.17; low gamma: 11.01 ± 0.17 Hz and 10.5 ± 0.2 Hz, p = 0.06\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: theta\n    test: Mann-Whitney test\n    p: 0.17\n  - about: low gamma\n    test: Mann-Whitney test\n    p: 0.06\n  expected:\n  - quantity: control low gamma occurrence frequency\n    value: 11.01\n    tolerance: 0.17\n    unit: Hz\n  - quantity: KO low gamma occurrence frequency\n    value: 10.5\n    tolerance: 0.2\n    unit: Hz\n  depends_on:\n  - figs3-high-gamma-occurrence-increased\n  criterion: A claim of absence, judged on the paper's test, a Mann-Whitney test at p < 0.05 of\n    theta and of low gamma occurrence frequency in CA2 and in CA3, computed as in\n    figs3-high-gamma-occurrence-increased under the reading that claim matches (or each if none\n    does). Reproduced when none of the four tests finds a difference; not reproduced when any\n    does. The printed theta values (2.5 against 0.3 Hz with p = 0.17) look misprinted and are not\n    used as expected values; the means are reported.\n- id: fig4a-ca2-power-before-spikes-reduced\n  statement: In CA2, LFP power in the second before a spike is reduced in NLG3 KO mice in theta\n    (0.04 against 0.03 mV2, p < 0.0001), low gamma (0.1 against 0.07 mV2, p = 0.019) and high gamma\n    (0.004 against 0.002 mV2, p < 0.0001), Mann-Whitney test over spikes.\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 4A\n  quote: We found a significant reduction in power before spikes in theta and fast gamma bands in\n    the CA2 region of NLG3 KO mice as compared to controls ( Figure 4A ; theta: 0.04 ± 0.002 mV 2\n    and 0.03 ± 0.0002 mV 2 , p < 0.0001; low gamma: 0.1 ± 0.01 mV 2 and 0.07 ± 0.005 mV 2 , p =\n    0.019; high gamma: 0.004 ± 0.0006 mV 2 and 0.002 ± 0.0004 mV 2 , p < 0.0001\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: theta\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 15535 control and 26092 NLG3 KO spikes\n  - about: low gamma\n    test: Mann-Whitney test\n    p: 0.019\n    n: 15535 control and 26092 NLG3 KO spikes\n  - about: high gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 15535 control and 26092 NLG3 KO spikes\n  expected:\n  - quantity: control pre-spike relative power, theta, CA2\n    value: 0.04\n    tolerance: 0.002\n    unit: mV2\n  - quantity: KO pre-spike relative power, theta, CA2\n    value: 0.03\n    tolerance: 0.0002\n    unit: mV2\n  - quantity: control pre-spike relative power, low gamma, CA2\n    value: 0.1\n    tolerance: 0.01\n    unit: mV2\n  - quantity: KO pre-spike relative power, low gamma, CA2\n    value: 0.07\n    tolerance: 0.005\n    unit: mV2\n  - quantity: control pre-spike relative power, high gamma, CA2\n    value: 0.004\n    tolerance: 0.0006\n    unit: mV2\n  - quantity: KO pre-spike relative power, high gamma, CA2\n    value: 0.002\n    tolerance: 0.0004\n    unit: mV2\n  depends_on:\n  - fig3b-ca2-gamma-power-reduced\n  criterion: Method from the Methods (Spike Time Extraction; Power During Spikes). Spikes are\n    detected from the raw LFP with wave_clus (band-pass 300 to 4500 Hz, threshold 5 standard\n    deviations; wave_clus's own noise estimate, median of the absolute signal over 0.6745, is\n    used as a standard choice); all detected spikes are used, unsorted. Around each spike, the 1\n    s before and the 1 s after are each split into 10 bins of 100 ms, and the relative power of\n    each band is computed per bin as in fig3b-ca2-gamma-power-reduced, under the normalization\n    reading that claim matches. Open, which bins form the \"power before spikes\", read as (a) the\n    mean over the 10 pre-spike bins or (b) the bin just before the spike. KO against control\n    spikes pooled over CA2 recordings, Mann-Whitney test (n = spikes, Figure 4 legend).\n    Reproduced when, under one reading, all three bands are lower in KO with p < 0.05 and the six\n    means are within tolerance; partially reproduced when the tests hold for one or two bands, or\n    for all three with means outside tolerance.\n- id: fig4b-ca3-power-before-spikes-reduced\n  statement: In CA3, LFP power before spikes is reduced in NLG3 KO mice in all bands, theta (0.05\n    against 0.02 mV2), low gamma (0.1 against 0.05 mV2) and high gamma (0.006 against 0.002 mV2),\n    each p < 0.0001 (Mann-Whitney test over spikes).\n  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 4B\n  quote: we also found a significant decrease in power before spikes in all bands of CA3 region in\n    NLG3 KO mice ( Figure 4B ; theta: 0.05 ± 0.0004 mV 2 and 0.02 ± 0.0001 mV 2 , p < 0.0001; low\n    gamma: 0.1 ± 0.0006 mV 2 and 0.05 ± 0.0001 mV 2 , p < 0.0001; high gamma: 0.006 ± 0.0001 mV 2\n    and 0.002 ± 8.6e −5 mV 2 , p < 0.0001\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: theta\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 34804 control and 10875 NLG3 KO spikes\n  - about: low gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 34804 control and 10875 NLG3 KO spikes\n  - about: high gamma\n    test: Mann-Whitney test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 34804 control and 10875 NLG3 KO spikes\n  expected:\n  - quantity: control pre-spike relative power, theta, CA3\n    value: 0.05\n    tolerance: 0.005\n    unit: mV2\n  - quantity: KO pre-spike relative power, theta, CA3\n    value: 0.02\n    tolerance: 0.002\n    unit: mV2\n  - quantity: control pre-spike relative power, low gamma, CA3\n    value: 0.1\n    tolerance: 0.01\n    unit: mV2\n  - quantity: KO pre-spike relative power, low gamma, CA3\n    value: 0.05\n    tolerance: 0.005\n    unit: mV2\n  - quantity: control pre-spike relative power, high gamma, CA3\n    value: 0.006\n    tolerance: 0.0006\n    unit: mV2\n  - quantity: KO pre-spike relative power, high gamma, CA3\n    value: 0.002\n    tolerance: 0.0002\n    unit: mV2\n  depends_on:\n  - fig4a-ca2-power-before-spikes-reduced\n  criterion: Computed for CA3 recordings as in fig4a-ca2-power-before-spikes-reduced, under each\n    reading named there. The SEMs printed here are below the rounding of the means (0.05 +/-\n    0.0004 on a value given to one significant figure), so the tolerance is 10% of each value.\n    Reproduced when, under one reading, all three bands are lower in KO with p < 0.05 by\n    Mann-Whitney test and the six means are within tolerance; partially reproduced when the tests\n    hold for one or two bands, or for all three with means outside tolerance.\n- id: fig5c-ca2-firing-increased\n  statement: Juxtacellularly recorded CA2 bursting neurons of NLG3 KO mice fire more, in total\n    spikes (3.6 +/- 0.9 against 0.97 +/- 0.3 Hz, p = 0.01), single spikes (1.9 +/- 0.6 against 0.4\n    +/- 0.1 Hz, p = 0.007) and bursts (0.98 +/- 0.2 against 0.2 +/- 0.06 Hz, p = 0.007), than in\n    controls (Mann-Whitney test, n = 8 each).\n  source: Results, Increased Bursting Activity in In Vivo Recordings From CA2 Principal Cells,\n    paragraph 1; Figure 5C\n  quote: A significant increase in the frequencies of total spikes (within and out of burst, Figure\n    5C , left; 0.97 ± 0.3 Hz and 3.6 ± 0.9 Hz in controls and NLG3 KO mice, respectively; p = 0.01,\n    Mann–Whitney test), single spikes ( Figure 5C , middle; 0.4 ± 0.1 Hz and 1.9 ± 0.6 Hz, in\n    controls and NLG3 KO mice, respectively; p = 0.007, Mann–Whitney test), and bursts ( Figure 5C\n    , right; 0.2 ± 0.06 Hz and 0.98 ± 0.2 Hz in controls and NLG3 KO mice, respectively; p = 0.007,\n    Mann–Whitney test) were observed in NLG3 KO mice as compared to controls\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: total spike frequency\n    test: Mann-Whitney test\n    p: 0.01\n    n: 8 control and 8 NLG3 KO CA2 neurons\n  - about: single spike frequency\n    test: Mann-Whitney test\n    p: 0.007\n    n: 8 control and 8 NLG3 KO CA2 neurons\n  - about: burst frequency\n    test: Mann-Whitney test\n    p: 0.007\n    n: 8 control and 8 NLG3 KO CA2 neurons\n  expected:\n  - quantity: control total spike frequency, CA2\n    value: 0.97\n    tolerance: 0.3\n    unit: Hz\n  - quantity: KO total spike frequency, CA2\n    value: 3.6\n    tolerance: 0.9\n    unit: Hz\n  - quantity: control single spike frequency, CA2\n    value: 0.4\n    tolerance: 0.1\n    unit: Hz\n  - quantity: KO single spike frequency, CA2\n    value: 1.9\n    tolerance: 0.6\n    unit: Hz\n  - quantity: control burst frequency, CA2\n    value: 0.2\n    tolerance: 0.06\n    unit: Hz\n  - quantity: KO burst frequency, CA2\n    value: 0.98\n    tolerance: 0.2\n    unit: Hz\n  criterion: Method from the Methods (In Vivo Electrophysiological Recordings) and Results. Only\n    bursting neurons (putative principal cells, firing single spikes intermixed with short\n    bursts) are compared; a burst is two or more action potentials at 20 Hz or more, detected in\n    Clampfit with an interval between 20 and 50 ms. Total frequency is all spikes over the\n    recording time, single spike frequency the spikes outside bursts, burst frequency the bursts.\n    Open, the burst interval, read as (a) 50 ms (the 20 Hz definition) or (b) 20 ms; spike\n    detection on the juxtacellular trace (a threshold of 5 standard deviations of the high-passed\n    signal, as in the Methods for MUA, as a standard choice); how bursting cells are selected\n    (read as cells with at least one burst); the unit of n, read as neurons (Results) or animals\n    (Figure 5 legend, open circles), one neuron per animal if both. Reproduced when, under one\n    reading, all three frequencies are higher in KO with p < 0.05 by Mann-Whitney test and the\n    six means are within tolerance; partially reproduced when the tests hold for one or two\n    measures, or for all three with means outside tolerance. If the dataset holds no\n    juxtacellular recordings the claim cannot be tested on it.\n- id: fig5b-ca2-half-width-similar\n  statement: CA2 neurons recorded in controls and NLG3 KO mice have similar spike half widths\n    (0.33 +/- 0.3 and 0.3 +/- 0.02 ms, p = 0.59, Mann-Whitney test).\n  source: Results, Increased Bursting Activity in In Vivo Recordings From CA2 Principal Cells,\n    paragraph 1; Figure 5B\n  quote: Similar half width were observed in CA2 neurons recorded from NLG3 KO and control mice\n    suggesting that we targeted the same population of neurons ( Figure 5B ; NLG3 KO: 0.33 ± 0.3\n    ms and 0.3 ± 0.02 ms in controls and NLG3 KO mice, respectively; p = 0.59, Mann–Whitney test)\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.59\n    n: 8 control and 8 NLG3 KO CA2 neurons\n  expected:\n  - quantity: control spike half width, CA2\n    value: 0.33\n    tolerance: 0.3\n    unit: ms\n  - quantity: KO spike half width, CA2\n    value: 0.3\n    tolerance: 0.02\n    unit: ms\n  depends_on:\n  - fig5c-ca2-firing-increased\n  criterion: A claim of absence, judged on the paper's test, a Mann-Whitney test at p < 0.05 of\n    the mean spike half width per neuron (full width at half the spike amplitude, a standard\n    definition; the paper gives none), on the neurons of fig5c-ca2-firing-increased. Reproduced\n    when the test finds no difference; not reproduced when it does.\n- id: fig5-ca2-intraburst-frequency-unchanged\n  statement: The spike frequency within single bursts does not differ between controls and NLG3\n    KO mice in CA2 (92.4 +/- 8.8 Hz against 74.3 +/- 12 Hz, p = 0.38, Mann-Whitney test).\n  source: Results, Increased Bursting Activity in In Vivo Recordings From CA2 Principal Cells,\n    paragraph 1\n  quote: No differences in spike frequency within single bursts were observed (controls: 92.4 ±\n    8.8 Hz; NLG3 KO: 74.3 ± 12 Hz; p = 0.38, Mann–Whitney test)\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.38\n    n: 8 control and 8 NLG3 KO CA2 neurons\n  expected:\n  - quantity: control intraburst spike frequency, CA2\n    value: 92.4\n    tolerance: 8.8\n    unit: Hz\n  - quantity: KO intraburst spike frequency, CA2\n    value: 74.3\n    tolerance: 12\n    unit: Hz\n  depends_on:\n  - fig5c-ca2-firing-increased\n  criterion: A claim of absence, judged on the paper's test, a Mann-Whitney test at p < 0.05 of\n    the mean intraburst frequency per neuron, with bursts as in fig5c-ca2-firing-increased.\n    Intraburst frequency is read as (a) spikes minus one over burst duration, or (b) the mean of\n    the inverse ISIs within the burst. Reproduced when the test finds no difference; not\n    reproduced when it does. The means are reported either way.\n- id: fig5f-ca3-firing-unchanged\n  statement: In CA3, the firing frequency of bursting neurons does not change in NLG3 KO mice, and\n    spike half widths are similar (0.33 +/- 0.3 and 0.3 +/- 0.02 ms, p = 0.59), so the increase in\n    excitability is selective for CA2.\n  source: Results, Increased Bursting Activity in In Vivo Recordings From CA2 Principal Cells,\n    paragraph 1; Figure 5E and 5F\n  quote: Similar half widths were observed in CA3 neurons recorded from NLG3 KO and control mice\n    ... ( Figures 5D, E ; controls: 0.33 ± 0.3 ms; NLG3 KO: 0.3 ± 0.02 ms; p = 0.59, Mann–Whitney\n    test). Interestingly, no changes in the firing frequency of CA3 bursting neurons were observed\n    ( Figures 5D, F )\n  datasets:\n  - ebrains-by0j-9p9\n  statistics:\n  - about: spike half width\n    test: Mann-Whitney test\n    p: 0.59\n    n: 6 control and 6 NLG3 KO CA3 neurons\n  depends_on:\n  - fig5c-ca2-firing-increased\n  - fig5b-ca2-half-width-similar\n  criterion: A claim of absence, judged on the paper's test, Mann-Whitney tests at p < 0.05 of\n    total, single spike and burst frequency, and of half width, in CA3 bursting neurons, measured\n    as in fig5c-ca2-firing-increased and fig5b-ca2-half-width-similar under the readings those\n    claims match. Reproduced when none of the four tests finds a difference; not reproduced when\n    any does. The CA3 half widths are printed with the same values and p as CA2, so they are not\n    used as expected values; the means are reported.\n- id: fig6b-sepsc-frequency-increased\n  statement: In slices, sEPSC frequency in CA2 principal cells is increased in NLG3 KO mice (0.6 +/-\n    0.13 Hz against 0.17 +/- 0.05 Hz, p = 0.017, Mann-Whitney test, 6 control and 5 KO cells).\n  source: Results, An Excitatory/Inhibitory Imbalance May Account for Altered Network Activity,\n    paragraph 2; Figure 6B\n  quote: A significant increase in frequency ( Figures 6A, B ; controls: 0.17 ± 0.05 Hz and NLG3\n    KO: 0.6 ± 0.13 Hz; p = 0.017, Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.017\n    n: 6 control and 5 NLG3 KO cells\n  expected:\n  - quantity: control sEPSC frequency\n    value: 0.17\n    tolerance: 0.05\n    unit: Hz\n  - quantity: KO sEPSC frequency\n    value: 0.6\n    tolerance: 0.13\n    unit: Hz\n- id: fig6c-sepsc-amplitude-unchanged\n  statement: sEPSC amplitude in CA2 principal cells does not differ between controls and NLG3 KO\n    mice (33 +/- 3.8 pA against 30.1 +/- 7 pA, p = 0.25, Mann-Whitney test).\n  source: Results, An Excitatory/Inhibitory Imbalance May Account for Altered Network Activity,\n    paragraph 2; Figure 6C\n  quote: but not in amplitude ( Figures 6A, C ; controls: 33 ± 3.8 pA, NLG3 KO 30.1 ± 7 pA; p =\n    0.25, Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.25\n    n: 6 control and 5 NLG3 KO cells\n  expected:\n  - quantity: control sEPSC amplitude\n    value: 33\n    tolerance: 3.8\n    unit: pA\n  - quantity: KO sEPSC amplitude\n    value: 30.1\n    tolerance: 7\n    unit: pA\n- id: fig6e-sipsc-frequency-decreased\n  statement: sIPSC frequency in CA2 principal cells is decreased in NLG3 KO mice (5.4 +/- 0.4 Hz\n    against 10 +/- 1.8 Hz, p = 0.03, Mann-Whitney test).\n  source: Results, An Excitatory/Inhibitory Imbalance May Account for Altered Network Activity,\n    paragraph 2; Figure 6E\n  quote: This effect was associated to a significant decrease in frequency (but not in amplitude)\n    of sIPSCs recorded in the presence of CNQX and DL-APV ( Figures 6D, E ; controls: 10 ± 1.8 Hz,\n    NLG3 KO: 5.4 ± 0.4 Hz; p = 0.03, Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.03\n    n: 6 control and 5 NLG3 KO cells\n  expected:\n  - quantity: control sIPSC frequency\n    value: 10\n    tolerance: 1.8\n    unit: Hz\n  - quantity: KO sIPSC frequency\n    value: 5.4\n    tolerance: 0.4\n    unit: Hz\n- id: fig6f-sipsc-amplitude-unchanged\n  statement: sIPSC amplitude does not differ between controls and NLG3 KO mice (53.6 +/- 13.6 pA\n    against 32.4 +/- 4.3 pA, p = 0.13, Mann-Whitney test).\n  source: Results, An Excitatory/Inhibitory Imbalance May Account for Altered Network Activity,\n    paragraph 2; Figure 6F\n  quote: but not in amplitude ( Figures 6D–F ; controls: 53.6 ± 13.6 pA, NLG3 KO: 32.4 ± 4.3 pA; p\n    = 0.13, Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.13\n    n: 6 control and 5 NLG3 KO cells\n  expected:\n  - quantity: control sIPSC amplitude\n    value: 53.6\n    tolerance: 13.6\n    unit: pA\n  - quantity: KO sIPSC amplitude\n    value: 32.4\n    tolerance: 4.3\n    unit: pA\n- id: eipsc-kinetics-unchanged\n  statement: Evoked monosynaptic IPSCs in CA2 pyramidal cells have similar rise (4.89 +/- 2 against\n    3.3 +/- 1.6 ms, p = 0.6) and decay times (31.1 +/- 2.4 against 26.2 +/- 3.7 ms, p = 0.2) in\n    controls and NLG3 KO mice (Mann-Whitney test).\n  source: Results, Impairment of Perisomatic Inhibition Mediated by GABAergic Interneurons\n    Expressing CCK, paragraph 1\n  quote: IPSCs showed similar rise (controls: 4.89 ± 2 ms, NLG3 KO: 3.3 ± 1.6 ms; p = 0.6,\n    Mann–Whitney test) and decay times (controls: 31.1 ± 2.4 ms, NLG3 KO: 26.2 ± 3.7 ms; p = 0.2,\n    Mann–Whitney test) in both genotypes\n  statistics:\n  - about: rise time\n    test: Mann-Whitney test\n    p: 0.6\n  - about: decay time\n    test: Mann-Whitney test\n    p: 0.2\n  expected:\n  - quantity: control IPSC rise time\n    value: 4.89\n    tolerance: 2\n    unit: ms\n  - quantity: KO IPSC rise time\n    value: 3.3\n    tolerance: 1.6\n    unit: ms\n  - quantity: control IPSC decay time\n    value: 31.1\n    tolerance: 2.4\n    unit: ms\n  - quantity: KO IPSC decay time\n    value: 26.2\n    tolerance: 3.7\n    unit: ms\n- id: fig7b-cck-component-reduced\n  statement: The CCK-mediated (omega-conotoxin GVIA-sensitive) component of the evoked IPSC in CA2\n    pyramidal cells is strongly reduced in NLG3 KO mice (21 +/- 4.8% against 58.2 +/- 5.5%, p =\n    0.0003, Mann-Whitney test, 11 control and 7 KO cells).\n  source: Results, Impairment of Perisomatic Inhibition Mediated by GABAergic Interneurons\n    Expressing CCK, paragraph 2; Figure 7B\n  quote: the CCK component of the evoked IPSC (sensitive to ω-Ctx-GVIA, 1 μM) was strongly reduced\n    in NLG3 KO mice as compared to controls ( Figure 7A, B , controls: 58.2 ± 5.5%, NLG3 KO: 21 ±\n    4.8%; p = 0.0003, Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.0003\n    n: 11 control and 7 NLG3 KO cells\n  expected:\n  - quantity: control CCK component of evoked IPSC\n    value: 58.2\n    tolerance: 5.5\n    unit: \"%\"\n  - quantity: KO CCK component of evoked IPSC\n    value: 21\n    tolerance: 4.8\n    unit: \"%\"\n- id: fig7d-pv-component-unchanged\n  statement: The PV-mediated (omega-agatoxin IVA-sensitive) component of the evoked IPSC does not\n    differ between controls and NLG3 KO mice (39.8 +/- 21% against 34 +/- 11%, p = 0.9,\n    Mann-Whitney test, 4 control and 5 KO cells).\n  source: Results, Impairment of Perisomatic Inhibition Mediated by GABAergic Interneurons\n    Expressing CCK, paragraph 2; Figure 7D\n  quote: the PV component (sensitive to ω-Agtx-IVA, 300 nM) was unaltered in both genotypes (\n    Figures 7C, D ; controls: 39.8 ± 21%, NLG3 KO: 34 ± 11%; p = 0.9, Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.9\n    n: 4 control and 5 NLG3 KO cells\n  expected:\n  - quantity: control PV component of evoked IPSC\n    value: 39.8\n    tolerance: 21\n    unit: \"%\"\n  - quantity: KO PV component of evoked IPSC\n    value: 34\n    tolerance: 11\n    unit: \"%\"\n- id: figs4-short-term-depression-unchanged\n  statement: Trains of five stimuli at 20 Hz produce similar short-term depression of IPSCs in\n    controls and NLG3 KO mice (last over first response 0.48 +/- 0.08 against 0.28 +/- 0.04, p =\n    0.1), and also after omega-conotoxin GVIA (0.58 +/- 0.2 against 0.3 +/- 0.1, p = 0.65).\n  source: Results, Impairment of Perisomatic Inhibition Mediated by GABAergic Interneurons\n    Expressing CCK, paragraph 3; Figure S4\n  quote: this stimulation paradigm led to a similar short-term depression in both NLG3 KO and\n    control mice ( Figure S4 , ratio last/first response, controls: 0.48 ± 0.08, NLG3 KO: 0.28 ±\n    0.04; p = 0.1, Mann–Whitney test) ... without altering in both genotypes the degree of\n    depression of the remaining components ( Figure S4 , ratio last/first response; controls: 0.58\n    ± 0.2, NLG3 KO: 0.3 ± 0.1; p = 0.65, Mann–Whitney test)\n  statistics:\n  - about: before omega-conotoxin GVIA\n    test: Mann-Whitney test\n    p: 0.1\n    n: 5 control and 4 NLG3 KO cells\n  - about: after omega-conotoxin GVIA\n    test: Mann-Whitney test\n    p: 0.65\n    n: 5 control and 4 NLG3 KO cells\n  expected:\n  - quantity: control last over first IPSC ratio\n    value: 0.48\n    tolerance: 0.08\n  - quantity: KO last over first IPSC ratio\n    value: 0.28\n    tolerance: 0.04\n  - quantity: control last over first IPSC ratio, after omega-conotoxin GVIA\n    value: 0.58\n    tolerance: 0.2\n  - quantity: KO last over first IPSC ratio, after omega-conotoxin GVIA\n    value: 0.3\n    tolerance: 0.1\n- id: fig8c-cck-puncta-trend\n  statement: CCK-positive puncta in the CA2 pyramidal layer tend to be fewer in NLG3 KO mice, but\n    not significantly (49.8 +/- 8.8 against 61.6 +/- 7.3 per 1,000 um2, p = 0.07, Mann-Whitney\n    test, 15 sections from 3 animals per genotype).\n  source: Results, Loss of NLG3 Does Not Significantly Affect the CCK- and PV-Mediated\n    Innervation, paragraph 1; Figure 8C\n  quote: Although a tendency toward a reduction of CCK positive puncta in NLG3 KO mice was observed\n    as compared to controls ( Figures 8A–C ; controls: 61.6 ± 7.3, NLG3KO: 49.8 ± 8.8; p = 0.07,\n    Mann–Whitney test), this did not reach statistical significance\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.07\n    n: 15 sections from 3 animals per genotype\n  expected:\n  - quantity: control CCK puncta per 1,000 um2\n    value: 61.6\n    tolerance: 7.3\n  - quantity: KO CCK puncta per 1,000 um2\n    value: 49.8\n    tolerance: 8.8\n- id: fig8f-pv-puncta-unchanged\n  statement: PV-positive puncta in the CA2 principal layer do not differ between controls and NLG3\n    KO mice (63.5 +/- 12 against 64.7 +/- 11, p = 0.6, Mann-Whitney test).\n  source: Results, Loss of NLG3 Does Not Significantly Affect the CCK- and PV-Mediated\n    Innervation, paragraph 1; Figure 8F\n  quote: no differences in the number of PV positive puncta measured in the principal layer of CA2\n    region were observed ( Figures 8D–F ; controls: 63.5 ± 12, NLG3KO: 64.7 ± 11; p = 0.6,\n    Mann–Whitney test)\n  statistics:\n  - test: Mann-Whitney test\n    p: 0.6\n    n: 11 sections from 3 controls and 12 sections from 3 NLG3 KO mice\n  expected:\n  - quantity: control PV puncta per 1,000 um2\n    value: 63.5\n    tolerance: 12\n  - quantity: KO PV puncta per 1,000 um2\n    value: 64.7\n    tolerance: 11\n- id: figs1-no-nlg3-protein\n  statement: Western blot of hippocampal lysates shows no NLG3 protein in NLG3 KO mice.\n  source: Methods, Animals; Figure S1\n  quote: Western blot analysis from hippocampal lysates confirmed the lack of NLG3 protein in KO\n    mice ( Figure S1 )\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/modi-2019.yaml'
s=open(p).read()
s=s.replace("""    value: 0.03
    tolerance: 0.0002""","""    value: 0.03
    tolerance: 0.003""")
s=s.replace("""    for all three with means outside tolerance.
- id: fig4b""","""    for all three with means outside tolerance. The KO theta SEM (0.0002) is below the rounding
    of its mean (0.03), so its tolerance is 10% of the value.
- id: fig4b""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/modi-2019.yaml paper/10.3389-fpsyt.2019.00513.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import re
p='claims/modi-2019.yaml'
lines=open(p).read().split('\n')
out=[];i=0
while i<len(lines):
    l=lines[i]
    m=re.match(r'^(\s*)(- )?(\w+): (.+)$',l)
    if m and not l.lstrip().startswith('#'):
        ind=len(m.group(1))+(2 if m.group(2) else 0)
        j=i+1;cont=[]
        while j<len(lines) and lines[j].startswith(' '*(ind+2)) and not re.match(r'^\s*(- )?\w+:( |$)',lines[j]):
            cont.append(lines[j].strip());j+=1
        val=' '.join([m.group(4)]+cont)
        if ': ' in val and not val.startswith(('"',"'",'>','|')):
            out.append(f"{m.group(1)}{m.group(2) or ''}{m.group(3)}: >-")
            out.append(' '*(ind+2)+m.group(4))
            out+= [' '*(ind+2)+c for c in cont]
            i=j;continue
    out.append(l);i+=1
open(p,'w').write('\n'.join(out))
E
python tools/claims_check.py claims/modi-2019.yaml paper/10.3389-fpsyt.2019.00513.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import sys,yaml;sys.path.insert(0,'tools')
from claims_check import norm,flattenings,quote_found
t=flattenings(open('paper/10.3389-fpsyt.2019.00513.txt').read())
d=yaml.safe_load(open('claims/modi-2019.yaml'))
for c in d['claims']:
    if c['id'] in ('figs2-open-field-no-anxiety','fig3d-ca3-power-reduced','fig4b-ca3-power-before-spikes-reduced'):
        q=c['quote']; words=q.split()
        # find longest prefix found
        lo=0
        for k in range(1,len(words)+1):
            if quote_found(' '.join(words[:k]),t): lo=k
            else: break
        print(c['id'], '| fails at:', ' '.join(words[max(0,lo-3):lo+3]))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -B3 -A3 ": >-$" claims/modi-2019.yaml | grep -n "KO: >-\|gamma: >-" ; grep -n "KO: >-\|gamma: >-" claims/modi-2019.yaml
```

```
14:254:    KO: >-
41:442:    gamma: >-
76:638:    gamma: >-
254:    KO: >-
442:    gamma: >-
638:    gamma: >-
```

**Agent calls Bash**

```bash
sed -n 250,258p claims/modi-2019.yaml; sed -n 438,446p claims/modi-2019.yaml; sed -n 634,642p claims/modi-2019.yaml
```

```
unpaired t test), indicating no change in anxiety.
  source: Results, NLG3 KO Mice Exhibit Deficits in Social Behavior, paragraph 2; Figure S2D
  quote: >-
    No differences in the time spent in the center ( Figure S2D ; controls: 58.7 ± 5.8 s; NLG3
    KO: >-
      61.8 ± 7.8 s; p = 0.75, unpaired t test) or peripheral ( Figure S2D ; controls: 541 ± 5.8
    s; NLG3 KO: 538 ± 7.8 s; p = 0.75, unpaired t test) zones were detected
  statistics:
  - about: time in center
  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 3D
  quote: >-
    also the CA3 region of NLG3 KO mice showed a reduced power in gamma as well as in theta
    bands ( Figures 3C, D ; theta: 0.057 ± 0.002 mV 2 and 0.038 ± 0.002 mV 2 , p < 0.0001; low
    gamma: >-
      0.11 ± 0.005 mV 2 and 0.068 ± 0.003 mV 2 , p < 0.0001; high gamma: 0.008 ± 0.0006 mV
    2 and 0.003 ± 0.0002 mV 2 , p < 0.0001
  datasets:
  - ebrains-by0j-9p9
  source: Results, Reduced Power of Theta and Gamma Oscillations, paragraph 1; Figure 4B
  quote: >-
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/modi-2019.yaml'
s=open(p).read()
s=s.replace("    KO: >-\n      61.8","    KO: 61.8").replace("    gamma: >-\n      0.11","    gamma: 0.11").replace("    gamma: >-\n      0.1 ±","    gamma: 0.1 ±")
open(p,'w').write(s)
E
grep -c ": >-$" claims/modi-2019.yaml; grep -n "^      " claims/modi-2019.yaml | head; python tools/claims_check.py claims/modi-2019.yaml paper/10.3389-fpsyt.2019.00513.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n ": >-$" claims/modi-2019.yaml | awk '{print $2}' | sort | uniq -c; grep -n -i "—\|rather" claims/modi-2019.yaml; python3 -c "
import yaml;d=yaml.safe_load(open('claims/modi-2019.yaml'))
c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c),sum('datasets' in x for x in c))"
```

```
22 quote:
31 29 19 29 18
```

**Agent**

I wrote `claims/modi-2019.yaml` with 31 claims. The quote checker reports 0 problems: every quote matches the text word for word and all 43 statistical values were found in it. Nothing is committed.

**Text read:** the published version as served by Europe PMC (PMC6659102, open-access XML flattened to text). It has the main text, the Methods and the legends of all eight figures and four supplementary figures. The supplement is figures only, and their numbers are in the Results. No PDF was supplied, so no figure was read. The paper links no code; its MATLAB scripts are custom and not published.

**Counts:** 31 claims, all with quotes. 29 have statistics, 29 have expected values and 19 have criteria. Tolerances are the SEM the paper prints with each mean. The exception is where the SEM is smaller than the rounding of the mean (Figure 4B, and the knock-out theta value in Figure 4A); there I used 10% of the value and said why.

**Which dataset each claim uses:**
- **`ebrains-9wbs-pk4`:** 5 claims on the three-chamber sociability and social novelty tests.
- **`ebrains-by0j-9p9`:** 13 claims on the in vivo recordings: spike-triggered LFP, band power, band occurrence, power before spikes, and juxtacellular firing.
- **Neither:** 13 claims on the open field, slice recordings, immunohistochemistry and western blot. These data are not deposited, so those claims have no `datasets:` field.

Two points about `ebrains-by0j-9p9`:
- Its description also covers NLG3 R451C knock-in mice. Only the knock-out mice and their controls belong to this paper.
- The description mentions only field recordings, so it may not hold the juxtacellular recordings of Figure 5. The author has to check.

**Details the paper leaves open, and the readings named:**
- **Three-chamber time:** time in the compartment, or time investigating the cup. The two sociability trials can be averaged, summed or taken separately. Both comparisons are within each genotype; a Wilcoxon signed-rank test is a variant.
- **Unit of n for in vivo data:** one value per recording file, or per animal.
- **Spike-triggered LFP:** the threshold sign (negative-going, or absolute value). The filter type is left open; I used a zero-phase Butterworth as a standard choice.
- **Relative power:**
  - (a) the band centred and divided by the raw LFP's SD, over length in samples;
  - (b) the same over length in seconds;
  - (c) unnormalised mean square in mV²;
  - (d) Welch band power over total power, from the Results.
  - The decomposition settings are not given; I used standard ones.
- **Band occurrence:** counting peaks of the z-scored band, or the Hilbert envelope. The paper does not say whether the printed values are from CA2 or CA3.
- **Power before spikes:** the mean of the 10 bins before the spike, or the last bin before it.
- **Bursts:** a detection interval of 50 ms or 20 ms. Juxtacellular spike detection is a standard 5 SD threshold. Selection is cells with at least one burst, and n is neurons or animals.
- **Intraburst frequency:** spikes minus one over burst duration, or the mean of inverse inter-spike intervals.

**Missing or inconsistent in the paper:**
- **Figure-only values:** the Figure 1 sociability and social novelty scores, the Figure 5F CA3 firing rates and the pre-spike spike-triggered values appear only in figures. There is no claim on the scores, and the CA3 firing claim has no expected values.
- **Ambiguous Figure 1B numbers:** the four exploration times are listed in an order that can be read two ways. I read them as animal against object within each genotype.
- **Duplicated half-widths:** CA2 and CA3 half-widths are printed with identical numbers. They are not used as expected values for CA3.
- **Theta occurrence:** printed as 2.5 against 0.3 Hz with p = 0.17, which looks misprinted. It is not used as an expected value.
- **CA2 theta power:** the Abstract and Discussion say it is reduced, but the Results give p = 0.1. The claim follows the Results.
- **Lost equation:** the IPSC decay-fit equation is missing from the extracted text.

## End of run

26 turns, 5 minutes, $2.04 at API prices, result: success.
