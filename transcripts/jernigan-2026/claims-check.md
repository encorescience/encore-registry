# jernigan-2026 · claims-check · run 48236854810

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i jernigan; cat claims/jernigan-2026.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i -E "jernigan|PMC|supp"; wc -l claims/jernigan-2026.yaml; grep -n "Reader" docs/protocol.md | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; sed -n 1,140p docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 140,230p docs/protocol.md
```

```
when it does; give the size of the effect either way. The rule for
     several readings does not apply: absence is judged on the paper's test
     alone, as written, even when the test mixes in a condition that does
     not belong (show the cleaner test as a variant).
   - If a criterion turns out unable to decide (two candidates tied), break
     the tie as the paper's methods or code imply, record it as a deviation,
     and show the other result.
   - `data`: what the paper's test of the finding uses, from the paper:
     `dataset` (the default: the data the paper describes recording),
     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
     4). Whether the dataset holds those data is the author's to find.
   - `depends_on`: the claims whose result this one uses, such as the cells
     another claim selects.
   - `datasets`: only when the paper is tested on more than one dataset (its
     `papers/datasets/<paper>.yaml` lists several): the folder names of the
     ones the claim rests on. With one dataset, leave it out; every claim
     rests on it. A claim on data in none of them is `data: elsewhere`, or
     rests on a dataset listed as not available.
   - A paper that reuses its datasets (`relation: reuses` in
     `papers/datasets/<paper>.yaml`) is read like any other: its claims are
[... 71 more lines not kept]
```

**Agent**

Now run the checker and read the claims file.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/jernigan-2026.yaml paper/10.1016-j.cell.2026.10.052.txt 2>&1 | tail -30; wc -c paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/jernigan-2026.yaml"
}
```

```
1	# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
2	# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
4	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
7	# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
8	# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
9	# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
10	# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
11	# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
12	# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
13	# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
14	# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
15	# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
16	# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
17	# recording metadata of Table S1 for 28 wasps (stimulus sets 1 to 3; the stimulus set 4 wasps are
18	# missing). No PDF was supplied and no figure was read; no number below is read from a figure.
19	#
20	# Code read. None. The paper links no repository; its code is Data S9, not supplied. Two details
[... 1013 more lines not kept]
```

**Agent calls Bash**

```bash
cd  fold -s -w 200 paper/10.1016-j.cell.2026.10.052.txt | sed -n 1,250p
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ee0eba9-44c6-4a3c-88a7-42f2153acc55/tool-results/beseh1hog.txt"
}
```

