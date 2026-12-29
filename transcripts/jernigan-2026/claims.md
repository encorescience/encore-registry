# jernigan-2026 · claims · run 48234630739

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
cat claims/fouke-2025.yaml; wc -c paper/*; head -40 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 25,200p claims/fouke-2025.yaml; head -c 3000 paper/*.txt; wc -c paper/*; head -5 paper/*.csv
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cell.2026.10.052.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cell.2026.10.052.txt",
 "offset": 183,
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "supplement.*\(missing\|not available\|was not\)" claims/*.yaml | head; grep -h -i -m3 "supplement.*\(missing\|not available\|not supplied\)" claims/*.yaml | head -20; ls -t claims/*.yaml | head -5
```

```
claims/allen-2026.yaml
claims/arbabi-2023.yaml
claims/asari-2009.yaml
claims/bezaire-2016.yaml
claims/blasing-2022.yaml
claims/boran-2019.yaml
claims/bressan-2026.yaml
claims/doherty-2025.yaml
claims/du-2026.yaml
claims/dvali-2025.yaml
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
  criterion: The supplement was not supplied, so its figure and any numbers are not known. From
  - Open. The online supplement (Supplemental Figures S1 to S10) was not supplied; figs1-silence-probe is written from the Methods alone and its measure and numbers are unknown. The main findings rest on the main text and do not need it.
  - fig6c-pyr-pyr-connections, Figure 6 supplement 1C says doubling increased the theta frequency, and Table 7 gives a theta peak of 9.8 Hz against 7.8 Hz; this expected value and its test were missing and are added.
  - Open. The supplement (S1 to S5 Figs), Figures 1 to 5, Eqs 2 to 4 and the reference list were not available; Eq 1 (O1), the weights (O2), the deletion gap score and alignment type (O8) and eplimited's source (O5) remain open with the readings named in the header.
    Neurosci. 41, 5553) and Supplementary Fig. 1, which was not available to this reader. The
  source: Results 2.4, paragraph 2 (values in the supplement, not available)
  criterion: The supplement with the values was not available, so only the direction is judged.
# supplementary movies were not supplied; no claim rests on them. Supplementary Table 2 prints
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
head -120 claims/zynudheen-2026.yaml; grep -n "^[a-z_]*:" claims/zynudheen-2026.yaml; sed -n 1,80p tools/claims_check.py
```

```
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
# and 2.10), the figure legends or the supplement, and the details they leave open are named in
# the criteria.
#
[... 185 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas/; python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"; cat papers/datasets/jernigan-2026.yaml 2>/dev/null; grep -rl 000578 targets* papers 2>/dev/null | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 199 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1)); print(json.dumps(d['properties'].get('checks'),indent=1)[:1500])"; cat papers/match/000578.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
for x in (it if isinstance(it,list) else it.values()):
  if '000578' in json.dumps(x)[:200]: print(json.dumps(x)[:2000])"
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
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -A12 '"000578"' targets/dandisets.json | head -40; grep -n -B2 -A10 '000578' targets/description_papers.yaml | head -30
```

```
3496:   "dandiset": "000578",
3497-   "name": "Neural correlates of individual facial recognition in a social wasp",
3498-   "published_version": "0.261027.1550",
3499-   "asset_count": 93,
3500-   "size_gb": 2019.13,
3501-   "data_standards": [
3502-    "Neurodata Without Borders (NWB)"
3503-   ],
3504-   "species": [
3505-    "Polistes fuscatus"
3506-   ],
3507-   "approaches": [
3508-    "electrophysiological approach"
116-      title: "Activity map of a cortico-cerebellar loop underlying motor planning"
117-      note: The description says the data are from this paper.
118:  "000578":
119-    - doi: 10.1016/j.cell.2026.10.052
120-      title: "Neural correlates of facial recognition in a social wasp"
121-      note: The dandiset is named with the title of the paper's preprint (10.1101/2024.04.11.589095), and its contributors are the paper's authors; this is the published version.
122-  "000623":
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python -c "
import pandas as pd
a=pd.read_csv('10.1016-j.cell.2026.10.052.supp-media-1.csv');print(a.label.value_counts());print(a.est_neuropil.value_counts());print(a.tract.value_counts());print((a.front_wasp_index>0.33).sum())
b=pd.read_csv('10.1016-j.cell.2026.10.052.supp-media-2.csv');print(b.label.value_counts())
c=pd.read_csv('10.1016-j.cell.2026.10.052.supp-media-3.csv');print(c['Stimulus.set'].value_counts(), c.overlap.value_counts())
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pandas as pd
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd paper; python -c "
import csv,collections as C
a=list(csv.DictReader(open('10.1016-j.cell.2026.10.052.supp-media-1.csv')))
for k in ['label','est_neuropil','tract']: print(C.Counter(r[k] for r in a))
print(sum(float(r['front_wasp_index'])>0.33 for r in a if r['front_wasp_index'] not in ('','NA')))
b=list(csv.DictReader(open('10.1016-j.cell.2026.10.052.supp-media-2.csv')));print(C.Counter(r['label'] for r in b))
c=list(csv.DictReader(open('10.1016-j.cell.2026.10.052.supp-media-3.csv')));print(C.Counter(r['Stimulus.set'] for r in c),C.Counter(r['overlap'] for r in c))
"
```

```
Counter({'non-wasp-selective': 648, 'Wasp_shape_only_cell': 99, 'Wasp_cell': 35, 'Wasp_shape_n_color_cell': 12})
Counter({'CB': 292, 'MB': 240, 'Medulla': 200, 'Ped': 26, 'Med_CB': 22, 'Lobula': 9, 'CX': 5})
Counter({'CB-OT': 473, 'Lateral': 239, 'Medial': 82})
47
Counter({'Wasp_shape_only_cell': 155, 'non-wasp-selective': 117, 'Wasp_cell': 26, 'Wasp_shape_n_color_cell': 13})
Counter({'1': 261, '2': 182, '3': 29}) Counter({'TRUE': 249, 'FALSE': 223})
```

**Agent calls Bash**

```bash
python -c "
import csv
r=list(csv.DictReader(open('10.1016-j.cell.2026.10.052.supp-media-4.csv')))
print(len(r),sum(float(x['face_coefv'])>float(x['body_coefv']) for x in r),sum(float(x['padj'])<0.05 for x in r),sum(float(x['p-value'])<0.05 for x in r))
try:
  from scipy import stats;print(stats.f.sf(7.265428616,29,9),stats.f.sf(7.265428616,9,29))
except Exception as e: print(e)"
```

```
35 35 11 19
No module named 'scipy'
```

**Agent calls Bash**

```bash
python -c "
import math
def fpdf(x,a,b): return math.exp(math.lgamma((a+b)/2)-math.lgamma(a/2)-math.lgamma(b/2)+(a/2)*math.log(a/b)+(a/2-1)*math.log(x)-((a+b)/2)*math.log(1+a*x/b))
def sf(x,a,b,N=200000,U=2000):
  import math
  # integrate pdf from x to U using substitution
  h=(math.log(U)-math.log(x))/N; s=0
  for i in range(N):
    t=math.exp(math.log(x)+(i+0.5)*h); s+=fpdf(t,a,b)*t*h
  return s
for F in [7.265428616,1.443130687]:
  print(F, sf(F,29,9), sf(F,9,29))
"
```

```
7.265428616 0.0019123375246691404 1.8643276398095046e-05
1.443130687 0.29045775681083763 0.21605941695682762
```

**Agent calls Write**

```json
{
 "file_path": "claims/jernigan-2026.yaml",
 "content": "# Claims for Jernigan et al. (2026), Cell, \"Neural correlates of facial recognition in a social\n# wasp\", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS\n# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends\n# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the\n# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9\n# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five\n# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1\n# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit\n# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports\n# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the\n# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA\n# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)\n# recording metadata of Table S1 for 28 wasps (stimulus sets 1 to 3; the stimulus set 4 wasps are\n# missing). No PDF was supplied and no figure was read; no number below is read from a figure.\n#\n# Code read. None. The paper links no repository; its code is Data S9, not supplied. Two details\n# are settled by the preprint's Table S2 (media-4): the per-cell face against body F-test is R's\n# two-sided var.test of the variance of the 30 face means over that of the 10 body means (its\n# printed p-values are twice the upper F(29, 9) tail, checked for two rows), and its padj column\n# is a Benjamini-Hochberg adjustment over the 35 cells.\n#\n# Data the paper used, as it reports them. Wild-caught reproductive female Polistes fuscatus, head\n# fixed, a 64-channel Cambridge Neurotech H5 or H8 silicon probe inserted through the mushroom\n# bodies along one of three tracts (central, lateral, medial), recorded at 25 kHz with an Intan\n# RHD2000, spike sorted with Kilosort3 (stimulus sets 1 and 2) or Kilosort4 (sets 3 and 4) and\n# curated in Phy. Tracts were labelled with micro-ruby and localized by confocal microscopy. Images\n# were shown for 600 ms with 1200 ms of grey between them, on a 60 Hz monitor 13.5 cm from the\n# wasp, with a small looming motion; onsets were aligned by an audio signal on an analog channel\n# and a photodiode. 1616 visually responsive units from 31 wasps: 785 units from 17 wasps with\n# stimulus set 1 (three tracts), 311 from 3 wasps with set 2 (central tract), 265 from 7 wasps\n# with set 3 and 255 from 4 wasps with set 4. Stimulus set 1: 300 front-facing wasp images (30\n# faces on 10 bodies) and 300 matched pixel scrambles, each shown once; cars, natural objects,\n# geometric shapes, front-facing non-wasp arthropods, side-view wasps and side-view wasp\n# silhouettes, 16 images each shown 16 times; front-facing wasp silhouettes of the 10 bodies (the\n# number of presentations is not stated; 2,296 presentations in all imply 160, so 16 each); in one\n# recording also the 30 faces without a body. Set 2: front wasp silhouettes (3), patterns (12),\n# photos (12), side wasps (6), side silhouettes (6), cars (5), shapes (18), scrambles (12), each 16\n# times. Set 3: 42 combinatorial faces (2 frons x 3 inner eye x 7 clypeus) on 3 bodies, plus\n# contrast categories, each 10 times. Set 4: the set 1 categories, scrambles chunked into 3, 7, 30\n# and 500 sections, and 81 images with a fixed area of yellow on a black face, each 5 times. The\n# measured variables are spike times per unit, stimulus identities and onsets, channel positions\n# and the tract or neuropil of each unit. The archive's dandiset is titled \"Neural correlates of\n# individual facial recognition in a social wasp\" (the preprint's title); the paper says it holds\n# the raw recordings, sorted spike tables, stimuli and metadata.\n#\n# Methods common to many claims (STAR Methods, Quantification and Statistical Analyses and Stimulus\n# category selectivity). Total response rate is the mean firing rate from 0 to 1080 ms after\n# onset; comparisons between categories use it. Peak rate is the rate in a peak window chosen by\n# hand for each unit in the 'on' response from its PSTH; comparisons within a category (faces,\n# bodies) use it. For set 4, net rate is the response rate minus the mean rate in the 40 ms before\n# onset over the whole session, averaged over the 5 presentations. The selectivity index (SI) of a\n# unit for a target category is (FR_target - mean of FR over the other categories) / (FR_target +\n# that mean), FR being the mean total response rate of a category. A unit is selective for a\n# category when SI > 0.33 (the Results also write \">=0.33\"; the boundary is a variant). A wasp cell\n# is a front wasp selective unit localized to the lateral protocerebrum. Open details, shared by\n# the claims that use them (each criterion names those it uses):\n#   U. Which units are visually responsive. The paper chose them by hand from rasters and PSTHs and\n#      dropped units with mean inter-spike interval below 4 ms or too few spikes. Readings: (a) the\n#      units the dandiset marks as visually responsive or lists in its unit tables, if it marks\n#      them; (b) the units of the preprint tables (media-1 and media-2, by CellID date_unit) for\n#      sets 1 and 2. No reading lets the selection be redone from the spikes; counts that depend\n#      on it are judged under (a) or (b) and blocked where neither exists.\n#   S. Which categories enter the SI. Set 1 categories are cars, natural objects, shapes,\n#      arthropods, side wasps, side silhouettes, front wasps, front silhouettes and scrambles. The\n#      Methods say the front wasp, front silhouette and scramble responses were \"excluded ... from\n#      being directly contrasted against each other\" and \"treated ... as a single response\n#      category when they were the non-target categories\". Readings: (a) for a target among those\n#      three, the other two are left out; for any other target, the three are pooled as one\n#      non-target category; (b) as (a), but for a target among the three the other two are pooled\n#      as one non-target category; (c) all categories separate (the Methods say no finding changes).\n#      For set 2 the front wasp category is (a) the photos or (b) the patterns; set 3 leaves out\n#      arthropod silhouettes and human faces; set 4 uses its core categories.\n#   L. Where a unit is. The paper localized units by the stained tract (histology) and the channel\n#      position. Readings: (a) the neuropil or region the dandiset records per unit or electrode;\n#      (b) the est_neuropil column of the preprint table (media-1; \"CB\" read as central brain, the\n#      lateral protocerebrum near the optic glomeruli), for set 1. The lateral protocerebrum for\n#      sets 2 to 4 is taken as the dandiset records it.\n#   P. The peak window. Chosen by hand per unit and not given. Readings: (a) a window the dandiset\n#      records per unit; (b) the whole 'on' period, 0 to 600 ms; (c) a 200 ms window centred on the\n#      peak of the unit's mean PSTH (10 ms bins) over front wasp trials within 0 to 600 ms (the\n#      width is chosen here, not by the paper).\n#   N. Net rate for sets 1 to 3, named but defined only for set 4. Readings: (a) the set 4\n#      definition (session mean of the 40 ms before onset subtracted); (b) the total response\n#      rate without subtraction.\n#   Z. z-scored rate. Readings: (a) each unit's per-trial rates z-scored over all its trials of the\n#      stimuli analysed, then averaged as the analysis needs; (b) the per-stimulus means z-scored\n#      over stimuli within the unit.\nschema_version: 2\npaper: doi:10.1016/j.cell.2026.10.052\nclaims:\n- id: data-s1-unit-link\n  kind: link\n  statement: The dandiset's units for stimulus sets 1 and 2 can be matched to the units of the\n    paper's per-unit selectivity table (preprint version, media-1 and media-2), and the front wasp\n    SI computed from the dandiset agrees with the table's.\n  source: Supplementary Data S1 (preprint version, paper/...supp-media-1.csv and -2.csv); Data and\n    code availability\n  data: with_labels\n  criterion: Units are matched by recording date and unit number (CellID date_unit) to the\n    dandiset's sessions and unit ids. The link holds (reproduced) when at least 90% of the table's\n    units are found and, for those, the front wasp SI computed here (0 to 1080 ms, reading S(a))\n    is within 0.05 of the table's front_wasp_index (set 1) or wasp_pic_index (set 2) for at least\n    90% of units. Partially reproduced when 50 to 90% are matched or agree. The other readings of\n    S are shown; the one that agrees best is used by the claims that cite reading U(b).\n- id: methods-unit-counts\n  statement: The paper recorded 1616 visually responsive units from 31 wasps across four stimulus\n    sets, 785 units from 17 wasps with set 1, 311 from 3 wasps with set 2, 265 from 7 wasps with\n    set 3 and 255 from 4 wasps with set 4.\n  source: STAR Methods, Quantification and Statistical Analyses, paragraph 1\n  quote: We recorded a total of 1616 visually responsive units from 31 wasps across four stimulus\n    sets. We recorded a total of 785 visually responsive units across three tracts using stimulus\n    set 1 (17 wasps), 311 visually responsive units in the central tract using stimulus set 2 (3\n    wasps), 265 visually responsive units using stimulus set 3 (7 wasps), and 255 visually\n    responsive units using stimulus set 4 (4 wasps).\n  expected:\n  - quantity: visually responsive units, all sets\n    value: 1616\n    tolerance: 161.6\n  - quantity: wasps, all sets\n    value: 31\n    tolerance: 3.1\n  - quantity: units, set 1\n    value: 785\n    tolerance: 78.5\n  - quantity: wasps, set 1\n    value: 17\n    tolerance: 1.7\n  - quantity: units, set 2\n    value: 311\n    tolerance: 31.1\n  - quantity: wasps, set 2\n    value: 3\n    tolerance: 0.3\n  - quantity: units, set 3\n    value: 265\n    tolerance: 26.5\n  - quantity: wasps, set 3\n    value: 7\n    tolerance: 0.7\n  - quantity: units, set 4\n    value: 255\n    tolerance: 25.5\n  - quantity: wasps, set 4\n    value: 4\n    tolerance: 0.4\n  criterion: Count units and subjects per stimulus set under reading U (a, else b). The stimulus\n    set of a session is taken from the dandiset's session metadata. The preprint Table S1 (media-5)\n    lists 18 set 1 wasps; if the dandiset holds 18, the count is reported both ways.\n- id: fig1-example-units\n  statement: Three example units from three animals (unit 186 of wasp 4, unit 270 of wasp 2, unit\n    365 of wasp 3) fire selectively to front-facing wasp images, their mean firing rate to front\n    wasps differing from the other categories.\n  source: Figure 1D to 1F and legend; Results, Neurons selective for forward-facing wasp images,\n    paragraph 1\n  quote: Example raster plots for three units from 3 different animals that show selective firing\n    to front-facing wasp images. ... Letters in the boxplots indicate significant differences in\n    mean firing rate between categories.\n  criterion: From STAR Methods, Within neuron stimulus category response differences, per unit an\n    ANOVA of the total response rate (0 to 1080 ms, per presentation) on stimulus category (the six\n    Figure 1 categories, set 1), then Tukey HSD. Reproduced when, for each of the three units, the\n    ANOVA has p < 0.05, front wasp has the highest mean, and Tukey separates front wasp from every\n    other category at p < 0.05; partially reproduced for one or two units. Wasp numbers are those\n    of Table S1 (preprint media-5 maps them to dates, wasp 2 18July2022, wasp 3 14Mar2022, wasp 4\n    05May2022).\n- id: fig2a-positive-si\n  statement: Most visually responsive units have a positive SI for front-facing wasp images (1212\n    of 1616).\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 2; Figure 2A\n  quote: Most visually responsive units had a positive selectivity to front-facing wasp images\n    compared to other stimulus categories (n=1212/1616, SI > 0).\n  depends_on:\n  - methods-unit-counts\n  expected:\n  - quantity: units with front wasp SI > 0\n    value: 1212\n    tolerance: 121.2\n  criterion: Front wasp SI per unit over all four sets (readings S and U). Reproduced when the\n    count is within tolerance under one reading, and the share above 0 exceeds one half.\n- id: fig2a-selective-units\n  statement: 103 of 1616 visually responsive units are selective for front-facing wasp images (SI\n    > 0.33).\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 2; Figure 2A\n  quote: A subset of units were selective for front-facing wasp images ( Figure 2A , n=103/1616\n    units, SI > 0.33, Data S1 ).\n  depends_on:\n  - methods-unit-counts\n  expected:\n  - quantity: front wasp selective units\n    value: 103\n    tolerance: 10.3\n  criterion: Count of units with front wasp SI > 0.33 over all sets (readings S and U); SI >= 0.33\n    is shown as a variant. Reproduced when the count is within tolerance under one reading.\n- id: fig2a-other-categories-near-zero\n  statement: SI distributions for the five other image categories are centred near 0 with few\n    selective units, while the front wasp distribution is shifted right with a median SI above 0.\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 2; Figure 2A; Figure\n    S3 (not supplied)\n  quote: The distribution of SI scores was centered near 0 for the other 5 image categories, with\n    few units showing evidence of selectivity to non-wasp categories ( Figures 2A , S3 ). In\n    contrast, the distribution for front-facing wasps was shifted to the right, with the median SI\n    score being greater than 0\n  depends_on:\n  - methods-unit-counts\n  criterion: The other five categories are natural objects, cars, shapes, arthropods and side\n    wasps (Figure 1C), over the units shown each. The paper gives no test. Reproduced when the\n    median front wasp SI is above 0 and above each of the other five medians, and for each of the\n    five the count of units with SI > 0.33 is below the front wasp count (103). Readings S and U.\n- id: figs3b-little-overlap\n  statement: Of the 103 front wasp selective units, only 3 are also selective for one of the other\n    five image categories.\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 2; Figure S3B (not\n    supplied)\n  quote: Of the 103 front-facing wasp selective units with selectivity indices ≥0.33, only 3 units\n    had overlapping selectivity with one of the other 5 image categories\n  depends_on:\n  - fig2a-selective-units\n  expected:\n  - quantity: front wasp selective units also selective for another of the five categories\n    value: 3\n    tolerance: 0.3\n  criterion: Among units with front wasp SI > 0.33, count those with SI > 0.33 for natural objects,\n    cars, shapes, arthropods or side wasps (readings S and U). Reproduced when the count is 3\n    under one reading; the tolerance of a count of 3 admits no other value.\n- id: fig2b-body-context-unit\n  statement: Wasp cell 270 of wasp 2 responds much more weakly to the 30 faces shown without a body\n    than with one.\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 2; Figure 2B; STAR\n    Methods, Comparing wasp cell responses to wasp images with and without body context\n  quote: This unit showed substantially weaker responses to images of only the head of a wasp\n  statistics:\n  - test: paired t-test\n    statistic: t = 14.08, df = 29\n    p: 1.71e-14\n    n: 30 faces, one unit\n  expected:\n  - quantity: paired t\n    value: 14.08\n    tolerance: 1.41\n  criterion: From the Methods and the Figure 2B legend, for each of the 30 faces the mean total\n    response rate (0 to 1080 ms) with body context (averaged over its 10 bodies) and without (its\n    head-only presentations), paired t-test in R's form. Reproduced when the with-body rate is\n    higher, p < 0.05 and t is within tolerance.\n- id: figs4-body-context-population\n  statement: Across units with front wasp SI above 0.2, body context strongly raises responses to\n    faces, with effects of body context, face and their interaction.\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 2; Figure S4 (not\n    supplied)\n  quote: This pattern was robust across a larger population of units with an SI score greater than\n    0.2 to front wasp images\n  statistics:\n  - about: body context\n    test: ANOVA, z-scored mean firing rate ~ body context * face\n    statistic: F(1, 3240) = 1080.17\n    p: 2.0e-16\n    p_relation: <\n  - about: body context x face\n    test: ANOVA, z-scored mean firing rate ~ body context * face\n    statistic: F(29, 3240) = 4.42\n    p: 4.35e-14\n  - about: face\n    test: ANOVA, z-scored mean firing rate ~ body context * face\n    statistic: F(29, 3240) = 5.83\n    p: 2.0e-16\n    p_relation: <\n  expected:\n  - quantity: F, body context\n    value: 1080.17\n    tolerance: 108.0\n  - quantity: F, body context x face\n    value: 4.42\n    tolerance: 0.44\n  - quantity: F, face\n    value: 5.83\n    tolerance: 0.58\n  criterion: Units with front wasp SI > 0.2 that were shown the head-only faces. The Methods say\n    only one wasp cell had them; the residual df (3240 = 3300 - 60) imply 3300 observations, 55\n    units with one value per face and context, so the head-only stimuli were shown in more than\n    one recording. Per unit, the mean total response rate per face and context, z-scored (reading\n    Z(b)); a two-way ANOVA with interaction. Reproduced when the body context effect has p < 0.05\n    with higher rates with a body and all three F within tolerance; partially reproduced when the\n    direction and significance hold but an F is outside. The unit count is reported.\n- id: fig2g-localization-set1\n  statement: Of the 47 front wasp selective units recorded with stimulus set 1, 35 (75%) are in\n    the lateral protocerebrum near the optic glomeruli and 11 in the mushroom bodies.\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 3; Figure 2G\n  quote: Most wasp selective units in these recordings (75%, 35/47 wasp cells shown stimulus set 1)\n    were located in the lateral protocerebrum near the optic glomeruli ( Figure 2G ). The other\n    wasp selective units were predominantly located in the mushroom bodies (11/47).\n  depends_on:\n  - methods-unit-counts\n  expected:\n  - quantity: front wasp selective units, set 1\n    value: 47\n    tolerance: 4.7\n  - quantity: of those in the lateral protocerebrum\n    value: 35\n    tolerance: 3.5\n  - quantity: of those in the mushroom bodies\n    value: 11\n    tolerance: 1.1\n  criterion: Set 1 units with front wasp SI > 0.33 (readings S, U), located by reading L. Reproduced\n    when the three counts are within tolerance under one reading and the lateral protocerebrum\n    holds the most.\n- id: wasp-cell-count\n  statement: 77 wasp cells (front wasp selective units in the lateral protocerebrum) were recorded\n    across all stimulus sets, 35 with set 1, 8 with set 3 and 8 with set 4 (so 26 with set 2).\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 3; Results, Wasp\n    cells selective to silhouettes, paragraph 1; STAR Methods, Wasp cell response to faces and\n    facial features, and Wasp cell responses to color content on the face\n  quote: We use the term “ wasp cells” to refer to front-facing wasp selective units that were\n    localized to the lateral protocerebrum (n=77 wasp cells recorded across all stimulus sets).\n  depends_on:\n  - fig2g-localization-set1\n  expected:\n  - quantity: wasp cells, all sets\n    value: 77\n    tolerance: 7.7\n  - quantity: wasp cells, set 1\n    value: 35\n    tolerance: 3.5\n  - quantity: wasp cells, set 3\n    value: 8\n    tolerance: 0.8\n  - quantity: wasp cells, set 4\n    value: 8\n    tolerance: 0.8\n  criterion: Readings S, U and L. The set 2 count of 26 is derived (77 - 35 - 8 - 8) and agrees with\n    the 26 units labelled Wasp_cell in the preprint table media-2; it is reported, not judged. The\n    Results give n=9 set 3 wasp cells once (claim set3-pigment-proportion-null) and n=8 elsewhere.\n    Reproduced when all four counts are within tolerance under one reading. The wasp cells found\n    here, per set, are the population used by the claims that depend on this one.\n- id: figs5-tip-of-shank\n  statement: Wasp cells are more numerous toward the tip of the recording shank, consistent with\n    the lateral protocerebrum localization (stimulus sets 1 and 2).\n  source: Results, Neurons selective for forward-facing wasp images, paragraph 3; Figure S5 (not\n    supplied)\n  quote: We also conducted analyses based on the channel position along the electrode shank where\n    units were recorded rather than neuropil and found consistently higher numbers of wasp cells\n    toward the tip of the recording shank\n  depends_on:\n  - wasp-cell-count\n  criterion: Figure S5 is not supplied, so the bins are open. Units of sets 1 and 2 are binned by\n    the distance of their main channel from the shank tip, (a) in the depth bins of the preprint\n    tables (media-1 and -2, depth_bin, about 250 um each, read with depth measured from the tip\n    as the column's 0 suggests) or (b) in four equal bins over the shank. Reproduced when, in\n    each set, the bin nearest the tip holds more front wasp selective units than any other bin\n    under one reading.\n- id: fig3c-silhouette-coselective\n  statement: Most wasp cells (68 of 77) are also selective for black silhouettes of front-facing\n    wasps.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 2; Figure 3C\n  quote: Most wasp cells were also strongly co-selective to black silhouettes (SI > 0.33) of the\n    front-facing wasp images (n = 68/77, Figure 3C , all stimulus sets).\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells with front silhouette SI > 0.33\n    value: 68\n    tolerance: 6.8\n  criterion: Among the wasp cells, the count with front silhouette SI > 0.33 (reading S).\n- id: fig3d-silhouette-si-correlation\n  statement: Front wasp and front silhouette SI are strongly correlated across units, and\n    especially among wasp cells.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 2; Figure 3D\n  quote: Indeed, there was a strong correlation between front wasp and front silhouette\n    selectivity indices ( Figure 3D ), but especially for wasp cells\n  depends_on:\n  - wasp-cell-count\n  criterion: Pearson correlation in R's form (STAR Methods names Pearson for the scramble analogue\n    and for all selectivity relationships), front wasp SI against front silhouette SI, (1) over\n    all visually responsive units and (2) over wasp cells; which units Figure 3D plots is open,\n    (a) the lateral protocerebrum units as in Figure 3C, or (b) all units. Reproduced when both\n    correlations are positive with p < 0.05 under one reading; the r of each is reported.\n    \"Especially\" is not judged beyond this, as the paper gives no comparison.\n- id: fig3c-side-silhouette-few\n  statement: Only 3 of 77 wasp cells (4%) are co-selective for side-view wasp silhouettes.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 2; Figure 3C\n  quote: In contrast, only 4% (3/77) of the wasp cells were co-selective for silhouettes of\n    side-view wasps\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells with side silhouette SI > 0.33\n    value: 3\n    tolerance: 0.3\n  criterion: Count among wasp cells with side silhouette SI > 0.33 (reading S). Reproduced when the\n    count is 3; partially reproduced when it is at most 5 (under 7% of 77), which keeps the\n    finding that few are.\n- id: fig3c-front-only\n  statement: 9 of 77 wasp cells (12%) are selective to front wasp images but not front\n    silhouettes, 4 of them with no other co-selectivity.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 2; Figure 3C\n  quote: it is important to note that 12% of wasp cells were only strongly selective to the front\n    wasp images and not front silhouettes (n=9/77; 4 of which were only selective to front-facing\n    wasp images with no other co-selectivity, Figure 3C )\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells without front silhouette selectivity\n    value: 9\n    tolerance: 0.9\n  - quantity: of those with no other co-selectivity\n    value: 4\n    tolerance: 0.4\n  criterion: Among wasp cells, those with front silhouette SI <= 0.33; of those, the ones with SI\n    <= 0.33 for every other category of their stimulus set (reading S). The first count is the\n    complement of fig3c-silhouette-coselective.\n- id: fig3c-scramble-coselective\n  statement: A little more than half of the wasp cells (43 of 77) are co-selective for the static\n    scrambles of front-facing wasp images.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 3; Figure 3C\n  quote: A little more than half of the wasp cells (n=43/77) showed strong co-selectivity (SI\n    >0.33) toward a white-noise like static scramble of the front-facing wasp images\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells with scramble SI > 0.33\n    value: 43\n    tolerance: 4.3\n  criterion: Count among wasp cells with scramble SI > 0.33 (reading S).\n- id: fig3c-silhouette-and-scramble\n  statement: About half of all wasp cells (38 of 77) are co-selective to both front silhouettes and\n    scrambles.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 3; Figure 3C\n  quote: Overall, about half of all wasp cells (n=38/77), were co-selective to both front\n    silhouettes and scrambles\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells with front silhouette and scramble SI > 0.33\n    value: 38\n    tolerance: 3.8\n  criterion: Count among wasp cells with both SI > 0.33 (reading S).\n- id: scramble-coselective-also-silhouette\n  statement: All units co-selective for front wasps and scrambles are also strongly selective to\n    front-facing silhouettes, so they do not respond to color alone.\n  source: Results, Wasp cells selective for scrambled images are sensitive to shape information,\n    paragraph 3\n  quote: All units that were co-selective for front wasps and scrambles were also strongly\n    selective to the front-facing silhouettes, indicating that they did not respond to color\n    alone.\n  depends_on:\n  - fig3c-scramble-coselective\n  - fig3c-silhouette-and-scramble\n  criterion: Among wasp cells with scramble SI > 0.33, count those with front silhouette SI <=\n    0.33 (reading S). Reproduced when there are none. The paper's own counts (43 scramble\n    co-selective, 38 of them also silhouette co-selective) imply 5 exceptions; the count found is\n    reported against both, and the claim is partially reproduced when the exceptions are at most\n    5 and the counts of the two claims it depends on hold.\n- id: fig3e-scramble-si-correlation\n  statement: Across all visually responsive units scramble SI correlates with front wasp SI, but\n    among wasp cells there is no correlation between the two.\n  source: Results, Wasp cells have complex responses to color and shape, paragraph 3; Figure 3E;\n    STAR Methods, Wasp cell responses to scramble images, paragraph 1\n  quote: While there was an overall correlation between scramble and wasp selectivity across all\n    visually responsive units ( Figure 3E , black points), there was no correlation between the\n    level of selectivity to front wasp images and their scrambled images when considering only\n    wasp cells ( Figure 3E , red points).\n  depends_on:\n  - wasp-cell-count\n  criterion: Pearson correlation in R's form (STAR Methods), front wasp SI against scramble SI. The\n    overall correlation holds when r > 0 with p < 0.05 over all units (readings (a) lateral\n    protocerebrum units as Figure 3C, (b) all units). The absence among wasp cells is judged by\n    the same test at p < 0.05: it holds when p >= 0.05, and r is reported either way. Reproduced\n    when both parts hold.\n- id: fig4a-strongest-trial-colored\n  statement: Among 35 set 1 wasp cells, which fire more on average to front silhouettes, 30 (85.7%)\n    have their strongest single-trial response to a colored wasp image and not a silhouette.\n  source: Results, Wasp cells selective to silhouettes also attend to color information, paragraph\n    1; Figure 4A\n  quote: While wasp cells tended to fire more on average to front-facing silhouettes, most of these\n    wasp cells’ strongest single trial response was to a colored wasp image rather than a\n    silhouette (85.7%, 30/35, Figure 4A , stimulus set 1).\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: set 1 wasp cells whose strongest trial is a colored front wasp\n    value: 30\n    tolerance: 3\n  criterion: Per set 1 wasp cell, the maximum single-trial rate over its 300 front wasp trials\n    against that over its front silhouette trials, in (a) the total response window 0 to 1080 ms\n    (Figure 4A per-trial firing rate) or (b) the peak window (reading P). Reproduced when the\n    count is within tolerance under one reading. The mean silhouette rate exceeding the mean\n    front wasp rate in most cells (\"tended\") is reported, not judged.\n- id: fig4a-variance-wasp-higher\n  statement: Wasp cells vary more in firing to front wasp images than to silhouettes and scrambles;\n    example unit 330 of wasp 3 has its highest response to a front wasp and significantly higher\n    variance to front wasps than to the other two categories.\n  source: Figure 4A legend; STAR Methods, Potential for wasp cell information content encoding,\n    paragraph 2\n  quote: It has significantly higher variation in its firing rate to front-facing wasp stimuli\n    when compared to other two stimulus categories (Bartlett test of homogeneity of variances).\n  statistics:\n  - about: unit 330, front wasp against silhouette and scramble\n    test: Bartlett test of homogeneity of variances\n    p: 0.05\n    p_relation: <\n  depends_on:\n  - wasp-cell-count\n  criterion: Per-trial total response rate (0 to 1080 ms), Bartlett test in R's form over the three\n    categories, then over front wasp and silhouette alone, as the Methods describe. Reproduced\n    when, for unit 330 of wasp 3 (14Mar2022), both tests have p < 0.05 with the front wasp\n    variance highest and its highest single trial a front wasp. Over the 35 set 1 wasp cells (the\n    Methods' \"We found significantly higher variation in firing rate to front-facing wasp stimuli\n    versus the other two\"), the count with p < 0.05 and front wasp variance highest is reported.\n- id: fig4b-cv-wasp-vs-silhouette\n  statement: As a population, set 1 wasp cells have a significantly greater coefficient of\n    variation of normalized firing to front wasp images than to their silhouettes.\n  source: Results, Wasp cells selective to silhouettes also attend to color information, paragraph\n    1; Figure 4B; STAR Methods, Potential for wasp cell information content encoding, paragraph 1\n  quote: This resulted in the population of wasp cells having a significantly greater coefficient\n    of variation to front wasp images than to their silhouettes as measured by their normalized\n    firing\n  statistics:\n  - test: paired t-test\n    statistic: t = -3.309, df = 34\n    p: 0.002\n    n: 35 set 1 wasp cells\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: paired t (silhouette CV minus front wasp CV, as the sign implies)\n    value: -3.309\n    tolerance: 0.331\n  criterion: Per wasp cell, the CV (sd over mean) of the net rate over the total window (reading N)\n    across front wasp stimuli and across silhouette stimuli. Open as well is the unit of\n    variation, (a) per stimulus (300 front wasp images, each shown once, against the 10\n    silhouettes averaged over their presentations) or (b) per trial (all front wasp and all\n    silhouette trials). Paired t-test over the 35 cells. Reproduced when the front wasp CV is\n    greater, p < 0.05 and |t| within tolerance under one reading; partially reproduced when the\n    direction and p < 0.05 hold. The per-cell F-tests with Benjamini-Hochberg correction the\n    Methods also name are reported.\n- id: figs3a-silhouette-selective-broad\n  statement: 24% of all visual units recorded with set 1 are strongly selective to front\n    silhouettes, broadly across all measured visual neuropils including early ones, while few\n    are selective to side-view silhouettes or geometric shapes.\n  source: Results, Wasp cells selective to silhouettes also attend to color information, paragraph\n    2; Figures S3A and S6A (not supplied)\n  quote: We find that 24% of all visual neurons recorded were strongly selective to front\n    silhouettes and these units were broadly abundant across all measured visual neuropils\n    ( Figures S3A , S6A , stimulus set 1). However, the same is not true for the side-view wasp\n    silhouettes or solid geometric shapes, for which we find few selective units\n  depends_on:\n  - methods-unit-counts\n  expected:\n  - quantity: share of set 1 units with front silhouette SI > 0.33\n    value: 24\n    tolerance: 2.4\n    unit: percent\n  criterion: Set 1 units, front silhouette, side silhouette and shape SI (readings S, U), located by\n    reading L. Reproduced when the front silhouette share is within tolerance under one reading,\n    every neuropil with at least 10 units has at least one front silhouette selective unit\n    (including medulla or lobula), and the side silhouette and shape shares are each below a\n    quarter of the front silhouette share (the threshold for \"few\" is chosen here; the shares are\n    reported).\n- id: figs6b-scramble-lateral\n  statement: Scramble selectivity is found in the lateral protocerebrum in a proportion similar to\n    front wasp selectivity, while geometric shapes of single wasp colors drive no such pattern.\n  source: Results, Wasp cells selective for scrambled images are sensitive to shape information,\n    paragraph 2; Figure S6B (not supplied)\n  quote: Scramble image selectivity was found in the lateral protocerebrum in a similar proportion\n    to what we found for front wasp images ( Figure S6B , stimulus set 1). Notably, we did not see\n    this pattern toward geometric shapes made up of single solid wasp colors\n  depends_on:\n  - fig2g-localization-set1\n  criterion: Set 1 units (readings S, U, L). \"Similar proportion\" is read as (a) the share of\n    scramble selective units that lie in the lateral protocerebrum within 75 +/- 7.5% (the front\n    wasp share of fig2g-localization-set1, with the default tolerance), or (b) the share of\n    lateral protocerebrum units selective for scrambles within 10% of the share selective for\n    front wasps. Reproduced when one reading holds and shape selective units are fewer than\n    scramble selective units in the lateral protocerebrum.\n- id: fig4c-scramble-not-size-color\n  statement: Across wasp cells there is generally no relationship between firing to scramble images\n    and to the front wasp body images they were made from, so responses are not driven by image\n    size or color ratio.\n  source: Results, Wasp cells selective for scrambled images are sensitive to shape information,\n    paragraph 2; Figure 4C; STAR Methods, Wasp cell responses to scramble images, paragraph 1\n  quote: However, when we compared the firing rates between scramble images and the front-facing\n    wasp body image that they were based upon (matching image area and color), we generally found\n    no relationship across wasp cells ( Figure 4C ).\n  depends_on:\n  - wasp-cell-count\n  criterion: Per set 1 wasp cell, Pearson correlation in R's form between the total response rate\n    averaged by body (10 values) for scrambles and for front wasps (Methods, \"averaged by body\").\n    Reproduced when most wasp cells (more than half) show no correlation at p < 0.05, both\n    uncorrected and after Benjamini-Hochberg correction over cells (the Methods use it in this\n    analysis); the number significant is reported. Sets 2 and 4 (\"across stimulus sets\") are\n    shown as variants. The Methods' further test, of these r against each cell's residual from\n    the 1:1 selectivity line, is reported (no relationship after Benjamini-Hochberg).\n- id: fig4d-scramble-si-declines\n  statement: In 40 ms bins, wasp cells' SI to scramble images drops quickly below their SI to front\n    wasps and silhouettes, especially after the onset response, as scramble responses are phasic.\n  source: Results, Wasp cells selective for scrambled images are sensitive to shape information,\n    paragraph 3; Figure 4D; Figure S7 (not supplied); STAR Methods, Wasp cell responses to\n    scramble images, paragraph 2\n  quote: When we examined the SI over smaller time-bin windows, we observed that the SI to scramble\n    images quickly dropped lower than either the front wasps or their silhouettes, particularly\n    after the initial onset response regardless of the temporal firing pattern of the wasp cell\n  depends_on:\n  - wasp-cell-count\n  criterion: Per set 1 wasp cell, SI (reading S) in 40 ms bins from 0 to 1080 ms (27 bins) for\n    front wasp, front silhouette and scramble. A GAM (mgcv) of SI on category and time with\n    category-by-time smooths, across wasp cells (cell as a random effect, as \"across wasp cells\"\n    allows) and per cell; the smooth basis is mgcv's default. Reproduced when, in the population\n    GAM, the scramble SI is lower than both other categories with p < 0.05 and the scramble\n    smooth falls below both after its first peak bin; the count of cells where the per-cell GAM\n    agrees, after Benjamini-Hochberg correction, is reported. Data S2 (binned SI) is not\n    supplied.\n- id: fig4f-scramble-u-shape\n  statement: Wasp cells shown set 4 fire more to the most intact chunked scrambles and to the fully\n    pixelated ones than to intermediate scrambles, a U-shape.\n  source: Results, Wasp cells selective for scrambled images are sensitive to shape information,\n    paragraph 4; Figure 4E and 4F; STAR Methods, Wasp cell responses to scramble images,\n    paragraph 3\n  quote: We found that wasp cells showed a U-shaped firing pattern to scramble ‘chunk’ size.\n  statistics:\n  - test: ANOVA, mean net firing rate ~ scramble level, Tukey HSD post hoc\n    statistic: F(5, 594) = 37.52\n    p: 2.0e-16\n    p_relation: <\n    corrected: Bonferroni (alpha for the post hoc tests)\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: F, scramble level\n    value: 37.52\n    tolerance: 3.75\n  criterion: Six levels (3, 7, 30 and 500 sections, full pixel scramble, intact front wasp), per\n    image the net rate (set 4 definition) averaged over its 5 presentations. The df (5, 594) give\n    600 values, 100 images per level from one unit, so the F is read as that of the example unit\n    90 of wasp 31 (Figure 4F); pooling the 8 set 4 wasp cells is a variant. The window is (a) the\n    total window (Methods) or (b) the peak window (Figure 4F legend, reading P). Reproduced when,\n    for unit 90, F is within tolerance under one reading and Tukey HSD (Bonferroni-adjusted\n    alpha 0.05/15) puts the 3-section and full pixel levels above the 30-section level; the count\n    of set 4 wasp cells with that U-shape is reported. Partially reproduced when the U-shape and\n    p < 0.05 hold but F is outside tolerance.\n- id: fig5c-face-variation-exceeds-body\n  statement: All 35 set 1 wasp cells vary more in firing across the 30 faces than across the 10\n    bodies, and as a population the coefficient of variation is significantly higher across faces.\n  source: Results, Wasp cells are more sensitive to wasp facial color pattern variation than\n    posture, paragraph 2; Figure 5C; STAR Methods, Potential for wasp cell information content\n    encoding, paragraph 2\n  quote: As a population they exhibited significantly higher response variation across faces\n    compared to body shape\n  statistics:\n  - test: paired t-test\n    statistic: t = 9.175, df = 34\n    p: 1.008e-10\n    n: 35 set 1 wasp cells\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells with face CV above body CV\n    value: 35\n    tolerance: 0\n  - quantity: paired t\n    value: 9.175\n    tolerance: 0.918\n  criterion: Per wasp cell, the mean total response rate (0 to 1080 ms) per face (over its 10\n    bodies) and per body (over its 30 faces); CV (sd over mean) across the 30 face means and\n    across the 10 body means; paired t-test. Reproduced when every cell has the face CV higher\n    (the Figure 5C legend says all are positive; the tolerance is 0 for that reason) and t is\n    within tolerance with p < 0.05; partially reproduced when the t-test holds and at least 33\n    cells have the face CV higher. The preprint Table S2 (media-4) lists the per-cell CVs and is\n    compared cell by cell.\n- id: fig5b-ftest-face-vs-body\n  statement: 12 of 35 set 1 wasp cells show significantly greater variation across faces than\n    across bodies after correction for multiple comparisons.\n  source: Results, Wasp cells are more sensitive to wasp facial color pattern variation than\n    posture, paragraph 2; Figure 5B; Table S2 (preprint version media-4)\n  quote: many showed a significantly greater level of variation across faces than bodies when\n    correcting for multiple comparisons (34%, 12/35, F-test, example wasp cell\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: wasp cells with significant face over body variance\n    value: 12\n    tolerance: 1.2\n  criterion: Per wasp cell, R's var.test (two-sided) of the variance of the 30 face means over that\n    of the 10 body means (total response window), Benjamini-Hochberg over the 35 cells, padj <\n    0.05, as the preprint Table S2 shows (its p-values are the two-sided F(29, 9) values). The\n    preprint table has 11 cells with padj < 0.05, so 11 also falls within tolerance. Reproduced\n    when the count is within tolerance and example unit 206 of wasp 4 is among them.\n- id: face-cv-subsampled\n  statement: The higher face than body CV holds when faces are subsampled to 10 to match the number\n    of bodies, in each of 5 random runs.\n  source: Results, Wasp cells are more sensitive to wasp facial color pattern variation than\n    posture, paragraph 2; STAR Methods, Potential for wasp cell information content encoding,\n    paragraph 2\n  quote: Further we subsampled random pools of 10 faces going into the coefficient of variation\n    calculation and across all subsamples tested we found significant differences in the\n    coefficient of variation with face responses having greater coefficient of variation than\n    bodies across all runs, run 5 times with randomly selected sets of faces.\n  depends_on:\n  - fig5c-face-variation-exceeds-body\n  criterion: As fig5c, with the face CV over 10 faces drawn at random without replacement. The\n    paper ran 5 draws with an unstated seed; here 5 draws from a fixed seed and, as a check, 1000\n    draws. Reproduced when all 5 draws give a paired t-test with p < 0.05 and face CV higher, and\n    at least 95% of the 1000 draws do.\n- id: si-positive-units-face-variation\n  statement: Among the set 1 units with front wasp SI above 0, only 5 of 242 vary more to bodies\n    than to faces.\n  source: STAR Methods, Potential for wasp cell information content encoding, paragraph 2\n  quote: We also performed this analysis for all units shown stimulus set 1 that had a selectivity\n    index score greater than 0 for front-facing wasp images and we found similar patterns to wasp\n    cells with only 5 units in this population of 242 that showed greater variation in firing to\n    bodies than to faces.\n  depends_on:\n  - methods-unit-counts\n  expected:\n  - quantity: units in the population\n    value: 242\n    tolerance: 24.2\n  - quantity: units with body CV above face CV\n    value: 5\n    tolerance: 0.5\n  criterion: The population is open. Set 1 has 785 units and about three quarters of units have SI\n    > 0, so 242 is far below all set 1 units with SI > 0. Readings are (a) the set 1 lateral\n    protocerebrum units with front wasp SI > 0 (the Methods give 239 such units for the Mantel\n    analysis), (b) all set 1 units with front wasp SI > 0. CV as in fig5c. Reproduced when, under\n    a reading whose population is within tolerance, the count with body CV above face CV is 5;\n    partially reproduced when it is at most 5% of the population.\n- id: lmm-face-population\n  statement: Wasp cell population activity differs significantly among the 30 facial patterns,\n    while no individual wasp cell does.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 1;\n    STAR Methods, Wasp cell response to faces and facial features, paragraph 1\n  quote: Wasp cell population activity significantly differentiated among facial patterns (linear\n    mixed-effects model, z-score peak firing rate ~ face + (1| body) + (1|wasp ID), face F value=\n    2.568, df=29, p=7.66×10 −6 , n=35 wasp cells , stimulus set 1). This was not the case at the\n    individual wasp cell level\n  statistics:\n  - about: population\n    test: linear mixed-effects model, z-score peak firing rate ~ face + (1|body) + (1|wasp ID)\n    statistic: F = 2.568, df = 29\n    p: 7.66e-6\n    n: 35 set 1 wasp cells\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: F, face, population model\n    value: 2.568\n    tolerance: 0.257\n  criterion: Peak rate per trial (reading P), z-scored per cell (reading Z(a)), lme4. The p-value\n    for F is not specified (lme4 gives none); readings are (a) lmerTest with Satterthwaite df, (b)\n    Kenward-Roger, (c) a likelihood ratio test against the model without face. The population\n    part holds when F is within tolerance and p < 0.05 under one reading. The individual part is\n    a claim of absence judged on the paper's test, per cell peak rate ~ face + (1|body) with\n    Benjamini-Hochberg over the 35 cells at 0.05: it holds when no cell is significant. Reproduced\n    when both parts hold; the number of significant cells is reported.\n- id: fig5d-idiosyncratic-preferences\n  statement: Ranked face preferences differ between individual wasp cells, even ones recorded\n    simultaneously in the same animal.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 1;\n    Figure 5D\n  quote: Indeed, we found that the ranked face-preferences differed for individual wasp cells ,\n    even from the same animal ( Figure 5D , stimulus set 1).\n  depends_on:\n  - wasp-cell-count\n  criterion: The paper gives no test. Per wasp cell of wasp 3 (14Mar2022), the 30 faces ranked by\n    mean peak rate (reading P). Reproduced when the three Figure 5D cells (not identified in the\n    legend; read as the three with the highest front wasp SI in wasp 3, and as all wasp 3 wasp\n    cells as a variant) differ in their top-ranked face and their pairwise Spearman correlations\n    of face means are all below 0.5. The threshold 0.5 is chosen here; the correlations are\n    reported.\n- id: fig5e-neural-face-dimensionality\n  statement: The neural PC space of the 35 wasp cells and the facial pattern PC space of the 30\n    faces have similar dimensionality, each needing 9 to 10 PCs to explain more than 75% of the\n    variance.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 2;\n    Figure 5E; STAR Methods, Wasp cell population response comparison to phenotype space\n  quote: Both the neural principal component (PC) space and the facial pattern PC space showed\n    similar dimensionality, despite having very different data inputs, each taking 9–10 PCs to\n    explain >75% of the variance of each space\n  depends_on:\n  - wasp-cell-count\n  data: with_inputs\n  expected:\n  - quantity: neural PCs to exceed 75% of variance\n    value: 9.5\n    tolerance: 1.45\n  - quantity: facial pattern PCs to exceed 75% of variance\n    value: 9.5\n    tolerance: 1.45\n  criterion: Neural PCA (R prcomp, centred; scaling open, (a) unscaled, (b) scaled) of the 30 faces\n    by 35 cells matrix of mean z-scored peak rates (readings P and Z). The tolerance covers the\n    reported range 9 to 10 widened by 10% of each bound (8.1 to 11). The facial pattern PCA needs\n    the face images (in the dandiset, the paper says) run through patternize as in Tumulty et al.\n    (ref. 31); its result Data S4 is not supplied, so the face part rests on that outside\n    procedure. Reproduced when both counts fall in 8.1 to 11 under one reading; partially\n    reproduced when only the neural count can be computed and does.\n- id: fig5f-mantel-neural-face\n  statement: Distances between faces in neural PC space and in facial pattern PC space are\n    significantly correlated, so wasp cell population responses are predicted by facial pattern\n    similarity.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 2;\n    Figure 5F; STAR Methods, Wasp cell population response comparison to phenotype space\n  quote: Remarkably, the distances between faces in neural and face PC space were significantly\n    correlated ( Figure 5F , Mantel test, R=0.28, p=0.002, 100,000 permutations, stimulus set 1).\n  statistics:\n  - test: Mantel test, 100,000 permutations\n    statistic: R = 0.28\n    p: 0.002\n    n: 30 faces, 35 set 1 wasp cells\n  depends_on:\n  - fig5e-neural-face-dimensionality\n  data: with_inputs\n  expected:\n  - quantity: Mantel R\n    value: 0.28\n    tolerance: 0.028\n  criterion: Euclidean distances between the 30 faces in neural PC space against the face pattern\n    distance matrix (Data S5, not supplied; recomputed with patternize as Tumulty et al.),\n    ade4 mantel.rtest with 100,000 permutations (one-sided). The PCs used are open, (a) all PCs,\n    (b) the PCs reaching 75% of variance, (c) the first 3 (Figure 5F). Reproduced when R is\n    within tolerance and p < 0.05 under one reading; partially reproduced when p < 0.05 with R\n    outside tolerance.\n- id: figs9-mantel-single-wasps\n  statement: The neural to facial pattern correlation holds within each of two single animals\n    with enough wasp cells.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 2;\n    Figure S9 (not supplied)\n  quote: this significant relationship continued to hold true for each population of wasp cells run\n    independently ( Figure S9 , Mantel test, 100,000 permutations, Wasp3 R=0.18, p=0.036, n=27;\n    Wasp4 R=0.22, p=0.017, n=7, stimulus set 1)\n  statistics:\n  - about: wasp 3\n    test: Mantel test, 100,000 permutations\n    statistic: R = 0.18\n    p: 0.036\n    n: 27 wasp cells\n  - about: wasp 4\n    test: Mantel test, 100,000 permutations\n    statistic: R = 0.22\n    p: 0.017\n    n: 7 wasp cells\n  depends_on:\n  - fig5f-mantel-neural-face\n  data: with_inputs\n  expected:\n  - quantity: wasp 3 wasp cells\n    value: 27\n    tolerance: 2.7\n  - quantity: wasp 3 Mantel R\n    value: 0.18\n    tolerance: 0.018\n  - quantity: wasp 4 wasp cells\n    value: 7\n    tolerance: 0.7\n  - quantity: wasp 4 Mantel R\n    value: 0.22\n    tolerance: 0.022\n  criterion: As fig5f-mantel-neural-face, run on the wasp cells of wasp 3 (14Mar2022) and of wasp 4\n    (05May2022) alone. Reproduced when both have p < 0.05 and R within tolerance under one\n    reading; partially reproduced when both have p < 0.05.\n- id: scramble-mantel-null\n  statement: When peak responses to the matched scrambles replace those to the front wasp images,\n    the correlation with facial pattern space disappears.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 2;\n    STAR Methods, Wasp cell population response comparison to phenotype space\n  quote: When we substituted the peak firing rates to matched scramble stimuli, which lacked shape\n    and pattern information but retained color proportions, this significant relationship fell\n    apart (Mantel test, R=0.02, p>0.4).\n  statistics:\n  - test: Mantel test\n    statistic: R = 0.02\n    p: 0.4\n    p_relation: '>'\n  depends_on:\n  - fig5f-mantel-neural-face\n  data: with_inputs\n  criterion: A claim of absence, judged on the paper's test. As fig5f, with each face's value the\n    mean peak rate to the scrambles of its 10 face and body images. Reproduced when the Mantel\n    test has p >= 0.05 under the reading that reproduces fig5f; R is reported.\n- id: mb-mantel-null\n  statement: Front wasp selective units of the mushroom bodies show no relationship between neural\n    and facial pattern distance, at SI 0.33 (11 units) or at a relaxed SI 0.24 (26 units).\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 3\n  quote: When we conducted identical analyses as those described above on the 11 mushroom body\n    front-facing wasp selective units in response to the same stimulus set, we found no\n    relationship between neural distance with facial pattern distance (Mantel test, R=0.08,\n    p=0.187).\n  statistics:\n  - about: 11 units, SI > 0.33\n    test: Mantel test\n    statistic: R = 0.08\n    p: 0.187\n  - about: 26 units, SI > 0.24\n    test: Mantel test\n    statistic: R = 0.08\n    p: 0.184\n  depends_on:\n  - fig2g-localization-set1\n  - fig5f-mantel-neural-face\n  data: with_inputs\n  expected:\n  - quantity: mushroom body units, SI > 0.33\n    value: 11\n    tolerance: 1.1\n  - quantity: mushroom body units, SI > 0.24\n    value: 26\n    tolerance: 2.6\n  criterion: A claim of absence, judged on the paper's test, as fig5f, on set 1 mushroom body units\n    (reading L) with front wasp SI above 0.33 and above 0.24. Reproduced when both Mantel tests\n    have p >= 0.05; R and the unit counts are reported.\n- id: lp-relaxed-cutoff-mantel\n  statement: In the lateral protocerebrum the correlation with facial pattern space holds with a\n    relaxed cutoff and with all 239 units with front wasp SI above 0 (R = 0.28), as with the 35\n    wasp cells.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 3;\n    STAR Methods, Wasp cell population response comparison to phenotype space\n  quote: Using this approach, we found a nearly identical correlation to that of just using the 35\n    wasp cells (including all 239 front-facing wasp cells with SI > 0 Mantel test R= 0.28,\n    p-value= 0.003 stimulus set 1).\n  statistics:\n  - about: 239 lateral protocerebrum units with SI > 0\n    test: Mantel test\n    statistic: R = 0.28\n    p: 0.003\n  depends_on:\n  - fig5f-mantel-neural-face\n  data: with_inputs\n  expected:\n  - quantity: lateral protocerebrum set 1 units with front wasp SI > 0\n    value: 239\n    tolerance: 23.9\n  - quantity: Mantel R, those units\n    value: 0.28\n    tolerance: 0.028\n  criterion: As fig5f, on set 1 lateral protocerebrum units (reading L) with front wasp SI > 0, and\n    with SI > 0.24 (the relaxed cutoff of the Results, whose R the paper does not print; judged\n    on p < 0.05 and R within 0.028 of the 35-cell value). Reproduced when the 239-unit test has R\n    within tolerance and p < 0.05 and the relaxed-cutoff test has p < 0.05.\n- id: fig6-set3-face-discrimination\n  statement: Half of the set 3 wasp cells (4 of 8) vary their peak firing significantly between the\n    42 combinatorial faces, and cells from the same animal rank faces differently.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 4;\n    Figure 6B, 6F, 6J; STAR Methods, Wasp cell response to faces and facial features, paragraph 2\n  quote: In half of these wasp cells (n= 4/8), peak firing rates significantly varied between face\n    images, often but not always in relation to specific facial pattern elements\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: set 3 wasp cells varying between faces\n    value: 4\n    tolerance: 0.4\n  criterion: Per set 3 wasp cell, z-scored peak rate per trial (readings P, Z). The test is open\n    between the two the Methods give, (a) a linear mixed model of peak rate on holistic face with\n    body as random effect, face effect p < 0.05, and (b) per face unpaired t-tests of the z-scored\n    rate against 0 with Benjamini-Hochberg correction, any face significant. Reproduced when the\n    count is 4 under one reading and units 365 and 254 of wasp 6 differ in their top-ranked face.\n- id: fig6-region-tuning-examples\n  statement: Some set 3 wasp cells discriminate single facial regions; unit 365 of wasp 6 varies\n    only with the clypeal pattern, unit 254 of wasp 6 only with the frons ('eyebrow') stripe, and\n    unit 51 of wasp 7 only across holistic faces and with no single region.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 4;\n    Figure 6B to 6M and legend\n  quote: For example, one wasp cell only significantly varied in its firing to the different\n    clypeal patterns ( Figure 6B – E , stimulus set 3) while another wasp cell from the same animal\n    only significantly varied in response to the presence or absence of an ‘eyebrow’ like stripe\n    above the antenna\n  depends_on:\n  - fig6-set3-face-discrimination\n  criterion: Per unit, the Methods' model peak rate ~ frons * inner eye * clypeus + (1|body),\n    lme4, with p-values by the readings of lmm-face-population, and the holistic face test of\n    fig6-set3-face-discrimination. Reproduced when unit 365 has only the clypeus term at p < 0.05,\n    unit 254 only the frons term, and unit 51 no region term but a significant holistic face\n    effect; partially reproduced for two of the three. Wasp 6 is 23Oct2023 and wasp 7 25Oct2023\n    in the preprint Table S1. Whether any set 3 wasp cell varies with several regions (\"At least\n    one\") is reported.\n- id: figs10-top-faces-across-bodies\n  statement: The holistic faces with the highest firing rates are generally the same regardless of\n    the body they are shown on.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 4;\n    Figure S10 (not supplied)\n  quote: The holistic faces that had the highest firing rates were generally consistent regardless\n    of the body context\n  depends_on:\n  - fig6-set3-face-discrimination\n  criterion: Figure S10 is not supplied and the paper gives no test. Per set 3 wasp cell, the peak\n    rate (reading P) per face on each of the 3 bodies; Spearman correlations of the 42 face values\n    between each pair of bodies. Reproduced when the mean correlation over pairs is positive in\n    most cells (more than half). The top five faces per body are reported.\n- id: set3-pigment-proportion-null\n  statement: The proportion of brown or yellow pigment on the face does not systematically affect\n    the firing of any set 3 wasp cell.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 5;\n    STAR Methods, Wasp cell responses to color content on the face, paragraph 1\n  quote: We found that simple proportion of each pigment (brown and/or yellow) present on the face\n    did not systematically impact the firing rate of any wasp cell (n=9, stimulus set 3, absolute\n    value of Pearson correlations <0.18, p>0.05 for all wasp cell s tested).\n  statistics:\n  - test: Pearson correlation\n    statistic: absolute r < 0.18\n    p: 0.05\n    p_relation: '>'\n    n: 9 set 3 wasp cells (8 in the Methods)\n  depends_on:\n  - wasp-cell-count\n  criterion: A claim of absence, judged on the paper's test. Per set 3 wasp cell, Pearson\n    correlation between peak rate (reading P) and the face area of yellow pixels, brown pixels,\n    and their sum (Data S6 is not supplied; areas counted from the stimulus images). The unit of\n    observation is open, (a) per trial, (b) per image (face on body), (c) per face averaged over\n    bodies. Reproduced when no correlation has p < 0.05 under the reading used; |r| is reported\n    against 0.18. The n is 9 in the Results and 8 in the Methods; both counts are reported.\n- id: set4-pigment-location\n  statement: With the yellow area held equal, set 4 wasp cells still differentiate among facial\n    pattern locations; all 8 set 4 wasp cells fire differently depending on where the pigment is.\n  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 6;\n    Figure S11D and S11E and Table S3 (not supplied); STAR Methods, Wasp cell responses to color\n    content on the face, paragraph 2\n  quote: Overall, we found that all wasp cells shown stimulus set 4 (N=8/8) showed significant\n    differences in their firing depending on the location of the pigment despite equivalent\n    pigment area across all facial stimuli\n  depends_on:\n  - wasp-cell-count\n  expected:\n  - quantity: set 4 wasp cells differing by pigment location\n    value: 8\n    tolerance: 0.8\n  criterion: From the Methods, per wasp cell, the spike density function (SDF) of each trial from\n    200 ms before to 200 ms after the stimulus window, minus the median rate in -200 to -50 ms;\n    lme4 model SDF ~ time + face pattern + pattern size + (1|trial) + (1|body); emmeans pairwise\n    contrasts of the three pattern locations (frons, clypeus, inner eye), alpha 0.0003. The SDF\n    kernel is not given; readings are Gaussian kernels of 10, 20 and 50 ms sd (chosen here). The\n    SDF time step is 1 ms (a standard choice). Reproduced when all 8 cells have at least one\n    location contrast below 0.0003 under one kernel; partially reproduced for 6 or 7. Table S3,\n    with the paper's model outputs, is not supplied.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && python tools/claims_check.py claims/jernigan-2026.yaml paper/10.1016-j.cell.2026.10.052.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && grep -n '[^"]: ' claims/jernigan-2026.yaml | grep -v '^[0-9]*:#' | grep -vE '^[0-9]+:\s*-? ?[a-z_]+: '
```

```
468:    the same test at p < 0.05: it holds when p >= 0.05, and r is reported either way. Reproduced
753:    Benjamini-Hochberg over the 35 cells at 0.05: it holds when no cell is significant. Reproduced
```

**Agent calls Bash**

```bash
sed -i 's/the same test at p < 0.05: it holds when/the same test at p < 0.05, and it holds when/; s/Benjamini-Hochberg over the 35 cells at 0.05: it holds when/Benjamini-Hochberg over the 35 cells at 0.05, and it holds when/' claims/jernigan-2026.yaml && python tools/claims_check.py claims/jernigan-2026.yaml paper/10.1016-j.cell.2026.10.052.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/jernigan-2026.yaml'
s=open(p).read()
reps=[("""(linear mixed-effects model, z-score peak firing rate ~ face + (1| body) + (1|wasp ID), face F value=
    2.568, df=29, p=7.66×10 −6 , n=35 wasp cells , stimulus set 1). This was not the case at the
    individual wasp cell level""","""(linear mixed-effects model, z-score peak firing rate ~ face + (1| body) + (1|wasp ID), face
    ... F value= 2.568, df=29, p=7.66×10 −6 , n=35 wasp cells , stimulus set 1). This was not the
    case at the individual wasp cell level"""),
("""independently ( Figure S9 , Mantel test, 100,000 permutations, Wasp3 R=0.18, p=0.036, n=27;
    Wasp4 R=0.22, p=0.017, n=7, stimulus set 1)""","""independently ( Figure S9 , Mantel test, 100,000 permutations, Wasp3 ... R=0.18, p=0.036,
    n=27; Wasp4 ... R=0.22, p=0.017, n=7, stimulus set 1)"""),
("""(including all 239 front-facing wasp cells with SI > 0 Mantel test R= 0.28,
    p-value= 0.003 stimulus set 1)""","""(including all 239 front-facing wasp cells with SI > 0 Mantel test ... R= 0.28,
    p-value= 0.003 stimulus set 1)""")]
for a,b in reps:
    assert a in s,a[:40]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/jernigan-2026.yaml paper/10.1016-j.cell.2026.10.052.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "path": "claims/jernigan-2026.yaml",
 "pattern": "2.568|Wasp3|p-value= 0.003",
 "output_mode": "content",
 "-B": 3,
 "-A": 2
}
```

```
731-    STAR Methods, Wasp cell response to faces and facial features, paragraph 1
732-  quote: Wasp cell population activity significantly differentiated among facial patterns (linear
733-    mixed-effects model, z-score peak firing rate ~ face + (1| body) + (1|wasp ID), face F value=
734:    2.568, df=29, p=7.66×10 −6 , n=35 wasp cells , stimulus set 1). This was not the case at the
735-    individual wasp cell level
736-  statistics:
737-  - about: population
738-    test: linear mixed-effects model, z-score peak firing rate ~ face + (1|body) + (1|wasp ID)
739:    statistic: F = 2.568, df = 29
740-    p: 7.66e-6
741-    n: 35 set 1 wasp cells
--
743-  - wasp-cell-count
744-  expected:
745-  - quantity: F, face, population model
746:    value: 2.568
747-    tolerance: 0.257
748-  criterion: Peak rate per trial (reading P), z-scored per cell (reading Z(a)), lme4. The p-value
--
825-  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 2;
[... 12 more lines not kept]
```

**Agent**

Line breaks differ from my patterns; editing directly.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "(1|wasp ID), face F value=\n    2.568,",
 "new_string": "(1|wasp ID), face ... F value=\n    2.568,"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "permutations, Wasp3 R=0.18, p=0.036, n=27;\n    Wasp4 R=0.22,",
 "new_string": "permutations, Wasp3 ... R=0.18, p=0.036, n=27;\n    Wasp4 ... R=0.22,"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "SI > 0 Mantel test R= 0.28,",
 "new_string": "SI > 0 Mantel test ... R= 0.28,"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/jernigan-2026.yaml paper/10.1016-j.cell.2026.10.052.txt; grep -c "—" claims/jernigan-2026.yaml; grep -ci "rather" claims/jernigan-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "rather" claims/jernigan-2026.yaml
```

```
342:    units were recorded rather than neuropil and found consistently higher numbers of wasp cells
476:    wasp cells’ strongest single trial response was to a colored wasp image rather than a
```

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/jernigan-2026.yaml'))
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('criterion' in x for x in c),sum(len(x.get('statistics',[])) for x in c),sum(1 for x in c if 'statistics' in x),sum(1 for x in c if x.get('data')=='with_inputs'))"
```

```
45 44 45 17 13 6
```

**Agent**

I wrote `claims/jernigan-2026.yaml`, and the quote checker passes: 45 claims, 44 quotes, 17 statistical values, 0 problems. Nothing is committed.

**Text read.** The author manuscript from PubMed Central (PMC13795034): main text, STAR Methods and the legends of Figures 1 to 6. No PDF was supplied and no figure was read. The Cell supplement is not in `paper/`: Figures S1 to S12, Tables S1 to S3, and Data S1 to S9. Data S9 is the paper's R script, and the paper links no other code, so no code was read. I also read five tables from the bioRxiv preprint's supplement, which the header says may differ from the Cell files. They match the per-unit SI tables for stimulus sets 1 and 2, Table S2 and Table S1 (sets 1 to 3 only). The preprint's Table S2 settles one method detail: the per-cell face against body F-test is R's two-sided `var.test`, Benjamini-Hochberg adjusted. I wrote claims despite the missing supplement because the main findings and their statistics are all in the main text and Methods.

**Counts**
- 45 claims: 44 findings and one link claim that matches the dataset's units to the preprint's SI tables.
- 44 have quotes; the link claim has none.
- 13 claims carry 17 statistics entries.
- All 45 have criteria.
- 6 claims are `data: with_inputs`. The face-pattern PCA and Mantel tests need the face distance matrices (Data S4 and S5, not supplied), recomputed with patternize as in Tumulty et al.

**Details the paper leaves open, with the readings named**
- **Which units are visually responsive** (chosen by hand from rasters): (a) as the dandiset marks them; (b) the preprint tables' units for sets 1 and 2.
- **Which categories enter the SI**: (a) for front wasp, silhouette or scramble targets, the other two are left out, and for other targets the three are pooled as one category; (b) for those three targets, the other two are pooled; (c) all categories kept separate. For set 2, "front wasp" is either the photos or the patterns.
- **Where a unit is**: the neuropil the dandiset records, or the preprint table's neuropil column.
- **Peak window** (chosen by hand per unit): (a) a window the dandiset records; (b) the whole 0 to 600 ms on period; (c) a 200 ms window around the PSTH peak, a width I chose.
- **Net rate for sets 1 to 3** (defined only for set 4): the set 4 baseline subtraction, or no subtraction.
- **z-scoring**: over trials, or over the per-stimulus means.
- **Per-claim details:**
  - Whether the CV is taken per stimulus or per trial.
  - How the mixed-model p-values were computed: Satterthwaite, Kenward-Roger or a likelihood ratio test.
  - Which PCs go into the Mantel distances: all, the PCs reaching 75%, or the first 3.
  - Whether PCA scales the data.
  - The unit of observation for the pigment correlations.
  - The test behind "4 of 8 cells vary between faces".
  - The spike density kernel width for the set 4 analysis.
  - The shank depth bins (Figure S5).
  - Which units make up the "242" population.
  - Thresholds I chose for "few", "similar" and "idiosyncratic", each labelled as mine in its criterion.

**Inconsistencies in the paper, recorded in the criteria**
- The wasp-cell counts imply 5 exceptions to "all scramble co-selective units are silhouette selective" (43 against 38).
- The set 3 wasp-cell count is 9 in the Results and 8 in the Methods.
- The Methods give 242 SI > 0 units in one analysis and 239 in another.
- The Methods say only one cell was shown faces without a body, but the Figure S4 ANOVA's degrees of freedom imply about 55 units.
- The F(5, 594) in Figure 4F implies one example unit, not a population.
- The preprint Table S2 gives 11 significant cells where the paper says 12.

**Missing from the paper that claims needed**
- Figures S3 to S7 and S9 to S11: the claims citing them rest on the main-text sentence and Methods alone.
- Table S3: the set 4 pigment-location models.
- Data S2: the binned SI values.
- Data S4 to S6: face-pattern PCA results, the face distance matrix, and stimulus colour areas.
- Data S9: the R script.
- Table S1 for the set 4 wasps.

## End of run

29 turns, 6 minutes, $2.30 at API prices, result: success.