```
1	DOI: 10.1016/j.cell.2026.10.052
2	Version: author manuscript, as served by PubMed Central
3	Source: PubMed Central (PMC13795034, author manuscript JATS via NCBI E-utilities)
4	Stored: 2026-12-08
5	Extracted: JATS XML flattened
6	------------------------------------------------------------------------
7	Neural correlates of facial recognition in a social wasp
8	
9	## Summary:
10	
11	In humans and other primates, faces are special visual objects that are encoded by circuits selective to faces. If specialized circuits are the most efficient way to encode and discriminate similar 
12	looking objects of high relevance, we expect that analogous circuits should evolve in other taxa with specialized visual individual recognition abilities. Thus, we surveyed the neural responses to 
13	visual objects across the brain of a wasp that has independently evolved specialized facial recognition, Polistes fuscatus . We found a localized population of neurons analogous to face cells, which 
14	we term wasp cells , that selectively fire to front-facing wasp images. Some of these wasp cells encode information about facial patterns, possibly underlying the unique visual recognition abilities 
15	of these wasps. These findings demonstrate high-level feature-selective tuning in an invertebrate and suggest specialized circuits are an adaptive feature for nervous systems requiring complex visual 
16	recognition.
17	
18	## Introduction
19	
20	Adeptly navigating the social environment requires animals to modify their behavior depending on whom they are interacting with. Social interactions are critical for fitness across animal species 1 – 
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
cd  fold -s -w 200 paper/10.1016-j.cell.2026.10.052.txt | sed -n 251,420p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  fold -s -w 200 paper/10.1016-j.cell.2026.10.052.txt | sed -n 420,560p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  fold -s -w 200 paper/10.1016-j.cell.2026.10.052.txt | sed -n 560,700p
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  fold -s -w 200 paper/10.1016-j.cell.2026.10.052.txt | sed -n 700,900p | awk '!seen[$0]++'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; python3 - <<'E'
import pandas as pd
p='10.1016-j.cell.2026.10.052.supp-media-%d.csv'
a=pd.read_csv(p%1); b=pd.read_csv(p%2); c=pd.read_csv(p%3); d=pd.read_csv(p%4); e=pd.read_csv(p%5)
print(a.head(3).T); print(a.label.value_counts()); print(a.est_neuropil.value_counts())
s=a[a.front_wasp_index>0.33]; print(len(s), s.est_neuropil.value_counts().to_dict(), (a.front_wasp_index>=0.33).sum())
print(b.label.value_counts(), (b.wasp_pic_index>0.33).sum(), (b.wasp_pattern_index>0.33).sum())
print((d.padj<0.05).sum(), len(d), (d.face_coefv>d.body_coefv).sum())
print(e.columns.tolist()); print(e.head(30).to_string())
print(c.head()); print(c['Stimulus.set'].value_counts())
print(a.depth_bin.value_counts().sort_index())
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'pandas'
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'E'
import csv,collections as C
p='10.1016-j.cell.2026.10.052.supp-media-%d.csv'
r=lambda i:list(csv.DictReader(open(p%i,encoding='utf-8-sig')))
a,b,c,d,e=[r(i) for i in range(1,6)]
f=lambda x:float(x) if x not in ('','NA') else float('nan')
print(a[0]); print(C.Counter(x['label'] for x in a)); print(C.Counter(x['est_neuropil'] for x in a))
s=[x for x in a if f(x['front_wasp_index'])>0.33]; print(len(s),C.Counter(x['est_neuropil'] for x in s), C.Counter(x['label'] for x in s))
print(sum(f(x['front_wasp_index'])>=0.33 for x in a), sum(f(x['front_wasp_index'])>0 for x in a))
print(C.Counter(x['label'] for x in b), sum(f(x['wasp_pic_index'])>0.33 for x in b), sum(f(x['wasp_pattern_index'])>0.33 for x in b))
print(sum(f(x['padj'])<0.05 for x in d), len(d), sum(f(x['face_coefv'])>f(x['body_coefv']) for x in d))
print(list(e[0].keys())); [print(x) for x in e]
print(c[:3]); print(C.Counter(x['Stimulus.set'] for x in c))
print(sorted(C.Counter(x['depth_bin'] for x in a).items()))
lp=[x for x in a if x['est_neuropil'] in('CB',)]; print(len(lp), sum(f(x['front_wasp_index'])>0 for x in lp))
print(sum(f(x['front_sil_index'])>0.33 for x in a)/len(a))
E
```

```
{'CellID': '01Feb2023_110', 'tract': 'Medial', 'waspside_sil_index': '-0.016050076', 'front_sil_index': '0.053275412', 'car_index': '-0.029936412', 'shape_index': '0.006886708', 'arthropod_index': '-0.013435619', 'waspside_index': '0.022831606', 'front_wasp_index': '0.02580493', 'other_index': '-0.003049244', 'scramble_index': '0.030227189', 'depth': '312.5', 'depth_bin': 'bin2', 'est_neuropil': 'Ped', 'label': 'non-wasp-selective'}
Counter({'non-wasp-selective': 648, 'Wasp_shape_only_cell': 99, 'Wasp_cell': 35, 'Wasp_shape_n_color_cell': 12})
Counter({'CB': 292, 'MB': 240, 'Medulla': 200, 'Ped': 26, 'Med_CB': 22, 'Lobula': 9, 'CX': 5})
47 Counter({'CB': 35, 'MB': 11, 'Med_CB': 1}) Counter({'Wasp_cell': 35, 'Wasp_shape_n_color_cell': 12})
47 639
Counter({'Wasp_shape_only_cell': 155, 'non-wasp-selective': 117, 'Wasp_cell': 26, 'Wasp_shape_n_color_cell': 13}) 40 36
11 35 35
['Wasp label', 'WaspID', 'Date Recording', 'Stimulus set', 'SimulusID', 'stimulus sub-name', 'Start time', 'End time', 'Electrode type', 'ElectrodeID', 'electrode insertion time', 'electrode x-start', 'electrode x-end', 'electrode z-start', 'electrode z-end', 'angle', 'NestID', 'Caste', 'ExperimentID', 'tract']
{'Wasp label': 'Wasp 1', 'WaspID': '"07Dec2022"', 'Date Recording': '7-Dec-22', 'Stimulus set': '1', 'SimulusID': '"02-Dec-2022_12_18_stimulus_EXP2_4"', 'stimulus sub-name': 'EXP2.4', 'Start time': '12:15', 'End time': '13:31', 'Electrode type': 'H5', 'ElectrodeID': '10135', 'electrode insertion time': '11:32', 'electrode x-start': '-15509.52', 'electrode x-end': '-15648.12', 'electrode z-start': '-7056.08', 'electrode z-end': '-5779.28', 'angle': '48', 'NestID': 'Newfield Nest', 'Caste': 'Foundress', 'ExperimentID': 'EXP2_4_12', 'tract': 'lateral'}
{'Wasp label': 'Wasp 2', 'WaspID': '"18July2022"', 'Date Recording': '18-Jul-22', 'Stimulus set': '1', 'SimulusID': '"12-Jul-2022_11_1_stimulus_EXP2_4"', 'stimulus sub-name': 'EXP2.4.2', 'Start time': '12:56', 'End time': '14:28', 'Electrode type
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'E'
import csv,collections as C
p='10.1016-j.cell.2026.10.052.supp-media-%d.csv'
r=lambda i:list(csv.DictReader(open(p%i,encoding='utf-8-sig')))
a,b=r(1),r(2)
f=lambda x:float(x) if x not in ('','NA') else float('nan')
print(C.Counter(x['CellID'].split('_')[0] for x in a if x['label']=='Wasp_cell'))
print(sum(f(x['front_sil_index'])>0.33 for x in a), sum(f(x['wasp_front_sil_index'])>0.33 for x in b))
w=[x for x in a if x['label']=='Wasp_cell']
print('sil',sum(f(x['front_sil_index'])>0.33 for x in w),'scr',sum(f(x['scramble_index'])>0.33 for x in w),'both',sum(f(x['scramble_index'])>0.33 and f(x['front_sil_index'])>0.33 for x in w),'side',sum(f(x['waspside_sil_index'])>0.33 for x in w))
w2=[x for x in b if x['label']=='Wasp_cell']
print('sil2',sum(f(x['wasp_front_sil_index'])>0.33 for x in w2),'scr',sum(f(x['scramble_index'])>0.33 for x in w2))
print([ (x['CellID'],x['est_neuropil'],x['label']) for x in a if x['CellID'].endswith(('_186','_270','_365','_330','_206','_364'))])
E
```

```
Counter({'14Mar2022': 27, '05May2022': 7, '18July2022': 1})
140 191
sil 34 scr 13 both 13 side 3
sil2 26 scr 18
[('05May2022_186', 'CB', 'Wasp_cell'), ('05May2022_206', 'CB', 'Wasp_cell'), ('12Jan2023_270', 'Medulla', 'non-wasp-selective'), ('12Jan2023_330', 'Medulla', 'non-wasp-selective'), ('14Mar2022_330', 'CB', 'Wasp_cell'), ('14Mar2022_364', 'CB', 'Wasp_cell'), ('14Mar2022_365', 'CB', 'Wasp_cell'), ('15June2022_186', 'CB', 'Wasp_shape_only_cell'), ('15June2022_206', 'CB', 'non-wasp-selective'), ('18July2022_270', 'CB', 'Wasp_cell'), ('30Jan2023_270', 'MB', 'non-wasp-selective')]
```

**Agent**

The checker passes (45 claims, 0 problems). I've read the whole paper and checked the preprint tables. Now I'm making the corrections I can show from the paper.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "  statement: Three example units from three animals (unit 186 of wasp 4, unit 270 of wasp 2, unit\n    365 of wasp 3) fire selectively to front-facing wasp images, their mean firing rate to front\n    wasps differing from the other categories.",
 "new_string": "  statement: Three example units from three animals (unit 186 of wasp 4, unit 270 of wasp 2, unit\n    365 of wasp 3) fire selectively to front-facing wasp images, with significant differences in\n    mean firing rate between stimulus categories."
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "  criterion: From STAR Methods, Within neuron stimulus category response differences, per unit an\n    ANOVA of the total response rate (0 to 1080 ms, per presentation) on stimulus category (the six\n    Figure 1 categories, set 1), then Tukey HSD. Reproduced when, for each of the three units, the\n    ANOVA has p < 0.05, front wasp has the highest mean, and Tukey separates front wasp from every\n    other category at p < 0.05; partially reproduced for one or two units. Wasp numbers are those",
 "new_string": "  criterion: From STAR Methods, Within neuron stimulus category response differences, per unit an\n    ANOVA of the total response rate (0 to 1080 ms) \"averaged across repeated stimulus\n    presentations\", so one value per unique image (front wasp images are shown once), on stimulus\n    category, then Tukey HSD. Which categories enter is open, (a) the six Figure 1 categories of\n    set 1 (legend, panel C), (b) all nine set 1 categories. Reproduced when, for each of the three\n    units, the ANOVA has p < 0.05 under one reading and front wasp has the highest mean;\n    partially reproduced for one or two units. The figure was not read, so which Tukey pairs\n    differ is reported, not judged. Wasp numbers are those"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "  criterion: Units with front wasp SI > 0.2 that were shown the head-only faces. The Methods say\n    only one wasp cell had them; the residual df (3240 = 3300 - 60) imply 3300 observations, 55\n    units with one value per face and context, so the head-only stimuli were shown in more than\n    one recording. Per unit, the mean total response rate per face and context, z-scored (reading\n    Z(b)); a two-way ANOVA with interaction. Reproduced when the body context effect has p < 0.05",
 "new_string": "  criterion: Units with front wasp SI > 0.2 that were shown the head-only faces. The Methods say\n    the head-only stimuli were included \"for one wasp cell\" (unit 270 of wasp 2), which reads as\n    one recording; they also mention \"front wasp silhouette selective units\" (data not shown).\n    The residual df (3240 = 3300 - 60) imply 3300 observations. The unit of observation is open,\n    (a) per unit the mean total response rate per face and context (60 values per unit, so 55\n    units), (b) per trial. z-scoring follows reading Z (a or b). A two-way ANOVA with interaction.\n    Reproduced when the body context effect has p < 0.05"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "    five the count of units with SI > 0.33 is below the front wasp count (103). Readings S and U.",
 "new_string": "    five the count of units with SI > 0.33 is below the front wasp count (103); this reading of\n    \"few\" is chosen here, not the paper's. Readings S and U."
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "  statement: Among 35 set 1 wasp cells, which fire more on average to front silhouettes, 30 (85.7%)",
 "new_string": "  statement: Among 35 set 1 wasp cells, which tend to fire more on average to front silhouettes, 30 (85.7%)"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jernigan-2026.yaml",
 "old_string": "  criterion: Set 1 units, front silhouette, side silhouette and shape SI (readings S, U), located by\n    reading L. Reproduced when the front silhouette share is within tolerance under one reading,",
 "new_string": "  criterion: Set 1 units, front silhouette, side silhouette and shape SI (readings S, U), located by\n    reading L. The denominator is open, as \"all visual neurons recorded\" is cited to set 1 figures,\n    (a) set 1 units, (b) the units of all sets. The preprint tables give 140 of 794 set 1 units\n    (17.6%) and 191 of 311 set 2 units with front silhouette SI > 0.33, so neither matches 24% as\n    tabulated there. Reproduced when the front silhouette share is within tolerance under one reading,"
}
```

```
The file claims/jernigan-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='claims/jernigan-2026.yaml'; s=open(p).read()
R=[
("""  statement: 24% of all visual units recorded with set 1 are strongly selective to front
    silhouettes,""","""  statement: 24% of all visual units recorded (the cited figures are of stimulus set 1) are strongly
    selective to front silhouettes,"""),
("""  - quantity: share of set 1 units with front silhouette SI > 0.33""","""  - quantity: share of units with front silhouette SI > 0.33"""),
("""category-by-time smooths, across wasp cells (cell as a random effect, as "across wasp cells"
    allows) and per cell; the smooth basis is mgcv's default.""","""category-by-time smooths (Methods, "stimulus category and time as interacting fixed effects"),
    across wasp cells and per cell. How cells enter the population GAM is not stated, (a) pooled,
    (b) cell as a random effect; the smooth basis is mgcv's default, a standard choice."""),
("""for unit 90, F is within tolerance under one reading and Tukey HSD (Bonferroni-adjusted
    alpha 0.05/15) puts""","""for unit 90, F is within tolerance under one reading and Tukey HSD, at a Bonferroni-adjusted
    alpha whose count of tests the Methods do not give ((a) 0.05/15 pairs of levels, (b) 0.05/8
    set 4 wasp cells), puts"""),
("""  - quantity: neural PCs to exceed 75% of variance
    value: 9.5
    tolerance: 1.45
  - quantity: facial pattern PCs to exceed 75% of variance
    value: 9.5
    tolerance: 1.45""","""  - quantity: neural PCs to exceed 75% of variance
    value: 9.55
    tolerance: 1.45
  - quantity: facial pattern PCs to exceed 75% of variance
    value: 9.55
    tolerance: 1.45"""),
("""  criterion: Euclidean distances between the 30 faces in neural PC space against""","""  criterion: Distances between the 30 faces in neural PC space (the measure is not stated;
    Euclidean, the standard choice, is an assumption) against"""),
("""    analysis), (b) all set 1 units with front wasp SI > 0. CV as in fig5c.""","""    analysis; the preprint table media-1 has exactly 242 set 1 units with est_neuropil CB and
    front_wasp_index > 0, which supports this reading), (b) all set 1 units with front wasp SI >
    0. CV as in fig5c."""),
("""between the two the Methods give, (a) a linear mixed model of peak rate on holistic face with
    body as random effect, face effect p < 0.05,""","""between the two the Methods give, (a) the linear mixed model z-score peak firing rate ~ face +
    (1|body) + (1|wasp ID) fitted per cell (wasp ID is constant within a cell and is dropped), face
    effect p < 0.05 with p-values by the readings of lmm-face-population,"""),
("""  criterion: From the Methods, per wasp cell, the spike density function (SDF) of each trial from
    200 ms before to 200 ms after the stimulus window, minus""","""  criterion: From the Methods, per wasp cell, the spike density function (SDF) of each trial over
    "the stimulus window including 200 ms before and after stimulus onset", which reads as (a) 200
    ms before onset to 200 ms after offset (-200 to 800 ms) or (b) -200 to 200 ms around onset, minus"""),
]
for a,b in R:
    assert s.count(a)==1,a[:60]; s=s.replace(a,b)
open(p,'w').write(s)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p='claims/jernigan-2026.yaml'; s=open(p).read()
a="location contrast below 0.0003 under one kernel;"
assert s.count(a)==1; s=s.replace(a,"location contrast below 0.0003 under one kernel and window;")
s=s.rstrip('\n')+'\n'+'''checks:
- date: 2026-12-09
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1-example-units, the Methods ANOVA uses each image's rate averaged over its repeated presentations, not per presentation; the criterion now says so.
  - fig1-example-units, which categories enter the ANOVA is not fixed by the Methods; the criterion names six (Figure 1) or nine (all set 1) as readings.
  - fig1-example-units, the requirement that Tukey separate front wasp from every category came from the unread figure; it is now reported, and the statement no longer says front wasp differs from every category.
  - figs4-body-context-population, the criterion asserted that head-only faces were shown in more than one recording, which the Methods contradict ("for one wasp cell"); the unit of observation and z-scoring are now named as open readings.
  - fig2a-other-categories-near-zero, the criterion now says its test of "few" is chosen here.
  - fig4a-strongest-trial-colored, the statement said the cells fire more to silhouettes; the paper says they "tended to".
  - figs3a-silhouette-selective-broad, the paper says "24% of all visual neurons recorded"; the statement no longer limits this to set 1, and the criterion names set 1 or all sets as the denominator and records that the preprint table gives 17.6% for set 1.
  - fig4d-scramble-si-declines, cell as a random effect in the population GAM was not from the paper; pooled and random-effect fits are now named as readings.
  - fig4f-scramble-u-shape, the Methods do not say how many tests the Bonferroni alpha covers; 15 level pairs and 8 cells are named as readings.
  - fig5e-neural-face-dimensionality, the expected value is now 9.55, the midpoint of the stated widened range 8.1 to 11, which 9.5 with tolerance 1.45 did not cover.
  - fig5f-mantel-neural-face, the Methods do not name the distance measure; Euclidean is now marked as an assumption.
  - si-positive-units-face-variation, recorded that the preprint table has exactly 242 set 1 lateral protocerebrum units with front wasp SI above 0, supporting reading (a).
  - fig6-set3-face-discrimination, reading (a) now gives the Methods' holistic face model as written, including (1|wasp ID), and its p-value readings.
  - set4-pigment-location, the Methods' SDF window ("including 200 ms before and after stimulus onset") was read one way only; both readings are now named.
  - Open, the 24% front silhouette share does not match the preprint table under either denominator; the Cell Data S1 may differ.
  - Open, Figures S1 to S12, Tables S2 and S3 (Cell versions) and Data S1 to S9, including the R script, were not supplied; several windows, kernels and unit selections rest on named readings.
'''
open(p,'w').write(s)
E
python tools/claims_check.py claims/jernigan-2026.yaml paper/10.1016-j.cell.2026.10.052.txt 2>&1 | tail -5; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked `claims/jernigan-2026.yaml` against the paper and corrected it; I'd call it ready for an attempt. Nothing is committed.

**Checker:** `claims/jernigan-2026.yaml: 45 claims, 44 quotes, 17 statistical values, 0 problems`. I got the same result before and after my edits.

**Changes, by claim**
- **fig1-example-units:** The Methods run the ANOVA on each image's rate averaged over its repeated showings, not on single presentations; the criterion now says so. Which categories enter the test is now listed as open: the six in Figure 1 or all nine in set 1. The requirement that front wasp differ from every other category came from a figure nobody read, so it is now reported but not used to judge. The statement is softened to match.
- **figs4-body-context-population:** The criterion claimed the head-only faces were shown in more than one recording. The Methods say they were shown "for one wasp cell". What counts as one observation, and how rates are z-scored, are now listed as open readings.
- **fig2a-other-categories-near-zero:** The criterion now says its test for "few" was chosen by the claims writer, not taken from the paper.
- **fig4a-strongest-trial-colored:** The statement said the cells fire more to silhouettes. The paper only says they "tended" to, and the statement now says that.
- **figs3a-silhouette-selective-broad:** The paper says 24% "of all visual neurons recorded", and the statement no longer limits that to set 1. The criterion now lists set 1 or all sets as the base. I noted that the preprint table gives 17.6% for set 1.
- **fig4d-scramble-si-declines:** Treating each cell as a random effect in the population model was invented. Pooled and random-effect fits are now both listed as readings.
- **fig4f-scramble-u-shape:** The Methods don't say how many tests the Bonferroni correction covers. Both options are now listed: 15 pairs of scramble levels or 8 cells.
- **fig5e-neural-face-dimensionality:** The expected value is now 9.55, so the tolerance covers the claim's own stated range of 8.1 to 11. The old value of 9.5 did not reach 11.
- **fig5f-mantel-neural-face:** The paper doesn't name the distance measure, so Euclidean distance is now marked as an assumption.
- **si-positive-units-face-variation:** The preprint table has exactly 242 set 1 units with SI above 0 in the lateral protocerebrum. That matches the paper's 242 and supports the first reading.
- **fig6-set3-face-discrimination:** The first reading now uses the Methods' model as written, including the wasp ID term.
- **set4-pigment-location:** The time window "200 ms before and after stimulus onset" can be read two ways, and both are now listed.

The other claims, the main-findings coverage and the sources stood up. Every claim comes from this paper or its preprint's tables.

**Still open**
- The 24% front-silhouette share doesn't match the preprint table under either base. The Cell version of that table may differ.
- The Cell supplement was not supplied: Figures S1 to S12, Tables S2 and S3, and Data S1 to S9, including the R script. Several windows, kernels and unit selections therefore rest on the listed readings.

**Ready:** yes, and the entry under `checks` records `ready: true`.

## End of run

24 turns, 3 minutes, $1.49 at API prices, result: success.
